from __future__ import annotations
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / 'data'
DB_DIR = PROJECT_ROOT / 'db'
SQLITE_PATH = DATA_DIR / 'state.db'
DUCKDB_PATH = DB_DIR / 'analytics.duckdb'

def ensure_dirs() -> None:
    for p in [DATA_DIR, DB_DIR, PROJECT_ROOT/'logs', DATA_DIR/'uploads']:
        p.mkdir(parents=True, exist_ok=True)

def now_iso() -> str:
    return datetime.now().replace(microsecond=0).isoformat()
