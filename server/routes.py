#server/routes.py
from flask import jsonify, request, Blueprint
from models import db, Parcel
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

delivery_bp = Blueprint('delivery', __name__)


@delivery_bp.route('/parcels', methods=['POST'])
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
