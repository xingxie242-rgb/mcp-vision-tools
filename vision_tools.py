"""Core image-processing functions exposed as MCP tools.

Each function takes plain arguments and returns a JSON-serialisable dict,
so the same logic can be unit-tested without an MCP client and reused
by any Agent through the tool contract in server.py.
"""
from __future__ import annotations

import os
from collections import Counter

from PIL import Image, ImageFilter


def _open(path: str) -> Image.Image:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"image not found: {path}")
    return Image.open(path)


def get_image_info(path: str) -> dict:
    """Return basic metadata for an image file."""
    with _open(path) as img:
        return {
            "path": os.path.abspath(path),
            "format": img.format,
            "mode": img.mode,
            "width": img.width,
            "height": img.height,
            "size_bytes": os.path.getsize(path),
        }


def resize_image(path: str, width: int, height: int, output_path: str) -> dict:
    """Resize an image to an exact size and save it to output_path."""
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")
    with _open(path) as img:
        resized = img.resize((width, height))
        resized.save(output_path)
    return {"output_path": os.path.abspath(output_path), "width": width, "height": height}


def convert_format(path: str, output_path: str) -> dict:
    """Convert an image to the format implied by output_path's extension."""
    with _open(path) as img:
        converted = img.convert("RGB") if output_path.lower().endswith((".jpg", ".jpeg")) else img
        converted.save(output_path)
    return {"output_path": os.path.abspath(output_path), "format": os.path.splitext(output_path)[1].lstrip(".").upper()}


def edge_detect(path: str, output_path: str) -> dict:
    """Run a simple edge-detection filter and save the result."""
    with _open(path) as img:
        edges = img.convert("L").filter(ImageFilter.FIND_EDGES)
        edges.save(output_path)
    return {"output_path": os.path.abspath(output_path), "filter": "FIND_EDGES"}


def dominant_colors(path: str, top_n: int = 5) -> dict:
    """Return the most frequent colours (downsampled) as hex strings."""
    if top_n <= 0:
        raise ValueError("top_n must be positive")
    with _open(path) as img:
        small = img.convert("RGB").resize((64, 64))
        counts = Counter(small.getdata())
    colors = [
        {"hex": "#{:02X}{:02X}{:02X}".format(*rgb), "count": count}
        for rgb, count in counts.most_common(top_n)
    ]
    return {"colors": colors}
