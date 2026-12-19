---
name: muc-tieu-bot-danh-nguoi
description: "Mục tiêu lâu dài của tool né/đánh: không chỉ Dark Hero mà đánh cả người chơi (PvP)"
metadata:
  node_type: memory
  type: project
  originSessionId: 44c4b7d7-3d12-4ca2-8713-ac53623afa83
  modified: 2026-12-15T05:08:35.897Z
---

Người dùng (15/12/2026): tool `train/chay.py` tập né với máy là bước đầu; **mục tiêu lâu dài là đánh được cả người
(PvP)**, không chỉ boss Dark Hero.

**Why:** người dùng muốn "về lâu về dài" một bot chơi được thật, dùng chung cho mọi chế độ.

Lộ trình người dùng chốt: **tập từng kỹ năng một: né → nhặt đồ → gây dame → …**, xong cái này mới sang cái sau.

**How to apply:** thiết kế chung, không gắn cứng map Dark Hero: nhìn bàn → mô hình nguy hiểm → chọn né / đánh / nhặt đồ,
học theo từng map. Nhịp làm: mỗi trận → agent phân tích từng nick → sửa → trận tiếp. Đọc `train/DANG_LAM.md` trước (bản, điểm, việc tiếp); nhật ký: `train/tai_lieu/nhat_ky/`.
Liên quan [[tra-loi-ngan-hoi-option]].
