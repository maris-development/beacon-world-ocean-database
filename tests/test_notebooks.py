import json
import re
from pathlib import Path

import PIL.Image
import pytest

ROOT = Path(__file__).parent.parent
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))

SETUP_CELL = '''from beacon_api import Client

client = Client("https://beacon-wod.maris.nl", user_agent="beacon-wod-notebooks")'''


def source(cell):
    return "".join(cell["source"])


@pytest.fixture(params=NOTEBOOKS, ids=lambda p: p.stem)
def nb(request):
    data = json.loads(request.param.read_text(encoding="utf-8"))
    data["path"] = request.param
    return data


def code_cells(nb):
    return [c for c in nb["cells"] if c["cell_type"] == "code"]


def all_markdown(nb):
    return "\n".join(source(c) for c in nb["cells"] if c["cell_type"] == "markdown")


def test_first_cell_has_title_badge_and_question(nb):
    first = source(nb["cells"][0])
    number = nb["path"].stem[:2]
    assert first.startswith(f"# {number}. ")
    assert "colab-badge.svg" in first
    assert f"/blob/main/notebooks/{nb['path'].name}" in first
    assert "## Question" in first


def test_setup_cell_matches_template(nb):
    setup = source(code_cells(nb)[0])
    assert setup.startswith("%pip install -q beacon-api==1.3.4 ")
    if "beacondb" in setup:
        assert "beacondb==2.1.0" in setup
    assert SETUP_CELL in setup


def test_has_learned_and_try_next_sections(nb):
    text = all_markdown(nb)
    assert "## What you learned" in text
    assert "## Try next" in text


def test_image_exists_with_linkedin_size(nb):
    image = ROOT / "images" / f"{nb['path'].stem}.png"
    assert image.exists()
    assert PIL.Image.open(image).size == (1200, 627)


def test_notebook_has_outputs(nb):
    assert any(c.get("outputs") for c in code_cells(nb))


def test_no_json_query_and_no_credential(nb):
    code = "\n".join(source(c) for c in code_cells(nb))
    for banned in ('"from":', "basic_auth", "jwt_token", "token", ".query(", "raw.githubusercontent", "wod_helpers"):
        assert banned not in code


def test_queries_filter_nulls(nb):
    code = "\n".join(source(c) for c in code_cells(nb))
    for sql in re.findall(r'"""(.*?)"""', code, flags=re.S):
        if "temperature" in sql and "easy_wod" in sql:
            assert "temperature IS NOT NULL" in sql or "temperature_qc = 0" in sql


def test_each_query_cell_shows_time_and_rows(nb):
    cells = [source(c) for c in code_cells(nb)]
    for cell in cells:
        if ".to_pandas_dataframe()" in cell:
            assert cell.startswith("%%time\n")
            assert "rows" in cell


def test_last_cell_links_to_beacon(nb):
    last = source(nb["cells"][-1])
    assert "https://github.com/maris-development/beacon)" in last
    assert "https://docs.beacon-datalake.org/" in last


def test_use_case_notebooks_start_with_demonstration_warning(nb):
    if "use-case" not in nb["path"].stem:
        pytest.skip("not a use case notebook")
    first = source(nb["cells"][0])
    assert "DEMONSTRATION ONLY. THIS IS NOT A SCIENTIFIC RESULT." in first
    assert first.index("DEMONSTRATION ONLY") < first.index("## Question")
    assert "not a scientific result" in source(nb["cells"][-2])
