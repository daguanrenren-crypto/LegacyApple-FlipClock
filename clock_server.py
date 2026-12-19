#!/usr/bin/env python3
"""
LegacyApple-FlipClock v4.0 - Lightweight Local Server
Zero third-party dependencies (Python 3 standard library only).
Supports macOS / Windows / Linux / Raspberry Pi.
Serves iPad (/) & iPhone 5C (/5c.html), caches Open-Meteo weather, and persists tasks.json.
"""
import http.server
import socketserver
import urllib.parse
import urllib.request
import subprocess
import json
import time
import os
import re
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

WMO_MAP = {
    0: ("晴", "☀"),
    1: ("晴间多云", "🌤"),
    2: ("多云", "⛅"),
    3: ("阴", "☁"),
    45: ("雾", "🌫"),
    48: ("冻雾", "🌫"),
    51: ("毛毛雨", "🌦"),
    53: ("小雨", "🌦"),
    55: ("中雨", "🌧"),
    61: ("小雨", "🌧"),
    63: ("中雨", "🌧"),
    65: ("大雨", "🌧"),
    71: ("小雪", "❄"),
    73: ("中雪", "❄"),
    75: ("大雪", "❄"),
    80: ("阵雨", "🌦"),
    81: ("强阵雨", "🌧"),
    82: ("暴雨", "⛈"),
    95: ("雷阵雨", "⛈"),
}

WEATHER_CACHE = {}


def load_config():
    cfg = {
        "port": 8766,
        "city": "北京",
        "latitude": 39.9042,
        "longitude": 116.4074,
        "timezone": "Asia/Shanghai",
        "cache_ttl_seconds": 1200,
    }
    p = os.path.join(ROOT_DIR, "config.json")
    try:
        with open(p, "r", encoding="utf-8") as f:
            cfg.update(json.load(f))
    except Exception:
        pass
    if os.environ.get("PORT"):
        cfg["port"] = int(os.environ["PORT"])
    if os.environ.get("CITY_NAME"):
        cfg["city"] = os.environ["CITY_NAME"]
    if os.environ.get("CITY_LAT"):
        cfg["latitude"] = float(os.environ["CITY_LAT"])
    if os.environ.get("CITY_LON"):
        cfg["longitude"] = float(os.environ["CITY_LON"])
    return cfg


def detect_macos_proxy():
    if sys.platform != "darwin":
        return None
    try:
        out = subprocess.check_output(["scutil", "--proxy"], text=True, timeout=2)
        if "HTTPEnable : 1" in out:
            h = re.search(r"HTTPProxy : (\S+)", out)
            p = re.search(r"HTTPPort : (\d+)", out)
            if h and p:
                return f"http://{h.group(1)}:{p.group(1)}"
    except Exception:
        pass
    return None


def fetch_weather():
    cfg = load_config()
    city = cfg["city"]
    ttl = int(cfg.get("cache_ttl_seconds", 1200))
    now = time.time()
    if city in WEATHER_CACHE and now - WEATHER_CACHE[city][0] < ttl:
        return WEATHER_CACHE[city][1]

    lat, lon = cfg["latitude"], cfg["longitude"]
    tz = urllib.parse.quote(cfg.get("timezone", "Asia/Shanghai"), safe="")
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,weather_code"
        f"&daily=temperature_2m_max,temperature_2m_min"
        f"&timezone={tz}&forecast_days=1"
    )

    data = None
    # 1. Try urllib directly (cross-platform: Win/Mac/Linux)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "LegacyApple-FlipClock/4.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception:
        pass

    # 2. Fallback to curl (helpful on macOS with system proxy)
    if not data or "current" not in data:
        attempts = [["curl", "-sSL", "-m", "8", url]]
        proxy = detect_macos_proxy()
        if proxy:
            attempts.append(["curl", "-sSL", "-m", "8", "-x", proxy, url])
        for cmd in attempts:
            try:
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
                if p.returncode == 0 and p.stdout.strip().startswith("{"):
                    data = json.loads(p.stdout)
                    if "current" in data:
                        break
            except Exception:
                continue

    if not data or "current" not in data:
        if city in WEATHER_CACHE:
            return WEATHER_CACHE[city][1]
        return {"ok": False, "city": city}

    cur = data["current"]
    daily = data.get("daily", {})
    code = int(cur.get("weather_code", 0))
    desc, icon = WMO_MAP.get(code, ("多云", "⛅"))
    tmax = daily.get("temperature_2m_max", [None])[0]
    tmin = daily.get("temperature_2m_min", [None])[0]

    result = {
        "ok": True,
        "city": city,
        "temp": round(float(cur.get("temperature_2m", 0))),
        "humidity": int(cur.get("relative_humidity_2m", 0)),
        "desc": desc,
        "icon": icon,
        "tmin": round(float(tmin)) if tmin is not None else None,
        "tmax": round(float(tmax)) if tmax is not None else None,
        "updated": time.strftime("%H:%M"),
    }
    WEATHER_CACHE[city] = (now, result)
    return result


class ClockHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT_DIR, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def end_headers(self):
        if self.path.endswith(".appcache"):
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def guess_type(self, path):
        if path.endswith(".appcache"):
            return "text/cache-manifest"
        return super().guess_type(path)

    def _json(self, obj):
        payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def _tasks(self):
        p = os.path.join(ROOT_DIR, "tasks.json")
        try:
            with open(p, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {"tasks": []}

    def _save_tasks(self, data):
        p = os.path.join(ROOT_DIR, "tasks.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path != "/api/tasks":
            self.send_response(404)
            self.end_headers()
            return
        n = int(self.headers.get("Content-Length") or 0)
        try:
            body = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
        except Exception:
            body = {}
        data = self._tasks()
        tasks = data.get("tasks", [])
        act = body.get("action")
        if act == "toggle":
            for t in tasks:
                if t.get("id") == body.get("id"):
                    t["done"] = not t.get("done", False)
        elif act == "add" and body.get("title"):
            tasks.append({
                "id": int(time.time() * 1000),
                "title": str(body["title"])[:60],
                "pri": body.get("pri", "中"),
                "done": False,
                "progress": 0,
            })
        elif act == "update":
            for t in tasks:
                if t.get("id") == body.get("id"):
                    for k in ("title", "pri", "done", "progress"):
                        if k in body:
                            t[k] = body[k]
        data["tasks"] = tasks
        self._save_tasks(data)
        self._json(data)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/tasks":
            self._json(self._tasks())
            return
        if parsed.path == "/api/weather":
            self._json(fetch_weather())
            return
        super().do_GET()


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    cfg = load_config()
    port = int(cfg["port"])
    print(f"LegacyApple-FlipClock v4.0 running on http://0.0.0.0:{port}", flush=True)
    print(f"  - iPad / Tablet:  http://<YOUR-LAN-IP>:{port}/", flush=True)
    print(f"  - iPhone 5C / SE: http://<YOUR-LAN-IP>:{port}/5c.html", flush=True)
    print(f"  - Weather City:   {cfg['city']} ({cfg['latitude']}, {cfg['longitude']})", flush=True)
    ThreadedHTTPServer(("0.0.0.0", port), ClockHandler).serve_forever()
