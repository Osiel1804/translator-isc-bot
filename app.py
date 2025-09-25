import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import requests, certifi

load_dotenv(".env")

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
SECRET = os.getenv("WEBHOOK_SECRET", "mi_super_secreto_123")
TG = f"https://api.telegram.org/bot{TOKEN}"

app = FastAPI(title="Bot Telegram – Webhook")

def tg_send(chat_id: int, text: str):
    requests.post(f"{TG}/sendMessage",
                  json={"chat_id": chat_id, "text": text},
                  timeout=30, verify=certifi.where())

@app.get("/")
def root():
    return {"ok": True, "svc": "webhook"}

@app.post("/webhook/{secret}")
def webhook(secret: str, req: Request):
    if secret != SECRET:
        raise HTTPException(401, "No autorizado")

    data = req.json() if hasattr(req, "json") else {}
    if callable(data):  # FastAPI async parsing
        data = req.scope.get("_body") or {}
    try:
        data = req._json  # si FastAPI lo parseó antes
    except Exception:
        data = data

    body = data if isinstance(data, dict) else {}
    msg = body.get("message") or {}
    chat_id = msg.get("chat", {}).get("id")
    text = (msg.get("text") or "").strip()

    if not chat_id:
        return JSONResponse({"ok": True})

    if text.lower() in ("/start", "hola", "ayuda"):
        tg_send(chat_id, "¡Hola! Estoy vivo. Escríbeme y te respondo con eco.")
    else:
        tg_send(chat_id, f"Eco: {text}")

    return JSONResponse({"ok": True})
