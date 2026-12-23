# Sửa thiết kế đi theo ray HLM36 sau soi vòng 1 · 23/12/2026

Tôi đối chiếu `tai_lieu/thiet_ke/di_theo_ray.md` với chính tệp này ở `541265e`. Lệnh `git diff 12dc93c 541265e -- tai_lieu/thiet_ke/di_theo_ray.md` cho kết quả rỗng. Mốc đọc mã là `thu-di-khe-2` tại `76d4c56`. Tôi dùng phán quyết cuối `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi1.md` để xác định phạm vi.

## Phạm vi

Tôi chỉ sửa văn bản thiết kế và ghi báo cáo này. Các số về trận và ca dựng được dẫn lại từ tài liệu. Tôi không chấm bàn, đo trễ, chạy trận hay sửa thước.

## Thay đổi theo mục

Lệnh `git diff --numstat 541265e -- tai_lieu/thiet_ke/di_theo_ray.md` cho 373 dòng thêm và 154 dòng bỏ. Tệp đi từ 334 lên 553 dòng. Bảng dưới đây đối chiếu theo nội dung. Dòng bên trái thuộc bản cũ. Dòng bên phải thuộc bản đã sửa.

| Mục | Dòng cũ → mới | Thay đổi |
|---|---|---|
| Mở đầu và A | 3–46 → 3–46 | Tôi ghi rõ trạng thái chờ. Trong A chỉ sửa A4–A7. Ví dụ cho người chơi tách lúc đang đi ổn định khỏi lúc vừa rẽ. Ví dụ thả bom đòi có đường thoát. Ca 100307 bắt đầu từ mẫu đang chạy trái. Đích vẫn đổi tự do. |
| B1 | 51–106 → 52–123 | Mỗi bên dọc có nút riêng. Mỗi ca cắt có lối vào, chỗ đổi hướng và lối ra riêng. Tôi giữ nguyên bốn dòng toạ độ. Tôi tách 4,4 px nhập đường khỏi quãng A và B. Đường cụt có hình và hai cách xử lý. Các kết luận về liên thông và ô đặt được phải đo lại. |
| B2 | 107–147 → 124–176 | Tôi thu hẹp chứng minh về giữa ô. Tôi tính lại phần thân đè ô sạch tại G, biên sau trôi, điều kiện trú và lối ra khỏi chữ thập. Phải kiểm tới từng lần đổi ô, đổi dốc và đổi tia. |
| B3 | 148–186 → 177–225 | Mỗi lượt đến giữ cả bên, hướng vào, khe giờ, quyền cắt và giờ bấm. Tôi tách thời gian đi, chờ và thoát. Tuyến cũ phải qua kiểm sống. Đổi sân thì bỏ cả phần tìm dở. |
| B4 | 187–189 → 226–228 | Giữ nguyên việc tạm gác khoá đích. |
| B5–B6 | 190–214 → 229–254 | Chốt hướng từ lần bấm đầu của khúc rẽ hoặc cắt. Phải kiểm trước lúc không còn quay kịp. Tôi tách lần tìm lại tuyến khỏi lần kiểm sống. Quả chen và việc gấp được xét ngay. |
| B7 | 215–250 → 255–366 | Tôi đặt một nơi quyết cả hướng và Space trước đường ô. Tôi liệt kê điều kiện đi, đặt và dùng món. Hai bên kiểm đường trước khi nhận phím. Khi hết tuyến sống, mỗi lần dùng cứu cũ đều tính lỗi. |
| B8–B9 | 251–263 → 367–444 | Mỗi dòng B8 chỉ nơi nhận phần việc và ca gốc để canh. Tôi ghi riêng những gì vẫn phải thử dù bỏ cách lái cũ. B9 quy định một khoá tổng và các khoá theo việc. |
| B10 | 264–296 → 445–491 | Tôi đổi số chính của lần rời vô cớ, giữ trống mức đích và ghi kèm thời gian ngoài đường. Ba số nửa ô có tên riêng. Não ghi từng lần đổi đích, chủ phím và hẹn. Bóng điều khiển được đối chiếu từ lệnh đến kết quả. |
| B11 | 297–307 → 492–513 | Tôi viết cả hai thứ tự đánh lô. Cả hai đều phải thử góc thật trước khi nối não. Mỗi gói có bộ kiểm chung và các ca riêng. |
| B12 và cuối tệp | 308–334 → 514–553 | Tôi cập nhật phần chưa chắc về kéo và cắt. Phụ lục và lịch sử sửa buổi chiều giữ nguyên. Mục “Thay đổi sau soi vòng 1” nằm cuối tệp. |

## Tự kiểm văn bản

- Phần A dài 42 dòng tính từ dòng 5 tới hết dòng trống 46. A1–A3, A8, B4, phụ lục và lịch sử cũ khớp bản gốc. Bốn dòng cắt cũ 81–84 khớp dòng mới 84–87.
- Tôi dùng `git grep -nE '^[[:space:]]*(class|def) |^LAC *=' 76d4c56 -- nao_pro/nao_pro.py nao_pro/di_khe.py nao_pro/duong_nc.py nao_pro/cua_pro.py nao_pro/vong_noi.py nao_pro/nua_o.py nao_pro/mon_danh.py nao/giu_phim.py nao/viec.py nao/cua.py nao/duong.py nao/tam.py mon/di_dung.py` để tra khai báo. Tôi dùng `git show` để đối chiếu dòng gọi, cờ và cấu hình. Cả 55 dòng B8 khớp tên và dòng gốc, kể cả hằng `LAC`. Các dòng dẫn sang `kiem_pro.py` đều có nội dung. Đó là tình huống để dựng lại. Chưa có kết quả chạy ray cho các ca này.
- Tôi kiểm tra các khoảng dòng dẫn theo dạng tệp kèm số dòng. Mã não và bàn tay lấy ở `76d4c56`. Nguồn slide, số đo và báo cáo dùng bản trong thư mục tài liệu hiện tại. Tên `ray.py`, `lai_ray.py`, `duyet_ray`, mã `cuu_cu` và khoá `nua_o.ray` thuộc thiết kế. Tôi không kiểm tra bản triển khai gói 1. Những đường dẫn tạm trong B12 là ghi chép lịch sử của bản cũ.
- Tôi tính lại các giá trị hình học. Với 164 = 480 − 316, hai quãng dọc bằng 164/13 − 7,5 và 164/19 − 7,5. Hai quãng ngang bằng 164/7,5 − 13 và 164/7,5 − 19. Khi thân còn đè hàng bom 6 px, hai diện tích bằng 285 + 13 × 6 = 363 và 195 + 19 × 6 = 309. Quãng ví dụ là 33 + 6 = 39 px. Thời gian đợi ở ca đổi đích bằng 48/333 s + 8,5 ms tới 48/290 s + 28,5 ms.
- Số liệu trận, độ trễ, số lần giao phím và ca dựng đều ghi nguồn hoặc cách lọc trong thiết kế. Riêng 339 và 327 ở B5 lấy từ ca dựng của soi #15. Không dùng hai số này làm kết quả vệt chơi thật. Lệnh `git diff --check 541265e -- tai_lieu/thiet_ke/di_theo_ray.md` không báo lỗi.

## Thay đổi ngoài đề

Không có. Tôi chỉ ghi hai tệp Markdown được yêu cầu. Tôi không sửa thông số, mã, thước, ca cũ, slide hoặc hình. Tôi không đọc cây gói 1 hay tệp thước nháp. Tôi không thêm mức thử bị bác ở #25 hoặc các chỉ số kết quả gợi ý ở #28. Phần sửa thước của #26 và #27 thuộc phiên khác.

## CHỜ SỐ GÓI 1 và CHỜ THỬ GAME THẬT

1. Đo cả hai kiểu trượt và kéo ở bốn ca, theo từng bên. Tách vệt phím khỏi vệt P. Đo giờ mất tiến, điểm bấm đầu, sai số khi lên lại vạch, đỉnh phần thân đè tia và lối huỷ khi bị bịt. Trước gói nối não phải thử góc trong game thật. Ghi rõ ca nào chưa thử được.
2. Kiểm lại bù 1,5 và 2,7 px cùng mốc thử 8 px. Đo cả nhích hụt, nhích quá tay, đổi tốc, trễ phím, rẽ ngay sau thả và trường hợp đích đảo A → B → A.
3. Đo lại liên thông, ô có điểm đặt hợp lệ, giờ tới, số tuyến, số hẹn kịp và chi phí tìm đường. Kiểm nhịp quá 2 ms và việc bỏ kết quả khi sân đổi. Vẽ lại cả hai hình đoạn 2 và 3 theo P.

## CHỜ NGƯỜI DÙNG

- **Thứ tự chạy lô.** Phương án A của Claude chính gộp gói 2 và 3 trước lô thật đầu tiên. Phương án B đánh lô sau gói 2 khi nối còn lái theo cách cũ. Lý do cần chọn là 79/139 lần chuyển sang nối ở ngoài hộp. Riêng việc về tâm từ lệch 17 px mất 51–59 ms trước trễ.
- **Việc buộc vào giữa ô.** Với khoan, đẩy thùng, Lò xo và `ra_kip`, có thể cho phép và đếm riêng đoạn bắt buộc. Cách còn lại tính lỗi nếu ra ngoài bốn lý do.
- **Đường cụt.** Có thể tính đoạn thẳng qua giữa ô là lý do 1 hoặc buộc đổi sang đường bên kia. Hình ở B1 dòng 107–116 phân biệt ca này với bị kẹp thật.
- **Đến gói nối.** Hai câu A8 về suất bom dự trữ và cỡ vòng vẫn để mở. Mức đích cho số ô trên đường mỗi lần rời vô cớ sẽ bàn sau khi có số gói 1.

## Điều còn lo và việc còn dở

- Biên 1 hoặc 4 px nhỏ hơn trôi bất lợi 4,4–5,6 px. Phép tính diện tích không xác nhận được cách game kéo. Ca thật 100307 không bắt đầu bằng chạy dọc trên đường phải C6. Nguồn slide vẫn dùng mốc 42,627. B1 phân biệt nó với mẫu 42,617. Việc sửa slide nằm ngoài phạm vi này.
- **Điểm mới chỉ ghi nhận.** Ở `nao_pro/vong_pro.py:343–350` tại `76d4c56`, sau khi đóng bảng V, vòng ngoài có thể nhả hết rồi giữ lại hướng cũ. Cần kiểm việc này có làm sai dự báo trôi của lệnh đã duyệt hay không. Chưa có bằng chứng gây lỗi. Tôi không đổi thiết kế cho trường hợp này.
- Câu A2 về hai tuyến dài bằng nhau là cách nói ngắn của bản cũ. Nếu thời gian trôi hoặc chờ khác nhau thì phải theo B3 dòng 188. Tôi giữ nguyên A2 theo giới hạn chỉ sửa A4–A7.
- Chưa chạy bàn tay, bàn cảnh, diễn tập, kiểm trễ, trận thật hoặc soi lại độc lập. Chưa có số xác nhận mới. Việc kiểm dài do Claude chính chạy. Phiên này không mở game, gửi phím hay tạo commit.

## Đối chiếu từng phát hiện với bản đã sửa

Các dòng dưới đây tính từ đầu `tai_lieu/thiet_ke/di_theo_ray.md` sau sửa. C là dòng của `CHOT.md`. Dòng ghi “giữ” hoặc “giao riêng” dùng để phân biệt phần đã đạt và việc nằm ngoài phiên sửa văn bản.

| Phát hiện | Mục và dòng | Cách xử lý |
|---|---|---|
| #1 | B1 53–63, 76–89 | Giữ ba vạch, chủ ô, P và bốn bộ toạ độ. |
| #2 | B1 89–97, B2 129–140, B6 248–249, B11 510–512 | Tính biên và nêu hai kiểu kéo. Chờ đo và thử thật trước khi đổi cách bấm. |
| #3 | B11 512, B12 519–521 | Giữ kết luận thiếu vệt bấm trọn. Yêu cầu thử góc thật trước gói nối não. |
| #4 | B1 65–80, 118–122 | Tách hai bên của D và các điểm riêng từng ca. Đo lại liên thông và ô đặt được. |
| #4a | A6 35–37, B1 99–103 | Tách giờ mẫu, giờ nhập vạch và giờ bấm xuống. Tính quãng từ cùng điểm đầu. |
| #5 | B2 125–153 | Giới hạn chứng minh ở D và N. Tính riêng bốn hướng tới vùng sạch ở G. Kiểm mọi mốc đổi dốc và đổi tia. |
| #6 | B3 178–182, B7.3 317 | Dùng đúng sân mỗi nhịp. Giữ xử lý bom chờ, lây, tầm thiếu, khiên, trễ và cấm đặt khi phải bỏ biên mạng. |
| #7 | B7.2 285–295 | Chuyển từng điều kiện duyệt đi sang thân. Giữ kiểm giữa và cuối lệnh, quyền đi qua, dư và lối sau trượt. |
| #8 | B7.2 287–293, B8 387, 431, 436 | Quét mọi phím, kể cả dự phòng, với trôi và bom giả định bịt phía trước. |
| #9 | B7.2 292, B8 375–380, 414, 432–436 | Tính lại từ lúc hết kéo. Không khôi phục lệnh cấm một bên cháy. |
| #10 | B2 155, B7.1 265–269, B7.6 357, B8 398–412, 433 | Giữ hai ngưỡng trú, thử máy áp và quyền ở lại tới khi tia tan dù đường ô rỗng. |
| #11 | B7.3 311–317 | Chỉ thay phép tìm đường thoát. Giữ từng cửa đặt và thử đủ chuỗi lây trên mỗi sân. |
| #11a | B7.4 319–328 | Giữ cửa kích, kích thành đặt, giữ mặt, hai đầu qua ranh và các kiểu Đinh. |
| #12 | B6 253, B8 367–436 | Từng hàm có nơi nhận nghĩa vụ và ca gốc. Phân biệt ca gốc với biến thể phải thêm. |
| #13 | B5 230–236, 244, B11 510 | Chốt ở nhịp muộn nhất còn lái được. Tính lại 153–194 ms cho ca 40 px và đo đích đảo. |
| #14 | B1 97, B5 232–235 | Tính từ lần bấm đầu trước G. Xét mép sân, đường cụt, hai G khuyết, huỷ cắt và giữ cờ qua đổi đích. |
| #15 | B3 222–224, B5 240–242 | Tính giờ quay cuối gồm trễ và phím trôi. Quá ngân sách vẫn phải bỏ tuyến hết an toàn. |
| #16 | B2 129–140, 159–169, B5 240–244, B6 248–251 | Tính biên sau trôi. Nhích hụt hoặc quá tay phải xét nguy ngay. |
| #17 | B2 157, B3 184–193, 222–224 | Lưu từng lượt đến. So giờ thật trước số rẽ. Xử lý khoảng 0,30–0,48 s và bỏ kết quả khi đổi sân. |
| #18 | B7.1 257–267, 277–283 | Đặt nhánh quyết định trước đường ô. Không dùng hướng đã bị bác để thả bom. |
| #19 | B7.1 271–283 | Gom cả nhịp nhẹ và nhánh trả sớm. Duyệt cùng hướng và Space trước ghi. Đổi hướng phải duyệt lại. |
| #20 | B7.1 263–269, B7.5 332–349 | Cứu trên ray, giữ đá, nhảy và cửa chạm. Xác định ai lái khi chưa có việc. |
| #21 | B7.5 332–337, B8 396–399, B9 440–443 | Giao đủ điểm, hạn, bên thả, chủ phím và lý do rời. Không đòi nhả phím để giữ ô. |
| #22 | B7.5 330–349, B7.6 355–357, B11 494–497 | Kiểm bàn giao hai chiều từ trạng thái thật. Giữ bài thoát và bỏ hẹn hỏng. Để mở thứ tự gói. |
| #22a | B5 238, B7.3 317, B7.6 359–361, B11 505 | Xét ngay việc gấp và lối rút của quả chen từ gói 2. Có ca chỉ dư 94 ms. |
| #23 | B1 76–78, 118, B2 173–175, B3 186, 193, B7.3 299–309 | Chỉ miễn đường ra cho đúng quả vừa đặt. Tính lại chữ thập và phân biệt y với y + 4 suốt lúc chốt ô. |
| #24 | B10 446–448, 456–467, B11 503 | Báo cả số lần và tỷ lệ thời gian ngoài đường vô cớ. Đo hai lô bằng cùng thước. |
| #25 | B10 448, 467 | Lấy số ô trên đường mỗi lần rời vô cớ làm chính. Để trống đích cho tới khi bàn sau gói 1. |
| #26 | B10 446, 456–462, B11 503 | Giao riêng phần sửa thước. Văn bản nêu cách đối chiếu theo đoạn và từng G. Chưa xác nhận thước thực hiện đúng. |
| #27 | B10 488–490, B11 505 | Não ghi mỗi lần đổi đích, chủ phím, hẹn, gốc và kết quả. Phần xử lý bản ghi cũ thuộc phiên thước. |
| #28 | B10 450, 463, 471–473 | Chỉ tách tên và mẫu số của phần giờ dòng 0, phần px có đường và phần mọi px. |
| #29 | B10 478–480, 486 | Tách lệnh Bóng điều khiển, ô hiện, lây và ích. Không dùng nền 0 trúng làm sàn. |
| #30 | B9 443, B11 492–512 | Một khoá tổng, các khoá con theo việc. Mỗi gói chạy đủ bộ kiểm và so tắt với nền 12dc93c. |
| C72 | B7.1 257–283, B7.5 330–349 | Mọi nhánh tự lái phải qua một nơi chốt phím trong pha đánh. |
| C74 | B1 105–116, B7.5 348–351, B10 456–460 | Tách hai quyết định chờ người dùng. Chưa thêm lý do rời đường. |
| C75 | A4 23–25, B2 140–155, B7.1 265–269, B10 488 | Tia không cho phép về tâm. Chỉ dùng cứu cũ sau khi hết tuyến sống. Ghi mã và tính lỗi từng lần. |
| C76 | A5 27–29, B3 189–190, B6 252, B7.3 299–309 | Thả trên đường và tính tổng thời gian chờ theo hẹn. |
| C80 | A8 43–45, B7.6 363–365, B11 507, 512 | Nêu cách làm khi chưa có gốc, hết suất và hết nối. Chờ chọn suất dự trữ và cỡ vòng. |
| C81 | B3 195–197, B11 504, 510 | Gói 1 phải vẽ lại hình đoạn 2 và 3 theo P. |
| C82 | B2 157, B6 247–251 | Nhắm đúng vạch và sửa lệch kéo dài khi an toàn. |
| C84 | A7 40–41, B5 230–244, B10 488–490 | Không khoá đích. Ghi lúc đổi, lúc chốt và đường quay lại sau G. |
| C87 | B1 80–97, B3 188, B5 232–235, B10 461–462 | Giữ cách A khi bằng giờ. Cấm hai lần cắt liền. Tính riêng lỗi quá một ô. |
| C89 | B7.6 363–365, B10 490, B11 507 | Khi không có vòng, tìm đoạn đi tiếp. Đo cả lúc chạy lặp trong hai ô. |

<!-- DU -->
