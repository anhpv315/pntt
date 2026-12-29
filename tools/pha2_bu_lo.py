"""Chèn các mục bù (data/audit/ra-soat/bu-lo.json, đã có trong data/extract/) vào DB mà không chạy lại B3-B5.

  python3 tools/pha2_bu_lo.py [--db PATH] [--write]

Không có --write: chạy trong transaction rồi rollback. Chạy lại được (đã có thì bỏ qua).
Trùng tên chuẩn hoá -> gắn vào id sẵn có; id đã gộp -> theo data/pha2/*_redirects.json + bảng *_redirect.
Nội dung lấy từ file trích xuất; bu-lo.json chỉ dùng để chỉ ra mục nào.
"""
import json
import os
import sqlite3
import sys
from collections import Counter

from pha2_b4_entities import GENERIC_CREATURE, GENERIC_ITEM, KINDS, norm
from pha2_b16_curate import refresh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(ROOT, 'data/pntt.db')
PREF = {'item': 'i', 'technique': 't', 'creature': 'x', 'location': 'l', 'faction': 'f'}


def load(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return json.load(f)


class DB:
    def __init__(self, path):
        self.con = sqlite3.connect(path)
        self.ro = dict(self.con.execute('SELECT seq, read_order FROM chapters'))
        self.red = {}
        for f, t in (('char_redirects.json', 'char_redirect'), ('ent_redirects.json', 'ent_redirect')):
            self.red.update(load('data/pha2/' + f)['redirects'])
            self.red.update(self.con.execute(f'SELECT old_id, new_id FROM {t}'))
        self.n = Counter()

    def one(self, sql, *a):
        return self.con.execute(sql, a).fetchone()

    def follow(self, i):
        seen = set()
        while i in self.red and i not in seen:
            seen.add(i)
            i = self.red[i]
        return i

    def find(self, name, etype, batch, seq):
        """id sẵn có theo (lô, tên) rồi theo tên chuẩn hoá, chọn khoảng xuất hiện gần chương nhất."""
        if etype == 'character':
            main, nam, men, col, cond, arg = 'characters', 'character_names', 'character_mentions', 'char_id', '', ()
        else:
            main, nam, men, col, cond, arg = 'entities', 'entity_names', 'entity_mentions', 'entity_id', ' AND e.etype=?', (etype,)
        k = norm(name)
        for i, n in self.con.execute(f'SELECT x.{col}, x.name FROM {men} x JOIN {main} e ON e.id=x.{col} WHERE x.batch=?{cond}', (batch, *arg)):
            if norm(n) == k:
                return self.follow(i)
        c = self.con.execute(f'SELECT e.id, e.first_ro, e.last_ro FROM {nam} x JOIN {main} e ON e.id=x.{col} WHERE x.key=?{cond}', (k, *arg)).fetchall()
        if not c:
            return None
        r = self.ro[seq]
        return self.follow(min(c, key=lambda x: (max(x[1] - r, r - x[2], 0), x[0]))[0])

    def new_id(self, table, prefix):
        ids = [r[0] for r in self.con.execute(f'SELECT id FROM {table}')] + list(self.red) + list(self.red.values())
        return f'{prefix}{max(int(i[1:]) for i in ids if i[0] == prefix) + 1:05d}'

    def mention(self, table, col, i, batch, name, seq):
        if self.one(f'SELECT 1 FROM {table} WHERE {col}=? AND batch=? AND name=?', i, batch, name):
            return False
        self.con.execute(f'INSERT INTO {table} VALUES(?,?,?,?)', (i, batch, name, seq))
        self.n['mentions'] += 1
        return True

    def entity(self, et, e, batch):
        name, seq = e['name'].strip(), e['first_chapter']
        r = self.ro[seq]
        desc = (e.get('description') or e.get('effects') or e.get('abilities') or '')[:400]
        i = self.find(name, et, batch, seq)
        if not i:
            i = self.new_id('entities', PREF[et])
            key = norm(name)
            flags = []
            if (et == 'item' and GENERIC_ITEM.search(key)) or (et == 'creature' and GENERIC_CREATURE.search(key)):
                flags.append('generic')
            if et == 'creature' and self.one("SELECT 1 FROM character_names WHERE key=? AND kind='name'", key):
                flags.append('also_character')
            self.con.execute('INSERT INTO entities VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                             (i, et, name, norm(e.get('type')), '', '', r, r, 1, ','.join(flags), desc, '', '{}'))
            if et in ('item', 'technique', 'creature'):  # B11 cho mỗi thực thể một dòng; nhãn để trống
                self.con.execute("INSERT INTO entity_class(entity_id, etype, natal, conf) VALUES(?,?,0,'low')", (i, et))
            self.n['entities mới'] += 1
        if not self.one('SELECT 1 FROM entity_names WHERE entity_id=? AND name=?', i, name):
            self.con.execute('INSERT INTO entity_names VALUES(?,?,?,?)', (i, et, name, norm(name)))
            self.n['entity_names'] += 1
        if not self.mention('entity_mentions', 'entity_id', i, batch, name, seq):
            return
        extra, xro, old_desc = self.one('SELECT extra, extra_ro, description FROM entities WHERE id=?', i)
        xs, xro = [x for x in (extra or '').split('|') if x], json.loads(xro or '{}')
        for f in ('grade', 'levels', 'leader', 'owner'):
            if e.get(f):
                x = f'{f}:{e[f]}'
                if x not in xs and len(xs) < 5:
                    xs.append(x)
                if x in xs:
                    xro[x] = min(xro.get(x) or r, r)
        self.con.execute('UPDATE entities SET extra=?, extra_ro=?, description=? WHERE id=?',
                         ('|'.join(xs), json.dumps(xro, ensure_ascii=False), old_desc or desc, i))
        refresh(self.con, i, self.ro)

    def character(self, c, batch):
        name, seq = c['name'].strip(), c['first_chapter']
        r = self.ro[seq]
        i = self.find(name, 'character', batch, seq)
        if not i:
            i = self.new_id('characters', 'c')
            flags = 'generic' if c.get('named') is False else ''
            row = (i, name, r, r, 1, 1, c.get('gender') or '', c.get('race') or '', flags)
            self.con.execute('INSERT INTO characters VALUES(?,?,?,?,?,?,?,?,?)', row)
            if not flags:
                self.con.execute('INSERT INTO web_char VALUES(?,?,?,?,?,?,?,?,NULL,NULL,0)',
                                 (i, name, r, r, 1, row[6], row[7], flags))
            self.n['characters mới'] += 1
        for nm, kind in [(name, 'name')] + [(a, 'alias') for a in c.get('aliases') or []]:
            old = self.one('SELECT first_ro FROM character_names WHERE char_id=? AND name=?', i, nm)
            if not old:
                self.con.execute('INSERT INTO character_names VALUES(?,?,?,?,?)', (i, nm, norm(nm), kind, r))
                self.n['character_names'] += 1
            elif old[0] is None or old[0] > r:
                self.con.execute('UPDATE character_names SET first_ro=? WHERE char_id=? AND name=?', (r, i, nm))
        if self.mention('character_mentions', 'char_id', i, batch, name, seq):
            refresh(self.con, i, self.ro)
        txt = [(c.get(k) or '').strip() for k in ('description', 'appearance', 'personality', 'origin', 'age_note')]
        hints = c.get('identity_hints') or []
        if (any(txt) or hints) and not self.one('SELECT 1 FROM character_profiles WHERE char_id=? AND batch=? AND name=?', i, batch, name):
            self.con.execute('INSERT INTO character_profiles VALUES(?,?,?,?,?,?,?,?,?,?)',
                             (i, batch, name, r, *txt, json.dumps(hints, ensure_ascii=False) if hints else None))
            self.n['character_profiles'] += 1

    def state_change(self, s, batch):
        seq, et, attr = s['chapter'], s.get('entity_type') or '', s.get('attribute')
        if self.one('SELECT 1 FROM state_changes WHERE batch=? AND entity=? AND attribute=? AND seq=? AND new_value=?',
                    batch, s['entity'], attr, seq, s.get('new_value')):
            return
        eid = self.find(s['entity'], et, batch, seq)
        if not eid:
            raise SystemExit(f'state_change không nối được: {s["entity"]}')
        val = None
        if attr in ('owner', 'location', 'affiliation') and s.get('new_value'):
            types = ['character'] if attr == 'owner' else ['location' if attr == 'location' else 'faction']
            val = self.find(s['new_value'], types[0], batch, seq)
        self.con.execute('INSERT INTO state_changes(batch,entity,entity_type,entity_id,attribute,old_value,new_value,seq,ro,note,quote,kind,value_id) '
                         'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)', (batch, s['entity'], et, eid, attr, s.get('old_value'), s.get('new_value'),
                                                             seq, self.ro[seq], s.get('note'), s.get('quote'), s.get('kind'), val))
        self.n['state_changes'] += 1


def main():
    path = sys.argv[sys.argv.index('--db') + 1] if '--db' in sys.argv else MAIN
    write = '--write' in sys.argv
    db = DB(path)
    skip = {int(s) for s in load('data/audit/overrides.json')['skip_seq']}
    for batch, tables in load('data/audit/ra-soat/bu-lo.json')['them'].items():
        ex = load(f'data/extract/{batch}.json')
        for table, rows in tables.items():
            ch = 'chapter' if table == 'state_changes' else 'first_chapter'
            nk = 'entity' if table == 'state_changes' else 'name'
            for w in rows:
                found = [x for x in ex.get(table, []) if x.get(nk) == w[nk] and x.get(ch) == w[ch]
                         and x.get('attribute') == w.get('attribute')]
                if not found:
                    raise SystemExit(f'{batch}: không thấy {w[nk]} trong file trích xuất')
                x = found[0]
                if x[ch] in skip:
                    continue
                if table == 'characters':
                    db.character(x, batch)
                elif table == 'state_changes':
                    db.state_change(x, batch)
                elif table in KINDS:
                    db.entity(KINDS[table], x, batch)
                else:
                    raise SystemExit(f'không hỗ trợ bảng {table}')
    print('thêm:', dict(db.n), '| GHI' if write else '| chạy thử')
    if write:
        db.con.commit()
    else:
        db.con.rollback()


if __name__ == '__main__':
    main()
