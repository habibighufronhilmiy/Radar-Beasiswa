"""Bot Telegram Beasiswa Radar.

Fitur: rekomendasi, detail, gap, perbandingan, kalender, simulasi, pengingat
deadline, profil tersimpan, dan log error.

Jalankan:
    python scripts/bot.py
"""

import csv
import json
import os
import re
import time
from datetime import date, datetime
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 4000
REMINDERS = ROOT / "reminders.json"
PROFILES = ROOT / "profiles.json"
ERROR_LOG = ROOT / "bot-error.log"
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
LF_FALLBACK = env("LANGFLOW_FALLBACK_FLOW_ID")
LF_DISC = env("LANGFLOW_DISCOVERY_FLOW_ID")
API = f"https://api.telegram.org/bot{TG}"

START = (
    "Beasiswa Radar siap membantu.\n\n"
    "Kirim profilmu untuk mendapat rekomendasi, contoh:\n"
    "IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0\n\n"
    "Atau simpan sekali dengan /profil 3.40 4 6.0\n"
    "Ketik /bantuan untuk melihat semua perintah."
)

HELP = (
    "Beasiswa Radar\n\n"
    "DAFTAR PERINTAH\n"
    "/start - mulai bot\n"
    "/bantuan - penjelasan semua perintah\n"
    "/profil <ipk> <semester> <ielts> - simpan profil (contoh: /profil 3.40 4 6.0)\n"
    "/profil - lihat profil tersimpan\n"
    "/ingatkan <nama> - pengingat H-7 dan H-1 (contoh: /ingatkan LPDP)\n"
    "/daftar - lihat pengingat aktif\n"
    "/batal <nama> - hapus pengingat\n"
    "/batal semua - hapus semua pengingat\n"
    "/cari <kata kunci> - cari beasiswa baru dari web (contoh: /cari beasiswa informatika 2027)\n\n"
    "Tanpa perintah juga bisa:\n"
    "- \"Apa yang kurang untuk LPDP?\"\n"
    "- \"Bandingkan LPDP vs Djarum\"\n"
    "- \"Deadline terdekat?\"\n"
    "- \"Kalau IPK saya 3.6, gimana?\"\n"
    "- \"IELTS itu apa?\""
)

COMMANDS = [
    {"command": "start", "description": "Mulai bot"},
    {"command": "bantuan", "description": "Penjelasan semua perintah"},
    {"command": "profil", "description": "Simpan/lihat profil (contoh: /profil 3.40 4 6.0)"},
    {"command": "ingatkan", "description": "Pengingat H-7 dan H-1 (contoh: /ingatkan LPDP)"},
    {"command": "daftar", "description": "Lihat pengingat aktif"},
    {"command": "batal", "description": "Hapus pengingat (contoh: /batal LPDP)"},
    {"command": "cari", "description": "Cari beasiswa baru di web (contoh: /cari beasiswa informatika 2027)"},
]

KNOWN = {c["command"] for c in COMMANDS}
_last_seen = {}


def log_error(message: str) -> None:
    try:
        with ERROR_LOG.open("a", encoding="utf-8") as fh:
            fh.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}\n")
    except OSError:
        pass


def load_json(path: Path) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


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
    if not low:
        return None
    if low in SCHOLARSHIPS:
        return SCHOLARSHIPS[low]
    for key, row in SCHOLARSHIPS.items():
        if low in key:
            return row
    return None


def add_reminder(chat_id: int, row: dict) -> str:
    data = load_json(REMINDERS)
    items = data.setdefault(str(chat_id), [])
    if any(i["nama"] == row["nama"] for i in items):
        return f"Pengingat untuk {row['nama']} sudah aktif."
    if len(items) >= 5:
        return "Maksimal 5 pengingat aktif. Hapus dulu dengan /batal <nama>."
    items.append({"nama": row["nama"], "deadline": row["deadline"], "sent": []})
    save_json(REMINDERS, data)
    return f"Siap. Saya ingatkan 7 hari dan 1 hari sebelum {row['deadline']}."


def remove_reminder(chat_id: int, name: str) -> str:
    data = load_json(REMINDERS)
    if name.strip().lower() == "semua":
        data.pop(str(chat_id), None)
        save_json(REMINDERS, data)
        return "Semua pengingat dihapus."
    items = data.get(str(chat_id), [])
    keep = [i for i in items if name.lower() not in i["nama"].lower()]
    if len(keep) == len(items):
        return "Tidak ada pengingat dengan nama itu."
    data[str(chat_id)] = keep
    save_json(REMINDERS, data)
    return "Pengingat dihapus."


def list_reminders(chat_id: int) -> str:
    items = load_json(REMINDERS).get(str(chat_id), [])
    if not items:
        return "Belum ada pengingat. Pakai /ingatkan <nama>."
    lines = ["Pengingat aktif:"]
    for item in items:
        sisa = (date.fromisoformat(item["deadline"]) - date.today()).days
        status = "sudah lewat" if sisa < 0 else f"{sisa} hari lagi"
        lines.append(f"- {item['nama']} | {item['deadline']} | {status}")
    return "\n".join(lines)


def check_due() -> None:
    data = load_json(REMINDERS)
    changed = False
    for chat_id, items in list(data.items()):
        for item in items:
            sisa = (date.fromisoformat(item["deadline"]) - date.today()).days
            if sisa < 0:
                continue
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
        save_json(REMINDERS, data)


def save_profile(chat_id: int, args: list) -> str:
    if len(args) != 3:
        return "Format: /profil <ipk> <semester> <ielts>\nContoh: /profil 3.40 4 6.0"
    try:
        ipk = float(args[0].replace(",", "."))
        sem = int(args[1])
        ielts = float(args[2].replace(",", "."))
    except ValueError:
        return "Angka tidak valid. Contoh: /profil 3.40 4 6.0"
    if not (0 <= ipk <= 4):
        return "IPK harus 0-4."
    if not (1 <= sem <= 14):
        return "Semester harus 1-14."
    if not (0 <= ielts <= 9):
        return "IELTS harus 0-9."
    data = load_json(PROFILES)
    data[str(chat_id)] = {"ipk": ipk, "semester": sem, "ielts": ielts}
    save_json(PROFILES, data)
    return f"Profil disimpan: IPK {ipk}, semester {sem}, IELTS {ielts}.\nSekarang kamu bisa langsung tanya tanpa mengulang profil."


def show_profile(chat_id: int) -> str:
    p = load_json(PROFILES).get(str(chat_id))
    if not p:
        return "Belum ada profil. Simpan dengan /profil 3.40 4 6.0"
    return f"Profil tersimpan: IPK {p['ipk']}, semester {p['semester']}, IELTS {p['ielts']}.\nUbah dengan /profil <ipk> <semester> <ielts>."


def with_profile(chat_id: int, text: str) -> str:
    p = load_json(PROFILES).get(str(chat_id))
    if not p:
        return text
    if re.search(r"\bkalau\b", text, re.I):
        parts = [f"IPK {p['ipk']}", f"SEMESTER {p['semester']}", f"IELTS {p['ielts']}"]
    else:
        parts = []
        if not re.search(r"\bipk\b", text, re.I):
            parts.append(f"IPK {p['ipk']}")
        if not re.search(r"\bsemester\b", text, re.I):
            parts.append(f"SEMESTER {p['semester']}")
        if not re.search(r"\bielts\b", text, re.I):
            parts.append(f"IELTS {p['ielts']}")
    if not parts:
        return text
    return f"{text}\n[PROFIL_TERSIMPAN: {' '.join(parts)}]"


def ask_discovery(text: str) -> str:
    if not LF_DISC:
        return "Fitur pencarian belum aktif (LANGFLOW_DISCOVERY_FLOW_ID kosong)."
    return ask_langflow(text, flow=LF_DISC)


def ask_langflow(text: str, flow: str = "") -> str:
    flow = flow or LF_FLOW
    result = call_flow(flow, text)
    if result:
        return result
    if flow == LF_FLOW and LF_FALLBACK:
        fallback = call_flow(LF_FALLBACK, text)
        if fallback:
            return fallback + "\n\n(model cadangan: Groq)"
    return "Maaf, layanan sedang sibuk atau tidak dapat dihubungi. Coba lagi sebentar."


def call_flow(flow: str, text: str):
    try:
        r = requests.post(
            f"{LF_URL}/api/v1/run/{flow}",
            json={"input_value": text, "input_type": "chat", "output_type": "chat"},
            headers={"x-api-key": LF_KEY},
            timeout=120,
        )
        if r.status_code != 200:
            log_error(f"flow {flow} HTTP {r.status_code}")
            return None
        return extract_text(r.json()) or None
    except requests.RequestException as exc:
        log_error(f"flow {flow}: {exc}")
        return None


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
        p = load_json(PROFILES).get(str(chat_id))
        if p:
            header = "Profil aktif: IPK %s, semester %s, IELTS %s.\n\n" % (p["ipk"], p["semester"], p["ielts"])
            send(chat_id, header + START)
        else:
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

    if low.startswith("/profil"):
        args = text.split()[1:]
        send(chat_id, show_profile(chat_id) if not args else save_profile(chat_id, args))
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
        send(chat_id, remove_reminder(chat_id, name) if name else "Contoh: /batal LPDP atau /batal semua")
        return
    if low.startswith("/cari"):
        query = text[len("/cari"):].strip()
        if not query:
            send(chat_id, "Contoh: /cari beasiswa informatika 2027")
            return
        send(chat_id, "Mencari di web... (bisa 10-30 detik)")
        send(chat_id, ask_discovery(query))
        return

    now = time.time()
    if now - _last_seen.get(chat_id, 0) < COOLDOWN:
        send(chat_id, "Sabar sedikit, tunggu 3 detik ya.")
        return
    _last_seen[chat_id] = now
    send(chat_id, ask_langflow(with_profile(chat_id, text)))


def register_commands() -> None:
    try:
        requests.post(f"{API}/setMyCommands", json={"commands": COMMANDS}, timeout=20)
    except requests.RequestException as exc:
        log_error(f"setMyCommands: {exc}")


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
        except requests.RequestException as exc:
            log_error(f"getUpdates: {exc}")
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
            try:
                handle(chat_id, text)
            except Exception as exc:  # satu pesan gagal tidak boleh mematikan bot
                log_error(f"handle {chat_id}: {exc}")
                send(chat_id, "Terjadi kesalahan. Coba lagi atau ketik /bantuan.")
        try:
            check_due()
        except Exception as exc:
            log_error(f"check_due: {exc}")


if __name__ == "__main__":
    main()
