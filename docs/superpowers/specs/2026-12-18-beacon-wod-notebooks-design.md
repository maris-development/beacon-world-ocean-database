# Beacon World Ocean Database notebooks: design

Date: 2026-12-18

## Intent

This repo is a public showcase for Beacon with the World Ocean Database (WOD) instance.
It contains notebooks that show queries, visualizations, setups and local analysis.
The owner shares the notebooks on LinkedIn later.
The purpose is that readers try Beacon.

## Audience

The repo has two audiences. Each notebook must work for the two.

- Oceanographers want a science result, for example a trend or a section plot.
- Data engineers want speed and architecture, for example 3.3 billion rows in seconds.

Rule: each notebook answers one ocean question and shows the query time and the row count.

## Goals

- A reader runs the first query in less than two minutes, with no account and no download.
- Each notebook is one use case and the source for one LinkedIn post.
- Each notebook makes a minimum of one image that is good for a post.
- The README is a gallery: one image, one sentence and one Colab badge for each notebook.
- One chapter shows local analysis with BeaconDB on WOD ragged NetCDF files.

## Non-goals

- No documentation website in this phase. The structure must permit a Jupyter Book later.
- No Beacon server installation guide. The Beacon docs supply that.
- No LinkedIn post text in this phase.
- No separate NetCDF and xarray notebook. Notebook 09 contains a short NetCDF part. The owner decided this.
- No Arrow Flight SQL notebook. The owner removed it.
- No new science results. The use cases show known ocean patterns.

## Anti-goals

- A notebook that fails on a clean Colab session.
- A notebook that puts a heavy load on the public instance.
- A notebook that needs a credential.
- A claim about speed that the notebook does not measure.

## Facts

- Public instance: `https://beacon-wod.maris.nl`. No account is necessary.
- Table: `easy_wod`. Source: NCEI CF ragged NetCDF. Size: 3.3 billion measurements.
- Known columns: `time`, `latitude`, `longitude`, `depth`, `temperature`. The full schema is not in the docs.
- Python client: `beacon-api` on PyPI. `Client(url).sql_query(sql)` returns pandas, Parquet, GeoParquet, CSV or NetCDF.
- HTTP: `POST /api/query` with a `sql` key or a JSON query, and an `output.format` key.
- Arrow Flight SQL: the public instance does not supply this endpoint. The owner confirmed this.
- BeaconDB: `beacondb` on PyPI, beta, in-process. It reads ragged NetCDF with one row for each level.
- Docs: `https://docs.beacon-datalake.org/`. Machine-readable index: `https://docs.beacon-datalake.org/llms.txt`.
- The repo contains only a `LICENSE` file.

## Constraints

- The public instance is a production system. Get the approval of the owner before each first live query type.
- Each query in a notebook has a filter and a `LIMIT`, or an aggregate that returns few rows.
- Aggregates on the full table are permitted. The owner decided this. No notebook runs the same full-table aggregate more than one time.
- All queries use SQL. No notebook uses the JSON query format. The owner decided this.
- All queries to the instance go through the `beacon-api` PyPI package. The owner decided this.
- Local queries use `beacondb`: notebook 09 on an exported Parquet file and notebook 10 on WOD files. No DuckDB and no Polars. The owner decided this.
- BeaconDB is in beta. Pin the version and put a beta label on notebooks 09 and 10.
- Do not commit `.env` files or keyfiles.

## Approaches

1. **Flat numbered notebooks (selected).** One `notebooks/` folder, one use case for each notebook, README as gallery. Low effort and fast to publish. GitHub does not show interactive plots.
2. **Jupyter Book on GitHub Pages.** A website with chapters and search. Best link for LinkedIn. It adds a build pipeline that queries the live instance. Possible later with the same notebooks.
3. **Two tracks, science and engineering.** A clear path for each audience. It doubles the work and divides the story.

The owner selected approach 1. Reason: a LinkedIn post needs an image and a one-click run more than a website.

## Repo structure

```
README.md                  gallery, quickstart, links to Beacon
requirements.txt           pinned versions
notebooks/
  01-quickstart.ipynb
  02-query-filters.ipynb
  ...
  10-beacondb-local-wod.ipynb
images/                    one PNG for each notebook, used by README and posts
tools/export_images.py     makes the PNG files from the notebook outputs
.gitignore                 data/, .env, .env.*, checkpoints
data/                      local downloads, not committed
```

## Notebooks

Each notebook has the same parts: the question, the setup cell, the query with time and row count, the plot, "what you learned", "try next".

| No. | Name | Question | Output |
|---|---|---|---|
| 01 | quickstart | What is in the WOD instance? | schema table, first map |
| 02 | query-filters | How do I select by time, depth and region? | SQL queries with filters, each with a small result table |
| 03 | maps | Where are the measurements? | global density map |
| 04 | profiles-and-sections | How does temperature change with depth? | depth profile, section plot |
| 05 | time-series | How does one location change with time? | time series plot |
| 06 | use-case-warming-trend | Does one basin get warmer? | trend plot for each decade |
| 07 | use-case-seasonal-cycle | How large is the seasonal cycle? | month against depth plot |
| 08 | use-case-data-coverage | How did ocean observation grow in 100 years? | coverage maps for each period |
| 09 | export-and-local-query | How do I continue on my laptop? | Parquet, GeoParquet and NetCDF files, local BeaconDB query, short xarray part |
| 10 | beacondb-local-wod | How do I analyze WOD files on my laptop? | local query, comparison with the instance |

Chapters map to the outline that the owner approved: quickstart (01), queries (02), visualizations (03 to 05), science use cases (06 to 08), setups (09), local analysis (10).

## Decisions of the designer

The owner did not make these decisions. The owner can change them.

- Python 3.11 or later. `requirements.txt` with pinned versions.
- Plots: matplotlib with cartopy. Static PNG images show on GitHub and on LinkedIn.
- Notebooks stay committed with outputs. A reader sees the result without a run.
- Each notebook starts with a `%pip install` cell for Colab.
- `tools/export_images.py` takes the last figure of each notebook and writes `images/NN-name.png` at 1200 x 627 pixels, the LinkedIn link image size.
- No helper module and no download of code. Each notebook is self-contained and uses only `beacon-api` and standard packages. The owner decided this.
- Each query cell starts with `%%time` and prints the row count.
- The client sends the user agent `beacon-wod-notebooks`. The web server refuses a request without a client name. The owner decided this.
- Use case 06 uses one basin and a fixed depth layer. The builder selects the basin after the schema check and the data coverage check.
- Notebook 10 downloads a small WOD subset from NCEI, one year and one instrument type, into `data/`.
- Approval for live queries: before each notebook run, the builder states in chat the target, the queries and the expected result. The builder waits for "yes".
- "Row count" means rows returned. Notebook 01 gets the total table size with one count query. Other notebooks refer to that number and do not claim rows scanned.
- Work order: 01 first, then 02 to 05, then 09, then 06 to 08, then 10.

## Left to the builder

- List the full `easy_wod` schema with one live query. Adapt the use cases to the available columns.
- Find the BeaconDB API for ragged NetCDF in the docs and verify it with a small file.
- Find the NCEI download URL for the WOD subset of notebook 10.
- Select bounding boxes and time ranges that keep each query small.

## Verification

- Each notebook runs from top to bottom in a clean environment with `jupyter nbconvert --execute`.
- Each notebook writes its image.
- Each link and badge in the README works.
- No query returns more than one million rows.
