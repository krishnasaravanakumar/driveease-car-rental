DRIVEEASE CAR RENTAL PLATFORM
=============================

Requirements:
- Python 3.10 or later
- Spyder IDE (or any Python IDE / terminal)
- Internet connection for remote sample car images and Google Fonts

INSTALL:
1. Extract this ZIP file (or open the Car_Rental_Platform folder).
2. In your terminal or Spyder's IPython Console, install dependencies:
   import sys
   !{sys.executable} -m pip install -r requirements.txt

RUN (Spyder or Terminal):
1. Set working directory to the Car_Rental_Platform folder.
2. Run app.py (F5 in Spyder, or `python3 app.py` in Terminal).
3. Open the URL printed in the console (normally http://127.0.0.1:5000,
   or http://127.0.0.1:5001 automatically if port 5000 is used by macOS
   AirPlay Receiver).
4. Keep Spyder or the terminal running while using the website.

DEMO ADMIN:
Email: admin@driveease.com
Password: Admin@12345

The database car_rental.db is created automatically in Flask's instance folder
when the application starts.

FEATURES:
- Customer registration (with password confirmation) and login
- Password hashing and built-in CSRF protection on all POST forms
- Car catalogue with search, category filter chips, and sorting
- Date-based booking with upcoming unavailable date display and overlap checks
- Booking history, summary stats, and cancellation
- Demo payment status (no real money is processed)
- Admin dashboard: add, edit, deactivate/delete, and reactivate cars
- Admin booking controls: mark demo payment complete or cancel bookings
- Accessible confirmation dialogs and graceful offline image fallbacks

IMPORTANT:
This is an educational local prototype, not production-ready software.
Before public deployment, set a persistent SECRET_KEY environment variable,
use a production WSGI server, add rate limiting, integrate a legitimate payment
provider, and change the default admin password.
