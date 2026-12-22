"""Thử ngoại tuyến. Không gọi main của các trình điều khiển, không tạo PID hay kết nối game."""
import gzip
import importlib.util
import io
import json
import os
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import numpy as np
import cv2  # nạp trước khi các ca giả thay sys.modules
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import Mock, patch

D = Path(__file__).resolve().parent
sys.path[:0] = [str(D), str(D.parent / "do_dac")]
import an_toan as a
import choi_lo as c
import danh_lo as l
import dieu_phong as p
import phong_khoa as h
from ghi import TRUONG

PID = -123456
ANH_R371 = D.parent / "do_dac" / "ban_ghi" / "mau_cap" / "20261221_051716"
DOC_GOC = a.doc_sanh
CP = NS(TAO_PHONG=(285,113), XN_TAO=(340,510), HUY_TAO=(457,510), VE=(116,615),
        CHON_BAN_DO=(706,484), XN_BAN_DO=(340,548), HUY_BAN_DO=(457,547),
        co_sanh=lambda x: x == 0, co_tao_phong=lambda x: x == 7,
        co_ban_do=lambda x: x == 6, co_moi_chu=lambda x: False, co_moi_phu=lambda x: False)


def phong(ma="R344", khoa=True):
    return dict(room=dict(code=ma, host="xHyo", locked=khoa),
                players=[dict(name="xHyo")] + [dict(name=str(i), bot=True) for i in range(4)])


os.environ["BANG_THEO_DOI"] = "0"      # bộ kiểm chạy danh_lo giả, không mở cửa sổ thật


class PhimGia:
    def __init__(self, log):
        self.giu, self.khoa, self.log = set(), threading.RLock(), log

    def gui(self, ma, xuong):
        self.log.append((ma, xuong))
        (self.giu.add if xuong else self.giu.discard)(ma)

    def bam(self, ma, *args):
        self.gui(ma, True)
        self.gui(ma, False)

    def dong(self):
        self.nha_het()


def ban_ghi(ben, loi=""):
    ns = [dict(minh=i==0,ten=str(i) if i else "xHyo",ma="N01",nhot=0,guc=0,x=0,y=0,x2=0,y2=0)
          for i in range(5)]
    if loi == "nguoi": ns[-1]["ma"] = "C01"
    dong = [dict(sk="vao_tran",ban=ben,dau_nao=ben)]
    for i in range(8):
        ns[0]["nhot"] = loi == "hai" and i in (1,3)
        dong.append(dict(man=4,xong=i==7 and loi!="xong",gio=.2*i,t=10+.2*i,
                         goi=i if loi!="goi" else None,tre_mang=.04,
                         nguoi=[[n.get(k) for k in TRUONG] for n in ns]))
    if loi == "mat_doan":
        dong = dong[:4] + [dict(dong[4], gio=t, t=10+t, goi=i) for i,t in enumerate((.6,.7,.8))]
        dong.append(dict(dong[-1],gio=180,t=190,xong=True))
    dong.append(dict(sk="het_tran"))
    data = gzip.compress(b"".join(json.dumps(d).encode()+b"\n" for d in dong))
    return data[:-5] if loi=="cut" else data


class Thu(unittest.TestCase):
    def setUp(self):
        st = ExitStack()
        self.addCleanup(st.close)
        self.x = dict(man=2, hop=0, ten="xHyo", kenh="free6")
        self.gui, self.phim = [], []
        self.nhuong = None
        self.cong = p.Cong(PID, log=Mock())
        self.doc = st.enter_context(patch.object(a,"doc_sanh",side_effect=lambda *args, **kw: self.x.copy()))
        self.pid = st.enter_context(patch.object(a,"tim_pid",return_value=(PID, "giả")))
        st.enter_context(patch.object(a,"co_nhuong",side_effect=lambda pid:self.nhuong))
        st.enter_context(patch.object(a,"nhuong"))
        st.enter_context(patch.object(l,"log"))
        st.enter_context(patch.object(l.signal,"signal"))
        st.enter_context(patch.object(subprocess,"Popen",side_effect=AssertionError("cấm chạy tiến trình")))
        st.enter_context(patch("socket.socket",side_effect=AssertionError("cấm mở socket")))
        st.enter_context(patch.dict(os.environ, ANH_PHONG=""))
        dp = NS(the_dau_truong=lambda a:True,SLOT_X=range(4),co_may=lambda *args:True,diem_ck=lambda *args:1.)
        st.enter_context(patch.dict(sys.modules,phong=CP,phong_do=NS(phong=CP,dung_phong=dp),
            dieu_khien=NS(nhan_vat=NS(),dung_phong=dp),ghi=NS(BoGhi=object,TRUONG=TRUONG),
            phim=NS(Phim=lambda pid: PhimGia(self.phim))))
        st.enter_context(patch.object(h,"muc",side_effect=[.07,.31,.31]))
        st.enter_context(patch.object(h,"muc_o_nhap",side_effect=[0,44]))
        st.enter_context(patch.object(time,"sleep",return_value=None))
        self.apres = lambda xy:None

        def bam(x,y,dep):
            xy = x,y
            self.gui.append(xy)
            if xy == CP.TAO_PHONG: self.x.update(hop=7)
            if xy == CP.XN_TAO: self.x.update(man=3,hop=0,phong=phong())
            if xy in (CP.VE,CP.HUY_TAO): self.x.update(man=2,hop=0,phong=None)
            self.apres(xy)

        t = NS(pid=PID,cmd="/gia/command3.txt",lon=False,bam=bam,chup=lambda:self.x["hop"],
               trong_phong=lambda:self.x["man"]==3,cho=lambda dk,n:1 if dk(self.x["hop"]) else None)
        d = NS(CK=.85,ten_map="Thuyền Chiến 15",phong_dung=lambda x:True)
        self.ph = NS(t=t,d=d,dung=lambda *args,moi:moi and t.ve_sanh() and d.tao_dau_truong())
        self.lo = l.Lo(NS(ten="gia",so=6,dao=False,pid=PID))
        self.lo.cong = self.cong

    def gan(self, cong):
        p.gan(self.ph, cong)
        return h.khoa(self.ph, l.log, cong)

    def dung(self):
        return p.dung_phong(self.gan(self.cong),self.cong,l.log)

    def don(self):
        return p.don(self.ph,self.cong,l.log,mo_bang=True)

    def do_gia(self, tinh_huong):
        import vong_pro as v
        thu = []
        mo_xe = tinh_huong in ("mổ", "lỗi mổ")
        lay = tinh_huong == "lấy mẫu"
        dung_goc, don_goc = p.dung_phong, p.don
        def mo(cmd):
            thu.append(Path(cmd[-2]).name)
            if tinh_huong == "lỗi mổ": raise OSError("mổ giả")
        def dong(fd):
            if mo_xe: thu.append("nhả khoá")
        def canh(pid, cong):
            self.assertEqual(pid, PID)
            self.assertIs(cong, self.cong)
            thu.append("canh")
            return NS(dung=lambda: thu.append("tắt"))
        def dung(ph, cong, *args):
            thu.append("dựng")
            if tinh_huong in ("lấy mẫu", "thiếu mẫu"):
                self.do_cap(cho_dung=True)
                return dung_goc(ph, cong, *args)
            if tinh_huong == "mở":
                cong.phong_mo = "R123"
                cong._khoa("không chắc chủ")
            cong.phong_lo = "R123"
            return "R123"
        def tran(vp, choi, ph, cong, lop, *args):
            thu.append("đánh")
            if tinh_huong == "nhường":
                self.nhuong = "người dùng đang giữ phím hướng"
                cong.co()
            if tinh_huong == "TERM":
                thu.append("Space xuống")
                term[0]()  # sau ghi lệnh, trước lúc cập nhật giu
                giu = {49}
                try: lop().xu_ly()
                finally:
                    if 49 in giu: thu.append("Space lên")
            return 0, {"file": "gia.gz"} if mo_xe else {}
        def don(*args, **kw):
            thu.append("dọn")
            if tinh_huong in ("lấy mẫu", "thiếu mẫu"):
                return don_goc(*args, **kw)
            if tinh_huong == "TERM": term[0]()
            thu.append("xong")
            return True
        term = []
        self.cong.level, self.cong.so_may = "rat_de", 2
        with ExitStack() as st:
            for obj, ten, gia in (
                    (a,"kiem_nick_kenh",Mock(return_value=(True,""))), (a,"giu_khoa_lo",lambda: -3),
                    (v,"os",NS(close=dong, path=os.path)), (v,"in_log",self.cong.log),
                    (v,"subprocess",NS(call=mo)),
                    (v,"signal",NS(SIGTERM=15,signal=lambda sig, ham: term.append(ham))),
                    (p,"Cong",Mock(return_value=self.cong)), (p,"CanhNguoi",canh),
                    (p,"dung_phong",dung), (p,"don",don), (h,"khoa",Mock()),
                    (c,"chuan_bi",lambda vp,choi,pid,cong,lop:(self.ph,lop)), (c,"mot",tran)):
                st.enter_context(patch.object(obj, ten, gia))
            self.thu_do = thu
            ma = v.choi_that(NS(choi=PID,so=1,lay_mau_cap=lay), lop=object, so_may=2, level="rat_de", mo_xe=mo_xe)
        return ma, thu

    def test_do_khoa_mo_xe(self):
        """Tắt canh sau dọn nhưng giữ khoá đến hết cả hai lệnh mổ"""
        self.assertEqual(self.do_gia("mổ"), (0, ["canh","dựng","đánh","dọn","xong","tắt",
                                                 "mo_tran.py","mo_xe.py","nhả khoá"]))
        with self.assertRaisesRegex(OSError, "mổ giả"): self.do_gia("lỗi mổ")
        self.assertEqual(self.thu_do[-2:], ["mo_tran.py","nhả khoá"])

    def test_do_term(self):
        """Đo, TERM khi vừa gửi xuống phải nhả trước dọn, TERM lần hai không cắt dọn"""
        self.assertEqual(self.do_gia("TERM"), (143, ["canh","dựng","đánh","Space xuống","Space lên","dọn","xong","tắt"]))

    def test_do_nhuong(self):
        """Đo, cờ nhường do giữ hướng giữa trận vẫn dừng, không dọn"""
        self.assertEqual(self.do_gia("nhường"), (7, ["canh","dựng","đánh","tắt"]))

    def test_do_mo(self):
        """Đo, phòng có thể mở thì mã 11, báo to, không dọn mù"""
        self.assertEqual(self.do_gia("mở"), (11, ["canh","dựng","tắt"]))
        self.assertIn("PHÒNG CÓ THỂ ĐANG MỞ KHÔNG KHOÁ, mã R123", str(self.cong.log.call_args_list))

    def test_do_binh_thuong(self):
        """Đo, canh trước dựng tới hết dọn"""
        self.assertEqual(self.do_gia("ổn"), (0, ["canh","dựng","đánh","dọn","xong","tắt"]))

    def test_do_huong_la(self):
        """Đo khi dk.phim trống vẫn nhận ra người giữ hướng lạ"""
        import vong_pro as v
        dk = NS(thu=True, do_luot=True, phim=None, p=object(), nha_het=Mock())
        vg = NS(dk=dk, ban=NS(minh=NS(nhot=False)), do=NS(giu=124), sk=Mock(), t_thu=None, t_lech=None)
        for now in (1., 2.1): v.VongPro._phim_la(vg, dict(gio=20,huong_nhan=(-1,0)), now)
        dk.nha_het.assert_called_once()
        self.assertTrue(dk.thu_nguoi)
        with self.assertRaisesRegex(v.DungLai, "người dùng"):
            v.VongPro._phim_la(vg, dict(gio=20,huong_nhan=(-1,0)), 2.6)
        self.assertTrue(dk.thu and dk.do_luot)

    def phong_do_gia(self):
        self.cong.level, self.cong.so_may, self.cong.phong_lo = "rat_de", 2, "R123"
        self.x.update(man=3, phong=phong("R123"))
        self.x["phong"]["players"] = self.x["phong"]["players"][:3]

    def test_do_thieu_cap(self):
        """Đo, đủ hai máy mà không có bằng chứng Rất dễ phải chặn"""
        self.phong_do_gia()
        self.assertFalse(p.xac_minh(self.ph, self.cong, "R123")[0])

    def test_do_cap_la(self):
        """Cấp chưa chuẩn hoá hoặc không biết bị chặn cả ở phòng và trước F5"""
        self.phong_do_gia()
        self.gan(self.cong)
        self.cong.level = "thuong"
        self.assertTrue(p.xac_minh(self.ph, self.cong, "R123")[0])
        for cap in ("rat_de ", "de", "", None):
            self.cong.level = cap
            ok, ly, _ = p.xac_minh(self.ph, self.cong, "R123")
            self.assertFalse(ok)
            self.assertIn("cấp máy lạ", ly)
        with self.assertRaisesRegex(p.CanNguoi, "cấp máy lạ"):
            p.gac_phim(PhimGia(self.phim), self.cong).bam(96)
        self.assertEqual(self.phim, [])

    def do_cap(self, nuot=False, lech=False, cho_dung=False):
        self.phong_do_gia()
        t, cong = self.ph.t, self.cong
        dp = sys.modules["dieu_khien"].dung_phong
        dp.SLOT_X, dp.LV_XUONG_Y = (75,181), 349
        dp.diem_ck = dp.diem_level = lambda *args: .5
        dp.NGUONG_SK = .93
        cap = {}
        dp.co_may = lambda a,x: x in cap
        mau = getattr(self, "anh_cap", None)
        if mau is None:
            mau = np.random.default_rng(61).integers(0, 256, (3,20,20,3), dtype=np.uint8)
            mau[:,5:8,4:15] = np.array([(220,120,50), (50,150,220), (160,160,160)])[:,None,None,:]
        thu_muc = tempfile.TemporaryDirectory(dir="/private/tmp")
        self.addCleanup(thu_muc.cleanup)
        self.mau_gia = Path(thu_muc.name)
        for ten, a in zip(p.CAC_CAP, mau):
            if not cho_dung or (not cong.lay_mau_cap and ten != "de"):
                self.assertTrue(cv2.imwrite(str(self.mau_gia / f"level_{ten}.png"), a))
        for ten, gia in (( "MAU_DUYET", self.mau_gia), ("MAU_CHUP", self.mau_gia / "chup")):
            va = patch.object(p, ten, gia)
            va.start()
            self.addCleanup(va.stop)
        con_tro = []
        def chup():
            if self.x["man"] == 2: return 0
            a = np.zeros((632,800,3), dtype=np.uint8)
            if con_tro: a[0,0] = 255
            for x,i in cap.items():
                if lech and x == 181 and i == 1: m = np.roll(mau[1], 1, axis=1)
                elif lech and x == 181 and i == 2: m = mau[1]
                else: m = mau[i]
                a[328:348,x+18:x+38] = m
            return a
        def bam(x,y,dep):
            if (x,y) == CP.VE:
                self.gui.append(CP.VE)
                self.x.update(man=2,phong=None)
                return
            con_tro.append((x,y))
            if y == 318: cap[x] = 0
            if y == 349 and not nuot: cap[x-32] += 1
        def bam_den(xy, dk):
            t.bam(*xy)
            return chup() if dk(chup()) else None
        t.chup, t.bam, t.bam_den, t.co_di = chup, bam, bam_den, True
        sys.modules["dieu_khien"].nhan_vat.CHO_800 = (790,40)
        def dung(*args, **kw):
            self.phong_do_gia()
            for x in dp.SLOT_X:
                t.bam_den((x,318), lambda a: dp.co_may(a,x))
                for _ in range(2): t.bam(x+32,349)
            return True
        for va in (patch.object(CP, "chuot", NS(di=lambda *a,**k:con_tro.clear()), create=True),
                   patch.object(CP, "co_ban_do", lambda a:False)):
            va.start()
            self.addCleanup(va.stop)
        self.ph.dung = dung
        p.gan(self.ph, cong)
        if cho_dung:
            self.x.update(man=2,phong=None)
            cong.phong_lo = None
        else: dung()
        return cap

    def doc_cap_r371(self):
        if not ANH_R371.is_dir(): self.skipTest("không có bộ ảnh R371")
        self.anh_cap = []
        for i, ten in enumerate(p.CAC_CAP):
            f = ANH_R371 / f"o_075_{i}_level_{ten}_bieu_tuong.png"
            m = cv2.imread(str(f))
            self.assertIsNotNone(m, str(f))
            self.assertEqual(m.shape, (20,20,3))
            self.anh_cap.append(m)

    def test_cap_r371_lay(self):
        """R371, giả hai ô bằng ảnh ô 75, lưu đủ sáu cặp và in màu trước bảng 6×6"""
        self.doc_cap_r371()
        self.assertEqual(self.do_gia("lấy mẫu"), (0, ["canh","dựng","dọn","tắt"]))
        self.assertEqual(len(list((self.mau_gia / "chup").glob("*/*.png"))), 12)
        ds = [c.args[0] for c in self.cong.log.call_args_list]
        i = next(i for i, s in enumerate(ds) if s.startswith("Điểm giống nhau"))
        for x in (75,181):
            for j, nhom in enumerate(("xanh dương", "cam", "xám")):
                self.assertTrue(any(s.startswith(f"ô {x} mốc {j} ") and f"nắp {nhom}," in s for s in ds[:i]))
        self.assertEqual([len(s.split()) for s in ds[i+1:i+8]], [6]+[7]*6)
        self.assertEqual((self.gui,self.phim), ([CP.VE],[]))

    def test_cap_r371_dich(self):
        """R371, đúng tâm và lệch một pixel theo tám hướng chỉ Rất dễ được qua"""
        self.doc_cap_r371()
        self.do_cap()
        ts = p._nguong_cap()
        a = self.ph.t.chup()
        self.ph.t.chup = lambda: a
        for i, nhom in enumerate(("xanh dương", "cam", "xám")):
            # Khi thử cấp sai, cho ảnh mốc cuối cùng sai theo để kiểm riêng lớp mẫu + màu.
            self.cong.cap_may[181][1][-1] = self.anh_cap[i]
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    m = cv2.copyMakeBorder(self.anh_cap[i],1,1,1,1,cv2.BORDER_REPLICATE)
                    m = m[1-dy:21-dy, 1-dx:21-dx]
                    a[328:348,199:219] = m
                    self.assertEqual(p._mau_nap(m, ts)[0], nhom, (i,dx,dy))
                    ok, ly, _ = p.xac_minh(self.ph, self.cong, "R123")
                    self.assertEqual(ok, i == 2, (i,dx,dy,ly))
                    if not ok: self.assertIn(f"nắp {nhom}", ly)
        phim = p.gac_phim(PhimGia(self.phim), self.cong)
        phim.bam(96)
        a[328:348,199:219] = self.anh_cap[1]
        self.cong.cap_may[181][1][-1] = self.anh_cap[1]
        with self.assertRaisesRegex(p.CanNguoi, "nắp cam"): phim.bam(96)
        self.assertEqual(self.phim, [(96,True),(96,False)])

    def test_cap_r371_nuot(self):
        """R371, nuốt lần hạ hai, ảnh giữa lệch 1 px vẫn chặn trước F5"""
        self.doc_cap_r371()
        self.do_cap(lech=True)
        ok, ly = p.kiem_anh(self.ph, self.cong)
        self.assertFalse(ok)
        self.assertIn("nắp cam", ly)
        with self.assertRaises(p.CanNguoi): p.gac_phim(PhimGia(self.phim), self.cong).bam(96)
        self.assertEqual(self.phim, [])

    def test_cap_cam_khop_mau(self):
        """Ảnh trùng mẫu Rất dễ nhưng nắp cam thì riêng kiểm màu phải chặn"""
        self.do_cap()
        m = self.cong.cap_may[181][1][-1].copy()
        m[5:8,4:15] = (50,150,220)
        self.cong.cap_may[181][1][-1] = m
        a = self.ph.t.chup()
        a[328:348,199:219] = m
        self.ph.t.chup = lambda: a
        f = self.mau_gia / "level_rat_de.png"
        self.assertTrue(cv2.imwrite(str(f), m))
        self.cong.cap_may[75][1][-1] = m
        a[328:348,93:113] = m
        ok, ly = p.kiem_anh(self.ph, self.cong)
        self.assertFalse(ok)
        self.assertIn("Rất dễ 1.0000", ly)
        self.assertIn("nắp cam", ly)

    def test_do_lech_mot_px(self):
        """Ô 181 nuốt lần hạ hai, ảnh Dễ mốc giữa lệch 1 px vẫn phải chặn"""
        self.do_cap(lech=True)
        self.assertGreater(p._giong(self.cong.cap_may[181][1][2], self.cong.cap_may[75][1][1]), .99)
        ok, ly, _ = p.xac_minh(self.ph, self.cong, "R123")
        self.assertFalse(ok)
        self.assertIn("ô 181", ly)
        with self.assertRaises(p.CanNguoi): p.gac_phim(PhimGia(self.phim), self.cong).bam(96)
        self.assertEqual(self.phim, [])

    def test_do_mau_thieu_don(self):
        """Thiếu riêng mẫu Dễ thì báo lấy mẫu và dọn về sảnh"""
        self.assertEqual(self.do_gia("thiếu mẫu"), (1, ["canh","dựng","dọn","tắt"]))
        self.assertIn("--lay-mau-cap", str(self.cong.log.call_args_list))
        self.assertEqual((self.gui,self.x["man"],self.phim), ([CP.VE],2,[]))

    def test_do_lay_mau(self):
        """Lấy sáu cặp ảnh, kiểm thứ tự con trỏ, không vào trận, dọn về sảnh"""
        self.assertEqual(self.do_gia("lấy mẫu"), (0, ["canh","dựng","dọn","tắt"]))
        self.assertEqual((self.gui,self.x["man"],self.phim), ([CP.VE],2,[]))
        files = list((self.mau_gia / "chup").glob("*/*.png"))
        self.assertEqual(len(files), 12)
        for f in files:
            a = cv2.imread(str(f))
            if "cua_so" in f.name:
                self.assertEqual(a.shape, (632,800,3))
                self.assertEqual(a[0,0,0], 255)
            else: self.assertEqual(a.shape, (20,20,3))
        self.assertIn("181_rat_de", str(self.cong.log.call_args_list))
        with self.assertRaisesRegex(p.Hong, "cấm F5"): p.gac_phim(PhimGia(self.phim), self.cong).bam(96)
        self.assertFalse(self.phim)

    def test_do_thieu_bien(self):
        """Đúng mẫu Rất dễ nhưng trùng cả Dễ thì chặn"""
        self.do_cap()
        (self.mau_gia / "level_de.png").write_bytes((self.mau_gia / "level_rat_de.png").read_bytes())
        self.assertFalse(p.kiem_anh(self.ph, self.cong)[0])

    def test_do_cap(self):
        """Đo, đủ hai lần hạ mỗi máy, ghi đúng Rất dễ, đổi cấp trước F5 phải chặn"""
        cap = self.do_cap()
        ok, ly, _ = p.xac_minh(self.ph, self.cong, "R123")
        self.assertTrue(ok, ly)
        self.assertIn("Rất dễ", ly)
        self.assertNotIn("Cực khó", ly)
        phim = p.gac_phim(PhimGia(self.phim), self.cong)
        phim.bam(96)
        f = self.mau_gia / "level_thuong.png"
        cu = f.read_bytes()
        f.unlink()
        with self.assertRaisesRegex(p.Hong, "--lay-mau-cap"): phim.bam(96)
        f.write_bytes(cu)
        cap[181] = 1
        with self.assertRaises(p.CanNguoi): phim.bam(96)
        self.assertEqual(self.phim, [(96,True),(96,False)])

    def test_do_nuot(self):
        """Đo, đã gửi đủ nhưng ảnh không đổi thì không được nhận Rất dễ"""
        try: self.do_cap(nuot=True)
        except (p.CanNguoi, p.Hong): return
        self.assertFalse(p.xac_minh(self.ph, self.cong, "R123")[0])

    def test_chua_gan(self):
        """Chưa gắn cổng, không gọi đường dựng mặc định"""
        self.ph.dung = Mock()
        with self.assertRaises(p.CanNguoi): p.dung_phong(self.ph,self.cong,l.log)
        self.ph.dung.assert_not_called()

    def test_ghim(self):
        """Từ chối hạ tầng có sẵn từ cây xuất"""
        for ten in ("an_toan", "dieu_phong"):
            with patch.dict(sys.modules, {ten:NS(__file__="/gia/nao_pro/"+ten+".py")}), \
                    patch.object(sys, "path", sys.path.copy()), self.assertRaises(RuntimeError):
                c.ghim_ha_tang()

    def test_ghi_dau(self):
        """Dấu bản và dấu não đi vào đúng sự kiện vào trận"""
        ghi = sys.modules["ghi"]
        class GhiGia:
            def __init__(self, *args, **kw): self.ds = []
            def su_kien(self, ten, **kw): self.ds.append((ten,kw))
        ghi.BoGhi = GhiGia
        self.gan(self.cong)
        self.cong.dau_ban, self.cong.dau_nao = "cu", "nao"
        g = ghi.BoGhi(PID)
        g.su_kien("vao_tran", tui={})
        g.su_kien("het_tran")
        self.assertEqual(g.ds,[("vao_tran",dict(tui={},ban="cu",dau_nao="nao")),("het_tran",{})])

    def test_thu_tu_dong(self):
        """Bộ điều khiển phải huỷ rồi chờ V trước khi đóng phím"""
        thu = []
        class DieuKhienGia:
            def __init__(self): self.p = PhimGia([])
            def dong(self): thu.append("đóng")
        class VongGia:
            def __init__(self): self.bm = NS(_chay=Mock(), ban=True)
        vp = NS(VongPro=VongGia,DieuKhienV=DieuKhienGia,NguonMauPro=None)
        choi = NS(nap_phong=lambda:lambda *args:self.ph, uu_tien=Mock())
        with patch.object(sys,"setswitchinterval"):
            _, lop = c.chuan_bi(vp,choi,PID,self.cong)
        dk, v = choi.DieuKhien(), lop()
        def huy():
            thu.append("huỷ")
            v.bm.ban = False
        v.bm.huy = huy
        v.bm.luong_v = NS(join=lambda t:thu.append("chờ"),is_alive=lambda:False)
        dk.dong()
        self.assertEqual(thu,["huỷ","chờ","đóng"])

    def test_mat_phien(self):
        """Mất phiên giữa lúc dựng, không đăng nhập hay bấm tiếp"""
        self.apres = lambda xy:self.x.update(man=0) if xy==h.O_TICH else None
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.don())
        self.assertEqual(self.gui,[CP.TAO_PHONG,h.O_TICH])

    def test_bang_la(self):
        """Bảng tạo có sẵn, kể cả truyền mo_bang cũ"""
        self.x.update(hop=7)
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.don())
        self.assertFalse(self.gui)

    def test_bang_la_luc_don(self):
        """Đang dọn gặp bảng 7 không do lô mở"""
        self.gan(self.cong)
        self.x.update(hop=7)
        self.assertFalse(self.don())
        self.assertFalse(self.gui)

    def test_anh_co_bang(self):
        """Bộ nhớ báo hộp 0 nhưng ảnh có bảng, cấm dựng và không báo dọn xong"""
        self.ph.t.chup = lambda:7
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.gui)
        self.cong = p.Cong(PID, log=Mock())
        self.gan(self.cong)
        self.assertFalse(self.don())
        self.assertFalse(self.gui)

    def test_hop(self):
        """Hộp thay đổi trước nhập số"""
        self.apres = lambda xy:self.x.update(hop=11) if xy==h.O_NHAP else None
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.phim)

    def test_khong_doc(self):
        """Phòng None sau xác nhận, không bấm rời"""
        self.apres = lambda xy:self.x.update(phong=None) if xy==CP.XN_TAO else None
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def test_doi_phong(self):
        """Đổi mã sau khi đã thấy phòng, trước lúc bấm rời"""
        self.assertEqual(self.dung(),"R344")
        self.doc.side_effect = [self.x,dict(self.x,phong=phong("R156"))]
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def doi_luc_chup_cuoi(self, **doi):
        self.dung()
        chup = self.ph.t.chup
        def anh():
            a = chup()
            if self.ph.t.chup.call_count == 2:
                self.x.update(doi)
                self.pid.reset_mock()
            return a
        self.ph.t.chup = Mock(side_effect=anh)
        ok = self.don()
        self.assertNotIn(CP.VE, self.gui)
        self.assertGreaterEqual(self.ph.t.chup.call_count, 2)
        self.pid.assert_called()
        return ok

    def test_ve_sanh_muon(self):
        """Ảnh cuối chuyển sang sảnh, chỉ xác nhận sảnh sạch"""
        self.assertTrue(self.doi_luc_chup_cuoi(man=2, phong=None))
        self.assertIn("ĐÃ VỀ SẢNH", str(l.log.call_args_list))

    def test_ve_hop_muon(self):
        """Ảnh cuối chuyển sang hộp 11, không gửi VỀ"""
        self.assertFalse(self.doi_luc_chup_cuoi(hop=11))
        self.assertTrue(self.cong.hong)

    def test_ve_phong_muon(self):
        """Ảnh cuối chuyển sang R123, không gửi VỀ"""
        self.assertFalse(self.doi_luc_chup_cuoi(phong=phong("R123")))
        self.assertIn("R123", self.cong.hong)

    def mo_map(self, hop):
        self.dung()
        self.anh_map = False
        self.ph.t.chup = lambda: 6 if self.anh_map else 0
        def mo(xy):
            if xy == CP.CHON_BAN_DO:
                self.anh_map = True
                self.x["hop"] = hop
                self.lo._sigterm()
        self.apres = mo
        self.ph.t.bam(*CP.CHON_BAN_DO)

    def bao_map(self):
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)
        self.assertIn("còn ở trong phòng R344, bảng đang mở",
                      str(l.log.call_args_list)+str(self.cong.log.call_args_list))

    def test_map_0(self):
        """TERM sau mở bản đồ, hộp 0, ảnh còn bảng. Chỉ huỷ một lần"""
        self.mo_map(0)
        self.bao_map()
        self.assertEqual(self.gui.count(CP.HUY_BAN_DO),1)

    def test_map_33(self):
        """TERM sau mở bản đồ, hộp 33 chưa nhận diện. Không huỷ hay rời"""
        self.mo_map(33)
        self.bao_map()
        self.assertEqual(self.gui[-1],CP.CHON_BAN_DO)

    def test_map_la(self):
        """Ảnh có bảng bản đồ của người dù hộp 0"""
        self.dung()
        self.ph.t.chup = lambda:6
        self.bao_map()
        self.assertNotIn(CP.HUY_BAN_DO,self.gui)

    def test_map_chua_gui(self):
        """Chỉ kiểm trước CHỌN, chưa gửi lệnh thì không nhận quyền huỷ"""
        self.dung()
        self.cong.chuot(CP.CHON_BAN_DO)
        self.ph.t.chup = lambda:6
        self.bao_map()
        self.assertNotIn(CP.HUY_BAN_DO,self.gui)

    def test_map_xac_nhan(self):
        """Lộ trình thường qua CHỌN, xác nhận bản đồ, rời một lần"""
        t=self.ph.t
        def bam_den(xy,dk):
            t.bam(*xy)
            return t.cho(dk,1)
        t.bam_den=bam_den
        self.dung()
        def doi(xy):
            if xy==CP.CHON_BAN_DO: self.x["hop"]=6
            if xy==CP.XN_BAN_DO: self.x["hop"]=0
        self.apres=doi
        self.assertIsNotNone(t.bam_den(CP.CHON_BAN_DO,CP.co_ban_do))
        self.assertIsNotNone(t.bam_den(CP.XN_BAN_DO,lambda a:not CP.co_ban_do(a)))
        self.assertFalse(self.cong.bang_map)
        self.assertTrue(self.don())
        self.assertEqual(self.gui[-3:],[CP.CHON_BAN_DO,CP.XN_BAN_DO,CP.VE])

    def test_map_huy_tre(self):
        """Chờ ảnh và hộp hết bảng sau huỷ rồi mới rời"""
        self.mo_map(0)
        def huy(xy):
            if xy == CP.HUY_BAN_DO:
                self.x["hop"] = 33
                anh = iter([6,0,0])
                def chup():
                    v = next(anh,None)
                    if v is None:
                        self.x["hop"] = 0
                        return 0
                    return v
                self.ph.t.chup = chup
        self.apres = huy
        self.assertTrue(self.don())
        self.assertEqual(self.gui[-2:],[CP.HUY_BAN_DO,CP.VE])

    def test_map_chan_ve(self):
        """Chặn ngay tại cổng VỀ dù ảnh chưa thấy bảng"""
        self.mo_map(0)
        self.anh_map = False
        self.cong.don = True
        with self.assertRaises(p.CanNguoi): self.ph.t.bam(*CP.VE)
        self.assertNotIn(CP.VE,self.gui)

    def test_map_doi_phong(self):
        """Đổi phòng giữa lúc huỷ và rời"""
        self.mo_map(0)
        def doi(xy):
            if xy==CP.HUY_BAN_DO:
                self.anh_map=False
                self.x.update(phong=phong("R156"))
        self.apres=doi
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def test_chu_bool(self):
        """Không so host False với ID 0 hoặc host 1 với ID True"""
        for host, ma in ((False,0),(1,True),(True,1),(0,False)):
            x=phong()
            x["room"]["host"]=host
            x["players"][0]["id"]=ma
            self.assertTrue(p.kiem_phong(x,self.cong,"R344")[0])
        x["players"][0]["id"]=0
        self.assertIsNone(p.kiem_phong(x,self.cong,"R344")[0])

    def test_f5_thieu(self):
        """Trước F5 chỉ có mình và ba máy"""
        self.dung()
        self.x["phong"]["players"].pop()
        with self.assertRaises(p.CanNguoi): p.gac_phim(PhimGia(self.phim),self.cong).bam(96)
        self.assertNotIn((96,True),self.phim)

    def tao_mau(self):
        class GhiGia:
            def __init__(self,*args,**kw): self.chay=True
        ghi=sys.modules["ghi"]
        ghi.BoGhi=GhiGia
        self.gan(self.cong)
        self.cong.dang_choi=True
        g=ghi.BoGhi(PID)
        ds=[dict(id=str(i),minh=i==0,ten=str(i) if i else "xHyo",ma="N01",guc=0,song=1)
            for i in range(5)]
        def mau(ns):
            g.s=dict(man=4,xong=False,t=time.perf_counter(),nguoi=ns)
            g._kiem(g.s)
        return ds,mau,p.gac_phim(PhimGia(self.phim),self.cong)

    def test_space_thieu(self):
        """Chỉ còn mình, chưa thấy máy bị loại. Không gửi Space"""
        ds,mau,phim=self.tao_mau()
        mau(ds[:1])
        try: phim.bam(49)
        except p.CanNguoi: pass
        self.assertFalse(self.phim)

    def test_space_guc(self):
        """Đã thấy đúng ID bị loại thì vẫn có thể gửi Space"""
        ds,mau,phim=self.tao_mau()
        ds[-1].update(guc=1,song=0)
        mau(ds)
        mau(ds[:-1])
        phim.bam(49)
        self.assertEqual(self.phim,[(49,True),(49,False)])
        mau(ds[:-2]+ds[-1:])
        try: phim.bam(49)
        except p.CanNguoi: pass
        self.assertEqual(len(self.phim),2)

    def test_chu(self):
        """Thiếu chủ phòng, không đoán người đứng đầu"""
        self.dung()
        self.x["phong"]["room"].pop("host")
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def canh_gia(self, truoc):
        st = ExitStack()
        self.addCleanup(st.close)
        st.enter_context(patch.dict(os.environ, SACNUOC_KHOA_FD=""))
        self.cua_so = st.enter_context(patch.object(p.CanhNguoi, "_truoc", return_value=truoc))
        canh = p.CanhNguoi(PID, self.cong)
        st.callback(canh.dung)
        return canh

    def test_game_truoc(self):
        """Game ở trước ngay từ đầu vẫn dựng và dọn được"""
        canh = self.canh_gia(PID)
        self.assertFalse(canh.nghi.is_set())
        self.assertEqual(self.dung(), "R344")
        self.assertTrue(self.don())
        a.nhuong.assert_not_called()

    def test_game_xem_giua_lo(self):
        """Đưa game lên xem giữa lô vẫn đi hết 6 trận và về sảnh"""
        truoc = Mock(return_value=PID-1)
        self.assertEqual(self.danh(truoc=truoc), (0,6))
        a.nhuong.assert_not_called()

    def test_game_doi(self):
        """Chỉ ghi một dòng mỗi lần đổi, mất dấu cửa sổ không tính là đổi"""
        canh = self.canh_gia(None)
        for pid in (PID-1, PID, PID, None, PID, PID-1, PID-2, None):
            self.cua_so.return_value = pid
            canh.kiem()
        self.assertFalse(canh.nghi.is_set())
        self.cong.co()
        a.nhuong.assert_not_called()
        self.assertEqual([c.args[0] for c in self.cong.log.call_args_list],
                         ["game lên trước", "game hết ở trước"])

    def test_game_con(self):
        """Con thừa kế khoá để cha ghi dòng đổi tiêu điểm duy nhất"""
        canh = self.canh_gia(PID-1)
        with patch.dict(os.environ, SACNUOC_KHOA_FD="9"):
            self.cua_so.return_value = PID
            canh.kiem()
            self.cua_so.return_value = PID-1
            canh.kiem()
        self.cong.log.assert_not_called()
        a.nhuong.assert_not_called()

    def test_game_khoa_cu(self):
        """Bật lại chốt cũ thì game ở trước vẫn khoá và nhường"""
        with patch.object(p, "KHOA_KHI_GAME_TRUOC", True):
            canh = self.canh_gia(PID)
        self.assertTrue(canh.nghi.is_set())
        a.nhuong.assert_called_once_with(PID, "game ở trước")
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.gui)

    def test_game_khoa_cu_khong_ro(self):
        """Bật chốt cũ thì không đọc được cửa sổ vẫn khoá"""
        with patch.object(p, "KHOA_KHI_GAME_TRUOC", True):
            canh = self.canh_gia(None)
        self.assertTrue(canh.nghi.is_set())
        a.nhuong.assert_called_once_with(PID, "không xác định được cửa sổ ở trước")
        with self.assertRaises(p.CanNguoi): self.cong.co()

    def vong_xem(self):
        self.canh_gia(PID)
        self.cong.co()
        dk = NS(thu=False, phim=0, p=Mock(), nha_het=Mock())
        return NS(dk=dk, ban=NS(minh=NS(nhot=False)), sk=Mock(),
                  t_thu=None, t_lech=None, t_mat=None, t_bam_lai=-9.)

    def test_xem_mat_huong(self):
        """Đổi tiêu điểm mất hướng thì nhấn lại, không thử người"""
        import vong_pro as v
        vg = self.vong_xem()
        for t in (1., 1.05):
            v.VongPro._phim_la(vg, dict(gio=20,huong_nhan=(0,0)), t)
        vg.dk.p.xuong.assert_not_called()
        v.VongPro._phim_la(vg, dict(gio=20,huong_nhan=(0,0)), 1.07)
        v.VongPro._phim_la(vg, dict(gio=20,huong_nhan=(1,0)), 1.09)
        vg.dk.p.len.assert_called_once_with(124)
        vg.dk.p.xuong.assert_called_once_with(124)
        vg.sk.assert_called_once_with("pro_phim_lai", huong=0)
        vg.dk.nha_het.assert_not_called()
        self.assertIsNone(vg.t_thu)
        a.nhuong.assert_not_called()

    def test_xem_huong_la(self):
        """Game ở trước, hướng lạ còn sau khi nhả 0,4 s vẫn dừng"""
        import vong_pro as v
        vg = self.vong_xem()
        s = dict(gio=20,huong_nhan=(-1,0))
        for t in (1., 2.01, 2.39): v.VongPro._phim_la(vg, s, t)
        vg.dk.nha_het.assert_called_once()
        with self.assertRaisesRegex(v.DungLai, "người dùng đang giữ phím hướng"):
            v.VongPro._phim_la(vg, s, 2.42)

    def bo_doc(self, lap=True):
        def doc(ds):
            doc.dem+=1
            if doc.dem>5000: raise AssertionError("không có hạn đọc")
            if len(ds)==3: return [bytes(24),struct.pack("<i",3),bytes(4)]
            dia,n=ds[0]
            if dia==0x7bca40: return [bytes(16)]
            if dia==0x7bca60: return [struct.pack("<B7xQ",1,40)]
            if dia==40: return [struct.pack("<3Q",0,80,2)]
            if n==72: return [struct.pack("<2Q",0,dia if lap else dia+128)+bytes(56)]
            return [bytes(n)]
        doc.dem=0
        return NS(goc=0,doc_nhieu=doc,_chu=lambda *args:"xHyo")

    def test_cay_dung(self):
        """Đọc hai nút hợp lệ và khôi phục hạn chờ của đầu đọc giả"""
        g=self.bo_doc()
        g.s=Mock()
        g.s.gettimeout.return_value=5
        doc=g.doc_nhieu
        def hai(ds):
            if ds==[(80,72)]: return [struct.pack("<2Q",160,0)+bytes(16)+b"a"+bytes(39)]
            if ds==[(160,72)]: return [bytes(32)+b"b"+bytes(39)]
            return doc(ds)
        g.doc_nhieu=hai
        g._chu=lambda b,o:b[o:o+1].decode()
        self.assertEqual(a.doc_sanh_g(g,phong=True)["phong"],dict(a=None,b=None))
        self.assertEqual(g.s.settimeout.call_args.args,(5,))

    def test_cay_lap(self):
        """Nút tự trỏ, cổng khoá trước khi bấm"""
        g=self.bo_doc()
        self.doc.side_effect=lambda *args,**kw:a.doc_sanh_g(g,phong=True)
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertLess(g.doc_nhieu.dem,10*5)  # Cong.kiem đọc tối đa 5 lượt, mỗi lượt vẫn dừng dưới 10
        self.assertFalse(self.gui)

    def test_cay_dai(self):
        """Nút khác địa chỉ, khoá trùng. Không duyệt vô hạn"""
        g=self.bo_doc(False)
        self.assertIsNone(a.doc_sanh_g(g,phong=True))
        self.assertLess(g.doc_nhieu.dem,5000)

    def test_cay_cham(self):
        """Đọc phòng quá hạn dù chưa hết lượt"""
        g=self.bo_doc()
        with patch.object(time,"monotonic",side_effect=range(0,1000,10)):
            self.assertIsNone(a.doc_sanh_g(g,phong=True))
        self.assertLess(g.doc_nhieu.dem,5)

    def test_han_so_doc(self):
        """Cùng hạn số đọc cho cả kênh và phòng"""
        g=self.bo_doc()
        with patch.object(a,"SO_DOC",4):
            self.assertIsNone(a.doc_sanh_g(g,phong=True))
        self.assertEqual(g.doc_nhieu.dem,2)

    def test_cha_cho_co_han(self):
        """Đầu đọc giả kẹt, cha vẫn dừng khi đến hạn"""
        doi,xong=threading.Event(),threading.Event()
        def doc(*args,**kw):
            try: doi.wait(2)
            finally: xong.set()
            raise OSError()
        with patch.dict(sys.modules,doc_game=NS(DocGame=doc)),patch.object(a,"HAN_DOC",.05):
            try:
                self.assertIsNone(DOC_GOC(PID,phong=True))
                self.assertFalse(xong.is_set())
            finally:
                doi.set()
                self.assertTrue(xong.wait(1))

    def test_fd(self):
        """FD thừa kế trỏ sai tệp"""
        with tempfile.TemporaryDirectory(dir="/private/tmp") as tmp:
            f = Path(tmp)/"khoa"
            f.touch()
            with (Path(tmp)/"khac").open("wb") as g, patch.object(a,"KHOA",str(f)), \
                    patch.dict(os.environ,SACNUOC_KHOA_FD=str(g.fileno())):
                self.assertIsNone(a.giu_khoa_lo())
                self.assertTrue(a.khoa_ban())

    def test_doi_pid(self):
        """PID dùng chung tệp lệnh sau lúc gắn"""
        self.gan(self.cong)
        self.pid.return_value = (None,"trùng PID")
        with self.assertRaises(p.CanNguoi): self.ph.t.bam(*CP.TAO_PHONG)
        self.assertFalse(self.gui)

    def test_f5(self):
        """Người lạ trước F5 lần hai"""
        self.dung()
        phim = p.gac_phim(PhimGia(self.phim), self.cong)
        phim.bam(96)
        self.x["phong"]["players"].append(dict(name="lạ"))
        with self.assertRaises(p.CanNguoi): phim.bam(96)
        self.assertEqual(self.phim[-2:],[(96,True),(96,False)])

    def test_term_cham(self):
        """TERM sau xác nhận, sảnh thoáng qua rồi phòng mở đến trễ"""
        def tre(xy):
            if xy == CP.XN_TAO:
                self.lo._sigterm()
                self.x.update(phong=phong(khoa=False))
                doc = self.doc.side_effect
                ds = [dict(self.x,man=2,hop=0,phong=None)]
                self.doc.side_effect = lambda *args,**kw:ds.pop() if ds else doc()
        self.apres = tre
        with self.assertRaises(SystemExit): self.dung()
        self.assertTrue(self.don())
        self.assertEqual(self.cong.phong_lo,"R344")
        self.assertEqual(self.gui[-2:],[CP.XN_TAO,CP.VE])

    def test_term_luc_doc_ma(self):
        """TERM trong lúc đọc mã phải giữ mã đầu, không nhận phòng thay thế"""
        def doi(xy):
            if xy != CP.XN_TAO: return
            def doc(*args,**kw):
                self.lo._sigterm()
                self.doc.side_effect = lambda *args,**kw:dict(self.x,phong=phong("R156"))
                return self.x
            self.doc.side_effect = doc
        self.apres = doi
        with self.assertRaises(SystemExit): self.dung()
        self.assertEqual(self.cong.phong_lo,"R344")
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def test_huy_bang(self):
        """TERM sau khi mở bảng của lô chỉ hủy bảng đó"""
        self.apres = lambda xy: self.lo._sigterm() if xy==CP.TAO_PHONG else None
        with self.assertRaises(SystemExit): self.dung()
        self.assertTrue(self.don())
        self.assertEqual(self.gui,[CP.TAO_PHONG,CP.HUY_TAO])

    def map_gia(self, nick="hlm36", lon=False):
        """Dùng đúng Dung800 và PhongDo, thay Tab và thư viện điều khiển bằng giả."""
        dp = sys.modules["dieu_khien"].dung_phong
        dp.Dung = object
        for k, ten in (("TEN_PHONG","tc15"), ("TEN_PHONG_L9","leo9")):
            setattr(dp,k,cv2.imread(str(D.parents[1]/"train"/"mau"/f"ten_map_{ten}_phong.png")))
        st = ExitStack()
        self.addCleanup(st.close)
        st.enter_context(patch.object(CP,"co_ban_do",lambda a: self.bang))
        self.bang = False
        spec = importlib.util.spec_from_file_location("phong_do_gia", D.parent/"do_dac"/"phong_do.py")
        pd = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules,chung=NS(hang_so=NS(log=Mock()))), patch.dict(os.environ), \
                patch.object(sys,"path",sys.path.copy()), patch.object(CP,"M",None,create=True), \
                patch.object(sys.modules["phim"],"F5",96,create=True):
            spec.loader.exec_module(pd)
        st.enter_context(patch.object(CP,"ghi",Mock(),create=True))
        t = self.ph.t
        t.lon = lon
        self.ph = pd.PhongDo.__new__(pd.PhongDo)
        self.ph.t, self.ph.nick, self.ph.d = t, nick, pd.Dung800()
        d = self.ph.d
        d.t, d.ten_map, d.map = t, "Thuyền Chiến 15", "tc15"
        d.ck = lambda x: True
        self.x.update(man=3, phong=phong())
        self.cong.phong_lo = "R344"
        self.anh_map = {}
        for ten in ("leo9","bang_chon","lang"):
            a = np.zeros((632,800,3), np.uint8)
            a[372:402,640:780] = cv2.imread(str(D/"mau"/"kiem_map"/f"{ten}_800.png"))
            self.anh_map[ten] = a
        self.anh = self.anh_map["lang"]
        t.chup = lambda: self.anh
        t.cho = lambda *args: t.chup()
        t.luu = Mock(return_value="ảnh giả")
        def bam_den(xy, dk, **kw):
            t.bam(*xy)
            return self.anh if dk(self.anh) else None
        t.bam_den = bam_den
        self.gan(self.cong)
        return self.x["phong"]["room"]

    def test_doc_hut_mot_lan(self):
        """Đọc bộ nhớ hụt hai lần rồi được thì đi tiếp, hụt mãi hoặc sai nick thì vẫn khoá"""
        self.map_gia()
        goc = self.doc.side_effect
        lan = []
        def hut(so):
            lan.clear()
            def doc(*a, **k):
                lan.append(1)
                return None if len(lan) <= so else self.x
            self.doc.side_effect = doc
        try:
            hut(2)
            self.assertIs(self.cong.kiem("thử", (3,)), self.x)
            self.assertEqual(len(lan), 3)
            hut(99)
            with self.assertRaises(p.CanNguoi): self.cong.kiem("thử", (3,))
            self.assertEqual(len(lan), 5)
            self.cong.hong = None
            hut(0); self.x["ten"] = "nick khác"
            with self.assertRaises(p.CanNguoi): self.cong.kiem("thử", (3,))
            self.assertEqual(len(lan), 1)
        finally: self.doc.side_effect = goc

    def test_map_chon_mot_lan(self):
        """Làng → bảng chọn → Leo hạng 9 chỉ xác nhận một lần, không có mã map"""
        r = self.map_gia()
        dp = sys.modules["dieu_khien"].dung_phong
        dp.XEM_TOAN_BO = (490,170)
        bang = self.anh_map["bang_chon"]
        # Dòng 5 sao và ô xem trước giả. Vùng tên trong phòng giữ nguyên ba ảnh thật.
        dp.SAO5 = np.arange(90,dtype=np.uint8).reshape(5,6,3)
        dp.NHOM_TC, dp.CONG, dp.TRU = np.arange(30,dtype=np.uint8).reshape(5,6), dp.SAO5, dp.SAO5
        dp.mask = lambda a: a[...,0]
        bang[245:250,500:506] = dp.SAO5
        def doi(xy):
            if xy == CP.CHON_BAN_DO:
                self.bang, self.anh = True, bang
            elif xy == (415,253):
                self.anh = bang.copy()
                self.anh[184:296,164:296] = self.ph.d.MAU_XEM
            elif xy == CP.XN_BAN_DO:
                self.bang, self.anh = False, self.anh_map["leo9"]
                r.update(map="army")
        self.apres = doi
        self.assertTrue(self.ph.dung())
        self.assertEqual(self.gui,[CP.CHON_BAN_DO,dp.XEM_TOAN_BO,(415,253),CP.XN_BAN_DO])
        self.assertFalse(self.cong.bang_map)
        self.assertTrue(p.xac_minh(self.ph,self.cong,"R344")[0])

    def test_map_dang_chon_san(self):
        """Bàn thuyền đang chọn sẵn, còn dòng 5 sao khác: xác nhận luôn, không bấm dòng đó"""
        r = self.map_gia()
        dp = sys.modules["dieu_khien"].dung_phong
        dp.XEM_TOAN_BO = (490,170)
        bang = self.anh_map["bang_chon"]
        dp.SAO5 = np.arange(90,dtype=np.uint8).reshape(5,6,3)
        bang[245:250,500:506] = dp.SAO5
        bang[184:296,164:296] = self.ph.d.MAU_XEM
        def doi(xy):
            if xy == CP.CHON_BAN_DO: self.bang, self.anh = True, bang
            elif xy == CP.XN_BAN_DO:
                self.bang, self.anh = False, self.anh_map["leo9"]
                r.update(olabel="Leo hạng 9",omap="Patrit14",map="army")
        self.apres = doi
        self.assertTrue(self.ph.dung())
        self.assertEqual(self.gui,[CP.CHON_BAN_DO,dp.XEM_TOAN_BO,CP.XN_BAN_DO])

    def test_map_anh_800(self):
        """Ba vùng ảnh thật 800, chỉ nhận Leo hạng 9 khi thiếu khoá bản đồ"""
        self.map_gia()
        for ten,a in self.anh_map.items():
            self.anh = a
            self.assertEqual(self.ph.d.phong_dung(a), ten=="leo9", ten)
            self.assertEqual(p.xac_minh(self.ph,self.cong,"R344")[0], ten=="leo9", ten)

    def test_map_nho(self):
        """Bộ nhớ đủ từng khoá hoặc cả hai, không chọn lại dù ảnh tên trượt"""
        r = self.map_gia()
        self.ph.d.chon = Mock(return_value=False)
        for label, omap, nhom in (("Thuyền Chiến 15",None,"warship"), (None,"Patrit14","warship"), ("Thuyền Chiến 15","Patrit14","warship"),
                                  ("Leo hạng 9","Patrit14","army"), ("Leo hạng 9","","army"), ("Tên mới","Patrit14","army")):
            r.update(olabel=label,omap=omap,map=nhom)
            self.assertTrue(self.ph.dung())
            self.assertTrue(p.xac_minh(self.ph,self.cong,"R344")[0])
        self.ph.d.chon.assert_not_called()

    def test_map_mau_thuan(self):
        """Ảnh khớp không cứu được trường bộ nhớ sai hay mâu thuẫn"""
        r = self.map_gia()
        self.anh = self.anh_map["leo9"]
        for label, omap in (("Thuyền Chiến 15","Patrit13"), ("Leo hạng 1","Camp08"), ("Leo hạng 1",""), ("Leo hạng 9",True)):
            r.update(olabel=label,omap=omap,map="army")
            self.assertFalse(self.ph.d.phong_dung(self.anh))
            self.assertFalse(p.xac_minh(self.ph,self.cong,"R344")[0])

    def test_map_khong_ro(self):
        """Chỉ có nhóm warship chưa đủ. Mất phòng thì ảnh đúng vẫn không được F5"""
        r = self.map_gia()
        r.update(map="warship")
        self.assertFalse(p.xac_minh(self.ph,self.cong,"R344")[0])
        self.anh = self.anh_map["leo9"]
        self.x["phong"] = None
        self.assertFalse(p.xac_minh(self.ph,self.cong,"R344")[0])
        with self.assertRaises(p.CanNguoi):
            p.gac_phim(PhimGia(self.phim),self.cong).bam(96)
        self.assertFalse(self.phim)

    def test_map_bang_con_mo(self):
        """Bảng chọn còn mở trên ảnh dù mã đúng vẫn chặn"""
        r = self.map_gia()
        r.update(omap="Patrit14")
        self.bang = True
        self.anh = self.anh_map["leo9"]
        self.assertFalse(p.xac_minh(self.ph,self.cong,"R344")[0])

    def test_map_f5_doc_lai(self):
        """F5 lần hai đổi map ngay khi chụp, chặn theo lần đọc cuối"""
        r = self.map_gia()
        r.update(omap="Patrit14")
        phim = p.gac_phim(PhimGia(self.phim),self.cong)
        phim.bam(96)
        self.ph.t.chup = lambda: r.update(omap="Patrit13") or self.anh_map["leo9"]
        with self.assertRaises(p.CanNguoi): phim.bam(96)
        self.assertEqual(self.phim,[(96,True),(96,False)])

    def test_map_log(self):
        """Chọn hai lần trượt, một dòng nêu bước và điểm tên bản đồ"""
        self.map_gia()
        self.ph.d.chon = Mock(side_effect=lambda: self.ph.d.phong_dung(self.anh))
        self.assertFalse(self.ph.dung())
        self.assertEqual(self.ph.d.chon.call_count,2)
        self.cong.log.assert_called_once()
        dong = self.cong.log.call_args.args[0]
        self.assertIn("bản đồ",dong)
        self.assertIn("0.478",dong)
        self.assertIn("0.580",dong)

    def test_map_log_buoc_khac(self):
        """Lỗi sảnh, tạo phòng, thêm máy và cấp máy đều ghi đúng bước một lần"""
        self.map_gia()
        ph, log = self.ph, self.cong.log
        def hong(buoc, moi=False):
            log.reset_mock()
            self.assertFalse(ph.dung(moi=moi))
            log.assert_called_once()
            self.assertIn(buoc, log.call_args.args[0])
        ph.t.ve_sanh = lambda: False
        hong("về sảnh", True)
        ph.t.ve_sanh = lambda: True
        ph.d.tao_dau_truong = lambda: False
        hong("tạo phòng", True)
        self.anh = self.anh_map["leo9"]
        dp = sys.modules["dieu_khien"].dung_phong
        dp.co_may = lambda a,x: False
        ph.t.bam_den = lambda *args, **kw: None
        hong("thêm máy")
        dp.co_may = lambda a,x: True
        ph.d.ck = lambda x: False
        hong("Cực khó")

    def test_map_nick_khac(self):
        """Nick khác giữ nguyên mẫu và ngưỡng cũ"""
        r = self.map_gia("bluee")
        r.update(omap="Patrit14")
        self.assertFalse(self.ph.d.phong_dung(self.anh_map["leo9"]))

    def test_map_1200(self):
        """HLM36 cỡ 1200 vẫn gọi phép so ảnh cũ"""
        r = self.map_gia(lon=True)
        r.update(omap="Patrit14")
        sys.modules["dieu_khien"].dung_phong.NGUONG_CK = .93
        self.ph.d.trong_phong_map = Mock(return_value=False)
        self.assertFalse(p.xac_minh(self.ph,self.cong,"R344")[0])
        self.ph.d.trong_phong_map.assert_called_once_with(self.anh)

    def test_f5_sai_map(self):
        """Ảnh bản đồ thay đổi trước F5"""
        self.dung()
        self.ph.d.phong_dung = lambda a:False
        self.ph.t.luu = Mock(return_value="ảnh giả")
        phim = p.gac_phim(PhimGia(self.phim),self.cong)
        with self.assertRaises(p.CanNguoi): phim.bam(96)
        self.assertNotIn((96,True),self.phim)

    def test_term_doc(self):
        """TERM trong lúc đọc trước lần bấm"""
        self.gan(self.cong)
        def doc(*args,**kw):
            self.lo._sigterm()
            return self.x
        self.doc.side_effect = doc
        with self.assertRaises(SystemExit): self.ph.t.bam(*CP.TAO_PHONG)
        self.assertFalse(self.gui)

    def test_term_hai(self):
        """TERM lần hai khóa dọn"""
        self.dung()
        self.lo._sigterm()
        self.lo._sigterm()
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def test_bang_v(self):
        """Nhường giữa V và Ctrl, chỉ nhả phím bot giữ, chờ luồng V"""
        self.cong.dang_choi = True
        self.cong.ghi = NS(chay=True,s=dict(man=4,xong=False,t=time.perf_counter(),nguoi=[dict(minh=True,ten="xHyo")]))
        phim = p.gac_phim(PhimGia(self.phim),self.cong)
        da_mo, huy = threading.Event(),threading.Event()
        def chay():
            try:
                phim.gui(124,True)
                phim.bam(9)
                da_mo.set()
                huy.wait(1)
                phim.bam(59)
            finally: bm.ban = False
        bm = NS(ban=True,huy=huy.set,_chay=chay)
        c._theo_bang_v(bm,self.cong)
        th = threading.Thread(target=bm._chay)
        th.start()
        self.assertTrue(da_mo.wait(1))
        self.nhuong = "cầm game"
        c._cho_bang_v(NS(dang=NS(bm=bm)),self.cong)
        self.assertFalse(th.is_alive())
        phim.dong()
        self.assertTrue(self.cong.hong)
        self.assertEqual(self.phim,[(124,True),(9,True),(9,False),(124,False)])

    def test_v_dong(self):
        """V rồi Ctrl và V rồi V đều xoá cảnh báo"""
        ds,mau,phim=self.tao_mau()
        mau(ds)
        for dong in (59,9):
            phim.bam(9)
            self.assertTrue(self.cong.v_mo)
            phim.bam(dong)
            self.assertFalse(self.cong.v_mo)
        phim.bam(49)
        self.assertEqual(self.phim[-2:],[(49,True),(49,False)])

    def test_v_term(self):
        """TERM sau V, không bấm đóng. Cảnh báo trong log và KQ_TRAN"""
        self.dung()
        lop=NS(dang=None)
        vp=NS(__file__=__file__,BAN="cu")
        def tran(*args):
            phim=p.gac_phim(PhimGia(self.phim),self.cong)
            self.cong.ghi=NS(chay=True,s=dict(man=4,xong=False,t=time.perf_counter(),
                              nguoi=[dict(minh=True,ten="xHyo")]))
            def chay():
                try:
                    phim.bam(9)
                    self.cong.dung=True
                    phim.bam(9)
                finally: bm.ban=False
            bm=NS(ban=True,huy=Mock(),_chay=chay)
            lop.dang=NS(bm=bm)
            c._theo_bang_v(bm,self.cong)
            th=threading.Thread(target=bm._chay)
            th.start()
            th.join(1)
            c._cho_bang_v(lop,self.cong)
        choi=NS(DungLai=RuntimeError,mot_tran=tran)
        with patch.object(c,"dau_nao",return_value="a"*64),patch.object(sys,"stdout",io.StringIO()) as out:
            with self.assertRaises(p.CanNguoi): c.mot(vp,choi,self.ph,self.cong,lop,"R344",self.cong.log)
        self.assertEqual(self.phim[-2:],[(9,True),(9,False)])
        self.assertIn("bảng V có thể còn mở",str(self.cong.log.call_args_list))
        kq,=[json.loads(d[8:]) for d in out.getvalue().splitlines() if d.startswith("KQ_TRAN ")]
        self.assertEqual((kq["ma"],kq["canh_bao"]),(7,"bảng V có thể còn mở"))

    def test_treo(self):
        """Con treo, TERM rồi kill có hạn, cấm dọn"""
        con = Mock()
        con.wait.side_effect = [subprocess.TimeoutExpired("giả",.2),-9]
        with patch.object(l,"HAN_TRAN",0),patch.object(l,"HAN_DUNG",0):
            self.assertEqual(self.lo.cho_con(con),-9)
        con.kill.assert_called_once()
        self.assertEqual(self.lo.don(self.ph,self.cong),"can_nguoi")
        self.assertFalse(self.gui)

    def danh(self, loi="", dao=False, truoc=None):
        """Giữ lịch và tên trận thật, thay toàn bộ trò chơi bằng đối tượng giả."""
        lich = json.loads((Path(l.BG)/("lo_lo9.json" if dao else "lo_lo8.json")).read_text())
        self.lo.a.dao = dao
        tmp = tempfile.TemporaryDirectory(dir="/private/tmp")
        self.addCleanup(tmp.cleanup)
        bg = Path(tmp.name)
        if dao: self.apres = lambda xy: self.x.update(phong=phong("R156")) if xy == CP.XN_TAO else None
        lo = dict(pid=PID,cu=lich["cu"],moi=lich["moi"],tran=[],bo_kiem_may=False)
        thu = []
        def tran(goc,ben,ma):
            i = len(thu)
            thu.append(ben)
            if truoc is not None and i == 1:
                truoc.return_value = PID
                self.lo.cong.canh.kiem()
                self.lo.cong.co()
            kq = dict(file=lich["tran"][i]["file"],ma=0,ban=ben,dau_nao=ben,guc=False,so_nhot=0,nguoi_that=[])
            if loi=="7": return 7,None
            if loi=="v": return 7,dict(kq,ma=7,canh_bao="bảng V có thể còn mở")
            if loi=="nhot": kq.update(so_nhot=2)
            if loi=="la": kq.update(nguoi_that=["lạ"])
            if loi=="ban":
                kq.update(file="20261220_091251_pro.jsonl.gz")
                (bg/kq["file"]).write_bytes((Path(goc_bg)/kq["file"]).read_bytes())
            elif loi!="thieu":
                mode = loi if i==1 or loi!="cut" else ""
                (bg/kq["file"]).write_bytes(ban_ghi(ben,mode))
            return 0,kq
        self.lo.mot_tran = tran
        goc_bg = l.BG
        canh = patch.object(p.CanhNguoi,"_truoc",truoc) if truoc is not None else patch.object(p,"CanhNguoi")
        with canh,patch.object(p,"tao_ph",self.gan),patch.object(l,"BG",str(bg)):
            if loi=="don": self.apres = lambda xy: self.x.update(man=3,hop=0,phong=phong()) if xy==CP.VE else None
            ma = self.lo.danh(lo,{"cu":"cu","moi":"moi"},2)
            luu = json.loads(Path(self.lo.file_lo()).read_text())
        self.assertEqual((luu["ma_ra"],luu["bo_kiem_may"]),(ma,False))
        self.assertEqual(ma,lo["ma_ra"])
        if loi=="v": self.assertEqual(luu["tran"][0]["canh_bao"],"bảng V có thể còn mở")
        if loi=="mo": self.assertEqual(luu["phong_co_the_mo"],"R344")
        self.assertEqual(thu,[x["ban"] for x in lich["tran"]][:len(thu)])
        if not loi:
            self.assertEqual(lo["don"],"ok")
            self.assertEqual(lo["ma_phong"],lich["ma_phong"])
            self.assertEqual(self.gui,[CP.TAO_PHONG,h.O_TICH,h.O_NHAP,CP.XN_TAO,CP.VE])
            self.assertEqual(len(self.phim),8)
        return ma,len(thu)

    def test_phong_mo(self):
        """Xác nhận ra phòng mở có người lạ. Báo đúng mã, không nhận quyền"""
        def la(xy):
            if xy==CP.XN_TAO:
                x=phong(khoa=False)
                x["players"].append(dict(name="lạ"))
                self.x.update(phong=x)
        self.apres=la
        self.assertEqual(self.danh("mo"),(11,0))
        self.assertIsNone(self.lo.cong.phong_lo)
        self.assertIn("PHÒNG CÓ THỂ ĐANG MỞ KHÔNG KHOÁ, mã R344, cần người xử lý",str(l.log.call_args_list))
        self.assertEqual(self.gui[-1],CP.XN_TAO)

    def test_mat_doan(self):
        """Chỉ ba mẫu 0,6–0,8 rồi xong ở 180. Không bù hay mở lượt kế"""
        self.assertEqual(self.danh("mat_doan"),(3,1))
        self.assertIn("THIẾU DỮ LIỆU",str(l.log.call_args_list))

    def test_moc_mang(self):
        """Mất đầu, khoảng giữa, đuôi và trận kết thúc sớm đủ mẫu"""
        def do(gio):
            ds=[json.loads(d) for d in gzip.decompress(ban_ghi("cu")).splitlines()]
            ds=ds[:2]+[dict(ds[1],t=10+g,gio=g,goi=i,xong=i==len(gio)-1) for i,g in enumerate(gio)]+ds[-1:]
            return l.sach_mang.mot(io.BytesIO(gzip.compress(b"".join(json.dumps(d).encode()+b"\n" for d in ds))))
        self.assertTrue(do([.6,.7,.8,.9])["sach"])
        for ds in ([.6,.7,.8,180],[5,5.1,5.2,5.3],[.6,5,5.1,5.2]):
            r=do(ds)
            self.assertFalse(r["du"] or r["sach"])
            self.assertIn("THIẾU DỮ LIỆU",l.sach_mang.chu(r))

    def test_lo8(self):
        """Lô 8 đi hết 6 lượt cũ trước, 4 số và về sảnh"""
        self.assertEqual(self.danh(),(0,6))

    def test_lo9(self):
        """Lô 9 đi hết 6 lượt mới trước"""
        self.assertEqual(self.danh(dao=True),(0,6))

    def test_con_7(self):
        """Con mã 7, cha không dọn"""
        self.assertEqual(self.danh("7"),(7,1))
        self.assertEqual(self.gui[-1],CP.XN_TAO)

    def test_con_v(self):
        """Con trả 7 khi ngắt V, cha lưu cảnh báo vào lô, không bấm dọn"""
        self.assertEqual(self.danh("v"),(7,1))
        self.assertEqual(self.gui[-1],CP.XN_TAO)

    def test_nhot(self):
        """Bị nhốt hai lần"""
        self.assertEqual(self.danh("nhot"),(3,1))

    def test_nguoi_la(self):
        """Kết quả có người thật"""
        self.assertEqual(self.danh("la"),(3,1))

    def test_thieu(self):
        """Thiếu tệp"""
        self.assertEqual(self.danh("thieu"),(3,1))

    def test_cut(self):
        """Cụt gzip giữa lô, không đánh bù"""
        self.assertEqual(self.danh("cut"),(3,2))

    def test_im_goi(self):
        """Không bỏ sót đoạn im gói đầu hoặc đuôi bản ghi"""
        for goi in ([1,1,1,2,3],[1,2,3,3,3]):
            ds = [json.loads(d) for d in gzip.decompress(ban_ghi("cu")).splitlines()]
            for i,ma in enumerate(goi):
                ds[4+i].update(goi=ma,t=10.6+.6*i,gio=.6+.6*i)
            ds[8]["xong"] = False
            ds.insert(9,dict(ds[8],xong=True))
            sm = l.sach_mang.mot(io.BytesIO(gzip.compress(b"".join(json.dumps(d).encode()+b"\n" for d in ds))))
            self.assertTrue(sm["du"])
            self.assertGreater(sm["im_goi"],1.19)
            self.assertFalse(sm["sach"])

    def test_thieu_goi(self):
        """Có dòng hết trận nhưng thiếu gói"""
        self.assertEqual(self.danh("goi"),(3,1))

    def test_thieu_xong(self):
        """Gzip lành nhưng thiếu cờ xong"""
        self.assertEqual(self.danh("xong"),(3,1))

    def test_nhot_ghi(self):
        """Kết quả báo 0, bản ghi có 2 nhốt"""
        self.assertEqual(self.danh("hai"),(3,1))

    def test_nguoi_ghi(self):
        """Kết quả không báo người thật nhưng bản ghi có"""
        self.assertEqual(self.danh("nguoi"),(3,1))

    def test_don_hong(self):
        """Lưu mã cuối 9 khi dọn thất bại sau 6 trận"""
        self.assertEqual(self.danh("don"),(9,6))
        self.assertEqual(self.gui.count(CP.VE),1)

    def test_duoi_gzip(self):
        """Chỉ mất đuôi gzip vẫn chặn"""
        sm = l.sach_mang.mot(io.BytesIO(ban_ghi("cu","cut")))
        self.assertGreater(sm["n"],0)
        self.assertFalse(sm["du"] or sm["sach"])

    def test_ban(self):
        """091251 đầu lô, mạng bẩn"""
        self.assertEqual(self.danh("ban"),(3,1))


class KetQua(unittest.TestResult):
    def stopTest(self,test):
        loi = any(t is test for t,_ in self.errors+self.failures)
        bo = next((ly for t,ly in self.skipped if t is test), None)
        print(f"BỎ QUA ({bo})" if bo else "KHÔNG" if loi else "ĐẠT",test.shortDescription(),flush=True)
        super().stopTest(test)


if __name__=="__main__":
    kq = KetQua()
    unittest.defaultTestLoader.loadTestsFromTestCase(Thu).run(kq)
    for _,ly in kq.errors+kq.failures: print(ly)
    da_thu = kq.testsRun - len(kq.skipped)
    print(f"{da_thu-len(kq.errors)-len(kq.failures)}/{da_thu} ĐẠT" + (f", {len(kq.skipped)} BỎ QUA" if kq.skipped else ""))
    sys.exit(not kq.wasSuccessful())
