import os
from flight_spotter import create_app
from flight_spotter.config import get_config

app = create_app()

if __name__ == "__main__":
    cfg = get_config()
    app.run(
        debug=os.environ.get("FLASK_DEBUG", "0") == "1",
        host="127.0.0.1",
        port=cfg["port"],
    )
