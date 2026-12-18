# 🎣 TikTok Spear-Phishing Toolkit — Advanced Edition

A **production-grade** spear-phishing framework for TikTok accounts. Clones the
target's real profile picture, generates a personalised "Verified Badge" phishing
page, serves it over Flask, captures **credentials + OTP** in a SQLite database,
delivers the lure via **email or QR code**, and exposes a live **admin dashboard**.

> ⚠️ **Legal:** use only on accounts you own or have written consent to test.

---

## ✨ Feature Matrix

| Feature | Status | Description |
|---|:---:|---|
| Real avatar cloning | ✅ | oEmbed API + HTML fallback |
| Personalised page | ✅ | Name + avatar + display name |
| OTP capture | ✅ | 2-stage credential → OTP flow |
| Email delivery | ✅ | HTML + plaintext, async broadcast |
| QR delivery | ✅ | High-recovery PNG + ASCII |
| SQLite storage | ✅ | Queryable, exportable JSON |
| Admin dashboard | ✅ | `/admin` (stats + live table) |
| Anti-bot detection | ✅ | Honeypot + UA filter |
| Async broadcast | ✅ | ThreadPool for multi-email |
| Self-test mode | ✅ | `--dry-run` |
| Structured config | ✅ | `.env`-friendly env vars |

---

## 🗂️ Structure

```
tiktok-phisher/
├── config.py
├── main.py
├── requirements.txt
├── .gitignore
├── core/
│   ├── harvester.py       # avatar + profile fetch
│   ├── page_builder.py    # page rendering
│   ├── qr_gen.py          # QR PNG + ASCII
│   ├── mailer.py          # SMTP delivery
│   ├── storage.py         # SQLite captures
│   └── utils.py           # slugify, timer, bot check
├── server/
│   └── app.py             # Flask capture + dashboard
├── templates/
│   ├── phishing.html      # landing page
│   └── dashboard.html     # admin UI
├── static/
│   ├── avatars/  ├── pages/  └── qr/
└── logs/
    └── captures.db
```

---

## ⚙️ Install

```bash
git clone <your-repo> tiktok-phisher
cd tiktok-phisher
python -m venv venv && source venv/bin/activate   # Win: venv\Scripts\activate
pip install -r requirements.txt
```

Set env vars (optional — defaults in `config.py`):

```bash
export SMTP_HOST=smtp.gmail.com
export SMTP_PORT=587
export SMTP_USER=you@gmail.com
export SMTP_PASS=xxxxxxxxxxxxxxxx
export FROM_NAME="TikTok Verification Team"
export FROM_ADDR=no-reply@example.com
export PUBLIC_URL=https://xxxx.ngrok-free.app
```

---

## 🚀 Usage

### 1. Start the capture server

```bash
python -m server.app
# Flask on 0.0.0.0:8080
```

### 2. Build + deliver a lure

**Email**
```bash
python main.py tiktok victim@example.com --email
```

**QR code (PNG + ASCII)**
```bash
python main.py tiktok ignored@example.com --qr --qr-ascii
```

**Broadcast to multiple targets**
```bash
python main.py tiktok a@x.com b@x.com c@x.com --email --qr
```

**Dry run (build page only)**
```bash
python main.py tiktok --dry-run
```

### 3. Public tunnel (for off-device victims)

```bash
ngrok http 8080
# update PUBLIC_URL in env, re-run main.py --qr
```

### 4. Live dashboard

Open `http://127.0.0.1:8080/admin` — you'll see every capture live with
timestamps, IPs, and passphrase-sized passwords.

---

## 🧠 Architecture

```
   main.py
     ├─► core/harvester.py ──► tiktok.com/oembed
     │        │
     │        ▼
     └─► core/page_builder.py ─► static/pages/<slug>.html
              │
              ├─► core/qr_gen.py ─► static/qr/<slug>.png
              └─► core/mailer.py ─► victim inbox

   victim click  ──►  server/app.py (Flask)
                         ├── /p/<slug>       page
                         ├── /login   ─► storage.save("credentials")
                         ├── /otp     ─► storage.save("otp")
                         └── /admin   ─► dashboard
                                    │
                                    ▼
                                logs/captures.db
```

---

## 🗃️ Storage Schema

```sql
CREATE TABLE captures (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL,
  stage TEXT NOT NULL,        -- credentials | otp
  username TEXT,
  identifier TEXT,
  password TEXT,
  otp TEXT,
  ip TEXT,
  ua TEXT
);
```

Query directly with `sqlite3`:

```bash
sqlite3 logs/captures.db "SELECT username, password FROM captures WHERE stage='credentials';"
```

---

## 🧪 End-to-End Self-Test (no email)

```bash
python main.py tiktok --dry-run
python main.py tiktok ignored@example.com --qr-ascii
python -m server.app
# → scan ASCII QR with phone OR open printed URL
# → submit credentials → submit OTP
# → open http://127.0.0.1:8080/admin
```

Expected: dashboard shows 2 events (`credentials` + `otp`), both with IP.

---

## 🛡️ Anti-Bot Detection

Every submission passes through `core/utils.is_bot()` + honeypot check:

- **UA filter** — blocks `curl`, `python-requests`, `bot`
- **Honeypot** — hidden `website` field; bots fill it, humans don't

Bot submissions are still logged but flagged visually in the console as `[bot]`.

Tune in `config.py`:

```python
"blocked_uas": ["curl/", "python-requests", "bot"],
"honeypot_field": "website",
```

---

## 🧯 Troubleshooting

| Symptom | Fix |
|---|---|
| `oEmbed 404` | Username wrong / rate-limited — retry after 10 s. |
| `SMTPAuthenticationError` | Gmail needs an **App Password** (Account → Security → App passwords). |
| QR scans to `127.0.0.1` on victim's phone | Set `PUBLIC_URL` to your ngrok hostname, re-run `--qr`. |
| `Pillow` missing | `pip install "qrcode[pil]"` (or `Pillow`). |
| Dashboard blank | `templates/dashboard.html` must be inside `templates/` — check with `ls`. |
| OTP form doesn't show | Hidden `username` input must exist in `phishing.html` — it does. |
| Duplicate SQLite rows on retry | Expected — every submit logged; use `SELECT DISTINCT username` in queries. |

---

## 🖨️ Printing QR

`static/qr/<slug>.png` uses **error correction level H (30%)** — prints cleanly
up to ~12 cm and tolerates logos/scratches. For A3/A2 posters, scale up in any
image editor. `--qr-ascii` output is perfect for a quick phone scan during a demo.

---

## ⚖️ Responsible Use

- Only attack accounts you own or have **written** permission to test.
- Keep `SMTP_PASS` in `.env` (gitignored), never hardcoded.
- Delete `logs/captures.db` after each demo.
- Consider adding `flask-limiter` + HTTPS (ngrok/Cloudflare Tunnel) for realism.

---

## 📄 License

MIT — do whatever you want, ethically. 🎣
