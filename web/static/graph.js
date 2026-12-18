/* Màn Mạng quan hệ: chuyển từ design/mockup/graph.html, dữ liệu từ /api/quan-he.json (đã cắt theo chương đang đọc). */
(async () => {
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmt = n => n.toLocaleString('vi-VN');

/* ---------- nạp dữ liệu ---------- */
let D;
try {
  const res = await fetch('/api/quan-he.json', { credentials: 'same-origin' });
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
  su: { label: 'Sư môn', color: '#8fb8ff', w: 2, dash: '' },
  than: { label: 'Thân tình', color: '#ff8fc8', w: 3, dash: '' },
  dong: { label: 'Đồng minh', color: '#6fd39a', w: 3, dash: '1 6' },
  thu: { label: 'Kẻ thù', color: '#ff6b6b', w: 2, dash: '7 6' },
  khac: { label: 'Khác', color: '#a7b0bf', w: 1.5, dash: '3 5' }
};
const ORDER = ['su', 'than', 'dong', 'thu', 'khac'];
/* Mỗi nhóm một cung trên elip (độ, trục y hướng xuống) */
const SEC = { su: [198, 270], than: [270, 342], thu: [342, 414], khac: [54, 126], dong: [126, 198] };
/* Ghi chú trích xuất, không phải vai trò */
const META = /nhắc đến|nhắc tới|không rõ|suy luận|gián tiếp/i;
const INV = { 'sư phụ': 'đệ tử', 'đệ tử': 'sư phụ', 'cha mẹ': 'con', 'con': 'cha mẹ', 'chủ sở hữu': 'thuộc quyền', 'thành viên': 'có thành viên' };
const SMALL = matchMedia('(max-width: 1000px)').matches;
const CAP = SMALL ? 10 : 16, SECCAP = SMALL ? 3 : 5;
const grp = g => (g in SEC ? g : 'khac');
const key = (a, b) => (a < b ? a + '|' + b : b + '|' + a);
const nameOf = id => (P[id] ? P[id].n : id);

/* ---------- chỉ mục quan hệ ---------- */
const pairs = new Map(), nbr = new Map();
D.rels.forEach(([s, t, g, rel, ch, note]) => {
  const k = key(s, t);
  if (!pairs.has(k)) pairs.set(k, []);
  pairs.get(k).push({ s, t, g: grp(g), rel, ch, note });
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
    const cnt = {};
    for (const e of L) { if (e.ch > cut) break; if (e.ch >= from && e.g !== 'khac') { cnt[e.g] = (cnt[e.g] || 0) + 1; if (cnt[e.g] >= (cnt.best ? cnt[cnt.best] : 0)) { cnt.best = e.g; cnt.rec = e; } } }
    if (cnt.rec) r = Object.assign({}, cnt.rec, { note: cnt.rec.note });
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
}

function slots(items) {
  const g = {}, pos = {};
  items.forEach(o => (g[o.r.g] = g[o.r.g] || []).push(o));
  Object.keys(g).forEach(t => {
    const L = g[t], [a0, a1] = SEC[t], m = 8, span = a1 - a0 - 2 * m;
    L.forEach((o, j) => {
      const a = (a0 + m + (j + 0.5) * span / L.length) * Math.PI / 180;
      const f = L.length > 3 && j % 2 ? 0.66 : 1;
      pos[o.x] = { x: cx + rx * f * Math.cos(a), y: cy + ry * f * Math.sin(a) };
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
  n.line.setAttribute('stroke', t.color);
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
  const rl = latest(p.rl, cut), af = latest(p.af, cut), pr = latest(p.p, cut);
  const facts = [
    rl && ['Cảnh giới', rl[1] + (rl[2] && rl[2] !== rl[1] ? ' · ' + rl[2] : '') + ` (ch. ${fmt(rl[0])})`],
    af && ['Thân phận, thế lực', af[1] + ` (ch. ${fmt(af[0])})`],
    pr && ['Mô tả', pr[1]],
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
    : `<b style="color: #ffffff; padding: 4px 2px">${esc(nameOf(x))}</b>`).join('');
  const keepTop = swap ? 0 : detail.scrollTop;
  detail.innerHTML = `${trail.length > 1 ? `<div class="crumbs">${crumbs}</div><button class="reset" data-reset="1">Về Hàn Lập</button>` : ''}
<div><h2>${esc(p.n)}</h2><a class="open" href="/nhan-vat/${encodeURIComponent(id)}">Mở trang nhân vật →</a>${p.a && p.a.length ? `<div class="al">Còn gọi: ${p.a.map(esc).join(', ')}</div>` : ''}</div>
${p.d && p.d <= cut ? `<div class="dead">Tử vong ch. ${fmt(p.d)}${p.dn ? ': ' + esc(p.dn) : ''}</div>` : ''}
<div class="kv">${facts.map(f => `<div><small>${f[0]}</small><p>${esc(f[1])}</p></div>`).join('')}</div>
<div class="kv"><div><small>Quan hệ · ${view.all.length} người</small><p class="muted">${esc(view.note)}. Viền màu: đang có trên đồ thị. Bấm tên để đưa vào giữa.</p></div></div>
${groups || '<p class="muted">Chưa có quan hệ nào tới chương này.</p>'}`;
  detail.scrollTop = keepTop;
  if (swap) { detail.classList.remove('swap'); void detail.offsetWidth; detail.classList.add('swap'); }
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
  renderDetail(view.center !== shownCenter);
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
  const b = e.target.closest('[data-pick],[data-crumb],[data-reset]');
  if (!b) return;
  if (b.dataset.pick) { if (b.dataset.pick !== view.center) pick(b.dataset.pick); }
  else if (b.dataset.crumb !== undefined) pick(focus.trail[+b.dataset.crumb]);
  else pick(HL);
});

let queued = false;
addEventListener('scroll', () => {
  if (queued) return;
  queued = true;
  requestAnimationFrame(() => { queued = false; onScroll(); });
}, { passive: true });

const ro = new ResizeObserver(() => {
  measure();
  if (view) { view = makeView(); apply(0, 0); }
});
ro.observe(stage);

measure();
onScroll();
const start = decodeURIComponent(location.hash.slice(1));
if (start && start !== HL && P[start]) {
  /* Mở từ trang nhân vật: arc ở đầu trang thường chưa có người này, nên nhảy tới arc cuối họ đã có quan hệ (tính lũy kế = đầy đủ nhất) */
  let ai = ARCS.length - 1;
  while (ai > 0 && !around(start, ARCS[ai].ch1).length) ai--;
  scrollTo({ top: scrolly.getBoundingClientRect().top + scrollY + arcStart[ai] * stepH + 2, behavior: 'instant' });
  onScroll();
  focus = null;
  if (cur.arc !== ai) cur = { arc: ai, k: plan[ai].fresh.length };
  pick(start);
}
})();
