R='/private/tmp/claude-501/s/072625228524/scratchpad/slide27/project/slides/'
A=dict(d1='16f7186753173969c6b78f5ac9f90ce6',d2='9a0609d864dd476a7126a8aed366b6e5',d3='010873f5adf9d8215292ed1753fb0523',m26='7c78cca13e8ffa495ea61ecdb9fcb71b',m27='0b73ab677363b0828a20f81df78379ea')
DAM=' class="dam"'
def ghi(i,h,c=''): open(R+i+'.html','w').write(f'<section id="{i}"'+(f' class="{c}"' if c else '')+f'>\n{h}\n</section>\n')
H=[('Đi nửa ô, lúc đi được','28,0 %','51,4 %',1),('Dính / hết đường','0 / 1','0 / 1',0),('Thắng / máy chết','0 / 7','1 / 8',0),('Nhốt máy bằng bom mình, mỗi phút','1,33','1,84',0),('Gốc múa đã nối','21,8 %','22,6 %',0),('Đinh: dùng · trúng','12 · 11','9 · 9',0),('Bóng điều khiển: dùng · trúng','12 · 1','9 · 0',0)]
ghi('ketqua','<h2>Đi nửa ô tăng gần gấp đôi, nối bom không tụt</h2>\n<table>\n<tr><th>Số đo</th><th>Lô 26, não cũ (4 trận)</th><th>Lô 27, đi nửa ô mới (3 trận)</th></tr>\n'+'\n'.join(f'<tr><td>{a}</td><td>{b}</td><td{DAM if k else ""}>{c}</td></tr>' for a,b,c,k in H)+'\n</table>\n<p class="duoi">Ba trận đủ để thấy đi nửa ô lên thật. Thắng và nhốt nhiều hơn thì chưa đủ để kết luận.</p>')
ghi('matdo',f'''<h2>Vệt chạy đã bám vào các đường kẻ</h2>
<p class="duoi">Từ lúc farm xong tới hết trận. Vệt sáng nằm trên đường kẻ là đi nửa ô, giữa ô là đi giữa ô.</p>
<div class="haimap">
<div><h3>Lô 26, não cũ: 28,0 %</h3><img src="/_blob/{A['m26']}" alt="Bản đồ vệt chạy lô 26: vệt rải khắp sân, nhiều vệt nằm giữa ô" width="752" height="652"></div>
<div><h3>Lô 27, đi nửa ô mới: 51,4 %</h3><img src="/_blob/{A['m27']}" alt="Bản đồ vệt chạy lô 27: các vệt dọc bám đường kẻ, dồn về nửa dưới và bên phải" width="752" height="652"></div>
</div>''')
L=[('Đang lách từ chỗ này sang đường nâng cao','12,6',1),('Đoạn code khác đang lái: nối, chạm địch, Đinh','11,1',0),('Hàng dưới hoặc phía bên đang / sắp cháy','7,9',0),('Sát giờ nổ, phải chạy thẳng ra','5,5',0),('Hai bên bị chặn ở ô này hoặc ô kế','4,9',0),('Lặt vặt: quãng ngắn, sát ranh, nhặt món','3,6',0),('Não coi là đã ở đường, thước không tính','3,1',0)]
ghi('lydo','<h2>48,6 % còn lại mất vào bảy chỗ</h2>\n<p class="duoi">Tính trên thời gian đi nửa ô được. Đã trừ vật cản sát bên và hai ô cùng cháy.</p>\n<div class="cot">\n'+'\n'.join(f'<p>{a}</p><div class="thanh"><div class="o{" noi" if k else ""}" style="width:{round(float(b.replace(",","."))*52)}px"></div><p>{b} %</p></div>' for a,b,k in L)+'\n</div>\n<p class="duoi" style="margin-top:34px">Cháy và sát giờ là lý do an toàn, nên giữ. Mục 1, thanh màu cam, là chỗ mất nhiều nhất: ba slide sau xem bot lách thế nào.</p>')
CG='<div class="chugiai"><p><b class="xanh">Xanh lá</b>: đang đi nửa ô</p><p><b class="cam">Cam</b>: đang lách</p><p><b class="xam">Xám</b>: lý do khác</p></div>'
def doan(i,t,k,alt,ds):
    ghi(i,f'<h2>{t}</h2>\n<div class="haicot">\n<div><img src="/_blob/{A[k]}" alt="{alt}" width="920" height="716">{CG}</div>\n<div class="loi">'+''.join(f'<div><h3{c}>{a}</h3><p class="mo">{b}</p></div>' for a,b,c in ds)+'</div>\n</div>')
doan('doan1','Mỗi lần đổi hướng, bot phải lách sang đường mới','d1','Trận 1 từ giây 115,8 tới 118,2: vệt chạy của bot, các khúc ngắn màu cam nằm ở chỗ rẽ',[('Trận 1, giây 115,8 đến 118,2','Đoạn lách nhiều nhất cả lô: 1,03 giây lách trên 2,4 giây.',''),('Đường dọc và đường ngang cắt nhau','Dải xanh dương là đường nâng cao dọc, dải tím là đường ngang. Đổi trục mà không ở giao điểm thì phải nhích thêm.',''),('Mỗi lần lách ngắn, nhưng rất nhiều','835 lần trong ba trận, mỗi lần thường chỉ 0,03 giây.','')])
doan('hutmep','Lỗi 1: chạy sát mép đường, hụt một hai px','d2','Trận 1 từ giây 84,1 tới 86,5: vệt cam dài bên trái chạy dọc ngay sát mép ngoài đường nâng cao dọc',[('Nhìn vệt cam dài bên trái','Bot chạy dọc gần hai ô, lệch 14 đến 15 px. Đủ 15 px mới tính là ở đường nâng cao.',''),('3,9 % thời gian','Tính cả các lý do khác, riêng kiểu hụt này chiếm chừng đó.',' class="so"'),('Cách sửa','Nhắm sâu vào đường thêm 1 đến 2 px.','')])
doan('bacthang','Lỗi 2: đi bậc thang thay vì chạy một mạch','d3','Trận 3 từ giây 114,1 tới 116,5: phía trên đi bậc thang nhiều khúc ngắn, phía dưới có một vệt xanh dài chạy một mạch rồi rẽ',[('Kiểu cần nhiều hơn','Vệt xanh dài phía dưới: chạy một mạch hơn hai ô trên đường ngang, tới giao điểm mới rẽ vào đường dọc.',''),('Kiểu cần bớt','Phần phía trên: ngang một chút, lên một chút, rồi lại ngang.',''),('17 đến 20 lần đổi hướng mỗi giây','Lô 26 là 12 đến 15 lần. Mỗi hướng thường chỉ giữ 0,03 giây.','')])
B=[('Đi nửa ô','53,4 %','54,5 %','28,4 %'),('Đảo hướng qua lại trong 0,05 giây','3.951','2.769','3.356'),('Lượt trúng máy','110','123','131'),('Dính / hết đường','0 / 1','0 / 0','0 / 1')]
ghi('bansua','<h2>Bản đang sửa đã bớt rung ở trận giả</h2>\n<p class="duoi">Đo trên 99 cảnh giả. Chưa lọc đủ bàn, Codex chưa soi, chưa đánh trận thật.</p>\n<table>\n<tr><th>Số đo</th><th>Bản lô 27</th><th>Bản đang sửa</th><th>Não cũ</th></tr>\n'+'\n'.join(f'<tr><td>{a}</td><td>{b}</td><td class="dam">{c}</td><td>{d}</td></tr>' for a,b,c,d in B)+'\n</table>\n<p class="duoi" style="margin-top:30px">Bản này chữa rung phím. Hụt mép và đi bậc thang ở hai slide trước chưa nằm trong đó, chờ chốt cách sửa.</p>')
ghi('chot','''<h2>Đề xuất sửa mục 1</h2>
<div class="bathe">
<div class="the"><h3>1. Nhắm sâu hơn</h3><p class="mo">Vào hẳn đường nâng cao thêm 1 đến 2 px, hết cảnh hụt mép.</p></div>
<div class="the"><h3>2. Chạy một mạch</h3><p class="mo">Các đường dài bằng nhau thì chọn đường ít góc rẽ nhất, tới giao điểm hai đường mới rẽ.</p></div>
<div class="the"><h3>3. Đổi hướng có lý do</h3><p class="mo">Chỉ đổi giữa chừng khi có tia, địch chặn, hoặc chỗ nối tốt hơn hẳn.</p></div>
</div>
<div class="the hoi"><h3>Cần chốt</h3>
<p><b>Mục 1:</b> chạy một mạch như vệt xanh dài ở slide 7 đã đúng ý chưa, có đoạn nào nên rẽ như bot đang làm không?</p>
<p><b>Chỗ đứng:</b> bot dồn 65 % thời gian về nửa dưới sân. Có xấu không, hay chỉ là đuổi theo máy?</p></div>
<p class="duoi" style="margin-top:28px">Hướng đã chốt: không lắc tại chỗ. Luôn tìm đường đi và nối liên tục để giữ thế chủ động.</p>''')
