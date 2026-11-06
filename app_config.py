"""Local configuration for LIV Hotel.

Copy .env.example to .env and set real values locally.  The .env file is never
committed and this module deliberately contains no usable credentials.
"""
import os
import sqlite3
import sys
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


def get_database_path():
    """Return a per-user database path, migrating the legacy project copy once."""
    configured_path = os.getenv('LIV_HOTEL_DB_PATH')
    if configured_path:
        database_path = Path(configured_path).expanduser()
        data_dir = database_path.parent
    elif os.name == 'nt':
        data_dir = Path(os.getenv('LOCALAPPDATA') or Path.home() / 'AppData' / 'Local') / APP_NAME
        database_path = data_dir / 'HotelDB.db'
    elif sys.platform == 'darwin':
        data_dir = Path.home() / 'Library' / 'Application Support' / APP_NAME
        database_path = data_dir / 'HotelDB.db'
    else:
        data_dir = Path(os.getenv('XDG_DATA_HOME') or Path.home() / '.local' / 'share') / 'liv-hotel'
        database_path = data_dir / 'HotelDB.db'

    data_dir.mkdir(parents=True, exist_ok=True)
    if os.name != 'nt':
        data_dir.chmod(0o700)

    legacy_path = Path(__file__).with_name('HotelDB.db')
    if not configured_path and not database_path.exists() and legacy_path.exists():
        source = sqlite3.connect(str(legacy_path))
        target = sqlite3.connect(str(database_path))
        try:
            if os.name != 'nt':
                database_path.chmod(0o600)
            source.backup(target)
        finally:
            target.close()
            source.close()

    if database_path.exists() and os.name != 'nt':
        database_path.chmod(0o600)
    return str(database_path)
