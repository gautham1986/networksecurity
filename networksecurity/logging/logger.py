import logging
import os
from datetime import datetime


LOG_FILE = f"network_security_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

LOG_FILE_PATH = os.path.join(os.getcwd(),"logs", LOG_FILE)
os.makedirs("logs_path",exist_ok=True)

LOG_FILE_PATH = os.path.join("logs_path", LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)