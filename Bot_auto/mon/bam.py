"""ĐƯỜNG BẤM MÓN, theo chỗ món đang nằm (người dùng đổi ô tuỳ lúc, không gán cứng phím): ô 1-8 -> phím số; đang ở ô Ctrl -> Ctrl; còn lại -> bảng V.

    c = cach_bam(mon, o_do, ctrl) -> ("so", ô 1-8) | ("ctrl",) | ("bang", [phím mũi tên]) | None (không mang)
Số đo bảng V (do_dac/SO_DO.md mục H): con trỏ luôn bắt đầu ở ô X giữa; V 40 ms, chờ 30, mỗi mũi tên 24 + nghỉ 18, Ctrl 40 ms = chọn + dùng; cả chuỗi 0,21-0,36 s. KHÔNG bấm Enter (mở ô chat).
Lúc mở bảng mũi tên chạy con trỏ chứ không đi: não phải đang đứng chỗ sạch, nguy thì bấm V đóng lại. Người gửi phím (luồng + khoá phím) giữ ở từng não: nao_pro/bang_v.py BamMon."""
TRAI, PHAI, XUONG, LEN = 123, 124, 125, 126
O_SO = ((2, 1), (1, 2), (2, 3), (3, 2), (2, 0), (0, 2), (2, 4), (4, 2))      # vị trí trên bảng 5x5 của 8 ô số
O_GOC = ((1, 1), (0, 1), (1, 0), (0, 0), (3, 1), (4, 1), (3, 0), (4, 0), (1, 3), (0, 3), (1, 4), (0, 4), (3, 3), (4, 3), (3, 4), (4, 4))      # cụm dưới phải suy theo quy luật, chưa có món để kiểm
GIO_BANG = (0.04, 0.03, 0.024, 0.018, 0.04)


def cach_bam(mon, o_do, ctrl=None):
    if not mon or mon not in o_do: return None
    k = list(o_do).index(mon)
    if k < 8: return ("so", k + 1)
    if ctrl == mon: return ("ctrl",)
    if k >= 8 + len(O_GOC): return None
    c, r = (O_SO + O_GOC)[k]; return ("bang", [TRAI if c < 2 else PHAI] * abs(c - 2) + [LEN if r < 2 else XUONG] * abs(r - 2))


def giay_bam(cach):
    """bấm xong mất bao lâu (chưa tính 0,08 s món ăn)"""
    if cach is None: return 9.0
    return 0.0 if cach[0] != "bang" else GIO_BANG[0] + GIO_BANG[1] + len(cach[1]) * (GIO_BANG[2] + GIO_BANG[3]) + GIO_BANG[4]
