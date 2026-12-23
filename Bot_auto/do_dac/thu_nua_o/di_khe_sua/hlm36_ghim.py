from pathlib import Path
def main():
    f=Path('nao_pro/kiem_pro.py')
    lines=f.read_text().splitlines(True)
    assert len(lines)==3469
    lines[901]='''def _luat_khe_cu():
    """Chỉ ghim các ca so công tắc cũ. Mỗi bàn nhận một bộ số riêng."""
    from unittest.mock import patch
    doc = doc_tsp
    def cu():
        tsp = doc()
        tsp["nua_o"]["di_khe"] = False
        return tsp
    return patch(__name__ + ".doc_tsp", cu)


'''+lines[901]
    for i in (945,960,964,967,981,1009,1011,1016,1029,1033,1038,1043,1114,1115,1130,1135,1143,1148,1189,1612,1623,1632):
        l=lines[i-1]; sp=l[:-len(l.lstrip())]
        lines[i-1]=sp+'with _luat_khe_cu():\n    '+l
    lines[1978]='''    # B275 dùng chung dữ liệu B274. Dựng lại đúng cặp này để B274 vẫn thử cờ ngoài.
    with _luat_khe_cu():
        o, tia, lech, giu, them = CANH["hai cột cùng cháy sau 0,9 s"]
        a = chay(o, tia, GH, lech, giu, .0085, them=them)
        b = chay(o, tia, (), lech, giu, .0085, them=them)
'''
    f.write_text(''.join(lines))
if __name__ == "__main__":
    main()
