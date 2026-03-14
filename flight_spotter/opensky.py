"""OpenSky Network API client — token management, state fetching, and aircraft assembly."""

import logging
import time

import requests

from .auth import get_access_token, track_api_call, get_api_calls_today
from .config import OPENSKY_API, get_config
from .classify import classify_aircraft
from .enrichment import fetch_aircraft_meta, fetch_route, fetch_photo
from .geo import distance_km, is_visible, estimate_landing_minutes
from .lookups import (
    get_airline_info, airport_name, airport_country_code,
    country_flag, code_to_flag,
)

logger = logging.getLogger(__name__)

_cache = {"data": None, "timestamp": 0}


def fetch_aircraft():
    """Fetch live aircraft from OpenSky Network and enrich with metadata."""
    cfg = get_config()
    cache_ttl = cfg["polling_interval"]
    airport_lat = cfg["airport"]["lat"]
    airport_lon = cfg["airport"]["lon"]
    location_lat = cfg["location"]["lat"]
    location_lon = cfg["location"]["lon"]
    balcony_bearing = cfg["balcony"]["bearing"]
    balcony_fov = cfg["balcony"]["fov"]
    bbox = cfg["bbox"]

    now = time.time()
    if _cache["data"] is not None and (now - _cache["timestamp"]) < cache_ttl:
        return _cache["data"]

    try:
        headers = {}
        token = get_access_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"
        resp = requests.get(
            f"{OPENSKY_API}/states/all",
            params=bbox,
            headers=headers,
            timeout=10,
        )
        resp.raise_for_status()
        track_api_call()
        data = resp.json()
    except requests.RequestException as e:
        logger.warning("OpenSky API error: %s", e)
        if _cache["data"] is not None:
            return _cache["data"]
        return []

    if not data.get("states"):
        _cache["data"] = []
        _cache["timestamp"] = now
        return []

    aircraft = []
    for s in data["states"]:
        if len(s) < 17 or s[6] is None or s[5] is None:
            continue

        state = {
            "icao24": s[0].strip(),
            "callsign": (s[1] or "").strip(),
            "country": s[2],
            "lat": s[6],
            "lon": s[5],
            "altitude": s[7],
            "on_ground": s[8],
            "velocity": s[9],
            "heading": s[10],
            "vertical_rate": s[11],
            "geo_altitude": s[13],
            "squawk": s[14],
        }

        state["dist_to_airport_km"] = round(
            distance_km(state["lat"], state["lon"], airport_lat, airport_lon), 1
        )
        state["dist_to_location_km"] = round(
            distance_km(state["lat"], state["lon"], location_lat, location_lon), 1
        )
        state["status"] = "on_ground" if state["on_ground"] else classify_aircraft(state, airport_lat, airport_lon)

        if state["on_ground"] or not state["velocity"] or state["velocity"] < 1:
            continue

        # Unit conversions
        state["altitude_ft"] = round(state["altitude"] * 3.28084) if state["altitude"] is not None else None
        state["velocity_kts"] = round(state["velocity"] * 1.94384) if state["velocity"] is not None else None
        state["vertical_rate_fpm"] = round(state["vertical_rate"] * 196.85) if state["vertical_rate"] is not None else None

        # Airline info
        icao_prefix, airline_name, iata_code = get_airline_info(state["callsign"])
        state["airline_icao"] = icao_prefix
        state["airline_name"] = airline_name
        state["airline_iata"] = iata_code

        # Aircraft metadata
        meta = fetch_aircraft_meta(state["icao24"])
        if meta:
            state["registration"] = meta.get("registration")
            state["aircraft_type"] = meta.get("type_code")
            state["manufacturer"] = meta.get("manufacturer")
            state["model"] = meta.get("model")
        else:
            state["registration"] = state["aircraft_type"] = state["manufacturer"] = state["model"] = None

        # Route info
        route = fetch_route(state["callsign"])
        if route:
            state["origin_icao"] = route.get("origin")
            state["origin"] = airport_name(route.get("origin"))
            state["destination_icao"] = route.get("destination")
            state["destination"] = airport_name(route.get("destination"))
            state["flight_number"] = route.get("flight_number")
            state["operator_iata"] = route.get("operator_iata")
            if not iata_code and route.get("operator_iata"):
                state["airline_iata"] = route["operator_iata"]
        else:
            state["origin_icao"] = state["origin"] = state["destination_icao"] = None
            state["destination"] = state["flight_number"] = state["operator_iata"] = None

        # ETA
        if state["status"] in ("landing", "approaching"):
            state["eta_minutes"] = estimate_landing_minutes(
                state["dist_to_airport_km"], state["velocity"],
                state["altitude"], state["vertical_rate"],
            )
        else:
            state["eta_minutes"] = None

        # Visibility
        state["visible_from_balcony"] = is_visible(
            state["lat"], state["lon"], location_lat, location_lon,
            balcony_bearing, balcony_fov,
        )

        # Flags
        state["country_flag"] = country_flag(state["country"])
        state["origin_flag"] = code_to_flag(airport_country_code(state.get("origin_icao")))
        state["destination_flag"] = code_to_flag(airport_country_code(state.get("destination_icao")))

        # Photo
        photo = fetch_photo(state["icao24"])
        if photo:
            state["photo_url"] = photo.get("thumbnail")
            state["photo_credit"] = photo.get("photographer")
            state["photo_link"] = photo.get("link")
        else:
            state["photo_url"] = state["photo_credit"] = state["photo_link"] = None

        aircraft.append(state)

    status_order = {"landing": 0, "approaching": 1, "departing": 2, "nearby": 3, "transiting": 4, "on_ground": 5, "landed": 5}
    aircraft.sort(key=lambda a: (status_order.get(a["status"], 9), a["dist_to_airport_km"]))

    _cache["data"] = aircraft
    _cache["timestamp"] = now
    logger.info("Fetched %d aircraft (%d in view)", len(aircraft), sum(1 for a in aircraft if a.get("visible_from_balcony")))
    return aircraft
