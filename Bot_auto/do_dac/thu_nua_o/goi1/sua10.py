F='/Users/duy/Toolbomber/Bot_auto/nao_pro/kiem_pro.py'; s=open(F,encoding='utf-8').read()
a='''    # ---- 4. luật 5: khi nào hẹn được lái thân
'''
assert s.count(a)==1
s=s.replace(a,'''    n, sk = nao(97, GH, (17, 0)); tia_(n, [(97, -.01, .6), (112, -.01, .6)]); n.dang = ("cho", 142); n.kq = n.san.tim2(317, 260)
    with im(), patch.object(n.kq, "du", return_value=.1): h = n._huong_diem(duong_(n, D[1:]), 97, 317, 260, n.san.v, 2)
    xem("luật 3 không cấm nhích RA: đang ở khe +17, cột mình ĐANG cháy, dư 0,10 s: bấm ra xa tia (phím 0) hoặc chạy dọc tiếp, không bỏ khe về giữa", h in (0, 2) and any(k == "pro_duong_mot_cot" for k, _ in sk), h, sk[-2:])
'''+a)
open(F,'w',encoding='utf-8').write(s)
