"""Hồi quy ngoại tuyến. Chạy từ Bot_auto qua do_dac/nang.sh."""
import hashlib
from pathlib import Path
import runpy
import tempfile
import sys
from copy import deepcopy
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bang_diem as b

QT = b.sach_mang.quy_tac()
so = sai = 0


def thu(ten, dk):
    global so, sai
    so += 1
    try:
        ok = bool(dk())
    except Exception as e:
        ok = False
        ten += f" ({type(e).__name__} {e})"
    sai += not ok
    print("ĐẠT" if ok else "KHÔNG", ten, flush=True)


def doc(gio):
    ngay = "20261219" if gio.startswith("23") else "20261220"
    return b.BG / f"{ngay}_{gio}_pro.jsonl.gz"


def hinh():
    san = b.San()
    ra = {}
    for s, d in b.mau(doc("060749"), hashlib.sha256()):
        if "sk" in d or "phim" in d or s.get("man") != 4 or not s.get("luoi") or not s.get("nguoi"):
            continue
        vung = san.doc(s, d)
        g = s["gio"]
        if g in (20.177, 20.231, 28.018):
            n = next(n for n in s["nguoi"] if n["minh"])
            ra[g] = round(b.dien_tich(n["x"], n["y"], vung), 1)
        if g > 28.018:
            break
    return ra


def tran(gio):
    s = b.mot_tran(doc(gio), QT)
    v = s["_vet"]
    mon = s["mon"][1]
    B = v["bong"]

    def in_thu():
        out = StringIO()
        with redirect_stdout(out):
            b.in_bang({"": [(gio,dict(s,_tinh=s["_sach"]["sach"]))]}, True)
        return "CHÍNH" in out.getvalue() and "Món mang mà không dùng" in out.getvalue()

    def dinh(t, duoi=""):
        return next(z for z in v["dinh"] if z["gio"] == t and z["ai"].endswith(duoi))

    def dung(k, t):
        return next(u for u in v["dung"] if u["mon"] == k and u.get("kich", u["gio"]) == t)

    def bong(i):
        return next(d for d in v["vong"]+v["goc"] if d.get("id") == i)

    def ca(ten, dk):
        thu(gio + " " + ten, dk)

    ca("in trọn bảng kể cả món chưa đo", in_thu)
    ca("độ sạch và đủ đầu cuối", lambda: not s["_loi"] and s["_sach"]["sach"] == (gio not in ("091251", "232433")))
    ca("đủ nguồn dính", lambda: sum(s["dinh_vi_bom_"+k][1] for k in ("minh","may","khong_ro"))
       == s["dinh"][1] == (5 if gio == "091251" else 0))
    ca("món ngoài ô 8, bỏ món không dùng nếu bẩn", lambda: {"needle","trap","cautoshield"} <= mon.keys()
       and bool(s["mon_khong_dung"]) == s["_sach"]["sach"])
    ca("ích + gặp khiên + phí + chưa rõ bằng dùng", lambda: all(
        x["hieu_qua"] + x.get("gap_khien", 0) + x["phi"] + x["chua_ro"] == x["dung"]
        for x in mon.values() if x["hieu_qua"] is not None))
    ca("in được mọi món, Keo và bẫy chưa đo", lambda: all(b.dong_mon([x]) for x in mon.values()) and
       all("chưa đo" in b.dong_mon([mon[k]]) for k in ("glue","trap","banana") if k in mon))
    ca("mỗi lần dính tối đa một đòn", lambda: len({hit for u in v["dung"] for hit in u.get("trung", [])})
       == sum(len(u.get("trung", [])) for u in v["dung"]))
    ca("ghép nhốt → chết 1–1 và không dùng lại bóng", lambda:
       s["nhot_den_chet_pt"][1] == sum(not d["minh"] and d["nhot"] is not None for d in v["guc"])
       and len({u["id"] for u in v["vong"]+v["goc"] if "id" in u}) == sum("id" in u for u in v["vong"]+v["goc"]))
    if gio == "060749":
        ca("+ #80 nổ 34,618 → 0335 nhốt 34,818", lambda: B[80]["no"]==34.618 and dinh(34.818,"0335")["bong"] == [80] and dinh(34.818)["nguon"] == "minh")
        ca("− #24 máy 0133 nhốt 16,210", lambda: dinh(16.21,"0133")["bong"] == [24] and dinh(16.21)["nguon"] == "may")
        ca("19/72 gốc múa", lambda: s["goc_noi_pt"][1:]==(19,72))
        ca("10/157,312 s = 3,81/phút", lambda: s["nhot_may_moi_phut"][1] == 10 and round(10/s["nhot_may_moi_phut"][2],2)==3.81)
        ca("+ #136 khiên máy 0754 lúc 66,600", lambda: B[136]["no"]==66.764 and 136 in dinh(66.6,"0754")["bong"] and dinh(66.6)["nguon"]=="minh")
        ca("+ gốc #57 → #66 cùng nổ 26,701", lambda: bong(57)["noi"] and bong(57)["no"] == bong(66)["no"] == 26.701)
        ca("− #72 nổ một mình 31,960", lambda: not bong(72)["noi"] and bong(72)["no"] == 31.96)
        ca("+ #133 hiện 63,267, cùng #129 nổ 63,591, sát và phủ mới", lambda:
           bong(133)["hien"] == 63.267 and bong(133)["no"] == 63.591 and 129 in bong(133)["goc"]
           and bong(133)["sat"] and bong(133)["phu"])
        ca("− #66 không sát, #74 lúc 29,743 không phủ", lambda: not bong(66)["sat"] and not bong(74)["phu"] and bong(74)["hien"]==29.743)
        ca("5/19 sát, 12/19 và 12/24 phủ mới", lambda: s["qua_cuoi_sat_pt"][1:]==(5,19)
           and s["phu_may_pt"][1:]==(12,19) and s["phu_moi_qua_pt"][1:]==(12,24))
        ca("+ Khiên tay 27,811 đỡ tia #64/#70, không mất tự động", lambda:
           B[64]["no"]==B[70]["no"]==28.018 and dung("shield",27.819)["bat"]==27.811 and dung("shield",27.819)["ich"] and not s["mat_khien_tu_dong"][1])
        ca("nhốt 16 lần, 4 lần gục do chạm", lambda: s["nhot_den_chet_pt"][1:]==(4,16) and s["ha_minh"][1]==4)
    elif gio == "060434":
        ca("+ Đinh 37,63 #76/#78, nhốt 37,689 chưa rõ chủ", lambda: dung("pin",37.63)["cum"]==[76,78]
           and dinh(37.689)["don"]==("pin",37.63) and dinh(37.689)["nguon"]=="khong_ro")
        ca("− Đinh 29,14 #57 nổ, #61 còn", lambda: B[61]["no"]>B[57]["no"]==29.201 and dung("pin",29.14)["cum"]==[57] and not dung("pin",29.14)["ich"])
        ca("Phi tiêu 102,47 #199 hai khiên trước nổ, một lần gặp", lambda:
           B[199]["no"]==102.726 and dung("dart",102.47)["cum"]==[199] and dung("dart",102.47)["gap_khien"]
           and all(dinh(t)["nguon"]=="may" and "don" not in dinh(t) for t in (102.602,102.636))
           and mon["dart"]["hieu_qua"]==0 and mon["dart"]["gap_khien"]==1)
        ca("− Phi tiêu 114,95 #225 nổ 115,203", lambda: dung("dart",114.95)["cum"]==[225]
           and dung("dart",114.95)["no"]==115.203 and not dung("dart",114.95)["ich"])
        ca("− Kích 32,87 #72 cùng #67–70", lambda: dung("remote",32.87)["cum"]==[67,68,69,70,72] and not dung("remote",32.87)["ich"])
        ca("+ Khiên đội 29,069 đỡ #57 lúc 29,201", lambda: dung("tshield",29.326)["bat"]==29.069 and dung("tshield",29.326)["ich"])
        ca("− #178 lúc 92,003 phủ vùng cũ", lambda: B[178]["cu"] and bong(178)["hien"]==92.003 and not bong(178)["phu"])
    elif gio == "232748":
        ca("+ #66 nhốt 28,642 và bật khiên 28,675 chỉ một món", lambda:
           dung("remote",28.51)["cum"]==[66] and dinh(28.642)["don"]==dinh(28.675)["don"]==("remote",28.51))
        ca("− Đinh #54/#55 không phủ khiên 25,000 của #59", lambda: B[54]["no"]==B[55]["no"]==24.725 and not dinh(25.)["tranh"]
           and 59 in dinh(25.)["bong"] and "don" not in dinh(25.) and dung("pin",24.59)["ich"] is False)
        ca("− #101 không nhận khiên 48,884 ngoài 400 ms", lambda: B[101]["no"]==48.376 and B[102]["no"]==49.11 and not dinh(48.884)["tranh"]
           and 102 in dinh(48.884)["bong"] and not dinh(48.884).get("don"))
        ca("+ #108 lệnh 52,53 hiện 52,610, nổ 53,052 với #105", lambda: B[108]["dat"]==30 and bong(108)["o"]==15 and bong(108)["gio"]==52.53
           and bong(108)["hien"]==52.61 and bong(108)["no"]==53.052 and bong(108)["cuoi"]
           and bong(108)["goc"]==[105] and not bong(108)["sat"])
        ca("+ #102 hiện 48,701 phủ mới, không phải cuối", lambda: bong(102)["hien"]==48.701 and bong(102)["phu"] and not bong(102)["cuoi"])
        ca("phủ mới 10/34 đúng ô và 11/35 gồm #108", lambda:
           s["phu_dung_o"][1:]==(10,34) and s["phu_moi_qua_pt"][1:]==(11,35))
        ca("17/27 quả cuối sát", lambda: s["qua_cuoi_sat_pt"][1:]==(17,27))
        ca("nhốt → chết 4/17, tự khai 3/7", lambda: s["nhot_den_chet_pt"][1:]==(4,17) and s["cham_tu_khai"][1:]==(3,7))
    elif gio == "091251":
        ca("+ #4 nổ 5,958, tự động 6,050, không tính bấm tay", lambda:
           dinh(6.05)["bong"]==[4] and dung("autoshield",6.058)["bat"]==6.05 and mon["shield"]["gio"]==[22.318])
        ca("+ gần #8 gia hạn 9,267, túi trừ 11,908", lambda: B[8]["no"]==9.059 and dung("autoshield",11.908)["bat"]==9.267 and s["mat_khien_tu_dong"][1]==2)
        ca("5 lần dính chia 2 mình, 1 máy, 2 chưa rõ", lambda:
           [s["dinh_vi_bom_"+k][1] for k in ("minh","may","khong_ro")]==[2,1,2])
        ca("− Khiên đội 49,30 sau #111 không trừ", lambda: B[111]["no"]==48.492 and not mon["tshield"]["dung"] and dinh(49.309)["loai"]=="nhot")
        ca("+ #92 nhốt 44,375 và lần 49,309 đều thoát kèm Kim", lambda: 92 in dinh(44.375)["bong"]
           and dinh(44.375)["ra"]==46.3 and dinh(49.309)["ra"]==50.209 and mon["needle"]["gio"]==[46.483,50.183]
           and s["kim_cuu"][1]==2)
        ca("− #113/#114 nhốt 51,950 → gục 54,084 trước Kim", lambda:
           B[113]["no"]==B[114]["no"]==51.683 and 113 in dinh(51.95)["bong"] and dinh(51.95)["ra"]==54.084 and s["minh_guc"][1]==s["chet_truoc_kim"][1]==1)
        ca("− Lò xo gần #74 lệnh 32,633/33,733 chỉ dùng một", lambda: B[74]["dat"]==174 and mon["spring"]["gio"]==[33.651] and mon["spring"]["hieu_qua"]==1)
    elif gio == "161135":
        ca("26,741 báo thiếu túi, không in r d k c", lambda: 26.741 in s["_thieu_tui"]
           and not set("rdkc").intersection(mon))
    elif gio == "161802":
        ca("Đinh 29,38 tâm 32 → máy R ô 40, đủ 480 px²", lambda:
           dinh(29.667)["tam"] == [32] and dinh(29.667)["px"] == 480
           and dinh(29.667)["don"] == ("pin",29.38) and mon["pin"]["hieu_qua"] == 2)
        ca("Bóng điều khiển 50,87 · #109 lên ô 56 trước #113, khiên có trước nổ", lambda:
           dinh(50.918)["bong"] == [109] and "don" not in dinh(50.918)
           and dung("remote",50.87)["gap_khien"] and mon["remote"]["hieu_qua"] == 1)
    elif gio == "232433":
        ca("+ Lò xo cạnh #308 bấm 165,135, trừ 165,275", lambda: B[308]["dat"]==118 and B[308]["hien"]==165.126 and dung("spring",165.275)["ich"])
    else:
        ca("thắng sạch", lambda: s["thang"][1] == 1)
    print(f"  {gio} · {b.gop([s['nhot_may_moi_phut']])} · dính {s['dinh'][1]} ·",
          " ".join(f"{k} {mon[k]['hieu_qua']}/{mon[k]['dung']}" for k in ("pin","dart","remote")))


def gia():
    def diem(n, dinh=0, hd=None):
        return dict(_loi=[], _sach={"sach":True}, dinh=("dem",dinh), het_duong=("dem",n),
                    nhot_may_moi_phut=("phut", n, 1), het_duong_bn=None if hd is None else ("dem",hd))

    def xet(ns, tang=(0,0,0)):
        return b.xet_cap([(diem(20),diem(n,t)) for n,t in zip(ns,tang)], QT)[0]
    thu("giả · đúng +15%, hơn 2/3, TK tăng vẫn giữ", lambda: xet([25,24,20])==0)
    thu("giả · tăng 1 dính không giữ", lambda: xet([25,24,20],[1,0,0])==2)
    thu("giả · dính tăng 2 cặp thì bỏ", lambda: xet([25,24,20],[1,0,1])==1)
    thu("giả · tăng dưới 15% hoặc chỉ hơn 1 cặp", lambda: xet([22,22,22])==xet([35,20,20])==2)
    thu("giả · hết đường BN tăng", lambda: b.xet_cap([(diem(20,0,0),diem(25,0,1))]*3,QT)[0]==2)
    thu("giả · thiếu cặp hoặc ít nhốt", lambda: xet([30,30])==b.xet_cap([(diem(1),diem(2))]*3,QT)[0]==2)
    lo = dict(cu="cu",moi="moi",don="ok",xong=True,ma_ra=0,bo_kiem_may=False,tran=[
        dict(ban=x, ma=0, sach=True, dau_ban=x+"123",commit=x,danh_bu=False,nguoi_that=[],so_nhot=0) for x in ("cu","moi")*3])
    ds = [diem(n) for n in (20,25)*3]
    for t,d in zip(lo["tran"],ds):
        t["dau_nao"]=d["_dau_nao"]=("a" if t["ban"]=="cu" else "b")*64
        d["_ban"]=t["dau_ban"]

    def thieu_dau(k, bo=False):
        x,y=deepcopy(lo),deepcopy(ds)
        if bo:
            for d in y[1::2]: d["dinh"]=("dem",1)
        for t,d in zip(x["tran"],y):
            if k=="soi":
                d.pop("_ban")
                d.pop("_dau_nao")
                t.pop("dau_nao")
            else:
                (d if k.startswith("_") else t).pop(k)
        m,ly=b.ket_luan({},[(x,y)],QT,False)
        return m==2 and "thiếu dấu" in ly
    for k in ("soi","_ban","_dau_nao","dau_ban","dau_nao"):
        thu("giả · thiếu dấu "+k+" không GIỮ/BỎ",lambda:thieu_dau(k) and thieu_dau(k,True))

    def dau_log():
        x = deepcopy(lo)
        nhat_ky = []
        for i,t in enumerate(x["tran"]):
            t.update(file=f"{i}.gz",guc=False)
            d = dict(t,ban=t.pop("dau_ban"))
            nhat_ky.append("KQ_TRAN "+b.json.dumps(d))
        with tempfile.TemporaryDirectory(dir="/private/tmp") as tmp:
            f = Path(tmp)/"lo_gia.json"
            f.write_text(b.json.dumps(x))
            (Path(tmp)/"gia.log").write_text("\n".join(nhat_ky))
            with redirect_stdout(StringIO()):
                doc_lai=b.doc_lo(f)
            m,ly=b.ket_luan({},[(doc_lai,ds)],QT,False)
            return m==2 and "thiếu dấu" in ly
    thu("giả · dấu từ log không thay dấu gốc trong JSON",dau_log)

    def ma(l):
        try:
            return b.ket_luan({},[(l,ds)],QT,False)[0]
        except ValueError:
            return 2
    thu("giả · lô đủ cặp", lambda: ma(lo)==0)
    lo2 = deepcopy(lo)
    lo2["tran"].reverse()
    thu("giả · gộp đảo bên chỉ đối chiếu", lambda: "gộp có điều kiện" in b.ket_luan({},[(lo,ds),(lo2,ds[::-1])],QT,False)[1])
    for k in ("ma_ra","bo_kiem_may"):
        thu("giả · thiếu "+k, lambda: ma({i:v for i,v in lo.items() if i!=k})==2)
    thu("giả · mã cuối 7 hoặc bỏ kiểm máy", lambda: ma(dict(lo,ma_ra=7))==ma(dict(lo,bo_kiem_may=True))==2)
    def gop(khac):
        x, y = deepcopy(lo), deepcopy(lo2)
        a, z = deepcopy(ds), deepcopy(ds[::-1])
        for nhom, diem_, sau in ((x,a,False),(y,z,True)):
            for t,d in zip(nhom["tran"], diem_):
                dau = "a" if t["ban"]=="cu" else ("b" if not sau or not khac else "c")
                d["_dau_nao"] = t["dau_nao"] = dau*64
                if sau:
                    t["dau_ban"] += "4"
                    d["_ban"] = t["dau_ban"]
        m, ly = b.ket_luan({}, [(x,a),(y,z)], QT, False)
        return m == 2 and "gộp có điều kiện" in ly and "moi1234" in ly and "mới moi123 |" in ly
    thu("giả · khác dấu bản phải cùng dấu não",lambda:gop(False) and not gop(True))
    thu("giả · cùng bên đầu không gộp", lambda: b.ket_luan({},[(lo,ds),(lo,ds)],QT,False)[0]==2)
    thu("giả · tệp lặp giữa hai bên", lambda: b.ket_luan({},[(lo,[dict(d,_dau="trung") for d in ds])],QT,False)[0]==2)
    bu = deepcopy(lo)
    bu["tran"].insert(1,dict(bu["tran"][1],sach=False))
    bu["tran"][2]["danh_bu"] = True
    ban = [ds[0],dict(ds[1],_sach={"sach":False}),*ds[1:]]
    thu("giả · bù đúng bên sau trận bẩn", lambda: b.ket_luan({},[(bu,ban)],QT,False)[0]==0)
    thu("giả · chỉ cùng dấu, khác nhãn", lambda: ma(dict(lo,tran=[dict(d,dau_ban="chung") for d in lo["tran"]]))==2)
    thu("giả · cây làm việc thiếu dấu", lambda: ma(dict(lo,moi="cây làm việc",tran=[dict(d,dau_ban=None) for d in lo["tran"]]))==2)
    thu("giả · lô dở, cùng bản, chẩn đoán", lambda: ma(dict(lo,xong=False))==ma(dict(lo,moi="cu"))==b.ket_luan({},[(lo,ds)],QT,True)[0]==2)
    for k, v in (("ma",7),("nguoi_that",["lạ"]),("dau_ban","moi123"),("ban","moi")):
        loi = deepcopy(lo)
        loi["tran"][0][k] = v
        thu(f"giả · chặn lỗi {k}", lambda: ma(loi)==2)
    def truoc_xong():
        def mau(f, dau):
            ns=[dict(id=str(i),minh=i==0,ma="N01",song=1,guc=0,nhot=0,khien=0,bat_tu=0,
                     x=20+i*40,y=20,x2=20+i*40,y2=20) for i in range(5)]
            for i in range(5):
                me=dict(ns[0],nhot=i==1,guc=i>=2,song=i<2)
                yield dict(gio=i*.1,t=10+i*.1,nguoi=[me]+ns[1:],man=4,xong=i==4,luoi="0"*195,
                           bong=[],tia=[],tui={"needle":1}), {}
        with patch.object(b,"mau",mau):
            r=b.doc_tho(None)
        return len(r["guc"])==1 and r["guc"][0]["gio"]==.2 and r["ds"][0]["kq"]=="chet"
    thu("giả · gục trước mẫu xong chỉ một lần", truoc_xong)
    def sai_chu():
        san=b.San()
        san.bong={2:dict(t=1.1,id=2,dat=10,minh=False)}
        vt, gm=b.noi(dict(san=san,sk=[dict(t=1.,gio=0,sk="pro_vong_tha",k=1),
                     dict(t=1.,gio=0,sk="pro_don",kieu="vong1",o=10,goc=[1])]))
        return "id" not in vt[0]
    thu("giả · từ chối quả nối đúng ô nhưng của máy", sai_chu)
    def chan_gio():
        with patch.object(b.Path,"glob",return_value=[doc("060749"),doc("060749")]):
            try:
                b.file_("060749")
            except ValueError:
                return b.file_(doc("060749")) == doc("060749")
            return False
    thu("giả · trùng giờ khác ngày, dùng đúng đường dẫn", chan_gio)
    thu("giả · bỏ nt, giây còn ≤0,25 và gộp ô", lambda: set(b.tia_song(
        [(0,0,.25,0,0),(1,0,.5,1,1),(2,0,.251,2,2)],{(0,0,0,0):0,(1,0,1,1):1,(2,0,2,2):0}))=={(2,2,2)})
    def cuu():
        r = dict(khien=[dict(t=1,gio=1,minh=True,do=True,het_trong=False)],
                 dung=[dict(t=1.1,gio=1.1,mon="cautoshield"),dict(t=2,gio=2,mon="cneedle")],
                 ds=[dict(t=1.3,gio=1.3,minh=True,het=2,kq="thoat")])
        b.cuu(r)
        return len(r["ds"])==1 and r["ds"][0]["kim"]=="cneedle" and r["khien"][0]["mon"]=="cautoshield"
    thu("giả · khiên đôi rồi nhốt trong 0,5 s chỉ một vụ, đúng Kim đôi", cuu)


def bien():
    def trong_mau(ms):
        me = dict(minh=True, nhot=0, guc=0, x=0, y=0, x2=0, y2=0)
        gio = [0, .501, (501 + ms)/1000] + [i/2 for i in range(4, 361)]
        def doc_gia(f):
            yield {}, {"sk":"vao_tran"}
            for i, g in enumerate(gio):
                yield dict(man=4, nguoi=[me], gio=g, t=g, xong=g==180,
                           goi=i, tre_mang=.04), None
            yield {}, {"sk":"het_tran"}
        with patch.object(b.sach_mang, "doc", doc_gia):
            r = b.sach_mang.mot(None, QT)
        if ms < 1000:
            return r["du"] and r["sach"]
        return not r["du"] and not r["sach"] and "THIẾU DỮ LIỆU" in b.sach_mang.chu(r)
    for ms in (999, 1000, 1001):
        thu(f"giả · khoảng trống từ 0,501 s dài {ms} ms", lambda: trong_mau(ms))

    def mat_doan():
        with patch.object(b.sach_mang,"mot",return_value={"du":False,"ly_do":["mất đoạn"]}), \
                patch.object(b,"doc_tho",side_effect=AssertionError("đã chấm tệp thiếu")) as doc_tho:
            try: b.mot_tran(None, QT)
            except ValueError as e: return "THIẾU DỮ LIỆU" in str(e) and not doc_tho.called
        return False
    thu("giả · không chấm khi mất đoạn",mat_doan)

    def dinh(nhot, tru):
        dem = b.DinhCu()
        for t in (.2, 1., 1.1, 1.3, 5.):
            dem.them(dict(gio=t,t=t,tui={"autoshield":int(t<tru)}),
                     dict(guc=0,nhot=nhot and t==1.3,khien=1<=t<1.3,khien_ms=0))
        return sum(dem.dem())
    thu("bật 1,0 trừ 1,1 nhốt 1,3 → 2",lambda:dinh(True,1.1)==2)
    thu("bật 1,0 trừ muộn 5,0 không nhốt → 1",lambda:dinh(False,5.)==1)

    def tia():
        san = b.San()
        ra = {}
        for s,d in b.mau(doc("161802"),hashlib.sha256()):
            if "sk" in d or "phim" in d or s.get("man") != 4 or not s.get("luoi") or not s.get("nguoi"):
                continue
            san.doc(s,d)
            if s["gio"] in (29.634,29.667):
                ra[s["gio"]] = {a["o"]:set(a["tia"]) for a in san.tam if a["gio"]==29.443}
            if s["gio"] > 29.667: break
        return (39 in ra[29.634][32] and 40 not in ra[29.634][32] and 40 in ra[29.667][32]
                and 38 in ra[29.667][36] and not {39,40}.intersection(ra[29.667][36]))
    thu("161802 · tâm 32 tới 39 rồi 40, tâm 36 dừng ở 38",tia)

    def tom(kiem, thua):
        du = {"ban_tay":"ĐẠT\n"*63, "dien_tap_0":"XONG 1000 1040 dinh 0 het duong 0 vang 0\n",
              "kiem_canh":kiem, "dau_tran":"dính 0 [] hết đường 0\n","tre_ca":"2 cảnh, dính 0\n"*5,
              "canh_a":"232433 {}\n060434 {'canh': 93}\n","canh_b":"232748 {}\n060749 {'canh': 94}\n"}
        with tempfile.TemporaryDirectory(dir="/private/tmp") as tmp:
            for k,v in du.items(): (Path(tmp)/(k+".txt")).write_text(v+"MA 0 GIAY 1\n")
            if thua: (Path(tmp)/"dien_tap_1.txt").write_text("MA 1 GIAY 1\n")
            with patch.object(sys,"argv",["tom_kiem.py",tmp]),redirect_stdout(StringIO()) as out:
                try: runpy.run_path(str(b.D/"tom_kiem.py"))
                except SystemExit as e: return e.code,"KHÔNG" in out.getvalue()
    ab = "ĐẠT  A 232433\nĐẠT  B 232748\n"
    thu("tóm kiểm đủ",lambda:tom(ab,False)==(0,False))
    thu("tóm kiểm tệp thừa lỗi",lambda:tom(ab,True)==(2,True))
    thu("tóm kiểm thiếu B",lambda:tom(ab.split("ĐẠT  B")[0],False)==(2,True))
    thu("tóm kiểm A lặp",lambda:tom(ab.replace("B","A"),False)==(2,True))


def thu_mon():
    """Mẫu nổ ở t=1. Thân hình vẽ luôn trọn ô 0, x2 có thể ở ngoài."""
    def gia_mon(dt=0, co="khien", x2=20, y2=20, truoc=None, het=2, den=1, khac=False):
        def mau(f, dau):
            for sk in ("pro_bam", "pro_mon"):
                yield {}, dict(sk=sk, t=.91, gio=.21, mon="pin", kieu="dinh", o=0)
            for t in sorted({.8, .9, 1., 1+dt, den, 1.5}):
                ns = [dict(id=str(i), minh=i==0, ma="N01", song=1, guc=0, nhot=0,
                           khien=0, bat_tu=0, khien_ms=0, x=20, y=20, x2=x2, y2=y2)
                      for i in range(5)]
                if truoc:
                    ns[1][truoc] = 1
                if t >= 1+dt:
                    ns[1][co] = 1
                    ns[1]["khien_ms"] = 900
                tia = []
                if t >= 1:
                    tia.append([0, 0, .6, 0, 0])
                    if den <= t <= het:
                        tia.append([1, 0, .6, 1, 2])
                    if khac:
                        tia.extend([[2, 0, .6, 0, 0], [1, 0, .6, 1, 0]])
                tho = {f"{c},{r},{l},{h}": (bytes(47)+b"\x01\0\0").hex() for c,r,_,l,h in tia}
                s = dict(gio=t-.7, t=t, nguoi=ns, man=4, xong=t==1.5, luoi="0"*195,
                         bong=[], tia=tia, tui={"pin":int(t<1)})
                yield s, dict(tho_tia=tho, tia=tia, tui=s["tui"])
        with patch.object(b, "mau", mau):
            r = b.doc_tho(None)
        b.kich(r)
        return r["dung"][0], b.mon_tran(r)["pin"]

    def gap(**kw):
        u, m = gia_mon(**kw)
        return (u.get("gap_khien") and not u.get("ich") and not u["trung"]
                and m["gap_khien"] == 1 and m["phi"] == m["chua_ro"] == 0
                and "gặp khiên 1" in b.dong_mon([m]))
    thu("khiên bật trước 1 ms → gặp khiên", lambda: gap(dt=-.001))
    thu("khiên đã bật rồi gia hạn → gặp khiên", lambda: gap(truoc="khien", dt=.1))
    thu("bất tử từ trước nổ → gặp khiên", lambda: gap(truoc="bat_tu", dt=.1))
    thu("nhốt sớm 1 ms không tính", lambda: gia_mon(-.001,"nhot")[1]["phi"] == 1)
    for co, ten in (("nhot", "Nhốt"), ("khien", "Khiên")):
        thu(ten+" đúng mẫu nổ", lambda: gia_mon(0,co)[0]["cung_mau"] and gia_mon(0,co)[0]["ich"])
        thu(ten+" +400 nhận, +401 loại", lambda: gia_mon(.4,co)[0]["ich"] and gia_mon(.401,co)[1]["phi"] == 1)
    thu("hình đủ, thân chồng 315 px² loại, 316 nhận", lambda:
        gia_mon(x2=75)[1]["phi"] == 1 and gia_mon(y2=26.125)[0]["ich"])
    thu("tia đến sau cờ", lambda: gia_mon(x2=60, den=1.1)[1]["phi"] == 1)
    thu("tia đã tắt trước cờ", lambda: gia_mon(.02, x2=60, het=1)[1]["phi"] == 1)
    thu("cụm khác cũng đủ → chưa rõ, chỉ chồng 165 px² → nhận", lambda:
        gia_mon(x2=60, khac=True)[1]["chua_ro"] == 1 and gia_mon(x2=35, khac=True)[1]["hieu_qua"] == 1)

    def tieu():
        s = b.mot_tran(doc_21("021408"), QT)
        m = s["mon"][1]["dart"]
        u = next(u for u in s["_vet"]["dung"] if u.get("kich")==66.65)
        return (m["dung"], m["no"], m["no_do_tieu"]) == (2,1,0) and u["no"] == 67.025 and not u["no_do_tieu"] and "ich" not in u
    def doi():
        s = b.mot_tran(doc_21("020846"), QT)
        m = s["mon"][1]["needle"]
        return (9.025 not in m["gio"] and m["doi_do"] == 1 and "đổi đồ 1" in b.dong_mon([m])
                and any(u["gio"] == 9.025 and u["mon"] == "needle" for u in s["_vet"]["doi_do"]))
    def doc_21(gio):
        return b.BG / f"20261221_{gio}_pro.jsonl.gz"
    thu("021408 · #145 có nổ, chưa xác nhận do tiêu", tieu)
    thu("020846 · Kim giảm khi nhặt Kính, không bấm", doi)

    def doi_co_bam():
        def mau(f, dau):
            yield {}, dict(sk="pro_bam", t=.9, gio=.2, mon="pin")
            for t in (.8, 1., 1.2):
                ns = [dict(id=str(i), minh=i==0, ma="N01", song=1, guc=0, nhot=0,
                           khien=0, bat_tu=0, x=20, y=20, x2=20, y2=20) for i in range(5)]
                tui = dict(pin=2*int(t<1), scanner=int(t>=1))
                yield dict(gio=t-.7, t=t, nguoi=ns, man=4, xong=t==1.2, luoi="0"*195,
                           bong=[], tia=[], tui=tui), dict(tui=tui)
        with patch.object(b, "mau", mau):
            m = b.mon_tran(b.doc_tho(None))["pin"]
        return m["dung"] == m["doi_do"] == 1
    thu("giảm hai Đinh, một lệnh, nhặt một Kính → dùng một, đổi một", doi_co_bam)

    def don(gio, t):
        r = b.doc_tho(doc_21(gio))
        b.cuu(r)
        b.kich(r)
        return next(u for u in r["dung"] if u.get("kich")==t)
    thu("120613 · Đinh phủ 480, tâm 193 chỉ 291,2 px²", lambda: don("120613",28.66)["ich"])
    thu("135051 · bật khiên lúc còn bất tử, không nhận bào", lambda: don("135051",76.46)["gap_khien"])
    def tranh():
        r = b.doc_tho(doc_21("132741"))
        b.cuu(r)
        b.kich(r)
        u = next(u for u in r["dung"] if u.get("kich")==32.37)
        co = [z["gio"] for z in r["ds"] if not z["minh"] and 32.3 <= z["gio"] <= 33.1 and z["tranh"]]
        return co == [32.632] and u["tranh"] and not u["trung"] and "ich" not in u and not u.get("gap_khien")
    thu("132741 · Đinh và tâm 185 đều phủ đủ, chỉ một lần tranh", tranh)

    for gio, ds in [("132426", [66.87,14.93,32.64]), ("133057", [32.99,83.16]),
                    ("133726", [118.42,91.62]), ("134115", [23.34]),
                    ("134737", [87.93,30.72,52.50]), ("135408", [14.41])]:
        r = b.doc_tho(doc_21(gio))
        b.cuu(r)
        b.kich(r)
        for t in ds:
            u = next((u for u in r["dung"] if u.get("kich")==t), {})
            thu(f"{gio} · {t:.2f} gặp khiên", lambda: u.get("gap_khien") and "ich" not in u and not u["trung"])


def main():
    for gio in ("060434","060749","232433","232748","091251","153556","161802","161135"):
        try:
            tran(gio)
        except Exception as exc:
            thu(f"{gio} lỗi đọc hoặc chấm {exc}", lambda: False)
    try:
        a = hinh()
        for g, px in [(20.177,177),(20.231,391.5),(28.018,480)]:
            thu(f"060749 · tia lúc {g} s = {px} px²", lambda: abs(a[g]-px)<.01)
    except Exception as exc:
        thu(f"lỗi đo tia {exc}",lambda: False)
    gia()
    bien()
    thu_mon()
    print(f"{so-sai}/{so} ĐẠT · {sai} KHÔNG")
    return int(bool(sai))


if __name__ == "__main__":
    sys.exit(main())
