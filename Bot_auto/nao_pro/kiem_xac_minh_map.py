"""Thử xac_minh bằng phòng và ảnh giả, không cần game."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dieu_phong


class KiemXacMinhMap(unittest.TestCase):
    def setUp(self):
        self.cong = dieu_phong.Cong(999999, "hlm36")
        ten = self.cong.hs["ten"]
        phong = {
            "room": {"code": "R1", "locked": True, "host": ten},
            "players": [{"name": ten}] + [{"name": f"m{i}", "bot": True} for i in range(4)],
        }
        trang = {"ten": ten, "kenh": self.cong.hs["kenh"], "man": 3, "phong": phong}
        self.dp = SimpleNamespace(SLOT_X=[75, 181, 287, 393], co_may=lambda a, x: True,
                                  diem_ck=Mock(return_value=0.99), NGUONG_CK=0.93)
        for gia in (patch.object(dieu_phong.an_toan, "doc_sanh", return_value=trang),
                    patch.dict(sys.modules, {"dieu_khien": SimpleNamespace(dung_phong=self.dp)})):
            gia.start()
            self.addCleanup(gia.stop)

    def test_map(self):
        for lon in (False, True):
            for khop in (False, True):
                with self.subTest(lon=lon, khop=khop):
                    anh, tep = object(), "/tmp/anh_gia.png"
                    t = SimpleNamespace(lon=lon, chup=lambda: anh, luu=Mock(return_value=tep))
                    d = SimpleNamespace(ten_map="Bản đồ giả", CK=0.85,
                                        phong_dung=Mock(return_value=khop), trong_phong_map=Mock(return_value=khop))
                    ok, loi, ma = dieu_phong.xac_minh(SimpleNamespace(t=t, d=d), self.cong, "R1")
                    (d.trong_phong_map if lon else d.phong_dung).assert_called_once_with(anh)
                    (d.phong_dung if lon else d.trong_phong_map).assert_not_called()
                    self.assertEqual((ok, ma), (khop, "R1"))
                    self.assertIn(d.ten_map, loi)
                    if khop:
                        t.luu.assert_not_called()
                    else:
                        t.luu.assert_called_once()
                        self.assertIn(tep, loi)

    def test_nguong_cuc_kho(self):
        for lon, diem, dat in [(False, 0.85, False), (False, 0.851, True),
                               (True, 0.929, False), (True, 0.93, True)]:
            with self.subTest(lon=lon, diem=diem):
                self.dp.diem_ck.return_value = diem
                t = SimpleNamespace(lon=lon, chup=object)
                d = SimpleNamespace(CK=0.85, ten_map="Bản đồ giả", phong_dung=lambda a: True,
                                    trong_phong_map=lambda a: True)
                ok, loi, _ = dieu_phong.xac_minh(SimpleNamespace(t=t, d=d), self.cong)
                self.assertEqual(ok, dat, loi)


if __name__ == "__main__":
    unittest.main()
