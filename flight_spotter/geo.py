"""Geospatial calculations — haversine distance, bearing, visibility."""

import math


def distance_km(lat1, lon1, lat2, lon2):
    """Haversine distance between two points in km."""
    r = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def bearing_from(lat1, lon1, lat2, lon2):
    """Bearing from point 1 to point 2 in degrees (0-360)."""
    dlon = math.radians(lon2 - lon1)
    lat1_r, lat2_r = math.radians(lat1), math.radians(lat2)
    x = math.sin(dlon) * math.cos(lat2_r)
    y = math.cos(lat1_r) * math.sin(lat2_r) - math.sin(lat1_r) * math.cos(
        lat2_r
    ) * math.cos(dlon)
    return (math.degrees(math.atan2(x, y)) + 360) % 360


def is_visible(aircraft_lat, aircraft_lon, observer_lat, observer_lon, bearing, fov):
    """Check if an aircraft is within a viewing cone."""
    ac_bearing = bearing_from(observer_lat, observer_lon, aircraft_lat, aircraft_lon)
    half_fov = fov / 2
    min_bearing = (bearing - half_fov + 360) % 360
    max_bearing = (bearing + half_fov + 360) % 360

    if min_bearing <= max_bearing:
        return min_bearing <= ac_bearing <= max_bearing
    else:
        return ac_bearing >= min_bearing or ac_bearing <= max_bearing


def estimate_landing_minutes(dist_km, velocity_ms, altitude_m, vertical_rate_ms):
    """Estimate minutes until landing based on current trajectory."""
    if not all(v is not None for v in [dist_km, velocity_ms, altitude_m]):
        return None
    if velocity_ms < 10:
        return None

    if vertical_rate_ms is not None and vertical_rate_ms < -0.5 and altitude_m > 50:
        minutes_by_alt = (altitude_m / abs(vertical_rate_ms)) / 60
        return round(minutes_by_alt, 1)

    minutes_by_dist = (dist_km * 1000 / velocity_ms) / 60
    return round(minutes_by_dist, 1)
