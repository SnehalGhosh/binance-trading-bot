import logging
import os
from datetime import datetime

def setup_logging():
    if not os.path.exists('logs'):
        os.makedirs('logs')

    log_filename = f"logs/trading_bot_{datetime.now().strftime('%Y-%m-%d')}.log"
    logger = logging.getLogger("BinanceBot")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(log_filename)
    file_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(file_format)

    if not logger.handlers:
        logger.addHandler(file_handler)
    return logger

logger = setup_logging()