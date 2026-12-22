"""kiem_goc.py (tu13, 17/12/2026): kiểm CỬA AN TOÀN nao/cua_goc.py (duyet_lenh) trên tình huống dựng tay. KHÔNG cần game, không bấm.

    .venv/bin/python train/kiem_tra/kiem_goc.py

Luật gốc (NGUOI_DUNG_CHOT 38): lệnh đi không được đưa thân vào ô nguy hiểm (ô có giờ nổ của bóng đã biết, kể cả còn lâu mới nổ);
thân đang trong vùng nguy thì lệnh phải còn đường ra. Bàn = bố cục gốc Thuyền chiến 15 (như kiem_muot.py), 1 nick, không máy.
Mục:
 A. thân an toàn, lệnh giữ phím trượt vào ô bóng nổ sau ~3 s -> cửa đổi lệnh (nhả / xung ngắn), lệnh cuối không vào ô nguy
 B. thân đứng trên bóng VỪA ĐẶT, lệnh rút ra hướng có ô sạch -> cửa GIỮ lệnh (bóng dưới chân không chặn bước rút)
 C. thân an toàn, lệnh đi trên ô sạch -> giữ nguyên (ghi None)
 D. công tắc tắt (NE_GOC=0) -> không đổi gì
Kết hợp: kiem_muot.py --so NE_GOC (mô phỏng vòng kín: chết / đứng / nhả-bấm / số lệnh vào ô nguy) và cong_cu/do_phat_lai (phát lại ảnh thật)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from chung import hang_so as hs
from chung.hang_so import LEN, XUONG, TRAI, PHAI
from nao import nao as N, cua_goc
from nao.nao import NaoNe
from nao.dia_hinh import SAN

N.do_roi = lambda a, xet: {}
TAM_X, TAM_Y = 0.54, 0.47
ok_het = True


def kt(dk, ten):
    global ok_het
    ok_het &= bool(dk); print(("  ĐẠT  " if dk else "  HỎNG ") + ten)


def nao_moi():
    n = NaoNe("bluee_tap", False); n.tam_minh = 2; n.ks = None
    n.ban.hop = n.dia.hop() - n.ban.tuong_chan
    return n


def hanh_lang(n, dai=6):
    """đục 1 hàng ngang `dai` ô sàn liền nhau (bố cục gốc gần như kín thùng): hàng 11, cột 4.."""
    ban = n.ban; r = 11; c = 4
    for i in range(dai): n.dia.t[r, c + i] = SAN
    ban.hop = n.dia.hop() - ban.tuong_chan
    if not all(ban.di_duoc((c + i, r)) for i in range(dai)): raise SystemExit("không đục được hành lang")
    return c, r


def dat(n, now, p, bong=()):
    """bóng: [(ô, giây đặt, tầm)]; p vị trí thân. Gán ngữ cảnh khung như nao.buoc"""
    ban = n.ban
    for o, t0, tam in bong: ban.thay[o] = t0; ban.tam_rieng[o] = tam
    ban.te_cuoi = ban.gio_no(now)
    n.di_o.cap_nhat(now - 0.1, p); n.di_o.cap_nhat(now, p)
    n._goc_ctx = {"p": p, "doan": False, "nuoc_nay": set(), "nuoc": set()}
    n.lenh_dio = None; n.da_nhot = False


def main():
    cua_goc.NE_GOC = True
    print("=== kiem_goc: cửa an toàn (nao/cua_goc.py) ===")
    # A
    n = nao_moi(); c, r = hanh_lang(n); now = 10.0
    p = (c + 2 + TAM_X, r + TAM_Y)
    dat(n, now, p, [((c + 4, r), now - 0.3, 1)])   # bóng ô c+4 tầm 1 -> c+3..c+5 nguy (nổ sau ~3 s); thân ô c+2 (sạch), giữ PHẢI 1 khung trượt sang c+3
    D = cua_goc.nguy_hiem_o(n.ban, {}, now)
    r0 = cua_goc.kiem_lenh(n, now, PHAI, [])
    h, b, g = cua_goc.duyet_lenh(n, now, PHAI, [])
    r1 = cua_goc.kiem_lenh(n, now, h, b)
    print(f"  A: ô nguy {sorted(D)}; lệnh PHẢI vào ô nguy = {r0['vao']} (chạm {r0['moi']}); cửa -> huong {h} bam {b} ghi {g}")
    kt((c + 3, r) in D and (c + 2, r) not in D, "A: dựng đúng vùng nguy (ô c+3 nguy, c+2 sạch)")
    kt(r0["vao"], "A: lệnh gốc (giữ PHẢI) đúng là vào ô nguy (tình huống có nghĩa)")
    kt(not r1["vao"], "A: lệnh cuối KHÔNG đưa thân vào ô nguy")
    kt(h in (None, PHAI) and all(k == PHAI for k, _ in b), "A: thay bằng nhả / xung PHẢI (dừng sát mép ô nguy), không quay đầu")
    # B
    n = nao_moi(); c, r = hanh_lang(n); now = 10.0
    p = (c + 1 + TAM_X, r + TAM_Y)
    dat(n, now, p, [((c + 1, r), now - 0.05, 1)])   # bóng vừa đặt dưới chân, tầm 1 -> c..c+2 nguy; c+3 sạch
    h, b, g = cua_goc.duyet_lenh(n, now, PHAI, [])
    print(f"  B: thân trên bóng vừa đặt, lệnh PHẢI -> huong {h} bam {b} ghi {g}")
    kt(h == PHAI and g is None, "B: giữ lệnh rút khỏi bóng dưới chân")
    # C
    n = nao_moi(); c, r = hanh_lang(n); now = 10.0
    p = (c + 1 + TAM_X, r + TAM_Y)
    dat(n, now, p, [])
    h, b, g = cua_goc.duyet_lenh(n, now, PHAI, [])
    kt(h == PHAI and g is None, f"C: bàn sạch, lệnh PHẢI giữ nguyên (huong {h}, ghi {g})")
    # D
    cua_goc.NE_GOC = False
    n = nao_moi(); c, r = hanh_lang(n); now = 10.0
    p = (c + 1 + TAM_X, r + TAM_Y)
    dat(n, now, p, [((c + 4, r), now - 0.3, 1)])
    h, b, g = cua_goc.duyet_lenh(n, now, PHAI, [])
    kt(h == PHAI and g is None, "D: NE_GOC tắt -> không đổi lệnh")
    print("KẾT QUẢ:", "TẤT CẢ ĐẠT" if ok_het else "CÓ MỤC HỎNG")
    return ok_het


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
