"""Đệ nhị Nguyên Anh Hàn Lập (c00225, trước gọi Ma Anh) -> de-nhi-nguyen-anh.svg, đặt cạnh hình Hàn Lập đang dùng trên web.
User chốt 2026-12-24: bản sao của Hàn Lập, quần áo giản dị hơn. Mặt, da, tóc lấy nguyên từ LVT; bỏ áo choàng, quan vàng, viền vàng, túi.
Cơ sở truyện: 'Diện mục Nguyên Anh này giống Hàn Lập như đúc' (tệp 1890). Y phục là tự chọn theo lời user."""
import copy
import pathlib
import ve_nhan_vat as v
from han_lap_lvt import LVT

DNNA = copy.deepcopy(LVT)
DNNA.__dict__.update(ten='Đệ nhị Nguyên Anh Hàn Lập', ta='bản sao Hàn Lập, áo vải giản dị', ao='#8FA9AE', ao_d='#6E8A90', vien='#DDE5E3',
                     co_ao='cheo', dai='#4A5F66', giay='#34363D', tay=None, dai_trong=False, ngoai=None, phu=('lon_toc',),
                     cai='tram', tram='#7A5638')

if __name__ == '__main__':
    pathlib.Path(__file__).with_name('de-nhi-nguyen-anh.svg').write_text(v.bang([LVT, DNNA], 2).replace('font-size="26"', 'font-size="22"'), encoding='utf8')
