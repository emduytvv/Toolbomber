"""MAP THƯỞNG (BonusDark01: hạ Dark Hero + có người nhặt chìa khoá): 19 x 19 ô, 75 giây, không bóng, không boss, chỉ đi nhặt. Não né / não boss viết cho bàn 15 x 13
nên không dùng được ở đây.

    nt = NhatThuong(luoi); h = nt.buoc(m, do, now)     # m = dict người của mình, do = [(c, r, mã, ...)], h = mã phím hướng hoặc None
    python nhat_thuong.py                              # thử khô trên du_lieu/bonusdark01.json: 2 nick, 75 s, nhặt được bao nhiêu món
Chọn đích: (tổng giá trị món nằm trên đường + ở đích) / (số ô đi + 1), giữ đích tới khi lấy xong. Đứng giữa món mà không mất thì bỏ món đó (không nhặt được)."""
import collections, json, os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); LUOT, LUOT_NGAY = os.path.join(D, "luot_thuong.json"), 5      # 5 lượt có thưởng mỗi ngày (đo 19/12/2026); hết lượt vẫn vào map nhưng trả 0 vàng


def so_luot():
    """số lượt map thưởng đã dùng HÔM NAY (giờ máy); sang ngày mới tự về 0"""
    try: d = json.load(open(LUOT))
    except (OSError, ValueError): return 0
    return d.get("so", 0) if d.get("ngay") == time.strftime("%Y-%m-%d") else 0


def them_luot(): n = so_luot() + 1; json.dump({"ngay": time.strftime("%Y-%m-%d"), "so": n}, open(LUOT, "w")); return n


GIA = {96: 14, 35: 10, 34: 6, 33: 4, 32: 2, 31: 1, 30: 0.5}            # 96 rương xanh, 35 túi đỏ, 34 tím, 33 xanh ngọc, 32 xu vàng, 31 bạc, 30 đồng. Giá trị tương đối, CHƯA ĐO
PHIM = {(1, 0): 124, (-1, 0): 123, (0, 1): 125, (0, -1): 126}


def la_thuong(chu): return bool(chu) and str(chu.get("ma_map") or "").startswith("Bonus")


class NhatThuong:
    def __init__(self, luoi): self.l = luoi; self.H, self.C = len(luoi), len(luoi[0]); self.dich = None; self.duong = []; self.bo = set(); self.t_dung = None

    def _bfs(self, o):
        cha = {o: None}; kc = {o: 0}; q = collections.deque([o])
        while q:
            c, r = p = q.popleft()
            for dc, dr in PHIM:
                n = (c + dc, r + dr)
                if n not in kc and 0 <= n[0] < self.C and 0 <= n[1] < self.H and self.l[n[1]][n[0]] == "0": kc[n] = kc[p] + 1; cha[n] = p; q.append(n)
        return kc, cha

    def chon(self, o, mon):
        kc, cha = self._bfs(o); tot = (0, None, [])
        for m in mon:
            if m not in kc: continue
            d = []; p = m
            while p is not None: d.append(p); p = cha[p]
            g = sum(mon.get(x, 0) for x in d) / (kc[m] + 1)
            if g > tot[0]: tot = (g, m, d[::-1])
        self.dich, self.duong = tot[1], tot[2]

    def buoc(self, m, do, now):
        mon = {(d[0], d[1]): GIA.get(d[2], 1) for d in do if (d[0], d[1]) not in self.bo}; o = (int(m["x"] // 40), int(m["y"] // 40)); dx, dy = m["x"] - o[0] * 40 - 20, m["y"] - o[1] * 40 - 20
        if o in mon and abs(dx) < 10 and abs(dy) < 10:               # đứng giữa món mà món vẫn còn
            self.t_dung = self.t_dung or now
            if now - self.t_dung > 0.6: self.bo.add(o); mon.pop(o); self.t_dung = None
        else: self.t_dung = None
        if self.dich not in mon or o not in self.duong: self.chon(o, mon)
        if self.dich is None: return None
        i = self.duong.index(o) if o in self.duong else 0
        if i + 1 >= len(self.duong): return PHIM[(-1 if dx > 0 else 1, 0)] if abs(dx) >= abs(dy) else PHIM[(0, -1 if dy > 0 else 1)]      # ô đích: lắc quanh tâm cho món ăn
        n = self.duong[i + 1]; v = (n[0] - o[0], n[1] - o[1])
        if v[0] and abs(dy) > 6: return PHIM[(0, -1 if dy > 0 else 1)]
        if v[1] and abs(dx) > 6: return PHIM[(-1 if dx > 0 else 1, 0)]
        return PHIM[v]


if __name__ == "__main__":
    J = json.load(open(os.path.join(D, "du_lieu", "bonusdark01.json"))); do = [tuple(x) for x in J["do"]]; VEC = {v: k for k, v in PHIM.items()}; buoc = 1 / 60
    ng = [{"x": x, "y": y} for _, x, y in J["nguoi"]]; nt = [NhatThuong(J["luoi"]) for _ in ng]; duoc = [collections.Counter() for _ in ng]; t = 0.0
    while t < 75 and do:
        for k, m in enumerate(ng):
            h = nt[k].buoc(m, do, t)
            if h is None: continue
            vx, vy = VEC[h]; x, y = m["x"] + vx * 200 * buoc, m["y"] + vy * 200 * buoc; c, r = int(m["x"] // 40), int(m["y"] // 40); n = (c + vx, r + vy)
            chan = not (0 <= n[0] < 19 and 0 <= n[1] < 19) or J["luoi"][n[1]][n[0]] != "0"
            if chan: x = min(x, c * 40 + 20) if vx > 0 else max(x, c * 40 + 20) if vx < 0 else x; y = min(y, r * 40 + 20) if vy > 0 else max(y, r * 40 + 20) if vy < 0 else y
            m["x"], m["y"] = x, y; o = (int(x // 40), int(y // 40))
            for d in [d for d in do if d[:2] == o]: do.remove(d); duoc[k][d[2]] += 1
        t += buoc
    print(f"{t:.0f} s, còn {len(do)} món:", collections.Counter(d[2] for d in do)); [print(J["nguoi"][k][0], sum(d.values()), dict(d)) for k, d in enumerate(duoc)]
