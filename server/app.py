from routes import location_bp  # or whatever file you added the route in
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from routes import location_bp
from extensions import db
from geopy.geocoders import Nominatim

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.register_blueprint(location_bp)

db = SQLAlchemy(app)
migrate = Migrate(app, db)
CORS(app)

geolocator = Nominatim(user_agent="parcel_delivery")


@app.route('/search_locations', methods=['GET'])
def search_locations():
    query = request.args.get('q', '')
    if not query:
        return jsonify([])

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


if __name__ == "__main__":
    app.run(port=5000)

"""app.register_blueprint(delivery_bp, url_prefix='/api')"""


if __name__ == '__main__':
    app.run(debug=True)
