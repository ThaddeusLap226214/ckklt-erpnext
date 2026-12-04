"""Lớp gọi REST API của ERPNext, dùng thư viện chuẩn nên không phải cài thêm gì.

Đăng nhập một lần bằng Administrator, giữ cookie phiên, rồi tạo / đọc tài liệu (document).
Tất cả hàm đều in ra việc mình làm để người dùng theo dõi được luồng.
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar

# Console Windows mặc định dùng bảng mã cp1252, không in được tiếng Việt
for _luong in (sys.stdout, sys.stderr):
    try:
        _luong.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass


class LoiERP(Exception):
    pass


class ERPNext:
    def __init__(self, url=None, user="Administrator", password=None):
        # Địa chỉ và mật khẩu lấy từ biến môi trường (setup.ps1 đặt từ dev/.env); không ghi mật khẩu vào mã
        url = url or os.environ.get("ERP_URL", "http://localhost:8100")
        password = password or os.environ.get("ERP_PASSWORD")
        if not password:
            raise SystemExit("Thiếu biến môi trường ERP_PASSWORD (mật khẩu Administrator, lấy từ dev/.env)")
        self.url = url.rstrip("/")
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(CookieJar())
        )
        self._dang_nhap(user, password)

    # --- hạ tầng -------------------------------------------------------
    def _goi(self, method, duong_dan, du_lieu=None):
        url = f"{self.url}{duong_dan}"
        body = json.dumps(du_lieu).encode() if du_lieu is not None else None
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/json")
        try:
            with self.opener.open(req, timeout=120) as r:
                return json.loads(r.read().decode() or "{}")
        except urllib.error.HTTPError as e:
            noi_dung = e.read().decode(errors="replace")
            raise LoiERP(f"{method} {duong_dan} -> HTTP {e.code}\n{noi_dung[:800]}") from None

    def _dang_nhap(self, user, password):
        self._goi("POST", "/api/method/login", {"usr": user, "pwd": password})
        print(f"[API] Đăng nhập {user} thành công")

    # --- thao tác tài liệu ---------------------------------------------
    def co_ton_tai(self, doctype, ten):
        dt = urllib.parse.quote(doctype)
        try:
            self._goi("GET", f"/api/resource/{dt}/{urllib.parse.quote(str(ten))}")
            return True
        except LoiERP as e:
            if "404" in str(e) or "DoesNotExist" in str(e):
                return False
            raise

    def tao(self, doctype, du_lieu, khoa=None):
        """Tạo tài liệu; nếu đã có thì bỏ qua. `khoa` là tên tài liệu để kiểm tra trùng."""
        ten = khoa or du_lieu.get("name") or du_lieu.get(_truong_ten(doctype), "")
        if ten and self.co_ton_tai(doctype, ten):
            print(f"[API] {doctype} '{ten}' đã có, bỏ qua")
            return ten
        kq = self._goi("POST", f"/api/resource/{urllib.parse.quote(doctype)}", du_lieu)
        ten_moi = kq["data"]["name"]
        print(f"[API] Tạo {doctype}: {ten_moi}")
        return ten_moi

    def cap_nhat(self, doctype, ten, du_lieu):
        dt = urllib.parse.quote(doctype)
        print(f"[API] Cập nhật {doctype} {ten}: {', '.join(du_lieu)}")
        return self._goi("PUT", f"/api/resource/{dt}/{urllib.parse.quote(str(ten))}", du_lieu)

    def lay(self, doctype, ten):
        dt = urllib.parse.quote(doctype)
        return self._goi("GET", f"/api/resource/{dt}/{urllib.parse.quote(str(ten))}")["data"]

    def danh_sach(self, doctype, loc=None, truong=None, gioi_han=100):
        tham_so = {"limit_page_length": gioi_han}
        if loc:
            tham_so["filters"] = json.dumps(loc)
        if truong:
            tham_so["fields"] = json.dumps(truong)
        q = urllib.parse.urlencode(tham_so)
        dt = urllib.parse.quote(doctype)
        return self._goi("GET", f"/api/resource/{dt}?{q}")["data"]

    def xac_nhan(self, doctype, ten):
        """Xác nhận (submit) chứng từ: docstatus 0 (nháp) -> 1 (đã xác nhận)."""
        dt = urllib.parse.quote(doctype)
        self._goi("PUT", f"/api/resource/{dt}/{urllib.parse.quote(str(ten))}", {"docstatus": 1})
        print(f"[API] Xác nhận {doctype}: {ten}")

    def goi_ham(self, ten_ham, tham_so=None):
        """Gọi một hàm Python được đánh dấu cho phép gọi từ ngoài (whitelisted)."""
        return self._goi("POST", f"/api/method/{ten_ham}", tham_so or {})

    def phien_ban(self):
        return self._goi("GET", "/api/method/frappe.utils.change_log.get_versions")["message"]


def _truong_ten(doctype):
    return {"Item": "item_code", "Warehouse": "warehouse_name", "UOM": "uom_name"}.get(
        doctype, "name"
    )
