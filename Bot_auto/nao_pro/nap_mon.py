"""cửa duy nhất để nao_pro/ lấy phần CHUNG 2 não ở ../mon/"""
import importlib, os, sys
MON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mon")


def nap_mon(*ten):
    """nạp module của ../mon/ (tên riêng, không trùng ai từ khi mon/chung.py đổi thành nen_mon.py)"""
    if MON not in sys.path: sys.path.append(MON)
    return [importlib.import_module(t) for t in ten]
