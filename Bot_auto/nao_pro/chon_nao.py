"""Chon nao cho vong choi theo khoa nua_o.ray.bat (thong_so_pro.json). Khoa tat: NaoPro nhu cu va KHONG nap ray_nao / ray / lai_ray. Tach rieng khoi ray_nao.py de luc tat code ray khong duoc nap.
Khoa bat thi nap ray_nao NGAY luc nap tep nay: khi danh that, choi.nap_phong go nao/ khoi sys.path va sys.modules truoc khi dung nao, nap muon trong ham se hong (loi lo 21, xem duong_nc.py)."""
import json, os
from nao_pro import NaoPro


def ray_bat(tsp): return bool(tsp.get("danh") and ((tsp.get("nua_o") or {}).get("ray") or {}).get("bat"))


NaoRay = None
def nap(tsp):
    global NaoRay
    if NaoRay is None and ray_bat(tsp): from ray_nao import NaoRay as n; NaoRay = n


def tao_nao(so, ts, tsp, su_kien=None, xem=False):
    nap(tsp); return (NaoRay if ray_bat(tsp) else NaoPro)(so, ts, tsp, su_kien, xem)


with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thong_so_pro.json"), encoding="utf-8") as _f: nap(json.load(_f))
