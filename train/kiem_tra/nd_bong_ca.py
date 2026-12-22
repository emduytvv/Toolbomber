"""nd_bong_ca.py: xuất CA LỖI mà bộ đo nd_bong_do báo (file --json của `nd_bong_kho.py do`) thành ảnh + ca.md để NGƯỜI / Codex chấm tay
(bộ đo có đúng không). Không sửa gì trong du_lieu/.

    .venv/bin/python train/kiem_tra/nd_bong_ca.py ket_qua.json THU_MUC_RA [--n 24] [--gop] [--loai mat:tau,sot_han:khac]
    .venv/bin/python train/kiem_tra/nd_bong_ca.py --dem THU_MUC_RA      # đếm kết quả đã chấm tay (cột chấm trong ca.md)
Mỗi loại lỗi (gộp 2 nick) 1 thư mục con: <id>.png (trên: cả khung, ô khoanh đỏ + phóng to 3x3 ô; dưới: 5 ảnh 5x5 ô theo thời gian)
+ ca.md (bảng: id, trận, nick, giây, ô, bộ đo báo gì, cột để chấm)."""
import os, sys, re, json, random
import cv2, numpy as np
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
from chung.hang_so import GHI

MO_TA = {
    "matdt": "Bóng đã thấy rồi MẤT ở khung này (chớp tắt) trước khi nổ; cột thêm = tiêu chí nhận diện bị trượt (khong_diem: gần như không còn điểm xanh; it_diem / R_cao / trang / e5: bóng bị che một phần hoặc lẫn màu; lego_yeu: bóng lego lúc ép dẹt; loc_khac: bị coi là thân tia) + nguyên nhân bộ đo đoán. Ảnh giữa = khung bị mất. Chấm: ở ảnh giữa bóng còn nhìn thấy bằng mắt không (thấy rõ = lỗi nhận diện nên sửa; bị che kín = không sửa được bằng nhìn), bị gì che?",
    "sot_han": "Bóng THẬT (nổ thật, màn kia hoặc bấm Space xác nhận) mà màn này KHÔNG thấy lần nào suốt đời bóng. Chấm: ô khoanh có bóng thật không? bị gì che?",
    "muon": "Bóng thật nhưng màn này thấy MUỘN > 0,5 s (ảnh giữa = lúc bóng lẽ ra đã hiện ~0,3 s). Chấm: ảnh giữa có thấy bóng bằng mắt không? bị gì che?",
    "mat": "Bóng đã thấy rồi MẤT ở khung này (chớp tắt) trước khi nổ. Ảnh giữa = khung bị mất. Chấm: ở ảnh giữa bóng còn nhìn thấy bằng mắt không (nếu có: lỗi nhận diện), bị gì che?",
    "gia": "Màn này báo BÓNG ở ô khoanh nhưng không có vụ nổ nào sau đó (bóng ma / lệch ô / vật đứng yên). Chấm: ô khoanh có bóng thật không? là gì (đồ rơi, người, tia, ...)?",
    "no_khong_bong": "Có cụm NƯỚC mới (vụ nổ) mà cả hai màn không thấy bóng nào trước đó. Ảnh cuối = lúc nước hiện; các ảnh trước = 2,5 / 1,5 / 0,8 / 0,3 s trước. Chấm: có bóng thật ở gần ô khoanh trước đó không? sao không thấy (che / màu lạ / không phải vụ nổ)?",
    "tia_ngan": "Tia của một vụ nổ ở màn này NGẮN hơn màn kia; ô khoanh = ô đầu tiên màn này thiếu nước. Chấm: ô khoanh có nước thật không? bị gì che?",
    "nuoc_thieu": "Màn kia thấy nước ổn định ở ô khoanh mà màn này không (khung gần nhất). Chấm: ô khoanh ở ảnh giữa có nước thật không?",
}
LECH = {"no_khong_bong": (-2.5, -1.5, -0.8, -0.3, 0.0), "sot_han": (-1.0, -0.5, 0.0, 0.5, 1.0), "muon": (-0.3, 0.0, 0.3, 0.6, 0.9)}


def ds_anh(d):
    out = []
    for f in os.listdir(d):
        if re.match(r"^\d{4}\.\d{2}\.(png|jpg)$", f): out.append((float(f[:7]), f))
    return sorted(out)


def cat(a, o, nua, zoom):
    c, r = o; x, y = 20 + 40 * c + 20, 70 + 40 * r + 20
    p = np.zeros((632 + 2 * nua, 800 + 2 * nua, 3), np.uint8); p[nua:nua + 632, nua:nua + 800] = a
    v = p[y:y + 2 * nua, x:x + 2 * nua].copy()
    cv2.rectangle(v, (nua - 20, nua - 20), (nua + 20, nua + 20), (0, 0, 255), 1)
    return cv2.resize(v, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST)


def ve_ca(d, o, t, lech, ra):
    an = ds_anh(d)
    if not an: return False
    gan = lambda tt: min(an, key=lambda x: abs(x[0] - tt))
    t0, f0 = gan(t)
    a = cv2.imread(os.path.join(d, f0))
    if a is None: return False
    full = a.copy(); c, r = o
    cv2.rectangle(full, (20 + 40 * c, 70 + 40 * r), (60 + 40 * c, 110 + 40 * r), (0, 0, 255), 2)
    to = cat(a, o, 60, 5)   # 120 px -> 600
    tren = np.zeros((632, 1400, 3), np.uint8); tren[:, :800] = full; tren[:600, 800:1400] = to
    cv2.putText(tren, f"{os.path.basename(d)} t={f0} o=({c},{r})", (5, 628), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    hang = []
    for dl in lech:
        tt, ff = gan(t + dl); b = cv2.imread(os.path.join(d, ff))
        v = cat(b, o, 100, 1.4) if b is not None else np.zeros((280, 280, 3), np.uint8)
        cv2.putText(v, f"{ff[:7]}{ff[-3]} ({dl:+.1f})", (3, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
        hang.append(v)
    cv2.imwrite(ra, np.vstack([tren, np.hstack(hang)]))
    return True


def main(a):
    kq = json.load(open(a[0])); ra = a[1]
    n = int(a[a.index("--n") + 1]) if "--n" in a else 24
    chi = a[a.index("--loai") + 1].split(",") if "--loai" in a else None
    nhom = {}
    for k, v in kq["ca"].items():
        if k in ("bam_no", "song_thay") or k.endswith(":tre"): continue
        loai = k.split(":", 1)[1] if k.startswith(("hlm36:", "bluee:")) else k
        if "--gop" in a:   # gộp theo họ lỗi (sot_han, muon, matdt, gia, ...), nguyên nhân bộ đo đoán ghi vào cột "thêm"
            ho, _, con = loai.partition(":"); v = [list(x[:3]) + [con] + list(x[3:]) for x in v]; loai = ho
        nhom.setdefault(loai, []).extend(v)
    for loai, ds in sorted(nhom.items()):
        if chi and loai not in chi: continue
        goc = loai.split(":")[0]
        rd = random.Random(loai); ds = list(ds); rd.shuffle(ds); ds = ds[:n]
        thu = os.path.join(ra, loai.replace(":", "_")); os.makedirs(thu, exist_ok=True)
        dong = [f"# {loai} ({len(nhom[loai])} ca bộ đo báo, xuất {len(ds)})", "", MO_TA.get(goc, ""), "",
                "Ô = (cột, hàng) từ 0; giây = thời gian trong trận của nick đó (tên ảnh). Cột `chấm`: **đúng lỗi** / **báo nhầm** (bộ đo sai) / **không rõ**, kèm ghi chú (bị gì che, là vật gì).", "",
                "| id | ảnh | trận / nick | giây | ô | thêm | chấm | ghi chú |", "|---|---|---|---|---|---|---|---|"]
        for i, x in enumerate(ds):
            d = os.path.join(GHI, x[0]); o = tuple(x[1]); t = float(x[2])
            lech = LECH.get(goc, (-0.4, -0.2, 0.0, 0.2, 0.4))
            f = f"{i:02d}.png"
            ok = ve_ca(d, o, t, lech, os.path.join(thu, f))
            nick = "bluee" if "_bluee" in x[0] else "hlm36"
            dong.append(f"| {i:02d} | {f if ok else '(thiếu ảnh)'} | {x[0][:15]} / {nick} | {t:.2f} | ({o[0]},{o[1]}) | {' '.join(str(y) for y in x[3:])} | | |")
        open(os.path.join(thu, "ca.md"), "w").write("\n".join(dong) + "\n")
        print(f"{loai}: {len(ds)} ca -> {thu}")


def dem(thu):
    """đếm kết quả chấm tay trong mọi <thu>/*/ca.md: cột chấm 'đúng lỗi' / 'báo nhầm' / 'không rõ' -> tỉ lệ bộ đo đúng từng loại"""
    for loai in sorted(os.listdir(thu)):
        f = os.path.join(thu, loai, "ca.md")
        if not os.path.exists(f): continue
        c = {"đúng": 0, "nhầm": 0, "không rõ": 0, "chưa chấm": 0}
        for ln in open(f):
            if not ln.startswith("| ") or ln.startswith("| id") : continue
            o = [x.strip().lower() for x in ln.split("|")]
            if len(o) < 9: continue
            ch = o[7]
            k = "đúng" if "đúng" in ch else "nhầm" if "nhầm" in ch else "không rõ" if "rõ" in ch else "chưa chấm"
            c[k] += 1
        n = c["đúng"] + c["nhầm"]
        print(f"{loai}: bộ đo đúng {c['đúng']}/{n} ({100 * c['đúng'] / max(1, n):.0f} %), không rõ {c['không rõ']}, chưa chấm {c['chưa chấm']}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--dem"]: dem(sys.argv[2])
    else: main(sys.argv[1:])
