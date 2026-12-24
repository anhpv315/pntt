"""PNTTWIKI: web wiki Phàm Nhân Tu Tiên (SSR, FastAPI + Jinja2), đọc data/pntt.db chỉ đọc.

Chạy local:  python -m uvicorn web.app:app --port 8000   (từ thư mục gốc dự án)
Biến môi trường:
  PNTT_DB        đường dẫn DB (mặc định data/pntt.db; cần chạy tools/pha2_b9_web.py trước)
  PNTT_READ_URL  mẫu link đọc toàn văn ở trang ngoài, {n} = số chương gốc
                 (mặc định https://webnovel.vn/pham-nhan-tu-tien/chuong-{n}/; rỗng = ẩn link).
                 Wiki không bao giờ hiện toàn văn chương (bản quyền, G-054).
  PNTT_CONTACT_EMAIL  email nhận thông báo bản quyền, hiện ở /dmca (rỗng = ghi "đang cập nhật").
"""
import logging
import os
import re
import time
from urllib.parse import quote, urlsplit

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.middleware.gzip import GZipMiddleware

from . import db, errors, monitor_api
from .cache import Cache
from .guard import ROBOTS, Guard

HERE = os.path.dirname(os.path.abspath(__file__))
CONTACT_EMAIL = os.environ.get('PNTT_CONTACT_EMAIL', '').strip()
READ_URL = os.environ.get('PNTT_READ_URL', 'https://webnovel.vn/pham-nhan-tu-tien/chuong-{n}/').strip()
COOKIE = 'doc_den'
PAGE_RE = re.compile(r'/(?!api/|static/|doc-den)[a-z0-9/-]{0,60}')      # đường dẫn trang hợp lệ cho /api/xem
log = logging.getLogger('pntt')

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(GZipMiddleware, minimum_size=2048)
app.add_middleware(Cache)          # ETag/304 trước khi render (K3 đợt 2, mục 2)
app.add_middleware(Guard)          # thêm sau cùng = lớp ngoài cùng (K3)
app.mount('/static', StaticFiles(directory=os.path.join(HERE, 'static')), name='static')
tpl = Jinja2Templates(directory=os.path.join(HERE, 'templates'))
tpl.env.filters['so'] = lambda n: '' if n is None else f'{n:,}'.replace(',', '.')
tpl.env.globals['ETYPES'] = db.ETYPES


def asset(name):
    """URL file tĩnh kèm ?v=<mtime> để trình duyệt tải bản mới sau mỗi lần sửa/deploy."""
    try:
        return f"/static/{name}?v={int(os.path.getmtime(os.path.join(HERE, 'static', name)))}"
    except OSError:
        return f'/static/{name}'


tpl.env.globals['asset'] = asset
tpl.env.globals['contact_email'] = CONTACT_EMAIL
tpl.env.globals['read_url'] = lambda n: READ_URL.replace('{n}', str(int(n))) if READ_URL and n else ''
tpl.env.globals['read_site'] = urlsplit(READ_URL).hostname or '' if READ_URL else ''


@app.on_event('startup')
def _warm():
    db.meta()


def progress(request: Request):
    """(N, L): đã đọc đến chương gốc N (cookie, mặc định hết truyện) và read_order tối đa L."""
    m = db.meta()
    try:
        n = int(request.cookies.get(COOKIE, m.max_goc))
    except ValueError:
        n = m.max_goc
    n = min(max(1, n), m.max_goc)
    return n, m.limit(n)


def no_progress(request):
    """API dữ liệu chỉ trả khi đã chọn mốc (cookie doc_den): chặn cào cả truyện không qua chọn mốc (G-059(7))."""
    if COOKIE in request.cookies:
        return None
    return err_json('chua_chon_moc')


INFO_PAGES = ('/gioi-thieu', '/dieu-khoan', '/quyen-rieng-tu', '/dmca')   # không bắt chọn chương


def page(request, name, code=200, **ctx):
    n, L = progress(request)
    m = db.meta()
    ctx.update(N=n, L=L, max_goc=m.max_goc, path=request.url.path, nonce=getattr(request.state, 'nonce', ''),
               theme='ma' if request.cookies.get('theme') == 'ma' else 'ngoc',
               full_path=request.url.path + (('?' + request.url.query) if request.url.query else ''),
               arc_now=m.arc_of_goc(n), ask_progress=(COOKIE not in request.cookies and request.url.path not in INFO_PAGES
                             and 'err' not in ctx),   # trang lỗi: hộp hỏi chương che mất thông báo
               arcs_all=[{'id': a['id'], 'ord': a['ord'], 'name': a['name'], 'world': a['world'],
                          'a': a['goc_start'], 'b': a['goc_end']} for a in m.arcs])
    return tpl.TemplateResponse(request, name, ctx, status_code=code)


def err_json(code, headers=None):
    status, _, text = errors.MSG[code]
    return JSONResponse({'error': code, 'message': text}, status_code=status,
                        headers={'Cache-Control': 'no-store', **(headers or {})})


def err_page(request, code, headers=None):
    """Lỗi cho người dùng: JSON ở /api, trang msg.html ở chỗ khác; trang lỗi hỏng (vd DB) thì dùng bản nhẹ."""
    if errors.wants_json(request.url.path):
        return err_json(code, headers)
    status, title, _ = errors.MSG[code]
    try:
        r = page(request, 'msg.html', status, title=title, err=errors.section(code), locked=None)
    except Exception:
        log.exception('trang lỗi %s hỏng, dùng bản nhẹ', code)
        r = HTMLResponse(errors.lite_html(code, request.cookies.get('theme', 'ngoc')), status_code=status)
    r.headers['Cache-Control'] = 'no-store'
    for k, v in (headers or {}).items():
        r.headers[k] = v
    return r


def gone(request, what, title):
    if what is None:
        return err_page(request, 'not_found')
    return page(request, 'msg.html', 200, title=title, locked=what, medal=errors.medal())


def int_arg(v, default=1):
    try:
        return max(1, int(v))
    except (TypeError, ValueError):
        return default


@app.get('/healthz')
def healthz():
    """Kiểm sâu cho giám sát (K4): đọc thật 1 bảng của DB; lỗi DB → 503 (healthcheck Docker, cron, GitHub Actions)."""
    t0 = time.perf_counter()
    try:
        n = db.one('SELECT count(*) AS n FROM characters')['n']
        if not n:
            raise ValueError('DB rỗng')
    except Exception as e:
        log.error('healthz: %s', e)
        return PlainTextResponse('fail db', status_code=503, headers={'Cache-Control': 'no-store'})
    return PlainTextResponse(f'ok db={(time.perf_counter() - t0) * 1000:.1f}ms',
                             headers={'Cache-Control': 'no-store'})


@app.get('/api/monitor')
def monitor(request: Request, since: str = ''):
    if not monitor_api.allowed(request.headers.get('authorization', '')):
        return err_json('not_found')
    return JSONResponse(monitor_api.snapshot(since), headers={'Cache-Control': 'no-store'})


@app.get('/robots.txt')
def robots():
    return PlainTextResponse(ROBOTS, headers={'Cache-Control': 'public, max-age=86400'})


@app.post('/api/giao-dien')
def set_theme(request: Request, t: str = 'ngoc'):
    """Lưu theme bằng cookie do server đặt (bền hơn cookie đặt từ JS, vd Safari giới hạn 7 ngày)."""
    resp = Response(status_code=204, headers={'Cache-Control': 'no-store'})
    https = request.headers.get('x-forwarded-proto', request.url.scheme) == 'https'
    resp.set_cookie('theme', 'ma' if t == 'ma' else 'ngoc', max_age=400 * 86400, samesite='lax', secure=https)
    return resp


@app.get('/doc-den')
def set_progress(request: Request, ch: str = '', next: str = '/'):
    m = db.meta()
    # chỉ cho quay về đường dẫn trong site: chặn //host, /\\host (trình duyệt coi \\ như /), ký tự điều khiển
    safe = next.startswith('/') and not next.startswith(('//', '/\\')) and not any(c in next for c in '\\\r\n\t')
    target = next if safe else '/'
    resp = RedirectResponse(target, status_code=303)
    try:
        n = min(max(1, int(ch)), m.max_goc)
    except ValueError:
        return resp
    https = request.headers.get('x-forwarded-proto', request.url.scheme) == 'https'
    resp.set_cookie(COOKIE, str(n), max_age=400 * 86400, samesite='lax', httponly=True, secure=https)
    return resp


@app.get('/', response_class=HTMLResponse)
def home(request: Request):
    n, L = progress(request)
    return page(request, 'home.html', journey=db.journey(n), **db.home(L, n))


def ids_arg(chon):
    return [x for x in chon.split(',') if x][:60]


@app.get('/nhan-vat', response_class=HTMLResponse)
def characters(request: Request, q: str = '', chon: str = '', theo: str = '', xep: str = '', g: str = None):
    _, L = progress(request)
    if g is not None:                                           # mở rộng một nhóm: trả mảnh HTML các thẻ
        rows = db.characters_list(L, q.strip()[:80], group=theo, sort=xep, only=g)
        return tpl.TemplateResponse(request, 'cards_frag.html', {'rows': rows, 'kind': 'c'},
                                    headers={'Cache-Control': 'private, max-age=60', 'Vary': 'Cookie'})
    return page(request, 'char_list.html', q=q, **db.characters_list(L, q.strip(), pick=ids_arg(chon), group=theo, sort=xep))


@app.get('/dong-thoi-gian', response_class=HTMLResponse)
def timeline(request: Request, q: str = '', trang: str = '1', xep: str = 'nhac', loc: str = '', chon: str = ''):
    n, L = progress(request)
    p = int_arg(trang)
    pick = ids_arg(chon)
    return page(request, 'timeline.html', q=q, trang=p, **db.timeline(L, n, q.strip(), p, xep, loc, pick=pick))


@app.post('/api/xem')
def seen(request: Request, p: str = ''):
    """Lượt xem trình duyệt lấy từ cache (dem.js, G-108). Không ghi gì ở đây: dòng log của guard là số liệu,
    deploy/monitor/stats_build.py chỉ tính bản 204 có cookie vid."""
    ok = PAGE_RE.fullmatch(p) and request.headers.get('sec-fetch-site', 'same-origin') == 'same-origin'
    return Response(status_code=204 if ok else 400, headers={'Cache-Control': 'no-store'})


@app.get('/api/goi-y')
def suggest(request: Request, q: str = '', loai: str = ''):
    if (r := no_progress(request)):
        return r
    n, _ = progress(request)
    loai = loai if loai in db.ETYPES or loai in ('c', 'entity', 'chain') else ''
    return JSONResponse(db.suggest(q, n, loai), headers={'Cache-Control': 'no-store'})


def ref_url(i):
    """Trang của id (id gộp có thể đổi loại: sinh vật -> nhân vật và ngược lại, B16 cross)."""
    return f"/{'nhan-vat' if i[0] == 'c' else 'thuc-the'}/{i}"


@app.get('/nhan-vat/{cid}', response_class=HTMLResponse)
def character(request: Request, cid: str, sk: str = '1'):
    _, L = progress(request)
    d = db.character(cid, L, int_arg(sk))
    if not d and cid in db.char_redirects():                    # id cũ của nhân vật đã gộp
        return RedirectResponse(ref_url(db.char_redirects()[cid]), status_code=301)
    if not d or d.get('locked'):
        return gone(request, d, d['name'] if d else '')
    return page(request, 'char.html', **d)


@app.get('/thuc-the', response_class=HTMLResponse)
def entities(request: Request, loai: str = '', q: str = '', chon: str = '',
             he: str = '', gioi: str = '', pham: str = '', nhom: str = '', theo: str = '', xep: str = '', g: str = None):
    _, L = progress(request)
    loai = loai if loai in db.ETYPES else ''
    flt = db.cls_filters(he, gioi, pham, nhom)
    if loai not in db.CLS_ETYPES:                               # Tất cả / Địa danh / Thế lực: không lọc phân loại
        flt = {k: '' for k in flt}
    if loai != 'item':
        flt['tier'] = ''
    if loai != 'creature':
        flt['ckind'] = ''
    if g is not None:                                           # mở rộng một nhóm: trả mảnh HTML các thẻ
        rows = db.entities_list(L, loai, q.strip()[:80], flt=flt, group=theo, sort=xep, only=g)
        return tpl.TemplateResponse(request, 'cards_frag.html', {'rows': rows, 'kind': 'e'},
                                    headers={'Cache-Control': 'private, max-age=60', 'Vary': 'Cookie'})
    return page(request, 'ent_list.html', loai=loai, q=q, flt=flt,
                **db.entities_list(L, loai, q.strip(), pick=ids_arg(chon), flt=flt, group=theo, sort=xep))


@app.get('/thuc-the/{eid}', response_class=HTMLResponse)
def entity(request: Request, eid: str):
    _, L = progress(request)
    d = db.entity(eid, L)
    if not d and eid in db.ent_redirects():                     # id cũ của thực thể đã gộp
        return RedirectResponse(ref_url(db.ent_redirects()[eid]), status_code=301)
    if not d or d.get('locked'):
        return gone(request, d, d['name'] if d else '')
    return page(request, 'ent.html', **d)


@app.get('/api/muc-luc/{aid}')
def toc(aid: str):
    """Mục lục một arc cho hộp thoại "đã đọc đến": [[chương gốc, tiêu đề]] (người dùng tự chọn arc nên không cắt theo N)."""
    return JSONResponse(db.arc_toc(aid), headers={'Cache-Control': 'public, max-age=86400'})


@app.get('/truyen-thua', response_class=HTMLResponse)
def chains(request: Request, q: str = '', loai: str = '', trang: str = '1', vat: str = '', chon: str = ''):
    n, _ = progress(request)
    loai = loai if loai in ('item', 'technique', 'creature') else ''
    p = int_arg(trang)
    return page(request, 'chain.html', q=q, loai=loai, trang=p, vat=vat,
                **db.chains(n, q.strip(), loai, p, only=vat, pick=ids_arg(chon)))


@app.get('/canh-gioi', response_class=HTMLResponse)
def ladder(request: Request, bac: str = ''):
    n, _ = progress(request)
    return page(request, 'ladder.html', **db.ladder_page(n, bac))


@app.get('/gioi-thieu', response_class=HTMLResponse)
def about(request: Request):
    return page(request, 'about.html')


@app.get('/about')
def about_alias():
    return RedirectResponse('/gioi-thieu', status_code=301)


@app.get('/dieu-khoan', response_class=HTMLResponse)
def terms(request: Request):
    return page(request, 'terms.html')


@app.get('/quyen-rieng-tu', response_class=HTMLResponse)
def privacy(request: Request):
    return page(request, 'privacy.html')


@app.get('/dmca', response_class=HTMLResponse)
def dmca(request: Request):
    return page(request, 'dmca.html')


@app.get('/ban-quyen')
def dmca_alias():
    return RedirectResponse('/dmca', status_code=301)


@app.get('/arc', response_class=HTMLResponse)
def arcs(request: Request):
    n, _ = progress(request)
    return page(request, 'arc_list.html', **db.arcs_list(n))


@app.get('/arc/{aid}', response_class=HTMLResponse)
def arc(request: Request, aid: str):
    n, L = progress(request)
    d = db.arc(aid, L, n)
    if not d or d.get('locked'):
        return gone(request, d, d['name'] if d else '')
    return page(request, 'arc.html', **d)


@app.get('/chuong/{goc}', response_class=HTMLResponse)
def chapter(request: Request, goc: int):
    _, L = progress(request)
    d = db.chapter(goc, L)
    if not d or d.get('locked'):
        return gone(request, d, d['name'] if d else '')
    return page(request, 'chapter.html', **d)


@app.get('/tim', response_class=HTMLResponse)
def search(request: Request, q: str = ''):
    _, L = progress(request)
    return page(request, 'search.html', q=q, r=db.search(q, L))


@app.get('/quan-he', response_class=HTMLResponse)
def graph(request: Request):
    return page(request, 'graph.html')


@app.get('/api/quan-he.json')
def graph_data(request: Request):
    if (r := no_progress(request)):
        return r
    n, _ = progress(request)
    return Response(db.graph_json(n), media_type='application/json',
                    headers={'Cache-Control': 'private, max-age=300', 'Vary': 'Cookie'})


@app.get('/api/cap.json')
def pair_data(request: Request, a: str = '', b: str = ''):
    if (r := no_progress(request)):
        return r
    _, L = progress(request)
    r = db.pair(a, b, L)
    if r is None:
        return err_json('not_found')
    return JSONResponse(r, headers={'Cache-Control': 'private, max-age=300', 'Vary': 'Cookie'})


@app.exception_handler(StarletteHTTPException)
def http_error(request: Request, exc):
    """404/405/... từ router: không lộ chi tiết, chỉ thông báo chung."""
    return err_page(request, errors.code_of(exc.status_code), getattr(exc, 'headers', None))


@app.exception_handler(RequestValidationError)
def bad_args(request: Request, exc):
    """422 (vd /chuong/abc): coi như đường dẫn sai."""
    return err_page(request, 'not_found')


@app.exception_handler(Exception)
def server_error(request: Request, exc):
    """Lỗi chưa lường trước: traceback chỉ vào log server (Starlette vẫn log lại), người dùng thấy thông báo chung."""
    log.error('500 %s %s: %r', request.method, request.url.path, exc)
    return err_page(request, 'server_error')


tpl.env.globals['quote'] = quote


def ent_url(base, **over):
    """URL /thuc-the giữ các tham số hiện tại (loai, q, bộ lọc phân loại), đè bằng `over` ('' = bỏ)."""
    d = dict(base, **over)
    parts = [f'{k}={quote(str(v))}' for k, v in d.items() if v not in ('', None)]
    return '/thuc-the' + ('?' + '&'.join(parts) if parts else '')


tpl.env.globals['ent_url'] = ent_url
