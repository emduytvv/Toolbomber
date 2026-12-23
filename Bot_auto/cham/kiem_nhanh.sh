#!/bin/bash
# KIỂM NHANH (phòng giả = BỘ LỌC NHANH, không phải bằng chứng bot giỏi hơn). Người dùng chốt 20/12/2026 ~14:45: một script cố định ~15 phút, bỏ "160 lượt".
# Không đụng game, không gửi phím. Claude chính giữ file này; agent viết code não KHÔNG sửa, chỉ được CHẠY (qua chay_roi, báo PID rồi dừng, không ngồi chờ).
#
#   python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> [LUONG]     (chạy từ Bot_auto/)
#   (log để ở thư mục ĐÃ CÓ: chay_roi.py mở log trước khi script này tạo thư mục kết quả)
#   KQ    = thư mục ghi kết quả, phải MỚI (chưa có hoặc rỗng; có sẵn kết quả cũ thì dừng mã 2 để không trộn), ví dụ do_dac/ban_ghi/kiem_nhanh/20261220_1500
#   LUONG = số việc nặng cùng lúc (mặc định 4; 2 khi người dùng đang mở game khác). Đi qua do_dac/nang.sh (NANG_SO), tôn trọng khoá "ĐANG ĐÁNH".
#   KQ_NEN=<thư mục kết quả của bản nền> bash cham/kiem_nhanh.sh ...   thêm mục SO NỀN: mã 1 nếu tụt nối / mất ca bàn tay đã đạt / dính thêm (nền hiện nay: do_dac/ban_ghi/kiem_nhanh/20261223_0815_nen)
#   NAO_CU=<thư mục chứa nao_pro + mon> bash cham/kiem_nhanh.sh ...   chạy bàn diễn tập / cảnh / trễ cho BẢN CŨ (kiem_pro --ban-tay luôn chạy bản đang sửa)
# Xong: <KQ>/tom_tat.txt (ngắn) + dòng cuối "XONG ma N": 0 = không thấy lỗi trong các bàn · 1 = có SAI / dính / hết đường / văng · 2 = có bàn không chạy xong.
#
# TỪNG BÀN BẮT ĐƯỢC GÌ / KHÔNG BẮT ĐƯỢC GÌ (báo cáo soát 20/12, tai_lieu/phan_tich/20261220_soat_quy_trinh.md mục B):
#  1. kiem_pro.py --ban-tay (~1 phút): ca dựng tay (nối gốc, kích bom địch, bịt lối, Đinh lướt, dữ liệu cũ...). BẮT: hồi quy của ca ĐÃ BIẾT.
#     KHÔNG BẮT: lỗi mới chưa có ca; ca do chính người code dựng.
#  2. do/dien_tap_dinh.py 40 lượt (hạt 1000-1039, chia LUONG phần): lưới 7 tường, KHÔNG thùng, 4 máy đi lang thang, KHÔNG thả bom, không phản ứng.
#     BẮT: kẹt / văng lỗi / tự chặn đường / tự dính bom MÌNH. KHÔNG BẮT: dính do máy, lag, trượt làn, máy ép, thùng vỡ, Kim / pet. "Dính 0" ở đây KHÔNG nói gì về trận thật.
#  3. do/canh.py 187 cảnh (4 trận lô 4 + 5, từ giây 20, mỗi cảnh 5 s): thùng + máy + bom máy theo bản ghi, mình do não điều khiển, tắt đồ cứu.
#     BẮT: so 2 bản trên CÙNG thước (nối, sát, phủ, dính khi máy đi như cũ). KHÔNG BẮT: 20 giây đầu, máy phản ứng với bom MỚI của mình (phủ máy mới chỉ là phủ chỗ
#     máy đã đứng), trượt làn, lag. 4 trận này cũng là trận đã dùng để chỉnh -> "học thuộc đề". Bàn cao hơn thật ~6-10 điểm gốc nối. Kết quả phụ thuộc PYTHONHASHSEED (cố định 0).
#  4. do/tre.py ca (~1,5 phút): các ca dính của trận lag 091251 với mô hình trễ XẤU NHẤT. BẮT: hồi quy đúng các ca đó (ca 51,95 biết trước còn dính 5/7).
#     KHÔNG BẮT: trận lag khác; mô hình gắt hơn thật ~2 lần và dựng từ chính trận nó chấm. Không chứng minh "chịu được lag".
#  5. nao_pro/kiem_canh.py: 2 ca hết đường / suýt dính của review lô 4 trên bàn cảnh. BẮT: hồi quy 2 ca đó.
#  6. do/tre.py tran 060434 --khong-tre --giay 30: 30 GIÂY ĐẦU (pha farm, có thùng, máy thả bom theo bản ghi, không trễ). BẮT: lỗi pha farm mà bàn cảnh bỏ (2 lần dính 20/12
#     ở giây 6 và 12). KHÔNG BẮT: máy phản ứng; bom mình không phá thùng (thùng theo bản ghi).
# Không bàn nào mô phỏng: bóng hiện trễ (lỗi CŨ của 2/5 lần dính 20/12), máy phản ứng với bom mới, người chơi thật.
set -u
B=$(cd "$(dirname "$0")/.." && pwd); KQ=${1:?thiếu thư mục kết quả}; L=${2:-4}; PY=${PY:-$HOME/SacNuocAutoClick/.venv/bin/python}
case "$KQ" in /*) ;; *) KQ="$B/$KQ";; esac
log() { echo "$(date +%H:%M:%S) kiem_nhanh: $*"; }
if [ -d "$KQ" ] && [ -n "$(ls -A "$KQ" 2>/dev/null)" ]; then log "thư mục $KQ đã có kết quả: dùng thư mục MỚI"; echo "XONG ma 2"; exit 2; fi
mkdir -p "$KQ"; cd "$B" || exit 2
NANG="$B/do_dac/nang.sh"; export NANG_SO=$L PYTHONHASHSEED=0
/usr/bin/python3 -c 'import fcntl,os,sys; fd=os.open("/tmp/sacnuoc_dang_danh",os.O_RDWR|os.O_CREAT,0o644)
try: fcntl.flock(fd, fcntl.LOCK_SH|fcntl.LOCK_NB)
except OSError: sys.exit(1)' || log "đang có trận thật: các bàn sẽ đợi (nang.sh giữ khoá chia sẻ) tới khi lô đánh xong"
log "bắt đầu, $L luồng, kết quả ở $KQ, bản: ${NAO_CU:-đang sửa}, VA_VAT=${VA_VAT:-0}"; T0=$(date +%s); echo "VA_VAT=${VA_VAT:-0}" > "$KQ/moi_truong.txt"      # 23/12: ghi luật va vật của lượt này (VA_VAT=1: bàn cảnh / diễn tập có kéo, trượt, miễn bom)
chay() { local ten=$1; shift; ( local t=$(date +%s); "$NANG" "$@" > "$KQ/$ten.txt" 2>&1; echo "MA $? GIAY $(( $(date +%s) - t ))" >> "$KQ/$ten.txt" ) & }
# nặng nhất trước để các luồng xong gần cùng lúc
n=$(( 40 / L )); for i in $(seq 0 $(( L - 1 ))); do a=$(( 1000 + i * n )); z=$(( i == L - 1 ? 1040 : a + n )); chay "dien_tap_$i" bash -c "cd nao_pro/do && exec '$PY' dien_tap_dinh.py $a $z"; done
chay canh_a bash -c "cd nao_pro/do && exec '$PY' canh.py 232433 060434 --buoc 3 --dai 5"
chay canh_b bash -c "cd nao_pro/do && exec '$PY' canh.py 232748 060749 --buoc 3 --dai 5"
chay ban_tay "$PY" nao_pro/kiem_pro.py --ban-tay
chay tre_ca bash -c "cd nao_pro/do && exec '$PY' tre.py ca"
chay kiem_canh "$PY" nao_pro/kiem_canh.py
chay dau_tran bash -c "cd nao_pro/do && exec '$PY' tre.py tran 060434 --khong-tre --giay 30"
wait
log "các bàn xong sau $(( ($(date +%s) - T0) / 60 )) phút"
"$PY" "$B/cham/tom_kiem.py" "$KQ" ${KQ_NEN:+"$KQ_NEN"} | tee "$KQ/tom_tat.txt"; exit "${PIPESTATUS[0]}"
