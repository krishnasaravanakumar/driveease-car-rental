from app import app, seed_database

# Ensure tables, admin user, and the 93-vehicle catalog exist on WSGI startup.
with app.app_context():
    seed_database()

application = app
