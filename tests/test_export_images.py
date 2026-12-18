import base64
import io
import json
import sys
from pathlib import Path

import PIL.Image
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "tools"))
from export_images import export_image


def png_b64(size, color):
    buffer = io.BytesIO()
    PIL.Image.new("RGB", size, color).save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode()


def write_notebook(path, images):
    cells = [
        {"cell_type": "code", "source": [], "outputs": [{"output_type": "display_data", "data": {"image/png": i}}]}
        for i in images
    ]
    path.write_text(json.dumps({"cells": cells}), encoding="utf-8")


def test_export_writes_1200_by_627_png_with_notebook_name(tmp_path):
    notebook = tmp_path / "07-demo.ipynb"
    write_notebook(notebook, [png_b64((800, 400), "red")])
    path = export_image(notebook, tmp_path / "images")
    assert path == tmp_path / "images" / "07-demo.png"
    assert PIL.Image.open(path).size == (1200, 627)


def test_export_uses_last_image_and_keeps_white_margin(tmp_path):
    notebook = tmp_path / "07-demo.ipynb"
    write_notebook(notebook, [png_b64((100, 100), "red"), png_b64((627, 627), "blue")])
    image = PIL.Image.open(export_image(notebook, tmp_path / "images")).convert("RGB")
    assert image.getpixel((600, 313)) == (0, 0, 255)
    assert image.getpixel((5, 313)) == (255, 255, 255)


def test_export_fails_when_notebook_has_no_image(tmp_path):
    notebook = tmp_path / "07-demo.ipynb"
    write_notebook(notebook, [])
    with pytest.raises(ValueError, match="07-demo"):
        export_image(notebook, tmp_path / "images")
