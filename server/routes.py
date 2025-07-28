# server/routes.py
from LocationService import get_road_distance  # ✅ Import function
from flask import Blueprint, request, jsonify
from flask import jsonify, request, Blueprint
from models import db, Parcel
from flask_sqlalchemy import SQLAlchemy
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter


db = SQLAlchemy()

location_bp = Blueprint('location_bp', __name__)

geolocator = Nominatim(user_agent="parcel_delivery")
geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1)


@location_bp.route('/search_locations', methods=['GET'])
def search_locations():
    query = request.args.get('q', '')
    if not query:
        return jsonify([])

    try:
        # limit to Nairobi
        location_list = geolocator.geocode(
            f"{query}, Nairobi, Kenya", exactly_one=False, limit=5, addressdetails=True)
        if not location_list:
            return jsonify([])

        suggestions = []
        for loc in location_list:
            suggestions.append({
                "name": loc.address,
                "lat": loc.latitude,
                "lon": loc.longitude
            })

        return jsonify(suggestions)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


"""delivery_bp = Blueprint('delivery', __name__)
"""

location_bp = Blueprint('location', __name__)


@location_bp.route('/calculate-distance', methods=['POST'])
def calculate_distance():
    data = request.get_json()
    pickup = data.get("pickup")
    dropoff = data.get("dropoff")

    if not pickup or not dropoff:
        return jsonify({"error": "Missing pickup or dropoff"}), 400

    result = get_road_distance(pickup, dropoff)
    return jsonify(result)


"""@delivery_bp.route('/parcels', methods=['POST'])
def create_parcel():
    data = request.get_json()

    # Example: Expect pickup and dropoff location data
    pickup = data.get('pickup')
    dropoff = data.get('dropoff')

    if not pickup or not dropoff:
        return jsonify({"error": "Missing pickup or dropoff"}), 400

    new_parcel = Parcel(
        pickup_address=pickup['address'],
        pickup_lat=pickup['lat'],
        pickup_lng=pickup['lng'],
        dropoff_address=dropoff['address'],
        dropoff_lat=dropoff['lat'],
        dropoff_lng=dropoff['lng'],
    )

    db.session.add(new_parcel)
    db.session.commit()

    return jsonify({"message": "Parcel created", "id": new_parcel.id}), 201
"""
