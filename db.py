"""Builds the video library database and runs the SQL files in queries/.

All the SQL lives in .sql files. This module only loads the data and runs them.
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent
DATA_SCRIPT = ROOT / "data" / "video_library.sql"
QUERIES_DIR = ROOT / "queries"


def connect() -> sqlite3.Connection:
    """Create a fresh in-memory copy of the video library database."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row  # rows behave like dicts: row["customer_id"]
    conn.executescript(DATA_SCRIPT.read_text(encoding="utf-8"))
    # Turned on after loading: the script creates tables in alphabetical order,
    # so some rows are inserted before the table they reference exists.
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def load_query(name: str) -> str:
    """Return the SQL text of queries/<name>.sql."""
    return (QUERIES_DIR / f"{name}.sql").read_text(encoding="utf-8")


def is_written(sql: str) -> bool:
    """True if the file has SQL in it, not only comments and blank lines."""
    return any(
        line.strip() and not line.strip().startswith("--")
        for line in sql.splitlines()
    )


def run_query(conn: sqlite3.Connection, name: str, params: tuple = ()) -> list[sqlite3.Row]:
    """Run queries/<name>.sql and return all result rows."""
    return conn.execute(load_query(name), params).fetchall()
