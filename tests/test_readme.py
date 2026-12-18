import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")


def test_relative_links_and_images_exist():
    targets = re.findall(r'\]\((?!http)([^)#]+)\)', README) + re.findall(r'src="(?!http)([^"]+)"', README)
    assert targets
    for target in targets:
        assert (ROOT / target).exists(), target


def test_each_notebook_is_in_the_gallery_with_a_badge():
    for notebook in (ROOT / "notebooks").glob("*.ipynb"):
        assert f"(notebooks/{notebook.name})" in README
        assert f"/blob/main/notebooks/{notebook.name})" in README


def test_gallery_titles_have_one_number():
    assert not re.search(r"\d\d\. \d\d\. ", README)
    for number in range(1, 11):
        assert f"**[{number:02d}. " in README


def test_readme_warns_that_use_cases_are_demonstrations():
    section = README.split("### Science use cases")[1].split("###")[0]
    assert "DEMONSTRATION ONLY" in section
