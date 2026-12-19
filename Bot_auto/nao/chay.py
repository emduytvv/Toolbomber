"""Chạy não ở chế độ CHỈ XEM (không có đường gửi phím / chuột: file này không import phim.py, không tạo bộ gửi phím).

    python nao/chay.py --xem PID                       đọc game đang chạy (socket đọc bộ nhớ: game chỉ nhận 1 khách mỗi lúc)
    python nao/chay.py --phat-lai FILE [--toc 1]       phát lại bản ghi do_dac/ban_ghi/*.jsonl.gz (toc 0 = nhanh nhất)
      --khong-cua-so            chỉ chạy tính toán + in tóm tắt
      --chup TIEN_TO --chup-luc G1 G2 ...   (phát lại) vẽ khung tại giờ trận G ra TIEN_TO_G.png (bitmap, không chụp màn hình);
                                có cửa sổ thì chụp nội dung chính cửa sổ, không có thì vẽ ngoài màn hình rồi thoát
      --toi-da N                dừng sau N mẫu
Dừng bằng Ctrl+C / SIGTERM; cửa sổ phụ tự đóng theo.
"""
import argparse, json, os, signal, subprocess, sys, time
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kieu import SoDo, ten_do
from doc import NguonTrucTiep, NguonPhatLai
from ban import Ban
from tam import Tam
import nguy, cua_so

AQUA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cua_so.py")


def gio(): return time.strftime("%H:%M:%S")
def in_log(s): print(f"{gio()} {s}", flush=True)


def van_ban_su_kien(sk, ban, tam):
    """dòng nhật ký TIẾNG VIỆT CÓ DẤU cho cửa sổ (None = bỏ qua)"""
    d = sk.du; g = f"[{ban.mau.gio:5.1f}] "; ten = {n.id: n.ten for n in ban.nguoi}
    if sk.loai == "tran_moi": return g + f"TRẬN MỚI #{d['tran']}: xoá lịch bóng / tia / đồ cũ"
    if sk.loai == "khoang_mat": return g + f"mất mẫu {d['den'] - d['tu']:.2f} s: bóng hiện sau đó coi có thể nổ sớm"
    if sk.loai == "bong_moi":
        tb = tam.tam_cua(d["id"]); chu = "/".join(ten.get(u, "?") for u in d["ung_vien"])
        return g + f"bóng #{d['id']} ở ({d['c']},{d['r']}) của {chu}: tầm né {tb.tam_ne if tb else '?'} ({tb.nguon if tb else '?'})" + (" · có sẵn / không rõ lúc đặt" if d["a"] is None else "")
    if sk.loai == "bong_mat": return g + f"bóng #{d['id']} ({d['c']},{d['r']}) nổ sau {sk.t - d['t_dau']:.2f} s"
    if sk.loai == "thung_vo": return g + f"thùng ({d['c']},{d['r']}) vỡ"
    if sk.loai == "thung_day": return g + f"thùng {d['tu']} bị đẩy sang {d['den']}"
    if sk.loai == "do_moi": return g + f"đồ mới: {d['ten']} ở ({d['c']},{d['r']})"
    if sk.loai == "do_nhat": return g + f"{d['ten']} ({d['c']},{d['r']}) bị nhặt bởi " + "/".join(ten.get(u, "?") for u in d["nguoi"])
    if sk.loai == "do_tia": return g + f"{d['ten']} ({d['c']},{d['r']}) bị tia phá"
    if sk.loai == "do_mat": return g + f"{d['ten']} ({d['c']},{d['r']}) biến mất (không rõ)"
    return None


class CuaSo:
    def __init__(self):
        self.p = subprocess.Popen([sys.executable, AQUA, "--cua-so"], stdin=subprocess.PIPE, text=True, bufsize=1, start_new_session=True)

    def gui(self, k):
        if self.p is None: return
        try: self.p.stdin.write(json.dumps(k, ensure_ascii=False, separators=(",", ":")) + "\n"); self.p.stdin.flush()
        except (BrokenPipeError, ValueError, OSError): self.p = None            # người dùng đóng cửa sổ: bỏ cửa sổ, não vẫn chạy
        if self.p is not None and self.p.poll() is not None: self.p = None

    def dong(self):
        if self.p is None: return
        try: self.p.stdin.close()
        except OSError: pass
        try: self.p.wait(2)
        except subprocess.TimeoutExpired: self.p.terminate()


def main():
    ap = argparse.ArgumentParser()
    nhom = ap.add_mutually_exclusive_group(required=True)
    nhom.add_argument("--xem", type=int, metavar="PID"); nhom.add_argument("--phat-lai", metavar="FILE")
    ap.add_argument("--toc", type=float, default=1.0); ap.add_argument("--khong-cua-so", action="store_true")
    ap.add_argument("--chup"); ap.add_argument("--chup-luc", type=float, nargs="+", default=[]); ap.add_argument("--toi-da", type=int, default=0)
    ap.add_argument("--fps", type=float, default=20.0)
    a = ap.parse_args()
    so = SoDo(); ban = Ban(so); tam = Tam(so)
    if a.xem: nguon, ten_nguon = NguonTrucTiep(a.xem), "TRỰC TIẾP"
    else: nguon, ten_nguon = NguonPhatLai(a.phat_lai, a.toc), f"PHÁT LẠI x{a.toc:g}" if a.toc else "PHÁT LẠI nhanh"
    cs = None if a.khong_cua_so else CuaSo()
    chup_con = sorted(a.chup_luc) if a.chup else []
    dung = {"v": False}
    for sg in (signal.SIGINT, signal.SIGTERM): signal.signal(sg, lambda *_: dung.__setitem__("v", True))
    in_log(f"chay nao CHI XEM, nguon={ten_nguon}; so_do chua do (dung gia tri an toan): {', '.join(so.cho_do)}")
    nhat_ky = deque(maxlen=60); dinh = 0; nhot_cu = khien_cu = 0; tg = []; t_ve = 0.0; n = 0; so_no = 0; k = None
    try:
        while not dung["v"]:
            m = nguon.lay()
            if m is None:
                if nguon.het: break
                time.sleep(0.002); continue
            t0 = time.perf_counter()
            sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks)
            lich = nguy.tinh(ban, tam, so, m.t) if ban.trong_tran else nguy.LichNguy(m.t)
            tg.append(time.perf_counter() - t0); n += 1
            for sk in sks:
                if sk.loai == "bong_mat": so_no += 1
                s = van_ban_su_kien(sk, ban, tam)
                if s: nhat_ky.append(s)
            mn = ban.minh
            if mn and ban.trong_tran:
                if (mn.nhot and not nhot_cu) or (mn.khien and not khien_cu): dinh += 1; nhat_ky.append(f"[{m.gio:5.1f}] DÍNH #{dinh}: " + ("bị nhốt" if mn.nhot else "khiên bật"))
                nhot_cu, khien_cu = mn.nhot, mn.khien
            if any(s.loai == "tran_moi" for s in sks): dinh = 0
            ve_lai = time.perf_counter() - t_ve >= 1.0 / a.fps
            cap = chup_con and m.gio >= chup_con[0] and ban.trong_tran
            if (ve_lai and cs) or cap:
                t_ve = time.perf_counter(); ds = sorted(tg[-300:])
                k = cua_so.tao_khung(m, ban, tam, lich, ten_nguon, nhat_ky, dinh, (ds[len(ds) // 2] * 1000, ds[int(len(ds) * .99)] * 1000))
                if cap:
                    f = f"{a.chup}_{chup_con.pop(0):g}.png"
                    if cs: k["chup"] = f
                    else: cua_so.ve_ra_png(k, f)
                    in_log(f"chup khung gio tran {m.gio:.1f} -> {f}")
                if cs: cs.gui(k)
                if cap and not chup_con and not cs: break
            if a.toi_da and n >= a.toi_da: break
            if a.xem: time.sleep(0.004)
    finally:
        if cs: time.sleep(0.3); cs.dong()
        nguon.dong()
    ds = sorted(tg)
    if ds: in_log(f"xong: {n} mau, {ban.tran_so} tran, {so_no} bong no, tinh moi nhip trung vi {ds[len(ds) // 2] * 1000:.3f} ms, p99 {ds[int(len(ds) * .99)] * 1000:.3f} ms, lon nhat {ds[-1] * 1000:.2f} ms")


if __name__ == "__main__": main()
