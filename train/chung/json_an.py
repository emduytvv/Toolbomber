"""json_an.py (16/12/2026): json.dumps AN TOÀN cho ghi log. Kiểu numpy (np.bool_, np.int64, ndarray...) hay lọt vào dict khung -> TypeError giết luồng não
(lô tu2 trận 3 01:47:20). Mọi chỗ ghi khung / sự kiện / lenh.jsonl dùng dumps_an thay json.dumps: không bao giờ ném lỗi vì kiểu dữ liệu."""
import json
try: import numpy as np
except ImportError: np = None


def ep(o):
    """default= cho json.dumps: np.generic -> .item(), ndarray -> tolist(), set / tuple -> list, còn lại str"""
    if np is not None:
        if isinstance(o, np.generic): return o.item()
        if isinstance(o, np.ndarray): return o.tolist()
    if isinstance(o, (set, frozenset)): return sorted(o, key=str)
    return str(o)


def dumps_an(obj, **kw):
    kw.setdefault("default", ep)
    return json.dumps(obj, **kw)
