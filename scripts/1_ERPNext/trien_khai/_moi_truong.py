"""Nạp mật khẩu từ dev/.env vào biến môi trường (không in ra, không ghi vào repo)."""

import os
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def nap_env():
    env = {}
    f = GOC / "dev" / ".env"
    if f.exists():
        for dong in f.read_text(encoding="utf-8").splitlines():
            if "=" in dong and not dong.lstrip().startswith("#"):
                k, v = dong.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    if not os.environ.get("ERP_PASSWORD") and env.get("ADMIN_PASSWORD"):
        os.environ["ERP_PASSWORD"] = env["ADMIN_PASSWORD"]
    if not os.environ.get("CKKLT_USER_PASSWORD") and env.get("USER_MAU_PASSWORD"):
        os.environ["CKKLT_USER_PASSWORD"] = env["USER_MAU_PASSWORD"]
    os.environ.setdefault("ERP_URL", "http://localhost:8100")
