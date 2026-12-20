# cham/: kiểm máy, đánh lô xen kẽ, chấm bản não (Claude chính giữ)

Lập 20/12/2026 theo báo cáo soát [../tai_lieu/phan_tich/20261220_soat_quy_trinh.md](../tai_lieu/phan_tich/20261220_soat_quy_trinh.md) và điều người dùng chốt ~14:45
(6 trận xen kẽ cũ / mới, kiểm máy trước, thước nhiều thông số, phòng giả chỉ là bộ lọc ~15 phút).

**Thư mục này và `quy_tac.json` chỉ Claude chính sửa. Agent viết code não KHÔNG sửa `cham/`, `nao_pro/dat_lo.py`, `nao_pro/dem_*.py`, `nao_pro/mo_tran.py`, `nao_pro/do/loai_goc.py`, `nao_pro/do/gon.py`.**
`bang_diem.py` in mã băm của chúng ở cuối bảng: số băm đổi giữa 2 lần chấm = có người sửa thước.

Chạy từ `Bot_auto/`, python = `~/SacNuocAutoClick/.venv/bin/python` (gọi tắt `PY`).

## 1. Kiểm trước khi đánh: `nao_pro/truoc_tran.py` (chỉ đọc)
`PY nao_pro/truoc_tran.py` → từng dòng `ĐẠT` / `KHÔNG` / `LƯU Ý` + lý do. Mã 0 = nên đánh, 1 = không (đọc dòng `KHÔNG`, báo người dùng tắt bớt).
Kiểm: tải máy, League of Legends / Riot (chỉ in TÊN ứng dụng), ping máy chủ game, game HLM36 (tìm PID qua `command3.txt`) đúng nick `xHyo` + đúng kênh
`free6` (Tự do · Kênh 6, đọc bộ nhớ 0x7bca38) + ở sảnh / phòng + không hộp thoại, không việc nặng / bàn kiểm nào đang chạy, không lô khác đang đánh.
Chỉ in: ô đồ 1-8, trễ game tự đo (ở sảnh là số cũ), file não sửa dở.

## 2. Đánh 1 lô 6 trận xen kẽ: `nao_pro/danh_lo.py`
```
python3 do_dac/chay_roi.py do_dac/ban_ghi/lo8.log PY -u nao_pro/danh_lo.py --cu d6f8b83 --moi cay --ten lo8
```
- `--cu` commit bản cũ (xuất ra `do_dac/ban_ghi/ban_lo/<commit>/`, không đụng cây làm việc); `--moi cay` = cây làm việc (hoặc 1 commit).
- Vòng 2a (soi Codex): giữ khoá flock `/tmp/sacnuoc_dang_danh` TRƯỚC mọi việc (bận → mã 10); hồ sơ cố định xHyo / command3.txt / free6, đúng 1 PID cho tệp lệnh.
- Cha dựng + xác minh phòng KHOÁ bằng `nao_pro/dieu_phong.py`; mỗi trận 1 con `nao_pro/choi_lo.py --goc <bản>` chỉ chơi trong ĐÚNG phòng đó (mất phòng → con thoát mã 8, không dựng lại).
- Mọi cú bấm / phím ngoài trận qua CỔNG: đọc bộ nhớ ngay trước từng lần gửi (nick, kênh, màn, cờ nhường quyền); sai 1 lần là khoá hẳn, mã 7 "cần người can thiệp".
- Trận đầu không sạch → dừng lô (cả 2 bản). Sau đó không sạch → bù cùng bản, tối đa 2. Gục 2 trận liền → dừng. Con mã khác 0 → dừng.
- Dừng êm: `kill -TERM <PID danh_lo>`: dừng + chờ con, rời ĐÚNG phòng của lô (đang trận thì chờ hết trận), XÁC NHẬN sảnh + không hộp thoại; không xác nhận được → mã 9.
- Cờ nhường quyền `/tmp/sacnuoc_nhuong_<PID>` (người dùng cầm game: tool tự ghi khi thấy người giữ phím / rời trận / bấm vào cửa sổ lúc tool dựng / dọn). Trả quyền: `PY nao_pro/an_toan.py --tra-quyen <PID>`.
- Mã: 0 xong · 1 máy chưa sạch · 2 lỗi chuẩn bị · 3 dừng giữa lô · 7 cần người · 8 mất phòng · 9 dọn không xác nhận · 10 bận · 143 SIGTERM.
- Thử từng chốt theo thứ tự an toàn: `PY nao_pro/phong_lo.py kho` (chỉ đọc) → `PY nao_pro/danh_lo.py --cu d6f8b83 --thu-kho --thu-xem do_dac/ban_ghi/20261220_091251_pro.jsonl.gz`
  (không bấm) → `PY nao_pro/phong_lo.py dung_roi` (dựng phòng khoá + rời + xác nhận, không đánh) → `PY nao_pro/vong_pro.py --choi <PID> --so 1` (1 trận) → lô 6 trận.

## 3. Chấm: `cham/bang_diem.py` (chỉ đọc bản ghi)
`PY cham/bang_diem.py --lo do_dac/ban_ghi/lo_<tên>.json` (hoặc `--cu GIO.. --moi GIO..`; 1 nhóm: `GIO ...`; thêm `--tung-tran`).
In: điều kiện từng trận (sạch hay không, tải máy) → bảng 6 nhóm (kết quả, tấn công, nối bom, giữ mạng, nhịp, món) bản cũ / mới cạnh nhau, cột nguồn, cột so sánh
→ bảng MÓN (mỗi món: dùng · hiệu quả · phí · chi tiết + cách chấm) → KẾT LUẬN theo `quy_tac.json` → mã băm.
- Nguồn: `BN` bộ nhớ; `BN+` bộ nhớ, nguồn dính gán bằng `nao_pro/mo_tran.py`; `GH` lệnh của bot ghép bóng thật; `TK` bot tự khai (chỉ để hiểu).
- Trận không sạch bị loại khỏi số gộp (`--ca-khong-sach` chỉ để chẩn đoán). Ít mẫu: `THIẾU MẪU`. Số chưa tính được: `—` + "cần ...".
- Kết luận: GIỮ khi giữ mạng không xấu đi VÀ ít nhất 1 số tấn công tốt lên ≥ 15 % (đủ mẫu); cần ≥ 3 trận sạch mỗi bên. Mã 0 giữ, 1 không giữ, 2 thiếu mẫu.
- `cham/sach_mang.py FILE...`: riêng phần "trận sạch" (trễ p95 < 100 ms, lệch vị trí p95 < 50 px, im gói < 1 s; chỉ số bộ nhớ).
- `nao_pro/dat_lo.py` cũ giữ nguyên để so, không còn là thước chính.

**Món: "có hiệu quả" nghĩa là gì** (ghi cả trong bảng):
| Món | Dùng | Có hiệu quả | Phí / khác |
|---|---|---|---|
| Đinh, Phi tiêu, Bóng điều khiển | túi trừ (BN) | đòn (pro_mon, TK) có máy dính trong vùng nổ (BN+): tách nhốt / chỉ bào khiên | phí = dùng − hiệu quả; mình tự dính vì bóng của đòn |
| Lò xo | túi trừ | 2 s sau nhảy không dính | nhảy xong vẫn dính. "Thoát khi hết đường / đổi bên rồi nối": chưa (cần lý do nhảy + bộ chấm ô an toàn) |
| Khiên, Khiên đội, Khiên Plus | túi trừ, khiên bật | lúc khiên bật có tia chồng hộp nhân vật (công thức dính của game) | phí = không tia nào tới; hết khiên khi còn trong tia |
| Kim | túi trừ | bị nhốt, Kim trừ, rồi thoát | chết trước khi kịp Kim; thoát không trừ Kim = pet / khác |
| Keo, Bẫy chuột, Vỏ chuối, Bóng tàng hình | túi trừ | **chưa tính**: cần ghép chỗ đặt với hiệu ứng trên từng máy (s["hieu_ung"]) | Keo: tự giẫm (tốc mình tụt) |
| Sâm, Khoan, Radar, Kính soi | túi trừ + giây dùng | đủ đầu trận = lần đầu trước giây 5 | |
| Món mang (ô 1-8) cả trận không dùng | liệt kê | | |

## 4. Kiểm nhanh (phòng giả = bộ lọc): `cham/kiem_nhanh.sh`
```
python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4
```
Số cuối = số việc nặng cùng lúc (4; 2 khi người dùng đang mở game khác). Chạy: bàn tay, diễn tập 40 lượt (chia luồng), bàn cảnh 187 cảnh, bàn trễ, kiem_canh, 30 giây đầu.
Xong: `<thư mục>/tom_tat.txt`, dòng cuối `XONG ma N` (0 không thấy lỗi, 1 có lỗi, 2 có bàn không xong). Đầu `kiem_nhanh.sh` ghi rõ bàn nào bắt được gì / không bắt được gì.
Đợi khi đang có trận thật (khoá). Bản cũ: `NAO_CU=<thư mục chứa nao_pro + mon> bash cham/kiem_nhanh.sh ...`.

`do_dac/nang.sh` (thêm 20/12, mặc định như cũ): `NANG_SO=4` cho tối đa 4 chỗ; đợi khi có khoá "đang đánh".
