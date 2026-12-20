"""PHÒNG TẬP CÓ KHOÁ (người dùng chọn 19/12/2026, sau khi 1 người lạ vào phòng công khai) + đọc danh sách người trong phòng từ bộ nhớ (JSON 0x7bca58, CHỈ ĐỌC).

    khoa(ph)                 vá PhongDo: tạo phòng Đấu trường có mật khẩu ngẫu nhiên 4 số (không in ra log, không liên quan mật khẩu nick)
    doc_phong(pid) -> {"khoa": bool, "nguoi": [(tên, là máy?)]} | None
"""
import os, random, struct, sys, time
import an_toan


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
        return {"khoa": bool((x.get("room") or {}).get("locked")), "ma": (x.get("room") or {}).get("code"), "nguoi": [(p.get("name"), bool(p.get("bot"))) for p in x.get("players") or () if p]} if s and s["man"] == 3 and isinstance(x, dict) else None
    except (struct.error, TypeError, ValueError): return None
    finally: g.dong()


O_TICH, O_NHAP = (272, 456), (615, 456)
NGUONG_TICH = 0.04
# Ảnh 20/12 lúc 15:29: nền trống dựng lại 0 điểm tối, mỗi * 11, bốn * 44.
NGUONG_SO = 36  # cao hơn ba dấu (33), chừa 8 điểm cho sai lệch khi hiện bốn dấu


def muc(a, xy, r=9):
    """tỉ lệ điểm khác hẳn màu nền (trung vị) trong ô vuông quanh xy của ảnh 800"""
    import numpy as np
    x, y = xy; c = a[y - r:y + r, x - r:x + r].reshape(-1, 3).astype(int); m = np.median(c, axis=0); return float((np.abs(c - m).max(axis=1) > 40).mean())


def muc_o_nhap(a):
    """Đếm điểm tối ở mép trái ô nhập, bỏ các cột cao của con trỏ nháy."""
    vung = a[447:466, 499:561]
    cot = (vung.max(axis=2) < 210).sum(axis=0)
    return int(cot[cot <= 4].sum())  # dấu * cao 4 px, con trỏ cao 12 px


def khoa(ph, log, cong):
    """tạo phòng có mật khẩu. Mọi cú bấm / phím qua CỔNG (dieu_phong.Cong: đúng nick + kênh + màn, ngay trước từng lần gửi).
    Ô mật khẩu phải ĐÃ TÍCH (ảnh) và ô nhập phải đã đổi sau khi gõ (ảnh) TRƯỚC khi bấm XÁC NHẬN; không chắc thì HUỶ bảng.
    Tạo xong mà bộ nhớ không báo locked = true: RỜI NGAY (bấm ← một lần), trả False; nơi gọi (dieu_phong.don) xác nhận đã về sảnh."""
    from phong_do import dung_phong, phong
    from phim import Phim
    import dieu_phong
    d = ph.d; t = ph.t; SO = dict(zip("1234567890", (18, 19, 20, 21, 23, 22, 26, 28, 25, 29)))

    def huy(ly):
        log(f"{ly} (ảnh {t.luu('tao_phong_huy')}): HUỶ bảng tạo phòng"); cong.kiem("huỷ bảng tạo phòng", (2,)); t.bam(*phong.HUY_TAO); time.sleep(0.8); return False

    def tao():
        x = cong.kiem("bấm TẠO PHÒNG", (2,))
        if x["hop"] != 0: log(f"KHÔNG tạo phòng: đang mở {an_toan.TEN_HOP.get(x['hop'], x['hop'])}"); return False
        if t.bam_den(phong.TAO_PHONG, phong.co_tao_phong, ten="TẠO PHÒNG") is None: log(f"bấm TẠO PHÒNG không thấy bảng (ảnh {t.luu('khong_bang_tao')})"); return False
        for _ in range(4):
            a = t.chup()
            if a is not None and dung_phong.the_dau_truong(a): break
            t.bam(*dung_phong.DAU_TRUONG); time.sleep(0.5)
        else: return huy("bảng tạo phòng không có thẻ ĐẤU TRƯỜNG (sai kênh?)")
        a0 = t.chup(); t.bam(*O_TICH); time.sleep(0.35); a1 = t.chup()
        if a0 is None or a1 is None: return huy("không chụp được ô mật khẩu")
        m0, m1 = muc(a0, O_TICH), muc(a1, O_TICH); log(f"ô mật khẩu: mực trước {m0:.3f} sau {m1:.3f} (cần tăng >= {NGUONG_TICH})")
        if m1 - m0 < NGUONG_TICH: return huy("ô mật khẩu KHÔNG thấy được tích")
        t.bam(*O_NHAP); time.sleep(0.35); b0 = t.chup(); p = dieu_phong._PhimGac(Phim(t.pid), cong, man=(2,))
        try:
            for c in "".join(random.choice("123456789") for _ in range(4)): p.bam(SO[c], 0.1); time.sleep(0.14)
        finally: p.dong()
        time.sleep(0.2); b1 = t.chup()
        if b0 is None or b1 is None: return huy("không chụp được ô nhập mật khẩu")
        if os.environ.get("ANH_PHONG"): import cv2; cv2.imwrite(os.environ["ANH_PHONG"], b1)
        k0, k1 = muc_o_nhap(b0), muc_o_nhap(b1); log(f"ô nhập mật khẩu: điểm tối trước {k0} sau {k1} (cần tăng >= {NGUONG_SO})")
        if k1 - k0 < NGUONG_SO: return huy("ô nhập mật khẩu không đủ dấu * sau khi gõ số")
        a2 = t.chup()
        if a2 is None or muc(a2, O_TICH) - m0 < NGUONG_TICH: return huy("ô mật khẩu mất dấu tích trước XÁC NHẬN")
        if t.bam_den(phong.XN_TAO, lambda a: not phong.co_tao_phong(a), ten="XÁC NHẬN") is None or t.cho(lambda a: t.trong_phong(), 6) is None:
            log(f"tạo phòng hỏng sau XÁC NHẬN (ảnh {t.luu('tao_phong_hong')}): nơi gọi dọn"); return False
        time.sleep(0.6); x = doc_phong(t.pid); cong.phong_lo = x and x.get("ma")      # phòng DO LÔ NÀY tạo: dọn chỉ được rời phòng này
        if not x or not x["khoa"]:
            log(f"PHÒNG MỞ: bộ nhớ báo locked = {x and x['khoa']} (ảnh {t.luu('phong_khong_khoa')}): RỜI NGAY")
            cong.kiem("rời phòng mở", (3,)); t.bam(*phong.VE); time.sleep(1.5); return False
        log("đã tạo phòng Đấu trường CÓ KHOÁ (bộ nhớ: locked = true)"); return True
    d.tao_dau_truong = tao; return ph


def nguoi_la(pid, minh):
    """tên người thật khác mình đang ở trong phòng ([] = không ai; None = không đọc được)"""
    x = doc_phong(pid); return None if x is None else [n for n, may in x["nguoi"] if not may and n != minh]
