# server/models.py
# Import the SQLAlchemy database instance from extensions
from .extensions import db
# Import SQLAlchemy for ORM features (not used directly here)
from flask_sqlalchemy import SQLAlchemy
# Import uuid for generating unique IDs
import uuid


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, unique=True, nullable=False)


class Parcel(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    sender = db.Column(db.String, nullable=False)
    recipient = db.Column(db.String, nullable=False)
    origin = db.Column(db.String, nullable=False)
    destination = db.Column(db.String, nullable=False)
    weight = db.Column(db.Float, nullable=False)

    # Optional: coordinates if you’re using mapping/routing
    pickup_address = db.Column(db.String)
    pickup_lat = db.Column(db.Float)
    pickup_lng = db.Column(db.Float)
    dropoff_address = db.Column(db.String)
    dropoff_lat = db.Column(db.Float)
    dropoff_lng = db.Column(db.Float)

    created_at = db.Column(db.DateTime, server_default=db.func.now())
