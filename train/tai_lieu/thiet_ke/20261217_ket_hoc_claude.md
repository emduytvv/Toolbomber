# Kẹt trong ô biết nguy: nhóm (B) cần tư duy mới? (Claude, 17/12/2026)

Đề xuất cho người dùng duyệt. Không code luật mới. Số đo và các sửa kỹ thuật (A, C): [GHI_CHU.md](../../GHI_CHU.md) mục "Kẹt trong ô biết nguy (17/12)". Đối chiếu bản Codex: [20261217_tu13_tong_hop.md](../phan_tich/20261217_tu13_tong_hop.md).

## Số liệu

- 12 lần trúng mà thân đã nằm trong ô não biết nguy (lô tu13). Đo bằng code (phát lại ghi trạng thái bàn mỗi khung, rồi BFS độc lập: 0,25 s/ô, biên 0,1 s, tia 0,6 s, đi qua ô có giờ nổ nếu kịp ra trước lúc nổ):
  - **(A) còn đường sống mà não không đi: 5.** HLM36 012342 83,1 / 84,7 và BLUEE 012234 107,6 / 109,2 mất dấu ở hàng 0, đoán vị trí (x, 1,5) nên coi hàng 0–1 là ô cấm, đứng "ket" 2–3 s. HLM36 012028 83,0: lối duy nhất đi qua hàng 0–1, bị cấm vì thân đang ở hàng 2, cộng làn Radar chặn hàng 2.
  - **(B) không còn đường ngay từ lúc nguy: 2.** HLM36 012028 104,7 và HLM36 012342 112,2. Cả hai đứng **giữa thân tàu** (cột 5–8, hàng 3–5) khi 6–8 quả bóng máy phủ gần hết bàn. Lúc thân bước vào thì ô đó sạch, đúng luật 38.
  - **(C) giờ nổ hoặc nhận diện sai: 4.** Ô sát thân tàu não tưởng đi được nhưng thân không qua được: HLM36 012342 76,8 (8,5) và BLUEE 012028 110,2 (6,8). Làn Radar hiện 0,4 s trước nổ, bóng khuất: HLM36 012342 157,6. Trúng lúc não còn tính 2,2 s: BLUEE 012234 85,4 (Codex: cửa đẩy thân vào tia).
  - Chưa rõ A hay C: BLUEE 012028 72,4. Phát lại không tái hiện. Codex xếp vào "cửa đẩy vào tia".
- Quét mọi khung `viec=ket` của 8 trận tu13 + tu14 (phát lại, 4.621 khung). Đếm theo quãng liền: A 67 (trong đó 21 vì hàng 0–1, 46 vì làn Radar chỉ đoán giờ bị coi là tường), B 28, C 29. Riêng 188 khung "hốc hàng 0–1" của BLUEE 014624 do agent khác lo (`HANG_MO_H2`).
- Codex (21 ca): chỉ 2/21 là "vào ô sạch rồi máy bịt hốc". Không có căn cứ cấm hốc hay đòi 2 lối ra.

## Đề xuất

Nhóm B nhỏ (2/12 theo đo của Claude, 2/21 theo Codex), và cả 2 ca đều ở giữa thân tàu. **Đề nghị giữ luật 38 như cũ, chưa thêm luật.** Sửa A và C trước: `DOAN_NE`, `BONG_NO_MUON`, `GOC_NGAY` đã bật mặc định, `BONG_CHAN_NGAY` để tắt. Chạy 1 lô rồi đếm lại nhóm B.

Chỉ hỏi nếu người dùng muốn chốt luôn hướng cho B:

**Câu 1.** Thân tàu giữa bàn (cột 5–9, hàng 3–6) có buồm che bóng và nhiều chỗ thân không đi qua được. Khi máy ở gần, bot có nên coi đó là chỗ đứng kém không?
- A. Không. Giữ luật 38: ô sạch là đi được (đề nghị).
- B. Né thì không chọn đích trong thân tàu nếu còn ô sạch khác. Đi ngang qua vẫn được.
- C. Không đứng lâu trong thân tàu khi có máy cách ≤ 3 ô.
</content>
</invoke>
