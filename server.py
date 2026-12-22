
import os
import re
from urllib.parse import quote

import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

API_BASE = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")
TIMEOUT = 15


@app.get("/")
def home():
    return send_from_directory(
        os.path.dirname(os.path.abspath(__file__)),
        "index.html"
    )


def api_get(path, params=None):
    if not TOKEN:
        return {
            "error": "El servidor no tiene configurada la clave de Brawl Stars."
        }, 500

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
        return {
            "error": "No se pudo conectar con la API de Brawl Stars."
        }, 502

    try:
        payload = response.json()
    except ValueError:
        payload = {
            "error": "La API devolvió una respuesta que no es JSON."
        }

    if not response.ok:
        message = (
            payload.get("message")
            or payload.get("reason")
            or "No se pudo completar la consulta."
        )
        return {
            "error": message,
            "api_status": response.status_code
        }, response.status_code

    return payload, 200


def clean_tag(raw_tag):
    tag = raw_tag.strip().upper().replace("#", "")

    if (
        not tag
        or len(tag) > 20
        or not re.fullmatch(r"[A-Z0-9]+", tag)
    ):
        return None

    return tag


def clean_country(raw_country):
    country = raw_country.strip().upper()

    if country == "GLOBAL":
        return "global"

    if not re.fullmatch(r"[A-Z]{2}", country):
        return None

    return country


@app.get("/api/health")
def health():
    return jsonify({
        "ok": True,
        "token_configured": bool(TOKEN)
    })


@app.get("/api/player/<path:raw_tag>")
def player(raw_tag):
    tag = clean_tag(raw_tag)

    if not tag:
        return jsonify({
            "error": "Etiqueta de jugador no válida."
        }), 400

    data, status = api_get(
        f"/players/%23{quote(tag, safe='')}"
    )

    return jsonify(data), status


@app.get("/api/battlelog/<path:raw_tag>")
def battlelog(raw_tag):
    tag = clean_tag(raw_tag)

    if not tag:
        return jsonify({
            "error": "Etiqueta de jugador no válida."
        }), 400

    data, status = api_get(
        f"/players/%23{quote(tag, safe='')}/battlelog"
    )

    return jsonify(data), status


@app.get("/api/brawlers")
def brawlers():
    data, status = api_get("/brawlers")
    return jsonify(data), status


@app.get("/api/rankings/<country>/<kind>")
def rankings(country, kind):
    country_code = clean_country(country)

    if not country_code:
        return jsonify({
            "error": "País no válido. Usa GLOBAL o un código ISO de dos letras."
        }), 400

    if kind not in ("players", "clubs"):
        return jsonify({
            "error": "Tipo de ranking no válido."
        }), 400

    data, status = api_get(
        f"/rankings/{country_code}/{kind}",
        params={"limit": 50}
    )

    return jsonify(data), status


@app.get("/api/rankings/<country>/brawlers/<int:brawler_id>")
def brawler_ranking(country, brawler_id):
    country_code = clean_country(country)

    if not country_code:
        return jsonify({
            "error": "País no válido. Usa GLOBAL o un código ISO de dos letras."
        }), 400

    data, status = api_get(
        f"/rankings/{country_code}/brawlers/{brawler_id}",
        params={"limit": 50}
    )

    return jsonify(data), status


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
