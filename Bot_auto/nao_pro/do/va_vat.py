"""LUAT VA VAT THAT cua game cho ban canh / ban tre (do/canh.py) va dien tap (dien_tap.py). Chi dung khi bien moi truong VA_VAT=1; tat thi hai ban di nhu cu (chi dung o giua o khi o truoc bi chan).

    x, y = di(x, y, h, q, luoi, bom)      # giu phim h di q px

So do: tai_lieu/phan_tich/20261223_luat_va_vat.md (183 ban ghi, 23/12/2026). Khung va vat 40 x 40 quanh (x, y) khong lan vao o co vat nam san:
  - KEO     : toi GIUA o ma o ben / o cheo truoc phia dang lech bi chan (lech 1 px cung tinh): ngung tien, than bi day vuong goc ve giua lan, roi moi tien tiep. Mat lech / toc giay.
  - O CHEO SAU: chua toi giua o thi khung con de o do, nen chi ra duoc duong tu giua o tro di. Chay vuong goc ra duong som hon la gap chinh luat KEO theo truc kia (khong can dong rieng).
  - TRUOT   : o truoc mat bi chan, o ben + o cheo truoc trong: ngang lech XUONG >= 1 px hoac LEN >= 16 px, doc lech >= 6 px thi than truot sang lan ben; con lai dung.
  - MIEN    : bom (minh hay may) hien ra luc khung dang de o cua no > 1 px thi khong chan huong nao khi than con TRONG LOI 25 px quanh tam bom; da ra ngoai loi thi khong vao lai loi duoc (dung im o 25 px); khung roi han thi cung nhu tuong. Vat nam san khong bao gio bi khung de, nen chi can hoi "khung dang de o bom khong".
Chua biet nen tam chon: truot len 15-17 px (lay 16); bom dang lan / bay (tinh nhu bom nam san)."""
import os

BAT = os.environ.get("VA_VAT") == "1"
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))                    # 0 phai 1 trai 2 xuong 3 len
NGANG_XUONG, NGANG_LEN, DOC = 1.0, 16.0, 6.0                # px lech de truot
MIEN = 0.05                                                 # px khung de o bom qua muc nay thi bom do duoc mien: roi han o 40 px, nhu Mang.vet cua ray (truoc 24/12 toi: 1 px, het mien tu 39 px)
BUOC = 1.0                                                  # px moi buoc con: khung roi han o bom giua nhip thi bom do chan ngay
E = 1e-6
LOI = float(os.environ.get("VA_LOI", "25"))                 # px: loi o bom: than da ra ngoai loi thi khong vao lai duoc du khung con de (tai_lieu/phan_tich/20261224_luat_25px.md). VA_LOI=0: luat truoc 24/12, chi de so


def de(x, y, c, r):
    """khung 40 x 40 quanh (x, y) dang de o (c, r) hon MIEN px o ca hai truc"""
    return 40 - abs(x - c * 40 - 20) > MIEN and 40 - abs(y - r * 40 - 20) > MIEN


def di(x, y, h, q, luoi, bom, COT=15, HANG=13):
    """giu phim h di q px. luoi = chuoi "0" trong / khac = tuong, thung; bom = tap chi so o dang co bom -> (x, y)"""
    if h is None: return x, y
    dc, dr = VEC[h]
    while q > E:
        gan = min((a - LOI for i in (bom if LOI else ()) for X, Y in ((i % COT * 40 + 20, i // COT * 40 + 20),) if (a := (X - x) * dc + (Y - y) * dr) >= LOI - E and abs((X - x) * dr) + abs((Y - y) * dc) < LOI - E), default=BUOC)
        if gan <= E: return x, y                             # dung ngay vach loi
        b = min(q, BUOC, gan); c, r = int(x // 40), int(y // 40); cx, cy = c * 40 + 20, r * 40 + 20; e = (x - cx) * dc + (y - cy) * dr
        def chan(a, z): return not (0 <= a < COT and 0 <= z < HANG) or luoi[z * COT + a] != "0" or z * COT + a in bom and not de(x, y, a, z)
        if e < -E: b = min(b, -e); x += dc * b; y += dr * b; q -= b; continue      # chua toi giua o
        le = y - cy if h < 2 else x - cx; g = 1 if le > 0 else -1; ben = (c, r + g) if h < 2 else (c + g, r); cheo = (ben[0] + dc, ben[1] + dr)
        if chan(c + dc, r + dr):
            nguong = DOC if h > 1 else NGANG_XUONG if g > 0 else NGANG_LEN
            if abs(le) < nguong or chan(*ben) or chan(*cheo): return x, y
            if h < 2: y += g * b
            else: x += g * b
        elif abs(le) > E and (chan(*ben) or chan(*cheo)):
            b = min(b, abs(le))
            if h < 2: y -= g * b
            else: x -= g * b
        else: x += dc * b; y += dr * b
        q -= b
    return x, y
