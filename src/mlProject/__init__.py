import logging
import os 
import sys
from datetime import datetime

LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

log_file_dir = os.path.join(os.getcwd(),"logs")
os.makedirs(log_file_dir,exist_ok=True)

LOG_FILE_PATH = os.path.join(log_file_dir,LOG_FILE)

logging_str = "[%(asctime)s: %(levelname)s: %(module)s: %(message)s]"

logging.basicConfig(
    level=logging.INFO,
    format=logging_str,
    handlers=[
        logging.FileHandler(LOG_FILE_PATH),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger("mlProjectlogging")