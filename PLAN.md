# pigment-mcp: Build Plan

Prefix **MCP**. Totals: 16 tickets, 29 points, about 2-3 one-week sprints (or one long weekend for MCP-1 to MCP-7).

## Sprint 1: A working server (12 pts)
- [x] **MCP-1 Repo + tooling** (1): git init, `uv sync`, ruff, pytest, CI.
- [ ] **MCP-2 Schema + seed** (2): `schema.sql`, `db.py` init + CSV import.
  - AC: fresh DB has every seed row; running init twice doesn't duplicate rows.
- [ ] **MCP-3 Colour maths** (3): hex -> Lab, CIEDE2000.
  - AC: tests pass against the published Sharma et al. CIEDE2000 test pairs (at least 5 pairs, tolerance 1e-4).
- [ ] **MCP-4 First tools: search_paints, get_paint** (2): wired into FastMCP.
  - AC: both work in the MCP Inspector; an unknown id returns a helpful error, not a stack trace.
- [ ] **MCP-5 find_closest_paints** (2): top-k by delta E, optional `owned_only`.
  - AC: given a paint's own hex, it returns itself first with delta E 0.
- [ ] **MCP-6 Inventory tools** (2): list / add / remove with quantity and status (full, low, empty).
  - AC: add is idempotent per paint id (it increments); remove below 0 is rejected.

## Sprint 2: Make it good for a model (8 pts)
- [ ] **MCP-7 Connect to Claude Code** (1): `claude mcp add ...`; ask Claude "what do I own that's close to #3B5E2B?"
  - AC: screenshot or transcript in the README.
- [ ] **MCP-8 Tool description pass** (2): rewrite names, descriptions and argument docs from what you saw Claude get wrong.
  - AC: DECISIONS.md lists 3 before/after descriptions and the behaviour change each one fixed.
- [ ] **MCP-9 Resources** (2): `paints://brands`, `inventory://summary`.
  - AC: visible and readable in the Inspector.
- [ ] **MCP-10 Prompt** (1): `plan_paint_recipe(target_description)`.
  - AC: shows up as a slash command in Claude Code.
- [ ] **MCP-11 Tool tests** (2): call tool functions directly with a temp DB.

## Security (5 pts, do alongside Sprint 1-2)
- [ ] **MCP-13 Parameterized SQL only** (1): every query in `db.py` uses `?` placeholders; no f-strings or concatenation in SQL.
  - AC: a test calls `search_paints` with `"'; DROP TABLE paints; --"` and the table survives; ruff's `S608` rule is on.
- [ ] **MCP-14 Input limits** (1): max query length, `limit`/`k` clamped, hex validated, quantity bounds.
- [ ] **MCP-15 Writes need confirmation** (1): add/remove tools are annotated as destructive (MCP tool annotations) so clients ask before running them; README says to keep confirmation on.
- [ ] **MCP-16 Safe remote transport** (2, required before MCP-12 ships): TLS, auth on every request (OAuth per the MCP spec, or at least a bearer token), rate limit, request size limit. Any local HTTP mode binds to `127.0.0.1` and checks the `Origin` header (DNS-rebinding protection).
  - AC: a request without a token gets 401; a request with a foreign Origin is rejected.

## Stretch (4 pts)
- [ ] **MCP-12 Remote transport** (4): streamable HTTP transport + a bearer token, deployed (Fly.io or Railway); connect it to Claude via the API's MCP connector.
- Two-paint mix suggestion (approximate in Lab: weighted average, label it "approximate").
- Use evalkit to score how often Claude picks the right tool for 20 natural-language requests.
