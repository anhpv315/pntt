/* Màn Mạng quan hệ: chuyển từ design/mockup/graph.html, dữ liệu từ /api/quan-he.json (đã cắt theo chương đang đọc). */
(async () => {
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmt = n => n.toLocaleString('vi-VN');

/* ---------- nạp dữ liệu ---------- */
let D;
try {
  const res = await fetch('/api/quan-he.json', { credentials: 'same-origin' });
  if (res.status === 428) throw new Error('chưa chọn mốc "đã đọc đến chương"; chọn mốc ở hộp thoại rồi tải lại');
  if (!res.ok) throw new Error('HTTP ' + res.status);
  const rd = res.body.getReader(), parts = [];
  let got = 0;
  for (;;) {
    const { done, value } = await rd.read();
    if (done) break;
    parts.push(value); got += value.length;
    $('loading').textContent = `Đang nạp dữ liệu… ${Math.round(got / 1024)} KB`;
  }
  D = JSON.parse(await new Blob(parts).text());
} catch (e) {
  $('loading').textContent = 'Không nạp được dữ liệu (' + e.message + ').';
  return;
}
$('loading').remove();

const P = D.people, HL = D.center, ARCS = D.arcs;
const T = {
  su: { label: 'Sư môn', color: 'var(--su)', w: 2, dash: '' },
  than: { label: 'Thân tình', color: 'var(--than)', w: 3, dash: '' },
  dong: { label: 'Đồng minh', color: 'var(--dong)', w: 3, dash: '1 6' },
  thu: { label: 'Kẻ thù', color: 'var(--thu)', w: 2, dash: '7 6' },
  khac: { label: 'Khác', color: 'var(--other)', w: 1.5, dash: '3 5' }
};
const ORDER = ['su', 'than', 'dong', 'thu', 'khac'];
/* Mỗi nhóm một múi (độ, trục y hướng xuống): các tia thẳng từ tâm tới khung chữ nhật */
const SEC = { su: [198, 270], than: [270, 342], thu: [342, 414], khac: [54, 126], dong: [126, 198] };
/* Ghi chú trích xuất, không phải vai trò */
const META = /nhắc đến|nhắc tới|không rõ|suy luận|gián tiếp/i;
const INV = { 'sư phụ': 'đệ tử', 'đệ tử': 'sư phụ', 'cha mẹ': 'con', 'con': 'cha mẹ', 'chủ sở hữu': 'thuộc quyền', 'thành viên': 'có thành viên', 'thuộc quyền': 'chủ sở hữu', 'phân thân': 'bản thể', 'ân nhân': 'người chịu ơn', 'người chịu ơn': 'ân nhân', 'người chỉ dạy': 'người được chỉ dạy', 'người được chỉ dạy': 'người chỉ dạy' };
const SMALL = matchMedia('(max-width: 1000px)').matches;
const CAP = SMALL ? 10 : 16, SECCAP = SMALL ? 3 : 5;
const grp = g => (g in T ? g : 'khac');
const key = (a, b) => (a < b ? a + '|' + b : b + '|' + a);
const nameOf = id => (P[id] ? P[id].n : id);

/* ---------- chỉ mục quan hệ ---------- */
const pairs = new Map(), nbr = new Map();
D.rels.forEach(([s, t, g, rel, ch, note]) => {
  const k = key(s, t);
  if (!pairs.has(k)) pairs.set(k, []);
  pairs.get(k).push({ s, t, g: grp(g), g0: g, rel, ch, note });
  if (!nbr.has(s)) nbr.set(s, new Set());
  if (!nbr.has(t)) nbr.set(t, new Set());
  nbr.get(s).add(t); nbr.get(t).add(s);
});

/* Quan hệ của x đối với c, bản ghi mới nhất trong [from, cut] */
function relAt(c, x, cut, from = 0) {
  const L = pairs.get(key(c, x));
  if (!L) return null;
  let r = null, n = 0, first = 0;
  for (const e of L) {
    if (e.ch > cut) break;
    if (e.ch < from) continue;
    if (!r) first = e.ch;
    r = e; n++;
  }
  if (!r) return null;
  if (r.g === 'khac') {
    // bản ghi cuối không thuộc nhóm chính: lấy nhóm có nhiều bản ghi nhất (kể cả chủ - tớ), bỏ 'khác' vì không nói vai trò
    const cnt = {}, rec = {};
    for (const e of L) { if (e.ch > cut) break; if (e.ch >= from && e.rel !== 'khác') { cnt[e.g0] = (cnt[e.g0] || 0) + 1; rec[e.g0] = e; } }
    const best = Object.keys(cnt).sort((a, b) => cnt[b] - cnt[a] || rec[b].ch - rec[a].ch)[0];
    if (best) r = rec[best];
  }
  const mine = r.s === x;
  const label = r.rel === 'khác' ? 'liên quan' : (mine ? r.rel : (INV[r.rel] || r.rel));
  const sub = r.note && !META.test(r.note) && (mine || !(r.rel in INV)) && r.note.length <= 28 ? r.note : label;
  return { g: r.g, label, sub, note: r.note, ch: r.ch, n, first };
}
const weight = (x, r) => r.n * 3 + Math.log1p(P[x] ? P[x].m : 0);

/* Chọn tối đa CAP người, mỗi nhóm tối đa SECCAP; `must` luôn có mặt */
function choose(list, must) {
  list.sort((a, b) => b.w - a.w);
  const per = {}, out = [];
  if (must) { const m = list.find(o => o.x === must); if (m) { out.push(m); per[m.r.g] = 1; } }
  for (const o of list) {
    if (out.length >= CAP) break;
    if (o.x === must || (per[o.r.g] || 0) >= SECCAP) continue;
    out.push(o); per[o.r.g] = (per[o.r.g] || 0) + 1;
  }
  return out;
}
function around(c, cut) {
  return [...(nbr.get(c) || [])].map(x => { const r = relAt(c, x, cut); return r && { x, r, w: weight(x, r) }; }).filter(Boolean);
}
const latest = (rows, cut) => { let v = null; for (const r of rows || []) { if (r[0] > cut) break; v = r; } return v; };
// Ngoại hình tổng hợp tới mốc cắt (cùng luật web/db.py::look_compose, B12): mỗi khía cạnh lấy mệnh đề
// thường trực mới nhất (bỏ trùng, tối đa LOOK_CAP), có biến đổi lâu dài thì bỏ phần trước; tạm thời đếm riêng.
const LOOK_ASPECTS = ['dang', 'mat', 'da', 'mat2', 'toc', 'y', 'khi', 'than', 'khac'];
const LOOK_CAP = { dang: 2, mat: 2, da: 1, mat2: 1, toc: 1, y: 2, khi: 2, than: 4, khac: 2 };
const lookKey = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/[\s.]+$/, '').trim().replace(/^mac /, '');
function lookCompose(rows, cut) {
  const xs0 = (rows || []).filter(r => r[0] <= cut);
  const groups = [];
  for (const a of LOOK_ASPECTS) {
    let xs = xs0.filter(r => r[1] === a && r[2] !== 'temp');
    if (!xs.length) continue;
    const chg = xs.filter(r => r[2] === 'change').map(r => r[0]);
    if (chg.length) { const c = Math.max(...chg); xs = xs.filter(r => r[0] >= c); }
    const pick = [], seen = new Set();
    for (let i = xs.length - 1; i >= 0 && pick.length < LOOK_CAP[a]; i--) {
      const k = lookKey(xs[i][3]);
      if (!seen.has(k)) { seen.add(k); pick.push(xs[i]); }
    }
    groups.push(pick.sort((x, y) => x[0] - y[0]));
  }
  const nTemp = new Set(xs0.filter(r => r[2] === 'temp').map(r => lookKey(r[3]))).size;
  if (!groups.length) return null;
  const html = groups.map((g, gi) => g.map((x, i) => {
    let t = esc(x[3]);
    if (!gi && !i) t = t.charAt(0).toUpperCase() + t.slice(1);
    const tail = i === g.length - 1 || g[i + 1][0] !== x[0] ? ` <span class="lk-ch">(ch.&nbsp;${fmt(x[0])})</span>` : '';
    return t + tail;
  }).join(', ')).join('; ') + '.';
  return nTemp ? html + ` <span class="muted">· ${nTemp} dạng biến hình/cải trang</span>` : html;
}
const hlRealm = ch => { const v = latest(D.hl_realms, ch); return v ? v[1] : 'Phàm nhân'; };

/* ---------- kế hoạch cuộn ---------- */
const plan = ARCS.map(a => {
  const cand = [...nbr.get(HL)].map(x => { const r = relAt(HL, x, a.ch1, a.ch0); return r && { x, r, w: weight(x, r) }; }).filter(Boolean);
  return { chosen: choose(cand) };
});
plan.forEach((p, i) => {
  const prev = new Set(i ? plan[i - 1].chosen.map(o => o.x) : []);
  p.carry = p.chosen.filter(o => prev.has(o.x)).map(o => o.x);
  p.fresh = p.chosen.filter(o => !prev.has(o.x)).sort((a, b) => a.r.first - b.r.first).map(o => ({ x: o.x, ch: o.r.first }));
  p.total = p.chosen.length;
});
const steps = [], arcStart = [];
plan.forEach((p, i) => {
  arcStart.push(steps.length);
  for (let k = 0; k <= p.fresh.length; k++) steps.push([i, k]);
  steps.push([i, p.fresh.length]);
});
const chapterOf = (i, k) => (k === 0 ? ARCS[i].ch0 : plan[i].fresh[k - 1].ch);

/* ---------- DOM ---------- */
const stage = $('stage'), svg = $('lines'), layer = $('layer'), detail = $('detail'), hint = $('hint'), scrolly = $('scrolly'), arcList = $('arcs'), nowBox = $('now');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const small = matchMedia('(max-width: 1000px)');
const TAU = reduce ? 1 : 170;
const NS = 'http://www.w3.org/2000/svg';

arcList.innerHTML = ARCS.map((a, i) => `<li><button type="button" data-go="${i}"><span class="dot"></span><span class="t"><b>${esc(a.name)}</b><small>ch. ${fmt(a.ch0)}–${fmt(a.ch1)} · ${esc(a.realm)}</small><span class="bar"><i></i></span></span></button></li>`).join('');

let W = 0, H = 0, cx = 0, cy = 0, rx = 0, ry = 0, nw = 150, nh = 44, stepH = 100;
const FOOT = 46;
let cur = { arc: -1, k: -1 }, focus = null, view = null, shownCenter = null;
const nodes = new Map();

function measure() {
  W = stage.clientWidth; H = stage.clientHeight;
  nw = small.matches ? 112 : 150; nh = small.matches ? 40 : 44;
  cx = W / 2; cy = (H - FOOT) / 2;
  rx = Math.max(70, W / 2 - nw / 2 - 4);
  ry = Math.max(60, cy - nh / 2 - 4);
  stepH = Math.max(80, innerHeight * 0.12);
  scrolly.style.height = Math.round(steps.length * stepH + innerHeight) + 'px';
  drawZones();
}

/* Vùng nền mờ: khung chữ nhật chia thành 5 múi bằng các tia thẳng từ tâm (đúng múi SEC mà node được xếp vào); nhãn đặt sát biên ngoài, để thấy vì sao các liên kết cùng loại dồn về một góc */
const zg = document.createElementNS(NS, 'g');
zg.setAttribute('aria-hidden', 'true');
svg.insertBefore(zg, svg.firstChild);
function drawZones() {
  const hx = W / 2 - 2, hy = (H - FOOT) / 2 - 2, f = n => n.toFixed(1);
  const hit = (a, k = 1) => { const t = rectT(a, hx, hy) * k; return [cx + t * Math.cos(RAD(a)), cy + t * Math.sin(RAD(a))]; };
  const corners = [Math.atan2(hy, hx), Math.atan2(hy, -hx), Math.atan2(-hy, -hx), Math.atan2(-hy, hx)].map(r => (r * 180 / Math.PI + 360) % 360);
  const L = cx - hx, R = cx + hx, B = cy + hy, Tp = cy - hy, ch = 22, gp = 10;
  zg.innerHTML = ORDER.map(g => {
    const [a0, a1] = SEC[g], t = T[g];
    const inside = corners.map(c => (c < a0 ? c + 360 : c)).filter(c => c > a0 + 0.01 && c < a1 - 0.01).sort((p, q) => p - q);
    const poly = [[cx, cy], ...[a0, ...inside, a1].map(a => hit(a))].map(p => f(p[0]) + ',' + f(p[1])).join(' ');
    /* nhãn dạng chip ở góc khung: Sư môn trên-trái, Thân tình trên-phải, Đồng minh dưới-trái, Kẻ thù dưới-phải, Khác giữa đáy */
    const cw = Math.round(t.label.length * 7 + 24);
    const [bx, by] = { su: [L + gp, Tp + gp], than: [R - gp - cw, Tp + gp], dong: [L + gp, B - gp - ch], thu: [R - gp - cw, B - gp - ch], khac: [cx - cw / 2, B - gp - ch] }[g];
    return `<polygon points="${poly}" style="fill:${t.color}" fill-opacity=".03"/>`
      + `<rect x="${f(bx)}" y="${f(by)}" width="${cw}" height="${ch}" rx="11" style="fill:${t.color};stroke:${t.color}" fill-opacity=".1" stroke-opacity=".35"/>`
      + `<text x="${f(bx + cw / 2)}" y="${f(by + ch / 2)}" text-anchor="middle" dominant-baseline="central" style="fill:${t.color}" fill-opacity=".8" font-size="12" font-weight="600">${esc(t.label)}</text>`;
  }).join('')
    /* ranh giới: nét mảnh đi thẳng từ tâm rồi mờ dần, dừng lửng ở 90% quãng tới khung */
    + ORDER.map((g, n) => {
      const a = SEC[g][0], [x2, y2] = hit(a, 0.9);
      return `<defs><linearGradient id="zl${n}" gradientUnits="userSpaceOnUse" x1="${f(cx)}" y1="${f(cy)}" x2="${f(x2)}" y2="${f(y2)}"><stop offset="0" style="stop-color:var(--dim)" stop-opacity=".16"/><stop offset="1" style="stop-color:var(--dim)" stop-opacity="0"/></linearGradient></defs>`
        + `<line x1="${f(cx)}" y1="${f(cy)}" x2="${f(x2)}" y2="${f(y2)}" stroke="url(#zl${n})" stroke-width="1.2"/>`;
    }).join('')
    + `<rect x="${f(cx - hx)}" y="${f(cy - hy)}" width="${f(2 * hx)}" height="${f(2 * hy)}" rx="10" fill="none" style="stroke:var(--line2)" stroke-opacity=".35"/>`;
}

const RAD = d => d * Math.PI / 180;
/* khoảng cách từ tâm tới khung chữ nhật (nửa rộng hx, nửa cao hy) theo hướng góc a (độ) */
const rectT = (a, hx, hy) => Math.min(hx / (Math.abs(Math.cos(RAD(a))) || 1e-9), hy / (Math.abs(Math.sin(RAD(a))) || 1e-9));
const STRIP = 28;   // chừa dải sát biên; node chỉ dàn trong elip nội tiếp phần còn lại, các góc dành cho nhãn

function slots(items) {
  const g = {}, pos = {};
  items.forEach(o => (g[o.r.g] = g[o.r.g] || []).push(o));
  const hx = W / 2 - nw / 2 - STRIP, hy = (H - FOOT) / 2 - nh / 2 - STRIP;
  Object.keys(g).forEach(t => {
    const L = g[t], [a0, a1] = SEC[t], m = 8, span = a1 - a0 - 2 * m;
    L.forEach((o, j) => {
      const a = a0 + m + (j + 0.5) * span / L.length;
      const f = L.length > 3 && j % 2 ? 0.62 : 1;   // so le vào trong khi nhóm đông
      pos[o.x] = { x: cx + Math.max(40, hx) * f * Math.cos(RAD(a)), y: cy + Math.max(40, hy) * f * Math.sin(RAD(a)) };
    });
  });
  return relax(pos);
}

/* Đẩy các node đè nhau ra xa (node giữa đứng yên), giữ trong khung */
function relax(pos) {
  const ids = Object.keys(pos), gx = 8, gy = 6, cw = nw * 1.22, ch = nh * 1.22;
  const minX = nw / 2 + 2, maxX = W - nw / 2 - 2, minY = nh / 2 + 2, maxY = H - FOOT - nh / 2;
  for (let it = 0; it < 60; it++) {
    let moved = false;
    for (let i = 0; i < ids.length; i++) {
      const a = pos[ids[i]];
      const dx0 = a.x - cx, dy0 = a.y - cy, ox0 = (nw + cw) / 2 + gx - Math.abs(dx0), oy0 = (nh + ch) / 2 + gy - Math.abs(dy0);
      if (ox0 > 0 && oy0 > 0) {
        if (ox0 < oy0) a.x += Math.sign(dx0 || 1) * ox0; else a.y += Math.sign(dy0 || 1) * oy0;
        moved = true;
      }
      for (let j = i + 1; j < ids.length; j++) {
        const b = pos[ids[j]], dx = b.x - a.x, dy = b.y - a.y, ox = nw + gx - Math.abs(dx), oy = nh + gy - Math.abs(dy);
        if (ox > 0 && oy > 0) {
          if (ox < oy) { const s = Math.sign(dx || 1) * ox / 2; a.x -= s; b.x += s; }
          else { const s = Math.sign(dy || 1) * oy / 2; a.y -= s; b.y += s; }
          moved = true;
        }
      }
    }
    ids.forEach(k => { const q = pos[k]; q.x = Math.min(maxX, Math.max(minX, q.x)); q.y = Math.min(maxY, Math.max(minY, q.y)); });
    if (!moved) break;
  }
  return pos;
}

function makeView() {
  if (focus) {
    const c = focus.trail[focus.trail.length - 1], prev = focus.trail[focus.trail.length - 2];
    const cut = ARCS[focus.arc].ch1;
    const all = around(c, cut);
    const items = choose(all.slice(), prev);
    return { center: c, cut, all, items, pos: slots(items), sub: 'đang ở giữa', note: `Tính tới hết arc: ch. ${fmt(cut)}` };
  }
  const p = plan[cur.arc], cut = chapterOf(cur.arc, cur.k);
  const vis = new Set(p.carry.concat(p.fresh.slice(0, cur.k).map(f => f.x)));
  const items = p.chosen.filter(o => vis.has(o.x)).map(o => ({ x: o.x, r: relAt(HL, o.x, cut) || o.r }));
  return { center: HL, cut, all: around(HL, cut), items, pos: slots(items), sub: 'trung tâm', note: `Tính tới ch. ${fmt(cut)}` };
}

function get(id) {
  let n = nodes.get(id);
  if (!n) {
    const el = document.createElement('button');
    el.type = 'button'; el.className = 'nd'; el.dataset.id = id;
    el.innerHTML = '<b></b><span></span>';
    el.firstChild.textContent = nameOf(id);
    layer.appendChild(el);
    const line = document.createElementNS(NS, 'line');
    line.setAttribute('stroke-linecap', 'round');
    svg.appendChild(line);
    n = { id, el, line, x: cx, y: cy, o: 0, s: 0.5, tx: cx, ty: cy, to: 0, ts: 0.5, pend: null };
    nodes.set(id, n);
  }
  return n;
}
function aim(n, t, at, now) {
  if (at <= now) { n.tx = t.x; n.ty = t.y; n.to = t.o; n.ts = t.s; n.pend = null; }
  else n.pend = { t, at };
}
function setRel(n, r) {
  const t = T[r.g];
  n.el.style.setProperty('--c', t.color);
  n.el.lastChild.textContent = r.sub;
  n.el.title = nameOf(n.id) + ' · ' + r.label + (r.note ? ' (' + r.note + ')' : '');
  n.el.setAttribute('aria-label', 'Đưa ' + nameOf(n.id) + ' vào giữa');
  n.line.style.stroke = t.color;
  n.line.setAttribute('stroke-width', t.w);
  if (t.dash) n.line.setAttribute('stroke-dasharray', t.dash); else n.line.removeAttribute('stroke-dasharray');
}

function apply(base, stagger) {
  const now = performance.now(), seen = new Set([view.center]);
  const c = get(view.center);
  c.el.classList.add('c'); c.el.lastChild.textContent = view.sub; c.el.removeAttribute('title'); c.el.removeAttribute('aria-label');
  if (c.o < 0.05) { c.x = cx; c.y = cy; }
  aim(c, { x: cx, y: cy, o: 1, s: small.matches ? 1.12 : 1.22 }, now, now);
  let i = 0;
  view.items.forEach(o => {
    const n = get(o.x), p = view.pos[o.x];
    seen.add(o.x);
    n.el.classList.remove('c');
    setRel(n, o.r);
    const t = { x: p.x, y: p.y, o: 1, s: 1 };
    if (n.to > 0 && n.o > 0.3) aim(n, t, now, now);
    else {
      if (n.o < 0.05) { n.x = c.x; n.y = c.y; n.s = 0.4; }
      aim(n, t, now + base + (i++) * stagger, now);
    }
  });
  nodes.forEach(n => {
    if (seen.has(n.id)) return;
    n.el.classList.remove('c');
    aim(n, { x: n.tx, y: n.ty, o: 0, s: 0.7 }, now, now);
  });
  kick();
}

let raf = 0, last = 0;
function kick() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } }
function tick(now) {
  const dt = Math.min(64, now - last); last = now;
  const k = 1 - Math.exp(-dt / TAU);
  let busy = false;
  nodes.forEach(n => {
    if (n.pend && now >= n.pend.at) { const t = n.pend.t; n.tx = t.x; n.ty = t.y; n.to = t.o; n.ts = t.s; n.pend = null; }
    if (n.pend) busy = true;
    n.x += (n.tx - n.x) * k; n.y += (n.ty - n.y) * k; n.o += (n.to - n.o) * k; n.s += (n.ts - n.s) * k;
    if (Math.abs(n.tx - n.x) > 0.3 || Math.abs(n.ty - n.y) > 0.3 || Math.abs(n.to - n.o) > 0.004 || Math.abs(n.ts - n.s) > 0.002) busy = true;
    else { n.x = n.tx; n.y = n.ty; n.o = n.to; n.s = n.ts; }
    const st = n.el.style;
    st.transform = `translate(${n.x.toFixed(1)}px,${n.y.toFixed(1)}px) translate(-50%,-50%) scale(${n.s.toFixed(3)})`;
    st.opacity = n.o.toFixed(3);
    st.visibility = n.o < 0.01 && n.to === 0 ? 'hidden' : 'visible';
    st.pointerEvents = n.to > 0.5 ? 'auto' : 'none';
  });
  const C = view && nodes.get(view.center);
  nodes.forEach(n => {
    const L = n.line;
    if (!C || n === C || n.o < 0.01) { L.style.opacity = 0; return; }
    L.setAttribute('x1', C.x.toFixed(1)); L.setAttribute('y1', C.y.toFixed(1));
    L.setAttribute('x2', n.x.toFixed(1)); L.setAttribute('y2', n.y.toFixed(1));
    L.style.opacity = (Math.min(n.o, C.o) * 0.85).toFixed(3);
  });
  raf = busy ? requestAnimationFrame(tick) : 0;
}

/* ---------- cột trái: dòng thời gian ---------- */
function renderTimeline() {
  const ai = focus ? focus.arc : cur.arc, a = ARCS[ai], ch = view.cut;
  nowBox.innerHTML = `<b>ch. ${fmt(focus ? ch : chapterOf(cur.arc, cur.k))}</b><span>${esc(a.world)} · Hàn Lập <em>${esc(hlRealm(ch))}</em></span>`;
  [...arcList.children].forEach((li, i) => {
    li.classList.toggle('on', i === ai);
    li.classList.toggle('done', i < ai);
    if (i === ai) {
      const p = plan[i];
      li.querySelector('.bar i').style.width = (focus ? 100 : Math.round(100 * (p.carry.length + cur.k) / Math.max(1, p.total))) + '%';
    }
  });
}

/* ---------- cột phải: chi tiết đối tượng ở giữa ---------- */
function renderDetail(swap) {
  const id = view.center, p = P[id] || { n: id }, cut = view.cut;
  const rl = latest(p.rl, cut), af = latest(p.af, cut), pr = latest(p.p, cut), lk = lookCompose(p.lk, cut);
  const facts = [
    rl && ['Cảnh giới', rl[1] + (rl[2] && rl[2] !== rl[1] ? ' · ' + rl[2] : '') + ` (ch. ${fmt(rl[0])})`],
    af && ['Thân phận, thế lực', af[1] + ` (ch. ${fmt(af[0])})`],
    pr && ['Mô tả', pr[1]],
    ['Ngoại hình', lk || 'Không có mô tả', true],
    ['Xuất hiện', `lần đầu ch. ${fmt(p.f)}` + [p.g, p.r].filter(Boolean).map(v => ' · ' + v).join('')]
  ].filter(Boolean);
  const inGraph = new Set(view.items.map(o => o.x));
  const groups = ORDER.map(g => {
    const L = view.all.filter(o => o.r.g === g).sort((a, b) => b.w - a.w);
    if (!L.length) return '';
    return `<div class="rg" style="--c: ${T[g].color}"><h3>${T[g].label} · ${L.length}</h3><ul>${L.map(o => `<li><button type="button" data-pick="${esc(o.x)}" class="${inGraph.has(o.x) ? 'in' : ''}">${esc(nameOf(o.x))} <span>· ${esc(o.r.label)}</span></button></li>`).join('')}</ul></div>`;
  }).join('');
  const trail = focus ? focus.trail : [HL];
  const crumbs = trail.map((x, j) => j < trail.length - 1
    ? `<button class="crumb" data-crumb="${j}">${esc(nameOf(x))}</button><span style="padding: 0 4px">›</span>`
    : `<b style="color: var(--hi); padding: 4px 2px">${esc(nameOf(x))}</b>`).join('');
  const keepTop = swap ? 0 : detail.scrollTop;
  detail.innerHTML = `${trail.length > 1 ? `<div class="crumbs">${crumbs}</div><button class="reset" data-reset="1">Về Hàn Lập</button>` : ''}
<div><h2>${esc(p.n)}</h2><a class="open" href="/nhan-vat/${encodeURIComponent(id)}">Mở trang nhân vật →</a>${p.a && p.a.length ? `<div class="al">Còn gọi: ${p.a.map(esc).join(', ')}</div>` : ''}</div>
${p.d && p.d <= cut ? `<div class="dead">Đã chết ở ch. ${fmt(p.d)}${p.dn ? ': ' + esc(p.dn) : ''}</div>` : ''}
<div class="kv">${facts.map(f => `<div><small>${f[0]}</small><p>${f[2] ? f[1] : esc(f[1])}</p></div>`).join('')}</div>
<div class="kv"><div><small>Quan hệ · ${view.all.length} người</small><p class="muted">${esc(view.note)}. Viền màu: đang có trên đồ thị. Bấm tên để đưa vào giữa.</p></div></div>
${groups || '<p class="muted">Chưa có quan hệ nào tới chương này.</p>'}`;
  detail.scrollTop = keepTop;
  if (swap) { detail.classList.remove('swap'); void detail.offsetWidth; detail.classList.add('swap'); }
}

/* ---------- đường nối: bấm để xem mọi lần gặp / tương tác của 2 người ---------- */
let hot = null, pairOn = null, pairSeq = 0;
function lineAt(ev) {
  const C = view && nodes.get(view.center);
  if (!C) return null;
  const b = stage.getBoundingClientRect(), px = ev.clientX - b.left, py = ev.clientY - b.top;
  let best = null, bd = 9;
  nodes.forEach(n => {
    if (n === C || n.to < 0.5 || n.o < 0.5) return;
    const dx = n.x - C.x, dy = n.y - C.y, l2 = dx * dx + dy * dy || 1;
    const t = Math.max(0, Math.min(1, ((px - C.x) * dx + (py - C.y) * dy) / l2));
    const d = Math.hypot(px - C.x - t * dx, py - C.y - t * dy);
    if (d < bd) { bd = d; best = n; }
  });
  return best;
}
function markLine(n, on) {
  if (!n) return;
  const r = view.items.find(o => o.x === n.id);
  const w = r ? T[r.r.g].w : 1.5;
  n.line.setAttribute('stroke-width', on ? w + 3 : w);
}
function setHot(n) {
  if (hot === n) return;
  if (hot && (!pairOn || hot.id !== pairOn.b)) markLine(hot, false);
  hot = n;
  if (n) markLine(n, true);
  stage.style.cursor = n ? 'pointer' : '';
}
stage.addEventListener('mousemove', e => setHot(e.target.closest('.nd') ? null : lineAt(e)));
stage.addEventListener('mouseleave', () => setHot(null));
stage.addEventListener('click', e => {
  if (e.target.closest('.nd')) return;
  const n = lineAt(e);
  if (n) showPair(view.center, n.id);
});

const GMAP = { su: 'su', than: 'than', dong: 'dong', thu: 'thu' };
async function showPair(a, b) {
  const seq = ++pairSeq, cut = view.cut;
  if (pairOn) { const o = nodes.get(pairOn.b); if (o) markLine(o, false); }
  pairOn = { a, b, cut };
  const nb = nodes.get(b);
  if (nb) markLine(nb, true);
  detail.innerHTML = `<button class="reset" data-unpair="1">← ${esc(nameOf(a))}</button><p class="muted">Đang nạp các lần tương tác…</p>`;
  let d;
  try {
    const res = await fetch(`/api/cap.json?a=${encodeURIComponent(a)}&b=${encodeURIComponent(b)}`, { credentials: 'same-origin' });
    if (!res.ok) throw new Error('HTTP ' + res.status);
    d = await res.json();
  } catch (err) {
    if (seq === pairSeq) detail.insertAdjacentHTML('beforeend', `<p class="muted">Không nạp được (${esc(err.message)}).</p>`);
    return;
  }
  if (seq !== pairSeq || !pairOn) return;
  const shown = d.items.filter(x => x.goc <= cut), later = d.items.length - shown.length;
  const nEv = shown.filter(x => x.k === 'ev').length, nRel = shown.length - nEv;
  const li = x => {
    if (x.k === 'ev') {
      const roles = [x.ra && `${esc(d.a.name)}: ${esc(x.ra)}`, x.rb && `${esc(d.b.name)}: ${esc(x.rb)}`].filter(Boolean).join(' · ');
      const loc = x.loc ? ` · tại ${x.loc_url ? `<a href="${esc(x.loc_url)}">${esc(x.loc)}</a>` : esc(x.loc)}` : '';
      return `<li class="pev"><span class="when">ch. ${fmt(x.goc)}</span><div><b>${esc(x.name)}</b>${x.type ? `<em> · ${esc(x.type)}</em>` : ''}`
        + `${roles ? `<small>${roles}</small>` : ''}${x.outcome ? `<p>${esc(x.outcome)}</p>` : ''}${loc ? `<small>${loc.slice(3)}</small>` : ''}</div></li>`;
    }
    const t = T[GMAP[x.group] || 'khac'];
    const head = x.rel && x.rel !== x.note ? `<b style="color:${t.color}">${esc(x.rel)}</b>${x.note ? ' · ' + esc(x.note) : ''}` : `<b style="color:${t.color}">${esc(x.note || x.rel || 'liên quan')}</b>`;
    return `<li class="prel" style="--c:${t.color}"><span class="when">ch. ${fmt(x.goc)}</span><div><span class="tag">Quan hệ</span> ${head}`
      + `${x.quote ? `<q>${esc(x.quote)}</q>` : ''}${x.inferred ? '<small>suy luận</small>' : ''}</div></li>`;
  };
  detail.innerHTML = `<button class="reset" data-unpair="1">← ${esc(nameOf(a))}</button>
<div><small class="pk">Tương tác 2 người</small><h2 class="ph2"><button type="button" data-pick="${esc(a)}">${esc(d.a.name)}</button> <span>⇄</span> <button type="button" data-pick="${esc(b)}">${esc(d.b.name)}</button></h2></div>
<p class="muted">${nEv} sự kiện cùng tham gia · ${nRel} ghi nhận quan hệ · tính tới ch. ${fmt(cut)}${later ? ` (còn ${later} mục sau mốc này, cuộn tiếp để xem)` : ''}</p>
${shown.length ? `<ol class="plist">${shown.map(li).join('')}</ol>` : '<p class="muted">Chưa có ghi nhận nào tới chương này.</p>'}`;
  detail.scrollTop = 0;
  detail.classList.remove('swap'); void detail.offsetWidth; detail.classList.add('swap');
}
function closePair() {
  if (!pairOn) return;
  const o = nodes.get(pairOn.b);
  pairOn = null; pairSeq++;
  if (o) markLine(o, false);
}

function renderHint() {
  let t = '';
  if (!focus) {
    const p = plan[cur.arc];
    if (cur.k < p.fresh.length) t = `Cuộn để gặp thêm người · ${p.carry.length + cur.k}/${p.total}`;
    else if (cur.arc < ARCS.length - 1) t = 'Cuộn tiếp sang arc sau';
  }
  hint.innerHTML = t ? `<span>${t}</span><i>↓</i>` : '';
  hint.style.opacity = t ? 1 : 0;
}

function render(base, stagger) {
  view = makeView();
  apply(base, stagger);
  const keepPair = pairOn && pairOn.a === view.center && view.items.some(o => o.x === pairOn.b);
  if (keepPair) { markLine(nodes.get(pairOn.b), true); if (view.cut !== pairOn.cut) showPair(pairOn.a, pairOn.b); }
  else { closePair(); renderDetail(view.center !== shownCenter); }
  shownCenter = view.center;
  renderTimeline();
  renderHint();
}

/* ---------- cuộn, bấm ---------- */
function readScroll() {
  const y = -scrolly.getBoundingClientRect().top;
  return steps[Math.max(0, Math.min(steps.length - 1, Math.floor(y / stepH)))];
}
function onScroll() {
  const [a, k] = readScroll();
  if (a === cur.arc && k === cur.k) return;
  const arcChanged = a !== cur.arc;
  cur = { arc: a, k };
  if (focus) {
    if (focus.arc === a) return;
    focus = null;
  }
  render(arcChanged ? 260 : 0, 70);
}
function pick(id) {
  if (id === HL) focus = null;
  else if (!focus) focus = { arc: cur.arc, trail: [HL, id] };
  else {
    const i = focus.trail.indexOf(id);
    focus.trail = i >= 0 ? focus.trail.slice(0, i + 1) : focus.trail.concat([id]);
    if (focus.trail.length === 1) focus = null;
  }
  render(480, 90);
}

arcList.addEventListener('click', e => {
  const b = e.target.closest('[data-go]');
  if (!b) return;
  const top = scrolly.getBoundingClientRect().top + scrollY + arcStart[+b.dataset.go] * stepH + 2;
  scrollTo({ top, behavior: reduce ? 'auto' : 'smooth' });
});
layer.addEventListener('click', e => {
  const b = e.target.closest('.nd');
  if (b && !b.classList.contains('c')) pick(b.dataset.id);
});
detail.addEventListener('click', e => {
  const b = e.target.closest('[data-pick],[data-crumb],[data-reset],[data-unpair]');
  if (!b) return;
  if (b.dataset.unpair) { closePair(); renderDetail(true); }
  else if (b.dataset.pick) { if (b.dataset.pick !== view.center) { closePair(); pick(b.dataset.pick); } else { closePair(); renderDetail(true); } }
  else if (b.dataset.crumb !== undefined) pick(focus.trail[+b.dataset.crumb]);
  else pick(HL);
});

let queued = false;
addEventListener('scroll', () => {
  if (queued) return;
  queued = true;
  requestAnimationFrame(() => { queued = false; onScroll(); });
}, { passive: true });

/* Chú thích hướng dẫn: cuộn vào đồ thị (tiêu đề đã khuất) thì bay xuống đáy cột trái, dưới phần chú thích đường nét */
const tipTop = $('gtip'), tipSide = $('gtip-side');
let tipOn = false;
function syncTip() {
  const on = scrolly.getBoundingClientRect().top <= 0 && !small.matches;
  if (on === tipOn) return;
  tipOn = on;
  if (on) {
    const a = tipTop.getBoundingClientRect(), b = tipSide.getBoundingClientRect();
    tipSide.style.transition = 'none';
    tipSide.style.transform = reduce ? 'none' : `translate(${Math.round(a.left - b.left)}px, ${Math.round(8 - b.top)}px)`;
    tipSide.style.opacity = reduce ? '1' : '0.9';
    tipSide.getBoundingClientRect();
    tipSide.style.transition = reduce ? 'none' : 'transform .75s cubic-bezier(.2,.8,.2,1)';
    tipSide.style.transform = 'none';
    tipSide.style.opacity = '1';
  } else {
    tipSide.style.transition = 'opacity .25s';
    tipSide.style.opacity = '0';
  }
}
addEventListener('scroll', syncTip, { passive: true });
addEventListener('resize', syncTip);

const ro = new ResizeObserver(() => {
  measure();
  if (view) { view = makeView(); apply(0, 0); }
});
ro.observe(stage);

measure();
onScroll();
syncTip();
const start = decodeURIComponent(location.hash.slice(1));
if (start && start !== HL && P[start]) {
  /* Mở từ trang nhân vật: nhảy tới arc người này có nhiều bản ghi quan hệ NHẤT trong chính arc đó (bằng nhau lấy arc sớm hơn).
     Không dùng quan hệ lũy kế: lũy kế thì arc cuối luôn thoả, ai cũng bị đưa tới arc cuối. */
  let ai = -1, best = 0;
  ARCS.forEach((a, i) => {
    let n = 0;
    for (const x of nbr.get(start) || []) { const r = relAt(start, x, a.ch1, a.ch0); if (r) n += r.n; }
    if (n > best) { best = n; ai = i; }
  });
  if (ai < 0) {                                   /* không có quan hệ trong arc nào: arc cuối có quan hệ lũy kế */
    ai = ARCS.length - 1;
    while (ai > 0 && !around(start, ARCS[ai].ch1).length) ai--;
  }
  scrollTo({ top: scrolly.getBoundingClientRect().top + scrollY + arcStart[ai] * stepH + 2, behavior: 'instant' });
  onScroll();
  focus = null;
  if (cur.arc !== ai) cur = { arc: ai, k: plan[ai].fresh.length };
  pick(start);
}
})();
