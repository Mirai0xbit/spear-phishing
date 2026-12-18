# core/qr_gen.py
import os, qrcode
from qrcode.constants import ERROR_CORRECT_H
from core.utils import slugify
from config import CONFIG

def generate_qr(url: str, label: str) -> str:
    os.makedirs(CONFIG["qr_dir"], exist_ok=True)
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,   # 30% recovery — great for print
        box_size=12,
        border=2,
    )
    qr.add_data(url); qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    out = os.path.join(CONFIG["qr_dir"], f"{slugify(label)}.png")
    img.save(out)
    print(f"[+] QR  → {out}  →  {url}")
    return out

def qr_ascii(url: str) -> None:
    qr = qrcode.QRCode(border=1)
    qr.add_data(url); qr.make(fit=True)
    qr.print_ascii(invert=True)
