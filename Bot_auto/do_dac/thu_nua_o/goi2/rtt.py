import gzip,json,sys,glob,statistics as st
D='/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/'
def q(a,p): a=sorted(a); return round(a[min(len(a)-1,int(p*len(a)))],4) if a else None
for t in sys.argv[1:]:
    R=[];H=[];cho=[];thay=set();n=0; minh=set()
    for l in gzip.open(glob.glob(D+'2026*_%s_pro.jsonl.gz'%t)[0],'rt'):
        if '"sk":"dat"' in l[:60]:
            z=json.loads(l); cho.append((z['t'],z.get('o')))
        elif '"tre_mang"' in l:
            i=l.index('"tre_mang"')+11
            try: R.append(float(l[i:i+12].split(',')[0].split('}')[0]))
            except ValueError: pass
    print(t,'dat',len(cho),'rtt n',len(R),'p10/50/90',q(R,.1),q(R,.5),q(R,.9))
