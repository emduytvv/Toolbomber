# Phần chung cho mọi đề Codex (chèn đầu mỗi đề)

LUẬT: chỉ ĐỌC code / log / ảnh; KHÔNG sửa .py / .json; KHÔNG gửi phím / chuột vào game, không chạy tool điều khiển game
(train/chay.py, train/dieu_khien/, treo/); chỉ ghi ĐÚNG 1 file được giao; không sửa MUC_LUC (bước tổng hợp làm).

ĐỌC TRƯỚC: CLAUDE.md, train/DANG_LAM.md (bản hiện tại + bảng điểm), train/tai_lieu/NGUOI_DUNG_CHOT.md (luật người dùng
chốt — dùng làm thước đo), train/tai_lieu/TU_DUY_CHOI.md, CO_CHE.md (số đo game), CHARACTERS.md, ITEMS.md, DO_ROI.md,
train/GHI_CHU.md (bảng công tắc của bản đang xét). Cái đã ghi trong các file này thì không hỏi / không đoán lại.

DỮ LIỆU LÔ: tóm tắt `train/tai_lieu/tom_tat/<lô>.md` (điểm, nguồn trúng đầu, năng suất, Liền mạch, Trượt theo loại,
Cơ hội bỏ lỡ nếu có). Mỗi lượt (trận × nick): `train/du_lieu/ghi/<giờ>_<nick>_tap_boss/` (quyet_dinh.txt, lenh.jsonl,
log, ảnh theo giây). Ảnh chỉ mở khi cần kiểm một nhận định.

CÁCH VIẾT: tiếng Việt có dấu, gọn; mọi nhận định có số (giây, ô (cột,hàng), số lần) và ví dụ (trận, nick, giây) để mở
ảnh kiểm lại. Tách rõ ĐO ĐƯỢC và ĐOÁN. Lượt lạ (gục nhầm, phím chết, NA, lỗi tool) ghi riêng, bỏ khỏi thống kê.

TỰ DO: các câu hỏi của mục chỉ là khung tối thiểu. Thấy điều gì quan trọng hơn (kể cả ngoài mục, lỗi tool, đề xuất
đo thêm, luật người dùng có vẻ chưa được code làm đúng) thì GHI THÊM ở phần "Ngoài khung". Không cần trả lời câu hỏi
không có dữ liệu — ghi "không đủ dữ liệu" và nói cần đo gì.

KẾT FILE luôn có: (1) Tóm 3 dòng; (2) phần trả lời theo mục; (3) "Ngoài khung"; (4) 3 đề xuất xếp theo tác dụng dự
kiến, mỗi đề xuất chỉ hàm / file trong train/ liên quan và cách đo ở lô sau.
