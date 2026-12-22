"""kiem_xung.py (ghép đợt 1, 16/12/2026): kiểm tran.py THI HÀNH v.bam cho MŨI TÊN (xung ngắn của nao/di_o.py, DIO_XUNG) bằng phím giả.
KHÔNG dùng game: nick giả chỉ ghi nhớ phím, ảnh lấy từ ảnh đã ghi, Popen bị chặn. Chạy:
    ~/SacNuocAutoClick/.venv/bin/python ~/BomberTool/train/kiem_tra/kiem_xung.py
Kiểm: (1) khung xung (huong None + v.bam [(mũi tên, giây)]): nhả phím đang giữ TRƯỚC, rồi mũi tên xuống, nhả sau đúng giây xung (sai <= 0,03 s),
(2) trước / sau xung phím giữ bình thường, (3) cuối trận không còn phím giữ, (4) lenh.jsonl ghi xung là 'b' (bấm 1 lần) có giờ xuống / lên,
(5) NaoNe thật: khung nào có xung thì huong None và đúng 1 mũi tên trong v.bam (không giữ + xung cùng lúc)."""
import os, sys, glob, json, tempfile, time
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_nhip_lo as kn
from chung import hang_so as hs
from chung.hang_so import LEN, TRAI, PHAI
from dieu_khien import tran
from nao.nao import Viec

LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)


KICH_BAN = [("giu", PHAI), ("giu", PHAI), ("xung", TRAI, 0.05), ("giu", LEN), ("xung", PHAI, 0.09), ("giu", None)]


class NaoGia:
    """thay NaoNe: khung i làm theo KICH_BAN[i] (ngoài kịch bản: thả)"""
    def __init__(self, ten, la_dh):
        from nao.nguy_hiem import Ban
        self.i = 0; self.muc = None; self.t_p = None; self.duong_cu = []; self.ban = Ban(); self.dia = None; self.nguoi_o = set()   # ban / dia / nguoi_o: phim_chet.o_trong_cua của tran.ne cần (16/12)
    def buoc(self, a, now):
        v = Viec(); k = KICH_BAN[self.i] if self.i < len(KICH_BAN) else ("giu", None); self.i += 1
        if k[0] == "giu": v.huong = k[1]
        else: v.huong = None; v.bam.append((k[1], k[2]))
        v.dong.append(json.dumps({"t": round(now, 2), "toi": [3.5, 5.5], "duong": [], "te": None, "viec": "yen", "v": hs.PHIEN_BAN}))
        return v


def chay_gia():
    khung = kn.nap_khung()[:3] + [kn.cv2.imread(f) for f in sorted(glob.glob(kn.NGUON + "/*.jpg"))[:8]]
    khung = [k for k in khung if k is not None]
    tmp = tempfile.mkdtemp(prefix="kiem_xung_"); tran.GHI = os.path.join(tmp, "ghi")
    g = kn.Game(khung); n = kn.NickGia(g, 1, "bluee"); n.idx = 0; n.o_tran = True
    kn.cam_that()
    cu = tran.NaoNe; tran.NaoNe = NaoGia
    try: tran.ne(n, "bluee_xung", False)
    finally: tran.NaoNe = cu
    return n, tmp


def main():
    n, tmp = chay_gia()
    ev = [(round(e[0], 4), e[1], e[2]) for e in n.su_kien if e[0] != "chuot"]
    ev = ev[4:] if [x[1:] for x in ev[:4]] == [(126, 0), (125, 0), (123, 0), (124, 0)] else ev   # tran.ne đầu trận nhả cả 4 mũi tên (16/12, phím nuốt): bỏ 4 sự kiện đó
    print("   phím giả nhận:", [(c, d) for _, c, d in ev][:24])
    # (1) đoạn xung 1: TRAI (123) xuống rồi lên, giữa PHAI (124) đã nhả trước
    seq = [(c, d) for _, c, d in ev]
    ok1 = seq[:6] == [(PHAI, 1), (PHAI, 0), (TRAI, 1), (TRAI, 0), (LEN, 1), (LEN, 0)] or seq[:4] == [(PHAI, 1), (PHAI, 0), (TRAI, 1), (TRAI, 0)]
    kt(ok1, "thứ tự: giữ PHẢI -> (khung xung) nhả PHẢI, TRÁI xuống, TRÁI lên -> giữ LÊN ...")
    xs = [(i, e) for i, e in enumerate(ev) if e[1] == TRAI]
    if len(xs) == 2:
        d = xs[1][1][0] - xs[0][1][0]; kt(abs(d - 0.05) <= 0.03, f"xung TRÁI giữ {d:.3f} s (mong 0,05, sai <= 0,03)")
    else: kt(False, "không thấy đúng 2 sự kiện TRÁI")
    ps = [(i, e) for i, e in enumerate(ev) if e[1] == PHAI]
    # PHẢI: xuống (giữ), lên (đầu khung xung), rồi xung 0,09: xuống, lên
    kt(len(ps) == 4, f"PHẢI có 4 sự kiện (giữ xuống / lên, xung xuống / lên): {len(ps)}")
    if len(ps) == 4:
        d = ps[3][1][0] - ps[2][1][0]; kt(abs(d - 0.09) <= 0.03, f"xung PHẢI giữ {d:.3f} s (mong 0,09)")
    # (3) cuối trận không còn phím giữ
    xuong = {}
    for _, c, d in ev: xuong[c] = d
    kt(all(v == 0 for v in xuong.values()), f"cuối trận mọi phím đã nhả: {xuong}")
    # (4) lenh.jsonl
    thu = glob.glob(os.path.join(tmp, "ghi", "*"))[0]; d = kn.doc_lenh(thu)
    ky_b = [e for r in d if r["loai"] == "khung" for e in r.get("ky", []) if e[3] == "b"]
    kt(len(ky_b) == 4 and [(e[1], e[2]) for e in ky_b] == [(TRAI, 1), (TRAI, 0), (PHAI, 1), (PHAI, 0)], f"lenh.jsonl ghi 2 xung là 'b' (4 sự kiện): {[(e[1], e[2]) for e in ky_b]}")
    kt(all(r["ly_do"] in (None, "bam_phim") or r["ly_do"].startswith("yen") for r in d if r["loai"] == "khung"), "ly_do khung xung = bam_phim")
    # (5) NaoNe thật trên ảnh ghi: xung đi cùng huong None
    from nao.nao import NaoNe
    nao = NaoNe("bluee_tap", False); loi = 0; nx = 0
    fs = sorted(glob.glob(kn.NGUON + "/*.jpg"))[:400]
    for f in fs:
        now = float(os.path.basename(f)[:-4]); v = nao.buoc(kn.cv2.imread(f), now)
        mt = [b for b in v.bam if b[0] in (LEN, TRAI, PHAI, 125)]
        if any(abs(b[1] - 0.22) > 1e-9 for b in mt):   # bấm mũi tên không phải lệnh "mò" (0,22 s) = xung
            nx += 1
            if v.huong is not None or len(mt) != 1: loi += 1
    kt(loi == 0, f"NaoNe thật, {len(fs)} ảnh: {nx} khung xung, 0 khung vừa giữ vừa xung hay xung nhiều phím ({loi} lỗi)")
    print("KẾT QUẢ:", "TẤT CẢ ĐẠT" if not LOI else f"HỎNG {len(LOI)}: {LOI}")
    return 0 if not LOI else 1


if __name__ == "__main__": sys.exit(main())
