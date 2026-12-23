"""Chon nao cho vong choi theo khoa nua_o.ray.bat (thong_so_pro.json). Khoa tat: NaoPro nhu cu va KHONG nap ray_nao / ray / lai_ray. Tach rieng khoi ray_nao.py de luc tat code ray khong duoc nap."""
from nao_pro import NaoPro


def ray_bat(tsp): return bool(tsp.get("danh") and ((tsp.get("nua_o") or {}).get("ray") or {}).get("bat"))


def tao_nao(so, ts, tsp, su_kien=None, xem=False):
    if not ray_bat(tsp): return NaoPro(so, ts, tsp, su_kien, xem)
    from ray_nao import NaoRay
    return NaoRay(so, ts, tsp, su_kien, xem)
