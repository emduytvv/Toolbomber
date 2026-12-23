# Sửa thước "đi theo ray" lượt 3 (lượt cuối) · 23/12/2026

**Số chính ra đúng như người soi tính: lô 26 = 24,5 %, lô 27 = 45,3 %, bot ray chạy thử = 74,5 % trung bình 5 hạt.** Tự kiểm 113 / 113 đúng.

- Chỉ sửa `do_dac/thu_nua_o/di_ray/do_ray_nhap.py`, `PHIEN_BAN = "ray-nhap-20261223-sua3"`, mã Git của tệp `73af0fcf6e2e83f99067ca9713393efb57115234`. Trước: commit 6db5960. Chưa commit, chưa chép vào `cham/`.
- Chạy lại: `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python do_dac/thu_nua_o/di_ray/do_ray_nhap.py` (từ `Bot_auto/`).

## Bảng trước / sau
"Trước" của số chính = cùng công thức mới nhưng dải cũ còn khe trên kẻ cột (bản 6db5960 chưa có dòng này).

| | Lô 26 | Lô 27 | Bot ray, 5 hạt: trung bình (khoảng) |
|---|---:|---:|---:|
| **% thời gian trên đường nâng cao** | 23,7 → **24,5** | 43,3 → **45,3** | 71,7 → **74,5** (72,6–77,3) |
| Được phép rời, % giờ | 7,5 | 4,5 | 4,4 (4,0–5,1) |
| Chặn gian: % giờ ở liền một ô > 0,3 s | 23,5 | 17,5 | 10,8 (9,5–13,0) |
| Chặn gian: số ô khác nhau mỗi 10 s, mức giữa | 37 | 41 | 42,3 (40,5–44,5) |
| Chạy song song, lệch dưới 3 px, % giờ | 8,1 | 12,5 | 10,4 (8,9–11,2) |
| Chạy song song, lệch 3–6 px, % giờ | 7,6 | 7,0 | 3,4 (3,1–4,2) |
| Phụ: ô trên đường / lần rời không lý do | 1,579 → 1,611 | 2,844 → 2,921 | 14,3 (12,7–15,2) |
| Phụ: % giờ ngoài đường không lý do | 64,6 → 63,9 | 43,4 → 42,1 | 12,0 |

- Hai số chặn gian không đổi so với bản trước. Từng trận, số chính: 040054 24,1 · 040409 22,6 · 040723 25,1 · 041037 26,6 · 095952 46,7 · 100307 43,6 · 100621 45,8.
- **Bot ray là chạy thử, chưa nối, chưa nhặt, chưa dùng món.** Từng hạt 1–5: 77,3 · 73,9 · 74,4 · 72,6 · 74,5. Dữ liệu `ray_goi1b/b16`, đọc bằng `do_goi1.mang`; miễn bom theo mã bom cũng ra đúng các số chính này.
- **Đối số với người soi** trên cùng dữ liệu: lô 26 và 27 trùng tới ba số lẻ (24,542; 45,339). Bot ray lệch nhiều nhất 0,012 điểm vì thước bỏ 2–3 cặp mẫu nhảy quá 12 px mỗi hạt; làm tròn nên khoảng là 72,6–77,3 thay cho 72,5–77,4.

## Từng việc
1. **Số chính (#29): xong.** Hàm `dem_gio`, `vach`, `lech_song`. Dòng đầu bảng, chỉ một nhãn [SỐ CHÍNH]. Dưới nó là "được phép rời", hai số chặn gian, hai dòng chạy song song. "Ô trên đường / lần rời" thành số phụ. Đổi hướng và đoạn thẳng ở cuối bảng, dưới "CHỈ THAM KHẢO, KHÔNG DÙNG ĐỂ CHẤM".
2. **Khe trên kẻ cột (#30): xong.** Dải dọc kéo từ 14,5 px tới tận kẻ (20 px). Quét cả sân bước 0,1 px: đúng 14 dải dọc, 12 dải ngang, không hở giữa dải, mép sân không sinh đường. Không chồng vì mỗi điểm chỉ thuộc một ô.
3. **Px đè ô chặn (#34): xong.** In cho mọi khúc ở góc thiếu ô, gồm cả "lệch nhỏ" và nhãn còn lại, thêm cột nhiều nhất. Cắt muộn 4,4 px nay in "1 · 4,4 px". Ở bảy trận có đúng một khúc đè: 100621 giây 120,25, chạy ngang dưới ô có bom H9C7, lấn 4,2 px trong khoảng 0,05 giây. Tôi đã xem mẫu: bom là bom nằm sẵn. Trái luật khung 40, tôi chưa rõ vì sao. Số chính không dùng phép này.
4. **Hai khúc của bot ray:** 100307 giây 126,75 nay ra **cắt đúng, ca 2**. 095952 giây 142,17 **vẫn ra "không lý do"**: ray chạy ngang ở lệch xuống 12,9 px, ngoài dải ngang 2,1 px, nên chưa được coi là đã lên đường ngang, và lần cắt sau đó dính vào quãng này. Giữ nguyên, không nới dải. Chỉ ảnh hưởng số phụ.
5. **Khoá dải: xong.** `DAI_COT`, `DAI_HANG`, in cùng `PHIEN_BAN` ở dòng đầu của đầu ra.
6. **Tự kiểm: 113 / 113.** Giữ 103 dòng, thêm 10 (S1–S10): bốn ca của người soi, ca #34, quét khe, băng ngang, chạy song song, thứ tự bảng, cắt sau khi chạy trên kẻ cột. Mười dòng này đều sai trên 6db5960, nhưng 9 dòng sai chỉ vì bản đó chưa có số hoặc hàm; S10 sai vì ra kết quả khác.
7. **Chạy lại: xong**, xem bảng trên.

Dòng cũ phải đổi:

| Dòng | Đổi gì | Vì sao |
|---|---|---|
| V9a | Đầu vào x = 239,7 → 234,3 | Chỗ cũ nay là trên đường (#30). Vẫn thử lệch 0,2 px, dài 100 px. |
| V2e, V2f | Kỳ vọng thêm cột "nhiều nhất px" | Dòng in đổi dạng (#34). |
| 1a, 1b, 1c, V7c | Tìm dòng theo tên, không theo nhãn [SỐ CHÍNH] | Nhãn chuyển sang số mới (#29). Kỳ vọng giữ nguyên. |

## Đã tin và chưa tin
Đủ để chép vào `cham/`. Đã chạy thử từ bản chép tạm tên `cham/do_ray.py` với lô 27: tự kiểm đúng hết, ra 45,3.

Cần nhớ khi dùng:
- **Đứng yên hoặc lắc trên vạch vẫn được 100 %.** Luôn đọc kèm hai số chặn gian.
- **Số chính nhạy với bề rộng dải** (chỉ lấp khe 1 px đã đổi 0,8–2,9 điểm). Đổi dải thì phải đo lại nền.
- "Được phép rời" lấy từ nhãn khúc, có trễ 6 px và cửa sổ 40 px quanh việc. Đọc như số kèm, đừng cộng vào số chính.
- Chỉ tính khi còn tối đa 14 thùng. Pha phá thùng không có trong số này.
- Nhãn từng khúc vẫn còn báo oan bot ray vài chỗ (như việc 4). Đừng dùng số "không lý do" để chấm.
- Đầu tệp còn ghi "CHƯA THẨM ĐỊNH" và lệnh mẫu tên `do_ray_nhap.py`: khi chép thì đổi hai chỗ đó và tên trong `PHIEN_BAN` nếu muốn.

<!-- DU -->
