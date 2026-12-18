"""Export the last figure of each notebook as a 1200 x 627 pixel PNG.

Usage: python tools/export_images.py
"""

import base64
import io
import json
from pathlib import Path

import PIL.Image

SIZE = (1200, 627)


def export_image(notebook: Path, images_dir: Path) -> Path:
    """Write the last image output of the notebook to images_dir."""
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    images = [
        output["data"]["image/png"]
        for cell in cells
        for output in cell.get("outputs", [])
        if "image/png" in output.get("data", {})
    ]
    if not images:
        raise ValueError(f"{notebook.stem} has no image output. Run the notebook first.")
    figure = PIL.Image.open(io.BytesIO(base64.b64decode(images[-1]))).convert("RGB")
    scale = min(SIZE[0] / figure.width, SIZE[1] / figure.height)
    figure = figure.resize((round(figure.width * scale), round(figure.height * scale)), PIL.Image.LANCZOS)
    canvas = PIL.Image.new("RGB", SIZE, "white")
    canvas.paste(figure, ((SIZE[0] - figure.width) // 2, (SIZE[1] - figure.height) // 2))
    images_dir.mkdir(parents=True, exist_ok=True)
    path = images_dir / f"{notebook.stem}.png"
    canvas.save(path)
    return path


if __name__ == "__main__":
    root = Path(__file__).parent.parent
    for notebook in sorted((root / "notebooks").glob("*.ipynb")):
        print(export_image(notebook, root / "images"))
