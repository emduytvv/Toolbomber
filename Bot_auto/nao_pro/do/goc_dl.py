"""DỮ LIỆU CHỖ THẢ GỐC: ở mỗi lúc múa thật, thử thả gốc vào MỌI ô tới được (<= 5 bước); Y = lợi ích thật của vòng chọn lúc gốc còn 0,5 s (địch đứng ở đâu lấy từ bản ghi), giả sử mình quay lại kịp.
python goc_dl.py RA.pkl TRAN ..."""
import sys, pickle; from ban_cham import *; from loai_goc import goc_mua
def mn(s): return sum(1 << i for i in s)
def dat_goc(c, o, no):
    b = dict(c.tt.bong); b[o] = (no, c.suc, True); return dataclasses.replace(c.tt, bong=b)
import dataclasses
def Y(tr, c5, m6, o, t):
    """c5 = cảnh lúc còn 0,5 s, m6 = mẫu lúc còn 0,3 s"""
    no = t + .085 + NO; tt = c5.tt
    if o in tt.bong or tt.luoi[o] != "0": return 0.0, False
    ds = vong_.tim(tt, goc=[(o, t)], toi_da=2, khien_sat=.33); ds = [v for v in ds if abs(v.no - no) < .2]      # cụm khác kéo nổ sớm: hỏng
    if not ds: return 0.0, False
    d = vong_.Doan(c5.tt, c5.gia); z = [(5 * (l := d.loi_ich(v, d.dt(v))) + 2 * d.phu(v, d.dt(v)), l, n) for n, v in enumerate(sorted(ds, key=d.so_bo)[-4:])]; s = sorted(ds, key=d.so_bo)[-4:]; x, l, n = max(z)
    if l < .08: return 0.0, True
    v = s[n]; tt2 = c5.tt2 if hasattr(c5, "tt2") else None
    return max(vong_.Doan(m6.tt, m6.gia).loi_ich(v, 0.0), 0.0), True
def canh(tr, t, sau): 
    """cảnh lúc t, bỏ mọi quả của MÌNH thả sau lúc `sau` (chuyện đó tuỳ quyết định mới)"""
    m = tr.mau(t); return Canh(tr, t, {b[0] for b in m[5] if b[3] and tr.B[b[0]][0] > sau}, {})
def lay(f):
    tr = Tr(f); ra = []; cu = -9
    for e, i in goc_mua(tr):
        if e["kieu"] != "mua" or e["t"] - cu < .25 or e["gio"] > 175: continue
        t = e["t"]; cu = t; c0 = canh(tr, t - .02, t - .02); no = t + .085 + NO
        if not c0.dich or no > tr.T[-1]: continue
        c5 = canh(tr, no - .5, t - .02); c3 = canh(tr, no - .3, t - .02); me = c0.m[3]; o0 = o_cua(me[0], me[1]); bu = buoc(c0.m[2], [o0], 5, c0.ob); xau = set()
        uv = []
        for o, b in bu.items():
            if o in c0.ob: continue
            tt_ = t + b * 40 / c0.v
            if tt_ + .085 + NO > tr.T[-1]: continue
            y, co = Y(tr, c5, c3, o, t); uv.append((o, b, y, co))
        ra.append(dict(f=f, t=t, gio=e["gio"], o=e["o"], uv=uv, luoi=c0.m[2], bom=[tuple(b[1:]) for b in c0.bom], dich=[(d[0], d[2], d[3], max(33.3 * d[4], 120), H.get(d[5])) for d in c0.dich], gia=c0.gia, suc=c0.suc, v=c0.v, me=(me[0], me[1]), suat=c0.suat, tia=dict(c0.tia), now=c0.t))
    return ra
if __name__ == "__main__":
    R = []
    for f in sys.argv[2:]: R += lay(f); print(f, len(R), flush=True)
    pickle.dump(R, open(sys.argv[1], "wb"))
