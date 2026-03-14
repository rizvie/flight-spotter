"""Flight Spotter — real-time aircraft tracker for your local airport."""

import logging

from flask import Flask
from .config import load_config
from .routes import bp


def create_app(config_path=None):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(name)s %(levelname)s %(message)s",
    )

    cfg = load_config(config_path)

    app = Flask(__name__)
    app.register_blueprint(bp)

    return app
