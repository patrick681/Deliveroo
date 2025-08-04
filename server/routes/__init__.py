# server/routes/__init__.py
from .location import location_bp
from ..routes.parcel import parcel_bp


def register_blueprints(app):
    app.register_blueprint(location_bp)
    app.register_blueprint(parcel_bp)
