"""to.py RA.jsonl CO1/CO2/... TRAN:g1,g2|TRAN:luoi ... : cung canh, nhieu bo cong tac, 1 tien trinh. CO = chu: t tron_diem h hen_chac k tha_khe r ra_chac, 0 = tat; '+json' them. luoi = 20+3k nhu kiem_nhanh, mocX = 40+5k+X"""
import sys,os,json
R=os.environ['GOC_BA']; RA=os.path.abspath(sys.argv[1]); sys.path[:0]=[R+'/nao_pro/do']; sys.dont_write_bytecode=True; os.environ['DOI']='{}'; HERE=os.getcwd(); os.chdir(R+'/nao_pro/do')
import canh,glob
from to_doi import doi
F=open(RA,'a')
for z in sys.argv[3:]:
    t,g=z.split(':'); C=None
    gs=[20.+3*k+float(g[4:] or 0) for k in range(52) if 20.+3*k+float(g[4:] or 0)<176] if g[:4]=='luoi' else [40+5*k+float(g[3:]) for k in range(27) if 40+5*k+float(g[3:])<=172] if g[:3]=='moc' else [float(x) for x in g.split(',')]
    for co in sys.argv[2].split('/'):
        os.environ['DOI']=doi(co)
        C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); S={}
        for g_ in gs:
            r=C.chay(g_,5)
            if not r: continue
            X=dict(dinh=int(r.dinh is not None),het=len(r.het_duong),noi=r.phu_moi[1],goc=r.goc[1],goc_noi=r.goc[0],sat=len(r.sat),sat35=sum(q<=.35 for q in r.sat),trung=r.trung,qua=len(r.bong),v2=0,dut=0,lo=0)
            for _,n,k in r.sk:
                if n=='pro_vong': X['v2']+=k['vi']=='xong' and k['du']==2; X['dut']+=k['du']==2 and k['tha']==1; X['lo']+=k['vi']=='lo_gio'
            F.write(json.dumps(dict(tran=t,g=g_,co=co,X=X,cx=[r.dinh and r.dinh[:3],r.het_duong[:3]]))+'\n')
            for a,b in X.items(): S[a]=S.get(a,0)+b
            if r.dinh or r.het_duong: print('  ',t,g_,co,'DINH %s'%(r.dinh[:3],) if r.dinh else '','bi',r.het_duong,flush=True)
        print(t,co,len(S) and S,flush=True); F.flush()
