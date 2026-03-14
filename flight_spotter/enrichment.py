"""Aircraft data enrichment — metadata, routes, and photos from external APIs."""

import logging
import requests

from .config import OPENSKY_API
from .auth import get_access_token, track_api_call

logger = logging.getLogger(__name__)

_aircraft_meta_cache = {}
_route_cache = {}
_photo_cache = {}


def fetch_aircraft_meta(icao24):
    """Fetch aircraft metadata (type, registration) from OpenSky."""
    if icao24 in _aircraft_meta_cache:
        return _aircraft_meta_cache[icao24]

    try:
        headers = {}
        token = get_access_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"
        resp = requests.get(
            f"{OPENSKY_API}/metadata/aircraft/icao/{icao24}",
            headers=headers,
            timeout=5,
        )
        if resp.status_code == 200:
            track_api_call()
            meta = resp.json()
            result = {
                "registration": meta.get("registration"),
                "type_code": meta.get("typecode"),
                "manufacturer": meta.get("manufacturerName") or meta.get("manufacturericao"),
                "model": meta.get("model"),
                "operator": meta.get("operatorIcao") or meta.get("owner"),
            }
            _aircraft_meta_cache[icao24] = result
            logger.debug("Metadata for %s: %s", icao24, result.get("type_code"))
            return result
    except requests.RequestException as e:
        logger.warning("Failed to fetch metadata for %s: %s", icao24, e)

    _aircraft_meta_cache[icao24] = None
    return None


def fetch_route(callsign):
    """Fetch route (origin/destination) for a callsign from OpenSky."""
    if not callsign:
        return None
    if callsign in _route_cache:
        return _route_cache[callsign]

    try:
        headers = {}
        token = get_access_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"
        resp = requests.get(
            f"{OPENSKY_API}/routes",
            params={"callsign": callsign},
            headers=headers,
            timeout=5,
        )
        if resp.status_code == 200:
            track_api_call()
            data = resp.json()
            route = data.get("route", [])
            result = {
                "origin": route[0] if len(route) > 0 else None,
                "destination": route[-1] if len(route) > 0 else None,
                "via": route[1:-1] if len(route) > 2 else [],
                "flight_number": data.get("flightNumber"),
                "operator_iata": data.get("operatorIata"),
            }
            _route_cache[callsign] = result
            logger.debug("Route for %s: %s", callsign, result)
            return result
    except requests.RequestException as e:
        logger.warning("Failed to fetch route for %s: %s", callsign, e)

    _route_cache[callsign] = None
    return None


def fetch_photo(icao24):
    """Fetch aircraft photo URL from planespotters.net (free, no auth)."""
    if icao24 in _photo_cache:
        return _photo_cache[icao24]

    try:
        resp = requests.get(
            f"https://api.planespotters.net/pub/photos/hex/{icao24}",
            timeout=5,
        )
        if resp.status_code == 200:
            data = resp.json()
            photos = data.get("photos", [])
            if photos:
                photo = photos[0]
                result = {
                    "thumbnail": photo.get("thumbnail_large", {}).get("src")
                        or photo.get("thumbnail", {}).get("src"),
                    "photographer": photo.get("photographer"),
                    "link": photo.get("link"),
                }
                _photo_cache[icao24] = result
                return result
    except requests.RequestException as e:
        logger.warning("Failed to fetch photo for %s: %s", icao24, e)

    _photo_cache[icao24] = None
    return None
