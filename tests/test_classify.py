from flight_spotter.classify import classify_aircraft

AIRPORT_LAT = -33.9461
AIRPORT_LON = 151.1772


def make_state(lat, lon, altitude=1000, heading=0, vertical_rate=0, velocity=100):
    return {
        "lat": lat, "lon": lon, "altitude": altitude,
        "heading": heading, "vertical_rate": vertical_rate, "velocity": velocity,
    }


class TestClassifyAircraft:
    def test_landed(self):
        state = make_state(AIRPORT_LAT, AIRPORT_LON, altitude=50, vertical_rate=-1)
        assert classify_aircraft(state, AIRPORT_LAT, AIRPORT_LON) == "landed"

    def test_landing(self):
        # 10km out, 2000m altitude, descending
        state = make_state(-33.86, 151.18, altitude=2000, vertical_rate=-3, heading=180)
        assert classify_aircraft(state, AIRPORT_LAT, AIRPORT_LON) == "landing"

    def test_approaching(self):
        # 25km out, 4000m, heading toward airport, slight descent
        state = make_state(-33.75, 151.20, altitude=4000, vertical_rate=-0.5, heading=200)
        assert classify_aircraft(state, AIRPORT_LAT, AIRPORT_LON) == "approaching"

    def test_departing(self):
        # Close to airport, climbing
        state = make_state(-33.93, 151.18, altitude=1500, vertical_rate=5, heading=0)
        assert classify_aircraft(state, AIRPORT_LAT, AIRPORT_LON) == "departing"

    def test_nearby(self):
        # Within 30km but not matching other criteria
        state = make_state(-33.85, 151.30, altitude=8000, vertical_rate=0, heading=90)
        assert classify_aircraft(state, AIRPORT_LAT, AIRPORT_LON) == "nearby"

    def test_transiting(self):
        # Far from airport
        state = make_state(-33.5, 151.5, altitude=10000, vertical_rate=0, heading=90)
        assert classify_aircraft(state, AIRPORT_LAT, AIRPORT_LON) == "transiting"
