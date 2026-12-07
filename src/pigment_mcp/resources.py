"""Resources: read-only context a client can attach. MCP-9.

Tools are for the model to call; resources are for the user or client to pull in as context.
"""

from __future__ import annotations


def brands_resource(conn) -> str:
    """paints://brands -> markdown list of brands with paint counts (GROUP BY brand)."""
    raise NotImplementedError


def inventory_summary_resource(conn) -> str:
    """inventory://summary -> markdown: totals by status, then 'running low' paints."""
    raise NotImplementedError
