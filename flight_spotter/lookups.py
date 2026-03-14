"""Static lookup tables for airlines, airports, and country codes."""

AIRLINES = {
    # Australia / NZ / Pacific
    "QFA": ("Qantas", "QF"),
    "QJE": ("QantasLink", "QF"),
    "QLK": ("QantasLink", "QF"),
    "VOZ": ("Virgin Australia", "VA"),
    "JST": ("Jetstar", "JQ"),
    "JTE": ("Jetstar", "JQ"),
    "RXA": ("Rex Airlines", "ZL"),
    "LNK": ("Link Airways", "FC"),
    "PNW": ("Pelican Airlines", "PE"),
    "FWA": ("Fly Wollongong", "FW"),
    "CBJ": ("Capital Blue Jet", "CB"),
    "ANZ": ("Air New Zealand", "NZ"),
    "FJI": ("Fiji Airways", "FJ"),
    "ANO": ("Air Niugini", "PX"),
    "SOL": ("Solomon Airlines", "IE"),
    "NGA": ("Niugini Air", "ON"),
    # Asia
    "SIA": ("Singapore Airlines", "SQ"),
    "SCO": ("Scoot", "TR"),
    "SLK": ("Silk Air", "MI"),
    "CPA": ("Cathay Pacific", "CX"),
    "HDA": ("Cathay Pacific", "CX"),
    "THA": ("Thai Airways", "TG"),
    "MAS": ("Malaysia Airlines", "MH"),
    "AXM": ("AirAsia X", "D7"),
    "AXB": ("Air India Express", "IX"),
    "GAR": ("Garuda Indonesia", "GA"),
    "LNI": ("Lion Air", "JT"),
    "BTK": ("Batik Air", "ID"),
    "CEB": ("Cebu Pacific", "5J"),
    "PAL": ("Philippine Airlines", "PR"),
    "VNM": ("Vietnam Airlines", "VN"),
    "VJC": ("VietJet Air", "VJ"),
    "TGW": ("Tiger Airways", "TR"),
    # China / Taiwan / Hong Kong
    "CCA": ("Air China", "CA"),
    "CES": ("China Eastern", "MU"),
    "CSN": ("China Southern", "CZ"),
    "CHH": ("Hainan Airlines", "HU"),
    "CXA": ("Xiamen Airlines", "MF"),
    "CSZ": ("Shenzhen Airlines", "ZH"),
    "CDC": ("Sichuan Airlines", "3U"),
    "GCR": ("Tianjin Airlines", "GS"),
    "CSC": ("Shandong Airlines", "SC"),
    "CAO": ("Air China Cargo", "CA"),
    "EVA": ("EVA Air", "BR"),
    "CAL": ("China Airlines", "CI"),
    "TTW": ("Tigerair Taiwan", "IT"),
    "SJX": ("Starlux Airlines", "JX"),
    "HKE": ("HK Express", "UO"),
    "HKC": ("Hong Kong Air Cargo", "RH"),
    # Japan / Korea
    "ANA": ("All Nippon Airways", "NH"),
    "JAL": ("Japan Airlines", "JL"),
    "APJ": ("Peach Aviation", "MM"),
    "JJP": ("Jetstar Japan", "GK"),
    "SJO": ("Spring Japan", "IJ"),
    "ADO": ("Air Do", "HD"),
    "SKY": ("Skymark Airlines", "BC"),
    "KAL": ("Korean Air", "KE"),
    "AAR": ("Asiana Airlines", "OZ"),
    "JNA": ("Jin Air", "LJ"),
    "TWB": ("T'way Air", "TW"),
    "JJA": ("Jeju Air", "7C"),
    "ABL": ("Air Busan", "BX"),
    "ESR": ("Eastar Jet", "ZE"),
    # Middle East
    "UAE": ("Emirates", "EK"),
    "ETD": ("Etihad", "EY"),
    "QTR": ("Qatar Airways", "QR"),
    "SVA": ("Saudia", "SV"),
    "GFA": ("Gulf Air", "GF"),
    "OMA": ("Oman Air", "WY"),
    "RJA": ("Royal Jordanian", "RJ"),
    "MEA": ("Middle East Airlines", "ME"),
    "FDB": ("flydubai", "FZ"),
    "AXB": ("Air India Express", "IX"),
    # India / Subcontinent
    "AIC": ("Air India", "AI"),
    "IGO": ("IndiGo", "6E"),
    "SEJ": ("SpiceJet", "SG"),
    "ALK": ("SriLankan Airlines", "UL"),
    "BGA": ("Biman Bangladesh", "BG"),
    "PIA": ("Pakistan International", "PK"),
    # Europe
    "BAW": ("British Airways", "BA"),
    "VIR": ("Virgin Atlantic", "VS"),
    "EZY": ("easyJet", "U2"),
    "RYR": ("Ryanair", "FR"),
    "AFR": ("Air France", "AF"),
    "DLH": ("Lufthansa", "LH"),
    "EWG": ("Eurowings", "EW"),
    "KLM": ("KLM", "KL"),
    "IBE": ("Iberia", "IB"),
    "VLG": ("Vueling", "VY"),
    "SAS": ("SAS", "SK"),
    "FIN": ("Finnair", "AY"),
    "AUA": ("Austrian Airlines", "OS"),
    "SWR": ("Swiss", "LX"),
    "TAP": ("TAP Air Portugal", "TP"),
    "LOT": ("LOT Polish", "LO"),
    "CSA": ("Czech Airlines", "OK"),
    "THY": ("Turkish Airlines", "TK"),
    "AEE": ("Aegean Airlines", "A3"),
    "SBI": ("S7 Airlines", "S7"),
    "AFL": ("Aeroflot", "SU"),
    "ICE": ("Icelandair", "FI"),
    "NAX": ("Norwegian", "DY"),
    "WZZ": ("Wizz Air", "W6"),
    "EIN": ("Aer Lingus", "EI"),
    # Americas
    "AAL": ("American Airlines", "AA"),
    "UAL": ("United Airlines", "UA"),
    "DAL": ("Delta Air Lines", "DL"),
    "SWA": ("Southwest Airlines", "WN"),
    "JBU": ("JetBlue", "B6"),
    "NKS": ("Spirit Airlines", "NK"),
    "FFT": ("Frontier Airlines", "F9"),
    "ASA": ("Alaska Airlines", "AS"),
    "HAL": ("Hawaiian Airlines", "HA"),
    "ACA": ("Air Canada", "AC"),
    "WJA": ("WestJet", "WS"),
    "AVA": ("Avianca", "AV"),
    "LAN": ("LATAM", "LA"),
    "TAM": ("LATAM Brasil", "JJ"),
    "GLO": ("GOL", "G3"),
    "ARG": ("Aerolineas Argentinas", "AR"),
    "CMP": ("Copa Airlines", "CM"),
    "AMX": ("Aeromexico", "AM"),
    # Cargo
    "FDX": ("FedEx", "FX"),
    "UPS": ("UPS Airlines", "5X"),
    "GTI": ("Atlas Air", "5Y"),
    "CLX": ("Cargolux", "CV"),
    "ABD": ("Air Atlanta Icelandic", "CC"),
}

AIRPORTS = {
    "YSSY": "Sydney", "YMML": "Melbourne", "YBBN": "Brisbane", "YPAD": "Adelaide",
    "YPPH": "Perth", "YSCB": "Canberra", "YBCS": "Cairns", "YBCG": "Gold Coast",
    "YBTL": "Townsville", "YSRI": "Richmond", "YMHB": "Hobart", "YMEN": "Essendon",
    "YMAV": "Avalon", "YSNW": "Nowra", "YWLM": "Newcastle", "YSBK": "Bankstown",
    "NZAA": "Auckland", "NZWN": "Wellington", "NZCH": "Christchurch", "NZQN": "Queenstown",
    "WSSS": "Singapore", "VHHH": "Hong Kong", "WIII": "Jakarta", "RPLL": "Manila",
    "VTBS": "Bangkok", "WMKK": "Kuala Lumpur", "VDPP": "Phnom Penh", "VVNB": "Hanoi",
    "VVTS": "Ho Chi Minh", "WADD": "Bali", "ZUUU": "Chengdu", "ZSPD": "Shanghai",
    "ZBAA": "Beijing", "ZGGG": "Guangzhou", "VABB": "Mumbai", "VIDP": "Delhi",
    "OMDB": "Dubai", "OMAA": "Abu Dhabi", "OTHH": "Doha",
    "RJTT": "Tokyo Haneda", "RJAA": "Tokyo Narita", "RJBB": "Osaka",
    "RKSI": "Seoul Incheon", "RCTP": "Taipei",
    "EGLL": "London Heathrow", "LFPG": "Paris CDG", "EDDF": "Frankfurt",
    "EHAM": "Amsterdam", "LEMD": "Madrid",
    "KLAX": "Los Angeles", "KJFK": "New York JFK", "KSFO": "San Francisco",
    "KORD": "Chicago", "PHNL": "Honolulu", "KDFW": "Dallas",
    "NFFN": "Fiji Nadi", "AYPY": "Port Moresby", "ANAU": "Nauru",
}

COUNTRY_CODES = {
    "Australia": "AU", "New Zealand": "NZ", "Singapore": "SG", "Japan": "JP",
    "China": "CN", "South Korea": "KR", "Republic of Korea": "KR",
    "United States": "US", "United Kingdom": "GB", "France": "FR",
    "Germany": "DE", "Netherlands": "NL", "Spain": "ES", "Italy": "IT",
    "Canada": "CA", "India": "IN", "Indonesia": "ID", "Malaysia": "MY",
    "Thailand": "TH", "Philippines": "PH", "Vietnam": "VN",
    "United Arab Emirates": "AE", "Qatar": "QA", "Saudi Arabia": "SA",
    "Taiwan": "TW", "Hong Kong": "HK", "Fiji": "FJ",
    "Papua New Guinea": "PG", "Chile": "CL", "Brazil": "BR", "Mexico": "MX",
    "Ireland": "IE", "Switzerland": "CH", "Sweden": "SE", "Norway": "NO",
    "Denmark": "DK", "Finland": "FI", "Turkey": "TR", "Israel": "IL",
    "Russia": "RU", "Pakistan": "PK", "Bangladesh": "BD", "Sri Lanka": "LK",
    "Cambodia": "KH", "Laos": "LA", "Myanmar": "MM",
}

AIRPORT_COUNTRY = {
    "Y": "AU",
    "NZ": "NZ",
    "WS": "SG", "WI": "ID", "WM": "MY", "WA": "ID", "WB": "MY",
    "VT": "TH", "VH": "HK", "VV": "VN", "VD": "KH", "RP": "PH",
    "VL": "LA", "VY": "MM", "VA": "IN", "VI": "IN", "VO": "IN",
    "ZS": "CN", "ZB": "CN", "ZU": "CN", "ZG": "CN", "ZH": "CN",
    "RC": "TW", "RJ": "JP", "RK": "KR",
    "OM": "AE", "OT": "QA", "OE": "SA", "OI": "IR", "OB": "BH",
    "EG": "GB", "EI": "IE", "EH": "NL", "ED": "DE", "LF": "FR",
    "LI": "IT", "LE": "ES", "LS": "CH", "LO": "AT", "EB": "BE",
    "EK": "DK", "EN": "NO", "ES": "SE", "EF": "FI", "EP": "PL",
    "LT": "TR",
    "K": "US", "C": "CA", "M": "MX",
    "PH": "US",
    "NF": "FJ", "AY": "PG", "AN": "NR",
    "SB": "BR", "SC": "CL", "SK": "CO",
    "FA": "ZA",
}


def get_airline_info(callsign):
    """Extract airline name and IATA code from ICAO callsign prefix."""
    if not callsign or len(callsign) < 3:
        return None, None, None
    prefix = callsign[:3]
    if prefix in AIRLINES:
        name, iata = AIRLINES[prefix]
        return prefix, name, iata
    return prefix, None, None


def airport_name(icao):
    """Get friendly airport name from ICAO code."""
    if not icao:
        return None
    return AIRPORTS.get(icao, icao)


def airport_country_code(icao):
    """Get ISO country code from ICAO airport code."""
    if not icao or len(icao) < 2:
        return None
    return AIRPORT_COUNTRY.get(icao[:2]) or AIRPORT_COUNTRY.get(icao[0])


def country_flag(country_name):
    """Convert country name to flag emoji unicode."""
    code = COUNTRY_CODES.get(country_name)
    if not code or len(code) != 2:
        return None
    return chr(0x1F1E6 + ord(code[0]) - ord('A')) + chr(0x1F1E6 + ord(code[1]) - ord('A'))


def code_to_flag(iso_code):
    """Convert 2-letter ISO country code to flag emoji."""
    if not iso_code or len(iso_code) != 2:
        return None
    return chr(0x1F1E6 + ord(iso_code[0]) - ord('A')) + chr(0x1F1E6 + ord(iso_code[1]) - ord('A'))
