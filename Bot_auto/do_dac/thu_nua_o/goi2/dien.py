f='nua_o_goi2_ban_giao.md'; s=open(f).read()
a,b=s.split('## 1. Kết luận\n(điền ở cuối)',1)
KL='''## 1. Kết luận
- **Để TẮT cả bốn công tắc.** Đề nghị thử lô thật xen kẽ với BA cái bật cùng: `tron_diem` + `tha_khe` + `hen_chac`. `ra_chac` không nên bật.
- Ba cái cùng bật, ba mốc giờ gộp (458 cảnh, đúng bản nộp): vòng đủ 2 quả 93 → 131 (z +3,0); quả cuối ≤ 0,35 s 144 / 250 → 200 / 307; hết đường 6 → 4; dính 0 → 0; trúng máy 347 → 377 (z +1,5, trong nhiễu).
- Vì sao chưa bật: tiêu chuẩn là lợi rõ ở cả hai mốc giờ. Mốc 0 và +1 s rõ (z +2,5; +2,3), mốc +2,05 s cùng chiều nhưng trong nhiễu (34 → 40, z +0,7).
- Đi nửa ô KHÔNG tăng (31,1 → 30,6 %). Gói này sửa phần nối, không sửa phần đi.
- `tha_khe` không được bật một mình (vòng 66 → 50). Trong bộ ba nó cũng chưa chứng minh được phần góp riêng (mục 4).'''
s=a+KL+b
a,b=s.split('## 4. Bảng số\n(điền ở cuối)',1)
BS='''## 4. Bảng số
Lô 24 + 21, hai mốc giờ 0 và +2,05 s, 304 cảnh. Ô ghi "mốc 0 / mốc +2,05 s". Vòng = đủ 2 quả. z ghép cặp theo cảnh, gộp hai mốc; |z| < 2 coi là nhiễu.

| Bật | Vòng | z vòng | Quả cuối ≤ 0,35 s | Lỡ giờ | Trúng | Hết đường | Dính | Nửa ô | Sạch → hết đường |
|---|---|---|---|---|---|---|---|---|---|
| Không (gốc) | 32 / 34 | | 47/82 / 52/86 | 28 / 22 | 122 / 98 | 1 / 2 | 0 | 31,1 % | |
| `tron_diem` | 36 / 37 | +0,8 | 57/101 / 54/87 | 34 / 24 | 118 / 111 | 2 / 1 | 0 | 30,3 % | 085603 g59,14 |
| `tha_khe` | 23 / 27 | −2,3 | 35/80 / 45/83 | 34 / 24 | 115 / 107 | 2 / 4 | 0 | 31,8 % | 153220 g64,09; 085916 g131,92 |
| `hen_chac` | 36 / 38 | +1,4 | 50/86 / 51/86 | 32 / 27 | 121 / 101 | 1 / 3 | 0 | 30,1 % | 085603 g126,49 |
| `ra_chac` | 25 / 29 | −3,2 | 37/76 / 45/84 | 28 / 24 | 112 / 103 | 1 / 3 | 0 | 31,5 % | 085603 g55,71 |
| `tron_diem` + `hen_chac` | 47 / 44 | +2,5 | 61/112 / 63/97 | 36 / 29 | 119 / 110 | 2 / 1 | 0 | 29,7 % | 085603 g59,14 |
| **ba công tắc** | **48 / 40** | +2,1 | 71/113 / 64/97 | 38 / 27 | 125 / 121 | 1 / 1 | 0 | 30,6 % | không |
| ba + `gio_than` + `hen_khi_noi` | 43 / 39 | +1,5 | 69/103 / 63/102 | 48 / 23 | 120 / 134 | 3 / 1 | 0 | 38,2 % | 153220 g126,18; 085603 g64,73 |

- Đủ bốn: CHƯA đo trên bản nộp. Bản v3 (giờ bấm khác): vòng 41 / 31, so với v3 ba công tắc 48 / 39.
- Mốc thứ ba +1 s (154 cảnh), gốc → ba công tắc: vòng 27 → 43 (z +2,3), quả cuối 45/82 → 65/97, lỡ giờ 37 → 48, trúng 127 → 131, hết đường 3 → 2 (thêm 152905 g95,22), gốc nối 36 → 32 %.
- 285 cảnh, 11 trận, mốc 0, gốc → ba công tắc: vòng 69 → 96 (z +3,1), quả cuối 104/170 → 152/225, lỡ giờ 56 → 83, trúng 251 → 271, gốc nối 27 → 38 %, hết đường 2 → 1, dính 0 → 0, nửa ô 29,7 → 30,2 %, không cảnh nào xấu đi.
  LƯU Ý: 6 trận lô 24 + 21 trong số này đo ở bản v4 (bấm khi gốc còn 0,38 s, bản nộp là 0,37 s ở mạng của bản ghi). Đo lại 6 trận đó ở bản nộp cho vòng 48 thay vì 53, nên con số 96 hơi cao, khoảng 91.
- `tha_khe` góp gì: có nó thì quả cuối ≤ 0,35 s 124/209 → 135/210, trúng 229 → 246, hết đường 3 → 2, nhưng vòng 91 → 88. Mọi chênh này đều nhỏ.
- `gio_than` + `hen_khi_noi` trên nền ba công tắc: nửa ô 30,6 → 38,2 % và nối KHÔNG còn sập (gói 1 ở mốc +2,05 s: 34 → 20; nay 39). Đổi lại hết đường 2 → 4, hai cảnh sạch thành hết đường. Chưa nên bật.

**Ca bắt buộc** (6 trận, 41 cảnh × 0 / ±50 ms = 123 lần; cảnh dài 7 s theo lời Codex):
| | Mốc chuẩn: dính / hết đường / sạch | Cả ±50 ms |
|---|---|---|
| Gốc | 0 / 4 / 37 | 1 / 11 / 111 |
| Ba công tắc | 0 / 3 / 38 | 0 / 7 / 116 |

Sạch → hết đường: 060749 từ giây 150 trễ phím 2 nhịp (g153,30: vừa thả gốc múa, máy thả sát bên), 152905 từ giây 94,05 (g95,21: ngay đầu cảnh). Không ca nào sang dính. 7 lần từ hết đường / dính sang sạch.

**Nhịp não** (152905, một tiến trình, máy còn việc khác): p99 7,3 → 8,9 ms, p50 3,4 → 3,6 ms.
**Bàn tay**: xem mục 6.'''
s=a+BS+b
open(f,'w').write(s)
