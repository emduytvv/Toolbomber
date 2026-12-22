# Bàn giao: tool treo game "Sặc Nước Online" trên Windows

Bản Mac đã chạy được (thư mục `~/SacNuocAutoClick` trên máy Mac). Việc của bạn: dựng lại tool này trên Windows.
Người dùng là **Duy**: trả lời tiếng Việt, hỏi bằng câu trắc nghiệm 2–4 đáp án, thích **đơn giản**: một công tắc
"bật là chạy hết, tắt là dừng hết". Không tự commit git.

Rủi ro đã báo Duy: game có cơ chế khoá nick bot (trong file game có chuỗi `BotBan`). Duy chấp nhận.

## Tool phải làm gì

Duy treo **nhiều nick cùng một phòng** (hiện 4 nick, mỗi nick một cửa sổ game), chế độ đánh có round:

1. **Bấm BẮT ĐẦU**: bản game của **chủ phòng** bấm nút BẮT ĐẦU mỗi 1 giây, suốt cả lúc đang đánh.
   Chủ phòng có thể đổi, nên phải chọn được bản nào bấm (có thể nhiều bản nếu Duy treo nhiều phòng).
2. **Đặt bom**: mỗi round, khi đồng hồ góc phải về **mốc** (mặc định Duy đang dùng **01:14**, chỉnh được),
   **mọi nick cùng bấm Space 2 lần** (cách nhau 0,15 s; Duy yêu cầu bấm 2 lần vì 1 lần có lúc trượt).
   Chỉ đọc đồng hồ ở **một** cửa sổ (bản chủ phòng), không đọc từng nick.
3. Tất cả chạy **ngầm**: không chiếm chuột/bàn phím thật, Duy vẫn làm việc khác. Cửa sổ game không bị thu nhỏ
   (thu nhỏ thì không chụp được), nhưng có thể bị che.

Bảng điều khiển (bản Mac là app SwiftUI, Windows dùng gì cũng được, vd. Python + tkinter):
- Công tắc lớn **BẬT TOOL**: bật = bấm BẮT ĐẦU ở các bản đã chọn + chạy đặt bom; tắt = dừng hết.
- Danh sách game đang mở, **tự làm mới mỗi 2 s**; mỗi dòng có 2 công tắc: **BẮT ĐẦU** và **Bom**
  (bản mới mở mặc định bật Bom). Bản bấm BẮT ĐẦU là bản được đọc đồng hồ.
- Thanh **Đặt bom lúc mm:ss** (00:30–01:19), ô X/Y điểm bấm, thanh khoảng cách bấm (0,5–5 s), ô nhật ký.
- Đang bật mà đổi lựa chọn / thông số thì áp dụng ngay.
- Có cờ khởi động `--on` để mở là bật luôn (Duy hay tắt nhầm).

## Sự thật về game (đã đo trên Mac)

Game viết bằng **SDL2**. Trên Mac cửa sổ cao 932 × rộng 1200 điểm **tính cả thanh tiêu đề macOS (~28 px)**;
mọi toạ độ dưới đây đo từ góc trên-trái **của cả cửa sổ Mac**. Sang Windows phải **đo lại** từ ảnh chụp vùng
client (thường = toạ độ Mac trừ ~28 theo y, nhưng DPI scaling có thể đổi tỉ lệ; kiểm bằng ảnh, đừng đoán).

| Thứ | Toạ độ (cửa sổ Mac 1200×932) | Ghi chú |
|---|---|---|
| Nút BẮT ĐẦU | x 772–1052, y 778–858 | điểm bấm đang dùng **(975, 817)** |
| Đồng hồ góc phải | hộp (1020, 105, 1180, 170) | 4 chữ số đèn 7 đoạn màu vàng |
| Ô vật phẩm Ctrl (trong trận) | x ≥ 994, y 755–835 | không được bấm trúng |
| Mép phải bản đồ (trong trận) | x ≈ 942 | không được bấm trúng |

**Vì sao điểm bấm là (975, 817), không phải giữa nút (911, 817):** tool bấm cả lúc đang đánh; cùng toạ độ đó
trong trận là góc dưới-phải bản đồ, bấm trúng làm hỏng nhân vật. (975, 817) trong phòng chờ vẫn trên nút
BẮT ĐẦU, trong trận rơi vào nền xanh khung VẬT PHẨM (giữa mép bản đồ và ô Ctrl). Sang Windows chọn lại điểm
thoả cả hai điều kiện, kiểm bằng ảnh chụp cả phòng chờ lẫn trong trận.

**Đồng hồ ở chế độ này:**
- Bắt đầu từ **01:20** (không phải 01:30), đứng ở 01:20 suốt lúc đếm ngược, rồi chạy xuống.
- Dấu `:` nhấp nháy: đọc từng chữ số, bỏ qua dấu `:`.
- Hết round đồng hồ **đứng yên** (vd. 01:03) chỉ **1–3 giây**, rồi round sau bắt đầu lại 01:20
  **không qua phòng chờ** (có banner "2 ROUND" che bản đồ). Hết trận mới về phòng chờ: vùng đồng hồ không còn
  là đồng hồ → đọc ra "không có".

**Phím:** Space = đặt bom; mũi tên = đi.

**Nhiều bản game:** mỗi bản một nick. Bản mới mở có thể tự đăng nhập nick đã lưu; trùng nick với bản khác thì
một bản bị đá ra → nhắc Duy đăng nhập nick khác.

## Đọc đồng hồ (dùng lại nguyên, chỉ đổi BOX)

Không dùng OCR (đã thử Vision trên Mac, sai với font này). Đọc kiểu đèn 7 đoạn: xem điểm giữa mỗi đoạn có sáng
vàng không. Đã kiểm đúng 100% trên ~85 khung hình thật. File gốc `clock.py`:

```python
BOX = (1020, 105, 1180, 170)               # vùng đồng hồ trên cửa sổ Mac 1200x932 -> đo lại trên Windows
DIGITS_X = (17, 47, 89, 119)                # mép trái 4 chữ số trong vùng trên, mỗi số rộng 25, cao 34 từ y=20
SEG = {"a": (12, 1), "b": (23, 9), "c": (23, 25), "d": (12, 32), "e": (1, 25), "f": (1, 9), "g": (12, 16)}
CODE = {"abcdef": 0, "bc": 1, "abdeg": 2, "abcdg": 3, "bcfg": 4, "acdfg": 5, "acdefg": 6,
        "abc": 7, "abcdefg": 8, "abcdfg": 9, "abcf": 7}

def lit(im, x, y):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            r, g, b = im.getpixel((x + dx, y + dy))[:3]
            if r > 180 and b < 90: return True
    return False

def read(crop):
    """crop: ảnh RGB vùng BOX. Trả về số giây còn lại, hoặc None nếu không phải đồng hồ."""
    ds = []
    for x0 in DIGITS_X:
        code = "".join(s for s, (dx, dy) in SEG.items() if lit(crop, x0 + dx, 20 + dy))
        if code not in CODE: return None
        ds.append(CODE[code])
    return (ds[0] * 10 + ds[1]) * 60 + ds[2] * 10 + ds[3]
```

Nếu ảnh Windows khác tỉ lệ 1:1 so với Mac, resize vùng đồng hồ về 160×65 trước khi đọc, hoặc đo lại các hằng số.

## Logic đặt bom (bản Mac, `bomb.py`)

`bomb.py AT PID...`: PID đầu là bản đọc đồng hồ, mọi PID đều bấm.

```
armed = False; released = True; last, since = None, now
lặp mỗi 0.2 s:
  s = đọc đồng hồ bản đầu (số giây / None / lỗi chụp)
  lỗi chụp: game tắt thì dừng, không thì chờ 2 s
  nếu s != last: last, since = s, now
  nếu chưa released và (now - since) > 1.5 s:      # hết round hoặc về phòng
      nhấp nhanh Space (nhấn 30 ms rồi nhả) ở mọi nick; released = True
  nếu s là số:
      s > AT            -> armed = True              (thấy đồng hồ trên mốc)
      armed và s <= AT  -> armed = False; nếu s >= AT-2 thì mọi nick bấm Space 2 lần, released = False
```

- Hết round đồng hồ đứng yên ở số < mốc, nên chỉ bấm khi thấy đồng hồ **đi từ trên mốc xuống**: không bấm lặp.
- `AT-2`: chụp chậm có khi lỡ đúng giây mốc. Trên Mac mỗi lần chụp mất 1,3–2,5 s; Windows nhanh hơn nhiều.
- Ngưỡng "đứng yên > 1.5 s" an toàn vì đang chạy thì số đổi mỗi giây. Đừng dùng "2 lần đọc giống nhau" (chụp
  nhanh thì 2 lần trong cùng một giây giống nhau → nhấp Space giữa round = thêm bom).

## Lỗi đã gặp, chưa giải xong

**Bom tự đặt ngay đầu round 2.** Nick nào lúc bấm Space chưa đặt được bom (đứng chung ô với nick khác, hoặc
đang bị nhốt bong bóng) thì có vẻ game **giữ lượt bấm** và tự đặt ngay khi round sau bắt đầu. Đây là phỏng đoán
từ ảnh chụp, **chưa chứng minh**. Đã thử:
- Chỉ gửi lệnh nhả Space: vô tác dụng (SDL lọc lệnh nhả khi nó tưởng phím đã nhả).
- Nhấp nhanh Space (nhấn + nhả) khi đồng hồ đứng yên > 1.5 s: đang dùng; trên Mac chỉ bắt được ~1/2 lần hết
  round vì chụp chậm. Chưa xác nhận nhấp có xoá được lượt treo không.
- Phương án dự phòng đã nêu với Duy, chưa làm: (1) chỉ nick chủ phòng bấm Space; (2) bấm thêm một lần ở
  khoảng 01:08 để xài luôn lượt treo trong round đó.
Trên Windows chụp nhanh hơn nên hãy kiểm lại giả thuyết: chụp liên tục đầu round 2, xem nick nào bị nhốt sớm.

**Bài học về phím:** gửi phím vào game chạy nền thì luôn gửi **cả nhấn lẫn nhả**. Gửi riêng lệnh nhả để "gỡ
kẹt" không ăn. Bản Mac từng bị nhân vật đi mãi sang trận sau vì lý do này (chế độ cũ chạy vòng bằng mũi tên),
chữa bằng nhấp nhanh từng phím mũi tên (nhấn 30 ms, nhả).

## Gợi ý kỹ thuật cho Windows (chưa thử)

- **Bấm chuột nền:** `PostMessage(hwnd, WM_MOUSEMOVE, 0, MAKELPARAM(x, y))` rồi `WM_LBUTTONDOWN`
  (`wParam = MK_LBUTTON`), chờ ~60 ms, `WM_LBUTTONUP`; toạ độ là **client**. Gửi `WM_MOUSEMOVE` trước vì SDL lấy
  vị trí bấm từ lần di chuột cuối (trên Mac cũng phải làm vậy). Không ăn thì thử thêm `WM_ACTIVATE` /
  `WM_MOUSEACTIVATE`, hoặc AutoHotkey `ControlClick` với `NA`.
- **Phím nền:** `PostMessage(hwnd, WM_KEYDOWN, VK_SPACE, lParam)` và `WM_KEYUP`, lParam có **scan code**
  (Space = 0x39; KEYUP thêm bit 30, 31). SDL2 trên Windows đọc scan code từ lParam, thiếu là không nhận.
- **Chụp cửa sổ bị che:** `PrintWindow(hwnd, hdc, PW_RENDERFULLCONTENT=2)` (game vẽ bằng GPU, cờ 0 ra đen).
  Cửa sổ thu nhỏ thì không chụp được: báo trong nhật ký "không chụp được, chờ", không dừng tool.
- **Liệt kê bản game:** tìm mọi cửa sổ top-level của tiến trình game (EnumWindows + GetWindowThreadProcessId),
  lấy cửa sổ lớn nhất, bỏ cửa sổ phụ nhỏ.
- **Mở nhiều bản:** chạy file .exe nhiều lần; nếu game chặn (mutex một-bản) thì báo Duy.
- Thư viện gợi ý: Python + `pywin32` + `Pillow`; hoặc AutoHotkey v2 nếu PostMessage khó.
- Nếu game chạy quyền Admin, tool cũng phải chạy Admin (UIPI chặn PostMessage từ tiến trình quyền thấp).

## Kiểm chứng trước khi báo Duy "xong"

1. Chụp được cửa sổ game khi bị cửa sổ khác che; đọc đồng hồ đúng ở ≥ 20 khung hình liên tiếp (in ra so với ảnh).
2. Bấm BẮT ĐẦU ngầm: con trỏ thật không nhúc nhích, game vào trận. Chụp trong trận: điểm bấm không trúng bản đồ
   hay ô vật phẩm.
3. Đặt bom: theo dõi ≥ 3 round, mọi nick bấm đúng mốc, mỗi round một đợt; chụp đầu round 2 xem có bom sớm không.
4. Tắt công tắc: hết bấm BẮT ĐẦU và hết đặt bom.

## Chế độ cũ (chỉ cần nếu Duy hỏi)

Chế độ "lây zombie" trước đây: 2 nick chạy vòng ngoài bản đồ ngược chiều nhau để chạm nhau, chỉ đi khi đồng hồ
(kiểu khác, bắt đầu 01:30) về mốc (Duy hay dùng 01:20), mỗi phím mũi tên giữ ~5 s. Script Mac: `hang.py`.
Đầu mỗi trận nhấp nhanh 4 mũi tên để gỡ kẹt. Bảng Mac có lựa chọn "Chạy vòng chạm nhau" cho chế độ này.
