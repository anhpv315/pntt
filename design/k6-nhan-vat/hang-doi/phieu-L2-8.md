# Phiếu L2-8

### Phạm Tự
| Phạm Tự | "Độc tú tài", nho sinh trung niên, nốt ruồi đen trên mặt, kiếm pháp Tuyết Phong (c120; nốt ruồi chỉ DB/đã khớp chương) | Nho sinh áo xám xanh lạnh, tóc búi gọn, mày xếch âm hiểm |
nhom: Nhân giới
tu_them: màu áo xám xanh, kiểu búi, râu mép mảnh là suy đoán; bỏ dấu nốt ruồi nếu không có phụ kiện `not_ruoi` phù hợp (có sẵn ở Lũng Đông)
    M('Phạm Tự', 'Độc tú tài, nho sinh trung niên, nốt ruồi đen', '#F0CDA9', '#2A2628', '#6C7A86', '#C9D1D8', '#3E4852', sau='khong', dinh='bui', cai='quan', mai='nguoc', may='xech', mieng='meo', rau=True, rau_kieu='ria', phu=['not_ruoi']),

### Trầm Tam
| Trầm Tam | Phi Đao Trầm Tam, áo đen, cẩn thận ít nói, phóng 18 phi đao (c120) | Hộ pháp áo đen, tóc ngắn gọn, dáng chắc |
nhom: Nhân giới
tu_them: tóc ngắn (sau khong, không búi), đai nâu là suy đoán; tuổi trung niên không râu
    M('Trầm Tam', 'Phi Đao, áo đen, ít nói', '#D9AE82', '#221F22', '#2B2A30', '#7A746C', '#5A4332', sau='khong', dinh='khong', cai='tram', mai='ngan', may='ram', mieng='mim', vai=(1.06, 1.04), co_ao='ho'),

### Tịch Thiết Ngưu
| Tịch Thiết Ngưu | tráng hán thô lỗ mặt nhiều thịt, thô nhưng không ngu, thuộc hạ phàm nhân (c123) | Tráng hán áo vải nâu, đầu trọc bóng, mặt bè |
nhom: Nhân giới
tu_them: đầu trọc/áo vải thô nâu đất là suy đoán (dân thường võ lâm)
    M('Tịch Thiết Ngưu', 'tráng hán mặt nhiều thịt, áo vải thô', '#C78F64', '#2A2628', '#8A6A48', '#B89C74', '#4A3826', vai=(1.2, 1.1), tran=True, sau='khong', dinh='khong', mai='troc', may='ram', nhin='ti', mieng='nhech', co_ao='tron'),

### Khổ Tang
| Khổ Tang | tiểu hòa thượng Bồ Lộ sơn, vẻ mặt đau khổ, hay tụng kinh niệm thiện (c129, 131) | Tiểu hoà thượng đầu trọc, áo xám nâu, mặt sầu |
nhom: Nhân giới
tu_them: áo cà sa vàng nâu nhạt, dáng nhỏ là suy đoán; "tiểu" nên co .9
    M('Khổ Tang', 'tiểu hoà thượng mặt đau khổ, áo nâu', '#F6D2B4', '#2A2628', '#B8864A', '#E3C79A', '#6A5236', co=.9, sau='khong', dinh='khong', mai='troc', may='xuoi', nhin='thuong', mieng='mim', co_ao='tron'),

### Hùng Đại Lực
| Hùng Đại Lực | đại hán to lớn nhiều râu, đeo đại đao, Thiên Thuỷ trại (c129) | Hán tử râu quai nón, áo da sẫm, vai rộng |
nhom: Nhân giới
tu_them: đại đao không có phụ kiện, bỏ; áo da nâu đỏ, tóc xù buộc thấp là suy đoán
    M('Hùng Đại Lực', 'đại hán nhiều râu', '#C78F64', '#33281E', '#7A4A36', '#B58A5A', '#3A2A20', vai=(1.22, 1.14), sau='xu', dinh='khong', mai='xu', may='ram', mieng='nhech', rau=True, rau_kieu='quai', co_ao='ho'),

### Diệp Báo
| Diệp Báo | hán tử mặt ngựa, đi chân không, Tần Diệp lĩnh, nóng tính (c130) | Hán mặt dài, chân trần, áo ngắn xanh rêu |
nhom: Nhân giới
tu_them: áo xanh rêu, tóc buộc đuôi thấp là suy đoán; chân trần dùng phụ `tay_tran`? không rõ phạm vi nên ghi giay=da
    M('Diệp Báo', 'hán tử mặt ngựa, chân trần', '#D9AE82', '#2E2A26', '#5E6E4A', '#A8B488', '#3E4A30', sau='duoi_thap', dinh='khong', cai='dai_duoi', tram='#2E2A26', mai='nguoc', nhin='doc', may='xuoi', mieng='meo', co_ao='lech', giay='#D9AE82'),

### Diệp Tính
| Diệp Tính | lão giả mặt đỏ, Diệp gia/Hoàng Phong cốc, nóng nảy thực dụng (c143, 147) | Lão giả mặt hồng, tóc bạc búi cao, áo đỏ gạch |
nhom: Nhân giới
tu_them: Hoàng Phong cốc nên áo sáng; chọn đỏ gạch hợp mặt đỏ (suy đoán), râu bạc ngắn
    M('Diệp Tính', 'lão giả mặt đỏ, Hoàng Phong cốc', '#E8A88C', '#E6E6E2', '#B8624A', '#F0D9B8', '#6E3A2A', dinh='cao', cai='mien', tram='#C9CBC4', mai='nguoc', may='xuoi', mieng='meo', gia=1, rau=True, rau_kieu='ram', co_ao='dung'),

### Mộ Dung Sam
| Mộ Dung Sam | trung niên dáng thư sinh, điềm tĩnh, sư huynh Hoàng Phong cốc (c143) | Thư sinh trung niên áo xanh nhạt, ba chòm râu thưa |
nhom: Nhân giới
tu_them: áo xanh ngọc nhạt, râu `ba_chom` là suy đoán (tránh áo vàng/trắng của Chung Linh Đạo, Trần Xảo Thiến)
    M('Mộ Dung Sam', 'trung niên thư sinh, Hoàng Phong cốc', '#F0CDA9', '#2A2830', '#8FB5B0', '#E3F0EA', '#4A7470', sau='vai', dinh='khong', cai='quan', mai='bay', may='kiem', mieng='mim', rau=True, rau_kieu='ba_chom', lot='vien', co_ao='cheo'),

### Hứa lão
| Hứa lão | lão giả gian thương, mặt đầy hồng quang, tham linh thạch, trông Tàng thất Hoàng Phong cốc (c153) | Lão nhỏ thó mặt hồng, đầu hói, áo vàng nâu tham tiền |
nhom: Nhân giới
tu_them: đầu hói ít tóc bạc, râu chòm, áo vàng thổ là suy đoán; không bịa hồng quang phát sáng, chỉ da hồng
    M('Hứa lão', 'lão giả gian thương, mặt hồng', '#F0B898', '#D8D8D2', '#A8844A', '#E8D5A0', '#5E4426', co=.94, sau='khong', dinh='nho', cai='tram', tram='#D8D8D2', mai='troc', may='dai', nhin='cuoi', mieng='toe', gia=1, rau=True, rau_kieu='chom', co_ao='tron'),

### Điền Bặc Ly
| Điền Bặc Ly | chưởng quỹ Vạn Bảo các, trung niên thanh cao nho nhã, khéo bán hàng (c161) | Chưởng quỹ áo gấm tím than, tóc dài buộc, cười nhẹ |
nhom: Nhân giới
tu_them: áo gấm tím than, dải tóc sau lưng, không râu là suy đoán (thương nhân lịch lãm, tránh trùng Lũng Đông tím)
    M('Điền Bặc Ly', 'chưởng quỹ Vạn Bảo các, nho nhã', '#F8DEC8', '#24222A', '#3E4A78', '#C9D2EC', '#262E52', sau='dai', dinh='bui', cai='dai', tram='#24222A', mai='bay', may='cong', nhin='sac', mieng='nhech', co_ao='dung', lot='vien'),
