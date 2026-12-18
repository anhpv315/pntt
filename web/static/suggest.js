/* Ô lọc/tìm có gợi ý (dùng chung mọi trang).
   <form class="suggest" data-kind="c|<etype>|entity|chain|" data-mode="pick|go" data-picked="id1,id2">
     <input name="q" ...> <ul class="sug" hidden></ul>
   pick: chọn gợi ý thì thêm id vào ?chon= của trang hiện tại (bỏ q, trang, loc, loai, vat); go: mở trang của mục đó.
   Enter khi chưa chọn gợi ý nào thì gửi form như bình thường (lọc theo chữ / tìm kiếm). */
(() => {
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmt = n => Number(n).toLocaleString('vi-VN');

document.querySelectorAll('form.suggest').forEach((form, fi) => {
  const input = form.querySelector('input[name=q]');
  let box = form.querySelector('.sug');
  if (!input) return;
  if (!box) { box = document.createElement('ul'); box.className = 'sug'; box.hidden = true; form.appendChild(box); }
  const uid = 'sug' + fi;
  box.id = uid; box.setAttribute('role', 'listbox');
  input.setAttribute('role', 'combobox'); input.setAttribute('aria-autocomplete', 'list');
  input.setAttribute('aria-expanded', 'false'); input.setAttribute('aria-controls', uid); input.autocomplete = 'off';
  const mode = form.dataset.mode || 'pick', kind = form.dataset.kind || '';
  const picked = (form.dataset.picked || '').split(',').filter(Boolean);
  const showKind = !kind || kind === 'entity';
  let items = [], active = -1, timer = 0, seq = 0;

  const isOn = c => mode === 'pick' && picked.includes(c.id);
  function close() {
    box.hidden = true; box.innerHTML = ''; items = []; active = -1;
    input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant');
  }
  function mark(i) {
    active = i;
    [...box.children].forEach((li, j) => li.setAttribute('aria-selected', j === i ? 'true' : 'false'));
    if (i >= 0) { input.setAttribute('aria-activedescendant', box.children[i].id); box.children[i].scrollIntoView({ block: 'nearest' }); }
    else input.removeAttribute('aria-activedescendant');
  }
  function show(list) {
    items = list;
    box.innerHTML = list.length ? list.map((c, i) => {
      const on = isOn(c);
      const meta = on ? 'đã chọn' : [showKind ? c.kind : '', c.goc ? 'từ ch. ' + fmt(c.goc) : ''].filter(Boolean).join(' · ');
      return `<li id="${uid}-${i}" role="option" aria-selected="false"${on ? ' aria-disabled="true" class="on"' : ''}>` +
        `<b>${esc(c.name)}</b>${c.alias ? `<span>tên khác: ${esc(c.alias)}</span>` : ''}<small>${esc(meta)}</small></li>`;
    }).join('') : '<li class="none" role="presentation">Không có mục nào khớp.</li>';
    box.hidden = false; input.setAttribute('aria-expanded', 'true');
    mark(mode === 'go' ? -1 : list.findIndex(c => !isOn(c)));     // tìm kiếm: Enter vẫn ra trang kết quả nếu chưa chọn
  }
  async function load() {
    const text = input.value.trim(), my = ++seq;
    if (!text) { close(); return; }
    try {
      const res = await fetch('/api/goi-y?loai=' + encodeURIComponent(kind) + '&q=' + encodeURIComponent(text), { credentials: 'same-origin' });
      const list = res.ok ? await res.json() : [];
      if (my === seq && document.activeElement === input) show(list);
    } catch (e) { /* mất mạng: giữ ô lọc thường */ }
  }
  function choose(i) {
    const c = items[i];
    if (!c || isOn(c)) return;
    if (mode === 'go') { if (c.url) location.href = c.url; return; }
    const u = new URL(location.href), p = u.searchParams;
    p.set('chon', picked.concat([c.id]).join(','));
    ['q', 'trang', 'loc', 'loai', 'vat'].forEach(k => p.delete(k));
    try { sessionStorage.setItem('sug-focus', location.pathname); } catch (e) {}
    location.replace(u.pathname + '?' + p.toString());
  }

  input.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(load, 140); });
  input.addEventListener('focus', () => { if (input.value.trim() && box.hidden) load(); });
  input.addEventListener('keydown', e => {
    if (box.hidden || !items.length) { if (e.key === 'Escape') close(); return; }
    const free = items.map((c, i) => (isOn(c) ? -1 : i)).filter(i => i >= 0);
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      if (!free.length) return;
      const k = free.indexOf(active), n = free.length;
      mark(free[e.key === 'ArrowDown' ? (k + 1) % n : (k <= 0 ? n - 1 : k - 1)]);
    } else if (e.key === 'Enter' && active >= 0) {
      e.preventDefault(); choose(active);
    } else if (e.key === 'Escape') {
      e.preventDefault(); close();
    }
  });
  box.addEventListener('mousedown', e => e.preventDefault());       // giữ focus ở ô nhập
  box.addEventListener('click', e => {
    const li = e.target.closest('[role=option]');
    if (li) choose([...box.children].indexOf(li));
  });
  box.addEventListener('mousemove', e => {
    const li = e.target.closest('[role=option]:not(.on)');
    if (li) { const i = [...box.children].indexOf(li); if (i !== active) mark(i); }
  });
  input.addEventListener('blur', () => setTimeout(close, 120));

  if (mode === 'pick') {
    try {
      if (sessionStorage.getItem('sug-focus') === location.pathname) {
        sessionStorage.removeItem('sug-focus'); input.focus({ preventScroll: true });
      }
    } catch (e) {}
  }
});
})();
