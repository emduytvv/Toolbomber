# Sổ địch · bước 1, vòng sửa 2 · 21/12/2026

[Đề gốc](../thiet_ke/de_bai_buoc1.md) · [Báo cáo soi](../phan_tich/20261220_buoc1_so_dich.md) · [Kết quả vòng 1](../phan_tich/20261220_buoc1_sua1.md)
· [Soi lần 2](../phan_tich/20261220_buoc1_soi2.md) · [Kết quả vòng 2](../phan_tich/20261220_buoc1_sua2.md)

**Chỉ phân tích.** Chưa dùng cờ để lao chạm. Chưa thay mốc 0,15 s. Rank hết giờ hoà. Sổ không xử kết quả.

**Vòng 2 qua 77/77 ca giả.** Bốn trận mốc giữ 32/32 khiên, 65/65 lượt thoát và 16/16 ô đồ. Nhóm 14 trận đạt 223/226 lượt, còn 3 lượt máy nghi Kim và lệch 1 ô đồ của mình. Lô 10 đạt 117/117 lượt. Cả ba nhóm vẫn trượt cờ Kim theo trần 3 và thiếu mã pet. Ngưỡng 20 mẫu quan sát được xét riêng từng ID.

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
- `tu_thoat` ghi dấu nhả sống có bất tử. `mau["kim"]` giữ nhãn cuối từng lượt. Nhật ký có thể có `sua_thoat` cùng số lượt. Nếu có thể có pet, chờ hết cửa sửa 1 s sau nhả. Mất ID pet, tên hình hoặc đứt mẫu thì giữ Kim và ghi `nghi_kim`. Chỉ gỡ nghi cho máy không có pet khi dòng trống khớp thêm dấu của ShieldFlash hoặc GinsengEffectOff.
- `nhot.lan` đếm lượt quan sát được. `nhot.lot_mau` ghi khi bộ đếm tăng mà thiếu sườn nhốt. `nhot.tong` cộng hai nguồn. Lượt lọt mẫu không có giờ vào, ra chắc chắn. Không chấm chung với lần thấy đủ sườn.
- Kim 41 hoặc món lạ như 42 mất gần ai thì dự phòng ngay cho người đó. Sau 0,15 s kiểm tia và vị trí. Hai người cùng sát vẫn nghi. Không coi người chỉ cầm được hai Kim là luật. Chưa trừ món nhặt bị thay khi đổi ô.
- Thiếu nguồn đồ không tính là mất món. Món hiện lại khi còn chờ thì bỏ dự phòng. Chết hoặc hồi sinh thì huỷ phần của người đó. Rank mã N có khiên ngoài trần vẫn ghi đồng hồ, không trừ khiên tay.
- `het_kim` cần đủ mẫu và mức trên bằng 0. `het_han_c1` còn cần đang sống và pet hết lượt hoặc đang nhốt quá 0,3 s chưa thấy pet. Bẫy chuột theo cùng luật. Thiếu dữ liệu có thể khoá cờ suốt trận.
- `dong_doi_kip_cuu` xét người cùng đội còn sống, không nhốt. So giờ đi bốn hướng tới vùng chạm với mình, cộng biên một gói cho đồng đội. Chưa xét đường vòng qua vật cản. Thiếu vị trí hay đội thì trả `None`. Chỉ khi trường này là `False` mới cho bật `het_han` và `het_sach`. Kiểm lại từng nhịp tới lúc nhả.
- Tốc ô nhớ có thể lệch khi máy nhặt Giày. Xem thêm `chi_so.toc.do_nac` đo bằng dịch chuyển. Tầm lấy từ sức, Radar hoặc Nước, Ultra và cánh tia mới có tâm. `tam_duoi` là cận dưới. Chưa xử lý Quỷ xanh lá giảm tầm. `chi_so.bom` tách `suc_chua` và `dinh_quan_sat`.
- Lò xo suy số cái từ thời gian bay. Đinh, Bẫy, Keo, Vỏ chuối dựa vào ID bẫy. Chủ Bóng điều khiển suy từ vị trí, bst và kiểu bóng. Nếu chưa phân được, giữ `ung_vien` và không cộng đỉnh. Phi tiêu dùng đường bay nếu có, nếu thiếu thì đoán từ nổ sớm. Chưa xác nhận ID người ném. Thiếu dấu khi ném hụt trên file cũ, Khoan hụt, tàng hình mà không đặt bom, Kính, Bình oxy và Thuốc.
- Hồ sơ khoá theo chế độ, nguồn và ID. Khai bot tập qua `phan_xa.bot_id` hoặc `loai` theo ID. Không nhập chung hồ sơ tên cũ. `quan_sat` và `khoang` tính từ gói nhận. `phan_xa` để trống khi chưa đo trễ mạng hai phía. Dự phóng đường thẳng có vật cản, chưa mô phỏng trượt góc. Mốc hộp tính khi hiện.

## Bản ghi bổ sung

`nao_pro/thong_so_pro.json` giữ `o_them.bat=false`. **Chưa bật thử trận thật.** Nếu bật trên hạ tầng hiện tại, thiếu kênh riêng sẽ báo `o_them_loi` và dừng. Cần bổ sung `doc_nhieu_rieng(ds, han=...)` trên kết nối độc lập, đóng khi lỗi giữa phản hồi. Hạn tuyệt đối theo `perf_counter`. Không đổi hạn socket của não.

Luồng phụ có 3 ms từ lúc nhận việc để đọc và giải cả đợt. Lỗi thì dừng tới khi tạo nguồn mới. Dò pet thiếu ID mỗi 0,1 s trong 5 s đầu, sau đó mỗi 5 s. Dùng lại Phi tiêu. Chỉ ghi thay đổi. Việc ghi vẫn có thể tranh khoá với bộ ghi mẫu.

`phat_lai` lập chỉ mục `t_mau` trước khi phát. Dòng cũ thiếu giờ nguồn ghép vào mẫu kế tiếp. Giữ cả đường tiêu xuất hiện rồi biến mất giữa hai mẫu. `thoat`, `thoat_vt`, `khien_doi` dùng để đối chiếu sau. Chưa xác minh kiểu vector trên trận thật. Mọi phép mới **chưa thẩm định**.
