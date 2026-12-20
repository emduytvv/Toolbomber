import json,os
R="root/project"
B=dict(tieu="2268c80f955e09a2cf3c59728187ae5a",chan="f7db0daea1244683f39229f8a499a4b5",cho="b15cac35d11c0755e9a2892dd9d12b4c",day="fc407b30a33f36e99b655989e463a28d",dinh="3415f33538bf9929bd372487747c5913",hangke="4a8623fdb60201e4f84d8c89cc267381",khien="bd93a8d5615895eb644ff9020e217b3c",mat="98d67d58194e5126b39c5ddbc7879e24",meo="df1151ae020cd96c25c67350de0c17e0",nhaybong="9b3e651383c8b15fdf902f22f80acb81",phan="f8bc29a78e8232d634c59a5db9c94058",quen="73c745b7011ce89ac2df0aa6b3b3414c",re="9391943bcbdb6d1e80b0e979fe2c18fa",thu="43fcc21240560c06004701ad69aef873",trong="0df5428fcf2d243e2d99035658a40fe4",tru="3c17b1543bf31c2e3298266c6521d585",truc="92ff7552632d51c56972f913fe49d9da",xuyen="30ab3351884cbb383a07e01b11b23c87")
CSS='''
:root{--nen:#0F1C2E;--the:#1A2C45;--chu:#F4EFE3;--mo:#B9C6D6;--vang:#FFC247;--nuoc:#6AD7F5;--xanh:#6EE65A;--do:#FF6A5E}
section{background:#0F1C2E;color:#F4EFE3;font-family:'Be Vietnam Pro',Arial,sans-serif;padding:64px 96px;display:flex;flex-direction:column;box-sizing:border-box}
h1,h2,h3,p,ol,ul{margin:0}
.nhan{font-size:26px;font-weight:600;color:#FFC247;line-height:1.3}
.ten{font-size:52px;font-weight:800;line-height:1.2;margin-top:4px;letter-spacing:-0.5px}
.mot{font-size:30px;line-height:1.35;color:#B9C6D6;margin-top:6px}
.dai{width:1728px;height:359px;margin-top:22px;object-fit:contain}
.chuthich{display:grid;grid-template-columns:repeat(4,414px);column-gap:24px;margin-top:12px}
.chuthich p{font-size:25px;line-height:1.32;color:#F4EFE3}
.giay{color:#6AD7F5;font-weight:600}
.ba{display:grid;grid-template-columns:500px 540px 640px;column-gap:24px;margin-top:22px;flex:1}
.the{background:#1A2C45;border-radius:14px;padding:20px 24px;box-sizing:border-box}
.the h3{font-size:28px;font-weight:700;color:#6AD7F5;line-height:1.3;margin-bottom:8px}
.the p{font-size:26px;line-height:1.36}
.hai .the p{font-size:30px}
.hai .the h3{font-size:30px}
.the p+p{margin-top:8px}
.hoi{background:#FFF3D6;color:#1B2433}
.hoi h3{color:#8A4B00}
.hai{display:grid;grid-template-columns:852px 852px;column-gap:24px;margin-top:22px;flex:1}
.bia{justify-content:center}
.bia .dai{margin-top:64px}
.to{font-size:104px;font-weight:800;line-height:1.12;letter-spacing:-2px;width:1500px}
.phu{font-size:38px;line-height:1.45;color:#B9C6D6;width:1400px;margin-top:36px}
.hang{display:grid;grid-template-columns:430px 1fr;column-gap:24px;align-items:center;margin-top:20px}
.hang p{font-size:28px;line-height:1.3}
.cot{display:flex;align-items:center;column-gap:18px}
.cot p{font-weight:700}
.thanh{height:44px;border-radius:6px;background:#6AD7F5}
.thanhmo{background:#4A6078}
.thanhdo{background:#FF6A5E}
table{border-collapse:collapse;width:1728px;margin-top:24px}
th{font-size:26px;font-weight:600;color:#FFC247;text-align:left;padding:8px 16px;border-bottom:2px solid #4A6078}
td{font-size:27px;color:#F4EFE3;line-height:1.3;padding:11px 16px;border-bottom:1px solid #2C415D;vertical-align:top}
'''
open(f"{R}/deck.css","w").write(CSS.strip()+"\n")
S=[]; 
def ghi(i,h,cls=""):
    S.append(i); open(f"{R}/slides/{i}.html","w").write(f'<section id="{i}"'+(f' class="{cls}"' if cls else '')+f'>\n{h}\n</section>\n')
def anh(k,alt): return f'<img class="dai" src="/_blob/{B[k]}" alt="{alt}" width="1728" height="359">'
def ct(L): return '<div class="chuthich">'+''.join(f'<p><span class="giay">{g}</span> {t}</p>' for g,t in L)+'</div>'
def the(t,ds,c=""): return f'<div class="the{c}"><h3>{t}</h3>'+''.join(f'<p>{x}</p>' for x in ds)+'</div>'
def chieu(i,nhan,ten,mot,k,L,hint,pt,cau,lc):
    alt=f"Bốn khung hình trận {nhan.split('trận ')[-1]}: {ten.lower()}"
    ghi(i,f'<p class="nhan">{nhan}</p>\n<h2 class="ten">{ten}</h2>\n<p class="mot">{mot}</p>\n{anh(k,alt)}\n{ct(L)}\n<div class="ba">{the("Gợi ý",hint)}{the("Phân tích",pt)}{the(cau,lc," hoi")}</div>')
def loi(i,ten,mot,k,nhan,L,a,b):
    ghi(i,f'<p class="nhan">{nhan}</p>\n<h2 class="ten">{ten}</h2>\n<p class="mot">{mot}</p>\n{anh(k,"Bốn khung hình: "+ten.lower())}\n{ct(L)}\n<div class="hai">{the("Vì sao hỏng",a)}{the("HLM36 làm khác",b)}</div>')

ghi("bia",'<p class="nhan">Não chuyên nghiệp · HLM36</p>\n<h1 class="to">Học gì từ 38 trận đấu rank của pro?</h1>\n<p class="phu">Xem từng chiêu qua ảnh thật, đọc gợi ý và phân tích, rồi bạn chọn. Chưa có gì được đưa vào não.</p>\n'+anh("phan","Bốn khung hình trận 28: pro vừa thoát bọc thì nhốt lại địch"),"bia")
ghi("cach-xem",f'<p class="nhan">Cách xem</p>\n<h2 class="ten">Mỗi trang là một chiêu, đọc ảnh từ 1 đến 4</h2>\n<p class="mot">Ví dụ dưới đây là trận 40: pro nhốt địch bằng một phát Phi tiêu.</p>\n{anh("tieu","Ví dụ bốn khung hình có khoanh vòng pro và địch")}\n'
 +ct([("Vòng xanh lá","là pro, người quay video."),("Vòng đỏ","là đối thủ của pro."),("Vòng vàng","là món hoặc quả bom cần để ý."),("Ô sáng trên sàn","là chỗ tia nước sẽ quét tới.")])
 +'<div class="ba">'+the("Gợi ý",["Nói ngắn vì sao chiêu này ăn và mẹo để làm đúng."])+the("Phân tích",["Ăn ở trận nào, hụt ở trận nào, rủi ro gì. Số trận ít nên chỉ để tham khảo, không phải tỉ lệ thắng."])+the("Câu hỏi",["Có sẵn đáp án A, B, C. Đáp án mình khuyên có ghi “khuyên”.","Xem xong cả bộ mình mới hỏi lại từng câu."]," hoi")+'</div>')
def bar(L,ma,w,c=lambda n:""): return ''.join(f'<div class="hang"><p>{t}</p><div class="cot"><div class="thanh {c(t)}" style="width:{round(w*v/ma)}px"></div><p>{g}</p></div></div>' for t,v,g in L)
ghi("nhot",'<p class="nhan">Toàn cảnh · 38 trận: 30 thắng, 5 thua, 3 không rõ</p>\n<h2 class="ten">Pro nhốt được địch bằng gì?</h2>\n<p class="mot">Đếm 115 lần địch bị nhốt. Dãy bom vẫn là cách chính, món chỉ giúp nổ sớm cho địch không kịp chạy.</p>\n'
 +'<div style="margin-top:14px">'+bar([("Dãy bom, nối bom",28,"28"),("Bóng điều khiển",21,"21 lần nhốt · bắt được 22 trong 77 lần dùng"),("Đinh",17,"17 · bắt được 17 trong 68 lần dùng"),("Phi tiêu",16,"16 · bắt được 16 trong 100 lần dùng"),("Tự bước vào tia cũ",7,"7"),("Lẫn lộn, không rõ",26,"26")],28,560,lambda t:"thanhmo" if "rõ" in t or "cũ" in t else "")+'</div>'
 +'<div class="hai" style="margin-top:36px">'+the("Đọc ra điều gì",["Phi tiêu bị phí nhiều nhất: 60 trong 100 phát không được gì. Dùng ít mà đúng lúc thì hơn."])+the("Với HLM36",["Nối bom cực sát vẫn là ưu tiên số 1. Các chiêu sau đây là cách dùng món để bổ sung, không thay nó."])+'</div>')
ghi("tu-dinh",'<p class="nhan">Toàn cảnh · 73 lần pro tự dính hoặc bị nhốt</p>\n<h2 class="ten">Pro tự dính vì lỗi gì?</h2>\n<p class="mot">Phần lớn là lỗi di chuyển và lỗi tính giờ, đúng chỗ bot có thể làm tốt hơn người.</p>\n'
 +'<div style="margin-top:14px">'+bar([("Kẹt mép, chọn nhầm khe",24,"24"),("Tự kéo bom khi còn trong tia",18,"18"),("Áp sát, cắt sau lưng địch",16,"16"),("Quay lại chỗ chưa sạch tia",9,"9"),("Khiên hết giữa chừng",5,"5"),("Nghi giẫm bẫy",1,"1")],24,760,lambda t:"thanhdo")+'</div>'
 +'<div class="hai" style="margin-top:36px">'+the("Đọc ra điều gì",["Hai lỗi đầu chiếm 42 trong 73 lần. Phần lớn do không chừa sẵn lối ra."])+the("Bốn trang kế",["Là 4 lỗi dễ thấy nhất, kèm cách HLM36 làm khác. Phần này bạn đã chốt hướng nên mình không hỏi lại."])+'</div>')

loi("bo-qua-cuoi","Mất lối thì bỏ quả cuối","Pro kéo một dãy dài về phía góc, tự nhốt mình và thua trận.","mat","Lỗi 1/4 · trận 09",
 [("171,2 ·","Kéo dãy bom đi thẳng lên góc phải."),("171,8 ·","Đã 7 quả, hết đường rẽ."),("172,0 ·","Nổ. Pro còn đứng trong cột tia."),("173,6 ·","Địch chờ tia tắt, tới chạm. Thua.")],
 ["Quả cuối nối rất sát, chỉ còn khoảng 0,1–0,3 giây, nhưng không còn lối ngang để thoát.","Nối sát mà mất lối thì tự giết mình."],
 ["Sau mỗi quả đều tính lại lối ra. Hết lối thì bỏ quả cuối, dù đang có thế đẹp.","Đây cũng là lỗi HLM36 đang mắc: 3 trong 4 lần dính là sau quả thứ hai. Đang sửa."])
loi("khien-het","Khiên phải còn tới lúc ra khỏi tia","Pro bật Khiên đội sớm, khiên tắt đúng lúc đang đứng giữa ba hàng tia.","khien","Lỗi 2/4 · trận 12",
 [("65,8 ·","Đang có Khiên đội (bật từ 62,2)."),("66,8 ·","Địch kéo bom thành chữ L, pro vẫn ở trong."),("67,2 ·","Khiên vừa hết thì tia tới."),("68,2 ·","Pro bị nhốt.")],
 ["Khiên đội chỉ gần 5 giây. Pro nhìn khiên lúc bom nổ, không tính lúc tia tắt.","Gặp ở 5 lần tự dính (trận 02, 12, 28, 32, 42)."],
 ["Lấy giờ khiên tắt trừ giờ ra khỏi ô nguy cuối cùng. Không đủ thì không kích, hoặc rẽ ra sớm.","Bot đọc được chính xác giờ khiên và giờ tia nên làm việc này tốt hơn người."])
loi("dung-chan-duong","Nhốt xong đừng tự chặn đường mình","Pro đang đứng sát bọc, lại thả thêm bom nên mất gần 2 giây mới chạm được.","chan","Lỗi 3/4 · trận 40",
 [("24,2 ·","Đã ở ngay dưới bọc."),("24,7 ·","Kích Bóng điều khiển, tia chặn đường."),("25,3 ·","Đợi tia tắt, thả thêm bom rồi vòng lên."),("26,2 ·","Giờ mới chạm được, thắng.")],
 ["Nếu địch có Kim thì 2 giây là đủ để thoát.","Kiểu tự chặn này thấy ở 15 trận."],
 ["Chọn sẵn đường tới chỗ bọc từ trước khi nhốt. Nhốt xong không thả quả nào chắn đường đó.","Luật bạn đã chốt vẫn giữ: với người thật, chỉ lao vào chạm khi địch hết hẳn đồ cứu."])
loi("don-cho-re","Quả cuối đón chỗ địch sắp rẽ","Pro nối rất sát nhưng kéo thẳng một cột, địch chỉ cần chạy quá đuôi là thoát.","re","Lỗi 4/4 · trận 15",
 [("112,8 ·","Kéo cột bom thẳng xuống, địch chạy song song."),("113,2 ·","Quả cuối còn khoảng 0,1–0,4 giây."),("113,4 ·","Nổ. Hai hàng dưới cùng không có tia ngang."),("113,9 ·","Địch thoát, cả cụm bị phí.")],
 ["Sát giờ nhưng không phủ ô địch chạy tới, nên vẫn hụt."],
 ["Quả cuối phải phủ một ô mới mà địch tới được, ví dụ bẻ ngang một quả ở hàng đáy.","HLM36 cũng đang yếu chỗ này: mới phủ được khoảng 32% số quả nối. Đang sửa."])

A="Nhóm A · nên làm trước · Câu {} · trận {}"
chieu("ban-xa",A.format(1,40),"Bắn xa bắt gần","Bắn Phi tiêu vào quả bom ở xa, quả gần địch nổ theo.","tieu",
 [("22,95 ·","Đặt quả gần ngay dưới địch. Quả xa (vòng vàng) đã nằm sẵn cùng hàng."),("23,1 ·","Quay lại bắn Phi tiêu vào quả xa."),("23,2 ·","Quả xa nổ, kéo quả gần nổ theo."),("23,4 ·","Địch bị nhốt. Pro đã rẽ xuống khỏi hàng.")],
 ["Địch thấy quả mới đặt nên tưởng còn gần 3 giây. Thật ra nó nổ sau chưa tới nửa giây.","Bắn xong phải rẽ khỏi hàng ngay."],
 ["Ăn: trận 40, 43. Hụt: trận 21 (địch đã chạy qua), trận 04 (đạn lệch một hàng).","Bot biết trước đạn trúng quả nào nên tránh được kiểu hụt ở trận 04."],
 "Câu 1 · Khi nào thì bắn?",["<b>A.</b> Chỉ bắn khi chắc đạn trúng bom và mình kịp rẽ (khuyên)","<b>B.</b> Thấy có cơ hội là bắn","<b>C.</b> Không dùng chiêu này"])
chieu("vuot-tru",A.format(2,"03"),"Vượt trụ bỏ đuôi","Địch bám sát thì quấn bom quanh trụ rồi nhảy Lò xo qua bên kia.","tru",
 [("78,2 ·","Địch bám sát sau lưng."),("78,8 ·","Quấn bom thành móc, nhảy qua trụ lên mép trên."),("79,1 ·","Địch đứng ngay đầu dãy bom."),("79,6 ·","Dãy nổ, địch bị nhốt.")],
 ["Địch đang đuổi nên chạy đúng vào dãy bom mình vừa bỏ lại.","Nhảy trước khi bị kẹt, đừng đợi kẹt rồi mới nhảy."],
 ["Ăn: trận 03, 05. Hụt: trận 27, nhảy xong quay lại quá sớm.","Tốn 1 trong 3 Lò xo. Bạn đã chốt Lò xo dùng để thoát kẹt và đổi bên, chỉ chưa chốt chia mấy cái."],
 "Câu 2 · Dùng mấy Lò xo để tấn công?",["<b>A.</b> Tối đa 2 cái, luôn giữ 1 cái để thoát (khuyên)","<b>B.</b> Dùng cả 3 nếu có thế đẹp","<b>C.</b> Chỉ 1 cái, giữ 2 cái để thoát"])
chieu("dinh-ngoai-tru",A.format(3,22),"Đinh ngoài trụ","Địch nấp trong góc sau trụ thì đánh dọc cột ngoài cùng, đứng từ xa.","dinh",
 [("55,9 ·","Địch nấp góc, trụ chặn lối ngang."),("56,2 ·","Pro vào cột ngoài, cách khoảng 4 ô."),("56,4 ·","Đặt bom lên Đinh, nổ gần như ngay."),("56,55 ·","Tia chạy dọc cột, địch bị nhốt.")],
 ["Trụ chặn một bên, mép bàn chặn một bên, nên địch chỉ còn chạy dọc. Đánh đúng cột đó là hết đường."],
 ["Ăn: trận 22, 33. Hụt: trận 37.","Ảnh 4 thấy pro có lớp che lúc giẫm Đinh. HLM36 giờ giẫm được kiểu lướt ở góc ô như bạn dặn: phòng tập 10/10 lần không dính, không cần khiên."],
 "Câu 3 · Khi nào được giẫm?",["<b>A.</b> Khi có khiên, hoặc khi lướt góc chắc không dính (khuyên)","<b>B.</b> Chỉ khi đang có khiên","<b>C.</b> Không dùng chiêu này"])
chieu("doi-huong",A.format(4,18),"Đổi hướng trong Khiên đội","Nhốt một lần chưa xong, khiên vẫn còn, thì cắt sang hướng khác.","truc",
 [("33,7 ·","Đang có Khiên đội, áp sát địch."),("34,1 ·","Cắt dọc, địch bị nhốt lần 1 rồi thoát."),("34,9 ·","Thêm cụm bom chặn đường địch đi lên."),("35,3 ·","Địch bị nhốt lần 2.")],
 ["Khiên đội gần 5 giây, đủ cho 2 đòn. Địch vừa thoát thường chạy hướng ngược lại, đón ở đó."],
 ["Ăn: trận 18, 32. Hụt: trận 09, xả hết món mà không nhốt được ai.","Bạn đã chốt: địch vừa thoát thì giãn ra. Chiêu này là ngoại lệ lúc mình còn khiên."],
 "Câu 4 · Còn khiên thì đánh tiếp không?",["<b>A.</b> Đánh tiếp nếu chặn được hướng mới và còn đủ khiên để ra (khuyên)","<b>B.</b> Luôn đánh tới hết khiên","<b>C.</b> Nhốt 1 lần rồi giãn ra như cũ"])
chieu("roi-thu",A.format(5,39),"Đón lúc rơi thú","Địch mất thú thì lùi lên rồi hay đi xuống lại, chờ đúng lúc đó.","thu",
 [("22,8 ·","Địch vừa rơi rùa. Pro đặt bom ngay chỗ đó."),("23,2 ·","Kích bằng Phi tiêu. Địch đang chớp mờ, chưa dính."),("23,5 ·","Hết chớp, địch đi xuống đúng vào tia."),("23,9 ·","Địch bị nhốt.")],
 ["Lúc chớp mờ có vẻ địch chưa dính được (mình đoán từ ảnh). Tia còn cháy 0,76 giây, đủ để đợi nó đi xuống."],
 ["Ăn: trận 39, 40. Hụt: cũng trận 40 ở giây 13,9, kích lúc địch còn được che.","Chỉ có ích khi đối thủ cưỡi thú."],
 "Câu 5 · Kích lúc nào?",["<b>A.</b> Canh cho tia còn cháy lúc địch hết chớp mờ (khuyên)","<b>B.</b> Địch rơi thú là kích ngay","<b>C.</b> Không cần chiêu này"])
chieu("nhay-toi-boc",A.format(6,15),"Nhảy tới bọc","Có bom chắn giữa mình và bọc thì nhảy Lò xo qua để chạm.","nhaybong",
 [("148,9 ·","Địch bị nhốt ở góc. Bom của pro chắn đường."),("149,2 ·","Nhảy Lò xo qua quả bom."),("149,4 ·","Chạm bọc, bọc vỡ."),("149,75 ·","Thắng trước khi bom nổ.")],
 ["Nhảy mất 0,33 giây, nhanh hơn đi vòng hoặc đợi bom nổ xong.","Tốt nhất là đừng tự chặn đường ngay từ đầu."],
 ["Ăn: trận 15, 33, 34. Trận 27 đi vòng nên chậm.","Phải có ô đáp sạch tia. Chiêu này dùng cái Lò xo để dành."],
 "Câu 6 · Khi nào nhảy?",["<b>A.</b> Khi địch hết hẳn đồ cứu và ô đáp sạch (khuyên, đúng luật cũ)","<b>B.</b> Nhảy luôn kể cả chưa chắc địch hết Kim","<b>C.</b> Không nhảy, đi vòng"])
chieu("phan-cong",A.format(7,28),"Phản công khi vừa thoát","Mình vừa thoát mà địch đang áp sát, thả ngay một cụm rồi rút.","phan",
 [("29,3 ·","Pro bị nhốt, địch áp tới từ dưới."),("29,75 ·","Vừa thoát, thả 2 quả và 1 Bóng điều khiển."),("30,0 ·","Rút lên trái."),("30,35 ·","Bấm nổ, địch bị nhốt.")],
 ["Địch đang lo tới chạm nên ít đề phòng. Từ lúc thoát tới lúc nhốt lại địch chỉ khoảng 0,7 giây."],
 ["Ăn: trận 19, 28, 33. Hụt: trận 08, bám theo khi chưa khoá được lối và thua ván.","Vừa thoát là vừa mất đồ cứu, dính lần nữa rất nguy."],
 "Câu 7 · HLM36 vừa thoát thì làm gì?",["<b>A.</b> Giãn ra, chỉ phản công khi địch đang lao tới và mình khoá được lối (khuyên)","<b>B.</b> Luôn phản công ngay","<b>C.</b> Luôn giãn ra"])
chieu("hai-thoi-quen","Nhóm A · nên làm trước · Câu 8 · trận 32 và trận 12","Hai thói quen nhỏ","Để địch tự bước vào tia, và nhớ chỗ có bẫy.","quen",
 [("79,7 ·","Trận 32: tia cũ còn cháy, địch chạy về phía đó."),("80,0 ·","Địch tự dính, pro không tốn món nào."),("40,3 ·","Trận 12: vật trắng (vòng vàng) nằm trên đường đi."),("40,7 ·","Pro đi qua và bị nhốt dù không có tia.")],
 ["Thấy địch sắp tự vào tia thì giữ món lại.","Thùng vỡ rồi bẫy vẫn còn đó, phải đi vòng."],
 ["Địch tự bước vào tia cũ: 7 lần trong 115 lần nhốt.","Vật trắng ở trận 12 nghi là bẫy, mới thấy 1 lần nên chưa chắc."],
 "Câu 8 · Lấy cái nào?",["<b>A.</b> Lấy cả hai (khuyên)","<b>B.</b> Chỉ lấy phần nhớ bẫy","<b>C.</b> Chỉ lấy phần giữ món"])

C="Nhóm B · thử sau, bằng chứng còn ít · Câu {} · trận {}"
TH=["<b>A.</b> Đánh thử với máy trong phòng tập, ăn đều mới giữ (khuyên)","<b>B.</b> Đưa vào dùng luôn","<b>C.</b> Bỏ"]
chieu("hang-ke",C.format(9,18),"Ép hàng này, bắt hàng kề","Nổ một hàng cho địch né xuống, rồi nổ hàng ngay dưới lúc nó quay lên.","hangke",
 [("64,15 ·","Thả Bóng điều khiển rồi bước ra."),("64,35 ·","Hàng trên nổ, địch né xuống."),("64,7 ·","Đặt quả thấp hơn 1 hàng, bắn Phi tiêu."),("65,2 ·","Địch quay lên đúng hàng thứ hai, bị nhốt.")],
 ["Hai đòn cách nhau khoảng 0,6 giây. Trụ và mép bàn làm địch chỉ né được lên hoặc xuống."],
 ["Ăn: trận 18, đúng 1 lần. Ngay sau đó pro bắn thêm 2 Phi tiêu vào bọc và phí cả hai.","Tốn 2 món cho một đòn."],
 "Câu 9 · Có thử không?",TH)
chieu("xuyen-ban",C.format(10,15),"Nối xuyên bàn","Gốc ở bên phải, nhưng nối qua giữa bàn để quét cột bên trái.","xuyen",
 [("140,4 ·","Dồn địch lên góc trái, bom mờ rải ngang giữa bàn."),("140,85 ·","Gốc bên phải (vòng vàng) bắt đầu nổ."),("141,0 ·","Tia lan qua giữa bàn sang mép trái."),("141,4 ·","Địch bị nhốt ở góc trên.")],
 ["Địch chỉ để ý bom gần mình, không nghĩ quả ở tận bên kia lại kéo nổ tới.","Bom tàng hình làm chiêu này khó đoán hơn."],
 ["Ăn: trận 15. Hụt: trận 14.","Nhiều quả cùng nổ nên chưa chắc đúng một dây. Chỉ cần một trụ hay thùng chắn là đứt."],
 "Câu 10 · Có thử không?",TH)
chieu("danh-day",C.format(11,13),"Trên trụ đánh đáy","Địch núp dưới trụ thì phủ kín cả góc, mình đứng ngay trên trụ.","day",
 [("34,9 ·","Một quả ở hàng đáy, một quả ngang trên trụ."),("35,3 ·","Kéo tiếp hàng ngang tới sát trụ."),("35,6 ·","Đứng ngay trên trụ, chừa ô này."),("36,3 ·","Cả góc ngập nước, địch bị nhốt.")],
 ["Trụ che cho mình và chặn lối lên của địch cùng lúc. Nhớ chừa cột trụ, đừng lấp mất chỗ rút."],
 ["Ăn: trận 13 ở giây 36. Hụt: cũng trận 13 ở giây 31,5 vì còn hở một cột.","Chỉ dùng được ở chỗ có trụ sát mép."],
 "Câu 11 · Có thử không?",TH)
chieu("mat-trong",C.format(12,26),"Nhảy sang mặt trống","Địch dựng tường bom, mình nhảy qua rồi nối ngay mặt bên kia.","trong",
 [("36,5 ·","Địch dựng tường bom chữ L để chặn."),("36,95 ·","Pro nhảy Lò xo qua tường."),("37,3 ·","Kéo 3 quả song song ngay dưới tường."),("37,75 ·","Tất cả nổ, địch bị nhốt.")],
 ["Dùng chính tường bom của địch làm gốc để nối, nên không phải chờ gốc của mình."],
 ["Ăn: trận 26 ở giây 37,8. Lượt sau ở giây 39,4 thì pro tự dính.","Cần biết giờ nổ bom của địch, việc này bot đọc được."],
 "Câu 12 · Có thử không?",TH)
chieu("meo-gio","Nhóm B · thử sau · Câu 13 · trận 30 và trận 29","Làm hai việc cùng lúc","Mở bảng đồ phải đứng yên, nên chọn lúc bom đang đếm hoặc lúc đã tách xa.","meo",
 [("0,8 ·","Trận 30: đặt bom xong mới mở bảng soi đồ."),("3,3 ·","Quay lại thì bom vừa nổ, có đồ nhặt ngay."),("14,9 ·","Trận 29: thả cụm xong, rẽ lên mép rồi mở bảng."),("15,1 ·","Cụm nổ, địch ở xa nên pro an toàn.")],
 ["Mỗi lần mở bảng mất 0,2–0,36 giây. Đừng mở lúc tay không hoặc lúc địch ở gần."],
 ["Êm: trận 13, 29, 30, 34. Hỏng: trận 06, quay lại dính bom mình.","Bạn đã chốt vào trận là dùng Sâm và 3 Khoan ngay, phần đó giữ nguyên."],
 "Câu 13 · Có lấy không?",["<b>A.</b> Lấy, vẫn giữ Sâm và Khoan đầu trận (khuyên)","<b>B.</b> Chỉ lấy phần mở bảng lúc tách xa","<b>C.</b> Không lấy"])
chieu("nguoc-luat","Nhóm C · ngược với điều bạn đã chốt · Câu 14 · trận 06","Để dành Bóng điều khiển","Pro thả một quả rồi đi, khoảng 4 giây sau thả quả nữa và nổ cả hai.","cho",
 [("39,9 ·","Thả quả thứ nhất (vòng vàng), đi chỗ khác."),("41,5 ·","Vòng qua cờ, quả vẫn nằm chờ."),("42,95 ·","Quay lại, thả quả thứ hai sát địch."),("43,6 ·","Hai quả cùng nổ, địch bị nhốt.")],
 ["Bạn đã chốt kích Bóng điều khiển thật nhanh cho địch không kịp né. Chiêu này làm ngược lại."],
 ["Ăn: trận 06, đúng 1 lần. Quả nằm lâu thì địch thấy và né được.","Cùng nhóm còn một chiêu ngược luật: dí ngay khi địch vừa thoát. Ăn trận 21, hụt trận 36, 39."],
 "Câu 14 · Giữ luật cũ chứ?",["<b>A.</b> Giữ luật cũ, bỏ cả hai chiêu (khuyên)","<b>B.</b> Cho thử Bóng điều khiển để dành","<b>C.</b> Cho thử dí ngay khi địch vừa thoát"])
T=[("1","Bắn xa bắt gần","A · chắc trúng mới bắn"),("2","Lò xo tấn công","A · tối đa 2, giữ 1"),("3","Đinh ngoài trụ","A · có khiên hoặc lướt góc"),("4","Đổi hướng trong Khiên đội","A · chặn được hướng mới mới đánh"),("5","Đón lúc rơi thú","A · canh lúc hết chớp mờ"),("6","Nhảy tới bọc","A · địch hết đồ cứu"),("7","Vừa thoát thì phản công","A · mặc định giãn ra"),
("8","Hai thói quen nhỏ","A · lấy cả hai"),("9","Ép hàng này, bắt hàng kề","A · thử với máy trước"),("10","Nối xuyên bàn","A · thử với máy trước"),("11","Trên trụ đánh đáy","A · thử với máy trước"),("12","Nhảy sang mặt trống","A · thử với máy trước"),("13","Mở bảng đồ đúng lúc","A · lấy"),("14","Hai chiêu ngược luật","A · giữ luật cũ, bỏ")]
ghi("phieu",'<p class="nhan">Phiếu chọn</p>\n<h2 class="ten">14 câu chờ bạn quyết</h2>\n<p class="mot">Đồng ý hết với cột khuyên thì chỉ cần nhắn “A hết”. Muốn đổi câu nào thì nhắn số câu và chữ, ví dụ “2B, 9C”.</p>\n<table><tr><th>Câu</th><th>Chiêu</th><th>Mình khuyên</th><th>Câu</th><th>Chiêu</th><th>Mình khuyên</th></tr>'
 +''.join('<tr>'+''.join(f'<td>{x}</td>' for x in T[i]+T[i+7])+'</tr>' for i in range(7))+'</table>\n<div class="the" style="margin-top:28px"><h3>Sau khi bạn chọn</h3><p>Làm xong phần nối sát và Đinh lướt đang sửa trước. Rồi đưa vào từng chiêu một, đánh thử với máy trong phòng khoá, chiêu nào làm HLM36 dính nhiều hơn thì gỡ ra.</p></div>')
at=open("at.txt").read().strip() if os.path.exists("at.txt") else "2026-12-19T16:40:00Z"
json.dump({"v":5,"createdOnFiles":{"v":1,"at":at},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"Chiêu học từ 38 trận pro","order":S,"cover":"bia",
"sections":{"s1":{"description":"Toàn cảnh 38 trận và cách xem","start":"bia"},"s2":{"description":"Bốn lỗi của pro mà HLM36 phải tránh","start":"bo-qua-cuoi"},"s3":{"description":"Nhóm A: 8 câu nên làm trước","start":"ban-xa"},"s4":{"description":"Nhóm B: 5 câu thử sau","start":"hang-ke"},"s5":{"description":"Nhóm C ngược luật và phiếu chọn","start":"nguoc-luat"}},
"faces":{"be-vietnam-pro":{"family":"Be Vietnam Pro","href":"https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap"}},"designSystems":[]},open(f"{R}/deck.json","w"),ensure_ascii=False,indent=1)
print(len(S),S)
