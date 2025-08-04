from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from .routes.location import location_bp
from .routes.parcel import parcel_bp
from .extensions import db
from .routes.parcelRouteRoute import parcel_route_bp
from .routes.mpesa import mpesa_bp


def create_app():

    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    Migrate(app, db)
    CORS(app)
    CORS(app, origins=["http://localhost:5173"])

    with app.app_context():
        db.create_all()

    app.register_blueprint(parcel_bp)
    app.register_blueprint(location_bp)
    app.register_blueprint(parcel_route_bp)
    app.register_blueprint(mpesa_bp)

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
