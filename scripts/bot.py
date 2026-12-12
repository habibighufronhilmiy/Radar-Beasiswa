"""Bot Telegram untuk Beasiswa Radar (tanpa dependency selain requests).

Jalankan:
    python scripts/bot.py

Butuh di .env:
    TELEGRAM_BOT_TOKEN=...
    LANGFLOW_URL=http://127.0.0.1:7860
    LANGFLOW_API_KEY=...
    LANGFLOW_FLOW_ID=...
"""

import os
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 4000  # Telegram membatasi 4096 karakter per pesan


def env(name: str, default: str = "") -> str:
    value = os.getenv(name)
    if value:
        return value
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            if key.strip() == name:
                return val.strip()
    return default


TG = env("TELEGRAM_BOT_TOKEN")
LF_URL = env("LANGFLOW_URL", "http://127.0.0.1:7860").rstrip("/")
LF_KEY = env("LANGFLOW_API_KEY")
LF_FLOW = env("LANGFLOW_FLOW_ID")
API = f"https://api.telegram.org/bot{TG}"

HELP = (
    "Beasiswa Radar\n\n"
    "Kirim profilmu, contoh:\n"
    "IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0\n\n"
    "Atau tanya detail: \"Deadline Beasiswa LPDP?\"\n\n"
    "Perintah: /start /bantuan"
)

COOLDOWN = 3.0
_last_seen = {}


def ask_langflow(text: str) -> str:
    try:
        r = requests.post(
            f"{LF_URL}/api/v1/run/{LF_FLOW}",
            json={"input_value": text, "input_type": "chat", "output_type": "chat"},
            headers={"x-api-key": LF_KEY},
            timeout=120,
        )
        if r.status_code != 200:
            return "Maaf, layanan sedang sibuk. Coba lagi sebentar."
        return extract_text(r.json()) or "Tidak ada jawaban."
    except requests.RequestException:
        return "Layanan tidak dapat dihubungi. Coba lagi nanti."


def extract_text(payload) -> str:
    found = []

    def walk(node):
        if isinstance(node, dict):
            msg = node.get("message")
            if isinstance(msg, dict) and msg.get("text"):
                found.append(msg["text"])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(payload)
    return found[0] if found else ""


def send(chat_id: int, text: str) -> None:
    for i in range(0, len(text), LIMIT):
        requests.post(
            f"{API}/sendMessage",
            json={"chat_id": chat_id, "text": text[i:i + LIMIT]},
            timeout=30,
        )
        time.sleep(0.3)


def main() -> None:
    if not (TG and LF_KEY and LF_FLOW):
        raise SystemExit("TELEGRAM_BOT_TOKEN, LANGFLOW_API_KEY, LANGFLOW_FLOW_ID wajib diisi di .env")

    me = requests.get(f"{API}/getMe", timeout=20).json()
    if not me.get("ok"):
        raise SystemExit(f"Token Telegram tidak valid: {me}")
    print(f"Bot aktif: @{me['result']['username']}")

    offset = 0
    while True:
        try:
            upd = requests.get(f"{API}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=40).json()
        except requests.RequestException:
            time.sleep(5)
            continue
        for item in upd.get("result", []):
            offset = item["update_id"] + 1
            msg = item.get("message") or {}
            chat_id = (msg.get("chat") or {}).get("id")
            if not chat_id:
                continue
            text = (msg.get("text") or "").strip()
            if not text:
                send(chat_id, "Kirim pesan teks ya. Contoh: IPK 3.40, semester 4, IELTS 6.0")
                continue
            if text.startswith("/start") or text.startswith("/bantuan"):
                send(chat_id, HELP)
                continue
            now = time.time()
            if now - _last_seen.get(chat_id, 0) < COOLDOWN:
                send(chat_id, "Sabar sedikit, tunggu 3 detik ya.")
                continue
            _last_seen[chat_id] = now
            send(chat_id, ask_langflow(text))


if __name__ == "__main__":
    main()
