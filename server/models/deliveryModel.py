from extensions import db
import uuid


class Delivery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    delivery_id = db.Column(db.String(36), unique=True,
                            default=lambda: str(uuid.uuid4()))
    pickup = db.Column(db.String(255), nullable=False)
    dropoff = db.Column(db.String(255), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "delivery_id": self.delivery_id,
            "pickup": self.pickup,
            "dropoff": self.dropoff
        }
