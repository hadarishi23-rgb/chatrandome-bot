import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "changeme")
SECRET_KEY = os.environ.get("SESSION_SECRET", "supersecretkey")

DATABASE_PATH = "chatrandome/database/chatrandome.db"

PREMIUM_COST_STARS = 50
PREMIUM_DURATION_DAYS = 30

DASHBOARD_PORT = int(os.environ.get("PORT", 5000))
DASHBOARD_HOST = "0.0.0.0"
