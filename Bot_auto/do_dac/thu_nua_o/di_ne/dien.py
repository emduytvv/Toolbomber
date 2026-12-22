p='/Users/duy/Toolbomber/Bot_auto/tai_lieu/thiet_ke/tu_duy_nua_o_di_ne.md'
s=open(p).read()
D={
'@@TOMTAT@@':"""- **Sai ở gốc:** não coi giữa ô là chỗ đứng, nửa ô là phần xin thêm. Nên đảo lại: **khe là chỗ đứng, giữa ô là ngoại lệ**.
- Hai gốc chặn đề bài nêu đều đúng hướng. Hẹn nối bỏ trước quả 1 tới 84 %, nhưng lô 21–23 cũng 77–81 %, không phải lỗi mới. Có thêm gốc thứ ba: thước an toàn của não từ chối đúng cái điểm não nhắm tới.
- **Câu "địch phải chiếm 2 ô mới dame được" đúng khi tia chạy song song với khe.** Tia cắt ngang khe thì một tia là dính, nên phải đổi thế theo tia.
- **Sáu luật** (mục 4): khe là chỗ đứng · tia tính theo giờ thân ở đó · dư mỏng thì chạy thẳng · không vào khe về phía đang cháy · hẹn nối chỉ lái thân khi thật sự đi nối · đường bằng nhau thì lấy đường có khe.
- **Trận giả, 285 cảnh của 11 trận: nửa ô 30 % → 57 %**, không thêm lần dính hay hết đường nào ở các cảnh đó, nhịp não vẫn dưới 9 ms (p99) [THỬ].
- **Chưa tới 75 %.** Chặn lớn nhất còn lại là đổi hướng quá nhiều (khoảng 7,5 lần mỗi giây) và thùng / bom chặn cả hai bên. Trận thật ước 50–57 % [SUY].
- **Cái giá phải canh:** số lần trúng máy trong trận giả giảm 227 → 189 (−17 %). Nối gần như không đổi.""",
'@@LUAT6@@':"""- Thử trong trận giả [THỬ]: luật này đổi đường ở ~5 % số nhịp, nhịp não không chậm thêm. **Nhưng không thấy % tăng**: lô 24 từ 61,4 xuống 60,4, lô 21 từ 57,2 lên 57,9 (trong mức nhiễu).
  Lần thử đầu lô 24 còn thêm 2 lần hết đường. Cho đổi đường chỉ khi ô đang đứng sạch hoặc dư ≥ 0,3 s, cùng với khe hàng 11 px, thì không còn. Tôi chưa lần vết hai lần đó, nên chưa chắc nguyên nhân.
- Vậy luật 6 đúng ý người dùng, nhưng làm **sau cùng** và đừng trông nó kéo %.""",
'@@BANG@@':"""| Nhóm trận (số cảnh) | Nửa ô: hiện tại → đủ 6 luật | Dính | Hết đường | Quả nối được bấm | Vòng nối đủ 2 quả | Trúng máy |
|---|---|---|---|---|---|---|
| Lô 24 (79) | 33,0 → **59,8 %** | 0 → 0 | 1 → 1 | 15 → 21 % | 11 → 15 | 55 → 36 |
| Lô 21 (76) | 30,7 → **57,9 %** | 0 → 0 | 0 → 0 | 31 → 28 % | 21 → 19 | 55 → 42 |
| Lô 22 + 23 (79) | 25,8 → **54,1 %** | 0 → 0 | 1 → 1 | 35 → 31 % | 21 → 18 | 77 → 70 |
| 060434 + 060749 (51) | 29,5 → **58,6 %** | 0 → 0 | 0 → 0 | 30 → 26 % | 16 → 14 | 40 → 41 |
| **Cả 285 cảnh** | **~30 → ~57 %** | 0 → 0 | 2 → 2 | 27 → 27 % | 69 → 66 | **227 → 189** |

"Quả nối được bấm" = số hẹn nối bấm được quả 1 / tổng hẹn đã kết thúc. Hai lần hết đường trùng đúng giây với bản hiện tại (152905 giây 95,2 và 125856 giây 91,2).
Nhịp não chậm nhất (p99): 7,2–8,7 ms, bản hiện tại 7,4–8,6 ms đo ở lô 24.""",
'@@PHANTRAM@@':"""**Từng luật đóng góp bao nhiêu (lô 24)** [THỬ]:

| Bật | Nửa ô |
|---|---|
| Hiện tại | 33,0 % |
| Chỉ luật 2 (tia theo giờ thân) | 46,4 % (+13) |
| Chỉ luật 5 (hẹn nối) | 42,8 % (+10) |
| Luật 2 + 5 | 61,4 % (+28, hai cái chặn chồng lên nhau nên cộng hơn từng cái) |
| Thêm luật 3 (dư mỏng chạy thẳng) | 59,5 % (−2, đổi lấy an toàn) |
| Thêm luật 4 (một thước) | 61,4 % (+2) |
| Thêm luật 6 + khe hàng 11 px | 59,8 % (chênh trong mức nhiễu; hai cái này không kéo %) |

Luật 1 không đo riêng được: nó là kết quả của các luật kia.

**Không tới 75 %.** Phần còn đi giữa ô ở lô 24, tính trên cả pha đánh [THỬ, bản đủ luật]:
- 10,0 %: đang trên đường VÀO khe, do đổi hướng liên tục. Đây là chặn lớn nhất.
- 8,9 %: thùng / bom chặn khe. Phần nào là trường hợp đặc biệt thì được bỏ khỏi mẫu số.
- 3,1 % phía đó đang cháy; 3,1 % dư mỏng. Hai phần này là an toàn, không nên đòi.
- 2,2 % sát giờ bấm quả nối; 2,1 % + 0,9 % đứng canh ở ô nối / ô bắn (việc B).
- Còn lại là các lý do nhỏ.

Nếu coi hết phần thùng / bom là đặc biệt thì được ~66 % (trần). Bỏ thêm được cả 10 % "đang vào khe" thì mới ~76 % [SUY]. Vậy **muốn tới 75 % phải giảm số lần đổi hướng**, sáu luật này chưa đủ.
Trận thật thường thấp hơn trận giả (lô 24: thật 28,6, giả 33,0), nên ước **50–57 %** ở trận thật [SUY].""",
'@@ANTOAN@@':"""- **Lưới rộng hơn quanh cảnh 060749:** 7 giây bắt đầu (150–154) × trễ phím 1, 2, 3 nhịp = 21 lần chạy mỗi bản [THỬ]. Bản hiện tại dính **7/21**, đủ sáu luật dính **4/21**, bỏ luật 6 và khe 11 px dính 3/21.
  Mọi lần dính đều đang làm việc "chạm Ghost". Lần dính 153,46 của luật cửa sổ cũ không quay lại. Riêng đúng cảnh giây 152 trễ 3 nhịp thì bản hiện tại sạch còn bản đủ luật dính: vẫn là ca "chạm" đó.
- Mẫu này nhỏ và chỉ quanh một cảnh: đủ để nói "không thấy tệ hơn", chưa đủ để nói "an toàn hơn".""",
'@@DANH@@':"""Trận giả: trúng máy 227 → 189 lần (−17 %), giảm rõ ở lô 24 (55 → 36) và lô 21 (55 → 42), gần như không đổi ở hai nhóm kia. Quả nối cuối bấm sát giờ 61 → 58 %, vòng đủ 2 quả 69 → 66. Máy trong trận giả không phản ứng nên chưa biết trận thật giảm bao nhiêu; chưa rõ vì sao giảm. Phải có dòng này trong thước lô.""",
'@@HOI@@':"""1. **Lúc múa chờ trên khe mà không bị đe doạ, nên chạy kiểu nào?** (não đang đổi hướng ~7,5 lần mỗi giây; đây là chỗ quyết định có tới 75 % không)
   (a) Chạy quãng dài hơn, ít nhất 1 ô rồi mới đổi, vẫn giữ phím hướng — **khuyên**. (b) Giữ lắc nhanh như bây giờ cho khó đoán, chấp nhận % thấp hơn. (c) Quãng dài khi địch xa, lắc nhanh khi địch trong ~3 ô.
2. **Đang ở giữa ô, ô sắp nổ, chỉ dư dưới ~0,3 s: chạy thế nào?**
   (a) Chạy thẳng ra giữa ô, thoát rồi mới vào khe — **khuyên** (đã thử: cố vào khe là dính lại ca cũ). (b) Vẫn cố vào khe.
3. **Đang đứng khe cột, sắp có cả tia dọc lẫn tia ngang (khe cột không chịu được tia ngang):**
   (a) Đủ giờ thì đổi sang thế chịu được ngay tại đó, không có thế nào thì rời ô — **khuyên**. (b) Luôn rời ô cho chắc. (c) Luôn ở lại đổi thế, chỉ rời khi hết cách.""",
'@@CHUA@@':"""- Chưa có trận thật nào. Mọi số [THỬ] là trận giả: máy không phản ứng, không mô phỏng trượt làn.
- Chưa có cách giảm số lần đổi hướng (chặn lớn nhất), chưa biết giảm thì múa có dễ bị bắt bài hơn không.
- Chưa rõ vì sao trúng máy giảm 17 %.
- Chưa sửa được ca dính khi "chạm Ghost" (có ở cả bản hiện tại).
- Chưa chạy bàn tay `test_nao.py`; 6 ca cũ viết theo cửa sổ giây sẽ phải viết lại.
- Luật "đổi thế theo tia" lúc đứng chờ mới có số trên giấy (bảng mục 3), chưa thử trong trận giả.
- 2 trong 4 chỗ dính thêm ở phép dịch quỹ đạo (mục 2) chưa rõ nguyên nhân.""",
}
for k,v in D.items():
    assert s.count(k)==1,k; s=s.replace(k,v)
R=[("bom vẫn rơi đúng hàng.\n","bom vẫn rơi đúng hàng. Điều kiện: **hàng dưới phải sạch lúc thân ở đó** (thấp 11 px mà hàng dưới cháy là dính); hàng dưới sắp cháy thì về giữa hoặc sang khe cột.\n"),
("Không do nửa ô; đó là lỗi của việc \"chạm\", nên sửa riêng.","Bản hiện tại cũng dính đúng chỗ đó khi bắt đầu lệch nửa giây, nên đây là lỗi của việc \"chạm\", sửa riêng."),
("(`khep_kin5.py` bản cuối, luật vá trong bộ nhớ;","(`khep_kin6.py` bản cuối, chạy `DYS=11 ... ca7`, luật vá trong bộ nhớ; `g152_luoi.txt` lưới 21 lần;"),
("6 trận như bảng trên","11 trận như bảng trên")]
for a,b in R:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
