// G-108: trang lấy từ cache trình duyệt (max-age 1 ngày) hoặc bfcache không chạm máy chủ nên log đếm thiếu.
// Chỉ báo những lượt đó; trang tải thật (200) hoặc hỏi lại (304) đã có dòng log, không báo lần hai.
addEventListener('pageshow', e => {
  const n = performance.getEntriesByType('navigation')[0];
  const cached = e.persisted || (n && n.transferSize === 0 && n.decodedBodySize > 0);
  if (cached && navigator.sendBeacon) navigator.sendBeacon('/api/xem?p=' + encodeURIComponent(location.pathname));
});
