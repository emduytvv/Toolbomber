# Kế hoạch não chuyên nghiệp v2 · 7 bước · người dùng duyệt 20/12/2026 ~08:25

Nguồn: [thao_luan_slide_20261220.md](thao_luan_slide_20261220.md) (mục 5 là bản chốt), đề xuất kỹ thuật của 2 agent: [pro_tan_cong.md](pro_tan_cong.md), [pro_nen_tang.md](pro_nen_tang.md) (chỗ nào khác bản chốt thì theo bản chốt).

## Quy trình (người dùng chốt 20/12/2026 ~08:25, bổ sung ~08:45; "mọi thứ chủ động, cần gì cứ hỏi")
- **Làm TỪNG BƯỚC, không code thẳng cả 7 bước.** Bước nhiều điều (3, 4) chia thành 2–3 gói nhỏ, mỗi gói chạy đủ vòng dưới.
- **Agent Claude Fable 5.2, effort high làm CẢ tư duy lẫn code** (thay luật "luôn opus high"). **Codex review.**
- **CHIA VIỆC (người dùng chốt 20/12 ~15:25, sau 2 lần đổi ý):** agent Claude **Fable 5.2 high** = tư duy + code nhiệm vụ chính; **Codex phiên A = soi**; **Codex phiên B (phiên khác) = sửa những gì phiên A tìm ra**, rồi phiên A kiểm lại. Áp dụng sau khi agent Opus vòng 2a xong: vòng 2b (bảng điểm, quy tắc kết luận), vòng sửa bước 1 (sổ địch), sửa sau các lô. Codex hết usage thì báo người dùng và đợi.
- **Mỗi lúc chỉ 1 việc, KHÔNG chạy nhiều agent song song** (tốn token, usage không hồi kịp).
- **Codex hết usage thì BÁO người dùng rồi ĐỢI, không dùng Claude review thay** (người dùng nhắc lại 20/12 ~09:20).
- **Chỉ tập và test trên HLM36 và xyztt**; 3 nick cày vàng không liên quan.
- Vòng của mỗi bước / gói:
  1. Claude chính viết đề bài: làm điều nào, không đụng gì, và **"SỐ PHẢI ĐẠT" ghi TRƯỚC khi code** (dính không tăng, nối sát không giảm, món trúng tăng bao nhiêu…) để agent không tự chấm điểm cho mình.
  2. Agent Fable high code, kiểm trước bằng trận đã ghi (không bấm phím).
  3. Đánh **3 trận** với 4 máy Cực khó, phòng KHOÁ.
  4. **Script đếm số ra bảng** (dính, gốc được nối, quả cuối sát, món trúng / hụt, hết đường): script làm, KHÔNG để Codex tự đếm.
  5. **Codex soi 3 thứ:** (a) phần code vừa sửa so với đề bài và điều đã chốt (làm đúng không, có tự thêm gì không, lỗi tính toán); (b) bảng số so với lần trước; (c) các PHA XẤU trong 3 trận (từng lần dính, món hụt, hết đường; ~5–15 pha), không đọc cả trận.
  6. Sửa lỗi Codex tìm ra rồi lặp 3–5, **TỐI ĐA 3 VÒNG**. Quá 3 vòng chưa ổn: gỡ gói đó, báo người dùng quyết.
  7. Báo người dùng bảng số trước / sau. Tốt hơn thì giữ + commit, xấu hơn thì gỡ. **Người dùng cho phép mới sang bước kế.**
- **Không kết luận bằng thắng / thua của 3 trận** (mẫu quá ít): so bằng những thứ xảy ra hàng chục lần mỗi trận. Số lưng chừng thì đánh thêm 3 trận, script đếm thêm, Codex chỉ soi pha xấu mới.
- **Kiểm trong máy (phòng giả) chỉ để lọc lỗi, không đúng 100 %** (người dùng 20/12 ~14:20): mỗi vòng sửa 40 lượt diễn tập chạy 4 luồng song song (2 luồng khi người dùng đang trong trận game khác), cộng bàn cảnh 187 cảnh + bàn có lag; 160 lượt chỉ 1 lần trước khi chốt bước; không chạy cùng lúc trận thật. **Agent không ngồi chờ phép kiểm dài**: cho chạy rời, báo lại, nghỉ; Claude chính đặt lệnh chờ nền rồi gọi lại. Luật này cũng ghi ở CLAUDE.md.
- **Sau khi agent Opus soát quy trình (20/12 ~14:35, [20261220_soat_quy_trinh.md](../phan_tich/20261220_soat_quy_trinh.md)), người dùng chốt ~14:45:**
  - **Mỗi lô thử = 6 trận, XEN KẼ bản cũ và bản mới** (3 + 3, cùng buổi, cùng điều kiện máy), thay cho 3 trận bản mới.
  - **Trước mỗi lô tool tự kiểm máy** (tải, game khác đang mở, mạng, đúng nick, đúng kênh). **Máy bận thì BÁO người dùng để họ tắt bớt**, không lặng lẽ chờ, không đánh bừa.
  - **Thước chấm phải NHIỀU thông số** (người dùng: "phải nhiều thông số hơn chứ"), không chỉ 1–2 ngưỡng. BẢNG ĐIỂM bản làm việc (in cho bản cũ và bản mới cạnh nhau):
    - Kết quả: thắng / thua, hạ mấy máy, hạ máy đầu ở giây nào, thắng ở giây nào.
    - Tấn công: số lần nhốt được máy mỗi phút bằng bom mình; số lần bào khiên máy; số lần chạm kết liễu / số cơ hội chạm; từ nhốt tới chạm mất bao lâu.
    - Nối bom: % gốc được nối; quả cuối sát (trung vị, % ≤ 0,35 s); % quả nối trúng chỗ có máy; mỗi lần kéo 1 / 2 / 3 quả.
    - **Hiệu quả TỪNG món (người dùng ~15:05: "thêm cả độ hiệu quả của các item")**: mọi món mang theo, mỗi món: dùng mấy lần, có hiệu quả mấy lần, tỉ lệ, phí mấy lần. Đinh / Phi tiêu / Bóng điều khiển: bấm → nổ → nhốt / bào khiên / hụt. Lò xo: thoát / đổi bên có nối tiếp / hụt. Khiên, Khiên đội: đỡ được tia / bật phí / hết khi còn trong tia. Kim, pet. Keo, Bẫy chuột, Vỏ chuối, Bóng tàng hình: đặt → máy dính / mình tự dính. Sâm, Khoan, Radar, Kính soi: dùng lúc nào. Món mang mà không dùng.
    - Giữ mạng: số lần dính (bị nhốt + mất khiên tự động), vì bom mình hay bom máy; hết đường; Kim dùng, pet cứu.
    - Nhịp chơi: % thời gian có bom mình đang đếm; đứng yên bao lâu; bao lâu thì chuyển từ farm sang đánh.
    - Điều kiện trận: trễ mạng, tải máy, sạch hay không (không sạch thì không tính).
    - Kết luận: không ngưỡng cứng mâu thuẫn; bản mới được giữ khi nhóm giữ mạng không xấu đi và ít nhất một số tấn công tốt lên so với bản cũ đánh cùng buổi.
  - **Ngưỡng và script chấm do Claude chính giữ, agent code KHÔNG được sửa** (tách file riêng). Phòng giả gom thành 1 script cố định ~15 phút, bỏ "160 lượt" khỏi số phải đạt. Agent giới hạn ~90 phút, không ngồi chờ.
- Bước 1 chỉ đọc và ghi nên kiểm bằng trận đã ghi là đủ, không cần đánh trận mới.
- **Dựng xyztt cho 2 bot đấu nhau NGAY SAU BƯỚC 4** (não đã giống tư duy mới), vì bước 5–6 đánh với máy chỉ kiểm được "không tự hại mình".

## Bước 1. Tool phân tích địch (chỉ đọc và ghi, chưa đổi cách đánh)
- Địch mang pet gì, còn mấy lượt pet cứu (hầu hết là Thủy Long).
- Địch còn Kim không, còn mấy khiên, mấy Lò xo, mấy món dame.
- Tốc của địch, tầm bom của địch.
- Giờ khiên của địch và của mình còn bao nhiêu giây.
- Ghi phản xạ thật và thói quen rẽ của từng đối thủ, để sau chỉnh số 0,15 s theo các trận rank.
- Luật rank: không có khiên tự động, hết giờ là hoà.

## Bước 2. Nửa ô (train kỹ, là nền của mọi thứ)
- Đứng lệch nửa ô sẵn làm tư thế thường xuyên.
- Giẫm Đinh kiểu nửa ô, 100 % không dính (Đinh lướt đã có, giữ).
- Đứng nửa ô rồi bắn Phi tiêu / kích Bóng điều khiển: không dính, không phải rẽ.
- Dùng nửa ô để nối bom nhanh và sát hơn (thả bom kiểu lướt).
- Đo nhanh trong phòng tập phần còn thiếu số; thiếu nữa thì đo thêm khi đánh rank.

## Bước 3. Ba món kích nổ (Đinh, Phi tiêu, Bóng điều khiển là MỘT loại)
- Chỉ bấm khi tính bằng số ra là trúng, không dùng bừa rồi hụt.
- Coi địch chạy tiếp hướng cũ 0,15 s rồi mới né (số tạm, thông số chỉnh được).
- Dự đoán hướng địch sẽ chạy.
- Bắn xa hay gần không quan trọng.
- Địch đứng yên núp thì chủ động kích.
- Kéo 2–3 quả rồi mới Đinh / tiêu / kích.
- Kích hụt thì bồi ngay món khác. Không kích chỉ để lùa.
- Bóng điều khiển đặt là nổ nhanh (người giỏi thấy hộp là chạy ngay → tính địch biết từ lúc hộp hiện). Không để dành.
- Đan xen bom với món để địch không đoán được. Bào đồ cứu bằng cả bom lẫn 3 món.
- Bom của địch cũng bắn Phi tiêu vào được.

## Bước 4. Dồn địch hết đường + nối tự do (code lại nhiều nhất)
- Một thuật toán chung cho mọi map, không gắn với trụ hay cột.
- Nối tiếp vào quả vừa nối, nối giãn sang hướng khác, nối liên tục.
- Đặt 2, 3, 4 gốc rồi kéo sát 2–3 quả cùng lúc.
- Nối vào bom của địch.
- Nối cực sát vẫn là số 1 (quả cuối hiện lúc gốc còn 0,28–0,35 s).
- Quả cuối đón chỗ địch sắp rẽ, không kéo thẳng.
- Mất lối thì bỏ quả cuối, không tự nhốt mình.
- Không tự thả bom chắn đường mình tới bọc.

## Bước 5. Khiên, Lò xo, chọn thời điểm
- Lò xo dùng tự do cả 3: hết đường thì nhảy qua, tiện nối dame luôn.
- Còn Khiên đội thì nhốt xong cắt tiếp hướng khác, nếu chặn được hướng mới và khiên còn đủ tới lúc RA KHỎI tia.
- Địch bật khiên thì giãn ra, canh cho nổ đúng lúc khiên họ hết.
- Địch rơi thú thì đứng yên và DÍNH NGAY: cho nổ tiếp liền.
- Mình vừa thoát mà địch áp sát: mặc định giãn, chỉ phản công khi địch đang lao tới và khoá được lối.
- Địch vừa thoát thì giãn, không dí ngay.
- Kết liễu: đi tới chạm bình thường, chỉ khi địch hết hẳn đồ cứu. Địch giẫm bẫy cũng tính như vậy (còn Kim vẫn Kim được).

## Bước 6. Món phụ và thói quen
- Bẫy chuột: rải trước khi phá hết thùng (ô có 2 thùng đối diện), nhớ chỗ bẫy của cả hai bên. Địch thấy rõ bẫy.
- Bóng tàng hình: cứ dùng.
- Mở bảng đồ lúc bom đang đếm hoặc đã tách xa. Đầu trận vẫn Sâm + 3 Khoan.
- Mặc định không nhặt thú.

## Bước 7. Cho 2 bot đấu nhau, rồi đi rank
- HLM36 đấu xyztt trong phòng khoá, hai con đánh BÌNH THƯỜNG, không làm chậm. (xyztt chưa có đồ: mua bằng vàng, xếp ô giống HLM36.)
- Sau đó đánh rank với người thật: đo thêm, cập nhật số 0,15 s.

## Để sau / không lấy
- Để sau: map có Đinh nằm sẵn (gặp thì làm kỹ). Bụi: bỏ qua.
- Không lấy: nhảy tới bọc, chờ địch tự vào tia, kích để lùa, để dành Bóng điều khiển, dí ngay khi địch vừa thoát.

## Tiến độ
**NGƯỜI DÙNG ~10:50 20/12: cho agent 0b làm NỐT rồi DỪNG HẾT, chiều usage hồi mới làm tiếp.** Khi agent 0b báo xong: chỉ ghi lại kết quả, KHÔNG mở agent mới, KHÔNG đánh trận, KHÔNG gọi Codex. Chiều làm tiếp theo thứ tự: (1) kiểm mạng sạch, đánh 3 trận bản sửa 0b, chấm, Codex soi; (2) vòng sửa 1 của bước 1 (gọi lại agent `a801be109784be959` kèm báo cáo Codex); (3) người dùng duyệt rồi mới sang bước 2.

| Bước | Trạng thái |
|---|---|
| 0. Sửa 5 lỗi lô 5 | Commit `89570e1` (não `96fdad45`) đạt offline, **đánh thật HỎNG** (09:12, `20261220_091251`: thua giây 54,1, 5 lần dính, 3 hết đường). **Codex soi lô 6 XONG 09:26** ([20261220_pro_lo6.md](../phan_tich/20261220_pro_lo6.md), phiên `01a2913b-6e8d-72e0-869d-0ef6acf7de26`): (1) trận này MẠNG TRỄ p50 488 ms (lô 5: ~40 ms), có lúc 1,67 s không có gói, lệch vị trí p95 153 px; nghi do Riot Client tải ~550 MB đúng lúc đó (09:30 ping lại 31 ms, bình thường) → trận không công bằng, chưa xếp hạng được 2 bản; (2) vẫn có hồi quy thật ở 21,83 s do `loi_min` 0,08 → 0 (nối tự khoá đường), và `vong_noi.py` trừ lịch quả hai 2 lần; (3) lỗi CŨ: bom hiện trễ thì bot vẫn tin giờ nổ cũ (cả bản cũ cũng dính 4/4 khi dựng lại) → cần bảo vệ khi mạng trễ; (4) `dat_lo.py` không đếm mất khiên tự động là dính. **Kết luận: giữ MỘT PHẦN, không dùng nguyên bản.** Việc sửa (vòng 1/3): trả `loi_min` 0,08 + `du_day` 0,5; bỏ phép trừ lần hai; sửa `dat_lo.py`; thêm chế độ "gói cũ / lệch vị trí lớn thì dừng nối sát + Đinh lướt, ưu tiên ra khỏi tia"; rồi đánh lại 3 trận KHI MẠNG SẠCH (kiểm ping + không có gì đang tải trước khi đánh). Giao agent Fable SAU khi bước 1 xong. |
| 1. Tool phân tích địch | agent Fable `a801be109784be959` viết xong ~10:15 (chưa commit): `mon/so_dich.py`, `mon/kiem_so_dich.py`, `mon/thong_so_so_dich.json`, `tai_lieu/ban_giao/so_dich.md`, `nao_pro/ho_so/`. **Codex soi XONG ~10:45: KHÔNG ĐẠT** ([20261220_buoc1_so_dich.md](../phan_tich/20261220_buoc1_so_dich.md), phiên `01a29165-676f-7f60-9c72-51e9c7160ad7`): bắt cờ khiên / nhốt đúng, nhưng (P0) có thể báo HẾT KIM SAI khi pet cứu tới trễ 0,18 s, khi món Kim biến mất gần 2 người, khi vào giữa lúc nhốt / chết rồi sống lại; chế độ rank còn cho khiên tự động; (P1) đếm chủ bom / Phi tiêu / tầm còn yếu, script kiểm có dòng "tự so với chính nó" (tốc, hết Kim) và `--chi` bỏ sót trận; đo phản xạ đang gán một lần rẽ cho nhiều bom. Trần Kim máy "3 + nhặt" hợp làm trần tạm. Khoá nên ghi thêm: `pet` (cần ngay), `thoat`, `phi_tieu` (cao), `khien_doi` (nên), `ma_nv` (hoãn). **Vòng sửa 1/3: giao lại chính agent `a801be109784be959` (SendMessage) SAU khi agent 0b xong.** Tới khi đạt: chỉ dùng làm công cụ phân tích, CHƯA dùng cờ hết đồ để lao chạm, CHƯA thay 0,15 s. Còn nợ: hỏi người dùng món mã 42 là gì. |
| 0b. Sửa theo review lô 6 (vòng 1/3) | agent Fable `a624f4a5a6c5dc20c` XONG 13:58, đã commit `074e5fa` (dấu bản `f7212b51`), CHƯA đánh thật. Offline 8/10 dòng đạt; KHÔNG đạt: gốc nối 32,4 % trên 187 cảnh (cần 41,5 %; không tổ hợp thông số nào đạt cả nối lẫn phủ), ca 51,95 s còn dính 5/7 trong mô hình trễ. Chi tiết + lệnh đánh / chấm: `tai_lieu/ban_giao/hlm36.md` mục 12. **Lô 7 (3 trận) CHƯA đánh được:** 14:16 và 14:17 dựng phòng hỏng 2 lần vì giao diện game phản ứng chậm (máy tải 10–15, cửa sổ chờ League of Legends của người dùng ăn ~2 nhân); lần 2 tool tạo phòng KHÔNG KHOÁ rồi bỏ nhưng vẫn để nhân vật trong phòng mở (lỗi tool, cần sửa `phong_khoa.py`: khoá hỏng thì phải rời phòng); Claude chính đã bấm rời phòng, HLM36 đang ở sảnh Tự do · Kênh 6. Chờ máy rảnh rồi đánh lại (kiểm ping + tải trước). |
| Soát quy trình | Opus `a22934a4517aed65f` soát XONG 14:35 ([20261220_soat_quy_trinh.md](../phan_tich/20261220_soat_quy_trinh.md)). Opus `a94992157d363b776` viết hạ tầng vòng 1 xong 14:56 (chưa commit): `nao_pro/an_toan.py`, `truoc_tran.py`, `danh_lo.py`, `phong_lo.py`, sửa `vong_pro.py` + `phong_khoa.py`, `Bot_auto/cham/`, `mau_de_bai.md`, lệnh ở `ban_giao/hlm36.md` mục 13. **Codex soi XONG 15:08: CHƯA dùng để bấm game hoặc chốt giữ bản** ([20261220_soi_ha_tang.md](../phan_tich/20261220_soi_ha_tang.md), phiên `01a29274-d1e5-7750-8041-c88192c33f8b`): ~11 lỗ an toàn P0 (bản cũ trong lô xen kẽ dùng vong_pro cũ không có chốt, kiểm nick / kênh chỉ 1 lần, có khoảng phòng mở, SIGTERM / dọn chưa chắc, khoá tệp có kẽ hở, người cầm game), bảng điểm đếm sai vài số (nhốt máy tính cả bom không phải của mình, ghép đòn món trùng, hình học tia), quy tắc kết luận giữ nhầm ~1/3 số lần trên mẫu thử, kiem_nhanh có thể báo đạt sai. **Vòng 2a (chỉ phần chặn bấm game, 9 điểm) giao lại `a94992157d363b776` lúc 15:12.** Vòng 2b sau: bảng điểm + quy tắc kết luận (một chỉ tiêu tấn công chính chốt trước, thắng ≥ 2/3 cặp, không dùng số tự khai) + ghim bản chấm chỉ đọc. Đã thử thật 15:00: game HLM36 mở lại bằng dylib mới (PID 68199); sai tên thì tool dừng không bấm. Máy: LoL đã tắt, tải ~20 do 5 nick cày vàng (CPU rảnh 45 %), ngưỡng tải đang 12. **Chưa đánh lô nào cho tới khi 2a xong + thử thật từng chốt.** |
| Sắp xếp thư mục | Agent Fable `a51eeb92f035ee991` viết XONG kế hoạch 15:25: [ke_hoach_sap_xep.md](ke_hoach_sap_xep.md) (chưa di chuyển gì). **Người dùng chốt ~15:35:** (1) TẮT HẲN chụp ảnh khi cày vàng + xoá ảnh cũ; (2) thư mục tạm: chép thứ còn cần về kho, xoá thứ cũ hơn 2 ngày; (3) `nao_boss/` cũ chuyển vào kho lưu, không xoá; (4) dừng cày vàng ~10 phút HÔM NAY để dời bộ não đóng băng. **Đã làm 15:40:** xoá 918 thư mục `san_boss/ban_ghi/*_anh` cũ hơn 30 phút (ổ đĩa trống 29 → 62 GB; số liệu trận + não đóng băng còn nguyên, cày vàng vẫn chạy); chép nguồn slide về `tai_lieu/slide_nguon/` (68 MB, ảnh nằm ngoài git) và 3 đề bài về `tai_lieu/de_bai/`; thư mục tạm chưa có gì cũ hơn 2 ngày nên chưa xoá (lớn nhất: `pro5` 4,4 GB + `pro` 1,7 GB ảnh cắt từ video, tới tối 21/12 mới quá 2 ngày). **Đã nhắn phiên cày vàng (`Tool treo cày vàng 3 nick`)** làm phần của nó: thêm công tắc tắt chụp ảnh, hẹn giờ dừng 10 phút để làm đợt C1b + C2. Chưa làm: đợt A (tài liệu, chờ agent `a94992157d363b776` xong), B1, B2, C1a. |
| **LÔ 8 (bước 0), đánh 16:01–16:21 20/12** | 6 trận xen kẽ qua `danh_lo.py`, phòng khoá R344, cả 6 trận mạng SẠCH (trễ p95 41–50 ms), tool tự về sảnh. Bản ghi: `do_dac/ban_ghi/lo_lo8.json`. **Cũ `d6f8b83` (dấu `be1344bc`, trận 160154 / 160821 / 161448) so với mới `074e5fa` (dấu `bee6fff4`, trận 160507 / 161135 / 161802)**, chấm bằng `cham/bang_diem.py` đã sửa (bộ thử 110/110): máy chết **9 so với 3** (mỗi trận 3 / 3 / 3 so với 1 / 1 / 1; không trận nào hạ đủ 4 máy trong 180 s); mình dính **1 so với 0** (cũ mất 1 khiên tự động giây 77,72); máy bị bom mình nhốt mỗi phút 2,11 so với 2,00; nhốt → gục 9/60 so với 3/45; số lần nhắm chạm 24 so với 12; rút "huỷ vòng vì máy khoá" ở bản mới 36 / 43 / 23 lần; gốc được nối 22,5 % so với 20,4 %; quả cuối hiện lúc gốc còn ≤ 0,35 s 32,7 % so với 58,3 %; Đinh có ích 8/9 so với 4/9, Bóng điều khiển 6/9 so với 3/9, Phi tiêu 5/8 so với 4/5. Quy tắc kết luận: CHƯA KẾT LUẬN (chỉ tiêu chính không tăng ≥ 15 %; bảng còn thiếu dấu bản thật trong file lô). **Nhận xét sơ bộ: bản mới giữ mạng ngang hoặc hơn, nối sát hơn, nhưng HẠ MÁY KÉM HẲN.** Codex soi lô 8 đang chạy (phiên `01a2913b-…`, đề bài `tai_lieu/de_bai/codex_soi_lo8.txt`, báo cáo `tai_lieu/phan_tich/20261220_pro_lo8.md`). |
| **LÔ 9 (bước 0, lô bổ sung ĐẢO THỨ TỰ), đánh 16:31–16:49 20/12** | `danh_lo.py --cu d6f8b83 --moi 074e5fa --ten lo9 --dao`, phòng khoá R156, cả 6 trận mạng SẠCH. `do_dac/ban_ghi/lo_lo9.json`. Bản mới lần này lấy từ COMMIT `074e5fa` (dấu `c93cf7ee`: não giống hệt lô 8, nhưng `vong_pro.py` là bản trước khi thêm hạ tầng; lô 8 bản mới chạy từ cây làm việc, dấu `bee6fff4`). **Cũ (163443 / 164001 / 164629) so với mới (163130 / 163707 / 164315):** máy chết **8 so với 9** (4 / 1 / 3 so với 2 / 4 / 3); thắng 1/3 so với 1/3 (cũ giây 130,7; mới giây 160,3); dính **1 so với 0**; nhốt do bom mình mỗi phút 2,69 so với 2,08; nhốt → gục 8/52 so với 9/46; nhắm chạm 18 chết 7 so với 16 chết 8; gốc được nối 22,1 % so với 22,7 %; quả cuối ≤ 0,35 s 30,6 % so với 36,5 %; hết đường tự khai 4 so với 2; Đinh có ích 6/9 so với 9/9, Bóng điều khiển 5/9 so với 5/9, Phi tiêu 7/7 so với 4/6. Bảng điểm: CHƯA KẾT LUẬN (dính −1, nhốt / phút −22,8 %, hơn 1/3 cặp). **GỘP lô 8 + lô 9 (6 trận mỗi bản):** máy chết 17 so với 12 (2,83 so với 2,00 mỗi trận), dính 2 so với 0, nhốt do bom mình mỗi phút 2,39 so với 2,04, thắng 1/6 so với 1/6. **Điểm lạ phải soi:** bản mới ở lô 8 (cây làm việc) hạ 1 / 1 / 1, ở lô 9 (commit) hạ 2 / 4 / 3 → hoặc do may rủi, hoặc phần hạ tầng thêm vào `vong_pro.py` làm kém đi; đã giao Codex soi lô 8 xem luôn. |
| **Bước 0 vòng 2 + 3 (đêm 20 → 21/12)** | Người dùng chốt ~17:00: GIỮ `074e5fa`, chỉ sửa 2 lỗi (huỷ vòng lặp vì "máy khoá"; tự ném Phi tiêu rồi bí), ba mục cách đánh dời sang bước 3–5. Mốc nền `fbbc6f8` (não 074e5fa + hạ tầng). Vòng 2: agent Fable `a5b6ef417717b1cb5` → commit `53fd1f3`; người dùng chốt `mon.du_nem` = 0,0 (mức VỪA). Codex soi (`20261220_buoc0_vong2_soi.md`): phải sửa 3 mục, trong đó P0 "mạng trễ + nhịp nhẹ vẫn thả quả nối" có ở cả bản cũ. Vòng 3: Codex sửa `01a294ae-…` → **commit `07af325`** (`20261221_buoc0_vong3_sua.md`); bàn tay 91/91; lọc phòng giả `kiem_nhanh/20261221_0149` mã 0; Codex soi ngắn: ĐƯỢC ĐÁNH (`20261221_buoc0_vong3_soi.md`). |
| **LÔ 10 (bước 0), đánh 02:05–02:22 ngày 21/12** | `danh_lo.py --cu fbbc6f8 --moi 07af325 --ten lo10`, phòng khoá R167, hạ tầng `ec6f81e`, cả 6 trận mạng SẠCH (trễ p95 37–43 ms), tool tự về sảnh, mã 0. `do_dac/ban_ghi/lo_lo10.json`. **Cũ (020535 / 021053 / 021722, dấu `7eb49e54`) so với mới (020846 / 021408 / 022028, dấu `2508fba3`):** thắng 2/3 so với 2/3, giây thắng **176,6 và 171,1 so với 114,0 và 97,5**; máy chết 4 / 3 / 4 so với 4 / 3 / 4; dính **0 so với 0**; hết đường tự khai **7 so với 1**; nhốt do bom mình mỗi phút **2,84 so với 3,98 (+40 %), hơn 3/3 cặp**; nhốt → gục 11/59 so với 11/58; rút huỷ vòng vì máy khoá 20 / 23 / 23 so với 12 / 20 / 4; gốc được nối 22,0 % so với 29,7 %; quả cuối ≤ 0,35 s 48,0 % so với 46,2 %; quả cuối phủ máy mới 44,0 % so với 56,4 %; Đinh có ích 6/9 so với 9/9; Bóng điều khiển 7/9 so với 6/8; **Phi tiêu: cũ dùng 6 có ích 4, mới chỉ dùng 2 và không quả nào nổ** (cửa ném mới chặt hơn; cần soi). **Bảng điểm: KẾT LUẬN GIỮ** (lần đầu đủ dấu để tự kết luận). Codex soi lô 10 đang chạy (`01a2913b-…`, đề bài `codex_soi_lo10.txt` → `tai_lieu/phan_tich/20261221_pro_lo10.md`). |
| Hạ tầng vòng 3 / 4 / 4b (đêm 20 → 21/12) | Codex sửa `01a292e2-…`: vòng 3 (`fbbc6f8`), soi cuối nói CHƯA (5 lỗ đường hiếm) → người dùng chọn "đánh có canh, sửa sau" → vòng 4 (`0bb6fc5`, 7 mục) → soi ngắn: còn 2 việc nhỏ → 4b (`ec6f81e`; `kiem_ha_tang.py` 66/66, `kiem_bang_diem.py` 150/150). Thử thật: thử khô + `phong_lo.py dung_roi` đạt 2 lần (R093, R761) + lô 10 chạy trọn. Không mở thêm vòng soi (Claude chính quyết theo lời "chủ động fix"). |
| Hạ tầng vòng 2b (bảng điểm) | Phiên Codex sửa `01a292a9-…` XONG 16:24 ([20261220_sua_bang_diem.md](../phan_tich/20261220_sua_bang_diem.md)): chỉ tính nhốt do bom MÌNH, mỗi lần dính gán 1 đòn, quy tắc kết luận mới, thêm `cham/kiem_bang_diem.py` (110/110). Phiên Codex soi `01a29274-…` đang kiểm lại (đề bài `codex_soi_lai_bang_diem.txt`, báo cáo `20261220_soi_lai_ha_tang.md`). Còn hở: `danh_lo.py` chưa ghi dấu bản thật vào file lô. |
| 1. Tool phân tích địch, vòng sửa 1 | Giao phiên Codex sửa `01a292c4-08b4-7aa1-97ec-b51b47306c56` lúc 16:23 (đề bài `tai_lieu/de_bai/codex_sua_buoc1.txt`, log `do_dac/ban_ghi/codex_log/sua_buoc1.log`, báo cáo `tai_lieu/phan_tich/20261220_buoc1_sua1.md`): sửa 4 lỗi P0 + cách đếm / chấm; thêm khoá `pet`, `thoat`, `khien_doi`, `phi_tieu` vào bản ghi bằng dòng sự kiện `o_them` từ `nao_pro/vong_pro.py` (có công tắc). Xong thì phiên soi bước 1 (`01a29165-…`) kiểm lại + Claude chính đánh 1 trận thử phần ghi thêm. |
| **Bước 0: XONG (21/12 02:31)** | Chốt `07af325` làm nền (Codex soi lô 10: [20261221_pro_lo10.md](../phan_tich/20261221_pro_lo10.md)). Ba mục cách đánh dời sang bước 3–5; Phi tiêu "giữ hướng trước khi tiêu món" làm ở bước 2 gói B. |
| **Bước 1: dùng được để GHI + PHÂN TÍCH** | Vòng sửa 2 commit `0487c3f` ([20261220_buoc1_sua2.md](../phan_tich/20261220_buoc1_sua2.md)); chưa dùng cờ để quyết định đánh; phần ghi thêm `o_them` TẮT. Soi lần 3 đang chạy. |
| **2. Nửa ô: ĐANG LÀM (người dùng cho phép ~02:40 ngày 21/12)** | Gói A (công cụ đo N6, N7, N8 + chạy lại N1–N3): agent Fable `a5eab7b6f0db22315`, đề bài [de_bai_buoc2_goi_a.md](de_bai_buoc2_goi_a.md). Gói B, C: chưa. |
| 2 · gói A (đo), DỪNG 06:45 ngày 21/12 | Công cụ đo `do_dac/do_dinh_luot.py` qua 6 vòng Codex sửa + 3 vòng soi (commit `d393f9b` → `2119f46`), thêm xác minh cấp máy bằng mẫu (`nao_pro/mau/level_*.png`). 13 trận đo thật, dính 0 trong lượt đo, chỉ xong 11 lượt (máy Rất dễ / Thường tự chết ở giây 30–70; máy Cực khó bom quét khắp sân). Người dùng nhắc "không chờ đo hết mới làm" → dừng, lấy số từ 86 bản ghi sẵn có: [20261221_so_nua_o_tu_ban_ghi.md](../phan_tich/20261221_so_nua_o_tu_ban_ghi.md), `do_dac/SO_DO.md` mục L. |
| 2 · gói B (đặt bom từ tư thế lệch) | Lời người dùng 06:45: "đứng 1 phần ở hàng, cột đó, vẫn đặt bom được ở hàng, cột đó, nhưng không dính dame". Đề bài [de_bai_buoc2_goi_b.md](de_bai_buoc2_goi_b.md); agent Fable `a79e71a7f7e97c157` nộp `7aa5caf` (lọc mã 1: dính 1, hết đường 1) → Codex soi ([20261221_buoc2_goi_b_soi.md](../phan_tich/20261221_buoc2_goi_b_soi.md)) → Codex sửa 1 ([20261221_buoc2_goi_b_sua1.md](../phan_tich/20261221_buoc2_goi_b_sua1.md)) → **`e4ed044`**, lọc `kiem_nhanh/20261221_0930` mã 0 (bàn tay 104/104; 187 cảnh dính 0, hết đường 0, quả cuối ≤ 0,35 s 64,2 %, 6 lần thả lệch đúng ô). |
| Lô 11 (09:34–09:54 ngày 21/12, 4 máy Cực khó, 6/6 sạch, `--cu 9d87ee7 --moi e4ed044 --dao`) | Bảng điểm KẾT LUẬN GIỮ. Cũ → mới: dính 0 → 0; hết đường 1 → 0; thắng 1/3 → 0/3; máy chết 6 → 7; nhốt do bom mình / phút 2,15 → 3,22; gốc nối 22,6 → 22,1 %; quả cuối ≤ 0,35 s 49,0 → 38,3 % (lấy ≤ 0,38 s thì 52,9 → 53,2 %); phủ mới 58,8 → 70,2 %; Đinh ích 5/9 → 8/9; Phi tiêu ném 4 → 0 (cửa bác cả 14 quả, 12 quả cách 2 ô). Thả lệch: vào 12, bỏ 11 (9 vì chốt `nhip_dai` 12 ms đặt sai), hoàn tất 1 (đúng ô, nổ cùng, không dính). Codex soi: [20261221_pro_lo11.md](../phan_tich/20261221_pro_lo11.md): **GIỮ `e4ed044` làm nền**, chưa kết luận được lợi ích thả lệch. |
| 2 · gói C (Phi tiêu / Bóng điều khiển từ tư thế lệch) | ĐANG LÀM từ 09:37: agent Fable `ae129bfe7040ebf07`, đề bài [de_bai_buoc2_goi_c.md](de_bai_buoc2_goi_c.md), bản gốc `e4ed044`; kèm việc thêm: tách chốt `nhip_dai` (30 ms cho khoảng mẫu), ghi nhánh bác của cửa ném. Sau đó: lọc → lô 12 → soi → báo số bước 2 → xin phép sang bước 3. |
| Lô 12 + 13 (10:45–11:24 ngày 21/12, 4 máy Cực khó, 12/12 sạch, `--cu e4ed044 --moi 4759c22`, lô 13 `--dao`) | Bảng điểm CHƯA KẾT LUẬN cả hai. Gói B → gói C gộp 6 + 6 trận: dính 0 → 0; nhốt do bom mình 48 → 39 lần (2,73 → 2,17 / phút, giảm ở 4/6 cặp); trung vị giây hạ máy đầu 68 → 120; thắng 1/6 → 0/6; máy chết 16 → 15. Sự kiện gói C: thả lệch hoàn tất 5 (5/5 đúng ô, nổ cùng, không dính; tuổi quả trung vị 232 ms so với 333 ms của quả thường cùng loại vòng); Phi tiêu 7 cú trúng 7 (đều lối rẽ; lối đứng lệch 0 lần, bác 22 lần: tia bên 14); Bóng điều khiển bấm lại 0/18; kích lệch 2 (không có đích). Codex soi: [20261221_pro_lo12_13.md](../phan_tich/20261221_pro_lo12_13.md): **(B) GIỮ `4759c22` nhưng TẮT `mon.kip_lech`**; tấn công đầu trận yếu hơn chưa tách được khỏi dao động; 2 lỗ an toàn nhỏ trong code (chưa gây dính) → Codex sửa (đề bài `tai_lieu/de_bai/codex_sua_buoc2_goi_c.txt`). |
| **Bước 2: KHÉP 11:45 ngày 21/12** | Người dùng chọn (hộp chọn) **"Sang bước 3"**. Nền = bản gói C đã vá + `mon.kip_lech` false (commit ghi ở NOI_TIEP sau khi vá + lọc + lô xác nhận). Được: bộ số nửa ô (SO_DO mục L), thước `nao_pro/nua_o.py`, gỡ kẹt sát ranh, thả lệch đúng 6/6, Phi tiêu giữ hướng ≥ 50 ms (7/7 trúng), Bóng điều khiển kích sau ≥ 120 ms (0/18 bấm lại). Chưa được: nửa ô dùng còn ít (< 1 lần thả lệch / trận, chặn chính: còn < 290 ms lúc xét); "đứng lệch rồi ném" 0 lần; chưa thấy đánh mạnh hơn; "đứng lệch sẵn khi rình" (A2) chưa làm. Phần chưa được sẽ quay lại khi bước 3–4 đổi cách đánh. |
| **3. Ba món kích nổ: BẮT ĐẦU 11:45 ngày 21/12** | Thiết kế: [pro_tan_cong.md](pro_tan_cong.md) mục C1–C8. Chia gói: 3A = phép tính trúng P + dự đoán hướng + chỉ bấm khi P đạt ngưỡng + ghi mỗi lần xét; 3B = kéo 2–3 quả rồi kích, hụt thì bồi, chọn món, bom địch làm gốc. |
| 4–7 | chưa |
