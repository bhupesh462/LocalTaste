from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from . import db, login_manager

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    reviews = db.relationship("Review", backref="author", lazy=True)

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def __repr__(self) -> str:
        return f"<User {self.username}>"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class Restaurant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    slug = db.Column(db.String(140), unique=True, nullable=False)
    address = db.Column(db.String(200))
    city = db.Column(db.String(100))
    postcode = db.Column(db.String(20))
    cuisine = db.Column(db.String(80))
    price_range = db.Column(db.Integer)  # 1-4
    description = db.Column(db.Text)
    avg_rating = db.Column(db.Float, default=0.0)
    review_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    reviews = db.relationship("Review", backref="restaurant", lazy=True)

    def update_rating(self):
        if not self.reviews:
            self.avg_rating = 0
            self.review_count = 0
        else:
            total = sum(r.rating for r in self.reviews)
            self.review_count = len(self.reviews)
            self.avg_rating = total / self.review_count

    def __repr__(self) -> str:
        return f"<Restaurant {self.name}>"

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer, nullable=False)
    body = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    edited_at = db.Column(db.DateTime)

    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurant.id"), nullable=False)

    def __repr__(self) -> str:
        return f"<Review {self.rating} stars>"

def seed_data():
    """Create some sample restaurants if DB is empty."""
    if Restaurant.query.count() == 0:
        r1 = Restaurant(
            name="Spice Hub",
            slug="spice-hub",
            address="123 High Street",
            city="Edinburgh",
            postcode="EH1 1AB",
            cuisine="Indian",
            price_range=2,
            description="Casual Indian restaurant with classic curries and street food."
        )
        r2 = Restaurant(
            name="Firth Bistro",
            slug="firth-bistro",
            address="45 Shore Road",
            city="Edinburgh",
            postcode="EH6 6XY",
            cuisine="Scottish",
            price_range=3,
            description="Modern Scottish bistro focusing on seasonal local ingredients."
        )
        db.session.add_all([r1, r2])
        db.session.commit()
