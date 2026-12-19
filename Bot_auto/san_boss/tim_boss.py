"""VÒNG TÌM BOSS (người dùng đồng ý 19/12/2026): BLUEE tạo phòng Đại chiến, xyztt vào bằng mã phòng, vào trận, nhận bàn bằng bộ nhớ.

    python tim_boss.py --chu 26282 --khach 54943 [--so 60] [--boss 1] [--giu] [--dung-khi-mo-cua-so] [--nao nao_boss_moi | --ab NAO_A,NAO_B]
Bàn thường (CẢ 2 nick cùng thấy chữ ký bàn thường, qua 3 gói trạng thái liền) -> cả 2 thoát, tạo lại. Còn lại (boss / chưa rõ / 2 nick thấy khác nhau) -> Ở LẠI, cả 2
chơi não né tới hết trận, ghi thô + ảnh. Dừng: đủ --so lần vào, đủ --boss trận boss, hỏng 5 lần liền, có file DUNG, Ctrl+C / SIGTERM,
người dùng BẤM PHÍM hướng trong game (nick.py CanhPhim). Người dùng mở cửa sổ game lên xem thì KHÔNG dừng (--dung-khi-mo-cua-so: dừng như cũ).
Kết quả: ban_ghi/<giờ>_<nick>.jsonl.gz + thư mục ảnh (chỉ giữ của trận ở lại), nhat_ky.jsonl mỗi vòng 1 dòng.
"""
import argparse, hashlib, json, os, signal, subprocess, sys, threading, time
from dieu_phoi import May, ca_hai, D, GHI
DUNG = os.path.join(D, "DUNG"); NHAT_KY = os.path.join(D, "nhat_ky.jsonl")


def log(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


class Hong(Exception): pass


def ma_ban(duoi=(".py", ".json")):
    """dấu vân tay code (nao + nao_boss + san_boss): cả lô phải cùng 1 bản. Code .py đã nạp từ đầu lô nên sửa file giữa chừng không ảnh hưởng; file .json
    được đọc lại mỗi trận nên đổi là phải dừng"""
    h = hashlib.sha1()
    for d in ("../nao", "../" + os.environ.get("NAO_BOSS", "nao_boss"), "."):
        for f in sorted(os.listdir(os.path.join(D, d))):
            if f.endswith(duoi) and f != "luot_thuong.json" and not f.startswith(("kiem_", "mo_", "xem_", "bang_", "tach_", "thu_", "do_", "gop_")): h.update(open(os.path.join(D, d, f), "rb").read())
    return h.hexdigest()[:12]


class NguoiDung:
    """cờ `co`: cửa sổ 1 trong 2 game vừa được đưa lên trước cùng (người dùng bấm vào). Chỉ nhìn thứ tự cửa sổ"""
    def __init__(self, pids): self.pids, self.co = set(pids), None; threading.Thread(target=self._vong, daemon=True).start()
    def _truoc(self):
        import Quartz
        for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements, 0) or ():
            if w.get("kCGWindowLayer") == 0 and w.get("kCGWindowOwnerPID") != os.getpid(): return w.get("kCGWindowOwnerPID")
    def _vong(self):
        cu = self._truoc()
        while True:
            time.sleep(1); x = self._truoc()
            if x in self.pids and cu is not None and cu not in self.pids: self.co = x
            cu = x


def can(kq, ten):
    for k in (kq if isinstance(kq, tuple) else (kq,)):
        if not k.get("ok"): raise Hong(f"{ten}: {k}")
    return kq


def tom_mang(L):
    """10 vòng gần nhất: khoảng hở gói server lúc ở trong trận (mỗi vòng chỉ ~0,7 s) + trễ khứ hồi"""
    L = [x for x in L[-10:] if x]; t = [x["tre"] for x in L if x["tre"]]
    return f"{len(L)} vòng, {sum(x['ho'] for x in L)} khoảng hở > 0,25 s, lớn nhất {max((x['ho_max'] for x in L), default=0)} s, trễ khứ hồi lớn nhất {round(1000 * max(t)) if t else '?'} ms"


T_CU = [None]                                                  # giờ bắt đầu vòng trước: đo NHỊP THẬT giữa 2 lần bắt đầu vòng (tính cả đóng / mở bản ghi)


def mot_vong(a, b, n, ar):
    """1 lần vào trận -> dict nhật ký; ms = mốc từng khâu. 2 nick luôn làm song song, chỉ chờ nhau ở chỗ bắt buộc"""
    ma_vong = time.strftime("%Y%m%d_%H%M%S"); goc = os.path.join(GHI, ma_vong); t0 = tr = time.perf_counter(); r = {"vong": n, "luc": ma_vong, "loai": None, "ms": {}, "nhip_ms": T_CU[0] and round(1000 * (t0 - T_CU[0]))}; T_CU[0] = t0; giu = False; anh = None
    def moc(ten):
        nonlocal tr
        t = time.perf_counter(); r["ms"][ten] = round(1000 * (t - tr)); tr = t
    try:
        can(ca_hai(a, b, "mo", 10, file=goc), "mở bộ ghi"); moc("mo_ghi")
        can(ca_hai(a, b, "ve_sanh", 60), "về sảnh"); moc("ve_sanh")
        b.gui("mo_ma"); kq = a.goi("tao_phong", 30); mk = b.nhan(15); can(kq, "tạo phòng"); can(mk, "mở hộp mã"); moc("tao_phong + mở hộp mã")
        can(b.goi("vao_ma", 20, ma=kq["ma"]), f"{b.ten} vào {kq['ma']}"); moc("khách vào phòng")
        a.gui("cho_du", ten=b.ten); can(b.goi("san_sang", 10), "sẵn sàng"); can(a.nhan(10), "chờ đủ người"); moc("sẵn sàng")
        b.gui("nhan", han=8, mo_san=True); can(a.goi("f5", 15), "F5"); moc("F5 → vào trận"); a.gui("nhan", han=6, mo_san=True); x, y = can((a.nhan(15), b.nhan(15)), "nhận bàn"); moc("nhận bàn")
        loai = {x["ban"], y["ban"]}; r["loai"] = "thuong" if loai == {"thuong"} else "boss" if "boss" in loai else "chua_ro"; r["ly_do"] = x["ly_do"]; r["chu"] = x["chu"]; r["nguoi"] = x["nguoi"]
        if r["loai"] == "thuong":
            p, q = can(ca_hai(a, b, "thoat", 20), "thoát"); moc("thoát"); r["thoat"] = [p, q]; r["mang"] = p.get("mang"); r["vong_ms"] = round(1000 * (time.perf_counter() - t0)); return r
        giu = True; ar.mang.append(x["mang"]); log("mạng trước trận boss:", tom_mang(ar.mang)); ca_hai(a, b, "dong_hop", 5); anh = subprocess.Popen([sys.executable, os.path.join(D, "chup_anh.py"), goc + "_anh", f"{a.pid}:{a.ten}", f"{b.pid}:{b.ten}"])
        log(f"vòng {n}: {r['loai'].upper()} -> Ở LẠI CHƠI. {x['ly_do']} | {x} | {y}"); a.tin.clear(); b.tin.clear(); a.gui("choi", anh=goc + "_anh"); b.gui("choi"); r["kq"] = []
        while len(r["kq"]) < 2 and time.perf_counter() - t0 < 600:
            if not ar.nd_co: ar.nd_co = (ar.nd and ar.nd.co) or next((m.ten for m in (a, b) if any(x["tin"] == "nguoi_dung" for x in list(m.tin))), None)
            if ar.nd_co and not r.get("nguoi_dung"): r["nguoi_dung"] = ar.nd_co; a.p.stdin.write('{"lenh": "ngung"}\n'); b.p.stdin.write('{"lenh": "ngung"}\n'); a.p.stdin.flush(); b.p.stdin.flush(); log("người dùng bấm vào game", ar.nd_co, ": nhả phím, dừng")
            m = (a, b)[len(r["kq"])]
            d = m.nhan(0.1)
            if not str(d.get("ly_do")).startswith("quá 0.1"): r["kq"].append(d)
        r["tin"] = [x for m in (a, b) for x in m.tin if x["tin"] != "phim_lech"]; r["file"] = os.path.basename(goc); log("kết quả", *r["kq"])
        for _ in range(80):                                     # chờ màn kết quả về phòng / sảnh
            x, y = ca_hai(a, b, "tt", 10)
            if 4 not in (x["man"], y["man"]): break
            time.sleep(0.5)
        r["vong_ms"] = round(1000 * (time.perf_counter() - t0)); return r
    except Hong: giu = giu or ar.giu; raise
    finally:
        if anh: anh.terminate(); anh.wait()
        ca_hai(a, b, "dong", 15, xoa=not giu and not ar.giu)


def main(ar):
    ab = ar.ab.split(",") if ar.ab else [ar.nao]; ar.nao = ab[0]
    for n in ab:
        if not os.path.exists(os.path.join(D, "..", n, "vong_boss.py")): sys.exit(f"không có não {n}")
    os.environ["NAO_BOSS"] = ar.nao; log("não boss:", ar.nao)
    if os.path.exists(DUNG): os.remove(DUNG)
    ar.nd = NguoiDung((ar.chu, ar.khach)) if ar.dung_khi_mo_cua_so else None; ar.nd_co = None; ban = ma_ban(); ban_js = ma_ban((".json",)); log("bản code", ban); lien = lien_max = guc = 0; ds_guc = []; truot = dh = 0; ar.mang = []; t_cb = 0
    a, b = May(ar.chu, ar.ten_chu, log), May(ar.khach, ar.ten_khach, log); so = boss = hong = 0; ly = "đủ số lần vào"
    try:
        while so < ar.so:
            if os.path.exists(DUNG): ly = "có file DUNG"; break
            try: r = mot_vong(a, b, so + 1, ar); hong = 0; so += 1; lien += 1; lien_max = max(lien_max, lien)
            except Hong as e:
                hong += 1; lien = 0; log(f"HỎNG ({hong}/5): {e}"); r = {"vong": so + 1, "luc": time.strftime("%Y%m%d_%H%M%S"), "loai": "hong", "ly_do": str(e)}
                if any(m.p.poll() is not None for m in (a, b)): ly = "tiến trình nick chết"; break
                time.sleep(2)
            r["ban"] = ban; r["nao"] = ar.nao
            with open(NHAT_KY, "a") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
            if r["loai"] == "thuong": log(f"vòng {r['vong']}: thường {r['vong_ms']} ms (nhịp {r['nhip_ms']}) | {r['ms']} thoát {[x['ms'] for x in r['thoat']]}"); ar.mang.append(r.get("mang"))
            if so % 10 == 0 and r["loai"] == "thuong": log("mạng 10 vòng:", tom_mang(ar.mang))
            if sum(bool(x) and (x["ho_max"] > 0.5 or (x["tre"] or 0) > 0.3) for x in ar.mang[-6:]) >= 2 and time.time() - t_cb > 60: t_cb = time.time(); log("CẢNH BÁO MẠNG GIẬT:", tom_mang(ar.mang))
            if r["loai"] in ("boss", "chua_ro"):
                if any(k.get("bo_do") for k in r["kq"]): ly = "rời trận giữa chừng mà bot không bấm (người dùng THOÁT RA tay / rớt mạng): không tính trận này"; break
                boss += 1; log(f"BOSS {boss}/{ar.boss}: {(r.get('chu') or {}).get('ma_map')} | vòng liền không hỏng {lien}"); guc = guc + 1 if (r["kq"] or [{}])[0].get("guc") is not None else 0
                for m in (a, b): subprocess.Popen(f"../do_dac/nang.sh {sys.executable} ../{ar.nao}/mo_don.py ban_ghi/{r['file']}_{m.ten}.jsonl.gz > ban_ghi/{r['file']}_{m.ten}.don.txt 2>&1", shell=True, cwd=D)
                ds_guc.append(guc > 0); m = (r["kq"] or [{}])[0].get("mang"); log("mạng trong trận boss:", m); r["tin"] = None
                if sum(ds_guc[-10:]) >= 3: ly = f"{a.ten} gục 3 trong 10 trận gần nhất"; break
                ha = any(k.get("boss_chet") for k in r["kq"]); truot = 0 if ha else truot + 1; dh += "DarkKnight" in str((r.get("chu") or {}).get("ma_map"))
                if ar.dung_guc and sum(ds_guc) >= ar.dung_guc: ly = f"{a.ten} gục {sum(ds_guc)} lần trong lô"; break
                if ar.dung_truot and truot >= ar.dung_truot: ly = f"{truot} trận liền không hạ được boss"; break
                if guc >= 2: ly = f"{a.ten} gục 2 trận boss liền"; break
                if any(x["tin"] == "nao_loi" for m in (a, b) for x in m.tin) or not all(k.get("ok") for k in r["kq"]): ly = "lỗi code trong trận"; break
                if ma_ban((".json",)) != ban_js: ly = "thông số .json của não bị đổi giữa lô"; break
                if len(ab) > 1 and not (boss >= ar.boss and dh >= ar.dh or boss >= max(ar.tran, ar.boss)) and not ar.nd_co and not os.path.exists(DUNG):      # A/B: trận boss kế dùng não kia (não nạp lúc mở tiến trình nick nên phải mở lại)
                    ar.nao = ab[boss % len(ab)]; a.dong(); b.dong(); os.environ["NAO_BOSS"] = ar.nao; ban = ma_ban(); ban_js = ma_ban((".json",)); T_CU[0] = None
                    a, b = May(ar.chu, ar.ten_chu, log), May(ar.khach, ar.ten_khach, log); log("đổi não boss:", ar.nao, "bản code", ban); continue
                if ma_ban() != ban: log("chú ý: có file .py bị sửa, lô vẫn chạy bản đã nạp từ đầu")
                if boss >= ar.boss and dh >= ar.dh or boss >= max(ar.tran, ar.boss): ly = f"đủ {boss} trận ở lại (boss / chưa rõ), {dh} trận Dark Hero"; break
            if not ar.nd_co and ar.nd: ar.nd_co = ar.nd.co
            if ar.nd_co: ly = f"người dùng bấm vào game {ar.nd_co}"; break
            if hong >= 5: ly = "hỏng 5 lần liền"; break
    finally:
        log(f"DỪNG: {ly}. Đã vào {so} lần, ở lại {boss}. Vòng liền không hỏng dài nhất {lien_max}"); a.dong(); b.dong()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chu", type=int, required=True); ap.add_argument("--khach", type=int, required=True); ap.add_argument("--ten-chu", default="MxD"); ap.add_argument("--ten-khach", default="xyztt")
    ap.add_argument("--so", type=int, default=60); ap.add_argument("--boss", type=int, default=1); ap.add_argument("--dh", type=int, default=0, help="đánh tiếp quá --boss tới khi có ít nhất ngần này trận Dark Hero"); ap.add_argument("--tran", type=int, default=0, help="trần số trận khi dùng --dh")
    ap.add_argument("--dung-guc", type=int, default=0, help="dừng khi nick đánh gục tổng cộng ngần này lần"); ap.add_argument("--dung-truot", type=int, default=0, help="dừng khi ngần này trận liền không hạ được boss")
    ap.add_argument("--nao", default="san_boss/ban_ghi/dong_bang_1ceffab7/moi_1ceffab7", help="thư mục não boss trong Bot_auto; mặc định = nao_boss_moi đóng băng ở commit 0ee0404 (kèm mon/, nao/), CẦN bộ ô mới (xep_boss.py PID bo moi). Lùi: san_boss/ban_ghi/nao_dong_bang/moi_5ba59ccd + xep_boss.py PID bo cu"); ap.add_argument("--ab", default="", help="2 thư mục não cách nhau dấu phẩy: đổi não sau mỗi trận boss để so cùng thời điểm"); ap.add_argument("--giu", action="store_true", help="giữ bản ghi cả bàn thường"); ap.add_argument("--dung-khi-mo-cua-so", action="store_true", help="cửa sổ game lên trước cùng là dừng (mặc định không)"); ap.add_argument("--cho-xem", action="store_true", help="mặc định rồi, giữ cho dễ gọi")
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143)); main(ap.parse_args())
