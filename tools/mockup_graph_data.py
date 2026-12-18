"""Xuất dữ liệu cho màn "Mạng quan hệ" của mockup (design/mockup/graph.html).

Đọc data/viz/{meta,characters,relations,journey}.json (B7), giữ các nhân vật liên thông
với Hàn Lập qua quan hệ nhân vật-nhân vật, ghi design/mockup/graph-data.json.

Chạy: python tools/mockup_graph_data.py
"""
import json
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIZ = os.path.join(ROOT, 'data', 'viz')
OUT = os.path.join(ROOT, 'design', 'mockup', 'graph-data.json')
HL = 'c00001'


def load(name):
    with open(os.path.join(VIZ, name + '.json'), encoding='utf-8') as f:
        return json.load(f)


def dedupe(rows):
    """Bỏ các mục liên tiếp trùng nội dung (giữ chương đầu tiên)."""
    out, last = [], None
    for r in rows:
        if r[1:] != last:
            out.append(r)
            last = r[1:]
    return out


def main():
    meta, chars, rels, journey = load('meta'), load('characters'), load('relations'), load('journey')
    realm_name = {r['id']: r['name'] for r in meta['realms']}

    adj = defaultdict(set)
    for r in rels:
        adj[r['s']].add(r['t'])
        adj[r['t']].add(r['s'])
    keep, queue = {HL}, [HL]
    for x in queue:
        for y in adj[x]:
            if y not in keep:
                keep.add(y)
                queue.append(y)

    people = {}
    for c in chars:
        if c['id'] not in keep:
            continue
        p = {'n': c['name'], 'a': c.get('aliases', [])[:6], 'f': c['ch_first'], 'l': c['ch_last'], 'm': c.get('mentions', 0)}
        for k, src in (('g', 'gender'), ('r', 'race')):
            if c.get(src):
                p[k] = c[src]
        if c.get('death_ch'):
            p['d'] = c['death_ch']
            if c.get('death_note'):
                p['dn'] = c['death_note']
        p['p'] = dedupe([[x['ch'], x['description']] for x in c.get('profile', []) if x.get('description')])
        p['rl'] = dedupe([[x['ch'], realm_name.get(x.get('realm'), ''), x.get('raw', '')] for x in c.get('realms', []) if x.get('realm')])
        p['af'] = dedupe([[x['ch'], x['value']] for x in c.get('affiliations', []) if x.get('value')])
        people[c['id']] = p

    out_rels = [[r['s'], r['t'], r['group'], r['rel'], r['ch'], r.get('note') or '', 1 if r.get('kind') == 'inferred' else 0]
                for r in rels if r['s'] in keep and r['t'] in keep]
    out_rels.sort(key=lambda r: r[4])

    arcs = [{'n': a['ord'], 'name': a['name'], 'world': a['world'], 'ch0': a['ch_start'], 'ch1': a['ch_end'],
             'realm': realm_name.get(a.get('hl_realm'), ''), 'summary': a.get('summary', ''), 'regions': a.get('regions', [])}
            for a in meta['arcs']]
    hl_realms = [[x['ch_start'], realm_name.get(x['value'], x['value'])] for x in journey['realms']]

    data = {'ch_max': meta['ch_max'], 'center': HL, 'arcs': arcs, 'hl_realms': hl_realms, 'people': people, 'rels': out_rels}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(people)} nhân vật, {len(out_rels)} quan hệ, {os.path.getsize(OUT) // 1024} KB -> {OUT}')


if __name__ == '__main__':
    main()
