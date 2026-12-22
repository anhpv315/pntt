"""Xuất toàn bộ bản nháp logo K1 ra 1 file PDF chia trang (cần google-chrome + pdfunite).
Chạy: python design/k1-logo/export_pdf.py"""
import glob, os, re, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, 'drafts', 'k1-logo-ban-nhap.pdf')
FONTS = ('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap')

def page_html(body, w, h):
    return (f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{FONTS}">'
            f'<style>@page{{size:{w}px {h}px;margin:0}}*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}'
            f"body{{margin:0;font-family:'Be Vietnam Pro',sans-serif}}</style>{body}")

def title(t, sub, w, inner):   # dải tiêu đề 56px phía trên mỗi trang
    return (f'<div style="width:{w}px;height:56px;box-sizing:border-box;padding:0 24px;display:flex;align-items:center;'
            f'gap:16px;background:#fff;color:#222"><b style="font-size:18px">{t}</b><span style="font-size:13px;color:#666">{sub}</span></div>{inner}')

def board(name):
    s = open(os.path.join(D, 'drafts', 'boards', name + '.dc.html'), encoding='utf-8').read()
    w, h = map(int, re.search(r'"width":(\d+),"height":(\d+)', s).groups())
    body = re.sub(r'<script\b.*?</script>', '', s[s.index('<x-dc>') + 6:s.rindex('</x-dc>')], flags=re.S)
    return re.sub(r'</?helmet>', '', body), w, h

def sheet(files, w=1440, h=600, bg='#8a9590'):
    cells = ''.join(f'<figure style="margin:0;text-align:center"><img src="data:image/svg+xml;base64,{b64(f)}" style="height:{200}px">'
                    f'<figcaption style="font-size:13px;margin-top:8px">{os.path.basename(f[0])}</figcaption></figure>' for f in files)
    return (f'<div style="width:{w}px;height:{h}px;background:{bg};display:flex;flex-wrap:wrap;gap:32px;'
            f'align-items:center;justify-content:center;align-content:center">{cells}</div>')

def b64(f):
    import base64
    return base64.b64encode(f[1]).decode()

def git_svgs(rev):
    names = subprocess.check_output(['git', 'ls-tree', '--name-only', rev, './'], cwd=D, text=True).split()
    return [(n, subprocess.check_output(['git', 'show', f'{rev}:./{n}'], cwd=D)) for n in names if n.endswith('.svg')]

def main():
    pages = []
    pages.append(('Bản đầu (21/12)', 'Xuất trước vòng tinh chỉnh', 1440, sheet(git_svgs('6be9d3c')), 600))
    for name, t, sub in (('Main', 'Logo đã chốt', '3 màu ngọc trên 3 nền'),
                         ('ThuNho', 'Logo kèm tên và bản thu nhỏ', 'Header, điện thoại, favicon'),
                         ('FontMau', 'Gợi ý font và màu', 'Vòng đầu, font có chân (đã loại)'),
                         ('ChuWiki', 'Kiểu chữ "wiki"', '4 phương án'),
                         ('PNTT', 'Kiểu chữ PNTT + wiki', 'CHỐT: phương án A (chữ vẽ riêng + Mali 700)')):
        body, w, h = board(name)
        pages.append((t, sub, w, body, h))
    cur = [(os.path.basename(f), open(f, 'rb').read()) for f in sorted(glob.glob(os.path.join(D, 'logo*.svg')))]
    pages.append(('Bản xuất đã chốt', 'logo-*.svg và logo-nho-*.svg', 1440, sheet(cur), 600))
    with tempfile.TemporaryDirectory() as tmp:
        pdfs = []
        for i, (t, sub, w, body, h) in enumerate(pages):
            src, pdf = f'{tmp}/{i}.html', f'{tmp}/{i}.pdf'
            open(src, 'w', encoding='utf-8').write(page_html(title(f'{i + 1}. {t}', sub, w, body), w, h + 56))
            subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                            '--virtual-time-budget=8000', f'--user-data-dir={tmp}/u', f'--print-to-pdf={pdf}', 'file://' + src],
                           check=True, capture_output=True, timeout=120)
            pdfs.append(pdf)
        subprocess.run(['pdfunite', *pdfs, OUT], check=True)
    print(OUT, len(pages), 'trang')

main()
