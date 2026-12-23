"""luoi3.py <ten ra> <buoc ms> [lech ban dau x,y nhan]: tat (nho trong tat17.json) / bat"""
import sys,json,os
R='/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe'
sys.path.insert(0,R)
import luoi2 as L
def main():
    b=int(sys.argv[1]); f=R+'/tat17.json'; T=json.load(open(f)) if os.path.exists(f) else {}
    n=L.tao(69); ra=[]; so=[0,0]
    for h1 in (3,2,1,0):
        for h2 in ([0,1] if h1>=2 else [2,3]):
            for l in (-3.353,3.353):
                for ms in sorted(set(range(200,401,b))|{226,228,230}):
                    k=f'{h1} {h2} {l} {ms}'
                    if k not in T: T[k]=L.chay(n,ms,False,h1,h2,l)
                    z=L.chay(n,ms,True,h1,h2,l); so[0]+=T[k]>=316; so[1]+=z>=316
                    if z>=316>T[k]: ra.append((k,T[k],z))
                    if k in ('3 0 -1 226','3 0 -1 228','3 0 -1 230'): print(k,T[k],z,flush=True)
        json.dump(T,open(f,'w')); print('h1',h1,'dinh tat/bat',so,'moi',len(ra),ra[:12],flush=True)
if __name__=="__main__": main()
