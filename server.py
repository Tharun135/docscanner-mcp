from pathlib import Path

from mcp.server.fastmcp import FastMCP

from tools.readability import readability_score as compute_readability_score
from tools.review import run_review
from tools.style import style_check as run_style_check
from tools.summary import summarize_document as build_summary

BASE_DIR = Path(__file__).parent
mcp = FastMCP("DocScanner MCP Server v1")


@mcp.tool()
def review_document(document: str) -> dict:
    """Review a document and return structured issues."""
    return {"issues": run_review(document)}


@mcp.tool()
def readability_score(document: str) -> dict:
    """Calculate readability metrics for a document."""
    return compute_readability_score(document)


@mcp.tool()
def style_check(document: str) -> dict:
    """Check a document for style violations."""
    return run_style_check(document)


@mcp.tool()
def summarize_document(document: str) -> dict:
    """Summarize a document in a short JSON response."""
    return build_summary(document)


@mcp.resource("style-guide://main")
def style_guide() -> str:
    return (BASE_DIR / "resources" / "style_guide.md").read_text(encoding="utf-8")


@mcp.resource("rules://review")
def review_rules() -> str:
    return (BASE_DIR / "resources" / "review_rules.md").read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()