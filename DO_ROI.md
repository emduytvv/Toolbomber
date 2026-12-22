# Đồ rơi từ thùng · Sặc Nước Online

**Nhặt (17/12, NGUOI_DUNG_CHOT 47–50): Ultra, Kim, Quỷ đỏ ưu tiên số 1 (sau né); Bóng, Nước, Giày ngang nhau đến MAX 9 / 8 / 10; Kính soi chỉ tiện đường; món đã đầy = sàn, không là đích.** Theo [luật người chơi](train/tai_lieu/TU_DUY_CHOI.md), soi ngay đầu trận nếu có Kính, nhớ món và ô đến khi thùng vỡ. [Kiểm cả đường lấy và đường rút](train/tai_lieu/nghien_cuu/boom_online_chien_thuat.md#2-farm-nhanh-đầu-trận). Món đã MAX trên đường = sàn (đi qua được, không vòng; `DAY_LA_SAN`, 17/12). **Cấm** đi vào hoặc trượt qua thú cưỡi, món HẠI / CHƯA RÕ và mọi món khác chưa có mẫu, kể cả đồ có ích. Giữ cấm khi bị che, đợi thấy sàn sạch.

Đấu trường, Thuyền chiến 15 · bản 2.9.6 · ảnh ngày 15/12/2026. **34 mục tra cứu** gồm cả hình chưa biết tên và món ở bản khác. Chưa có danh sách đầy đủ riêng cho màn này.

| Mức | Căn cứ cho từng dòng |
|---|---|
| **A** · 19 | Đã thấy hình hoặc có mô tả trong Sặc Nước. Chưa chắc từng món rơi từ thùng ở màn 15. Dấu **?** chỉ tên phỏng đoán. Tác dụng ghi **PC** chỉ theo [bản khác][PC]. |
| **B** · 14 | Chỉ có trong [tổng hợp web Boom Online / Crazy Arcade][PC]. Tùy màn, có món thả xuống sân hoặc bắt để cưỡi. Chưa xác nhận rơi từ thùng ở Sặc Nước. |
| **C** · 1 | Phỏng đoán, chưa xác định được hình riêng hay tác dụng. |

## Ba món nhặt và chỉ số tối đa

| Món | Hình trên sàn | Tác dụng | Loại | Bot | Mức · nguồn | Mẫu trong [train/mau/](train/mau/) · sàn / soi |
|---|---|---|---|---|---|---|
| **Bóng** (Bom, Bubble) | Cầu xanh dương có mắt, núm nhỏ | Tăng số bóng đặt cùng lúc | Tốt | Nhặt từ 2 đến **9** | A · [ô (1,7)][ba] | [do_bom.png](train/mau/do_bom.png) / [soi_bom.png](train/mau/soi_bom.png) |
| **Nước** (Bình nước, Fluid) | Bình xanh đáy loe, nút nâu | Tăng Sức nước, tia dài hơn | Tốt | Nhặt từ 2 đến **8** | A · [ô (2,6)][ba] | [do_nuoc.png](train/mau/do_nuoc.png) / [soi_nuoc.png](train/mau/soi_nuoc.png) |
| **Giày** (Giày trượt, Roller) | Giày đỏ cam, cổ trắng, có bánh | Tăng Tốc độ | Tốt | Nhặt từ 6 đến **10** | A · [ô (14,4)][ba] | [do_giay.png](train/mau/do_giay.png) / [soi_giay.png](train/mau/soi_giay.png) |

[Siêu Lucy](CHARACTERS.md) khởi đầu **2 / 2 / 6**. Nếu mỗi món cộng 1 nấc như bản PC và không mất chỉ số, cần tối đa **7 / 6 / 4** món. [Nhân sâm][VP] đưa lên **10 / 9 / 10** trong 15 giây, trần cứng 10. Chưa đo riêng mức tăng sau từng lần nhặt, số ô tia hay tốc độ mỗi nấc ([thiết kế giả lập, B2/C3/D2/F5][GL]).

## Món khác và hình chưa rõ tên

Tên theo hình nếu chưa xác nhận. Cột **Mẫu** chỉ tính mẫu nhận đồ trên sàn hoặc trong thùng. Các liên kết ảnh mở đúng khung ghi, ô tính từ 0 theo (cột, hàng).

| Món | Hình / màu | Tác dụng | Loại | Bot | Mức · nguồn | Mẫu |
|---|---|---|---|---|---|---|
| Găng (Glove) | Găng đỏ, cổ trắng, trông như tim | PC · Ném bóng đi xa | Tốt | Cấm | A · [ô (2,8)][gang], [§6][roi] | Chưa |
| Kính soi (rơi trên sàn = "xe xanh trắng") | Ống nhòm xanh trắng; rơi ra là hộp trắng có 3 đèn xanh, quai cong | Thấy đồ trong hộp 12 giây. Nhặt xong ô Ctrl hiện Kính ×1 | Tốt | **Chỉ lấy TIỆN ĐƯỜNG** (NGUOI_DUNG_CHOT 49; `NHAT_KINH_DUONG`: nằm trên / sát đường đang đi, tốn thêm <= 2 bước; nhặt xong mở lại máy Kính qua bảng V, chưa thử thật) | A · [trước][ktr] → [sau][ksa], [mô tả][VP] | [do_kinh.png](train/mau/do_kinh.png) (46x40, lệch (-3, -20)) / [soi_kinh.png](train/mau/soi_kinh.png). Đo 17/12: bắt 124/124 (do_roi thật), 0 nhầm; GHI_CHU "Nhặt Kim + Kính tiện đường" |
| Kim (rơi trên sàn = "quạt xanh") | Ghim xanh nhỏ trong túi; rơi ra là chổi lông xanh dương cán bạc nhọn (xác nhận bằng HUD ô 4 ×1 → ×2, HLM36 16/12) | Dùng khi bị nhốt để thoát ngay | Tốt | **Nhặt, ưu tiên như Ultra (NGUOI_DUNG_CHOT 49)** tới khi số Kim HUD ô 4 không tăng nữa (= trần, 2 hoặc 3, chưa rõ) | A · [mô tả][VP], [người chơi báo có rơi][CC] | [do_kim.png](train/mau/do_kim.png) (40x40, lệch (0, -18)) / [soi_kim.png](train/mau/soi_kim.png). Đo 17/12: bắt 46/46, 0 nhầm (ô khác <= 0,79, thật >= 0,91); `NHAT_KIM` |
| Phi tiêu đỏ | Cặp mũi nhọn, đuôi đỏ vàng | Nếu là Phi tiêu thường, ném trúng bóng làm nổ ngay | Tốt nếu đúng | Cấm | A · [soi (0,11)][soi], [sàn][do], [mô tả][VP] | Chưa |
| Mặt quỷ tím (Quỷ tím cười) | Mặt tím có sừng, mắt sáng, miệng cười | PC · Đảo hướng hoặc tự đặt bóng liên tục. Thuốc giải được lời nguyền | Hại | Cấm | A · [ô (0,6)][ba], [Thuốc][VP] | Chưa |
| Mặt quỷ xanh lá | Mặt có sừng, xanh lá, mắt đỏ | PC · Làm rơi ngẫu nhiên một món đã nhặt, có thể mất nấc | Hại | Cấm | A · [ô (14,6)][ba] | Chưa |
| Nhím tím đầu lâu (Ultra Balloon) | Cầu tím có gai, sọ trắng ở giữa | Ultra tăng ngay Sức nước đến trần (người dùng xác nhận 17/12, NGUOI_DUNG_CHOT 47) | Tốt | **Nhặt, ưu tiên số 1** | A · [ảnh hai hình tím][tim], [PC][PC] | [do_ultra.png](train/mau/do_ultra.png) (sàn, 38x45 px, lệch (0, -24)) / [soi_ultra.png](train/mau/soi_ultra.png) (thùng qua Kính). Đo 17/12: bắt 242/244, 0 nhầm trên 8,5 nghìn ô món khác (Quỷ tím cao nhất 0,46, Ultra thật >= 0,70); chi tiết GHI_CHU "Nhặt Ultra" |
| Ma trắng (Ghost?) | Dáng áo choàng trắng, mặt đen | PC · Ma tạm ẩn trước địch, đồng đội thấy mờ | Tốt nếu đúng | Cấm | A · [ô (12,1)][la] | Chưa |
| Đồng xu bạc | Đĩa tròn bạc xoay, có dấu hỏi | Chưa rõ | Lạ | Cấm | A · [ô (6,8)][tui] | Chưa |
| Túi xanh | Túi xanh ngọc, dây cam | Chưa rõ | Lạ | Cấm | A · [ô (3,2)][tui] | Chưa |
| Túi tím | Túi đỏ tím, dây trắng | Chưa rõ | Lạ | Cấm | A · [ô (7,8)][tui] | Chưa |
| Cọc cam | Dáng nón nghiêng, đầu đỏ, thân vàng cam | Chưa rõ | Lạ | Cấm | A · [ô (11,4)][la], [§2.4][TK2] | Chưa |
| Quạt xanh | = **KIM rơi** (xem dòng Kim; người dùng xác nhận 17/12 "mình chỉ mang được 1 kim nhưng nhặt thì cầm được max 2 hay 3") | Như Kim | Tốt | **Nhặt, ưu tiên như Ultra** | A · [ghi nhận][CC], [ảnh cần hỏi][quat] | do_kim.png |
| Nhẫn? | Chưa rõ màu, chưa tách được hình | Chưa rõ, có thể trùng món khác | Lạ | Cấm | C · ví dụ nhóm `la` trong [mon.py][soima] | Chưa |

## Thú cưỡi và phương tiện

| Món | Hình / màu | Tác dụng | Loại | Bot | Mức · nguồn | Mẫu |
|---|---|---|---|---|---|---|
| Rùa | Xanh lá, bụng vàng, lộ mai khi cưỡi | Chậm hoặc nhanh. Cá hộp đổi chậm thành nhanh | Thú cưỡi | Cấm | A · [rơi][tim] → [cưỡi][rua], [Cá hộp][VP] | Chưa |
| Đĩa bay (Phi thuyền) | Đĩa bạc, vòm xanh, đèn đỏ | Có lượt chỉ ~1,76 ô/s, trúng tia rơi khỏi đĩa. Cờ lê sửa loại hỏng. PC · Qua khối mềm, không nhặt đồ | Thú cưỡi | Cấm | A · [rơi][gang], [trúng][dia] → [đi bộ][bo], [D3/D8][GL], [Cờ lê][VP] | Chưa |
| Cú | Chim nâu, mắt lớn, mỏ vàng | PC · Tốc trung bình | Thú cưỡi | Cấm | A · [trên sàn][cu] → [máy cưỡi][cuoi] | Chưa |
| Bạch tuộc | Bạch tuộc, chưa rõ màu | Vùng biển, có loại nhanh và chậm | Thú cưỡi | Cấm | B · [PC][PC] | Chưa |
| Xe mỏ | Xe chạy ray, chưa rõ màu | Nhanh trên ray, chậm ngoài ray | Thú cưỡi | Cấm | B · [PC][PC] | Chưa |
| Xe tăng | Xe tăng, chưa rõ màu | Màn Camp, phóng bóng theo hướng xe tới vật cản | Thú cưỡi | Cấm | B · [PC][PC] | Chưa |
| Xe đua (Kart) | Xe đua, chưa rõ màu | Chạy nhanh trên đường đua, hết xăng thì chậm | Thú cưỡi | Cấm | B · [PC][PC] | Chưa |
| Xô gà | Hình xô gà, chưa rõ màu | Phi thuyền nhanh ở màn KFC | Thú cưỡi | Cấm | B · [PC][PC] | Chưa |
| Cá mập | Cá mập, chưa rõ màu | Màn Aqua, bắt bằng bóng để cưỡi và phóng bóng | Thú cưỡi | Cấm | B · [PC][PC] | Chưa |

## Món khác chỉ có trong tài liệu Boom Online

| Món | Hình / màu | Tác dụng theo bản PC | Loại | Bot | Mức · nguồn | Mẫu |
|---|---|---|---|---|---|---|
| Giày đá (Shoes) | Giày, chưa rõ màu | Đá bóng đã đặt sang vị trí khác | Tốt | Cấm | B · [PC][PC] | Chưa |
| Giày trượt băng | Chưa rõ hình cụ thể | Chạy tối đa ở màn băng | Tốt | Cấm | B · [PC][PC] | Chưa |
| Quỷ đỏ | Quỷ màu đỏ | Chạy tối đa (Tốc lên trần, người dùng xác nhận 17/12) và đá được bóng | Tốt | **Nhặt, ưu tiên như Ultra (NGUOI_DUNG_CHOT 49)**; Giày đã trần (10) thì bỏ; `NHAT_QUY_DO`. Chưa làm luật đá bóng | B · [PC][PC] | [do_quydo.png](train/mau/do_quydo.png) (44x42, lệch (-2, -20)) / [soi_quydo.png](train/mau/soi_quydo.png). Đo 17/12: bắt 15/15, 0 nhầm với Quỷ tím (cao nhất 0,73) / Quỷ xanh lá; ngưỡng 0,85 |
| Siêu nhân (Superman) | Chưa rõ hình rơi | Tạm đạt trần chỉ số | Tốt | Cấm | B · [PC][PC] | Chưa |
| Cải trang | Chưa rõ | Tạm mang màu đội đối phương | Tốt | Cấm | B · [PC][PC] | Chưa |
| Quỷ vàng | Quỷ màu vàng | Hạ tốc địch xuống 1 khi đấu máy bản Hàn | Tốt | Cấm | B · [PC][PC] | Chưa |
| Đi lùi (Moonwalk) | Chưa rõ | Đi giật lùi, có thể lùi khi xe tăng phóng bóng | Tùy tình huống | Cấm | B · [PC][PC] | Chưa |
| Mạng nhện | Chưa rõ màu | Chưa rõ, chỉ được liệt kê ở Patrit 14 | Lạ | Cấm | B · [PC, KR11][PC] | Chưa |

> **Mỗi map rơi kiểu đồ khác nhau** (người dùng 17/12/2026, NGUOI_DUNG_CHOT 50): có map có Quỷ đỏ, có map không. Bảng THEO MAP: mục "Đồ rơi theo map" dưới đây; số còn lại trong file là của tc15.

## Đồ rơi theo map

Đo 17/12/2026 (bản 2.9.6 / 2.9.9 / 3.0.0, cửa sổ 800x632): quét `do_roi` thật (mẫu Bóng / Nước / Giày / Ultra / Kim / Kính / Quỷ đỏ) trên kho `du_lieu/ghi`: Thuyền chiến 15 = 536 lượt × 12 khung ngẫu nhiên, Xứ Kẹo 6 = 9 lượt × 1/4 khung, Giải đấu 10 và Xứ Kẹo 3 = 1 lượt mỗi map. Số = lượt có món / số lượt (chặn dưới: món rơi hiếm hoặc bị nhặt sớm thì dễ sót). Chi tiết, cách chạy lại: `train/GHI_CHU.md` mục "Nhặt Kim + Kính tiện đường + Quỷ đỏ + món đầy".

| Map | lượt | Bóng | Nước | Giày | Ultra | Kim | Quỷ đỏ | Kính |
|---|---|---|---|---|---|---|---|---|
| Thuyền chiến 15 | 536 | 513 | 508 | 464 | 360 (67 %) | 230 (43 %) | 49 (9 %) | 152 (28 %) |
| Xứ Kẹo 6 | 9 | 9 | 9 | 7 | 2 | **0** | 2 | **0** |
| Giải đấu 10 (1 lượt) | 1 | có | có | có | có | 0 | có | 0 |
| Xứ Kẹo 3 (1 lượt) | 1 | có | có | có | 0 | 0 | 0 | 0 |

Kim và Kính chỉ thấy ở Thuyền chiến 15 (Xứ Kẹo 6 mới 9 lượt: chưa đủ để kết luận "không rơi"). Quỷ đỏ thấy ở 3 map. Bot ghi dòng log `thay_mon <loại> [ô]` lần ĐẦU thấy mỗi loại món mỗi trận để học thêm bảng này; chưa chặn mẫu theo map (đo 0 nhầm ở cả 2 map). 5 ứng viên thùng vỡ ở Xứ Kẹo 6 không khớp mẫu nào (điểm 0,42–0,57): có thể có món lạ riêng map này, cần quét thêm.

## Tỷ lệ rơi đã biết

[Đếm tay 8 vụ nổ, 16 khối vỡ][roi] trong **một trận** BLUEE lúc 21:48:05. Tính theo khối, chỉ đếm món mới thấy trên sàn. Giày còn trong thùng khi soi chưa tính.

| Quan sát | Số khối | Tỷ lệ |
|---|---:|---:|
| Thấy đồ bất kỳ | 6/16 | 37,5% |
| Trong nhóm khối vàng | 5/12 | 41,7% |
| Trong nhóm thùng gỗ chữ X | 1/4 | 25% |
| Được phép nhặt | 2/16, đều là Bóng | 12,5% |
| Găng đỏ và đĩa bay | Mỗi loại 2/16 | Mỗi loại 12,5% |
| Nước và Giày | Mỗi loại 0/16 | 0% trong mẫu |

Mẫu nhỏ, có thể sót món bị che, nhặt ngay hoặc bị tia sau phá. Chưa suy ra xác suất toàn màn hay loại thùng tốt hơn. [Bản làm lại haolam][Ruby] đặt **35% rỗng** theo luật riêng, không dùng để tính cho Sặc Nước.

## Dễ nhầm khi nhận ảnh

| Nhìn thấy | Cách phân biệt |
|---|---|
| [Hai kiểu tím cùng khung][tim] | Sọ trắng trên quả gai ở (14,1) là **Ultra** (nhặt, ưu tiên số 1, NGUOI_DUNG_CHOT 47). Hai mặt cười có sừng ở (14,8) và (14,9) là **Quỷ tím**: tránh. Phân biệt cho máy: Ultra là cầu tròn có gai, sọ trắng + vòng vàng ở giữa (mẫu do_ultra.png); Quỷ tím là mặt người có hai sừng, mắt xanh sáng, không gai tròn. Bot không nhầm: Quỷ tím khớp mẫu Ultra tối đa 0,46 (ngưỡng nhặt 0,70). |
| [Bóng có mắt, bóng tròn nhạt và khối xanh có núm][bong] | Chỉ hình có mắt là món nhặt. Hai hình kia là bóng đã đặt. Đồ rơi thường nổi trên bóng đổ elip, xem [§1.6][TK] và [§3.2][TK1]. |
| [Phi tiêu đỏ][do], [hình xanh cán nhọn][quat] | Chưa đủ căn cứ gán hình đỏ cho Kim hoặc Đinh, hay khẳng định hình xanh là Kim. Phi tiêu tốc độ ở chế độ Hải Cẩu cũng chưa xác nhận tại đây. |
| Hình nhỏ trên thùng và món nổi trên sàn | [Kính lúc 5,03 s][soi] báo Bóng (3,12), [21,75 s][roiB] đã rơi đúng ô. Giày soi đỏ từng bị nhận nhầm là máy. Nhớ ô đến lúc vỡ rồi kiểm lại. |
| Đồ trong túi, thanh cá nhân và huy hiệu S | [Túi đồ](TUI_DO.md), `train/mau/vp_*.png`, `v_kinh_soi.png` và `huy_hieu_superman.png` không chứng minh có mẫu đồ rơi. Huy hiệu S còn xuất hiện khi được cứu. |

## CÒN THIẾU

**Chưa đủ.** Chỉ 3/34 mục có mẫu riêng. [nhin_hud.py · do_roi][san] tìm ba món trên sàn bằng `do_*.png` kèm mặt nạ [Bóng](train/mau/do_bom_m.png), [Nước](train/mau/do_nuoc_m.png), [Giày](train/mau/do_giay_m.png). [mon.py · doc_soi][soima] dùng `soi_*.png`, gom hình ngoài ba mẫu phát hiện được qua Kính vào `la`. **31 mục ghi “Chưa” đều thiếu mẫu**. Bộ nhận diện sàn vẫn có thể bỏ lọt món cấm trên đường đi.

**Độ bắt ba món trên sàn (đo 17/12/2026, kho 283 lượt 15–16/12, game 2.9.9, ảnh 800×632):** ngưỡng chung 0,8 bắt Bóng 98 %, Giày 99 % (xét đúng ô món; nhãn quét hay lệch 1 hàng), nhưng **Nước chỉ 34 %** (bình nhấp nhô, điểm khớp trung vị ~0,77). Ngưỡng riêng Nước **0,7**: bắt 97 %, 0 nhầm trên 5,6 nghìn ô món khác / không phải món. Đang dùng khi `NHAT_UU_TIEN` bật (`DO_NGUONG_NUOC`, train/GHI_CHU.md mục "Farm chủ động + nhặt (17/12)").

| Cần xác nhận | Cách bổ sung |
|---|---|
| Nhẫn, quạt, cọc, hai túi, xu bạc, ma trắng, đầu lâu, mặt quỷ, Kim và phi tiêu | Cắt riêng hình soi và hình sàn từ [ảnh ghi](train/du_lieu/ghi/), giữ tên trận, giây và ô. Ghép các góc nhìn, hỏi người dùng tên, tác dụng và hình nào trùng nhau. |
| Toàn bộ nhóm B và nguồn rơi của từng món | Tìm chuỗi thùng nguyên → vỡ → món nổi cùng ô. Ghi riêng màn, loại khối, ô bị che, người lấy hoặc tia phá. |
| Tác dụng và tỷ lệ thực | So số bóng đồng thời, tầm tia đơn và tốc đi thẳng trước/sau nhặt. Chỉ cộng một lần khi chân đi qua, món mất trên hai ảnh rõ và loại được tia hoặc người khác lấy. Mở rộng đếm qua nhiều trận. |

[VP]: ITEMS.md
[CC]: CO_CHE.md
[PC]: train/tai_lieu/nghien_cuu/boom_online_co_che.md
[roi]: train/tai_lieu/nghien_cuu/boom_online_luat_sau.md#6-đồ-rơi-từ-thùng
[Ruby]: train/tai_lieu/nghien_cuu/repo_boom_online_haolam.md
[GL]: train/gia_lap/THIET_KE.md
[TK]: train/tai_lieu/thiet_ke/20261215_claude.md
[TK1]: train/tai_lieu/thiet_ke/20261215_codex_1.md
[TK2]: train/tai_lieu/thiet_ke/20261215_codex_2.md
[soima]: train/nhan_dien/mon.py
[san]: train/nhan_dien/nhin_hud.py
[ba]: train/du_lieu/ghi/20261215_214545_hlm36_tap_boss/0014.83.png
[gang]: train/du_lieu/ghi/20261215_214805_bluee_tap_boss/0010.28.png
[ktr]: train/du_lieu/ghi/20261215_214545_bluee_tap_boss/0050.26.png
[ksa]: train/du_lieu/ghi/20261215_214545_bluee_tap_boss/0050.71.png
[soi]: train/du_lieu/ghi/20261215_214805_bluee_tap_boss/0005.03.png
[do]: train/du_lieu/ghi/20261215_214805_bluee_tap_boss/0026.00.png
[tim]: train/du_lieu/ghi/20261215_205602_bluee_tap_boss/0030.00.jpg
[la]: train/du_lieu/ghi/20261215_214805_bluee_tap_boss/0029.92.png
[tui]: train/du_lieu/ghi/20261215_205602_bluee_tap_boss/0057.09.png
[quat]: train/du_lieu/ghi/20261215_205602_bluee_tap_boss/0061.03.png
[rua]: train/du_lieu/ghi/20261215_205602_bluee_tap_boss/0032.91.jpg
[dia]: train/du_lieu/ghi/20261215_214805_hlm36_tap_boss/0037.68.png
[bo]: train/du_lieu/ghi/20261215_214805_hlm36_tap_boss/0039.57.png
[cu]: train/du_lieu/ghi/20261215_205602_bluee_tap_boss/0024.92.jpg
[cuoi]: train/du_lieu/ghi/20261215_205602_bluee_tap_boss/0027.92.jpg
[bong]: train/du_lieu/ghi/20261215_214805_bluee_tap_boss/0022.78.png
[roiB]: train/du_lieu/ghi/20261215_214805_bluee_tap_boss/0021.75.png

## Kết quả quét kho ảnh 16/12/2026 (agent nhận diện món)

Quét 283 lượt `tap_boss`: 28 loại vật thể sau khi thùng vỡ, kèm ảnh mẫu trong `train/du_lieu/mon_chua_ro/` (`danh_sach.md`, `loai/<tên>/mau_goc.png`). Khớp hình với bảng trên (tên CHƯA được người dùng xác nhận): Găng đỏ, Phi tiêu đỏ, Mặt quỷ tím, Mặt quỷ xanh lá, Nhím tím đầu lâu, Ma trắng, Đồng xu bạc, Túi xanh, Túi tím, Cọc cam, Quạt xanh, Rùa, Đĩa bay đều có hình trên sàn.
Mới (bảng chưa có): mặt quỷ ĐỎ, túi ĐỎ tươi dây vàng, phương tiện trắng-xanh lam (chưa rõ). Không thấy Kính soi / Kim / Nhẫn / Đinh / Radar / Phi tiêu xanh nằm yên sau khi vỡ. Chi tiết, cách chạy lại: `train/GHI_CHU.md` mục "Quét món rơi + đọc số HUD".
