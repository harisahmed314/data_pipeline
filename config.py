import os
from dotenv import load_dotenv

load_dotenv()

DB_RETAIL = {
    "dev": {
        "SOURCE_DB": {
            "DB_TYPE": "mysql",
            "DB_HOST": "your_host",
            "DB_NAME": "retail_db",
            "DB_USER": os.getenv("SOURCE_DB_USER"),
            "DB_PASS": os.getenv("SOURCE_DB_PASS"),
        },
        "TARGET_DB": {
            "DB_TYPE": "postgres",
            "DB_HOST": "your_host",
            "DB_NAME": "retail_db",
            "DB_USER": os.getenv("TARGET_DB_USER"),
            "DB_PASS": os.getenv("TARGET_DB_PASS"),
        }
    }
}