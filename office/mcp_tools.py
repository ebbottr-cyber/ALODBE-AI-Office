"""Read-only MCP tools over stdio; no shell, network or mutation tools."""
from fastmcp import FastMCP
from .organization import organization
from .skill_registry import available_skills
from .core import resources

mcp = FastMCP("ALODBE Office")

@mcp.tool
def list_agents() -> list[dict]:
    """List office specialists."""
    return organization()

@mcp.tool
def list_skills(agent_id: str) -> list[dict]:
    """List planned and available skill metadata."""
    return available_skills(agent_id)

@mcp.tool
def resource_status() -> dict:
    """Return host memory pressure information."""
    return resources()

if __name__ == "__main__":
    mcp.run(transport="stdio")
