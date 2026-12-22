
import os
import re
import json
import sqlite3
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote

import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

API_BASE = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")
TIMEOUT = 20

DATA_DIR = Path(os.getenv("DATA_DIR", "."))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "brawlidoski.db"


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect_db() as conn:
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
            CREATE INDEX IF NOT EXISTS idx_snapshots
            ON trophy_snapshots(tag, sampled_at)
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS battle_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tag TEXT NOT NULL,
                battle_time TEXT NOT NULL,
                mode TEXT,
                map_name TEXT,
                result TEXT,
                rank INTEGER,
                brawler_name TEXT,
                brawler_id INTEGER,
                raw_json TEXT NOT NULL,
                UNIQUE(tag, battle_time, mode, map_name)
            )
        """)
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_battles
            ON battle_records(tag, battle_time)
        """)


init_db()


def clean_tag(raw):
    tag = str(raw or "").strip().upper().replace("#", "")
    if not tag or len(tag) > 20 or not re.fullmatch(r"[A-Z0-9]+", tag):
        return None
    return tag


def clean_country(raw):
    country = str(raw or "").strip().upper()
    if country == "GLOBAL":
        return "global"
    if not re.fullmatch(r"[A-Z]{2}", country):
        return None
    return country


def api_get(path, params=None):
    if not TOKEN:
        return {"error": "Falta configurar BRAWL_API_TOKEN en Render."}, 500

    try:
        response = requests.get(
            API_BASE + path,
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Accept": "application/json"
            },
            params=params or {},
            timeout=TIMEOUT
        )
    except requests.RequestException:
        return {"error": "No se pudo conectar con Brawl Stars."}, 502

    try:
        data = response.json()
    except ValueError:
        data = {}

    if not response.ok:
        message = (
            data.get("message")
            or data.get("reason")
            or "Error consultando la API de Brawl Stars."
        )
        return {"error": message, "api_status": response.status_code}, response.status_code

    return data, 200


def save_snapshot(tag, player):
    trophies = player.get("trophies")
    if trophies is None:
        return

    today = datetime.now(timezone.utc).date().isoformat()

    with connect_db() as conn:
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


def flatten_players(players):
    if not isinstance(players, list):
        return []
    result = []
    for item in players:
        if isinstance(item, list):
            result.extend(item)
        elif isinstance(item, dict):
            result.append(item)
    return result


def find_player_brawler(battle, tag):
    players = flatten_players(battle.get("players", []))
    for player in players:
        player_tag = clean_tag(player.get("tag"))
        if player_tag == tag:
            return player.get("brawler") or {}
    return {}


def save_battles(tag, items):
    saved = 0

    with connect_db() as conn:
        for item in items:
            battle = item.get("battle") or {}
            event = item.get("event") or {}
            battle_time = item.get("battleTime")

            if not battle_time:
                continue

            brawler = find_player_brawler(battle, tag)
            mode = battle.get("mode") or event.get("mode") or ""
            map_name = event.get("map") or ""
            result = battle.get("result") or ""
            rank = battle.get("rank")

            conn.execute("""
                INSERT INTO battle_records
                (tag, battle_time, mode, map_name, result, rank,
                 brawler_name, brawler_id, raw_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(tag, battle_time, mode, map_name)
                DO UPDATE SET
                    result = excluded.result,
                    rank = excluded.rank,
                    brawler_name = excluded.brawler_name,
                    brawler_id = excluded.brawler_id,
                    raw_json = excluded.raw_json
            """, (
                tag,
                battle_time,
                mode,
                map_name,
                str(result),
                rank,
                brawler.get("name"),
                brawler.get("id"),
                json.dumps(item, ensure_ascii=False)
            ))
            saved += 1

    return saved


def calculate_result(record):
    result = str(record["result"] or "").lower()

    if result == "victory":
        return "win"
    if result == "defeat":
        return "loss"
    if result == "draw":
        return "draw"
    if record["rank"] is not None:
        return "rank"
    return "unknown"


@app.get("/")
def home():
    return send_from_directory(".", "index.html")


@app.get("/api/health")
def health():
    return jsonify({
        "ok": True,
        "token_configured": bool(TOKEN),
        "database": str(DB_PATH)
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

    data, status = api_get(
        f"/players/%23{quote(tag, safe='')}/battlelog"
    )

    if status == 200:
        items = data.get("items") or []
        save_battles(tag, items)

    return jsonify(data), status


@app.get("/api/progress/<path:raw_tag>")
def progress(raw_tag):
    tag = clean_tag(raw_tag)
    if not tag:
        return jsonify({"error": "Etiqueta no válida."}), 400

    with connect_db() as conn:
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
        "message": "Los registros empiezan cuando se consulta el perfil."
    })


@app.get("/api/analytics/<path:raw_tag>")
def analytics(raw_tag):
    tag = clean_tag(raw_tag)
    if not tag:
        return jsonify({"error": "Etiqueta no válida."}), 400

    with connect_db() as conn:
        rows = conn.execute("""
            SELECT battle_time, mode, map_name, result, rank,
                   brawler_name, brawler_id
            FROM battle_records
            WHERE tag = ?
            ORDER BY battle_time DESC
            LIMIT 500
        """, (tag,)).fetchall()

    records = []
    wins = losses = draws = 0
    modes = {}
    brawlers = {}

    for row in rows:
        record = dict(row)
        kind = calculate_result(record)

        if kind == "win":
            wins += 1
        elif kind == "loss":
            losses += 1
        elif kind in ("draw", "rank"):
            draws += 1

        mode = record["mode"] or "unknown"
        modes.setdefault(mode, {"mode": mode, "games": 0, "wins": 0})
        modes[mode]["games"] += 1
        if kind == "win":
            modes[mode]["wins"] += 1

        brawler = record["brawler_name"] or "No identificado"
        brawlers.setdefault(
            brawler,
            {"name": brawler, "id": record["brawler_id"],
             "games": 0, "wins": 0}
        )
        brawlers[brawler]["games"] += 1
        if kind == "win":
            brawlers[brawler]["wins"] += 1

        record["result_type"] = kind
        records.append(record)

    total = len(records)
    rate = round(wins / total * 100, 1) if total else 0

    chronological = list(reversed(records))
    current_streak = 0
    streak_type = None

    for record in reversed(chronological):
        kind = record["result_type"]
        if kind not in ("win", "loss"):
            break
        if streak_type is None:
            streak_type = kind
        if kind != streak_type:
            break
        current_streak += 1

    mode_stats = list(modes.values())
    for item in mode_stats:
        item["win_rate"] = round(
            item["wins"] / item["games"] * 100, 1
        ) if item["games"] else 0

    brawler_stats = list(brawlers.values())
    for item in brawler_stats:
        item["win_rate"] = round(
            item["wins"] / item["games"] * 100, 1
        ) if item["games"] else 0

    return jsonify({
        "tag": tag,
        "total": total,
        "wins": wins,
        "losses": losses,
        "draws": draws,
        "win_rate": rate,
        "current_streak": current_streak,
        "streak_type": streak_type,
        "modes": sorted(mode_stats, key=lambda x: x["games"], reverse=True),
        "brawlers": sorted(
            brawler_stats, key=lambda x: x["games"], reverse=True
        ),
        "records": records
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
        {"limit": 50}
    )
    return jsonify(data), status


@app.get("/api/rankings/<country>/brawlers/<int:brawler_id>")
def brawler_ranking(country, brawler_id):
    country_code = clean_country(country)
    if not country_code:
        return jsonify({"error": "País no válido."}), 400

    data, status = api_get(
        f"/rankings/{country_code}/brawlers/{brawler_id}",
        {"limit": 50}
    )
    return jsonify(data), status


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
