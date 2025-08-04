# server/routes/checkout.py

from flask import Blueprint, request, jsonify

checkout_bp = Blueprint('checkout', __name__)


@checkout_bp.route('/checkout', methods=['POST'])
def handle_checkout():
    data = request.get_json()

    required_fields = ['sender', 'recipient',
                       'pickup', 'dropoff', 'weight', 'estimatedCost']
    missing_fields = [field for field in required_fields if field not in data]

    if missing_fields:
        return jsonify({'error': f'Missing fields: {", ".join(missing_fields)}'}), 400

    # Optionally: Save this order to the database

    return jsonify({
        "message": "Checkout received successfully",
        "data": data
    }), 200
