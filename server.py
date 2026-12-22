
import os
from urllib.parse import quote

import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

API_URL = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")


@app.get("/")
def home():
    return send_from_directory(".", "index.html")


@app.get("/player/<tag>")
def player(tag):
    if not TOKEN:
        return jsonify({"error": "API token no configurado"}), 500

    tag = tag.lstrip("#").strip()

    if not tag or len(tag) > 20:
        return jsonify({"error": "Etiqueta no válida"}), 400

    url = f"{API_URL}/players/%23{quote(tag, safe='')}"

    try:
        response = requests.get(
            url,
            headers={"Authorization": f"Bearer {TOKEN}"},
            timeout=15
        )
        return (
            response.text,
            response.status_code,
            {"Content-Type": "application/json"}
        )
    except requests.RequestException:
        return jsonify({"error": "Error de conexión con Supercell"}), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
