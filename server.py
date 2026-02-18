from flask import Flask
import time
import requests
import threading
import os

# ---------- Читаємо змінні середовища ----------
BOT_TOKEN =  os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
PING_TIMEOUT = int(os.environ.get("PING_TIMEOUT", 120))
# -----------------------------------

last_ping = time.time()
state = "UP"
app = Flask(__name__)

def send(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": text})

@app.route("/ping")
def ping():
    global last_ping, state
    last_ping = time.time()
    if state == "DOWN":
        state = "UP"
        send("⚡ Світло ЗʼЯВИЛОСЬ ✅")
    return "ok"

def watchdog():
    global state
    while True:
        if state == "UP" and time.time() - last_ping > PING_TIMEOUT:
            state = "DOWN"
            send("⚡ Світла НЕМА ❌")
        time.sleep(5)

threading.Thread(target=watchdog, daemon=True).start()
app.run(host="0.0.0.0", port=8000)