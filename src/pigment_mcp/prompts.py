"""Prompts: reusable templates that show up as slash commands in clients. MCP-10."""

from __future__ import annotations


def plan_paint_recipe(target_description: str) -> str:
    """Return a prompt asking the model to:
    1. pick a base / shade / highlight for `target_description` (e.g. "weathered bronze armour")
    2. use find_closest_paints with owned_only=True first, then without, for anything missing
    3. output a step list and a shopping list of paints the user doesn't own
    """
    raise NotImplementedError
