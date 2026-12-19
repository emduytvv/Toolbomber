"""Chấm bản đồ nguy trên bản ghi: với mỗi ô THẬT SỰ có tia, trước đó 0,3 / 0,5 / 1,0 / 2,0 s bản đồ đã báo chưa.

    python nao/kiem_nguy.py [FILE.jsonl.gz ...]       # mặc định: mọi file trong do_dac/ban_ghi/ (file ghi dở vẫn đọc phần đã có)
      --json FILE        lưu kết quả; --ca N   in tối đa N ca sót mỗi mốc (mặc định 40)
Chạy đúng đường tính của bot (Ban -> Tam -> nguy.tinh) từng mẫu, chỉ dùng mẫu TRƯỚC thời điểm chấm (không nhìn trước). Không đụng game.
"""
import argparse, bisect, gc, glob, gzip, json, os, statistics, sys, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kieu import SoDo, KE
from doc import NguonPhatLai
from ban import Ban
from tam import Tam
import nguy

MOC = (0.3, 0.5, 1.0, 2.0)
THU_MUC_GHI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "do_dac", "ban_ghi")


def pt(xs, p):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(len(xs) * p))] if xs else None


def chay_file(file, so, che_pw=False, bo_bst=False):
    """-> danh sách trận; mỗi trận: dict(snap=[(t, lich)], tia=[(t,c,r)], bong={id:...}, no={id:...}, quan_sat, thoi_gian)"""
    gc.disable()          # giữ nhiều ảnh chụp lịch nguy trong RAM: GC sẽ làm lệch số đo thời gian tính (bot thật không giữ gì)
    ng = NguonPhatLai(file, toc=0, che_pw=che_pw, bo_bst=bo_bst); ban = Ban(so); tam = Tam(so)
    trans = []; cur = None; tg = []; dem_cu = {}; bat_dau = {}
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        t0 = time.perf_counter()
        sks = ban.cap_nhat(m); t1 = time.perf_counter()
        if any(s.loai == "tran_moi" for s in sks):
            if cur: cur["quan_sat"] = list(tam.quan_sat)
            dem_cu = {}; bat_dau = {}
            cur = {"file": os.path.basename(file), "mau_minh": [], "tia_song": [], "snap": [], "tia": [], "bong": {}, "ung": {}, "t0": m.t, "quan_sat": [], "trong": 0, "thung_vo": [], "cach_chu": Counter(), "tia_co": defaultdict(list)}; trans.append(cur)
        tam.cap_nhat(ban, sks); t2 = time.perf_counter()
        if not ban.trong_tran or cur is None: continue
        lich = nguy.tinh(ban, tam, so, m.t); t3 = time.perf_counter()
        tg.append((t3 - t0, t1 - t0, t2 - t1, t3 - t2, len(ban.bong_song())))
        cur["snap"].append((m.t, lich)); cur["trong"] += 1
        mn = ban.minh
        if mn: cur["mau_minh"].append((m.t, mn.x, mn.y, mn.nhot, mn.khien, mn.bat_tu, mn.song, tuple((x.c, x.r, x.con) for x in m.tia)))
        for o in ban.tia_o: cur["tia_co"][o].append(m.t)                    # mọi mẫu mà ô có tia (không dựa vào đếm tăng)
        dem = {o: len(v) for o, v in ban.tia_o.items()}                       # thời gian MỘT ô có tia (chỉ tính ô có đúng 1 mục suốt đời)
        for o, n in dem.items():
            if n == 1 and dem_cu.get(o, 0) == 0: bat_dau[o] = m.t
            elif n > 1: bat_dau[o] = None
        for o, n in dem_cu.items():
            if n == 1 and dem.get(o, 0) == 0 and bat_dau.get(o) is not None: cur["tia_song"].append(m.t - bat_dau[o])
        dem_cu = dem
        for s in sks:
            if s.loai == "thung_vo": cur["thung_vo"].append((s.t, s.du["c"], s.du["r"]))
            elif s.loai == "thung_day": cur["thung_vo"].append((s.t, *s.du["tu"]))
            elif s.loai == "tia_moi": cur["tia"].append((s.t, s.du["c"], s.du["r"], any(x.loai == 0 for x in ban.tia_o[(s.du["c"], s.du["r"])])))
            elif s.loai == "bong_moi": cur["ung"][s.du["id"]] = None; cur["cach_chu"][(s.du["chu"], s.du["cach_chu"])] += 1
            elif s.loai == "bong_mat":
                tb = tam.tam_cua(s.du["id"]); cur["ung"][s.du["id"]] = tb and (tb.nguon, tb.tam_ne, tb.chac, tb.ung_vien, tb.tam_uoc, tb.minh)
        cur["bong"] = {i: dict(c=b.c, r=b.r, t_dau=b.t_dau, a=b.a, t_cuoi=b.t_cuoi, mat=b.mat, t_mat=b.t_mat, co_san=b.co_san, luoi_no=b.luoi_no) for i, b in ban.bong.items()}
    if cur: cur["quan_sat"] = list(tam.quan_sat) + [dict(o, **{"chua_chot": True}) for o in []]
    ng.dong()
    return trans, tg


def phan_tich_tran(tr, so):
    """no[id] = (t_no, ...) từ tia tâm; gán mỗi sự kiện tia cho vụ nổ gần nhất cùng hàng / cột"""
    no = {}
    for i, b in tr["bong"].items():
        if not b["mat"]: continue
        ts = [t for t, c, r, tam in tr["tia"] if tam and (c, r) == (b["c"], b["r"]) and b["t_cuoi"] - 0.05 <= t <= b["t_mat"] + 0.2]
        if ts: no[i] = min(ts)
    tr["no"] = no
    ev = []                                       # (t, ô, k, id nguồn | None)
    for t, c, r, _ in tr["tia"]:
        cs = []
        for i, tn in no.items():
            b = tr["bong"][i]
            if b["c"] != c and b["r"] != r: continue
            k = abs(b["c"] - c) + abs(b["r"] - r)
            if -0.05 <= t - tn <= 0.06 * max(k - 1, 0) + 0.12: cs.append((k, i))
        ev.append((t, (c, r), min(cs)[0] if cs else None, min(cs)[1] if cs else None, len(cs)))
    tr["ev"] = ev


def snap_luc(tr, T):
    ts = tr.setdefault("_ts", [s[0] for s in tr["snap"]]); i = bisect.bisect_right(ts, T) - 1
    return tr["snap"][i] if i >= 0 else None


def chu_thich(tr, so, ev, T, ks, snap):
    """lý do không bắt đúng"""
    t, o, k, src, ncs = ev
    if src is None: return "khong_ro_nguon"
    b = tr["bong"][src]
    if b["t_dau"] > T: return "bong_moi_muon(no_lay_truoc_han)"
    tb = tr["ung"].get(src)
    if tb and k is not None and tb[1] < k: return "tam_thieu" if ncs == 1 else "nguon_mo_ho(tia_nhieu_bong_chong_nhau)"
    b0 = (b["c"], b["r"]); dc = (o[0] > b0[0]) - (o[0] < b0[0]); dr = (o[1] > b0[1]) - (o[1] < b0[1])
    doc_duong = {(b0[0] + dc * i, b0[1] + dr * i) for i in range(1, (k or 0) + 1)}
    if any(T < tv <= t and (c, r) in doc_duong for tv, c, r in tr["thung_vo"]): return "thung_vo_hoac_bi_day_sau_moc"
    if ks:
        dbao = snap[1].du_bao.get(src)
        if dbao and tr["no"].get(src) is not None:
            tn = tr["no"][src]
            if tn < dbao[0] - 0.02:
                for j, tj in tr["no"].items():                          # nổ sớm vì bị bóng khác nổ lây mà bóng đó mới đặt SAU mốc chấm
                    bj = tr["bong"][j]
                    if j != src and abs(tj - tn) <= 0.03 and (bj["c"] == b["c"] or bj["r"] == b["r"]) and bj["t_dau"] > T: return "day_chuyen_tu_bong_dat_sau_moc"
                return "no_som_hon_du_bao" + ("(da_bao_day_chuyen)" if dbao[2] else "")
            if tn > dbao[1] + 0.02: return "no_muon_hon_du_bao"
        return "gio_tia_lech"
    if any(t2 < b["t_cuoi"] and (c2, r2) == (b["c"], b["r"]) for t2, c2, r2, _ in tr["tia"] if t2 > b["t_dau"]): return "day_chuyen_khong_bao"
    return "khac"


def cham(trans, so):
    out = {"moc": {}, "ca_sot": []}; so_no = sum(len(t["no"]) for t in trans); out["so_no"] = so_no
    for L in MOC:
        n = bao = dung = 0; ly_do = Counter(); sot = []
        for tr in trans:
            for ev in tr["ev"]:
                t = ev[0]; T = t - L
                if T < tr["t0"]: continue
                sn = snap_luc(tr, T)
                if sn is None: continue
                n += 1; ks = [k for k in sn[1].khoang(ev[1]) if k.muon >= T]
                if any(k.som - 0.02 <= t <= k.muon for k in ks): dung += 1; bao += 1; continue
                if ks: bao += 1
                lyd = chu_thich(tr, so, ev, T, ks, sn); ly_do[lyd] += 1
                sot.append(dict(file=tr["file"], t=round(t, 3), o=ev[1], k=ev[2], nguon=ev[3], da_bao=bool(ks), ly_do=lyd))
        out["moc"][L] = {"so_o_tia": n, "co_bao": bao, "bao_dung_gio": dung, "sot": n - bao, "lech_gio": bao - dung, "ly_do": dict(ly_do)}
        out["ca_sot"].append((L, sot))
    return out


def so_do_thoi_gian(trans):
    r = {}; nat = []; nat_a = []; tre = defaultdict(list); lay = []
    for tr in trans:
        for i, tn in tr["no"].items():
            b = tr["bong"][i]
            if tn - b["t_dau"] > 2.85: nat.append(tn - b["t_dau"]); nat_a += [tn - b["a"]] if b["a"] is not None else []
        for t, o, k, src, _n in tr["ev"]:
            if src is not None and k: tre[k].append(t - tr["no"][src])
        for i, tn in tr["no"].items():                         # nổ lây: nổ sớm hơn 2,8 s sau lần đầu thấy
            b = tr["bong"][i]
            if tn - b["t_dau"] < 2.8:
                for j, tj in tr["no"].items():
                    bj = tr["bong"][j]
                    if j != i and (bj["c"] == b["c"] or bj["r"] == b["r"]) and tj <= tn and tn - tj < 0.7 + 0.04 * (abs(bj["c"] - b["c"]) + abs(bj["r"] - b["r"])):
                        lay.append((abs(bj["c"] - b["c"]) + abs(bj["r"] - b["r"]), tn - tj)); break
    r["no_sau_thay_dau_tu_nhien"] = {"n": len(nat), "min": min(nat, default=None), "p01": pt(nat, .01), "p50": pt(nat, .5), "p99": pt(nat, .99), "max": max(nat, default=None)}
    r["no_sau_lan_chua_co"] = {"n": len(nat_a), "min": min(nat_a, default=None), "p01": pt(nat_a, .01), "p50": pt(nat_a, .5), "p99": pt(nat_a, .99), "max": max(nat_a, default=None)}
    r["tre_lan_theo_k"] = {k: {"n": len(v), "p01": pt(v, .01), "p50": pt(v, .5), "p99": pt(v, .99)} for k, v in sorted(tre.items()) if k <= 8}
    tl = [t / (k - 1) for k, v in tre.items() if 3 <= k <= 9 for t in v]
    r["tre_lan_moi_o(k=3..9)"] = {"n": len(tl), "p01": pt(tl, .01), "p50": pt(tl, .5), "p99": pt(tl, .99)}
    ts = [x for tr in trans for x in tr["tia_song"]]
    r["tia_song_1_o"] = {"n": len(ts), "p01": pt(ts, .01), "p50": pt(ts, .5), "p99": pt(ts, .99), "max": max(ts, default=None)}
    r["no_lay(k, tre)"] = {"n": len(lay), "tre_min": min((x[1] for x in lay), default=None), "tre_p50": pt([x[1] for x in lay], .5), "tre_max": max((x[1] for x in lay), default=None), "k_tre": sorted(lay, key=lambda x: -x[1])[:8]}
    return r


def du_bao_gio(trans, so):
    """giờ nổ dự báo lúc 0,5 s trước khi nổ có chứa giờ nổ thật không; đo tại mẫu đầu thấy bóng: lệch so với điểm b + 2,97"""
    c = Counter(); lech = []
    for tr in trans:
        for i, tn in tr["no"].items():
            sn = snap_luc(tr, tn - 0.5)
            if sn is None or i not in sn[1].du_bao: c["khong_co_du_bao"] += 1; continue
            som, muon, chuyen = sn[1].du_bao[i]; lech.append(tn - (som + muon) / 2)
            c["trong_khoang" if som - 0.02 <= tn <= muon + 0.02 else ("no_som_hon" if tn < som else "no_muon_hon")] += 1
    return dict(c), {"n": len(lech), "p50": pt(lech, .5), "min": min(lech, default=None), "max": max(lech, default=None)}


def dien_tich_thua(trans, L=0.5):
    """mỗi vụ nổ: ô bản đồ báo (nguồn = bóng đó) ở L s trước nổ so với ô tia thật"""
    tot = defaultdict(lambda: [0, 0, 0, 0])               # nguon_tam -> [vụ, báo, đúng, thừa]
    for tr in trans:
        for i, tn in tr["no"].items():
            sn = snap_luc(tr, tn - L); tb = tr["ung"].get(i)
            if sn is None or not tb or tr["bong"][i]["t_dau"] > tn - L: continue
            bao = {o for o, ks in sn[1].o.items() if any(k.nguon == i for k in ks)}
            that = {o for o, ts in tr["tia_co"].items() if (j := bisect.bisect_left(ts, tn - 0.05)) < len(ts) and ts[j] <= tn + 0.9}   # ô có tia thật quanh giờ nổ (bất kể gán cho bóng nào)
            a = tot[tb[0]]; a[0] += 1; a[1] += len(bao); a[2] += len(bao & that); a[3] += len(bao - that)
    return {k: {"vu": v[0], "o_bao": v[1], "o_dung": v[2], "o_thua": v[3], "thua_tren_moi_vu": round(v[3] / v[0], 2)} for k, v in tot.items()}


def tam_hoc(trans):
    """KIỂM ĐỘC LẬP luật tầm (tam.py) so với tầm thật đo từ tia: đoán THIẾU = nguy hiểm, THỪA = đỏ thừa"""
    r = {"so_bong_theo_nguon": Counter(), "ly_do_dung_tam_dai": Counter(), "ne_duoi_thieu": 0, "ca_duoi_thieu": [], "bo_vi_no_chong": 0}
    kq = defaultdict(Counter); thieu = []
    for tr in trans:
        for i, tb in tr["ung"].items():
            if tb: r["so_bong_theo_nguon"][tb[0]] += 1
        for o in tr["quan_sat"]:
            if not o["co_no"]: continue
            if o["nguon"] == "gia_dinh": r["ly_do_dung_tam_dai"][o["ly_do"]] += 1
            if o["chong"]: r["bo_vi_no_chong"] += 1; continue
            if o["tam_ne"] is not None and o["tam_ne"] < o["duoi"]: r["ne_duoi_thieu"] += 1; r["ca_duoi_thieu"].append((tr["file"], o["id"], o["c"], o["r"], o["tam_ne"], o["duoi"], o["nguon"]))
            ch = o["chinh_xac"]
            if ch is None or o["nguon"] == "gia_dinh": continue
            ve = o["tam_ne"] if o["nguon"] != "may_ultra" else o["tam_uoc"]               # may_ultra: né bằng tầm dài, so MỨC HIỆN
            kd = "dung" if ve == ch else ("thieu" if ve < ch else "thua")
            kq[o["nguon"]][kd] += 1
            if kd == "thieu": thieu.append((tr["file"], o["id"], (o["c"], o["r"]), o["nguon"], ve, ch, o["ung_vien"]))
    r["so_voi_tam_that"] = {k: dict(v) for k, v in kq.items()}; r["ca_doan_thieu"] = thieu
    r["so_bong_theo_nguon"] = dict(r["so_bong_theo_nguon"]); r["ly_do_dung_tam_dai"] = dict(r["ly_do_dung_tam_dai"])
    return r


def cham_trung(trans, so):
    """mỗi lần MÌNH bị trúng (nhốt mới / khiên bật mới): công thức báo trúng ở mẫu nào trong 0,3 s trước đó không. 3 công thức:
    vung = nguy.trung từng ô (|dx| < 15, -29 < dy < 6) · dien_tich = tổng diện tích hộp 32x15 chồng các ô tia >= 316 (client) · rong = một trong hai (dùng)
    thêm: đoạn đứng trong vùng mà không dính (chỉ xét khi không khiên / bất tử, tia còn > 0,05 s)"""
    from nguy import trung, trung_hop, trung_nhieu
    ct = {"vung": lambda x, y, cs: any(trung(x, y, c, so) for c in cs), "dien_tich": lambda x, y, cs: trung_hop(x, y, cs, so), "rong": lambda x, y, cs: trung_nhieu(x, y, cs, so)}
    out = {"so_lan_trung": 0}
    for ten in ct: out[ten] = {"bao_trung": 0, "khong_bao": [], "tre_bao_s": [], "doan_trong_vung": 0, "dung_vung_khong_dinh": 0}
    for tr in trans:
        ms = tr["mau_minh"]; ev = []
        for i in range(1, len(ms)):
            if (ms[i][3] and not ms[i - 1][3]) or (ms[i][4] and not ms[i - 1][4]): ev.append(i)
        out["so_lan_trung"] += len(ev)
        for ten, fn in ct.items():
            o = out[ten]; dang = [fn(m[1], m[2], [(c, r) for c, r, con in m[7]]) for m in ms]
            for i in ev:
                t = ms[i][0]; j = next((j for j in range(i, -1, -1) if ms[j][0] < t - 0.3 or dang[j]), None)
                if j is not None and dang[j]: o["bao_trung"] += 1; o["tre_bao_s"].append(t - ms[j][0])
                else:
                    gan = min(((m[1] - (c * 40 + 20), m[2] - (r * 40 + 20), t - m[0]) for m in ms[max(0, i - 40):i + 1] for c, r, con in m[7]), key=lambda x: abs(x[0]) + abs(x[1]), default=None)
                    o["khong_bao"].append((tr["file"], round(t, 3), "nhot" if ms[i][3] else "khien", gan and tuple(round(v, 1) for v in gan)))
            mo = None
            for i, m in enumerate(ms):                                   # đoạn liên tục đứng trong vùng, không được bảo vệ
                bv = m[3] or m[4] or m[5] or not m[6]
                ok = (not bv) and fn(m[1], m[2], [(c, r) for c, r, con in m[7] if con > 0.05])
                if ok and mo is None: mo = i
                if (not ok or i == len(ms) - 1) and mo is not None:
                    o["doan_trong_vung"] += 1
                    if not any(ms[k][3] or ms[k][4] for k in range(max(0, mo - 3), min(len(ms), i + 40))): o["dung_vung_khong_dinh"] += 1
                    mo = None
    for ten in ct: out[ten]["tre_bao_s"] = {"n": len(out[ten]["tre_bao_s"]), "max": max(out[ten]["tre_bao_s"], default=None)}
    return out


def co_bst(file):
    """bản ghi có byte thô của bóng (bst) không"""
    try:
        for l in gzip.open(file, "rt"):
            if '"tho_bong"' in l: return True
    except (EOFError, OSError): pass
    return False


def bao_cao_nhom(ten, fs, so, **kw):
    """chạy riêng 1 nhóm bản ghi, in THIẾU (sót) / THỪA ô tia ở 0,3 / 0,5 / 1,0 / 2,0 s + đối chiếu tầm. kw: che_pw, bo_bst"""
    trans = []
    for f in fs: trans += chay_file(f, so, **kw)[0]
    trans = [t for t in trans if t["trong"] > 50]
    for tr in trans: phan_tich_tran(tr, so)
    ket = cham(trans, so); tam = tam_hoc(trans); cc = Counter()
    for tr in trans: cc.update(tr["cach_chu"])
    print(f"\n### {ten} | {len(fs)} bản ghi {[os.path.basename(f)[9:21] for f in fs]} {kw or ''}")
    print(f"    trận {len(trans)} · mẫu {sum(t['trong'] for t in trans)} · vụ nổ {ket['so_no']} · ô tia thật {sum(len(t['ev']) for t in trans)} · bóng theo nguồn tầm {tam['so_bong_theo_nguon']}")
    for L, m in ket["moc"].items():
        dt = dien_tich_thua(trans, L); bao = sum(v["o_bao"] for v in dt.values()); thua = sum(v["o_thua"] for v in dt.values())
        print(f"    {L} s: THIẾU {m['sot']} ô (lệch giờ {m['lech_gio']}) / {m['so_o_tia']} ô tia · THỪA {thua} / {bao} ô báo ({100 * thua / max(bao, 1):.1f}%)" + (f" · lý do thiếu {m['ly_do']}" if m["ly_do"] else ""))
    print(f"    tầm so với tầm thật đo từ tia: {tam['so_voi_tam_that']} · tầm né < tầm thật tối thiểu: {tam['ne_duoi_thieu']} · bỏ vì nổ chồng {tam['bo_vi_no_chong']}")
    print(f"    tầm dài vì: {tam['ly_do_dung_tam_dai']} · cách nhận chủ: {dict(cc)}")
    return ket, tam


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("file", nargs="*"); ap.add_argument("--json"); ap.add_argument("--ca", type=int, default=40)
    ap.add_argument("--nhom", action="store_true", help="chấm riêng: có Radar / che pw / bản cũ không bst")
    a = ap.parse_args(); so = SoDo()
    if a.nhom:
        fs = sorted(glob.glob(os.path.join(THU_MUC_GHI, "*.jsonl.gz"))); radar = [f for f in fs if "radar" in f]; cu = [f for f in fs if f not in radar]
        bst = [f for f in radar if co_bst(f)]
        print("so_do dùng giá trị an_toan cho:", ", ".join(so.cho_do))
        bao_cao_nhom("(a) CÓ RADAR, như ghi", radar, so); bao_cao_nhom("(a2) CÓ RADAR, chỉ 2 bản có bst", bst, so)
        bao_cao_nhom("(b) CHE pw (coi như không Radar), có bst", bst, so, che_pw=True); bao_cao_nhom("(b2) CHE pw, BỎ bst", bst, so, che_pw=True, bo_bst=True)
        bao_cao_nhom("(b3) CHE pw, bản Radar không có bst", [f for f in radar if f not in bst], so, che_pw=True)
        bao_cao_nhom("(c) BẢN CŨ không Radar, không bst", cu, so); return
    fs = a.file or sorted(glob.glob(os.path.join(THU_MUC_GHI, "*.jsonl.gz")))
    trans = []; tg = []
    for f in fs:
        tr, t = chay_file(f, so); trans += tr; tg += t
    trans = [t for t in trans if t["trong"] > 50]
    for tr in trans: phan_tich_tran(tr, so)
    ket = cham(trans, so); ket["so_ban_ghi"] = len(fs); ket["so_tran"] = len(trans); ket["so_mau_trong_tran"] = sum(t["trong"] for t in trans)
    ket["thoi_gian_s"] = {"tong_cua_trans": round(sum(t["snap"][-1][0] - t["snap"][0][0] for t in trans), 1)}
    print(f"bản ghi {len(fs)} | trận {ket['so_tran']} | mẫu trong trận {ket['so_mau_trong_tran']} | vụ nổ có tâm tia {ket['so_no']} | ô-tia thật {sum(len(t['ev']) for t in trans)}")
    print("so_do dùng giá trị an_toan cho:", ", ".join(so.cho_do))
    for L, m in ket["moc"].items():
        n = max(m["so_o_tia"], 1)
        print(f"  trước {L} s: ô tia {m['so_o_tia']} | báo (bất kỳ) {m['co_bao']} ({100*m['co_bao']/n:.1f}%) | báo đúng giờ {m['bao_dung_gio']} ({100*m['bao_dung_gio']/n:.1f}%) | sót {m['sot']} | lệch giờ {m['lech_gio']} | lý do {m['ly_do']}")
    for L, sot in ket["ca_sot"]:
        if not sot: continue
        nhom = defaultdict(list)
        for c in sot: nhom[(c["file"], c["nguon"], c["ly_do"])].append(c)
        print(f"\nca không bắt đúng giờ, mốc {L} s: {len(sot)} ô-tia, {len(nhom)} vụ nổ (gộp theo bóng nguồn):")
        for (f, ng, ly), cs in list(nhom.items())[:a.ca]:
            print(f"    {f} bóng #{ng} nổ lúc {min(c['t'] for c in cs):.2f}: {len(cs)} ô sót (đã báo lệch giờ {sum(c['da_bao'] for c in cs)}), tầm xa tới ô thứ {max(c['k'] or 0 for c in cs)} · lý do {ly}")
    ket["gio_no"], ket["gio_no_lech"] = du_bao_gio(trans, so)
    print("\ngiờ nổ dự báo (0,5 s trước nổ) chứa giờ thật:", ket["gio_no"], "| lệch so với giữa khoảng:", ket["gio_no_lech"])
    ket["dien_tich"] = dien_tich_thua(trans); print("diện tích báo thừa theo nguồn tầm:", ket["dien_tich"])
    ket["tam"] = tam_hoc(trans)
    print("\nkiểm tầm (luật tam.py so với tầm thật đo từ tia):", {k: v for k, v in ket["tam"].items() if k not in ("ca_duoi_thieu", "ca_doan_thieu")})
    for ten in ("ca_duoi_thieu", "ca_doan_thieu"):
        if ket["tam"][ten]: print(f"  {ten}:", ket["tam"][ten][:20])
    ket["trung"] = cham_trung(trans, so); print("\nvùng trúng thân trên mọi lần MÌNH bị trúng:", ket["trung"]["so_lan_trung"], "lần")
    for ten in ("vung", "dien_tich", "rong"):
        v = ket["trung"][ten]; print(f"   {ten}: báo trúng {v['bao_trung']} / {ket['trung']['so_lan_trung']} · đoạn đứng trong vùng không dính {v['dung_vung_khong_dinh']} / {v['doan_trong_vung']} · trễ báo {v['tre_bao_s']}")
        for c in v["khong_bao"][:a.ca]: print("      không báo:", c)
    nb = [s[1] for t in trans for s in t["snap"] if s[1].du_bao]
    if nb: ket["o_do_tb"] = round(sum(len(l.o) for l in nb) / len(nb), 1); print(f"ô có / sẽ có tia trung bình mỗi nhịp khi có bóng: {ket['o_do_tb']} / 195 ô")
    ket["so_do"] = so_do_thoi_gian(trans); print("\nsố đo thời gian:")
    for k, v in ket["so_do"].items(): print("  ", k, v)
    ds = sorted(x[0] for x in tg); cb = sorted(x[0] for x in tg if x[4] > 0)
    if ds:
        ket["moi_nhip_ms"] = {"n": len(ds), "p50": 1000 * pt(ds, .5), "p99": 1000 * pt(ds, .99), "max": 1000 * ds[-1], "co_bong_n": len(cb), "co_bong_p50": 1000 * (pt(cb, .5) or 0), "co_bong_p99": 1000 * (pt(cb, .99) or 0),
                              "ban_p50": 1000 * pt([x[1] for x in tg], .5), "tam_p50": 1000 * pt([x[2] for x in tg], .5), "nguy_p50": 1000 * pt([x[3] for x in tg], .5)}
        print("\nthời gian tính mỗi nhịp (ms):", {k: round(v, 3) for k, v in ket["moi_nhip_ms"].items()})
    if a.json:
        with open(a.json, "w") as f: json.dump({k: v for k, v in ket.items() if k != "ca_sot"} | {"ca_sot": [(L, s) for L, s in ket["ca_sot"]]}, f, ensure_ascii=False, default=str, indent=1)


if __name__ == "__main__": main()
