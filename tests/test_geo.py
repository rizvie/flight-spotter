from flight_spotter.geo import distance_km, bearing_from, is_visible, estimate_landing_minutes


class TestDistanceKm:
    def test_same_point(self):
        assert distance_km(-33.9, 151.2, -33.9, 151.2) == 0

    def test_sydney_to_melbourne(self):
        dist = distance_km(-33.8688, 151.2093, -37.8136, 144.9631)
        assert 700 < dist < 730

    def test_symmetry(self):
        d1 = distance_km(0, 0, 10, 10)
        d2 = distance_km(10, 10, 0, 0)
        assert abs(d1 - d2) < 0.001


class TestBearingFrom:
    def test_due_north(self):
        b = bearing_from(0, 0, 10, 0)
        assert abs(b - 0) < 1

    def test_due_east(self):
        b = bearing_from(0, 0, 0, 10)
        assert abs(b - 90) < 1

    def test_due_south(self):
        b = bearing_from(10, 0, 0, 0)
        assert abs(b - 180) < 1

    def test_due_west(self):
        b = bearing_from(0, 10, 0, 0)
        assert abs(b - 270) < 1


class TestIsVisible:
    def test_directly_in_front(self):
        # Observer at origin, looking north (0 deg), aircraft due north
        assert is_visible(1, 0, 0, 0, 0, 120) is True

    def test_behind(self):
        # Observer looking north, aircraft due south
        assert is_visible(-1, 0, 0, 0, 0, 120) is False

    def test_edge_of_fov(self):
        # Looking east (90), FOV 90 -> visible from 45 to 135
        # Aircraft at bearing ~90 (due east)
        assert is_visible(0, 1, 0, 0, 90, 90) is True

    def test_wrap_around_360(self):
        # Looking NNW (350 deg), FOV 40 -> 330 to 10
        # Aircraft at bearing ~355 should be visible
        assert is_visible(1, -0.1, 0, 0, 350, 40) is True

    def test_wrap_around_not_visible(self):
        # Looking NNW (350 deg), FOV 40 -> 330 to 10
        # Aircraft due east (~90) should NOT be visible
        assert is_visible(0, 1, 0, 0, 350, 40) is False

    def test_west_facing_balcony(self):
        # Simulates the real config: bearing 280, fov 120 -> 220 to 340
        # Aircraft to the west should be visible
        assert is_visible(0, -1, 0, 0, 280, 120) is True
        # Aircraft to the east should not
        assert is_visible(0, 1, 0, 0, 280, 120) is False


class TestEstimateLandingMinutes:
    def test_descending(self):
        # 1000m altitude, descending at 5 m/s -> ~3.3 min
        result = estimate_landing_minutes(10, 80, 1000, -5)
        assert result is not None
        assert abs(result - 3.3) < 0.1

    def test_level_flight(self):
        # Not descending, 20km at 100 m/s -> ~3.3 min
        result = estimate_landing_minutes(20, 100, 3000, 0)
        assert result is not None
        assert abs(result - 3.3) < 0.1

    def test_too_slow(self):
        assert estimate_landing_minutes(10, 5, 1000, -2) is None

    def test_missing_data(self):
        assert estimate_landing_minutes(10, None, 1000, -2) is None
        assert estimate_landing_minutes(None, 80, 1000, -2) is None
