def dinh(tr,id_,no,han=.8):
    """may id_ dinh trong (no-.02, no+han): khien bat / nhot moi"""
    t=no-.02
    while t<no+han:
        m=tr.mau(t); t+=.02; e=next((z for z in m[4] if z[0]==id_),None)
        if e and (e[6] or e[7]): return True
    return False
