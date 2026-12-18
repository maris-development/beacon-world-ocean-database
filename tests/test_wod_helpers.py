import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import PIL.Image
import pytest

import wod_helpers
from wod_helpers import save_figure, timed_query
from test_notebooks import SETUP_CELL


class FakeQuery:
    def __init__(self, result):
        self.result = result

    def to_pandas_dataframe(self):
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


class FakeClient:
    def __init__(self, result):
        self.result = result

    def sql_query(self, sql):
        return FakeQuery(self.result)


FailingClient = FakeClient


def test_timed_query_returns_frame_and_prints_rows_and_time(capsys):
    df = timed_query(FakeClient(pd.DataFrame({"a": [1, 2, 3]})), "SELECT 1")
    assert len(df) == 3
    assert re.search(r"3 rows in \d+\.\d{2} s", capsys.readouterr().out)


def test_timed_query_rejects_more_than_max_rows(monkeypatch):
    monkeypatch.setattr(wod_helpers, "MAX_ROWS", 2)
    with pytest.raises(ValueError, match="more than 2 rows"):
        timed_query(FakeClient(pd.DataFrame({"a": [1, 2, 3]})), "SELECT 1")


def test_timed_query_warns_on_empty_result():
    with pytest.warns(UserWarning, match="0 rows"):
        df = timed_query(FakeClient(pd.DataFrame({"a": []})), "SELECT 1")
    assert df.empty


def test_timed_query_reports_connection_failure():
    with pytest.raises(RuntimeError, match="beacon-wod.maris.nl"):
        timed_query(FailingClient(ConnectionError("boom")), "SELECT 1")


def test_save_figure_writes_1200_by_627_png(tmp_path, monkeypatch):
    monkeypatch.setattr(wod_helpers, "IMAGES_DIR", tmp_path)
    path = save_figure(plt.figure(), "99-test")
    assert path == tmp_path / "99-test.png"
    assert PIL.Image.open(path).size == (1200, 627)


def test_setup_cell_gets_helper():
    assert (
        "raw.githubusercontent.com/maris-development/beacon-world-ocean-database/main/notebooks/wod_helpers.py"
        in SETUP_CELL
    )


def test_connect_sends_user_agent(monkeypatch):
    calls = {}

    def fake_client(url, **kwargs):
        calls["url"] = url
        calls.update(kwargs)

    monkeypatch.setattr(wod_helpers, "Client", fake_client)
    wod_helpers.connect()
    assert calls["url"] == "https://beacon-wod.maris.nl"
    assert calls["user_agent"] == "beacon-wod-notebooks"
