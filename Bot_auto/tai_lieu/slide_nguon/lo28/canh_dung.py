"""Hinh mot canh dung yen that (du lieu lay.py). canh(R, tran, gio, khung, w, mui) -> svg"""
from hinh import *
def canh(R, t, g, k, w, truoc=1.2, mui=None, P=150, nhan="", lui=62, them=None):
    S = R["S" + t]; me = lambda s: next(n for n in s["nguoi"] if n[0]); s0 = min(S, key=lambda s: abs(s["gio"] - g)); W = [(z[2], z[3] + 4, z[4]) for z in max(R[t], key=len) if g - truoc <= z[1] <= g]
    c0, r0, n, m = k; z = San(c0, r0, n, m, P).nen(s0["luoi"], {b[2] * 15 + b[1] for b in s0["bom"]}, day=2.2, mo=.6); z.tia(s0["tia"], .5)
    for _, c, r, minh, hien in s0["bom"]:
        if c0 <= c < c0 + n and r0 <= r < r0 + m: z.bom(c, r, minh, so(max(2.975 - (s0["gio"] - hien), 0), 1), .27)
    if len(W) > 1: z.vet(W, 6)
    for mi, ten, x, y, nhot, guc, song, _ in s0["nguoi"]:
        if not mi and song and not guc: z.may(x, y, "nhốt" if nhot else "máy")
    x, y = me(s0)[2], me(s0)[3] + 4; z.than(x, y); X, Y = z.X(x), z.Y(y) + 7.5 * z.q
    if mui:
        dx, dy = {"phai": (1, 0), "trai": (-1, 0), "len": (0, -1), "xuong": (0, 1)}[mui]; a = (X + dx * lui, Y + dy * 34); L = 54; b = (a[0] + dx * L, a[1] + dy * L)
        z.them('<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="12"/><path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fz" fill="%s"/>' % (a[0], a[1], b[0], b[1], VANG, b[0] + dx * 26, b[1] + dy * 26, b[0] - dy * 22, b[1] + dx * 22, b[0] + dy * 22, b[1] - dx * 22, VANG))
    if nhan: z.them(chu(n * P / 2, 34, nhan, 26, "#fff", 700, "middle"))
    if them: them(z)
    return z.svg(w)
