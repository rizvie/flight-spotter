"""Flask blueprint for web routes."""

from flask import Blueprint, jsonify, render_template
from .config import get_config
from .opensky import fetch_aircraft, get_api_calls_today

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/api/aircraft")
def api_aircraft():
    cfg = get_config()
    aircraft = fetch_aircraft()
    return jsonify({
        "aircraft": aircraft,
        "airport": {
            "lat": cfg["airport"]["lat"],
            "lon": cfg["airport"]["lon"],
            "icao": cfg["airport"]["icao"],
            "name": cfg["airport"]["name"],
        },
        "location": {
            "lat": cfg["location"]["lat"],
            "lon": cfg["location"]["lon"],
            "name": cfg["location"]["name"],
            "balcony_bearing": cfg["balcony"]["bearing"],
            "balcony_fov": cfg["balcony"]["fov"],
        },
        "polling_interval": cfg["polling_interval"],
        "count": len(aircraft),
        "landing_count": sum(1 for a in aircraft if a["status"] in ("landing", "approaching")),
        "visible_count": sum(1 for a in aircraft if a.get("visible_from_balcony")),
        "api_calls_today": get_api_calls_today(),
    })
