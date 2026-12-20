"""Thử ngoại tuyến. Không gọi main của các trình điều khiển, không tạo PID hay kết nối game."""
import gzip
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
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
CP = NS(TAO_PHONG=(285,113), XN_TAO=(340,510), HUY_TAO=(457,510), VE=(116,615),
        CHON_BAN_DO=(706,484), XN_BAN_DO=(340,548), HUY_BAN_DO=(457,547),
        co_sanh=lambda x: x == 0, co_tao_phong=lambda x: x == 7,
        co_ban_do=lambda x: x == 6, co_moi_chu=lambda x: False, co_moi_phu=lambda x: False)


def phong(ma="R344", khoa=True):
    return dict(room=dict(code=ma, host="xHyo", locked=khoa),
                players=[dict(name="xHyo")] + [dict(name=str(i), bot=True) for i in range(4)])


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

    def test_chu(self):
        """Thiếu chủ phòng, không đoán người đứng đầu"""
        self.dung()
        self.x["phong"]["room"].pop("host")
        self.assertFalse(self.don())
        self.assertNotIn(CP.VE,self.gui)

    def test_game_truoc(self):
        """Game đã ở trước lúc bắt đầu"""
        with patch.object(p.CanhNguoi,"_truoc",return_value=PID):
            canh = p.CanhNguoi(PID,self.cong)
            canh.dung()
        with self.assertRaises(p.CanNguoi): self.dung()
        self.assertFalse(self.gui)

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

    def test_treo(self):
        """Con treo, TERM rồi kill có hạn, cấm dọn"""
        con = Mock()
        con.wait.side_effect = [subprocess.TimeoutExpired("giả",.2),-9]
        with patch.object(l,"HAN_TRAN",0),patch.object(l,"HAN_DUNG",0):
            self.assertEqual(self.lo.cho_con(con),-9)
        con.kill.assert_called_once()
        self.assertEqual(self.lo.don(self.ph,self.cong),"can_nguoi")
        self.assertFalse(self.gui)

    def danh(self, loi="", dao=False):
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
            kq = dict(file=lich["tran"][i]["file"],ma=0,ban=ben,dau_nao=ben,guc=False,so_nhot=0,nguoi_that=[])
            if loi=="7": return 7,None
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
        with patch.object(p,"CanhNguoi"),patch.object(p,"tao_ph",self.gan),patch.object(l,"BG",str(bg)):
            if loi=="don": self.apres = lambda xy: self.x.update(man=3,hop=0,phong=phong()) if xy==CP.VE else None
            ma = self.lo.danh(lo,{"cu":"cu","moi":"moi"},2)
            luu = json.loads(Path(self.lo.file_lo()).read_text())
        self.assertEqual((luu["ma_ra"],luu["bo_kiem_may"]),(ma,False))
        self.assertEqual(ma,lo["ma_ra"])
        self.assertEqual(thu,[x["ban"] for x in lich["tran"]][:len(thu)])
        if not loi:
            self.assertEqual(lo["don"],"ok")
            self.assertEqual(lo["ma_phong"],lich["ma_phong"])
            self.assertEqual(self.gui,[CP.TAO_PHONG,h.O_TICH,h.O_NHAP,CP.XN_TAO,CP.VE])
            self.assertEqual(len(self.phim),8)
        return ma,len(thu)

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
        print("KHÔNG" if loi else "ĐẠT",test.shortDescription(),flush=True)
        super().stopTest(test)


if __name__=="__main__":
    kq = KetQua()
    unittest.defaultTestLoader.loadTestsFromTestCase(Thu).run(kq)
    for _,ly in kq.errors+kq.failures: print(ly)
    print(f"{kq.testsRun-len(kq.errors)-len(kq.failures)}/{kq.testsRun} ĐẠT")
    sys.exit(not kq.wasSuccessful())
