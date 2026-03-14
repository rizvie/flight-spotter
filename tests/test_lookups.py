from flight_spotter.lookups import (
    get_airline_info, airport_name, airport_country_code,
    country_flag, code_to_flag,
)


class TestGetAirlineInfo:
    def test_known_airline(self):
        prefix, name, iata = get_airline_info("QFA123")
        assert prefix == "QFA"
        assert name == "Qantas"
        assert iata == "QF"

    def test_unknown_airline(self):
        prefix, name, iata = get_airline_info("XYZ999")
        assert prefix == "XYZ"
        assert name is None
        assert iata is None

    def test_short_callsign(self):
        assert get_airline_info("AB") == (None, None, None)

    def test_empty(self):
        assert get_airline_info("") == (None, None, None)
        assert get_airline_info(None) == (None, None, None)


class TestAirportName:
    def test_known(self):
        assert airport_name("YSSY") == "Sydney"
        assert airport_name("KLAX") == "Los Angeles"

    def test_unknown_passthrough(self):
        assert airport_name("ZZZZ") == "ZZZZ"

    def test_none(self):
        assert airport_name(None) is None


class TestAirportCountryCode:
    def test_two_char_prefix(self):
        assert airport_country_code("NZAA") == "NZ"
        assert airport_country_code("EGLL") == "GB"

    def test_one_char_prefix(self):
        assert airport_country_code("KLAX") == "US"
        assert airport_country_code("YSSY") == "AU"

    def test_none(self):
        assert airport_country_code(None) is None

    def test_short(self):
        assert airport_country_code("A") is None


class TestCountryFlag:
    def test_australia(self):
        flag = country_flag("Australia")
        assert flag is not None
        assert len(flag) == 2  # two unicode chars

    def test_unknown(self):
        assert country_flag("Atlantis") is None


class TestCodeToFlag:
    def test_au(self):
        flag = code_to_flag("AU")
        assert flag is not None

    def test_none(self):
        assert code_to_flag(None) is None

    def test_invalid(self):
        assert code_to_flag("X") is None
