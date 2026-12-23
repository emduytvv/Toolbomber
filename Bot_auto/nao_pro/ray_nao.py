"""NOI RAY VAO NAO (tai_lieu/thiet_ke/ke_hoach_noi_ray.md). Chi duoc nap khi nua_o.ray.bat (chon_nao.tao_nao).

NaoRay = NaoPro, CuaRay = CuaPro, chi de ham o ba cho cam: LAI (buoc 1), CUA DAT (buoc 2), VONG NOI (buoc 4-5). Chon viec, cham diem, ban do kq theo o: giu nguyen cua NaoPro.
BUOC 0: khung rong, quyet dinh y het NaoPro. Khong tu import time: ban canh / dien tap thay dong ho cua nao_pro va vong_noi, tep nay ma tu goi time thi chay sai gio o do."""
import copy
import ray, lai_ray                                          # noqa: F401  (buoc 1 dung)
from cua_pro import CuaPro
from nao_pro import NaoPro


def bat_khoa(doc_tsp):
    """boc doc_tsp: khoa tong bat (cho kiem_pro --ray va so_tat --doi)"""
    def doc():
        t = copy.deepcopy(doc_tsp()); t["nua_o"].setdefault("ray", {})["bat"] = True; return t
    return doc


class CuaRay(CuaPro):
    pass


class NaoRay(NaoPro):
    LOP_CUA = CuaRay
