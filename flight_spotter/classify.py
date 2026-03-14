"""Aircraft status classification based on position, altitude, and trajectory."""

from .geo import distance_km, bearing_from


def classify_aircraft(state, airport_lat, airport_lon):
    """Determine if an aircraft is landing, approaching, departing, etc."""
    lat, lon = state["lat"], state["lon"]
    alt = state["altitude"]
    vertical_rate = state["vertical_rate"]
    heading = state["heading"]

    dist_to_airport = distance_km(lat, lon, airport_lat, airport_lon)
    bearing_to_airport = bearing_from(lat, lon, airport_lat, airport_lon)

    if heading is not None:
        heading_diff = abs((heading - bearing_to_airport + 180) % 360 - 180)
        heading_toward_airport = heading_diff < 45
    else:
        heading_toward_airport = False

    if dist_to_airport < 2 and alt is not None and alt < 200:
        return "landed"
    elif (
        dist_to_airport < 15
        and alt is not None
        and alt < 3000
        and vertical_rate is not None
        and vertical_rate < -1
    ):
        return "landing"
    elif (
        dist_to_airport < 30
        and heading_toward_airport
        and alt is not None
        and alt < 5000
        and vertical_rate is not None
        and vertical_rate < 0
    ):
        return "approaching"
    elif vertical_rate is not None and vertical_rate > 2 and dist_to_airport < 15:
        return "departing"
    elif dist_to_airport < 30:
        return "nearby"
    else:
        return "transiting"
