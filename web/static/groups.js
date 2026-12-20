/* Nhóm khi xem (danh sách Nhân vật / Thực thể): mỗi [data-grp] thu gọn còn ROWS hàng = (ROWS × số cột − 1) mục nổi bật + ô
   "Xem thêm +N". Bấm "Xem thêm" -> tải toàn bộ nhóm (data-frag, cùng bộ lọc/tìm/sắp xếp của trang) rồi mở rộng;
   bấm "Thu gọn", bấm ra ngoài nhóm hoặc Esc -> thu gọn. Số cột đo từ lưới thật nên đúng ở mọi bề rộng màn hình. */
(() => {
  const ROWS = 4;
  const boxes = [...document.querySelectorAll('[data-grp]')].filter(b => b.querySelector('.grp-more'));
  if (!boxes.length) return;
  const cache = new Map();                       // data-frag -> mảnh HTML đã tải

  for (const box of boxes) {
    const ul = box.querySelector('.cards');
    const more = ul.querySelector('.grp-more');
    const btn = more.querySelector('button');
    const n = +box.dataset.n;
    const preview = [...ul.children].filter(li => li !== more);   // mục nổi bật gửi sẵn
    let open = false, seq = 0;

    const cols = () => Math.max(1, getComputedStyle(ul).gridTemplateColumns.split(' ').filter(Boolean).length);

    function layout() {                          // trạng thái thu gọn: đúng ROWS hàng
      if (open) return;
      const cap = cols() * ROWS;
      const show = n <= cap ? n : Math.min(cap - 1, preview.length);
      preview.forEach((li, i) => { li.hidden = i >= show; });
      more.hidden = n <= cap;
      more.querySelector('.gm-open b').textContent = '+' + (n - show).toLocaleString('vi-VN');
    }

    async function expand() {
      const my = ++seq;
      open = true;
      box.classList.add('open');
      btn.setAttribute('aria-expanded', 'true');
      if (n <= preview.length) {                 // đã có đủ, không cần tải
        preview.forEach(li => { li.hidden = false; });
        return;
      }
      const url = box.dataset.frag;
      let html = cache.get(url);
      if (html === undefined) {
        box.classList.add('loading');            // không khoá nút: bấm lần nữa = huỷ, thu gọn
        try {
          const res = await fetch(url, { credentials: 'same-origin' });
          if (!res.ok) throw new Error(res.status);
          html = await res.text();
          cache.set(url, html);
        } catch (e) {
          box.classList.add('err');
          html = null;
        } finally {
          box.classList.remove('loading');
        }
      }
      if (my !== seq || !open) return;           // đã bị thu gọn trong lúc chờ
      if (html == null) { collapse(); return; }
      box.classList.remove('err');
      const tmp = document.createElement('template');
      tmp.innerHTML = html;
      const all = [...tmp.content.children];
      all.forEach(li => li.classList.add('grp-new'));
      ul.replaceChildren(...all, more);
    }

    function collapse() {
      if (!open) return;
      seq++;
      open = false;
      box.classList.remove('open', 'loading');
      btn.setAttribute('aria-expanded', 'false');
      ul.replaceChildren(...preview, more);
      layout();
      const top = box.getBoundingClientRect().top;
      if (top < 0) box.scrollIntoView({ block: 'start', behavior: 'smooth' });   // không mất chỗ đang xem
    }

    // không stopPropagation: trình xử lý cấp tài liệu cần thấy cú bấm để thu các nhóm KHÁC đang mở
    btn.addEventListener('click', () => { open ? collapse() : expand(); });
    box._collapse = collapse;
    box._isOpen = () => open;
    box._layout = layout;
    layout();
  }

  document.addEventListener('click', e => {
    for (const b of boxes) if (b._isOpen() && !b.contains(e.target)) b._collapse();
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    for (const b of boxes) if (b._isOpen()) { b._collapse(); b.querySelector('.grp-more button')?.focus(); }
  });
  let t;
  addEventListener('resize', () => { clearTimeout(t); t = setTimeout(() => boxes.forEach(b => b._layout()), 120); });
})();

// Bộ lọc (Tra cứu): 1 dòng tiêu đề "Lọc theo …"; bấm tiêu đề mới hiện hàng lựa chọn bên dưới, mỗi lần 1 hàng; Esc hoặc bấm ra ngoài thì ẩn.
(() => {
  const btns = [...document.querySelectorAll('.fbtn')];
  if (!btns.length) return;
  const show = (btn, on) => {
    btn.setAttribute('aria-expanded', on);
    document.getElementById(btn.getAttribute('aria-controls')).hidden = !on;
  };
  for (const b of btns) b.addEventListener('click', () => {
    const on = b.getAttribute('aria-expanded') !== 'true';
    btns.forEach(x => show(x, x === b && on));
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    const b = btns.find(x => x.getAttribute('aria-expanded') === 'true');
    if (b) { show(b, false); b.focus(); }
  });
  // bấm ra ngoài (không phải tiêu đề bộ lọc, không phải hàng lựa chọn đang mở) -> ẩn
  document.addEventListener('click', e => {
    if (e.target.closest('.fbtn, .facet')) return;
    btns.forEach(x => x.getAttribute('aria-expanded') === 'true' && show(x, false));
  });
})();
