from flask import Blueprint, render_template
from ..models import Restaurant

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    restaurants = Restaurant.query.order_by(Restaurant.avg_rating.desc()).all()
    return render_template("index.html", restaurants=restaurants)
