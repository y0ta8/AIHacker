# logger_setup.py
import logging, json
from logging.handlers import RotatingFileHandler

class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "ts": self.formatTime(record),
            "level": record.levelname,
            "module": record.module,
            "msg": record.getMessage()
        })

# Main logger object
logger = logging.getLogger("aihacker")
logger.setLevel(logging.INFO)

# Log rotation (5 MB per file, keep 5 backups)
handler = RotatingFileHandler("logs/aihacker.log", maxBytes=5*1024*1024, backupCount=5)
handler.setFormatter(JsonFormatter())
logger.addHandler(handler)
