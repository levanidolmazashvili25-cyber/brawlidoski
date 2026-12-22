
import os
import re
import json
import sqlite3
import hashlib
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote

import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

API_BASE = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")
TIMEOUT = 15

DATA_DIR = Path(os.getenv("DATA_DIR", "."))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "brawlidoski.db"


def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    conn.execute("""
        CREATE TABLE IF NOT EXISTS trophy_snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tag TEXT NOT NULL,
            trophies INTEGER NOT NULL,
            highest_trophies INTEGER,
            sampled_at TEXT NOT NULL,
            UNIQUE(tag, sampled_at)
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS battle_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tag TEXT NOT NULL,
            battle_time TEXT NOT NULL,
            signature TEXT NOT NULL,
            raw_json TEXT NOT NULL,
            saved_at TEXT NOT NULL,
            UNIQUE(tag, battle_time, signature)
        )
    """)

    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_snapshots_tag_date
        ON trophy_snapshots(tag, sampled_at)
    """)

    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_battles_tag_date
        ON battle_records(tag, battle_time)
    """)

    conn.commit()
    return conn


def clean_tag(raw_tag):
    tag = raw_tag.strip().upper().replace("#", "")
    if not tag or len(tag) > 20 or not re.fullmatch(r"[A-Z0-9]+", tag):
        return None
    return tag


def clean_country(raw_country):
    country = raw_country.strip().upper()
    if country == "GLOBAL":
        return "global"
    if not re.fullmatch(r"[A-Z]{2}", country):
        return None
    return country


def api_get(path, params=None):
    if not TOKEN:
        return {"error": "El servidor no tiene configurada la clave de Brawl Stars."}, 500

    try:
        response = requests.get(
            f"{API_BASE}{path}",
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Accept": "application/json",
            },
            params=params or {},
            timeout=TIMEOUT,
        )
    except requests.RequestException:
        return {"error": "No se pudo conectar con la API de Brawl Stars."}, 502

    try:
        payload = response.json()
    except ValueError:
        payload = {"error": "La API devolvió una respuesta no válida."}

    if not response.ok:
        message = payload.get("message") or payload.get("reason") or "Error de la API."
        return {"error": message, "api_status": response.status_code}, response.status_code

    return payload, 200


def save_snapshot(tag, player):
    trophies = player.get("trophies")
    if trophies is None:
        return

    today = datetime.now(timezone.utc).date().isoformat()

    with db() as conn:
        conn.execute("""
            INSERT INTO trophy_snapshots
            (tag, trophies, highest_trophies, sampled_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(tag, sampled_at) DO UPDATE SET
                trophies = excluded.trophies,
                highest_trophies = excluded.highest_trophies
        """, (
            tag,
            int(trophies),
            player.get("highestTrophies"),
            today
        ))


def save_battles(tag, items):
    saved_at = datetime.now(timezone.utc).isoformat()

    with db() as conn:
        for item in items:
            battle_time = item.get("battleTime")
            if not battle_time:
                continue

            raw = json.dumps(item, separators=(",", ":"), ensure_ascii=False)
            signature = hashlib.sha256(raw.encode("utf-8")).hexdigest()

            conn.execute("""
                INSERT OR IGNORE INTO battle_records
                (tag, battle_time, signature, raw_json, saved_at)
                VALUES (?, ?, ?, ?, ?)
            """, (tag, battle_time, signature, raw, saved_at))


def get_saved_battles(tag):
    with db() as conn:
        rows = conn.execute("""
            SELECT raw_json
            FROM battle_records
            WHERE tag = ?
            ORDER BY battle_time DESC
            LIMIT 1000
        """, (tag,)).fetchall()

    items = []
    for row in rows:
        try:
            items.append(json.loads(row["raw_json"]))
        except (ValueError, TypeError):
            continue

    return items


@app.get("/")
def home():
    return send_from_directory(".", "index.html")


@app.get("/api/health")
def health():
    with db() as conn:
        snapshots = conn.execute(
            "SELECT COUNT(*) AS n FROM trophy_snapshots"
        ).fetchone()["n"]

        battles = conn.execute(
            "SELECT COUNT(*) AS n FROM battle_records"
        ).fetchone()["n"]

    return jsonify({
        "ok": True,
        "token_configured": bool(TOKEN),
        "database": "connected",
        "saved_trophy_records": snapshots,
        "saved_battles": battles
    })


@app.get("/api/player/<path:raw_tag>")
def player(raw_tag):
    tag = clean_tag(raw_tag)
    if not tag:
        return jsonify({"error": "Etiqueta no válida."}), 400

    data, status = api_get(f"/players/%23{quote(tag, safe='')}")

    if status == 200:
        save_snapshot(tag, data)

    return jsonify(data), status


@app.get("/api/battlelog/<path:raw_tag>")
def battlelog(raw_tag):
    tag = clean_tag(raw_tag)
    if not tag:
        return jsonify({"error": "Etiqueta no válida."}), 400

    fresh, status = api_get(
        f"/players/%23{quote(tag, safe='')}/battlelog"
    )

    if status == 200:
        save_battles(tag, fresh.get("items", []))

    saved = get_saved_battles(tag)

    # Combina registros guardados y partidas recién recibidas.
    combined = {}
    for item in saved + (fresh.get("items", []) if status == 200 else []):
        key = item.get("battleTime")
        if key:
            combined[key + json.dumps(item.get("battle", {}), sort_keys=True)] = item

    items = sorted(
        combined.values(),
        key=lambda x: x.get("battleTime", ""),
        reverse=True
    )

    if status != 200 and not items:
        return jsonify(fresh), status

    return jsonify({
        "items": items[:1000],
        "saved_records": len(items),
        "source": "BRAWLIDOSKI database + Brawl Stars API"
    })


@app.get("/api/progress/<path:raw_tag>")
def progress(raw_tag):
    tag = clean_tag(raw_tag)
    if not tag:
        return jsonify({"error": "Etiqueta no válida."}), 400

    with db() as conn:
        rows = conn.execute("""
            SELECT trophies, highest_trophies, sampled_at
            FROM trophy_snapshots
            WHERE tag = ?
            ORDER BY sampled_at ASC
        """, (tag,)).fetchall()

    points = [dict(row) for row in rows]

    return jsonify({
        "tag": tag,
        "points": points,
        "recorded_days": len(points),
        "message": "El seguimiento empieza con el primer registro."
    })


@app.get("/api/brawlers")
def brawlers():
    data, status = api_get("/brawlers")
    return jsonify(data), status


@app.get("/api/rankings/<country>/<kind>")
def rankings(country, kind):
    country_code = clean_country(country)
    if not country_code:
        return jsonify({"error": "País no válido."}), 400

    if kind not in ("players", "clubs"):
        return jsonify({"error": "Tipo de ranking no válido."}), 400

    data, status = api_get(
        f"/rankings/{country_code}/{kind}",
        params={"limit": 50}
    )
    return jsonify(data), status


@app.get("/api/rankings/<country>/brawlers/<int:brawler_id>")
def brawler_ranking(country, brawler_id):
    country_code = clean_country(country)
    if not country_code:
        return jsonify({"error": "País no válido."}), 400

    data, status = api_get(
        f"/rankings/{country_code}/brawlers/{brawler_id}",
        params={"limit": 50}
    )
    return jsonify(data), status


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

