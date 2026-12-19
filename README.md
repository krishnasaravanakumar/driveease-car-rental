# DriveEase — Full-Stack Car Rental Platform

A responsive, full-stack **Car Rental Web Application** built with **Python (Flask)**, **SQLAlchemy**, **SQLite / PostgreSQL**, **HTML5**, **CSS3**, and **Vanilla JavaScript**.

Showcases **93 vehicles across 79 global & Indian car brands**, organized into **4 brand groups** and **14 body-style categories**, complete with **93 locally stored exact brand-and-model photographs**.

---

## Key Features

- **Customer Authentication & Security**
  - User registration (with password confirmation), login, and logout.
  - Password hashing via **Werkzeug Security** (`generate_password_hash` / `check_password_hash`).
  - Built-in **CSRF token protection** (`hmac.compare_digest`) on every `POST` form.
  - `HttpOnly`, `SameSite=Lax` session cookies, safe relative redirect checks, and URL validation.
- **Rich Vehicle Discovery**
  - **93 vehicles** covering **79 unique brands** across **Indian Car Brands**, **International in India**, **Luxury Car Brands**, and **Popular International**.
  - **14 car types**: Hatchback, Sedan, SUV, Luxury, Sports, Supercar, Electric, Hybrid, Convertible, Coupe, Off-Road, Pickup Truck, MPV & Van, and Classic.
  - Live multi-filter browsing: keyword search, **brand group chips**, **body-style chips with counts**, **79-brand dropdown**, and sorting (brand A–Z, price low–high, price high–low, newest).
  - Exact matching local images under `static/images/cars/` (fast load times, works offline) with SVG fallback.
- **Date-Based Booking Engine**
  - Real-time JavaScript rental duration and INR total estimator.
  - Upcoming unavailable date display directly on the booking page.
  - Server-side overlap prevention preventing double-booking of the same vehicle.
  - Booking summary, demo payment confirmation flow, history dashboard, and cancellation.
- **Admin Management Dashboard**
  - Live KPI cards: active/total cars, customers, confirmed/total bookings, and confirmed demo revenue (automatically excluding cancelled bookings).
  - Full CRUD for vehicles: **Add**, **Edit**, **Deactivate / Delete** (preserving booking history), and **Reactivate**.
  - Booking administration: **Mark Demo Paid** and **Cancel Booking**.
  - Accessible native `<dialog>` confirmation modals.
- **Mobile & Cloud Ready**
  - Responsive layout across desktop, tablet, and mobile.
  - Automatic port fallback (`5000` -> `5001` on macOS AirPlay conflict) and LAN mobile URL output.
  - Production WSGI entry point (`wsgi.py`), `Procfile`, `render.yaml`, and `DATABASE_URL` support.

---

## Tech Stack

- **Backend:** Python 3.10+, Flask 3, Flask-SQLAlchemy, Werkzeug, Gunicorn
- **Database:** SQLite (default local) / PostgreSQL (via `DATABASE_URL`)
- **Frontend:** Jinja2 Templates, HTML5, CSS3 (Grid/Flexbox, custom properties), Vanilla JavaScript

---

## Run Locally

```bash
git clone <your-repo-url>
cd Car_Rental_Platform
python3 -m pip install -r requirements.txt
python3 app.py
```

Open the **Computer URL** (`http://127.0.0.1:5001` or `:5000`) or the **Mobile URL** printed in the terminal (on the same Wi-Fi network).

### Demo Admin Credentials
- **Email:** `admin@driveease.com`
- **Password:** `Admin@12345`

*(Change the default admin password and set a strong `SECRET_KEY` before any public use.)*

---

## Permanent Free Deployment

### Option 1: Render (GitHub Blueprint)
1. Push this folder to a **GitHub** repository.
2. Sign in to [Render](https://render.com) → **New +** → **Blueprint** → select your GitHub repo.
3. Render automatically reads `render.yaml`, installs `requirements.txt`, generates `SECRET_KEY`, and runs `gunicorn wsgi:app`.
4. Note: On Render's free tier, SQLite resets when the service redeploys; attach a PostgreSQL database (`DATABASE_URL`) for persistent data.

### Option 2: PythonAnywhere (Persistent SQLite on Free Tier)
1. Create a free account at [PythonAnywhere](https://www.pythonanywhere.com).
2. Clone your GitHub repo in a Bash console and install packages:
   ```bash
   pip install --user -r requirements.txt
   ```
3. Under **Web** → **Add a new web app** → **Manual configuration** → Python 3.10+.
4. Point the **WSGI configuration file** to import `application` from `wsgi.py` and set the **Static files** URL `/static/` to your project's `static/` directory.
5. Click **Reload** — your permanent live URL (`https://<username>.pythonanywhere.com`) stays online with persistent SQLite storage!

---

## Disclaimer
This is an educational / portfolio demonstration project. No real payments are processed.
