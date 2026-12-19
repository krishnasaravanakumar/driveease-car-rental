from datetime import date, datetime, timedelta, timezone
from functools import wraps
import hmac
import math
import os
import secrets
import socket
from urllib.parse import urlparse

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect as sa_inspect, or_, text
from werkzeug.security import check_password_hash, generate_password_hash

from catalog_data import BRAND_GROUPS, CAR_CATEGORIES, SAMPLE_CARS

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
_database_url = os.environ.get("DATABASE_URL", "sqlite:///car_rental.db")
if _database_url.startswith("postgres://"):
    _database_url = _database_url.replace("postgres://", "postgresql://", 1)
app.config["SQLALCHEMY_DATABASE_URI"] = _database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
if os.environ.get("SESSION_COOKIE_SECURE") == "1":
    app.config["SESSION_COOKIE_SECURE"] = True

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")


class Car(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    brand = db.Column(db.String(100), nullable=False)
    brand_group = db.Column(db.String(60), nullable=False, default="Popular International")
    category = db.Column(db.String(50), nullable=False)
    price_per_day = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(600), nullable=False)
    description = db.Column(db.Text, default="")
    active = db.Column(db.Boolean, default=True, nullable=False)


class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    car_id = db.Column(db.Integer, db.ForeignKey("car.id"), nullable=False)
    pickup_date = db.Column(db.Date, nullable=False)
    return_date = db.Column(db.Date, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Confirmed")
    payment_status = db.Column(db.String(20), nullable=False, default="Pending")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    user = db.relationship("User", backref="bookings")
    car = db.relationship("Car", backref="bookings")

    @property
    def num_days(self):
        return (self.return_date - self.pickup_date).days


def generate_csrf_token():
    if "_csrf_token" not in session:
        session["_csrf_token"] = secrets.token_urlsafe(32)
    return session["_csrf_token"]


app.jinja_env.globals["csrf_token"] = generate_csrf_token


@app.before_request
def validate_csrf():
    if request.method == "POST":
        expected = session.get("_csrf_token")
        provided = request.form.get("csrf_token", "")
        if not expected or not provided or not hmac.compare_digest(expected, provided):
            abort(400)


@app.context_processor
def inject_globals():
    return {"current_year": date.today().year}


def is_safe_image_url(url):
    if url.startswith("/static/") and ".." not in url:
        return True
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except ValueError:
        return False


def is_safe_next_url(target):
    if not target:
        return False
    parsed = urlparse(target)
    return not parsed.scheme and not parsed.netloc and target.startswith("/") and not target.startswith("//")


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login", next=request.full_path if request.method == "GET" else None))
        return view(*args, **kwargs)
    return wrapped


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if session.get("role") != "admin":
            abort(403)
        return view(*args, **kwargs)
    return wrapped


def ensure_schema():
    inspector = sa_inspect(db.engine)
    if "car" in inspector.get_table_names():
        columns = {col["name"] for col in inspector.get_columns("car")}
        if "brand_group" not in columns:
            with db.engine.begin() as conn:
                conn.execute(
                    text(
                        "ALTER TABLE car ADD COLUMN brand_group VARCHAR(60) "
                        "NOT NULL DEFAULT 'Popular International'"
                    )
                )


def get_category_counts():
    rows = (
        db.session.query(Car.category, db.func.count(Car.id))
        .filter_by(active=True)
        .group_by(Car.category)
        .all()
    )
    counts = {category: count for category, count in rows}
    ordered = []
    seen = set()
    for cat in CAR_CATEGORIES:
        if cat in counts:
            ordered.append((cat, counts[cat]))
            seen.add(cat)
    for cat in sorted(counts):
        if cat not in seen:
            ordered.append((cat, counts[cat]))
    return ordered


def get_brand_group_counts():
    rows = (
        db.session.query(
            Car.brand_group,
            db.func.count(Car.id),
            db.func.count(db.func.distinct(Car.brand)),
        )
        .filter_by(active=True)
        .group_by(Car.brand_group)
        .all()
    )
    by_group = {grp: (car_count, brand_count) for grp, car_count, brand_count in rows}
    ordered = []
    seen = set()
    for grp in BRAND_GROUPS:
        if grp in by_group:
            ordered.append((grp, by_group[grp][0], by_group[grp][1]))
            seen.add(grp)
    for grp in sorted(by_group):
        if grp not in seen:
            ordered.append((grp, by_group[grp][0], by_group[grp][1]))
    return ordered


def get_brand_counts():
    return (
        db.session.query(Car.brand, db.func.count(Car.id))
        .filter_by(active=True)
        .group_by(Car.brand)
        .order_by(Car.brand.asc())
        .all()
    )


def seed_database():
    db.create_all()
    ensure_schema()

    admin = User.query.filter_by(email="admin@driveease.com").first()
    if admin is None:
        admin = User(
            name="Administrator",
            email="admin@driveease.com",
            password_hash=generate_password_hash("Admin@12345"),
            role="admin",
        )
        db.session.add(admin)

    catalog_by_key = {(item["brand"].lower(), item["name"].lower()): item for item in SAMPLE_CARS}
    existing_cars = Car.query.all()
    existing_keys = set()
    for car in existing_cars:
        key = (car.brand.lower(), car.name.lower())
        existing_keys.add(key)
        # Backfill brand_group and upgrade placeholder Unsplash photos to exact local brand images
        if key in catalog_by_key:
            expected = catalog_by_key[key]
            if car.brand_group != expected["brand_group"]:
                car.brand_group = expected["brand_group"]
            if (
                expected["image_url"].startswith("/static/images/cars/")
                and car.image_url != expected["image_url"]
                and (
                    car.image_url.startswith("https://images.unsplash.com/")
                    or car.image_url.startswith("https://upload.wikimedia.org/")
                    or car.image_url.startswith("https://thumb.wikimedia.org/")
                )
            ):
                car.image_url = expected["image_url"]

    for item in SAMPLE_CARS:
        key = (item["brand"].lower(), item["name"].lower())
        if key not in existing_keys:
            db.session.add(Car(**item))
            existing_keys.add(key)

    db.session.commit()


def is_car_available(car_id, pickup, returning):
    overlap = Booking.query.filter(
        Booking.car_id == car_id,
        Booking.status == "Confirmed",
        Booking.pickup_date < returning,
        Booking.return_date > pickup,
    ).first()
    return overlap is None


@app.route("/")
def home():
    cars = Car.query.filter_by(active=True).order_by(Car.id.desc()).limit(6).all()
    total_active = Car.query.filter_by(active=True).count()
    category_counts = get_category_counts()
    brand_group_counts = get_brand_group_counts()
    total_brands = db.session.query(db.func.count(db.func.distinct(Car.brand))).filter_by(active=True).scalar() or 0
    return render_template(
        "index.html",
        cars=cars,
        total_active=total_active,
        total_brands=total_brands,
        categories=[cat for cat, _ in category_counts],
        category_counts=category_counts,
        brand_group_counts=brand_group_counts,
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("admin" if session.get("role") == "admin" else "dashboard"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not name or not email or "@" not in email:
            flash("Please enter a valid name and email address.", "danger")
            return redirect(url_for("register"))
        if len(password) < 8:
            flash("Password must be at least 8 characters long.", "danger")
            return redirect(url_for("register"))
        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("register"))
        if User.query.filter_by(email=email).first():
            flash("That email address is already registered.", "danger")
            return redirect(url_for("register"))

        user = User(
            name=name,
            email=email,
            password_hash=generate_password_hash(password),
            role="user",
        )
        db.session.add(user)
        db.session.commit()
        flash("Account created successfully. Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("admin" if session.get("role") == "admin" else "dashboard"))

    next_url = request.args.get("next", "")
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        next_url = request.form.get("next", "")
        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            session.clear()
            session["user_id"] = user.id
            session["name"] = user.name
            session["role"] = user.role
            flash(f"Welcome back, {user.name}!", "success")
            if is_safe_next_url(next_url):
                return redirect(next_url)
            return redirect(url_for("admin" if user.role == "admin" else "dashboard"))

        flash("Incorrect email or password.", "danger")

    return render_template("login.html", next_url=next_url if is_safe_next_url(next_url) else "")


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))


@app.route("/cars")
def cars():
    search = request.args.get("search", "").strip()
    category = request.args.get("category", "").strip()
    group = request.args.get("group", "").strip()
    brand = request.args.get("brand", "").strip()
    sort = request.args.get("sort", "brand").strip()

    category_counts = get_category_counts()
    brand_group_counts = get_brand_group_counts()
    brand_counts = get_brand_counts()
    total_active = sum(count for _, count in category_counts)

    query = Car.query.filter_by(active=True)
    if search:
        pattern = f"%{search}%"
        query = query.filter(
            or_(
                Car.name.ilike(pattern),
                Car.brand.ilike(pattern),
                Car.brand_group.ilike(pattern),
                Car.category.ilike(pattern),
                Car.description.ilike(pattern),
            )
        )
    if category:
        query = query.filter(Car.category.ilike(category))
    if group:
        query = query.filter(Car.brand_group.ilike(group))
    if brand:
        query = query.filter(Car.brand.ilike(brand))

    if sort == "price_asc":
        query = query.order_by(Car.price_per_day.asc(), Car.brand.asc())
    elif sort == "price_desc":
        query = query.order_by(Car.price_per_day.desc(), Car.brand.asc())
    elif sort == "newest":
        query = query.order_by(Car.id.desc())
    else:
        sort = "brand"
        query = query.order_by(Car.brand.asc(), Car.name.asc())

    return render_template(
        "cars.html",
        cars=query.all(),
        search=search,
        category_counts=category_counts,
        brand_group_counts=brand_group_counts,
        brand_counts=brand_counts,
        total_active=total_active,
        selected_category=category,
        selected_group=group,
        selected_brand=brand,
        selected_sort=sort,
    )


@app.route("/book/<int:car_id>", methods=["GET", "POST"])
@login_required
def book(car_id):
    car = db.session.get(Car, car_id)
    if car is None or not car.active:
        abort(404)

    today = date.today()
    tomorrow = today + timedelta(days=1)

    if request.method == "POST":
        try:
            pickup = datetime.strptime(request.form.get("pickup_date", ""), "%Y-%m-%d").date()
            returning = datetime.strptime(request.form.get("return_date", ""), "%Y-%m-%d").date()
        except ValueError:
            flash("Please select valid pickup and return dates.", "danger")
            return redirect(url_for("book", car_id=car.id))

        if pickup < today:
            flash("Pickup date cannot be in the past.", "danger")
        elif returning <= pickup:
            flash("Return date must be after pickup date.", "danger")
        elif not is_car_available(car.id, pickup, returning):
            flash("This car is already booked for part of those dates. Please choose different dates.", "danger")
        else:
            days = (returning - pickup).days
            booking = Booking(
                user_id=session["user_id"],
                car_id=car.id,
                pickup_date=pickup,
                return_date=returning,
                total_price=days * car.price_per_day,
            )
            db.session.add(booking)
            db.session.commit()
            flash("Booking created. Complete the demo payment below (no real money is charged).", "success")
            return redirect(url_for("payment", booking_id=booking.id))
        return redirect(url_for("book", car_id=car.id))

    upcoming_bookings = (
        Booking.query.filter(
            Booking.car_id == car.id,
            Booking.status == "Confirmed",
            Booking.return_date >= today,
        )
        .order_by(Booking.pickup_date.asc())
        .all()
    )

    return render_template(
        "booking.html",
        car=car,
        today=today.isoformat(),
        tomorrow=tomorrow.isoformat(),
        upcoming_bookings=upcoming_bookings,
    )


@app.route("/payment/<int:booking_id>", methods=["GET", "POST"])
@login_required
def payment(booking_id):
    booking = db.session.get(Booking, booking_id)
    if booking is None or (
        booking.user_id != session["user_id"] and session.get("role") != "admin"
    ):
        abort(404)

    if booking.status != "Confirmed":
        flash("This booking is not active.", "warning")
        return redirect(url_for("dashboard"))

    if request.method == "POST":
        if booking.payment_status == "Pending":
            # Demonstration only: no real payment is processed.
            booking.payment_status = "Demo Paid"
            db.session.commit()
            flash("Demo payment marked as completed. No real money was charged.", "success")
        else:
            flash("Demo payment is already marked complete.", "warning")
        return redirect(url_for("dashboard"))

    return render_template("payment.html", booking=booking)


@app.route("/dashboard")
@login_required
def dashboard():
    bookings = (
        Booking.query.filter_by(user_id=session["user_id"])
        .order_by(Booking.created_at.desc())
        .all()
    )
    active_count = sum(1 for b in bookings if b.status == "Confirmed")
    pending_count = sum(1 for b in bookings if b.status == "Confirmed" and b.payment_status == "Pending")
    demo_paid_total = sum(
        b.total_price for b in bookings if b.status == "Confirmed" and b.payment_status == "Demo Paid"
    )
    return render_template(
        "dashboard.html",
        bookings=bookings,
        active_count=active_count,
        pending_count=pending_count,
        demo_paid_total=demo_paid_total,
    )


@app.route("/cancel/<int:booking_id>", methods=["POST"])
@login_required
def cancel_booking(booking_id):
    booking = db.session.get(Booking, booking_id)
    if booking is None or (
        booking.user_id != session["user_id"] and session.get("role") != "admin"
    ):
        abort(404)

    if booking.status == "Confirmed":
        booking.status = "Cancelled"
        db.session.commit()
        flash(f"Booking #{booking.id} cancelled.", "success")
    else:
        flash("This booking has already been cancelled.", "warning")

    destination = "admin" if session.get("role") == "admin" and request.form.get("from_admin") == "1" else "dashboard"
    return redirect(url_for(destination))


@app.route("/admin")
@login_required
@admin_required
def admin():
    total_cars = Car.query.count()
    active_cars = Car.query.filter_by(active=True).count()
    total_users = User.query.filter_by(role="user").count()
    total_bookings = Booking.query.count()
    active_bookings = Booking.query.filter_by(status="Confirmed").count()
    paid_revenue = (
        db.session.query(db.func.sum(Booking.total_price))
        .filter(Booking.status == "Confirmed", Booking.payment_status == "Demo Paid")
        .scalar()
        or 0
    )
    bookings = Booking.query.order_by(Booking.created_at.desc()).all()
    cars = Car.query.order_by(Car.id.desc()).all()
    booked_car_ids = {row[0] for row in db.session.query(Booking.car_id).distinct().all()}
    return render_template(
        "admin.html",
        total_cars=total_cars,
        active_cars=active_cars,
        total_users=total_users,
        total_bookings=total_bookings,
        active_bookings=active_bookings,
        revenue=paid_revenue,
        bookings=bookings,
        cars=cars,
        booked_car_ids=booked_car_ids,
        car_categories=CAR_CATEGORIES,
        brand_groups=BRAND_GROUPS,
    )


@app.route("/admin/add-car", methods=["POST"])
@login_required
@admin_required
def add_car():
    try:
        name = request.form.get("name", "").strip()
        brand = request.form.get("brand", "").strip()
        brand_group = request.form.get("brand_group", "Popular International").strip() or "Popular International"
        category = request.form.get("category", "").strip()
        image_url = request.form.get("image_url", "").strip()
        description = request.form.get("description", "").strip()
        price = float(request.form.get("price", "0"))

        if not all([name, brand, category, image_url]):
            raise ValueError("All required fields must be filled in.")
        if not math.isfinite(price) or price <= 0:
            raise ValueError("Price must be greater than zero.")
        if not is_safe_image_url(image_url):
            raise ValueError("Image URL must start with http://, https://, or /static/.")

        db.session.add(
            Car(
                name=name,
                brand=brand,
                brand_group=brand_group,
                category=category,
                price_per_day=price,
                image_url=image_url,
                description=description,
            )
        )
        db.session.commit()
        flash(f"{brand} {name} added successfully.", "success")
    except (ValueError, TypeError) as exc:
        message = str(exc) if str(exc) else "Please provide valid car details and a price above zero."
        flash(message, "danger")
    return redirect(url_for("admin"))


@app.route("/admin/edit-car/<int:car_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_car(car_id):
    car = db.session.get(Car, car_id)
    if car is None:
        abort(404)

    if request.method == "POST":
        try:
            name = request.form.get("name", "").strip()
            brand = request.form.get("brand", "").strip()
            brand_group = request.form.get("brand_group", car.brand_group or "Popular International").strip() or "Popular International"
            category = request.form.get("category", "").strip()
            image_url = request.form.get("image_url", "").strip()
            description = request.form.get("description", "").strip()
            price = float(request.form.get("price", "0"))

            if not all([name, brand, category, image_url]):
                raise ValueError("All required fields must be filled in.")
            if not math.isfinite(price) or price <= 0:
                raise ValueError("Price must be greater than zero.")
            if not is_safe_image_url(image_url):
                raise ValueError("Image URL must start with http://, https://, or /static/.")

            car.name = name
            car.brand = brand
            car.brand_group = brand_group
            car.category = category
            car.price_per_day = price
            car.image_url = image_url
            car.description = description
            db.session.commit()
            flash(f"Updated {car.brand} {car.name}.", "success")
            return redirect(url_for("admin"))
        except (ValueError, TypeError) as exc:
            message = str(exc) if str(exc) else "Please provide valid car details."
            flash(message, "danger")

    return render_template(
        "edit_car.html",
        car=car,
        car_categories=CAR_CATEGORIES,
        brand_groups=BRAND_GROUPS,
    )


@app.route("/admin/toggle-car/<int:car_id>", methods=["POST"])
@login_required
@admin_required
def toggle_car(car_id):
    car = db.session.get(Car, car_id)
    if car is None:
        abort(404)

    car.active = not car.active
    db.session.commit()
    state = "reactivated" if car.active else "marked inactive"
    flash(f"{car.brand} {car.name} {state}.", "success" if car.active else "warning")
    return redirect(url_for("admin"))


@app.route("/admin/delete-car/<int:car_id>", methods=["POST"])
@login_required
@admin_required
def delete_car(car_id):
    car = db.session.get(Car, car_id)
    if car is None:
        abort(404)

    # Preserve booking history; hide the car if it has ever been booked.
    if Booking.query.filter_by(car_id=car.id).first():
        car.active = False
        flash(f"{car.brand} {car.name} has booking history, so it was marked inactive.", "warning")
    else:
        name = f"{car.brand} {car.name}"
        db.session.delete(car)
        flash(f"{name} deleted.", "success")
    db.session.commit()
    return redirect(url_for("admin"))


@app.route("/admin/mark-paid/<int:booking_id>", methods=["POST"])
@login_required
@admin_required
def mark_booking_paid(booking_id):
    booking = db.session.get(Booking, booking_id)
    if booking is None:
        abort(404)

    if booking.status != "Confirmed":
        flash("Only confirmed bookings can be marked as demo paid.", "warning")
    elif booking.payment_status == "Demo Paid":
        flash("Booking is already marked as Demo Paid.", "warning")
    else:
        booking.payment_status = "Demo Paid"
        db.session.commit()
        flash(f"Booking #{booking.id} marked as Demo Paid.", "success")
    return redirect(url_for("admin"))


@app.errorhandler(400)
def bad_request(_error):
    return render_template(
        "error.html",
        code=400,
        message="The request could not be verified. Please refresh the page and try again.",
    ), 400


@app.errorhandler(403)
def forbidden(_error):
    return render_template(
        "error.html",
        code=403,
        message="You do not have permission to view this page.",
    ), 403


@app.errorhandler(404)
def not_found(_error):
    return render_template(
        "error.html",
        code=404,
        message="The page or record could not be found.",
    ), 404


def select_port(preferred=5000, fallback=5001):
    env_port = os.environ.get("PORT")
    if env_port:
        try:
            return int(env_port)
        except ValueError:
            pass

    def port_available(port):
        # On macOS, AirPlay Receiver binds *:5000 (IPv4 + IPv6), which hijacks
        # localhost:5000 requests with 403 Forbidden even if 127.0.0.1 bind works.
        for family, host in ((socket.AF_INET, "127.0.0.1"), (socket.AF_INET6, "::1")):
            try:
                with socket.socket(family, socket.SOCK_STREAM) as probe:
                    probe.settimeout(0.2)
                    if probe.connect_ex((host, port)) == 0:
                        return False
            except OSError:
                continue
        return True

    if port_available(preferred):
        return preferred
    for candidate in range(fallback, fallback + 20):
        if port_available(candidate):
            return candidate
    return preferred


def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


if __name__ == "__main__":
    with app.app_context():
        seed_database()

    host = os.environ.get("HOST", "0.0.0.0")
    port = select_port(5000, 5001)
    local_ip = get_local_ip()
    print("========================================")
    print(" DRIVE EASE CAR RENTAL PLATFORM")
    print("========================================")
    if port != 5000:
        print(f"Note: Port 5000 is already in use; using port {port}.")
    print(f"Computer URL:  http://127.0.0.1:{port}")
    if host == "0.0.0.0" and local_ip != "127.0.0.1":
        print(f"Mobile URL:    http://{local_ip}:{port}  (same Wi-Fi)")
    print("Demo admin:    admin@driveease.com")
    print("Demo password: Admin@12345")
    print("========================================")
    app.run(host=host, port=port, debug=False, use_reloader=False)
