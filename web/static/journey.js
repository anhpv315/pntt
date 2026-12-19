/* Trục Hành trình Hàn Lập (trang chủ), có zoom. Dữ liệu: <script id="jdata"> do máy chủ cắt theo chương đang đọc.
   Bố cục theo design/mockup/main.html: nền chia giới, dải vùng đất, dải thế lực, người ở trên,
   ray cảnh giới ở giữa, vật ở dưới, trục chương, bản đồ thu nhỏ.
   Khung xem [lo, hi] (chương): Ctrl + lăn chuột / chụm để zoom, kéo để di chuyển, nhấp đúp phóng to,
   nút và chip arc trên thanh công cụ, phím + − ← → 0. Thẻ được chọn theo khung: ai xuất hiện nhiều
   trong khung thì được ưu tiên, zoom sâu thì có chỗ cho nhiều thẻ hơn. */
{
const box = document.getElementById('journey');
const tool = document.getElementById('jtool');
const mini = document.getElementById('jmini');
const J = JSON.parse(document.getElementById('jdata').textContent);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const N = Math.max(2, J.N), MINSPAN = 20, SWEEP = 2.4;
/* Màu lấy từ biến CSS của theme (site.css) nên đổi theme không cần vẽ lại */
const REALM_I = ['Phàm nhân', 'Luyện Khí', 'Trúc Cơ', 'Kết Đan', 'Nguyên Anh', 'Hóa Thần', 'Luyện Hư', 'Hợp Thể', 'Đại Thừa'];
const realmIdx = name => { const i = REALM_I.indexOf(name); return i < 0 ? 9 : i; };
const WORLD = { 'Nhân giới': 'var(--w-nhan)', 'Linh giới': 'var(--w-linh)', 'Ma giới': 'var(--w-ma)', 'Tiên giới': 'var(--w-tien)', 'Thánh giới': 'var(--w-tien)' };
const GROUP = { su: 'var(--su)', than: 'var(--than)', dong: 'var(--dong)', thu: 'var(--thu)', member: 'var(--gold)', owner: 'var(--gold)', other: 'var(--other)' };
const fmt = n => Math.round(n).toLocaleString('vi-VN');
const tone = k => [`var(--t-${k})`, `var(--t-${k}-bg)`];
const thingColor = t => tone(t.etype === 'technique' ? 'tech' : t.etype === 'creature' ? (/trùng/i.test(t.type) ? 'bug' : 'beast')
  : t.etype === 'location' ? 'place' : 'item');

let lo = 1, hi = N;                 // khung đang xem
let intro = !reduce;                // lần đầu: vạch quét
/* quay lại trang (Back): khôi phục đoạn đang zoom và vị trí cuộn đã lưu trong history.state */
const saved = history.state && history.state.jN === N ? history.state : null;
if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
if (saved && saved.jv) { lo = saved.jv[0]; hi = saved.jv[1]; intro = false; }
let saveT = 0;
const save = () => {
  clearTimeout(saveT);
  saveT = setTimeout(() => { try { history.replaceState({ ...(history.state || {}), jN: N, jv: [lo, hi], y: Math.round(scrollY) }, ''); } catch (e) {} }, 250);
};
addEventListener('scroll', save, { passive: true });
let W = 0;
const PAD = 8;

function el(tag, cls, style, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (style) Object.assign(e.style, style);
  if (text != null) e.textContent = text;
  return e;
}
const X = ch => PAD + (ch - lo) / (hi - lo) * (W - 2 * PAD);
const CH = x => lo + (x - PAD) / (W - 2 * PAD) * (hi - lo);
const clampView = (a, b) => {
  const s = Math.max(MINSPAN, Math.min(N - 1, b - a));
  a = Math.max(1, Math.min(N - s, a));
  return [a, a + s];
};

/* Xếp thẻ theo độ ưu tiên vào `max` làn, không đè nhau; thẻ không còn chỗ thì bỏ. */
function lanes(items, w, max) {
  const L = Array.from({ length: max }, () => []), placed = [];
  for (const it of items) {
    const cx = Math.min(W - PAD - w / 2, Math.max(PAD + w / 2, X(it.at)));
    const a = cx - w / 2 - 6, b = cx + w / 2 + 6;
    const k = L.findIndex(l => l.every(([p, q]) => b <= p || a >= q));
    if (k < 0) continue;
    L[k].push([a, b]);
    placed.push({ it, cx, lane: k });
  }
  return placed;
}

/* Chọn người/vật cho khung hiện tại */
function pick() {
  const ppl = [];
  for (const p of J.people) {
    let k = 0, at = 0;
    for (const c of p.ev) if (c >= lo && c <= hi) { if (!k) at = c; k++; }
    if (k) ppl.push({ ...p, at, k, w: k * 10 + Math.log1p(p.n) });
  }
  ppl.sort((a, b) => b.w - a.w);
  const thg = J.things.filter(t => t.a >= lo && t.a <= hi).map(t => ({ ...t, at: t.a, w: t.n }));
  thg.sort((a, b) => b.w - a.w);
  return { ppl, thg };
}

/* Chiều cao trục: vừa khít màn hình khi đã cuộn qua thanh menu (từ tiêu đề trang tới hàng chú thích). */
function fitHeight() {
  const bar = document.querySelector('.top');
  const foot = document.querySelector('.jfoot') || box;
  const r = box.getBoundingClientRect();
  const above = r.top + scrollY - (bar ? bar.offsetHeight : 0);
  const below = foot.getBoundingClientRect().bottom - r.bottom;
  return Math.max(320, Math.min(1100, Math.floor(innerHeight - above - below - 4)));
}

function layout() {
  const small = W < 900, H = fitHeight();
  const fixed = 100 + 26 + 76 + 18 + 34;      // vùng đất + thế lực, khe trên ray, ray + nhãn chuyển giới, khe, trục
  // người tối đa 3 làn, vật tối đa 2 làn (chỉ những vật tiêu biểu nhất của đoạn; zoom vào để thấy thêm).
  // Màn thấp: bớt làn vật trước, rồi đến làn người.
  let PL = small ? 2 : 3, TL = Math.min(2, PL), pitch;
  for (;;) {
    pitch = (H - fixed) / (PL + TL);
    if (pitch - 10 >= 38 || PL + TL === 2) break;
    if (TL >= PL && TL > 1) TL--; else if (PL > 1) PL--; else TL--;
  }
  const card = Math.max(34, Math.min(54, Math.floor(pitch - 10)));
  // thẻ đã đủ to thì phần dư dồn vào khoảng cách giữa các làn: trục cao đúng bằng khoảng trống
  const gap = Math.max(6, Math.floor((H - fixed - (PL + TL) * card) / (PL + TL)) + 0);
  const g = { PW: small ? 120 : 150, PH: card, TW: small ? 130 : 170, TH: card, PL, TL, gap, tight: card < 46 };
  g.yReg = 30; g.yFac = 60; g.yPpl = 100;
  g.yRail = g.yPpl + g.PL * (g.PH + gap) + 26 - gap;
  g.yThg = g.yRail + 76;   // chừa 2 dòng nhãn chuyển giới dưới ray
  g.yAxis = Math.max(g.yThg + g.TL * (g.TH + gap) - gap + 18, H - 34);
  g.H = g.yAxis + 34;
  return g;
}

/* Vẽ toàn bộ. cards: có vẽ thẻ không (khi đang trượt zoom thì không); pop: thẻ bật lên theo thứ tự trái → phải */
function draw(cards = true, pop = false) {
  W = box.clientWidth;
  if (!W) return;
  const g = layout();
  box.textContent = '';
  box.style.height = g.H + 'px';
  drawnH = fitHeight();
  box.classList.toggle('tight', g.tight);
  box.classList.toggle('anim', intro);
  box.classList.toggle('pop', pop && !intro && !reduce);
  box.classList.toggle('zoomed', hi - lo < N - 1.5);
  const sweepD = x => (intro ? 0.15 + SWEEP * (x / W) : pop ? 0.05 + 0.35 * (x / W) : 0);
  const seg = (a, b) => [X(Math.max(a, lo)), X(Math.min(b + 1, hi))];

  /* nền theo giới, vạch ngăn, nhãn chuyển giới */
  const labels = [];
  let lastLabel = -1e9;
  const verb = (from, to, i) => from === 'Nhân giới' && to === 'Linh giới' && i === 1 ? 'Phi thăng ' : to === 'Nhân giới' ? 'Về ' : 'Sang ';
  J.worlds.forEach((w, i) => {
    if (w.b < lo || w.a > hi) return;
    const [a, b] = seg(w.a, w.b);
    const band = el('div', 'j-band', { left: a + 'px', width: Math.max(2, b - a) + 'px', height: g.yAxis + 'px',
      background: WORLD[w.name] || 'var(--w-nhan)', animationDelay: sweepD(a) + 's' });
    if (b - a > 70) band.appendChild(el('span', 'j-world', null, w.name));
    box.appendChild(band);
    if (i && w.a >= lo) {
      const x = X(w.a);
      box.appendChild(el('div', 'j-div', { left: x + 'px', height: g.yAxis + 'px', animationDelay: sweepD(x) + 's' }));
      const second = x - lastLabel < 130;
      labels.push(el('div', 'j-ascend', { left: x + 'px', top: (g.yRail + 36 + (second ? 16 : 0)) + 'px', animationDelay: (sweepD(x) + 0.3) + 's' },
        verb(J.worlds[i - 1].name, w.name, i) + w.name));
      lastLabel = second ? -1e9 : x;
    }
  });
  labels.forEach(l => box.appendChild(l));

  /* hàng vùng đất, thế lực, ray cảnh giới */
  const row = (cls, top, h) => { const r = el('div', 'j-row ' + cls, { top: top + 'px', height: h + 'px', animationDuration: SWEEP + 's' }); box.appendChild(r); return r; };
  const reg = row('j-regs', g.yReg, 22);
  J.regions.forEach(r => {
    if (r.b < lo || r.a > hi) return;
    const [a, b] = seg(r.a, r.b);
    const s = el('div', 'j-reg', { left: a + 'px', width: Math.max(2, b - a - 3) + 'px' }, b - a > 40 ? r.name : '');
    s.title = `${r.name} · ch. ${fmt(r.a)}–${fmt(r.b)}`;
    reg.appendChild(s);
  });
  const fac = row('j-facs', g.yFac, 22);
  J.factions.forEach(f => {
    if (f.b < lo || f.a > hi) return;
    const [a, b] = seg(f.a, f.b);
    const s = el('a', 'j-fac', { left: a + 'px', width: Math.max(4, b - a - 3) + 'px' }, b - a > 50 ? f.name : '');
    s.href = '/thuc-the/' + encodeURIComponent(f.id);
    s.title = `${f.name} · ch. ${fmt(f.a)}–${fmt(f.b)}`;
    fac.appendChild(s);
  });
  const rail = row('j-rail', g.yRail, 30);
  J.realms.forEach((r, i) => {
    if (r.b < lo || r.a > hi) return;
    const [a, b] = seg(r.a, r.b), w = b - a;
    const ri = realmIdx(r.name);
    const s = el('div', 'j-seg', { left: a + 'px', width: Math.max(2, w) + 'px', background: `var(--r${ri})`, color: `var(--ri${ri})` },
      w > 70 ? r.name : w > 34 ? r.name.split(' ')[0].slice(0, 4) + '.' : '');
    const first = i === 0 && lo <= 1.5, last = i === J.realms.length - 1 && hi >= N - 0.5;
    s.style.borderRadius = `${first ? 15 : 0}px ${last ? 15 : 0}px ${last ? 15 : 0}px ${first ? 15 : 0}px`;
    s.title = `${r.name} · từ ch. ${fmt(r.a)}`;
    rail.appendChild(s);
  });
  if (hi >= N - 0.5) box.appendChild(el('div', 'j-now', { left: X(N) + 'px', top: (g.yRail + 15) + 'px', animationDelay: (intro ? SWEEP + 0.15 : 0) + 's' }));

  /* lớp tô sáng khi rê chuột */
  const hl = el('div', 'j-hl', { top: '0px', height: g.yAxis + 'px' });
  box.appendChild(hl);
  let cur = null;
  const show = (a, b, card) => {
    if (cur) cur.classList.remove('on');
    cur = card; card.classList.add('on'); box.classList.add('focus');
    const xa = X(Math.max(a, lo)), xb = X(Math.min(b, hi));
    hl.style.left = xa + 'px'; hl.style.width = Math.max(3, xb - xa) + 'px'; hl.classList.add('on');
  };
  const hide = () => { hl.classList.remove('on'); box.classList.remove('focus'); if (cur) cur.classList.remove('on'); cur = null; };
  const hover = (card, a, b) => {
    card.addEventListener('mouseenter', () => show(a, b, card));
    card.addEventListener('focus', () => show(a, b, card));
    card.addEventListener('mouseleave', hide);
    card.addEventListener('blur', hide);
  };

  let counts = null;
  if (cards) {
    const { ppl, thg } = pick();
    const pp = lanes(ppl, g.PW, g.PL), tp = lanes(thg, g.TW, g.TL);
    counts = [pp.length, tp.length, ppl.length, thg.length];
    const zoomed = hi - lo < N - 2;
    pp.forEach(({ it, cx, lane }) => {
      const top = g.yRail - 26 - (lane + 1) * (g.PH + g.gap) + g.gap, x = X(it.at), c = GROUP[it.g] || GROUP.other;
      const stem = el('div', 'j-stem up', { left: x + 'px', top: (top + g.PH) + 'px', height: (g.yRail - top - g.PH) + 'px', background: c, animationDelay: sweepD(x) + 's' });
      const card = el('a', 'j-card', { left: (cx - g.PW / 2) + 'px', top: top + 'px', width: g.PW + 'px', height: g.PH + 'px',
        borderColor: c, background: 'var(--card-c)', animationDelay: (sweepD(x) + 0.15) + 's' });
      card.href = '/nhan-vat/' + encodeURIComponent(it.id);
      card.appendChild(el('b', null, null, it.name));
      card.appendChild(el('span', null, null, (it.role || 'đồng hành') + (zoomed ? ` · ${it.k} lần` : '') + (it.dead ? ' · mất ch. ' + fmt(it.dead) : '')));
      card.title = `${it.name} · ${it.n} sự kiện cùng Hàn Lập (ch. ${fmt(it.a)}–${fmt(it.b)})${zoomed ? `, ${it.k} trong đoạn đang xem` : ''}`;
      hover(card, it.a, it.b);
      box.append(stem, card);
    });
    tp.forEach(({ it, cx, lane }) => {
      const top = g.yThg + lane * (g.TH + g.gap), x = X(it.at), [c, bg] = thingColor(it);
      const stem = el('div', 'j-stem down', { left: x + 'px', top: (g.yRail + 30) + 'px', height: (top - g.yRail - 30) + 'px', background: c, animationDelay: sweepD(x) + 's' });
      const card = el('a', 'j-card', { left: (cx - g.TW / 2) + 'px', top: top + 'px', width: g.TW + 'px', height: g.TH + 'px',
        borderColor: c, background: bg, animationDelay: (sweepD(x) + 0.15) + 's' });
      card.href = '/thuc-the/' + encodeURIComponent(it.id);
      card.appendChild(el('b', null, null, it.name));
      card.appendChild(el('span', null, null, `${it.type || ''} · ch. ${fmt(it.a)}`));
      card.title = `${it.name} · về tay Hàn Lập ở ch. ${fmt(it.a)}`;
      hover(card, it.a, N);
      box.append(stem, card);
    });
  }

  /* trục chương */
  box.appendChild(el('div', 'j-axis', { top: g.yAxis + 'px', left: PAD + 'px', width: (W - 2 * PAD) + 'px' }));
  const span = hi - lo;
  const step = [5, 10, 20, 25, 50, 100, 200, 250, 500, 1000].find(s => (span / s) * 90 < W) || 1000;
  for (let t = Math.ceil(lo / step) * step; t <= hi; t += step) {
    const x = X(t);
    if (t < 1 || x < PAD + 50 || x > W - PAD - 60) continue;
    const a = el('a', 'j-tick', { left: x + 'px', top: (g.yAxis + 8) + 'px', transform: 'translateX(-50%)' }, 'ch. ' + fmt(t));
    a.href = '/chuong/' + t;
    box.appendChild(a);
  }
  [[lo, 'none'], [hi, 'translateX(-100%)']].forEach(([t, tr]) => {
    const a = el('a', 'j-tick end', { left: X(t) + 'px', top: (g.yAxis + 8) + 'px', transform: tr }, 'ch. ' + fmt(t));
    a.href = '/chuong/' + Math.round(t);
    box.appendChild(a);
  });

  if (intro) {
    const sw = el('div', 'j-sweep', { height: g.yAxis + 'px', animationDuration: SWEEP + 's' });
    sw.style.setProperty('--to', X(N) + 'px');
    box.appendChild(sw);
  }
  if (counts) { status(counts); save(); }
  else status(null);
  drawMini();
}

/* ---------- thanh công cụ ---------- */
tool.innerHTML = `<div class="jz" role="group" aria-label="Zoom">
  <button type="button" class="btn ghost" data-z="out" aria-label="Thu nhỏ" title="Thu nhỏ (phím −)">−</button>
  <button type="button" class="btn ghost" data-z="in" aria-label="Phóng to" title="Phóng to (phím +)">+</button>
  <button type="button" class="btn ghost" data-z="all" title="Toàn truyện (phím 0)">Toàn truyện</button>
</div>
<div class="jarcs" role="group" aria-label="Zoom vào arc"></div>`;
const arcBox = tool.querySelector('.jarcs');
const arcSpan = a => [a.a, Math.max(a.b, a.a + MINSPAN)];
J.arcs.forEach((a, i) => {
  const b = el('button', 'jarc', null, `${i + 1} · ${a.name}`);
  b.type = 'button';
  b.title = `Zoom vào ch. ${fmt(a.a)}–${fmt(a.b)}`;
  b.addEventListener('click', () => zoomTo(...arcSpan(a)));
  arcBox.appendChild(b);
});
const stat = document.getElementById('jstat');
let drawnH = 0;
let lastCounts = [0, 0, 0, 0];
function status(c) {
  if (c) lastCounts = c;
  const [p, t, pa, ta] = lastCounts, all = hi - lo >= N - 1.5;
  stat.textContent = `ch. ${fmt(lo)}–${fmt(hi)}${all ? ' (toàn bộ)' : ''} · hiện ${p}/${pa} người, ${t}/${ta} vật`;
  [...arcBox.children].forEach((b, i) => {
    const [a, z] = arcSpan(J.arcs[i]);
    b.classList.toggle('on', !all && Math.abs(a - lo) < 3 && Math.abs(z - hi) < 3);
  });
}
tool.addEventListener('click', e => {
  const b = e.target.closest('[data-z]');
  if (!b) return;
  const c = (lo + hi) / 2, s = hi - lo;
  if (b.dataset.z === 'in') zoomTo(c - s / 4, c + s / 4);
  else if (b.dataset.z === 'out') zoomTo(c - s, c + s);
  else zoomTo(1, N);
});

/* ---------- bản đồ thu nhỏ ---------- */
function drawMini() {
  if (!mini) return;
  mini.textContent = '';
  const mw = mini.clientWidth, mx = ch => PAD + (ch - 1) / (N - 1) * (mw - 2 * PAD);
  J.realms.forEach(r => {
    const a = mx(r.a), b = mx(Math.min(r.b + 1, N));
    mini.appendChild(el('div', 'jm-seg', { left: a + 'px', width: Math.max(1, b - a) + 'px', background: `var(--r${realmIdx(r.name)})` }));
  });
  J.arcs.forEach(a => mini.appendChild(el('div', 'jm-tick', { left: mx(a.a) + 'px' })));
  const win = el('div', 'jm-win', { left: mx(lo) + 'px', width: Math.max(6, mx(hi) - mx(lo)) + 'px' });
  mini.appendChild(win);
}
if (mini) {
  let drag = null;
  const chAt = e => { const r = mini.getBoundingClientRect(); return 1 + (e.clientX - r.left - PAD) / (r.width - 2 * PAD) * (N - 1); };
  mini.addEventListener('pointerdown', e => {
    intro = false;
    const c = chAt(e), s = hi - lo;
    if (c < lo || c > hi) { [lo, hi] = clampView(c - s / 2, c + s / 2); draw(false); }
    drag = { c0: chAt(e), lo0: lo, hi0: hi };
    mini.setPointerCapture(e.pointerId);
  });
  mini.addEventListener('pointermove', e => {
    if (!drag) return;
    const dc = chAt(e) - drag.c0;
    [lo, hi] = clampView(drag.lo0 + dc, drag.hi0 + dc);
    draw(false);
  });
  const end = () => { if (drag) { drag = null; draw(true, true); } };
  mini.addEventListener('pointerup', end);
  mini.addEventListener('pointercancel', end);
}

/* ---------- zoom mượt ---------- */
let tween = 0;
function zoomTo(a, b) {
  intro = false;
  const [ta, tb] = clampView(a, b);
  if (reduce) { lo = ta; hi = tb; return draw(true); }
  cancelAnimationFrame(tween);
  const t0 = performance.now(), dur = 560;
  // nội suy theo log của độ rộng: zoom cảm giác đều
  const ls0 = Math.log(hi - lo), ls1 = Math.log(tb - ta), c0 = (lo + hi) / 2, c1 = (ta + tb) / 2;
  const step = now => {
    const p = Math.min(1, (now - t0) / dur), e = p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
    const s = Math.exp(ls0 + (ls1 - ls0) * e), c = c0 + (c1 - c0) * e;
    lo = c - s / 2; hi = c + s / 2;
    if (p < 1) { draw(false); tween = requestAnimationFrame(step); }
    else { lo = ta; hi = tb; draw(true, true); }
  };
  tween = requestAnimationFrame(step);
}

/* Ctrl + lăn chuột / chụm touchpad: zoom quanh con trỏ */
let wheelT = 0;
box.addEventListener('wheel', e => {
  if (!e.ctrlKey && !e.metaKey) return;
  e.preventDefault();
  cancelAnimationFrame(tween);
  intro = false;
  const r = box.getBoundingClientRect(), c = CH(e.clientX - r.left);
  const s = Math.max(MINSPAN, Math.min(N - 1, (hi - lo) * Math.exp(e.deltaY * 0.0025)));
  const t = (c - lo) / (hi - lo);
  [lo, hi] = clampView(c - t * s, c - t * s + s);
  draw(false);
  clearTimeout(wheelT);
  wheelT = setTimeout(() => draw(true, true), 160);
}, { passive: false });

/* nhấp đúp: phóng to ×2 tại điểm bấm (Shift: thu nhỏ) */
box.addEventListener('dblclick', e => {
  if (e.target.closest('a')) return;
  const r = box.getBoundingClientRect(), c = CH(e.clientX - r.left), s = (hi - lo) * (e.shiftKey ? 2 : 0.5);
  zoomTo(c - s / 2, c + s / 2);
});

/* kéo để di chuyển */
let pan = null;
box.addEventListener('pointerdown', e => {
  if (e.button !== 0 || e.target.closest('a') || hi - lo >= N - 1.5) return;
  pan = { x: e.clientX, lo0: lo, hi0: hi, moved: false, id: e.pointerId };
});
box.addEventListener('pointermove', e => {
  if (!pan) return;
  const dx = e.clientX - pan.x;
  if (!pan.moved && Math.abs(dx) < 4) return;
  if (!pan.moved) { pan.moved = true; box.setPointerCapture(pan.id); box.classList.add('panning'); }
  intro = false;
  const dc = -dx / (W - 2 * PAD) * (pan.hi0 - pan.lo0);
  [lo, hi] = clampView(pan.lo0 + dc, pan.hi0 + dc);
  draw(false);
});
const endPan = () => { if (pan) { const m = pan.moved; pan = null; box.classList.remove('panning'); if (m) draw(true, true); } };
box.addEventListener('pointerup', endPan);
box.addEventListener('pointercancel', endPan);

/* bàn phím khi trục đang được chọn */
box.addEventListener('keydown', e => {
  const s = hi - lo, c = (lo + hi) / 2;
  if (e.key === '+' || e.key === '=') zoomTo(c - s / 4, c + s / 4);
  else if (e.key === '-' || e.key === '_') zoomTo(c - s, c + s);
  else if (e.key === '0') zoomTo(1, N);
  else if (e.key === 'ArrowLeft') zoomTo(lo - s / 3, hi - s / 3);
  else if (e.key === 'ArrowRight') zoomTo(lo + s / 3, hi + s / 3);
  else return;
  e.preventDefault();
});

/* lần đầu + đổi kích thước */
const endIntro = () => setTimeout(() => { if (!intro) return; intro = false; box.classList.remove('anim'); if (box.clientWidth !== W || fitHeight() !== drawnH) draw(true); }, (SWEEP + 1.2) * 1000);
/* font web nạp xong làm đổi chiều cao tiêu đề: đo lại */
if (document.fonts) document.fonts.ready.then(() => { if (!intro && fitHeight() !== drawnH) draw(true); });
let rw = 0;
new ResizeObserver(() => {
  const w = box.clientWidth;
  if (!w || w === rw) return;
  const first = !rw;
  rw = w;
  if (first) {
    draw(true);
    if (intro) endIntro();
    if (saved && saved.y != null) requestAnimationFrame(() => scrollTo(0, saved.y));
    return;
  }
  if (intro && Math.abs(w - W) < 40) return;   // thanh cuộn hiện ra giữa lúc quét: vẽ lại sau
  intro = false;
  draw(true);
}).observe(box);
let rh = innerHeight;
addEventListener('resize', () => { if (innerHeight !== rh) { rh = innerHeight; if (!intro && fitHeight() !== drawnH) draw(true); } });
/* Cuộn bắt điểm: từ đầu trang lăn xuống một nấc thì trượt tới chỗ thanh menu vừa khuất (trục vừa khít màn hình);
   ở đó lăn lên thì về đầu trang. Xa hơn thì cuộn bình thường. */
{
  const bar = document.querySelector('.top');
  const next = document.getElementById('arcs-list');
  // điểm bắt: đầu trang, trục vừa khít (thanh menu vừa khuất), đầu phần Các arc
  const points = () => [0, bar ? bar.offsetHeight : 0, next ? Math.round(next.getBoundingClientRect().top + scrollY - 16) : 0]
    .filter((v, i, a) => i === 0 || v > a[i - 1]);
  let lock = 0;
  const go = y => {
    lock = performance.now() + (reduce ? 50 : 700);
    scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
  };
  addEventListener('wheel', e => {
    if (e.ctrlKey || e.metaKey || Math.abs(e.deltaY) < Math.abs(e.deltaX) || document.querySelector('dialog[open]')) return;
    const y = scrollY, P = points(), last = P[P.length - 1];
    const down = e.deltaY > 0;
    const target = down ? P.find(p => p > y + 2) : [...P].reverse().find(p => p < y - 2);
    const inZone = target != null && (down ? y < last - 2 : y <= last + 2);
    if (performance.now() < lock) { if (y <= last + 4) e.preventDefault(); return; }
    if (!inZone) return;
    e.preventDefault();
    go(target);
  }, { passive: false });
  addEventListener('keydown', e => {
    if (e.target.closest('input, textarea, select, [contenteditable], dialog') || e.ctrlKey || e.altKey || e.metaKey || document.querySelector('dialog[open]')) return;
    const y = scrollY, P = points(), last = P[P.length - 1];
    const down = ['ArrowDown', 'PageDown', ' '].includes(e.key) && !e.shiftKey && y < last - 2;
    const up = (['ArrowUp', 'PageUp'].includes(e.key) || (e.key === ' ' && e.shiftKey)) && y > 0 && y <= last + 2;
    if (!down && !up) return;
    e.preventDefault();
    go(down ? P.find(p => p > y + 2) : [...P].reverse().find(p => p < y - 2));
  });
}

const again = document.getElementById('jreplay');
if (again) again.addEventListener('click', () => {
  cancelAnimationFrame(tween);
  lo = 1; hi = N; intro = !reduce; draw(true);
  if (intro) endIntro();
});
}
