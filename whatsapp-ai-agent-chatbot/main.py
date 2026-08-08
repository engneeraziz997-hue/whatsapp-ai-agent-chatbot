import sys
import os

# Ensure UTF-8 output encoding for Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.whatsapp.client import bot_client
from app.utils.logger import logger

def main():
    try:
        bot_client.start()
    except Exception as e:
        logger.critical(f"Unhandled error in main application: {e}", exc_info=True)

if __name__ == "__main__":
    main()
