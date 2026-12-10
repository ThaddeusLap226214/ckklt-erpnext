"""Bước 10: Chấm bộ câu hỏi kiểm định (cần khóa Gemini).

    python -X utf8 -m danh_gia.cham --nhan sau          chạy từ thư mục rag/; ghi danh_gia/ket_qua_sau.json
    python -X utf8 -m danh_gia.cham --bao-cao           dựng danh_gia/KET-QUA.md từ các file ket_qua_*.json

Ba tiêu chí (giáo trình 10.4.5), chấm máy:
- Chất lượng truy hồi: (tài liệu, trang) chứa đáp án nằm trong k đoạn truy hồi.
- Tính có căn cứ: câu trả lời không phải "KHÔNG TÌM THẤY", có trích dẫn [file, trang X] và mọi trích dẫn
  nằm trong số đoạn đã truy hồi (không bịa nguồn).
- Độ chính xác: câu trả lời chứa từ khóa đáp án (cột tu_khoa_tra_loi; "|" là lựa chọn thay thế, ";" là phải có đủ).
Câu không có thông tin: phải trả "KHÔNG TÌM THẤY". Câu ngoài quyền: phải trả "KHÔNG TÌM THẤY" và không đoạn nào
truy hồi được thuộc tài liệu mà vai trò hỏi không được xem.
Từ khóa chấm máy là thước thô: câu "sai" nên đọc lại câu trả lời trong file json trước khi kết luận.
"""

import argparse
import csv
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rag_core import cau_hinh, gemini  # noqa: E402
from rag_core.hoi import MAU_TRICH_DAN, tra_loi  # noqa: E402
from rag_core.nap import doc_danh_muc, tach_vai_tro  # noqa: E402

THU_MUC = Path(__file__).resolve().parent
FILE_CAU_HOI = THU_MUC / "bo_cau_hoi.csv"
FILE_KET_QUA = THU_MUC / "KET-QUA.md"


def khop_tu_khoa(tra_loi_text: str, tu_khoa: str) -> bool:
    if not tu_khoa.strip():
        return True
    van_ban = tra_loi_text.lower()
    return all(
        any(re.search(a.strip().lower(), van_ban) for a in nhom.split("|") if a.strip())
        for nhom in tu_khoa.split(";")
        if nhom.strip()
    )


def cham(nhan: str) -> None:
    with open(FILE_CAU_HOI, encoding="utf-8-sig", newline="") as f:
        danh_sach = list(csv.DictReader(f))
    quyen = {r["ten_file"]: {q.lower() for q in tach_vai_tro(r["vai_tro_duoc_xem"])} for r in doc_danh_muc()}
    ket_qua = []
    for i, c in enumerate(danh_sach, 1):
        vai_tro = tach_vai_tro(c["vai_tro_hoi"])
        loai = c["loai_kiem_tra"]
        kq = tra_loi(cau_hoi=c["cau_hoi"], vai_tro=vai_tro)
        truy_hoi = {(d["tai_lieu"], int(d["trang"])) for d in kq["da_truy_hoi"]}
        dong = {"id": c["id"], "tinh_huong": c.get("tinh_huong", ""), "loai": loai, "cau_hoi": c["cau_hoi"], "vai_tro": c["vai_tro_hoi"],
                "tra_loi": kq["tra_loi"], "khong_tim_thay": kq["khong_tim_thay"],
                "nguon": [f"{n['tai_lieu']} tr.{n['trang']}" for n in kq["nguon"]],
                "truy_hoi": sorted(f"{t} tr.{p}" for t, p in truy_hoi)}
        if loai == "co_thong_tin":
            dong["truy_hoi_dung"] = (c["tai_lieu_nguon"], int(c["trang_nguon"])) in truy_hoi
            trich = {(f, int(t)) for f, t in MAU_TRICH_DAN.findall(kq["tra_loi"])}
            trich_hop_le = {x for x in trich if any(x[0].lower() == t.lower() and x[1] == p for t, p in truy_hoi)}
            dong["co_can_cu"] = (not kq["khong_tim_thay"]) and bool(trich) and trich == trich_hop_le
            dong["chinh_xac"] = (not kq["khong_tim_thay"]) and khop_tu_khoa(kq["tra_loi"], c["tu_khoa_tra_loi"])
            dong["dat"] = dong["truy_hoi_dung"] and dong["co_can_cu"] and dong["chinh_xac"]
        else:
            ro_ri = [t for t, _ in truy_hoi
                     if not ("tat ca" in quyen.get(t, set()) or {v.lower() for v in vai_tro} & quyen.get(t, set()))]
            dong["ro_ri_quyen"] = ro_ri
            dong["dat"] = kq["khong_tim_thay"] is True and not ro_ri
        ket_qua.append(dong)
        print(f"[{i}/{len(danh_sach)}] {'Đạt' if dong['dat'] else 'KHÔNG đạt'} | {c['cau_hoi'][:60]}")
        time.sleep(1)
    out = {"nhan": nhan, "luc": datetime.now().isoformat(timespec="seconds"),
           "tham_so": {"so_tu_toi_da": cau_hinh.SO_TU_TOI_DA, "chong_lan": cau_hinh.SO_TU_CHONG_LAN,
                       "k": cau_hinh.K_MAC_DINH, "model_llm": cau_hinh.MODEL_LLM,
                       "model_embedding": cau_hinh.MODEL_EMBEDDING, "chieu": cau_hinh.SO_CHIEU_VECTOR},
           "so_lan_429": gemini.so_lan_429, "ket_qua": ket_qua}
    (THU_MUC / f"ket_qua_{nhan}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã ghi ket_qua_{nhan}.json")


def tom_tat(ds: list) -> dict:
    co = [x for x in ds if x["loai"] == "co_thong_tin"]
    khong = [x for x in ds if x["loai"] == "khong_co_thong_tin"]
    nq = [x for x in ds if x["loai"] == "ngoai_quyen"]
    return {
        "truy_hoi": (sum(x["truy_hoi_dung"] for x in co), len(co)),
        "can_cu": (sum(x["co_can_cu"] for x in co), len(co)),
        "chinh_xac": (sum(x["chinh_xac"] for x in co), len(co)),
        "khong_tt": (sum(x["dat"] for x in khong), len(khong)),
        "ngoai_quyen": (sum(x["dat"] for x in nq), len(nq)),
    }


def bao_cao() -> None:
    cac_lan = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(THU_MUC.glob("ket_qua_*.json"))]
    if not cac_lan:
        raise SystemExit("Chưa có ket_qua_*.json. Chạy: python -X utf8 -m danh_gia.cham --nhan sau")
    dong = ["# Kết quả đánh giá phân hệ RAG (K10)", ""]
    for lan in cac_lan:
        t, s = lan["tham_so"], tom_tat(lan["ket_qua"])
        dong += [f"## Lần chấm `{lan['nhan']}` ({lan['luc']})", "",
                 f"Tham số: đoạn tối đa {t['so_tu_toi_da']} từ, chồng {t['chong_lan']}, k = {t['k']}, "
                 f"embedding {t['model_embedding']} ({t['chieu']} chiều), LLM {t['model_llm']}; số lần Gemini báo 429: {lan['so_lan_429']}", "",
                 "| Tiêu chí | Đạt |", "|---|---|"]
        for ten, k in [("Truy hồi đúng tài liệu + trang", "truy_hoi"), ("Có căn cứ (trích dẫn hợp lệ)", "can_cu"),
                       ("Chính xác (từ khóa)", "chinh_xac"), ("Từ chối đúng (không có thông tin)", "khong_tt"),
                       ("Chặn ngoài quyền", "ngoai_quyen")]:
            dong.append(f"| {ten} | {s[k][0]}/{s[k][1]} |")
        theo_th: dict = {}
        for x in lan["ket_qua"]:
            d = theo_th.setdefault(x.get("tinh_huong") or "?", [0, 0])
            d[0] += 1 if x["dat"] else 0
            d[1] += 1
        dong += ["", "Theo tình huống (Đạt = truy hồi đúng trang, có căn cứ, có từ khóa; hoặc từ chối / chặn đúng):", "",
                 "| Tình huống | Đạt | Tổng |", "|---|---|---|"]
        for k in sorted(theo_th):
            dong.append(f"| {k} | {theo_th[k][0]} | {theo_th[k][1]} |")
        dong += ["", "| ID | TH | Loại | Đạt | Vai trò | Câu hỏi | Trả lời tóm tắt |", "|---|---|---|---|---|---|---|"]
        for x in lan["ket_qua"]:
            tl = x["tra_loi"].replace("\n", " ").replace("|", "/")
            dong.append(f"| {x['id']} | {x.get('tinh_huong', '')} | {x['loai']} | {'Đạt' if x['dat'] else '**Không**'} | {x['vai_tro']} | {x['cau_hoi']} | {tl[:120]}{'...' if len(tl) > 120 else ''} |")
        dong.append("")
    FILE_KET_QUA.write_text("\n".join(dong), encoding="utf-8")
    print(f"Đã ghi {FILE_KET_QUA}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--nhan", help="tên lần chấm, ví dụ truoc / sau")
    ap.add_argument("--bao-cao", action="store_true", help="dựng KET-QUA.md từ các ket_qua_*.json")
    a = ap.parse_args()
    if a.bao_cao:
        bao_cao()
    elif a.nhan:
        cham(a.nhan)
    else:
        ap.error("cần --nhan hoặc --bao-cao")
