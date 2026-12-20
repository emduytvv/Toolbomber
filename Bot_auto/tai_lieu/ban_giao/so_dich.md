# Sổ địch · bước 1, vòng sửa 1 · 20/12/2026

[Đề gốc](../thiet_ke/de_bai_buoc1.md) · [Báo cáo soi](../phan_tich/20261220_buoc1_so_dich.md) · [Kết quả vòng 1](../phan_tich/20261220_buoc1_sua1.md)

**Chỉ phân tích.** Chưa dùng cờ để lao chạm. Chưa thay mốc 0,15 s. Rank hết giờ hoà. Sổ không xử kết quả.

**Vòng 1 chưa đạt.** Bàn giả qua 57/57. Bốn trận mốc giữ 32/32 khiên, 65/65 lượt thoát và 16/16 ô đồ. Cờ hết Kim theo đề khớp mọi nhịp ở 13/16 lượt máy. Nhóm 14 trận khác có 11 lượt máy nghi Kim và lệch 1 ô đồ của mình. Chưa có bản ghi thật chứa mã pet. Ngưỡng 20 mẫu quan sát được xét riêng từng ID.

## Gọi từ Bot_auto

```python
from mon.so_dich import SoDich, HoSo, phat_lai

sd = SoDich("may", ghi_kiem=True)
for s, ev in phat_lai(file):
    if ev is None:
        moi = sd.nhip(s)
print(sd.bang())
x = sd.xem(sd.minh.id)
# HoSo().cong_tran(sd, ma_tran, loai={id_tap: "bot"})
```

Dùng `SoDich("rank")` khi đánh rank. Có thể truyền `pet={id: "Pet051"}` và `toi_da_rieng={id: {"kim": 1}}`. Chỉ khai món biết tồn đầu. Đánh máy, người được mang 2 Khiên và 3 Plus. Nếu biết không có Plus thì khai `khien_plus=0` cùng số Khiên. Rank khoá khiên tự động sau mọi ghi đè.

```sh
do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python -B mon/kiem_so_dich.py --bang
do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python -B mon/kiem_so_dich.py --chi 20261219_232748
```

Mặc định chạy bốn trận mốc. `--chi` chạy đúng danh sách. Chạy ít hơn sáu trận, thiếu mẫu hoặc sai tiêu chí gốc trả mã khác 0. `--su-kien` in nhật ký. `--luu` mới ghi hồ sơ. Hai bản ghi cùng trận có thể dùng `--doi-chieu A B --che-do rank`, chưa có cặp HLM36 và xyztt để kiểm.

## Đọc số

- `doc_thang` là trường có sẵn. `dem_duoc` là đếm dấu. `gia_dinh` và `khong_doc_duoc` báo giới hạn. `thieu` liệt kê các món thiếu dấu. `chac_dong_ho` đi cùng `dong_ho`. Khiên và Radar có ms. Bất tử, Sâm, Superman, keo, nguyền và tàng hình dùng thời lượng ước tính.
- `da` đếm lượt quy được. `nghi_dung` không trừ khỏi mức trên. `con` là cận dưới bảo thủ, thường bằng 0. `con_toi_da` dựa trên trần cấu hình và cả món nghi nhặt. Không thấy túi địch. `biet_ton_dau` chỉ áp dụng cho từng món có khai báo.
- Mỗi lần nhốt có một số lượt. `mau["kim"]` giữ nhãn cuối. Nhật ký có thể có `sua_thoat` cùng số lượt. Máy nhả có bất tử là Kim theo quy ước. Người có thể có pet nên chờ 0,3 s sau nhả. Mất dấu thì giữ Kim và ghi `nghi_kim`. Thoát không bất tử và đồng đội sát là nghi bạn cứu. Hiệu ứng pet cho biết có cứu, mã loại lấy riêng.
- Kim 41 hoặc món lạ như 42 mất gần ai thì dự phòng ngay cho người đó. Sau 0,15 s kiểm tia và vị trí. Hai người cùng sát vẫn nghi. Không coi người chỉ cầm được hai Kim là luật. Chưa trừ món nhặt bị thay khi đổi ô.
- `het_kim` chỉ nhìn mức trên. `het_han` đòi đang sống, đủ mẫu, mức trên Kim bằng 0 và một trong hai điều kiện. Pet hết lượt hoặc lượt nhốt hiện tại quá 0,3 s chưa thấy pet. Bẫy chuột theo cùng luật. Dữ liệu thiếu có thể khoá cờ suốt phần còn lại của trận.
- Tốc ô nhớ có thể lệch khi máy nhặt Giày. Xem thêm `chi_so.toc.do_nac` đo bằng dịch chuyển. Tầm lấy từ sức, Radar hoặc Nước, Ultra và cánh tia mới có tâm. `tam_duoi` là cận dưới. Chưa xử lý Quỷ xanh lá giảm tầm. `chi_so.bom` tách `suc_chua` và `dinh_quan_sat`.
- Lò xo suy số cái từ thời gian bay. Đinh, Bẫy, Keo, Vỏ chuối dựa vào ID bẫy. Chủ Bóng điều khiển suy từ vị trí, bst và kiểu bóng. Nếu chưa phân được, giữ `ung_vien` và không cộng đỉnh. Phi tiêu dùng đường bay nếu có, nếu thiếu thì đoán từ nổ sớm. Chưa xác nhận ID người ném. Thiếu dấu khi ném hụt trên file cũ, Khoan hụt, tàng hình mà không đặt bom, Kính, Bình oxy và Thuốc.
- Hồ sơ khoá theo chế độ, nguồn và ID. Khai bot tập qua `phan_xa.bot_id` hoặc `loai` theo ID. Không nhập chung hồ sơ tên cũ. `quan_sat` và `khoang` tính từ gói nhận. `phan_xa` để trống khi chưa đo trễ mạng hai phía. Dự phóng đường thẳng có vật cản, chưa mô phỏng trượt góc. Mốc hộp tính khi hiện.

## Bản ghi bổ sung

`nao_pro/thong_so_pro.json` có `o_them.bat=false`. Khi bật, ghi phần đổi qua sự kiện `o_them`. Các trường gồm `pet`, `thoat`, `thoat_vt`, `khien_doi`, `phi_tieu`. Đọc map pet khi vào trận, rỗng thì thử lại trong 5 s. Hai map giờ và vector thoát đọc cách 0,1 s. Dùng lại Phi tiêu có sẵn. Lỗi đọc thêm ghi một `o_them_loi` rồi dừng phần thêm tới hết trận. Kết nối dùng chung nên vẫn có rủi ro chờ socket. Chưa thử trận thật.

`phat_lai` ghép các thay đổi vào mẫu kế tiếp. Giữ cả đường tiêu xuất hiện rồi biến mất giữa hai mẫu. Hai map giờ và vector dùng để đối chiếu sau, không xác định người bấm hay món đã dùng. Không thêm `ma_nv`. Mọi phép mới **chưa thẩm định**.
