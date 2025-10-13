from flask import Flask


def create_app(config_class=None) -> Flask:
    # Reuse the existing application defined in src.app to keep behavior intact
    from .app import app as flask_app  # noqa: WPS433 (runtime import to avoid cycles)
    return flask_app


