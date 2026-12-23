import sys,json,collections
sys.path=[p for p in sys.path if 'scratchpad' not in p]; sys.path.insert(0,'/Users/duy/Toolbomber/Bot_auto/cham')
import do_buoc2 as d2
G=json.load(open(sys.argv[1]+'nhip.json')); 
def nh(d): return '<6' if d<6 else '6-10' if d<10 else '10-13' if d<13 else '13-14' if d<14 else '14-15' if d<15 else '>=15'
for ten,loc in(('vao',lambda r:r[6]=='vao'),('MOI ly do',lambda r:True)):
    A=collections.Counter(); Y=collections.Counter(); 
    for t in G:
        for r in G[t]:
            if r[5] or not r[9] or not loc(r): continue
            _,_,dx,dy=d2.vi_tri(r[2],r[3]); A[r[4],nh(abs(dx))]+=r[8]
            if r[4]=='ngang': Y['dy<0' if dy<0 else '0-4' if dy<4 else '4-6,2' if dy<6.2 else '6,2-16' if dy<16 else '>=16']+=r[8]
    print(ten,'tong %.1f'%sum(A.values())); 
    for m in('doc','ngang','yen'): print('   ',m,{k:round(A[m,k],1) for k in('<6','6-10','10-13','13-14','14-15','>=15')})
    print('    ngang theo dy',{k:round(v,1) for k,v in Y.items()})
# tung dot vao: ket thuc co toi khe khong, quang lech
tot=0; toi=0; 
for t in G:
    R=G[t]; i=0
    while i<len(R):
        if R[i][6]=='vao' and not R[i][5]:
            j=i
            while j<len(R) and R[j][6]=='vao' and not R[j][5]: j+=1
            d=sum(r[8] for r in R[i:j]); tot+=d
            # trong 0,25 s sau co len khe khong
            k=j
            while k<len(R) and R[k][0]-R[j-1][0]<.15 and not R[k][5]: k+=1
            if k<len(R) and R[k][5] and R[k][0]-R[j-1][0]<.15: toi+=d
            i=j
        else: i+=1
print('giay lach roi len khe trong 0,15 s: %.1f / %.1f'%(toi,tot))
