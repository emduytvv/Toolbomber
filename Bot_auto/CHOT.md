# Bot_auto · Người dùng chốt

Luật cho bot tự chơi mới (ưu tiên hơn mọi đề xuất / số đo không chắc). Người dùng là người chơi lâu năm, biết chơi pro.
Lấy từ những gì người dùng đã chốt 15–18/12/2026 (bản gốc kèm ngữ cảnh: `train/tai_lieu/NGUOI_DUNG_CHOT.md`, số trong
ngoặc), chỉ giữ TƯ DUY + LUẬT GAME, bỏ phần riêng của bot nhìn ảnh cũ. **Điều mới ghi vào đúng mục, kèm ngày; chưa chốt thì mục 10.**
**File này = NÃO PRO + luật chung (người dùng 23/12/2026 ~12:20: "tách chot pro ra riêng với chot bot ... boss chứ nhầm kh phải bot", tập trung pro, boss tạm hoãn).** Điều chốt riêng về săn boss / cày vàng: [CHOT_BOSS.md](CHOT_BOSS.md), làm pro thì không cần đọc.

## 1. Mục tiêu
- **Đích xa:** chơi như người pro, đánh người (PvP) (8, 51).
- **Đích tạm (người dùng 23/12/2026 ~12:20): NÃO PRO trước; SĂN BOSS TẠM HOÃN, giờ không cần quan tâm.** Đích cũ (hạ boss Dark Hero / Super Fighter, làm não săn boss trước): [CHOT_BOSS.md](CHOT_BOSS.md).
- **"Né ổn hẳn" = 0 lần dính dame trong 10 trận liên tiếp** trên sân test, kể cả lần khiên tự động / pet / Kim cứu
  (người dùng 18/12/2026). "Có dữ liệu, có hết thông số rồi thì phải ổn hơn
  rất nhiều."

## 2. Cách làm bot
- **KHÔNG GÒ BÓ, TỰ DO, CHƠI HAY** (người dùng 18/12/2026 ~22h: "không được quá gò bó… đích đến là tự do và chơi hay chứ
  không phải gò bó vô các luật"). **Luật cứng duy nhất: không để dính bom.** Mọi điều khác trong file này (thứ tự nhặt, farm,
  chỗ vắng, giữ phím…) là SỞ THÍCH để chấm điểm chọn nước đi, không phải lệnh cấm; nước nào an toàn + có lợi hơn thì làm.
  Không thêm luật vá lẻ từng ca. Hai giới hạn của người dùng vẫn giữ: bộ nhớ chỉ đọc, không khiên tay ở sân test.
- Làm trước: NÉ, dame để sau (18/12/2026): **đã xong phần né**, giờ làm dame (mục 11).
- **Sửa lỗi thì Claude CHỦ ĐỘNG làm, không dừng lại hỏi mấy câu nhỏ** (người dùng 21/12/2026 ~01:25: "cứ chủ động fix thôi không cần dừng lại hỏi mấy câu nhỏ"). Chọn ngưỡng, sửa thêm vòng hay đánh luôn, thứ tự giao việc: tự quyết theo hướng an toàn rồi báo. Vẫn hỏi: rank / người thật, tiêu Xu, đổi cách chơi lớn, sang bước mới.
- **Người dùng quyết trong đêm 20/12 (hộp chọn):** bước 0 = GIỮ bản `074e5fa`, chỉ sửa 2 lỗi nhỏ (huỷ vòng lặp vì máy khoá; tự ném Phi tiêu rồi bí), ba mục cách đánh dời sang bước 3–5; ngưỡng ném Phi tiêu mức VỪA (`mon.du_nem` = 0,0: chỉ chặn cú không còn đường sống); tool đánh lô còn 5 lỗ đường hiếm thì vẫn ĐÁNH LÔ CÓ CANH (thử khô → dựng rồi rời → lô), sửa song song.
- **Chỉ dùng DỮ LIỆU BỘ NHỚ game trong trận, không nhìn ảnh** (53). Đọc bộ nhớ: **CHỈ ĐỌC, KHÔNG GHI / sửa giá trị** (51).
- **Viết lại thuật toán từ đầu**, không dùng lại code não / nhận diện của `train/`; chỉ giữ tư duy (file này) (53).
- Ngoài trận (đăng nhập, dựng phòng): tạm dùng công cụ sẵn có (`treo/dang_nhap.py`, `train/dieu_khien/dung_phong.py`) tới
  khi đọc được màn sảnh từ bộ nhớ (53).
- **Cửa sổ NÃO** để người dùng theo dõi trực tiếp: cửa sổ phụ vẽ bàn từ bộ nhớ (ô nguy hiểm tô đỏ, đường bot định đi,
  tầm từng máy…), cập nhật liên tục; kèm log ngắn mỗi quyết định (người dùng 18/12/2026).
- **Phân tích bằng SCRIPT tự động**: bot ghi toàn bộ trạng thái bộ nhớ mỗi nhịp; mỗi lần dính dame script tự chỉ ra bóng
  nào, bot đã biết chưa, lẽ ra đi ô nào; Codex chỉ đọc tóm tắt khi cần (người dùng 18/12/2026).
- **GIỮ phòng giả (giả lập trong máy) làm BỘ LỌC LỖI NHANH** (người dùng 20/12/2026, bỏ dòng "không làm sân giả lập" của 18/12): bàn diễn tập, bàn cảnh, bàn có lag trong `nao_pro/`; một script cố định ~15 phút, 40 lượt diễn tập chia luồng; KHÔNG đúng 100 % nên không dùng để kết luận bot tốt hơn; chấm điểm bằng trận thật (3 trận bản mới, so với số đã có của bản trước).
- Không dùng AI (Claude / ChatGPT) chơi trực tiếp: quá chậm; AI để viết thuật toán (19).
- **CỨ CHỦ ĐỘNG LÀM TIẾP, KHÔNG CẦN XIN PHÉP** (người dùng 19/12/2026): viết code, đánh trận tập / săn boss, xếp ô đồ, mua món đang dùng bằng vàng
  thì làm luôn rồi báo. Vẫn giữ: bộ nhớ chỉ đọc, không Xu, không XÓA đồ, không tự commit git, không chiếm máy của người dùng. Chỉ hỏi khi cần
  chốt LỐI CHƠI hoặc việc khó lùi lại.
- **Có thông tin gì thì ghi vào folder này, gọn và sạch**, để dùng lâu dài và sau khi compact vẫn làm tiếp được (người dùng 19/12/2026;
  cách ghi: README.md).
- **CỨ CHƠI RỒI TỰ CẢI THIỆN QUA CÁC TRẬN, KHÔNG GÒ BÓ QUÁ** (người dùng 19/12/2026 ~11:18). Áp cho cả 2 não:
  - Con số người dùng nêu (vd 7 / 6 / 8) là điểm xuất phát; bot và Claude tự chỉnh theo kết quả trận, không hỏi lại từng số.
  - Ưu tiên chấm điểm trượt mượt thay cho "đủ X thì mới được làm Y". Thêm luật cấm chỉ khi bản ghi chứng minh cần.
  - Chỉnh theo xu hướng nhiều trận, không chạy theo may rủi của 1–2 trận. Giữ bản tốt nhất để lùi lại.
  - Vẫn cứng: không để dính bom, bộ nhớ chỉ đọc, luật an toàn.
- **REVIEW SAU MỖI LÔ TRẬN PHẢI CÔNG TÂM, TÌM LỖI LIÊN TỤC ĐỂ SỬA, không đánh giá cho xong** (người dùng 19/12/2026):
  - Người review KHÔNG phải người viết code đó; tự mổ bản ghi, không lấy kết luận của agent viết code.
  - Xem cả trận THẮNG: thắng chậm, món xịt, bom phí, nước đi thừa đều là lỗi. Mỗi lỗi: trận, giây, số đo, nguyên nhân trong code, cách sửa, đáng mấy giây / mấy lần dính.
  - Kiểm lỗi lô trước đã hết THẬT chưa bằng số. Không có lỗi mới thì phải nói đã soi những gì. Vòng lặp: đánh → review → sửa → đánh, không dừng ở "đạt".
- Tự làm, không nhờ người dùng việc lặt vặt (đưa nick về sảnh / phòng, chạy lại sau khi sửa); chỉ hỏi khi cần quyết lối
  chơi / rủi ro lớn (20). Chỗ chưa rõ về cách chơi: đọc ghi chú trước, rồi hỏi người dùng (8).

## 3. Nick, nhân vật, sân test
- 2 nick: **BLUEE** (Siêu Lucy) và **HLM36** (Siêu Thiên Sứ); 2 nhân vật chỉ số như nhau; tool kiểm nhân vật trước trận (44).
- Chỉ số đầu: Bóng 2, Sức nước (tầm) 2, Tốc 6; tối đa 9 / 8 / 10 (1).
- **Sân test né: CHỈ 1 NICK BLUEE (Siêu Lucy), 1 MAP Thuyền Chiến 15**, Đấu trường, 4 máy **Cực khó** (43). Đổi từ HLM36
  sang BLUEE 18/12/2026 21:3x: HLM36 không còn Siêu Thiên Sứ trong lưới nhân vật (chỉ có Thiên Sứ); người dùng chọn BLUEE.
  (người dùng 18/12/2026: "có dữ liệu thì 1 map đủ rồi, cần gì 2 map"). Sau này nhiều nick: não mỗi nick chỉ dùng dữ liệu
  của chính nó (34).
- Ở sân test **chưa đánh máy**: chỉ né + di chuyển + farm + nhặt đồ (người dùng 18/12/2026).
- **1 lô = 2 trận mỗi nick**, rồi phân tích + sửa, không chạy lặp nhiều lô khi chưa sửa gì (37). ~~Não pro từ 20/12/2026: 1 lô = 6 trận XEN KẼ bản cũ / bản mới~~ (bỏ 21/12).
- **NÃO PRO TỪ 21/12/2026 ~16:20 (người dùng, nguyên văn): "từ lần sau cứ đánh 3 trận mới là đủ rồi, rồi so với 3 trận bản trước là được"; "tôi không hiểu sao đã có thông số mà lại đi đánh lại".** → **1 lô = 3 trận, CHỈ đánh bản MỚI; so với số ĐÃ CÓ của bản ngay trước** (bản mới của lần này là bản cũ của lần sửa sau). KHÔNG đánh lại bản cũ. Claude chính lưu ý (đã nói với người dùng): cùng một bản mỗi lô 3 trận dao động lớn (gói B: 3,22 / 2,57 / 2,89 / 2,21 nhốt / phút) nên khi so phải nhìn cả các lô cũ của bản trước, không kết luận mạnh từ chênh lệch nhỏ.
  - **NHẮC LẠI 23/12/2026 ~07:20 (người dùng): "ủa sao vẫn giữ xen kẽ là sao ... lần gần nhất check có thông số của trận hiện tại rồi mà, trước fix cái này 1 lần rồi mà".** → KHÔNG xen kẽ, KHÔNG đánh lại bản cũ khi bản đó đã có số trên cùng máy. Lô 27 = 3 trận CHỈ bản mới, so với lô 26 (4 trận, não hiện tại, cùng máy mới). Lô 25 xen kẽ là vì máy mới lúc đó chưa có số nền; lý do đó đã hết.
- **BÁO CÁO LÔ TRẬN PHẢI CÓ SỐ TỪNG MÓN TRƯỚC / SAU (người dùng 21/12/2026 ~18:00, nguyên văn): "không báo cáo thông số như kiểu đinh trúng, kích nổ trúng,.... trước sau à", "note vào để lần sau không quên".** Mỗi lần báo một lô, bảng gồm:
  dính · thắng · máy chết · nhốt do bom mình · bào khiên · nối bom; rồi TỪNG món **Đinh / Phi tiêu / Bóng điều khiển: dùng, trúng, gặp khiên, hụt**, cột bản trước cạnh cột bản này. Nguồn: dòng [MÓN] của `cham/bang_diem.py`. Mẫu mỗi món ít (3–9 cú / lô) nên ghi số cú, không chỉ ghi %.
- **ĐÁNH MÁY CHỈ ĐỂ TRAIN, KHÔNG CẦN GIẾT (người dùng 21/12/2026 ~20:05, nguyên văn): "kệ, máy chỉ train thôi nên không cần kill luôn cũng không sao, sau này đánh người chỉ có 1-1 thôi nên yên tâm".** → Không tối ưu "nhốt xong chạy tới giết" với 4 máy, không coi thắng 0/3 hay ít máy chết là hỏng. Chấm bản mới bằng: dính, hết đường, nhốt / bào do bom mình, nối sát, từng món trúng / hụt.
  Đích thật là **1 đấu 1 với người**: không có bạn của địch chạy tới cứu, chỉ một đối thủ để theo.
- **LUẬT ĐO TỪNG BƯỚC (người dùng 21/12/2026 ~18:15, nguyên văn): "ghi vào luật là các bước phải làm đo số liệu base là như bảng trên ý và phải đo cả các mục trong bước nữa nhé".** Áp cho MỌI bước / gói của kế hoạch pro v2:
  1. **Số nền trước khi code:** lấy từ các trận sạch gần nhất của bản đang có (không đánh lại nếu đã có), gồm bảng chung + bảng từng món ở trên.
  2. **Đo từng dòng trong bước:** mỗi dòng người dùng chốt có ít nhất 1 con số, chọn và ghi TRƯỚC khi code (ví dụ bước 3 "kéo 2–3 quả rồi kích" = số cú món nổ kèm ≥ 2 quả / tổng số cú).
  3. **Sau mỗi lô báo đủ 2 bảng:** bảng chung + từng món, và bảng từng dòng: số nền | số bản này | trạng thái (xong / một phần / chưa / đang tắt).
  4. Dòng chưa đo được thì ghi thẳng "chưa đo được" và vì sao, không bỏ trống. Có dòng chưa đo hoặc chưa làm thì bước CHƯA xong, không xin sang bước kế.
- **AGENT TỪ NAY LÀ OPUS HIGH (người dùng 22/12/2026 ~00:45, nguyên văn): "nãy hết usage, từ giờ trở đi agent sinh ra opus high".** `model: "opus"`, `effort: "high"`. Thay dòng ngay dưới.
- ~~AGENT LÀ FABLE 5.2 HIGH~~ (hết hiệu lực 22/12 ~00:45) **(người dùng 21/12/2026 ~22:10, nguyên văn): "từ từ cho agent kia nó tóm tắt lại cho agent fable 5.2 high làm tiếp, từ nay agent sinh ra ở fable 5.2 high".** Thay dòng "agent Opus high" của ~17:00 cùng ngày (mục 11 và ke_hoach_pro_v2.md). Agent Opus đang chạy thì cho viết bàn giao vào file, agent Fable mới đọc file đó làm tiếp, không làm lại. `model: "fable"`, `effort: "high"`.
- **★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY (người dùng 23/12/2026 ~12:00, sau khi xem slide lô 27; nguyên văn: "mình rõ ràng đã vẽ sẵn toạ độ các đường nâng cao rồi ... cứ để nó vượt đường đi những đường khác 1 cách bất thường chả có lý do gì cả,chả mang lại lợi,đây là lỗi chứ gì ... kiểu không giới hạn kh cho nó bước ra đường nâng.cao 1 cách vô lý như z đc à").**
  - **Hướng sửa = 1A: VIẾT LẠI phần tìm đường**, tìm thẳng trên mạng đường nâng cao; không vá tiếp cách "tìm theo ô rồi dịch chỗ đứng". Câu 22/12 "đi nửa ô chỉ khác điểm đứng của ô" KHÔNG được hiểu là đường vẫn theo ô.
  - **Bot CHỈ được rời đường nâng cao khi:** (1) hai bên đều bị chặn ở đúng đoạn đó; (3) nhặt món; (5) chạm máy bị nhốt, dùng Đinh. Người dùng BỎ hai lý do Claude đề xuất: "tia sắp quét đoạn đang chạy" và "tới chỗ phải thả bom đúng ô".
  - **TIA KHÔNG BAO GIỜ LÀ LÝ DO VÀO GIỮA Ô (người dùng ~12:15, nguyên văn): "ủa  đứng trên đường nâng cao có ăn dame ô đó đâu mà phải né ra giữa,ủa bạn kh nhận ra cái này à".** → Trên đường chỉ dính khi CẢ HAI ô hai bên cùng cháy; lúc đó giữa ô nào trong hai ô cũng cháy, nên giữa ô không bao giờ an toàn hơn đường. Một bên cháy: cứ ở trên đường. Hai bên cùng cháy: chạy DỌC THEO đường sang đoạn khác. Không có ngoại lệ "lối thoát cuối ở giữa ô" (Claude đã hỏi thừa). Luật cũ của bản 76d4c56 "phía đang cháy / hàng dưới cháy thì không vào đường" (7,9 % thời gian ngoài đường ở lô 27) phải bỏ khi viết lại.
  - **THẢ BOM NGAY TRÊN ĐƯỜNG (người dùng chọn ~12:15: "Được chờ ngắn trên đường"):** muốn bom rơi ô bên nào thì nhích vài px về bên đó, không rời đường. Tới sớm hơn giờ nối thì được nhích qua lại DỌC THEO đường để chờ, tối đa khoảng 0,3 giây.
  - **Toạ độ đường nâng cao = các số ĐÃ ĐO SẴN, không tính lại, không hỏi lại người dùng về hộp thân** (người dùng ~12:15: "tôi tưởng bạn quan tâm tời toạ độ các thứ đã tính từ trước sẵn là ra an toàn hay không rồi"). Đường ngang dải an toàn hẹp (lệch xuống 6,2–10,8 px): Claude tự cho nhắm giữa dải, đo ở trận giả rồi báo số.
  - **THƯỚC MỚI "đi theo đường" (người dùng ~12:10: "um thêm đi"):** thêm ba số bên cạnh % nửa ô: số lần rời đường ngoài ba lý do trên; số lần đổi hướng mỗi giây; đoạn chạy thẳng mức giữa. Nền lô 27: 149 lần trong 371 s (~24 / phút) · 18,4 lần / s · 8,6 px.
  - **Đường NGANG và đường DỌC ưu tiên NHƯ NHAU** (nguyên văn: "ủa ngang dọc như nhau mà,đều nên đi đường ngagn dọc 2 cái đều ưu tiên như nhau").
  - **LÚC CHƯA CÓ GÌ ĐỂ NỐI (người dùng ~12:55, nguyên văn): "nếu bạn nối 2-3 bom gốc thì hầu hết  bạn lúc nào cũng trong trọng thái chủ động nối và dame,khó hết sạch bom để mà nối lắm,nếu hết thật thì move quanh đoạn nối chờ nối hoặc dame tiếp thôi".** → Trạng thái bình thường của pro là LUÔN đang nối (giữ 2–3 quả gốc); "rảnh" là hiếm. Hết thật thì chạy quanh đoạn vừa nối, chờ nối tiếp hoặc dame tiếp; không tìm chỗ đứng chờ.
  - **Người dùng ~12:55 muốn được GIẢI THÍCH thuật toán tìm đường bằng hình** ("lúc bạn làm bằng hình ảnh giải thích thì oke kiểu nó move theo các đường thẳng nâng cao,nhưng đến lúc vào trận nó lại move lệch lên lệch xuống ,kiểu bừa phứa,rẽ chả có lý do,đổi hướng linh tinh"). Hình so vệt thật / đi theo ray của hai đoạn: `tai_lieu/di_ray/doan2_ray.png`, `doan3_ray.png`.
  - **ĐƯỜNG = ĐƯỜNG CỐ ĐỊNH, KHÔNG PHẢI DẢI PIXEL (người dùng ~13:05, nguyên văn): "thật ra đường nâng cao giữa 1 đường thẳng thật ra là 1 rải pĩxel dko,mình lấy ra 2 đường tương ứng với 2 bên của đường để move bằng đường đó th cho gọn thuật toán đưuocj không vì move trên 1 đường à ổn rồi,1 dải picxel cũng kh lợi hơn gì".** → Giữa hai CỘT: 2 đường cố định, mỗi bên đường kẻ một đường, cách đường kẻ 3 px (lệch 17 px so với giữa cột; bên nào thì bom rơi cột đó; đổi bên 6 px). Giữa hai HÀNG: chỉ 1 đường (lệch xuống 8,5 px, bom rơi hàng trên). Bot nhắm ĐÚNG toạ độ đường, bỏ luật "chạm mép dải là thôi".
  - **NỬA Ô CHỈ ĐI ĐƯỢC 3 PHÍA CỦA Ô: NGƯỜI DÙNG TỰ TEST TRONG GAME 23/12 ~14:10 VÀ XÁC NHẬN** (nguyên văn: "GIỜ TÔI MỚI TEST 1 ĐIỀU LÀ CHỈ ĐI NỬA Ô ĐƯỢC 3 PHÍA,1 PHÍA CÒN LẠI THÌ KH ĐI ĐƯUOCJ,TÔI CHƯA RÕ RÀNG PHẦN NÀY,LẼ RA PHẦN NÀY QUAN TRỌNG BẠN PHẢI BÁO SỚM"). Ba phía = trái, phải, dưới; phía trên không được vì bom rơi theo mép trên của thân (số đo 21/12, mục 4 dòng "ĐƯỜNG MOVE NÂNG CAO"). Hình: `tai_lieu/di_ray/hai_duong_doc_mot_duong_ngang.png`. Bài học đã ghi CLAUDE.md: điều quan trọng khác với cách người dùng nghĩ phải báo sớm, có hình.
  - **KHÔNG THÊM LUẬT GIỮ ĐÍCH (người dùng ~13:25, nguyên văn): "kể cả đổi thì do đoạn thuật toán move chứ 9,2 làn/s kh liên quan".** → Đích đổi 9,2 lần / s (đo phát lại lô 27) không phải thứ cần sửa lúc này. Thuật toán MOVE phải chịu được việc đích đổi: đang giữa hai giao điểm thì chạy tới giao điểm rồi mới rẽ theo đích mới. Có ray rồi đo lại cảnh chạy ra rồi quay lại.
  - **Giải thích phức tạp phải có hình + ví dụ game; câu "rẽ ở giao điểm có một ô bị chặn" người dùng đòi SLIDE CÓ HÌNH rồi mới trả lời** (~14:10: "LÁT LÀM SLIDE CÓ HÌNH ẢNH HỎI VỀ VẤN ĐỀ NÀY,NOTE VÀO CLAUDE.MD LÀ CÁI NÀO GIẢI THÍCH PHƯUCS TẠP THÌ MÔ TẢ BẰNG CẢ HÌNH ẢNH GAEM VÍ DỤ TÔI MỚI DỄ HIỂU").
  - **MỖI Ô CÓ 3 ĐƯỜNG CỐ ĐỊNH: TRÁI, PHẢI, DƯỚI; mép trên không có (người dùng duyệt hình mẫu ~15:10: "Đúng, vẽ như vậy"; trước đó bắt lỗi hình cũ: "PHẢI LÀM LẠI ĐƯỜNG NÂNG CAO CHỨ ĐÚNG KHÔNG,ĐƯỜNG NGANG LÀM GÌ ĐƯUOCJ CHO PHÍA DỨOI").** Đường ngang thuộc ô TRÊN, không vẽ và không tính cho ô dưới. Quy ước vẽ mọi hình / video / slide: SO_DO.md mục L dòng "QUY ƯỚC VẼ ĐƯỜNG NÂNG CAO". An toàn của từng đường: đường trái / phải né tia chạy theo CỘT của ô đó, đường dưới né tia chạy theo HÀNG của ô đó; tia chiều kia quét qua cả hai ô thì vẫn dính; ô bên kia là tường / thùng / bom thì mất đường phía đó.
  - **RẼ Ở GIAO ĐIỂM CÓ MỘT Ô BỊ CHẶN (bom, thùng, tường): CHỌN A (người dùng ~15:50, nguyên văn "VẬY CHỌN A", sau khi xem slide `tai_lieu/di_theo_ray_duyet.pdf` trang 7–9 và hình `tai_lieu/di_ray/than_cham_bom.png`).** → Cắt qua giữa ô bên cạnh ĐÚNG MỘT Ô rồi lên lại đường ngay; không đi vòng tới giao điểm trống. Đây là LÝ DO THỨ TƯ được rời đường (cùng với: hai bên chặn, nhặt món, chạm máy bị nhốt + Đinh); thước đếm riêng các lần này, rời quá một ô là lỗi. Người dùng đã hiểu vì sao (hỏi lại: "NHÂN VẬT TO CHIẾM DIỆN TÍCH NÊN KHÔNG ĐI THEO ĐƯỜNG RAY RA ĐIỂM VÀNG À"): thân rộng 32 px, đứng trên đường thì thò 13 px sang ô bên; ô bên hoặc ô chéo có bom / thùng / tường thì mất đường phía đó.
  - **LUẬT VA VẬT ĐÃ ĐO (23/12/2026 ~15:00, 183 bản ghi; `do_dac/SO_DO.md` mục 4, `tai_lieu/phan_tich/20261223_luat_va_vat.md`):** game dùng khung va vật 40 × 40 px quanh vị trí hình, nên vật ở ô bên hoặc ô chéo PHÍA TRƯỚC thật sự làm mất đường (đường chỉ còn tới giữa ô; giữ phím thì game tự kéo vào giữa ô). Đúng với điều người dùng đã chốt ("ô bên / ô chéo là tường, thùng, bom thì mất đường phía đó"). Riêng bom vừa hiện dưới khung (bom mình hoặc bom máy) thì chưa chặn cho tới khi rời hẳn.
  - **"ĐƯỜNG CỤT" (ô bên trống nhưng ô chéo phía trước bị chặn, đường chỉ còn tới giữa ô): KHÔNG hỏi lại người dùng.** Claude chính áp chốt cũ 22/12 ~21:10 ("Được đi ô giữa nếu có những trường hợp đặc biệt đó": giữ đường ngắn nhất, không đi dài thêm; chỉ khi mọi đường ngắn nhất đều sát vật thì đoạn đó được đi giữa ô, qua rồi lại về nửa ô) + luật va vật trên (game tự kéo vào giữa ô, lách sang đường bên kia cũng phải qua giữa ô). → Đoạn đó đi thẳng qua giữa ô, tính là lý do "hai bên bị chặn"; thước in riêng nhóm "cụt" để theo dõi (bot ray chạy thử: khoảng 17 lần mỗi phút). Đây là cách hiểu của Claude chính; sẽ nêu trong slide gom để người dùng bác nếu khác ý.
  - Số đo dẫn tới chốt này: NOI_TIEP.md mục 23/12 ~11:45. Chưa code; thiết kế phải viết ra file, người dùng duyệt rồi mới làm.
- **★ LỐI CHƠI, người dùng 23/12/2026 ~10:35 (nguyên văn): "tôi nghĩ lắc cũng giống đứng yên thôi ,dễ bị địch move đến dame nên sau này tôi muốn hạn chế ở 1 vị trí,pro phải chủ động tìm đường move liên tục và nối liên tục để luôn trong trnajg thái chủ động".** → Lắc tại chỗ KHÔNG còn là mục tiêu (thay ý "giữ múa lắc nhanh" ngày 22/12): hướng tới đi liên tục sang vị trí mới + nối liên tục, hạn chế ở một chỗ. Chưa code: đang xem ví dụ từng mục ngoài khe rồi bàn cách sửa.
  - Cách làm việc: 4 mục ngoài khe của lô 27 (lách vào khe 12,6 · code khác lái 11,1 · hàng dưới / phía khe cháy 7,9 · sát giờ 5,5) đi TỪNG MỤC, mỗi mục có ảnh / video trận thật cho người dùng đánh giá rồi mới sửa.
- **SLIDE LUÔN LÀ FILE PDF (người dùng 23/12/2026, nguyên văn): "slide là pdf luoon(note vào từ lần sau slide dạng pdf luôn".** → Không làm link web; in ra PDF, lưu `tai_lieu/`, gửi file. Cách in: `tai_lieu/slide_nguon/in_pdf.md`.
- **TỪ 23/12/2026 ~08:45: MỖI VÒNG THẢO LUẬN + ĐÁNH GIÁ CÙNG NGƯỜI DÙNG (nguyên văn): "các vòng tới tôi rảnh rồi nên cho tôi thảo luạn và đnash giá cùng".** → Hết quyền tự qua vòng của đêm 22 → 23/12 (dòng dưới). Việc trong vòng (sửa lỗi, lọc, Codex soi) vẫn tự làm; xong thì đưa số, nói ổn / không ổn ở đâu, bàn rồi mới sang vòng kế.
  - **~09:55: người dùng chọn "Đánh ngay để xem"**: lô 27 = 3 trận tập bản `76d4c56` (di_khe + chạm Ghost đã sửa) dù Codex còn (B); vừa xem vừa để agent sửa tiếp.
  - **Người dùng ~08:50 (nguyên văn): "tôi cần xem cả trong game mứoi đánh giá dược,thông só là 1 phần thôi".** → Đánh giá mỗi vòng = xem trận thật + số. Trước khi vào lô: BÁO người dùng để mở cửa sổ game xem. Sau lô: đưa số kèm các mốc giây đáng xem. Chốt cùng lúc: `di_khe` sạch (lọc + Codex) thì đánh lô 27 luôn (3 trận bản mới), bàn SAU lô. Nửa ô lên mà gốc nối tụt: CHƯA có câu trả lời, chờ xem trận.
- **ĐÊM 22 → 23/12/2026: ĐƯỢC TỰ QUA VÒNG TIẾP, không chờ bàn (người dùng ~23:05, nguyên văn): "được chủ đọng qua vòng tiếp theo, cứ chủ động dựa vào số liệu, nói chung kết quả hướng tới các mục tôi đã thảo luận ý".** → Mỗi vòng: sửa → bàn tay + phòng giả → Codex soi → lô 3 trận CHỈ bản mới → chấm → dựa số chọn vòng kế. Mục hướng tới: đi nửa ô > 75 % nhờ cách đi đúng (múa vẫn lắc nhanh); nối bom không tụt so nền cùng máy; dính 0, hết đường 0; farm không chậm; món theo luật đã chốt (Đinh không bật khiên chịu tia). Vẫn giữ: trần CPU 50 %, trần 3 vòng soi, không push, lối chơi chưa chốt thì không tự đổi mà ghi lại để hỏi. Mỗi vòng ghi bảng vào NOI_TIEP.md để người dùng xem sáng.
- **CODEX HẾT LƯỢT THÌ DÙNG CLAUDE SOI THAY (người dùng 23/12/2026 ~04:05, nguyên văn: "Dùng claude làm thay luôn").** → Agent Opus high MỚI, KHÁC người viết, đề bài theo khung soi của skill codex-soi (chỉ đọc, đánh số phát hiện, kết luận A / B / C); Claude chính vẫn phán. Codex có lượt lại thì dùng Codex như cũ. (Đè luật "không giao Claude soi thay Codex" của skill, chỉ khi Codex hết lượt.)
- **CPU GIỮ 50 % CẢ NGÀY LẪN ĐÊM (người dùng 23/12/2026 ~04:05).**
- **ĐÍCH ĐI NỬA Ô TẠM HẠ CÒN 50 % (người dùng 23/12/2026 ~04:05):** giữ múa lắc nhanh; đạt 50 % (trận thật, `do_buoc2` dòng 0) rồi tính tiếp. Thay > 75 % ở mục 4.
- **CHẠY TỪ TỪ, KHÔNG LÀM QUÁ TẢI CPU (người dùng 22/12/2026 ~22:50, kèm ảnh CPU 0 % rảnh, nguyên văn): "chạy từ từ thôi để tránh quá tải cpu".** → Cộng MỌI agent + Codex: **TRẦN 50 % CPU (người dùng ~22:55: "tôi muốn làm việc thì <=50% cpu thôi")** = tối đa ~4 tiến trình Python nặng (máy 12 nhân), đều chạy `nice`. Trước khi mở agent / Codex phải bật bộ canh: `python3 do_dac/chay_roi.py do_dac/ban_ghi/giu_cpu.log python3 -u do_dac/giu_cpu.py` (tự ngưng cái thừa, xếp hàng; không đụng tiến trình điều khiển game). `nang.sh` chỉ đếm số LỆNH, không đếm tiến trình con: đề bài phải ghi số luồng cho từng agent (vd 3 + 2 + 1).
- **ĐƯỢC CHẠY 2–3 AGENT SONG SONG (người dùng 22/12/2026 ~07:00, nguyên văn): "giờ được phép chạy 2-3 agent song song để đẩy nhanh tiến độ rồi, nhưng không được nhiều agent quá nhé".** Tính chung cả agent Claude và phiên Codex đang chạy: tối đa 3 cùng lúc. Thay luật "mỗi lúc 1 agent" cũ (mục 11, ke_hoach_pro_v2.md). Hai việc song song không sửa chung một file; cần thì cho agent làm trong git worktree rồi Claude chính gộp.
- **THẢO LUẬN SAU MỖI VÒNG (người dùng 21/12/2026 ~22:05, nguyên văn): "sau mỗi vòng nên thảo luận với tôi về hiệu quả, nếu ổn thì nói nếu không ổn thì lý do và thảo luận thêm,... rồi mới qua vòng tiếp".** Vòng = một lượt code → lọc → soi → lô trận của một gói. Xong vòng: báo 2 bảng (luật đo ở trên), nói thẳng ổn / không ổn và vì sao, bàn với người dùng, RỒI mới mở vòng kế (sửa tiếp, gói kế, hay gỡ). Đã ghi CLAUDE.md mục Người dùng.
- **Người dùng 21/12 ~16:22 (nguyên văn): "bị 1 lỗi nữa là cứ mỗi lần tôi click vào game bom là nó tự dừng lại"** → đây là LỖI: người dùng click / đưa cửa sổ game lên trước để XEM thì tool KHÔNG được dừng. Chỉ dừng khi có dấu hiệu người dùng thật sự điều khiển (game nhận phím lạ kéo dài). Hôm 21/12 lô đứt 3 lần vì thế (13:58, 16:10, 16:20).

## 4. Luật game người dùng xác nhận
- Tia còn trên ô sau khi nổ VẪN gây dame (~0,5 s): cấm bước vào ô có tia tới khi tan hẳn (10).
- **NỬA Ô LÀ GÌ, lời người dùng 21/12/2026 ~06:45 (nguyên văn): "đứng 1 phần ở hàng, cột đó, vẫn đặt bom được ở hàng, cột đó, nhưng không dính dame".** Tức: đứng LỆCH sao cho
  bom mình bấm vẫn rơi vào hàng / cột đó, còn tia chạy dọc hàng / cột đó thì không trúng mình. Đây là đích của bước 2 (dạy não làm việc này thường xuyên: nối bom, kích nổ từ tư thế lệch).
  Số đo thật 21/12 (mới ít mẫu): tia ngang ở hàng mình, đứng lệch xuống ≥ 6,8 px: 0/4 dính; đứng lệch xuống tới 15,8 px bom vẫn rơi vào hàng đó (3/3), lệch 19,8 px thì rơi xuống hàng dưới
  → cửa sổ "đặt được mà không dính" của HÀNG khoảng 7–16 px. Tia dọc ở cột mình, lệch ngang ≥ 16,5 px: 0/2 dính. Bom của chính mình còn nhánh vuông góc: muốn nổ ngay mà không dính thì
  đứng ở GÓC ô (lệch cả hai chiều), khớp lời cũ "đi 1/2 rồi giẫm ở góc" (dòng Đinh bên dưới).
- **BÀN LẠI BƯỚC 2 (người dùng 21/12/2026 ~21:30, trả lời 3 câu trắc nghiệm):**
  - **Đi / đứng nửa ô GẦN NHƯ CẢ TRẬN** (nguyên văn: "gần như cả trận vì chả mất gì lại vừa dễ dame và bom và vừa khiến địch khó dame"). Không chỉ lúc gần bom hay ngay trước khi thả. → Dòng "đứng lệch sẵn" của bước 2 là tư thế MẶC ĐỊNH suốt trận, cả khi chạy.
  - **Chỗ hẹp** (hành lang 1 ô, trên dưới là tường / thùng, không lệch xuống được): "thì đứng giữa bình thường thôi". Không cần mẹo khác.
  - **Dòng Phi tiêu từ nửa ô:** vẫn code + kiểm ở phòng giả; trận thật ghi "chưa đủ mẫu" (mỗi lô chỉ ~2 cú từ khi cấm ném vào bom địch), đo lại khi làm xong "kéo 2–3 quả rồi ném" của bước 3.
  - Khi nói về ô trên map với người dùng: **H1–H13 = hàng (trên xuống), C1–C15 = cột (trái sang phải)**, đếm từ 1 (code đếm từ 0: ô = 15 × hàng + cột). Ảnh map: `tai_lieu/map_thuyen_chien_15_dau_tran.png`, `tai_lieu/map_thuyen_chien_15_het_thung.png`.
  - **"ĐƯỜNG MOVE NÂNG CAO" (tên người dùng đặt 21/12 ~21:40):** đường mà nhân vật đi trên đó thì vẫn đặt được bom vào hàng / cột đó nhưng không ăn tia chạy dọc hàng / cột đó. Theo số đo: mỗi CỘT có 2 đường (lệch trái / phải 15–20 px so với giữa cột), mỗi HÀNG chỉ có 1 đường (lệch XUỐNG 7–16 px; lệch lên phải ~30 px thì bom đã rơi sang hàng trên). Ảnh: `tai_lieu/duong_move_nang_cao.png`, `tai_lieu/nua_o_cot_c2.png`.
  - **Ý TƯỞNG NGƯỜI DÙNG (21/12 ~21:50, nguyên văn): "chủ động cho nhân vật move xung quanh các đường nâng cao thôi, vừa an toàn vừa dễ dame và nối bom".** → Đường nâng cao là ĐƯỜNG ĐI MẶC ĐỊNH của bot suốt trận; giữa ô chỉ dùng ở chỗ hẹp (ô bên là tường / thùng). Claude chính đã nói 3 giới hạn (người dùng chưa phản hồi): (1) chỉ lợi với tia chạy SONG SONG đường đang đi, tia cắt ngang vẫn trúng như thường; (2) hai cột / hai hàng kề cùng có tia thì dính, bot vẫn phải tính từng đợt nổ và đổi bên; (3) đường của hàng hẹp (né được cả 2 hàng chỉ ±2 px quanh ranh), khó giữ ở tốc 10, và chưa đo độ trôi khi chạy dài trên đường (N4). Chưa viết thành thiết kế, chưa code.
  - **NGƯỜI DÙNG DUYỆT, CHO LÀM (21/12 ~21:57, nguyên văn): "đúng, như bạn nói thì phần đầu game nên tập trung farm, lúc nào đi được đường nâng cao thì đi, chủ động phần này, rồi đó bắt tay vào điều phối để làm đi xem ổn hơn không, đoạn này mình làm xong cái đường nâng cao này thì sẽ gộp bước 2-3 zô làm chung luôn, còn về phần 2px hẹp như bạn nói thì kiếm cách xử lý".** →
    (a) Đầu trận FARM là chính, không vì đường nâng cao mà farm chậm; chỗ nào đi được đường nâng cao thì đi. (b) Làm đường nâng cao TRƯỚC, đánh lô xem có ổn hơn không. (c) Xong đường nâng cao thì **GỘP bước 2 và bước 3 làm chung** (Bóng điều khiển, nối bom, Phi tiêu, kéo 2–3 quả… đều xuất phát từ đường nâng cao). (d) Dải hẹp của đường hàng: Claude tự tìm cách xử lý. Số nền + đề bài: `tai_lieu/thiet_ke/de_bai_buoc2_duong_nang_cao.md`, thước `cham/do_buoc2.py`.
  - **ĐÁNH MÁY CÓ THỂ KHÔNG THẤY LỢI NHIỀU, VẪN GIỮ (người dùng 21/12 ~22:50, nguyên văn): "có thể đánh với máy không có lợi nhiều vì máy nối kém nhưng khi đánh người họ sẽ khác nên bạn cứ ghi lại là như vậy đi, chắc chắn sẽ có lời, pro họ toàn vậy".** → Chấm gói đường nâng cao bằng: bot có ĐI trên đường không (dòng 1, 2 của `cham/do_buoc2.py`) và có HẠI gì không (dính, hết đường, farm chậm, nối sát xấu đi). KHÔNG đòi né / tấn công phải tốt lên rõ khi đánh 4 máy, và không gỡ gói chỉ vì các số đó đứng yên. Lợi thật sẽ đo khi 2 bot đấu nhau và khi đánh người.
  - **SAU LÔ 20 (người dùng 22/12/2026 ~02:00, nguyên văn): "làm lại cách tìm đường nhưng không làm chung mấy cái kia, làm move cho ổn trước".** → Bước kế: LÀM LẠI CÁCH TÌM ĐƯỜNG để bot đi thẳng trên mạng đường nâng cao (không còn "tìm theo giữa ô rồi tiện thì lệch"). CHỈ phần DI CHUYỂN: chưa đổi nối bom, Đinh, Phi tiêu, Bóng điều khiển, kéo quả; chưa gộp bước 2 + 3. Move ổn rồi mới làm tiếp. Lý do (Codex soi lô 20): vặn từng cửa của lớp chọn làn chỉ thêm 0,01–2 điểm %, lô 20 mới 12,4 %. Tư duy viết vào file cho người dùng duyệt trước khi code.
  - **CÁCH ĐI NỬA Ô ĐƠN GIẢN (người dùng 22/12/2026 ~06:10, nguyên văn, thay 4 câu hỏi của bản tư duy `tim_duong_nang_cao.md`): "bình thường là đi giữa ô thì move theo kiểu giữa ô, nhưng giờ mình đi nửa ô chỉ khác điểm đứng của ô thôi mà vẫn ở ô đó, vẫn move kiểu bình thường thôi, làm thuật toán mới 1 xíu là ổn mà".** → Tìm đường, chọn đích, giờ tới GIỮ NGUYÊN theo ô. Chỉ đổi ĐIỂM NHẮM trong mỗi ô: thay tâm ô bằng điểm nửa ô (lệch ngang ~17 px về một phía, lệch xuống ~8,5 px), ô vẫn là ô đó (bom vẫn rơi ô đó). Chỗ hẹp / ô bên hoặc ô dưới bị chặn thì trục đó về tâm như cũ. Áp cho mọi lúc di chuyển. Lịch nổ vẫn quyết phía lệch và lúc nào phải về tâm (luật cứng: không dính). Không làm mạng Dijkstra / lớp 2 của bản tư duy.
    Người dùng nói thêm ngay sau (nguyên văn): "không cần y cũ, nó sẽ khác 1 tý, nó sẽ né bom khác hơn 1 tý vì giờ ô an toàn sẽ nhiều hơn nếu move nửa ô thế này". → Phần NÉ cũng tính điểm nửa ô là chỗ an toàn mới (vd ô có tia ngang chạy qua hàng nó mà hàng dưới sạch: đứng lệch xuống ~12 px không dính → được trú / đi qua). Vẫn theo thước nua_o, không nới ngưỡng 256 / 316.
  - **Người dùng 22/12 ~06:55 (nguyên văn): "có nên cho move kiểu thoáng hơn xíu để nối bom dễ hơn không ... tôi nghĩ là vẫn nối bình thường được mà nhỉ vì đường giữa các ô vẫn có đường đi mà"; "sao tăng 25–37 là sao, quá ít, tôi tưởng khi làm lại sẽ tăng lên > 90 % chứ".** → Mong muốn: đi nửa ô > 90 % thời gian (gần như cả trận), kể cả lúc đi tới ô nối; nối vẫn phải bình thường. Claude chính: bỏ luật "không đi thêm quá 2 px" ngoài pha farm; tính giờ nối theo đúng kiểu đi nửa ô. Đã nói với người dùng: pha farm hành lang hẹp và lúc chuyển làn sẽ kéo con số xuống, sân thoáng nhắm 80–90 %.
  - **NỚI LUẬT NỬA Ô sau lô 21 (người dùng 22/12/2026 ~09:15).** Lô 21: não chỉ đứng trên đường nửa ô ~9–12 s / trận; bỏ vì di_vong ~285, het_lan ~170, lich_no + hai_tia ~200, co_vong ~110 lần / trận. Người dùng: "khi mình chỉnh cái này sẽ phải chỉnh lại cả các cái liên quan nên chấp nhận việc nới luật, quá bình thường". Chốt (trắc nghiệm):
    1. Luật px: **bỏ hẳn giới hạn** (mọi việc, không chỉ cho / nhặt): chỗ sạch là luôn nhắm điểm nửa ô, chịu đi lệch thêm. Đường theo ô giữ nguyên.
    2. Tới ô nối (nguyên văn): "đi nửa chỉ là nên thôi, còn ví dụ đi vào đường bình thường tiện hơn thì vẫn được phép đi, nhưng vẫn khuyên là đi nửa ô để lợi". → nửa ô là ƯU TIÊN, không bắt buộc: không kịp giờ / bất tiện thì đi giữa ô.
    3. Chỉ CỘT MÌNH (một cột) sắp có tia khi đang ở đường nửa ô (nguyên văn): "nổ mình có ăn dame đâu, vẫn coi là an toàn mà cứ đứng thôi". → ~~đứng yên giữ chỗ~~ **SỬA (người dùng ~10:45, nguyên văn): "không phải đứng yên và vẫn coi là an toàn và được move ở đường đó"** → coi là AN TOÀN: vẫn đứng hoặc ĐI DỌC trên đường nửa ô đó (lệch ngang giữ nguyên khi đi dọc nên phần thân trên cột có tia không đổi), không về tâm. Chỉ cấm dịch ngang / đổi làn sang phía cột có tia. Hai cột cùng tia vẫn là dính.
    4. Pha farm (> 14 thùng): chỉ nửa ô khi không tốn (giữ tốc farm).
    **Bàn tiếp về luật 2 px (~10:35, xem slide `tai_lieu/luat_2px_nua_o.pdf` + slide 7).** Người dùng (nguyên văn): "chỉ đơn giản là về thuật toán tìm đường chứ vốn dĩ nó cũng không tốn hơn move giữa ô gì cả hoặc ít". Đúng: luật cũ so TỪNG QUÃNG bắt đầu từ tâm ô nên chạy thẳng tốn 17 px; chọn làn theo CẢ ĐƯỜNG (đứng sẵn trên làn, vào làn ngay tại chỗ rẽ ở phía mình tới, chọn bên theo lối vào + lối ra) thì tổng bằng hoặc ít hơn đi giữa ô. Người dùng chọn **(A): sửa thuật toán chọn làn theo cả đường, px tính trên cả đường so với đường giữa ô; còn tốn thì vẫn đi (điểm 1) nhưng ưu tiên cách không tốn.**
    **Người dùng ~12:10 (đi vắng, nguyên văn): "cứ làm đi nhớ check các mục tôi ghi ý bao giờ đạt thì thôi. rồi lại qua làm chung với bước 3".** → Claude chính TỰ chạy các vòng nới luật nửa ô (sửa → lọc → soi → lô → chấm) KHÔNG chờ bàn từng vòng, tới khi đạt các mục người dùng đã ghi; đạt thì chuyển sang gộp bước 2 + 3. Mục phải đạt (từ CHOT mục 4): (1) đi nửa ô > 75 % (sửa ~14:55, trước là 90 %) thời gian pha đánh, mẫu số = lúc đi nửa ô được (kể cả lúc tới ô nối, đường "ưu tiên"); (2) nối bom vẫn bình thường (gốc nối, quả cuối ≤ 0,35 s, vòng 2 quả không tụt so lô 21); (3) dính 0, hết đường 0; (4) farm không chậm (giây sân ≤ 14 thùng không tăng). **Thêm (người dùng ~12:15, nguyên văn): "khi làm xong move nhớ để ý cả các thông số khác kill item.... chứ không phải chỉ để ý mỗi move"** → (5) các số đánh không được tụt so lô 21 / lô 20: mình hạ máy / máy chết, nhốt do bom mình / phút, nhốt → gục, đòn đầu ngoài farm, và BẢNG TỪNG MÓN (Đinh, Phi tiêu, Bóng điều khiển: dùng, trúng, gặp khiên, hụt). Move đạt mà các số này tụt thì CHƯA đạt. **Thứ tự (người dùng ~12:20, nguyên văn): "fix xong cái move trước đã rồi mới để ý các thông số đó từ các lô sau đó"** → giờ chỉ sửa move cho đạt mục 1–4; mục 5 xét từ các lô SAU khi move đạt (vẫn ghi số mỗi lô để có nền). Mỗi vòng vẫn ghi số vào NOI_TIEP để người dùng xem lại.
    **Mục 90 % làm rõ (người dùng ~14:45, nguyên văn): "con số 90% của tôi lẽ ra tôi phải giải thích là chỉ tính từ time lúc farm item xong và map thoáng hơn thì chắc là sẽ đúng % và ổn hơn, bạn nói đúng có vật cản thì phải đi giữa ô, vẫn giữ đường ngắn, chả có gì phải đi đường vòng chỉ để tăng % đi nửa ô".** → Thước mục (1): chỉ PHA ĐÁNH (sân ≤ 14 thùng); mẫu số = thời gian ĐI NỬA Ô ĐƯỢC (bỏ lúc làn bị vật cản chặn cả hai phía / hai cột cùng tia); GIỮ đường ngắn nhất (không đi vòng để tăng %). Dòng đo mới trong cham/do_buoc2.py. **Người dùng ~14:55: "chỉnh lại thành >75%"** → mục (1) = **> 75 %** (không còn 90 %), cùng cách tính ở trên.
    Giữ nguyên (vật lý, không phải luật đặt ra): het_lan (lệch 17 px thân lấn 13 px sang cột bên: cột bên có vật cản / bom là va), hai cột cùng tia.
  - **NỬA Ô LÀ TƯ DUY, KHÔNG PHẢI ÉP % (người dùng 22/12/2026 ~20:40, nguyên văn): "tôi muốn chỉnh tư duy thuật toán các đoạn này chứ kh phải bắt ép phải tăng% đi nửa ô ... đi nửa ô quá lợi vừa tiện dame bằng các item bằng các dễ mad lại né cũng dễ, địch phải dame kéo dài chiếm 2 ô mình đứng giữa mới dame được".** → Sửa cách não NGHĨ (nửa ô là thế đứng gốc cho né + món + nối), đạt % nhờ nghĩ đúng, không vặn thông số cho % tăng. **% VẪN LÀ ĐÍCH (người dùng ~20:50, nguyên văn): "có đích vì nếu % quá thấp là có vấn đề về cách move"** → mục phải đạt (1) > 75 % ở trên GIỮ NGUYÊN; % thấp = dấu hiệu cách đi còn sai, phải tìm gốc. Hai gốc đang chặn: `tai_lieu/phan_tich/20261222_noi_luat_thoi_gian_bo.md` mục BỔ SUNG. Đang phân tích: `tai_lieu/thiet_ke/tu_duy_nua_o_di_ne.md`, `tu_duy_nua_o_danh.md`; người dùng duyệt rồi mới code.
  - **VẬT CẢN / BOM KHÔNG PHẢI CỚ ĐỂ ĐI GIỮA Ô (người dùng 22/12/2026 ~20:55, nguyên văn): "nếu có vật cản thì cũng chie move các đường nâng cao ngoài nó chứ chả có lý do gì đi phải move cạnh nó rồi lấy cớ là vật cản, vật cản bom cũng vậy chả có lý do để mình lấy cớ là vật cản rồi move giữa ô thay vì nâng cao".** → Chọn ĐƯỜNG phải biết làn nửa ô ngay từ đầu: né sang làn phía bên kia hoặc đường khác không sát thùng / bom; không tìm đường theo ô trước rồi mới phát hiện làn bị chặn. Chỉ về giữa khi lối đi thật sự rộng đúng 1 ô. **Chốt (người dùng ~21:10, trả lời câu "mọi đường ngắn nhất đều sát vật cản thì sao", nguyên văn): "Được đi ô giữa nếu có những trường hợp đặc biệt đó".** → Giữ đường NGẮN NHẤT, không đi dài thêm: trong các đường dài bằng nhau chọn đường đi nửa ô được; chỉ khi MỌI đường ngắn nhất đều sát vật cản / bom thì đoạn đó được đi giữa ô, qua rồi lại về nửa ô. **DUYỆT 3 hình ví dụ (người dùng ~21:25, chọn "đúng cả ba"): `tai_lieu/chon_duong_nua_o_3_vi_du.png`** — (1) một bên có thùng / bom: sang làn phía bên kia; (2) hai đường dài bằng nhau: chọn đường đi nửa ô được; (3) kẹt cả hai bên: về giữa ô đúng đoạn đó rồi ra nửa ô ngay, không đi vòng.
- **Phép đo không được cản việc làm** (người dùng 20/12, bảng chốt thảo luận slide: "không chờ đo hết mới làm, cái gì thiếu thì sau này đi đánh rank đo thêm"). 21/12 Claude chính đã sa vào đo trực tiếp
  gần 4 tiếng (13 trận, 11 lượt): sai với lời này. Từ 06:45: dừng đo trực tiếp, rút số từ bản ghi các lô đã có, làm gói code ngay.
- Đứng nửa ô (thân vắt 2 ô): tia ở 1 trong 2 ô có thể không trúng; chỉ dùng làm chỗ trú CUỐI CÙNG (9). **ĐỔI 20/12/2026: người dùng coi nửa ô là NỀN của mọi thứ, phải train kỹ (mục 11, thảo luận slide); vế "chỉ làm chỗ trú cuối cùng" không còn đúng.**
- Bóng của nick bạn cũng gây trúng (5).
- **Máy Cực khó: tầm nổ TĂNG KHI NHẶT NƯỚC** như người (người dùng 18/12/2026). Bộ nhớ không lưu tầm máy → bot tự tính:
  đếm Nước / Ultra từng máy nhặt (đồ biến mất ở ô máy đứng) + học từ tia thật mỗi lần bóng máy nổ; chưa biết thì giả
  định dài cho an toàn. Đồng thời cho dò thêm bộ nhớ tìm tầm máy ở chỗ khác.
- Nhặt Nước có làm dài tầm bóng ĐÃ đặt không (13, trước giả định CÓ): **đo 18/12: KHÔNG (26/26 quả)**.
- **Địch / boss đang bị NHỐT: chạy tới CHẠM vào là CHẾT NGAY** (người dùng 19/12/2026, gồm cả boss). Ngược lại mình bị nhốt thì địch chạm
  cũng chết → thoát nhốt phải thật nhanh.
  **ĐO LẠI:** với boss chỉ đúng ở LẦN NHỐT CUỐI (Dark Hero lần 5 hoặc 6, Super Fighter lần 3); máy thường: 3 ca chạm đều chết.
- **Bóng điều khiển: đặt xong bấm SPACE là NỔ** (người dùng xác nhận 19/12/2026). Còn quả này trên sân thì đừng bấm Space khi mình đang trong tia.
  **Dùng kiểu NHANH: đặt là cho nổ gần như ngay, KHÔNG đặt rồi chờ** (người dùng 19/12: "chờ lộ liễu lắm, không ai dùng chờ cả", "kể cả bot").
  Khớp video pro: từ lúc đặt tới lúc nổ trung vị 0,42 s. Áp cho cả 2 não.
- Số đo thật (tốc, nổ, tia, vùng trúng, tầm máy…): [do_dac/SO_DO.md](do_dac/SO_DO.md).
- Khiên bị động: chỉ **Khiên tự động xanh lá** có tác dụng, mỗi cái đỡ 1 lần (x2 = 2 dame); rồi Kim; Pet Thủy Long có thể
  cứu thêm tới 2 lần theo tỉ lệ (36, 45, 14). → So bản bằng **số lần dính dame**, không bằng sống bao lâu (45).
- Chữ S + vòng tim = Superman (pet), tăng chỉ số tạm (12). Mỗi map rơi kiểu đồ khác nhau (50).

## 5. Né + di chuyển
- **NÉ = KHÔNG BAO GIỜ BƯỚC VÀO Ô NGUY HIỂM**, đi tự do giữa các ô an toàn; ô nguy = ô có / sẽ có tia từ bóng đã biết. Không
  thêm luật rắc rối (38).
- **ĐƯỢC ĐI QUA Ô SẼ NỔ KHI CHƯA TỚI GIỜ NỔ** (người dùng 18/12/2026 ~22h: "bom đặt lúc nào ở đâu check được hết, tự tính
  được thời điểm nổ… dựa vào đó để move qua những tia chưa nổ"). "Ô nguy hiểm" ở luật 38 = ô nguy hiểm **vào lúc mình ở đó**.
  Điều kiện: ra khỏi ô đó trước giờ nổ SỚM NHẤT có thể (tính cả nổ lây, trễ server ~0,1 s, biên) và sau khi qua vẫn còn
  đường trú. Chỉ đi QUA, không dừng / trú trong vùng sẽ nổ. Không biết chắc giờ nổ thì không qua.
- **LUÔN GIỮ ≥ 1 PHÍM HƯỚNG, KHÔNG BAO GIỜ DỪNG / NHẢ HẾT PHÍM** (người dùng rất nhấn mạnh): đổi hướng = bấm phím mới trước
  rồi mới nhả phím cũ; cần đứng thì giữ phím ép vào tường; đặt bóng vẫn giữ phím (48, 22).
- Hết đường (ô đang đứng sắp nổ, ô kề đều nguy, không tường kề): **lắc trong 1 ô**; không lắc được mới đứng yên (48).
- Chủ động ra **chỗ vắng** (xa máy, ít bóng cùng hàng / cột, nhiều lối thoát, không ngõ cụt), không chờ nguy tới mới chạy
  (26, 29). Có nhiều ô an toàn rộng thì cứ chạy ra đó, không khựng (39).
- Ngoại lệ đứng yên duy nhất: đang dùng vật phẩm qua bảng V (nếu bảng V cho đi thì vẫn đi) (24).

## 6. Farm (đặt bóng phá thùng)
- Còn thùng thì LUÔN farm; không có lúc "rảnh đứng chờ" (23).
- **Có bao nhiêu suất bóng thì đặt hết**, không giữ suất; đặt nhiều / full bóng ở chỗ nhiều thùng, thùng lẻ 1 quả (28, 39, 40).
- Farm chậm là lỗi nặng nhất: quyết đặt nhanh, nối việc liền mạch (25). **Đặt khi đang chạy** (đi ngang ô cần đặt thì bấm
  Space, không dừng) (48).
- Hốc kín: **1 ô an toàn tới kịp là đủ để đặt** (33). Xuất phát / hốc bị thùng bao kín: **đẩy thùng** nếu sau thùng có ô trống (21, 41).
- Đầu trận dùng **Kính soi** ngay (soi vài ô quanh người), ưu tiên phá thùng có món còn cần (2, 32). **Mới (18/12/2026):**
  dò trước xem bộ nhớ có sẵn đồ trong thùng không; có thì BỎ Kính soi / Radar, không thì vẫn dùng Kính rồi đọc kết quả
  từ bộ nhớ.

## 7. Nhặt đồ
- **Thứ tự: NÉ > Ultra = Kim = Quỷ đỏ (mọi khoảng cách, chưa trần) > Bóng / Nước / Giày trong 7 ô > FARM > món > 7 ô**;
  Kính soi chỉ tiện đường (40, 47, 49).
- Món đã đầy (Bóng 9 / Nước 8 / Giày 10; Ultra khi Nước 8; Quỷ đỏ khi Giày 10) thì bỏ, coi như sàn (49).
- **Cấm** (ô cấm, tránh hẳn): thú cưỡi, quỷ tím / xanh, Găng, Phi tiêu, Giày đá bóng, món lạ / chưa rõ (4, 49).
- Quỷ đỏ (PC): bước vào bóng có thể đá bóng đi: não phải biết (49).

## 8. Vật phẩm chủ động
- **ĐINH: KHÔNG BẬT KHIÊN ĐỂ ĐỨNG CHỊU TIA (người dùng 22/12/2026 ~22:20, nguyên văn): "kh dùng khiên để chịu dame như vậy phí khiên".** Thay câu trả lời ~22:10 ("trúng là ổn rồi, quan tâm gì việc nó dùng khiên", lúc đó hiểu là khiên của địch). → Đinh chỉ bấm khi LƯỚT được (thoát ra nửa ô, không dính); không có lối lướt thì chưa bấm Đinh. Khiên đang bật sẵn vì việc khác thì vẫn được tận dụng (Claude hiểu thêm, người dùng nói khác thì đổi). Phòng chuyên nghiệp; não săn boss không đổi.
- **KHIÊN DƯ: ĐỂ DÀNH CỨU MẠNG KHI HẾT ĐƯỜNG (người dùng 23/12/2026 ~04:05, nguyên văn: "nao đánh vs người sẽ vào đường cùng hơn, khi hết đường sẽ khiên, đánh bot thì bot yêu nên khsso").** → Hiểu: đánh người sẽ bị dồn đường cùng nhiều hơn, khi đó mới bật khiên; đánh máy thì máy yếu nên ít cần, dư khiên không phải lỗi. Không thêm cách tiêu khiên mới.
- **MÚA CHỜ: GIỮ LẮC NHANH NHƯ CŨ (người dùng 22/12/2026 ~22:20 chọn B):** không ép chạy 2–3 ô mới đổi hướng; chấp nhận % đi nửa ô thấp hơn. → Đích > 75 % phải bàn lại sau lô: trận giả với đủ luật mới, vẫn lắc nhanh, mới ~57 %.
- **DUYỆT TƯ DUY NỬA Ô để code (người dùng ~22:10–22:20):** `tai_lieu/thiet_ke/tu_duy_nua_o_TONG_HOP.md`; đi + né trước, thả bom + nối sau.
- **ĐINH NẰM SÀN (người dùng 22/12/2026 ~15:20, trả lời sau lô 23, nguyên văn):**
  - "chắc là máy thả đinh, tôi không rõ vì không ở nhà, nhưng sao lại coi là nguy hiểm kỳ vậy, nổ mới coi là nguy hiểm chứ" → Đinh nằm sàn KHÔNG phải vùng nguy; chỉ khi có bom đặt lên (sắp nổ) mới nguy như bom thường. Bỏ thước `dinh_ke` coi trước hàng + cột (agent đo: tia đi qua không làm Đinh nổ, chỉ bom đặt lên mới nổ).
  - "phải tìm cách fix chứ sao lại hụt để sót đinh" → không được để sót Đinh: sửa Đinh lướt cho chắc sau khi đã bấm Đinh (đổi hướng, chọn lối ra trước khi bấm); dọn Đinh sót chỉ là phương án phụ.
  - "mình dùng rada là full trận được rồi mà" → có Radar cả trận: tầm bom máy lấy theo sức thật (Radar), không mặc định 14 khi "không chắc".
- **Sân test né: KHÔNG khiên tay** (người dùng 18/12/2026); khiên tự động / pet / Kim cứu vẫn tính là 1 lần dính dame.
- **LUÔN NHỚ MÌNH CÓ PET THỦY LONG, phải biết TẬN DỤNG** (người dùng 19/12/2026; [PETS.md](../PETS.md)): bị nhốt thì pet cứu 60 % mỗi lần, tối
  đa 2 lần / trận; cứu xong 60 % bật Superman (đo: 12 s, chỉ số 9 / 8 / 10). Áp cho CẢ 2 NÃO:
  - Đếm số lần pet đã cứu trong trận (còn 2 / 1 / 0) và tính vào độ liều.
  - Superman bật = 12 s mạnh nhất: lao vào đánh, đừng né suông; tìm đường / tầm bóng dùng chỉ số mới.
  - Pet chỉ là lưới đỡ (40 % không cứu): không cố ý dính vì trông vào pet.
- **Phòng tập của HLM36: KHOÁ**, không cho người lạ vào (người dùng 19/12/2026).
- **Mỗi lô phải rà: món mang mà dùng = 0 thì nêu ra** (người dùng 19/12/2026 ~11:58; phần nick đánh boss cũng dùng Phi tiêu: CHOT_BOSS.md).
- **KHÔNG ĐƯỢC XỊT ĐINH: đã đặt Đinh thì phải có bom lên nổ** (người dùng 19/12/2026 ~12:00; không phải đi tận dụng Đinh cũ). Canh boss TRƯỚC khi đặt Đinh, đặt xong thả bom ngay,
  đứng yên trong ô khi khiên còn che. Áp cho cả 2 não.
  **Đinh trước bom hay sau bom đều được, tuỳ tình huống, Claude tự phân tích cái nào hiệu quả** (người dùng ~13:05; thay thứ tự cứng khiên → Đinh → bom). Đinh lên ô
  đang có bom: nổ 6 / 9 lần (số 3 / 3 báo trước là thiếu mẫu; 3 ca hụt đều là bom vừa thả ≤ 0,04 s, đứng lệch tâm). Claude chọn: khiên → Đinh → bom là đòn CHÍNH; Đinh lên bom có sẵn chỉ khi gặp dịp.
- **ĐINH KHÔNG ĐƯỢC ĂN DAME VÀO MÌNH** (người dùng 19/12/2026 ~15:05, nói cho HLM36): phải giẫm Đinh kiểu không dính, "đi 1/2 rồi giẫm ở góc, move nhanh là mình không bị dính" (người dùng nhớ, chưa chắc
  100 %). Hiện code LUÔN bật khiên rồi đứng ăn tia. Cách mới "ĐINH LƯỚT": thả bom lên Đinh khi đang chạy ra, lúc nổ thân đã ở nửa ô / góc ô ngoài hộp trúng. Số đo + chỗ phải thử: `mon_chung.md`.
- **CÁI NÀO ĐỒNG BỘ ĐƯỢC THÌ ĐỒNG BỘ HẾT, 2 não chỉ khác TƯ DUY** (người dùng 19/12/2026): không riêng món, cả nối bom, tính địch thoát, chống bị bịt, né, nhặt, farm.
  Gồm cả cách bấm bảng V / Ctrl và cách xếp ô (người dùng nhắc lại ~12:35). **CẤM CHÉP file giữa 2 não**: cần chung thì đặt ở `mon/` rồi cả 2 gọi.
- **CÁCH DÙNG MÓN LÀ PHẦN CHUNG CỦA 2 NÃO** (người dùng 19/12/2026): kinh nghiệm dùng item phải đồng bộ, không train riêng; chỉ khác tư duy (boss: nhanh;
  chuyên nghiệp: cẩn thận). Thiết kế: [mon_chung.md](tai_lieu/thiet_ke/mon_chung.md).
- **KIM PLUS KHÔNG DÙNG ĐƯỢC trong trận: bỏ qua hẳn món này** (người dùng 19/12/2026). Thoát nhốt chỉ tính Kim thường.
- **ĐỒ MANG CỦA HLM36 (người dùng 19/12/2026 ~10:00):** ô **1–6 là chỗ của món QUAN TRỌNG** (bấm gấp trong lúc đánh); **Radar, Khoan để ở bảng V**. Lò xo (bật nhảy)
  quan trọng, PHẢI mang (Khiên Plus: lúc đầu có, ~12:00 bỏ, xem dưới).
  - **Chủ động dùng HẾT mọi món có hiệu quả**: thêm Bóng tàng hình, Keo ("màng nhện", trước bảo không dùng với người, NAY DÙNG; Claude hiểu màng nhện = Keo dính), Bẫy chuột.
  - **Bỏ món vô dụng:** Bình oxy (pet cứu hay không là tính ngay lúc bị nhốt, nằm lâu thêm không ích gì), Thuốc (thuật toán phải không bao giờ nhặt trúng đồ xấu).
  - **Bẫy chuột: phải có 2 THÙNG ĐỐI DIỆN NHAU mới đặt được** (người dùng; Claude còn phải đo lại điều kiện đúng).
  - **Lò xo:** (1) thoát khi bị bịt hết lối, (2) đặt bom rồi nhảy qua chính quả đó để đổi bên.
  - **HLM36 BỎ KHIÊN PLUS** (người dùng 19/12 ~12:00): sau này đánh rank không mang được, nên tập không có nó từ giờ. **Boss thì món nào dùng được cứ dùng.**
  - **Kim để ở bảng V:** bị nhốt thì ô Ctrl TỰ HIỆN Kim, bấm Ctrl là dùng (người dùng). **Khiên đội (đỏ có cánh, 5 s) vào ô số, PHẢI DÙNG** (trước đây code bỏ quên).
  - → 8 ô: 1 Lò xo, 2 Khiên đội, 3 Khiên, 4 Keo, 5 Bóng điều khiển, 6 Đinh, 7 Phi tiêu, 8 Sâm (ô 4 và 8 do Claude chọn). Bảng V: Kim, Radar, Khoan, Bẫy chuột, Bóng tàng hình,
    Vỏ chuối, Kính soi, Khiên tự động.
  - **Khiên: không chia cứng.** Dùng khi HẾT ĐƯỜNG hoặc khi CHỦ ĐỘNG lao vào dame.

## 9. Thiết kế não: NGƯỜI DÙNG DUYỆT (18/12/2026 tối)
Bản duyệt: [tai_lieu/thiet_ke/nao_tong_hop.md](tai_lieu/thiet_ke/nao_tong_hop.md). Trả lời 1A 2A 3A 5A:
- Radar đọc đúng tầm bóng máy thì **bật suốt trận** khi còn Radar (dùng Radar không phải khiên, được dùng ở sân test).
- "Món trong 7 ô" = **7 ô theo đường an toàn đi được thật** (thay bán kính thẳng ở luật cũ 27).
- Hai món cùng ưu tiên: lấy món **tới nhanh hơn, đường rút tốt hơn**.
- Bản đã ổn thì **được đánh liền tới đủ 10 trận** không sửa giữa chừng (vẫn phân tích từng lô 2 trận).
- **KHÔNG ĂN GIAN trận sạch** ("không ăn gian, bạn phải kiểm soát điều này chứ"): trốn một góc, đứng yên, bỏ farm để khỏi
  dính dame thì trận đó KHÔNG tính. Claude tự đo và tự kiểm mỗi trận (thùng phá, bóng đặt, cơ hội đặt an toàn bị bỏ, món
  cần mà không nhặt, thời gian đứng), tự đặt mức sau lô đầu, không hỏi lại người dùng.
- Cho **mua 1000 Radar bằng vàng** cho BLUEE và kéo Radar vào ô đồ mang theo.

## 10. Đang bàn (chưa chốt)
Tư duy trước, làm sau: bàn xong từng câu thì ghi kết quả vào mục trên, xoá khỏi đây.
- (Không còn câu nào treo ở đây. Thiết kế săn boss: CHOT_BOSS.md.)

## 11. HAI NÃO (người dùng 19/12/2026)
**Não chuyên nghiệp: đã thảo luận 3 lượt, bản tư duy v1 coi như DUYỆT (19/12/2026); ĐANG LÀM.** Não săn boss: TẠM HOÃN từ 23/12/2026 ([CHOT_BOSS.md](CHOT_BOSS.md)).
Tư duy người dùng đã nêu + chỗ đang bàn: [tai_lieu/thiet_ke/nao_chuyen_nghiep.md](tai_lieu/thiet_ke/nao_chuyen_nghiep.md).
Chung: cùng phần đọc bộ nhớ, bản đồ nguy hiểm, cửa an toàn; **cần né thì vẫn né**; cả 2 não được dùng BẤT KỲ item nào khi cần.
Khác nhau ở cách gây dame:
- **Não 1: SĂN BOSS (Dark Hero / Super Fighter): tạm hoãn từ 23/12/2026**, điều chốt ở [CHOT_BOSS.md](CHOT_BOSS.md).
- **Não 2: CHUYÊN NGHIỆP (đánh người / máy).** Dame mục tiêu bằng **múa bom**; giữ item cẩn thận, dùng đúng lúc; né bom; quan trọng
  nhất là **tư duy đặt bom liên tục** để tận dụng hết suất bóng.
  **Ưu tiên số 1: quả gốc nào thả ra cũng phải được NỐI SÁT NÚT, hoặc kéo 2–3 quả nối; không đặt ra để đó rồi đặt linh tinh** (người dùng nhắc 2 lần, 19/12/2026; cách làm + số đo: cuối `nao_chuyen_nghiep.md`).
  **NỐI CỰC SÁT** (người dùng nhắc lần 3, ~14:55): quả cuối hiện lúc gốc còn ~0,28–0,35 s (trần thoát không cần khiên ở tốc 10); có khiên / Lò xo thì sát hơn nữa. Trước đó trung vị ~0,47 s, quá sớm.
  **ÁP CHO CẢ NÃO BOSS** (người dùng ~12:20): "boss né những bom đã đặt rồi, nhưng bom sát nút thì nó không phản ứng kịp" → quả nối phải phủ ô địch đang đứng AN TOÀN ngoài vùng quả gốc.
  **Học từ 8 video người pro (người dùng 19/12/2026 ~12:50):** họ KHÔNG đúng 100 %, chỉ tham khảo và học điều mình chưa biết: tư duy, cách dùng item, di chuyển. Phong cách giữ của mình:
  **di chuyển chủ động, tự do hơn họ; timing bom phải hơn họ** vì mình có thông số. Chủ yếu cho não chuyên nghiệp, phần di chuyển + item dùng chung với boss. Phần nào đưa sang boss thì Claude tự quyết (~13:10).
  Cách làm: cắt từng trận → **Codex phân tích 3 trận một lượt, 1 luồng** (người dùng ~17:05, thay 5 trận vì nhanh hết usage) → tổng hợp.
  **Thảo luận slide 38 trận (người dùng 20/12/2026 ~07:00):** KHÔNG học chiêu gắn với một map, rút tư duy chung cho MỌI map. 7 nguyên tắc: nửa ô là nền (train kỹ); Đinh / Phi tiêu / Bóng điều khiển là một loại, chỉ bấm khi TÍNH RA trúng (coi địch chạy tiếp hướng cũ ~0,15 s rồi mới né); nối tự do nhiều tầng, kéo 2–3 quả, nối cả bom địch; dồn địch hết đường là thuật toán chung; đếm giờ khiên 2 bên (địch bật khiên thì giãn, canh nổ lúc khiên hết); địch rơi thú đứng yên và DÍNH NGAY → dame tiếp; Lò xo dùng tự do cả 3, Bẫy chuột rải trước khi hết thùng. Bỏ: nhảy tới bọc, chờ địch tự vào tia, kích chỉ để lùa, ĐK để dành, dí ngay khi địch vừa thoát. Tập: HLM36 đấu **xyztt** 1 đấu 1 phòng khoá, 2 con đấu BÌNH THƯỜNG (không làm chậm bên nào). Thêm ~08:10: bào đồ cứu bằng CẢ bom lẫn 3 món dame, đan xen cho địch không đoán được; giẫm Bẫy chuột như bị dame thường (còn Kim vẫn Kim được); thấy hộp Bóng điều khiển là người giỏi chạy ngay; rank không có khiên tự động, hết giờ là hoà; mặc định không nhặt thú; cứ dùng Bóng tàng hình; map rank có bụi / Đinh vĩnh viễn / tường khác; **làm TOOL phân tích địch** (pet gì, còn gì, bao nhiêu item, tốc); phép đo thiếu thì đo thêm khi đánh rank. Chi tiết: [thao_luan_slide_20261220.md](tai_lieu/thiet_ke/thao_luan_slide_20261220.md). **Chưa đưa vào code, chờ duyệt bản tư duy.**
  **BỎ 2 LUẬT CỦA BƯỚC 3 (người dùng 21/12/2026 ~18:10, nguyên văn): "bỏ luật theo dòng này đi, luật không theo 2 dòng này nữa":** (a) "Kích hụt thì bồi ngay món khác. Không kích chỉ để lùa."; (b) "Bom của địch cũng bắn Phi tiêu vào được." Dòng này THAY mọi chỗ cũ nói ngược lại. Không làm, không đề xuất lại.
  **Phi tiêu: CẤM HẲN ném vào bom địch (người dùng chọn 21/12 ~18:12, hộp chọn "Cấm hẳn vào bom địch"):** chỉ ném vào bom CỦA MÌNH; không rõ chủ quả bom thì coi như của địch, không ném. Chấp nhận Phi tiêu gần như không dùng cho tới khi làm xong "kéo 2–3 quả rồi ném".
  **CÁCH DÙNG BÓNG ĐIỀU KHIỂN (người dùng 21/12 ~19:00, nguyên văn):** "đi nửa ô như bước 2 rồi đặt ra, bước qua ô khác cái là kích nổ luôn. Ví dụ hàng 1 cột 1 nhé: đặt ra rồi move ra hàng 1 cột 2 nổ luôn, move ở nửa ô nên không bị dính dame cùng hàng". → Đặt → lách sang ô kề ở tư thế nửa ô → NỔ NGAY. **Không giữ quả chờ máy quay lại** (bỏ quãng giữ 0,45 s của `kip_cum`). Muốn khỏi hụt thì xét kỹ LÚC ĐẶT (dòng 1 của bước 3), không phải đặt rồi mới chờ.
  **Đinh / kích nổ là bom CỦA MÌNH đặt ra (người dùng ~19:00: "đinh hay kích nổ là bom của mình đặt ra mà, bom địch là sao"):** không chọn chỗ đặt Bóng điều khiển hay Đinh vì có bom địch nằm gần. Cụm để kích = các quả mình kéo ra. Bom địch nổ lây theo là chuyện phụ, không tính vào quyết định (vẫn PHẢI tính vào an toàn của mình).
  **QUY TRÌNH LÀM NÃO PRO v2 (người dùng 20/12/2026 ~08:25):** 7 bước ở [ke_hoach_pro_v2.md](tai_lieu/thiet_ke/ke_hoach_pro_v2.md), làm TỪNG BƯỚC: đề bài → **agent Opus high làm cả tư duy lẫn code** (người dùng đổi lại 21/12/2026 ~17:00, trước đó là Fable 5.2 high) → kiểm bằng trận ghi → 3 trận phòng khoá → **Codex review** → sửa, lặp tới khi ổn → báo số trước / sau → người dùng cho phép mới sang bước kế. **Mỗi lúc 1 việc, không chạy nhiều agent song song** (tốn token, usage không hồi kịp). **Tập và test não pro CHỈ trên 2 nick HLM36 và xyztt; 3 nick cày vàng không liên quan, không dùng bản ghi của chúng để kiểm** (người dùng ~09:10).
- **Nick:** não chuyên nghiệp = **HLM36** (nick săn boss: CHOT_BOSS.md). Mật khẩu để ở `treo/tai_khoan.json`, không ghi vào .md.
