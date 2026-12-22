"""VÒNG TÌM BOSS (người dùng đồng ý 19/12/2026): nick đánh (BLUEE) tạo phòng Đại chiến, 1-3 nick phụ vào bằng mã phòng, vào trận, nhận bàn bằng bộ nhớ.

    python tim_boss.py --chu 26282 --khach 54943[:xyztt] [PID:TÊN ...] [--so 60] [--boss 1] [--giu] [--dung-khi-mo-cua-so] [--nao nao_boss_moi | --ab NAO_A,NAO_B]
Bàn thường (MỌI nick cùng thấy chữ ký bàn thường, qua 3 gói trạng thái liền) -> cùng thoát, tạo lại. Còn lại (boss / chưa rõ / các nick thấy khác nhau) -> Ở LẠI, cùng
chơi não né tới hết trận, ghi thô + ảnh. Dừng: đủ --so lần vào, đủ --boss trận boss, hỏng 5 lần liền, có file DUNG, Ctrl+C / SIGTERM,
Bớt / thêm nick phụ giữa chừng: file BO_NICK (xem THEM_NICK.md, lớp Phu).
người dùng BẤM PHÍM hướng trong game (nick.py CanhPhim). Người dùng mở cửa sổ game lên xem thì KHÔNG dừng (--dung-khi-mo-cua-so: dừng như cũ).
Kết quả: ban_ghi/<giờ>_<nick>.jsonl.gz + thư mục ảnh (chỉ giữ của trận ở lại), nhat_ky.jsonl mỗi vòng 1 dòng.
"""
import argparse, hashlib, json, os, random, shlex, signal, subprocess, sys, threading, time
from dieu_phoi import May, tat_ca, ten_nick, D, GHI
DUNG = os.path.join(D, "DUNG"); BO_NICK = os.path.join(D, "BO_NICK"); NHAT_KY = os.path.join(D, "nhat_ky.jsonl")


def log(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


BO_DH = os.path.join(D, "BO_DARK_HERO")      # có file này thì gặp Dark Hero là thoát ngay như bàn thường, chỉ đánh Super Fighter (người dùng 20/12 ~06:57: tạm thời). Xoá file = đánh lại; xét mỗi vòng, không cần bật lại tool

CHUP = os.path.join(D, "CHUP_ANH")           # có file này mới chụp ảnh trong trận boss (1-1,7 GB / giờ); mặc định TẮT khi cày, chỉ bật khi thử não mới (20/12 14:54, phiên HLM36 chuyển lời người dùng). Xét mỗi trận


class Hong(Exception):
    """ai = tên nick gây hỏng (None = không rõ / nhiều nick)"""
    ai = None


def ma_ban(duoi=(".py", ".json")):
    """dấu vân tay code (nao + nao_boss + san_boss): cả lô phải cùng 1 bản. Code .py đã nạp từ đầu lô nên sửa file giữa chừng không ảnh hưởng; file .json
    được đọc lại mỗi trận nên đổi là phải dừng"""
    h = hashlib.sha1()
    for d in ("../nao", "../" + os.environ.get("NAO_BOSS", "nao_boss"), "."):
        for f in sorted(os.listdir(os.path.join(D, d))):
            if f.endswith(duoi) and f != "luot_thuong.json" and not f.startswith(("kiem_", "mo_", "xem_", "bang_", "tach_", "thu_", "do_", "gop_")): h.update(open(os.path.join(D, d, f), "rb").read())
    return h.hexdigest()[:12]


def khoang(x):
    """"5-10" -> (5.0, 10.0); "10" -> (10.0, 10.0); "0" -> None (thoát ngay)"""
    a = [float(z) for z in str(x).split("-")]; return (a[0], a[-1]) if a[-1] > 0 else None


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


def can(kq, ten, ds=()):
    """kq = 1 câu trả lời hoặc nhiều câu theo thứ tự nick ds; có câu hỏng -> Hong ghi rõ nick nào"""
    kq_ = kq if isinstance(kq, tuple) else (kq,); hong = [(m.ten if m else None, k) for m, k in zip(list(ds) or [None] * len(kq_), kq_) if not k.get("ok")]
    if hong: e = Hong(f"{ten}: " + "; ".join(f"{t + ' ' if t else ''}{k}" for t, k in hong)); e.ai = hong[0][0] if len(hong) == 1 else None; raise e
    return kq


def tom_mang(L):
    """10 vòng gần nhất: khoảng hở gói server lúc ở trong trận (mỗi vòng chỉ ~0,7 s) + trễ khứ hồi"""
    L = [x for x in L[-10:] if x]; t = [x["tre"] for x in L if x["tre"]]
    return f"{len(L)} vòng, {sum(x['ho'] for x in L)} khoảng hở > 0,25 s, lớn nhất {max((x['ho_max'] for x in L), default=0)} s, trễ khứ hồi lớn nhất {round(1000 * max(t)) if t else '?'} ms"


T_CU = [None]                                                  # giờ bắt đầu vòng trước: đo NHỊP THẬT giữa 2 lần bắt đầu vòng (tính cả đóng / mở bản ghi)


def mot_vong(a, B, n, ar):
    """1 lần vào trận -> dict nhật ký; ms = mốc từng khâu. a = nick đánh (chủ phòng), B = các nick phụ. Mọi nick luôn làm song song, chỉ chờ nhau ở chỗ bắt buộc"""
    ma_vong = time.strftime("%Y%m%d_%H%M%S"); goc = os.path.join(GHI, ma_vong); t0 = tr = time.perf_counter(); r = {"vong": n, "luc": ma_vong, "loai": None, "ms": {}, "nhip_ms": T_CU[0] and round(1000 * (t0 - T_CU[0])), "nick": [m.ten for m in (a, *B)]}; T_CU[0] = t0; giu = False; anh = None; tc = (a, *B); B = tuple(B)
    def moc(ten):
        nonlocal tr
        t = time.perf_counter(); r["ms"][ten] = round(1000 * (t - tr)); tr = t
    try:
        can(tat_ca(tc, "mo", 10, file=goc), "mở bộ ghi", tc); moc("mo_ghi")
        can(tat_ca(tc, "ve_sanh", 60), "về sảnh", tc); moc("ve_sanh")
        for b in B: b.gui("mo_ma")
        kq = a.goi("tao_phong", 30, giu=len(tc)); mk = tuple(b.nhan(15) for b in B); can(kq, "tạo phòng", (a,)); can(mk, "mở hộp mã", B); moc("tao_phong + mở hộp mã")
        mau = dict(zip([m.ten for m in tc], ar.mau_doi)) if len(ar.mau_doi) >= len(tc) else {}
        if mau: a.gui("mau_doi", o=mau[a.ten])
        r["vao"] = [kq["ma"], [k.get("lan") for k in can(tat_ca(B, "vao_ma", 20, ma=kq["ma"]), f"vào {kq['ma']}", B)]]; moc("khách vào phòng")
        if mau:
            for b in B: b.gui("mau_doi", o=mau[b.ten])
            r["doi"] = [(k.get("doi"), k.get("dung"), k.get("bam")) for k in (m.nhan(6) for m in tc)]; moc("màu đội")
            if not all(x[1] for x in r["doi"]): log("MÀU ĐỘI chưa đúng:", r["nick"], r["doi"])
        a.gui("cho_du", ten=[b.ten for b in B]); can(tat_ca(B, "san_sang", 10), "sẵn sàng", B); can(a.nhan(10), "chờ đủ người", (a,)); moc("sẵn sàng")
        o_lai = ar.o_lai and random.uniform(*ar.o_lai)      # 0 = thoát ngay; mở sẵn hộp thoát chỉ khi định thoát ngay
        for b in B: b.gui("nhan", han=8, mo_san=not o_lai)
        can(a.goi("f5", 15), "F5", (a,)); moc("F5 → vào trận"); a.gui("nhan", han=6, mo_san=not o_lai); X = can(tuple(m.nhan(15) for m in tc), "nhận bàn", tc); x = X[0]; moc("nhận bàn")
        loai = {k["ban"] for k in X}; r["loai"] = "thuong" if loai == {"thuong"} else "boss" if "boss" in loai else "chua_ro"; r["ly_do"] = x["ly_do"]; r["chu"] = x["chu"]; r["nguoi"] = x["nguoi"]
        if r["loai"] == "thuong" and o_lai:
            O = can(tat_ca(tc, "o_lai", o_lai + 8, giay=o_lai), "ở lại", tc); moc("ở lại"); r["o_lai"] = [(k["o"], k["ly_do"]) for k in O]
            if any(k["ban"] == "boss" for k in O): r["loai"] = "boss"; r["ly_do"] = "boss hiện trễ"
        if r["loai"] == "boss" and os.path.exists(BO_DH) and any("DarkKnight" in str((k.get("chu") or {}).get("ma_map")) for k in X): r["loai"] = "bo_dh"
        if r["loai"] in ("thuong", "bo_dh"):
            r["thoat"] = list(can(tat_ca(tc, "thoat", 20), "thoát", tc)); moc("thoát"); r["mang"] = r["thoat"][0].get("mang"); r["vong_ms"] = round(1000 * (time.perf_counter() - t0)); return r
        giu = True; ar.mang.append(x["mang"]); log("mạng trước trận boss:", tom_mang(ar.mang)); tat_ca(tc, "dong_hop", 5); r["anh"] = os.path.exists(CHUP)
        if r["anh"]: anh = subprocess.Popen([sys.executable, os.path.join(D, "chup_anh.py"), goc + "_anh", *(f"{m.pid}:{m.ten}" for m in tc)])
        log(f"vòng {n}: {r['loai'].upper()} -> Ở LẠI CHƠI. {x['ly_do']} |", " | ".join(map(str, X)))
        for m in tc: m.tin.clear()
        vang = None if ar.vang_cho == "phu" else [x for x in ar.vang_cho.split(",") if x]; a.gui("choi", anh=goc + "_anh" if r["anh"] else None, vang=vang); r["kq"] = []
        for b in B: b.gui("choi", vang=vang, vao=dict(zip([x.ten for x in B], ar.vao_danh)).get(b.ten), giu_sam=b.ten in ar.giu_sam, danh_chinh=b.ten in ar.danh_chinh, sam_tre=ar.sam_tre.get(b.ten, 0.0))
        while len(r["kq"]) < len(tc) and time.perf_counter() - t0 < 600:
            if not ar.nd_co: ar.nd_co = (ar.nd and ar.nd.co) or next((m.ten for m in tc if any(x["tin"] == "nguoi_dung" for x in list(m.tin))), None)
            if ar.nd_co and not r.get("nguoi_dung"):
                r["nguoi_dung"] = ar.nd_co; log("người dùng bấm vào game", ar.nd_co, ": nhả phím, dừng")
                for m in tc:
                    try: m.p.stdin.write('{"lenh": "ngung"}\n'); m.p.stdin.flush()
                    except OSError: pass                      # tiến trình nick đó đã chết
            d = tc[len(r["kq"])].nhan(0.1)
            if not str(d.get("ly_do")).startswith("quá 0.1"): r["kq"].append(d)
        r["tin"] = [x for m in tc for x in m.tin if x["tin"] != "phim_lech"]; r["file"] = os.path.basename(goc); log("kết quả", *r["kq"])
        for _ in range(80):                                     # chờ màn kết quả về phòng / sảnh
            if 4 not in [k.get("man") for k in tat_ca([m for m in tc if m.p.poll() is None], "tt", 10)]: break
            time.sleep(0.5)
        r["vong_ms"] = round(1000 * (time.perf_counter() - t0)); return r
    except Hong: giu = giu or ar.giu; raise
    finally:
        if anh: anh.terminate(); anh.wait()
        tat_ca([m for m in tc if m.p.poll() is None], "dong", 15, xoa=not giu and not ar.giu)


def ke_ruong(r):
    """1 dòng: túi đỏ lúc gục mỗi nick ăn mấy cái (theo bộ nhớ, nick nào gần túi nhất lúc nó mất), ai gục trước khi boss gục. None nếu trận không hạ boss"""
    k = next((k["tui_guc"] for k in r.get("kq") or () if k.get("tui_guc")), None)
    if not k: return None
    return f"túi đỏ lúc gục {k['roi']}: " + ", ".join(f"{t} {n}" for t, n in k["an"].items()) + f", bỏ lại {k['con']}" + (f", bị từ chối {k['tu_choi']}" if k["tu_choi"] else "") + "".join(f", {t} gục giây {z['guc']}" for t, z in zip(r["nick"], r["kq"]) if z.get("guc") is not None)


def ruong_anh(luc, chinh, ha):
    """dòng RƯƠNG: còn sót túi đỏ không + nick nào CÓ rương, theo dòng chat trên ảnh của từng nick (do_tui.py). Chạy riêng, xong thì ghi, không giữ vòng chơi"""
    if not ha: return log("RƯƠNG", luc, "không hạ boss")
    try: x = subprocess.run(["../do_dac/nang.sh", sys.executable, "do_tui.py", f"ban_ghi/{luc}_{chinh}.jsonl.gz"], cwd=D, capture_output=True, text=True, timeout=600, env={**os.environ, "CHINH": chinh}).stdout.splitlines()
    except (OSError, subprocess.SubprocessError) as e: x = [repr(e)]
    log("RƯƠNG", luc, x[0] if x else "không đọc được")


class Phu:
    """các nick phụ: nick hỏng 3 vòng liền hoặc chết tiến trình thì để riêng (còn ít nhất 1 nick phụ khác), 5 phút sau thử lại; tự rời trận / rớt mạng thì để riêng hẳn tới hết lô (có thể người dùng đang cầm).
    File BO_NICK trong san_boss/ (mỗi dòng 1 tên): nick có tên bị bỏ ra từ vòng kế, xoá dòng thì được thêm lại"""
    THU_LAI = 300
    def __init__(self, ar, ds): self.ar, self.ds = ar, ds; self.hong = {}; self.nghi = {}; self.may = {}; self.a = None

    def nhom(self): return [self.ar.ten_chu, *self.may]
    def _bao_nhom(self):
        for m in (self.a, *self.may.values()): m.goi("nhom", 5, ds=self.nhom())

    def bo(self):
        try: return {x.strip() for x in open(BO_NICK)} - {""}
        except OSError: return set()

    def mo(self):
        """mở tiến trình mọi nick đang dùng -> nick đánh"""
        bo = self.bo(); dung = [x for x in self.ds if time.time() >= self.nghi.get(x[1], 0) and x[1] not in bo] or self.ds[:1]; nhom = [self.ar.ten_chu, *(t for _, t in dung)]
        self.a = May(self.ar.chu, self.ar.ten_chu, log, nhom); self.may = {t: May(p, t, log, nhom) for p, t in dung}; log("nhóm:", *nhom); return self.a

    def xet(self):
        """gọi đầu mỗi vòng: bỏ ra / thêm lại theo file BO_NICK và giờ nghỉ"""
        bo = self.bo(); doi = False
        for t in [t for t in self.may if t in bo]:
            if len(self.may) > 1: self.cat(t, "có tên trong BO_NICK", 0); doi = True
        for p, t in self.ds:
            if t not in self.may and t not in bo and time.time() >= self.nghi.get(t, 0): log(f"thêm lại nick phụ {t}"); self.nghi.pop(t, None); self.hong.pop(t, None); self.may[t] = May(p, t, log, self.nhom() + [t]); doi = True
        if doi: self.may = {t: self.may[t] for _, t in self.ds if t in self.may}; self._bao_nhom(); log("nhóm:", *self.nhom())
        return tuple(self.may.values())

    def cat(self, t, ly, nghi):
        log(f"BỎ RA nick phụ {t}: {ly}" + (f", thử lại sau {nghi} s" if 0 < nghi < 1e6 else "")); self.nghi[t] = time.time() + nghi; self.may.pop(t).dong()      # đóng hẳn rồi mới đi tiếp: nhả kết nối đọc bộ nhớ (1 khách / nick)

    def loi(self, e):
        """1 vòng hỏng -> True nếu do nick phụ và đã xử lý (không tính vào 5 lần hỏng liền của lô)"""
        chet = [t for t, m in self.may.items() if m.p.poll() is not None]; ai = chet[0] if chet else e.ai
        if ai not in self.may: return False
        self.hong[ai] = self.hong.get(ai, 0) + 1
        if len(self.may) < 2 or not chet and self.hong[ai] < 3: return False
        self.cat(ai, f"tiến trình nick chết ({e})" if chet else f"hỏng {self.hong[ai]} lần liền: {e}", self.THU_LAI); self._bao_nhom(); return True

    def dong(self):
        ds = [threading.Thread(target=m.dong) for m in (self.a, *self.may.values())]; [t.start() for t in ds]; [t.join() for t in ds]


def main(ar):
    ab = ar.ab.split(",") if ar.ab else [ar.nao]; ar.nao = ab[0]
    for n in ab:
        if not os.path.exists(os.path.join(D, "..", n, "vong_boss.py")): sys.exit(f"không có não {n}")
    os.environ["NAO_BOSS"] = ar.nao; log("não boss:", ar.nao)
    if os.path.exists(DUNG): os.remove(DUNG)
    ar.nd = NguoiDung((ar.chu, *(p for p, _ in ar.khach))) if ar.dung_khi_mo_cua_so else None; ar.nd_co = None; ban = ma_ban(); ban_js = ma_ban((".json",)); log("bản code", ban); lien = lien_max = guc = 0; ds_guc = []; truot = dh = 0; ar.mang = []; t_cb = 0
    phu = Phu(ar, ar.khach); a = phu.mo(); B = tuple(phu.may.values()); so = boss = hong = 0; ly = "đủ số lần vào"
    try:
        while so < ar.so:
            if os.path.exists(DUNG): ly = "có file DUNG"; break
            B = phu.xet()
            try: r = mot_vong(a, B, so + 1, ar); hong = 0; so += 1; lien += 1; lien_max = max(lien_max, lien); phu.hong.clear()
            except Hong as e:
                hong += 1; lien = 0; log(f"HỎNG ({hong}/5): {e}"); r = {"vong": so + 1, "luc": time.strftime("%Y%m%d_%H%M%S"), "loai": "hong", "ly_do": str(e)}
                if phu.loi(e) or "NGƯỜI LẠ" in str(e): hong = 0
                if any(m.p.poll() is not None for m in (a, *phu.may.values())): ly = "tiến trình nick chết"; break
                time.sleep(2)
            r["ban"] = ban; r["nao"] = ar.nao
            with open(NHAT_KY, "a") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
            if r["loai"] in ("thuong", "bo_dh"): log(f"vòng {r['vong']}: {'thường' if r['loai'] == 'thuong' else 'BỎ DARK HERO'} {r['vong_ms']} ms (nhịp {r['nhip_ms']}) | {r['ms']} đội {r.get('doi')} thoát {[x['ms'] for x in r['thoat']]}"); ar.mang.append(r.get("mang"))
            if so % 10 == 0 and r["loai"] == "thuong": log("mạng 10 vòng:", tom_mang(ar.mang))
            if sum(bool(x) and (x["ho_max"] > 0.5 or (x["tre"] or 0) > 0.3) for x in ar.mang[-6:]) >= 2 and time.time() - t_cb > 60: t_cb = time.time(); log("CẢNH BÁO MẠNG GIẬT:", tom_mang(ar.mang))
            if r["loai"] in ("boss", "chua_ro"):
                for m, k in list(zip(B, r["kq"][1:])):           # nick phụ trục trặc trong trận: để riêng, lô chạy tiếp
                    if len(phu.may) > 1 and not ar.nd_co and (k.get("bo_do") or not k.get("ok")): phu.cat(m.ten, "rời trận giữa chừng mà bot không bấm (người dùng thoát tay / rớt mạng)" if k.get("bo_do") else f"lỗi trong trận: {k.get('ly_do')}", 1e9 if k.get("bo_do") else phu.THU_LAI); phu._bao_nhom(); k["bo_qua"] = True
                kq_tot = [k for k in r["kq"] if not k.get("bo_qua")]; log("VÀO ĐÁNH CHUNG:", r["file"], *(f"{m.ten} lúc còn {k['vao_danh']} s, dính {k.get('dinh')}, gục {k.get('guc')};" for m, k in zip(B, r["kq"][1:]) if k.get("vao_danh")), "HẠ ĐƯỢC" if any(k.get("boss_chet") for k in r["kq"]) else "KHÔNG hạ") if any(k.get("vao_danh") for k in r["kq"]) else None; log("túi theo vị trí (2 nick đứng sát nhau thì hay ghi nhầm người, đúng là dòng RƯƠNG):", r["file"], ke_ruong(r) or "không hạ boss"); r.get("anh") and threading.Thread(target=ruong_anh, args=(r["file"], a.ten, any(k.get("boss_chet") for k in r["kq"])), daemon=True).start()
                if any(k.get("bo_do") for k in kq_tot): ly = "rời trận giữa chừng mà bot không bấm (người dùng THOÁT RA tay / rớt mạng): không tính trận này"; break
                boss += 1; log(f"BOSS {boss}/{ar.boss}: {(r.get('chu') or {}).get('ma_map')} | vòng liền không hỏng {lien}"); guc = guc + 1 if (r["kq"] or [{}])[0].get("guc") is not None else 0
                for m in (a, *B): subprocess.Popen(f"../do_dac/nang.sh {sys.executable} ../{ar.nao}/mo_don.py {shlex.quote('ban_ghi/' + r['file'] + '_' + m.ten + '.jsonl.gz')} > {shlex.quote('ban_ghi/' + r['file'] + '_' + m.ten + '.don.txt')} 2>&1", shell=True, cwd=D)
                ds_guc.append(guc > 0); m = (r["kq"] or [{}])[0].get("mang"); log("mạng trong trận boss:", m); r["tin"] = None
                if sum(ds_guc[-10:]) >= 3: ly = f"{a.ten} gục 3 trong 10 trận gần nhất"; break
                ha = any(k.get("boss_chet") for k in r["kq"]); truot = 0 if ha else truot + 1; dh += "DarkKnight" in str((r.get("chu") or {}).get("ma_map"))
                if ar.dung_guc and sum(ds_guc) >= ar.dung_guc: ly = f"{a.ten} gục {sum(ds_guc)} lần trong lô"; break
                if ar.dung_truot and truot >= ar.dung_truot: ly = f"{truot} trận liền không hạ được boss"; break
                if guc >= 2: ly = f"{a.ten} gục 2 trận boss liền"; break
                if any(x["tin"] == "nao_loi" for m in (a, *B) for x in m.tin) or not all(k.get("ok") for k in kq_tot): ly = "lỗi code trong trận"; break
                if ma_ban((".json",)) != ban_js: ly = "thông số .json của não bị đổi giữa lô"; break
                if len(ab) > 1 and not (boss >= ar.boss and dh >= ar.dh or boss >= max(ar.tran, ar.boss)) and not ar.nd_co and not os.path.exists(DUNG):      # A/B: trận boss kế dùng não kia (não nạp lúc mở tiến trình nick nên phải mở lại)
                    ar.nao = ab[boss % len(ab)]; phu.dong(); os.environ["NAO_BOSS"] = ar.nao; ban = ma_ban(); ban_js = ma_ban((".json",)); T_CU[0] = None
                    a = phu.mo(); log("đổi não boss:", ar.nao, "bản code", ban); continue
                if ma_ban() != ban: log("chú ý: có file .py bị sửa, lô vẫn chạy bản đã nạp từ đầu")
                if boss >= ar.boss and dh >= ar.dh or boss >= max(ar.tran, ar.boss): ly = f"đủ {boss} trận ở lại (boss / chưa rõ), {dh} trận Dark Hero"; break
            if not ar.nd_co and ar.nd: ar.nd_co = ar.nd.co
            if ar.nd_co: ly = f"người dùng bấm vào game {ar.nd_co}"; break
            if hong >= 5: ly = "hỏng 5 lần liền"; break
    finally:
        log(f"DỪNG: {ly}. Đã vào {so} lần, ở lại {boss}. Vòng liền không hỏng dài nhất {lien_max}"); phu.dong()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chu", type=int, required=True)
    ap.add_argument("--khach", nargs="+", required=True, metavar="PID[:TÊN]", help="1 tới 3 nick phụ, vd 54943 34889; không ghi tên thì đọc từ bộ nhớ")
    ap.add_argument("--ten-chu", default=None, help="mặc định đọc tên từ bộ nhớ game, nick phụ cũng vậy")
    ap.add_argument("--o-lai", type=khoang, default="0", help="bàn thường: đứng yên ngẫu nhiên chừng này giây, 1 số hoặc khoảng; 0 = thoát ngay")
    ap.add_argument("--danh-chinh", default=".xHL", help="tên nick phụ đánh y như nick đánh chính từ đầu trận, cách nhau dấu phẩy (người dùng 20/12 ~09:40); nick phụ còn lại chỉ né + nhặt")
    ap.add_argument("--sam-tre", default=".xHL:15", help="TÊN:GIÂY cách nhau dấu phẩy: nick phụ đánh bật Sâm lúc trận được ngần này giây (người dùng 20/12 ~09:45: nối tiếp Sâm 15 s của nick đánh chính)")
    ap.add_argument("--vao-danh", default="", help="999 = đánh ngay từ đầu trận; trận boss còn ngần này giây mà boss chưa gục thì nick phụ 1, 2, 3 vào đánh chung (Sâm + xả món); để trống = nick phụ chỉ né")
    ap.add_argument("--giu-sam", default=".Marcelina", help="tên nick phụ vẫn đánh nhưng giữ Sâm tới lúc boss gục mới bấm để chạy nhặt túi, cách nhau dấu phẩy; để trống = ai cũng bấm Sâm đầu trận")
    ap.add_argument("--vang-cho", default="phu", help="nick được ưu tiên vàng lẻ sau khi boss gục (nhóm 3 nick trở lên): phu = mọi nick phụ, hoặc tên cách nhau dấu phẩy; để trống = chia như cũ")
    ap.add_argument("--mau-doi", default="0,5,1,3", help="ô màu đội của nick đánh, phụ 1, phụ 2, phụ 3 (0 đỏ, 1 vàng, 2 cam, 3 lá, 4 ngọc, 5 lam, 6 tím, 7 hồng); để trống = không đổi màu")
    ap.add_argument("--so", type=int, default=60)
    ap.add_argument("--boss", type=int, default=1)
    ap.add_argument("--dh", type=int, default=0, help="đánh tiếp quá --boss tới khi có ít nhất ngần này trận Dark Hero")
    ap.add_argument("--tran", type=int, default=0, help="trần số trận khi dùng --dh")
    ap.add_argument("--dung-guc", type=int, default=0, help="dừng khi nick đánh gục tổng cộng ngần này lần")
    ap.add_argument("--dung-truot", type=int, default=0, help="dừng khi ngần này trận liền không hạ được boss")
    ap.add_argument("--nao", default="san_boss/ban_ghi/dong_bang_1ceffab7/moi_1ceffab7", help="thư mục não boss trong Bot_auto; mặc định = nao_boss_moi đóng băng ở commit 0ee0404 (kèm mon/, nao/), CẦN bộ ô mới (xep_boss.py PID bo moi). Lùi: san_boss/ban_ghi/nao_dong_bang/moi_5ba59ccd + xep_boss.py PID bo cu")
    ap.add_argument("--ab", default="", help="2 thư mục não cách nhau dấu phẩy: đổi não sau mỗi trận boss để so cùng thời điểm")
    ap.add_argument("--giu", action="store_true", help="giữ bản ghi cả bàn thường")
    ap.add_argument("--dung-khi-mo-cua-so", action="store_true", help="cửa sổ game lên trước cùng là dừng (mặc định không)")
    ap.add_argument("--cho-xem", action="store_true", help="mặc định rồi, giữ cho dễ gọi")
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143)); ar = ap.parse_args(); ar.khach = [(int(p), t or ten_nick(int(p))) for p, _, t in (x.partition(":") for x in ar.khach)]; ar.ten_chu = ar.ten_chu or ten_nick(ar.chu)
    ar.vao_danh = [float(x) for x in ar.vao_danh.split(",") if x.strip()]
    ar.danh_chinh = [x.strip() for x in ar.danh_chinh.split(",") if x.strip()]
    ar.sam_tre = {t.strip(): float(g) for t, _, g in (x.rpartition(":") for x in ar.sam_tre.split(",") if x.strip())}
    ar.giu_sam = [x.strip() for x in ar.giu_sam.split(",") if x.strip()]
    ar.mau_doi = [int(x) for x in ar.mau_doi.split(",") if x.strip()]
    log("nick:", (ar.chu, ar.ten_chu), *ar.khach)
    if None in [ar.ten_chu, *(t for _, t in ar.khach)] or len({ar.ten_chu, *(t for _, t in ar.khach)}) != len(ar.khach) + 1 or len({ar.chu, *(p for p, _ in ar.khach)}) != len(ar.khach) + 1: sys.exit("không đọc được tên nick (game chưa mở bằng mo_game.sh / chưa đăng nhập / đang có tool khác đọc), hoặc trùng nick; ghi tay được: --khach PID:TÊN")
    main(ar)
