# server/routes/location.py
from .LocationService import get_road_distance
from flask import Blueprint, request, jsonify
from flask import jsonify, request, Blueprint
from flask_sqlalchemy import SQLAlchemy
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter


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
                "lng": loc.longitude
            })

        return jsonify(suggestions)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@location_bp.route('/calculate-distance', methods=['POST'])
def calculate_distance():
    data = request.get_json()
    pickup = data.get("pickup")
    dropoff = data.get("dropoff")

    if not pickup or not dropoff:
        return jsonify({"error": "Missing pickup or dropoff"}), 400

    result = get_road_distance(pickup, dropoff)
    return jsonify(result)
