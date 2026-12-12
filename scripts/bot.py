"""Bot Telegram Beasiswa Radar.

Fitur: pencocokan profil, tanya detail, gap, perbandingan, kalender, simulasi,
dan pengingat deadline (/ingatkan).

Jalankan:
    python scripts/bot.py
"""

import csv
import json
import os
import time
from datetime import date, datetime
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 4000
REMINDERS = ROOT / "reminders.json"
COOLDOWN = 3.0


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

START = (
    "Beasiswa Radar siap membantu.\n\n"
    "Kirim profilmu untuk mendapat rekomendasi, contoh:\n"
    "IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0\n\n"
    "Ketik /bantuan untuk melihat semua perintah."
)

HELP = (
    "Beasiswa Radar\n\n"
    "Kirim profilmu untuk mendapat rekomendasi, contoh:\n"
    "IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0\n\n"
    "DAFTAR PERINTAH\n"
    "/start - mulai bot, tampilkan panduan ini\n"
    "/bantuan - penjelasan semua perintah\n"
    "/ingatkan <nama> - pengingat otomatis H-7 dan H-1 sebelum deadline\n"
    "   contoh: /ingatkan LPDP\n"
    "/daftar - lihat semua pengingat aktif beserta sisa hari\n"
    "/batal <nama> - hapus pengingat\n"
    "   contoh: /batal LPDP\n\n"
    "Tanpa perintah juga bisa, misalnya:\n"
    "• \"Apa yang kurang untuk LPDP?\"\n"
    "• \"Bandingkan LPDP vs Djarum\"\n"
    "• \"Deadline terdekat?\"\n"
    "• \"Kalau IPK saya 3.6, gimana?\""
)

COMMANDS = [
    {"command": "start", "description": "Mulai bot dan tampilkan panduan"},
    {"command": "bantuan", "description": "Penjelasan semua perintah"},
    {"command": "ingatkan", "description": "Pengingat H-7 dan H-1 (contoh: /ingatkan LPDP)"},
    {"command": "daftar", "description": "Lihat pengingat aktif"},
    {"command": "batal", "description": "Hapus pengingat (contoh: /batal LPDP)"},
]

KNOWN = {c["command"] for c in COMMANDS}


def register_commands() -> None:
    try:
        requests.post(f"{API}/setMyCommands", json={"commands": COMMANDS}, timeout=20)
    except requests.RequestException as exc:
        print(f"setMyCommands gagal: {exc}")

_last_seen = {}


def load_scholarships() -> dict:
    path = ROOT / "data" / "beasiswa.csv"
    result = {}
    if not path.exists():
        return result
    with path.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            result[row["nama"].lower()] = row
    return result


SCHOLARSHIPS = load_scholarships()


def resolve(name: str):
    low = name.strip().lower()
    if low in SCHOLARSHIPS:
        return SCHOLARSHIPS[low]
    for key, row in SCHOLARSHIPS.items():
        if low and (low in key or key.split()[1:2] and low in " ".join(key.split()[1:])):
            return row
    return None


def load_reminders() -> dict:
    if REMINDERS.exists():
        try:
            return json.loads(REMINDERS.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_reminders(data: dict) -> None:
    REMINDERS.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def add_reminder(chat_id: int, row: dict) -> str:
    data = load_reminders()
    items = data.setdefault(str(chat_id), [])
    if any(i["nama"] == row["nama"] for i in items):
        return f"Pengingat untuk {row['nama']} sudah aktif."
    if len(items) >= 5:
        return "Maksimal 5 pengingat aktif. Hapus dulu dengan /batal <nama>."
    items.append({"nama": row["nama"], "deadline": row["deadline"], "sent": []})
    save_reminders(data)
    return f"Siap. Saya ingatkan 7 hari dan 1 hari sebelum {row['deadline']}."


def remove_reminder(chat_id: int, name: str) -> str:
    data = load_reminders()
    items = data.get(str(chat_id), [])
    keep = [i for i in items if name.lower() not in i["nama"].lower()]
    if len(keep) == len(items):
        return "Tidak ada pengingat dengan nama itu."
    data[str(chat_id)] = keep
    save_reminders(data)
    return "Pengingat dihapus."


def list_reminders(chat_id: int) -> str:
    items = load_reminders().get(str(chat_id), [])
    if not items:
        return "Belum ada pengingat. Pakai /ingatkan <nama>."
    lines = ["Pengingat aktif:"]
    for item in items:
        sisa = (date.fromisoformat(item["deadline"]) - date.today()).days
        lines.append(f"- {item['nama']} | {item['deadline']} | {sisa} hari lagi")
    return "\n".join(lines)


def check_due() -> None:
    data = load_reminders()
    changed = False
    for chat_id, items in data.items():
        for item in items:
            sisa = (date.fromisoformat(item["deadline"]) - date.today()).days
            if sisa in (7, 1) and sisa not in item.get("sent", []):
                row = SCHOLARSHIPS.get(item["nama"].lower(), {})
                text = (
                    f"Pengingat: {item['nama']} tutup {sisa} hari lagi ({item['deadline']}).\n"
                    f"Dokumen: {row.get('dokumen', '-')}\n"
                    f"Sumber: {row.get('url', '-')}"
                )
                send(int(chat_id), text)
                item.setdefault("sent", []).append(sisa)
                changed = True
    if changed:
        save_reminders(data)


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


def handle(chat_id: int, text: str) -> None:
    low = text.lower()
    if low.startswith("/start"):
        send(chat_id, START)
        return
    if low.startswith("/bantuan"):
        send(chat_id, HELP)
        return
    if low.startswith("/"):
        cmd = low.split()[0][1:].split("@")[0]
        if cmd not in KNOWN:
            send(chat_id, "Perintah tidak dikenal. Ketik /bantuan untuk daftar perintah.")
            return
    if low.startswith("/ingatkan"):
        name = text[len("/ingatkan"):].strip()
        if not name:
            send(chat_id, "Contoh: /ingatkan LPDP")
            return
        row = resolve(name)
        if not row:
            send(chat_id, f"Beasiswa '{name}' tidak ditemukan. Coba nama lain, mis. LPDP atau Djarum.")
            return
        send(chat_id, add_reminder(chat_id, row))
        return
    if low.startswith("/daftar"):
        send(chat_id, list_reminders(chat_id))
        return
    if low.startswith("/batal"):
        name = text[len("/batal"):].strip()
        send(chat_id, remove_reminder(chat_id, name) if name else "Contoh: /batal LPDP")
        return

    now = time.time()
    if now - _last_seen.get(chat_id, 0) < COOLDOWN:
        send(chat_id, "Sabar sedikit, tunggu 3 detik ya.")
        return
    _last_seen[chat_id] = now
    send(chat_id, ask_langflow(text))


def main() -> None:
    if not (TG and LF_KEY and LF_FLOW):
        raise SystemExit("TELEGRAM_BOT_TOKEN, LANGFLOW_API_KEY, LANGFLOW_FLOW_ID wajib diisi di .env")

    me = requests.get(f"{API}/getMe", timeout=20).json()
    if not me.get("ok"):
        raise SystemExit(f"Token Telegram tidak valid: {me}")
    print(f"Bot aktif: @{me['result']['username']} ({datetime.now():%H:%M:%S})")
    register_commands()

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
            handle(chat_id, text)
        try:
            check_due()
        except Exception as exc:  # pengingat tidak boleh mematikan bot
            print(f"reminder error: {exc}")


if __name__ == "__main__":
    main()
