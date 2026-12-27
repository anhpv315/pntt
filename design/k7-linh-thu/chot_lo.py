"""Checkpoint một lô đợt 4: render bảng, ghi trạng thái trong ke-hoach-dot4.md và khối STATUS.  python3 -B chot_lo.py 4-05 [4-06 ...]"""
import json, pathlib, re, subprocess, sys
D = pathlib.Path(__file__).parent; R = D.parents[1]
f = D / 'ke-hoach-dot4.md'; s = f.read_text(encoding='utf8')
ps = [subprocess.Popen([sys.executable, '-B', 'dot4.py', k], cwd=D) for k in sys.argv[1:]]      # mỗi lô một tiến trình, chạy song song
assert not any(p.wait() for p in ps), 'render lỗi'
import dot4
con = {x['lo']: len(x['con']) for x in json.loads((D / 'dot4.json').read_text(encoding='utf8'))}
for k in sys.argv[1:]:
    n = len(dot4.lo_ds(k))
    if n != con[k]:
        print(f'CẢNH BÁO {k}: vẽ {n}, danh sách {con[k]}')
    s = re.sub(rf'^(\| {k} \|.*\| )[^|]*\|$', r'\g<1>chờ duyệt |', s, flags=re.M)
f.write_text(s, encoding='utf8')
xong = [m[1] for m in re.finditer(r'^\| (4-\d\d) \|.*\| (?:chờ duyệt|đã duyệt) \|$', s, re.M)]
ke = next((m[1] for m in re.finditer(r'^\| (4-\d\d) \|.*\| chưa vẽ \|$', s, re.M)), '-')
subprocess.run([sys.executable, str(R / 'tools/set_status.py'), 'state=IN_PROGRESS', 'task=Linh thú đợt 4: vẽ lần lượt các lô tới hết (51 lô)',
                f'stopped_at=Vẽ và tự rà xong tới lô {xong[-1]} ({len(xong)}/51 lô); từ 4-03 chờ user duyệt, chưa commit',
                f'next=Lô {ke}: đọc phieu4/{ke}.md + tra.py, viết dot4_{ke[2:]}.py, ghep_soi.py soi, chot_lo.py {ke}', 'blocker=-'], cwd=R, check=True, stdout=subprocess.DEVNULL)
print('xong', len(xong), '/ 51; kế', ke)
