import os
import sys

import pytest
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import vision_tools


@pytest.fixture()
def sample_image(tmp_path):
    path = tmp_path / "sample.png"
    Image.new("RGB", (40, 30), color=(200, 30, 30)).save(path)
    return str(path)


def test_get_image_info(sample_image):
    info = vision_tools.get_image_info(sample_image)
    assert info["format"] == "PNG"
    assert info["width"] == 40 and info["height"] == 30


def test_resize_image(sample_image, tmp_path):
    out = str(tmp_path / "small.png")
    result = vision_tools.resize_image(sample_image, 10, 10, out)
    assert result["width"] == 10
    with Image.open(out) as img:
        assert img.size == (10, 10)


def test_resize_rejects_bad_size(sample_image, tmp_path):
    with pytest.raises(ValueError):
        vision_tools.resize_image(sample_image, 0, 10, str(tmp_path / "x.png"))


def test_convert_format(sample_image, tmp_path):
    out = str(tmp_path / "sample.jpg")
    result = vision_tools.convert_format(sample_image, out)
    assert result["format"] == "JPG"
    assert os.path.isfile(out)


def test_edge_detect(sample_image, tmp_path):
    out = str(tmp_path / "edges.png")
    vision_tools.edge_detect(sample_image, out)
    assert os.path.isfile(out)


def test_dominant_colors(sample_image):
    result = vision_tools.dominant_colors(sample_image, top_n=1)
    assert result["colors"][0]["hex"] == "#C81E1E"


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        vision_tools.get_image_info("/nonexistent/image.png")
