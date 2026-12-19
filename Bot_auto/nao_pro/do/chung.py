import sys,pickle,bisect,glob,os; import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); sys.path[:0]=[R+"/nao_pro",R+"/nao"]
from duong import o_phu,o_cua,cs,BEN,VEC,tam_px
G=os.environ.get("GON_HLM36") or os.path.join(R,"do_dac","ban_ghi","gon_hlm36")+"/"
H={"Right":0,"Left":1,"Down":2,"Up":3}
_p={}
def phu(l,i,s):
    k=(l,i,s); r=_p.get(k)
    if r is None:
        if len(_p)>60000: _p.clear()
        r=_p[k]=frozenset(o_phu(l,i,min(s,14))[0])
    return r
class Tr:
    def __init__(s,f):
        d=pickle.load(open(G+f+".pkl","rb")); s.f=f; s.ev=d["ev"]; s.M=d["M"]; s.T=[m[0] for m in s.M]; s.B={}     # id -> [t hien, o, pw, kieu, t mat]
        for m in s.M:
            for b in m[5]:
                z=s.B.get(b[0])
                if z is None: s.B[b[0]]=[m[0],b[1],b[2],b[3],m[0]]
                else: z[4]=m[0]; z[2]=max(z[2],b[2])
    def mau(s,t): return s.M[max(0,min(bisect.bisect_right(s.T,t)-1,len(s.M)-1))]
    def dich(s,m): return [e for e in m[4] if not (e[6] or e[7] or e[8] or e[9])]
def vung_khac(tr,m,tru=()):
    cu={z[0] for z in m[6]}
    for b in m[5]:
        if b[0] not in tru: cu|=phu(m[2],b[1],tr.B[b[0]][2] or 8)
    return cu
def di_thang(m,e,dt):
    """nhu dich_pro.cho_dich"""
    x,y=e[2],e[3]; h=H.get(e[5])
    if h is None: return x,y
    v=max(33.3*e[4],120); q=v*min(dt,.6); i=o_cua(x,y); dc,dr=VEC[h]; cx,cy=tam_px(i); con=-((x-cx)*dc+(y-cy)*dr); k=i; ob={b[1] for b in m[5]}
    while con<q:
        j=next((j for g,j in BEN[k] if g==h),None)
        if j is None or m[2][j]!="0" or j in ob: break
        con+=40; k=j
    q=min(q,max(con,0)); return x+dc*q,y+dr*q
def buoc(l,ng,toi,chan=()):
    ra={i:0 for i in ng}; lop=list(ra)
    for b in range(1,toi+1):
        moi=[]
        for a in lop:
            for _,j in BEN[a]:
                if j not in ra and l[j]=="0" and j not in chan: ra[j]=b; moi.append(j)
        lop=moi
    return ra
def vong(tr):
    """[(sk pro_vong_tha, o, cuoi?, id bong)]"""
    L=[]
    for e in tr.ev:
        if e["sk"]=="pro_vong_tha": L.append(dict(e))
        elif e["sk"]=="pro_don" and e["kieu"].startswith("vong") and L and "o" not in L[-1]: L[-1]["o"]=e["o"]; L[-1]["gocs"]=e.get("goc") or ()
    dung=set()
    for n,d in enumerate(L):
        d["cuoi"]=n+1==len(L) or L[n+1]["k"]<=d["k"]; d["id"]=min((i for i,b in tr.B.items() if i not in dung and b[1]==d.get("o") and -.02<=b[0]-d["t"]<=.25),key=lambda i:tr.B[i][0],default=None)
        if d["id"] is not None: dung.add(d["id"])
    return [d for d in L if d["id"] is not None]
