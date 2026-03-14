"""OpenSky OAuth2 token management and API call tracking."""

import datetime
import logging
import time

import requests

from .config import OPENSKY_TOKEN_URL, load_credentials

logger = logging.getLogger(__name__)

_token_cache = {"access_token": None, "expires_at": 0}
_api_stats = {"calls": 0, "day": None}


def get_access_token():
    """Get a valid OAuth2 access token, refreshing if needed."""
    now = time.time()
    if _token_cache["access_token"] and now < _token_cache["expires_at"] - 30:
        return _token_cache["access_token"]

    creds = load_credentials()
    if not creds:
        return None

    try:
        resp = requests.post(
            OPENSKY_TOKEN_URL,
            data={
                "grant_type": "client_credentials",
                "client_id": creds["clientId"],
                "client_secret": creds["clientSecret"],
            },
            timeout=10,
        )
        resp.raise_for_status()
        token_data = resp.json()
        _token_cache["access_token"] = token_data["access_token"]
        _token_cache["expires_at"] = now + token_data.get("expires_in", 300)
        logger.info("OAuth2 token acquired, expires in %ss", token_data.get("expires_in", "?"))
        return _token_cache["access_token"]
    except requests.RequestException as e:
        logger.warning("OAuth2 token error: %s", e)
        return None


def track_api_call():
    """Track daily API call count."""
    today = datetime.date.today().isoformat()
    if _api_stats["day"] != today:
        _api_stats["calls"] = 0
        _api_stats["day"] = today
    _api_stats["calls"] += 1


def get_api_calls_today():
    return _api_stats.get("calls", 0)
