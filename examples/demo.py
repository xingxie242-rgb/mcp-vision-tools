"""Direct-call demo without an MCP client."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from PIL import Image
import vision_tools

sample = os.path.join(os.path.dirname(__file__), "sample.png")
Image.new("RGB", (120, 80), color=(30, 90, 200)).save(sample)
print(vision_tools.get_image_info(sample))
print(vision_tools.dominant_colors(sample, top_n=3))
