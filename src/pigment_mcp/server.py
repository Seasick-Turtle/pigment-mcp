"""MCP server entry point. MCP-4 onward.

Shape (from the MCP Python SDK's FastMCP API):

    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("pigment")

    @mcp.tool()
    def search_paints(query: str, brand: str | None = None, limit: int = 10) -> list[dict]:
        '''Docstring = the tool description the model reads.'''
        ...

    @mcp.resource("paints://brands")
    def brands() -> str: ...

    @mcp.prompt()
    def plan_paint_recipe(target_description: str) -> str: ...

    def main(): mcp.run()           # stdio transport by default

FastMCP builds each tool's JSON schema from the type hints and the docstring,
so the type hints and docstrings ARE your API design here.
"""

from __future__ import annotations

# PSEUDOCODE
# 1. mcp = FastMCP("pigment")
# 2. conn = db.connect()          (one connection; FastMCP's stdio server is single-process)
# 3. For each function in tools.py:
#        define a thin @mcp.tool() wrapper with the user-facing signature and a GOOD docstring,
#        call tools.<fn>(conn, ...) and return .model_dump() / list of dicts
# 4. Register resources.py functions with @mcp.resource("paints://brands") / ("inventory://summary")
# 5. Register prompts.plan_paint_recipe with @mcp.prompt()
# 6. Never print() to stdout: on the stdio transport, stdout IS the protocol. Log to stderr.


def main() -> None:
    raise NotImplementedError("MCP-4: create FastMCP app and call mcp.run()")


if __name__ == "__main__":
    main()
