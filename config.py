"""Settings, read from environment variables or a local .env file.

Copy .env.example to .env and fill in your own values. Never commit .env.
"""
import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME", "csci321"),
}

# A random key is used when none is set, so logins reset on every restart.
FLASK_SECRET_KEY = os.environ.get("FLASK_SECRET_KEY") or os.urandom(24).hex()

MARKETAUX_API_TOKEN = os.environ.get("MARKETAUX_API_TOKEN", "")
ALPHAVANTAGE_API_KEY = os.environ.get("ALPHAVANTAGE_API_KEY", "")
BREVO_API_KEY = os.environ.get("BREVO_API_KEY", "")
