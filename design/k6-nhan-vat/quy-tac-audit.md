# Quy tắc rà soát (audit) nhân vật chibi

Gom từ góp ý của user và lỗi đã gặp khi vẽ 585 người (2026-12-23). Dùng làm đầu vào cho skill audit vẽ nhân vật.
Mỗi mục: quy tắc → cách kiểm (máy hoặc mắt) → ví dụ đã gặp.

## A. Nguồn
1. **Mọi chi tiết phải có nguồn**: chương gốc xác nhận, hoặc ghi "chỉ DB có", hoặc "suy đoán". DB hay gán nhầm câu tả của người khác cùng cảnh, số chương lệch 1–7.
   Kiểm: `nguon-luot-lon.md` mỗi người có số chương; dòng `tu_them` trong `hang-doi/phieu-*.md`. Ví dụ: áo trắng của Triệu lão, thủ trạc của Liễu nhi, tóc xoăn của Kim lão quái là của người khác.
2. **Trùng người khác tên**: so với danh sách đã vẽ (`hang-doi/da-ve.txt`), cả biệt danh, đạo hiệu, tên trước/sau đổi.
   Ví dụ: Băng Phách tiên tử = Băng Phách; Thanh Văn = Tùng Văn; Tiêu Sá = Huyền Cốt; Từ chủ cửa hàng = Từ chủ tiệm; Phúc Thiên Cư Sĩ = lão tổ Bạch gia. Ngược lại có cặp cùng tên mà khác người (Bất Diệt Dạ Xoa Vương ≠ Bất Diệt Thiên Tôn; Xa Kỵ ≠ Xa Kỵ Cung; Kim lão ma ≠ Kim lão quái): user là người chốt.
3. **Màu bộ phận theo đúng chữ truyện**: "rắn phỉ thúy" phải xanh ngọc, "lẵng hoa xanh biếc" phải xanh; không dùng lại bộ phận có sẵn với màu của người khác.

## B. Không tự thêm
4. Không bịa lửa, khí, quang, phép, vật cầm (cự kiếm, pháp bảo), nốt ruồi, sẹo, râu. Chỉ tự thêm thứ trung tính (kiểu búi, viền áo, màu áo khi truyện không tả).
   Kiểm máy: `quang`, `khoi`, `phu` có trong khai báo mà nguồn không nhắc. Ví dụ: vầng sáng đỏ Việt hoàng, nốt ruồi Địa Mộng, cự kiếm Phí thống lĩnh.
5. **Răng nanh, mắt trắng dã** chỉ khi truyện tả hoặc là yêu, ma, thi. "Dữ tợn", "hung ác" → mắt sắc, mày rậm, miệng méo.
   Kiểm máy: `mieng='nanh'` hoặc `nhin='trang'` → đối chiếu tộc và nguồn. Ví dụ: Kim Hoa lão tổ, Khổng Đấu, Phong Nhạc.
6. **Râu** chỉ khi truyện tả hoặc là lão giả; râu cùng màu tóc. Râu màu đỏ/cam dễ thành vệt máu (Linh Chích).

## C. Tuổi và vai vế
7. **"Thiếu nữ" không phải trẻ con.** Bộ mặt trẻ con (`mai='bang'` + mắt to tròn + búi đôi/đuôi ngựa) chỉ cho người dưới ~15 tuổi hoặc truyện tả rõ "mặt trẻ con". Thiếu nữ 16–20, thiếu phụ, người tu vi cao giữ dung mạo trẻ (lão tổ, cung chủ) phải có dáng trưởng thành và uy.
   Kiểm máy: `mai=='bang' and nhin in ('nu_to','to')` → đối chiếu tuổi trong nguồn. Ví dụ (user góp ý): Diệp gia lão tổ; đã sửa thêm Mai Ngưng, Trương Tụ Nhi, Liên nhi, Bạch Châu nhi, Hoa Phương, Ngọc nhi, Lục Tú quận chúa, Kim Dung, Tú nhi.
8. Giữ thần thái truyện tả ("lộ vẻ tươi cười" thì miệng cười, không mím).

## D. Không na ná
9. Đo giống trên **cả bộ**, không chỉ lượt mới: cặp điểm < 6 (`hang-doi/giong_bang.py`) phải sửa; 6–8 xem bằng mắt.
   Ví dụ (user góp ý): Cốc Song Bồ ~ Ngụy Vô Nhai (cùng lão giả, áo xanh, có rắn, rắn cùng màu) — lọt vì lúc đó chỉ đo trong lượt mới.
10. Tách bằng kiểu tóc, râu, màu tay áo, màu áo **suy đoán**; không đổi màu áo truyện đã tả; không bịa vật; không kéo giãn đầu.
11. Nhân vật tả ít dễ ra cùng một khuôn (tóc đen dài xoã + búi/quan + áo trơn): mỗi lượt chia đều tổ hợp `sau`+`dinh`+`cai`.

## E. Dùng bộ phận đúng nghĩa
12. Không mượn bộ phận khác nghĩa: lông phượng (`long_den`) không làm lông ngực; hình xăm (`xam_xanh`) không làm "nửa mặt khô quắt"; răng nanh không làm răng vàng (`rang_vang`). Thiếu bộ phận thì bỏ dấu đó và ghi lại.
13. Phụ kiện không tràn sang ô bên, không bị thân che gần hết (cự kiếm Phí Dạ), không che mắt, không đè tên.

## F. Chữ ký phiến lá
14. Mọi người khung A có lá trên đai (`la_ky`): lá to nghiêng trái, viền đen 4px, gân 3px, hai đầu chạm viền đai, đầu dưới chạm dải đai thõng. Kiểm máy: đếm lá trong SVG = số người. Bị che một phần là chấp nhận được; không được mất hẳn trừ đai đen.

## G. Phạm vi
15. Nhóm chỉ có hình thú, nhiều đầu/nhiều tay: không ép vào khung người; để đợt linh trùng, linh thú.
16. Người không có câu tả: dùng chung hình bóng (sau khi user chốt mẫu), không bịa ngoại hình.
17. Nhóm/cặp không tách được: vẽ 1 người đại diện nếu truyện tả được 1 người, còn lại bỏ.

## H. Công cụ
- `render.sh` cần Chrome (`google-chrome` không có trên máy: dùng `/Applications/Google Chrome.app/...`); `giong.py` cần numpy, pillow.
- Ảnh cao quá ~16.000 px Chrome chụp ra trắng: bảng gộp chụp nửa cỡ.
