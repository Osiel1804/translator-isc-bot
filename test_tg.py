import os
from dotenv import load_dotenv
import requests, certifi

load_dotenv(".env")
TOKEN = (os.getenv("TELEGRAM_BOT_TOKEN") or "").strip()
if not TOKEN:
    raise SystemExit("Falta TELEGRAM_BOT_TOKEN en .env")

url = f"https://api.telegram.org/bot{TOKEN}/getMe"
# verify apunta al bundle de certifi, que python-certifi-win32 enlaza al almacén de Windows
r = requests.get(url, timeout=60, verify=certifi.where())
print("HTTP:", r.status_code)
print(r.text)
r.raise_for_status()
