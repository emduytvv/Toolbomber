"""hang_so.py: MỌI hằng số / toạ độ nút / ngưỡng / công tắc môi trường của tool train né, gom một chỗ (dời từ nhin_ban, kinh_soi,
tim, dung_phong, nao ngày 15/12/2026; giá trị KHÔNG đổi). Thêm: đường dẫn (theo vị trí file này), PHIEN_BAN, hàm log.
Số đo game: ../../CO_CHE.md (đo 15/12/2026). Còn lại nằm trong hàm (không đặt tên): toạ độ cắt vùng ảnh của từng hàm nhìn
(nhin_ban.py / nhin_hud.py) và ngưỡng so mẫu cục bộ; muốn chỉnh thì sửa ngay trong hàm đó."""
import os, sys, time

# ---------------- đường dẫn (tính theo vị trí file này: train/chung/hang_so.py) ----------------
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # train/
D = GOC
MAU = os.path.join(GOC, "mau")
DU_LIEU = os.path.join(GOC, "du_lieu")                  # ngoài git (.gitignore)
GHI = os.path.join(DU_LIEU, "ghi")                      # ảnh + quyet_dinh.txt từng trận
LOG_DIR = os.path.join(DU_LIEU, "log")                  # log chạy theo ngày
TAI_LIEU = os.path.join(GOC, "tai_lieu")
BANG_DIEM = os.path.join(TAI_LIEU, "BANG_DIEM.md")      # cong_cu/cham_diem.py ghi vào đây
CAP_DIR = os.path.normpath(os.path.join(GOC, "..", "cap"))   # cap.py, phong.py, nhin.py (dùng chung với tool cặp)
if CAP_DIR not in sys.path: sys.path.insert(0, CAP_DIR)

# ---------------- bản code của não ----------------
PHIEN_BAN = "tu22"   # (17/12: tu12 + cửa an toàn NE_GOC, GHI_CHU "tu13"; tu12 = 16/12 17h: tu10 + MUOT_LAC_CHO/LAC_NHE/NE_LAI/RE_HOP + DAT_MOT_O + farm chủ động; GHI_CHU "tu11") đổi mỗi lần sửa thuật toán: bảng điểm (cong_cu/cham_diem.py) xếp theo bản

# ---------------- phím (mã Mac, KEYS.md) ----------------
LEN, XUONG, TRAI, PHAI, SPACE, F5 = 126, 125, 123, 124, 49, 96
RADAR, KHIEN_PLUS, KHIEN, KIM, DINH, BONG_DK, KHIEN_DOI, SAM = 83, 84, 85, 86, 87, 88, 89, 91  # số phụ 1–8
HUONG = {(0, -1): LEN, (0, 1): XUONG, (-1, 0): TRAI, (1, 0): PHAI}
PHIM_O = {1: 83, 2: 84, 3: 85, 4: 86, 5: 87, 6: 88}   # ô thanh vật phẩm 1–6 -> số phụ 1–6 (KEYS.md)
V_PHIM, SPACE_PHIM = 9, 49                           # bảng vật phẩm V (Kính soi): V mở / đóng, Space chọn + dùng

# ---------------- bàn ----------------
COT, HANG = 15, 13
# tường cố định map Dark Hero (đo 15/12/2026 trên ảnh Mac 800x632): đá xám 4 góc + chân bia mộ (chặn tia nước)
TUONG_CHAN = {(1, 1), (13, 1), (1, 11), (13, 11), (6, 4), (8, 4), (5, 5), (9, 5), (5, 7), (9, 7), (6, 8), (8, 8)}
# nửa trên bia mộ cao: chưa chắc đi được không -> không đi vào, nhưng KHÔNG coi là chặn nước (an toàn hơn)
TUONG_DI = TUONG_CHAN | {(6, 3), (8, 3), (6, 7), (8, 7)}
# Thuyền chiến 15: 4 trụ đá (thùng xếp cột 0 KHÔNG cố định: ảnh 0086.95 thấy thùng vỡ rơi đồ ở cột 0)
TUONG_THUYEN = {(1, 1), (13, 1), (1, 11), (13, 11)}
TRU_TAU = {(7, 4), (7, 5)}   # cột buồm giữa tàu (dải tối ở 0074.64): không đi vào, KHÔNG coi là chặn tia (chưa đo). nhin7: xem TAU_NHIN7
THAN_TAU = {(6, 6), (7, 6)}  # nhin7: thân tàu = vật cản cứng (BLUEE 20:56: chan (6,6) 73 s, (7,6) 112 s; (7,4) / (7,5) thì ĐI ĐƯỢC)

# ---------------- số đo game / thời gian (đổi được bằng biến môi trường cùng tên) ----------------
NO_SAU = float(os.environ.get("NO_SAU", "2.85"))    # bóng nổ 3 s sau khi đặt (người dùng); tool thấy trễ ~0,1 s
# nhin4: 0,6 -> 0,1 (phát lại BLUEE: nhớ 0,05 s ket 2,7 vs 0,3 s 4,0). Cũ 0.6
NUOC_LAU = float(os.environ.get("NUOC_LAU", "0.1"))  # tia nước còn trên ô bao lâu sau khi nổ / sau lần thấy cuối (tia ~0,5 s, 90% ≤ 0,64 s)
# thời gian đi 1 ô (s): ĐO LẠI 15/12/2026 chiều trên trận nhin2 (CO_CHE.md): đoạn đi thẳng ≥ 1,5 ô: BLUEE ~5 ô/s (0,2 s/ô),
# HLM36 ~6,5 ô/s (0,15 s/ô). Số 0,5 s/ô cũ là trung vị cả lúc đứng yên -> sai, bản nhin2 vì thế quá bi quan.
BUOC = float(os.environ.get("BUOC", "0.2"))
PHAN_HOI = 0.1                                       # trễ chụp -> bấm -> nhúc nhích (s), cộng vào lúc tới ô khi tính đường
TAM = int(os.environ.get("TAM", "15"))              # tầm nước giả định (Dark Hero ~ cả hàng)
GHI_MOI = 0.14                                       # giây giữa 2 ảnh ghi (tran.py)
TIA_LAU = 0.6        # tia nước còn trên ô sau lúc nổ (dự đoán; 90% <= 0,64 s)
BIEN_NO = float(os.environ.get("BIEN_NO", "0.6"))      # nhin5: 0,45 -> 0,6 (bom nổ sớm hơn te 0,15–0,2 s + trễ phím; phát lại: ket +0,2–2,8 s). Đi xuyên: phải rời ô trước te − BIEN_NO (bóng có thể nổ sớm hơn te ~0,25 s + trễ phím)
PHAT_XUYEN = 2.0     # mỗi ô xuyên = 2 bước: chỉ đi xuyên khi đường thật sự ngắn hơn hẳn / là đường duy nhất
BONG_KHUNG = 4       # bóng mới phải thấy >= 4 khung liền mới nhận (t0 vẫn = lần thấy đầu)
TAM_DAU = int(os.environ.get("TAM_DAU", "4"))
# tầm bóng máy lúc đầu trận; sau đó max(đo được cả trận), sàn 8 từ 30 s, 14 từ 50 s (phân tích BLUEE)
TAM_SAN = [tuple(map(int, x.split(":"))) for x in os.environ.get("TAM_SAN", "30:8,50:14").split(",") if ":" in x]  # (giây, tầm tối thiểu)
BUOC_NICK = {"hlm36": 0.17, "bluee": 0.22}   # s/ô theo nick (đo 0,15 / 0,2) + biên trễ
TAM_MINH = int(os.environ.get("TAM_MINH", "2"))   # tầm bóng của mình đầu trận (người dùng chốt 16/12: cả 2 nick = 2 ô; nao cộng +1 mỗi bình Nước nhặt được). Env TAM_MINH=3 = giả định cũ (tu8)
# NHAT_ULTRA (17/12, NGUOI_DUNG_CHOT 47; GHI_CHU "Nhặt Ultra (luật 47, 17/12)"): Nhím tím đầu lâu = Ultra, nhặt là Sức nước lên trần (8) ngay -> ƯU TIÊN SỐ 1 sau né, mọi khoảng cách
# (qua cửa an toàn như mọi lệnh đi); Nước đã trần thì bỏ. Nhận hình: mau/do_ultra.png (DO_LECH, ngưỡng DO_NGUONG_ULTRA); Kính soi thấy trong thùng: loại "ultra" (mau/soi_ultra.png).
# MẶC ĐỊNH BẬT (đo: GHI_CHU). "0" = y hệt trước (không tìm mẫu Ultra, DO_TOT 3 món; Ultra qua Kính soi vẫn là "la" = ô cấm). Cần NHAT_UU_TIEN (xét ô tới được mọi khoảng cách).
NHAT_ULTRA = os.environ.get("NHAT_ULTRA", "1") != "0"
DO_NGUONG_ULTRA = float(os.environ.get("DO_NGUONG_ULTRA", "0.7"))   # đo kho 17/12: Ultra 242 / 244 >= 0,7; 8,5 nghìn ô món khác (cả Quỷ tím) <= 0,46
# NHAT_KIM / NHAT_KINH_DUONG / DAY_LA_SAN (17/12, NGUOI_DUNG_CHOT 49; GHI_CHU "Nhặt Kim + Kính tiện đường + món đầy (luật 49, 17/12)"). MẶC ĐỊNH BẬT từ 17/12 (đo: GHI_CHU); "0" = y hệt trước (tắt từng công tắc được).
#  NHAT_KIM: Kim rơi (hình "quạt xanh", mau/do_kim.png) = ƯU TIÊN NHƯ ULTRA (số 1 sau né, mọi khoảng cách) tới khi đủ: mang vào 1 Kim (ô 4), nhặt tới trần 2 hoặc 3 (chưa rõ). Nao đọc số xN HUD ô 4:
#   sau mỗi lần nhặt Kim mà số KHÔNG tăng (chờ KIM_CHO_S) = đã trần -> log + ngưng nhặt Kim trận đó; số đọc được >= KIM_TRAN thì cũng là trần.
#  NHAT_KINH_DUONG: Kính soi rơi (hình "xe xanh trắng", mau/do_kinh.png) chỉ lấy TIỆN ĐƯỜNG (nằm trên / sát đường đang đi, lệch <= 1 ô, tốn thêm <= KINH_VONG bước); KINH_DUNG_LAI: nhặt xong mở lại máy Kính (bảng V) để dùng.
#  DAY_LA_SAN: món đã ĐẦY (Bóng 9 / Nước 8 / Giày 10, Ultra khi Nước 8, Kim khi trần) KHÔNG là đích, trên đường coi như sàn (không né, không vòng; không bị coi là ô cấm).
NHAT_KIM = os.environ.get("NHAT_KIM", "1") != "0"
NHAT_KINH_DUONG = os.environ.get("NHAT_KINH_DUONG", "1") != "0"
# NHAT_QUY_DO (người dùng thêm vào mục 49): QUỶ ĐỎ (mặt quỷ đỏ, mắt tím, lưỡi xanh; mau/do_quydo.png) = TỐC lên trần 10 ngay -> ƯU TIÊN như Ultra / Kim (mọi khoảng cách); Giày đã trần thì bỏ.
#  Quỷ tím (mặt tím mắt xanh) và Quỷ xanh lá vẫn là món HẠI, CẤM. PC: Quỷ đỏ còn ĐÁ ĐƯỢC BÓNG (chưa làm luật đá bóng, chỉ ghi lại nếu thấy trong dữ liệu).
NHAT_QUY_DO = os.environ.get("NHAT_QUY_DO", "1") != "0"
DO_NGUONG_QUYDO = float(os.environ.get("DO_NGUONG_QUYDO", "0.8"))   # đo 17/12: Quỷ đỏ thật kho 15 / 15 >= 0,91, quét toàn bàn 71 ô-khung >= 0,859 (xem bằng mắt: đều thật); Quỷ tím (cao nhất 0,73) / xanh lá / ô khác < 0,8 (ca 0,79–0,95 là Quỷ đỏ thật ở ô kề)
DAY_LA_SAN = os.environ.get("DAY_LA_SAN", "1") != "0"
DO_NGUONG_KIM = float(os.environ.get("DO_NGUONG_KIM", "0.85"))     # đo kho 17/12: Kim thật 46 / 46 >= 0,91; ô món khác cao nhất 0,79 (các ca > 0,79 đều là Kim thật nằm ở ô kề)
DO_NGUONG_KINH = float(os.environ.get("DO_NGUONG_KINH", "0.75"))   # đo kho 17/12: Kính thật 123 / 124 >= 0,8 (thấp nhất 0,785); ô món khác < 0,5 (ca cao hơn là Kính thật ở ô kề)
KIM_TRAN = int(os.environ.get("KIM_TRAN", "3"))        # số Kim tối đa cầm được (người dùng: 2 hoặc 3, chưa rõ); đọc HUD ô 4 >= KIM_TRAN là trần chắc chắn
KIM_CHO_S = float(os.environ.get("KIM_CHO_S", "3.0"))  # s: sau khi nhặt Kim chờ HUD ô 4 tăng (3.0.0 số xN cập nhật chậm); hết hạn mà số không tăng = trần
KINH_VONG = int(os.environ.get("KINH_VONG", "2"))      # bước: Kính tiện đường được tốn thêm tối đa chừng này so với đường đang đi (lệch 1 ô = bước sang rồi về = 2)
KINH_DUNG_LAI = os.environ.get("KINH_DUNG_LAI", "1") != "0"   # nhặt Kính rơi xong: mở lại máy Kính (bảng V) 1 lần để dùng (chưa thử thật: nếu bảng V không có Kính thì tự thôi, đóng bảng)
DO_TOT = ("giay", "bom", "nuoc") + (("ultra",) if NHAT_ULTRA else ()) + (("kim",) if NHAT_KIM else ()) + (("quydo",) if NHAT_QUY_DO else ())   # đồ nhặt (người dùng: Giày tốc độ, Bom thêm bóng, Nước tầm nước; + Ultra khi NHAT_ULTRA, + Kim khi NHAT_KIM)

# ---------------- công tắc nhin4 (người dùng thích 1 công tắc bật / tắt; env = "0" là tắt) ----------------
KINH_SOI = os.environ.get("KINH_SOI", "1") != "0"     # dùng Kính soi qua bảng V đầu trận (chỉ nick có món; HLM36 không có)
DI_LIEN_TUC = os.environ.get("DI_LIEN_TUC", "1") != "0"  # yên thì đi tuần giữa các ô an toàn (người dùng: đứng im dễ bị kill)
DI_XUYEN = os.environ.get("DI_XUYEN", "1") != "0"        # BFS theo thời gian: CÓ THỂ đi qua ô chưa tới giờ nổ (không bắt buộc)
FARM = os.environ.get("FARM", "1") != "0"                # đặt bóng phá thùng + nhặt đồ (Giày / Bom / Nước); False = tắt hẳn phần B
BOM_AN = os.environ.get("BOM_AN", "1") != "0"            # suy bom ẩn dưới mũ / người từ làn Radar chữ thập
KEO_CHAT = os.environ.get("KEO_CHAT", "1") != "0"        # keo_dai_tia: mép chỉ tính theo HƯỚNG tia
LOC_MU_DIEM = os.environ.get("LOC_MU_DIEM", "1") != "0"  # ke_dich: xoá ĐIỂM mũ đỏ thay vì bỏ máy quanh mũ

# ---------------- công tắc nhin5 (15/12/2026 tối; env = "0" là tắt, về hành vi nhin4) ----------------
NEN_RADAR_DONG = os.environ.get("NEN_RADAR_DONG", "1") != "0"   # nền Radar: bỏ ô quanh người lúc lấy nền; làn giả liên tục > NEN_LAN_GIA s thì cập nhật nền ô đó
NEN_LAN_GIA = float(os.environ.get("NEN_LAN_GIA", "3.6"))        # s: làn Radar liên tục lâu hơn bóng sống (NO_SAU + 0,75) mà hàng / cột không có bom thật = giả
BOM_AN_HAN = float(os.environ.get("BOM_AN_HAN", "3.5"))          # s: bom ẩn suy từ Radar chỉ tin tối đa chừng này (không reset khi nhấp nháy); 0 = tắt hạn
NHO_NO = os.environ.get("NHO_NO", "1") != "0"                    # nhớ bóng đã nổ: cả vùng nổ (theo tầm) nguy hiểm tới t_nổ + TIA_LAU + 0,1 dù không thấy nước
DICH_BO_TEN_MINH = os.environ.get("DICH_BO_TEN_MINH", "1") != "0"  # ke_dich: bỏ khối đỏ ở đầu / chân mọi nhân vật đội mũ đỏ (nhãn tên mình -> máy giả)
CHAN_VINH_CUNG = os.environ.get("CHAN_VINH_CUNG", "1") != "0"    # ô học chặn vĩnh viễn (chan_vinh) là vật cản cả khi bo_hoc
HOP_KHI_RADAR = os.environ.get("HOP_KHI_RADAR", "1") != "0"      # Radar đang hiện: khoi() không thêm ô hộp mới (chỉ xoá)
FARM_TRANH_XAU = os.environ.get("FARM_TRANH_XAU", "1") != "0"    # tuan / toi_dat tránh hốc cụt (lối <= 1), rìa bàn, hàng / cột có bóng máy
DAT_TE_DUONG = os.environ.get("DAT_TE_DUONG", "1") != "0"        # đặt bóng: cấm khi te trên đường chạy thoát < DAT_TE_MIN (thay "không có te nào trong 4 ô")
DAT_TE_MIN = float(os.environ.get("DAT_TE_MIN", "1.5"))
DAT_MOT_O = os.environ.get("DAT_MOT_O", "1") != "0"   # 16/12 13:1x (người dùng chốt mục 33): hốc kín 4 ô, tầm 2: đặt ở 1 đầu thì còn 1 ô an toàn ở đầu kia = ĐỦ; Ban.thu_dat cho đặt khi có >= 1 ô an toàn tới kịp (trước: đòi >= 2). 0 = đòi >= 2 như tu10
HANG_MO_DAT = os.environ.get("HANG_MO_DAT", "1") != "0"   # 16/12 14:xx (farm chủ động; cần MO_HOC): nick đứng THẬT (không đoán) ở hốc hàng 0–1 được đặt bóng phá thùng: ô trú an toàn cũng được ở hàng 0–1 (ô sàn hang_mo). Trước: hang_mo => cấm đặt bóng + ô trú phải hàng >= 2 => hốc xuất phát (5,0) (9,0) (7,1): quả đầu trung vị 57 / 69 s (226 trận-nick 16/12). 0 = như tu10
FARM_TUAN_THUNG = os.environ.get("FARM_TUAN_THUNG", "1") != "0"   # farm chủ động: còn suất + còn thùng mà chưa có ô đặt hợp lệ thì "đi tuần" nghiêng về ô SÁT thùng (chờ đúng chỗ, hết vùng nguy hiểm là đặt ngay) thay vì ô ngẫu nhiên. 0 = như tu10
SOI_RONG = os.environ.get("SOI_RONG", "1") != "0"   # mục 32: thùng TRONG vùng Kính soi (5x5, `kinh_soi.SOI_R`) mà không hiện đồ = rỗng: ô đặt chỉ chạm thùng rỗng xếp sau 1 điểm (thùng ngoài vùng = chưa biết, KHÔNG hạ). 0 = không phân biệt
# ---------------- FARM CHỦ ĐỘNG + NHẶT ƯU TIÊN (17/12/2026; NGUOI_DUNG_CHOT 39–40; GHI_CHU mục "Farm chủ động + nhặt (17/12)") ----------------
# Thứ tự việc lúc yên (luật 40): NÉ > món GẦN (<= AN_DO_R 7 ô) > FARM > món XA (> 7 ô) > tuần. Mọi lệnh đi vẫn qua cửa an toàn nao/cua_goc.duyet_lenh (NE_GOC) ở cuối NaoNe.buoc.
# MẶC ĐỊNH BẬT cả hai từ 17/12 ~01h (đo: GHI_CHU mục trên). Cả hai "0" = y hệt tu12 (phần farm / nhặt / nhận diện món); NHAT_UU_TIEN còn: đếm món nhặt theo vết thân (nao._vet_than / _dem_nhat).
FARM_CHU_DONG = os.environ.get("FARM_CHU_DONG", "1") != "0"   # nao.viec_yen: ô đặt = ô mà TIA (tầm mình) chạm >= 1 thùng MỚI (chưa nằm trong tia bóng nào đang có), không chỉ ô kề thùng;
                                                              # đã có bóng mình đang chờ nổ thì quả thêm CHỈ ở chỗ nhiều thùng (thùng mới >= 2 hoặc >= FARM_CUM thùng trong 5x5); bỏ chặn "nước trong 2 ô"
                                                              # (thu_dat đã tính nước trên đường rút), máy chỉ chặn khi kề (< 2 ô, luật 38), xét ô đặt tới FARM_XA bước (BFS) thay vì 8
FARM_CUM = int(os.environ.get("FARM_CUM", "4"))     # thùng trong khối 5x5 quanh ô đặt: từ chừng này là "chỗ nhiều thùng" (được thêm quả khi bóng mình còn đang chờ nổ)
FARM_XA = int(os.environ.get("FARM_XA", "14"))      # bước: ô đặt xa nhất được xét (BFS tối đa 14)
FARM_TAM = float(os.environ.get("FARM_TAM", "0.38"))  # ô: chỉ đặt ở ô đang đứng khi tâm thân cách tâm ô <= chừng này (mỗi trục); lệch hơn (sát mép, đang đi qua) thì không đặt ở đó (game có thể tính thân ở ô kề)
NHAT_UU_TIEN = os.environ.get("NHAT_UU_TIEN", "1") != "0"   # (1) nhặt MỌI Bóng / Nước / Giày chưa FULL (9 / 8 / 10) thấy được: món gần không còn bị bỏ vì máy cách < 2 ô (luật 38), món xa (> AN_DO_R) đi lấy SAU farm;
                                                            # (2) nhận diện Nước ngưỡng DO_NGUONG_NUOC (0,7) thay 0,8 (đo kho 16/12: Nước bắt 34 % -> 97 %, 0 nhầm trên 5,6 nghìn ô món khác / không phải món)
DO_NGUONG_NUOC = float(os.environ.get("DO_NGUONG_NUOC", "0.7"))
KS_BO_NICK = tuple(x for x in os.environ.get("KS_BO_NICK", "hlm36").split(",") if x)   # nick không có Kính soi: không mở bảng V
LOG_XUYEN_GON = os.environ.get("LOG_XUYEN_GON", "1") != "0"      # log "đi xuyên" gọn: chỉ khi biên nhỏ nhất < 0,8 s, tối đa 1 dòng / s

# ---------------- công tắc nhin6 (15/12/2026 đêm; env = "0" là tắt, về hành vi nhin5; chi tiết: tai_lieu/nhat_ky/20261215_toi.md mục 9) ----------------
KET_THOAT = os.environ.get("KET_THOAT", "1") != "0"              # tim_cho: hết đường mà te(tu) < KET_TE_MAX thì BFS lại biên nhỏ, không cấm ô cam te > t + 0,3, chọn ô ngoài trục tia gần nhất
KET_TE_MAX = float(os.environ.get("KET_TE_MAX", "1.0"))          # s: te(thân) − t nhỏ hơn mức này mới vào chế độ thoát gấp
KET_BIEN_NO = float(os.environ.get("KET_BIEN_NO", "0.25"))       # s: BIEN_NO của BFS thoát gấp
TOI_ML_CAM = os.environ.get("TOI_ML_CAM", "1") != "0"            # _o_dung: toi cũ ở hàng < 2 mà p_y >= 2,0 thì ép toi = ô theo p (bỏ hysteresis ở vùng cấm)
RADAR_GIA_CHAT = os.environ.get("RADAR_GIA_CHAT", "0") != "0"    # nhin7: MẶC ĐỊNH TẮT (làm Radar mù: độ phủ 0,64 -> 0,13; _bo_lan_co_lap cũng bỏ làn thật cô lập). _nen_dong: lan_t0 chỉ reset khi ô tắt > 1 s; ô thân không được miễn; làn Radar cô lập (không ô Radar kề, không bóng cùng hàng / cột) bỏ ngay
DAT_DUNG_YEN = os.environ.get("DAT_DUNG_YEN", "1") != "0"        # đặt bóng: thả phím đi lúc bấm Space, chỉ đặt khi đứng yên (|dp| < DAT_DP trong 0,2 s), ô bóng = ô thật int(p)
DAT_DP = float(os.environ.get("DAT_DP", "0.1"))                  # ô: dịch chuyển tối đa của p trong 0,2 s coi là đứng yên
DAT_CHO_MAX = float(os.environ.get("DAT_CHO_MAX", "0.5"))        # s: chờ đứng yên tối đa rồi đặt luôn (phím đã thả)
BONG_GAN_NGUOI = os.environ.get("BONG_GAN_NGUOI", "1") != "0"    # nhin_ban.bong_va_nuoc: bóng đặc kề chân không bị xoá cùng "cánh xanh" quanh mình (gốc lỗi 119,26 s BLUEE)
BONG_KIEU2 = os.environ.get("BONG_KIEU2", "1") != "0"            # nhin_ban.bong_va_nuoc: nhận kiểu bóng thứ 2 (R <= 128, trắng <= 0,12, e5 >= 100, không thuộc khối nước dài)
PHAT_HOC = float(os.environ.get("PHAT_HOC", "2.5"))              # tim_cho: cộng vào điểm đích hốc (<= 1 lối) / hành lang cụt, cả khi còn Kim; 0 = tắt
DUNG_KHIEN = os.environ.get("DUNG_KHIEN", "0") != "0"          # người dùng 15/12 tối: CHƯA dùng khiên, tập né trước. Tắt: không bấm khiên, chỉ ghi "lẽ ra khiên" (đếm tình huống)
KHIEN_THAT = os.environ.get("KHIEN_THAT", "1") != "0"            # _khien: chỉ bấm khi duong None hoặc len(duong)*buoc > te − now + 0,15; khien_doi không có trên thanh -> None; Radar không bấm khi đang nhốt
PHIM_MON_THAT = os.environ.get("PHIM_MON_THAT", "1") != "0"   # 17/12 (GHI_CHU "Trúng sớm đầu trận"): món KHÔNG có trên thanh 1–6 (đọc >= 2 lần, thanh nhận được >= 2 món) thì KHÔNG bấm phím mặc định. Lỗi: BLUEE từ tu13 mang bộ BOT 2000 (ô 1 = Bóng điều khiển), não vẫn bấm "Radar" = phím ô 1 mỗi 30 s -> thả bóng điều khiển dưới chân, Space kế tiếp kích nổ gần mình = trúng đầu trận. 0 = như tu16
FARM_XAU_MEM = os.environ.get("FARM_XAU_MEM", "1") != "0"        # viec_yen: xau() chỉ xếp sau (mềm), không loại
DEN_NHAT_S = float(os.environ.get("DEN_NHAT_S", "20"))           # s: đích nhặt bị chặn (chan) vào danh sách đen; 0 = tắt
DEM_NHAT_BIEN = os.environ.get("DEM_NHAT_BIEN", "1") != "0"      # đếm nhat khi đồ đích biến mất lúc toi == đích
BONG_NGAY = os.environ.get("BONG_NGAY", "1") != "0"              # cap_nhat: bóng raw >= 2 khung nằm trên duong / kề toi coi là vật cản ngay (không chờ BONG_KHUNG)

# ---------------- công tắc nhin7 (15/12/2026 tối, sau phân tích trận 20:56; env = "0" là tắt, về hành vi nhin6; chi tiết: tai_lieu/nhat_ky/20261215_toi.md mục 10) ----------------
NEN_KHONG_RADAR = os.environ.get("NEN_KHONG_RADAR", "1") != "0"  # _nen_dong: KHÔNG ghi đè nền Radar bằng ảnh đang có overlay Radar (30 s sau mỗi lần bấm), trừ ô vừa mất thùng
BONG_CHAC_GIU = os.environ.get("BONG_CHAC_GIU", "1") != "0"      # Ban.cap_nhat: bóng đã chắc (>= 1 s) mà chập chờn không mất cờ "chắc" (HLM36 tự nhốt 26,7 s)
NO_SOM_NUOC = float(os.environ.get("NO_SOM_NUOC", "0.5"))        # s: ô bóng nằm trong nước chỉ coi là "đã nổ" khi t >= t0 + NO_SAU − mức này (nước kề / mũ kéo dài không làm bóng nổ sớm, HLM36 chết 65,5 s); < 0 = tắt
BONG_NOI = float(os.environ.get("BONG_NOI", "1.0"))              # s: bóng hiện lại cùng ô trong chừng này giây nối vào bóng cũ (giữ t0), không thành ô "chờ" mới; 0 = tắt
HOP_BEN = os.environ.get("HOP_BEN", "1") != "0"                  # _cap_nhat_hop: dựng hộp tự do HOP_DAU s đầu sau t_dk; radar_hien = làn >= 2 ô liền; Radar hiện chỉ chặn THÊM hộp ở ô có làn
HOP_DAU = float(os.environ.get("HOP_DAU", "2.0"))                # s sau khi điều khiển được: dựng hộp không kể Radar; Radar lần đầu bấm sau t_dk + chừng này
TAU_NHIN7 = os.environ.get("TAU_NHIN7", "1") != "0"              # Thuyền chiến 15: (7,4),(7,5) đi được; (6,6),(7,6) vật cản cứng (THAN_TAU)
HOC_MOI_S = float(os.environ.get("HOC_MOI_S", "2.0"))            # s: bo_hoc không bỏ chặn ô vừa học < chừng này giây; 0 = tắt (ô học quên sau 3 s: 3,0 sẽ làm bo_hoc vô dụng, nên dùng 2,0)
TUAN_TRANH_NO = os.environ.get("TUAN_TRANH_NO", "1") != "0"      # viec_yen: đích tuan / toi_dat không sát ô vừa nổ / te < TUAN_TE s; tam >= 8 tránh hàng / cột có bom
TUAN_TE = float(os.environ.get("TUAN_TE", "1.5"))
QUAN_TINH = os.environ.get("QUAN_TINH", "1") != "0"              # _huong_di / than: đổi hướng ngược thì nhả phím 1 khung; than tính theo p + v·QUAN_T
QUAN_T = float(os.environ.get("QUAN_T", "0.25"))                 # s: dự báo vị trí p + v·QUAN_T
NHOT_KHONG_KHIEN = os.environ.get("NHOT_KHONG_KHIEN", "1") != "0"  # _bi_nhot: vòng khiên "S" (bb cao chỉ ~0,3 s) không tính là nhốt: Kim chỉ bấm khi nhốt liên tục >= NHOT_BEN s; sau bấm Kim đọc HUD ô 4 (log kim_tieu / kim_khong_tieu)
NHOT_BEN = float(os.environ.get("NHOT_BEN", "0.4"))              # s: nhốt liên tục tối thiểu trước khi bấm Kim (vòng khiên "S" của xHyo chỉ 0,26–0,38 s; nhốt thật >= 0,5 s, bọt vỡ sau ~1,7 s)

# ---------------- công tắc ĐỢT 1 (tu1, 16/12/2026; "0" = tắt) ----------------
# TU_DUY = công tắc TỔNG: TU_DUY=0 thì mọi nhánh mới (SAN_TRUOC, SOI_SOM, PHANH_SOM, DIO_XUNG) tắt, não quyết định y hệt nhin7.
# Công tắc từng nhánh chỉ có tác dụng khi TU_DUY bật. Tham số chỉnh của từng nhánh (SOI_*, DIO_*, KHAI_DU_RUT) nằm trong file nhánh đó.
TU_DUY = os.environ.get("TU_DUY", "1") != "0"
def _cong(ten, mac="1"): return TU_DUY and os.environ.get(ten, mac) != "0"
SAN_TRUOC = _cong("SAN_TRUOC")      # 1B: đọc địa hình trước (bố cục gốc 138 khối, tàu giữa bàn là hình vẽ đè lên khối) + nhận mình trên mép: hết húc (5,5) (5,6)
# BAN_HOC (16/12 tối, nhan_dien/ban_hoc.py; GHI_CHU "Nhận diện bàn + thân: số đo 16/12"): BÀN map-agnostic, KHÔNG gán cứng: học mẫu sàn theo vết đi + tương phản đáy khối,
# cứng / thùng theo tia nước, nhớ qua các trận cùng map (du_lieu/ban_hoc/<map>.json). Dùng cho map KHÁC Thuyền chiến 15 (xk3, gd10, map lạ) thay cách đọc khối theo màu tc15 + 4 trụ gán cứng.
# BAN_HOC_TC15=1: dùng cả cho Thuyền chiến 15 (mặc định 0: tc15 vẫn DiaHinh gán cứng, chính xác hơn: ban_hoc ~90 % so 100 %). BAN_HOC=0: về như tu11.
BAN_HOC = TU_DUY and os.environ.get("BAN_HOC", "1") != "0"
# MAY_NEN (16/12 tối, nhan_dien/may_nen.py): nhận MÁY theo NỀN (ô sàn khác mẫu sàn, mảng cỡ nhân vật) thay chữ tên đỏ của ke_dich (Đấu trường không hiện tên máy: bộ nhãn tay 14 khung / 45 máy:
# ke_dich bắt 44 %, đúng 30 %; may_nen bắt 71 %, đúng 90 %). Cần mẫu sàn của BanHoc (nao chạy 1 BanHoc nền cả khi map dùng DiaHinh). 0 = về ke_dich.
MAY_NEN = TU_DUY and os.environ.get("MAY_NEN", "1") != "0"
# THAN_RIENG (16/12 tối, nhin_ban.toi_o_vien): phòng riêng (tap1) KHÔNG có nick bạn nên toi_o_vien không bao giờ có "mũ bạn đủ thấp" làm điều kiện -> trả None -> đứng hàng 0–1 (mũ bị mép bàn cắt, mất mũi tên) là MẤT DẤU tới khi tự đi xuống
# (đo 16/12: 14 / 77 lượt tap1 không thấy mình > 2 s đầu trận, tối đa 58 s). 1 = ở phòng riêng nhận mũ đỏ duy nhất bị cắt làm mình. Chỉ có tác dụng khi PHONG_RIENG (tap1). 0 = như tu11.
THAN_RIENG = TU_DUY and os.environ.get("THAN_RIENG", "1") != "0"
BAN_HOC_TC15 = BAN_HOC and os.environ.get("BAN_HOC_TC15", "0") != "0"
SOI_SOM = _cong("SOI_SOM")          # 1C: Kính soi dùng NGAY từ giây 0 (sau khi thu đủ nền Radar), đọc con trỏ, nhớ món cả bàn; ghi đề xuất khai cuộc (chưa thi hành)
PHANH_SOM = _cong("PHANH_SOM")      # 1D: phanh sớm trước tia (nao/di_o.py): dừng đúng tâm ô, bác bước làm thân chạm tia
DIO_XUNG = _cong("DIO_XUNG")        # 1D: cho phép xung ngắn (bấm mũi tên rồi nhả sau xung_s) để căn tâm; tran.py thi hành qua v.bam. Chỉ có tác dụng khi PHANH_SOM bật. DI_MUOT bật (mặc định) thì KHÔNG xung (di_o.XUNG)
# CHẶN CỨNG (16/12/2026, HLM36 015552: húc thùng X thật 50 s vì DiaHinh tưởng (3,7) là sàn): giữ phím tới ô kế mà thân không tiến = ô đó chặn TẠM, mọi việc (nao._bi_chan)
CHAN_CUNG = os.environ.get("CHAN_CUNG", "1") != "0"             # 0 = tắt
CHAN_CUNG_T = float(os.environ.get("CHAN_CUNG_T", "0.8"))        # s: giữ ý định đi vào cùng 1 ô kế chừng này mà thân tiến < CHAN_CUNG_TIEN thì đánh dấu chặn (đo lô 01:xx: 0,3–0,5 s báo nhầm khi thân khởi động từ đứng yên)
CHAN_CUNG_GIU = float(os.environ.get("CHAN_CUNG_GIU", "0.4"))    # s: phím hướng ô kế phải được giữ ít nhất chừng này (và >= 40% thời gian) trong lúc đó
CHAN_CUNG_TIEN = float(os.environ.get("CHAN_CUNG_TIEN", "0.1"))  # ô: thân tiến theo hướng ô kế < chừng này = không tiến
CHAN_CUNG_KIN = os.environ.get("CHAN_CUNG_KIN", "1") != "0"      # chặn tạm mà cả 4 ô kề thân đều bị chặn tạm (kín hẳn) thì mỗi ô chỉ chặn CHAN_CUNG_S s (không lên 20 / 30 / 40 s): thùng bị máy phá thì thử lại sớm, không kẹt 40 s. 0 = tắt
CHAN_CUNG_S = float(os.environ.get("CHAN_CUNG_S", "10"))         # s: chặn tạm lần đầu (lần n: n × chừng này, tối đa 40 s); ô tới được / hết hạn thì thử lại
# ĐẨY THÙNG (16/12/2026, người dùng chốt: NGUOI_DUNG_CHOT mục 21; thay luật cũ "không đẩy thùng" CHỈ cho trường hợp xuất phát bị kín). Cần DiaHinh (SAN_TRUOC).
DAY_THUNG = _cong("DAY_THUNG")      # bị kín (vùng đi được <= DAY_VUNG_KIN ô, không bóng / tia tới): giữ phím hướng thùng X mà sau nó là sàn trống để ĐẨY mở đường (nao/day_thung.py). 0 = y hệt không có
DAY_GIU_S = float(os.environ.get("DAY_GIU_S", "1.5"))        # s: giữ phím tối đa chờ thùng / thân bắt đầu dịch (CHƯA đo thật); hết hạn mà chưa dịch = "không đẩy được"
DAY_VUNG_KIN = int(os.environ.get("DAY_VUNG_KIN", "3"))      # ô: vùng đi được (không đẩy) <= chừng này mới coi là kín (hốc hàng 0 = 3 ô, ô (4,7) (10,7) = 1 ô; 4 ô như (1,5) vẫn đặt bóng / đi tuần như cũ)
DAY_DICH = float(os.environ.get("DAY_DICH", "0.25"))         # ô: thân tiến theo hướng đẩy >= chừng này = thùng / thân bắt đầu dịch (nhiễu vị trí ~0,13 ô)
DAY_XONG = float(os.environ.get("DAY_XONG", "0.7"))          # ô: thân tiến >= chừng này thì thả phím, tính "đẩy được" (thân vào ô thùng cũ; thả sớm để khỏi đẩy thùng thêm ô nữa vì thân còn trôi)
DAY_HOAN_S = float(os.environ.get("DAY_HOAN_S", "1.2"))      # s: đã dịch mà không tới DAY_XONG trong chừng này thì chốt (>= 0,5 ô: đẩy được; kém hơn: hụt)
DAY_LECH = float(os.environ.get("DAY_LECH", "0.12"))         # ô: lệch tâm ô (trục ngang với hướng đẩy) cho phép khi bắt đầu giữ; hơn thì căn tâm tối đa 0,6 s
DAY_NHO_S = float(os.environ.get("DAY_NHO_S", "60"))         # s: (thùng, hướng) "không đẩy được" nhớ chừng này trong trận (hụt trước 3 s đầu chỉ nhớ 1 s: có thể do chưa điều khiển được)
DAY_HUT_TAT = int(os.environ.get("DAY_HUT_TAT", "3"))          # hụt liền chừng này lần (chưa lần nào được) thì tắt đẩy thùng cả trận, chuyển sang đi lại / lắc trong vùng kín (16/12: HLM36 hụt 17/19, thân đứng im tiến 0,00)
DAY_BEN = _cong("DAY_BEN")           # 16/12: "dịch / xong" chỉ tính khi >= 2 khung thật liền vượt ngưỡng + "tut_lai" + kết theo tiến hiện tại (khung nhiễu 015552). 0 = như tu2 gốc (1 khung, tien_max)
DAY_NHO_MOI = _cong("DAY_NHO_MOI")   # 16/12: nhớ hụt theo chữ ký bàn quanh thùng + DAY_NHO_S. 0 = như tu2 gốc (nhớ 1 s trước 3 s đầu, 15 s sau; thử lại cùng thùng mỗi ~1,7 s)
DAY_LAC = _cong("DAY_LAC")           # 16/12: kín + hết hướng đẩy + viec_yen không việc thì đi qua lại / lắc trong vùng (DayThung.lac). 0 = đứng chờ như tu2 gốc. DAY_HUT_TAT=0 = không bao giờ tắt đẩy vì hụt liền
DAY_TOI_DA = int(os.environ.get("DAY_TOI_DA", "8"))          # số lần đẩy tối đa mỗi trận (chống lặp vô hạn)
DAY_T_MIN = float(os.environ.get("DAY_T_MIN", "0.3"))        # s: không đẩy trước chừng này (chưa nhận ra mình / địa hình)
DAY_HOC = os.environ.get("DAY_HOC", "1") != "0" and TU_DUY   # 17/12 luật 41 (NGUOI_DUNG_CHOT): HỐC 1 ô bốn mặt chặn (vùng đi được = 1, không mặt nào là bóng / người) mà có thùng X với ô sau trống thì ĐẨY, không đứng chờ: trong hốc bỏ giới hạn DAY_TOI_DA + "tắt vì hụt liền" (DAY_HUT_TAT), nhớ hụt chỉ DAY_HOC_NHO_S. 0 = y hệt trước
DAY_HOC_NHO_S = float(os.environ.get("DAY_HOC_NHO_S", "12"))  # s: trong hốc, (thùng, hướng) hụt nhớ chừng này (thường: 60 s / tới khi bàn đổi); đứng chờ 40 s+ đắt hơn thử lại
DAY_HOC_TOI_DA = int(os.environ.get("DAY_HOC_TOI_DA", "12"))  # số lần giữ phím tối đa MỖI TRẬN trong hốc (ngoài DAY_TOI_DA)
DIA_THAN_VAO = os.environ.get("DIA_THAN_VAO", "1") != "0" and TU_DUY   # 17/12 (gốc của "hốc" 191700 (12,2), DAY_HOC): DiaHinh học ô THÂN ĐÃ VÀO: ô DiaHinh cho là khối mà tâm thân nằm trọn trong ô (cách tâm <= DIA_VAO_LECH mỗi trục) >= DIA_VAO_N khung trong DIA_VAO_S giây thì là sàn (thùng đã bị đẩy đi mà day_huy chưa kịp day_xong). 0 = y hệt trước
DIA_VAO_LECH = float(os.environ.get("DIA_VAO_LECH", "0.45"))   # ô: tâm thân cách tâm ô <= chừng này (mỗi trục; ô nửa cạnh 0,5)
DIA_VAO_N = int(os.environ.get("DIA_VAO_N", "2"))             # số khung (vị trí thật, không phải đoán)
DIA_VAO_S = float(os.environ.get("DIA_VAO_S", "3.0"))         # s: cửa sổ đếm
# ---------------- ĐỢT 2a (16/12/2026; thiết kế thiet_ke/20261216_tong_hop.md mục 8; mỗi phần 1 công tắc, "0" = tắt, tắt hết = y hệt tu2 / tu3) ----------------
# DOT2 = công tắc TỔNG đợt 2a (cần TU_DUY): DOT2=0 thì 7 công tắc dưới tắt hết. Từng công tắc chỉ có tác dụng khi DOT2 + TU_DUY bật.
DOT2 = TU_DUY and os.environ.get("DOT2", "1") != "0"
def _cong2(ten, mac="1"): return DOT2 and os.environ.get(ten, mac) != "0"
SOI_DUNG = _cong2("SOI_DUNG")          # bước 7: Kính soi KHÔNG tự bỏ khi con trỏ đã nằm trên ô Kính (viền vàng che hình Kính nên tim_kinh_soi trả None -> "KHÔNG có Kính" 5/5 trận tu1/tu2); nhớ ô Kính từ lần thấy đầu
AN_DO_GAN = _cong2("AN_DO_GAN")        # bước 8: đồ Bóng / Nước / Giày chưa MAX trong BÁN KÍNH AN_DO_R ô (dx² + dy² <= R²) thì ưu tiên ăn trước farm, không trần 8 bước; đếm số món đã nhặt để biết MAX (luật 27)
AN_DO_R = float(os.environ.get("AN_DO_R", "7"))   # ô: bán kính thẳng theo ô (người dùng sửa 16/12: √(dx²+dy²) <= 7)
FARM_SOM = _cong2("FARM_SOM")          # bước 9: bỏ cổng đầu trận (now > 3,5 s cho việc rảnh, now > 5 s cho đặt bóng): farm ngay khi điều khiển được (sau Kính soi nếu có)
DAT_AN_TOAN = _cong2("DAT_AN_TOAN")    # bước 9: thử đường rút (Ban.thu_dat) TRƯỚC khi chọn ô đặt (mỗi ứng viên, tại giờ tới nơi) + luôn dựng lại cây BFS sau khi thử (tu2 chỉ dựng lại khi ô thử khác ô đứng)
DUNG_HET_SUAT = _cong2("DUNG_HET_SUAT")  # bước 10: sổ suất bóng (sức chứa 2 + số Bóng nhặt − số quả mình còn sống) thay khoá "1 quả + chờ 3,5 s"; có suất + có chỗ phá thùng + có đường rút (thu_dat tính mọi quả đã đặt) thì đặt luôn
DI_CO_DICH = _cong2("DI_CO_DICH")      # bước 6: viec_yen không còn trả "không việc" (đứng): hết việc thì đi vòng tới ô trú / ô vắng gần nhất; chỉ còn 1 ô thì lắc trong ô (luật 22 / 30)
MO_HOC = _cong2("MO_HOC")              # bước 4: nick đang ở hàng 0–1 (hốc xuất phát) được đi trên ô SÀN của DiaHinh trong hàng 0–1 (trước: Ban.di_duoc / DiO cấm cả hai hàng nên thùng vỡ rồi vẫn "ket"), tuần / lắc trong hốc
HANG_MO_H2 = os.environ.get("HANG_MO_H2", "1") != "0"   # 17/12 (hốc 0 ô an toàn, GHI_CHU): hàng 0–1 mở cả khi nick đang ở hàng 2 (không chỉ hàng 0–1). Trước: nick đã bước từ hàng 1 xuống hàng 2 thì Ban.di_duoc cấm ngược lại hàng 1 => hốc (2,2) coi như kín, "chỉ 0 ô an toàn" + lắc 41 s (BLUEE 014624). Cần MO_HOC. Mặc định 1 (đạt kiem 17/12). 0 = như tu14
DO_DOT2 = os.environ.get("DO_DOT2", "1") != "0"   # bước 0: cham_diem.py thêm cột % đứng yên, bóng / phút, giây từ lúc tới ô → đặt (chỉ để chấm, không đổi quyết định của não)
# ---------------- ĐỢT 2b "né chắc" (16/12/2026; thiết kế thiet_ke/20261216_tong_hop.md mục 8 bước 1, 2, 3, 5; mỗi phần 1 công tắc, "0" = tắt, tắt hết = y hệt tu5) ----------------
# DOT2B = công tắc TỔNG đợt 2b: DOT2B=0 thì cả 4 công tắc dưới tắt (quyết định y hệt tu5). Ba công tắc đầu cần TU_DUY (đổi quyết định của não); TACH_NICK không đổi quyết định.
DOT2B_GOC = os.environ.get("DOT2B", "1") != "0"
DOT2B = TU_DUY and DOT2B_GOC
def _cong2b(ten, mac="1"): return DOT2B and os.environ.get(ten, mac) != "0"
BONG_DOI = _cong2b("BONG_DOI")        # bước 2: giữ (nhớ) bóng bị người / mũ che khuất tới giờ nổ + giờ gốc không reset khi mất dấu rồi thấy lại (Ban.cap_nhat, nao._che_nguoi)
BONG_DOI_RONG = int(os.environ.get("BONG_DOI_RONG", "1"))      # ô: bóng bị che nếu nằm trong ±chừng này CỘT quanh chân người và [-1, +1] HÀNG (1 = 9 ô)
BONG_DOI_GIU_S = float(os.environ.get("BONG_DOI_GIU_S", "0.4"))   # s: ô còn được coi là "bị che" chừng này sau lần cuối thấy người đứng gần (người nhấp nháy 1–2 khung không làm mất bóng ma)
BONG_DOI_GOC_S = float(os.environ.get("BONG_DOI_GOC_S", "1.0"))   # s: bóng MỚI hiện ra ở ô vừa bị người / nước che liên tục từ trước thì giờ gốc t0 lùi về lúc bắt đầu bị che, tối đa chừng này (bóng có thể đặt lúc đang bị che: 023440 BLUEE (8,8) bị nước che 44,3 s, thấy 44,5 s, nổ thật 46,4 s = sớm 1,0 s so với giờ ước). 0 = giữ giờ thấy đầu
LICH_TIA = _cong2b("LICH_TIA")        # bước 3: lịch tia TỪNG ĐỢT theo ô (Ban.gio_no: te.lich = mọi giờ nổ phủ ô, kể cả đợt sau thùng vỡ, giờ riêng của bóng bị kích sớm), BFS / di_o kiểm hết các đợt, chuỗi nổ không giới hạn 6 vòng
LICH_SAU = float(os.environ.get("LICH_SAU", "0"))      # s: cửa sổ cấm của mỗi đợt kéo dài thêm chừng này sau TIA_LAU (tia hiện P90 0,64 s, bóng có thể nổ muộn hơn giờ ước 0,15 s). MẶC ĐỊNH 0: phát lại 18 lượt trúng đầu, 0,15 s làm tăng khung "kẹt" 95 -> 110 (+16%) mà kẹt là nguyên nhân chết hàng đầu; đo lại trong trận thật rồi mới tăng
LICH_NUOC = float(os.environ.get("LICH_NUOC", "0.1"))     # s: tia nước còn cấm chừng này sau lần thấy cuối (thay NUOC_LAU khi LICH_TIA bật; thiết kế: >= 0,35 s; MẶC ĐỊNH 0,1 = như tu5: 0,3 s tăng khung kẹt thêm 3)
LICH_TRE = float(os.environ.get("LICH_TRE", "0"))      # s: biên thêm cho trễ phím (di_o.T_TRE, PHAN_HOI của BFS) khi LICH_TIA bật. CHƯA đo trễ thật (thiết kế mục 9.2): mặc định 0 = giữ 0,10 s như tu5
CANH_CUA = _cong2b("CANH_CUA", "0")  # TẮT từ tu7 (A/B 16/12: tu6 23,3 vs tắt 2b 28,0 / 10 trận)      # bước 5: máy áp sát (<= CANH_KC bước sàn) mà chỗ đứng chật / nhiều bóng thì dạt về chỗ vắng TRƯỚC (nao/cho_vang.py)
CANH_KC = int(os.environ.get("CANH_KC", "5"))             # bước sàn: máy gần nhất cách chừng này (hoặc ít hơn) thì xét dạt
CANH_CHENH = float(os.environ.get("CANH_CHENH", "10"))    # điểm vắng V (0–100): chỗ mới phải hơn chỗ đang đứng chừng này mới dạt
CANH_XA = int(os.environ.get("CANH_XA", "6"))             # bước: chỗ vắng tối đa cách chừng này
CANH_GIU_S = float(os.environ.get("CANH_GIU_S", "2.0"))    # s: giữ đích dạt chừng này (chống lật đích)
CANH_NGHI = float(os.environ.get("CANH_NGHI", "2.5"))     # s: sau khi tới chỗ vắng (hoặc bỏ đích) không xét dạt lại chừng này (chống đi qua đi lại với việc farm)
TACH_NICK = DOT2B_GOC and os.environ.get("TACH_NICK", "1") != "0"   # bước 1: giảm trễ khung mỗi nick (tran.ne: ghi ảnh sau khi gửi phím qua hàng đợi riêng, nhớ kết quả ke_dich / cac_mu trong khung, nghỉ giữa khung ngắn). KHÔNG đổi quyết định của não
CANH_PHAT_HEP = float(os.environ.get("CANH_PHAT_HEP", "1.0"))   # điểm phạt thêm (bước) khi chọn ô trú chỉ có 2 lối thoát (tim_cho, chỉ khi CANH_CUA bật): giữ nhiều lối thoát; 0 = tắt phần này
DAT_TRANH_BONG = _cong2b("DAT_TRANH_BONG", "0")  # TẮT từ tu7 (A/B 16/12) # bước 5 (gợi ý Claude chính 16/12): có BÓNG MÁY cùng hàng / cột trong DAT_BONG_KC ô thì KHÔNG đặt bóng mình ở ô có <= DAT_LOI_HEP lối thoát (tự nhốt mình trong ngõ hẹp; lượt trúng đầu do bóng máy 16/12: kẹt 4/10, 3/8, 5/10)
DAT_BONG_KC = int(os.environ.get("DAT_BONG_KC", "5"))      # ô: bóng máy cùng hàng / cột trong chừng này ô
DAT_LOI_HEP = int(os.environ.get("DAT_LOI_HEP", "2"))      # lối thoát (ô kề đi được) <= chừng này = hẹp
NGHI_KHUNG = float(os.environ.get("NGHI_KHUNG", "0.005"))   # s nghỉ giữa 2 khung khi TACH_NICK bật (tu5: 0,02)
ANH_HANG_DOI = int(os.environ.get("ANH_HANG_DOI", "12"))    # số ảnh tối đa chờ ghi mỗi nick (đầy thì bỏ ảnh, đếm anh_mat)
# BÓNG CHẬP CHỜN (16/12/2026, phân tích "não không thấy bóng" 15 trận tu3–tu5: kiem_tra/kiem_phu_bong.py; GHI_CHU.md mục "Độ phủ bóng"). Cần TU_DUY (đổi nhận bóng của Ban.cap_nhat):
# bóng bị người / mũ / nước che từng đoạn hiện chập chờn (vùng dưới tàu, sát mũ máy): không đủ BONG_KHUNG khung LIỀN thì bị bỏ, hoặc cách > 0,6 s thì giờ gốc t0 bị reset (nhận 1,0–1,7 s sau lúc đặt thật,
# đoán nổ muộn hơn thật). BONG_LE=1: (1) nhớ lần thấy ĐẦU của ô tới BONG_LE_S s (không phải 0,6 s) nên t0 đúng; (2) nhận bóng khi thấy >= BONG_LE_N lần (không cần liền) trong BONG_LE_W s. 0 = như tu6.
BONG_LE = TU_DUY and os.environ.get("BONG_LE", "1") != "0"
BONG_LE_S = float(os.environ.get("BONG_LE_S", "2.0"))   # s: ô chưa nhận mà mất tới chừng này vẫn nhớ lần thấy đầu
BONG_LE_W = float(os.environ.get("BONG_LE_W", "1.6"))   # s: cửa sổ đếm số lần thấy
BONG_LE_N = int(os.environ.get("BONG_LE_N", "4"))       # số lần thấy (không cần liền) trong BONG_LE_W s để nhận (= BONG_KHUNG: bóng thấy liền 4 khung nhận cùng lúc như tu6; chỉ bóng chập chờn nhận thêm)
# BONG_GIA_LOC (16/12 tối, nao/nguy_hiem.Ban.cap_nhat; GHI_CHU "Nhận diện bóng + tia: số đo 16/12"): bóng GIẢ của nhận diện = bọt nhốt máy / người đang hình thành (chùm giọt tròn) và mảnh tia
# đang tan: đặc trưng ô giống hệt bóng thật nhưng sống <= 0,7 s và luôn ở ô vừa có nước. Bóng mới mà ô đó hoặc ô kề có nước trong GIA_LOC_NUOC s trước lần thấy đầu ("nghi") chỉ NHẬN khi
# còn thấy sau >= GIA_LOC_S s kể từ lần thấy đầu (t0 vẫn = lần thấy đầu nên giờ nổ không đổi; bóng thật nổ 2,9 s sau khi hiện nên còn >= 2 s để né). Ô cách chân mình <= 1 nhận như cũ (an toàn).
# Cách này được chọn thay cho "vẫn tính vùng nguy của bóng nghi": vùng nguy giả chính là thứ làm não chạy / chặn đường oan, giữ nó thì lọc không còn tác dụng. 0 = như trước.
BONG_GIA_LOC = TU_DUY and os.environ.get("BONG_GIA_LOC", "0") != "0"
GIA_LOC_S, GIA_LOC_NUOC = float(os.environ.get("GIA_LOC_S", "0.8")), float(os.environ.get("GIA_LOC_NUOC", "0.6"))
GIA_LOC_KE = os.environ.get("GIA_LOC_KE", "0") != "0"   # 1 = xét cả nước ở ô KỀ (đo 16/12: hoãn cả bóng thật đặt cạnh tia, muộn > 1 s 702 -> 1192); 0 = chỉ ô của chính nó
# BÓNG LEGO (16/12/2026; nhin_ban.bong_lego, GHI_CHU mục "Bóng lego"): skin bóng của MxD (BLUEE) là KHỐI LEGO xanh đậm (B > 180, R < 90, G < 170): bong_va_nuoc không nhận (màu sáng G > 160 / R <= 114 chỉ dính vài điểm viền) nên "đặt thấy" của BLUEE ~8 %. Ô có >= LEGO_N điểm lego ở lõi 32x32 (khối đầy ~700, nhịp phình 490–700) = có bóng. 0 = như tu6.
BONG_LEGO = TU_DUY and os.environ.get("BONG_LEGO", "1") != "0"
LEGO_N = int(os.environ.get("LEGO_N", "440"))   # điểm lego tối thiểu ở lõi ô (kiểm 82 quả BLUEE tu6: 80 tìm thấy, 0 nhầm; 380 thì lẫn quả bóng thường chưa nhận, 250 lẫn mảnh nước / quái)
LEGO_Q = int(os.environ.get("LEGO_Q", "20"))    # điểm lego tối thiểu ở MỖI góc phần tư 16x16 của lõi (khối lego phủ đều ô; áo choàng xanh Dark Hero chỉ phủ nửa ô: góc trống ~0). 16/12 chiều 60 -> 20: lúc lego "ép dẹt" 2 góc trên chỉ còn 27–31 điểm (ln 466–470) -> chớp tắt; kho ảnh: +274 khung bóng thật, +3 khung nhầm, map Dark Hero 1 khung / 2,5 nghìn ảnh (GHI_CHU "Nhận diện bóng + tia: số đo 16/12"). 60 = như trước
# BONG_CHE (16/12 chiều, nhin_ban.bong_va_nuoc; GHI_CHU "Nhận diện bóng + tia: số đo 16/12"): bóng bị người / máy / buồm che MỘT PHẦN (R TB 115–122 hoặc trắng 7–10 % vì lẫn màu vật che, hoặc 100–150 điểm xanh)
# vẫn nhận khi lõi bóng còn đặc và ô KHÔNG thuộc khối nước dài, hàng >= 1 (hàng 0: đồ rơi cờ xanh giống bóng): (n >= 150, R <= CHE_R, trắng <= CHE_TRANG, e3 >= CHE_E3) hoặc (n >= 100, R <= 114, trắng <= 6 %, e5 >= CHE_E5_IT).
# Đo kho ảnh 16/12 (33 trận, mẫu ô có nhãn từ 2 màn + nổ, kiem_tra/nd_bong_do.py): +2128 khung bóng thật (26 % số khung bản cũ bỏ sót), +66 khung nhầm / 245 nghìn ô không bóng, 2 chuỗi nhầm >= 3 khung. 0 = như trước
BONG_CHE = TU_DUY and os.environ.get("BONG_CHE", "1") != "0"
CHE_R, CHE_TRANG, CHE_E3, CHE_E5_IT = int(os.environ.get("CHE_R", "124")), float(os.environ.get("CHE_TRANG", "0.10")), int(os.environ.get("CHE_E3", "80")), int(os.environ.get("CHE_E5_IT", "30"))
# BONG_TRU (16/12 tối, nhin_ban.bong_va_nuoc; GHI_CHU "Nhận diện bóng + tia: số đo 16/12"): bóng ở ô NGAY TRÊN trụ đá (Thuyền chiến: (1,0) (13,0) (1,10) (13,10)) bị đỉnh trụ (vòm xám đen) che nửa dưới,
# chỉ lộ VÒNG xanh: n, e5 thấp nên bị bỏ / bị tính là nước. Kho ảnh: ô (1,10) + (13,10) = 14 % khung mất và 10 % ca thấy muộn. Đỉnh trụ nhận bằng màu: nửa dưới ô tối >= 45 %, nửa trên ô dưới tối >= 20 %, nửa dưới ô dưới tối < 30 % (dây trắng).
# Nhận bóng khi n >= TRU_N, e3 >= TRU_E3, e5 >= 10, R <= TRU_R, trắng <= 5 %, và 3 ô kề (trái, phải, trên) đều < 100 điểm xanh (tia đi ngang / dọc qua đỉnh trụ trông giống vòng bóng). 0 = như trước.
BONG_TRU = TU_DUY and os.environ.get("BONG_TRU", "1") != "0"
TRU_N, TRU_E3, TRU_R = int(os.environ.get("TRU_N", "150")), int(os.environ.get("TRU_E3", "40")), int(os.environ.get("TRU_R", "122"))
# BONG_SAT_NUOC (16/12 tối, nhin_ban.bong_va_nuoc): bóng ĐẶC sát / chạm tia nước mà trắng 7–8 % (buồm, vân tia lấn mép) hoặc R hơi cao: luật chính (trắng <= 6 %) bỏ, BONG_CHE cũng bỏ vì ô kề / thuộc khối nước.
# Nhận khi n >= SAT_N, R <= 121, trắng <= 8 %, e5 >= SAT_E5 (lõi đặc: thân tia có vân trắng, mảnh tia e5 ~0), hàng >= 1, ô KHÔNG bị kẹp trong dãy tia (khong_bong). 0 = như trước.
BONG_SAT_NUOC = TU_DUY and os.environ.get("BONG_SAT_NUOC", "1") != "0"
SAT_N, SAT_E5 = int(os.environ.get("SAT_N", "450")), int(os.environ.get("SAT_E5", "100"))
# BONG_NGHI (16/12 chiều): bong_va_nuoc trả thêm DsBong.nghi = ô "có thể là bóng bị che" (n >= 80, R <= 118, trắng <= 10 %, e3 >= 40, ngoài nước, chưa nhận là bóng): chỉ là THÔNG TIN cho não
# (chừa biên / nhớ), KHÔNG đổi danh sách bóng. Đo: đánh dấu 560 / 2520 khung bóng thật còn sót, nhầm 151 / 101 nghìn ô không bóng. Não chưa dùng.
# LEGO_T0 (16/12/2026, lô tu7l): giờ gốc t0 của bóng skin lego + bóng của chính mình. Đo (kiem_tra/kiem_t0_lego.py, 5 trận tu7l 06:00–06:15): (1) bóng MÌNH đặt: t0 = lúc bấm đặt (dat_bong) đúng ô 30/30 nhưng tia
# hiện trên ảnh sau lúc bấm trung vị 3,3 s (p10 3,2) mà Ban đoán nổ lúc bấm + 2,85 = SỚM 0,48 s (p25–p75 0,42–0,54), tia còn tới bấm + 3,77 (p90 4,2) trong khi cửa nguy hiểm hết ở bấm + 3,55: 24 / 29 quả tia còn
# sau cửa (061236 BLUEE 7,9 s: bước vào tia lúc te -0,3) -> t0 bóng mình = bấm + DAT_TRE. (2) bóng lego THẤY LẦN ĐẦU mà không ghép được lần đặt nào (nick kia xem bóng BLUEE; bóng đặt lệch ô): t0 muộn trung vị 0,5 s
# (p75 0,8, p90 1,5) so với giờ đúng -> lùi LEGO_LUI (0,9). (3) bóng thấy lần đầu <= LEGO_GHEP_S s sau 1 lần đặt, cùng ô / ô kề: lấy giờ của lần đặt (+ DAT_TRE) thay giờ thấy. 0 = như tu7l.
LEGO_T0 = BONG_LEGO and os.environ.get("LEGO_T0", "1") != "0"
DAT_TRE = float(os.environ.get("DAT_TRE", "0.4"))        # s: t0 của bóng mình = giờ bấm + chừng này (tia hiện ~3,3 s sau bấm; t0 + NO_SAU 2,85 phải ~ giờ tia hiện, nghiêng về sớm 0,08 s)
LEGO_LUI = float(os.environ.get("LEGO_LUI", "0.9"))      # s: lùi t0 bóng lego thấy lần đầu không ghép được lần đặt (sai trung vị 0,5 s, p75 0,8; 0,5 còn 9/17 quả đoán muộn > 0,2 s, 0,7 còn 5, 0,9 còn 4 và nghiêng sớm (an toàn), 1,1 còn 3 nhưng sớm quá)
LEGO_GHEP_S = float(os.environ.get("LEGO_GHEP_S", "1.5"))  # s: bóng thấy lần đầu trong chừng này sau 1 lần đặt (cùng ô / ô kề) thì ghép với lần đặt
# NE3 (16/12/2026; phan_tich/20261216_thay_ma_van_trung.md; GHI_CHU mục "Công tắc NE3"): 3 sửa cho 121 ca "thấy bóng đúng giờ mà vẫn trúng". NE3=0 = tắt cả 3, y hệt trước.
NE3 = TU_DUY and os.environ.get("NE3", "1") != "0"
TIA_DAI = TU_DUY and os.environ.get("TIA_DAI", "1") != "0"   # MẶC ĐỊNH BẬT từ 16/12 11:05 (A/B 10 trận: tu9_tiadai 26,2 vs tu9 16,8). Trước: MẶC ĐỊNH TẮT (chưa đo đuôi tia thật sau khi có LEGO_T0; tin 06:40 nói tia còn tới nổ+0,9 nhưng CO_CHE đo 0,48 / P90 0,64 s từ lúc NỔ: chênh chủ yếu do t0 bóng mình, đã sửa bằng LEGO_T0). Đuôi cửa nguy hiểm: tia thật còn tới nổ + ~0,9 s (đo LEGO_T0: 24/29 quả tia còn SAU cửa bấm+3,55 của Ban; trung vị bấm+3,77, p90 4,2) -> mọi bóng cấm tới giờ nổ + TIA_DAI_S thay vì + TIA_LAU 0,6. 0 = như tu7
TIA_DAI_S = float(os.environ.get("TIA_DAI_S", "0.9"))        # s: đuôi mới (ô cấm [te − biên, te + TIA_DAI_S]; vùng vừa nổ tới nổ + chừng này + 0,1; di_o.xay_cam SAU = max(SAU, chừng này + 0,1))
NE_CAM_KET = NE3 and os.environ.get("NE_CAM_KET", "1") != "0"      # tim_cho: cam kết đích né (giữ tới khi tới nơi) + không bước vào ô tia sắp nổ khi còn đường khác
NE_BIEN_BAC = NE3 and os.environ.get("NE_BIEN_BAC", "1") != "0"    # _tim_duong_ne: hết "kẹt" giả: thử biên NE_BAC (0,35 -> 0,15 -> 0,05) trước khi báo kẹt
NE_GIU_PHIM = NE3 and os.environ.get("NE_GIU_PHIM", "1") != "0"    # khi đang né: không nhả phím / không xung_tam / không phanh_tam giữa đường; lệnh phím mà thân không nhích -> đổi ô ngay
CK_GIU_S = float(os.environ.get("CK_GIU_S", "0.6"))     # s: đích né mới chọn được giữ chừng này (đổi chỉ khi đích khác rẻ hơn CK_HON_SOM bước)
CK_HON_SOM = float(os.environ.get("CK_HON_SOM", "3.0"))  # bước (điểm tim_cho): trong CK_GIU_S đầu, đích mới phải rẻ hơn đích cam kết chừng này mới đổi
CK_HON = float(os.environ.get("CK_HON", "2.0"))          # bước: sau CK_GIU_S, đích mới rẻ hơn đích cam kết chừng này mới đổi (cũ: 1)
NE_BAC = tuple(float(x) for x in os.environ.get("NE_BAC", "0.35,0.15,0.05").split(",") if x)   # s: các bậc biên BFS thử lần lượt khi biên BIEN_NO không có đường
NE_GIU_TE = float(os.environ.get("NE_GIU_TE", "3.0"))   # s: te(thân) − now nhỏ hơn mức này (đang né) thì giữ phím liên tục
NE_KET_PHIM_S = float(os.environ.get("NE_KET_PHIM_S", "0.4"))   # s: đang né, giữ phím hướng ô kế mà thân tiến < CHAN_CUNG_TIEN chừng này thì chặn tạm ô đó (CHAN_CUNG). Đo 647 lần giữ phím từ đứng yên: trễ tới khi dịch >= 0,12 ô trung vị 0,175 s, p90 0,26, p95 0,36, p98 0,46 -> 0,4 s báo nhầm ~3 %
NE_CHAN_S = float(os.environ.get("NE_CHAN_S", "2.5"))   # s: chặn tạm ô kế (NE_KET_PHIM_S) chừng này
# DI_MUOT (16/12/2026 sáng, người dùng xem trận tu8: "vẫn giật giật khựng khựng"; luật 22 đi liên tục). Công tắc TỔNG, cần TU_DUY + PHANH_SOM; 0 = y hệt tu8. GHI_CHU mục "Công tắc DI_MUOT".
# Gồm: (1) di_o giữ phím qua mọi ô giữa đường (không phanh ở chỗ rẽ), rẽ sớm khi thân dự báo còn <= DIO_RE_SOM ô tới tâm ô rẽ; (2) ô đích: dừng theo "giữ thêm 1 khung hay nhả" (sai số nhỏ hơn),
# từ đứng yên luôn nhích (tu8: đứng yên cách tâm 0,15–0,88 ô thì phanh mãi = đóng băng), căn tâm ngang không bao giờ nhả (đổi sang hướng đi chính); (3) không xung_tam (DIO_XUNG coi như 0);
# (4) đo tốc thật (tu8 không đo được: mọi lệnh ghi làm "bước không ổn định" -> tốc luôn 8,6), chỉ cho di_o (BFS né giữ BUOC_NICK); (5) tuần / vòng: đi XUYÊN ô đích (không phanh) để nối việc kế ngay, ưu tiên đích cùng chiều,
# không đổi đích nhặt qua lại (nhặt vẫn dừng ở ô món: đếm món cần chân ở ô), tuần + vòng chung bộ nhớ ô vừa rời.
DI_MUOT = TU_DUY and os.environ.get("DI_MUOT", "1") != "0"
# Sửa sau lô tu9 (16/12 10:3x: liền mạch tốt, nhưng cột "trượt" ~5 lần tu8). Từng phần 1 công tắc (cần DI_MUOT), "0" = như tu9:
MUOT_DUNG_CHAC = DI_MUOT and os.environ.get("MUOT_DUNG_CHAC", "1") != "0"   # ô đích: luật "não chưa đổi toi thì giữ tiếp" CHỈ khi thân đứng yên (tu9: áp cả lúc đang chạy -> chạy qua đích né ~0,6–0,8 ô)
MUOT_LAC_CHO = DI_MUOT and os.environ.get("MUOT_LAC_CHO", "1") != "0"       # 16/12 13h (người dùng xem tu10: "vẫn khựng"): khung nào não quyết ĐỨNG (chờ tia qua, bác bước, tới chỗ trú, kẹt, hết việc, lắc ép tường) thì LẮC an toàn:
                                                                            # phím làm thân dịch >= 0,15 ô mà quỹ đạo + chỗ dừng không chạm cửa sổ tia nào trong 1,2 s (di_o.giao_cam), ô hộp thân chỗ dừng không nổ trong LAC_TE s, không xa chỗ bắt đầu lắc quá LAC_XA ô; đổi chiều mỗi khung (qua lại quanh chỗ cũ). Không lắc khi: đặt bóng / chờ đứng yên để đặt, tới ô đặt / nhặt, nhốt, vị trí đoán
LAC_TE = float(os.environ.get("LAC_TE", "2.0"))     # s
MUOT_LAC_NHE = MUOT_LAC_CHO and os.environ.get("MUOT_LAC_NHE", "1") != "0"  # không có phím lắc 1 khung an toàn (1 ô trú, luật 30) thì LẮC NHẸ bằng xung LAC_XUNG s (đo 16/12: xung 0,04–0,05 s từ đứng yên dịch ~0,16 ô sau ~0,35 s) về phía an toàn, đổi phía mỗi 0,3 s
LAC_XUNG = float(os.environ.get("LAC_XUNG", "0.05"))   # s
LAC_XA = float(os.environ.get("LAC_XA", "0.8"))     # ô
MUOT_NE_LAI = DI_MUOT and os.environ.get("MUOT_NE_LAI", "1") != "0"         # (đề xuất Codex tổng hợp tu8–tu10) đang né mà bước đầu bị di_o BÁC >= 2 khung liền: tìm lại đường NGAY trong khung đó với ô kế bị chặn tạm (ban.cho_chan); có đường khác không bị bác thì đi đường đó (tu10: 21/38 lượt đứng >= 0,5 s vì bước bị bác liên tiếp)
MUOT_RE_HOP = DI_MUOT and os.environ.get("MUOT_RE_HOP", "1") != "0"         # rẽ sớm: kiểm thêm hộp thân TRÔI qua góc theo hướng cũ (RE_TROI ô: game trượt góc, đo trôi trục cũ 0,2–0,4 ô); trôi đó chạm cửa sổ tia thì nhả dừng ở góc rồi mới rẽ (tu10: 5/8 lượt lấn làn tia khi trôi qua chỗ rẽ)
RE_TROI = float(os.environ.get("RE_TROI", "0.4"))   # ô
MUOT_RE_GIU = DI_MUOT and os.environ.get("MUOT_RE_GIU", "1") != "0"         # rẽ sớm rồi GIỮ phím rẽ (tới khi toi sang ô rẽ, tối đa 0,45 s); tu9: khung sau quay lại phím thẳng (105 / 390 lần sau muot_re) -> rẽ hụt, vượt góc
MUOT_LAC_AN = DI_MUOT and os.environ.get("MUOT_LAC_AN", "1") != "0"         # lắc trong ô: không ép vào khối / thùng nằm trong vùng sắp nổ (khối vỡ -> thân ngã vào tia; mô phỏng kiem_muot: 2 lần chết)
MUOT_XUYEN = DI_MUOT and os.environ.get("MUOT_XUYEN", "0") != "0"           # MẶC ĐỊNH 0 từ sau tu9 (mô phỏng: xuyên làm trượt 0,6 -> 20 / phút, liền mạch gần như không đổi); 1 = như tu9 (có MUOT_QUA_SACH). 0 = tắt hẳn đi xuyên ô đích tuần / vòng (dừng ở đích như né; nối việc nhờ MUOT_NOI_SOM)
MUOT_QUA_SACH = DI_MUOT and os.environ.get("MUOT_QUA_SACH", "1") != "0"     # đi xuyên đích tuần / vòng chỉ khi 2 ô phía trước đích sạch (không tia / bóng / nước trong MUOT_QUA_S s) và không có bóng nào trong 3 ô quanh thân
MUOT_QUA_S = float(os.environ.get("MUOT_QUA_S", "2.0"))                    # s: ô phía trước phải không có giờ nổ trong chừng này
MUOT_NOI_SOM = DI_MUOT and os.environ.get("MUOT_NOI_SOM", "1") != "0"       # tuần / vòng: còn 1 bước tới đích thì chọn ĐÍCH KẾ ngay (ưu tiên đi tiếp qua đích cũ, cùng chiều): đường có sẵn đoạn sau, không phải xuyên ô đích
# tu13 (17/12/2026, NGUOI_DUNG_CHOT 38 "chỉ không bước vào ô nguy hiểm"): CỬA AN TOÀN DUY NHẤT nao/cua_goc.py duyet_lenh (GHI_CHU "tu13"). NE_GOC=0 = y hệt tu12
NE_GOC = TU_DUY and PHANH_SOM and os.environ.get("NE_GOC", "1") != "0"        # (mặc định BẬT từ 17/12, đo: GHI_CHU "tu13") mọi lệnh đi (mọi việc) qua cửa: bước vào ô nguy hiểm thì đổi bước an toàn khác; di_o không tự bác nữa (cửa thay); tắt MUOT_NE_LAI
GOC_MAY = NE_GOC and os.environ.get("GOC_MAY", "1") != "0"                     # máy KHÔNG phải thứ để né: bỏ luật cách máy (xa / chat) khi né
GOC_MAY_KC = int(os.environ.get("GOC_MAY_KC", "0"))   # > 0: ô máy cách 1..GOC_MAY_KC bước = vật cản (không đi xuyên); 0 = máy không là vật cản (mặc định: luật 38 + nhận máy chỉ ~25–46 %; phát lại 14 lượt 0 / 4 gần như như nhau)
GOC_RONG = float(os.environ.get("GOC_RONG", "0.5")) if NE_GOC else 0.0         # né: đích ưu tiên VÙNG an toàn RỘNG (mỗi ô sạch tới được trong 2 bước quanh đích = −GOC_RONG bước, tối đa 8 ô); 0 = tắt
GOC_QUA = NE_GOC and os.environ.get("GOC_QUA", "1") != "0"                     # né / tuần / vòng: không nhả phím ở ô đích (đi xuyên, nối việc kế); cửa an toàn chặn nếu đi tiếp vào ô nguy hiểm
# Tầm tia bóng máy (17/12/2026, GHI_CHU "Tầm tia bóng máy (17/12)"): bóng KHÔNG phải của mình = tầm tối đa (tia tới vật cản), không ước theo giây / đo.
TIA_MAY_HET = TU_DUY and os.environ.get("TIA_MAY_HET", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12, đo: GHI_CHU) 1: Ban.tam (bóng máy / không rõ chủ) = TIA_MAY_TAM ngay từ đầu trận (trước: TAM_DAU 4, sàn 8 từ 30 s, 14 từ 50 s, hoặc tia dài nhất đã thấy). 0 = như tu13
TIA_MAY_TAM = int(os.environ.get("TIA_MAY_TAM", "14"))   # ô: tầm bóng máy khi TIA_MAY_HET (14 = cả hàng / cột, Ban.vung dừng ở thùng / tường)
# Kẹt trong ô biết nguy (17/12/2026, GHI_CHU "Kẹt trong ô biết nguy (17/12)"): lỗi kỹ thuật làm não đứng "ket" / bước vào vùng tưởng đã nổ xong (luật 38).
DOAN_NE = TU_DUY and os.environ.get("DOAN_NE", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12, đo: GHI_CHU) vị trí ĐOÁN ở hàng 0–1 (mũi tên khuất thanh trên): giữ hàng thật lần thấy cuối (không ép 1,5), dịch vị trí đoán theo lệnh đã gửi, ô sàn hàng 0–1 đi được -> vẫn né được. 0 = như tu15 ((x, 1,5) đứng im, hàng 0–1 cấm => "ket" tới lúc trúng)
BONG_NO_MUON = TU_DUY and os.environ.get("BONG_NO_MUON", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12) bóng có giờ gốc LÙI (BONG_DOI_GOC_S) thì nguy hiểm tới giờ nổ MUỘN nhất (lần thấy đầu + NO_SAU + đuôi tia), không chỉ giờ sớm nhất. 0 = như tu15
BONG_GIA = TU_DUY and os.environ.get("BONG_GIA", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12, đo: GHI_CHU "Bóng giả đứng yên") 17/12 (GHI_CHU "Bóng giả đứng yên (17/12)"): "bóng" đứng liền > BONG_GIA_S s ở CÙNG ô = bóng ĐIỀU KHIỂN không tự nổ (nick mang bộ BOT 2000 bấm phím ô 1 = thả bóng điều khiển; vòm xanh + hộp kíp đỏ), KHÔNG phải bom hẹn giờ: bỏ khỏi đồng hồ nổ (hết vùng nổ giả "0 ô an toàn", hết nhận lại bóng mỗi 4 s) nhưng vẫn là VẬT CẢN (Ban.dk_dung). 0 = như tu17
BONG_GIA_S = float(os.environ.get("BONG_GIA_S", "8.0"))   # s: bóng thật nổ sau ~3 s (+ che / BONG_NO_MUON tới ~4,5 s); liền hơn chừng này ở cùng ô = không tự nổ
BONG_GIA_KHE = float(os.environ.get("BONG_GIA_KHE", "0.6"))   # s: khe mất bóng ngắn hơn chừng này vẫn là "liền" (tia nổ 0,5 s xen giữa 2 bóng đặt liên tiếp thì NGẮT)
GOC_NGAY = os.environ.get("GOC_NGAY", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12) cửa an toàn (cua_goc) khi thân đang nguy mà không lệnh nào an toàn: ưu tiên lệnh KHÔNG chạm cửa sổ tia trong lúc trôi + 0,35 s, rồi mới tới "chỗ dừng còn đường ra" (trước: lệnh có đường ra xa thắng cả khi đẩy thân vào tia sắp nổ: BLUEE 012234 85,06 trái g0=0 -> phải). 0 = như tu15
BONG_CHAN_NGAY = TU_DUY and os.environ.get("BONG_CHAN_NGAY", "0") != "0"   # (TẮT: phát lại 37 trận bóng 225 -> 220, lệnh vào ô nguy 4,82 -> 4,94 %) bóng VỪA hiện (mới 1 khung, chưa nhận vào đồng hồ) trong 3 bước quanh thân là vật cản ngay: không chọn làm đích né / đi qua (HLM36 012342 112,2 nhắm ô bóng (6,4)). Trước: chỉ khi >= 2 khung và nằm trên đường cũ / kề chân (BONG_NGAY). 0 = như tu15
# Né sau tu18 (17/12/2026, GHI_CHU "Né sau tu18 (17/12)"; Codex tổng hợp phan_tich/20261217_tu18_tong_hop.md mục 6): lỗi kỹ thuật trong luật 38 (lệnh vẫn đưa thân vào ô nguy). Mỗi phần 1 công tắc, 0 = như tu18
GOC_MOI = os.environ.get("GOC_MOI", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12, đo: GHI_CHU) (1) cua_goc: thân ĐANG NGUY thì lệnh (kể cả xung ngắn) không được đưa hộp thân vào ô nguy MỚI có cửa sổ tia bắt đầu SỚM hơn ô thân đang phủ (GOC_MOI_HON): an_toan đòi thêm điều này, xếp "ít nguy" đặt nó ngay sau "chạm tia". Lỗi: HLM36 101017 31,16 s đổi "lên" (ô (5,8) cùng giờ nổ ô thân) thành "trái" vào (4,9) nổ trước 0,4 s
GOC_MOI_HON = float(os.environ.get("GOC_MOI_HON", "-0.05"))   # s: ô mới "sớm hơn" khi bắt đầu nguy trước lúc ô thân bắt đầu nguy + chừng này (-0,05 = sớm hơn quá 0,05 s; ô CÙNG giờ nổ (cùng làn tia, đi dọc làn để ra) được bước. Thử 0,3: chặn cả bước dọc làn (5,9)->(5,8) cùng bóng = đường ra duy nhất)
GOC_MOI_TE = float(os.environ.get("GOC_MOI_TE", "0.6"))   # s: chỉ xét ô mới có cửa sổ tia (te − 0,3) bắt đầu trong chừng này (ô nổ còn lâu: BFS / giao_cam lo). Bản đầu xét mọi ô (cả ô nước / vừa nổ đang tan = "sớm"): mô phỏng kiem_muot chết 0 -> 5 (cửa chặn bước ra khỏi làn)
GOC_XUYEN = os.environ.get("GOC_XUYEN", "0") != "0"   # (TẮT: phát lại gần như không đổi, kiem_ne3 HỎNG "đường mới xuyên NHIỀU ô hơn") (2) Ban.tim_cho: không có đường "không xuyên" (NE_CAM_KET lượt 1) thì thử đường chỉ xuyên ô nổ MUỘN hơn ô thân >= GOC_XUYEN_HON s (và ô vừa nổ / nước thì không) trước khi về lượt xuyên cũ; chờ tại chỗ xếp trước bước sang ô nguy khác
GOC_XUYEN_HON = float(os.environ.get("GOC_XUYEN_HON", "0.5"))
GOC_LAC = os.environ.get("GOC_LAC", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12, đo: GHI_CHU) (3) di_o.lac / _lac_nhe (lắc khi chờ): cả quỹ đạo lắc (hộp thân THAN) + chỗ dừng (hộp THAN + GOC_LAC_BIEN) không chạm ô nào có giờ nổ / vừa nổ / nước / cửa sổ cấm (mọi lúc, không chỉ trong LAC_TE s). Lỗi: BLUEE 100824 46,54 s xung lắc xuống, chân lấn hàng 11 (bóng máy (11,11))
GOC_LAC_BIEN = float(os.environ.get("GOC_LAC_BIEN", "0.15"))   # ô: sai số quãng xung (game đi xa hơn dự báo ~0,1–0,2 ô)
# Thùng vỡ sát thân + giờ nổ khi máy che (17/12/2026, GHI_CHU "Thùng vỡ sát thân + giờ nổ khi máy che (17/12)"). 0 = như tu20
THUNG_VO = os.environ.get("THUNG_VO", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12, đo: GHI_CHU) (A) BanHoc: lúc "Radar hiện" (radar_hien) VẪN cho ô khối / chưa rõ thành SÀN khi ô trông như sàn (chỉ chặn chiều sàn -> khối). Lỗi: xk6 radar_hien đúng 77–93 % khung (làn giả: nền Radar chụp lúc còn thùng, thùng vỡ = sáng hơn nền) -> BanHoc ĐÓNG BĂNG, thùng vỡ không thành sàn (BLUEE 100700 (13,7) (14,7) vỡ trước 17 s, tới 22,4 s vẫn "khối" -> mất lối phải)
NO_MAY_CHE = os.environ.get("NO_MAY_CHE", "0") != "0"   # (TẮT: phát lại 37 trận đứng 24,1 -> 24,9 %, ket 5,3 -> 6,2 %, thân nguy hết đường 37,2 -> 43,4 %; giờ nổ sớm hơn dự báo > 0,2 s 14,6 -> 12,1 % bóng máy) (B) Ban.cap_nhat: bóng mới hiện ở ô vừa bị máy / người che (che kết thúc <= NO_MAY_CHE_KHE s trước lần thấy đầu) thì giờ gốc lùi về lúc BẮT ĐẦU che (tối đa NO_MAY_CHE_S) + BONG_NO_MUON giữ giờ muộn = lần thấy đầu. Trước: chỉ lùi khi ô VẪN bị che lúc nhận bóng (máy đã bước đi thì không lùi) -> dự báo muộn 0,3–1 s
NO_MAY_CHE_S = float(os.environ.get("NO_MAY_CHE_S", "2.0"))   # s: lùi giờ gốc tối đa (bóng máy đặt lúc máy đứng trên ô)
NO_MAY_CHE_KHE = float(os.environ.get("NO_MAY_CHE_KHE", "0.5"))   # s: che kết thúc trước lần thấy đầu không quá chừng này thì còn tính
GOC_DAT_RUT = os.environ.get("GOC_DAT_RUT", "0") != "0"   # (TẮT: mô phỏng kiem_muot bóng 285 -> 237, chết 0 -> 2; phát lại không đổi) (5) Ban.thu_dat: đường rút sau khi đặt bóng KHÔNG bước vào ô có giờ nổ của bóng KHÁC (đã biết) trước khi ô đó nổ xong (trước: được qua nếu tới trước giờ nổ − 0,25 s)
# Đường né / bóng lệch / Radar che (17/12 chiều; Codex tu19_20_tong_hop mục 5 đề xuất 3, 4, 5; GHI_CHU "Đường né / bóng lệch / Radar che (17/12 chiều)"). "0" = y hệt trước
DUONG_CAT = os.environ.get("DUONG_CAT", "0") != "0"   # (TẮT: phát lại 16 trận lệnh vào ô sắp có NƯỚC THẬT 108 -> 113, đứng ở ô sắp có nước 295 -> 303, không cứu ca D) (3) Ban.cap_nhat / gio_no: bóng raw VỪA hiện (>= DUONG_CAT_K khung, chưa đủ BONG_KHUNG để nhận; không phải bóng mình vừa đặt) trên đường cũ / trong DUONG_CAT_R bước quanh thân: vùng nổ tạm ngay (giờ = lần thấy đầu + NO_SAU) + vật cản
DUONG_CAT_K = int(os.environ.get("DUONG_CAT_K", "2"))       # khung raw liền tối thiểu (1 khung: 84 % vệt bóng giả sống 1–3 khung)
DUONG_CAT_R = int(os.environ.get("DUONG_CAT_R", "4"))       # bước (Manhattan) quanh ô thân
BONG_LECH = os.environ.get("BONG_LECH", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12 chiều) (4) Ban.cap_nhat: bóng MÌNH ghi ô o mà chưa từng thấy ở o, ô KỀ o' có dấu bóng BỊ CHE (bong.lech: như BONG_NGHI trên ảnh chưa xoá vùng quanh thân + khối lego >= LECH_LEGO điểm) >= 2 khung trong BONG_LECH_S s sau đặt -> thêm bóng ở o' (giờ gốc + tầm bóng mình); o lộ rõ mà trống -> bỏ o. Ca 0244 (ghi (9,0), thật (10,0) dưới mũi tên đỏ), 0234 (ghi (1,11), thật (0,11) lego bị trụ bánh che)
BONG_LECH_S = float(os.environ.get("BONG_LECH_S", "1.5"))
LECH_LEGO = int(os.environ.get("LECH_LEGO", "250"))   # điểm lego ở lõi ô để là "dấu bóng bị che" (chỉ BONG_LECH dùng; LEGO_N 440 = bóng chắc)
RADAR_NOI = os.environ.get("RADAR_NOI", "0") != "0"   # (TẮT: phát lại thân nguy hết đường 39 -> 47 %, tc15 lệnh vào nước thật 65 -> 73; đo lại 17/12 tối trên RADAR_VAN + RADAR_GIO, 38 trận: tc15 vào nước thật 261 -> 282, hết đường 36,0 -> 39,9 % -> vẫn TẮT) (5) Ban.cap_radar: ô bị NGƯỜI / mũ / máy che (che_nguoi, che_than, may) nằm GIỮA 2 đầu làn Radar cùng hàng / cột (<= 3 ô che liền; 1 đầu có thể là bóng đã biết) = làn, dừng ở khối / tường thật; ô làn mất <= 1 s rồi thấy lại giữ giờ gốc (không reset)
RADAR_NEN_SAN = os.environ.get("RADAR_NEN_SAN", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12 tối, cùng RADAR_VAN: phát lại 8 trận xk6 phủ 0,542 -> 0,553, lệnh vào ô nguy 5,36 -> 5,22 %, còn lại như nhau; tc15 không đổi. Với luật cũ (RADAR_VAN=0) thì nên TẮT: xk6 làn giảm 1/2 nhưng độ phủ ô sắp có nước 0,13 -> 0,06) (5b) nao._nen_san: ô BanHoc (map không bố cục, xk6) vừa học là SÀN (thùng vỡ) -> cập nhật nền Radar ô đó khi không có người quanh ô và ô không trong tầm bóng đang đếm giờ (gốc làn GIẢ: nền chụp lúc còn thùng / máy đứng)
RADAR_MAU = os.environ.get("RADAR_MAU", "0") != "0"   # (TẮT; 17/12 tối thay bằng RADAR_VAN: xk6 phủ 0,54 / chính xác 0,88 so MAU 0,42 / 0,71) (TẮT: nhận làn tốt hơn hẳn nhưng não chưa dùng tốt: xk6 "ket" 4,6 -> 6,1 %, lệnh vào nước thật 40 -> 50) (5c) nhin_ban.lan_radar + nao nền SẮC (R − G): ô nền HỒNG (R − G > RADAR_MAU_NC, xk6) có làn khi R − G giảm > RADAR_MAU_DC. Làn Radar xk6 là ca rô xám xanh, độ sáng như nền -> luật "sáng hơn > 18" chỉ phủ 13 % ô sắp có nước (tc15 57 %), chính xác 50 %; bật: phủ 38 %, chính xác 69 %; tc15 không đổi
RADAR_MAU_NC = int(os.environ.get("RADAR_MAU_NC", "70"))
RADAR_MAU_DC = int(os.environ.get("RADAR_MAU_DC", "30"))
# Radar Xứ Kẹo 6 + cách dùng làn (17/12 tối; GHI_CHU "Radar Xứ Kẹo 6 + cách dùng làn (17/12 tối)"). Tắt hết (RADAR_VAN=0 RADAR_GIO=0 RADAR_NEN_SAN=0 GIO_NO_THUAN=0) = y hệt trước
RADAR_VAN = int(os.environ.get("RADAR_VAN", "1"))   # (MẶC ĐỊNH BẬT) nhin_ban.lan_radar_van: ô làn = VÂN HẠT dày của R − G (làn Radar là chấm ca rô li ti: TB lõi ô (|dx| + |dy|) / 2 của R − G > RADAR_VAN_A + RADAR_VAN_B × |dx| R − G của NỀN ô đó). Chỉ khi bàn nền HỒNG (RADAR_VAN_NC); bàn khác luật cũ. 1 = chỉ luật vân, 2 = vân HOẶC luật cũ, 0 = như trước. Phát lại 8 trận xk6: phủ 0,14 -> 0,54, chính xác 0,51 -> 0,88
RADAR_VAN_A = float(os.environ.get("RADAR_VAN_A", "8"))
RADAR_VAN_B = float(os.environ.get("RADAR_VAN_B", "1"))
RADAR_VAN_XANH = float(os.environ.get("RADAR_VAN_XANH", "1.01"))   # ô có tỉ lệ điểm xanh (B − R >= 25) >= chừng này không là làn (> 1 = tắt; thử 0,6: không hơn, làn có điểm xanh ngọc)
RADAR_VAN_NC = float(os.environ.get("RADAR_VAN_NC", "70"))   # bàn dùng vân khi trung vị R − G các ô của NỀN > chừng này (Xứ Kẹo 6 ~ 103: luật "sáng hơn nền" gần như mù; gỗ tc15 ~ 41: giữ luật cũ). Theo màu nền, không theo tên map. -999 = vân mọi bàn (tc15 phủ 0,42 -> 0,55 nhưng phát lại 30 trận lệnh vào nước thật 269 -> 300, bóng 85 -> 76). Thử theo TỪNG Ô (nền ô > 70): xk6 phủ chỉ 0,43 (ô thùng vỡ nền cũ R − G 25–52 mất vân)
RADAR_VAN_NGUOI = float(os.environ.get("RADAR_VAN_NGUOI", "60"))   # ô có NGƯỜI (chân ±0,3 cột + ô trên đầu của mình / mũ / máy: hình nhân vật cũng có vân; ô thân theo luật vân đúng chỉ 45–52 %) đòi |Laplace| R − G TB lõi ô > chừng này (chấm li ti; ô thân đúng 78–84 %); <= 0 = như ô thường
RADAR_VAN_NUOC = float(os.environ.get("RADAR_VAN_NUOC", "0.8"))   # s: (RADAR_VAN, mọi bàn) Ban.cap_radar: ô có nước thật trong chừng này giây gần nhất KHÔNG là làn (vân trắng của tia / tia đang tắt giống làn: 24 % ô "làn" vân là ô đang / vừa có nước)
RADAR_GIO = os.environ.get("RADAR_GIO", "1") != "0"   # (MẶC ĐỊNH BẬT) Ban.gio_no: ô "chỉ Radar" (làn chưa có bóng đã biết giải thích) mà làn hiện SAU lúc bấm Radar > 0,5 s (bóng vừa đặt) nổ lúc hiện + RADAR_GIO_S và KHÔNG cấm cứng (đi xuyên / chờ như bóng thường; đo 16 trận: nước thật sau lúc làn hiện trung vị 2,9 s, P20 2,5 s); làn có sẵn lúc bấm: như cũ (max(hiện + 1,5, bây giờ + 0,5), cấm); quá lúc hiện + RADAR_BO_S chưa thấy nước = làn cũ / giả: bỏ. Lúc hiện = sớm nhất đoạn làn liền cùng hàng / cột, mất <= 1 s không đếm lại, thấy nước ở ô rồi làn còn = bóng khác (đếm từ lúc thấy nước). 0 = như trước (mọi ô chỉ-Radar: max(hiện + 1,5, bây giờ + 0,5), cấm cứng)
GIO_NO_THUAN = os.environ.get("GIO_NO_THUAN", "1") != "0"   # (17/12 tối) Ban.gio_no(t, ghi=False) trong thu_dat: giả lập đặt bóng KHÔNG ghi đè trạng thái thật (vua / cam / bom_an / _an_ds; trước: đặt thành công thì cả khung còn lại dùng cam / vua / bom ẩn của bàn GIẢ LẬP); _bfs đọc cam / vua từ te của chính lần gio_no đó. 0 = như trước
RADAR_GIO_S = float(os.environ.get("RADAR_GIO_S", "2.5"))
RADAR_BO_S = float(os.environ.get("RADAR_BO_S", "4.0"))
# MOVE LIÊN TỤC (17/12/2026 chiều, NGUOI_DUNG_CHOT 22 / 38 / 39 / 48; GHI_CHU "Move liên tục (17/12 chiều)"; nao/move_lien.py). 0 = y hệt tu21
MOVE_LIEN = TU_DUY and PHANH_SOM and os.environ.get("MOVE_LIEN", "1") != "0"   # (MẶC ĐỊNH BẬT 17/12 chiều, đo: GHI_CHU "Move liên tục"; 0 = y hệt tu21) KHÔNG BAO GIỜ NHẢ HẾT PHÍM HƯỚNG: khung nào não / cửa an toàn ra "nhả" (đứng, tới đích, chờ, chặn, xung lắc) thì giữ phím ÉP TƯỜNG (thân không đi) hoặc phím đi sang ô an toàn (cửa an toàn duyệt); đặt bóng khi đang đi (ô = chỗ thân lúc Space có hiệu lực) + Space kèm phím chạy; mất dấu / Kim / nhốt vẫn giữ phím
MOVE_DAT_TAM = float(os.environ.get("MOVE_DAT_TAM", "0.3"))   # ô: MOVE_LIEN đặt bóng khi đang đi: chỗ thân dự báo lúc Space có hiệu lực (tốc nhanh VÀ tốc 0,6×) cùng 1 ô, cách tâm ô <= chừng này mỗi trục
MOVE_DAT_F = tuple(float(x) for x in os.environ.get("MOVE_DAT_F", "0.6,1.4").split(","))   # MOVE_LIEN đặt khi đang đi: thân đi thêm f·v·T_TRE trước khi Space có hiệu lực, f trong khoảng này (tuổi ảnh 0,03–0,08 s + trễ phím); cả khoảng phải cùng 1 ô
MOVE_DAT_V2 = os.environ.get("MOVE_DAT_V2", "0") != "0"   # (TẮT: mô phỏng 30 lượt bóng 881 -> 845, không lợi) MOVE_LIEN (luật 48 bổ sung 17/12: ĐẶT KHI ĐANG CHẠY, không nhả): tin tốc đo của di_o khi phím giữ đều 2 lệnh; đang chạy thì không chờ ở ô đặt; tới đặt (toi_dat) đi xuyên ô đích như tuần
MOVE_MAT_S = float(os.environ.get("MOVE_MAT_S", "0.3"))       # s: MOVE_LIEN mất dấu (không mũi tên / mũ / đoán): giữ phím cũ tối đa chừng này rồi mới nhả (đi mù)
# Không ảnh hưởng quyết định của não (độc lập TU_DUY):
DIO_KET = os.environ.get("DIO_KET", "1") != "0"   # 16/12: di_o._ket: thân đứng im >= 0,3 s dù phím đã giữ >= 0,2 s thì không dự báo "còn trôi theo lệnh cũ". 0 = như tu2 gốc
DIEM_DOI = os.environ.get("DIEM_DOI", "1") != "0"   # 1A: cham_diem.py chấm thêm cột điểm mới (diem_moi-v1); 0 = bảng y hệt nhin7
# GỤC NHẦM (16/12/2026 lô tu4: "mất dấu > 3 s – coi như đã gục" khi nhân vật CÒN SỐNG; GHI_CHU.md mục "Gục nhầm"). Độc lập TU_DUY / DOT2:
MU_MEP_RONG = os.environ.get("MU_MEP_RONG", "1") != "0"   # nhin_ban.mu_cat_mep: mũ bị mép trên bàn cắt khi nhân vật nghiêng mặt / hàng 1 chỉ còn mảng cao 21–28 px (trước: chỉ <= 20 px -> mất vị trí 40 s HLM36 031053, 30 s BLUEE 030210). 0 = như tu4
MU_VIEN = TU_DUY and os.environ.get("MU_VIEN", "1") != "0"   # 17/12 (GHI_CHU "Xứ Kẹo 6: không đặt bóng đầu trận"): nhin_ban.toi_o dùng toi_o_vien (nhận mình trên mép trên bằng mũ đỏ khi mũi tên bị cắt) CẢ KHI SAN_TRUOC=0 (map ≠ tc15): xk6 xuất phát hàng 0–1 mất dấu 3,3–4,1 s đầu. 0 = như tu19
MU_MEP_HEP = os.environ.get("MU_MEP_HEP", "1") != "0"   # 17/12 (GHI_CHU "Trúng sớm đầu trận"): mu_cat_mep nhận mảng mũ đỏ rộng >= 22 px (trước >= 30) khi diện tích >= 300: HLM36 051842 đứng hàng 0 mù 34 s vì mảng mũ bên trái chỉ rộng 25 px (mảng bên phải y > 28 bị loại). 0 = như tu16
CHET_CHAN_DUNG = os.environ.get("CHET_CHAN_DUNG", "1") != "0"   # nao._vi_tri: chỉ coi là GỤC khi chân dung mình trong danh sách người chơi (HUD phải) hiện mặt KHÓC (nhan_dien/chan_dung.py); mất dấu mà chân dung còn sống = vẫn sống, tìm tiếp. 0 = như tu4 (mất dấu > 3 s = gục)
CHET_GIU = os.environ.get("CHET_GIU", "1") != "0"   # nao._vi_tri: đã gục bằng chân dung khóc thì GIỮ chet (mũ đỏ thấy lại là của nick kia, cả 2 nick đội mũ đỏ): không nhận mình, không lệnh; chỉ bỏ chet khi chân dung hết khóc CD_SO_KHUNG khung liền (được cứu). 0 = như cũ (thấy mũ là hết chet)
PHONG_RIENG = os.environ.get("PHONG_RIENG", "0") != "0"   # 16/12/2026 (mục 34 NGUOI_DUNG_CHOT): chế độ `chay.py tap1` = mỗi nick 1 phòng riêng, nick nào cũng là CHỦ (hàng 0 danh sách người chơi); chay.py tap1 tự đặt True. cham_diem tự nhận từ lenh.jsonl (lo.lenh = tap1)
CD_HANG = {"hlm36": 0, "bluee": 5}                         # hàng danh sách người chơi (0 = trên cùng) theo nick (HLM36 chủ phòng hàng 0, BLUEE hàng 5; đo 16/12 bản 800x632)
CD_NGUONG = {"hlm36": 0.36, "bluee": 0.16}                 # tỉ lệ điểm trắng (min(B,G,R) > 195) ở nửa dưới chân dung: sống <= 0,331 / 0,114, khóc >= 0,387 / 0,206 (22 lượt tu2–tu4, ~17000 khung, 0 nhầm)
CD_SO_KHUNG = int(os.environ.get("CD_SO_KHUNG", "3"))       # số khung liền mặt khóc mới kết luận gục (khung nhiễu 1 lần)
CD_MAT_MAX_S = float(os.environ.get("CD_MAT_MAX_S", "60"))  # s: mất dấu liền chừng này mà chân dung vẫn "sống" thì cũng coi gục (bang qua_lau; chống chờ vô hạn). Nick không có trong CD_HANG: luật cũ 3 s
KHOC_NEN = os.environ.get("KHOC_NEN", "1") != "0"   # 17/12 (GHI_CHU "Né sau tu18 (17/12)"): nao._vi_tri nhận KHÓC theo NỀN của chính lượt (phân vị 25 % tỉ lệ trắng chân dung các lần đọc lúc THẤY mình, 1–30 s như bộ chấm; khóc = > nền + chan_dung.CD_TANG 0,05), không bỏ chân dung khi tỉ lệ lúc sống > ngưỡng tuyệt đối CD_NGUONG. Lỗi: Siêu Thiên Sứ (tóc trắng) sống 0,38–0,42 > 0,36 -> "chân dung hàng sai" -> luật mất dấu 3 s = gục, ngừng điều khiển 7 s (HLM36 100701 27,8–35,1 s). Chưa có lần đọc nào: ngưỡng cũ. 0 = như tu18
KHOC_NEN_MIN = int(os.environ.get("KHOC_NEN_MIN", "3"))   # số lần đọc lúc sống tối thiểu để dùng nền (ít hơn: nền = lần đọc lớn nhất đã có)
# PHÍM MŨI TÊN CHẾT (16/12/2026: game HLM36 nuốt mũi tên từ 01:47, tool đánh tiếp 6 trận vô ích; nao/phim_chet.py, LOI_HAY_GAP.md). Độc lập TU_DUY (không đổi quyết định của não)
PHIM_CHET = os.environ.get("PHIM_CHET", "1") != "0"              # phát hiện: giữ hướng >= 1 s mà thân không tiến trên sàn trống >= 3 lần / 20 s (hoặc đứng <= 2 ô sau 30 s dù có lệnh đi) -> log "PHÍM MŨI TÊN CHẾT". 0 = tắt
TU_MO_LAI_GAME = os.environ.get("TU_MO_LAI_GAME", "1") != "0"    # phát hiện xong, hết trận đó: tool tự kill -9 game nick đó + mo_game.sh + đăng nhập + hồi phục (dieu_khien/mo_lai.py). Hỏng 2 lần thì dừng lô. 0 = chỉ ghi log. MO_LAI_KHO=1: thử khô (chỉ in lệnh, không chạy)
SO_TRAN_MAC_DINH = 5                                # 1E: lô mặc định 5 trận (chay.py: --mot > --so N > env SO_TRAN > 5)
def ghi_lenh_bat(): return os.environ.get("GHI_LENH", "1") != "0"   # 1E: tran.py ghi lenh.jsonl (đọc lúc gọi để kiểm tắt / bật được)

# ---------------- ngưỡng nhận diện (nhan_dien/nhin_ban.py) ----------------
NUOC_O = 120   # điểm xanh tối thiểu trong 1 ô (40x40 = 1600) để tính là ô nước
MANH_N, MANH_R = int(os.environ.get("MANH_N", "100")), int(os.environ.get("MANH_R", "130"))
BONG_N, BONG_R, BONG_TRANG = int(os.environ.get("BONG_N", "150")), 114, 0.06
ER5_MIN = int(os.environ.get("ER5_MIN", "20"))   # 0 = tắt lọc er5
BONG_DAC = int(os.environ.get("BONG_DAC", "450"))   # bóng thật đo 514–795 điểm xanh / ô; ô nằm trong dãy tia mà < 450 thì là thân tia

# ---------------- đồ rơi (nhan_dien/nhin_hud.py) ----------------
# Mẫu cắt 15/12/2026 từ ảnh kiem_tra (nuoc: bình thuốc, giay: giày trượt đỏ, bom: bóng có mắt) + mặt nạ màu; (dx, dy) =
# toạ độ mẫu so với góc ô của món. TM_CCOEFF_NORMED có mặt nạ, ngưỡng 0,8: bộ ảnh 26 đúng / 2 sai.
DO_LECH = {"nuoc": (4, -24), "giay": (2, -16), "bom": (2, -19)}
if NHAT_ULTRA: DO_LECH["ultra"] = (0, -24)   # Nhím tím đầu lâu (38 x 45 px, mẫu = ảnh trung vị 62 lần rơi; đo 17/12)
if NHAT_KIM: DO_LECH["kim"] = (0, -18)             # Kim rơi "quạt xanh" (40 x 40 px, mẫu = trung vị 30 lần rơi sạch; đo 17/12)
if NHAT_QUY_DO: DO_LECH["quydo"] = (-2, -20)       # Quỷ đỏ (44 x 42 px, mẫu = trung vị 13 lần rơi sạch; đo 17/12)
if NHAT_KINH_DUONG: DO_LECH["kinh"] = (-3, -20)   # Kính soi rơi "xe xanh trắng" (46 x 40 px, mẫu = trung vị 41 lần rơi sạch; đo 17/12)
DO_NGUONG = 0.8

# ---------------- Kính soi, bảng V (nao/kinh_soi.py) ----------------
BUOC_O = 34.25   # bước giữa 2 ô trong bảng V (px)

# ---------------- toạ độ nút phòng chờ / sảnh (800x632; dieu_khien/tim.py, dung_phong.py) ----------------
SAN_SANG = (595, 555)   # nút SẴN SÀNG của người không phải chủ phòng (phòng chờ)
TU_DONG = (732, 567)    # ô TỰ ĐỘNG (tự sẵn sàng) cạnh nút BẮT ĐẦU / SẴN SÀNG
DAI_CHIEN = (253, 275)   # ô ĐẠI CHIẾN trong bảng TẠO PHÒNG (15/12/2026); người dùng: Đại chiến cũng ra Dark Hero, không cần chọn map
DAU_TRUONG = (546, 280)        # thẻ ĐẤU TRƯỜNG trong bảng TẠO PHÒNG
XEM_TOAN_BO = (565, 165)       # nút XEM TOÀN BỘ trong bảng CHỌN BẢN ĐỒ (cây đủ nhóm)
CUON_XUONG, CUON_LEN, CUON_LEN2 = (637, 470), (637, 300), (637, 236)   # bấm vào rãnh cuộn: nhảy 1 trang
SLOT_X = (75, 181, 287, 395)   # 4 ô máy hàng dưới (y 318); LEVEL lên (x + 32, 307), xuống (x + 32, 349)
LV_LEN_Y, LV_XUONG_Y = 307, 349
NGUONG_SK = 0.93               # điểm biểu tượng level: Siêu khó 1,00 / Khó 0,81 / Thường 0,66 (đo 15/12/2026, 1200)

# ---------------- log ----------------
LOG = None   # file log đang mở (tim.py gán: hs.LOG = open(...)); cap.LOG trỏ cùng file
def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s, flush=True)
    if LOG: LOG.write(s + "\n"); LOG.flush()
