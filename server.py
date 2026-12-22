
import os
import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

API = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")


def brawl_request(endpoint):
    if not TOKEN:
        return None, "Falta configurar BRAWL_API_TOKEN en Render"

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/json"
    }

    try:
        response = requests.get(
            API + endpoint,
            headers=headers,
            timeout=20
        )

        if response.status_code != 200:
            return None, f"Error de Supercell: {response.status_code}"

        return response.json(), None

    except requests.RequestException:
        return None, "No se pudo conectar con Supercell"


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "online", "project": "BRAWLIDOSKI"})


@app.route("/api/player/<path:raw_tag>")
def player(raw_tag):
    tag = raw_tag.replace("#", "").upper()
    data, error = brawl_request(
        "/players/%23" + tag
    )

    if error:
        return jsonify({"error": error}), 400

    return jsonify(data)


@app.route("/api/battlelog/<path:raw_tag>")
def battlelog(raw_tag):
    tag = raw_tag.replace("#", "").upper()
    data, error = brawl_request(
        "/players/%23" + tag + "/battlelog"
    )

    if error:
        return jsonify({"error": error}), 400

    return jsonify(data)


@app.route("/api/brawlers")
def brawlers():
    data, error = brawl_request("/brawlers")

    if error:
        return jsonify({"error": error}), 400

    return jsonify(data)


@app.route("/api/rankings/<country>/<kind>")
def rankings(country, kind):
    if kind not in ("players", "clubs"):
        return jsonify({"error": "Ranking no válido"}), 400

    data, error = brawl_request(
        f"/rankings/{country}/{kind}"
    )

    if error:
        return jsonify({"error": error}), 400

    return jsonify(data)


@app.route("/api/rankings/<country>/brawlers/<int:brawler_id>")
def brawler_ranking(country, brawler_id):
    data, error = brawl_request(
        f"/rankings/{country}/brawlers/{brawler_id}"
    )

    if error:
        return jsonify({"error": error}), 400

    return jsonify(data)


if __name__ == "__main__":
    app.run()
