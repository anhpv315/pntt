"""Truy cập data/pntt.db (chỉ đọc) cho web wiki.

Quy ước chống spoiler: người đọc chọn "đã đọc đến chương gốc N"; máy chủ đổi N thành
L = max(read_order) của các chương có goc_est <= N, và MỌI truy vấn đều lọc ro <= L.
Số chương hiển thị luôn là số gốc (goc_est).
"""
import bisect
import functools
import json
import os
import re
import sqlite3
import threading
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.environ.get('PNTT_DB', os.path.join(ROOT, 'data', 'pntt.db'))
HL = 'c00001'

GROUPS = {'su': 'Sư môn', 'than': 'Thân tình', 'dong': 'Đồng minh', 'thu': 'Kẻ thù', 'member': 'Thành viên',
          'owner': 'Sở hữu', 'other': 'Khác'}
MAIN_GROUPS = ('su', 'than', 'dong', 'thu')
INV = {'sư phụ': 'đệ tử', 'đệ tử': 'sư phụ', 'cha mẹ': 'con', 'con': 'cha mẹ', 'chủ sở hữu': 'thuộc quyền',
       'thành viên': 'có thành viên', 'thuộc quyền': 'chủ sở hữu', 'phân thân': 'bản thể', 'ân nhân': 'người chịu ơn',
       'người chịu ơn': 'ân nhân', 'người chỉ dạy': 'người được chỉ dạy', 'người được chỉ dạy': 'người chỉ dạy'}
ETYPES = {'location': 'Địa danh', 'faction': 'Thế lực', 'item': 'Vật phẩm', 'technique': 'Công pháp',
          'creature': 'Linh thú, linh trùng'}
ATTRS = {'status': 'Trạng thái', 'owner': 'Chủ sở hữu', 'location': 'Vị trí', 'cultivation': 'Cảnh giới',
         'affiliation': 'Thế lực', 'other': 'Khác'}
EXTRA_KEYS = {'leader': 'Người đứng đầu', 'owner': 'Chủ', 'grade': 'Phẩm cấp', 'founder': 'Người lập',
              'region': 'Vùng', 'effect': 'Công dụng', 'creator': 'Người tạo'}


def fold(s):
    """Bỏ dấu tiếng Việt, đ→d, chữ thường (giống tools/pha2_b1_db.fold). Giữ nguyên độ dài với chuỗi NFC."""
    s = (s or '').replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    return unicodedata.normalize('NFC', s).lower()


_local = threading.local()


def con():
    c = getattr(_local, 'con', None)
    if c is None:
        uri = 'file:' + DB_PATH.replace('\\', '/') + '?mode=ro&immutable=1'
        c = sqlite3.connect(uri, uri=True, check_same_thread=False)
        c.row_factory = sqlite3.Row
        _local.con = c
    return c


def q(sql, *args):
    return con().execute(sql, args).fetchall()


def one(sql, *args):
    r = con().execute(sql, args).fetchone()
    return r


# ---------------------------------------------------------------- dữ liệu nền (nạp 1 lần)

class Meta:
    def __init__(self):
        rows = q("SELECT read_order, goc_est, seq, title, arc_id FROM chapters ORDER BY read_order")
        self.ro_goc = {r['read_order']: r['goc_est'] for r in rows}
        self.seq_ro = {r['seq']: r['read_order'] for r in rows}
        self.gocs = [r['goc_est'] for r in rows]          # không giảm theo read_order (B0)
        self.max_goc = max(self.gocs)
        self.max_ro = rows[-1]['read_order']
        self.arcs = [dict(r) for r in q("SELECT * FROM arcs ORDER BY ord")]
        for a in self.arcs:
            a['regions'] = json.loads(a['regions'] or '[]')
        self.arc_by_id = {a['id']: a for a in self.arcs}
        self.realms = {r['id']: dict(r) for r in q("SELECT * FROM realms")}
        self.named = {r['id']: dict(r) for r in q("SELECT * FROM web_char")}
        self.entities = {r['id']: (r['name'], r['etype'], r['first_ro'])
                         for r in q("SELECT id, name, etype, first_ro FROM entities")}
        # ẩn khỏi danh sách và tìm kiếm (tên chung, khái niệm; B16 hidden) — trang vẫn mở được từ liên kết
        self.hidden = {r['id'] for r in q("SELECT id FROM entities WHERE flags LIKE '%hidden%'")}
        # chỉ mục tên cho tìm kiếm: (tên gấp, tên, id, loại, first_ro, nặng)
        idx = []
        # nhân vật: mốc lộ TỪNG tên gọi (B3 `character_names.first_ro`, G-071); tên hiển thị theo mốc: cname()
        cnt = Counter((r['char_id'], r['name']) for r in q("SELECT char_id, name FROM character_mentions"))
        self.cnames = defaultdict(list)       # cid -> [(first_ro, kind, số lô, tên)]
        self.cname_first = {}
        for r in q("SELECT char_id, name, kind, first_ro FROM character_names"):
            c = self.named.get(r['char_id'])
            if c:
                first = max(c['first_ro'] or 0, r['first_ro'] or 0)
                k = (r['char_id'], r['name'])
                self.cname_first[k] = min(first, self.cname_first.get(k, first))
                self.cnames[c['id']].append((first, r['kind'], cnt.get(k, 0), r['name']))
                idx.append((fold(r['name']), r['name'], c['id'], 'c', first, c['n_mentions'] or 0))
        # mốc lộ của TỪNG tên gọi (lần đầu tên đó được nhắc), không phải của cả thực thể: thực thể gộp nhiều
        # cách gọi (vd 'bình nhỏ thần bí' ~ 'Chưởng Thiên Bình') không được lộ tên gọi sau từ chương đầu
        self.name_first = {}
        for r in q("SELECT n.entity_id, n.name, e.etype, e.first_ro, e.n_batches, "
                   "(SELECT min(c.read_order) FROM entity_mentions m JOIN chapters c ON c.seq = m.first_chapter "
                   " WHERE m.entity_id = n.entity_id AND m.name = n.name) nro "
                   "FROM entity_names n JOIN entities e ON e.id = n.entity_id"):
            first = max(r['first_ro'] or 0, r['nro'] or 0)
            self.name_first[(r['entity_id'], r['name'])] = first
            if r['entity_id'] in self.hidden:
                continue
            idx.append((fold(r['name']), r['name'], r['entity_id'], r['etype'], first, r['n_batches'] or 0))
        self.names = idx
        # tên chủ sở hữu -> id (nhân vật ưu tiên, rồi thế lực/địa danh/sinh vật); tên trùng nhiều id thì bỏ
        own, amb = {}, set()
        for f, _n, id_, kind, *_ in idx:
            if kind not in ('c', 'faction', 'location', 'creature') or len(f) < 2:
                continue
            if f in own and own[f] != id_:
                if own[f][:1] == 'c' and id_[:1] != 'c':
                    continue
                if not (id_[:1] == 'c' and own[f][:1] != 'c'):
                    amb.add(f)
                    continue
            own[f] = id_
        self.owner_ids = {f: i for f, i in own.items() if f not in amb}
        self.owner_prefix = sorted((f for f, i in self.owner_ids.items() if i[:1] == 'c' and len(f) >= 5),
                                   key=len, reverse=True)

    def cname(self, cid, L):
        """Tên hiển thị của nhân vật ở mốc L: tên chính nếu đã lộ, không thì tên riêng đã lộ (nhiều lô nhất, sớm nhất)."""
        c = self.named[cid]
        if self.cname_first.get((cid, c['name']), 0) <= L:
            return c['name']
        seen = [x for x in self.cnames.get(cid, ()) if x[0] <= L]
        if not seen:                          # nhân vật chưa lộ: tên ở lần xuất hiện đầu
            seen = [x for x in self.cnames.get(cid, ()) if x[0] <= (c['first_ro'] or 0)]
        if not seen:
            return c['name']
        return min(seen, key=lambda x: (x[1] != 'name', -x[2], x[0]))[3]

    def caliases(self, cid, L, name=None):
        """Các tên gọi khác của nhân vật đã lộ ở mốc L (tên riêng trước), bỏ tên đang hiển thị."""
        name = name or self.cname(cid, L)
        out, seen = [], {name.lower()}
        for x in sorted(self.cnames.get(cid, ()), key=lambda x: (x[1] != 'name', x[0])):
            if x[0] <= L and x[3].lower() not in seen:
                seen.add(x[3].lower())
                out.append(x[3])
        return out

    def limit(self, n):
        """Số chương gốc N -> read_order tối đa L."""
        return max(0, bisect.bisect_right(self.gocs, n))

    def goc(self, ro):
        return self.ro_goc.get(ro) if ro else None

    def arc_of_goc(self, n):
        for a in self.arcs:
            if a['goc_start'] <= n <= a['goc_end']:
                return a
        return self.arcs[-1]


_meta = None


def meta():
    global _meta
    if _meta is None:
        _meta = Meta()
    return _meta


# ---------------------------------------------------------------- tiện ích

def link_of(id_, name=None, L=None):
    """(url | None, tên) cho một id trong dữ liệu; nhân vật có L thì lấy tên đã lộ ở mốc L."""
    m = meta()
    if id_ and id_ in m.named:
        return f'/nhan-vat/{id_}', name or (m.cname(id_, L) if L is not None else m.named[id_]['name'])
    if id_ and id_ in m.entities:
        return f'/thuc-the/{id_}', name or m.entities[id_][0]
    return None, name or id_ or ''


@functools.lru_cache(maxsize=3)
def _hinh(ten='hinh'):
    """hinh: {id nhân vật: read_order bắt đầu hiện hình}; bong: {id: dáng bóng}. tools/xuat_hinh.py ghi; thiếu file thì không có hình."""
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ten + '.json'), encoding='utf-8') as f:
            return json.load(f)
    except OSError:
        return {}


def hinh(cid, L):
    """Tên file tĩnh của hình nhân vật nếu ngoại hình trong hình đã lộ ở mốc L; chưa thì hình bóng chung, không hợp dáng người thì None."""
    ro = _hinh().get(cid)
    if ro and ro <= L:
        moc, ten = _hinh('hinh-doi').get(cid) or (None, None)  # hình đổi theo cốt truyện
        return f'nhanvat/{ten if moc and moc <= L else cid}.svg'
    dang = _hinh('bong').get(cid)
    return f'nhanvat/bong-{dang}.svg' if dang else None


def hinh_vat(eid, L):
    """Tên file tĩnh của hình linh thú (tools/xuat_linh_thu.py) nếu dáng trong hình đã lộ ở mốc L; chưa thì None (không có hình bóng: bóng thú cũng lộ loài)."""
    ro = _hinh('linh-thu').get(eid)
    return f'linhthu/{eid}.svg' if ro and ro <= L else None


def visible(id_, L):
    m = meta()
    if id_ in m.named:
        return (m.named[id_]['first_ro'] or 0) <= L
    if id_ in m.entities:
        return (m.entities[id_][2] or 0) <= L
    return False


def hl_realm_at(L):
    r = one("SELECT realm_id FROM state_changes WHERE entity_id=? AND attribute='cultivation' AND reliable=1 "
            "AND realm_id IS NOT NULL AND ro<=? ORDER BY ro DESC, id DESC LIMIT 1", HL, L)
    return meta().realms[r['realm_id']]['name'] if r else 'Phàm nhân'


def realm_runs(cid, L):
    """Các bậc cảnh giới theo thứ tự xuất hiện: [{name, goc, raw}] (bỏ ghi chép lùi bậc lẻ tẻ)."""
    m = meta()
    out, best = [], -1
    for r in q("SELECT ro, realm_id, new_value FROM state_changes WHERE entity_id=? AND attribute='cultivation' "
               "AND reliable=1 AND realm_id IS NOT NULL AND ro<=? ORDER BY ro, id", cid, L):
        rank = m.realms[r['realm_id']]['rank']
        if not out or (r['realm_id'] != out[-1]['id'] and rank >= best):
            out.append({'id': r['realm_id'], 'name': m.realms[r['realm_id']]['name'], 'goc': m.goc(r['ro']),
                        'raw': r['new_value']})
            best = max(best, rank)
    return out


def _role(rec, me):
    """Vai trò của phía bên kia đối với `me` từ một bản ghi relations (source là `relation` của target)."""
    other_is_source = rec['source_id'] != me
    rel = rec['relation'] or ''
    if rel == 'khác':
        return rec['note'] or 'liên quan'
    return rel if other_is_source else INV.get(rel, rel)


def relations_of(xid, L):
    """Gộp quan hệ theo người/thực thể bên kia, bản ghi mới nhất <= L. Trả {group: [..]}, sắp theo số bản ghi."""
    m = meta()
    agg = {}
    for r in q("SELECT * FROM relations WHERE (source_id=? OR target_id=?) AND start_ro<=? ORDER BY start_ro, id",
               xid, xid, L):
        if r['source_id'] == r['target_id']:
            continue
        mine_src = r['source_id'] == xid
        oid, oname = (r['target_id'], r['target']) if mine_src else (r['source_id'], r['source'])
        if oid and not visible(oid, L):
            continue
        k = oid or ('?' + (oname or ''))
        a = agg.setdefault(k, {'id': oid, 'name': oname, 'n': 0, 'groups': Counter(), 'recs': {}, 'last': None})
        a['n'] += 1
        if r['relation'] != 'khác':
            a['groups'][r['rel_group']] += 1
            a['recs'][r['rel_group']] = r
        a['last'] = r
    out = defaultdict(list)
    for a in agg.values():
        last = a['last']
        if last['rel_group'] not in MAIN_GROUPS and a['groups']:   # cùng luật graph.js::relAt (G-055): nhóm nhiều bản ghi
            last = max((c, a['recs'][gg]['start_ro'], gg) for gg, c in a['groups'].items())   # nhất, hoà thì lấy mới hơn
            last = a['recs'][last[2]]
        g = last['rel_group']
        url, name = link_of(a['id'], a['name'])
        out[g].append({'url': url, 'name': name, 'id': a['id'], 'role': _role(last, xid), 'note': last['note'],
                       'goc': m.goc(last['start_ro']), 'n': a['n'], 'is_char': bool(a['id'] and a['id'] in m.named)})
    for g in out:
        out[g].sort(key=lambda x: -x['n'])
    order = list(MAIN_GROUPS) + ['member', 'owner', 'other']
    return [(g, GROUPS.get(g, g), out[g]) for g in order if out.get(g)]


@functools.lru_cache(maxsize=None)
def _has_table(name):
    return bool(one("SELECT 1 x FROM sqlite_master WHERE type='table' AND name=?", name))


LOOK_ASPECTS = ('dang', 'mat', 'da', 'mat2', 'toc', 'y', 'khi', 'than', 'khac')
LOOK_CAP = {'dang': 2, 'mat': 2, 'da': 1, 'mat2': 1, 'toc': 1, 'y': 2, 'khi': 2, 'than': 4, 'khac': 2}


def _look_key(t):
    """Khoá so trùng mệnh đề ngoại hình: bỏ dấu, chữ thường, bỏ tiền tố 'mặc' ('mặc áo bào xanh' = 'áo bào xanh')."""
    k = fold(t).strip(' .')
    return k[4:] if k.startswith('mac ') else k


def look_compose(parts):
    """parts [(ro, aspect, kind, text, src)] theo ro tăng -> (nhóm theo khía cạnh, dạng tạm thời).
    Mỗi khía cạnh lấy mệnh đề thường trực mới nhất (tối đa LOOK_CAP, bỏ trùng); có biến đổi lâu dài (change)
    thì bỏ các mệnh đề trước nó. Mệnh đề tạm thời (biến thân, cải trang...) không vào phần chính (B12)."""
    groups = []
    for a in LOOK_ASPECTS:
        xs = [x for x in parts if x[1] == a and x[2] != 'temp']
        if not xs:
            continue
        ch = max((x[0] for x in xs if x[2] == 'change'), default=None)
        if ch is not None:
            xs = [x for x in xs if x[0] >= ch]
        pick, seen = [], set()
        for x in reversed(xs):
            k = _look_key(x[3])
            if k not in seen:
                seen.add(k)
                pick.append(x)
            if len(pick) >= LOOK_CAP[a]:
                break
        groups.append(sorted(pick, key=lambda x: x[0]))
    temp, seen = [], set()
    for x in parts:
        k = fold(x[3]).strip(' .')
        if x[2] == 'temp' and k not in seen:
            seen.add(k)
            temp.append(x)
    return groups, temp


def _fold_b12(s):
    """fold giống tools/pha2_b12_looks.py (khoá mô tả gốc trong look_src_hidden)."""
    s = (s or '').replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    return ' '.join(unicodedata.normalize('NFC', s).lower().split()).strip(' .;,')


def looks(ref_id, L):
    """Ngoại hình tới mốc L: {'sum': [[{t, goc, src}]] theo khía cạnh, 'temp': [...], 'raw': mô tả gốc}.
    Nguồn: character_profiles (nhân vật) + `appearances` (B10); tổng hợp từ `appearance_parts` (B12) nếu có.
    Không có dữ liệu thì các danh sách rỗng (template hiện "Không có mô tả")."""
    m = meta()
    rows = []
    if ref_id in m.named:
        rows += [(r['ro'], r['appearance']) for r in q(
            "SELECT ro, appearance FROM character_profiles WHERE char_id=? AND appearance<>'' AND ro<=? ORDER BY ro, batch",
            ref_id, L)]
    if _has_table('appearances'):
        rows += [(r['ro'], r['text']) for r in q(
            "SELECT ro, text FROM appearances WHERE ref_id=? AND text<>'' AND ro<=? ORDER BY ro", ref_id, L)]
    rows.sort(key=lambda r: r[0])
    if _has_table('look_src_hidden'):          # G-118: mô tả gốc mà mọi mệnh đề đã chuyển/xoá sau rà chương
        hid = {r['fsrc'] for r in q("SELECT fsrc FROM look_src_hidden WHERE ref_id=?", ref_id)}
        rows = [r for r in rows if _fold_b12(r[1]) not in hid]
    raw = dedupe([{'goc': m.goc(ro), 'text': t.strip()} for ro, t in rows if t and t.strip()],
                 lambda x: fold(x['text']).strip(' .'))
    stages = []
    if _has_table('life_looks'):              # ngoại hình theo giai đoạn (B14), mới nhất cuối danh sách
        stages = [{'stage': r['stage'], 'goc': m.goc(r['at_ro']), 'look': r['look'], 'quote': r['quote'],
                   'low': r['conf'] == 'low'}
                  for r in q("SELECT * FROM life_looks WHERE subj_id=? AND reveal_ro<=? ORDER BY at_ro, ord", ref_id, L)]
    parts = []
    if _has_table('appearance_parts'):
        parts = [(r['ro'], r['aspect'], r['kind'], r['text'], r['src']) for r in q(
            "SELECT ro, aspect, kind, text, src FROM appearance_parts WHERE ref_id=? AND ro<=? ORDER BY ro, src, ord",
            ref_id, L)]
    if not raw and not parts:
        return {'sum': [], 'temp': [], 'raw': [], 'stages': stages}
    item = lambda x: {'t': x[3], 'goc': m.goc(x[0]), 'src': x[4]}
    if parts:
        groups, temp = look_compose(parts)
        return {'sum': [[item(x) for x in g] for g in groups], 'temp': [item(x) for x in temp], 'raw': raw,
                'stages': stages}
    last = raw[-1]                       # chưa qua B12: giữ cách cũ (mô tả mới nhất)
    return {'sum': [[{'t': last['text'], 'goc': last['goc'], 'src': last['text']}]], 'temp': [], 'raw': raw,
            'stages': stages}


TF_KINDS = {'doat_xa': 'Đoạt xá', 'trung_sinh': 'Trùng sinh', 'hoa_than': 'Hoá thân', 'phan_than': 'Phân thân',
            'nhuc_than': 'Nhục thân', 'bien_the': 'Biến đổi thân thể', 'hoa_hinh': 'Hoá hình', 'tien_hoa': 'Tiến hoá',
            'tan_cap': 'Tấn cấp', 'luyen_lai': 'Luyện lại', 'dung_hop': 'Dung hợp', 'khi_linh': 'Khí linh',
            'hu_hai': 'Hư hại', 'khoi_phuc': 'Khôi phục', 'bi_huy': 'Bị huỷ', 'khac': 'Biến đổi'}


def transforms(ref_id, L):
    """Chuỗi biến đổi lâu dài (B13) tới mốc L: {'nodes': [dạng], 'steps': [giai đoạn]} hoặc None.
    nodes[0] là dạng ban đầu, nodes[i+1] là dạng sau steps[i]; giai đoạn sau mốc không trả (chống spoiler)."""
    if not _has_table('transforms'):
        return None
    m = meta()
    rows = q("SELECT * FROM transforms WHERE subj_id=? AND ro<=? ORDER BY ro, ord", ref_id, L)
    if not rows:
        return None
    st = one("SELECT start FROM transform_start WHERE subj_id=?", ref_id)
    start = (st['start'] if st else '') or rows[0]['from_form'] or 'Ban đầu'
    steps = []
    for r in rows:
        rel_url = None
        if r['rel_id'] and visible(r['rel_id'], L):
            rel_url = link_of(r['rel_id'], L=L)[0]
        steps.append({'goc': m.goc(r['ro']), 'kind': TF_KINDS.get(r['kind'], r['kind']), 'k': r['kind'],
                      'from': r['from_form'], 'form': r['form'], 'desc': r['descr'], 'cause': r['cause'],
                      'quote': r['quote'], 'rel': r['rel_name'], 'rel_url': rel_url, 'low': r['conf'] == 'low'})
    return {'nodes': [start] + [x['form'] for x in steps], 'steps': steps}


LIFE_TYPES = {'kiep_truoc': 'Kiếp trước', 'xuat_than': 'Xuất thân', 'dia_diem': 'Địa điểm', 'canh_gioi': 'Cảnh giới',
              'the_luc': 'Thế lực', 'danh_xung': 'Danh xưng', 'bien_doi': 'Biến đổi', 'su_kien': 'Sự kiện',
              'ket_cuc': 'Kết cục'}


def life(ref_id, L):
    """Dòng đời (B14) tới mốc L: [{'name': dải (arc / Trước truyện), 'a','b': chương, 'items': [...]}] hoặc None.
    Chỉ lấy mốc đã được TIẾT LỘ tới L (reveal_ro <= L): kiếp trước lộ muộn thì chỉ hiện khi đã đọc tới đó."""
    if not _has_table('life_events'):
        return None
    m = meta()
    rows = q("SELECT * FROM life_events WHERE subj_id=? AND reveal_ro<=? ORDER BY pre DESC, at_ro, rowid", ref_id, L)
    if not rows:
        return None
    bands, idx, midx = [], 0, 0
    for r in rows:
        goc = m.goc(r['at_ro']) if r['at_ro'] else None
        if r['pre']:
            key, a, b = 'pre', None, None
            name = 'Trước truyện' if ref_id == HL else 'Trước truyện · trước khi gặp Hàn Lập'
        else:
            arc = m.arc_of_goc(goc)
            key, name, a, b = arc['id'], arc['name'], arc['goc_start'], arc['goc_end']
        if not bands or bands[-1]['key'] != key:
            bands.append({'key': key, 'name': name, 'a': a, 'b': b, 'url': f"/arc/{key}" if key != 'pre' else None,
                          'items': [], 'minor_only': True})
        place_url = link_of(r['place_id'], L=L)[0] if r['place_id'] and visible(r['place_id'], L) else None
        rv = m.goc(r['reveal_ro'])
        minor = r['type'] == 'su_kien'
        if not minor:
            bands[-1]['minor_only'] = False
        bands[-1]['items'].append({'i': idx, 'm': None if minor else midx, 'minor': minor, 'goc': goc, 'reveal': rv if rv != goc else None, 'k': r['type'],
                                   'type': LIFE_TYPES.get(r['type'], r['type']), 'title': r['title'], 'desc': r['descr'],
                                   'place': r['place'], 'place_url': place_url, 'quote': r['quote'],
                                   'low': r['conf'] == 'low'})
        idx += 1
        midx += 0 if minor else 1
    return {'bands': bands, 'n': idx, 'n_main': midx}


def pair(a, b, L):
    """Mọi lần gặp / tương tác giữa 2 nhân vật tới mốc L, theo thứ tự chương: sự kiện cùng tham gia
    (gộp theo group_id) + bản ghi quan hệ (ghi chú, trích dẫn). None nếu id không hợp lệ hoặc sau mốc."""
    m = meta()
    if a == b or not all(x in m.named and visible(x, L) for x in (a, b)):
        return None
    items = []
    for r in q("""SELECT e.id, e.name, e.type, e.start_ro, e.end_ro, e.outcome, e.location, e.location_id,
                         pa.role ra, pb.role rb, coalesce(e.group_id, e.id) g
                  FROM events e JOIN event_participants pa ON pa.event_id = e.id AND pa.ref_id = ?
                                JOIN event_participants pb ON pb.event_id = e.id AND pb.ref_id = ?
                  WHERE e.start_ro <= ? GROUP BY g ORDER BY e.start_ro, e.id""", a, b, L):
        loc_url = link_of(r['location_id'])[0] if r['location_id'] else None
        items.append({'k': 'ev', 'ro': r['start_ro'], 'goc': m.goc(r['start_ro']), 'name': r['name'], 'type': r['type'] or '',
                      'outcome': r['outcome'] or '', 'ra': r['ra'] or '', 'rb': r['rb'] or '',
                      'loc': r['location'] or '', 'loc_url': loc_url})
    seen = set()
    for r in q("""SELECT * FROM relations WHERE ((source_id=? AND target_id=?) OR (source_id=? AND target_id=?))
                  AND start_ro <= ? ORDER BY start_ro, id""", a, b, b, a, L):
        k = (r['relation'], r['note'] or '', r['quote'] or '')
        if k in seen:
            continue
        seen.add(k)
        items.append({'k': 'rel', 'ro': r['start_ro'], 'goc': m.goc(r['start_ro']), 'group': r['rel_group'],
                      'rel': _role(r, a), 'note': r['note'] or '', 'quote': r['quote'] or '',
                      'inferred': r['kind'] == 'inferred'})
    items.sort(key=lambda x: (x['ro'], x['k'] != 'ev'))
    for x in items:
        del x['ro']
    return {'a': {'id': a, 'name': m.cname(a, L)}, 'b': {'id': b, 'name': m.cname(b, L)},
            'n_ev': sum(x['k'] == 'ev' for x in items), 'n_rel': sum(x['k'] == 'rel' for x in items), 'items': items}


def dedupe(rows, key):
    seen, res = set(), []
    for r in rows:
        k = key(r)
        if k in seen:
            continue
        seen.add(k)
        res.append(r)
    return res


# ---------------------------------------------------------------- trang chủ

def home(L, N):
    m = meta()
    arcs = []
    for a in m.arcs:
        if a['goc_start'] > N:
            break
        arcs.append(dict(a, realm=m.realms.get(a['hl_realm'], {}).get('name', ''),
                         partial=N < a['goc_end'], upto=min(N, a['goc_end'])))
    stats = {
        'chapters': L,
        'chars': sum(1 for c in m.named.values() if (c['first_ro'] or 0) <= L),
        'entities': sum(1 for i, e in m.entities.items() if i not in m.hidden and (e[2] or 0) <= L),
        'events': one("SELECT count(DISTINCT coalesce(group_id, id)) n FROM events WHERE start_ro<=?", L)['n'],
    }
    return {'arcs': arcs, 'stats': stats, 'realm': hl_realm_at(L), 'ladder': realm_runs(HL, L)}


# ---------------------------------------------------------------- nhân vật

TL_REALMS = ('Phàm nhân', 'Luyện Khí', 'Trúc Cơ', 'Kết Đan', 'Nguyên Anh', 'Hóa Thần', 'Luyện Hư', 'Hợp Thể', 'Đại Thừa')
TL_SORTS = {'nhac': 'nhắc nhiều nhất', 'som': 'xuất hiện trước'}
TL_SHOWS = {'': 'Tất cả', 'song': 'Còn sống', 'mat': 'Đã mất'}


def _tl_last(ids, L):
    """Lần xuất hiện cuối (read_order) tới L, theo lô có nhắc tên: lấy chương cuối của lô, cắt ở L."""
    if not ids:
        return {}
    m, out = meta(), {}
    for r in q(f"SELECT char_id, batch FROM character_mentions WHERE char_id IN ({','.join('?' * len(ids))})", *ids):
        try:
            a, b = (int(x) for x in r['batch'].split('-'))
        except ValueError:
            continue
        ra = m.seq_ro.get(a)
        if ra is None or ra > L:
            continue
        rb = min(m.seq_ro.get(b, ra), L)
        if rb > out.get(r['char_id'], 0):
            out[r['char_id']] = rb
    return out


def _tl_realms(cid, L, a, b):
    """Dải cảnh giới (hệ tu tiên, lũy tiến) trong [a, b] chương gốc: [{name, a, b}]; trước bản ghi đầu là 'Chưa rõ'."""
    m = meta()
    segs, best = [], -1
    for r in q("SELECT ro, realm_id FROM state_changes WHERE entity_id=? AND attribute='cultivation' AND reliable=1 "
               "AND realm_id IS NOT NULL AND ro<=? ORDER BY ro, id", cid, L):
        rr = m.realms[r['realm_id']]
        if rr['path'] != 'tu tiên' or rr['rank'] < best:
            continue
        best = rr['rank']
        g = min(max(m.goc(r['ro']) or a, a), b)
        if segs and segs[-1]['name'] == rr['name']:
            continue
        if segs and segs[-1]['a'] == g:
            segs[-1]['name'] = rr['name']
        else:
            segs.append({'name': rr['name'], 'a': g})
    if cid == HL and (not segs or segs[0]['a'] > a):
        segs.insert(0, {'name': 'Phàm nhân', 'a': a})      # như trục Hành trình (G-052: chưa có bản ghi trước gốc 129)
    elif not segs or segs[0]['a'] > a:
        segs.insert(0, {'name': 'Chưa rõ', 'a': a})
    for i, x in enumerate(segs):
        x['b'] = segs[i + 1]['a'] if i + 1 < len(segs) else b
        x['key'] = x['name'] if x['name'] in TL_REALMS or x['name'] == 'Chưa rõ' else 'cao'
    return segs


def suggest(text, N, kind='', limit=10):
    """Gợi ý cho ô lọc/tìm: [{id, name, alias, goc, kind, url}]. kind: 'c' nhân vật, một etype, 'entity' (mọi
    thực thể), 'chain' (vật có chuỗi đổi chủ), '' (tất cả). Khớp đúng > khớp đầu/đầu từ > khớp giữa; cùng mức thì
    tên chính trước tên gọi khác, rồi theo độ nặng."""
    m = meta()
    L = m.limit(N)
    f = fold((text or '').strip()[:60])
    if not f:
        return []
    allow = chain_ids(N) if kind == 'chain' else None
    hits = {}
    for fn, name, id_, k, first, w in m.names:
        if (first or 0) > L or f not in fn:
            continue
        if kind == 'c' and k != 'c' or kind == 'entity' and k == 'c' or kind in ETYPES and k != kind:
            continue
        if allow is not None and id_ not in allow:
            continue
        main = m.cname(id_, L) if k == 'c' else m.entities[id_][0] if id_ in m.entities else name
        rank = 0 if fn == f else 1 if fn.startswith(f) or (' ' + f) in fn else 2
        rank = rank * 2 + (name != main)
        cur = hits.get(id_)
        if not cur or (rank, -w) < (cur[0], -cur[1]):
            hits[id_] = (rank, w, name, k, first, main)
    out = []
    for id_, (rank, w, alias, k, first, main) in sorted(hits.items(), key=lambda x: (x[1][0], -x[1][1]))[:limit]:
        out.append({'id': id_, 'name': main, 'alias': alias if alias != main else None, 'goc': m.goc(first),
                    'kind': 'Nhân vật' if k == 'c' else ETYPES.get(k, k), 'url': link_of(id_)[0]})
    return out


def _picks(pick, ok):
    """Lọc danh sách id đã chọn: bỏ trùng, bỏ id không hợp lệ/sau mốc, tối đa 60."""
    out = []
    for x in pick:
        if x not in out and ok(x):
            out.append(x)
    return out[:60]


CHAR_GROUPS = [('arc', 'Arc'), ('toc', 'Chủng tộc'), ('gioitinh', 'Giới tính'), ('tinhtrang', 'Còn sống / Đã mất')]
_HUMAN = {'người', 'nhân tộc', 'nhân loại', 'loài người', 'con người'}


def _race_label(r):
    r = (r or '').strip()
    if not r:
        return 'Chưa rõ'
    return 'Nhân tộc' if r.lower() in _HUMAN else r[:1].upper() + r[1:]


def characters_list(L, text='', pick=(), group='', sort='', only=None):
    m = meta()
    pick = _picks(pick, lambda x: x in m.named and (m.named[x]['first_ro'] or 0) <= L)
    rows = [m.named[x] for x in pick] if pick else [c for c in m.named.values() if (c['first_ro'] or 0) <= L]
    if pick:
        text = ''
    if text:
        f = fold(text)
        ids = {n[2] for n in m.names if n[3] == 'c' and f in n[0] and (n[4] or 0) <= L}
        rows = [c for c in rows if c['id'] in ids]
    group = group if group in dict(CHAR_GROUPS) else CHAR_GROUPS[0][0]
    sort = sort if sort in dict(ENT_SORTS) else ENT_SORTS[0][0]
    dead = lambda c: bool(c['death_ro'] and c['death_ro'] <= L)
    races = Counter(_race_label(c['race']) for c in rows)
    top_r = [r for r, _ in races.most_common() if r not in ('Chưa rõ',)][:12]

    def gkey(c):
        if group == 'arc':
            a = m.arc_of_goc(m.goc(c['first_ro']) or 1)
            return a['ord'], a['name']
        if group == 'toc':
            r = _race_label(c['race'])
            return (top_r.index(r), r) if r in top_r else (98 if r != 'Chưa rõ' else 99, 'Khác' if r != 'Chưa rõ' else r)
        if group == 'gioitinh':
            g = (c['gender'] or '').strip().lower()
            return {'nam': (0, 'Nam'), 'nữ': (1, 'Nữ')}.get(g, (2, 'Chưa rõ'))
        return (1, 'Đã mất') if dead(c) else (0, 'Còn sống')

    sk = {'nhac': lambda c: -(c['n_mentions'] or 0), 'som': lambda c: c['first_ro'] or 0,
          'ten': lambda c: fold(m.cname(c['id'], L))}[sort]
    keyed = [((0, ''), c) for c in rows] if pick else sorted(((gkey(c), c) for c in rows),
                                                             key=lambda x: (x[0][0], x[0][1], sk(x[1])))
    build = lambda c: dict(c, name=m.cname(c['id'], L), goc=m.goc(c['first_ro']), dead=dead(c), hinh=hinh(c['id'], L))
    if only is not None:
        return _groups(keyed, None, build, only)
    if pick:
        groups = [{'label': '', 'n': len(keyed), 'rows': [build(c) for _, c in keyed]}]
    else:
        groups = _groups(keyed, lambda c: c['n_mentions'] or 0, build)
    return {'groups': groups, 'total': len(keyed),
            'group': group, 'gopts': CHAR_GROUPS, 'sort': sort, 'sorts': ENT_SORTS,
            'picked': [{'id': x, 'name': m.cname(x, L), 'url': f'/nhan-vat/{x}'} for x in pick]}


def _tl_details(ids, L):
    """Dữ liệu tooltip dòng thời gian cho các nhân vật trên trang (tới L): sự kiện [goc, tên], thế lực và
    nơi ở [goc, giá trị] (bỏ trùng liền kề)."""
    if not ids:
        return {}
    m, ph = meta(), ','.join('?' * len(ids))
    out = {c: {'ev': [], 'aff': [], 'loc': []} for c in ids}
    for r in q(f"""SELECT p.ref_id id, coalesce(e.group_id, e.id) g, min(e.start_ro) ro, min(e.name) name
                   FROM event_participants p JOIN events e ON e.id = p.event_id
                   WHERE p.ref_id IN ({ph}) AND e.start_ro<=? GROUP BY p.ref_id, g ORDER BY ro""", *ids, L):
        ev = out[r['id']]['ev']
        if len(ev) < 160:
            ev.append([m.goc(r['ro']), r['name']])
    for r in q(f"""SELECT entity_id id, attribute a, ro, new_value v FROM state_changes
                   WHERE entity_id IN ({ph}) AND attribute IN ('affiliation', 'location') AND ro<=?
                   ORDER BY ro, id""", *ids, L):
        k = 'aff' if r['a'] == 'affiliation' else 'loc'
        lst, v = out[r['id']][k], (r['v'] or '').strip()
        if v and (not lst or lst[-1][1] != v):
            lst.append([m.goc(r['ro']), v[:80]])
    return out


def timeline(L, N, text='', page=1, sort='nhac', show='', size=40, pick=()):
    m = meta()
    pick = _picks(pick, lambda x: x in m.named and (m.named[x]['first_ro'] or 0) <= L)
    if pick:
        text, show, page, size = '', '', 1, 60
        rows = [m.named[x] for x in pick]
    else:
        rows = [c for c in m.named.values() if (c['first_ro'] or 0) <= L]
    if text:
        f = fold(text)
        ids = {n[2] for n in m.names if n[3] == 'c' and f in n[0]}
        rows = [c for c in rows if c['id'] in ids]
    dead = lambda c: bool(c['death_ro'] and c['death_ro'] <= L)
    if show == 'song':
        rows = [c for c in rows if not dead(c)]
    elif show == 'mat':
        rows = [c for c in rows if dead(c)]
    if sort == 'som':
        rows.sort(key=lambda c: (c['first_ro'] or 0, -(c['n_mentions'] or 0)))
    else:
        rows.sort(key=lambda c: -(c['n_mentions'] or 0))
    total = len(rows)
    rows = rows[(page - 1) * size: page * size]
    last = _tl_last([c['id'] for c in rows], L)
    det = _tl_details([c['id'] for c in rows], L)
    out = []
    for c in rows:
        a = m.goc(c['first_ro']) or 1
        d = m.goc(c['death_ro']) if dead(c) else None
        b = max(a, d or m.goc(max(last.get(c['id'], 0), c['first_ro'] or 0)) or a)
        b = min(b, N)
        segs = _tl_realms(c['id'], L, a, b)
        dt = det.get(c['id'], {})
        nm = m.cname(c['id'], L)
        out.append(dict(c, name=nm, goc=a, a=a, b=b, dead=d, segs=segs,
                        ups=[s['a'] for p, s in zip(segs, segs[1:]) if p['name'] != 'Chưa rõ'],
                        tip={'n': nm, 'a': a, 'b': b, 'd': d, 'g': c['gender'] or '', 'r': c['race'] or '',
                             'note': c['death_note'] if d else '',
                             's': [[x['name'], x['a'], x['b']] for x in segs],
                             'ev': dt.get('ev', []), 'aff': dt.get('aff', []), 'loc': dt.get('loc', [])}))
    regions = [r for r in journey(N)['regions'] if r['b'] >= r['a']]
    arcs = [{'name': x['name'], 'a': x['goc_start'], 'b': min(x['goc_end'], N)}
            for x in meta().arcs if x['goc_start'] <= N]                     # dải nền = arc (cắt tại N)
    step = next((s for s in (10, 20, 25, 50, 100, 200, 250, 500, 1000) if N / s <= 12), 1000)
    ticks = [1] + list(range(step, N - step // 3, step)) + [N]        # ~10-12 vạch số chương gốc
    return {'rows': out, 'tips': {c['id']: c.pop('tip') for c in out},
            'total': total, 'pages': max(1, -(-total // size)), 'regions': regions, 'arcs': arcs, 'ticks': ticks,
            'sorts': TL_SORTS, 'shows': TL_SHOWS, 'sort': sort if sort in TL_SORTS else 'nhac',
            'show': None if pick else (show if show in TL_SHOWS else ''),
            'picked': [{'id': x, 'name': m.cname(x, L)} for x in pick]}


def character(cid, L, ev_page=1):
    m = meta()
    c = m.named.get(cid)
    if not c:
        return None
    if (c['first_ro'] or 0) > L:
        return {'locked': True, 'name': m.cname(cid, L), 'goc': m.goc(c['first_ro'])}
    c = dict(c, name=m.cname(cid, L))
    aliases = m.caliases(cid, L, c['name'])
    profs = q("SELECT ro, description, appearance, personality, origin, age_note, identity_hints FROM character_profiles "
              "WHERE char_id=? AND ro<=? ORDER BY ro, batch", cid, L)
    latest = {}
    for p in profs:                         # gộp: trường nào có giá trị mới nhất thì lấy
        for k in ('description', 'appearance', 'personality', 'origin', 'age_note'):
            if p[k]:
                latest[k] = p[k]
    hints = []
    for p in profs:
        for h in json.loads(p['identity_hints'] or '[]'):
            if h not in hints:
                hints.append(h)
    history = dedupe([{'goc': m.goc(p['ro']), 'text': p['description']} for p in profs if p['description']],
                     lambda x: x['text'])
    def states(attr):
        return [{'goc': m.goc(r['ro']), 'value': r['new_value'], 'url': link_of(r['value_id'])[0] if r['value_id'] else None}
                for r in q("SELECT ro, new_value, value_id FROM state_changes WHERE entity_id=? AND attribute=? "
                           "AND ro<=? ORDER BY ro, id", cid, attr, L)]
    aff, loc, status = states('affiliation'), states('location'), states('status')
    items = []
    for r in q("SELECT entity_id, min(ro) ro FROM state_changes WHERE value_id=? AND attribute='owner' AND ro<=? "
               "AND entity_id IS NOT NULL GROUP BY entity_id ORDER BY ro", cid, L):
        url, name = link_of(r['entity_id'])
        if url:
            items.append({'url': url, 'name': name, 'goc': m.goc(r['ro']),
                          'etype': ETYPES.get(m.entities.get(r['entity_id'], ('', ''))[1], '')})
    size = 30
    evs = q("""SELECT e.id, e.name, e.type, e.start_ro, e.outcome, e.location, e.location_id, p.role,
                      coalesce(e.group_id, e.id) g
               FROM event_participants p JOIN events e ON e.id = p.event_id
               WHERE p.ref_id=? AND e.start_ro<=? GROUP BY g ORDER BY e.start_ro DESC, e.id DESC""", cid, L)
    ev_total = len(evs)
    evs = evs[(ev_page - 1) * size: ev_page * size]
    dead = c['death_ro'] and c['death_ro'] <= L
    return {
        'c': c, 'hinh': hinh(cid, L), 'aliases': aliases, 'first_goc': m.goc(c['first_ro']), 'profile': latest, 'hints': hints[:12],
        'looks': looks(cid, L), 'tf': transforms(cid, L), 'life': life(cid, L),
        'history': history, 'realms': realm_runs(cid, L), 'aff': aff, 'loc': loc[-1] if loc else None,
        'status': status[-6:], 'items': items, 'rels': relations_of(cid, L),
        'events': [dict(e, goc=m.goc(e['start_ro']), loc_url=link_of(e['location_id'])[0] if e['location_id'] else None)
                   for e in evs],
        'ev_page': ev_page, 'ev_pages': max(1, -(-ev_total // size)), 'ev_total': ev_total,
        'death': {'goc': m.goc(c['death_ro']), 'note': death_detail(c['death_note']), 'low': c['death_low']} if dead else None,
    }


# ---------------------------------------------------------------- thực thể

# ---------------------------------------------------------------- phân loại (B11, bảng entity_class)

LINEAGES = ['Nhân', 'Ma', 'Yêu', 'Phật', 'Tiên', 'Quỷ', 'Chân linh', 'Dị tộc']
WORLD_ORDER = ['Nhân giới', 'Linh giới', 'Ma giới', 'Minh giới', 'Tiên giới']
TIER_NAMES = {1: 'Pháp khí', 2: 'Pháp bảo', 3: 'Cổ bảo', 4: 'Phỏng chế linh bảo', 5: 'Linh bảo',
              6: 'Thông thiên linh bảo', 7: 'Huyền thiên chi bảo', 8: 'Tiên khí', 9: 'Hỗn độn chí bảo'}
CKINDS = ['yêu thú', 'ma thú', 'linh thú', 'linh trùng', 'chân linh', 'quỷ/thi', 'khôi lỗi', 'khí linh', 'khác']
CLS_ETYPES = ('item', 'technique', 'creature')
# tham số URL -> (khoá nhãn, hàm đọc giá trị từ chuỗi)
CLS_FILTERS = {'he': 'lineage', 'gioi': 'world', 'pham': 'tier', 'nhom': 'ckind'}


@functools.lru_cache(maxsize=1)
def _cls_all():
    try:
        return {r['entity_id']: dict(r) for r in q("SELECT * FROM entity_class")}
    except sqlite3.OperationalError:                            # DB chưa chạy B11
        return {}


def cls_of(eid, L):
    """Nhãn phân loại đã lộ tới read_order L: {lineage, world, tier, tier_name, grade_sub, natal, ckind, low}.
    Mỗi trục có mốc lộ riêng (B11: *_ro) để không lộ trước (vd 'bình nhỏ thần bí' = Hỗn độn chí bảo)."""
    r = _cls_all().get(eid)
    if not r:
        return None
    ok = lambda k: r[k + '_ro'] is not None and r[k + '_ro'] <= L
    out = {'lineage': r['lineage'] if r['lineage'] and ok('lineage') else None,
           'world': r['world'] if r['world'] and ok('world') else None,
           'tier': r['tier'] if r['tier'] and ok('tier') else None,
           'ckind': r['ckind'] if r['ckind'] and r['ckind'] != 'khác' else None,
           'low': r['conf'] == 'low'}
    out['tier_name'] = TIER_NAMES.get(out['tier'])
    out['grade_sub'] = r['grade_sub'] if out['tier'] in (1, 2) else None
    out['natal'] = bool(r['natal']) and bool(out['tier'])
    return out if any(out[k] for k in ('lineage', 'world', 'tier', 'ckind')) else None


def _cls_match(c, flt):
    for k, v in flt.items():
        if not v:
            continue
        if not c or str(c.get(k) or '') != str(v):
            return False
    return True


def cls_filters(he='', gioi='', pham='', nhom=''):
    """Chuẩn hoá tham số lọc phân loại từ URL (giá trị lạ -> bỏ)."""
    return {'lineage': he if he in LINEAGES else '', 'world': gioi if gioi in WORLD_ORDER else '',
            'tier': int(pham) if pham.isdigit() and int(pham) in TIER_NAMES else '',
            'ckind': nhom if nhom in CKINDS else ''}


# Nhóm danh sách thực thể theo loại: (khoá URL, nhãn) — khoá đầu là mặc định
ENT_GROUPS = {
    'item': [('arc', 'Arc'), ('loai', 'Loại'), ('pham', 'Phẩm cấp'), ('he', 'Hệ'), ('gioi', 'Giới')],
    'technique': [('arc', 'Arc'), ('loai', 'Loại'), ('he', 'Hệ'), ('gioi', 'Giới')],
    'creature': [('arc', 'Arc'), ('nhom', 'Nhóm'), ('he', 'Hệ'), ('gioi', 'Giới')],
    'location': [('arc', 'Arc'), ('loai', 'Loại'), ('gioi', 'Giới')],
    'faction': [('arc', 'Arc'), ('loai', 'Loại')],
    '': [('arc', 'Arc'), ('loai', 'Loại')],
}
ENT_SORTS = [('nhac', 'Nhắc nhiều'), ('som', 'Xuất hiện sớm'), ('ten', 'Tên A–Z')]
_ent_meta = None


def _ent_extra():
    """id -> (n_batches, type, world) và top loại mỗi etype (để gom 'Khác')."""
    global _ent_meta
    if _ent_meta is None:
        rows = {r['id']: (r['n_batches'] or 0, r['type'] or '', r['world'] or '', r['etype'])
                for r in q("SELECT id, n_batches, type, world, etype FROM entities")}
        top = {}
        for et in ETYPES:
            cnt = Counter((v[1] or '').strip().lower() for v in rows.values() if v[3] == et)
            top[et] = [t for t, _ in cnt.most_common(15) if t and t != 'khác'][:14]
        _ent_meta = (rows, top)
    return _ent_meta


GROUP_PREVIEW = 32        # số mục nổi bật gửi sẵn mỗi nhóm (JS hiện 4 hàng theo số cột thật, phần còn lại tải khi mở rộng)


def _groups(keyed, weight, build, only=None):
    """keyed = [((thứ tự, nhãn), obj)] đã sắp theo nhóm rồi theo kiểu sắp xếp đang chọn.
    -> [{label, n, rows}] — rows = GROUP_PREVIEW mục nặng nhất (weight lớn nhất) của nhóm;
    only = nhãn: trả toàn bộ mục của đúng nhóm đó (theo thứ tự sắp xếp), dùng khi mở rộng."""
    groups = {}
    for (_o, label), obj in keyed:
        groups.setdefault(label, []).append(obj)
    if only is not None:
        return [build(o) for o in groups.get(only, [])]
    return [{'label': lbl, 'n': len(objs), 'rows': [build(o) for o in sorted(objs, key=weight, reverse=True)[:GROUP_PREVIEW]]}
            for lbl, objs in groups.items()]


def entities_list(L, etype='', text='', pick=(), flt=None, group='', sort='', only=None):
    m = meta()
    pick = _picks(pick, lambda x: x in m.entities and (m.entities[x][2] or 0) <= L)
    if pick:
        rows, text = [(x, m.entities[x]) for x in pick], ''
    else:
        rows = [(eid, e) for eid, e in m.entities.items()
                if eid not in m.hidden and (e[2] or 0) <= L and (not etype or e[1] == etype)]
    if text:
        f = fold(text)
        ids = {n[2] for n in m.names if n[3] != 'c' and f in n[0] and (n[4] or 0) <= L}
        rows = [r for r in rows if r[0] in ids]
    ex, top = _ent_extra()
    nb = {k: (v[0], v[1]) for k, v in ex.items()}
    # phân loại: đếm theo từng trục trên tập đã lọc ở các trục KHÁC (chọn một trục không làm mất lựa chọn của nó)
    flt = {k: v for k, v in (flt or {}).items() if v}
    facets = {}
    if not pick and etype in CLS_ETYPES:                        # bộ lọc phân loại chỉ ở đúng tab của nó
        cls = {eid: cls_of(eid, L) for eid, e in rows if e[1] in CLS_ETYPES}
        for k in ('lineage', 'world', 'tier', 'ckind'):
            if k == 'tier' and etype != 'item' or k == 'ckind' and etype != 'creature':
                continue
            others = {kk: vv for kk, vv in flt.items() if kk != k}
            cnt = Counter(c[k] for eid, c in cls.items() if c and c.get(k) and _cls_match(c, others))
            facets[k] = cnt
        if flt:
            rows = [r for r in rows if _cls_match(cls.get(r[0]), flt)]
    # nhóm + sắp xếp (không áp khi xem các mục đã chọn)
    gopts = ENT_GROUPS.get(etype, ENT_GROUPS[''])
    group = group if group in dict(gopts) else gopts[0][0]
    sort = sort if sort in dict(ENT_SORTS) else ENT_SORTS[0][0]
    tops = top.get(etype) or []

    def gkey(eid, e):
        """(thứ tự nhóm, nhãn nhóm)"""
        if group == 'arc':
            a = m.arc_of_goc(m.goc(e[2]) or 1)
            return a['ord'], a['name']
        if group == 'loai':
            t = (ex[eid][1] or '').strip().lower()
            if etype and t in tops:
                return tops.index(t), t[:1].upper() + t[1:]
            if not etype:
                return list(ETYPES).index(e[1]), ETYPES.get(e[1], e[1])
            return 99, 'Khác'
        c = cls_of(eid, L) if e[1] in CLS_ETYPES else None
        if group == 'pham':
            t = c and c.get('tier')
            return (t, TIER_NAMES[t]) if t else (99, 'Chưa rõ phẩm cấp')
        if group == 'nhom':
            v = c and c.get('ckind')
            return (CKINDS.index(v), v[:1].upper() + v[1:]) if v else (99, 'Khác')
        if group == 'he':
            v = c and c.get('lineage')
            return (LINEAGES.index(v), v) if v else (99, 'Không rõ hệ / trung tính')
        if group == 'gioi':
            v = (c and c.get('world')) or (ex[eid][2] if e[1] == 'location' else '')
            return (WORLD_ORDER.index(v), v) if v in WORLD_ORDER else (99, 'Chưa rõ giới')
        return 0, ''

    sk = {'nhac': lambda r: -nb[r[0]][0], 'som': lambda r: r[1][2] or 0, 'ten': lambda r: fold(r[1][0])}[sort]
    if pick:
        keyed = [((0, ''), r) for r in rows]
    else:
        keyed = sorted(((gkey(eid, e), (eid, e)) for eid, e in rows), key=lambda x: (x[0][0], x[0][1], sk(x[1])))
    row = lambda eid, e: {'id': eid, 'name': e[0], 'etype': ETYPES.get(e[1], e[1]), 'type': nb[eid][1],
                          'goc': m.goc(e[2]), 'cls': cls_of(eid, L) if e[1] in CLS_ETYPES else None, 'hinh': hinh_vat(eid, L)}
    build = lambda r: row(*r)
    if only is not None:
        return _groups(keyed, None, build, only)
    if pick:
        groups = [{'label': '', 'n': len(keyed), 'rows': [build(r) for _, r in keyed]}]
    else:
        groups = _groups(keyed, lambda r: nb[r[0]][0], build)
    return {'groups': groups, 'total': len(keyed),
            'group': group, 'gopts': gopts, 'sort': sort, 'sorts': ENT_SORTS,
            'facets': {
                'lineage': [(v, facets['lineage'][v]) for v in LINEAGES if facets.get('lineage', {}).get(v)],
                'world': [(v, facets['world'][v]) for v in WORLD_ORDER if facets.get('world', {}).get(v)],
                'tier': [(t, TIER_NAMES[t], facets['tier'][t]) for t in TIER_NAMES if facets.get('tier', {}).get(t)],
                'ckind': [(v, facets['ckind'][v]) for v in CKINDS if v != 'khác' and facets.get('ckind', {}).get(v)],
            },
            'picked': [{'id': x, 'name': m.entities[x][0], 'url': f'/thuc-the/{x}'} for x in pick]}


_loc_fold = None


def loc_by_name(text):
    """Tên địa điểm dạng chữ -> id địa danh nếu khớp đúng một tên/tên gọi khác (gấp dấu); chọn mục nặng nhất."""
    global _loc_fold
    if _loc_fold is None:
        best = {}
        for fn, name, id_, k, first, w in meta().names:
            if k == 'location' and (fn not in best or w > best[fn][1]):
                best[fn] = (id_, w)
        _loc_fold = {k: v[0] for k, v in best.items()}
    return _loc_fold.get(fold((text or '').strip()))


def places_of(eid, L, first_ro=None):
    """Nơi xuất hiện gọn của một thực thể (không phải địa danh), tới L:
    - first: nơi của ghi chép sớm nhất (sự kiện có tham gia hoặc ghi chép vị trí);
    - homes: địa danh thật (khớp trang địa danh) nó ở khi KHÔNG có chủ — có chủ thì nó đi theo chủ, không liệt kê;
    - owners: các đoạn đi theo chủ [{name, url, a}] (ghi chép owner; 'tự do' kết thúc đoạn).
    Kèm danh sách sự kiện có mặt."""
    m = meta()
    recs, evs = [], []                      # (ro, value_id, chữ)

    for r in q("""SELECT e.name, e.outcome, e.location, e.location_id, min(e.start_ro) ro, p.role,
                         coalesce(e.group_id, e.id) g
                  FROM event_participants p JOIN events e ON e.id = p.event_id
                  WHERE p.ref_id=? AND e.start_ro<=? GROUP BY g ORDER BY ro""", eid, L):
        if r['location_id'] or r['location']:
            recs.append((r['ro'], r['location_id'], r['location']))
        url = f'/thuc-the/{r["location_id"]}' if r['location_id'] in m.entities and (m.entities[r['location_id']][2] or 0) <= L else None
        evs.append({'goc': m.goc(r['ro']), 'name': r['name'], 'outcome': r['outcome'], 'role': r['role'],
                    'place': r['location'] or (m.entities[r['location_id']][0] if url else None), 'place_url': url})
    for r in q("SELECT ro, new_value, value_id FROM state_changes WHERE entity_id=? AND attribute='location' AND ro<=? "
               "ORDER BY ro, id", eid, L):
        recs.append((r['ro'], r['value_id'], r['new_value']))
    recs.sort(key=lambda x: x[0])

    def loc_id(vid, text):
        """id địa danh đã xuất hiện (khớp value_id hoặc tên), không thì None."""
        lid = vid if vid in m.entities and m.entities[vid][1] == 'location' else loc_by_name(text)
        return lid if lid and (m.entities[lid][2] or 0) <= L else None

    # đoạn đi theo chủ
    owners, spans = [], []
    for r in q("SELECT ro, new_value, value_id FROM state_changes WHERE entity_id=? AND attribute='owner' AND ro<=? "
               "ORDER BY ro, id", eid, L):
        vid, text = r['value_id'], (r['new_value'] or '').strip()
        if not vid:
            if 'tu do' in fold(text) and owners and owners[-1]['id']:
                owners.append({'id': None, 'name': 'Tự do', 'url': None, 'a': m.goc(r['ro']), 'ro': r['ro']})
            continue
        if owners and owners[-1]['id'] == vid:
            continue
        if vid in m.named:
            name = m.cname(vid, L)
            url = f'/nhan-vat/{vid}' if (m.named[vid]['first_ro'] or 0) <= L else None
        elif vid in m.entities:
            name, url = m.entities[vid][0], (f'/thuc-the/{vid}' if (m.entities[vid][2] or 0) <= L else None)
        else:
            name, url = re.sub(r'\s*\(.*?\)\s*$', '', text) or text, None      # không có trang: dùng chữ trong ghi chép
        owners.append({'id': vid, 'name': name or text, 'url': url, 'a': m.goc(r['ro']), 'ro': r['ro']})
    for i, o in enumerate(owners):
        if o['id']:
            spans.append((o['ro'], owners[i + 1]['ro'] if i + 1 < len(owners) and not owners[i + 1]['id'] else None))
    owned = lambda ro: any(a <= ro and (b is None or ro < b) for a, b in spans)

    # lần đầu: luôn là chương xuất hiện đầu tiên; kèm nơi nếu ghi chép nơi sớm nhất nằm trong 10 chương từ đó
    g0 = m.goc(first_ro) if first_ro else (m.goc(recs[0][0]) if recs else None)
    first = {'goc': g0, 'name': None, 'url': None} if g0 else None
    if recs and first and m.goc(recs[0][0]) - g0 <= 10:
        ro, vid, text = recs[0]
        lid = loc_id(vid, text)
        first.update(name=m.entities[lid][0] if lid else (text or '').strip(), url=f'/thuc-the/{lid}' if lid else None)
    homes = {}
    for ro, vid, text in recs:
        lid = loc_id(vid, text)
        if not lid or owned(ro) or not m.entities[lid][0][:1].isupper():   # bỏ tên chung (viết thường: mật thất, đại điện…)
            continue
        g = m.goc(ro)
        h = homes.setdefault(lid, {'name': m.entities[lid][0], 'url': f'/thuc-the/{lid}', 'a': g, 'b': g, 'n': 0})
        h['b'], h['n'] = g, h['n'] + 1
    homes = [h for h in sorted(homes.values(), key=lambda h: h['a'])
             if not (first and first['url'] and h['url'] == first['url'] and h['n'] == 1)]
    return {'first': first, 'homes': homes, 'owners': owners}, evs[::-1][:80]


LOOK_ETYPES = ('item', 'creature')      # thực thể có "Ngoại hình" (vật thể, sinh vật)


def entity(eid, L):
    m = meta()
    e = one("SELECT * FROM entities WHERE id=?", eid)
    if not e:
        return None
    if (e['first_ro'] or 0) > L:
        return {'locked': True, 'name': e['name'], 'goc': m.goc(e['first_ro'])}
    aliases = [r['name'] for r in q("SELECT name FROM entity_names WHERE entity_id=? AND name<>?", eid, e['name'])
               if m.name_first.get((eid, r['name']), 0) <= L]
    chain, p = [], e['parent_id']
    while p and p in m.entities and len(chain) < 8:
        chain.insert(0, {'url': f'/thuc-the/{p}', 'name': m.entities[p][0]})
        r = one("SELECT parent_id FROM entities WHERE id=?", p)
        p = r['parent_id'] if r else None
    children = [{'url': f'/thuc-the/{r["id"]}', 'name': r['name'], 'type': r['type']}
                for r in q("SELECT id, name, type FROM entities WHERE parent_id=? AND first_ro<=? ORDER BY n_batches DESC "
                           "LIMIT 120", eid, L)]
    extra = defaultdict(list)
    try:
        xro = json.loads(e['extra_ro'] or '{}') if 'extra_ro' in e.keys() else {}
    except ValueError:
        xro = {}
    for part in (e['extra'] or '').split('|'):
        if (xro.get(part) or 0) > L:                        # ghi chú (phẩm cấp, chủ…) lộ ở chương sau
            continue
        if ':' in part:
            k, v = part.split(':', 1)
            if v and v not in extra[EXTRA_KEYS.get(k, k)]:
                extra[EXTRA_KEYS.get(k, k)].append(v)
    hist = [{'goc': m.goc(r['ro']), 'attr': ATTRS.get(r['attribute'], r['attribute']), 'value': r['new_value'],
             'url': link_of(r['value_id'])[0] if r['value_id'] else None}
            for r in q("SELECT ro, attribute, new_value, value_id FROM state_changes WHERE entity_id=? AND ro<=? "
                       "ORDER BY ro DESC, id DESC LIMIT 150", eid, L)]
    evs = [dict(r, goc=m.goc(r['start_ro'])) for r in q(
        "SELECT id, name, type, start_ro, outcome, coalesce(group_id, id) g FROM events WHERE location_id=? "
        "AND start_ro<=? GROUP BY g ORDER BY start_ro DESC LIMIT 60", eid, L)]
    n_owner = one("SELECT count(*) n FROM state_changes WHERE entity_id=? AND attribute='owner' AND ro<=?", eid, L)['n'] \
        if 'heirloom' in (e['flags'] or '') else 0          # chỉ vật truyền thừa (cờ heirloom) mới có nút xem chuỗi
    places, present = places_of(eid, L, e['first_ro']) if e['etype'] != 'location' else ({}, [])
    return {'e': dict(e), 'hinh': hinh_vat(eid, L), 'etype': ETYPES.get(e['etype'], e['etype']), 'aliases': aliases, 'chain': chain, 'n_owner': n_owner,
            'children': children, 'extra': dict(extra), 'hist': hist, 'events': evs, 'rels': relations_of(eid, L),
            'first_goc': m.goc(e['first_ro']), 'places': places, 'present': present,
            'looks': looks(eid, L) if e['etype'] in LOOK_ETYPES else None, 'cls': cls_of(eid, L),
            'tf': transforms(eid, L) if e['etype'] in ('item', 'creature') else None,
            'life': life(eid, L) if e['etype'] in ('item', 'creature') else None}


# ---------------------------------------------------------------- arc, chương

# ---------------------------------------------------------------- truyền thừa (chuỗi đổi chủ)

_TEMP = re.compile(r'\b(tam|muon|giu ho|thue|xem)\b')


def _temp(value):
    """Giữ tạm, không phải đổi chủ: ghi chú trong ngoặc có 'tạm', 'mượn', 'giữ hộ', 'thuê', 'xem'."""
    return any(_TEMP.search(p) for p in re.findall(r'\(([^)]*)\)?', fold(value or '')))


_DEAD_LEAD = re.compile(r'^\s*(đã\s+)?(chết|tử vong)(\s+hoàn toàn)?\s*[,:;.\-–]?\s*', re.I)


@functools.lru_cache(maxsize=1)
def char_redirects():
    """id nhân vật đã gộp -> id hiện tại (bảng char_redirect, B9 nạp từ data/pha2/char_redirects.json)."""
    try:
        return {r['old_id']: r['new_id'] for r in q("SELECT old_id, new_id FROM char_redirect")}
    except sqlite3.OperationalError:                            # DB cũ chưa có bảng (B9)
        return {}


@functools.lru_cache(maxsize=1)
def ent_redirects():
    """id thực thể đã gộp -> id hiện tại (bảng ent_redirect, B9 nạp từ data/pha2/ent_redirects.json)."""
    try:
        return {r['old_id']: r['new_id'] for r in q("SELECT old_id, new_id FROM ent_redirect")}
    except sqlite3.OperationalError:
        return {}


def death_detail(note):
    """Bỏ chữ 'chết'/'tử vong' ở đầu ghi chú (nhãn đã là 'Đã chết'): 'chết, Nguyên Anh bị nuốt' -> 'Nguyên Anh bị nuốt'."""
    x = _DEAD_LEAD.sub('', note or '').strip()
    if x.startswith('(') and x.endswith(')'):
        x = x[1:-1].strip()
    return x


def owner_id(name):
    """Tra tên chủ sở hữu (văn bản tự do) ra id: bỏ ghi chú trong ngoặc, khớp đúng tên; không được thì
    tên nhân vật đứng đầu cụm ('Hàn Lập nhận lại'). Không tra được -> None (hiển thị '?')."""
    m = meta()
    x = fold(name or '')
    core = re.sub(r'\s+', ' ', re.sub(r'\([^)]*\)?', '', x)).strip()
    for k in (core, x):
        if k in m.owner_ids:
            return m.owner_ids[k]
    for f in m.owner_prefix:
        if core.startswith(f + ' '):
            return m.owner_ids[f]
    return None


def _same_owner(a, b):
    """Cùng chủ: so tên đã bỏ ghi chú trong ngoặc ('Hàn Lập (mượn)' = 'Hàn Lập', 'X (tạm)' = 'X (tạm xem)')."""
    def core(x):
        x = fold(x or '')
        return re.sub(r'\s+', ' ', re.sub(r'\([^)]*\)?', '', x)).strip() or x
    fa, fb = core(a), core(b)
    return bool(fa and fb) and (fa in fb or fb in fa)


def _disp(name, vid):
    """Tên chủ để hiển thị: không có id mà mô tả dài (> 6 chữ ngoài ngoặc) -> 'danh tính không xác định'."""
    if not vid and len(re.sub(r'\([^)]*\)?', '', name or '').split()) > 6:
        return 'danh tính không xác định'
    return name


def _chain(rows, N):
    """Dải truyền thừa từ các bản ghi owner (đã xếp theo ro): nodes + arrows xen kẽ; nút 'gap' khi chủ cũ trong
    bản ghi sau khác chủ hiện tại (không tự đoán đoạn giữa). Chỉ tính đổi chủ hoàn toàn: bỏ mượn/giữ tạm."""
    m = meta()
    nodes, arrows = [], []

    def node(name, vid, a, gap=False):
        vid = vid or owner_id(name)
        url = link_of(vid)[0] if vid else None
        # chủ không xác định được id: tên gọi thay thế ngắn ('Hắc bào nhân') giữ nguyên; mô tả dài -> 'danh tính không xác định'
        full, name = name, _disp(name, vid)
        nodes.append({'name': name, 'full': full, 'url': url, 'a': a, 'b': None, 'gap': gap, 'hl': vid == HL,
                      'kind': (vid or '')[:1], 'vid': vid})

    temp = []                                                   # người chỉ giữ tạm (mượn, tạm giữ…)
    for r in rows:
        g = m.goc(r['ro'])
        new, vid, old = (r['new_value'] or '').strip(), r['value_id'], (r['old_value'] or '').strip()
        if _temp(new):                                          # mượn / giữ tạm: không phải đổi chủ
            temp.append(new)
            continue
        if old and (_temp(old) or any(_same_owner(old, t) for t in temp)):
            old = ''                                            # trả lại từ người giữ tạm: không tạo nút 'chưa rõ'
        cur = nodes[-1] if nodes else None
        vid = vid or owner_id(new)
        if cur and ((vid and vid == cur.get('vid')) or _same_owner(new, cur['full'])):
            continue                                            # vẫn chủ cũ
        if old and (not cur or not _same_owner(old, cur['full'])):
            if cur:
                cur['b'] = None
                arrows.append({'goc': None, 'act': 'chưa rõ', 'gap': True})
            node(old, None, None, gap=True)
            cur = nodes[-1]
        if cur:
            cur['b'] = g
            arrows.append({'goc': g, 'act': (r['note'] or '').strip(), 'gap': False, 'inferred': r['kind'] == 'inferred',
                           'quote': (r['quote'] or '').strip(), 'from': cur['name'], 'to': _disp(new, vid),
                           'to_url': link_of(vid)[0] if vid else None})
        node(new, vid, g)
    return nodes, arrows


@functools.lru_cache(maxsize=48)
def chain_order(N):
    """Id vật truyền thừa (cờ 'heirloom': độc nhất, đổi tay thật; B9 gắn từ data/pha2/heirlooms.json) có ít nhất 1
    lần đổi chủ hoàn toàn tới chương N, xếp theo số bản ghi đổi chủ."""
    m = meta()
    L = m.limit(N)
    rows = q("""SELECT s.entity_id id, count(*) n FROM state_changes s JOIN entities e ON e.id = s.entity_id
                WHERE s.attribute='owner' AND s.ro<=? AND e.first_ro<=? AND coalesce(e.flags,'') LIKE '%heirloom%'
                GROUP BY s.entity_id HAVING n >= 1 ORDER BY n DESC, e.n_batches DESC""", L, L)
    out = []
    for r in rows:
        if r['id'] not in m.entities:
            continue
        recs = q("SELECT ro, old_value, new_value, value_id, kind, note, quote FROM state_changes "
                 "WHERE entity_id=? AND attribute='owner' AND ro<=? ORDER BY ro, id", r['id'], L)
        if any(not a['gap'] for a in _chain(recs, N)[1]):     # có ít nhất 1 lần đổi chủ hoàn toàn
            out.append(r['id'])
    return tuple(out)


@functools.lru_cache(maxsize=48)
def chain_ids(N):
    return frozenset(chain_order(N))


def chains(N, text='', etype='', page=1, size=12, only='', pick=()):
    m = meta()
    L = m.limit(N)
    ids = list(chain_order(N))
    pick = _picks(pick, lambda x: x in chain_ids(N))
    if pick:
        ids, text, etype, page, only, size = list(pick), '', '', 1, '', 60
    if etype:
        ids = [i for i in ids if m.entities[i][1] == etype]
    if text:
        f = fold(text)
        hit = {n[2] for n in m.names if n[3] != 'c' and f in n[0] and (n[4] or 0) <= L}
        ids = [i for i in ids if i in hit]
    if only and only in m.entities and (m.entities[only][2] or 0) <= L:
        ids = [only] + [i for i in ids if i != only]
    total = len(ids)
    ids = ids[(page - 1) * size: page * size]
    out = []
    for i in ids:
        recs = q("SELECT ro, old_value, new_value, value_id, kind, note, quote FROM state_changes "
                 "WHERE entity_id=? AND attribute='owner' AND ro<=? ORDER BY ro, id", i, L)
        nodes, arrows = _chain(recs, N)
        if not any(not a['gap'] for a in arrows):
            continue
        e = one("SELECT name, etype, type FROM entities WHERE id=?", i)
        out.append({'id': i, 'name': e['name'], 'etype': e['etype'], 'type': e['type'] or ETYPES.get(e['etype'], ''),
                    'moves': sum(1 for a in arrows if not a['gap']), 'nodes': nodes, 'arrows': arrows})
    return {'items': out, 'total': total, 'pages': max(1, -(-total // size)),
            'picked': [{'id': x, 'name': m.entities[x][0], 'url': f'/thuc-the/{x}'} for x in pick],
            'etypes': {k: v for k, v in ETYPES.items() if k in ('item', 'technique', 'creature')}}


# ---------------------------------------------------------------- thang cảnh giới

LADDER = [  # (id bậc, tên, giới, các realm_id gộp vào bậc) — từ thấp lên cao
    ('pham', 'Phàm nhân', 'Phàm nhân', ('pham',)),
    ('luyen_khi', 'Luyện Khí', 'Nhân giới', ('luyen_khi',)),
    ('truc_co', 'Trúc Cơ', 'Nhân giới', ('truc_co',)),
    ('ket_dan', 'Kết Đan', 'Nhân giới', ('ket_dan',)),
    ('nguyen_anh', 'Nguyên Anh', 'Nhân giới', ('nguyen_anh',)),
    ('hoa_than', 'Hóa Thần', 'Nhân giới', ('hoa_than',)),
    ('luyen_hu', 'Luyện Hư', 'Linh giới', ('luyen_hu',)),
    ('hop_the', 'Hợp Thể', 'Linh giới', ('hop_the',)),
    ('dai_thua', 'Đại Thừa', 'Linh giới', ('dai_thua', 'do_kiep', 'nguy_tien')),
    ('chan_tien', 'Chân Tiên', 'Tiên giới', ('chan_tien', 'tien_nhan', 'huyen_tien', 'kim_tien', 'thai_at', 'dai_la')),
]
LADDER_WORLDS = [  # (giới, dòng mô tả) — từ cao xuống thấp như mockup
    ('Tiên giới', ['Chân Tiên trở lên']),
    ('Linh giới', ['Trần cao nhất: Đại Thừa', 'Muốn lên nữa phải phi thăng']),
    ('Nhân giới', ['Trần cao nhất: Hóa Thần', 'Luyện Khí là cửa vào tu tiên']),
    ('Phàm nhân', ['Chưa có linh căn được khai mở']),
]
STAGES = {1: 'Sơ kỳ', 2: 'Trung kỳ', 3: 'Hậu kỳ'}


@functools.lru_cache(maxsize=48)
def ladder(N):
    """Các bậc tới chương N. Mỗi nhân vật: bậc cao nhất có ghi chép (ro <= L) và kỳ cao nhất ghi ở từng bậc.
    'reach' của bậc = số người có bậc cao nhất >= bậc đó (đã đạt tới); 'here' = người dừng ở bậc đó."""
    m = meta()
    L = m.limit(N)
    of = {rid: i for i, (_, _, _, ids) in enumerate(LADDER) for rid in ids}
    top, stage, first = {}, defaultdict(dict), {}
    for r in q("SELECT entity_id, realm_id, max(CASE WHEN stage_rank BETWEEN 1 AND 3 THEN stage_rank END) st, min(ro) ro "
               "FROM state_changes WHERE attribute='cultivation' AND reliable=1 AND realm_id IS NOT NULL "
               "AND entity_id LIKE 'c%' AND ro<=? GROUP BY entity_id, realm_id", L):
        i = of.get(r['realm_id'])
        if i is None or r['entity_id'] not in m.named:
            continue
        c = r['entity_id']
        top[c] = max(top.get(c, 0), i)
        if r['st']:
            stage[c][i] = max(stage[c].get(i, 0), r['st'])
        first[i] = min(first.get(i, r['ro']), r['ro'])
    hl = {}
    for x in journey(N)['realms']:                      # mốc Hàn Lập: như trục Hành trình (lũy tiến)
        i = of.get(x['id'])
        if i is not None and i not in hl:
            hl[i] = x['a']
    cur = max(hl) if hl else 0
    rungs = []
    for i, (rid, name, world, ids) in enumerate(LADDER):
        here = [c for c, t in top.items() if t == i]
        rungs.append({'i': i, 'id': rid, 'name': name, 'world': world, 'ids': ids, 'hl': hl.get(i),
                      'first': m.goc(first[i]) if i in first else None,
                      'reach': sum(1 for t in top.values() if t >= i) if i else 0,
                      'here': here, 'above': [c for c, t in top.items() if t > i] if i else [],
                      'seen': i == 0 or i in hl or i in first, 'cur': i == cur})
    top_seen = max((r['i'] for r in rungs if r['seen']), default=0)
    return {'rungs': rungs, 'cur': cur, 'top': top_seen, 'L': L, 'stage': stage}


def ladder_page(N, sel=''):
    m = meta()
    d = ladder(N)
    rungs, L = d['rungs'], d['L']
    pick = next((r for r in rungs if r['id'] == sel and r['seen']), rungs[d['top']])
    i = pick['i']
    nxt = next((r for r in rungs[i + 1:] if r['hl']), None)
    w = lambda c: -(m.named[c]['n_mentions'] or 0)
    groups = []
    if i:
        by = defaultdict(list)
        for c in pick['here']:
            by[d['stage'][c].get(i, 0)].append(c)
        for k, label in ((1, 'Sơ kỳ'), (2, 'Trung kỳ'), (3, 'Hậu kỳ'), (0, 'Không rõ kỳ')):
            ids = sorted(by.get(k, []), key=w)
            groups.append({'label': label, 'n': len(ids), 'ids': ids,
                           'people': [{'id': c, 'name': m.cname(c, L), 'hl': c == HL} for c in ids[:12]]})
        above = sorted(pick['above'], key=w)
        groups.append({'label': 'Đã lên bậc cao hơn', 'n': len(above), 'ids': above, 'above': True,
                       'people': [{'id': c, 'name': m.cname(c, L), 'hl': c == HL} for c in above[:12]]})
    seen = [r for r in rungs if r['seen']]
    k = seen.index(pick)
    worlds = []
    for wn, lines in LADDER_WORLDS:
        rs = [r for r in reversed(rungs) if r['world'] == wn]
        worlds.append({'name': wn, 'lines': lines, 'open': any(r['seen'] for r in rs), 'rungs': rs})
    return {'worlds': worlds, 'sel': pick, 'next_hl': nxt, 'total': len(LADDER), 'groups': groups,
            'n_here': len(pick['here']),
            'prev': seen[k - 1] if k else None, 'next': seen[k + 1] if k + 1 < len(seen) else None}


@functools.lru_cache(maxsize=16)
def arc_toc(aid):
    a = meta().arc_by_id.get(aid)
    if not a:
        return []
    out, seen = [], set()
    for r in q("SELECT goc_est, title FROM chapters WHERE goc_est BETWEEN ? AND ? ORDER BY read_order",
               a['goc_start'], a['goc_end']):
        if r['goc_est'] not in seen:
            seen.add(r['goc_est'])
            out.append([r['goc_est'], (r['title'] or '').strip()])
    return out


def arcs_list(N):
    """Các arc đã bắt đầu tới chương N (arc sau chỉ đếm, không lộ tên)."""
    m = meta()
    rows = []
    for a in m.arcs:
        if a['goc_start'] > N:
            continue
        end = min(a['goc_end'], N)
        rows.append(dict(a, realm=m.realms.get(a['hl_realm'], {}).get('name', ''), end=end,
                         pct=round(100 * (end - a['goc_start'] + 1) / max(1, a['goc_end'] - a['goc_start'] + 1)),
                         now=a['goc_start'] <= N <= a['goc_end']))
    return {'arcs': rows, 'hidden': len(m.arcs) - len(rows)}


def arc(aid, L, N):
    m = meta()
    a = m.arc_by_id.get(aid)
    if not a:
        return None
    if a['goc_start'] > N:
        return {'locked': True, 'name': a['name'], 'goc': a['goc_start']}
    chs = q("""SELECT c.read_order, c.goc_est, c.title, s.summary FROM chapters c
               LEFT JOIN chapter_summaries s ON s.seq = c.seq
               WHERE c.arc_id=? AND c.read_order<=? ORDER BY c.read_order""", aid, L)
    lo = min((c['read_order'] for c in chs), default=0)
    hi = max((c['read_order'] for c in chs), default=0)
    people = []
    for r in q("""SELECT p.ref_id id, count(DISTINCT coalesce(e.group_id, e.id)) n FROM event_participants p
                  JOIN events e ON e.id = p.event_id
                  WHERE e.start_ro BETWEEN ? AND ? AND p.ref_id LIKE 'c%' GROUP BY p.ref_id ORDER BY n DESC LIMIT 60""",
               lo, hi):
        if r['id'] in m.named and len(people) < 30:
            people.append({'url': f'/nhan-vat/{r["id"]}', 'name': m.named[r['id']]['name'], 'n': r['n']})
    i = m.arcs.index(a)
    return {'a': dict(a, realm=m.realms.get(a['hl_realm'], {}).get('name', '')),
            'chapters': [dict(c) for c in chs], 'people': people,
            'prev': m.arcs[i - 1] if i else None,
            'next': m.arcs[i + 1] if i + 1 < len(m.arcs) and m.arcs[i + 1]['goc_start'] <= N else None}


def chapter(goc, L):
    """Trang chương: tóm tắt, sự kiện, nhân vật mới. Không bao giờ trả toàn văn (đọc ở trang ngoài, PNTT_READ_URL)."""
    m = meta()
    g = one("SELECT seq FROM chapter_goc WHERE goc=?", goc)
    if not g:
        return None
    c = one("SELECT seq, read_order, title, label_num, goc_min, goc_max, goc_est, goc_conf, merged, inserted, chars, arc_id "
            "FROM chapters WHERE seq=?", g['seq'])
    if not c:
        return None
    if c['read_order'] > L:
        return {'locked': True, 'name': f'Chương {goc}', 'goc': c['goc_est']}
    s = one("SELECT * FROM chapter_summaries WHERE seq=?", c['seq'])
    ro = c['read_order']
    prev = one("SELECT goc_est FROM chapters WHERE read_order=?", ro - 1)
    nxt = one("SELECT goc_est FROM chapters WHERE read_order=? AND read_order<=?", ro + 1, L)
    events = []
    for e in q("SELECT id, name, type, outcome, location, location_id FROM events WHERE start_ro=? ORDER BY id", ro):
        parts = []
        for p in q("SELECT name, ref_id, role FROM event_participants WHERE event_id=?", e['id']):
            url, name = link_of(p['ref_id'], p['name'])
            parts.append({'url': url if p['ref_id'] and visible(p['ref_id'], L) else None, 'name': name, 'role': p['role']})
        events.append(dict(e, parts=parts, loc_url=link_of(e['location_id'])[0] if e['location_id'] else None))
    new_chars = [{'url': f'/nhan-vat/{x["id"]}', 'name': m.cname(x['id'], L)} for x in m.named.values() if x['first_ro'] == ro]
    return {'c': dict(c), 'summary': s['summary'] if s else '', 'points': json.loads(s['key_points'] or '[]') if s else [],
            'time': s['time_marker'] if s else '', 'arc': m.arc_by_id.get(c['arc_id']),
            'prev': prev['goc_est'] if prev else None, 'next': nxt['goc_est'] if nxt else None,
            'events': events, 'new_chars': new_chars}


# ---------------------------------------------------------------- tìm kiếm

def search(text, L):
    """Tìm theo tên nhân vật / thực thể (gồm tên gọi khác). Không tìm câu chữ trong chương (đã bỏ tìm toàn văn)."""
    m = meta()
    text = (text or '').strip()[:80]
    if not text:
        return None
    f = fold(text)
    hits = {}
    for fn, name, id_, kind, first, w in m.names:
        if (first or 0) > L or f not in fn:
            continue
        rank = 0 if fn == f else 1 if fn.startswith(f) else 2
        cur = hits.get(id_)
        if not cur or (rank, -w) < (cur['rank'], -cur['w']):
            hits[id_] = {'rank': rank, 'w': w, 'kind': kind, 'alias': name}
    people, things = [], []
    for id_, h in sorted(hits.items(), key=lambda x: (x[1]['rank'], -x[1]['w'])):
        url, name = link_of(id_, L=L)
        row = {'url': url, 'name': name, 'alias': h['alias'] if h['alias'] != name else None,
               'kind': 'Nhân vật' if h['kind'] == 'c' else ETYPES.get(h['kind'], h['kind'])}
        (people if h['kind'] == 'c' else things).append(row)
    return {'q': text, 'people': people[:40], 'things': things[:60]}


# ---------------------------------------------------------------- dữ liệu màn Quan hệ

class _GraphAll:
    """Toàn bộ dữ liệu đồ thị (mọi ro), cắt theo L khi phục vụ."""

    def __init__(self):
        m = meta()
        named = m.named
        self.rels = [(r['source_id'], r['target_id'], r['rel_group'], r['relation'], r['start_ro'], r['note'] or '',
                      1 if r['kind'] == 'inferred' else 0)
                     for r in q("SELECT source_id, target_id, rel_group, relation, start_ro, note, kind FROM relations "
                                "WHERE source_id<>target_id ORDER BY start_ro, id")
                     if r['source_id'] in named and r['target_id'] in named]
        self.alias = defaultdict(list)
        for cid in named:                      # tên gọi khác lọc theo mốc ở graph_json (G-071)
            self.alias[cid] = sorted(m.cnames.get(cid, ()), key=lambda x: (x[1] != 'name', x[0]))
        self.prof = defaultdict(list)
        for r in q("SELECT char_id, ro, description FROM character_profiles WHERE description<>'' ORDER BY char_id, ro, batch"):
            L_ = self.prof[r['char_id']]
            if r['char_id'] in named and (not L_ or L_[-1][1] != r['description']):
                L_.append((r['ro'], r['description']))
        self.look = defaultdict(list)
        rows = [(r['char_id'], r['ro'], r['appearance']) for r in q(
            "SELECT char_id, ro, appearance FROM character_profiles WHERE appearance<>'' ORDER BY char_id, ro, batch")]
        if _has_table('appearances'):
            rows += [(r['ref_id'], r['ro'], r['text']) for r in q("SELECT ref_id, ro, text FROM appearances WHERE text<>''")]
        if _has_table('appearance_parts'):       # B12: mệnh đề (ro, khía cạnh, loại, lời), JS ghép theo mốc cắt
            for r in q("SELECT ref_id, ro, aspect, kind, text FROM appearance_parts ORDER BY ref_id, ro, src, ord"):
                if r['ref_id'] in named:
                    self.look[r['ref_id']].append((r['ro'], r['aspect'], r['kind'], r['text']))
        else:
            for cid, ro, t in sorted(rows, key=lambda r: (r[0], r[1])):
                L_ = self.look[cid]
                if cid in named and (not L_ or L_[-1][3] != t):
                    L_.append((ro, 'khac', 'base', t))
        self.realm = defaultdict(list)
        for r in q("SELECT entity_id, ro, realm_id, new_value FROM state_changes WHERE attribute='cultivation' "
                   "AND reliable=1 AND realm_id IS NOT NULL ORDER BY ro, id"):
            if r['entity_id'] in named:
                self.realm[r['entity_id']].append((r['ro'], m.realms[r['realm_id']]['name'], r['new_value']))
        self.aff = defaultdict(list)
        for r in q("SELECT entity_id, ro, new_value FROM state_changes WHERE attribute='affiliation' "
                   "AND entity_type='character' ORDER BY ro, id"):
            if r['entity_id'] in named:
                self.aff[r['entity_id']].append((r['ro'], r['new_value']))


_graph_all = None


@functools.lru_cache(maxsize=6)          # ~4 MB mỗi mốc: giữ ít để vừa RAM máy chủ
def graph_json(N):
    global _graph_all
    if _graph_all is None:
        _graph_all = _GraphAll()
    G, m = _graph_all, meta()
    L = m.limit(N)
    goc = m.goc
    rels = [r for r in G.rels if (r[4] or 0) <= L]
    adj = defaultdict(set)
    for r in rels:
        adj[r[0]].add(r[1])
        adj[r[1]].add(r[0])
    keep, queue = {HL}, [HL]
    for x in queue:
        for y in adj[x]:
            if y not in keep:
                keep.add(y)
                queue.append(y)
    people = {}
    for cid in keep:
        c = m.named[cid]
        nm = m.cname(cid, L)
        al, seen = [], {nm.lower()}
        for ro, _k, _w, a in G.alias.get(cid, ()):
            if ro <= L and a.lower() not in seen and len(al) < 6:
                seen.add(a.lower())
                al.append(a)
        p = {'n': nm, 'a': al, 'f': goc(c['first_ro']), 'm': c['n_mentions'] or 0}
        if c['gender']:
            p['g'] = c['gender']
        if c['race']:
            p['r'] = c['race']
        if c['death_ro'] and c['death_ro'] <= L:
            p['d'] = goc(c['death_ro'])
            if c['death_note']:
                p['dn'] = death_detail(c['death_note'])
        p['p'] = [[goc(ro), d] for ro, d in G.prof.get(cid, []) if ro <= L]
        p['lk'] = [[goc(ro), a, k, t] for ro, a, k, t in G.look.get(cid, []) if ro <= L]
        p['rl'] = [[goc(ro), n, raw] for ro, n, raw in G.realm.get(cid, []) if ro <= L]
        p['af'] = [[goc(ro), v] for ro, v in G.aff.get(cid, []) if ro <= L]
        people[cid] = p
    arcs = [{'n': a['ord'], 'id': a['id'], 'name': a['name'], 'world': a['world'], 'ch0': a['goc_start'],
             'ch1': min(a['goc_end'], N), 'realm': m.realms.get(a['hl_realm'], {}).get('name', ''),
             'summary': a['summary'] or ''} for a in m.arcs if a['goc_start'] <= N]
    hl = [[r['goc'], r['name']] for r in realm_runs(HL, L)]
    data = {'ch_max': N, 'center': HL, 'arcs': arcs, 'hl_realms': hl, 'people': people,
            'rels': [[s, t, g, rel, goc(ro), note, k] for s, t, g, rel, ro, note, k in rels if s in keep and t in keep]}
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


# ---------------------------------------------------------------- màn Hành trình

WORLDS = ('Nhân giới', 'Linh giới', 'Ma giới', 'Tiên giới', 'Thánh giới')


def _smooth_runs(points, n_max, bin_size, min_bins=2):
    """[(goc, value)] -> đoạn liền mạch [{value, a, b}] theo khối chương, lấy giá trị nhiều nhất mỗi khối,
    khối trống mang giá trị khối trước, đoạn ngắn hơn min_bins nhập vào đoạn trước."""
    nb = n_max // bin_size + 1
    cnt = [Counter() for _ in range(nb)]
    for g, v in points:
        if g and g <= n_max:
            cnt[g // bin_size][v] += 1
    vals, last = [], None
    for c in cnt:
        if c:
            last = c.most_common(1)[0][0]
        vals.append(last)
    runs = []
    for i, v in enumerate(vals):
        if v is None:
            continue
        if runs and runs[-1]['value'] == v:
            runs[-1]['bins'] += 1
        else:
            runs.append({'value': v, 'start': i, 'bins': 1})
    merged = []
    for r in runs:
        if merged and (r['bins'] < min_bins or merged[-1]['value'] == r['value']):
            merged[-1]['bins'] += r['bins']
        else:
            merged.append(r)
    out = []
    for r in merged:
        a = max(1, r['start'] * bin_size)
        out.append({'value': r['value'], 'a': a, 'b': min(n_max, (r['start'] + r['bins']) * bin_size - 1)})
    for i in range(len(out) - 1):
        out[i]['b'] = out[i + 1]['a'] - 1
    if out:
        out[0]['a'] = 1
        out[-1]['b'] = n_max
    return out


@functools.lru_cache(maxsize=24)         # ~0,6 MB mỗi mốc
def journey(N):
    """Dữ liệu trục Hành trình của Hàn Lập tới chương gốc N (đã cắt spoiler)."""
    m = meta()
    L = m.limit(N)
    goc = m.goc
    ents = {r['id']: (r['name'], r['etype'], r['parent_id']) for r in q("SELECT id, name, etype, parent_id FROM entities")}

    def region(eid):
        chain = []
        while eid and eid in ents and ents[eid][1] == 'location' and len(chain) < 12:
            chain.append(eid)
            eid = ents[eid][2]
        if chain and ents[chain[-1]][0] in WORLDS:
            return ents[chain[-1]][0], (ents[chain[-2]][0] if len(chain) > 1 else None)
        return None, None

    loc_w, loc_r = [], []
    for r in q("SELECT ro, value_id FROM state_changes WHERE entity_id=? AND attribute='location' AND value_id IS NOT NULL "
               "AND ro<=? ORDER BY ro, id", HL, L):
        w, reg = region(r['value_id'])
        if w:
            loc_w.append((goc(r['ro']), w))
            if reg:
                loc_r.append((goc(r['ro']), reg))
    bin_size = max(8, N // 140)
    worlds = _smooth_runs(loc_w, N, bin_size, 3)
    regions = _smooth_runs(loc_r, N, bin_size, 2)

    # cảnh giới hệ tu tiên, max lũy tiến (như B7)
    realms, best = [], -1
    for r in q("SELECT ro, realm_id FROM state_changes WHERE entity_id=? AND attribute='cultivation' AND reliable=1 "
               "AND realm_id IS NOT NULL AND ro<=? ORDER BY ro, id", HL, L):
        rr = m.realms[r['realm_id']]
        if rr['path'] != 'tu tiên' or rr['rank'] < best:
            continue
        best = rr['rank']
        if not realms or realms[-1]['id'] != r['realm_id']:
            realms.append({'id': r['realm_id'], 'name': rr['name'], 'rank': rr['rank'], 'a': goc(r['ro'])})
    realms.insert(0, {'id': 'pham', 'name': 'Phàm nhân', 'rank': 0, 'a': 1})
    if len(realms) > 1 and realms[1]['a'] <= 1:
        realms.pop(0)
    for i, s in enumerate(realms):
        s['b'] = realms[i + 1]['a'] - 1 if i + 1 < len(realms) else N

    # thế lực: giữ tới khi đổi thế lực khác
    facs = []
    for r in q("SELECT ro, value_id FROM state_changes WHERE entity_id=? AND attribute='affiliation' "
               "AND value_id LIKE 'f%' AND ro<=? ORDER BY ro, id", HL, L):
        if r['value_id'] in ents and (not facs or facs[-1]['id'] != r['value_id']):
            facs.append({'id': r['value_id'], 'name': ents[r['value_id']][0], 'a': goc(r['ro'])})
    for i, f in enumerate(facs):
        f['b'] = facs[i + 1]['a'] - 1 if i + 1 < len(facs) else N
    facs = [f for f in facs if f['b'] - f['a'] >= max(15, N // 120)]

    # người: cùng tham gia sự kiện với Hàn Lập; giữ danh sách chương từng sự kiện để chọn theo khung zoom
    roles = {}
    for g, label, rows in relations_of(HL, L):
        for x in rows:
            if x['id'] and x['id'] not in roles:
                roles[x['id']] = (x['role'], g)
    evs = defaultdict(dict)
    for r in q("""SELECT p2.ref_id id, coalesce(e.group_id, e.id) g, min(e.start_ro) ro
                  FROM event_participants p1 CROSS JOIN event_participants p2 ON p2.event_id = p1.event_id
                  JOIN events e ON e.id = p1.event_id
                  WHERE p1.ref_id=? AND p2.ref_id LIKE 'c%' AND p2.ref_id<>? AND e.start_ro<=?
                  GROUP BY p2.ref_id, g""", HL, HL, L):
        if r['id'] in m.named:
            evs[r['id']][r['g']] = goc(r['ro'])
    people = []
    for cid, d in sorted(evs.items(), key=lambda x: -len(x[1]))[:160]:
        c = m.named[cid]
        ev = sorted(d.values())
        role, g = roles.get(cid, ('', 'other'))
        people.append({'id': cid, 'name': m.cname(cid, L), 'n': len(ev), 'a': ev[0], 'b': ev[-1], 'ev': ev,
                       'role': role, 'g': g, 'dead': goc(c['death_ro']) if c['death_ro'] and c['death_ro'] <= L else None})

    # vật: từng thuộc Hàn Lập, nặng theo số lô nhắc tới
    things = []
    for r in q("""SELECT s.entity_id id, min(s.ro) ro, e.name, e.etype, e.type, e.n_batches w, e.flags
                  FROM state_changes s JOIN entities e ON e.id = s.entity_id
                  WHERE s.value_id=? AND s.attribute='owner' AND s.ro<=? GROUP BY s.entity_id
                  ORDER BY e.n_batches DESC""", HL, L):
        if 'generic' in (r['flags'] or '') or r['id'] in m.hidden:
            continue
        things.append({'id': r['id'], 'name': r['name'], 'etype': r['etype'], 'type': r['type'] or '',
                       'a': goc(r['ro']), 'n': r['w'] or 0})
        if len(things) >= 260:
            break
    arcs = [{'id': a['id'], 'name': a['name'], 'a': a['goc_start'], 'b': min(a['goc_end'], N)}
            for a in m.arcs if a['goc_start'] <= N]

    return {'N': N, 'max': m.max_goc, 'worlds': [{'name': w['value'], 'a': w['a'], 'b': w['b']} for w in worlds],
            'regions': [{'name': r['value'], 'a': r['a'], 'b': r['b']} for r in regions],
            'realms': realms, 'factions': facs, 'people': people, 'things': things, 'arcs': arcs}
