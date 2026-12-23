import os
import re
from html import unescape
from html.parser import HTMLParser
from urllib.parse import quote
from datetime import datetime, timezone

import requests
from flask import Flask, jsonify, send_from_directory, Response

app = Flask(__name__)

API_BASE = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")
TIMEOUT = 18

BRAWLHUB_RANKED_URL = "https://brawlhub.gg/leaderboards/ranked/"
BRAWLHUB_PLAYER_URL = "https://brawlhub.gg/player/"


# --------------------------------------------------
# INICIO Y CONFIGURACIÓN
# --------------------------------------------------
@app.get("/")
def home():
    return send_from_directory(
        os.path.dirname(os.path.abspath(__file__)),
        "index.html"
    )


@app.get("/sitemap.xml")
def sitemap():
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://brawlidoski.onrender.com/</loc>
    </url>
</urlset>"""
    return Response(xml, mimetype="application/xml")


@app.get("/robots.txt")
def robots():
    content = """User-agent: *
Allow: /

Sitemap: https://brawlidoski.onrender.com/sitemap.xml
"""
    return Response(content, mimetype="text/plain")


def api_get(path, params=None):
    if not TOKEN:
        return {
            "error": "El servidor no tiene configurada la clave de Brawl Stars."
        }, 500
