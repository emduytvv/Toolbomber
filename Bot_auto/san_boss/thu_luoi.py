"""Thử _luoi_to trên game đang mở (chỉ đọc).   python thu_luoi.py PID   (nick.py không được đang chạy)"""
import sys, nick as N
from doc_game import DocGame
n = N.NguonSan.__new__(N.NguonSan); g = DocGame(int(sys.argv[1]))
class G: doc = g; su_kien = staticmethod(lambda *a, **k: None)
n.g = G(); L = n._luoi_to(); print(L and (len(L), len(L[0])), file=sys.stderr); [print(x, file=sys.stderr) for x in L or ()]
for _ in range(3): s = g.doc()
print("doc:", s and (s["man"], len(s["do"]), s["luoi"] and len(s["luoi"])), file=sys.stderr); g.dong()
