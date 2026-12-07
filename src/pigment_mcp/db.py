"""SQLite access. MCP-2.

Keep this module the only place with SQL. tools.py calls these functions.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

DEFAULT_DB = Path.home() / ".local/share/pigment-mcp/pigment.db"
SEED_CSV = Path(__file__).parents[2] / "data" / "seed_paints.csv"


def connect(db_path: Path = DEFAULT_DB) -> sqlite3.Connection:
    """PSEUDOCODE
    1. db_path.parent.mkdir(parents=True, exist_ok=True)
    2. conn = sqlite3.connect(db_path); conn.row_factory = sqlite3.Row
    3. conn.execute("PRAGMA foreign_keys = ON")
    4. executescript(schema.sql)
    5. if paints table empty: seed_from_csv(conn, SEED_CSV)
    """
    raise NotImplementedError


def seed_from_csv(conn: sqlite3.Connection, csv_path: Path) -> int:
    """PSEUDOCODE
    for row in csv.DictReader:
        id = slugify(brand) + "-" + slugify(name)
        L, a, b = color.hex_to_lab(row["hex"])
        INSERT OR IGNORE INTO paints (...)
    return rows inserted
    """
    raise NotImplementedError


def search(conn, query: str, brand: str | None, limit: int) -> list[sqlite3.Row]:
    """LIKE match on name (case-insensitive), optional brand filter, ORDER BY brand, name."""
    raise NotImplementedError


def get(conn, paint_id: str) -> sqlite3.Row | None:
    raise NotImplementedError


def all_with_lab(conn, owned_only: bool) -> list[sqlite3.Row]:
    """JOIN inventory when owned_only (quantity > 0)."""
    raise NotImplementedError


def upsert_inventory(conn, paint_id: str, delta: int, status: str | None) -> sqlite3.Row:
    """INSERT ... ON CONFLICT(paint_id) DO UPDATE SET quantity = quantity + excluded.quantity.
    Reject a result below 0 (raise ValueError before writing)."""
    raise NotImplementedError
