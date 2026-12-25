---
name: pntt-ve
description: Vẽ nhân vật chibi tĩnh cho truyện Phàm Nhân Tu Tiên (SVG sinh bằng Python, khung A dùng chung): tra gốc gác, lập phiếu tạo hình, khai báo nhân vật, render rồi soi lỗi. Dùng khi user muốn vẽ thêm nhân vật, "vẽ đợt N", sửa tóc/áo/mặt/vóc dáng một nhân vật đã vẽ, hoặc bàn về tạo hình, khung thân nhân vật.
---

# Vẽ nhân vật chibi PNTT

Mọi file nằm ở `design/k6-nhan-vat/`:
- `ve_nhan_vat.py`: script chính, xuất `khung-a.svg` (bảng đang chốt, 4 người một hàng) và `nhan-vat.svg` (so khung A, C, F).
- `luot_lon.py`: 150 người lượt lớn, xuất `bang-2..9.svg` và `tat-ca.svg`; `bo_phan.py`: bộ phận ghép. Người mới nên khai theo cách này: `M(...)` nam, `F(...)` nữ, tóc = `sau` + `dinh` + `mai` + `cai` (màu `tram`), mặt = `nhin` + `may` + `mieng` + `mong`, tuỳ chọn `gia`, `ma`, `rau`+`rau_kieu`, `lot`, `ngoai`, `canh`, `quang`. Tên hợp lệ xem các dict trong `bo_phan.py`.
- `ke-hoach.md`: 9 nhóm, danh sách từng đợt, vibe đợt 1.
- `ve_nhap.py`: kho phương án khung A–G của Hàn Lập. Giữ lại, không xoá.

## Phong cách đã chốt
- Hình tĩnh, chibi, ít chi tiết. Cả bộ chung khung A, nét viền `#2A2E33` dày 4px, mảng màu phẳng.
- Khác nhau ở màu da, tóc, râu, áo khoác. Mặt dùng chung; chỉ đổi khi gốc gác đòi hỏi (vd Ngân Nguyệt có nét hồ ly).
- Nam và nữ đều vai xuôi. User đã xem bản vai rộng và cầu vai, không chọn.
- **Màu theo phe:** thiện, chính đạo thì quần áo, vibe, aura sáng màu; ma, yêu thì trầm tối, lửa xanh lửa đỏ, máu me. User đưa ảnh phim hoạt hình thì theo màu và dáng chính của phim, kể cả khi truyện tả khác (vd lửa Cực Âm: truyện đen, phim xanh lá); nêu chỗ khác nhau cho user biết. Màu áo mặc định theo truyện (user dặn với Mộ Phái Linh), ảnh phim dùng để lấy kiểu tóc và trang sức; chỉ đổi màu áo theo phim khi user bảo.
- Cổ áo khác nhau theo thân phận, không để ai cũng cổ chéo thư sinh.
- Cùng màu trong truyện thì vẫn tách sắc theo tuổi và thân phận (hoàng sam thiếu nữ vàng nhạt, hoàng bào lão già vàng đất). Tuổi và vai vế phải nhìn ra được: chị, sư tỷ chững chạc hơn em.
- **Mức chi tiết đồng đều cả bộ.** Có ảnh tham khảo cũng không vẽ kỹ hơn người khác: tối đa 3 dấu nhận diện, không chép phụ kiện, hoa văn, khói nền. Trang sức tối đa 1 món mỗi người.
- Vóc khác thường (vd Man Hồ Tử lực lưỡng) chỉ phóng thân, đầu giữ cỡ. Tầm vóc nên chênh lệch nhưng không quá nhiều: `vai` tối đa khoảng (1.22, 1.22), `co` từ .86 trở lên (riêng Đại Diễn tí hon .8).
- Yêu, trùng, khôi lỗi có bản thể: giữ 1–2 nét cơ thể của bản thể (càng, đuôi, cánh), kết hợp quần áo và đầu người. Đã có nét bản thể thì bớt vật đeo. Khôi lỗi: màu theo mục "Khôi lỗi" trong skill `pntt-linh-thu` (kim loại sỉn vàng đồng, điểm cyan neon; user 2026-12-25).

## Quy trình

### 1. Tra gốc gác, đừng dừng ở câu tả ngoại hình
```
python3 .claude/skills/pntt-ve/phieu.py "Băng Phượng" "Nguyên Dao"
```
Script in chủng tộc, nguồn gốc, biến đổi hình dạng, ngoại hình, tính cách; số trong `[ ]` là số file `data/chapters/NNNN.txt`.
**Bắt buộc** mở chương gốc kiểm màu tóc, màu áo, vóc dáng, vật mang theo: hồ sơ DB có thể sai hoặc gán nhầm câu tả của người khác (đã gặp: Phong Hi, Hắc Phượng, Lý Hóa Nguyên), số chương thường lệch 1–6.
Kiểm riêng ba thứ dễ sai: **y phục** ở nhiều giai đoạn (hắc bào của Nguyên Dao chỉ là áo trùm giấu thân phận, y phục thật là cung trang lục), **màu công pháp** (lửa, khí), **bộ phận đúng loài** (phượng là cánh băng; lông có đốm mắt là đuôi công).
Lý do có bước này: bản Ngân Nguyệt đầu chỉ có tóc bạc, da trắng theo câu tả, mất hẳn chất hồ yêu.

### 2. Lập phiếu tạo hình
1. **Gốc:** chủng tộc, bản thể, công pháp.
2. **Môi trường:** nơi sống, tông môn.
3. **Ngoại hình** truyện tả.
4. **Vibe:** 1 câu, điều người xem phải cảm được ngay.
5. **Dấu nhận diện:** tối đa 3.

Ghi rõ chi tiết nào truyện có, chi tiết nào tự thêm. Chỉ tự thêm thứ trung tính (kiểu búi, viền áo); không tự thêm lửa, khí, phép, đồ quỷ dị vì chúng đổi hẳn vibe nhân vật. Nhân vật nhiều hình dạng: vẽ dạng quen thuộc nhất trước.
Vẽ theo đợt: cho user duyệt danh sách và vibe rồi mới vẽ. Chỉ thêm hoặc sửa một người theo yêu cầu rõ: làm luôn.

### 3. Khai báo trong `NV`
Thêm một `NS(...)`; bảng tự xuống hàng.

| Khoá | Ý nghĩa |
|---|---|
| `ten`, `ta` | tên, dòng tả ngắn |
| `nu` | True: tóc và mặt nữ |
| `da`, `toc`, `rau` | màu da, tóc, râu (`rau=None` là không râu) |
| `kieu` | `bui` (nửa búi có trâm, xoã sau lưng) · `xoa` · `doi` (búi đôi) · `xu` (xù) · `duoi_ngua` · `tram` (nữ, búi cao cài hoa) · `lao` (chải ngược, búi nhỏ) · `quan` (chải ngược, đội quan) · `non` (nón tre) · `trum` (mũ trùm) · `mai` (mái lệch, tóc buộc thấp) · `xoa_nam` · `dao_si` · nữ: `tram_don` (búi cao cài trâm) · `hai_bui` · `bim` (buộc hai bên) · `bui_vang` (búi cao cài vàng) · `bui_nu` (búi cao, không xoã) · `khan` (khăn trùm, vương miện; kèm `khan`, `khan_d` màu khăn) · `vat_vai` (kèm `toc_vat`) |
| `ao`, `ao_d`, `vien`, `dai`, `giay` | áo, nếp gấp, viền cổ, đai, giày |
| `tui` | True: túi trữ vật bên hông; nữ không túi thì có dải lụa |
| `co_ao` | kiểu cổ, chọn theo thân phận: `cheo` (mặc định, thư sinh, tu sĩ) · `lech` (võ phục cài lệch) · `v` (nữ, chữ V cân) · `ngang` (cung trang ngang ngực) · `dung` (cổ đứng, lạnh hoặc quyền quý) · `tron` (giản dị, khôi lỗi) · `ho` (phanh ngực, thô hào) · `choang` (áo trùm cài khuy) |
| `rau_kieu` | `ram` (mặc định) · `dai` (râu dài lão giả) · `ngan` (vài cọng dưới cằm) · `chom` (chòm râu) · `ba_xich` (râu quá đai) |
| `mat` | bỏ trống là mặt chung · `xao` (lão mưu mô) · `hiep` · `hep` (mắt dài nhỏ) · `trong` (thi nhân) · `sang` (mắt phát quang) · `cuoi` (lão cười tít) · `hien` (lão hiền hòa) · `lanh_loi` (thiếu niên) · `to` (thiếu nữ mắt to) · `mat_na` (mặt nạ bạc) · `yeu` (nữ bệnh yếu) · `tham` (nam trẻ thâm trầm) · `mi` (nữ kiều mị, kèm `moi`) · `lanh` (nữ lạnh lùng, kèm `mong` màu mắt, `moi` màu môi) · `may_kiem` (ma tộc, kèm `mong`; `may='ngan'` là mày ngắn, cười nhẹ) · `vo_cam` (khôi lỗi) · `ngac` · `kep` (mắt kép) · `tho` · `mu` |
| `ho`, `vai=(sx,sy)`, `tran`, `co` | nét hồ ly · phóng thân · tay trần · thu nhỏ cả người |
| `phu=[...]` | bộ phận riêng: `dao`, `ho_lo`, `hac_khi`, `khi_tim`, `vong_vang`, `lua_doc` (xanh lá), `lua_lam`, `canh_phuong`, `mao_vu`, `kim_quang`, `ong_truc`, `xam_am`, `kiem_luc`, `moc_kiem`, `quat`, `bang_diem`, `hoa_sau`+`hoa_truoc`, `tai_dai`, `an_sen`, `khan_che`, `tran_ban`, `chan_tran`, `tai_soi`, `soc_den`, `cang_cua`, `canh_mau`, `duoi_ngac`, `bua`, `canh_trung`, `tay_phu`, `tai_nhon`, `tinh_thach`, `tinh_thach_den`, `sung` |
| `da2` | màu nửa thân bên phải (nửa kim loại) |

Riêng `luot_lon.py` (`phu` có thêm `ran`: độc xà cuộn cạnh chân; `kieu`/`mat` ghép từ `bo_phan.py`): `lot` ghép nhiều lớp bằng `+` (`khoac`, `vien`, `vat`, `vay` váy màu `ao2`, hoa văn gấu áo `hoa` `la` `sao` `tuyet` `may` `soc` màu `van`) · `tay` màu tay áo · `canh_kieu` (`xoe`, `cao`, `cup`) · `dinh='buom'`, `sau='duoi_thap'` · bộ phận khai cuối `luot_lon.py`: sừng `sung_mot` `sung_cong` `giac_ngan` (màu `sung`), `song_kiem`, `phat_tran`, `quai_truong`, `ham_xuong`, `chuoi_xuong`, `na_soi`, `tay_cut`, `tai_khi`, `duoi_khi`, `duoi_long`, `gai_lung`, `tia_dien`, `mat='kho_lau'`, `cai='mu_long'`/`'non_xanh'`, `mieng='toe_trang'`.

Râu và tóc phải **cùng một mã màu** (`rau` = `toc`); người cao tuổi thì râu tóc bạc hoặc hoa râm. Nếu truyện không tả màu, chọn rồi báo user là tự chọn.
Cần bộ phận mới (sừng, cánh, vảy...): viết hàm nhỏ rồi đăng ký vào `SAU` (sau lưng), `TRUOC` (trên thân) hoặc `DAU` (trên mặt), khai tên trong `phu`.

Toạ độ: gốc ở giữa hai chân, y âm là lên trên. Đầu vẽ theo bán kính 100 rồi `at()` thu phóng. Vật sau lưng vẽ trước thân (xem `ghep`).

### 4. Render và tự soi
```
python3 design/k6-nhan-vat/ve_nhan_vat.py
.claude/skills/pntt-ve/render.sh design/k6-nhan-vat/khung-a.svg
```
Mở PNG bằng Read và sửa xong mới gửi. Kiểm:
- [ ] Tay áo mọc liền từ vai, không lệch thân, không phình. Nét trong dừng ở nách, **không kẻ từ nách lên vai**.
- [ ] Đai kín hết eo, chạm hai mép hông (`dai_eo`).
- [ ] Không còn vệt màu da hay mảng nền lọt ra ở vai, cổ, nách.
- [ ] Tai và mắt đúng loài (tai hồ ly ngắn, nhọn, xoè; dài quá thành tai thỏ). Lông mày không làm mặt cau có ngoài ý muốn.
- [ ] Phụ kiện không che mắt, không bị đầu che mất, không đè lên tên, không tràn sang ô bên.
- [ ] Nhìn cả bảng: không ai rậm chi tiết hơn hẳn.
- [ ] Che tên vẫn đoán được; đặt cạnh người cùng nhóm không lẫn.
- [ ] Không ai na ná ai: render `tat-ca.svg` rồi chạy `python3 -B .claude/skills/pntt-ve/giong.py`; xem bằng mắt các cặp đầu bảng (khoảng dưới 9). Tách bằng kiểu tóc, râu, `tay` (tay áo khác màu), `lot`, `canh_kieu`; không tách bằng vật bịa, **không kéo giãn đầu** (tóc, búi méo theo; user đã chê).
- [ ] Nhân vật cũ không đổi: sao `khung-a.svg` ra scratchpad trước khi sửa hàm dùng chung, rồi so lại.

Xong lượt lớn: rà theo skill `pntt-ve-audit` (quy tắc ở `.claude/skills/pntt-ve-audit/quy-tac.md`; chi tiết truyện tả phải giống, suy đoán phải có cơ sở).

### 5. Gửi user và nhận góp ý
- **Cần ảnh phim:** ai có quá ít thông tin, hoặc vẽ xong không có điểm nhấn lấy từ truyện (điểm nhấn tự bịa không tính), thì ghi vào mục "Cần ảnh phim" trong `ke-hoach.md` (thiếu gì, cần ảnh thấy rõ gì) và hỏi user khi gửi bảng.
- Gửi đường dẫn PNG, nêu chi tiết tự thêm và điểm còn phân vân.
- Góp ý về một bộ phận: chỉ sửa bộ phận đó, giữ nguyên phần còn lại. Câu có thể hiểu hai cách (của một người hay cả bộ): nói rõ cách mình hiểu khi gửi bản sửa.
- Thử phương án mới thì xuất ra file riêng, không ghi đè bản đang chốt.
- Xong một đợt: đánh dấu trong `ke-hoach.md`. Ghi log và commit theo skill `wrap`, khi user yêu cầu.

## Giới hạn hiện tại
- Khung C và F chưa có bản sửa tay áo và đai như khung A.
- `phu`, `mat` mới chỉ thử trên khung A; bảng so A/C/F giữ 4 người đầu.
- Chưa có: vảy, thân mờ, vóc trẻ con riêng (đang dùng `co`). Viết khi tới nhân vật cần.
