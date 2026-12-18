from pathlib import Path

import yaml

ROOT = Path(__file__).parent.parent


def toc_files(entries):
    for entry in entries:
        if "file" in entry:
            yield entry["file"]
        yield from toc_files(entry.get("children", []))


def test_each_notebook_is_in_the_website_contents_in_order():
    config = yaml.safe_load((ROOT / "myst.yml").read_text(encoding="utf-8"))
    files = list(toc_files(config["project"]["toc"]))
    notebooks = sorted(f"notebooks/{p.name}" for p in (ROOT / "notebooks").glob("*.ipynb"))
    assert [f for f in files if f.endswith(".ipynb")] == notebooks
    for file in files:
        assert (ROOT / file).exists(), file


def test_website_build_does_not_run_notebooks():
    workflow = (ROOT / ".github" / "workflows" / "website.yml").read_text(encoding="utf-8")
    assert "jupyter book build --html" in workflow
    assert "--execute" not in workflow


def test_website_menu_links_to_beacon():
    config = yaml.safe_load((ROOT / "myst.yml").read_text(encoding="utf-8"))
    urls = [item["url"] for item in config["site"]["nav"]]
    assert "https://github.com/maris-development/beacon" in urls
    assert "https://docs.beacon-datalake.org/" in urls
