"""nao.py: CHỌN VIỆC mỗi khung ảnh. Thuần: nhận (ảnh, giây từ lúc vào trận), trả Viec (hướng giữ, phím bấm 1 lần, dòng ghi
quyet_dinh.txt, dòng log). Không chụp, không bấm -> chạy lại được trên ảnh đã ghi (cong_cu/phat_lai.py). Điều khiển thật: dieu_khien/tran.py.

Thứ tự ưu tiên (nhin4, người dùng 15/12/2026): né > Kim / khiên > nhặt đồ an toàn > đặt bóng phá thùng > đi tuần giữa các
ô an toàn (không đứng im) > đứng. Công tắc + PHIEN_BAN trong chung/hang_so.py: FARM, DI_LIEN_TUC, DI_XUYEN, KINH_SOI, BOM_AN.
ĐỢT 1 (tu1, 16/12/2026): ghép 3 nhánh sau công tắc tổng TU_DUY (TU_DUY=0: không nhánh nào chạy, quyết định y hệt nhin7):
  1B SAN_TRUOC: self.dia (nao/dia_hinh.py) thay khoi() cho map Thuyền chiến; _hoc_vat_can hỏi dia.cho_hoc_chan; đếm thùng đặt bóng = dia.thung().
  1C SOI_SOM: Kính từ giây 0 (sau 15 khung nền Radar), _soi_nhin đọc + che hình món mỗi khung, nhớ món cấm / mục tiêu, ghi đề xuất khai cuộc (chưa thi hành).
  1D PHANH_SOM: self.di_o (nao/di_o.py) duyệt hướng sau _huong_di: phanh / xung / bác bước chạm tia; thay QUAN_TINH trong _huong_di; ban.buoc = tốc đo được."""
import json, random, re
from chung.json_an import dumps_an
from chung import hang_so as _hs   # công tắc đọc lúc gọi (tap1 gán hằng sau import)
import numpy as np
from chung.hang_so import (PHAN_HOI, HOC_MOI_S, HOP_BEN, HOP_DAU, NEN_KHONG_RADAR, NHOT_BEN, NHOT_KHONG_KHIEN, QUAN_T, QUAN_TINH, TAU_NHIN7, THAN_TAU, TUAN_TE, TUAN_TRANH_NO, BUOC, BUOC_NICK, COT, DAT_CHO_MAX, DAT_DP, DAT_DUNG_YEN, DAT_TE_DUONG, DAT_TE_MIN, DAT_MOT_O, HANG_MO_DAT, FARM_TUAN_THUNG, SOI_RONG, DEM_NHAT_BIEN, DEN_NHAT_S,
                           DICH_BO_TEN_MINH, DI_LIEN_TUC, DO_TOT, FARM, FARM_TRANH_XAU, FARM_XAU_MEM, HANG, HOP_KHI_RADAR,
                           HUONG, KET_THOAT, KHIEN, KHIEN_DOI, KHIEN_PLUS, KHIEN_THAT, DUNG_KHIEN, KIM, KINH_SOI, KS_BO_NICK, LEN, LOG_XUYEN_GON, NEN_LAN_GIA,
                           NEN_RADAR_DONG, NUOC_LAU, PHAI, PHIEN_BAN, PHIM_O, RADAR, RADAR_GIA_CHAT, SPACE, TAM_DAU, TAM_MINH, TOI_ML_CAM,
                           TRAI, TRU_TAU, TUONG_THUYEN, XUONG, NO_SAU, SAN_TRUOC, BAN_HOC, BAN_HOC_TC15, MAY_NEN, SOI_SOM, PHANH_SOM, DAY_THUNG, CHAN_CUNG, CHAN_CUNG_T, CHAN_CUNG_TIEN, CHAN_CUNG_S, CHAN_CUNG_GIU, CHAN_CUNG_KIN,
                           AN_DO_GAN, AN_DO_R, FARM_SOM, DAT_AN_TOAN, DUNG_HET_SUAT, DI_CO_DICH, MO_HOC, SOI_DUNG, CHET_CHAN_DUNG, CD_SO_KHUNG, CD_MAT_MAX_S, CHET_GIU, KHOC_NEN, KHOC_NEN_MIN,
                           BONG_DOI, BONG_DOI_RONG, LICH_TIA, LICH_NUOC, CANH_CUA, CANH_KC, CANH_CHENH, CANH_XA, CANH_GIU_S, CANH_NGHI, DAT_TRANH_BONG, DAT_BONG_KC, DAT_LOI_HEP,
                           NE_BIEN_BAC, NE_GIU_PHIM, NE_BAC, NE_GIU_TE, NE_KET_PHIM_S, NE_CHAN_S, DI_MUOT, MUOT_QUA_SACH, MUOT_QUA_S, MUOT_NOI_SOM, MUOT_XUYEN, MUOT_LAC_AN, MUOT_LAC_CHO, MUOT_NE_LAI,
                           NE_GOC, GOC_MAY, GOC_MAY_KC, GOC_QUA)
from chung.hang_so import HANG_MO_H2   # 17/12 hốc 0 ô an toàn (GHI_CHU)
from chung.hang_so import DOAN_NE   # 17/12 kẹt trong ô biết nguy (GHI_CHU): vị trí đoán hàng 0–1 vẫn né
from chung.hang_so import RADAR_MAU   # 17/12 chiều (5c): làn Radar theo SẮC trên nền hồng (xk6)
from chung.hang_so import RADAR_VAN   # 17/12 tối: làn Radar theo VÂN hạt R − G (nhin_ban.lan_radar_van)
from chung.hang_so import RADAR_NEN_SAN   # 17/12 chiều (5b): ô vừa học là sàn -> cập nhật nền Radar (GHI_CHU "Đường né / bóng lệch / Radar che")
from chung.hang_so import MOVE_LIEN, MOVE_DAT_TAM, MOVE_DAT_F, MOVE_DAT_V2   # 17/12 chiều move liên tục (nao/move_lien.py)
from chung.hang_so import NHAT_QUY_DO, NHAT_KIM, NHAT_KINH_DUONG, DAY_LA_SAN, KIM_TRAN, KIM_CHO_S, KINH_VONG, KINH_DUNG_LAI   # 17/12 luật 49: Kim rơi / Kính tiện đường / món đầy = sàn (GHI_CHU "Nhặt Kim + Kính tiện đường + món đầy")
from chung.hang_so import FARM_CHU_DONG, FARM_CUM, FARM_XA, FARM_TAM, NHAT_UU_TIEN, NHAT_ULTRA   # 17/12 farm chủ động + nhặt ưu tiên (luật 39–40; GHI_CHU "Farm chủ động + nhặt (17/12)")
from nhan_dien.nhin_ban import toi_o, toi_o_mu, bong_va_nuoc, lan_radar, lan_radar_van, ke_dich, bong_bong_xy, hop, keo_dai_tia, cac_mu, khoi, dat_nen_may
from nhan_dien.nhin_hud import thanh_vat_pham, do_roi
from nhan_dien import chan_dung
from nao.nguy_hiem import Ban
from nao.kinh_soi import KinhSoi, SOI_S, SOI_CUM, SOI_CUM_N, SOI_CUM_T, SOI_R
from nao.dia_hinh import DiaHinh
from nhan_dien.ban_hoc import BanHoc
from nao.di_o import DiO, xay_cam
from nao.day_thung import DayThung, Day
from nao.khai_cuoc import de_xuat
from nhan_dien.cuu import diem_chu_s, S_KHOP
from nao import cho_vang
from nao import cua_goc
from nao import move_lien

NUOC_LAU_NAO = LICH_NUOC if LICH_TIA else NUOC_LAU   # đợt 2b LICH_TIA: tia nước còn cấm lâu hơn sau lần thấy cuối (0,3 s; tu5 0,1 s)


class Viec:
    __slots__ = ("huong", "bam", "dong", "log", "png")
    def __init__(self): self.huong = None; self.bam = []; self.dong = []; self.log = []; self.png = False   # png: khung nguy hiểm, tran.py ghi PNG


def _o_quanh(q):
    """các ô quanh 1 người (chân q = (cột, hàng) số thực): ±1 cột, -2..+2 hàng (mũ to che ô trên + thân)"""
    c, r = int(q[0]), int(q[1])
    return {(c + dc, r + dr) for dc in (-1, 0, 1) for dr in (-2, -1, 0, 1, 2) if 0 <= c + dc < COT and 0 <= r + dr < HANG}


CHI_SO_MAX = {"bom": 7, "nuoc": 6, "giay": 4}   # số món nhặt tối đa từ chỉ số đầu trận 2 / 2 / 6 tới trần 9 / 8 / 10 (CHARACTERS.md, DO_ROI.md); đợt 2a AN_DO_GAN: đủ rồi thì thôi nhặt loại đó
_UU = tuple(l for l, b in (("ultra", NHAT_ULTRA), ("kim", NHAT_KIM), ("quydo", NHAT_QUY_DO)) if b)   # món ƯU TIÊN số 1 sau né (mọi khoảng cách): Ultra (luật 47), Kim + Quỷ đỏ (luật 49)
_THEO = DO_TOT + (("kinh",) if NHAT_KINH_DUONG else ())   # món do_roi theo dõi (đếm nhặt): + Kính rơi (chỉ tiện đường, KHÔNG là đích: self.do không có)


def trong_ban_kinh(o, q, r=None):
    """AN_DO_GAN: ô o nằm trong bán kính r ô quanh ô q? (khoảng cách THẲNG theo ô: dx² + dy² <= r², người dùng 16/12: (4,5) cách (0,0) = 41 trong, (7,0) = 49 vừa đủ, (5,5) = 50 ngoài)"""
    r = AN_DO_R if r is None else r
    return (o[0] - q[0]) ** 2 + (o[1] - q[1]) ** 2 <= r * r + 1e-9


def _buoc_nick(ten):
    for k, b in BUOC_NICK.items():
        if k in ten: return b
    return BUOC


def _map_tu_ten(ten):
    """tc15 | xk6 | xk3 | gd10 trong tên (chay.py tap1 đặt "<nick>_<map>_tap"), không có thì None (xk6 17/12: thiếu thì map khác bị coi là tc15 gán cứng)"""
    for m in ("tc15", "xk6", "xk3", "gd10"):
        if f"_{m}_" in f"_{ten}_" or ten.endswith("_" + m): return m
    return None


class NaoNe:
    """né bằng Radar (làn chấm) + bóng tự thấy (nổ sau 3 s), khiên khi kẹt, Kim khi bị nhốt; farm thùng + đi tuần.
    la_dh=False (map lạ: Đấu trường Thuyền chiến 15): tường 4 trụ, khối nhận bằng màu đáy ô, tầm đo được, học chặn."""

    def __init__(self, ten, la_dh=True):
        self.ten, self.la_dh = ten, la_dh
        self.ban = Ban(_buoc_nick(ten))
        mp = _map_tu_ten(ten)                      # tc15 | xk3 | gd10 | None (tên không ghi map = Thuyền chiến 15, chế độ cặp cũ)
        self.dung_ban_hoc = bool(BAN_HOC and not la_dh and (BAN_HOC_TC15 or mp not in (None, "tc15")))   # BanHoc thay DiaHinh / khoi() màu tc15
        if not la_dh and self.dung_ban_hoc: self.ban.tam, self.ban.tam_dong = TAM_DAU, True   # tường / thân tàu KHÔNG gán cứng: ban.tuong_chan lấy từ BanHoc.tru() mỗi khung
        elif not la_dh:   # map lạ = Thuyền chiến 15 (Đấu trường): 4 trụ đá chắn tia; tầm đo được
            self.ban.tuong_chan, self.ban.tuong_di, self.ban.tam, self.ban.tam_dong = set(TUONG_THUYEN), set(TUONG_THUYEN) | (THAN_TAU if TAU_NHIN7 else TRU_TAU), TAM_DAU, True   # nhin7: (7,4),(7,5) đi được, (6,6),(7,6) thân tàu = vật cản (ảnh 0076.26 / 0072.54 / 0112.67)
        self.khien_mac_dinh = [("khien_plus", KHIEN_PLUS)] * 3 + [("khien", KHIEN)] * 2 + [("khien_doi", KHIEN_DOI)]
        self.t_khien = -99
        self.t_kim = -9; self.nhot = 0; self.t_bb_cao = -9; self.het_kim = False
        self.t_hop = -1; self.khoi_nho = set()
        self.p_cu = None; self.t_p = -9; self.t_mu = -9; self.n_mu = 0
        self.co_mu = False; self.chet = False; self.t_dk = None
        self.chet_cd = False; self.n_song = 0   # CHET_GIU: chet đặt bằng chân dung khóc (giữ tới khi chân dung hết khóc CD_SO_KHUNG khung liền); số khung liền chân dung sống
        self.cd = chan_dung.hang_cua(ten) if CHET_CHAN_DUNG else None   # (hàng, ngưỡng) chân dung mình trong danh sách người chơi; None = không dùng (luật cũ: mất dấu > 3 s = gục)
        self.n_khoc = 0; self.t_cd_log = -99.0; self.cd_goc = []; self.cd_mau = []   # KHOC_NEN: tỉ lệ trắng chân dung lúc THẤY mình (1–30 s)   # số khung liền mặt khóc; lúc log "mất dấu nhưng còn sống" cuối; vài lần đọc đầu trận (kiểm hàng đúng)
        self.dich_cu = self.p_dung = None; self.t_dung = 0; self.dich_truoc = None; self.lan_ket = {}
        self.lr_ds = []; self.nen = None; self.nen_ds = []
        self.nen_c = None; self.nen_c_ds = []   # 17/12 RADAR_MAU: nền sắc R − G (làn Radar xk6 đổi màu, không sáng hơn)
        self.radar = {"lan": 0, "bam": -99, "co": -99, "co2": -99, "thu": 0}
        self.nuoc_nho = {}   # ô nước -> lúc thấy cuối (giữ NUOC_LAU)
        self.toi_cu = None   # ô đứng khung trước (hysteresis: mũi tên nhấp nhô ±0,2 ô làm lật ô) – CHỈ để chọn đường
        self.canh = None; self.t_canh_xong = -9
        self.hoc_dem = {}; self.chan_vinh = set()
        self.chan_cung = {}; self.chan_cung_t0 = {}; self.chan_cung_dem = {}; self.bc = None   # nao._bi_chan: ô -> hết hạn chặn tạm / số lần bị chặn / theo dõi ý định đi
        self.ks = KinhSoi() if KINH_SOI and not any(k in ten.lower() for k in KS_BO_NICK) else None   # nhin5: HLM36 không có Kính soi
        self.nen_ngo = set()   # nhin5: ô chưa biết nền Radar (có người đứng lúc lấy nền): che làn, bù nền khi người rời
        self.lan_t0 = {}       # nhin5: ô -> lúc làn Radar bắt đầu liên tục (làn giả > NEN_LAN_GIA s thì cập nhật nền)
        self.nen_san = {}      # 17/12 RADAR_NEN_SAN: ô vừa học là sàn -> lúc học (chờ cập nhật nền Radar)
        self.mat_thung = {}    # nhin7: ô -> lúc mất thùng (khoi_nho giảm): nền Radar ô đó lỗi thời, được cập nhật khi Radar hiện
        self.lan_tat = {}      # nhin6: ô -> lúc làn bắt đầu tắt (lan_t0 chỉ reset khi tắt > 1 s)
        self.p_lich = []       # nhin6: (giây, p) các khung gần đây (đặt bóng chỉ khi đứng yên)
        self.p_hien = None; self.duong_cu = []; self.t_cho_dat = None; self.khong_di = False
        self.than_hien = set()
        self.huong_cu = None   # nhin7: (phím giữ khung trước, giây) – nhả phím khi đổi hướng ngược
        self.t_nhot_dau = -9; self.kim_cho = None   # nhin7: lúc bắt đầu chuỗi nhốt; (giây bấm Kim, số Kim trước) chờ kiểm HUD ô 4
        self.den_nhat = {}     # nhin6: ô đồ đích bị chặn -> hết hạn danh sách đen
        self.ly_kd = None; self.t_kd_log = -9; self.t_xuyen_log = -9   # nhin5: lý do khong_dat lần trước (chỉ log khi đổi); lúc in log đi xuyên cuối
        self.thanh = {}; self.t_thanh = -9; self.n_thanh = 0; self.thanh_tung = set()   # PHIM_MON_THAT: số lần đọc thanh / món đã từng thấy trên thanh
        # farm
        self.tam_minh = TAM_MINH; self.bong_minh = {}; self.t_dat = -9; self.dem = {"dat": 0, "nhat": 0, "tu": 0}
        self.vong_su = []      # đợt 2a DI_CO_DICH: (ô vừa rời, giây) để không quay lại ngay
        self.t_lac_log = -9.0
        self.dat_bac = {}      # đợt 2a DAT_AN_TOAN: ô ứng viên đặt bóng bị thu_dat bác (thử trước tại giờ tới nơi) -> hết hạn (s)
        self.do = {}; self.t_do = -9; self.muc = None   # muc: (việc, ô đích, lúc chọn)
        self.da_thay = set(); self.kim_cap = None; self.kim_tran = False; self.kim_so = None; self.kim_kt = None; self.kim_nhat = 0; self.kinh = {}; self.kinh_nhat = 0   # luật 49: Kim đã trần?, số xN HUD ô 4 đọc gần nhất, (giờ nhặt, số trước) chờ HUD tăng; ô Kính rơi thấy được -> điểm
        self.nhat_loai = {"bom": 0, "nuoc": 0, "giay": 0}   # đợt 2a: số món đã nhặt theo loại (biết MAX: 2 + n >= 9 Bóng / 2 + n >= 8 Nước / 6 + n >= 10 Giày; CHI_SO_MAX)
        self.lich_su = []; self.rng = random.Random(7)
        self.da_nhot = False
        # ---- đợt 1 (tu1): mỗi nhánh None / rỗng khi công tắc tắt ----
        self.buoc_nick = _buoc_nick(ten)
        self.nen_ban = BanHoc(mp or "tc15") if (MAY_NEN and not la_dh and not self.dung_ban_hoc) else None   # MAY_NEN: BanHoc chỉ để lấy mẫu sàn cho nhận máy khi map dùng DiaHinh
        self.dia = BanHoc(mp) if self.dung_ban_hoc else (DiaHinh() if (SAN_TRUOC and not la_dh) else None)      # 1B: địa hình đọc trước (Thuyền chiến 15: DiaHinh gán cứng; map khác: BanHoc học trong trận)
        self.nk_da = 0; self.nguoi_o = set(); self.hoc_bo = []
        self.di_o = DiO(chan=lambda o: o in self.ban.tuong_di or o in self.ban.hop or o in self.ban.thay or o in self.ban.dk_dung) if PHANH_SOM else None   # 1D
        self.lenh_dio = None; self.s_dem = 0; self.s_bat = False; self.t_s_thay = -9.0; self.t_s_tat = -99.0
        self.day = DayThung(self.dia) if (DAY_THUNG and self.dia is not None and not self.dung_ban_hoc) else None; self.day_ghi = None   # ĐẨY THÙNG khi xuất phát bị kín (nao/day_thung.py; chỉ Thuyền chiến có địa hình)
        self.goc_dem = {"khung": 0, "nguy": 0, "doi_an_toan": 0, "it_nguy": 0}; self._goc_ctx = None; self.goc_ghi = None   # tu13 NE_GOC: cửa an toàn (nao/cua_goc.py): đếm / ngữ cảnh khung / dòng ghi
        self.cho_ghi = None; self.cho_muc = None; self.cho_t = -9.0      # đợt 2b CANH_CUA: ghi khung / đích dạt đang giữ (ô, giây chọn) / lần xét cuối
        self.a_ke = None; self.t_de_xuat = None                          # 1C: ảnh đã che hình món (đưa vào ke_dich); lúc ghi đề xuất khai cuộc

    # ---- thanh vật phẩm: tìm món theo mẫu ảnh, không gán cứng phím ----
    def phim_mon(self, ten, mac_dinh):
        o = self.thanh.get(ten)
        if o is None and self.n_thanh >= 2 and len(self.thanh_tung) >= 2 and ten not in self.thanh_tung and getattr(_hs, "PHIM_MON_THAT", False): return None   # 17/12: món không có trên thanh (BLUEE bộ BOT 2000: ô 1 = Bóng điều khiển, không Radar / Kim) -> không bấm phím mặc định
        if o is None and KHIEN_THAT and ten == "khien_doi" and self.thanh: return None   # nhin6: ô 7 không có trên thanh 1–6 (bấm 89 vô ích, 20:12 81,6 s)
        if o is None: return mac_dinh   # không thấy ô (ô 7–8 không hiện trên thanh, hoặc chưa đọc): dùng phím mặc định
        return PHIM_O[o[0]] if o[1] else None

    def buoc(self, a, now):
        """một khung: nhìn -> cập nhật bàn -> tìm đường né -> (yên) việc rảnh -> hướng đi. Thứ tự các bước KHÔNG được đổi
        (nhiều bước dùng trạng thái của bước trước); từng bước là 1 hàm nhỏ bên dưới."""
        v = Viec(); ban = self.ban
        self.a_ke = a; self.lenh_dio = None; self._goc_ctx = None; self.goc_ghi = None
        self.move_ghi = None; self.dat_k = None   # MOVE_LIEN (nao/move_lien.py): ghi của lớp giữ phím / phím chạy kèm Space
        self._gom_nen_radar(a, now)
        if self._bang_v_dang_mo(a, now, v): self._di_o_nha(now); self.k_giu = None; return v     # bảng V đang mở (Kính soi): không gửi mũi tên đi lại (MOVE_LIEN: NGOẠI LỆ, mũi tên điều khiển con trỏ bảng V)
        p, doan = self._vi_tri(a, now, v)
        if p is None:
            if MOVE_LIEN:   # mất dấu vẫn giữ phím (bấm mò = giữ; không thì phím cũ <= MOVE_MAT_S s)
                v.huong = move_lien.mat_dau(self, now, v); self.k_giu = v.huong
                if self.di_o is not None: self.di_o.ghi_lenh(now, v.huong)
            return v
        if self.t_dk is None: self.t_dk = now; v.log.append(f"điều khiển được ({now:.1f}s)")
        self.p_hien = None if doan else p
        if NHAT_UU_TIEN and not doan: self._vet_than(a, p, now, v)   # 17/12 nhặt: nhớ ô thân đã chạm + nhìn món 3x3 quanh thân (đếm món nhặt cả lúc né)
        if not doan: self.p_lich = ([x for x in self.p_lich if now - x[0] <= 0.5] + [(now, p)])
        self._doc_thanh_vat_pham(a, now, v)
        if NHAT_KIM: self._kim_xet(a, now, v)   # luật 49: số Kim HUD ô 4 (trần Kim)
        lr = self._radar(a, now, v, ban, p)
        toi, than = self._o_dung(p, doan)
        self.than_hien = set(than)
        than_ne = self._than_du(p, than, doan) if QUAN_TINH else than   # nhin7: thân dự báo p + v·QUAN_T (quán tính: vượt ô đích 0,4–0,7 ô); chỉ dùng cho tìm đường né
        if MOVE_LIEN and not doan:   # 17/12 chiều: ô thân phủ ở khung trước (<= 0,3 s, cách ô đứng <= 1) vẫn tính: thân nhấp qua lại mép ô làm tập ô thân đổi mỗi khung -> đường né lật phải / xuống mỗi khung, thân đứng giữa (mô phỏng kiem_muot chết)
            tc_ = getattr(self, "than_cu", None)
            if tc_ is not None and now - tc_[0] <= 0.3: than_ne = set(than_ne) | {o for o in tc_[1] if abs(o[0] - toi[0]) <= 1 and abs(o[1] - toi[1]) <= 1}
            self.than_cu = (now, set(than))
        ban.duong_cu = set(self.duong_cu); ban.toi_hien = toi   # nhin6: cho Ban.cap_nhat (bóng raw trên đường / kề chân = vật cản ngay)
        mu = list(cac_mu(a))
        if MAY_NEN and not self.la_dh:   # nhận máy theo nền: đặt ngữ cảnh TRƯỚC mọi ke_dich của khung (nen_ban chỉ học mẫu sàn; dia là BanHoc thì dùng luôn)
            bh = self.dia if self.dung_ban_hoc else self.nen_ban
            if not self.dung_ban_hoc: bh.cap_nhat(a, now, ([p] if not doan else []) + mu, False, set(self.ban.thay) | set(self.nuoc_nho), None if doan else p, set(self.nuoc_nho))
            dat_nen_may((bh, set(self.ban.thay), set(self.nuoc_nho), mu))
        self._soi_nhin(a, now, p, mu, v)                 # 1C: đọc + che hình món (Kính) TRƯỚC mọi ke_dich của khung
        self._cap_nhat_hop(a, now, p, mu, than, doan)
        self._hang_mo(toi, doan)                         # đợt 2a MO_HOC: nick ở hốc hàng 0–1 được đi trên ô sàn hàng 0–1
        bb = self._bi_nhot(a, now, v, p, toi)
        if bb is None:   # vừa bấm Kim
            self._di_o_nha(now)
            if MOVE_LIEN and getattr(self, "k_giu", None) is not None: v.huong = self.k_giu; self.di_o is not None and self.di_o.sua_lenh(now, v.huong)   # MOVE_LIEN: Kim vẫn giữ phím (thân trong bóng nhốt)
            return v
        bong, dh, nuoc, nuoc_nay = self._cap_nhat_ban(a, now, p, toi, than, mu, bb, lr)
        self._di_o_cap_nhat(a, now, p, doan, nuoc_nay)   # 1D: đo tốc, hiệu ứng S, ban.buoc / tam_cong cho BFS
        self._soi_de_xuat(now, p, dh, v)                 # 1C: ghi đề xuất khai cuộc (chưa thi hành)
        duong, te, lan2, xuyen, viec, xa = self._tim_duong_ne(now, toi, than_ne, dh, nuoc, nuoc_nay)
        self._khien(now, v, bb, duong, te)
        # ---- yên (không nguy hiểm, đứng được): Kính soi, nhặt đồ, đặt bóng, đi tuần ----
        te_gan = min([tt for o, tt in ban.te_cuoi.items() if abs(o[0] - toi[0]) + abs(o[1] - toi[1]) <= 3], default=9e9)
        dd = self._day(a, now, doan, duong == [] and te is None and te_gan - now > 2.0 and not self.da_nhot, v)   # ĐẨY THÙNG: chỉ khi bị kín và không nguy hiểm; None = không làm gì
        self.yen = duong == [] and te is None and not doan and te_gan - now > 2.0 and not v.bam and dd is None
        if dd is None and self._kinh_soi_luc_yen(a, now, v, p): self._di_o_nha(now); self.k_giu = None; return v   # (MOVE_LIEN: ngoại lệ bảng V như trên)
        if self.ks is not None and self.ks.t_dung is not None and now - self.ks.t_dung < 13: v.png = True   # ảnh lúc đang soi
        self.cho_ghi = None
        cho = None
        if CANH_CUA and dd is None and duong == [] and not doan and te is None and self._farm_duoc(now) and self.yen_cho(now, toi):   # đợt 2b bước 5: máy áp sát thì dạt về chỗ vắng TRƯỚC (thay việc rảnh khung này)
            try: cho = self._dat_cho(now, toi, dh, nuoc, v)
            except Exception as e:   # chỉ phần phụ: lỗi thì tắt, não chạy như cũ
                v.log.append(f"dạt chỗ vắng lỗi {e!r} -> tắt ({now:.1f}s)"); self.cho_muc = None; cho = None
                globals()["CANH_CUA"] = False
        if cho is not None: duong, viec = cho
        elif dd is None and duong == [] and not doan and te is None and self._farm_duoc(now):   # FARM_SOM: bỏ cổng 3,5 s (chỉ đợi Kính soi xong)
            duong2, viec2 = self.viec_yen(a, now, toi, dh, nuoc, xa, v)
            if duong2 and NHAT_KINH_DUONG and self.kinh and viec2 in ("tuan", "vong", "nhat", "toi_dat"): duong2 = self._kinh_duong(duong2, viec2, toi, now, te, nuoc, v)   # luật 49: Kính rơi nằm trên / sát đường đang đi thì lấy
            if duong2: duong, viec = duong2, viec2
        if dd is None and not duong and not doan and te is None and not v.bam and self.day is not None and self.day.ranh is not None \
           and (self.t_cho_dat is None or now - self.t_cho_dat >= DAT_CHO_MAX):   # đang chờ đứng yên để đặt bóng thì không lắc
            dd = self.day.lac(now)   # kín, hết hướng đẩy, viec_yen không có việc: KHÔNG đứng chờ (luật 22 / 30): đi qua lại / lắc trong vùng
            if dd is not None: self.day_ghi = dd.ghi
        if DI_CO_DICH and dd is None and not duong and not doan and te is None and not v.bam and not self.khong_di and self._farm_duoc(now) \
           and (self.t_cho_dat is None or now - self.t_cho_dat >= DAT_CHO_MAX):
            dd = self._lac_trong_o(toi, now, v)   # đợt 2a bước 6: không có ô nào để đi tới (viec_yen hết việc): lắc trong ô, không bao giờ về phía ô mở
            if dd is not None: self.day_ghi = dd.ghi
        if dd is not None: duong, viec = dd.duong, ("lac" if (dd.ghi or {}).get("pha") == "lac" else "day")
        self.duong_cu = list(duong) if duong else []
        khong = self.khong_di
        if dd is not None: huong = dd.huong; self.khong_di = False; khong = False   # đẩy thùng: giữ phím hướng đẩy (bỏ _huong_di / phanh; di_o chỉ ghi nhận phím)
        elif khong: huong = None; self.khong_di = False   # nhin6: khung đặt bóng thả phím đi (Space lúc đang giữ phím làm bóng rơi lệch 1 ô; đường d tính từ ô thật int(p))
        else: huong = self._huong_di(duong, p, toi, doan, nuoc, now)
        if dd is not None:
            if self.di_o is not None: self.di_o.ghi_lenh(now, huong)
        elif self.di_o is not None:
            self.di_o.qua_dich = bool(MUOT_XUYEN and viec in ("tuan", "vong") and te is None and (not MUOT_QUA_SACH or self._truoc_sach(duong, toi, now, nuoc_nay))) \
                or bool(GOC_QUA and (viec in ("ne", "tuan", "vong") or (MOVE_DAT_V2 and MOVE_LIEN and viec == "toi_dat")) and self._qua_goc(duong, toi, nuoc))   # tu13 GOC_QUA: né / tuần / vòng không nhả ở ô đích khi ô kế theo chiều đi sạch (chạy liên tục; cửa an toàn chặn nếu thành nguy)   # DI_MUOT: việc không cần dừng ở ô đích (không đang né): đi xuyên, nối việc kế ngay khi chân vào ô. KHÔNG gồm "nhat": đếm món (tầm mình +1 khi Nước) cần chân đứng ở ô món lúc đọc đồ rơi
            huong = self._phanh(v, now, p, huong, duong, toi, doan, nuoc_nay, khong, te)   # 1D: phanh sớm / xung / bác bước chạm tia
            if MUOT_NE_LAI and not NE_GOC and viec == "ne" and te is not None and duong and not doan and self.lenh_dio is not None and self.lenh_dio.bac:
                self.n_bac = getattr(self, "n_bac", 0) + 1
                if self.n_bac >= 2:
                    r = self._ne_lai(v, now, p, toi, than_ne, dh, nuoc, nuoc_nay, duong, te)
                    if r is not None: duong, te, huong = r; self.duong_cu = list(duong)
            else: self.n_bac = 0
        if MUOT_LAC_CHO and not MOVE_LIEN and self.di_o is not None and (huong is None or (dd is not None and (dd.ghi or {}).get("pha") == "lac")) and not v.bam and not khong and not doan \
           and not self.da_nhot and bb <= 0.30 and viec not in ("toi_dat", "nhat", "dat", "day") and (self.t_cho_dat is None or now - self.t_cho_dat >= DAT_CHO_MAX):
            k_lac = self._lac_cho(now, p, nuoc_nay, te is not None or viec in ("ne", "ket"))   # não quyết đứng -> lắc an toàn (luật 22 / 30); đang né / kẹt: chỉ lắc trong ô
            if isinstance(k_lac, tuple): huong = None; v.bam.append(k_lac)   # lắc nhẹ: xung (tran.py bam_phim)
            elif k_lac is not None: huong = k_lac
        if NE_GOC and not khong:   # tu13: CỬA AN TOÀN DUY NHẤT: lệnh cuối của MỌI việc (né / farm / nhặt / tuần / lắc / đẩy) không được đưa thân vào ô nguy hiểm
            self._goc_ctx = {"p": p, "doan": doan, "nuoc_nay": nuoc_nay, "nuoc": nuoc}
            try: huong, v.bam, self.goc_ghi = cua_goc.duyet_lenh(self, now, huong, v.bam)
            except Exception as e:   # phần mới: lỗi thì tắt cửa, về như tu12 (di_o tự bác bước lại)
                v.log.append(f"cửa an toàn lỗi {e!r} -> tắt NE_GOC ({now:.1f}s)"); globals()["NE_GOC"] = False; cua_goc.NE_GOC = False
                from nao import di_o as _dio; _dio.BAC_DIO = True
        else: self._goc_ctx = {"p": p, "doan": doan, "nuoc_nay": nuoc_nay, "nuoc": nuoc}   # cho bộ đo (cua_goc.kiem_lenh)
        self._bi_chan([] if dd is not None else duong, huong, p, toi, doan, now, v, te is not None, NE_GIU_PHIM and dd is None and te is not None and te - now < NE_GIU_TE)   # chặn cứng: húc không tiến thì ô kế là chặn tạm, MỌI việc (không qua DiaHinh)
        self._hoc_vat_can([] if dd is not None else duong, huong, p, toi, doan, now, v)   # đẩy thùng: không học "chặn" (giữ phím vào thùng không phải vật cản vĩnh viễn)
        if MOVE_LIEN: huong = self._move_lien(now, huong, v)   # 17/12 chiều (luật 48): KHÔNG nhả hết phím hướng: ép tường / đi sang ô an toàn (sau cửa an toàn; _bi_chan / _hoc_vat_can vẫn xét lệnh của não)
        v.huong = huong; self.k_giu = huong
        if DOAN_NE: self.h_doan = (huong, [x for x in v.bam if x[0] in (LEN, XUONG, TRAI, PHAI)], now)   # lệnh đi đã gửi: dịch vị trí đoán (_p_doan)
        self._ghi_khung(v, now, p, toi, than, doan, bb, bong, dh, nuoc, duong, te, lan2, xuyen, viec)
        return v

    # ---------------- các bước của buoc() ----------------
    def _gom_nen_radar(self, a, now):
        """3,3 s đầu: gom tối đa 15 khung làm nền Radar (trung vị -> self.nen, xem _radar)"""
        if now < 3.3 and len(self.nen_ds) < 15:
            self.nen_ds.append(a[70:590, 20:620].astype(np.int16).mean(-1))   # nền Radar
            if RADAR_MAU or RADAR_VAN: self.nen_c_ds.append(a[70:590, 20:620, 2].astype(np.int16) - a[70:590, 20:620, 1])   # (5c) nền SẮC (R − G) cho làn Radar trên nền hồng (xk6)
            if NEN_RADAR_DONG:   # nhin5 (HLM36 19:26: mũ đỏ đứng 0–3,3 s lọt vào nền -> làn giả + bom ẩn giả suốt trận): ô quanh người = chưa biết nền
                for q in list(cac_mu(a)) + list(ke_dich(a)): self.nen_ngo |= _o_quanh(q)

    def _bang_v_dang_mo(self, a, now, v):
        """bảng V đang mở (Kính soi): xử lý trước, không gửi mũi tên đi lại (mũi tên đang điều khiển con trỏ bảng). True = đã xử lý"""
        if self.ks is not None and self.ks.dang_mo():
            ph, ghi = self.ks.buoc(a, now, getattr(self, "yen", False))
            v.bam += ph; v.png = True
            if ghi: v.log.append(ghi); v.dong.append(f"{now:.2f} kinh_soi {self.ks.tt}")
            v.dong.append(dumps_an({"t": round(now, 2), "toi": list(self.p_cu) if self.p_cu else [0, 0], "duong": [], "te": None,
                                      "v": PHIEN_BAN, "ks": self.ks.tt, "viec": "kinh_soi"}))
            return True
        return False

    def _vi_tri(self, a, now, v):
        """vị trí mình: mũi tên, không thấy thì mũ đỏ, không thì đoán (vùng mù hàng 0–1). Trả (p, doan); p None = mất dấu
        (đã ghi việc mò / "chet" vào v)"""
        if CHET_GIU and self.chet and self.chet_cd and self.cd is not None:   # CHET_GIU: đã gục (chân dung khóc) thì mũ đỏ thấy lại là của NICK KIA: không nhận làm "mình", không lệnh; chỉ được cứu khi chân dung hết khóc CD_SO_KHUNG khung liền
            k = self._khoc(a)
            if k is False: self.n_song += 1
            elif k is True: self.n_song = 0
            if self.n_song < CD_SO_KHUNG: return None, False
            self.chet = self.chet_cd = False; self.n_khoc = 0; self.n_song = 0
            v.log.append(f"chân dung hết khóc – được cứu, điều khiển lại ({now:.0f}s)"); v.dong.append(dumps_an({"t": round(now, 2), "duoc_cuu": True}))
        p = toi_o(a); doan = False
        if p is None and self.co_mu and self.p_cu is not None and now - self.t_p < 3.0:
            p = toi_o_mu(a, gan=self.p_cu)
        if p is not None: self.p_cu, self.t_p = p, now; self.chet = False; self.n_khoc = 0
        if p is not None and not self.co_mu and now < 6:
            q = toi_o_mu(a, gan=p, xa=0.6)
            if q is not None: self.co_mu = True; v.log.append("nhận ra mũ đỏ của mình")
        if p is None and self.p_cu is not None and self.p_cu[1] < 2.4 and now - self.t_p < 6.0:
            p = self._p_doan(now) if DOAN_NE else (self.p_cu[0], 1.5); doan = True
            if self.cd is not None and not self.chet and now - self.t_p > 0.5:   # đang ĐOÁN vị trí (mất mũi tên + mũ) mà chân dung khóc CD_SO_KHUNG khung liền: gục thật, thôi đoán
                self.n_khoc = self.n_khoc + 1 if self._khoc(a) else 0
                if self.n_khoc >= CD_SO_KHUNG: p = None; doan = False
        if KHOC_NEN and p is not None and not doan and self.cd is not None and 1.0 <= now <= 30.0 and not self.chet:   # KHOC_NEN: nền chân dung lúc sống của chính lượt (nhân vật nào cũng được)
            r = chan_dung.ty_le_trang(a, self.cd[0])
            if r is not None: self.cd_mau.append(r)
        if not KHOC_NEN and p is not None and not doan and self.cd is not None and len(self.cd_goc) < 3 and now > 0.3:   # kiểm hàng chân dung đúng: lúc đang thấy mình (còn sống) mà đã "khóc" thì sai hàng / sai ngưỡng -> bỏ chân dung, về luật cũ
            r = chan_dung.ty_le_trang(a, self.cd[0]); self.cd_goc.append(r)
            if r is not None and r > self.cd[1]: self.cd = None; v.log.append(f"chân dung hàng sai (khóc khi đang sống, {r:.2f}) -> bỏ, về luật mất dấu > 3 s ({now:.0f}s)")
        if p is None:
            if self.p_cu is not None and not self.chet and self.cd is not None:   # CHET_CHAN_DUNG: gục = chân dung KHÓC (mất dấu một mình không đủ: mũ bị mép / hiệu ứng che)
                mat = now - self.t_p
                if mat > 0.5:
                    if self.n_khoc < CD_SO_KHUNG: self.n_khoc = self.n_khoc + 1 if self._khoc(a) else 0   # (đủ khung khóc từ nhánh đoán thì không đọc lại)
                    if self.n_khoc >= CD_SO_KHUNG or mat > CD_MAT_MAX_S:
                        self.chet = True; self.chet_cd = self.n_khoc >= CD_SO_KHUNG; self.n_song = 0; v.dong.append(dumps_an({"t": round(now, 2), "chet": True, "t_mat": round(self.t_p, 2), "bang": "chan_dung" if self.n_khoc >= CD_SO_KHUNG else "qua_lau"}))
                        v.log.append(f"gục: chân dung khóc, mất dấu từ {self.t_p:.1f}s ({now:.0f}s)" if self.n_khoc >= CD_SO_KHUNG else f"mất dấu > {CD_MAT_MAX_S:.0f} s – coi như đã gục ({now:.0f}s)")
                    elif mat > 3.0 and now - self.t_cd_log > 10.0:
                        self.t_cd_log = now; v.log.append(f"mất dấu {mat:.0f} s nhưng chân dung còn sống – tìm tiếp, không bỏ nick ({now:.0f}s)")
                        v.dong.append(dumps_an({"t": round(now, 2), "mat_nhung_song": round(mat, 1)}))
            elif self.p_cu is not None and now - self.t_p > 3.0 and not self.chet:   # luật cũ: mất dấu > 3 s: coi như chết
                self.chet = True; v.dong.append(dumps_an({"t": round(now, 2), "chet": True}))
                v.log.append(f"mất dấu > 3 s – coi như đã gục ({now:.0f}s)")
            if not self.chet and (self.p_cu is None or self.p_cu[1] < 2.6) and now > 1.0 and now - self.t_mu > 0.45:
                k = (XUONG, XUONG, TRAI, XUONG, XUONG, PHAI)[self.n_mu % 6]; self.n_mu += 1; self.t_mu = now
                v.bam.append((k, 0.22)); v.dong.append(dumps_an({"t": round(now, 2), "mu": k}))
        return p, doan

    def _khoc(self, a):
        """chân dung mình khóc? True / False / None (không đọc được). KHOC_NEN: tỉ lệ > nền (phân vị 25 % lần đọc lúc sống; < KHOC_NEN_MIN lần: lần lớn nhất) + CD_TANG;
        chưa có lần đọc nào hoặc tắt: ngưỡng tuyệt đối CD_NGUONG (chan_dung.khoc)"""
        if not KHOC_NEN or not self.cd_mau: return chan_dung.khoc(a, *self.cd)
        r = chan_dung.ty_le_trang(a, self.cd[0])
        if r is None: return None
        m = sorted(self.cd_mau)
        nen = m[len(m) // 4] if len(m) >= KHOC_NEN_MIN else m[-1]
        return r > nen + getattr(chan_dung, "CD_TANG", 0.05)

    def _p_doan(self, now):
        """DOAN_NE (17/12): vị trí ĐOÁN khi mất mũi tên + mũ ở hàng 0–1. Đầu đoạn đoán: lần thấy thật cuối (giữ hàng thật 0 / 1; thấy cuối ở hàng 2 thì
        hàng 1,5 như cũ). Mỗi khung sau: dịch theo phím đi đã gửi khung trước (tốc ước × 0,85; dừng ở tâm ô nếu ô kế chặn). Trước: (x, 1,5) cố định
        -> hàng 0–1 cấm, não "ket" đứng im tới lúc trúng (BLUEE 012234 105–107,6 s đứng ở góc (0,0), đường thoát dọc hàng 0 có 2,5 s)."""
        d = getattr(self, "p_dr", None)
        if d is None or d[2] != self.t_p:
            x, y = self.p_cu
            if y >= 2.0: y = 1.5
            self.p_dr = [x, y, self.t_p, now]; return (x, y)
        x, y, tp, t1 = d
        h = getattr(self, "h_doan", None); dt = max(0.0, min(now - t1, 0.3))
        if h is not None and dt > 0 and now - h[2] < 0.5:
            k, xung, _ = h; ds = dt
            if k is None and xung: k, ds = xung[0][0], min(dt, xung[0][1])
            dd = {LEN: (0, -1), XUONG: (0, 1), TRAI: (-1, 0), PHAI: (1, 0)}.get(k)
            if dd is not None:
                vt = (self.di_o.toc.uoc if self.di_o is not None else 1.0 / self.buoc_nick) * 0.85
                ban = self.ban; c, r = int(x), int(y); n = (c + dd[0], r + dd[1])
                chan = not (0 <= n[0] < COT and 0 <= n[1] < HANG) or n in ban.tuong_di or n in ban.hop or (n in ban.thay and n != (c, r))
                x2, y2 = x + dd[0] * vt * ds, y + dd[1] * vt * ds
                if chan: x2 = min(x2, c + 0.5) if dd[0] > 0 else (max(x2, c + 0.5) if dd[0] < 0 else x2); y2 = min(y2, r + 0.5) if dd[1] > 0 else (max(y2, r + 0.5) if dd[1] < 0 else y2)
                x, y = min(max(x2, 0.3), COT - 0.3), min(max(y2, 0.3), 1.95)
        self.p_dr = [x, y, tp, now]
        return (x, y)

    def _doc_thanh_vat_pham(self, a, now, v):
        """thanh vật phẩm (1 s / lần); phát hiện hết Kim"""
        if self.kim_cho is not None and now - self.kim_cho[0] >= 0.7:   # nhin7: kiểm HUD ô 4 sau khi bấm Kim: có giảm không
            tk, so0 = self.kim_cho; self.kim_cho = None
            self.thanh = thanh_vat_pham(a); self.t_thanh = now
            k = self.thanh.get("kim")
            if k is not None and so0 is not None:
                so1 = k[2] if k[1] else 0
                if so1 is not None and so1 < so0: v.dong.append(f"{now:.2f} kim_tieu {so0}->{so1}"); v.log.append(f"Kim đã tiêu (ô 4 x{so0} -> x{so1}) ({now:.1f}s)")
                elif so1 is not None: v.dong.append(f"{now:.2f} kim_khong_tieu x{so1}"); v.log.append(f"Kim KHÔNG tiêu (ô 4 vẫn x{so1}) ({now:.1f}s)")
            self.t_thanh = -9   # đọc lại ngay khung sau để bắt "hết Kim" (x0)
        if now - self.t_thanh > 1.0:
            self.thanh = thanh_vat_pham(a); self.t_thanh = now; self.n_thanh += 1; self.thanh_tung |= set(self.thanh)
            if not self.het_kim and "kim" in self.thanh and not self.thanh["kim"][1]:
                self.het_kim = True; v.log.append(f"hết Kim (ô {self.thanh['kim'][0]} x0) -> né chặt: cách máy >= 4, tránh hốc 1 lối ({now:.1f}s)")
                v.dong.append(f"{now:.2f} het_kim")

    def _dat_nen(self, a, o):
        """nền Radar của ô o := ảnh hiện tại"""
        c, r = o
        self.nen[40 * r:40 * r + 40, 40 * c:40 * c + 40] = a[70 + 40 * r:110 + 40 * r, 20 + 40 * c:60 + 40 * c].astype(np.int16).mean(-1)
        if self.nen_c is not None: self.nen_c[40 * r:40 * r + 40, 40 * c:40 * c + 40] = a[70 + 40 * r:110 + 40 * r, 20 + 40 * c:60 + 40 * c, 2].astype(np.int16) - a[70 + 40 * r:110 + 40 * r, 20 + 40 * c:60 + 40 * c, 1]

    def _nen_san(self, a, now, p, ban):
        """17/12 chiều RADAR_NEN_SAN (5b): ô BanHoc (map không có bố cục: xk6; tc15 DiaHinh không dùng: phát lại độ chính xác làn 0,86 -> 0,83) vừa học là SÀN (thùng vỡ): nền Radar ô đó (chụp lúc còn thùng) lỗi thời -> sàn
        sáng hơn nền = làn GIẢ (xk6). Cập nhật nền ô ngay khi không có người quanh ô và ô không nằm trong tầm (14) của bóng đã biết / vừa nổ
        (ô đó có thể đang có làn thật); chờ tối đa 60 s; ô học trước khi có nền (< 3,4 s) bỏ"""
        cho = self.nen_san; gan = set()
        for q in list(cac_mu(a)) + [p] + list(ke_dich(a, p)): gan |= _o_quanh(q)
        vb = set()
        for b in ban.thay: vb |= set(ban.vung(b))   # bóng đang đếm giờ (bóng đã nổ không còn làn Radar; nước bị lan_radar loại theo màu)
        for o, t0 in list(cho.items()):
            if now - t0 > 60.0 or t0 < 3.4: del cho[o]; continue   # học trước khi có nền (0–3,3 s): nền đã là sàn
            if o in gan or o in vb: continue
            self._dat_nen(a, o); del cho[o]; self.nen_san_dem = getattr(self, "nen_san_dem", 0) + 1

    def _nen_dong(self, a, now, lr, p, ban, v):
        """nhin5: giữ nền Radar đúng. (1) ô chưa biết nền (người đứng lúc lấy nền): che làn, người rời + Radar tắt thì lấy nền ảnh hiện tại.
        (2) ô có làn liên tục > NEN_LAN_GIA s mà hàng / cột không có bóng thật = làn giả (nền sai): lấy nền ảnh hiện tại. lr sửa tại chỗ"""
        rd = self.radar; gan = None
        def nguoi():
            g = set()
            for q in list(cac_mu(a)) + [p] + list(ke_dich(a, p)): g |= _o_quanh(q)
            return g
        for o in self.nen_ngo: lr[o[1], o[0]] = False
        if self.nen_ngo and lr.sum() < 3 and now - rd["co"] > 1.0:
            gan = nguoi()
            for o in [o for o in self.nen_ngo if o not in gan]: self._dat_nen(a, o); self.nen_ngo.discard(o)
        t0 = self.lan_t0
        hien = NEN_KHONG_RADAR and rd["lan"] > 0 and now - rd["bam"] < 30.0   # nhin7: overlay Radar đang hiện (30 s sau lần bấm): ảnh hiện tại có làn thật, không được lấy làm nền
        for r, c in zip(*np.nonzero(lr)): t0.setdefault((int(c), int(r)), now)
        if RADAR_GIA_CHAT:   # nhin6: nhấp nháy quanh ngưỡng (thân / tóc sáng hơn nền) không reset đồng hồ: chỉ reset khi ô tắt > 1 s (HLM36 20:12 114–121 s)
            tat = self.lan_tat
            for o in list(t0):
                if lr[o[1], o[0]]: tat.pop(o, None)
                else:
                    tat.setdefault(o, now)
                    if now - tat[o] > 1.0: del t0[o]; del tat[o]
        else:
            for o in [o for o in t0 if not lr[o[1], o[0]]]: del t0[o]
        for o in [o for o, tt in t0.items() if now - tt > NEN_LAN_GIA]:
            if any(b[0] == o[0] or b[1] == o[1] for b in ban.thay): continue   # hàng / cột có bóng thật: làn thật
            if hien and not (now - self.mat_thung.get(o, -99) < 10.0): continue   # nhin7: chỉ ô vừa mất thùng mới được cập nhật nền khi Radar hiện (181 lần ghi đè 20:56 BLUEE -> mù Radar)
            if gan is None: gan = nguoi()
            if o in gan and not (RADAR_GIA_CHAT and o in self.than_hien): continue   # nhin6: ô thân mình không được miễn (phantom do chính người gây ra)
            self._dat_nen(a, o); lr[o[1], o[0]] = False; del t0[o]
            v.log.append(f"nền làn giả ô {o}: liên tục > {NEN_LAN_GIA:.1f} s, cập nhật nền ({now:.1f}s)")

    def _bo_lan_co_lap(self, lr, ban):
        """nhin6: làn Radar thật dài >= 2 ô (hoặc có bóng cùng hàng / cột). Ô làn cô lập (không ô làn kề, hàng / cột không có bóng thật
        hay bóng vừa nổ) = giả (thân / tóc nhân vật sáng hơn nền): bỏ ngay khỏi lr"""
        bong = list(ban.thay) + list(ban.no_roi)
        src = lr.copy()
        for r, c in [(int(r), int(c)) for r, c in zip(*np.nonzero(src))]:
            if any(0 <= c + dc < COT and 0 <= r + dr < HANG and src[r + dr, c + dc] for dc, dr in HUONG): continue
            if any(b[0] == c or b[1] == r for b in bong): continue
            lr[r, c] = False

    def _o_nguoi(self, a, p):
        """RADAR_VAN: ô có hình người (chân ±0,3 cột + ô trên đầu) của mình / mũ đỏ / máy (hình nhân vật có vân giống làn)"""
        ra = set()
        if self.nen is None: return ra
        for q in ([p] if p is not None else []) + list(cac_mu(a)) + [(d[0] + 0.5, d[1] + 0.5) for d in ke_dich(a, p)]:
            for dx in (-0.3, 0.3):
                for dy in (0, -1): ra.add((int(q[0] + dx), int(q[1] + dy)))
        return ra

    def _radar(self, a, now, v, ban, p):
        """làn Radar khung này (gộp 3 khung) + quyết định bấm Radar (lần đầu sau 3,3 s, rồi 30 s / lần, tối đa 6). Trả mảng lr"""
        if now >= 3.3 and self.nen is None and len(self.nen_ds) >= 5:
            self.nen = np.median(np.stack(self.nen_ds), axis=0)
            if (RADAR_MAU or RADAR_VAN) and self.nen_c_ds: self.nen_c = np.median(np.stack(self.nen_c_ds), axis=0)
        if RADAR_NEN_SAN and self.nen is not None and getattr(self, "nen_san", None): self._nen_san(a, now, p, ban)   # (5b) trước lan_radar: ô thùng vừa vỡ lấy nền mới
        lr1 = lan_radar_van(a, self.nen, self.nen_c, RADAR_MAU, lambda: self._o_nguoi(a, p)) if RADAR_VAN else (lan_radar(a, self.nen, self.nen_c) if RADAR_MAU else lan_radar(a, self.nen))
        if NEN_RADAR_DONG and self.nen is not None: self._nen_dong(a, now, lr1, p, ban, v)
        if RADAR_GIA_CHAT and self.nen is not None: self._bo_lan_co_lap(lr1, ban)
        self.lr_ds = (self.lr_ds + [lr1])[-3:]; lr = np.logical_or.reduce(self.lr_ds)
        rd = self.radar
        if lr.sum() >= 3: rd["co"] = now
        if (lr[:, :-1] & lr[:, 1:]).any() or (lr[:-1, :] & lr[1:, :]).any(): rd["co2"] = now   # nhin7: làn chắc = >= 2 ô liền (làn giả lẻ không tính)
        sau_dk = not (HOP_BEN and self.t_dk is not None and now - self.t_dk < HOP_DAU)   # nhin7: HOP_DAU s đầu sau t_dk chưa bấm Radar: để _cap_nhat_hop dựng hộp trước
        if (self.nen is not None and rd["lan"] == 0 and sau_dk or now - rd["bam"] > 30.0 and rd["lan"] > 0 or
           (rd["lan"] == 1 and rd["co"] < 0 and now - rd["bam"] > 5.0 and ban.thay and not rd["thu"])) and \
           not (KHIEN_THAT and (self.da_nhot or now - self.t_bb_cao < 0.5)):   # nhin6: đang nhốt (bb > 0,3): bấm Radar vô ích (20:12 123,6 s), để lần sau
            if rd["lan"] == 1 and rd["co"] < 0 and now - rd["bam"] <= 30.0: rd["thu"] = 1
            k = self.phim_mon("radar", RADAR)
            if rd["lan"] < 6 and k is not None:
                v.bam.append((k, 0.06)); rd["bam"] = now; rd["lan"] += 1; v.log.append(f"bấm Radar lần {rd['lan']} ({now:.1f}s)")
            else: rd["bam"] = now
        ban.radar_bam = rd["bam"]   # RADAR_GIO: làn hiện sau lúc bấm = bóng mới đặt (giờ nổ theo lúc hiện)
        return lr

    def _o_dung(self, p, doan):
        """vị trí: ô chọn đường (hysteresis) + các ô thân phủ (đánh giá nguy hiểm). Trả (toi, than)"""
        toi = (int(p[0]), int(p[1])); tc = self.toi_cu
        if tc is not None and abs(p[0] - (tc[0] + 0.5)) <= 0.62 and abs(p[1] - (tc[1] + 0.5)) <= 0.62: toi = tc
        if TOI_ML_CAM and tc is not None and tc[1] < 2 and p[1] >= 2.0 and not doan: toi = (int(p[0]), int(p[1]))   # nhin6: toi cũ ở vùng cấm (hàng < 2) thì theo p (HLM36 114–121 s)
        self.toi_cu = toi
        than = {(int(p[0] + dx), int(p[1] + dy)) for dx in (-0.3, 0.3) for dy in (-0.3, 0.3)} if not doan else {toi}
        than = {o for o in than if 0 <= o[0] < COT and 0 <= o[1] < HANG}
        return toi, than

    def _than_du(self, p, than, doan):
        """nhin7: các ô thân mình phủ + các ô phủ ở vị trí dự báo p + v·QUAN_T (v từ p_lich 0,5 s gần nhất; dịch tối đa 0,8 ô; chỉ ô đi được: không tường / hộp)"""
        ps = self.p_lich
        if doan or len(ps) < 2 or ps[-1][1] != p: return than
        t0, q0 = ps[0]; t1, q1 = ps[-1]
        if t1 - t0 < 0.1: return than
        dx, dy = (q1[0] - q0[0]) / (t1 - t0) * QUAN_T, (q1[1] - q0[1]) / (t1 - t0) * QUAN_T
        n = (dx * dx + dy * dy) ** 0.5
        if n < 0.15: return than
        if n > 0.8: dx, dy = dx * 0.8 / n, dy * 0.8 / n
        ban = self.ban
        ra = set(than)
        for k in (0.5, 1.0):   # dọc đường tới vị trí dự báo
            for ex in (-0.3, 0.3):
                for ey in (-0.3, 0.3):
                    o = (int(p[0] + dx * k + ex), int(p[1] + dy * k + ey))
                    if 0 <= o[0] < COT and 0 <= o[1] < HANG and o not in ban.tuong_di and o not in ban.hop: ra.add(o)
        return ra

    def _cap_nhat_hop(self, a, now, p, mu, than, doan=False):
        """khối / hộp (1 s / lần ở Dark Hero, 0,4 s / lần ở map lạ; 1B: có địa hình thì cập nhật MỖI khung từ bố cục gốc)"""
        ban = self.ban
        if self.dia is not None:
            nguoi = [p] + mu + [(d[0] + 0.5, d[1] + 0.5) for d in (ke_dich(self.a_ke, p) if DICH_BO_TEN_MINH else ke_dich(self.a_ke))]
            self.nguoi_o = {(int(q[0]), int(q[1])) for q in nguoi[1:]}   # ô bạn / máy đứng: vật cản tạm thật (được học chặn)
            radar_hien = now - self.radar["co2"] < 1.0                    # làn Radar >= 2 ô liền vừa thấy
            if self.dung_ban_hoc:   # BanHoc: thêm ô nước (học ô cứng), và ô cứng thành tường chặn tia + chặn đi
                hop_moi = self.dia.cap_nhat(a, now, nguoi, radar_hien, chac_san=set(ban.thay) | set(self.nuoc_nho), p=None if doan else p, nuoc=set(self.nuoc_nho))
                ban.tuong_chan = self.dia.tru(); ban.tuong_di = set(ban.tuong_chan)
            else: hop_moi = self.dia.cap_nhat(a, now, nguoi, radar_hien, chac_san=set(ban.thay) | set(self.nuoc_nho), p=None if (doan and DAY_THUNG) else p)   # DAY_THUNG: vị trí ĐOÁN (hàng 0–1 mất mũi tên) không được biến ô thùng thành sàn (hốc hàng 0: (9,1))
            for tt, o, loai, ly in self.dia.nhat_ky[self.nk_da:]:
                if loai == "san": self.mat_thung[o] = now                 # nền Radar ô đó lỗi thời (như khoi_nho giảm)
                if loai == "san" and RADAR_NEN_SAN and self.dung_ban_hoc: self.nen_san[o] = now   # (5b) chờ cập nhật nền Radar (_nen_san)
            self.nk_da = len(self.dia.nhat_ky)
            ban.hop = (hop_moi - ban.tuong_chan) - than
            self.t_hop = now
            return
        if now - self.t_hop > (1.0 if self.la_dh else 0.4):
            if self.la_dh: ban.hop = hop(a)
            elif now > 1.0:
                k = khoi(a)
                nguoi = [p] + mu + [(d[0] + 0.5, d[1] + 0.5) for d in (ke_dich(self.a_ke, p) if DICH_BO_TEN_MINH else ke_dich(self.a_ke))]
                radar_hien = HOP_KHI_RADAR and (now - self.radar["co"] < 1.0)   # nhin5: Radar làm sàn có sọc -> khoi() báo hộp giả: chỉ cho xoá
                chi_o_lan = False
                if HOP_BEN and radar_hien:   # nhin7 (BLUEE 20:56: hop = 0 cả trận): HOP_DAU s đầu sau t_dk dựng tự do; sau đó chỉ làn >= 2 ô liền mới là Radar hiện, và chỉ chặn THÊM hộp ở ô có làn
                    if self.t_dk is not None and now - self.t_dk < HOP_DAU: radar_hien = False
                    elif now - self.radar["co2"] >= 1.0: radar_hien = False
                    else: radar_hien = False; chi_o_lan = True
                moi = set()
                for r in range(HANG):
                    for c in range(COT):
                        if any(abs(c + 0.5 - q[0]) < 1.3 and -1.6 < (r + 0.5) - q[1] < 1.3 for q in nguoi):   # người đè đáy ô: giữ cũ
                            if (c, r) in self.khoi_nho: moi.add((c, r))
                        elif k[r, c] and (not radar_hien or (c, r) in self.khoi_nho) and not (chi_o_lan and (c, r) in ban.radar and (c, r) not in self.khoi_nho): moi.add((c, r))
                for o in self.khoi_nho - moi: self.mat_thung[o] = now
                self.khoi_nho = moi
                ban.hop = (moi - ban.tuong_chan) - than   # ô mình đứng không phải khối (đáy bị chân che)
            self.t_hop = now

    def _bi_nhot(self, a, now, v, p, toi):
        """bị nhốt -> Kim. Trả bb (độ bong bóng nhốt quanh chân), hoặc None nếu vừa bấm Kim (khung này kết thúc)"""
        ban = self.ban
        bb = bong_bong_xy(a, 20 + 40 * p[0], 70 + 40 * p[1])   # nhốt ~0,41; thường 0,13–0,19; bọt mờ dần 0,13–0,17
        if bb > 0.30: self.t_bb_cao = now
        nhot_nay = (bb > 0.30 or (bb > 0.12 and now - self.t_bb_cao < 0.5)) and now > 2.5
        if nhot_nay and self.nhot == 0: self.t_nhot_dau = now
        self.nhot = self.nhot + 1 if nhot_nay else 0
        if nhot_nay and not self.da_nhot:   # vừa bị nhốt: có phải bóng của mình?
            for o, td in self.bong_minh.items():
                if -0.4 <= now - (td + 3.0) <= 1.0 and toi in ban.vung(o, self.tam_minh + 1):
                    self.dem["tu"] += 1; v.dong.append(f"{now:.2f} tu_nhot {list(o)}"); v.log.append(f"bị nhốt bởi bóng của mình {o} ({now:.1f}s)")
                    break
        self.da_nhot = nhot_nay
        ben = not NHOT_KHONG_KHIEN or now - self.t_nhot_dau >= NHOT_BEN   # nhin7: vòng khiên "S" chỉ ~0,3 s: nhốt phải liên tục >= NHOT_BEN s mới bấm Kim
        if self.nhot >= 2 and ben and now - self.t_kim > 1.5:
            k = self.phim_mon("kim", KIM)
            if k is not None and not self.het_kim:
                v.png = True; v.bam.append((k, 0.06)); self.t_kim = now; self.nhot = 0
                if NHOT_KHONG_KHIEN: self.kim_cho = (now, (self.thanh.get("kim") or (0, True, None))[2])
                v.log.append(f"bị nhốt -> Kim ({now:.1f}s)"); v.dong.append(f"{now:.2f} kim"); return None
            elif now - self.t_kim > 3.0:
                self.t_kim = now; v.log.append(f"bị nhốt, hết Kim -> không bấm ({now:.1f}s)"); v.dong.append(f"{now:.2f} nhot_het_kim")
        return bb

    def _cap_nhat_ban(self, a, now, p, toi, than, mu, bb, lr):
        """nhìn bóng / nước / máy rồi cập nhật mô hình nguy hiểm (Ban). Trả (bong, dh, nuoc, nuoc_nay)"""
        ban = self.ban
        bong, nuoc0 = bong_va_nuoc(a, toi, bo_toi=bb > 0.30, p=p)
        dh = [d for d in ke_dich(self.a_ke, p) if abs(d[0] - toi[0]) + abs(d[1] - toi[1]) > 1]   # bỏ đồ đỏ của chính mình
        nuoc_nay = keo_dai_tia(nuoc0, mu + list(ke_dich(self.a_ke)) + [p], ban.tuong_chan | ban.hop)
        for o in nuoc_nay: self.nuoc_nho[o] = now
        self.nuoc_nho = {o: tt for o, tt in self.nuoc_nho.items() if now - tt < NUOC_LAU_NAO}
        nuoc = set(self.nuoc_nho) | nuoc_nay
        if BONG_DOI: ban.che_nguoi = self._che_nguoi(p, mu)   # đợt 2b bước 2: ô có thể che khuất bóng (người / mũ) -> Ban.cap_nhat giữ bóng "ma" tới giờ nổ
        ban.cap_nhat(bong, now, nuoc, nuoc0)
        for o in list(self.bong_minh):   # bóng mình: giữ trong đồng hồ tới lúc nổ
            if now - self.bong_minh[o] > 3.6: self.bong_minh.pop(o)
        ban.che_than = set(than); ban.che_o = {(toi[0] + dc, toi[1] + dr) for dc, dr in HUONG}
        ban.cap_radar({(int(c), int(r)) for r, c in zip(*np.nonzero(lr))}, now)
        ban.hoc = {o: th for o, th in ban.hoc.items() if now - th < 3.0}
        ban.vinh = self.chan_vinh | self.ks.nho.o_cam() if (SOI_SOM and self.ks is not None) else self.chan_vinh   # 1C: món LẠ (thú cưỡi, đĩa bay…) cấm đi / nhặt như ô chặn vĩnh viễn
        for o in list(self.chan_vinh):
            if o in nuoc: self.chan_vinh.discard(o); self.hoc_dem.pop(o, None)
            else: ban.hoc[o] = now
        if self.chan_cung:   # chặn tạm (_bi_chan): hết hạn / thân đang ở trong ô đó thì bỏ; còn thì như ô chặn vĩnh viễn (cả khi bo_hoc)
            kin = CHAN_CUNG_KIN and all(((toi[0] + dc, toi[1] + dr) in self.chan_cung) or not (0 <= toi[0] + dc < COT and 0 <= toi[1] + dr < HANG) for dc, dr in HUONG)   # cả 4 ô kề đều chặn tạm (kín hẳn): chặn ngắn, máy phá thùng thì thử lại sớm
            self.chan_cung = {o: h for o, h in self.chan_cung.items() if h > now and o not in than and not (kin and now - self.chan_cung_t0.get(o, now) > CHAN_CUNG_S)}
            ban.vinh = set(ban.vinh) | set(self.chan_cung)
        return bong, dh, nuoc, nuoc_nay

    def _che_nguoi(self, p, mu):
        """đợt 2b BONG_DOI: các ô mà người (mình, bạn / mũ đỏ, máy) có thể che khuất 1 quả bóng: ±BONG_DOI_RONG cột quanh chân và [-1, +1] hàng (mũ / thân cao hơn 1 ô)"""
        ra = set()
        for q in [p] + list(mu) + [(d[0] + 0.5, d[1] + 0.5) for d in ke_dich(self.a_ke, p)]:
            c, r = int(q[0]), int(q[1])
            for dc in range(-BONG_DOI_RONG, BONG_DOI_RONG + 1):
                for dr in (-1, 0, 1):
                    if 0 <= c + dc < COT and 0 <= r + dr < HANG: ra.add((c + dc, r + dr))
        return ra

    def yen_cho(self, now, toi):
        """CANH_CUA chỉ xét khi không đang đặt bóng dở (chờ đứng yên để đặt) và không có việc nhặt đồ ngay dưới chân"""
        return self.t_cho_dat is None

    def _dat_cho(self, now, toi, dh, nuoc, v):
        """đợt 2b bước 5 (CANH_CUA, nao/cho_vang.py): máy cách <= CANH_KC bước sàn mà chỗ đang đứng chật (V thấp) thì dạt tới ô vắng hơn >= CANH_CHENH điểm (<= CANH_XA bước, xa máy hơn). Trả (đường, "dat_cho") hoặc None"""
        ban = self.ban; te = ban.te_cuoi; cay = dict(ban.cay)
        m = self.cho_muc
        if m is not None:
            o, tc = m
            if toi == o: self.cho_muc = None; self.cho_t = now
            elif now - tc > CANH_GIU_S or o not in cay or o in te or o in nuoc: self.cho_muc = None; self.cho_t = now
            else:
                d = ban.duong_toi(o)
                if d: self.muc = ("dat_cho", o, tc); return d, "dat_cho"
                self.cho_muc = None
        if now - self.cho_t < CANH_NGHI or not dh: return None
        r = cho_vang.chon(ban, toi, now, dh, cay, te, nuoc, CANH_KC, CANH_XA, CANH_CHENH, 0 if ban.hang_mo else 2)
        if r is None: return None
        o, vo, v0, k, d0, p0, pv = r
        d = ban.duong_toi(o)
        if not d: return None
        self.cho_muc = (o, now); self.muc = ("dat_cho", o, now)
        self.cho_ghi = {"o": list(o), "v": vo, "v0": v0, "buoc": k, "may": d0, "p0": p0, "pv": pv}
        v.dong.append(f"{now:.2f} dat_cho " + dumps_an(self.cho_ghi)); v.log.append(f"máy cách {d0} bước, chỗ đứng {toi} V {v0:.0f} -> dạt tới {o} V {vo:.0f} ({k} bước) ({now:.1f}s)")
        return d, "dat_cho"

    def _tim_duong_ne(self, now, toi, than, dh, nuoc, nuoc_nay):
        """BFS tìm ô an toàn, có 3 lần thử lại nới dần (nuoc_nay / bo_chat / bo_hoc). Trả (duong, te, lan2, xuyen, viec, xa).
        NE_BIEN_BAC: không có đường an toàn với BIEN_NO thì thử biên nhỏ dần (NE_BAC) và lấy đường có biên LỚN NHẤT thay vì báo kẹt / chạy tới ô nổ muộn nhất"""
        ban = self.ban
        xa, chat = (4, True) if self.het_kim else (3, False)
        dh_ne, xa_ne, chat_ne = dh, xa, chat
        if GOC_MAY:   # tu13: máy không phải thứ để né (NGUOI_DUNG_CHOT 38): bỏ luật cách máy khi né; máy gần = ô vật cản (không đi xuyên)
            dh_ne, xa_ne, chat_ne = None, 0, False
            ban.may = {tuple(d) for d in dh if 1 <= abs(d[0] - toi[0]) + abs(d[1] - toi[1]) <= GOC_MAY_KC}   # GOC_MAY_KC=0: máy không là vật cản
        else: ban.may = set()
        def chuoi(bien=None, chi=False):
            duong, te = ban.tim_cho(toi, now, dh_ne, nuoc, self.dich_truoc, than, xa_ne, chat_ne, bien, chi)
            lan2 = ""
            if duong is None and nuoc != nuoc_nay:   # nước nhớ chặn lối: thử lại chỉ với nước thấy ở khung này
                duong, te = ban.tim_cho(toi, now, dh_ne, nuoc_nay, self.dich_truoc, than, xa_ne, chat_ne, bien, chi); lan2 = "nuoc_nay"
            if duong is None and chat_ne:
                duong, te = ban.tim_cho(toi, now, dh_ne, nuoc_nay, self.dich_truoc, than, 3, False, bien, chi); lan2 = "bo_chat"
            if duong is None and ban.hoc:
                ban.bo_hoc = True; duong, te = ban.tim_cho(toi, now, dh_ne, nuoc_nay, self.dich_truoc, than, 3 if not GOC_MAY else 0, False, bien, chi); ban.bo_hoc = False; lan2 = "bo_hoc"
            return duong, te, lan2
        duong, te, lan2 = chuoi()
        if NE_BIEN_BAC and te is not None and (duong is None or ban.ly_cuoi == "chay_dai"):   # thân ĐANG trong tia (te != None) mà không có ô an toàn với biên BIEN_NO (kẹt, hoặc chỉ có "chạy tới ô nổ muộn nhất"): thử biên nhỏ dần (thân đang an toàn mà chỉ vì máy gần thì KHÔNG liều băng qua tia)
            for b in NE_BAC:
                d2, te2, l2 = chuoi(b, True)
                if d2 is not None: duong, te, lan2 = d2, te2, f"bac{b:g}" + (f"+{l2}" if l2 else ""); break
        if duong is None and KET_THOAT:   # nhin6: vẫn bó tay mà sắp nổ (te < 1 s): BFS lại biên nhỏ, không cấm ô cam, ô ngoài trục tia (BLUEE chết 119–124 s)
            d2, te2 = ban.tim_thoat(toi, now, dh_ne, nuoc_nay, than)
            if d2: duong, te, lan2 = d2, te2, "thoat"
        xuyen = list(ban.xuyen_cuoi)
        self.dich_truoc = duong[-1] if duong else None
        viec = "ne" if duong else ("ket" if duong is None else "yen")
        return duong, te, lan2, xuyen, viec, xa

    def _khien(self, now, v, bb, duong, te):
        """gấp (nổ < 0,45 s, không kịp chạy): bấm khiên theo thứ tự Khiên Plus ×3 -> Khiên ×2 -> Khiên đội"""
        ban = self.ban
        gap_ = te is not None and -0.05 <= te - now < 0.45 and (duong is None or len(duong) * ban.buoc > te - now + (0.15 if KHIEN_THAT else 0.0))   # nhin6: +0,15 (đang thoát thì để dành khiên cho kẹt thật)
        if gap_ and bb <= 0.30 and now - self.t_khien > 3.0 and not DUNG_KHIEN:   # khiên tắt (người dùng): chỉ ghi lại, không bấm
            self.t_khien = now; v.png = True
            v.log.append(f"lẽ ra khiên ({now:.1f}s, nổ sau {te - now:.2f}s) – khiên đang tắt"); v.dong.append(f"{now:.2f} le_ra_khien")
            return
        if gap_ and bb <= 0.30 and now - self.t_khien > 3.0:   # đang bị nhốt: game không cho dùng khiên
            for i, (ten_k, k0) in enumerate(self.khien_mac_dinh):
                k = self.phim_mon(ten_k, k0)
                if k is None: continue
                self.khien_mac_dinh.pop(i); v.bam.append((k, 0.06)); self.t_khien = now
                v.png = True; v.log.append(f"khiên {k} ({now:.1f}s, nổ sau {te - now:.2f}s)"); v.dong.append(f"{now:.2f} khien {k}")
                break

    def _day(self, a, now, doan, an, v):
        """ĐẨY THÙNG (nao/day_thung.py): trả Day (đang đẩy / đi tới ô đẩy) hoặc None. Dòng ghi / log của lần đẩy nối vào v; self.day_ghi vào JSON khung"""
        self.day_ghi = None
        if self.day is None: return None
        try:
            r = self.day.buoc(self, a, now, doan, an)
            dong, log = self.day.lay_dong()
        except Exception as e:   # chỉ phần phụ: lỗi thì tắt, não chạy như cũ
            v.log.append(f"đẩy thùng lỗi {e!r} -> tắt ({now:.1f}s)"); self.day = None; return None
        v.dong += dong; v.log += log
        if r is not None:
            v.dong += r.dong; v.log += r.log; self.day_ghi = r.ghi
            v.png = v.png or (r.ghi or {}).get("pha") == "giu"   # ảnh PNG lúc giữ phím đẩy: đo thùng dịch
        return r

    def _kinh_soi_luc_yen(self, a, now, v, p):
        """đang yên: dùng Kính soi (mở bảng V). True = bảng đang mở, khung này kết thúc"""
        if SOI_CUM and SOI_SOM and self.ks is not None and self.ks.tt == "cho" and self.t_dk is not None and now - self.t_dk < SOI_CUM_T and self.dia is not None:
            o0 = (int(p[0]), int(p[1])); kh = self.dia.thung()   # SOI_CUM: vùng soi chỉ 5x5 -> đợi tới chỗ có nhiều khối quanh người mới soi (farm tiếp trong lúc đó)
            if sum(1 for dc in range(-SOI_R, SOI_R + 1) for dr in range(-SOI_R, SOI_R + 1) if (o0[0] + dc, o0[1] + dr) in kh) < SOI_CUM_N: return False
        nen_xong = not SOI_SOM or now >= 3.3 or len(self.nen_ds) >= 15   # 1C: Kính từ giây 0, nhưng đợi thu đủ 15 khung nền Radar (~1 s) để bảng V / hình món không lọt vào nền
        if self.ks is not None and self.t_dk is not None and self.ks.duoc_dung(now, self.t_dk, self.yen) and nen_xong:
            ph, ghi = self.ks.buoc(a, now, True)
            if ph or ghi:
                v.bam += ph; v.png = True
                if ghi: v.log.append(ghi); v.dong.append(f"{now:.2f} kinh_soi {self.ks.tt}")
                if self.ks.dang_mo():
                    v.dong.append(dumps_an({"t": round(now, 2), "toi": [round(p[0], 2), round(p[1], 2)], "duong": [], "te": None,
                                              "v": PHIEN_BAN, "ks": self.ks.tt, "viec": "kinh_soi"}))
                    return True
        return False

    def _huong_di(self, duong, p, toi, doan, nuoc, now):
        """phím mũi tên giữ: bước đầu của đường, căn hàng / cột vào tâm ô (có hysteresis). None = thả phím"""
        ban = self.ban
        huong = None
        if duong:
            n = duong[0]; dc, dr = n[0] - toi[0], n[1] - toi[1]
            lech_x, lech_y = p[0] - (toi[0] + 0.5), p[1] - (toi[1] + 0.5)
            if (dc, dr) == (0, 0):   # nhích vào tâm ô (thân lấn sang ô nguy hiểm) hoặc chờ
                if len(duong) == 1 and max(abs(lech_x), abs(lech_y)) > 0.15:
                    huong = (PHAI if lech_x < 0 else TRAI) if abs(lech_x) >= abs(lech_y) else (XUONG if lech_y < 0 else LEN)
            else:
                huong = HUONG[(dc, dr)]
                if not doan:   # căn hàng / cột vào tâm ô; có hysteresis
                    if dc: truc, l, hc, nb = 1, lech_y, (XUONG if lech_y < 0 else LEN), (toi[0], toi[1] + (1 if lech_y < 0 else -1))
                    else: truc, l, hc, nb = 0, lech_x, (PHAI if lech_x < 0 else TRAI), (toi[0] + (1 if lech_x < 0 else -1), toi[1])
                    cd = self.canh if self.canh and self.canh[0] == truc else None
                    if cd:
                        if (1 if l > 0 else -1) != cd[1] or abs(l) < 0.12: cd = None; self.t_canh_xong = now
                    elif abs(l) > 0.3 and now - self.t_canh_xong > 0.5: cd = (truc, 1 if l > 0 else -1)
                    if cd and (nb in nuoc or ban.te_cuoi.get(nb, 9e9) - now < 1.5): cd = None
                    if cd: huong = hc
                    self.canh = cd
        if QUAN_TINH and self.di_o is None:   # nhin7 (1D: PHANH_SOM bật thì di_o phanh thay): đổi hướng NGƯỢC so với khung trước (<= 0,3 s): nhả phím 1 khung rồi mới giữ hướng mới (phím cũ còn đẩy nhân vật)
            hc_ = self.huong_cu
            urg = any(ban.te_cuoi.get(o, 9e9) - now < 0.6 for o in self.than_hien)   # đang sắp nổ: không mất 1 khung
            if huong is not None and hc_ is not None and not urg and now - hc_[1] <= 0.3 and {huong, hc_[0]} in ({LEN, XUONG}, {TRAI, PHAI}):
                self.huong_cu = None; return None
            self.huong_cu = (huong, now) if huong is not None else None
        return huong

    def _hoc_vat_can(self, duong, huong, p, toi, doan, now, v):
        """học vật cản (1B: có địa hình thì chỉ giữ ô DiaHinh.cho_hoc_chan: không học khi đang bị nhốt, không học ô đã chắc là sàn)"""
        if self.dia is None: return self._hoc_goc(duong, huong, p, toi, doan, now, v)
        ban = self.ban
        truoc = dict(ban.hoc); dem = dict(self.hoc_dem); vinh = set(self.chan_vinh)
        self._hoc_goc(duong, huong, p, toi, doan, now, v)
        nhot = self.da_nhot or now - self.t_bb_cao < 1.0
        for o in [o for o in ban.hoc if ban.hoc[o] == now and truoc.get(o) != now]:
            if not self.dia.cho_hoc_chan(o, nhot=nhot, co_vat=o in ban.thay or o in self.nguoi_o or o in self.nuoc_nho):
                if o in truoc: ban.hoc[o] = truoc[o]
                else: del ban.hoc[o]
                self.hoc_dem[o] = dem.get(o, 0)
                if o not in vinh: self.chan_vinh.discard(o)
                if len(self.hoc_bo) < 200: self.hoc_bo.append((round(now, 2), o, "nhot" if nhot else "san"))
                v.dong[:] = [x for x in v.dong if not (isinstance(x, str) and x.startswith(f"{now:.2f} chan"))]
                v.log.append(f"bỏ học chặn {o}: {'đang nhốt' if nhot else 'ô là sàn'} ({now:.1f}s)")

    def _bi_chan(self, duong, huong, p, toi, doan, now, v, gap, ne_gap=False):
        """16/12/2026 (HLM36 015552: 50 s giữ phím trái húc thùng X (3,7) vì DiaHinh tưởng là sàn, _hoc_goc bị DiaHinh bác + bị reset mỗi khi phanh thả phím):
        ý định đi vào CÙNG ô kế n (duong[0], mọi việc: toi_dat / ne / nhat / tuan / ...) >= CHAN_CUNG_T s (gap = đang né: 0,3 s) mà phím hướng n được giữ >= 1/3 số khung
        (và >= 0,25 s) vẫn tiến < CHAN_CUNG_TIEN ô -> n chặn tạm CHAN_CUNG_S s (lần n: n x, tối đa 40 s), BFS loại ngay (ban.vinh). Bất kể nền ảnh nói sàn.
        Không xét: vị trí đoán, đang nhốt, đang đẩy thùng (duong rỗng), khung mất ý định > 0,4 s (reset)."""
        if not CHAN_CUNG: return
        st = self.bc
        n = duong[0] if duong else None
        if n is None or doan or self.da_nhot or n == toi or abs(n[0] - toi[0]) + abs(n[1] - toi[1]) != 1: return   # (khung mất ý định > 0,4 s thì lần sau tự đo lại)
        hd = (n[0] - toi[0], n[1] - toi[1])
        if st is None or st["n"] != n or st["toi"] != toi or now - st["tl"] > 0.4:
            self.bc = {"n": n, "toi": toi, "p0": p, "t0": now, "tl": now, "giu": 0.0}; return
        if huong == HUONG[hd]: st["giu"] += min(now - st["tl"], 0.25)
        st["tl"] = now
        tien = (p[0] - st["p0"][0]) * hd[0] + (p[1] - st["p0"][1]) * hd[1]
        el = now - st["t0"]; T = NE_KET_PHIM_S if ne_gap else CHAN_CUNG_T   # NE_GIU_PHIM: đang né mà giữ phím không nhích thì đổi ô sớm (NE_KET_PHIM_S, p95 trễ khởi động 0,36 s); đang né cũng KHÔNG nhanh hơn: thân khởi động từ đứng yên mất ~0,2–0,4 s (đo trên lô 01:xx: 0,3 s báo nhầm 104/298 lần)
        if tien >= CHAN_CUNG_TIEN * 2.5: self.bc = {"n": n, "toi": toi, "p0": p, "t0": now, "tl": now, "giu": 0.0}; return   # đang tiến: đo lại từ đây
        if el < T: return
        if tien >= CHAN_CUNG_TIEN or st["giu"] < (min(CHAN_CUNG_GIU, 0.7 * T) if ne_gap else CHAN_CUNG_GIU) or st["giu"] < el * 0.4:
            if el > 2 * T: self.bc = {"n": n, "toi": toi, "p0": p, "t0": now, "tl": now, "giu": 0.0}   # chậm / ít giữ phím: không phải vật cản, đo lại
            return
        if ne_gap: k = max(1, self.chan_cung_dem.get(n, 0)); dur = NE_CHAN_S   # đổi ô nhanh khi né: chặn ngắn, không leo thang (báo nhầm lúc khởi động không khoá ô lâu)
        else: k = self.chan_cung_dem.get(n, 0) + 1; self.chan_cung_dem[n] = k; dur = min(CHAN_CUNG_S * k, 40.0)
        self.chan_cung[n] = now + dur; self.chan_cung_t0[n] = now; self.bc = None
        hoan = self.dia.hoan_day(now, n) if self.dia is not None else False
        if self.muc and self.muc[1] == n: self.muc = None
        if self.dich_truoc == n: self.dich_truoc = None
        v.dong.append(f"{now:.2f} chan_cung " + dumps_an({"o": list(n), "tu": list(toi), "giu_s": round(st["giu"], 2), "sau_s": round(el, 2), "tien": round(tien, 2), "lan": k, "dur": dur, "hoan_day": hoan, "viec_gap": bool(gap)}))
        v.log.append(f"húc {n} không tiến ({st['giu']:.2f} s giữ phím / {el:.2f} s, tiến {tien:.2f} ô): chặn tạm {dur:.0f} s{' (hoàn lần đẩy thùng)' if hoan else ''} ({now:.1f}s)")

    def _hoc_goc(self, duong, huong, p, toi, doan, now, v):
        """học vật cản: giữ hướng tới ô kế 0,4 s mà tiến < 0,2 ô, 2 lần -> ô đó chặn (quên sau 3 s)"""
        ban = self.ban
        if duong and huong is not None and not doan and duong[0] != toi:
            hd = (duong[0][0] - toi[0], duong[0][1] - toi[1])
            if self.dich_cu != duong[0] or self.p_dung is None: self.dich_cu, self.p_dung, self.t_dung = duong[0], p, now
            elif now - self.t_dung > 0.4:
                tien = (p[0] - self.p_dung[0]) * hd[0] + (p[1] - self.p_dung[1]) * hd[1]
                if tien < 0.2 and now > 3.5:
                    self.lan_ket[duong[0]] = self.lan_ket.get(duong[0], 0) + 1
                    if self.lan_ket[duong[0]] >= 2:
                        o = duong[0]; ban.hoc[o] = now; self.lan_ket[o] = 0; v.dong.append(f"{now:.2f} chan {o}")
                        self.hoc_dem[o] = self.hoc_dem.get(o, 0) + 1
                        if self.hoc_dem[o] >= 2: self.chan_vinh.add(o); v.dong.append(f"{now:.2f} chan_vinh {o}")
                        if DEN_NHAT_S > 0 and self.muc and self.muc[0] == "nhat" and now - self.muc[2] < 1.0: self.den_nhat[self.muc[1]] = now + DEN_NHAT_S   # nhin6: đích nhặt bị chặn -> danh sách đen
                        if self.muc and self.muc[1] == o: self.muc = None
                self.dich_cu = self.p_dung = None
        else: self.dich_cu = self.p_dung = None

    def _ghi_khung(self, v, now, p, toi, than, doan, bb, bong, dh, nuoc, duong, te, lan2, xuyen, viec):
        """cờ PNG cho khung nguy hiểm, log "đi xuyên", dòng JSON quyết định của khung (cham_diem.py đọc)"""
        ban = self.ban
        if len(bong) >= 3 or (te is not None and te - now < 1.5): v.png = True
        if LOG_XUYEN_GON:   # nhin5: chỉ in khi biên nhỏ nhất (te − lúc qua) < 0,8 s, tối đa 1 dòng / s; chi tiết nằm trong JSON ("xuyen")
            tr = [tt - lq for _, tt, lq in xuyen if tt >= lq] if xuyen else []   # chỉ ô đi qua TRƯỚC giờ nổ (qua sau khi nổ + TIA_LAU: chờ, không phải xuyên)
            if tr and duong and viec == "ne":
                bien = min(tr)
                if bien < 0.8 and now - self.t_xuyen_log >= 1.0:
                    v.log.append(f"xuyên {len(tr)} ô, biên min {bien:.2f} s, đích {duong[-1]} ({now:.1f}s)"); self.t_xuyen_log = now
        elif xuyen and duong and viec == "ne":   # nhin4: chỉ log khi đường xuyên đổi (trước: in mỗi khung)
            k_xuyen = (tuple(o for o, *_ in xuyen), duong[-1])
            if k_xuyen != getattr(self, "_xuyen_log", None): v.log.append(f"đi xuyên {xuyen} (ô, te, lúc qua) ({now:.1f}s)")
            self._xuyen_log = k_xuyen
        else: self._xuyen_log = None
        v.dong.append(dumps_an({"t": round(now, 2), "toi": [round(p[0], 2), round(p[1], 2)], "bong": bong, "dh": dh,
                                  "radar": len(ban.radar), "hoc": len(ban.hoc), "doan": doan, "duong": duong,
                                  "te": None if te is None else round(te - now, 2), "nuoc": len(nuoc), "bb": round(bb, 2),
                                  "tam": ban.tam, "than": sorted(than), "viec": viec, "hop": len(ban.hop),
                                  "xuyen": xuyen or None, "bom_an": sorted(ban.bom_an) or None, "lan2": lan2 or None,
                                  "v": PHIEN_BAN, **({"ma": sorted(ban.ma)} if ban.ma else {}), **({"dat_cho": self.cho_ghi} if self.cho_ghi else {}), **({"dio": self.lenh_dio.dong()} if self.lenh_dio is not None else {}), **({"day": self.day_ghi} if self.day_ghi else {}), **({"goc": self.goc_ghi} if self.goc_ghi else {}), **({"move": self.move_ghi} if getattr(self, "move_ghi", None) else {})}))

    # ---------------- đợt 1: các hàm móc (mỗi hàm không làm gì khi công tắc tắt) ----------------
    def _soi_nhin(self, a, now, p, mu, v):
        """1C: Kính đang hiện hình món -> đọc + nhớ (NhoSoi); mỗi khung che hình món khỏi ảnh đưa vào ke_dich (Giày đỏ hết bị nhận nhầm là máy)"""
        ks = self.ks
        if not SOI_SOM or ks is None or ks.t_dung is None: return
        if ks.nho.vung is None and self.p_hien is not None: ks.nho.dat_vung((int(p[0]), int(p[1])))   # SOI_R: vùng soi = khối vuông quanh ô đứng lúc dùng (đo 16/12: 5x5); thùng ngoài vùng = chưa biết
        if now - ks.t_dung <= SOI_S + 1.6:
            may = [(d[0], d[1]) for d in ke_dich(a, p)] + [q for q in mu if abs(q[0] - p[0]) + abs(q[1] - p[1]) > 0.8]   # máy + mũ bạn (bỏ mũ mình)
            v.log += ks.nhin(a, now, self.ban.hop, set(self.ban.thay), may)
        ks.nho.danh_dau_vo(self.ban.hop)
        self.a_ke = ks.che(a, now)

    def _soi_de_xuat(self, now, p, dh, v):
        """1C: MỘT lần sau khi Kính cho thấy món: ghi đề xuất khai cuộc (ô đặt A + lối rút) vào quyet_dinh để so với thực tế. CHƯA thi hành (đợt 3)"""
        ks = self.ks
        if not SOI_SOM or ks is None or ks.t_ok is None or self.t_de_xuat is not None or now - ks.t_ok < 0.5: return
        self.t_de_xuat = now
        try:
            ban = self.ban
            kq = de_xuat(ban.hop, p, now, mon=ks.nho.nho(), cam=ks.nho.o_cam(), may=dh,
                         ngoai=[(o, t0 + NO_SAU, ban.tam_rieng.get(o, ban.tam)) for o, t0 in ban.thay.items()], tam=self.tam_minh, buoc=self.buoc_nick)
        except Exception as e:   # chỉ để ghi: không được làm sập trận
            v.log.append(f"đề xuất khai cuộc lỗi {e!r} ({now:.1f}s)"); return
        if kq.get("ok"):
            g = {"A": list(kq["a"]["o"]), "diem": kq["a"]["diem"], "tien": [list(o) for o in kq["a"]["tien"]], "rut": [list(o) for o in kq["loi_rut"]],
                 "an_toan": list(kq["an_toan"]), "du_gio": kq["du_gio"], "B": list(kq["b"]["o"]) if kq.get("b") else None}
            v.dong.append(f"{now:.2f} de_xuat " + dumps_an(g)); v.log.append(f"đề xuất khai cuộc: đặt A ở {kq['a']['o']}, rút {kq['loi_rut']} -> {kq['an_toan']}, dư {kq['du_gio']} s (chưa thi hành) ({now:.1f}s)")
        else: v.dong.append(f"{now:.2f} de_xuat_khong {kq.get('ly_do')}")

    def _di_o_cap_nhat(self, a, now, p, doan, nuoc_nay):
        """1D: đo tốc + chữ S (pet) cho di_o; ban.buoc = tốc đo được (chưa đo thì theo nick như nhin7); ban.tam_cong = +1 tầm trong lúc S"""
        di = self.di_o; ban = self.ban
        if di is None: return
        if not doan:
            s = diem_chu_s(a, p)
            if s >= S_KHOP: self.s_dem += 1; self.t_s_thay = now
            elif now - self.t_s_thay > 1.0: self.s_dem = 0
            bat = self.s_dem >= 2 and now - self.t_s_thay <= 1.0
            if self.s_bat and not bat: self.t_s_tat = now
            self.s_bat = bat
        di.cap_nhat(now, p, doan, bat_s=self.s_bat, nuoc=nuoc_nay)
        ban.buoc = di.toc.s_moi_o_cham() if (di.toc.do_duoc and not DI_MUOT) else self.buoc_nick   # DI_MUOT: tốc đo được (nay đo được thật) chỉ dùng cho phanh / dừng của di_o; BFS né giữ BUOC_NICK như tu8 (phát lại 121 ca: dùng tốc đo làm khung kẹt 225 -> 242)
        ban.tam_cong = 1 if (self.s_bat or now - self.t_s_tat < 3.0) else 0

    def _phanh(self, v, now, p, huong, duong, toi, doan, nuoc_nay, khong, te=None):
        """1D: duyệt hướng não đề nghị (phanh / xung / bác bước làm thân chạm tia). Lỗi trong di_o thì tắt nó (không làm sập trận)"""
        di = self.di_o; ban = self.ban
        if khong: di.ghi_lenh(now, None); return huong   # khung đặt bóng thả phím đi: không can thiệp
        di.giu_phim = bool(NE_GIU_PHIM and duong and te is not None and te - now < NE_GIU_TE)   # NE_GIU_PHIM: đang né thì giữ phím liên tục (di_o._phanh_tam)
        try:
            lenh = di.duyet(now, p, huong, duong, toi, xay_cam(now, ban.te_cuoi, ban.vua, nuoc_nay, di.nuoc_thay), doan)
        except Exception as e:
            v.log.append(f"di_o lỗi {e!r} -> tắt phanh sớm ({now:.1f}s)"); self.di_o = None; return huong
        self.lenh_dio = lenh
        if lenh.xung_s: v.bam.append((lenh.xung_phim, lenh.xung_s))   # xung: bấm rồi nhả (tran.py gl.bam_phim); huong = None
        di.ghi_lenh(now, lenh.huong, (lenh.xung_phim, lenh.xung_s) if lenh.xung_s else None)
        return lenh.huong

    def _di_o_nha(self, now):
        """khung kết thúc sớm (bảng V, Kim, Kính): phím hướng bị thả -> báo cho di_o"""
        if self.di_o is not None: self.di_o.ghi_lenh(now, None)

    def _dung_yen(self, now):
        """nhin6: p gần như không đổi (< DAT_DP ô) trong ~0,2 s qua (cần >= 2 mẫu, mẫu cũ nhất >= 0,12 s trước)"""
        ps = [x for x in self.p_lich if now - x[0] <= 0.2]
        if len(ps) < 2 or now - ps[0][0] < 0.12: return False
        q = ps[-1][1]
        return all(abs(x[1][0] - q[0]) + abs(x[1][1] - q[1]) < DAT_DP for x in ps)

    def _hang_mo(self, toi, doan):
        """MO_HOC (đợt 2a bước 4): nick đang đứng ở hàng 0–1 (hốc xuất phát; vị trí THẬT: mũi tên / mũ, không phải đoán) thì ô hàng 0–1 mà DiaHinh biết là SÀN đi được
        (Ban.di_duoc + DiO._chan_o); thùng vỡ rồi mới có đường ra thì BFS không còn "ket". Không ở hàng 0–1 / vị trí đoán / không DiaHinh: hàng 0–1 cấm như cũ"""
        ban = self.ban
        if MO_HOC and self.dia is not None and toi[1] < (3 if HANG_MO_H2 else 2) and (not doan or DOAN_NE):   # HANG_MO_H2: nick ở hàng 2 vẫn được quay lại hàng 1 (ô sàn) - trước: hốc (2,2) 'kín' 41 s
            ban.hang_mo = {(c, r) for r in (0, 1) for c in range(COT) if self.dia.la_san((c, r)) and (c, r) not in ban.tuong_di}
        else: ban.hang_mo = set()
        if self.di_o is not None: self.di_o.hang_min = 0 if ban.hang_mo else 2

    def _ne_lai(self, v, now, p, toi, than, dh, nuoc, nuoc_nay, duong, te):
        """MUOT_NE_LAI: bước né bị bác >= 2 khung: chặn tạm ô kế (ban.cho_chan) rồi tìm đường né lại ngay; đường mới có bước đầu khác và di_o KHÔNG bác thì dùng. Trả (duong, te, huong) hoặc None (giữ như cũ)"""
        ban = self.ban
        n = next((o for o in duong if o != toi), None)
        if n is None: return None
        luu = (set(ban.cho_chan), self.dich_truoc, getattr(ban, "_ck", None), self.canh)
        try:
            ban.cho_chan = set(ban.cho_chan) | {n}
            d2, te2, lan2, xuyen, viec2, xa = self._tim_duong_ne(now, toi, than, dh, nuoc, nuoc_nay)
        except Exception: d2 = None
        finally: ban.cho_chan = luu[0]
        if not d2 or n in d2[:1] or viec2 != "ne":
            self.dich_truoc, ban._ck, self.canh = luu[1], luu[2], luu[3]; return None
        lenh_cu = self.lenh_dio
        h2 = self._huong_di(d2, p, toi, False, nuoc, now)
        h2 = self._phanh(v, now, p, h2, d2, toi, False, nuoc_nay, False, te2)
        if h2 is None or (self.lenh_dio is not None and self.lenh_dio.bac):   # đường mới cũng bị bác: giữ lệnh cũ
            self.lenh_dio = lenh_cu; self.di_o.ghi_lenh(now, lenh_cu.huong if lenh_cu is not None else None)
            self.dich_truoc, ban._ck, self.canh = luu[1], luu[2], luu[3]; return None
        self.n_bac = 0; self.lenh_dio.ly_do = (self.lenh_dio.ly_do or "") + "|ne_lai"
        v.dong.append(f"{now:.2f} ne_lai " + dumps_an({"chan": list(n), "cu": [list(o) for o in duong[:4]], "moi": [list(o) for o in d2[:4]]}))
        return d2, te2, h2

    def _move_lien(self, now, huong, v):
        """MOVE_LIEN (luật 48): lệnh cuối không giữ phím nào -> phím ép tường / phím đi sang ô an toàn (nao/move_lien.py). Ghi self.move_ghi (JSON khung "move").
        Lỗi thì giữ nguyên lệnh (không làm sập trận)."""
        try: h, bam, ghi = move_lien.chon(self, now, huong, v.bam)
        except Exception as e:
            v.log.append(f"move liên tục lỗi {e!r} ({now:.1f}s)"); return huong
        v.bam = bam
        if ghi is None: return huong
        self.move_ghi = ghi
        if self.di_o is not None: self.di_o.sua_lenh(now, h)
        if self.lenh_dio is not None:
            self.lenh_dio.huong = h; self.lenh_dio.xung_s = None; self.lenh_dio.xung_phim = None
            self.lenh_dio.ly_do = (self.lenh_dio.ly_do or "") + "|giu_" + ghi["ly"]
        return h

    def _p_space(self, now):
        """MOVE_LIEN: đặt bóng khi đang đi. Space có hiệu lực sau T_TRE (tính từ lúc chụp ảnh): thân còn đi thêm v·T_TRE.
        Chỉ tin dự báo khi: thân đứng yên (2 mẫu cuối dịch < 0,05 ô) và phím đang giữ không đẩy (ép tường / không phím), HOẶC thân đi THẲNG theo đúng phím
        đã giữ ở 2 lệnh gần nhất (tốc đo từ 2 mẫu cuối, lệch ngang < 0,5 ô/s). Lúc đó xét p + f·v·T_TRE, f = 0 / 0,6 / 1,3: CÙNG 1 ô và điểm giữa cách tâm ô
        (thân) <= MOVE_DAT_TAM mỗi trục -> được đặt. Trả (ô, được?). Bản đầu (tốc nhanh của di_o, không đòi đi thẳng): mô phỏng bóng rơi lệch ô 6 / 60 lượt."""
        p = self.p_hien; di = self.di_o
        if p is None: return None, False
        from nao.di_o import tam_o, T_TRE, DIR
        if di is None or len(di.mau) < 2:   # chưa có mẫu vị trí liên tục (đầu trận / bộ kiểm đi theo ô): như khối cũ, lệch tâm <= FARM_TAM
            o = (int(p[0]), int(p[1])); t = tam_o(o); return o, abs(p[0] - t[0]) <= FARM_TAM and abs(p[1] - t[1]) <= FARM_TAM
        o = (int(p[0]), int(p[1]))
        (t0, p0), (t1, p1) = di.mau[-2], di.mau[-1]
        if not (0.03 < t1 - t0 < 0.3) or now - t1 > 0.05: return o, False
        vx, vy = (p1[0] - p0[0]) / (t1 - t0), (p1[1] - p0[1]) / (t1 - t0)
        k = [x[1] for x in di.lich[-2:]]
        dk = DIR.get(k[-1]) if k else None
        tol = MOVE_DAT_TAM
        self._sp_dung = abs(p1[0] - p0[0]) < 0.05 and abs(p1[1] - p0[1]) < 0.05
        if self._sp_dung and (dk is None or di._chan_o((o[0] + dk[0], o[1] + dk[1]))):
            pts = [p]; tol = max(tol, FARM_TAM)   # đứng yên: sai số chỉ là lệch tâm như khối cũ (FARM_TAM)
        elif MOVE_DAT_V2:   # (luật 48 bổ sung: ĐẶT KHI ĐANG CHẠY) phím giữ 2 lệnh liền giống nhau + khoảng mẫu cuối đi theo phím đó: thân đang chạy đều -> tốc = tốc đo được của di_o
            if dk is None or len(k) < 2 or k[0] != k[1]: return o, False
            v = vx * dk[0] + vy * dk[1]; ngang = abs(vx * dk[1]) + abs(vy * dk[0])
            if v < 1.0 or ngang > 0.5: return o, False
            if di.toc.do_duoc: v = max(v, 0.9 * di.toc.uoc)   # khoảng mẫu cuối có thể gồm lúc khởi động / rẽ (đo thấp)
            pts = [(p[0] + dk[0] * f * v * T_TRE, p[1] + dk[1] * f * v * T_TRE) for f in (MOVE_DAT_F[0], 1.0, MOVE_DAT_F[1])]
        else:
            if dk is None: return o, False
            v = vx * dk[0] + vy * dk[1]; ngang = abs(vx * dk[1]) + abs(vy * dk[0])
            if v < 1.0 or ngang > 0.5: return o, False                    # khoảng mẫu cuối đi thẳng theo đúng phím đang giữ (vừa rẽ / quay đầu: không đặt)
            if len(di.mau) < 3: return o, False
            (ta, pa) = di.mau[-3]
            if not (0.03 < t0 - ta < 0.3): return o, False
            va = ((p0[0] - pa[0]) * dk[0] + (p0[1] - pa[1]) * dk[1]) / (t0 - ta)
            if abs(va - v) > 0.3 * v: return o, False                    # khoảng trước cũng đi đều cùng tốc (vừa rẽ / khởi động: tốc đo sai -> bóng rơi lệch ô, mô phỏng 11 / 60 lượt)
            pts = [(p[0] + dk[0] * f * v * T_TRE, p[1] + dk[1] * f * v * T_TRE) for f in (MOVE_DAT_F[0], 1.0, MOVE_DAT_F[1])]   # phím cũ còn giữ suốt tới lúc Space có hiệu lực: thân CHẮC đi thêm ~v·T_TRE (sai số tuổi ảnh / trễ phím: f 0,6–1,4)
        q = pts[len(pts) // 2]; o = (int(q[0]), int(q[1]))
        if any((int(x[0]), int(x[1])) != o for x in pts): return o, False
        t = tam_o(o)
        return o, abs(q[0] - t[0]) <= tol and abs(q[1] - t[1]) <= tol

    def _lac_cho(self, now, p, nuoc, giu_o=False):
        """MUOT_LAC_CHO: phím lắc an toàn (di_o.lac) thay cho đứng; ghi nhận phím vào di_o + lenh_dio.ly_do = "lac_an". Lỗi thì bỏ (không làm sập trận)"""
        di = self.di_o; ban = self.ban
        try:
            k = di.lac(now, p, xay_cam(now, ban.te_cuoi, ban.vua, nuoc, di.nuoc_thay), ban.te_cuoi, giu_o)
        except Exception: return None
        if k is None: return None
        if isinstance(k, tuple):   # MUOT_LAC_NHE: xung ngắn (1 ô trú), không giữ phím
            self._lac_xung = k; di.ghi_lenh(now, None, k)
            if self.lenh_dio is None:
                from nao.di_o import Lenh
                self.lenh_dio = Lenh(None)
            self.lenh_dio.huong = None; self.lenh_dio.xung_s = k[1]; self.lenh_dio.ly_do = "lac_nhe"
            return k
        di.ghi_lenh(now, k)
        if self.lenh_dio is None:
            from nao.di_o import Lenh
            self.lenh_dio = Lenh(k)
        self.lenh_dio.huong = k; self.lenh_dio.ly_do = "lac_an"
        return k

    def _truoc_sach(self, duong, toi, now, nuoc):
        """MUOT_QUA_SACH: được đi xuyên ô đích? 2 ô phía sau đích (theo chiều bước cuối) đi được, không nước, không giờ nổ trong MUOT_QUA_S s; không có bóng nào trong 3 ô quanh thân"""
        ban = self.ban
        if not duong: return False
        if any(abs(b[0] - toi[0]) + abs(b[1] - toi[1]) <= 3 for b in ban.thay): return False
        a = duong[-2] if len(duong) >= 2 else toi; b = duong[-1]
        d = (b[0] - a[0], b[1] - a[1])
        if d == (0, 0): return False
        te = ban.te_cuoi
        for k in (0, 1, 2):
            o = (b[0] + d[0] * k, b[1] + d[1] * k)
            if o in nuoc or (o in te and te[o] - now < MUOT_QUA_S) or o in ban.vua: return False
            if k and not ban.di_duoc(o): break   # tường phía trước: thân tự dừng ở đích, không nguy
        return True

    def _qua_goc(self, duong, toi, nuoc):
        """tu13 GOC_QUA: được giữ phím xuyên ô đích? ô kế sau đích (theo chiều bước cuối) là tường / khối (thân tự dừng) hoặc sạch (không giờ nổ, không nước)"""
        if not duong: return False
        ban = self.ban
        a = duong[-2] if len(duong) >= 2 else toi; b = duong[-1]
        d = (b[0] - a[0], b[1] - a[1])
        if d == (0, 0) or abs(d[0]) + abs(d[1]) != 1: return False
        n = (b[0] + d[0], b[1] + d[1])
        if not ban.di_duoc(n): return True
        return n not in ban.te_cuoi and n not in nuoc and n not in ban.vua

    def _lac_trong_o(self, toi, now, v):
        """DI_CO_DICH: chỉ còn 1 ô trú (viec_yen không có đích): lắc NHẸ trong ô = giữ phím về phía ô KHÔNG đi được thật (tường / trụ / khối vàng / thân tàu / mép bàn; KHÔNG thùng X vì chưa biết có đẩy được
        không), thân tựa mép nên không rời ô (CHAN_BUOC: tâm dừng cách mép 0,45 ô), đổi phía mỗi 0,3 s. Không có phía nào như vậy thì đứng (ghi lý do). Chỉ gọi khi an toàn (te None, duong rỗng)."""
        ban = self.ban; ph = []
        for (dc, dr), k in HUONG.items():
            n = (toi[0] + dc, toi[1] + dr)
            if not (0 <= n[0] < COT and 0 <= n[1] < HANG): ph.append(k); continue
            if n in ban.thay or n in ban.hang_mo: continue
            ran = n in ban.tuong_chan or n in ban.tuong_di or (self.dia is not None and self.dia.chan(n) and not self.dia.la_thung_bo_cuc(n))
            if ran and MUOT_LAC_AN and n not in ban.tuong_chan and (n in ban.te_cuoi or n in ban.vua): ran = False   # khối sắp bị tia phá: không ép vào
            if ran: ph.append(k)
        if not ph:
            if now - self.t_lac_log >= 5.0:
                self.t_lac_log = now; v.dong.append(f"{now:.2f} lac_khong_phia {list(toi)}"); v.log.append(f"1 ô trú {toi}: không có phía tường để lắc an toàn, đứng ({now:.1f}s)")
            return None
        r = Day(); r.huong = ph[int(now / 0.3) % len(ph)]; r.ghi = {"pha": "lac", "o": list(toi), "ly": "mot_o"}
        return r

    def _farm_duoc(self, now):
        """cổng đầu trận của việc rảnh (viec_yen). tu2: now > 3.5. FARM_SOM (đợt 2a bước 9): từ giây 1 (đã điều khiển được), nếu còn Kính soi chưa dùng xong thì đợi tới tối đa 5 s
        (bảng V không được mở khi đang đi)"""
        if not FARM_SOM: return now > 3.5
        if self.t_dk is None or now < 1.0: return False
        if self.ks is not None and self.ks.tt not in ("xong", "khong_co") and now < 5.0: return False
        return True

    def _suat(self, now):
        """DUNG_HET_SUAT: suất bóng còn trống = sức chứa (2 + số Bóng đã nhặt, tối đa 9) − số quả mình còn sống (đặt chưa quá NO_SAU + 0,2 s). Một quả trừ một lần"""
        cap = min(9, 2 + self.nhat_loai.get("bom", 0))
        song = sum(1 for td in self.bong_minh.values() if now - td < NO_SAU + 0.2)
        return cap - song

    def _thu_dat_xa(self, o, t_den, dh, nuoc):
        """DAT_AN_TOAN: Ban.thu_dat ở ô o tại giờ t_den (giờ tới nơi), nhưng không để lại dấu trong trạng thái Ban (cam / vua / bom ẩn / đồng hồ bom ẩn) vì gio_no(t_den) ghi đè chúng"""
        ban = self.ban
        luu = (dict(ban._an_ds), dict(ban.vua), set(getattr(ban, "cam", set())), dict(ban.bom_an))
        try: return ban.thu_dat(o, t_den, self.tam_minh, dh, nuoc)
        finally: ban._an_ds, ban.vua, ban.cam, ban.bom_an = luu

    def _dung_lai_cay(self, toi, now, te, nuoc):
        """thu_dat / _thu_dat_xa đè cây BFS (gốc ô thử): dựng lại gốc toi (xuyên được) + trạng thái gio_no(now) cho toi_dat / tuần / nhặt"""
        self.ban.gio_no(now); self.ban._bfs(toi, now, te, nuoc, True)

    def _vet_than(self, a, p, now, v):
        """NHAT_UU_TIEN: (1) ô mà hộp thân (±0,2 ô quanh tâm) chạm -> lúc chạm cuối; (2) mỗi >= 0,25 s nhìn đồ rơi ở 3x3 ô quanh thân (cả lúc né:
        món vừa rơi mà thân chạy qua trước lần quét lúc yên kế tiếp thì vẫn đếm được) rồi _dem_nhat cho các ô đó. do_roi 9 ô ~2 ms"""
        vt = self.__dict__.setdefault("vet_o", {})
        for dx in (-0.2, 0.2):
            for dy in (-0.2, 0.2): vt[(int(p[0] + dx), int(p[1] + dy))] = now
        if not FARM or now - getattr(self, "t_vet_do", -9.0) < 0.25: return
        self.t_vet_do = now
        c0 = (int(p[0]), int(p[1]))
        xet = {(c0[0] + dc, c0[1] + dr) for dc in (-1, 0, 1) for dr in (-1, 0, 1) if 0 <= c0[0] + dc < COT and 0 <= c0[1] + dr < HANG} - set(self.nuoc_nho)
        try: do9 = {o: k for o, k in do_roi(a, xet).items() if k[0] in _THEO}
        except Exception: return
        self._dem_nhat(now, c0, xet, do9, set(self.nuoc_nho), v)

    def _mon_het(self, loai):
        """món `loai` đã đủ / vô ích: Bóng / Nước / Giày nhặt đủ CHI_SO_MAX; Ultra (NHAT_ULTRA) thì khi Nước đã trần (Ultra chỉ đẩy Sức nước lên 8)"""
        if loai == "ultra": return self.nhat_loai.get("nuoc", 0) >= CHI_SO_MAX["nuoc"]
        if loai == "quydo": return self.nhat_loai.get("giay", 0) >= CHI_SO_MAX["giay"]   # NHAT_QUY_DO: Quỷ đỏ = Tốc lên trần 10; Giày đã đủ thì vô ích
        if loai == "kim": return self._kim_het()   # NHAT_KIM (luật 49): Kim đã trần (nhặt mà số HUD không tăng) / không có Kim trên thanh
        return self.nhat_loai.get(loai, 0) >= CHI_SO_MAX.get(loai, 99)

    # ---------------- luật 49 (17/12): Kim rơi (trần Kim) + Kính rơi tiện đường ----------------
    def _kim_het(self):
        """Kim không còn là đích: đã trần (nhặt mà số HUD ô 4 không tăng / đọc được >= KIM_TRAN) hoặc thanh vật phẩm (đã đọc >= 2 lần) không có Kim"""
        return self.kim_tran or (self.n_thanh >= 2 and "kim" not in self.thanh_tung)

    def _kim_da_nhat(self, now, v):
        """vừa đếm 1 Kim nhặt (món mất + thân đã chạm ô): nhớ số Kim HUD lúc này, _kim_xet chờ HUD tăng; không đọc được số thì tự đếm (mang 1 + nhặt >= KIM_TRAN = trần)"""
        self.kim_nhat += 1
        v.dong.append(f"{now:.2f} kim_nhat {self.kim_nhat} hud {self.kim_so}")
        if self.kim_so is None:
            if 1 + self.kim_nhat >= KIM_TRAN: self.kim_tran = True; v.log.append(f"Kim: đã nhặt {self.kim_nhat} (không đọc được số HUD) -> coi như trần {KIM_TRAN}, ngưng nhặt Kim ({now:.1f}s)")
            return
        self.kim_kt = (now, self.kim_so)

    def _kim_xet(self, a, now, v):
        """đọc số Kim HUD ô 4 (xN): nhớ số mới nhất; sau khi nhặt Kim thì chờ số TĂNG (<= KIM_CHO_S s, 3.0.0 cập nhật chậm); hết hạn không tăng = ĐÃ TRẦN -> ngưng nhặt Kim trận này (log + dòng kim_tran).
        Bấm Kim (nhốt) trong lúc chờ: số giảm lẫn vào, bỏ phán (không kết luận trần)."""
        if self.kim_kt is not None and now - self.t_thanh > 0.5: self.thanh = thanh_vat_pham(a); self.t_thanh = now   # đang chờ: đọc 0,5 s / lần (thường 1 s)
        k = self.thanh.get("kim")
        so = (k[2] if k[1] else 0) if k is not None else None
        if so is None: so = None if k is None else (self.kim_so if self.kim_kt is None else None)
        if so is None and self.kim_kt is None: return
        if self.kim_kt is None:
            if so is not None:
                self.kim_so = so
                if self.kim_tran and self.kim_cap is not None and so < self.kim_cap: self.kim_tran = False; v.log.append(f"Kim: dùng Kim (HUD x{so} < trần {self.kim_cap}) -> nhặt lại được ({now:.1f}s)")   # trần đo được: dùng Kim rồi thì nhặt tiếp
                if so >= KIM_TRAN and not self.kim_tran: self.kim_tran = True; v.log.append(f"Kim: HUD ô 4 x{so} >= {KIM_TRAN} = trần, ngưng nhặt Kim ({now:.1f}s)"); v.dong.append(f"{now:.2f} kim_tran x{so}")
            return
        t0, so0 = self.kim_kt
        if self.t_kim >= t0 - 0.5: self.kim_kt = None; v.log.append(f"Kim: bấm Kim trong lúc chờ HUD tăng -> bỏ phán trần ({now:.1f}s)"); return
        if so is not None and so > so0:
            self.kim_kt = None; self.kim_so = so; v.log.append(f"Kim: nhặt xong HUD ô 4 x{so0} -> x{so} ({now - t0:.1f}s sau khi nhặt) ({now:.1f}s)"); v.dong.append(f"{now:.2f} kim_tang {so0}->{so}")
            if so >= KIM_TRAN: self.kim_tran = True; v.log.append(f"Kim: x{so} >= {KIM_TRAN} = trần, ngưng nhặt Kim ({now:.1f}s)"); v.dong.append(f"{now:.2f} kim_tran x{so}")
        elif now - t0 >= KIM_CHO_S:
            self.kim_kt = None
            if so is None: v.log.append(f"Kim: không đọc được số HUD ô 4 sau {KIM_CHO_S:.0f} s, không phán trần ({now:.1f}s)"); return
            self.kim_tran = True; self.kim_so = so; self.kim_cap = so   # trần ĐO ĐƯỢC (số Kim tối đa cầm được)
            v.log.append(f"Kim: nhặt mà HUD ô 4 vẫn x{so} sau {now - t0:.1f}s = ĐÃ TRẦN ({so}), ngưng nhặt Kim ({now:.1f}s)"); v.dong.append(f"{now:.2f} kim_tran x{so}")

    def _kinh_da_nhat(self, now, v):
        """đã nhặt 1 Kính rơi (luật 49): KINH_DUNG_LAI thì mở lại máy Kính (bảng V; nick không có Kính đầu trận như HLM36 cũng dựng máy) để dùng 1 lần; bảng không có Kính thì máy tự thôi"""
        self.kinh_nhat += 1
        if not KINH_DUNG_LAI or not KINH_SOI: return
        if self.ks is None: self.ks = KinhSoi()
        ok = self.ks.nhat_them(now)
        v.dong.append(f"{now:.2f} kinh_nhat {self.kinh_nhat} mo_lai {int(ok)}"); v.log.append(f"nhặt Kính rơi (lần {self.kinh_nhat}) -> {'mở lại máy Kính' if ok else 'máy Kính đang bận, không mở lại'} ({now:.1f}s)")

    def _kinh_duong(self, duong, viec, toi, now, te, nuoc, v):
        """NHAT_KINH_DUONG (luật 49): Kính rơi chỉ lấy TIỆN ĐƯỜNG. duong = [ô kế ... ô đích] (không gồm ô đang đứng). (a) Kính nằm TRÊN đường: đi qua là ăn (không đổi); (b) Kính là góc đối của chỗ rẽ L
        (ô trước, ô sau lệch cả 2 trục): đổi góc, 0 bước thêm; (c) Kính kề 1 ô trong 6 bước đầu, tốn thêm <= KINH_VONG bước (bước sang + về) và các ô đổi không có nguy hiểm (te / nước). Không đi vòng hơn. Trả đường mới (hoặc cũ)."""
        ban = self.ban; P = [toi] + list(duong); te = ban.te_cuoi   # (te của buoc là None lúc yên: dùng giờ nổ các ô của Ban)
        ks = sorted(o for o in self.kinh if o not in P and o not in ban.vinh and o not in te and o not in nuoc and o in ban.hop and not (DEN_NHAT_S > 0 and self.den_nhat.get(o, -1) > now))
        if not ks: return duong
        def sach(o): return o not in te and o not in nuoc and o not in ban.vinh and o[1] >= (0 if ban.hang_mo else 2)
        for k in ks:
            for i in range(1, min(len(P) - 1, 6)):   # (b) góc đối của chỗ rẽ L
                a_, b_, c_ = P[i - 1], P[i], P[i + 1]
                if a_[0] != c_[0] and a_[1] != c_[1] and (a_[0] + c_[0] - b_[0], a_[1] + c_[1] - b_[1]) == k and sach(k) and k in ban.hop:
                    v.log.append(f"Kính rơi ở {k} tiện đường (góc rẽ, 0 bước thêm) ({now:.1f}s)"); v.dong.append(f"{now:.2f} di_kinh {list(k)} goc"); return P[1:i] + [k] + P[i + 1:]
            if KINH_VONG >= 2:
                for i in range(0, min(len(P), 6)):   # (c) kề đường: bước sang rồi về
                    if abs(P[i][0] - k[0]) + abs(P[i][1] - k[1]) != 1 or not sach(k) or any(not sach(q) for q in P[i + 1:i + 3]): continue
                    if i == len(P) - 1: nd = P[1:] + [k]   # kề ô đích: tới đích rồi sang Kính (1 bước thêm)
                    else: nd = P[1:i + 1] + [k, P[i]] + P[i + 1:]
                    if len(nd) - len(duong) > KINH_VONG: continue
                    v.log.append(f"Kính rơi ở {k} sát đường (thêm {len(nd) - len(duong)} bước) ({now:.1f}s)"); v.dong.append(f"{now:.2f} di_kinh {list(k)} ke"); return nd
        return duong

    def _dem_nhat(self, now, toi, xet, do_tho, nuoc, v):
        """NHAT_UU_TIEN (17/12): đếm món đã nhặt = món đã thấy ở ô o, lần quét này ô o NHÌN ĐƯỢC (trong xet) mà món mất, và thân đã chạm ô o sau lần cuối
        thấy món (vết thân mỗi khung, cả lúc né). Cách cũ chỉ đếm khi ô đứng ĐÚNG lúc quét (0,4 s / lần, chỉ lúc yên) là ô món -> chạy qua món lúc né / đi nhanh
        thì sót: tầm mình (tam_minh) thấp hơn thật -> chạy trú trong tầm bóng mình (mô phỏng km_mon: 2 lần chết vì vậy). Món mất mà thân không chạm = tia phá / máy ăn: bỏ."""
        nho = self.__dict__.setdefault("mon_nho", {}); vt = self.__dict__.setdefault("vet_o", {})
        for o, (loai, tt) in list(nho.items()):
            if o in do_tho: continue
            if o not in xet and o != toi:
                if now - tt > 8.0 and now - vt.get(o, -9.0) > 8.0: del nho[o]   # lâu không nhìn được ô đó (và thân không qua đó): quên
                continue
            ph = self.p_hien
            if ph is not None and vt.get(o, -9.0) >= now - 0.01 and (int(ph[0]), int(ph[1])) != o: continue   # thân đang lấn MÉP ô món (có thể chỉ che món): chờ lần quét sau
            del nho[o]
            if vt.get(o, -9.0) < tt - 0.05: continue   # thân không chạm ô từ lúc thấy món cuối: món bị phá / máy ăn
            if self._mon_het(loai): continue   # đã FULL: món không còn tác dụng (vẫn có thể đã ăn), không đếm thêm
            self.dem["nhat"] += 1; self.nhat_loai[loai] = self.nhat_loai.get(loai, 0) + 1
            if loai == "nuoc": self.tam_minh += 1
            elif loai == "ultra": self.nhat_loai["nuoc"] = CHI_SO_MAX["nuoc"]; self.tam_minh = max(self.tam_minh, 2 + CHI_SO_MAX["nuoc"])   # NHAT_ULTRA (luật 47): Ultra = Sức nước lên trần (8) ngay
            elif loai == "quydo":   # NHAT_QUY_DO: Tốc lên trần 10 ngay (như Giày đủ); báo DoToc đo lại tốc (phanh theo tốc nhanh tới khi đo)
                self.nhat_loai["giay"] = CHI_SO_MAX["giay"]
                if self.di_o is not None: self.di_o.toc.doi(now, "Quỷ đỏ")
            elif loai == "kim": self._kim_da_nhat(now, v)   # NHAT_KIM (luật 49): nhớ số Kim HUD lúc nhặt, chờ HUD tăng (không tăng = trần)
            elif loai == "kinh": self._kinh_da_nhat(now, v)   # NHAT_KINH_DUONG (luật 49): Kính rơi tiện đường đã nhặt -> mở lại máy Kính
            v.dong.append(f"{now:.2f} nhat {list(o)} {loai}"); v.log.append(f"nhặt {loai} ở {o} (món mất, thân đã chạm ô lúc {vt[o]:.1f}s; tầm mình {self.tam_minh}) ({now:.1f}s)")
            if self.muc and self.muc[:2] == ("nhat", o): self.muc = ("nhat_xong", o, now)
        for o, k in do_tho.items(): nho[o] = (k[0], now)
        if len(vt) > 400: self.vet_o = {o: t for o, t in vt.items() if now - t < 20.0}

    def _farm_cd(self, now, toi, dh, nuoc, v, cay, te, kc, tot, sat_no, xau, tren_hang_bong):
        """FARM_CHU_DONG (17/12/2026, NGUOI_DUNG_CHOT 39–40: "farm quá bị động; đặt nhiều bóng CHỈ chỗ nhiều thùng, thùng lẻ 1 quả").
        Thay khối "2) đặt bóng" cũ của viec_yen. Khác cũ: (1) ô đặt = ô mà TIA tầm mình chạm >= 1 thùng MỚI (thùng chưa nằm trong tia của bóng nào
        đang có: bóng mình / máy), không chỉ ô kề thùng; (2) bóng mình còn đang chờ nổ thì quả thêm chỉ ở chỗ nhiều thùng (thùng mới >= 2 hoặc
        >= FARM_CUM thùng trong 5x5); (3) bỏ chặn "nước trong 2 ô" (thu_dat đã tính nước trên đường rút; chỉ cấm nước ở chính ô đặt), máy chỉ chặn khi
        kề (< 2 ô); (4) ô đặt xét tới FARM_XA bước, xếp theo bước − 1,5 × thùng mới. Đường rút vẫn do Ban.thu_dat duyệt (DAT_AN_TOAN: thử trước
        khi chọn ô); lệnh đi qua cửa an toàn cua_goc ở cuối buoc() như mọi việc. Trả (đường, việc) | (None, None) (đang chờ đứng yên để đặt) | None (không có việc farm)."""
        ban = self.ban; tam = self.tam_minh
        hmin = 0 if ban.hang_mo else 2
        thung = (self.dia.thung() & ban.hop) if self.dia is not None else ban.hop
        if not thung: return None
        da_pha = set()   # thùng đã nằm trong tia 1 bóng đang có (sẽ vỡ): đặt thêm vào đó là phí bóng
        for b in ban.thay: da_pha.update(q for q in ban.vung(b) if q in thung)
        song = sum(1 for td in self.bong_minh.values() if now - td < NO_SAU + 0.2)
        nho = {}
        def moi(o):
            if o not in nho: nho[o] = sum(1 for q in ban.vung(o, tam) if q in thung and q not in da_pha)
            return nho[o]
        def cum(o): return sum(1 for dc in range(-2, 3) for dr in range(-2, 3) if (o[0] + dc, o[1] + dr) in thung)
        def du_cho(o): return moi(o) >= 1 and (song == 0 or moi(o) >= 2 or cum(o) >= FARM_CUM)
        def hep(o):   # như khối cũ (DAT_TRANH_BONG, mặc định tắt từ tu7): bóng máy cùng hàng / cột trong DAT_BONG_KC ô mà ô đặt <= DAT_LOI_HEP lối
            return DAT_TRANH_BONG and ban.loi(o, toi) <= DAT_LOI_HEP and any(b not in self.bong_minh and ((b[0] == o[0] and abs(b[1] - o[1]) <= DAT_BONG_KC) or (b[1] == o[1] and abs(b[0] - o[0]) <= DAT_BONG_KC)) for b in ban.thay)
        toi_d = toi   # như khối cũ (DAT_DUNG_YEN): ô đặt = ô thật theo p
        if DAT_DUNG_YEN and self.p_hien is not None and (int(self.p_hien[0]), int(self.p_hien[1])) not in ban.hop: toi_d = (int(self.p_hien[0]), int(self.p_hien[1]))
        o_sp, ok_sp = self._p_space(now) if MOVE_LIEN else (None, False)   # MOVE_LIEN: đặt khi đang đi: ô = chỗ thân lúc Space có hiệu lực
        if o_sp is not None and o_sp not in ban.hop: toi_d = o_sp
        ly_k = None
        if du_cho(toi_d):
            if DI_MUOT and toi_d != toi and not MOVE_LIEN: ly_k = f"lệch ô|thân ở mép ô {toi_d}, não còn tính ô {toi}"
            elif kc(toi_d) < 2: ly_k = f"máy kề|máy cách {kc(toi_d)} ô"
            elif hep(toi_d): ly_k = f"bóng máy cùng hàng|bóng máy cùng hàng / cột trong {DAT_BONG_KC} ô, ô đặt <= {DAT_LOI_HEP} lối"
            elif toi_d in nuoc: ly_k = "nước ở ô đặt|nước ở ô đặt"
            elif ban.bom_an: ly_k = "bom ẩn|có bom ẩn"
            elif not MOVE_LIEN and self.p_hien is not None and max(abs(self.p_hien[0] - toi_d[0] - 0.5), abs(self.p_hien[1] - toi_d[1] - 0.5)) > FARM_TAM:   # thân sát mép ô: KHÔNG đặt (mô phỏng km 13,5: đặt lúc thân ở x 10,02 = mép (10,2)/(9,2) đang đi qua -> thân ở ô kia, đường rút tính từ ô đặt -> kẹt ngõ cụt, chết); đi tiếp tới đích, tới tâm ô nào đặt được thì đặt
                ly_k = "mép ô|thân lệch tâm ô > FARM_TAM"
            if ly_k is None:
                d, ly = ban.thu_dat(toi_d, now, tam, dh, nuoc)
                if d and DAT_TE_DUONG:
                    xe = min(((te[o] - now), o) for o in d if o in te) if any(o in te for o in d) else None
                    if xe is not None and xe[0] < DAT_TE_MIN: d, ly = None, f"te trên đường chạy|te {xe[0]:.2f} s ở {xe[1]} (< {DAT_TE_MIN} s)"
                cho_bo = self.__dict__.setdefault("cho_bo", {})
                if d and MOVE_LIEN and not ok_sp and MOVE_DAT_V2 and not getattr(self, "_sp_dung", False): d, ly = None, "đang chạy|chưa tới lúc Space rơi đúng tâm ô (đặt khi đang chạy, luật 48)"   # đang chạy: KHÔNG chờ (chờ = thân lắc quanh ô, không bao giờ chạy đều qua ô); đi tiếp, canh lần đi ngang sau
                if d and MOVE_LIEN and not ok_sp:   # (chờ tối đa DAT_CHO_MAX liền; quá thì bỏ ô này 2 s: mô phỏng bản chờ mãi đứng 94 %)
                    if cho_bo.get(toi_d, -9.0) > now: d, ly = None, "mép ô|vừa chờ ở ô này quá DAT_CHO_MAX"
                    else:
                        if self.t_cho_dat is None or now - getattr(self, "t_cho_dat_cuoi", -9.0) > 0.2: self.t_cho_dat = now
                        self.t_cho_dat_cuoi = now
                        if now - self.t_cho_dat < DAT_CHO_MAX: self._dung_lai_cay(toi, now, te, nuoc); return None, None
                        cho_bo[toi_d] = now + 2.0; d, ly = None, "mép ô|chờ thân đứng đúng tâm ô quá DAT_CHO_MAX"
                # MOVE_LIEN: ô đặt được mà chỗ thân lúc Space chưa chắc (đang đi / lệch tâm): não "chờ" (lớp move_lien ép tường / nhả ngắn MOVE_DAT_NHA cho thân đứng) rồi đặt; trước (bỏ qua ô) não chọn đích khác, thân đi mãi không đặt: mô phỏng bóng -63 %
                if d and DAT_DUNG_YEN and not MOVE_LIEN and not self._dung_yen(now):   # như khối cũ: chỉ đặt khi đứng yên, chờ tối đa DAT_CHO_MAX LIỀN (phím đã thả suốt lúc chờ)
                    if self.t_cho_dat is None or now - getattr(self, "t_cho_dat_cuoi", -9.0) > 0.2: self.t_cho_dat = now   # chờ bị ngắt (đã đi việc khác) thì đếm lại: kiem_muot 13,5 v5: chờ ở (11,7), bị bác, đi (10,7), 0,7 s sau "quá 0,5 s" đặt NGAY lúc đang chạy vào ngõ cụt -> chết
                    self.t_cho_dat_cuoi = now
                    if now - self.t_cho_dat < DAT_CHO_MAX: self._dung_lai_cay(toi, now, te, nuoc); return None, None
                if d:
                    m0 = moi(toi_d)
                    self.ly_kd = None; self.t_cho_dat = None
                    if DAT_DUNG_YEN: self.khong_di = True
                    if MOVE_LIEN and d and tuple(d[0]) != toi_d: self.dat_k = HUONG.get((d[0][0] - toi_d[0], d[0][1] - toi_d[1]))   # Space kèm phím chạy (bước đầu đường rút)
                    ban.dat_bong(toi_d, now, tam); self.bong_minh[toi_d] = now
                    if self.dung_ban_hoc: self.dia.ghi_bom_minh(toi_d, now, tam)
                    self.t_dat = now; self.dem["dat"] += 1
                    v.bam.append((SPACE, 0.06)); v.png = True
                    v.dong.append(f"{now:.2f} dat_bong {list(toi_d)} chay {d}")
                    v.log.append(f"đặt bóng phá thùng ở {toi_d} ({m0} thùng mới, quả thứ {song + 1} đang sống), chạy {d} ({now:.1f}s)")
                    self.muc = ("chay", d[-1], now); self.dich_truoc = d[-1]
                    return d, "dat"
                ly_k = ly if "|" in (ly or "") else f"{ly}|{ly}"
            if self.muc and self.muc[:2] == ("dat", toi_d): self.muc = None
            self._dung_lai_cay(toi, now, te, nuoc)   # thu_dat đè cây BFS
        self.t_cho_dat = None   # khung này không chờ đặt ở ô đứng: bỏ lần chờ cũ (không để "quá DAT_CHO_MAX" làm đặt lúc đang chạy)
        nhom = re.sub(r"[\d(),.]+", "", ly_k.split("|")[0]) if ly_k else None
        if ly_k is not None and nhom != self.ly_kd and now - self.t_kd_log >= 2.0:
            self.ly_kd = nhom; self.t_kd_log = now; ct = ly_k.split("|")[-1]
            v.dong.append(f"{now:.2f} khong_dat {list(toi_d)} {ct}"); v.log.append(f"không đặt bóng ở {toi_d}: {ct} ({now:.1f}s)")
        def hop_le(o): return o != toi and o in cay and tot(o) and cay[o][1] == 0 and cay[o][0] <= FARM_XA and not sat_no(o) and not hep(o) and du_cho(o)   # tot: ngoài vùng nổ / nước, hàng >= hmin, máy >= 2 ô
        if self.muc and self.muc[0] == "dat" and now - self.muc[2] < 4.0 and hop_le(self.muc[1]) and not (DAT_AN_TOAN and self.dat_bac.get(self.muc[1], -9) > now):   # giữ đích cũ (chống lật)
            d = ban.duong_toi(self.muc[1])
            if d: return d, "toi_dat"
        ds0 = [o for o in cay if hop_le(o)]
        if not ds0: return None
        xau_cuoi = FARM_XAU_MEM and DAT_AN_TOAN and DAT_MOT_O   # như khối cũ: ô xau (hốc cụt / rìa) xếp sau, không loại
        if FARM_XAU_MEM and not xau_cuoi: ds0 = [o for o in ds0 if not xau(o)] or ds0
        muc_soi = {o for _, o in self.ks.nho.muc_tieu(None, toi)} if (SOI_SOM and self.ks is not None) else set()   # thùng Kính cho thấy có Bóng / Nước / Giày
        nho_ks = self.ks.nho if (SOI_SOM and SOI_RONG and self.ks is not None and self.ks.nho.vung is not None) else None
        def uu(o):
            vg = [q for q in ban.vung(o, tam) if q in thung]
            u = 3 * len(muc_soi & set(vg)) if muc_soi else 0
            if nho_ks is not None and vg and all(nho_ks.rong(q) for q in vg): u -= 1   # SOI_RONG: mọi thùng tia chạm đều đã soi và rỗng
            return u
        ds = sorted((cay[o][0] - 1.5 * min(moi(o), 4) - uu(o) + (50 if xau_cuoi and xau(o) else 0), o) for o in ([o for o in ds0 if not tren_hang_bong(o)] or ds0))
        if DAT_AN_TOAN:   # thử đường rút TRƯỚC khi chọn ô (tại giờ tới nơi); ô bị bác nhớ 1,5 s
            ds = ds[:12]; chon = None; bac = []
            duongs = {o: (ban.duong_toi(o), cay[o][0]) for _, o in ds if self.dat_bac.get(o, -9) <= now}
            for _, o in ds:
                if o not in duongs or not duongs[o][0]: continue
                t_den = now + PHAN_HOI + duongs[o][1] * ban.buoc
                d2, ly2 = self._thu_dat_xa(o, t_den, dh, nuoc)
                if d2 and DAT_TE_DUONG and any(q in te and te[q] - t_den < DAT_TE_MIN for q in d2): d2, ly2 = None, "te trên đường chạy"
                if d2: chon = o; break
                self.dat_bac[o] = now + 1.5; bac.append((o, ly2))
            self._dung_lai_cay(toi, now, te, nuoc)
            if bac and now - self.t_kd_log >= 1.0:
                self.t_kd_log = now; v.dong.append(f"{now:.2f} dat_bac " + dumps_an({"o": [list(o) for o, _ in bac[:4]], "ly": [ly for _, ly in bac[:4]]}))
            ds = [(sc, o) for sc, o in ds if o == chon] if chon else []
        if not ds: return None
        o = ds[0][1]; d = ban.duong_toi(o)
        if not d: return None
        if not self.muc or self.muc[:2] != ("dat", o): v.log.append(f"tới {o} để đặt bóng phá thùng ({moi(o)} thùng mới, {cay[o][0]} bước) ({now:.1f}s)")
        self.muc = ("dat", o, now)
        return d, "toi_dat"

    # ---------------- lúc yên: nhặt đồ > đặt bóng phá thùng > đi tuần ----------------
    def viec_yen(self, a, now, toi, dh, nuoc, xa, v):
        ban = self.ban; te = ban.te_cuoi; cay = dict(ban.cay)
        def kc(o): return 99 if not dh else min(abs(o[0] - d[0]) + abs(o[1] - d[1]) for d in dh)
        hmin = 0 if ban.hang_mo else 2   # MO_HOC: nick đang ở hốc hàng 0–1 thì ô hàng 0–1 (sàn) cũng là ô tốt
        def tot(o): return o not in te and o not in nuoc and o[1] >= hmin and kc(o) >= 2
        def tot_n(o): return (o not in te and o not in nuoc and o[1] >= hmin) if NHAT_UU_TIEN else tot(o)   # ô món nhặt được. NHAT_UU_TIEN: máy không chặn việc nhặt (luật 38: máy không phải thứ để né; cửa an toàn lo ô nguy hiểm)
        def xau(o):   # nhin5: đích tuan / toi_dat tránh hốc cụt (lối <= 1), rìa bàn, (ưu tiên) hàng / cột có bóng máy trong 6 ô
            return FARM_TRANH_XAU and (o[0] in (0, COT - 1) or o[1] >= HANG - 2 or ban.loi(o, toi) <= 1)
        bk = max(6, ban.tam) if (TUAN_TRANH_NO and ban.tam >= 8) else 6   # nhin7: tầm >= 8 thì tránh cả hàng / cột có bom trong tầm (HLM36 20:56 62–65 s, tam 14)
        def tren_hang_bong(o): return FARM_TRANH_XAU and any((b[0] == o[0] and abs(b[1] - o[1]) <= bk) or (b[1] == o[1] and abs(b[0] - o[0]) <= bk) for b in ban.thay)
        def sat_no(o):   # nhin7: đích sát ô bóng vừa nổ (vua) / ô sắp nổ trong TUAN_TE s (kể cả 4 ô kề): không chọn (HLM36 62–65 s, BLUEE 109,4 s)
            if not TUAN_TRANH_NO: return False
            for q in (o, (o[0] + 1, o[1]), (o[0] - 1, o[1]), (o[0], o[1] + 1), (o[0], o[1] - 1)):
                if q in ban.vua or (q in te and te[q] - now < TUAN_TE): return True
            return False
        # 1) nhặt đồ (0,3 s / lần nhìn đồ rơi)
        if FARM and now - self.t_do > 0.4:   # chỉ xét ô tới được trong 8 bước + ô đang đứng (do_roi chậm nếu xét cả bàn)
            if NHAT_UU_TIEN:   # 17/12 (luật 40): nhìn đồ trên MỌI ô tới được; món gần (<= AN_DO_R) lấy trước farm, món xa lấy sau farm (mục 2b)
                xet = {o for o in cay if o not in te and o not in nuoc} | {toi}
            elif AN_DO_GAN:   # đợt 2a bước 8: bán kính THẲNG theo ô dx² + dy² <= R² (người dùng 16/12), không trần 8 bước; đường tới do `cay` (BFS không xuyên) quyết
                xet = {o for o in cay if o not in te and o not in nuoc and trong_ban_kinh(o, toi)} | {toi}
            else:
                xet = {o for o in cay if cay[o][0] <= 8 and o not in te and o not in nuoc} | {toi}
            do_cu = self.do; t_do_cu = self.t_do
            do_tho = {o: k for o, k in do_roi(a, xet).items() if k[0] in _THEO}
            self.do = {o: k for o, k in do_tho.items() if k[0] != "kinh" and not ((AN_DO_GAN or DAY_LA_SAN or k[0] in _UU) and self._mon_het(k[0]))}; self.t_do = now   # luật 49: Kính rơi không là đích (tiện đường: _kinh_duong); DAY_LA_SAN: món ĐẦY không là đích (như sàn)
            self.kinh = {o: k for o, k in do_tho.items() if k[0] == "kinh"}
            if NHAT_KIM or NHAT_KINH_DUONG or NHAT_QUY_DO:   # NGUOI_DUNG_CHOT 50 (mỗi map rơi đồ khác): ghi lần ĐẦU thấy mỗi loại món trong trận (học bảng map -> món từ log)
                for o_, k_ in do_tho.items():
                    if k_[0] not in self.da_thay: self.da_thay.add(k_[0]); v.dong.append(f"{now:.2f} thay_mon {k_[0]} {list(o_)}"); v.log.append(f"thấy món {k_[0]} lần đầu ở {o_} (điểm {k_[1]}) ({now:.1f}s)")
            if NHAT_UU_TIEN: self._dem_nhat(now, toi, xet, do_tho, nuoc, v)   # đếm món đã nhặt theo VẾT thân (cả lúc né), thay 2 cách đếm cũ dưới
            elif DEM_NHAT_BIEN and now - t_do_cu <= 1.5 and toi in do_cu and toi not in self.do and not (self.muc and self.muc[:2] == ("nhat_xong", toi) and now - self.muc[2] < 3.0):
                loai = do_cu[toi][0]; self.dem["nhat"] += 1; self.nhat_loai[loai] = self.nhat_loai.get(loai, 0) + 1   # nhin6: đồ biến mất ngay khi chạm (do_roi không thấy món dưới chân): đếm khi món đích biến mất lúc toi == đích
                if loai == "nuoc": self.tam_minh += 1
                v.dong.append(f"{now:.2f} nhat {list(toi)} {loai}"); v.log.append(f"nhặt {loai} ở {toi} (món biến mất, tầm mình {self.tam_minh}) ({now:.1f}s)")
                self.muc = ("nhat_xong", toi, now)
        if FARM:
            if not NHAT_UU_TIEN and toi in self.do and (self.muc is None or self.muc[0] != "nhat_xong" or self.muc[1] != toi):
                loai = self.do[toi][0]; self.dem["nhat"] += 1; self.nhat_loai[loai] = self.nhat_loai.get(loai, 0) + 1
                if loai == "nuoc": self.tam_minh += 1
                v.dong.append(f"{now:.2f} nhat {list(toi)} {loai}"); v.log.append(f"nhặt {loai} ở {toi} (tầm mình {self.tam_minh}) ({now:.1f}s)")
                self.muc = ("nhat_xong", toi, now)
            ds = sorted((cay[o][0] - (1000 if self.do[o][0] in _UU else 0), o) for o in self.do if o in cay and o != toi and tot_n(o) and cay[o][1] == 0 and (AN_DO_GAN or cay[o][0] <= 8)
                        and (not NHAT_UU_TIEN or trong_ban_kinh(o, toi) or self.do[o][0] in _UU)   # NHAT_ULTRA (luật 47) / NHAT_KIM (luật 49): Ultra, Kim chưa trần đứng đầu, mọi khoảng cách (khoá -1000)
                        and not (DEN_NHAT_S > 0 and self.den_nhat.get(o, -1) > now) and o not in ban.vinh)   # AN_DO_GAN: không trần 8 bước (bán kính đã lọc ở xet); món ở ô cấm (lạ / thú) không bao giờ nhặt   # nhin6: đích nhặt bị chặn thì danh sách đen DEN_NHAT_S s
            if ds and DI_MUOT and self.muc and self.muc[0] == "nhat" and self.muc[1] != ds[0][1]:   # DI_MUOT: giữ đích nhặt cũ nếu vẫn hợp lệ và không xa hơn đích mới quá 1 bước (tu8 HLM36 28–33 s: đổi (13,8) <-> (11,7) mỗi giây, đứng giữa)
                cu = next((x for x in ds if x[1] == self.muc[1]), None)
                if cu is not None and cu[0] <= ds[0][0] + 1: ds = [cu] + [x for x in ds if x is not cu]
            if ds:
                o = ds[0][1]; d = ban.duong_toi(o)
                if d:
                    if not self.muc or self.muc[:2] != ("nhat", o):
                        if AN_DO_GAN:
                            r_o = ((o[0] - toi[0]) ** 2 + (o[1] - toi[1]) ** 2) ** 0.5
                            v.log.append(f"đi nhặt {self.do[o][0]} ở {o} ({len(d)} bước, bán kính {r_o:.1f}) ({now:.1f}s)"); v.dong.append(f"{now:.2f} di_nhat {list(o)} {self.do[o][0]} {len(d)}")
                        else: v.log.append(f"đi nhặt {self.do[o][0]} ở {o} ({len(d)} bước) ({now:.1f}s)")
                    self.muc = ("nhat", o, now); return d, "nhat"
        # 2) đặt bóng phá thùng
        if DUNG_HET_SUAT: cho_suat = self._suat(now) > 0   # đợt 2a bước 10: sổ suất thay khoá "1 quả + chờ 3,5 s"
        else: cho_suat = not self.bong_minh and now - self.t_dat > 3.5
        if FARM_CHU_DONG and FARM and cho_suat and (FARM_SOM or now > 5.0) and self.t_dk is not None and (HANG_MO_DAT or not ban.hang_mo):   # 17/12 (luật 39–40): farm chủ động, thay cả khối dưới
            r = self._farm_cd(now, toi, dh, nuoc, v, cay, te, kc, tot, sat_no, xau, tren_hang_bong)
            if r is not None: return r
        elif FARM and cho_suat and (FARM_SOM or now > 5.0) and self.t_dk is not None and (HANG_MO_DAT or not ban.hang_mo):   # MO_HOC: nick đang ở hốc hàng 0–1 (vị trí hay mất mũi tên) KHÔNG đặt bóng: đường rút qua hàng 0–1 không chắc
            toi_d = toi   # nhin6 (DAT_DUNG_YEN): ô đặt bóng = ô thật theo p (không phải ô hysteresis)
            if DAT_DUNG_YEN and self.p_hien is not None and (int(self.p_hien[0]), int(self.p_hien[1])) not in ban.hop: toi_d = (int(self.p_hien[0]), int(self.p_hien[1]))
            thung = (self.dia.thung() & ban.hop) if self.dia is not None else ban.hop   # 1B: chỉ thùng biết chắc phá được (không tính thân tàu / ô chưa rõ)
            def ke_khoi(o): return sum(1 for dc, dr in HUONG if (o[0] + dc, o[1] + dr) in thung)
            nuoc_gan = any(abs(o[0] - toi_d[0]) + abs(o[1] - toi_d[1]) <= 2 for o in nuoc)
            te_gan = any(abs(o[0] - toi_d[0]) + abs(o[1] - toi_d[1]) <= 4 for o in te)   # nhin4: không có vùng nổ nào trong 4 ô
            ly_k = None   # nhin5: lý do không đặt (log khi đổi)
            def hep(o):   # đợt 2b DAT_TRANH_BONG: bóng máy cùng hàng / cột trong DAT_BONG_KC ô mà ô đặt chỉ còn <= DAT_LOI_HEP lối thoát: không đặt (tự nhốt)
                return DAT_TRANH_BONG and ban.loi(o, toi) <= DAT_LOI_HEP and any(b not in self.bong_minh and ((b[0] == o[0] and abs(b[1] - o[1]) <= DAT_BONG_KC) or (b[1] == o[1] and abs(b[0] - o[0]) <= DAT_BONG_KC)) for b in ban.thay)
            if ke_khoi(toi_d):
                if DI_MUOT and toi_d != toi: ly_k = f"lệch ô|thân ở mép ô {toi_d}, não còn tính ô {toi}"   # DI_MUOT (không nhích tâm bằng xung): thân dừng ở mép ô thì ô đặt (ô thật) khác ô tính đường rút (toi có trễ) -> đặt rồi BFS từ toi báo kẹt (mô phỏng kiem_muot); đi vào hẳn ô rồi mới đặt
                elif kc(toi_d) < 3: ly_k = f"máy gần|cách {kc(toi_d)} ô (< 3)"
                elif hep(toi_d): ly_k = f"bóng máy cùng hàng|bóng máy cùng hàng / cột trong {DAT_BONG_KC} ô, ô đặt <= {DAT_LOI_HEP} lối"
                elif nuoc_gan: ly_k = "nước gần|nước trong 2 ô"
                elif ban.bom_an: ly_k = "bom ẩn|có bom ẩn"
                elif te_gan and not DAT_TE_DUONG: ly_k = "vùng nổ gần|có vùng nổ trong 4 ô"
            if ke_khoi(toi_d) and ly_k is None:
                d, ly = ban.thu_dat(toi_d, now, self.tam_minh, dh, nuoc)
                if d and DAT_TE_DUONG:   # nhin5: te (bóng khác) trên đường chạy thoát < DAT_TE_MIN thì không đặt (giữ giả lập thu_dat an toàn)
                    xe = min(((te[o] - now), o) for o in d if o in te) if any(o in te for o in d) else None
                    if xe is not None and xe[0] < DAT_TE_MIN: d, ly = None, f"te trên đường chạy|te {xe[0]:.2f} s ở {xe[1]} (< {DAT_TE_MIN} s)"
                if d and DAT_DUNG_YEN and not self._dung_yen(now):   # nhin6: chỉ đặt khi đứng yên (Space lúc đang chạy: bóng rơi lệch 1 ô, 20:12 100,05 s); chờ tối đa DAT_CHO_MAX (phím đã thả)
                    if self.t_cho_dat is None or (DI_MUOT and now - getattr(self, "t_cho_dat_cuoi", -9.0) > 0.3): self.t_cho_dat = now   # DI_MUOT: lần chờ mới (tu8: t_cho_dat cũ từ lần chờ trước không xoá -> lần sau đặt NGAY khi thân còn chạy, bóng / đường rút lệch ô)
                    self.t_cho_dat_cuoi = now
                    if now - self.t_cho_dat < DAT_CHO_MAX: return None, None
                if d:
                    self.ly_kd = None; self.t_cho_dat = None
                    if DAT_DUNG_YEN: self.khong_di = True   # khung đặt bóng không giữ phím đi
                    ban.dat_bong(toi_d, now, self.tam_minh); self.bong_minh[toi_d] = now
                    if self.dung_ban_hoc: self.dia.ghi_bom_minh(toi_d, now, self.tam_minh)
                    self.t_dat = now; self.dem["dat"] += 1
                    v.bam.append((SPACE, 0.06)); v.png = True
                    v.dong.append(f"{now:.2f} dat_bong {list(toi_d)} chay {d}")
                    v.log.append(f"đặt bóng phá thùng ở {toi_d} ({ke_khoi(toi_d)} khối kề), chạy {d} ({now:.1f}s)")
                    self.muc = ("chay", d[-1], now); self.dich_truoc = d[-1]
                    return d, "dat"
                else: ly_k = ly
                if self.muc and self.muc[:2] == ("dat", toi_d): self.muc = None
                if DAT_AN_TOAN: self._dung_lai_cay(toi, now, te, nuoc)   # đợt 2a: luôn dựng lại (tu2 bỏ sót khi toi_d == toi: cây BFS gốc toi_d có bóng giả đè lên toi_dat / tuan)
                elif toi_d != toi: ban._bfs(toi, now, te, nuoc, True)   # nhin6: thu_dat đã đè cây BFS (gốc toi_d); dựng lại gốc toi cho toi_dat / tuan
            nhom = re.sub(r"[\d(),.]+", "", ly_k.split("|")[0]) if ly_k else None
            if ly_k is not None and nhom != self.ly_kd and now - self.t_kd_log >= 2.0:   # chỉ log khi đổi nhóm lý do, cách >= 2 s (không spam)
                self.ly_kd = nhom; self.t_kd_log = now; ct = ly_k.split("|")[-1]
                v.dong.append(f"{now:.2f} khong_dat {list(toi_d)} {ct}"); v.log.append(f"không đặt bóng ở {toi_d}: {ct} ({now:.1f}s)")
            hop_le = lambda o: o != toi and o in cay and tot(o) and kc(o) >= 3 and ke_khoi(o) and cay[o][1] == 0 and cay[o][0] <= (8 if DAT_AN_TOAN else 6) and not sat_no(o) and not hep(o) and (FARM_XAU_MEM or not xau(o))   # nhin7: not sat_no; nhin6: xau() mềm (xếp sau) thay vì loại
            if self.muc and self.muc[0] == "dat" and hop_le(self.muc[1]) and now - self.muc[2] < 4.0 and not (DAT_AN_TOAN and self.dat_bac.get(self.muc[1], -9) > now):   # giữ đích cũ (chống lật)
                d = ban.duong_toi(self.muc[1])
                if d: return d, "toi_dat"
            ds0 = [o for o in cay if hop_le(o)]
            xau_cuoi = FARM_XAU_MEM and DAT_AN_TOAN and DAT_MOT_O   # DAT_MOT_O (mục 33, 13:03 HLM36 hốc dọc (1,3)..(1,6)): ô xau (hốc cụt / rìa) KHÔNG bị loại hẳn, chỉ xếp SAU (thử ô thường trước, bị thu_dat bác thì tới ô xau): hốc kín chỉ còn ô đầu hốc là ô đặt được
            if FARM_XAU_MEM and not xau_cuoi: ds0 = [o for o in ds0 if not xau(o)] or ds0
            muc_soi = {o for _, o in self.ks.nho.muc_tieu(None, toi)} if (SOI_SOM and self.ks is not None) else set()   # 1C: thùng Kính cho thấy có Bóng / Nước / Giày
            nho_ks = self.ks.nho if (SOI_SOM and SOI_RONG and self.ks is not None and self.ks.nho.vung is not None) else None
            def ro(o):   # SOI_RONG: ô đặt mà MỌI thùng tia chạm đều đã soi (trong vùng 5x5) và rỗng -> -1 điểm (thùng ngoài vùng soi = chưa biết: không tính rỗng)
                if nho_ks is None: return 0
                ch = [q for q in ban.vung(o, self.tam_minh) if q in thung and q != o]
                return -1 if ch and all(nho_ks.rong(q) for q in ch) else 0
            def uu(o): return (3 * len(muc_soi & set(ban.vung(o, self.tam_minh))) if muc_soi else 0) + ro(o)   # ô đặt mà tia chạm thùng mục tiêu: ưu tiên
            ds = sorted((cay[o][0] - ke_khoi(o) - uu(o) + (50 if xau_cuoi and xau(o) else 0), o) for o in ([o for o in ds0 if not tren_hang_bong(o)] or ds0))
            if DAT_AN_TOAN and ds:   # đợt 2a bước 9: thử đường rút TRƯỚC khi chọn ô (tại giờ tới nơi, mọi quả đã đặt tính trong te): ô bị bác nhớ 1,5 s -> hết đảo qua lại giữa 2 ô hỏng (B011506)
                ds = ds[:12]; duongs = {}
                for _, o in ds:
                    if self.dat_bac.get(o, -9) <= now: duongs[o] = (ban.duong_toi(o), cay[o][0])
                chon = None; bac = []
                for _, o in ds:
                    if o not in duongs or not duongs[o][0]: continue
                    t_den = now + PHAN_HOI + duongs[o][1] * ban.buoc
                    d2, ly2 = self._thu_dat_xa(o, t_den, dh, nuoc)
                    if d2 and DAT_TE_DUONG and any(q in te and te[q] - t_den < DAT_TE_MIN for q in d2): d2, ly2 = None, "te trên đường chạy"
                    if d2: chon = o; break
                    self.dat_bac[o] = now + 1.5; bac.append((o, ly2))
                self._dung_lai_cay(toi, now, te, nuoc)
                if bac and now - self.t_kd_log >= 1.0:
                    self.t_kd_log = now; v.dong.append(f"{now:.2f} dat_bac " + dumps_an({"o": [list(o) for o, _ in bac[:4]], "ly": [ly for _, ly in bac[:4]]}))
                ds = [(sc, o) for sc, o in ds if o == chon] if chon else []
            if ds:
                o = ds[0][1]; d = ban.duong_toi(o)
                if d:
                    v.log.append(f"tới {o} để đặt bóng phá thùng ({now:.1f}s)")
                    self.muc = ("dat", o, now); return d, "toi_dat"
        # 2b) NHAT_UU_TIEN (luật 40: món XA > AN_DO_R ô xếp SAU farm): không có việc farm thì đi lấy món xa gần nhất (đường không xuyên vùng nổ)
        if NHAT_UU_TIEN and FARM and self.do:
            ds = sorted((cay[o][0], o) for o in self.do if o in cay and o != toi and tot_n(o) and cay[o][1] == 0 and not trong_ban_kinh(o, toi)
                        and not (DEN_NHAT_S > 0 and self.den_nhat.get(o, -1) > now) and o not in ban.vinh)
            if ds and DI_MUOT and self.muc and self.muc[0] == "nhat" and self.muc[1] != ds[0][1]:   # giữ đích nhặt cũ (như món gần)
                cu = next((x for x in ds if x[1] == self.muc[1]), None)
                if cu is not None and cu[0] <= ds[0][0] + 1: ds = [cu] + [x for x in ds if x is not cu]
            if ds:
                o = ds[0][1]; d = ban.duong_toi(o)
                if d:
                    if not self.muc or self.muc[:2] != ("nhat", o):
                        v.log.append(f"đi nhặt món xa {self.do[o][0]} ở {o} ({len(d)} bước) ({now:.1f}s)"); v.dong.append(f"{now:.2f} di_nhat {list(o)} {self.do[o][0]} {len(d)} xa")
                    self.muc = ("nhat", o, now); return d, "nhat"
        # DI_MUOT: tuần / vòng chung bộ nhớ ô vừa rời (tu8 BLUEE 083701 14,8–16,6 s: tuần (13,4) <-> vòng (13,5) xen kẽ, thân nhấp lên xuống quanh mép ô), ưu tiên đích >= 2 bước và CÙNG CHIỀU đang đi
        vua_roi_c = {o for o, tt in self.vong_su if now - tt < 1.5} | set(self.lich_su[-3:]) if DI_MUOT else set()
        lc = self.di_o.lenh_cu if (DI_MUOT and self.di_o is not None) else None
        k_cu = lc[1] if (lc and lc[1] is not None and now - lc[0] < 0.35) else None
        def chieu(o):   # +1 bước đầu tới o cùng chiều phím đang giữ, −1 ngược chiều, 0 khác
            if k_cu is None: return 0
            xc = ban.xuyen_cuoi; dd = ban.duong_toi(o); ban.xuyen_cuoi = xc   # duong_toi ghi đè xuyen_cuoi: giữ nguyên
            if not dd: return 0
            k = HUONG.get((dd[0][0] - toi[0], dd[0][1] - toi[1]))
            return 1 if k == k_cu else (-1 if {k, k_cu} in ({LEN, XUONG}, {TRAI, PHAI}) else 0)
        noi_som = False
        def qua(o):   # MUOT_NOI_SOM: đường tới o đi qua đích tuần / vòng cũ (thân đi tiếp, không quay đầu)
            xc = ban.xuyen_cuoi; dd = ban.duong_toi(o); ban.xuyen_cuoi = xc
            return bool(dd) and self.muc is not None and tuple(dd[0]) == tuple(self.muc[1])
        # 3) đi tuần giữa các ô an toàn (không đứng im): ô cách 1–3 bước, >= 2 lối, xa máy; ngẫu nhiên có trọng số, tránh quay lại
        if DI_LIEN_TUC:
            noi_som = MUOT_NOI_SOM and self.muc and self.muc[0] in ("tuan", "vong") and self.muc[1] != toi and self.muc[1] in cay and cay[self.muc[1]][0] == 1 and now - self.muc[2] > 0.15   # còn 1 bước: chọn đích kế ngay (giữ đích >= 0,15 s chống lật)
            if not noi_som and self.muc and self.muc[0] == "tuan" and self.muc[1] != toi and self.muc[1] in cay and tot(self.muc[1]) \
               and not sat_no(self.muc[1]) and now - self.muc[2] < 2.0:
                d = ban.duong_toi(self.muc[1])
                if d: return d, "tuan"
            ung = [o for o in cay if o != toi and 1 <= cay[o][0] <= 3 and cay[o][1] == 0 and tot(o) and kc(o) >= xa
                   and ban.loi(o, toi) >= 2 and o not in self.lich_su[-3:] and (FARM_XAU_MEM or not xau(o))]
            if TUAN_TRANH_NO: ung = [o for o in ung if not sat_no(o)] or ung
            if FARM_XAU_MEM: ung = [o for o in ung if not xau(o)] or ung
            ung = [o for o in ung if not tren_hang_bong(o)] or ung
            if DI_MUOT: ung = [o for o in ung if o not in vua_roi_c and cay[o][0] >= 2] or [o for o in ung if o not in vua_roi_c] or ung
            if noi_som: ung = [o for o in ung if o != self.muc[1]] or ung
            if ung:
                w = [(ban.loi(o, toi) + min(kc(o), 6) * 0.5 + (1.0 if cay[o][0] >= 2 else 0)) for o in ung]
                if FARM_TUAN_THUNG and FARM and cho_suat and self.dia is not None:   # farm chủ động: còn suất + còn thùng mà chưa có ô đặt hợp lệ -> tuần nghiêng về ô SÁT thùng (chờ đúng chỗ)
                    thung_t = self.dia.thung() & ban.hop
                    if thung_t: w = [x + 3.0 * min(sum(1 for dc, dr in HUONG if (o[0] + dc, o[1] + dr) in thung_t), 2) for x, o in zip(w, ung)]
                if DI_MUOT: w = [max(0.2, x + 1.5 * chieu(o)) for x, o in zip(w, ung)]
                if noi_som: w = [x + (3.0 if qua(o) else 0.0) for x, o in zip(w, ung)]   # đi tiếp QUA đích cũ
                o = self.rng.choices(ung, weights=w)[0]; d = ban.duong_toi(o)
                if d:
                    self.lich_su = (self.lich_su + [toi])[-6:]; self.muc = ("tuan", o, now)
                    return d, "tuan"
        # 4) đợt 2a bước 6 (DI_CO_DICH): hết việc vẫn có đích, không đứng vô ích (luật 22): nới điều kiện tuần (cách máy >= 2, >= 1 lối, tới 6 bước), ưu tiên ô sát thùng (chờ suất bóng),
        # không quay lại ô vừa rời trong 1,5 s; không có ô nào khác thì buoc() lắc trong ô (_lac_trong_o)
        if DI_CO_DICH:
            thung_d = (self.dia.thung() & ban.hop) if self.dia is not None else ban.hop
            def kk(o): return sum(1 for dc, dr in HUONG if (o[0] + dc, o[1] + dr) in thung_d)
            if not noi_som and self.muc and self.muc[0] == "vong" and self.muc[1] != toi and self.muc[1] in cay and tot(self.muc[1]) and not sat_no(self.muc[1]) and now - self.muc[2] < 2.5:
                d = ban.duong_toi(self.muc[1])
                if d: return d, "vong"
            vua_roi = {o for o, tt in self.vong_su if now - tt < 1.5}
            ung = [o for o in cay if o != toi and 1 <= cay[o][0] <= 6 and cay[o][1] == 0 and tot(o) and not sat_no(o) and ban.loi(o, toi) >= 1 and o not in vua_roi]
            if DI_MUOT: ung = [o for o in ung if cay[o][0] >= 2 and o not in vua_roi_c] or [o for o in ung if o not in vua_roi_c] or ung   # mềm: hết ô thì lấy lại như cũ
            if ung:
                if noi_som: ung = [o for o in ung if o != self.muc[1]] or ung
                def diem(o): return ban.loi(o, toi) + min(kc(o), 6) * 0.5 + 1.5 * min(kk(o), 2) - 0.4 * cay[o][0] - (1.0 if tren_hang_bong(o) else 0.0) - (1.0 if xau(o) else 0.0) + (1.0 * chieu(o) if DI_MUOT else 0.0) + (3.0 if (noi_som and qua(o)) else 0.0)
                o = max(ung, key=diem); d = ban.duong_toi(o)
                if d:
                    self.vong_su = [(c, tt) for c, tt in self.vong_su if now - tt < 3.0] + [(toi, now)]; self.muc = ("vong", o, now)
                    return d, "vong"
        if noi_som and self.muc[1] != toi and tot(self.muc[1]):   # MUOT_NOI_SOM: không có đích kế thì đi nốt tới đích cũ (như tu9)
            d = ban.duong_toi(self.muc[1])
            if d: return d, self.muc[0]
        return None, None
