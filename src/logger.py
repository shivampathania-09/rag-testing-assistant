import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger():
    """
    Configures a production-ready logging system that outputs to both
    a rotating file and the standard console.
    """
    # Resolve the absolute path of the project root
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_dir = os.path.join(BASE_DIR, "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "chatbot.log")

    logger = logging.getLogger("ChatbotLogger")
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate handlers if imported multiple times
    if not logger.handlers:
        # File handler (max 10 MB per file, keep 3 backups)
        file_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=3)
        file_handler.setLevel(logging.INFO)
        file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s')
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

        # Console handler (cleaner output for the terminal)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter('%(levelname)s: %(message)s')
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)

    return logger

# Expose a global logger instance
logger = setup_logger()
