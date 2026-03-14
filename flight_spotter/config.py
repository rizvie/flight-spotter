import json
import logging
import os

logger = logging.getLogger(__name__)

_config = None
_credentials_path = None

OPENSKY_API = "https://opensky-network.org/api"
OPENSKY_TOKEN_URL = "https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token"


def load_config(config_path=None):
    global _config, _credentials_path

    if config_path is None:
        config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    _credentials_path = os.path.join(os.path.dirname(config_path), "credentials.json")

    try:
        with open(config_path) as f:
            _config = json.load(f)
    except FileNotFoundError:
        logger.error("config.json not found at %s. Copy config.example.json to config.json and edit it.", config_path)
        raise SystemExit(1)

    # Compute bounding box from airport coords
    airport = _config["airport"]
    _config["bbox"] = {
        "lamin": airport["lat"] - 0.2,
        "lamax": airport["lat"] + 0.25,
        "lomin": airport["lon"] - 0.28,
        "lomax": airport["lon"] + 0.28,
    }
    _config.setdefault("polling_interval", 20)
    _config.setdefault("port", 5555)

    logger.info("Config loaded: %s near %s (%s)", _config["location"]["name"], airport["name"], airport["icao"])
    return _config


def get_config():
    if _config is None:
        raise RuntimeError("Config not loaded. Call load_config() first.")
    return _config


def load_credentials():
    try:
        with open(_credentials_path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.warning("Could not load credentials.json: %s", e)
        return None
