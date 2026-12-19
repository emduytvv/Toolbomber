# Bàn giao não boss · lượt tối 19/12/2026 (agent Opus, từ 22:02)

**Bản mới nhất là `nao_boss_moi/`** (nháp cũ ở `dang_do_1556/boss2/` không dùng nữa). Kiểm 09019810 lúc 23:30: `--ban-tay` ĐẠT HẾT 2 bộ ô, `--giong` khác 0, ca dính cũ 20/80. DỪNG đợi Codex review rồi main cho lượt sau. Sửa tối nay:
- **Nối cực sát:** hai nguyên nhân đều do não: (1) cửa an toàn đòi dư `du_dat` 0,15 + `du_tha` 0,05 s → quả nối dùng `du_noi` 0,04 + `du_tha` 0,035 (biên ~0,2 s của lịch nguy giữ nguyên); (2) `vong.tim` thôi trả vòng khi gốc còn < 0,45 s nên bot bỏ đi ngay trước lúc thả → `chot_v` giữ vòng đã chọn.
  Bài kiểm: quả nối hiện lúc gốc còn 0,40 s (tốc 6) / 0,29 s (tốc 10), trước 0,52 / 0,43. Đang đợi mà boss bịt được lối thì bỏ (`boss_bit_loi`).
- **"Huỷ đòn" sai là do BÀI KIỂM:** não đi theo boss rồi đánh TRÚNG. Bài mới: 4 tốc boss, chỉ sai khi Đinh nổ mà không nhốt.
- **Sâm ở bảng V:** bot chạy áp sát / thả Bóng điều khiển trước nên có ván 2,7 s mới uống được. Nay đứng giữa ô tới khi bấm xong (`_cho_sam`): bấm ngay 0,11 s.
- **Số đo TRẬN THẬT (102 trận Dark Hero 1ceffab7 từ 17:34, `boss_noi` 191 lần):** boss hở: gốc còn < 0,5 s nhốt 2 / 44 (5 %), 0,5–1,0 s nhốt 18 / 76 (24 %). Cực sát KHÔNG thấy lợi với boss; vẫn làm theo ý người dùng, cần hỏi lại khi có số của bản mới.
- Từ 17:34 bom của MxD là `Bomb648` (đổi nhân vật): `san_boss/bang_ab.py`, `bang_lo.py`, `--ca-dinh` chỉ biết `Bomb271` nên cột phủ / hở sai.
- **ĐÃ chép vào `nao_boss_moi/`, đóng băng `san_boss/ban_ghi/dong_bang_48d21383/moi_48d21383`** (kèm `nao/`, `mon/` = git HEAD; `mon/don_no.py`, `vong.py` trên đĩa đang được agent HLM36 sửa nên không lấy).
  Kiểm trên bản đóng băng: `--ban-tay` ĐẠT HẾT cả 2 bộ ô (58 bài), `--giong` 38.087 nhịp khác 0, `--ca-dinh` 15 trận (131718 tránh 5/5): dính lại 20/80, não cũ 22/80. Bàn thử 12 ván x 45 s: nối 21 (cũ 4), gốc còn < 0,5 s 13 (cũ 3), nhốt 183 (cũ 170), mình dính 0.
- **10 trận thật của 48d21383 (22:42–22:54, mạng hay khựng): hạ 10/10.** Dark Hero 6/6, gục lúc 27 · 33 · 36 · 53 · 61 · 72 s (tính hoà = 120: trung bình 47 so với 73 s của 1ceffab7, 115 trận, hạ 93; hoán vị p ~0,03). Super Fighter 4/4: 12 · 15 · 24 · 65 s (cũ 106/107, trung vị 16,8).
  Dính 2, đều ở 225304 (Super Fighter). Đinh 22 đặt, 1 xịt (gói server trễ 0,15 s đúng lúc Đinh vừa lên). Nối 12 quả, nhốt 2; Phi tiêu 14 lần, 6 nhốt trong 1,2 s sau.
- 22:54 cày vàng đã bật lại bằng não mặc định.
- **Sửa sau 10 trận, CHƯA đánh thật (`nao_boss_moi/` hiện tại = đóng băng `dong_bang_09019810/moi_09019810`):** (1) 225304 giây 5,87: `_khong_truot` ép phím ngược lúc đang né nửa ô làm chạy về giữa làn sắp cháy, và việc nối / rình vẫn tính giờ nổ cũ khi Phi tiêu đang bay → thả lại 11 mốc: dính 5 → 0; (2) mạng khựng mà Đinh đã đặt, khiên còn phủ thì vẫn thả bom.
- Đã đoán sai rồi bỏ: "game kéo về giữa làn khi quay mặt ném" (đo 14 lần ném: không kéo); chặn mọi lần ném lúc đứng lệch thì hầu như không ném được nữa.
- Kiểm: `scratchpad/b3/kiem.sh THU_MUC NHAN` (mọi bài, 2 bộ ô), ca dính mới: `b3/dinh_ds.txt`.

---

# Bàn giao não boss (`nao_boss_moi/`), 19/12/2026, agent cũ bị ngắt 15:14–15:16

**QUAN TRỌNG NHẤT: mốc 4b895f3 KHÔNG có phần lớn code của tôi.** So với 0ee0404 (bản 1ceffab7) nó chỉ có 1 sửa: `_tt_mon` gọi `TinhThe` bằng tên tham số.
Toàn bộ bản nháp (gọi là KE) nằm ở thư mục tạm, máy khởi động lại là có thể mất, **chép ra chỗ bền trước khi làm gì khác**:
- KE: `/private/tmp/claude-501/s/756992140192/scratchpad/nao_choi/ke/nao_boss_moi/` (sửa cuối 15:11). Gốc để so: `/private/tmp/claude-501/s/756992140192/scratchpad/nao_choi/ke/nao_goc/`
  (não 1ceffab7 + sửa 1 dòng; riêng `kiem_boss.py` trong đó đã bị tôi thay bằng bản mới). Xem hết thay đổi của não: `diff -r nao_goc nao_boss_moi`; của bộ kiểm: so với git.
- KE chạy với `mon/` CHỤP LẠI lúc 13:11 (`/private/tmp/claude-501/s/756992140192/scratchpad/nao_choi/ke/mon/`). `mon/` thật đã đổi (bang_v, don_no, nen_mon, vong, tinh_the, thong_so_mon, thêm loi_thoat): ghép phải xem lại.
- Dưới đây `S` = `/private/tmp/claude-501/s/756992140192/scratchpad/nao_choi`.

## 1. Lúc bị ngắt
Đang chạy 2 việc trên KE: `--ban-tay` và so A/B 12 phút. Cả hai bị giết giữa chừng, **không có kết quả**. KE bản cuối chưa qua bài nào trong: `--ban-tay`, `--giong`, `--ca-dinh`, `--tran-that`, bộ ô mới, đường phím thật.
Đã viết trong KE:
- `_chon`: `noi_day` luôn gọi `kq.lay_dich` (mục 2a). `_quet_noi` dùng `mon/vong.py` (`_tim_vong`, `_cham_vong`, `_goc_noi_duoc`), công tắc `vong.bat`; lý do giữ lại ghi ở sự kiện `boss_vong_tk`.
- Phi tiêu: `cua.duyet_no(x, y, h, som, du)`, `dang_tieu`, giữ mặt 0,05 s.
- Keo: `_cut_vi_keo` phạt điểm hốc < 6 ô mà Keo chặn lối ra.
- Thú: boss cưỡi quá `pha_thu_sau` 2,5 s thì cho dùng Đinh / ĐK / Keo; Phi tiêu dùng ngay.
- Đinh: `chac_trong` (boss đi thẳng tiếp thì lúc tia TỚI ô nó vẫn trong tia), chặn lúc Sâm sắp hết, chặn ô vừa Space chưa hiện bom, `bat_tu_boss` 1,0, bỏ `_min` (Đinh làm mìn), sửa bộ đếm xịt.
- `_len_bom`: gặp dịp thì bấm Đinh lên bom dưới chân (`Dinh.xet_len_bom` của `mon/`).
- `mon/di_dung.py`: `giu_tam`, `ChongKet`, `diem_truot` trong cửa an toàn.
- Bảng V: không mở khi có Space < 0,2 s / món < 0,35 s đang chờ; Kính bấm qua V có nhớ giờ soi; boss gục thì thôi nối Radar. `_duoc_goc`: không vòng nào với tới thì thôi giữ suất.
- `don.xoa()` xoá `o_hut`, trước đây là dict chung của lớp nên rò từ trận này sang trận sau.

## 2. Kết quả đã ĐO
**a) Vì sao nháp thả 0 quả nối.** Ô thả thường đã có trong `kq.sach` với nghĩa "nổ xong mới tới", nên bot đứng ngay cạnh ô thả tới hết giờ. Bản 1ceffab7 cũng bị. Sửa 1 dòng: 2 → 12 quả nối (bàn thử 2 map x 4 ván x 45 s, chưa dùng vòng).
Phần còn lại là vật lý: đứng đúng ô thì chủ yếu `diem_thap` (boss đổi chỗ) và `chua_toi_gio`; cửa an toàn từ chối rất ít (vài tới ~25 nhịp so với 400–800).
- Có vòng / không vòng (16 ván, bản ~14:50): nối 23 / 18, boss nhốt 240 / 219, mình dính 1 / 2. Một cặp chạy, chênh nhỏ.
- **Bản KE ~15:02 so với 1ceffab7 cùng bộ thử: nhốt 225 / 227, KHÔNG hơn**; nối 16 / 8, dính 0 / 1. Sau đó mới sửa Đinh (mục c), chưa so lại.
- Lô 7, 266 gốc Dark Hero: vòng phủ ô boss đứng lúc nổ với 3 / 4 / 5 bóng = 56 / 96 / 113. Đây là trần trên, biết trước boss ở đâu.

**b) Phi tiêu.** Bản cũ bị `duyet_no` bác hết (agent săn boss đếm 234/234, Codex 160/160) vì coi bom nổ ngay. KE phát lại 130544 / 131433 / 131718: muốn ném 2 / 6 / 8 lần (phát lại hở, không phải số ném thật). Bài kiểm ném từ trong tia rồi bước ngang: đạt.

**c) Đinh.** 1ceffab7 trận thật: 21/28 nhốt theo cách đếm của tôi (Codex 17/25, lọc chặt hơn). 5/7 lần hụt là boss vừa rẽ khỏi tia. Bàn thử 8 ván: bản cũ đặt 24 nhốt 11; KE bản cuối đặt 23 nhốt 18, 0 xịt.

**d) Sáu lỗi lô 9**
1. Gốc kèm vòng / `chua_suat_noi`: đã viết, chưa thấy lợi rõ.
2. Thú: 131718 cưỡi 68,7 s, 131433 43,5 s, 124235 108 s tới hết trận. Bài kiểm KE phá được trong ≤ 3 s. Trận thật chưa biết.
3. Trượt tường: đã nối `di_dung`, CHƯA phát lại 131718 giây 43,9. Keo: 130544 giây 52,3 là vào góc mà lối ra duy nhất có Keo của mình, nên mức gấp phải giẫm; đã phạt hốc, bài kiểm sửa lại sau lần sai cuối mà chưa chạy lại.
4. Đinh: xem c. Chưa có luật "hụt 1 cái thì giảm điểm cùng cột".
5. Phi tiêu: xem b.
6. ĐK: đã cấm mở V khi đang chờ. **ĐK CÓ bị lây nổ: 3/3 lần nằm trong tia bom khác, không Space, mất theo** (121026 giây 7,29; 130544 giây 17,39; 133011 giây 14,68). `nen_mon.vung` ghi "không bị lây" là sai (xem lại bản mới). Lệnh kích điểm thấp chưa sửa.

## 3. Đã thử, hỏng
- `chac_trong` chặt ở mọi lúc canh: đặt 12 nhốt 11 nhưng thừa 12/24 Đinh vì khiên cạn. Phải kiểm cả lúc MỞ đòn và nới khi khiên còn < `khien_can` + `het_kho` 0,9.
- Chọn ô nối sớm > 0,55 s theo chỗ boss: kế hoạch đổi liên tục, không tới nơi. Nay sớm thì chỉ chọn chỗ chờ.
- CHỈ dùng ô của `vong.tim`, bỏ cách quét cũ: 1 quả nối so với 12. Phải gộp cả hai.
- Bịt lối: 28 lượt tưởng boss hết lối, dính 1. Đinh bấm liền sau khi thả bom (≤ 0,04 s): 3/3 mất Đinh; bom đã hiện: nổ 6/6.

## 4. Bẫy, thông số, lệnh
- Bàn thử boss né (`BossNe`) là mô hình thô: dùng để tìm lỗi, không chứng minh mạnh hơn. Ca dính còn lại trên đó chủ yếu do boss thả bom 0,05–0,09 s trước lúc nổ.
- Đặt `PYTHONHASHSEED=0` khi so. Mọi việc nặng qua `do_dac/nang.sh`, chạy lần lượt. Độ dài mở bảng V đo trong nang.sh bị dài gấp 2–3 lần.
- Nhạy: `vong` {chot 0,55, som 0,06, p_min 0,1}, `tieu` {p 0,42, p_lau 0,27, du 0,06}, `het_kho`, `pha_thu_sau`, `khien_can`. Hai số 2,5 và 0,9 là tôi chọn tay.
- 4 ca dính cũ vẫn dính 16/95 lượt ở cả 5ba59ccd lẫn bản 1ceffab7: 103344, 103129, 095854 xyztt, 071556 xyztt.
- `python nao_boss_moi/kiem_boss.py --ban-tay | --giong FILE | --ca-dinh FILES | --tran-that N --tep FILES`; thêm `O_DO=moi` để thử bộ ô mới. `--giong` phải khác 0 nhịp.
- Trong `S`: `dem2.py` (A/B, env VONG, SO), `pin4.py` (Đinh), `tay1.py` (bài mới), `minhdinh.py` (in ca dính), `phat.py` (phát lại), `gia_v.py` (phím thật + game giả, đang trỏ vào repo), `mo.py` (mổ 1 trận).

## 5. Nên làm tiếp
1. Chép KE ra chỗ bền, ghép từng nhóm vào bản hiện tại: `lay_dich` (1 dòng), Phi tiêu, Đinh, thú, `o_hut` trước; vòng sau.
2. Chạy đủ bộ kiểm cho cả 2 bộ ô, gồm `--ca-dinh` có 131718, rồi A/B lại với 1ceffab7.
3. Đánh thử ≤ 10 trận khi main cho. Chỉ trận thật mới trả lời: Phi tiêu trúng không, phá thú nhanh không, nối có nhốt được không.
4. Đinh: giảm điểm khi vừa hụt cùng cột. ĐK: chọn lúc thả tốt hơn (lô 9 chỉ 4/26 nhốt).
5. Đổi sang `TinhDon` chung của `mon/noi_bom.py`: điểm thấp hơn, phải chỉnh lại p_min / p_tha / p_kich.
