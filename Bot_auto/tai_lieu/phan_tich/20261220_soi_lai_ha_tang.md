# Kiểm lại hạ tầng ngày 20/12/2026
Chỉ đọc mã và bản ghi. Lệnh nặng qua `do_dac/nang.sh` từng lượt. Hệ thống từ chối hạ ưu tiên nice. Không thử trên game. Giây tính từ đầu trận, # là ID bóng, ô đếm từ 0.
Trong `cham/`, B = bang_diem.py, K = kiem_bang_diem.py, Q = quy_tac.json, S = sach_mang.py. Trong `nao_pro/`, A = an_toan.py, P = dieu_phong.py, H = phong_khoa.py, L = danh_lo.py, C = choi_lo.py, F = phong_lo.py, V = vong_pro.py tại 2ea29e0. Log nằm trong `do_dac/ban_ghi/`.

## A · Đối chiếu mục 4
| Số | Kết quả | Ca tính và loại |
|---|---|---|
| Bộ thử | ĐẠT hồi quy | K chạy 110/110. K:87–145 ghi cứng giờ, ID, tổng kỳ vọng. K:32–45,82–86 dùng lại hình học hoặc vết của B nên chưa độc lập. Tôi tự đọc gzip từng dòng, đối chiếu bóng, ô, cờ và túi theo `do_dac/ghi.py:15–21`. |
| Nhốt máy | ĐẠT | 060749 #80 (4,9) mất 34,618 → 0335 (12,9) nhốt 34,818, tia chồng 348 px². Loại #24 máy (3,0) → 0133 (5,0) lúc 16,210. B:402–413,609–614 chỉ lấy riêng mình. **10 × 60 / 157,312 = 3,81/phút**. |
| Mình dính | ĐẠT trên mẫu | 091251 #4 mất 5,958, tự động 6,050 trừ 6,058. Sau #8 gia hạn 9,267 trừ 11,908. Cộng 3 nhốt = 5. 060749 Khiên tay 27,811 không tính. Tái lập công thức cũ, khớp tổng 17/17 trận. |
| Giữ nguyên công thức | CHƯA | `dat_lo.py:53–64,77–83` lấy nhốt + max(lượt bật đã lọc, túi tự động giảm). B:260–269,346–365,592–593 ghép từng lượt, thêm loại đôi, đổi cửa sổ. Giả bật 1,0 s, trừ tự động thường 1,1 s, nhốt 1,3 s thì cũ 2, mới 1. Không nhốt, trừ muộn 5,0 s thì cũ 1, mới 2. |
| Bào máy | ĐẠT | 060749 #136 (9,8) nổ 66,764, tính khiên 0754 (9,11) bật 66,600, tia 66,892. 060434 #199 máy (14,6) nổ 102,726, loại cả hai khiên khỏi bom mình. |
| Gốc nối | ĐẠT | 060749 #57 (2,3) và #66 (2,10) mất 26,701, có nối. #72 (6,8) mất riêng 31,960, loại. 19/72 (B:190–214,490–527). |
| Sát | ĐẠT | 060749 #133 cùng #129, 63,267→63,591, tính. #66 từ 26,277, loại. 5/19. 232748 #108 lệch (0,1)→(0,2), 52,610→53,052 cùng #105, nối nhưng không sát. Đúng 17/27. |
| Phủ mới | ĐẠT | 060749 #133 phủ (13,6), #74 lúc 29,743 không phủ. 12/19 cuối, 12/24 mọi quả. 060434 #178 lúc 92,003 trùng vùng cũ. 232748 #102 lúc 48,701 tính ở mọi quả, 10/34 đúng ô, 11/35 gồm #108. Phủ lúc hiện, chưa chứng minh trúng. |
| Đinh | ĐẠT | 060434 đặt 37,63, #76/#78 mất 37,689, nhốt (10,7), tính một món, chủ chưa rõ. 29,14 chỉ #57 nổ, #61 còn, không ích. 232748 #54/#55 không nhận khiên 25,000 có #59. |
| Phi tiêu | ĐẠT | 060434 ném 102,47 kích #199, hai khiên 102,602/102,636 tính một món. 114,95 nhắm #225 mất 115,203, trượt. |
| Bóng điều khiển | ĐẠT | 232748 #66 nhốt 28,642 rồi khiên 28,675, một món. #101 không nhận khiên 48,884 có #102. 060434 kích 32,87, #67–70 và #72 mất 33,051, trượt. |
| Khiên tay | ĐẠT | 060749 trừ 27,819, #64/#70 lúc 28,018 cùng (5,11), chỉ 480 px². 091251 bấm 5,958 chỉ trừ tự động. Tự tính từ byte tia 060749 lúc 20,177 và 20,231 đúng 177 và 391,5 px² (B:71–85,297–303). |
| Khiên đội | ĐẠT | 060434 bật 29,069, đỡ #57 lúc 29,201, trừ 29,326. 091251 bấm 49,30 sau #111, không trừ. |
| Kim | ĐẠT | 091251 sau #92 nhốt 44,375, thoát 46,300 trừ 46,483. Lần hai trừ 50,183 thoát 50,209. Sau #113/#114 nhốt 51,950 hết Kim, đã tính gục ở mẫu cuối 54,084. |
| Lò xo | ĐẠT | 232433 #308 hiện 165,126 trừ 165,275, qua 2 s. 091251 #74, hai lệnh 32,633/33,733 chỉ trừ 33,651. Trong năm trận cũ, ca âm bốn món cứu là không tiêu thêm hoặc không cứu, chưa đủ mẫu thật tiêu mà phí. |
| Trùng công | ĐẠT phần ích | 17 trận, 185 lượt tiêu thuộc nhóm đo được. Không có ích >100% hay cùng (giây, máy, loại cờ) nhận hai đòn. B:330–343,475–487,535–544 tính ích một lần mỗi lượt. B:466–469 chưa phân xử nhiều đòn cùng nhận một lần tự dính. |

## B · Luật kết luận
| Ý | Kết quả | Bằng chứng |
|---|---|---|
| 1–3. Điều kiện giữ | ĐẠT | Q:10–27, B:741–775,790–828. Chỉ nhốt do bom mình/phút. Mỗi lô 3 cặp sạch, mỗi bên ≥10 lần khi xét. Tổng dính không tăng, tổng lần / tổng phút tăng ≥15%, hơn ≥2/3 cặp. Hết đường BN chưa đo, không lấy tự khai (B:595). |
| 4. Còn lại | CHƯA | Q:20–21, B:752–754 và K:161 còn BỎ nếu dính tăng ở hai cặp. Thử chênh +1,+1,−2 và 20→25 lần/phút từng cặp vẫn BỎ. Đúng ý “xấu lặp lại” ở báo cáo trước, trái yêu cầu lần này. |
| Giữ nhầm | ĐẠT phép thử | Rút có hoàn lại từ 060434, 060749, 232748, hai bên cùng phân bố. Xét đủ 3⁶ thứ tự. GIỮ 134/729 (18,4%) với 7/10/7 lần nhốt. Tự tính lại trùng kết quả B. Dùng số cũ 7/11/11 với luật mới là 146/729 (20,0%), luật cũ 235/729 (32,2%). Mẫu nhỏ, không phải xác suất thật. |

## C · An toàn vòng 2a
| Chốt cũ | Kết quả | Bằng chứng và đường còn hở |
|---|---|---|
| 1. Nick, kênh, PID | ĐẠT lúc gắn | A:20,32–44,86–96 và P:76–78 cố định hồ sơ, buộc đúng một PID kể cả nhập tay. Chỉ so đuôi đường dẫn. Chưa kiểm lại nếu có game khác mở sau đó. |
| 2. Từng lần gửi | CHƯA | P:49–84 kiểm tên, kênh, màn trước bấm và F5. Cờ dừng chỉ xét trước lúc chờ đọc. Chuột vẫn nhận cả màn 2 lẫn 3, bỏ qua hộp. Sau kiểm sảnh, `do_dac/phong_do.py:71–72` còn gọi về sảnh. Mất phiên có thể tự đăng nhập ngoài cổng qua `../cap/phong.py:249–250,221`. |
| 3. Bản cũ | ĐẠT cho hai lô | L:62–66, C:43–45,62–69 chạy cùng trình, mất phòng trả 8, không gọi dựng của não cũ. C:15–20,89–90 ưu tiên đường nạp bản đông. Nếu bản sau có A hoặc P riêng sẽ che bản chung. |
| 4. Dọn đúng chủ | CHƯA | P:173 từ chối bảng có sẵn nhưng L:151, F:39 vẫn truyền `mo_bang=True`. P:207 có thể đóng bảng 7 của người. P:209–211 so mã phòng khi rời, nhưng H:95–97 vẫn bấm rời nếu đọc phòng ra None. |
| 5. Khoá, máy, bản đồ | CHƯA | H:49–53,77–92 đòi tăng ≥36 điểm và còn tích. P:135–167 kiểm khoá, người, 4 máy, cấp và bản đồ đúng cỡ. Thiếu chủ thì đoán theo người đầu. P:176 không so mã với H:94. Sau C:62, chọn nhân vật rồi thử F5 tới 6 lần mà không kiểm lại phòng (`do_dac/phong_do.py:89–92`, P:66–69). |
| 6. TERM, sót phòng | CHƯA | L:54–58,130–153 và P:181–215 có chờ, xác nhận sảnh, trả lỗi. Ngắt sau Xác nhận trước H:94 có thể thiếu mã, P:210 để lại cả phòng mở. P:206 có thể báo xong trước khi phòng hiện muộn. Con treo ở L:68–73 thì chưa tới hạn chờ L:142. |
| 7. Người cầm | CHƯA | L:106,150 và P:218–236 chỉ thấy chuyển cửa sổ mỗi 0,5 s lúc dựng/dọn. F:37 tắt trước dọn. Bỏ lọt đã ở trước, lúc chọn nhân vật và cùng hướng (V:140–155). H:84 gọi `do_dac/phim.py:49–54` nhả cả bốn hướng ngoài cổng dù chỉ gõ số. |
| 8. Bảng V | CHƯA | C:35 tắt tự đóng bảng người. C:49–55,78 huỷ quá muộn, sau `nao/choi.py:209–215` đóng phím. Luồng `mon/bang_v.py:111–122` còn gửi V/Ctrl, `do_dac/phim.py:25–29` có thể mở lại luồng gửi. Quá 1,5 s chỉ ghi log. |
| 9. Khoá mồ côi | ĐẠT | A:100–119, L:64–66,78–83, F:23, V:212 dùng flock, con giữ chung mô tả tệp. Khi đóng hết, PID cũ trong tệp không chặn. |
| 10. Việc nặng | ĐẠT đường chuẩn | `do_dac/nang.sh:11–14`, `do_dac/khoa_chung.py:6–13` lấy khoá chia sẻ. Thực tế đợi từ 16:43:05 tới hết lô 9. A:103–106,115 vẫn tin biến môi trường, cần kiểm đúng tệp của FD thừa kế. |
| 11. Lag | CHƯA | L:118–125 dừng sau trận đầu bẩn hoặc hai gục, bù đúng bên tối đa hai. Không ngắt giữa trận. S:32–50 nuốt lỗi, thiếu gói/đứt cuối vẫn lọt. C:102–106 chạy riêng nhiều trận bỏ kiểm. L mất chốt nhốt ≥2 của V:231, cũng không dừng khi C:71–74 báo người thật. |
| Kiểm máy | ĐẠT có giới hạn | `truoc_tran.py:33–55,59–80` chặn ps rỗng, mất ping. Một IP bất kỳ vẫn có thể được chọn. Tải <18, ping <100 ms là ngưỡng điều phối. 10 gói thì p95 là cực đại. Lô 8 tải tới 14,4 vẫn sạch. |
| Thực địa | ĐẠT phần có log | `lo8.log:69–84,91–95` chạy lại đúng nick/kênh, ô nhập 0→44. Dòng 103/117/131/145/159/173 đều R344 khoá, 4 máy Cực khó, Thuyền Chiến 15. Dòng 180–181 về sảnh, hộp 0. Không có nhật ký từng lần gửi. |
| Đảo và dấu | ĐẠT | L:99,101,111,168 đảo cả thử khô và lịch thật. Không đổi kiểm máy, khoá, bù hay dọn. Giữ nhãn riêng và lấy `dau_ban` từ KQ_TRAN.ban (C:67,105). B:790–828,873 đọc đúng, trả cặp theo cũ/mới. |
| Chốt lỗi con | CHƯA | C:108 trả 7 khi cổng con khoá. L:116,131,149 vẫn dọn bằng cổng cha riêng. Nếu lỗi đọc thoáng qua đã hết, cha vẫn có thể bấm sau lệnh dừng của con. |

## D · Chấm lô thật
| Lô | Kết quả | Kiểm độc lập |
|---|---|---|
| 8 · số | ĐẠT có giới hạn | Đã chạy `--lo do_dac/ban_ghi/lo_lo8.json --tung-tran`. Sạch 6/6. Cũ→mới gục 0→0, máy chết 9→3, dính 1→0. 161448 lúc 77,717 khiên bật, 77,926 túi tự động 2→1. Nhốt riêng cũ 6/8/5, mới 6/5/7. |
| 8 · dấu | CHƯA | JSON gốc trả 2 vì cây làm việc thiếu dấu. Ghép riêng trong RAM đúng tên tệp, mã 0, lịch và dòng đầu trận với KQ_TRAN `lo8.log:108,122,136,150,164,178` sau lần khởi động lại. Cũ be1344bc, mới bee6fff4. Khớp tự tính từ Git d6f8b83 và 2ea29e0 theo V:23. Chấm lại mã 2, 2,111→2,000/phút (−5,27%), hơn 1/3. |
| 8 · nguồn, đồ | CHƯA | B:216–220,380–416 suy chạm và chủ tia. Nối và món đánh còn cần lệnh. 161135 lúc 26,741 túi chỉ có 5 khoá, B:260–269,605 in r,d,k,c thành món. 160821 lúc 35,951 Kim 2→1 rồi 38,392 về 2, không nhốt. Chỉ xác nhận giảm túi. 160154 Khiên trừ 84,394. Tự đo 237 mẫu khi bật, cao nhất 147 <316 px² lúc 87,046. Đúng ca tiêu mà phí. |
| 9 · đảo | ĐẠT | `lo9.log:35–113` mới trước, sáu sạch, R156, dọn ok. Chạy `--lo do_dac/ban_ghi/lo_lo9.json` có in **KẾT LUẬN · CHƯA KẾT LUẬN**, mã 2. Cũ 11/5/6, mới 6/4/8. Dính 1→0, nhốt 22/8,18 → 18/8,67 phút, 2,690→2,076 (−22,82%), hơn 1/3. Đúng luật. |
| Gộp 8+9 | CHƯA đủ điều kiện | Đã có `--lo A --lo B` (B:831–850,884–892,928). Cùng cũ nhưng hai bản mới khác dấu bee6fff4 ≠ c93cf7ee (tính lại từ 074e5fa). Thử phục hồi dấu 8 trong RAM vẫn bị chặn đúng. Không sửa nhãn. Muốn 6 cặp cần lô cũ đi trước cùng hai bản lô 9. |

## Việc còn phải sửa
- **P0 trước khi bấm** · Chỉ cho dựng từ sảnh sạch. Bỏ tự đăng nhập. Ghi quyền sở hữu bảng và mã phòng ngay khi tạo. Trước mỗi lần thử lại, kiểm đúng hộp, phòng, người và cờ dừng sau khi đọc. Giả mất phiên, đổi phòng, TERM lúc xác nhận trễ. Không bấm nhầm và không báo dọn xong sớm.
- **P0** · Truyền lỗi khoá cổng của con sang cha trước dọn (L:116,131,149). Canh quyền suốt lô, chỉ nhả phím đã giữ. Huỷ và chờ V trước đóng phím. Thử đổi quyền giữa phím V và Ctrl, con treo, TERM lần hai. Phải im phím và báo lỗi khi chưa xác nhận.
- **P0** · Khôi phục dừng nhốt ≥2, người lạ, bản ghi thiếu. Chặn đường chơi nhiều trận bỏ kiểm. Thử 091251 đầu lô và tệp cụt. Không mở lượt kế.
- **P1 trước khi chốt** · Giữ công thức dính cũ, tách số mới. Thêm hai ca biên ở A. Bỏ nhánh BỎ nếu theo đúng đề. L:100–102,132 phải lưu cả cờ bỏ kiểm và mã kết thúc thật. B:780–787 đang coi thiếu là thành công.
- **P1** · Lọc khoá túi lạ, báo mẫu thiếu. Ghim hạ tầng nạp từ cây chuẩn. Lưu dấu ngay trong bản ghi (`nao/choi.py:191`), đối chiếu nhật ký. `cham/tom_kiem.py:35–41,60–66` đã xét đủ hạt nhưng vẫn lọt tệp thừa lỗi nếu đã đủ, hoặc 1/2 ca kiểm cảnh. Thử thiếu riêng ca B.

**Kết luận · CHƯA dùng bảng điểm để chốt giữ hay bỏ bản ở lô 8. Dùng được để đối chiếu số liệu theo giới hạn ở D.**
<!-- DU -->
