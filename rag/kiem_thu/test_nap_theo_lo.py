"""Kiểm thử không tốn lượt Gemini (giả lập _goi): vector đã tạo được giữ khi nạp dở, lần sau không gọi lại phần đó,
và xếp hạng lại lùi về cosine khi lỗi. Chạy từ thư mục rag/:  python -X utf8 -m unittest kiem_thu.test_nap_theo_lo -v"""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rag_core import cau_hinh, gemini, nap, truy_hoi  # noqa: E402
from rag_core.bo_dem_vector import BoDemVector  # noqa: E402

SO_VAN_BAN = 50  # 3 lô: 20 + 20 + 10


def van_ban_mau():
    return {f"khoa{i}": f"văn bản {i}" for i in range(SO_VAN_BAN)}


class GiaLapGemini:
    """Thay gemini._goi: trả vector [chỉ số văn bản]; có thể báo lỗi ở lần gọi thứ N."""

    def __init__(self, loi_o_lan_goi=None, thong_bao="Gemini trả 429, bảo chờ 40000s (hết hạn mức): quota"):
        self.so_lan_goi = 0
        self.so_van_ban_da_gui = []
        self.loi_o_lan_goi = loi_o_lan_goi
        self.thong_bao = thong_bao

    def __call__(self, duong, noi_dung, khoa, so_lan_thu=None):
        self.so_lan_goi += 1
        if self.loi_o_lan_goi == self.so_lan_goi:
            raise gemini.LoiGemini(self.thong_bao)
        van_ban = [r["content"]["parts"][0]["text"] for r in noi_dung["requests"]]
        self.so_van_ban_da_gui.extend(van_ban)
        return {"embeddings": [{"values": [float(t.split()[-1])]} for t in van_ban]}


class TestNapTheoLo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.bo_dem = BoDemVector(Path(self.tmp.name) / "bo_dem.jsonl")
        p1 = mock.patch.object(cau_hinh, "NGHI_GIUA_LO_GIAY", 0)
        p2 = mock.patch("time.sleep")
        p1.start(), p2.start()
        self.addCleanup(p1.stop), self.addCleanup(p2.stop), self.addCleanup(self.tmp.cleanup)

    def test_loi_giua_chung_giu_phan_da_tao_va_lan_sau_chi_goi_phan_con_thieu(self):
        # lần 1: lô thứ 3 (lần gọi 3) báo hết hạn mức ngày
        gia1 = GiaLapGemini(loi_o_lan_goi=3)
        with mock.patch.object(gemini, "_goi", gia1):
            with self.assertRaises(gemini.LoiGemini):
                nap.tao_vector_con_thieu(van_ban_mau(), "khoa-gia", self.bo_dem.ghi, so_lan_thu=3)
        da_giu = self.bo_dem.doc()
        self.assertEqual(len(da_giu), 40, "2 lô đầu (20 + 20) phải còn trong bộ đệm file")
        self.assertEqual(gia1.so_lan_goi, 3, "hết hạn mức ngày thì không thử lại")

        # lần 2 (có lại hạn mức): chỉ 10 văn bản còn thiếu được gửi
        con_thieu = {k: v for k, v in van_ban_mau().items() if k not in da_giu}
        gia2 = GiaLapGemini()
        with mock.patch.object(gemini, "_goi", gia2):
            ket_qua = nap.tao_vector_con_thieu(con_thieu, "khoa-gia", self.bo_dem.ghi)
        self.assertEqual(len(gia2.so_van_ban_da_gui), 10)
        self.assertEqual(len(ket_qua), 10)
        tat_ca = self.bo_dem.doc()
        self.assertEqual(len(tat_ca), SO_VAN_BAN)
        self.assertEqual(tat_ca["khoa7"], [7.0])
        self.assertEqual(tat_ca["khoa49"], [49.0])

    def test_loi_tam_thoi_thu_lai_chi_goi_phan_chua_co(self):
        gia = GiaLapGemini(loi_o_lan_goi=2, thong_bao="Lỗi mạng khi gọi Gemini: Timeout")
        with mock.patch.object(gemini, "_goi", gia):
            ket_qua = nap.tao_vector_con_thieu(van_ban_mau(), "khoa-gia", self.bo_dem.ghi, so_lan_thu=2)
        self.assertEqual(len(ket_qua), SO_VAN_BAN)
        # lô 1 (20) + lô 2 lỗi (không gửi) + thử lại: 30 còn lại, không gửi lại 20 đầu
        self.assertEqual(len(gia.so_van_ban_da_gui), SO_VAN_BAN)
        self.assertEqual(len(set(gia.so_van_ban_da_gui)), SO_VAN_BAN)

    def test_dong_cuoi_bi_cat_do_tat_giua_chung_thi_bo_qua(self):
        self.bo_dem.ghi({"a": [1.0], "b": [2.0]})
        with open(self.bo_dem.duong_dan, "a", encoding="utf-8") as f:
            f.write('{"k": "c", "v": [3.')
        self.assertEqual(set(self.bo_dem.doc()), {"a", "b"})


class TestXepHangLai(unittest.TestCase):
    def doan(self, ten, trang, cos):
        return {"tai_lieu": ten, "trang": trang, "van_ban": f"{ten} {trang}", "diem_cosine": cos}

    def test_gioi_han_moi_tai_lieu_va_lay_k(self):
        uv = [self.doan("A", i, 0.9 - i * 0.01) for i in range(5)] + [self.doan("B", 1, 0.5), self.doan("C", 1, 0.4)]
        diem = [10, 10, 10, 10, 10, 9, 8]
        chon = truy_hoi.chon_sau_xep_hang(uv, diem, k=4, toi_da_moi_tai_lieu=2)
        self.assertEqual([(d["tai_lieu"], d["trang"]) for d in chon], [("A", 0), ("A", 1), ("B", 1), ("C", 1)])

    def test_doan_chong_lan_cung_trang_khong_chiem_het_cho(self):
        uv = [self.doan("ND39", 19, 0.9 - i * 0.01) for i in range(4)] + [self.doan("ND39", 18, 0.7), self.doan("Luat", 27, 0.6)]
        chon = truy_hoi.chon_sau_xep_hang(uv, [10] * 5 + [5], k=4, toi_da_moi_tai_lieu=4, toi_da_moi_trang=2)
        self.assertEqual([(d["tai_lieu"], d["trang"]) for d in chon], [("ND39", 19), ("ND39", 19), ("ND39", 18), ("Luat", 27)])

    def test_rerank_loi_thi_lui_ve_cosine_va_khong_vo(self):
        vec = lambda x: [x, 0.0]  # noqa: E731
        kho = [{"id": str(i), "tai_lieu": f"T{i}.pdf", "trang": 1, "van_ban": f"v{i}", "vector": vec(1.0 - i * 0.1),
                "vai_tro_duoc_xem": ["Tat ca"]} for i in range(8)]
        kho.append({"id": "x", "tai_lieu": "CAM.pdf", "trang": 1, "van_ban": "cấm", "vector": vec(5.0), "vai_tro_duoc_xem": ["Manager"]})
        with mock.patch.object(truy_hoi, "vector_cau_hoi", return_value=[1.0, 0.0]), \
             mock.patch.object(gemini, "sinh_van_ban", side_effect=gemini.LoiGemini("429 hết hạn mức")):
            kq = truy_hoi.truy_hoi("hỏi", ["Tat ca"], k=3, kho_doan=kho, rerank=True)
        self.assertEqual(len(kq), 3)
        self.assertTrue(all(d["rerank"] is False for d in kq))
        self.assertNotIn("CAM.pdf", [d["tai_lieu"] for d in kq], "đoạn ngoài quyền không bao giờ vào danh sách ứng viên")

    def test_rerank_json_thieu_qua_nhieu_thi_lui_ve_cosine(self):
        uv = [self.doan("A", i, 0.5) for i in range(10)]
        with mock.patch.object(gemini, "sinh_van_ban", return_value=json.dumps({"diem": [{"i": 0, "d": 9}]})):
            self.assertIsNone(truy_hoi.xep_hang_lai("q", uv, "k"))


if __name__ == "__main__":
    unittest.main()
