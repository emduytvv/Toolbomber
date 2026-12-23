# Đề bài: đo LUẬT VA VẬT THẬT của game từ bản ghi, để biết vật cản nào làm mất đường nâng cao nào (agent Opus high, 23/12)

Thư mục làm việc: `/Users/duy/Toolbomber/Bot_auto`. Viết tiếng Việt có dấu. Khoảng 45 phút. Chỉ ĐỌC bản ghi và code; không mở / đụng game.

## Vì sao cần
Thiết kế "đi theo ray" (`tai_lieu/thiet_ke/di_theo_ray.md` mục B1) đang giả định: thân nhân vật (hộp 32 × 15 px từ y + 4 tới y + 19) hễ đè lên ô có tường / thùng / bom thì bị chặn hoặc bị game kéo, nên "ô bên / ô chéo bị chặn thì mất đường phía đó" và "rẽ ở giao điểm phải đủ 4 ô". Giả định này suy từ hộp TRÚNG TIA, chưa từng được đo cho VA VẬT.
Vừa có số trái với nó (`do_dac/thu_nua_o/di_ray/hoi_sat_vat.py`, agent slide): trong 33 trận 22–23/12 có 6 lần bot chạy NGANG trọn một ô trong dải đường dưới, ngay trên ô có bom, thân đè lên ô bom 7,5 px, 0 lần bị kéo, tốc bình thường (040723 giây 43,42 và 44,12; 152905 giây 98,08; 125856 giây 55,35). Còn chạy DỌC sát bom thì có ca bị kéo về giữa cột (100307 giây 42,65).
Số cũ có liên quan: `do_dac/SO_DO.md` mục 3 (rẽ góc: "làn mình trống, làn bên phía lệch chặn → luôn rẽ được, game tự trượt về tâm 11 / 11"; trượt KHÔNG đối xứng ngang / dọc, lên / xuống), mục 4 (dừng đúng tâm ô), mục L (điểm xếp ô (x, y + 4)); `mon/di_dung.py` (`truot`, `diem_truot`), `mon/do_truot.py`.
Nếu luật thật lỏng hơn giả định thì mạng đường dày hơn nhiều: bot ray gói 1 có 138 lần đi thẳng giữa ô + 116 lần cắt một ô trong 371 giây, phần lớn có thể không cần.

## Câu phải trả lời (mỗi câu: bảng đếm + ví dụ trận, giây + kết luận CHẮC / CHƯA ĐỦ MẪU)
Tách theo LOẠI vật: tường (`luoi` = "1"), thùng ("2"), bom (`bong`; tách bom đã rời chân và bom mình vừa đặt còn dưới chân), mép sân.
1. **Chạy ngang trên / gần đường dưới** (lệch xuống 6–11 px so với giữa hàng; thêm các dải 0–6, 11–16 để thấy ngưỡng): khi ô ngay DƯỚI ô đang qua, hoặc ô dưới-phía-trước, bị chặn. Kết quả từng lần qua ranh cột: đi tiếp giữ nguyên độ lệch / bị kéo về giữa hàng (bao nhiêu px, bao lâu) / khựng / dừng. Làm tương tự cho lệch LÊN (ô trên bị chặn).
2. **Chạy dọc trên / gần đường trái, phải** (|lệch ngang| 14–20 px; thêm các dải 0–4, 4–10, 10–14): khi ô BÊN (cùng hàng, phía lệch) hoặc ô chéo-phía-trước bị chặn. Cùng các kết quả. Tìm ngưỡng lệch bắt đầu bị kéo.
3. **Đứng / chạy ở vị trí mà hộp thân đè lên ô bị chặn**: phân bố số px đè (theo chiều ngang, theo chiều dọc) trên mọi mẫu, theo loại vật. Số px đè lớn nhất từng thấy mà vẫn chạy bình thường = biên của hộp va vật. Game có hộp va vật riêng không, cỡ bao nhiêu, hay nó xét theo ô + luật trượt làn?
4. **Rẽ ở giao điểm thiếu ô chéo** (đang trên đường dọc, rẽ sang đường dưới, hoặc ngược lại, ô chéo bị chặn): bao nhiêu lần rẽ được thẳng trên đường, bao nhiêu lần bị kéo về giữa ô, mất bao nhiêu ms. Tách bốn hướng (ô chéo ở trên / dưới, trái / phải) vì SO_DO nói không đối xứng.
5. Từ 1–4 viết **luật va vật thật**, dạng bảng: với mỗi đường (trái, phải, dưới) của một ô và mỗi vật (tường, thùng, bom) ở mỗi vị trí (ô bên, ô chéo trước, ô chéo sau): đường CÒN / MẤT / CHƯA BIẾT. So với bảng của thiết kế B1: dòng nào thiết kế đang quá chặt, dòng nào đúng.
6. **Cỡ ảnh hưởng**: áp luật mới (chỉ các dòng CHẮC) vào dữ liệu bot ray gói 1 (`do_dac/thu_nua_o/di_ray/hoi_cut_ray.py` đã đọc được dữ liệu tạm của gói 1 ở `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/`; code gói 1 ở `/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto/nao_pro/ray.py`, chỉ đọc): trong 138 lần đi thẳng giữa ô và 116 lần cắt, bao nhiêu lần không còn cần. Chỉ cần cỡ số.
7. **Danh sách thử trong game thật** cho các dòng CHƯA BIẾT: ít bài nhất, mỗi bài ghi đứng đâu, bấm gì, nhìn gì để kết luận (bot sẽ thử ở ô xuất phát hoặc bàn tập, khoảng 5 phút).

## Dữ liệu và cách làm
- Bản ghi HLM36: `do_dac/ban_ghi/*_pro.jsonl.gz` (dùng càng nhiều càng tốt, ít nhất các trận 21–23/12; lô 26 = 040054 040409 040723 041037, lô 27 = 095952 100307 100621). Cách đọc mẫu (t, x, y, `luoi`, `bong`, phím): xem `do_dac/thu_nua_o/di_ray/ray_doc_vet.py`, `do_ray_nhap.py` (hàm `doc`), `hoi_sat_vat.py`. Có dữ liệu BLUEE (70 trận, `mon/do_truot.py`) thì dùng thêm nếu tìm thấy; không thấy thì ghi rõ.
- Phải biết PHÍM đang giữ để tách "game kéo" khỏi "bot tự bấm": chỉ lấy quãng giữ đúng một phím hướng không đổi ≥ 60 ms; dịch chuyển vuông góc với phím = game kéo. Ghi rõ cách lọc và số mẫu bị loại.
- Tốc 333 px/s, mẫu cách nhau ~8–17 ms: bước 3–6 px. "Bình thường" = bước theo trục phím trong 80–120 % bước mức giữa của quãng đó.
- Ô của mẫu: theo `o_cua(x, y)` của `nao/duong.py` (theo y) VÀ theo điểm P = (x, y + 4); hai cách lệch nhau ở 4 px cuối ô: ghi kết quả theo cả hai nếu khác.
- Cẩn thận bom: ô có bom mình vừa đặt mà thân còn đè thì đi ra được; bom hiện ra giữa quãng thì tách trước / sau; bom đang lăn / bay bỏ qua.
- Script đặt ở `do_dac/thu_nua_o/di_ray/`, tên `va_*.py`, không dấu, có `if __name__ == "__main__":`. Lệnh nặng (đọc nhiều trận) qua `do_dac/nang.sh`; máy phải giữ CPU ≤ 50 %. Python `~/SacNuocAutoClick/.venv/bin/python` (không Pillow; numpy, cv2). zsh: dùng `bash -c` khi có ký tự đại diện.

## Ràng buộc
Không mở / đụng game, không gửi phím / chuột. Không sửa file có sẵn (não, thước, thiết kế, `cham/`, `nao/`, `nao_pro/`, `mon/`, cây `.claude/worktrees/`). Không commit git, không tạo `.bak`. Số nào không đủ mẫu thì ghi "CHƯA ĐỦ MẪU (n = …)", không đoán.

## Nộp
1. Báo cáo `tai_lieu/phan_tich/20261223_luat_va_vat.md`: bảng cho câu 1–4, bảng luật ở câu 5, cỡ ảnh hưởng câu 6, danh sách thử câu 7, cách lọc, điều chưa chắc. Tối đa ~120 dòng.
2. Một hoặc hai hình PNG cho NGƯỜI DÙNG (người chơi pro, không phải lập trình viên) ở `tai_lieu/di_ray/luat_va_vat_N.png`: sân thật, vệt thật, thân nhân vật, phần đè lên ô chặn tô đỏ, chữ ít: "chạy kiểu này game cho qua / bị kéo". Vẽ theo quy ước ở `do_dac/SO_DO.md` mục L đoạn "QUY ƯỚC VẼ ĐƯỜNG NÂNG CAO" (mỗi ô 3 vạch: trái, phải, dưới; mép trên không có), dùng lại `do_dac/thu_nua_o/di_ray/hoi_slide.py` / `ve_slide.py`. Tự mở PNG kiểm.
3. Tin báo lại: kết luận từng câu trong 1–2 dòng, số mẫu, chỗ chưa đủ mẫu, script đã viết.
