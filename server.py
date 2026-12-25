"""MCP server that exposes vision tools to an Agent.

Motivation: the main LLM may not accept image input. Instead of swapping
the model, this server wraps image capabilities as external tools the
Agent can call through Function Calling / MCP tool invocation, with a
fixed contract: image path in -> structured dict out.

Run:  python server.py        (stdio transport)
"""
from mcp.server.fastmcp import FastMCP

import vision_tools

mcp = FastMCP("vision-tools")


@mcp.tool()
def get_image_info(path: str) -> dict:
    """Get format, mode, dimensions and file size of an image."""
    return vision_tools.get_image_info(path)


@mcp.tool()
def resize_image(path: str, width: int, height: int, output_path: str) -> dict:
    """Resize an image to width x height and save it to output_path."""
    return vision_tools.resize_image(path, width, height, output_path)


@mcp.tool()
def convert_format(path: str, output_path: str) -> dict:
    """Convert an image to the format implied by output_path's extension."""
    return vision_tools.convert_format(path, output_path)


@mcp.tool()
def edge_detect(path: str, output_path: str) -> dict:
    """Detect edges in an image and save the result to output_path."""
    return vision_tools.edge_detect(path, output_path)


@mcp.tool()
def dominant_colors(path: str, top_n: int = 5) -> dict:
    """Return the top_n most frequent colours in an image as hex strings."""
    return vision_tools.dominant_colors(path, top_n)


if __name__ == "__main__":
    mcp.run()
