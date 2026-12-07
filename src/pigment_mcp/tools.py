"""Tool implementations. MCP-4, 5, 6.

These are plain functions that take a connection and return plain data (dicts / Pydantic).
server.py wraps them with @mcp.tool(). That split makes them easy to unit test.

Tool-design rules (MCP-8 is where you refine them):
- Name tools as verb_noun, and keep the set small and distinct.
- The description tells the model WHEN to use the tool, not just what it does.
- Return compact, useful fields (id, name, brand, hex, delta_e). Leave out internal columns.
- Errors: raise ValueError with a message the MODEL can act on, e.g.
  "No paint with id 'x'. Use search_paints to find ids." FastMCP sends it back as a tool error.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel


class PaintOut(BaseModel):
    """TODO: id, brand, range_name, name, hex, finish"""


class MatchOut(BaseModel):
    """TODO: paint: PaintOut, delta_e: float (rounded to 2 places), owned: bool"""


def search_paints(conn, query: str, brand: str | None = None, limit: int = 10) -> list[PaintOut]:
    """PSEUDOCODE: clamp limit to 1..50; rows = db.search(...); map to PaintOut."""
    raise NotImplementedError


def get_paint(conn, paint_id: str) -> PaintOut:
    """PSEUDOCODE: row = db.get(...); if None raise ValueError(actionable message)."""
    raise NotImplementedError


def find_closest_paints(
    conn, hex_color: str, k: int = 5, owned_only: bool = False
) -> list[MatchOut]:
    """PSEUDOCODE
    1. target = color.hex_to_lab(hex_color)    (ValueError on bad hex ->
                                                say expected format "#RRGGBB")
    2. candidates = db.all_with_lab(conn, owned_only)
    3. score each with delta_e_2000; sort ascending; take k
    4. map to MatchOut (look up owned status)
    Note: a full scan is fine for a few thousand paints. Write that down in DECISIONS.md.
    """
    raise NotImplementedError


def list_inventory(conn, status: Literal["full", "low", "empty"] | None = None) -> list[dict]:
    raise NotImplementedError


def add_to_inventory(conn, paint_id: str, quantity: int = 1) -> dict:
    """Validate the paint exists and quantity >= 1, then db.upsert_inventory(delta=+quantity)."""
    raise NotImplementedError


def remove_from_inventory(conn, paint_id: str, quantity: int = 1) -> dict:
    """db.upsert_inventory(delta=-quantity); set status 'empty' at 0."""
    raise NotImplementedError
