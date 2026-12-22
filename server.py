import os
import re
from html.parser import HTMLParser
from urllib.parse import quote
from datetime import datetime, timezone

import requests
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__)

API_BASE = "https://api.brawlstars.com/v1"
TOKEN = os.getenv("BRAWL_API_TOKEN")
TIMEOUT = 18
BRAWLHUB_RANKED_URL = "https://brawlhub.gg/leaderboards/ranked/"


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
    return (
        tag
        if tag and len(tag) <= 20
        and re.fullmatch(r"[A-Z0-9]+", tag)
        else None
    )


def clean_country(raw_country):
    country = raw_country.strip().upper()

    if country == "GLOBAL":
        return "global"

    return (
        country
        if re.fullmatch(r"[A-Z]{2}", country)
        else None
    )


class RankedLinkParser(HTMLParser):
    """Extrae enlaces de jugadores del HTML público de BrawlHub."""

    def __init__(self):
        super().__init__()
        self.items = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return

        attrs = dict(attrs)
        href = attrs.get("href", "")

        match = re.search(r"/player/([A-Za-z0-9]+)/?", href)

        if match:
            self.current = {
                "tag": match.group(1).upper(),
                "text": ""
            }

    def handle_data(self, data):
        if self.current is not None:
            self.current["text"] += " " + data.strip()

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self.current is not None:
            item = self.current
            self.current = None

            item["text"] = re.sub(
                r"\s+",
                " ",
                item["text"]
            ).strip()

            if item["text"] and not any(
                x["tag"] == item["tag"]
                for x in self.items
            ):
                self.items.append(item)


def fetch_brawlhub_html(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,*/*",
        "Accept-Language": "en-US,en;q=0.9,es;q=0.8"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=TIMEOUT
    )

    response.raise_for_status()
    return response.text


def parse_ranked_entry(raw, index):
    text = raw["text"]

    rank_match = re.search(r"#\s*(\d+)", text)
    points_match = re.search(r"([\d,]+)\s*$", text)

    league_match = re.search(
        r"\b(PRO|MASTERS?|LEGENDARY|MYTHIC|DIAMOND|GOLD|SILVER|BRONZE)"
        r"(?:\s+[IVX]+)?\b",
        text,
        re.I
    )

    position = (
        int(rank_match.group(1))
        if rank_match
        else index + 1
    )

    points = (
        int(points_match.group(1).replace(",", ""))
        if points_match
        else None
    )

    league = (
        league_match.group(0).title()
        if league_match
        else "—"
    )

    name = text

    if rank_match:
        name = name[rank_match.end():].strip()

    if points_match:
        name = name[:points_match.start()].strip()

    if league_match:
        name = name.replace(
            league_match.group(0),
            " "
        ).strip()

    name = re.sub(r"\s+", " ", name).strip(" ·|-")

    return {
        "position": position,
        "tag": raw["tag"],
        "name": name or f"Jugador #{position}",
        "league": league,
        "points": points
    }


@app.get("/api/ranked")
def ranked_top():
    try:
        collected = []
        seen = set()

        # Intentamos recuperar las páginas del Top 200.
        for page in range(1, 21):

            url = (
                BRAWLHUB_RANKED_URL
                if page == 1
                else f"{BRAWLHUB_RANKED_URL}?page={page}"
            )

            html = fetch_brawlhub_html(url)

            parser = RankedLinkParser()
            parser.feed(html)

            new_items = [
                x for x in parser.items
                if x["tag"] not in seen
            ]

            if not new_items:
                break

            for item in new_items:
                seen.add(item["tag"])
                collected.append(item)

            if len(collected) >= 200:
                break

        parsed = [
            parse_ranked_entry(x, i)
            for i, x in enumerate(collected)
        ]

        parsed.sort(key=lambda x: x["position"])

        if not parsed:
            return jsonify({
                "error": (
                    "BrawlHub no ha devuelto filas del Top 200. "
                    "Puede haber cambiado su página."
                )
            }), 502

        return jsonify({
            "items": parsed[:200],
            "count": len(parsed),
            "updated": datetime.now(
                timezone.utc
            ).strftime("%d/%m/%Y %H:%M UTC"),
            "source": "BrawlHub GG · no oficial"
        })

    except requests.RequestException as exc:
        return jsonify({
            "error": f"No se pudo consultar BrawlHub: {exc}"
        }), 502

    except Exception:
        app.logger.exception(
            "Error leyendo el ranking Ranked de BrawlHub"
        )

        return jsonify({
            "error": "No se pudo interpretar el ranking de BrawlHub."
        }), 502


@app.get("/api/ranked/player/<path:raw_tag>")
def ranked_player(raw_tag):
    tag = clean_tag(raw_tag)

    if not tag:
        return jsonify({
            "error": "Etiqueta de jugador no válida."
        }), 400

    try:
        url = (
            f"https://brawlhub.gg/player/"
            f"{quote(tag, safe='')}/"
        )

        html = fetch_brawlhub_html(url)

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

        text = re.sub(r"<[^>]+>", " ", text)

        from html import unescape

        text = re.sub(
            r"\s+",
            " ",
            unescape(text)
        )

        name_match = re.search(
            r"#\s*" + re.escape(tag)
            + r"\s+(.+?)\s+(?:TROPHY ROAD|WINS|RANKED)",
            text,
            re.I
        )

        current = re.search(
            r"\b(PRO|MASTERS?|LEGENDARY|MYTHIC|DIAMOND|GOLD|SILVER|BRONZE)"
            r"(?:\s+[IVX]+)?\s+CURRENT\s+([\d,]+)",
            text,
            re.I
        )

        best = re.search(
            r"\b(PRO|MASTERS?|LEGENDARY|MYTHIC|DIAMOND|GOLD|SILVER|BRONZE)"
            r"(?:\s+[IVX]+)?\s+HIGHEST\s+([\d,]+)",
            text,
            re.I
        )

        name = (
            name_match.group(1).strip()
            if name_match
            else tag
        )

        if not current and not best:
            return jsonify({
                "error": (
                    "No se encontraron datos Ranked "
                    "para este jugador en BrawlHub."
                )
            }), 404

        return jsonify({
            "tag": tag,
            "name": name,
            "league": (
                current.group(1).title()
                if current else "—"
            ),
            "points": (
                int(current.group(2).replace(",", ""))
                if current else None
            ),
            "bestLeague": (
                best.group(1).title()
                if best else "—"
            ),
            "bestPoints": (
                int(best.group(2).replace(",", ""))
                if best else None
            )
        })

    except requests.RequestException as exc:
        return jsonify({
            "error": f"No se pudo consultar BrawlHub: {exc}"
        }), 502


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


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
