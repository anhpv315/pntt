# Kế hoạch vẽ nhân vật chibi (khung A)

Phạm vi: 81 nhân vật xuất hiện từ 10 lô trở lên (DB `web_char.n_mentions`). Đã vẽ hết 81, cộng thêm người ít xuất hiện hơn: tổng 186 hình (36 ở `khung-a`, 150 ở lượt lớn `bang-2` đến `bang-9`).

## Quy trình cho mỗi nhân vật
Không vẽ chỉ theo câu tả ngoại hình (bài học Ngân Nguyệt). Làm phiếu tạo hình đủ 5 mục rồi mới vẽ:
1. **Gốc:** chủng tộc, bản thể, công pháp (`web_char.race`, `transforms`, `life_events` loại `xuat_than`).
2. **Môi trường:** nơi sống, tông môn (`character_profiles.origin`).
3. **Ngoại hình** truyện tả (`character_profiles.appearance`); đọc lại chương gốc với chi tiết quan trọng.
4. **Vibe:** 1 câu, cảm giác người xem phải nhận ra ngay.
5. **Dấu nhận diện:** tối đa 3 (tóc/râu, áo, 1 vật). Ghi rõ cái nào truyện có, cái nào tự thêm.

Nhân vật nhiều hình dạng: vẽ dạng quen thuộc nhất trước, dạng khác làm bản phụ.
Kiểm sau khi vẽ: che tên vẫn đoán được; đặt cạnh nhân vật cùng nhóm không lẫn.

## Nhóm theo tạo hình
| Nhóm | Hướng vibe | Bộ phận cần thêm | Nhân vật tiêu biểu |
|---|---|---|---|
| 1. Nam tu, nam phàm | gọn, mỗi người một khí chất | tóc buộc, quạt, đao, mũ quan | Lệ Phi Vũ, Hải Đại Thiếu, Khí Linh Tử, Nam Lũng Hầu, Lý Hóa Nguyên |
| 2. Nữ tu | thanh thoát, khác nhau ở tóc và màu | khăn che mặt, 4–5 kiểu tóc nữ | Tử Linh, Mộ Phái Linh, Băng Phách, Lâm Ngân Bình, Tân Như Âm |
| 3. Lão giả, cao nhân | từng trải | râu dài, tóc bạc, nếp nhăn | Mặc đại phu, Hướng Chi Lễ, Thanh Nguyên Tử, Mạc Giản Ly |
| 4. Ma đạo (người) | âm u, da tái | áo choàng đen, mặt nạ, khói | Cực Âm tổ sư, Vương Thiền, Huyền Cốt, Càn lão ma |
| 5. Yêu tộc, chân linh hoá hình | giữ nét bản thể | tai, sừng, cánh, vảy, lông vũ | Băng Phượng, Ngao Khiếu, Hắc Phượng, Hoa Thạch |
| 6. Ma tộc (Ma giới) | quyền uy, mắt màu lạ | ma giáp, sừng, hoa văn | Bảo Hoa, Nguyên Yểm, Huyết Quang, Hắc Ngạc |
| 7. Dị tộc Linh giới | lạ, khác người | tinh thạch trán, tai nhọn, da lạ | Tiêm Tiêm, Đoạn Thiên Nhận, Lục Túc, Minh Trùng Mẫu |
| 8. Trẻ con, linh vật hoá hình | tròn, tinh nghịch | vóc nhỏ, bím tóc | Bạch Quả Nhi, Khúc Nhi, Thiên Lan thánh thú |
| 9. Khôi lỗi, quỷ, tàn hồn | vô hồn hoặc hư ảo | da kim loại, thân mờ, phát sáng | Khúc Hồn, Đại Diễn Thần Quân, Hoàng Kim Cự Giải, Nguyên Dao |

## Đợt 1 (đã vẽ, chờ user góp ý) — 8 người, phủ 6 nhóm (thử sức khung A)
| Nhân vật | Gốc và môi trường | Vibe | Dấu nhận diện | Độ khó |
|---|---|---|---|---|
| Mặc đại phu | phàm nhân, "quỷ thủ" Lam Châu, thầy thuốc Thất Huyền môn | hiền từ bề ngoài, bệnh tật, mưu mô | mặt xám có hắc khí, tóc bạc khô gầy (ch. 56); *râu dài bạc, hồ lô thuốc* | dễ |
| Lệ Phi Vũ | phàm nhân, đệ tử giang hồ Thất Huyền môn | hiệp khách trẻ, lãnh khốc, sống gấp | cẩm bào trắng, trường đao; *tóc đuôi ngựa* | dễ |
| Tử Linh | Diệu Âm Môn, Loạn Tinh Hải | mỹ nhân bí ẩn, mang thù | áo tím, che mặt bằng khí tím | dễ |
| Cực Âm tổ sư | chủ Cực Âm đảo, ma đạo, tu Huyền Âm đại pháp | lạnh, nham hiểm | mặt tái, mắt dài nhỏ, hắc bào, râu ngắn, áo trùm xanh đậm, lửa xanh lá, hình xăm trên trán, râu tóc xám (theo phim, user chọn; truyện tả lửa đen ch. 400, 463); *mắt đỏ sẫm* | dễ |
| Nguyên Dao | tán tu, về sau nửa người nửa quỷ | diễm lệ, kiều mị, trọng tình; phe thiện nên sáng màu | da trắng tuyết, tóc xoã, vòng vàng trán (ch. 431), áo đỏ cổ chữ V (user chọn; truyện tả cung trang lục ch. 1789). Hắc bào chỉ là áo trùm giấu thân phận; về sau áo trắng (ch. 2305) | vừa |
| Khúc Hồn | thi thể Trương Thiết bị luyện thành thi nhân | to lớn, vô hồn, trung thành | cao hơn người thường hai cái đầu, nón tre, áo xanh; *da xám, mắt trống* | vừa |
| Băng Phượng | thập cấp yêu thú, chủ Băng Hải, hậu duệ Thiên Phượng | cao ngạo, băng giá | ngân sam, da tuyết, mắt ánh bạc; đôi cánh băng (ch. 1055, 1077); *tóc xanh băng, lông vũ trên tóc* | vừa |
| Đại Diễn Thần Quân | giáo chủ Thiên Trúc Giáo, tàn hồn nhập khôi lỗi | lão quái nho nhã trong thân tí hon | hình nhân nhỏ kim quang, mắt lục quang, ống trúc (ch. 933); *râu ngắn* | khó |

*Chữ nghiêng*: tự thêm, truyện chưa thấy tả.

## Đợt 2 (đã vẽ, user đã góp ý)
| Nhân vật | Truyện có | Tự thêm |
|---|---|---|
| Mộ Phái Linh | hoàng sam (ch. 1130), diễm lệ, lạnh ngạo | theo phim (user đưa ảnh): búi cao với một vòng cài vàng, đai xanh lục (user: bớt trang sức, bỏ dây chuyền); áo giữ màu truyện, vàng nhạt để khác Hướng Chi Lễ |
| Lâm Ngân Bình | ngân bào, lụa trắng che mặt, tóc xoã vai (ch. 860), ngân vân trên trán (ch. 863) | theo phim (user đưa ảnh): khăn trùm xanh ngọc, vương miện bạc; áo ngân bào và lụa che mặt như truyện |
| Tân Như Âm | áo lam (ch. 273), ốm yếu tiều tụy (ch. 346), trận pháp sư | trận bàn cầm tay, tóc vắt vai |
| Nghiên Lệ | mặt tròn, chân trần, kim hoàn trên trán (ch. 370), nhỏ nhắn, áo trắng (ch. 2305); là sư tỷ Nguyên Dao nên phải chững chạc hơn | búi cao cài trâm, đai hồng |
| Hướng Chi Lễ | hoàng bào, thân mập (ch. 1680), mắt ti hí, nếp nhăn (ch. 963), có râu | dáng râu; vàng đất trầm |
| Vương Thiền | mặt nạ bạc, lục bào, mắt đỏ (ch. 254) | cổ đỏ sẫm |
| Ngao Khiếu | tóc dài bạc trắng, ngân bào sọc đen (ch. 1962, 2139, 2246), Ngân Nguyệt Lang tộc | tai sói (theo loài) |

## Đợt 3 (đã vẽ, chờ user góp ý)
| Nhân vật | Truyện có | Tự thêm |
|---|---|---|
| Thanh Nguyên Tử | hôi bào, râu dài ba xích (ch. 1449), kiếm lục oánh trên lưng (Nguyên Anh, ch. 1789) | râu tóc bạc một phần (user dặn, vì cao tuổi) |
| Mạc Giản Ly | tóc trắng, tai to dài, hiền từ (ch. 2144), có chòm râu (ch. 2254) | màu áo lam nhạt |
| Băng Phách | áo vàng (ch. 2356), mắt lấp lánh như sao (ch. 1270), tổ sư sáng tạo Kiền Lam Băng Diễm (ch. 1082) | búi tóc, cầm lửa trên tay |
| Bảo Hoa | bạch y, chân trần, đóa hoa hồng phấn dưới chân (ch. 1804) | màu tóc tím sẫm |
| Hải Đại Thiếu | nho bào trắng, mày kiếm, quạt xanh biếc (ch. 1712) | viền xanh |
| Khí Linh Tử | đạo bào vàng, mặt tròn, mộc kiếm đen (ch. 1712, 1713) | búi đạo sĩ |
| Chu Quả Nhi | hoàng sam, mặt tròn (ch. 2042), mắt to đen láy (ch. 2142) | hai búi, đai cam |
| Bạch Quả Nhi | bạch y, dáng 17–18, liên hoa lam đậm trên trán (ch. 1800) | tóc buộc hai bên |

## Đợt 4 (đã vẽ, user duyệt hướng giữ nét bản thể)
| Nhân vật | Truyện có | Tự thêm |
|---|---|---|
| Hoàng Kim Cự Giải (Giải Đạo Nhân) | áo xanh (ch. 2206), đạo sĩ trẻ (ch. 2362), mặt đờ đẫn (ch. 2142), mắt ngân quang; bản thể cua vàng (ch. 2102) | giữ đôi càng vàng ở dạng người; búi đạo sĩ |
| Nguyên Yểm | hắc bào, da trắng như ngọc, mắt tím nhạt, mày như kiếm tới thái dương (ch. 2081) | mũ quan, viền và đai tím |
| Huyết Quang | thiếu niên thanh tú, huyết bào (ch. 1914, 1942), mắt đỏ; cánh huyết hồng khi ma hóa (ch. 1925) | tóc mái lệch; bỏ vòng tám đầu quỷ cho gọn |
| Hắc Ngạc | đại hán ngăm đen xấu xí, hắc bào, bản thể Hắc Uyên ngạc (ch. 1592), búa đen lớn (ch. 1952) | đuôi cá sấu, răng nhọn (theo loài), tóc xù; bỏ búa cho gọn |
| Tiêm Tiêm | da trong như tuyết, tai dài nhọn, tinh thạch trắng trên trán (ch. 1518) | màu áo xanh nhạt, tóc xanh đêm |
| Lục Túc | áo choàng đen trùm kín, tay thô to có phù văn xám trắng (ch. 1409), mắt xanh biếc, mắt kép; Phù Du tộc | da xám xanh |
| Đoạn Thiên Nhận | nửa thân thịt nửa kim loại, mắt mũi to, sừng nhọn, lông xanh (ch. 1531) | áo nâu |
| Minh Trùng Mẫu | hoá thân bé gái 11–12 tuổi, da đen, đồ đen, mắt xám trắng, tinh thạch đen (ch. 2225); bản thể sâu ba đầu, bốn đôi cánh | giữ bốn đôi cánh ở dạng người; kiểu tóc |

## Lượt lớn (100 hình, đã vẽ, chờ user góp ý)
Khai báo ở `luot_lon.py`, bộ phận ghép ở `bo_phan.py`, truyện tả gì ở `nguon-luot-lon.md`. Bảng 2 yêu tộc, linh vật; 3 Ma giới, dị tộc; 4 lão quái, ma đạo; 5 tu sĩ Nhân giới, Linh giới; 6 nữ tu. `tat-ca.png` gộp cả 186.
Đã rà lại với chương gốc (sửa 9 người) và tách các nhóm giống nhau (đo bằng `giong.py` của skill).

## Lượt 50 người (đã vẽ, chờ user góp ý)
Người có từ 3 lô trở lên và có câu tả ngoại hình. Bảng 7 Nhân giới, 8 Linh giới, 9 Ma giới và giới ngoại; nguồn từng người ở `nguon-luot-lon.md`.
- Tự thêm đáng chú ý: tai và đuôi khỉ của Đề Hồn, râu và cánh trùng của Kim Đồng, chồi lá của Chi tiên, đốm báo của Báo Lân thú (đều theo bản thể); Dương Lộc mặc áo, đứng như người.
- Bỏ vì chương gốc không đủ tả: Tôn Hỏa (áo đen là của Mạnh Địch), Minh lão quái, Thanh nhi, Vũ Huyễn, Đỗ Đông, Anh Trữ, Tần Ngôn.
- Góp ý của user cùng lượt: Diệu Hạc vẽ lại dạng trung niên; Ô Sửu thêm xương (user chốt 2026-12-24: giữ cả hàm xương và chuỗi xương).

## Lượt 49 người (bảng 10–12, đã vẽ, chờ user góp ý)
Người từ 3 lô trở lên có tả ngoại hình, chọn người có dấu nhận diện rõ. Bảng 10 Nhân giới, 11 Nhân giới và Linh giới, 12 Linh giới yêu tộc và Ma giới; nguồn ở `nguon-luot-lon.md`.
- Bộ phận mới: `ran_do` (hỏa mãng Quật Diệu), `kiem_to` (cự kiếm Phí Dạ), `tay_to` (Kim lão quái), `long_nguc` (Trầm Trọng Sơn), `lang_hoa_xanh` (Anh Nhi).
- Chọn dạng: Huyết Độc dạng nho sinh tóc đỏ (tách khỏi Độc Giao), Văn Tường dạng trẻ, Cố đông chủ dạng trung niên, Thiên Khốc dạng hắc bào trùm kín (chưa vẽ dạng cự hán có sừng), Diệp Sở da thật (không phải dạng giả Mộc Linh), Lam thị Song Ma vẽ người anh.
- DB gán nhầm, đã bỏ: áo trắng của Triệu lão, thủ trạc của Liễu nhi, đại hán áo xanh của Âu Dương (người khác cùng tên), tóc xoăn của Kim lão quái, hắc bào của Húc Thiên.
- Bỏ khỏi lượt: Băng Phách tiên tử (chính là Băng Phách ở khung A).

## Chữ ký của bộ: phiến lá trên đai (user chốt 2026-12-23)
Hoa văn lá trên Chưởng Thiên Bình (ch. 11–12: "hoa văn hình dạng như phiến lá") giấu trên đai lưng, nhìn qua như thớ dây lưng xoắn, soi kỹ mới thấy là lá.
- Vẽ ở `la_ky` trong `ve_nhan_vat.py`, gọi từ `dai_eo(c, -95, -70)` nên mọi người khung A tự có, không khai trong `phu`.
- Lá to, nghiêng trái: đầu trên chạm viền trên đai (x=72), đầu dưới chạm viền dưới đúng chỗ dải đai thõng (x=38); bụng phình lệch kiểu xoắn để nằm gọn trong đai.
- Viền đen 4px như nét chung, gân chữ S đen 3px. Không tô màu, không đổi theo màu đai.
- Đã loại: lá ở nếp vạt áo (quá lộ), lá màu theo đai (gân lạc quẻ), lá nghiêng phải, lá nhỏ.
- Vật che một phần lá là chấp nhận được (ống tay áo rỗng của Thi Tiêu, lẵng hoa của Anh Nhi); đai đen thì lá chìm.

## Lượt hàng loạt 368 người có tả (bảng 13–31, xong 2026-12-23)
Vẽ 350 người, bỏ 18 (trùng người đã vẽ, nhóm không tách được, chỉ có hình thú hoặc chỉ được nhắc tên; lý do ở `hang-doi/bao-cao-L<n>.md`). Tổng bộ: 585 người. Người không có câu tả: chưa vẽ (user dặn).
- Cách chạy: `hang-doi/hang-doi.json` → 8 subagent/lượt theo `hang-doi/prompt.md` → `gop_luot.py <n>` ghi `bang_them.py` + `nguon-luot-lon.md` → soi, `hang-doi/giong_bang.py` (thay `tat-ca.png` khi bộ lớn) → sửa bằng `_sua()` cuối `bang_them.py`.
- Quy tắc thêm vào prompt sau khi soi: chia đều kiểu tóc (tránh khuôn tóc đen dài + búi + áo trơn); mái bằng + mắt to chỉ cho trẻ dưới ~15 (user góp ý Diệp gia lão tổ); răng nanh, mắt trắng chỉ khi truyện tả hoặc là yêu/ma.
- `tat-ca.png` chụp ở nửa cỡ (2280 px ngang) vì Chrome không vẽ nổi ảnh cao 30.000 px.
- User chốt: Bất Diệt (Dạ Xoa Vương) và Bất Diệt Thiên Tôn là 2 người; Phúc Thiên Cư Sĩ là lão tổ Bạch gia (đã ghi trong `ta`); Tần Mị Nhi giữ mặt trẻ con.
- **Nhóm chỉ có hình thú: vẽ cùng đợt linh trùng, linh thú** (user dặn): Sư Cầm thú, Tam thủ thanh hoa cự mãng, tam thủ cự mãng (có thể là 1 con), Minh lão quái (hoá thân giao), Thiên Vu (thi cốt nửa người nửa ngựa); thêm các yêu thú bị bỏ ở đợt sau. Nhóm nhiều đầu/nhiều tay (Huyết Diễm, Phạm Thánh kim thân) cũng để đợt đó.
- Người không có câu tả: dùng hình bóng chung (user chốt 2026-12-24; ba dáng nam, nữ, trùm áo trong `bong.py`), xuất ra web bằng `tools/xuat_hinh.py`.

## Cần ảnh phim
- [x] **Không vẽ, giữ nguyên hoặc để bóng (user chốt 2026-12-24):** Dư Tử Đồng, Thiên Diệu Linh Hoàng, Thiên ngoại Ma quân, Thiết Sí ma.
- [x] **Đệ nhị Nguyên Anh Hàn Lập** (c00225, trước gọi Ma Anh; user đổi ý 2026-12-24): bản sao Hàn Lập, áo vải giản dị, `de_nhi_nguyen_anh.py`.
- [x] **Vẽ 2026-12-24 (theo-phim.png):** theo ảnh phim: Thiên Hận lão quái (truyện ch. 738 tả đầu trọc, user chốt theo phim), Mai Ngưng (áo lục thay áo vàng của truyện), Yến Như Yên, Văn Tư Nguyệt (áo tím), Lý Hóa Nguyên; theo lời user: Trần Xảo Thiến (đồng phục trắng vàng Hoàng Phong cốc); tự thiết kế: Thiên Khuê Lang Vương.
- [ ] **Đã vẽ nhưng thiếu điểm nhấn từ truyện:** Tống sư điệt, Điền Cầm Nhi, Mặc Ngọc Châu, Mặc Thải Hoàn, Phượng Băng, Hồng Phất, Lung Mộng, Lữ Lạc, Tống Mông, Vương Thiên Cổ, Hợp Hoan lão ma; lượt 50: Nghiêm thị, Trương Tụ Nhi, Hoa Tây tiên tử, Triệu Vô Quy, Vô Cấu lão tổ, Đồng Nha.
Người quá ít thông tin hoặc không có điểm nhấn lấy từ truyện; hỏi user có ảnh chụp từ hoạt hình không.
- [x] **Mộ Phái Linh:** user đã đưa ảnh; dặn màu áo theo truyện.
- [x] **Tân Như Âm:** user duyệt bản hiện tại, không cần ảnh.
- [ ] **Chu Quả Nhi:** chỉ có áo vàng, mặt tròn, mắt to; không có vật hay kiểu tóc đặc trưng. Cần ảnh nếu có.
- [x] **Cực Âm tổ sư:** user đã đưa ảnh; hình xăm bên phải trán, râu tóc xám.

## Các đợt sau
- Huyền Cốt (đợt 2, vẽ sớm): thân thiếu niên (ch. 420, 432), mái lệch, áo lam, lửa xanh lam (theo phim).
- Hết nhóm từ 7 lô trở lên, trừ 7 người thiếu tả ở mục "Cần ảnh phim". Người dưới 7 lô: đã vẽ 50 người ở bảng 7–9, số còn lại chưa lên kế hoạch.

- [x] Báo Lân thú: đã vẽ dạng thú 2026-12-24 (`bao-lan-thu.png`, chờ user xem): báo vàng ngồi, hai sừng xanh biếc, đồng tử bạc (ch. 1389).
- [x] Lượt 6 (bảng 35–40): 107 người mới mở trang ở G-123, chờ user xem. Bỏ 2 người truyện không tả: Thiên Phù chân nhân, Thiên Bảo Thượng Nhân.
- [ ] Râu mảng đặc `quai` (user chê ở Lý Hóa Nguyên) còn 15 người ở các bảng đã duyệt; hỏi user có đổi sang `quai_ngan` không.

## Phiên bản khác của một nhân vật
- [x] Hàn Lập, "Hàn trưởng lão Lạc Vân Tông" (`han_lap_lvt.py`, user chốt 2026-12-24 theo hai ảnh phim): hình hiển thị của Hàn Lập trên web, thay bản khung A. Bản gốc vẫn giữ trong `khung-a.svg`.
