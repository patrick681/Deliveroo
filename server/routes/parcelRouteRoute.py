from flask import Blueprint, request, jsonify
from ..models.parcelRouteModel import ParcelRouteModel
from ..extensions import db

parcel_route_bp = Blueprint('parcel_route_bp', __name__)


@parcel_route_bp.route('/parcel-routes', methods=['GET'])
def get_parcel_routes():
    routes = ParcelRouteModel.query.all()
    return jsonify([route.to_dict() for route in routes]), 200


@parcel_route_bp.route('/parcel-routes/<int:route_id>', methods=['GET'])
def get_parcel_route(route_id):
    route = ParcelRouteModel.query.get(route_id)
    if not route:
        return jsonify({"error": "ParcelRoute not found"}), 404
    return jsonify(route.to_dict()), 200


@parcel_route_bp.route('/parcel-routes', methods=['PUT'])
def update_parcel_route():
    data = request.get_json()
    route_id = data.get('id')
    if not route_id:
        return jsonify({"error": "Route ID is required"}), 400

    route = ParcelRouteModel.query.get(route_id)
    if not route:
        return jsonify({"error": "Route not found"}), 404

    for key, value in data.items():
        if key != 'id' and value:
            setattr(route, key, value)

    db.session.commit()
    return jsonify({"message": "ParcelRoute updated", "route": route.to_dict()}), 200


@parcel_route_bp.route('/parcel-routes/<int:route_id>', methods=['DELETE'])
def delete_parcel_route(route_id):
    route = ParcelRouteModel.query.get(route_id)
    if not route:
        return jsonify({"error": "Route not found"}), 404

    db.session.delete(route)
    db.session.commit()
    return jsonify({"message": "ParcelRoute deleted"}), 200


@parcel_route_bp.route('/parcel-routes', methods=['POST'])
def create_parcel_route():
    data = request.get_json()
    required_fields = [
        'pickup_address', 'pickup_lat', 'pickup_lng',
        'dropoff_address', 'dropoff_lat', 'dropoff_lng'
    ]
    if not all(field in data and data[field] for field in required_fields):
        return jsonify({"error": "All pickup and dropoff fields are required"}), 400

    try:
        route = ParcelRouteModel(
            pickup_address=data['pickup_address'],
            pickup_lat=data['pickup_lat'],
            pickup_lng=data['pickup_lng'],
            dropoff_address=data['dropoff_address'],
            dropoff_lat=data['dropoff_lat'],
            dropoff_lng=data['dropoff_lng']
        )
        db.session.add(route)
        db.session.commit()
        return jsonify({
            "message": "ParcelRoute created",
            "route": route.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
