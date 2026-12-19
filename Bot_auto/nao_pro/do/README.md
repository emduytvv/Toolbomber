# Bàn chấm offline của HLM36 (20/12/2026)
Phát lại đúng các lúc quyết định nối bom trong bản ghi, chỉ dùng thông tin có lúc đó, chấm bằng chuyện thật sau đó. Không đụng game. Chạy từ thư mục này.
1. `python gon.py ../../do_dac/ban_ghi/gon_hlm36 FILE.jsonl.gz ...`: bản ghi → pickle gọn (tạo thư mục trước; git bỏ qua).
2. `loai.py TRAN ...`: phân loại quả cuối hụt. `bang_dinh.py`: bảng giây dư để ra → tỉ lệ máy dính. `chot.py`: kim, bạn cứu. `hieu_chuan.py TRAN ...`: thước có khớp máy dính thật không.
3. `thu3.py`: thử cách chấm trên phần trận CHỈNH; `cham_test.py`: chấm trên phần GIỮ LẠI (chia sẵn trong `mh.json`, đừng dùng phần này để chỉnh). `khop.py`: code thật (`mon/vong.Doan`) có khớp bản thử không.
4. Chỗ thả gốc: `loai_goc.py TRAN ...` (gốc múa bị bỏ trống vì sao), `goc_lay.py` (ai kéo nổ sớm, khoảng cách giờ), `goc_dl.py RA.pkl TRAN ...` rồi `goc_test.py RA.pkl` (ô chọn đáng bao nhiêu so với ô bot đã chọn / chọn bừa), `goc_bang.py` (bảng kẹt).
5. `dien_tap_goc.py moi|cu GIAY HAT ...` diễn tập đo nối / phút (`DOI='{"vong.lech": [0.6, 1.0]}'` để thử thông số); `soi_vong.py` gốc rụng ở bước nào của khâu lập vòng.
