import json
import os
from unittest.mock import patch

import pytest

from flight_spotter import create_app


@pytest.fixture
def test_config(tmp_path):
    config = {
        "location": {"name": "Test Place", "lat": -33.9, "lon": 151.2},
        "balcony": {"bearing": 280, "fov": 120},
        "airport": {"icao": "YSSY", "name": "Sydney Airport", "lat": -33.9461, "lon": 151.1772},
        "polling_interval": 30,
        "port": 5555,
    }
    config_path = tmp_path / "config.json"
    config_path.write_text(json.dumps(config))
    return str(config_path)


@pytest.fixture
def client(test_config):
    app = create_app(config_path=test_config)
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


class TestIndexRoute:
    def test_returns_html(self, client):
        resp = client.get("/")
        assert resp.status_code == 200
        assert b"Flight Tracker" in resp.data


class TestApiAircraftRoute:
    @patch("flight_spotter.routes.fetch_aircraft")
    def test_structure(self, mock_fetch, client):
        mock_fetch.return_value = []
        resp = client.get("/api/aircraft")
        assert resp.status_code == 200
        data = resp.get_json()
        assert "aircraft" in data
        assert "airport" in data
        assert "location" in data
        assert "polling_interval" in data
        assert "count" in data
        assert data["count"] == 0

    @patch("flight_spotter.routes.fetch_aircraft")
    def test_with_aircraft(self, mock_fetch, client):
        mock_fetch.return_value = [
            {"status": "landing", "visible_from_balcony": True},
            {"status": "nearby", "visible_from_balcony": False},
        ]
        resp = client.get("/api/aircraft")
        data = resp.get_json()
        assert data["count"] == 2
        assert data["landing_count"] == 1
        assert data["visible_count"] == 1
