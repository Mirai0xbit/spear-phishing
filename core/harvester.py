# core/harvester.py
import os, re, requests
from core.utils import slugify
from config import CONFIG

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
      "AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/122.0.0.0 Safari/537.36")

def _oembed(username: str) -> dict:
    url = f"https://www.tiktok.com/oembed?url=https://www.tiktok.com/@{username}"
    r = requests.get(url, headers={"User-Agent": UA}, timeout=20)
    r.raise_for_status()
    d = r.json()
    return {
        "username": username,
        "display_name": d.get("author_name", username),
        "avatar_url": d.get("thumbnail_url", ""),
    }

def _html_fallback(username: str) -> dict:
    """Fallback: scrape og:image + <title> from the profile page."""
    url = f"https://www.tiktok.com/@{username}"
    r = requests.get(url, headers={"User-Agent": UA}, timeout=20)
    r.raise_for_status()
    html = r.text
    avatar = re.search(r'property="og:image"\s+content="([^"]+)"', html)
    name   = re.search(r"<title>([^<]+)", html)
    return {
        "username": username,
        "display_name": name.group(1).split("|")[0].strip() if name else username,
        "avatar_url": avatar.group(1) if avatar else "",
    }

def fetch_profile(username: str) -> dict:
    try:
        return _oembed(username)
    except Exception as e:
        print(f"[!] oEmbed failed ({e}) — trying HTML fallback")
        return _html_fallback(username)

def download_avatar(username: str) -> str:
    os.makedirs(CONFIG["avatar_dir"], exist_ok=True)
    info = fetch_profile(username)
    src = info["avatar_url"]
    if not src:
        raise RuntimeError(f"No avatar URL for @{username}")

    img = requests.get(src, headers={"User-Agent": UA}, timeout=25)
    img.raise_for_status()
    ctype = img.headers.get("Content-Type", "").lower()
    ext = ".png" if "png" in ctype else ".jpg"
    path = os.path.join(CONFIG["avatar_dir"], f"{slugify(username)}{ext}")
    with open(path, "wb") as f:
        f.write(img.content)
    print(f"[+] Avatar → {path} ({len(img.content)//1024} KB)")
    return path
