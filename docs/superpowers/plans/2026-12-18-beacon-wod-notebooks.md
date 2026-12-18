# Beacon WOD Notebooks Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fill this repo with 10 numbered notebooks that show Beacon with the public World Ocean Database instance, plus a README gallery.

**Architecture:** One flat `notebooks/` folder. Each notebook is one use case with the same six parts. A small helper module supplies the connection, the timed query and the figure save. An offline test checks the structure of each notebook. A live run checks the content.

**Tech Stack:** Python 3.11+, `beacon-api`, `beacondb`, pandas, pyarrow, matplotlib, cartopy, xarray, netCDF4, jupyter, pytest.

**Spec:** `docs/superpowers/specs/2026-12-18-beacon-wod-notebooks-design.md`

## Global Constraints

- **Change after Task 1, by the owner:** no helper module and no download of code. `notebooks/wod_helpers.py` does not exist. Where a task says `timed_query` or `save_figure`, use a `%%time` query cell that prints the row count, and `python tools/export_images.py` for the images. The setup cell is: `%pip install -q beacon-api pandas pyarrow matplotlib cartopy`, `from beacon_api import Client`, `client = Client("https://beacon-wod.maris.nl", user_agent="beacon-wod-notebooks")`.
- Use `COUNT(depth)`, not `COUNT(*)` or `COUNT(time)`. The owner decided this.

- Instance: `https://beacon-wod.maris.nl`. Table: `easy_wod`. The owner gave this name.
- All queries use SQL. No JSON query format.
- All queries to the instance go through `beacon-api`. Exception: notebooks 09 and 10 use `beacondb` for local files.
- No DuckDB and no Polars. Local queries use `beacondb`. The owner decided this.
- The instance is a production system. Before each notebook run against it, state the target, the queries and the expected result in chat. Wait for "yes".
- Each query has a filter and a `LIMIT`, or is an aggregate that returns few rows. No result has more than 1 000 000 rows.
- A full-table aggregate is permitted. A notebook runs the same full-table aggregate one time only.
- No Arrow Flight SQL notebook. The public instance does not supply that endpoint.
- "Row count" means rows returned. Only notebook 01 gets the table size.
- No credential in a notebook. Do not commit `.env`, `.env.*`, keyfiles or `data/`.
- Pinned versions in `requirements.txt`. Notebooks 09 and 10 have a beta label for BeaconDB.
- Notebooks stay committed with outputs.
- Each notebook saves one image to `images/NN-name.png` at 1200 x 627 pixels.
- Commit messages: imperative summary, about 50 characters, no trailers.
- Repo URL for badges: `https://github.com/maris-development/beacon-world-ocean-database`. Branch for badges: `main`.

## Review Focus

1. A reader opens one notebook on Colab. `wod_helpers.py` is not there. The setup cell must get it. Test in Task 1 (`test_setup_cell_gets_helper`).
2. The instance is down or slow. The reader must see one clear message, not a long stack trace. Test in Task 1 (`test_timed_query_reports_connection_failure`).
3. A query returns zero rows, for example a region with no data. The plot cell must not fail with an obscure error. Test in Task 1 (`test_timed_query_warns_on_empty_result`).
4. A column contains nulls or fill values, for example temperature of 9.96e36. Plots must exclude them. Each notebook filters with `IS NOT NULL` and a physical range. Test in Task 1 (`test_queries_filter_nulls`).
5. The NCEI download of notebook 10 fails or the file is already there. The cell must skip an existing file and report a failed download clearly. Step in Task 7.

## File Structure

```
requirements.txt                 pinned versions
.gitignore                       data/, .env, .env.*, .ipynb_checkpoints/, __pycache__/
notebooks/wod_helpers.py         connect, timed_query, save_figure
notebooks/NN-name.ipynb          10 notebooks
images/NN-name.png               one image for each notebook
docs/easy_wod_schema.md          schema of the table, written in Task 2
tests/test_wod_helpers.py        offline unit tests with a fake client
tests/test_notebooks.py          offline structure tests for all notebooks
README.md                        gallery
```

## Notebook template

Each notebook has these cells in this order. `tests/test_notebooks.py` enforces it.

1. Markdown: `# NN. Title`, then one line with the Colab badge, then `## Question` with one sentence.
2. Code, setup cell. Exact content:

```python
%pip install -q beacon-api pandas pyarrow matplotlib cartopy
import os, urllib.request
if not os.path.exists("wod_helpers.py"):
    urllib.request.urlretrieve(
        "https://raw.githubusercontent.com/maris-development/beacon-world-ocean-database/main/notebooks/wod_helpers.py",
        "wod_helpers.py",
    )
from wod_helpers import connect, timed_query, save_figure
client = connect()
```

   Notebooks 09 and 10 add their own packages to the `%pip install` line.
3. Markdown and code: the queries. Each query goes through `timed_query`.
4. Code: the plot. The last plot calls `save_figure(fig, "NN-name")`.
5. Markdown: `## What you learned`, three bullets maximum.
6. Markdown: `## Try next`, two changes the reader can make, and a link to the next notebook.

Colab badge: `[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/NN-name.ipynb)`

Run command for one notebook, used in each task:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/NN-name.ipynb
```

---

### Task 1: Scaffold and helper module

**Files:**
- Create: `requirements.txt`, `.gitignore`, `notebooks/wod_helpers.py`, `tests/test_wod_helpers.py`, `tests/test_notebooks.py`

**Interfaces:**
- Produces, in `notebooks/wod_helpers.py`:
  - `BEACON_URL = "https://beacon-wod.maris.nl"`, `TABLE = 'easy_wod'`, `MAX_ROWS = 1_000_000`
  - `connect(url: str = BEACON_URL) -> beacon_api.Client`
  - `timed_query(client, sql: str) -> pandas.DataFrame`. It prints `"{rows:,} rows in {seconds:.2f} s"`.
  - `save_figure(fig: matplotlib.figure.Figure, name: str) -> pathlib.Path`. It writes `../images/{name}.png` relative to the module file, 1200 x 627 pixels.
- Produces, in `tests/test_notebooks.py`: parametrized structure tests on `notebooks/*.ipynb`.

- [ ] **Step 1: Find the `beacon-api` call names.** Read `https://docs.beacon-datalake.org/llms.txt` and the Python client page. Confirm `Client(url)`, `client.sql_query(sql)` and `.to_pandas_dataframe()`. Write the confirmed names in a comment-free note at the top of this task if they differ.

- [ ] **Step 2: Create `requirements.txt` and `.gitignore`.** Install the packages of the Tech Stack line in a new virtual environment. Pin each to the installed version with `==`. `.gitignore` contains: `data/`, `.env`, `.env.*`, `!.env.example`, `.ipynb_checkpoints/`, `__pycache__/`, `.venv/`.

- [ ] **Step 3: Write the failing helper tests** in `tests/test_wod_helpers.py`. Use a fake client whose `sql_query(sql).to_pandas_dataframe()` returns a prepared DataFrame.

```python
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
    # the template setup cell text contains the raw GitHub URL of wod_helpers.py
    assert "raw.githubusercontent.com/maris-development/beacon-world-ocean-database/main/notebooks/wod_helpers.py" in SETUP_CELL
```

`SETUP_CELL` is a string constant in `tests/test_notebooks.py` with the exact setup cell of the template, without the `%pip` line. Add `pillow` and `pytest` to `requirements.txt`.

- [ ] **Step 4: Run the tests.** Run: `pytest tests/test_wod_helpers.py -v`. Expected: FAIL, `wod_helpers` not found.

- [ ] **Step 5: Implement `notebooks/wod_helpers.py`.** `save_figure` sets the figure size to 12 x 6.27 inches and saves with `dpi=100` and no `bbox_inches="tight"`. `timed_query` uses `time.perf_counter`. The connection failure message names `BEACON_URL` and tells the reader to try again later. Add `IMAGES_DIR = Path(__file__).parent.parent / "images"`. `tests/conftest.py` adds `notebooks/` to `sys.path`.

- [ ] **Step 6: Run the tests.** Run: `pytest tests/test_wod_helpers.py -v`. Expected: 6 PASS.

- [ ] **Step 7: Write the structure tests** in `tests/test_notebooks.py`, parametrized on each `notebooks/*.ipynb`:

```python
def test_first_cell_has_title_badge_and_question(nb): ...   # "# NN. ", "colab-badge.svg", "## Question"
def test_setup_cell_matches_template(nb): ...                # starts with "%pip install -q", contains SETUP_CELL
def test_has_learned_and_try_next_sections(nb): ...          # "## What you learned", "## Try next"
def test_image_exists_with_linkedin_size(nb): ...            # images/<stem>.png is 1200 x 627
def test_notebook_has_outputs(nb): ...                       # min. one code cell has outputs
def test_no_json_query_and_no_credential(nb): ...            # no '"from":' query body, no "basic_auth", no "token"
def test_queries_filter_nulls(nb): ...                       # each SQL string with "temperature" contains "IS NOT NULL"
```

Run: `pytest tests/test_notebooks.py -v`. Expected: no tests collected, exit code 5. This is correct, because no notebook exists.

- [ ] **Step 8: Commit.** `git add requirements.txt .gitignore notebooks/wod_helpers.py tests/` then `git commit -m "Add helper module and notebook tests"`.

### Task 2: Schema check and notebook 01

**Files:**
- Create: `docs/easy_wod_schema.md`, `notebooks/01-quickstart.ipynb`, `images/01-quickstart.png`

**Interfaces:**
- Consumes: `connect`, `timed_query`, `save_figure`, `TABLE`.
- Produces: `docs/easy_wod_schema.md` with a table of column name, type and meaning, plus the total row count and the time range. Tasks 3 to 8 read it.

- [ ] **Step 1: Get approval.** State in chat: target `https://beacon-wod.maris.nl`; queries `SELECT * FROM easy_wod LIMIT 5`, `SELECT COUNT(*) FROM easy_wod`, `SELECT MIN(time), MAX(time) FROM easy_wod`; expected result 5 rows, one number, one date pair. Wait for "yes".
- [ ] **Step 2: Run the three queries** with `timed_query`. Write `docs/easy_wod_schema.md`. Record the quality flag columns, the instrument or dataset column and the fill values, if there are any.
- [ ] **Step 3: Report to the owner** which columns exist apart from temperature (salinity, oxygen, others). If a use case of Tasks 4 to 6 cannot work with the schema, stop and ask.
- [ ] **Step 4: Write `01-quickstart.ipynb`** with the template. Question: "What is in the World Ocean Database instance?" Content: connect, show the schema as a table, show the row count, one query of surface temperature (depth < 10 m) for one recent month with `LIMIT 200000`, one global scatter map on a cartopy Robinson projection.
- [ ] **Step 5: Get approval and run it.** State the queries of the notebook. Wait for "yes". Run the nbconvert command.
- [ ] **Step 6: Run the tests.** Run: `pytest tests/ -v`. Expected: all PASS.
- [ ] **Step 7: Commit.** `git commit -m "Add schema notes and quickstart notebook"`.

### Task 3: Notebook 02, query filters

**Files:**
- Create: `notebooks/02-query-filters.ipynb`, `images/02-query-filters.png`

**Interfaces:**
- Consumes: helpers, `docs/easy_wod_schema.md`.

- [ ] **Step 1: Write the notebook.** Question: "How do I select by time, depth and region?" Four SQL queries, each with a small result table: a time range, a depth range, a bounding box (North Sea: 51 to 61 N, -4 to 9 E), and the three together with `ORDER BY time`. One aggregate: measurements for each year in the box. Plot: bar chart of measurements for each year.
- [ ] **Step 2: Get approval and run it.** Same procedure as Task 2 Step 5.
- [ ] **Step 3: Run the tests.** `pytest tests/ -v`. Expected: all PASS.
- [ ] **Step 4: Commit.** `git commit -m "Add query filters notebook"`.

### Task 4: Notebooks 03 to 05, visualizations

**Files:**
- Create: `notebooks/03-maps.ipynb`, `notebooks/04-profiles-and-sections.ipynb`, `notebooks/05-time-series.ipynb`, and the three images.

- [ ] **Step 1: Write `03-maps.ipynb`.** Question: "Where are the measurements?" One full-table aggregate: count for each 1 degree cell, `GROUP BY FLOOR(latitude), FLOOR(longitude)`. Maximum 64 800 rows. Plot: global density map with a log color scale.
- [ ] **Step 2: Write `04-profiles-and-sections.ipynb`.** Question: "How does temperature change with depth?" Query 1: all levels in a 2 degree box in the subtropical North Atlantic for one year, plot temperature against depth with the depth axis inverted. Query 2: mean temperature for each 1 degree latitude and 50 m depth bin along 30 W (29 to 31 W), 60 S to 60 N, 0 to 2000 m. Plot: section with `pcolormesh`.
- [ ] **Step 3: Write `05-time-series.ipynb`.** Question: "How does one location change with time?" Query: monthly mean temperature, 0 to 10 m, in a 2 degree box at a well-sampled location. Select the location from the density result of notebook 03. Plot: time series with a 12 month running mean.
- [ ] **Step 4: Get approval and run the three notebooks**, one at a time.
- [ ] **Step 5: Examine each image.** Read each PNG. Confirm that the plot has axis labels, units, a title and no fill-value artifacts.
- [ ] **Step 6: Run the tests and commit.** `pytest tests/ -v`, all PASS. `git commit -m "Add map, profile and time series notebooks"`.

### Task 5: Notebook 09, exports and local query

**Files:**
- Create: `notebooks/09-export-and-local-query.ipynb`, `images/09-export-and-local-query.png`

- [ ] **Step 1: Read the BeaconDB docs.** Page: BeaconDB quick start. Record the calls for connect, `read_parquet` and result to pandas. Task 7 uses the same notes.
- [ ] **Step 2: Write `09-export-and-local-query.ipynb`.** First markdown cell has a beta label for BeaconDB with the pinned version. Question: "How do I continue on my laptop?" Part 1: one query for the North Sea box, one year, saved with `to_parquet("data/north_sea.parquet")`, `to_geoparquet` and `to_netcdf("data/north_sea.nc")`. Print the three file sizes. Part 2: query the local Parquet file with `beacondb` SQL: mean temperature for each month. Plot: the monthly mean. Part 3, short: open the NetCDF file with `xarray.open_dataset` and show the dataset. Three code lines maximum, no plot. Extra pip packages: `beacondb xarray netCDF4`.
- [ ] **Step 3: Confirm that `data/` stays out of git.** Run: `git status --short`. Expected: no path under `data/`.
- [ ] **Step 4: Get approval, run, test and commit.** `git commit -m "Add export and local query notebook"`.

### Task 6: Notebooks 06 to 08, science use cases

**Files:**
- Create: `notebooks/06-use-case-warming-trend.ipynb`, `notebooks/07-use-case-seasonal-cycle.ipynb`, `notebooks/08-use-case-data-coverage.ipynb`, and the three images.

- [ ] **Step 1: Write `08-use-case-data-coverage.ipynb` first.** Question: "How did ocean observation grow in 100 years?" One full-table aggregate: count for each decade and 2 degree cell. Plot: four small maps (1920s, 1960s, 1990s, 2010s) with one color scale. Its result selects the basin for notebook 06.
- [ ] **Step 2: Write `06-use-case-warming-trend.ipynb`.** Question: "Does one basin get warmer?" Use the basin with the best coverage from 1960 (default: North Atlantic, 20 to 60 N, 80 W to 0). Query: mean temperature for each year, 0 to 700 m, with a quality flag filter if the schema has one. Plot: anomaly against the 1961 to 1990 mean, with a linear trend line. The "What you learned" part states that this is a simple mean with no gridding and no bias correction.
- [ ] **Step 3: Write `07-use-case-seasonal-cycle.ipynb`.** Question: "How large is the seasonal cycle?" Query: mean temperature for each month and 10 m depth bin, 0 to 200 m, in a 5 degree box in the North Atlantic. Plot: month against depth with contours.
- [ ] **Step 4: Get approval, run one at a time, examine each image, test and commit.** `git commit -m "Add science use case notebooks"`.

### Task 7: Notebook 10, local analysis with BeaconDB

**Files:**
- Create: `notebooks/10-beacondb-local-wod.ipynb`, `images/10-beacondb-local-wod.png`

- [ ] **Step 1: Read the BeaconDB docs.** Pages: the notes of Task 5 and `/docs/2.1.0/formats/netcdf-reference#ragged-files`. Record the calls for connect, `read_netcdf` on a ragged file and result to pandas.
- [ ] **Step 2: Find the NCEI download URL** for one WOD ragged NetCDF file: one year, one instrument type (CTD), smaller than 500 MB. Tell the owner the file name, the source and the size. Wait for "yes" before the download.
- [ ] **Step 3: Write the notebook.** First markdown cell has a beta label for BeaconDB with the pinned version. The download cell skips an existing file and raises a `RuntimeError` with the URL if the download fails. Question: "How do I analyze WOD files on my laptop?" Content: download to `data/`, show the ragged structure with xarray (profiles and levels), query with `beacondb` SQL as one row for each level, plot a profile set. Then run the equivalent query on the instance with `beacon-api` and compare the row counts and the times in one small table.
- [ ] **Step 4: Get approval for the instance query, run, test and commit.** `git commit -m "Add BeaconDB local analysis notebook"`.

### Task 8: README gallery and full verification

**Files:**
- Create: `README.md`

- [ ] **Step 1: Write `README.md`.** Parts: one paragraph on what the repo shows; a "Try it in 2 minutes" block with the Colab badge of notebook 01 and three lines of code; the gallery as a table with image, question and badge for each notebook, grouped by the six chapters of the spec; local setup (`pip install -r requirements.txt`, `jupyter lab`); a fair-use note that asks the reader to keep queries small; links to the Beacon repo and docs; the MIT license line.
- [ ] **Step 2: Check the links.** Each image path and each notebook path in the README exists. Run a script that extracts the relative links and asserts `Path.exists()`.
- [ ] **Step 3: Run the full test set.** Run: `pytest tests/ -v`. Expected: all PASS, with tests collected for each notebook.
- [ ] **Step 4: Clean run.** Make a new virtual environment, `pip install -r requirements.txt`, get approval, run each notebook one time with nbconvert. Expected: exit code 0 for each.
- [ ] **Step 5: Test one notebook on Colab.** Ask the owner to open the badge of notebook 01 after the merge to `main`. The raw URL of the helper works only after that merge.
- [ ] **Step 6: Commit.** `git commit -m "Add README gallery"`.
