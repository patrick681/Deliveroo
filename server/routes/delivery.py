from flask import Blueprint, request, jsonify
from ..models import Delivery, db

delivery_bp = Blueprint('delivery_bp', __name__)


@delivery_bp.route('/deliveries', methods=['POST'])
def create_delivery():
    data = request.get_json()
    pickup = data.get('pickup')
    dropoff = data.get('dropoff')

    if not pickup or not dropoff:
        return jsonify({"error": "Pickup and dropoff are required."}), 400

    new_delivery = Delivery(pickup=pickup, dropoff=dropoff)
    db.session.add(new_delivery)
    db.session.commit()

    return jsonify(new_delivery.to_dict()), 201
