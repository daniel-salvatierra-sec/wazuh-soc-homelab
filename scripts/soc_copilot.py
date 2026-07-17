"""Optional Gemini helper for high-level Wazuh alerts (homelab).

Reads GEMINI_API_KEY from scripts/.env (see .env.example).
Do not hardcode API keys.
"""

from __future__ import annotations

import json
import os
import time
from pathlib import Path

import requests

ALERTS_FILE = "/var/ossec/logs/alerts/alerts.json"
MIN_LEVEL = 7
ENV_PATH = Path(__file__).resolve().parent / ".env"


def load_env(path: Path = ENV_PATH) -> None:
    if not path.is_file():
        raise SystemExit(
            f"Missing {path}. Copy scripts/.env.example to scripts/.env and set GEMINI_API_KEY."
        )
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        os.environ.setdefault(key.strip(), val.strip())


def analyze_alert(alert: dict, api_key: str) -> str:
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash:generateContent?key={api_key}"
    )
    prompt = (
        "Eres un analista SOC. Analiza esta alerta de Wazuh y responde en 3 líneas:\n"
        "1. Qué ocurrió\n"
        "2. Nivel de riesgo\n"
        "3. Acción recomendada\n\n"
        f"Alerta: {json.dumps(alert, ensure_ascii=False)}"
    )
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        response = requests.post(url, json=payload, timeout=30)
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as exc:  # noqa: BLE001 — lab script: surface any API/parse error
        return f"Error al analizar: {exc}"


def monitor() -> None:
    load_env()
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("GEMINI_API_KEY is empty in scripts/.env")

    print(f"SOC Copilot activo — Gemini 2.5 Flash | Umbral: nivel {MIN_LEVEL}+")
    print("-" * 50)
    last_size = os.path.getsize(ALERTS_FILE)
    while True:
        try:
            current_size = os.path.getsize(ALERTS_FILE)
            if current_size > last_size:
                with open(ALERTS_FILE, encoding="utf-8") as handle:
                    lines = handle.readlines()
                # Byte-delta approximation; fine for lab tailing
                new_lines = lines[-(current_size - last_size) :]
                for line in new_lines:
                    try:
                        alert = json.loads(line.strip())
                    except json.JSONDecodeError:
                        continue
                    level = alert.get("rule", {}).get("level", 0)
                    if level < MIN_LEVEL:
                        continue
                    desc = alert.get("rule", {}).get("description", "N/A")
                    ts = str(alert.get("timestamp", ""))[:19]
                    print(f"\n[{ts}] NIVEL {level} — {desc}")
                    print(analyze_alert(alert, api_key))
                last_size = current_size
        except Exception as exc:  # noqa: BLE001
            print(f"Error: {exc}")
        time.sleep(5)


if __name__ == "__main__":
    monitor()
