/* Tab trượt ngang dùng chung (trang nhân vật / thực thể).
   Cấu trúc: [data-tabs] > .tabbar (.tab-prev, [role=tablist] > [role=tab][data-key], .tab-next) + .tab-view > .tab-track > .tab-panel
   - mũi tên ‹ › (vòng quanh), phím ←/→ trong thanh tab, vuốt ngang trên màn cảm ứng
   - trượt bằng transform, chiều cao khung co giãn theo tab đang mở (theo dõi đổi nội dung bằng ResizeObserver)
   - tab mở ghi vào #t-<key> để tải lại / quay lại vẫn đúng tab; tab ẩn được đặt inert (không lấy được focus) */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  for (const box of document.querySelectorAll('[data-tabs]')) {
    const tabs = [...box.querySelectorAll('[role=tab]')];
    const panels = [...box.querySelectorAll('.tab-panel')];
    const view = box.querySelector('.tab-view'), track = box.querySelector('.tab-track');
    if (!tabs.length || tabs.length !== panels.length) continue;
    let cur = -1;
    box.classList.toggle('single', tabs.length < 2);

    const fit = () => { if (cur >= 0) view.style.height = panels[cur].offsetHeight + 'px'; };
    const ro = new ResizeObserver(fit);

    function go(i, opts = {}) {
      i = (i + tabs.length) % tabs.length;
      const first = cur < 0;
      if (i === cur) return;
      if (cur >= 0) ro.unobserve(panels[cur]);
      cur = i;
      box.classList.toggle('no-anim', first || reduce.matches);
      track.style.transform = `translateX(${-100 * i}%)`;
      tabs.forEach((t, j) => {
        const on = j === i;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panels[j].inert = !on;
        panels[j].setAttribute('aria-hidden', on ? 'false' : 'true');
      });
      ro.observe(panels[i]);
      fit();
      // lần đầu mở trang ở tab mặc định: không cuộn, kẻo trang nhảy xuống thanh tab
      if (!first || opts.cuon) tabs[i].scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: first || reduce.matches ? 'auto' : 'smooth' });
      if (opts.focus) tabs[i].focus();
      if (!first) history.replaceState(null, '', '#t-' + tabs[i].dataset.key);
      if (first) requestAnimationFrame(() => requestAnimationFrame(() => box.classList.remove('no-anim')));
    }

    tabs.forEach((t, j) => t.addEventListener('click', () => go(j)));
    box.querySelector('.tab-prev')?.addEventListener('click', () => go(cur - 1));
    box.querySelector('.tab-next')?.addEventListener('click', () => go(cur + 1));
    box.querySelector('[role=tablist]').addEventListener('keydown', e => {
      const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
      if (d) { e.preventDefault(); go(cur + d, { focus: true }); }
      else if (e.key === 'Home') { e.preventDefault(); go(0, { focus: true }); }
      else if (e.key === 'End') { e.preventDefault(); go(tabs.length - 1, { focus: true }); }
    });

    // vuốt ngang (chỉ khi kéo ngang rõ ràng, không cản cuộn dọc)
    let sx = null, sy = 0;
    view.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') { sx = e.clientX; sy = e.clientY; } });
    view.addEventListener('pointerup', e => {
      if (sx === null) return;
      const dx = e.clientX - sx, dy = e.clientY - sy;
      sx = null;
      if (Math.abs(dx) > 60 && Math.abs(dx) > 1.5 * Math.abs(dy)) go(cur + (dx < 0 ? 1 : -1));
    });
    view.addEventListener('pointercancel', () => { sx = null; });

    const fromHash = tabs.findIndex(t => location.hash === '#t-' + t.dataset.key);
    const fromServer = tabs.findIndex(t => t.dataset.key === box.dataset.active);
    go(fromHash >= 0 ? fromHash : Math.max(0, fromServer), { cuon: fromHash >= 0 || fromServer > 0 });
    addEventListener('resize', fit);
  }
})();

/* Thẻ Dòng đời gập/mở: bấm ra ngoài thẻ đang mở (kể cả bấm thẻ khác) hoặc nhấn Esc thì thu gọn. */
(() => {
  const openCards = () => document.querySelectorAll('details.life-card[open]');
  document.addEventListener('click', e => {
    for (const d of openCards()) if (!d.contains(e.target)) d.open = false;
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    for (const d of openCards()) { d.open = false; d.querySelector('summary')?.focus(); }
  });
})();
