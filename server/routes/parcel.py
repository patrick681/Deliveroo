from flask import Blueprint, request, jsonify
from ..extensions import db

parcel_bp = Blueprint('parcel_bp', __name__)


@parcel_bp.route('/parcels', methods=['POST'])
def create_parcel():
    data = request.get_json()

    # Extract flattened fields
    pickup_address = data.get('pickup_address')
    pickup_lat = data.get('pickup_lat')
    pickup_lng = data.get('pickup_lng') or data.get(
        'pickup_lon')  # fallback if needed
    dropoff_address = data.get('dropoff_address')
    dropoff_lat = data.get('dropoff_lat')
    dropoff_lng = data.get('dropoff_lng') or data.get('dropoff_lon')

    if not all([pickup_address, pickup_lat, pickup_lng, dropoff_address, dropoff_lat, dropoff_lng]):
        return jsonify({"error": "All pickup and dropoff fields are required"}), 400

    try:
        new_parcel = Parcel(
            pickup_address=pickup_address,
            pickup_lat=pickup_lat,
            pickup_lng=pickup_lng,
            dropoff_address=dropoff_address,
            dropoff_lat=dropoff_lat,
            dropoff_lng=dropoff_lng,
        )
        db.session.add(new_parcel)
        db.session.commit()

        return jsonify({
            "message": "Parcel created",
            "parcel": {
                "id": new_parcel.id,
                "pickup": new_parcel.pickup_address,
                "dropoff": new_parcel.dropoff_address,
            }
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
