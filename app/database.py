from pathlib import Path
from pony.orm import Database

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "booktracker.sqlite"

db = Database()
db.bind(provider="sqlite", filename=str(DB_PATH), create_db=True)
