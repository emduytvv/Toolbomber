# Đinh lướt trên mạng nhanh → ĐINH GÓC · 23/12/2026 · agent Opus (worktree)

Đề: `tai_lieu/de_bai/agent_dinh_mang_nhanh.md`. Nhánh `dinh-mang-nhanh`, gốc bot-auto e6c5e71. Công tắc mới `mon.luot_goc` (BẬT). Tắt = bản gốc.
Script đo tạm (tự viết, CHƯA THẨM ĐỊNH): `/private/tmp/claude-501/s/072625228524/scratchpad/nhanh/` (`luoi.py` lưới, `dt3.py` + `hang5.sh` + `gop5.py` diễn tập, `so_mang.py` + `o_bom.py` độ trễ, `nguong316.py` ngưỡng dính, `bon_ca.py` 4 ca thật).

## 1. Số nền (`cham/do_luot.py`, chạy lại khớp đề)
| | Cú lướt | Space → tia: sớm / giữa / muộn (ms) | Dính |
|---|---|---|---|
| Máy cũ, 12 trận (rtt giữa 37 ms) | 12 | 40 / 66 / 96 | 0 |
| Máy mới, 9 trận (rtt giữa 11 ms) | 18 | 21 / 37 / 75 | 4 |

Số trên là giờ mẫu ĐẦU TIÊN thấy tia. Tính cả mẫu cuối chưa thấy tia thì có cú nổ thật chỉ ~10–20 ms sau Space.

## 2. Vì sao không chỉ đổi "giờ nổ sớm nhất theo mạng"
Lướt cũ bấm Space LÚC ĐANG CHẠY: phải đủ xa để lúc nổ đã ra khỏi tia, lại phải đủ gần để bom còn rơi vào ô Đinh. Với giờ nổ ~19 ms, tốc 320, lệch xuống 13,5 px thì khoảng bấm được chỉ còn ~1,2 px (cũ 6,3 px), mà mỗi khung thân đi 2,7 px: gần như không bấm được, hoặc bấm là liều.

**Cách mới, ĐINH GÓC: ĐỨNG YÊN ở góc dưới ô Đinh rồi mới bấm Đinh + Space.** (đúng ý người dùng 19/12: "đi 1/2 rồi giẫm ở góc")
- Tâm thân còn trong ô (lệch ngang ≤ 19,5, lệch xuống ≤ 15,8) nên bom rơi trúng Đinh. Đo có sẵn ở đầu `nao_pro/nua_o.py`: đứng yên lệch xuống tới 15,8 (664 lần) và lệch ngang 15–19,5 (24 lần) đều giữ ô.
- Phần thân ngoài tia (dx − 4)(dy − 1) ≥ 172 (dính khi ≤ 164): nổ sớm hay muộn đều không dính, KHÔNG phụ thuộc mạng. Vì vậy không cần đọc rtt.
- Kiểm ngưỡng 316 px² trên bản ghi 20–23/12: 86 lần thân chồng tia 230–310 px² (phần lớn rất ngắn), 0 dính; ca dính nhỏ nhất 319 px² (chính là 013827).

Các bước: tới góc gần hơn → đứng yên 20 ms → Đinh → Đinh hiện thì Space ngay (không chạy) → đứng tới khi thấy nổ → chạy ra như cũ. Hết hẳn "lỡ cửa sổ" và "Space lúc phím vừa đảo" (mục 4 của đề), vì chỉ bấm khi thân đứng yên và không giữ phím.

## 3. Sửa
| File : chỗ | Làm gì |
|---|---|
| `mon/don_no.py` : `GOC`, `o_goc`, `_ve_goc`, `_nhip_goc`, `diem_luot`, `xet_luot`, `luot_ra` | Đinh góc. `Dinh.goc` mặc định None = lướt cũ, não boss không đổi. Lối ra bị bom / bẫy chặn sau Space thì đứng yên ở góc đợi tia tan. |
| `nao_pro/cua_pro.py : duyet_goc` | Cửa duyệt: đường tới góc, đứng đợi, đứng lúc nổ, chạy ra sớm hoặc muộn, còn đường sống. Giờ nổ sớm nhất 12 ms (`mon.dinh_som_nhat`), dùng cho nổ lây. |
| `nao_pro/mon_danh.py` : `xoa`, `_duyet_luot`, `mo_luot`, `canh_luot` | Nối công tắc. Hỏi P cho 0,35 s sau (cũ 0,25). Trước khi bấm Đinh xét lại chính lối đang nhắm (soi 22/12 #6a). |
| `nao_pro/nao_pro.py : _nhip_luot` (1 dòng) | Chờ địch tới 0,4 s (cũ 0,25) vì đi tới góc lâu hơn; chưa tốn Đinh. |

## 4. Kết quả
**Lưới 1.500 ca mỗi ô**, giờ nổ + giờ Đinh hiện + nhịp mẫu rút từ bản ghi, game 120 khung / giây:
| | Nổ đúng | Dính | Hao Đinh | Bỏ, chưa tốn Đinh | Mở → Space (giữa) |
|---|---|---|---|---|---|
| Máy mới, lướt cũ | 904 | **100** | 26 | 470 | 239 ms |
| Máy mới, Đinh góc | 1.329 | **0** | 0 | 171 | 332 ms |
| Máy cũ, lướt cũ | 956 | 0 | 35 | 509 | 267 ms |
| Máy cũ, Đinh góc | 1.367 | 0 | 0 | 133 | 363 ms |
| Mạng xấu hơn đo (nổ sớm × 0,6, phím trễ tới 26 ms), lướt cũ | 624 | 264 | 77 | 535 | 272 ms |
| Mạng xấu hơn đo, Đinh góc | 969 | **0** | 2 | 529 | 472 ms |

Lưới nhẹ hơn thực tế: lướt cũ dính 10 % số cú nổ, trận thật 4 / 18.

**Diễn tập cả não, 10 cặp hạt × 60 s:**
| | Máy mới: cũ | Máy mới: góc | Máy cũ: cũ | Máy cũ: góc |
|---|---|---|---|---|
| Dính / hết đường | 1 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Đinh bấm | 22 | 27 | 25 | 25 |
| Bỏ sau khi bấm Đinh (sót) | 0 | 0 | 0 | 0 |
| Bóng điều khiển · Phi tiêu | 24 · 2 | 23 · 1 | 25 · 2 | 25 · 0 |
| Tổng giờ trong đòn lướt | 22 s | 24 s | 21 s | 30 s |

**Bàn tay** 334 ĐẠT, 0 SAI (10 ca mới, `kiem_dinh_mang_nhanh`). 4 ca đầu dựng từ 4 cú dính thật; mỗi ca chạy lướt cũ trên cùng giờ mẫu phải DÍNH và Đinh góc phải nổ đúng mà không dính. Giờ nổ trong ca chọn trong khoảng bản ghi cho phép (mẫu cuối chưa nổ → mẫu đầu thấy nổ).
Bộ kiểm boss, `kiem_mon`, `kiem_luot`: đạt hết.
**Tắt công tắc = bản gốc**: diễn tập hạt 1004 + 1012 (mạng máy mới) giống hệt e6c5e71, chỉ khác thứ tự in.

## 5. Các số khác giả định mạng chậm (ms, tính từ lúc phím gửi đi; sớm nhất / giữa / muộn nhất)
| Việc | Code giả định | Máy cũ | Máy mới | Kết luận |
|---|---|---|---|---|
| Đinh lướt: Space → nổ | sớm nhất 35 | 40 / 66 / 96 | 21 / 37 / 75 | **NGUY HIỂM → đã sửa** |
| Space → bom hiện | `tre_hien` 90 | 38 / 68 / 133 | 20 / 45 / 99 | Hiện sớm hơn → quả nối dư thêm ~25 ms (`hien_min`, `hien_truoc`): an toàn |
| Bom hiện → tự nổ | `no_sau_min` 2.800 | giữa 2.970 | giữa 2.969 | Không phụ thuộc mạng |
| Kíp: phím đặt → hiện | 80 | 47 / 69 / 94 | 19 / 43 / 68 | An toàn |
| Kíp: Space kích → nổ | 60–200 | 100 / 157 / 193 | 121 / 169 / 222 | Không nhanh lên. Muộn nhất quá mốc 200 một chút: mình đã ra khỏi tia từ mốc 60 nên không nguy; P có thể hơi cao |
| Phi tiêu → nổ | cách 5 ô: 210–475, 6 ô: 244–530 | 3 cú, trong khoảng | 289 (5 ô), 351 (6 ô) | Trong khoảng; chỉ 2 cú, mẫu quá nhỏ |
| Phím Đinh → Đinh hiện | 80 | 47 / 67 / 145 | 22 / 43 / 73 | An toàn. `dinh_no` 160 thành dài hơn thật: P tính hơi muộn, không nguy |
| Phím khiên → khiên bật | 80 | 45 / 71 / 89 | 17 / 33 / 271 (1 lần) | An toàn |
| `trung.tre.dinh_som` | 40 | 40 | ~12–21 | Chỉ dùng xét khiên ĐỊCH hết chưa: có thể phí 1 cú sát lúc khiên địch hết. Chỉ ghi |
| `cu.tre_chuan` | 45 | 37 | 11 | Mạng tăng 11 → 45 ms chưa bị coi là trễ. Chỉ ghi |

Chỉ Đinh lướt sai theo hướng nguy hiểm.

## 6. Còn lo
1. **Chưa đánh trận thật.** Chưa có cú Đinh góc thật nào; lô tới đếm riêng dính, trúng.
2. **Chậm hơn ~95 ms từ lúc mở tới Space.** Đinh trúng 12 / 12 ở lô 25 có thể tụt vì địch kịp đi. Trong diễn tập 31 / 66 lần mở là bỏ vì địch đi mất (chưa tốn Đinh).
3. **Tốc cao khó vào góc hơn**: mỗi khung đi 2,7 px mà vùng góc chỉ rộng ~2–3 px. Lưới: tốc 6–7,7 bỏ ~2–3 %, tốc 8,65 bỏ ~9 %, tốc 9,6–10 bỏ ~19–24 %. Bỏ trước khi tốn Đinh.
4. **Biên góc mỏng**: chừa 8 px² so với ngưỡng 316. Vị trí đọc từ bộ nhớ và thân đứng yên nên không có sai số chạy, nhưng nếu game đổi hộp trúng thì phải đo lại.
5. **Địch đặt bom ngay ô bên ĐÚNG lúc mình vừa Space**: quả đó nổ lây, tia của nó có thể trúng góc. Trước Space thì cửa đã chặn; sau Space thì không làm gì được (lướt cũ cũng vậy).
