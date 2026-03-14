# Flight Tracker

A real-time flight tracker web app that shows aircraft near your local airport. See what plane is flying over your balcony — with airline logos, aircraft photos, route info, and estimated landing times.

![Python](https://img.shields.io/badge/python-3.9+-blue) ![Flask](https://img.shields.io/badge/flask-3.1-green) ![License](https://img.shields.io/badge/license-MIT-grey)

## Features

- **Live aircraft map** — dark-themed Leaflet map with color-coded plane icons by status (landing, approaching, departing, nearby)
- **Balcony view detection** — configure your viewing direction and see which planes are visible from your window/balcony
- **Aircraft photos** — actual photos of each specific aircraft via Planespotters.net
- **Airline logos** — from Airhex, keyed by IATA code
- **Route info** — origin/destination cities with country flags (e.g. Singapore -> Sydney)
- **Aircraft details** — type (A320, B738), manufacturer, model, registration
- **Estimated landing time** — calculated from altitude, descent rate, and distance
- **API call tracking** — monitor your daily OpenSky API usage in the status bar

## Setup

### 1. Clone and install

```bash
git clone <repo-url>
cd flight-spotter
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure your location

Copy the example config and edit it with your details:

```bash
cp config.example.json config.json
```

Edit `config.json`:

```json
{
  "location": {
    "name": "My Place",
    "lat": 40.6892,
    "lon": -74.0445
  },
  "balcony": {
    "bearing": 180,
    "fov": 120
  },
  "airport": {
    "icao": "KJFK",
    "name": "JFK Airport",
    "lat": 40.6413,
    "lon": -73.7781
  },
  "polling_interval": 20,
  "port": 5555
}
```

| Field | Description |
|---|---|
| `location.name` | Label shown on the map for your position |
| `location.lat/lon` | Your coordinates (use Google Maps to find these) |
| `balcony.bearing` | Compass direction your window/balcony faces (0=N, 90=E, 180=S, 270=W) |
| `balcony.fov` | Field of view in degrees (120 is a good default) |
| `airport.icao` | ICAO code of your nearest airport (e.g. KJFK, EGLL, YSSY) |
| `airport.lat/lon` | Airport coordinates |
| `polling_interval` | Seconds between data refreshes |
| `port` | Local port for the web server |

### 3. Configure OpenSky credentials (optional but recommended)

Register a free account at [OpenSky Network](https://opensky-network.org) to get API credentials with higher rate limits.

```bash
cp credentials.example.json credentials.json
```

Edit `credentials.json` with your client ID and secret from the OpenSky dashboard.

Without credentials the app still works but is limited to ~100 API calls/day. With credentials you get ~4,000/day.

### 4. Run

```bash
source venv/bin/activate
python run.py
```

Open **http://localhost:5555** in your browser.

### 5. Run tests

```bash
python -m pytest tests/ -v
```

## Project structure

```
flight_spotter/
  __init__.py      # App factory (create_app)
  config.py        # Config and credentials loading
  auth.py          # OAuth2 token management, API call tracking
  opensky.py       # OpenSky API client, aircraft assembly
  enrichment.py    # Metadata, route, and photo lookups
  classify.py      # Aircraft status classification
  geo.py           # Haversine distance, bearing, visibility
  lookups.py       # Airline, airport, and country lookup tables
  routes.py        # Flask blueprint (web routes)
  templates/       # HTML frontend
tests/             # Pytest test suite
run.py             # Entry point
```

## How it works

The app pulls live aircraft positions from the [OpenSky Network API](https://opensky-network.org), then enriches each aircraft with:

- **Aircraft metadata** (type, registration, model) from OpenSky's metadata endpoint
- **Route data** (origin/destination) from OpenSky's routes endpoint
- **Aircraft photos** from [Planespotters.net](https://www.planespotters.net) (free, no auth required)
- **Airline logos** from [Airhex](https://www.airhex.com)

All enrichment data is cached in memory per aircraft, so each plane only triggers lookups once per session.

## API usage

| Polling interval | Calls/day (states only) | With credentials? |
|---|---|---|
| 10s | 8,640 | No |
| 20s | 4,320 | Borderline |
| 30s | 2,880 | Yes |
| 60s | 1,440 | Yes |

The `polling_interval` in your config controls this. Additional calls are made for aircraft metadata and routes, but these are cached and only happen on first sight of each aircraft.

Planespotters.net photo lookups are separate and don't count against OpenSky limits.

## Layout

| Panel | Content |
|---|---|
| **Left** | "Visible From Balcony" — detailed cards with photos for aircraft in your field of view |
| **Center** | Live map with plane icons, viewing cone, and airport markers |
| **Right** | All tracked aircraft list with route, altitude, speed, and type |

## Data sources

- [OpenSky Network](https://opensky-network.org) — live aircraft positions, metadata, routes
- [Planespotters.net](https://www.planespotters.net) — aircraft photos
- [Airhex](https://www.airhex.com) — airline logos
- [CARTO](https://carto.com) — dark map tiles

## License

MIT
