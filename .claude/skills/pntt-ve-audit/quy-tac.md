# Quy tắc rà soát (audit) nhân vật chibi

Gom từ góp ý của user và lỗi đã gặp khi vẽ 585 người (2026-12-23), bổ sung góp ý user cùng ngày (mục 0, 4, 6, 9b, 18–20, 18.2b).
Mỗi mục: quy tắc → cách kiểm (máy hoặc mắt) → ví dụ đã gặp.

## 0. Thứ tự ưu tiên (user chốt)
1. **Chi tiết truyện đã tả phải giống**: màu tóc, màu áo, vóc dáng, vật mang theo, nét mặt. Chỉ khác khi user chủ động yêu cầu ngoại lệ (ghi lại ngoại lệ đó trong phiếu).
2. **Không giống thì rà lại chương gốc** (`data/chapters/NNNN.txt`), không chỉ dựa vào tư liệu tổng hợp (DB, `phieu.py`, `nguon-luot-lon.md`, phiếu cũ).
3. **Không có thêm mô tả thì mới suy đoán, và suy đoán phải có cơ sở** theo thang ở mục 18.
4. **Không suy đoán được** thì không bịa: đưa vào bảng chờ user chốt (mục 20).

## A. Nguồn
1. **Mọi chi tiết phải có nguồn**: chương gốc xác nhận, hoặc ghi "chỉ DB có", hoặc "suy đoán". DB hay gán nhầm câu tả của người khác cùng cảnh, số chương lệch 1–7.
   Kiểm: `nguon-luot-lon.md` mỗi người có số chương; dòng `tu_them` trong `hang-doi/phieu-*.md`. Ví dụ: da ngăm của Tiểu Hắc, mũi ưng của Tư lão là của người khác trùng họ, trùng tên. Trước khi kết luận gán nhầm, tìm thêm vài chương lân cận: tóc xoăn Kim lão quái, thủ trạc Liễu nhi từng bị bỏ nhầm chỉ vì lệch chương.
2. **Trùng người khác tên**: so với danh sách đã vẽ (`hang-doi/da-ve.txt`), cả biệt danh, đạo hiệu, tên trước/sau đổi.
   Ví dụ: Băng Phách tiên tử = Băng Phách; Thanh Văn = Tùng Văn; Tiêu Sá = Huyền Cốt; Từ chủ cửa hàng = Từ chủ tiệm; Phúc Thiên Cư Sĩ = lão tổ Bạch gia. Ngược lại có cặp cùng tên mà khác người (Bất Diệt Dạ Xoa Vương ≠ Bất Diệt Thiên Tôn; Xa Kỵ ≠ Xa Kỵ Cung; Kim lão ma ≠ Kim lão quái): user là người chốt.
3. **Màu bộ phận theo đúng chữ truyện**: "rắn phỉ thúy" phải xanh ngọc, "lẵng hoa xanh biếc" phải xanh; không dùng lại bộ phận có sẵn với màu của người khác.

## B. Không tự thêm
4. Không bịa lửa, khí, quang, phép, vật cầm (cự kiếm, pháp bảo), nốt ruồi, sẹo, râu. Chỉ tự thêm thứ trung tính (kiểu búi, viền áo). Màu áo, màu tóc khi truyện không tả vẫn là suy đoán: phải có cơ sở theo mục 18, không chọn ngẫu nhiên.
   Kiểm máy: `quang`, `khoi`, `phu` có trong khai báo mà nguồn không nhắc. Ví dụ: vầng sáng đỏ Việt hoàng, nốt ruồi Địa Mộng, cự kiếm Phí thống lĩnh.
5. **Răng nanh, mắt trắng dã** chỉ khi truyện tả hoặc là yêu, ma, thi. "Dữ tợn", "hung ác" → mắt sắc, mày rậm, miệng méo.
   Kiểm máy: `mieng='nanh'` hoặc `nhin='trang'` → đối chiếu tộc và nguồn. Ví dụ: Kim Hoa lão tổ, Khổng Đấu, Phong Nhạc.
6. **Râu** chỉ khi truyện tả hoặc là lão giả; râu cùng màu tóc. Râu màu đỏ/cam dễ thành vệt máu (Linh Chích).
   **Tóc người già**: lão giả, lão già, lão tổ, lão quái, bà lão... không có câu tả màu tóc thì ưu tiên tóc hoa râm hoặc bạc, không để tóc đen.
   Kiểm máy: tên hoặc dòng tả có "lão", "tổ", "bà" mà `toc` là màu đen/sẫm → đối chiếu nguồn (người tu vi cao giữ dung mạo trẻ thì truyện thường tả rõ).

## C. Tuổi và vai vế
7. **"Thiếu nữ" không phải trẻ con.** Bộ mặt trẻ con (`mai='bang'` + mắt to tròn + búi đôi/đuôi ngựa) chỉ cho người dưới ~15 tuổi hoặc truyện tả rõ "mặt trẻ con". Thiếu nữ 16–20, thiếu phụ, người tu vi cao giữ dung mạo trẻ (lão tổ, cung chủ) phải có dáng trưởng thành và uy.
   Kiểm máy: `mai=='bang' and nhin in ('nu_to','to')` → đối chiếu tuổi trong nguồn. Ví dụ (user góp ý): Diệp gia lão tổ; đã sửa thêm Mai Ngưng, Trương Tụ Nhi, Liên nhi, Bạch Châu nhi, Hoa Phương, Ngọc nhi, Lục Tú quận chúa, Kim Dung, Tú nhi.
8. Giữ thần thái truyện tả ("lộ vẻ tươi cười" thì miệng cười, không mím).

## D. Không na ná
9. Đo giống trên **cả bộ**, không chỉ lượt mới: cặp điểm < 6 (`hang-doi/giong_bang.py`) phải sửa; 6–8 xem bằng mắt.
   Ví dụ (user góp ý): Cốc Song Bồ ~ Ngụy Vô Nhai (cùng lão giả, áo xanh, có rắn, rắn cùng màu) — lọt vì lúc đó chỉ đo trong lượt mới.
   9b. **Trùng cả chi tiết lẫn màu sắc chỉ chấp nhận khi có lý do**: họ hàng, có quan hệ (thầy trò, phu thê, chủ tớ), hoặc đồng môn cùng đồng phục; **và cả hai đều là nhân vật phụ**. Ghi lý do vào bảng giống (cột "quan hệ"). Không có quan hệ thì phải rà lại cả hai: trước tiên xem lại nguồn của từng người (mục 0), rồi mới tách bằng chi tiết suy đoán (mục 10). Nhân vật chính, phụ quan trọng không được trùng ai, kể cả người thân.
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

## H2. Suy đoán có cơ sở
18. **Thang suy đoán**, làm theo thứ tự, bước trước sai thì bước sau vô nghĩa:
   1. **Cơ bản (bắt buộc đúng trước)**: giới tính · lứa tuổi (trẻ con, thiếu niên/thiếu nữ, trung niên, lão giả; người tu vi cao giữ dung mạo trẻ) · tầm vóc (cao, thấp, lực lưỡng, gầy, tí hon).
   2. **Bối cảnh**: khu vực và giới (Thiên Nam, Loạn Tinh Hải, Đại Tấn, Linh giới, Ma giới, Tiên giới...), cảnh giới tu vi, phe chính/tà, tông môn hoặc gia tộc, chủng tộc.
   2b. **Quan hệ** (tra `relations` trong DB): người có quan hệ cho xu hướng rõ hơn khi phải đoán. Họ hàng (cha con, anh em, song sinh) → nét chung về màu tóc, màu da, kiểu mặt · đồng môn, cùng gia tộc → đồng phục hoặc tông màu của tông môn, gia tộc · thầy trò, cùng công pháp → màu aura, công pháp · chủ tớ, thị nữ cùng phủ → cùng phong cách y phục, khác cấp bậc. Người kia đã được truyện tả thì lấy làm cơ sở, ghi rõ "suy theo <tên> (<quan hệ>, chương N)". Vẫn phải giữ điểm khác để không thành trùng hình (QT9b), và quan hệ không được đè lên chi tiết truyện đã tả về chính người đó.
   3. **Màu sắc và khí chất**: suy từ tính cách, hành động, công pháp, aura (băng → lạnh, hoả → đỏ cam; chính đạo sáng, ma đạo trầm tối), vai vế, chi tiết nền của cảnh xuất hiện.
   Kiểm mắt: so ba thứ ở bước 1 với nguồn trước khi xem màu. Ví dụ lỗi bước 1: thiếu nữ vẽ thành trẻ con (mục 7), lão tổ tóc đen (mục 6).
19. **Mọi suy đoán ghi cơ sở** trong phiếu (`hang-doi/phieu-*.md`, dòng `tu_them`): chi tiết · suy từ đâu (bước nào ở mục 18, chương nào). Không ghi được cơ sở thì không được tự chọn; chuyển sang mục 20.
20. **Bảng chờ user chốt** `design/k6-nhan-vat/hang-doi/can-chot.md`: khi không suy được, hoặc nguồn mâu thuẫn, hoặc chỉ có thông tin nửa vời (chỉ DB có, tả mơ hồ, nhiều giai đoạn khác nhau). Một dòng một chi tiết:

   | Nhân vật | Chi tiết cần chốt | Thông tin đã có (chương) | Mức tin | Phương án gợi ý | Cơ sở gợi ý | User chốt |
   |---|---|---|---|---|---|---|

   Mức tin: `truyện` / `chỉ DB` / `mơ hồ` / `mâu thuẫn` / `không có`. User điền cột cuối; lượt sau áp dụng rồi chuyển dòng xuống mục "Đã chốt" của file (không xoá).

## I. Góp ý user khi chốt bảng (2026-12-23)
21. **Ngoại lệ user chủ động đưa ra** được giữ dù không có nguồn (vd lửa lam Huyền Cốt); ghi vào `hang-doi/audit/da-ra.json` để máy không báo lại.
22. **Yêu tộc**: màu tóc lạ (xanh...) và ánh mắt yêu tộc (`nhin='trang'`) là hợp lệ khi người đó thuộc yêu tộc, kể cả khi truyện không tả cụ thể (Hoa Thạch lão tổ, Hắc Lân). Nhân tộc, ma tu nhân tộc thì vẫn theo QT5.
23. **Nhiều giai đoạn hoặc nhiều thân**: vẽ giai đoạn/thân user chốt; mặc định ưu tiên bản thể và giai đoạn trưởng thành có mô tả rõ nhất, không vẽ hoá thân tạm (Bích Ảnh vẽ lão già áo xanh lục (ch. 2332), không vẽ lão tăng áo tro; Mặc Thải Hoàn vẽ thiếu phụ, không vẽ bé gái).
24. **Danh hiệu dùng chung**: một danh hiệu có thể chỉ nhiều người (vd "Hợp Hoan lão ma" là danh hiệu đại trưởng lão Hợp Hoan Tông). Phải xác định đúng người trong cảnh trước khi lấy câu tả.

## K. Điểm cần rà rút từ duyệt linh thú lô 2-5 (2026-12-25)
User chốt các điểm này trên hình linh thú, chưa nói áp cho nhân vật. Khi audit chỉ gắn cờ, đưa vào bảng chờ chốt (mục 20), không tự sửa hình.
25. **Nhân vật là "thi"** (luyện thi, cương thi, thi vương): có vết khâu nhỏ ở trán không (một đường cong dài, 3 gạch vuông góc)?
26. **Người cầm vũ khí**: lưỡi đao và đầu vũ khí cán dài chĩa ra ngoài; nét ngón tay nằm ngang cán, quay vào trong.
27. **Lửa, aura lửa**: mờ, không viền; aura là một ngọn lớn phía sau người, không rải bám theo tay chân.
28. **Đồ vật cổ** (pháp bàn...): nhìn thu nhỏ có bị giống vật hiện đại như đồng hồ không?

## H. Công cụ
- `render.sh` cần Chrome (`google-chrome` không có trên máy: dùng `/Applications/Google Chrome.app/...`); `giong.py` cần numpy, pillow.
- Ảnh cao quá ~16.000 px Chrome chụp ra trắng: bảng gộp chụp nửa cỡ.
