import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_NAME = os.getenv("DB_NAME", "telegram_booking_bot")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

BOOKING_API_BASE_URL = os.getenv("BOOKING_API_BASE_URL")
BOOKING_API_KEY = os.getenv("BOOKING_API_KEY")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")