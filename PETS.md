# Pet đang dùng: Pet Thủy Long cho MỌI nick (pet khác chưa cần)

Nguồn: ảnh tooltip người dùng chụp ngày 16/12/2026 (game 2.9.6). Pet khác: chưa quan tâm (người dùng dặn).

## xHyo (HLM36): **Pet Thủy Long** [Nâng cấp 3/3]

| Dòng tooltip | Nghĩa (cách hiểu, chưa đo) | Ảnh hưởng tới bot |
|---|---|---|
| **Cứu 2 - Kim 60%** | Bị nhốt trong bọt: pet cứu như dùng Kim, tỉ lệ 60% mỗi lần, **tối đa 2 lần / trận** (người dùng xác nhận 16/12) | Lần cứu = "trúng / lẽ ra chết" (`cham_diem` cột `cuu_pet`). Không được trông vào pet: 40% không cứu, hết 2 lần là thôi |
| **Kích Superman 60%** | **Khi pet CỨU thành công**, có 60% kích thêm hiệu ứng **Superman** (chữ S trên đầu), giống Nhân sâm: tăng chỉ số tạm thời, gồm tốc (người dùng xác nhận 16/12) | Lúc S bật: tốc tăng đột ngột → `nao/di_o.py` đo lại tốc, phanh sớm hơn; tính tầm bóng dài hơn. S KHÔNG phải bị trúng |
| Bonus EXP 200% - 400% · Bonus vàng 150% - 400% | Thưởng sau trận | Không ảnh hưởng né |
| Yêu thương 10/10, "Đã mở vô hạn! Không cần thức ăn" | Không cần cho ăn | Không có việc gì cho tool |

Hình pet: rồng nhỏ xanh tím, cánh vàng đỏ, đi cạnh nhân vật (ảnh ghi: vòng vàng + tim khi cứu; chữ S khi Superman).

Số đo trên ảnh ghi (đợt 1A, `nhan_dien/cuu.py`): 15/12 4 lượt nhin7 có 8 lần pet cứu (cả 2 nick); Superman B48 bật 45,8–57,6 s (~12 s).
**Đã rõ** (người dùng 16/12): cứu tối đa 2 lần / trận; Superman chỉ có thể bật NGAY SAU một lần pet cứu (60%) → bot biết trước: vừa được pet cứu thì chuẩn bị tốc tăng. **Chưa biết**: Superman kéo dài bao lâu chắc chắn (ảnh: ~12 s), tăng bao nhiêu nấc.

## Mọi nick (MxD / BLUEE và các nick sau này)
**Đều dùng Pet Thủy Long 3/3** như trên (người dùng dặn 16/12/2026: từ giờ mọi nick dùng pet này). Tool coi luật pet ở trên là chung cho mọi nick.

## Pet hút vàng (Pet054, mang từ 19/12/2026 ~10:02 khi săn boss: BLUEE + xyztt)
- Hút mọi món vàng trong vòng 120 px (3 ô) quanh người, xuyên khối, sau 0–0,25 s; không hút món farm. Không trông vào nó để cứu khi bị nhốt. Số đo, so vàng với pet cũ: [Bot_auto/bo_nho/BOSS.md](Bot_auto/bo_nho/BOSS.md) mục "PET HÚT VÀNG".
- Mã pet trong bộ nhớ: Pet051 = Thủy Long, Pet054 = pet hút vàng, Pet023 = pet cũ của xyztt (chưa rõ tên). Câu "mọi nick dùng Thủy Long" ở trên không còn áp cho 2 nick săn boss.
