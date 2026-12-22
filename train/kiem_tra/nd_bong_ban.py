"""nd_bong_ban.py (16/12/2026 tối): đo bóng mà BAN NHẬN (nao/nguy_hiem.Ban.cap_nhat chạy lại trên cache nhận diện nd_bong_kho) so với sự thật 2 màn
(nd_bong_do.do_tran). Để so các luật lọc / nhận bóng của Ban (vd BONG_GIA_LOC) mà không cần chạy trận. Không đọc ảnh, không bấm.

    .venv/bin/python train/kiem_tra/nd_bong_ban.py [--ten sat] <thư mục trận ...>
In: bóng thật Ban nhận muộn > 0,5 / > 1 s sau giờ hiện, không nhận; đợt GIẢ (Ban nhận ô không có bóng thật cùng / kề ô quanh lúc đó) và tổng ô-giây giả.
Ban chạy trên mọi khung có trong cache (png + jpg), toi lấy từ quyet_dinh; env của nao (BONG_GIA_LOC, ...) có tác dụng."""
import os, sys, bisect
from collections import Counter
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K)); sys.path.insert(0, K)
from chung import hang_so  # noqa
import nd_bong_kho as kho, nd_bong_do as do
from nao.nguy_hiem import Ban


class DsB(list):
    lego = frozenset()


def chay_ban(m):
    """[(t, {ô: t0})] Ban.thay sau mỗi khung"""
    ban = Ban(); out = []
    bam = sorted((tb, tuple(o)) for tb, o, _ in m.bam if o); ib = 0
    for k in m.a:
        t = k["t"]; tt = m.toi(t); ban.toi_hien = (int(tt[0]), int(tt[1])) if tt else None
        while ib < len(bam) and bam[ib][0] <= t:   # như nao.py: bấm Space -> Ban.dat_bong ngay (bóng mình biết từ lúc bấm, không cần thấy)
            ban.dat_bong(bam[ib][1], bam[ib][0], ban.tam); ib += 1
        b = DsB(tuple(x) for x in k["b"]); b.lego = frozenset(tuple(x) for x in k["l"])
        ban.cap_nhat(b, t, set(map(tuple, k["w"])))
        out.append((t, dict(ban.thay)))
    return out, getattr(ban, "gia_loc_dem", 0)


def ds_man_idx(ms, m): return ms.index(m)


def main(a):
    vt, co = kho.tach_tham_so(a)
    cache = os.path.join(kho.CACHE, co.get("--ten", "sat"))
    ds = [d for d in kho.chon_thu_muc(vt, co) if os.path.exists(os.path.join(cache, os.path.basename(d) + ".json.gz"))]
    c = Counter()
    for g, dd in sorted(do.cap_tran(ds).items()):
        ms = [do.Man(d, cache, "anh", True) for d in sorted(dd, key=lambda x: "hlm36" not in x)]
        if len(ms) < 2: continue
        _, _, that, _ = do.do_tran(ms)
        for m in ms:
            tl, dem = chay_ban(m); c["gia_loc_dem"] += dem
            ts = [x[0] for x in tl]
            # bóng thật: lúc Ban nhận đầu tiên trong đời bóng
            for b in that:
                if b["t_hien"] is None or b["chuoi"]: continue
                a0 = b["t_hien"] - m.lech; a1 = b["T"] - m.lech
                if b["minh"] is None and b["t1"] - b["t_hien"] > 0.5: continue   # muộn cả 2 màn: giờ hiện không kiểm được
                i0, i1 = bisect.bisect_left(ts, a0 - 0.3), bisect.bisect_left(ts, a1)
                nh = next((ts[i] for i in range(i0, i1) if b["o"] in tl[i][1]), None)
                c["that"] += 1; minh = b["minh"] is not None and ds_man_idx(ms, m) == b["minh"]
                if minh: c["minh"] += 1
                if nh is None: c["khong_nhan"] += 1; c["minh_khong_nhan"] += minh; continue
                tre = nh - a0
                if minh and tre > 0.3: c["minh_muon>0.3"] += 1
                if tre > 0.5: c["muon>0.5"] += 1
                if tre > 1.0: c["muon>1.0"] += 1
                if tre > 1.5: c["muon>1.5"] += 1
            # giả: ô Ban giữ mà không có bóng thật cùng / kề ô sống quanh lúc đó
            dang = {}
            for i, (t, th) in enumerate(tl):
                tc = t + m.lech
                for o in th:
                    ok = any(abs(o[0] - b["o"][0]) + abs(o[1] - b["o"][1]) <= 1 and (b["t_hien"] or b["t1"]) - 0.6 <= tc <= b["T"] + 0.6 for b in that)
                    if not ok:
                        if o not in dang: dang[o] = t; c["gia_dot"] += 1
                        if i + 1 < len(tl): c["gia_os"] += min(0.5, tl[i + 1][0] - t)
                for o in [o for o in dang if o not in th]: del dang[o]
    print(f"bóng thật {c['that']}: Ban nhận muộn > 0,5 s {c['muon>0.5']} ({100 * c['muon>0.5'] / max(1, c['that']):.1f} %), > 1 s {c['muon>1.0']}, > 1,5 s {c['muon>1.5']}, "
          f"không nhận {c['khong_nhan']} · bóng MÌNH (Space) trên màn mình {c['minh']}: nhận muộn > 0,3 s {c['minh_muon>0.3']}, không nhận {c['minh_khong_nhan']} · GIẢ: {c['gia_dot']} đợt, {c['gia_os']:.0f} ô-giây · lần hoãn (BONG_GIA_LOC) {c['gia_loc_dem']}")


if __name__ == "__main__":
    main(sys.argv[1:])
