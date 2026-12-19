"""PHÒNG TẬP CÓ KHOÁ (người dùng chọn 19/12/2026, sau khi 1 người lạ vào phòng công khai) + đọc danh sách người trong phòng từ bộ nhớ (JSON 0x7bca58, CHỈ ĐỌC).

    khoa(ph)                 vá PhongDo: tạo phòng Đấu trường có mật khẩu ngẫu nhiên 4 số (không in ra log, không liên quan mật khẩu nick)
    doc_phong(pid) -> {"khoa": bool, "nguoi": [(tên, là máy?)]} | None
"""
import os, random, struct, sys, time


def doc_phong(pid):
    from doc_game import DocGame
    try: g = DocGame(pid)
    except OSError: return None
    try:
        s = g.doc() or g.doc()

        def js(a, d=0):
            b = g.doc_nhieu([(a, 16)])[0]
            if not b: return None
            k = b[0]; v = struct.unpack_from("<Q", b, 8)[0]
            if k == 1 and d < 5:
                _, goc, n = struct.unpack("<3Q", g.doc_nhieu([(v, 24)])[0]); out = {}; cho = [goc]
                while cho and len(out) < min(n, 60):
                    p = cho.pop(); e = g.doc_nhieu([(p, 0x48)])[0] if p else None
                    if e: cho += struct.unpack_from("<2Q", e, 0); out[g._chu(e, 0x20)] = js(p + 0x38, d + 1)
                return out
            if k == 2 and d < 5: a0, z = struct.unpack("<2Q", g.doc_nhieu([(v, 16)])[0]); return [js(a0 + 16 * i, d + 1) for i in range(min((z - a0) // 16, 12))]
            if k == 3: return g._chu(g.doc_nhieu([(v, 24)])[0])
            if k == 4: return bool(v & 255)
            return v if k in (5, 6) else None
        x = js(g.goc + 0x7bca58)
        return {"khoa": bool((x.get("room") or {}).get("locked")), "nguoi": [(p.get("name"), bool(p.get("bot"))) for p in x.get("players") or () if p]} if s and s["man"] == 3 and isinstance(x, dict) else None
    except (struct.error, TypeError, ValueError): return None
    finally: g.dong()


def khoa(ph, log):
    """tạo phòng có mật khẩu; kiểm bằng bộ nhớ là đã khoá, chưa khoá thì coi như hỏng (không chơi ở phòng mở)"""
    from phong_do import dung_phong, phong
    from phim import Phim
    d = ph.d; t = ph.t; O_TICH, O_NHAP = (272, 456), (615, 456); SO = dict(zip("1234567890", (18, 19, 20, 21, 23, 22, 26, 28, 25, 29)))

    def tao():
        if t.bam_den(phong.TAO_PHONG, phong.co_tao_phong, ten="TẠO PHÒNG") is None: return False
        for _ in range(4):
            a = t.chup()
            if a is not None and dung_phong.the_dau_truong(a): break
            t.bam(*dung_phong.DAU_TRUONG); time.sleep(0.5)
        else: t.bam(*phong.HUY_TAO); return False
        t.bam(*O_TICH); time.sleep(0.35); t.bam(*O_NHAP); time.sleep(0.35); p = Phim(t.pid)
        try:
            for c in "".join(random.choice("123456789") for _ in range(4)): p.bam(SO[c], 0.1); time.sleep(0.14)
        finally: p.dong()
        time.sleep(0.2)
        if os.environ.get("ANH_PHONG"): import cv2; cv2.imwrite(os.environ["ANH_PHONG"], t.chup())
        if t.bam_den(phong.XN_TAO, lambda a: not phong.co_tao_phong(a), ten="XÁC NHẬN") is None or t.cho(lambda a: t.trong_phong(), 6) is None: return False
        time.sleep(0.6); x = doc_phong(t.pid)
        if not x or not x["khoa"]: log(f"phòng CHƯA khoá được ({x and x['khoa']}): bỏ"); return False
        log("đã tạo phòng Đấu trường CÓ KHOÁ (bộ nhớ: locked = true)"); return True
    d.tao_dau_truong = tao; return ph


def nguoi_la(pid, minh):
    """tên người thật khác mình đang ở trong phòng ([] = không ai; None = không đọc được)"""
    x = doc_phong(pid); return None if x is None else [n for n, may in x["nguoi"] if not may and n != minh]
