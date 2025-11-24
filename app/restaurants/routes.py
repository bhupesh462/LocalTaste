from flask import Blueprint, render_template, abort, redirect, url_for, flash, request
from flask_login import login_required, current_user
from .. import db
from ..models import Restaurant, Review
from ..forms import ReviewForm, SearchForm

restaurants_bp = Blueprint("restaurants", __name__, template_folder="../templates/restaurants")

@restaurants_bp.route("/", methods=["GET", "POST"])
def list_restaurants():
    form = SearchForm()
    query = Restaurant.query
    if form.validate_on_submit() or request.args:
        q = form.q.data or request.args.get("q", "")
        cuisine = form.cuisine.data or request.args.get("cuisine", "")
        if q:
            like = f"%{q.lower()}%"
            query = query.filter(Restaurant.name.ilike(like))
        if cuisine:
            c_like = f"%{cuisine.lower()}%"
            query = query.filter(Restaurant.cuisine.ilike(c_like))
    restaurants = query.order_by(Restaurant.name.asc()).all()
    return render_template("restaurants/list.html", restaurants=restaurants, form=form)

@restaurants_bp.route("/<slug>", methods=["GET", "POST"])
def restaurant_detail(slug):
    restaurant = Restaurant.query.filter_by(slug=slug).first()
    if restaurant is None:
        abort(404)
    form = ReviewForm()
    if form.validate_on_submit():
        if not current_user.is_authenticated:
            flash("You must be logged in to leave a review.", "warning")
            return redirect(url_for("auth.login"))
        review = Review(
            rating=form.rating.data,
            body=form.body.data,
            author=current_user,
            restaurant=restaurant,
        )
        db.session.add(review)
        db.session.commit()
        restaurant.update_rating()
        db.session.commit()
        flash("Thank you for your review!", "success")
        return redirect(url_for("restaurants.restaurant_detail", slug=restaurant.slug))
    reviews = Review.query.filter_by(restaurant_id=restaurant.id).order_by(Review.created_at.desc()).all()
    return render_template(
        "restaurants/detail.html",
        restaurant=restaurant,
        reviews=reviews,
        form=form,
    )
