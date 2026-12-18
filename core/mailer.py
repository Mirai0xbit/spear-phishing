# core/mailer.py
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from config import CONFIG

def send_phish(target_email: str, username: str, display_name: str, page_url: str) -> None:
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"{display_name}, your TikTok Verified Badge is ready ✅"
    msg["From"] = formataddr((CONFIG["from_name"], CONFIG["from_addr"]))
    msg["To"] = target_email

    plain = (f"Congratulations @{username}!\n"
             f"You have been selected for the TikTok Verified Badge Program.\n"
             f"Activate here: {page_url}\n")

    html = f"""
    <html><body style="font-family:Arial,sans-serif;max-width:520px;margin:auto">
      <h2 style="color:#fe2c55">Congratulations {display_name}!</h2>
      <p>You've been selected for the <b>TikTok Verified Badge Program</b>.</p>
      <p style="text-align:center;margin:28px 0">
        <a href="{page_url}"
           style="background:#fe2c55;color:#fff;padding:14px 28px;border-radius:8px;
                  text-decoration:none;font-weight:bold;display:inline-block">
           Activate Verified Badge</a>
      </p>
      <p style="color:#666;font-size:12px">Link expires in 24 hours.</p>
    </body></html>
    """
    msg.attach(MIMEText(plain, "plain"))
    msg.attach(MIMEText(html, "html"))

    if CONFIG["smtp_port"] == 465:
        server = smtplib.SMTP_SSL(CONFIG["smtp_host"], CONFIG["smtp_port"], timeout=25)
    else:
        server = smtplib.SMTP(CONFIG["smtp_host"], CONFIG["smtp_port"], timeout=25)
        server.starttls()

    server.login(CONFIG["smtp_user"], CONFIG["smtp_pass"])
    server.sendmail(CONFIG["from_addr"], [target_email], msg.as_string())
    server.quit()
    print(f"[✓] Email → {target_email}")
