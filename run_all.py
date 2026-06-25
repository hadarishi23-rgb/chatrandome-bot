"""
Run both the Telegram bot and Flask admin dashboard together.
The dashboard runs in a background thread; the bot runs in the main event loop.
"""
import threading
import asyncio
import logging

from chatrandome.dashboard.app import run_dashboard
from chatrandome.bot.main import main as run_bot

logging.basicConfig(level=logging.INFO)


def start_dashboard():
    run_dashboard()


if __name__ == "__main__":
    dashboard_thread = threading.Thread(target=start_dashboard, daemon=True)
    dashboard_thread.start()
    asyncio.run(run_bot())
