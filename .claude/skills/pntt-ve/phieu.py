"""In dữ liệu thô để lập phiếu tạo hình: python3 .claude/skills/pntt-ve/phieu.py "Băng Phượng" [tên|mã khác ...]
Số trong [ ] là số file data/chapters/NNNN.txt."""
import pathlib, sqlite3, sys
DB = pathlib.Path(__file__).resolve().parents[3] / 'data/pntt.db'
c = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
c.row_factory = sqlite3.Row
SEQ = dict(c.execute('select read_order, seq from chapters'))
file = lambda ro: f'{SEQ[ro]:04d}' if ro in SEQ else '?'  # ro là thứ tự đọc, khác số file chương
cut = lambda s, n=260: (s or '').replace('\n', ' ')[:n]
for q in sys.argv[1:]:
    ds = c.execute('select * from web_char where id=? or name=?', (q, q)).fetchall() \
        or c.execute('select * from web_char where name like ? order by n_mentions desc limit 5', (f'%{q}%',)).fetchall()
    if not ds: print(f'## {q}: không thấy trong web_char\n'); continue
    if len(ds) > 1: print(f'## {q}: {len(ds)} kết quả, chọn đúng người theo mã')
    for r in ds:
        i = r['id']
        print(f"## {r['name']} ({i}) · {r['gender']} · tộc: {r['race']} · {r['n_mentions']} lô")
        for ten, sql in [
            ('GỐC / MÔI TRƯỜNG', "select ro, origin t from character_profiles where char_id=? and origin<>'' order by ro"),
            ('XUẤT THÂN', "select coalesce(at_ro, reveal_ro) ro, title||': '||coalesce(descr,'') t from life_events where subj_id=? and type='xuat_than' order by 1"),
            ('BIẾN ĐỔI HÌNH DẠNG', "select ro, kind||': '||coalesce(from_form,'?')||' -> '||coalesce(form,'?')||' | '||coalesce(descr,'') t from transforms where subj_id=? order by ro"),
            ('NGOẠI HÌNH', "select ro, appearance t from character_profiles where char_id=? and appearance<>'' order by ro"),
            ('TÍNH CÁCH', "select ro, personality t from character_profiles where char_id=? and personality<>'' order by ro limit 6"),
        ]:
            rs = c.execute(sql, (i,)).fetchall()
            print(f'{ten}:' + ('' if rs else ' (không có)'))
            for x in rs[:12]: print(f"  [{file(x['ro'])}] {cut(x['t'])}")
            if len(rs) > 12: print(f'  ... còn {len(rs)-12} dòng')
        print()
