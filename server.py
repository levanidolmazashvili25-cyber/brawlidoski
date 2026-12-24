
import os
import re
from html import unescape
from html.parser import HTMLParser
from urllib.parse import quote
from datetime import datetime, timezone

import requests
from flask import Flask, jsonify, send_from_directory, Response, request

app = Flask(__name__)

# --------------------------------------------------
# CORS: PERMITIR CONEXIÓN DESDE LA WEB ESTÁTICA
# --------------------------------------------------

@app.after_request
def add_cors_headers(response):
    origin = request.headers.get("Origin")

    if origin == "https://brawlidoski-web.onrender.com":
        response.headers["Access-Control-Allow-Origin"] = origin
        response.headers["Vary"] = "Origin"
        response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type"

    return response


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


# --------------------------------------------------
# ROBOTS.TXT PARA GOOGLE
# --------------------------------------------------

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

    try:
        response = requests.get(
            f"{API_BASE}{path}",
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Accept": "application/json"
            },
            params=params or {},
            timeout=TIMEOUT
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
        tag
        and len(tag) <= 20
        and re.fullmatch(r"[A-Z0-9]+", tag)
    ):
        return tag

    return None


def clean_country(raw_country):
    country = raw_country.strip().upper()

    if country == "GLOBAL":
        return "global"

    if re.fullmatch(r"[A-Z]{2}", country):
        return country

    return None


# --------------------------------------------------
# LECTURA DEL TOP 200 DE BRAWLHUB
# --------------------------------------------------

class RankedLinkParser(HTMLParser):
    """Lee los enlaces de jugadores del ranking de BrawlHub."""

    def __init__(self):
        super().__init__()
        self.items = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return

        attrs = dict(attrs)
        href = attrs.get("href", "")

        match = re.search(
            r"/player/([A-Za-z0-9]+)/?",
            href,
            re.I
        )

        if match:
            self.current = {
                "tag": match.group(1).upper(),
                "text": ""
            }

    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += " " + data

    def handle_endtag(self, tag):
        if tag.lower() != "a" or self.current is None:
            return

        item = self.current
        self.current = None

        item["text"] = re.sub(
            r"\s+",
            " ",
            item["text"]
        ).strip()

        if not re.match(r"^#\s*\d+", item["text"]):
            return

        self.items.append(item)


def fetch_brawlhub_html(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,*/*",
        "Accept-Language": "en-US,en;q=0.9"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=TIMEOUT
    )

    response.raise_for_status()
    return response.text


def parse_ranked_entry(raw):
    text = raw["text"]

    rank_match = re.match(
        r"^\s*#\s*(\d+)",
        text
    )

    if not rank_match:
        return None

    points_match = re.search(
        r"([\d,]+)\s*$",
        text
    )

    if not points_match:
        return None

    position = int(rank_match.group(1))

    points = int(
        points_match.group(1).replace(",", "")
    )

    name = text[
        rank_match.end():points_match.start()
    ].strip()

    league = "—"

    division_match = re.search(
        r"\b(III|II|I|IV)\s*$",
        name,
        re.I
    )

    if division_match:
        league = division_match.group(1).upper()
        name = name[:division_match.start()].strip()

    full_league_match = re.search(
        r"\b(PRO|MASTERS?|LEGENDARY|MYTHIC|DIAMOND|GOLD|SILVER|BRONZE)"
        r"(?:\s+(III|II|I|IV))?\s*$",
        name,
        re.I
    )

    if full_league_match:
        league = full_league_match.group(1).title()

        if full_league_match.group(2):
            league += " " + full_league_match.group(2).upper()

        name = name[:full_league_match.start()].strip()

    name = re.sub(
        r"\s+",
        " ",
        name
    ).strip(" ·|-")

    return {
        "position": position,
        "tag": raw["tag"],
        "name": name or f"Jugador #{position}",
        "league": league,
        "points": points
    }


def get_ranked_items():
    html = fetch_brawlhub_html(BRAWLHUB_RANKED_URL)

    parser = RankedLinkParser()
    parser.feed(html)
    parser.close()

    parsed = []

    for raw in parser.items:
        item = parse_ranked_entry(raw)

        if item:
            parsed.append(item)

    # La página coloca primero la temporada actual.
    # Conservamos la primera entrada de cada posición.
    unique_positions = {}

    for item in parsed:
        position = item["position"]

        if position not in unique_positions:
            unique_positions[position] = item

    result = sorted(
        unique_positions.values(),
        key=lambda item: item["position"]
    )

    if not result:
        raise ValueError(
            "No se pudieron leer jugadores. "
            "BrawlHub puede haber cambiado su HTML."
        )

    return result[:200]


# --------------------------------------------------
# TOP 200 RANKED
# --------------------------------------------------

@app.get("/api/ranked")
def ranked_top():
    try:
        items = get_ranked_items()

        return jsonify({
            "items": items,
            "count": len(items),
            "updated": datetime.now(
                timezone.utc
            ).strftime("%d/%m/%Y %H:%M UTC"),
            "source": "BrawlHub GG · no oficial"
        })

    except requests.RequestException as exc:
        app.logger.exception("Error consultando BrawlHub")

        return jsonify({
            "error": f"No se pudo consultar BrawlHub: {exc}"
        }), 502

    except Exception as exc:
        app.logger.exception("Error leyendo Ranked")

        return jsonify({
            "error": str(exc)
        }), 502


# --------------------------------------------------
# PERFIL RANKED DE UN JUGADOR
# --------------------------------------------------

@app.get("/api/ranked/player/<path:raw_tag>")
def ranked_player(raw_tag):
    tag = clean_tag(raw_tag)

    if not tag:
        return jsonify({
            "error": "Etiqueta de jugador no válida."
        }), 400

    try:
        url = (
            BRAWLHUB_PLAYER_URL
            + quote(tag, safe="")
            + "/"
        )

        html = fetch_brawlhub_html(url)

        title_match = re.search(
            r"<title[^>]*>(.*?)</title>",
            html,
            re.I | re.S
        )

        name = tag

        if title_match:
            title = unescape(
                re.sub(
                    r"<[^>]+>",
                    " ",
                    title_match.group(1)
                )
            ).strip()

            title = re.sub(
                r"\s*[|—-]\s*BrawlHub GG.*$",
                "",
                title,
                flags=re.I
            )

            title = re.sub(
                r"\s*[|—-]\s*Brawl Stars player.*$",
                "",
                title,
                flags=re.I
            )

            title = re.sub(
                r"\s+#?" + re.escape(tag) + r"\s*$",
                "",
                title,
                flags=re.I
            ).strip()

            if title:
                name = title

        text = re.sub(
            r"<script\b[^>]*>.*?</script>",
            " ",
            html,
            flags=re.I | re.S
        )

        text = re.sub(
            r"<style\b[^>]*>.*?</style>",
            " ",
            text,
            flags=re.I | re.S
        )

        text = re.sub(
            r"<[^>]+>",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            unescape(text)
        )

        current = re.search(
            r"\b(PRO|MASTERS?|LEGENDARY|MYTHIC|DIAMOND|GOLD|SILVER|BRONZE)"
            r"(?:\s+(III|II|I|IV))?"
            r"\s+CURRENT\s+([\d,]+)",
            text,
            re.I
        )

        best = re.search(
            r"\b(PRO|MASTERS?|LEGENDARY|MYTHIC|DIAMOND|GOLD|SILVER|BRONZE)"
            r"(?:\s+(III|II|I|IV))?"
            r"\s+HIGHEST\s+([\d,]+)",
            text,
            re.I
        )

        if not current and not best:
            return jsonify({
                "error": (
                    "No se encontraron datos Ranked "
                    "para este jugador en BrawlHub."
                )
            }), 404

        position_match = re.search(
            r"#(\d+)\s+Ranked",
            text,
            re.I
        )

        current_league = "—"
        current_points = None

        if current:
            current_league = current.group(1).title()

            if current.group(2):
                current_league += " " + current.group(2).upper()

            current_points = int(
                current.group(3).replace(",", "")
            )

        best_league = "—"
        best_points = None

        if best:
            best_league = best.group(1).title()

            if best.group(2):
                best_league += " " + best.group(2).upper()

            best_points = int(
                best.group(3).replace(",", "")
            )

        return jsonify({
            "tag": tag,
            "name": name,
            "position": (
                int(position_match.group(1))
                if position_match else None
            ),
            "league": current_league,
            "points": current_points,
            "bestLeague": best_league,
            "bestPoints": best_points
        })

    except requests.RequestException as exc:
        return jsonify({
            "error": f"No se pudo consultar BrawlHub: {exc}"
        }), 502

    except Exception:
        app.logger.exception("Error leyendo perfil Ranked")

        return jsonify({
            "error": "No se pudo interpretar el perfil Ranked."
        }), 502


# --------------------------------------------------
# ESTADO DEL SERVIDOR
# --------------------------------------------------

@app.get("/api/health")
def health():
    return jsonify({
        "ok": True,
        "token_configured": bool(TOKEN)
    })


# --------------------------------------------------
# JUGADORES
# --------------------------------------------------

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


# --------------------------------------------------
# HISTORIAL DE BATALLAS
# --------------------------------------------------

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


# --------------------------------------------------
# BRAWLERS
# --------------------------------------------------

@app.get("/api/brawlers")
def brawlers():
    data, status = api_get("/brawlers")

    return jsonify(data), status


# --------------------------------------------------
# RANKINGS GENERALES
# --------------------------------------------------

@app.get("/api/rankings/<country>/<kind>")
def rankings(country, kind):
    country_code = clean_country(country)

    if not country_code:
        return jsonify({
            "error": "País no válido."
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


# --------------------------------------------------
# RANKING POR BRAWLER
# --------------------------------------------------

@app.get("/api/rankings/<country>/brawlers/<int:brawler_id>")
def brawler_ranking(country, brawler_id):
    country_code = clean_country(country)

    if not country_code:
        return jsonify({
            "error": "País no válido."
        }), 400

    data, status = api_get(
        f"/rankings/{country_code}/brawlers/{brawler_id}",
        params={"limit": 50}
    )

    return jsonify(data), status


# --------------------------------------------------
# EJECUCIÓN
# --------------------------------------------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
