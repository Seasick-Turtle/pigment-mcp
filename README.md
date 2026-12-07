# pigment-mcp

An MCP (Model Context Protocol) server for a miniature-painting paint inventory. Once it's connected, Claude (Claude Code, Claude Desktop, or any MCP client) can search paints, manage what you own, and find the closest match to a colour using real colour science (CIEDE2000 in Lab space).

**Why it exists:** MCP is becoming the standard way to connect models to real systems. Building a server teaches tool design (names, descriptions, schemas), resources, prompts, and error handling. It also works as a small backend exercise with a fast feedback loop.

Related: this is the portfolio version of Palettemancer's matching idea. Later, `db.py` could point at Palettemancer's data instead of the seed CSV.

## Stack
Python 3.13, uv, the official MCP Python SDK (`mcp`, using `FastMCP`), SQLite, Pydantic, pytest.

## Layout
```
src/pigment_mcp/
  server.py     FastMCP app; registers tools, resources, prompts; main()
  db.py         SQLite connection, schema, seed import
  schema.sql    paints, inventory
  color.py      hex -> sRGB -> XYZ -> Lab, CIEDE2000 delta E
  tools.py      search_paints, get_paint, list_inventory, add_to_inventory,
                remove_from_inventory, find_closest_paints, mix_suggestion (stretch)
  resources.py  paints://brands, inventory://summary
  prompts.py    plan_paint_recipe prompt
data/seed_paints.csv   sample data with made-up names (replace with your own collection)
```

## Run
```bash
uv sync
uv run mcp dev src/pigment_mcp/server.py      # MCP Inspector in the browser: test every tool by hand
claude mcp add pigment -- uv --directory ~/dev/pigment-mcp run pigment-mcp   # use it from Claude Code
```

Check the MCP Python SDK README (github.com/modelcontextprotocol/python-sdk) for the current `FastMCP` decorators. The stubs follow its documented `@mcp.tool()`, `@mcp.resource(uri)` and `@mcp.prompt()` pattern.
