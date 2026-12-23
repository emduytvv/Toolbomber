# Soi ghép ray HLM36 vòng 2 · fd7c165 → e98663b · 23/12/2026
Đường dẫn từ Bot_auto. T1/T2/T3 = 192420/202908/212222. Bản mới chỉ đặt RAY_BAT=1. Nối theo giờ trên ray vẫn tắt.
## 1. Kiểm lại vòng 1
34. #7 HẾT ca cũ | nao_pro/ray_nao.py:422–444 | GỢI Ý. Dựng (317,254), tia 98, giữ xuống 28,5 ms, bom 112 hiện sau 16,7 ms. Trong 45 ms chồng cực đại 330,32→247,70 px², đổi trái như nền. Ca (310,260) giảm 305,30→222,69. Giữ kiểm vệt thật ở X7.
35. #9a HẾT ca cũ | nao_pro/ray_nao.py:126–129,432–451 | GỢI Ý. Ô 97 cấm qua, y=260, x=272…279, cháy sau 0,6 s. Cửa duyệt phải 8/8→0/8 như nền. Khoá có qua và giu. Thêm ca qua=False bị bác rồi vào vòng dự phòng gọi lại với True ở dòng 491.
36. #4 CÒN | nao_pro/ray_nao.py:168–178,218, nao_pro/nao_pro.py:222–229 | VỪA. Ép quét nhẹ hỏng rồi chạm ô 96/95/80. Ghi sai chủ 3/3→0/3. Đổi thành ô 111 thì cả hai chọn xuống. Vẫn ghi ray, không xoá tuyến dù lái cũ chốt. Ghi chủ tại nhánh trả quyết định. Xoá cả trạng thái tạm khi tính lại đủ.
