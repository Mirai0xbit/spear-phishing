# config.py
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()

CONFIG = {
    # ---- SMTP ----
    "smtp_host": os.getenv("SMTP_HOST", "smtp.gmail.com"),
    "smtp_port": int(os.getenv("SMTP_PORT", 587)),
    "smtp_user": os.getenv("SMTP_USER", "your_sender@gmail.com"),
    "smtp_pass": os.getenv("SMTP_PASS", "your_16_char_app_password"),
    "from_name": os.getenv("FROM_NAME", "TikTok Verification Team"),
    "from_addr": os.getenv("FROM_ADDR", "no-reply@tiktok-verify.example"),

    # ---- Public URL (ngrok/domain/vps) ----
    "public_url": os.getenv("PUBLIC_URL", "http://127.0.0.1:8080"),

    # ---- Flask bind ----
    "listen_host": os.getenv("HOST", "0.0.0.0"),
    "listen_port": int(os.getenv("PORT", 8080)),

    # ---- Paths ----
    "avatar_dir": str(BASE_DIR / "static/avatars"),
    "page_dir":   str(BASE_DIR / "static/pages"),
    "qr_dir":     str(BASE_DIR / "static/qr"),
    "db_file":    str(BASE_DIR / "logs/captures.db"),

    # ---- Security / detections ----
    "honeypot_field": "website",          # hidden input name (bots fill it)
    "require_referer": False,              # True = reject direct hits
    "blocked_uas": ["curl/", "python-requests", "bot"],

    # ---- OTP behaviour ----
    "otp_timeout_seconds": 300,
}
