# Não bot mới (đọc bộ nhớ): NÉ + DI CHUYỂN + FARM + NHẶT ĐỒ

**Bản Claude · 18/12/2026 · chờ duyệt.** Sân test: HLM36, Thuyền Chiến 15, Đấu trường, 4 máy Cực khó. Luật gốc: [CHOT.md](../../CHOT.md).
Ký hiệu **[ĐO n]** = số chưa biết, đo theo mục 6. Số không có ký hiệu là số đã đo, có nguồn trong ghi chú dự án.

## 0. Tóm tắt

1. **Một vòng lặp duy nhất**: đọc bộ nhớ → dựng bàn → bản đồ nguy hiểm → chọn việc → qua **1 cửa an toàn** → phím. Không có đường tắt nào bỏ qua cửa.
2. **Mỗi ô có các khoảng giờ "đỏ"** [sớm nhất, muộn nhất], tính từ mọi bóng đã biết, gồm nổ dây chuyền và thùng vỡ mở đường cho tia sau.
3. **Cửa an toàn**: chỉ bấm một phím khi đi theo phím đó xong **vẫn còn đường tới ô trú sống qua hết mọi bóng đang có**. Đặt bóng cũng qua cửa này.
4. Đang ở ô an toàn thì **không bước vào ô đỏ**. Chỉ khi đã ở trong vùng đỏ (gồm lúc vừa đặt bóng) mới được đi trong đỏ để ra.
5. **Dữ liệu chuẩn chưa đủ để hết dính.** Bot cũ: 12/21 ca trúng (lô tu13) là *đã biết ô nguy mà kẹt*. Nên trọng tâm là **giữ đường thoát từ trước**, không phải chạy nhanh lúc nguy.
6. **Luôn giữ ≥ 1 phím hướng**: bấm phím mới trước, nhả phím cũ sau. Cần ở yên thì ép tường cứng, rồi mới tới lắc trong ô. Không ép vào thùng đẩy được.
7. **Farm = đặt ké khi chạy**: đi ngang ô nào phá được thùng mới và còn đường rút thì bấm Space, không dừng. Còn suất thì đặt tiếp.
8. **Tầm bóng máy**: lúc đầu coi dài tới vật cản. Học tầm từng máy chạy ngầm, chỉ đem dùng khi đã chứng minh không đoán thiếu lần nào.
9. **Đo trước, code não sau**: 16 số đo bằng bộ nhớ, quan trọng nhất là trễ phím, hai phím cùng giữ, thân trúng tia tính theo tâm hay mép.
10. Làm 8 bước nhỏ (0–7), bước nào cũng có bản **xem không bấm**. Đích: 0 lần dính trong 10 trận liên tiếp, và vẫn farm thật.

## 1. Kiến trúc

```
game (dylib, socket 1 khách)            key stream (có sẵn, gửi phím thẳng PID game)
        │ chỉ đọc                                   ▲
        ▼                                           │
┌──────────────── TIẾN TRÌNH NÃO (1 tiến trình / 1 game) ─────────────────┐
│ doc → ban → nguy → viec → cua → phim        (1 luồng, chạy lần lượt)    │
│                      └→ hàng đợi → luồng ghi trận (đầy thì bỏ, đếm lại) │
└──────────────────────┬──────────────────────────────────────────────────┘
                       ▼ gửi 1 chiều, không chờ
              CỬA SỔ NÃO (tiến trình riêng, hỏng cũng không ảnh hưởng não)
```

| Khối (`Bot_auto/nao/`) | Việc | Không được làm |
|---|---|---|
| `doc.py` | Đọc 1 ảnh chụp trọn vẹn: giờ, lưới, bóng, tia, đồ, người. Ảnh nào rách thì bỏ | Suy đoán |
| `ban.py` | Nhớ qua thời gian: giờ thấy từng bóng, chủ, tầm từng máy, tốc thật, món từng biến mất | Quyết định |
| `nguy.py` | Ô → các khoảng giờ đỏ. Hàm thuần: cùng đầu vào thì cùng kết quả | Đọc game |
| `duong.py` | Tìm đường theo ô × khoảng an toàn (mục 3). Hàm thuần | |
| `viec.py` | Danh sách việc theo thứ tự CHOT, mỗi việc trả về đích + đường | Gửi phím |
| `cua.py` | Duyệt lệnh cuối cùng (phím hướng + Space) | Bị bỏ qua |
| `phim.py` | Giữ bất biến ≥ 1 phím, nối phím, kiểm nhân vật có đi thật | Tự chọn hướng |
| `ghi.py`, `cua_so.py`, `mo_xe.py` | Ghi trận, cửa sổ não, tìm lý do dính dame (mục 7) | |
| `so_do.json` | Mọi số ở mục 6, kèm ngày đo + bản game | Số gán cứng trong code |

**Socket 1 khách.** Não giữ **1 kết nối suốt trận** (dylib cho gửi nhiều lệnh trên 1 kết nối), hết trận thì đóng. Cửa sổ não và script
**không bao giờ** mở socket, chỉ nhận dữ liệu từ não. Cấm quét bộ nhớ khi bot đang chạy. Code đọc hiện tại gọi ~41 lệnh mỗi lượt và mở
lại kết nối mỗi lần: cần gom bớt trước khi đọc dày.

**Nhịp.** Game chạy khoảng 30 khung/s (bộ đếm đồ rơi giảm 33 ms mỗi khung). Đề xuất đọc 60 lần/s để không lỡ khung nào, **[ĐO 1]** xem có
kịp không. Mỗi lần đọc đều tính lại từ đầu, không giữ kế hoạch mù. Chậm hơn 2 khung game thì ghi "mù" vào log và nới biên an toàn.

**Ảnh chụp rách.** Đọc giờ trận trước và sau, lưới đọc 2 lần phải giống nhau. Rách thì dùng ảnh trước, già thêm đúng thời gian trôi qua.

**Chừa chỗ cho săn boss.** Ba chỗ cắm: (a) `nguy` nhận thêm nguồn đỏ khác ngoài bóng (chiêu boss); (b) `viec` thêm việc "đánh" vào danh sách;
(c) `phim` thêm "dùng món". Cửa an toàn giữ nguyên, riêng lúc có khiên thì thêm khoảng miễn tia.

## 2. Bản đồ nguy hiểm theo thời gian

Mỗi ô giữ danh sách khoảng `[từ, đến]` kèm mã bóng gây ra và độ chắc. Dùng đồng hồ máy lúc đọc xong, đối chiếu với giờ trận.

### 2.1 Giờ nổ: dùng khoảng, không dùng 1 số
Đo được: bóng nằm 2,90–2,98 s (giữa 2,93) kể từ lúc hiện trong bộ nhớ.

| | Công thức | Vì sao |
|---|---|---|
| Nổ sớm nhất | lần đọc **trước khi** thấy bóng + 2,90 | Bóng có thể hiện ngay sau lần đọc trước |
| Nổ muộn nhất | lần đọc đầu tiên **thấy** bóng + 2,98 | |
| Ô hết đỏ | nổ muộn nhất + tia lan tới ô **[ĐO 8]** + tia tồn tại 0,65 + biên sau | Tia đếm 0,63–0,65 → 0, ô xa hiện sau |

- **Bóng có sẵn lúc bắt đầu đọc** (hoặc sau một quãng mù): sớm nhất = ngay bây giờ, muộn nhất = lần đọc đầu + 2,98. Não vào trận từ đầu nên hiếm gặp.
- **Bóng vừa biến mất mà chưa thấy tia**: KHÔNG xoá đỏ. Giữ tới khi tia hiện rồi tắt hẳn.
- **Tia đang cháy**: đỏ từ bây giờ tới hết số giây còn lại đọc được + biên. Ô chưa tới lượt lan vẫn đỏ theo dự báo.
- **Bóng bay / bị đá**: đỏ ở cả ô hiện tại lẫn ô đích đọc từ bộ nhớ, tới khi bóng nằm yên.
- **Space đã bấm mà bóng chưa hiện**: coi như đã có bóng ở mọi ô có thể rơi, tới khi thấy bóng thật hoặc quá hạn **[ĐO 5]**.

### 2.2 Tia bị chặn và thùng vỡ
- Từ tâm ra 4 phía tới hết tầm. Gặp ô cứng thì dừng trước nó. Gặp thùng thì thùng vỡ, tia dừng (ô thùng không có tia: đã đo).
- **Thùng vỡ mở đường**: thùng *có thể* đã vỡ vì quả nổ sớm hơn thì quả sau coi như tia **đi xuyên** chỗ đó. Hai quả nổ cùng lúc: coi là xuyên cho tới khi có **[ĐO 9]**.
- Thùng sắp vỡ **không** được tính là tường để ép phím (bot cũ chết vì chuyện này trong mô phỏng của họ).

### 2.3 Nổ dây chuyền
```
lặp tới khi không đổi:
  với mỗi bóng A, mỗi bóng B nằm trong tầm DÀI của A:
      sớm[B] = min(sớm[B], sớm[A])                     # có thể nổ lây: lấy giờ sớm
      nếu B nằm trong tầm CHẮC của A, không gì chắn:
          muộn[B] = min(muộn[B], muộn[A] + trễ_lây)     # [ĐO 9]
  tính lại thùng có thể vỡ → tính lại tia
```
Chưa chắc có lây hay không thì ô đỏ **cả** khoảng từ giờ lây tới giờ nổ riêng. Không đoán.

### 2.4 Tầm bóng
Mỗi người có 2 số: **tầm chắc** (chắc chắn dài tới đó, dùng tính thùng sẽ vỡ) và **tầm dài** (có thể dài tới đó, dùng để né).

- **Mình**: đọc thẳng (+0xb0). Đang có bóng trên bàn mà nhặt thêm Nước thì quả cũ cũng tính theo tầm mới (CHOT mục 4).
- **Máy lúc chưa biết**: tầm dài = tới vật cản (14 ô). Bot cũ đo: cách này chỉ thêm ~1 ô đỏ mỗi khung, nên an toàn mà gần như không tốn.
- **Học từ tia**: quả **không** dây chuyền, có nhánh kết thúc tự nhiên (ô kế còn trống) → biết đúng tầm lúc đó. Nhánh bị chắn chỉ cho tầm chắc.
- **Đếm đồ**: Nước biến mất ở ô máy đứng, ô không có tia → máy đó +1. Ultra → về lại "chưa biết" (chưa rõ trần của máy). Hai máy cùng sát ô → cộng cho cả hai.
  Máy có cờ "chỉ số tối đa tạm" (+0xd7) → tạm coi 14 ô.
- **Chủ bóng**: người gần nhất lúc bóng hiện, kiểm chéo bằng số đếm bóng riêng từng người (+0x88) **[ĐO 12]**. Không chắc thì lấy tầm dài nhất trong các nghi phạm.
- **Khi nào dùng tầm đã học**: chạy ngầm trước. Chỉ bật khi so với tia thật thấy **0 lần đoán thiếu** trong cả một lô. Về sau thiếu 1 lần là máy đó quay về 14 ô.

### 2.5 Thân và biên an toàn
- **Thân**: chưa rõ server xét trúng theo tâm hay mép **[ĐO 7]**. Tới lúc đó tính thân rộng ±0,3 ô quanh điểm chân như bot cũ; đứng vắt 2 ô thì **cả 2 ô** phải sạch.
- **Vị trí server**: game là máy khách, server mới quyết định trúng. Vị trí mình đọc có thể đi trước server một nhịp mạng **[ĐO 6]**.
- **Biên giờ** = phần tệ nhất (p99) của sai số giờ tới ô + trễ phím + trễ mạng. Chưa biết, lấy từ số đo, không chọn bằng cảm giác.

## 3. Tìm đường an toàn theo thời gian

Không xét từng mili giây. Mỗi ô được cắt thành vài **khoảng an toàn** xen giữa các khoảng đỏ. Nút tìm đường = (ô, khoảng an toàn), cạnh = đi sang
ô kề. Bàn 195 ô, mỗi ô vài khoảng: đủ nhỏ để tính lại mỗi nhịp **[ĐO 1]**.

```
tim_duong(p, t0, bàn, đỏ, được_qua_đỏ):
    v = tốc thật px/s; r = nửa thân px                          # [ĐO 3], [ĐO 7]
    hàng đợi ← các ô kề theo toạ độ điểm ảnh thật (tính cả quãng căn vào giữa lối)
    lấy nút tới sớm nhất (ô A, khoảng, t):
        với ô kề B là sàn, không bóng, không món cấm:
            rời_A = t + (20 + r)/v + biên                       # mép sau ra khỏi A
            vào_B = t + (20 - r)/v - biên                       # mép trước chạm B
            nếu A sạch tới rời_A và B có khoảng sạch chứa vào_B → thêm nút B
            nếu B sẽ sạch sau: chờ ở A tới lúc đó, chỉ khi A còn sạch VÀ ở A giữ phím được (ép tường / lắc)
            nếu được_qua_đỏ = không: bỏ B khi B có khoảng đỏ trong tương lai   # luật CHOT mục 5
    trả về cây: ô nào tới được, lúc nào, qua đâu

ô_trú(X, lúc tới) = X sạch từ lúc tới đến khi MỌI bóng đang biết nổ xong và tia tan

cua_an_toan(lệnh):                                              # chạy cuối mỗi nhịp, cho mọi việc
    p2, t2 = chỗ thân sẽ tới nếu lệnh có hiệu lực (trễ phím + 1 nhịp, trường hợp nhanh nhất và chậm nhất)
    nếu quãng p → p2 chạm ô đang đỏ lúc đó        → BÁC
    nếu thân đang ở ô an toàn và p2 vào ô đỏ      → BÁC          # trừ lúc đặt bóng, xem mục 5
    nếu lệnh có Space: thêm bóng của mình vào bản sao rồi tính lại đỏ
    nếu từ (p2, t2) không có đường tới ô_trú nào  → BÁC
    → DUYỆT; nhớ đường thoát này làm "đường lui"
```

**Bất biến**: nhịp trước đã duyệt thì nhịp này luôn còn ít nhất "đường lui". Việc mới bị bác thì đi theo đường lui. Đường lui chỉ hỏng khi
**có thông tin mới**: máy vừa đặt bóng, bóng bị đá, hoặc số đo sai.

**Bóng mới của máy** báo trước ~2,9 s, thường đủ để ra. Nguy thật sự là máy đặt bóng **vào tia của quả sắp nổ**: nổ lây gần như ngay, không ai kịp chạy.
Không chứng minh trước được chuyện này, nên xử lý bằng chọn chỗ (mục 5.4) và đếm riêng trong mổ xẻ (mục 7). Nếu đây thành lý do dính chính thì nâng từ "tránh" lên "cấm".

**Khi không còn đường sạch** (thử lần lượt, ghi `het_duong` + mức vào log):
1. Giảm biên giờ dần về 0. 2. Chỉ tính đỏ theo tầm **chắc** của máy. 3. Ra ô nổ muộn nhất để chờ bàn đổi.
4. Đứng vắt nửa ô tránh tia một phía (CHOT mục 4: chỗ trú cuối cùng). 5. Lắc trong ô; không lắc được mới đứng yên.

## 4. Điều khiển phím

**Bất biến**: từ lúc điều khiển được tới lúc gục / hết trận, tập phím hướng đang giữ không bao giờ rỗng. `phim.py` chỉ có 1 hàm đổi hướng, nên không thể vô tình nhả hết:
```
doi_huong(mới): nếu mới đang giữ → thôi
                bấm xuống(mới);  nhả các phím hướng khác;  ghi giờ gửi
dat_bong():     Space xuống → lên, KHÔNG đụng phím hướng;  đặt trước, rẽ sau
ket_thuc():     nhả tất cả (finally, SIGTERM, hết trận)
```

| Chuyện | Cách làm |
|---|---|
| **Rẽ ở góc** | Tâm ô = `40·c + 20` px. Gửi phím mới khi quãng còn lại tới tâm ≤ `v × trễ phím` + phần game cho rẽ sớm **[ĐO 2, 4]**. Tính theo điểm ảnh, không theo số ô |
| **Giữ 2 phím lúc nối** | Chưa rõ game nghe phím nào, phím mới bị chặn thì có đi tiếp phím cũ không **[ĐO 4]**. Nếu có: bấm sớm rồi giữ cả hai, game tự rẽ đúng góc. Nếu không: bấm đúng thời điểm |
| **Rẽ hụt** | Thân qua tâm quá dung sai mà chưa đổi trục: không quay giật lại, tìm đường lại từ chỗ đang đứng (nhịp nào cũng vậy) |
| **Không khựng** | Khi còn cách đích khoảng 1 ô đã chọn sẵn việc kế. Đích là chỗ đi qua, không phải chỗ dừng |
| **Phải ở yên (trú, chờ)** | (1) còn ≥ 2 ô an toàn thì chạy qua lại; (2) **ép** vào ô cứng / mép bàn / thùng có vật chặn phía sau; (3) lắc trong ô |
| **Không ép vào** | Thùng đẩy được (bot cũ đo: giữ ~0,54–0,58 s là thùng dịch), thùng sắp vỡ, bóng khi đang có Quỷ đỏ |
| **Lắc trong ô** | Đảo 2 phím ngược nhau, biên độ nhỏ hơn khoảng hở tới mép ô. Chỉ dùng khi trễ phím đủ đều **[ĐO 2]** |
| **Trễ phím** | Dự báo thân theo lệnh **đã gửi mà chưa có hiệu lực**, không theo lệnh mong muốn |
| **Phím bị nuốt 1 lần** | Quá p99 của trễ phím mà thân chưa theo hướng đang giữ, ô kề trống → gửi lại nhấn (phím khác vẫn giữ) |
| **Game chết phím mũi tên** (đã gặp 16/12) | Cả 4 hướng không ăn, có chỗ đi → ghi log, bỏ trận khỏi thống kê; hết trận tự mở lại game bằng `mo_game.sh`, đăng nhập lại |
| **Phím bị đảo** (nghi dính Quỷ tím) | Thân đi ngược phím nhiều lần liền → đảo bảng phím tới khi đi đúng lại |

**Space khi đang chạy.** Chỉ bấm khi chỗ thân lúc phím có hiệu lực, cả trường hợp nhanh nhất lẫn chậm nhất, vẫn nằm **trong cùng 1 ô** **[ĐO 5]**. Bóng thật hiện ở
đâu thì nhịp sau tính theo đó. Không hiện thì thử lại ngay nếu cửa vẫn duyệt.

## 5. Chọn việc: farm và nhặt đồ

### 5.1 Thứ tự (đúng CHOT mục 7)
| Bậc | Việc | Điều kiện |
|---|---|---|
| 1 | **NÉ** | Thân ở ô đỏ, hoặc đường lui sắp hết dư giờ |
| 2 | **Ultra = Kim = Quỷ đỏ** | Mọi khoảng cách; Ultra bỏ khi Nước ≥ 8, Quỷ đỏ bỏ khi Giày ≥ 10, Kim bỏ khi đã trần |
| 3 | **Bóng = Nước = Giày** | Đường đi ≤ 7 ô, món chưa đầy 9 / 8 / 10 |
| 4 | **FARM** | Còn thùng |
| 5 | Món cần ở xa hơn 7 ô | |
| 6 | Ra chỗ vắng, chạy giữa các ô an toàn | Hết việc trên |

- Cùng bậc thì lấy đích **tới sớm nhất**. Giữ đích tới khi xong, mất, bị cửa bác, hoặc có việc bậc cao hơn: khỏi lật qua lật lại.
- **Đặt bóng là việc đi kèm**, không phải bậc riêng: đang đi nhặt Nước mà ngang ô đặt tốt thì vẫn bấm Space nếu cửa duyệt.
- **Món đầy** = sàn. **Món cấm, mã lạ** = tường khi tìm đường. Kính soi: chỉ lấy khi nằm trên đường đang đi.
- Mã Kim, Kính, Quỷ đỏ trong bộ nhớ **chưa biết** **[ĐO 13]**. Trước khi biết, chúng bị coi là món lạ và **bị bỏ lỡ**: phải đo sớm.

### 5.2 Chọn ô đặt
```
giá(ô X) = số thùng CHẮC vỡ mà chưa quả nào phá   (+ thưởng nếu biết thùng có món còn cần)
điểm(X)  = giá / (giờ đi tới X)
đi tới X có điểm cao nhất, trên đường không vào ô đỏ
ngang mỗi ô có giá ≥ 1 và còn suất → hỏi cửa: đặt ở đây thì còn ô trú không? còn thì Space
```
- **Không đếm thùng đã có quả khác lo.** Nhờ đó tự ra đúng luật: cụm nhiều thùng thì nhiều quả, thùng lẻ chỉ 1 quả, và không giữ suất.
- **Suất** = số bóng tối đa (+0xac) − bóng mình đang nằm − Space chưa thấy bóng.
- **Đặt nhiều quả**: đặt A xong thì A đã nằm trong bản đồ; quả B được tính **kèm A**, gồm cả nổ lây làm B nổ sớm. Không còn ô trú thì không đặt B.
- Đường rút sau khi đặt được đi trong vùng đỏ (không tránh được: đang đứng trên bóng), nhưng phải ra trước giờ nổ sớm nhất trừ biên.
- **Đừng phá món của mình**: ô có món đang cần mà tia quả mới chạm tới và không kịp nhặt trước → trừ điểm. Tia có phá món không: **[ĐO 10]**.

### 5.3 Hốc kín và đẩy thùng
1. Hốc có ≥ 1 ô trú tới kịp → **đặt luôn** (CHOT mục 6). Không đòi 2 ô.
2. Không có ô trú nào → tìm thùng kề **đẩy được**, ô sau thùng trống (không bóng, người, đồ, tia). Chọn hướng mở ra vùng rộng nhất, giữ phím tới khi lưới
   báo thùng đã dời. Đẩy được hay không: đọc tên khối `Box_Movable…` ở danh sách khối **[ĐO 11]**; chưa đọc được thì thử rồi nhớ.
3. Không đẩy được → ép tường chờ, mỗi nhịp xem lại. Trong lúc đẩy vẫn qua cửa an toàn.

### 5.4 Chỗ vắng (dùng cho bậc 6 và để chọn giữa các đích ngang nhau)
Điểm cộng: nhiều ô trú tới được, ≥ 2 lối ra không chung cửa, xa máy. Điểm trừ: ngõ cụt, cùng hàng / cột với bóng, và **nằm trong tia của một quả máy có thể đặt để nổ lây**.
Đây chỉ là điểm chọn đích, **không** phải luật cấm, đúng ý CHOT mục 5 "không thêm luật rắc rối".

### 5.5 Đầu trận
Dò trước (một lần, không trong lúc đánh) xem bộ nhớ có sẵn món trong thùng không **[ĐO 14]**. Có thì đọc thẳng, bỏ Kính. Không có thì dùng Kính ngay, chỉ khi ô đang đứng
sạch và không có bóng gần. Vùng nghi ngờ: vector 0x7bd418, có dữ liệu lúc Kính đang bật.

## 6. Số cần đo trước khi viết não

Làm 1 script đo chung: gửi phím theo kịch bản, ghi bộ nhớ dày nhất có thể. Kết quả vào `so_do.json`, lấy **trung vị, p1, p99**. Cần người dùng cho phép (mục 9, câu 3).

| # | Số cần biết | Đo bằng bộ nhớ | Dùng để |
|---|---|---|---|
| 1 | Đọc 1 ảnh mất bao lâu, đọc rách bao nhiêu, khung game bao lâu đổi 1 lần; thời gian tính đường | Đọc liên tục 1 trận, không bấm phím | Nhịp vòng lặp |
| 2 | **Trễ phím**: gửi → x, y bắt đầu đổi; gửi nhả → dừng hẳn, trôi thêm bao nhiêu px | Đang đứng thì bấm; đang chạy thì đảo hướng, đổi trục; ≥ 50 lần mỗi kiểu | Rẽ, cửa an toàn |
| 3 | **px/s theo từng nấc tốc 6 → 10** | Chạy thẳng ≥ 3 ô, chia quãng cho giờ, ghi kèm +0xb4. Số ảnh cũ: ~5 ô/s (BLUEE, tốc 6); số HLM36 đo lúc chọn nhầm nhân vật: bỏ | Mọi giờ tới ô |
| 4 | **Rẽ góc**: lệch tâm bao nhiêu px vẫn rẽ được, game có tự trượt vào lối không. **Giữ 2 phím**: vuông góc (phím mới bị chặn / không), ngược nhau | Bấm phím mới ở các mốc ±2 … ±20 px quanh tâm, xem x, y đi hướng nào | Không khựng |
| 5 | **Space**: gửi → bóng hiện mất bao lâu; đang chạy thì rơi ở ô nào so với x, y lúc gửi; tỉ lệ bị nuốt; giữ Space tối thiểu bao lâu | So x, y ở mốc gửi với ô bóng mới, gom theo khoảng cách tới ranh ô | Đặt khi chạy |
| 6 | **Vị trí nào là của server**: +0x78 hay +0x80, lệch nhau bao lâu | Ghi cả 2 cặp khi chạy / đổi hướng; đối chiếu ô bóng rơi (số 5) và ca trúng (số 7) | Biên giờ |
| 7 | **Trúng tia theo tâm hay mép**, lệch bao nhiêu px thì trúng, ngang / dọc, đi vào hay đứng sẵn | 1 quả bóng mình; đứng sẵn ở các mốc px quanh ranh ô; xem cờ nhốt / khiên. Tốn mạng: xem câu 4 | Nửa thân r, nửa ô |
| 8 | Tia lan mỗi ô mất bao lâu; tia gây trúng **tới lúc nào** trong 0,65 s; bóng mất → tia hiện cách bao lâu | Giờ từng ô tia xuất hiện theo khoảng cách tới tâm; ca bước vào tia già | Giờ hết đỏ |
| 9 | Trễ nổ lây; 2 quả nổ cùng lúc thì thùng có chắn tia quả kia không; tia có đi xuyên bóng không | Ghi trận thường, lọc các vụ dây chuyền | Mục 2.2, 2.3 |
| 10 | Tia có phá món đang nằm không; món bị tia thì mất hay bay | Ghi trận thường: ô có món + có tia → món còn không | Farm, đếm đồ máy nhặt |
| 11 | Thùng nào đẩy được; giữ bao lâu thì dịch; đẩy 1 lần mấy ô | Tên khối + lưới đổi 2 → 0 / 0 → 2 khi giữ phím | Hốc, ép tường |
| 12 | Số đếm +0x88 có cho ra đúng chủ bóng không; loại tia "đầu" có nghĩa là hết tầm tự nhiên không | So với bóng của mình (biết chắc chủ và tầm) | Tầm máy |
| 13 | Mã Kim, Kính, Quỷ đỏ, Găng, Phi tiêu, mã 5 và 6 | Mã lạ xuất hiện → **chụp 1 ảnh để đặt tên**, não không dùng ảnh. Quỷ đỏ: máy nhặt xong tốc nhảy lên trần | Nhặt / cấm |
| 14 | Có món trong thùng ở bộ nhớ không; trần số Kim; món đang ở phím nào | Dò lúc bật Kính (0x7bd418), so với món rơi ra sau đó | Bỏ Kính |
| 15 | Nhặt Nước có làm dài bóng **đã đặt** không | Đặt → nhặt Nước → so tia thật với tầm trước / sau | Bỏ giả định thừa |
| 16 | Thân chạm món lúc nào (tâm vào ô hay mép chạm) | x, y lúc món biến mất | Nhặt, tránh món cấm |

**Cần trước khi bot bấm phím: 1–8.** Số 9–16 lấy dần từ trận ghi; trong lúc chờ dùng giả định an toàn đã nêu. Bộ nhớ cũng **chưa kiểm ở Thuyền Chiến 15** (mới đo ở Xứ Kẹo 6).

## 7. Ghi trận, tự tìm lý do, cửa sổ não

**Ghi mỗi nhịp** (nén, 1 file mỗi trận): ảnh chụp bộ nhớ thô, giờ gửi từng phím, các khoảng đỏ, việc + đích + đường, kết quả cửa (duyệt / bác vì gì), đường lui còn dư bao nhiêu giờ, phiên bản code + `so_do.json`.

**Một lần dính** = bị nhốt 0 → 1, hoặc khiên tự bật 0 → 1, hoặc gục, hoặc rơi thú; gộp các dấu cùng một đợt tia. Dấu pet cứu trong bộ nhớ chưa rõ → đánh "nghi", tính là dính tới khi loại được.

**`mo_xe.py` chạy ngay sau trận**, mỗi lần dính in 1 dòng kết luận + bàn chữ 1 s trước đó:
```
1. ô nào, tia nào chạm thân → truy ngược ra quả bóng (hoặc chuỗi)
2. não đã biết bóng chưa, biết trước bao lâu; đoán giờ / ô lệch bao nhiêu so với thật
3. lùi từng nhịp tìm LẦN CUỐI còn đường sạch từ chỗ đứng thật → lẽ ra đi ô nào, não đã đi ô nào
4. xếp loại:
```
| Loại | Nghĩa | Sửa ở đâu |
|---|---|---|
| `LAY_GAP` | Bóng mới nổ lây, không đủ giờ ra | Chọn chỗ vắng (5.4) |
| `KET` | Biết nguy, nhưng đường đã mất từ trước | Giữ lối thoát, chọn đích |
| `TAM` / `GIO` | Tia dài hơn / nổ lệch ngoài khoảng đoán | Mục 2 |
| `LAI` | Đường đúng nhưng thân không theo kịp (rẽ hụt, trễ) | Mục 4, số đo 2–4 |
| `PHIM` / `MU` | Phím bị nuốt / quãng không đọc được | `phim.py` / `doc.py` |
| `THAN` | Não coi ô sạch mà vẫn trúng, tia ở ô kề | Số đo 6–7 |
| `BONG_MINH` | Quả mình đặt là thủ phạm | Cửa đặt bóng |
| `CUA_SAI` | Cửa duyệt lệnh đáng phải bác | Lỗi code, sửa trước hết |

**Đếm cả "suýt dính"**: thân rời ô sát giờ tia hơn biên. Khi số lần dính đã ít, đây là chỉ số để biết bản mới tốt lên hay xấu đi.
**Tự soi dự báo mỗi trận**: mọi ô có tia thật phải đã đỏ từ trước. Sót ô nào in ô đó. Đây chỉ là so dữ liệu trận thật, không phải giả lập.

**Cửa sổ não** (~10 hình/s, không nhận chuột / phím, không nhảy lên trước game):
- Bàn 15 × 13: tường, thùng, món (tên), **ô đỏ đậm dần theo giờ còn lại** kèm số giây, tia đang cháy.
- Mình: điểm chân thật, đường định đi (nét liền), **đường lui** (nét đứt), ô trú (viền xanh), ô sắp đặt bóng (chấm).
- Từng máy: số thứ tự, tầm chắc / tầm dài, vẽ vạch tầm.
- Bên cạnh: việc đang làm + lý do 1 dòng, phím đang giữ, suất bóng, dư giờ thoát, nhịp đọc, số lần dính / suýt. Dưới: 8 quyết định gần nhất.

## 8. Kế hoạch từng bước

Mỗi bước: **xem không bấm → phòng đo → 1 lô 2 trận → mổ xẻ → sửa**. Chế độ `XEM` in phím *định* bấm và vẽ cửa sổ, không gửi gì. Bước sau chỉ mở khi bước trước đạt.

| Bước | Làm gì | Thử không bấm | Xong khi |
|---|---|---|---|
| **0. Đọc ở TC15** | `doc`, `ghi`, cửa sổ chỉ vẽ bàn. Mở lại HLM36 bằng `mo_game.sh 1` | Cả bước chỉ đọc | 2 trận ghi đủ, 0 ảnh rách lọt qua, có số đo 1 |
| **1. Đo** | Script đo số 2–8 | Kịch bản in ra trước | Đủ 8 số trong `so_do.json`, đo lại lần hai khớp |
| **2. Bản đồ đỏ** | `ban`, `nguy`, học tầm chạy ngầm | Người dùng hoặc máy chơi, não chỉ vẽ đỏ | 2 trận: 0 ô tia thật nằm ngoài đỏ, 0 lần nổ ngoài khoảng giờ |
| **3. Tay lái** | `duong`, `phim`: chạy liên tục giữa các đích trong phòng đo | `XEM` trước 1 trận | 0 khoảnh khắc không giữ phím hướng, 0 lần rẽ hụt ngoài dung sai đo được |
| **4. Né + đi** | `cua`, việc bậc 1 và 6, chưa đặt bóng | `XEM`: cửa không duyệt lệnh nào mất đường lui | 1 lô: 0 dính loại `CUA_SAI`, `TAM`, `GIO`, `LAI`, `PHIM` |
| **5. Farm** | Đặt ké, nhiều quả, hốc, đẩy thùng | `XEM`: in ô sẽ đặt + ô trú | 1 lô: 0 dính `BONG_MINH`, mức farm đạt câu 2 |
| **6. Nhặt đồ** | Bậc 2, 3, 5; bật tầm máy đã học nếu đủ điều kiện | `XEM`: in đích món | 1 lô: 0 nhặt món cấm, 0 bỏ món bậc 2–3 khi có đường sạch |
| **7. Chốt** | Chạy lô 2 trận nối tiếp, sửa xong thì **đếm lại từ 0** | | **0 lần dính trong 10 trận liên tiếp cùng một bản** |

Bước 4 tách khỏi farm để lỗi né không lẫn với lỗi bóng mình. Đầu trận TC15 có chỗ xuất phát bị kín, nên bước 4 vẫn cho **đẩy thùng**.
Chỉ số theo dõi mọi lô: số lần dính theo loại, suýt dính, % thời gian không phím (phải 0), bóng / phút, giây đặt quả đầu, thùng vỡ, món nhặt.

## 9. Rủi ro và câu hỏi

| Rủi ro | Cách giảm |
|---|---|
| **Nổ lây tức thì do máy**: có thể không né được 100 % | Đứng chỗ vắng, đo tỉ lệ `LAY_GAP` sớm (bước 4) để biết đích 0 / 10 trận có thực tế không |
| Vị trí / trúng do server quyết, mạng trễ | Số đo 6, biên theo p99; mạng giật thì nới biên, ghi vào log |
| Tính đỏ quá rộng → tưởng kẹt, không dám farm | Đếm số lần `het_duong` mà thực tế không có tia; siết dần bằng số đo, không bằng cảm giác |
| Cấm vào ô đỏ tuyệt đối → nhiều bóng thì hết chỗ đi | Câu 1 |
| Python không kịp 60 lần/s | Gom lệnh đọc; hạ còn 30; cuối cùng mới tính viết phần tìm đường bằng C |
| Game cập nhật, địa chỉ dời | Đầu trận kiểm: lưới 13 × 15, số người = 5, có id mình. Sai thì không bấm, báo dò lại |
| Chết phím, văng đăng nhập, đọc hỏng giữa trận | Mất dữ liệu ngắn: đi theo đường lui. Dài: giữ phím an toàn, ghi lý do, hết trận mới sửa |
| Khoá nick | Người dùng đã nhận rủi ro; vẫn chỉ đọc, không ghi bộ nhớ |

**Câu hỏi (4 câu, CHOT chưa có):**

1. **Ô sẽ nổ nhưng còn lâu** (ví dụ 2 s nữa), bot đang an toàn có được **chạy cắt ngang** nếu chắc chắn ra kịp?
   A. Không, chỉ đi ô an toàn (đúng chữ trong CHOT, đang làm theo) · **B. Được, khi dư giờ rõ ràng (khuyên, sau khi bước 4 đạt)** · C. Chỉ khi đi nhặt Ultra / Kim / Quỷ đỏ
2. **Mức farm tối thiểu** để một trận được tính vào 10 trận? (để bot không "đạt" bằng cách trốn một góc)
   A. Không cần · **B. Đo 1 lô ở bước 5 rồi người dùng chốt số (khuyên)** · C. Người dùng cho số ngay
3. **Phòng để đo số** (bước 1 và 3):
   **A. Thuyền Chiến 15 với 1 máy Rất dễ (khuyên, ít nhiễu)** · B. Luôn 4 máy Cực khó · C. Người dùng tự dựng phòng
4. **Đo "thân trúng tia"** cần cho bot **cố ý dính bóng của mình** nhiều lần, chỉ trong phòng đo, không tính vào 10 trận:
   **A. Được (khuyên, là số quan trọng nhất cho biên an toàn)** · B. Không, chỉ lấy từ các lần dính thật khi chơi
