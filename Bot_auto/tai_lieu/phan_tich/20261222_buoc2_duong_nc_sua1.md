# Đường move nâng cao – sửa vòng 1
Mốc 4f72369. Chỉ xử lý các mục được giao. Không đổi sat_tia, co_vong hoặc dx.

## Trước khi sửa
Chạy riêng Canh.chay(giây, dai=5, vet=True) trên 060749. Vết tính thêm bằng nua_o.chong, chưa thẩm định. Số ô dưới đây là chỉ số trong code.
- Cảnh 62. So với tắt dung, đổi phím đầu tiên lúc 62,8756. Đang chạy phải, thân vừa tới ô 101, x=440,4 y=266,0, lớp đứng chờ lắc lên thay vì đi tiếp. Tia 115 đang cháy. Diện tích chồng lúc 62,8692 / 62,8756 / 62,8861 / 62,8944 là 90,26 / 78,15 / 66,03 / 34,29 px². Không dính lúc đó. Đổi đường đi và vị trí thả, về sau #138 xuất hiện ở 146 khi đang rút. Hết đường lúc 66,386 ở (457,3, 362,5). Tại 66,645 / 66,653 / 66,661 / 66,668, x=459,7, y=377,0 / 379,4 / 377,0 / 379,4. Chồng tia thật 0 / 0 / 0 / 480 px² khi #138 và quả ở 148 nổ.
- Cảnh 152. So với tắt sat_tia, nhánh dọc tiếp tục căn trái thay vì lên lúc 154,1291, đường 43 → 42 → 57. Tại 154,118 / 154,129 / 154,137 / 154,146, y=132, x=551,0 / 548,6 / 546,2 / 543,8 và chồng thật đều 0. Thước cũ chỉ xét đích x=523, bỏ trôi về cột có tia. Sang việc chạm 72 từ 154,208, lớp làn không chạy nữa. Tại 156,263 / 156,269 / 156,277 / 156,288 kẹt ở (502,8, 181,0), chồng 0 / 0 / 0 / 479,39 px² khi #274 nổ. Tắt riêng dung vẫn dính.
- Cả hai là rẽ nhánh sớm rồi gặp tia khác. Không quy cú dính cuối cho riêng trôi phím. Không sửa việc chạm.

## Cách sửa
- `nao_pro/duong_nc.py` thêm `_vet_lan`, `_o_quet`, `_moc`. `lan_doc`, `lan_ngang`, `diem_dung` thử thân thật, độ trôi theo phím cũ, quãng căn tới đích, quãng phanh và dải giữ. Thử các đầu mút và chỗ mép thân cắt ranh bằng `nua_o.dinh`, gồm sai số và tổng trên mọi ô. Vẫn gom lịch như cũ nên có thể bác dư.
- `thoat_doc` giữ phép thử San.doan. Chia toàn quãng dọc tại các giờ tia đến và tắt, kiểm vị trí thân có thể ở trong từng khoảng. Khi đảo dọc, tính cả thời gian chạy bù. Đi ổn định không cộng trôi ngang.
- `nao_pro/nao_pro.py`, `_huong_nc` truyền phím cũ, hỏi `di_dung.truot` và `diem_truot` lúc đổi hướng. Khi lắc, đòi ô trên, dưới và chéo phía lệch mở. Khi đi, xét ô trước và dải bên tới cuối quãng. Nếu bom mới bịt ô và hướng mặc định gây trượt thì ưu tiên về tâm. Tốc mới đổi hoặc mẫu dài thì chưa vào đường cột. Giữ được làn dọc ổn định.
- `_rut_chac` đưa lối giữ vì dư thấp qua cùng phép thử máy thả ngay. `quyet` xoá cờ tren_duong cả trước nhịp nhẹ. Giữ nguyên duyet_dat.
- `nao_pro/thong_so_pro.json` chỉ thêm `nua_o.dnc.tre_p95=0.0285` s, cùng mặc định trong duong_nc. Tương đương 9,12 px ở 320 px/s theo p95 của 942 lần rẽ. Vẫn dùng trung vị cho điều khiển căn. Không đổi ngưỡng thước.
- `nao_pro/kiem_pro.py` chỉ thêm 12 ca trong kiem_chen và kiem_duong_nc. Gồm cả hai hàng lệch 220 ms chồng 159,3 + 159,3 = 318,6 px² và máy giả ở 116 khi đề xuất mới dư 76 ms dưới mốc 98 ms. Bản sửa đổi lối ngay sang 85 thay vì đi 115 qua 116 một nhịp.

## Tự kiểm
Chạy từ Bot_auto. PY là ~/SacNuocAutoClick/.venv/bin/python. D là /private/tmp/hlmlan.4wSgUMfz. Script tạm tự viết chưa thẩm định.
- `do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ban-tay` từ 201 ca cũ đạt lên 213/213, mã 0. Chạy riêng, không chạy song song lệnh nặng khác. Đã chạy lại sau khi siết ca hai hàng qua hướng cuối.
- `do_dac/nang.sh "$PY" -I "$D/tay_lan_hlm.py" TAG`, dùng cùng bộ ca. TAG cu (4f72369) đạt 20/32, sai đúng 12 ca mới. TAG moi đạt 32/32.
- `do_dac/nang.sh "$PY" -I "$D/dem_lan_hlm.py" TAG`, phát 192205 hạt 20261221, đồng hồ 100 cố định, so hướng, Space, việc, đích, lý do bác. TAG nen (7525d45) và cu (4f72369 tắt) trùng 14.707 nhịp, SHA256 đầu 9559f47504022e. TAG moi tắt khác 60 nhịp từ chỉ số 7851, đầu b44b2e155c3869. TAG phuchoi khôi phục riêng _rut_chac cũ trong bộ nhớ khác 0 nhịp. Cờ nhịp nhẹ không tạo khác biệt khi tắt.
- `PYTHONHASHSEED=0 do_dac/nang.sh "$PY" -I "$D/vet_hlm_lan.py" TAG` gọi đúng hai cảnh. TAG cu/sua. Đối chứng thêm TAG cusach với DOI='{"nua_o.dnc.sat_tia":false}' và cudung với DOI='{"nua_o.dnc.dung":false}' trên bản cũ. `do_dac/nang.sh "$PY" -I "$D/phan_lan_hlm.py" sua cu 152 154.117 154.150` đọc vết theo từng nhịp.

| 060749 từ giây | Dính | Hết đường | Nhịp đi hết | Thân lúc bản cũ dính, sau sửa | Chồng lớn nhất trước → sau |
|---|---:|---:|---:|---|---:|
| 62 | 1 → 0 | 1 → 0 | 562 → 603 | (372,87, 307,04) 0 px² | 480 → 160,63 px² |
| 152 | 1 → 0 | 0 → 0 | 516 → 603 | (505,20, 142,41) 61,52 px² | 479,39 → 127,09 px² |

Bản sửa khác bản cũ lần đầu ở 62,4782 s (372,9 và 302,2 px) và 154,1291 s (548,6 và 132 px). Cả hai chuyển lên thay vì tiếp tục căn ngang. Đích lệch 17 px chỉ chồng 195 px² lên một cột. Biên phanh khi căn về cột có tia ở tốc tương ứng 259,8 và 299,7 px/s cho tới 306,1 và 323,1 px², đều qua mốc bác 256. Đây là biên dự phòng, không phải số dính lúc rẽ.
- `do_dac/nang.sh "$PY" nao_pro/vong_pro.py --xem do_dac/ban_ghi/20261221_192205_pro.jsonl.gz` thoát 0, p50/p99 2,85/6,35 ms khi chạy song song.
- `do_dac/nang.sh "$PY" -I "$D/gia_lan_hlm.py" TAG 30 HAT bat` dùng thu_tran.py của bàn giao, chỉ thêm chọn thư mục mã. Hai bàn, hạt 7 và 8. Mỗi bản 14.460 nhịp × 8,3 ms. Mọi lượt dính 0, hết đường 0.

| Bản | Nhịp trên đường | Giây | Tỉ lệ chung | Khi dọc | Khi ngang |
|---|---:|---:|---:|---:|---:|
| nen 7525d45 | 2.475 | 20,54 | 17,12% | 0,91% | 31,12% |
| cu 4f72369 | 3.474 | 28,83 | 24,02% | 17,51% | 29,68% |
| sua | 3.655 | 30,34 | 25,28% | 19,11% | 29,45% |

## Giới hạn
Thời gian đi làn không sụt trên bộ nhỏ này. Chưa đủ kết luận tăng thật. Trận giả không va chạm, không mô phỏng trễ phím thật. P95 không bao hết đuôi trễ. Chưa có đo trượt khi lắc trong game. Vẫn có thể bỏ làn dư do gom nhiều đợt tia.
Đã xong sáu việc. Không thay đổi ngoài đề, không sửa ca cũ. Để người điều phối chạy bộ lọc đầy đủ. Không chạy diễn tập, trễ hoặc trận thật. Không commit.
<!-- DU -->
