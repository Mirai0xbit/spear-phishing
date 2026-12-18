# core/page_builder.py
import os
from core.harvester import download_avatar, fetch_profile
from core.utils import slugify
from config import CONFIG

TPL_PATH = os.path.join("templates", "phishing.html")

def build_page(username: str) -> str:
    info = fetch_profile(username)
    avatar_path = download_avatar(username)
    avatar_url = "/" + avatar_path.replace("\\", "/")

    tpl = open(TPL_PATH, encoding="utf-8").read()
    html = (tpl
            .replace("{AVATAR}", avatar_url)
            .replace("{USERNAME}", username)
            .replace("{DISPLAY_NAME}", info["display_name"]))

    os.makedirs(CONFIG["page_dir"], exist_ok=True)
    slug = slugify(username)
    out = os.path.join(CONFIG["page_dir"], f"{slug}.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[+] Page → {out}")
    return out
