"""Local configuration for LIV Hotel.

Copy .env.example to .env and set real values locally.  The .env file is never
committed and this module deliberately contains no usable credentials.
"""
import os
from pathlib import Path


def load_local_env():
    env_path = Path(__file__).with_name('.env')
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, value = line.split('=', 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_local_env()
APP_NAME = 'LIV Hotel'
ADMIN_USERNAME = os.getenv('LIV_HOTEL_ADMIN_USERNAME')
ADMIN_PASSWORD = os.getenv('LIV_HOTEL_ADMIN_PASSWORD')
