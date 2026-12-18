"""Shared functions for the Beacon World Ocean Database notebooks."""

import time
import warnings
from pathlib import Path

import requests
from beacon_api import Client

BEACON_URL = "https://beacon-wod.maris.nl"
TABLE = "easy_wod"
MAX_ROWS = 1_000_000
# the web server refuses requests without a client name
USER_AGENT = "beacon-wod-notebooks"

_HERE = Path(__file__).parent
# Colab has no repo, so the image goes next to the notebook
IMAGES_DIR = _HERE.parent / "images" if (_HERE.parent / "images").is_dir() else _HERE / "images"


def connect(url: str = BEACON_URL) -> Client:
    """Return a client for the public Beacon WOD instance."""
    return Client(url, user_agent=USER_AGENT)


def timed_query(client, sql: str):
    """Run a SQL query, print the row count and the time, return a DataFrame."""
    start = time.perf_counter()
    try:
        df = client.sql_query(sql).to_pandas_dataframe()
    except (ConnectionError, TimeoutError, requests.ConnectionError, requests.Timeout) as error:
        raise RuntimeError(
            f"No connection to {BEACON_URL}. Try again later. Cause: {error}"
        ) from None
    seconds = time.perf_counter() - start
    if len(df) > MAX_ROWS:
        raise ValueError(
            f"The query returns more than {MAX_ROWS} rows. Add a filter or a LIMIT."
        )
    if df.empty:
        warnings.warn("The query returns 0 rows. Make the filter wider.", UserWarning)
    print(f"{len(df):,} rows in {seconds:.2f} s")
    return df


def save_figure(fig, name: str) -> Path:
    """Save the figure as a 1200 x 627 pixel PNG in the images folder."""
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    path = IMAGES_DIR / f"{name}.png"
    fig.set_size_inches(12, 6.27)
    fig.savefig(path, dpi=100)
    return path
