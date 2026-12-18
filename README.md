# Beacon and the World Ocean Database

Query 3.5 billion ocean measurements with SQL. You need no account, no server and no download.

This repo contains notebooks that show how to use [Beacon](https://github.com/maris-development/beacon) with the public World Ocean Database instance at `https://beacon-wod.maris.nl`. Each notebook answers one ocean question and shows the time of each query.

![All measurements in the World Ocean Database](images/03-maps.png)

## Try it in 2 minutes

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/01-quickstart.ipynb)

Or run this on your computer:

```bash
pip install beacon-api
```

```python
from beacon_api import Client

client = Client("https://beacon-wod.maris.nl", user_agent="beacon-wod-notebooks")
df = client.sql_query("""
SELECT time, latitude, longitude, depth, temperature
FROM easy_wod
WHERE time >= '2023-06-01' AND time < '2023-07-01'
  AND latitude BETWEEN 51 AND 61
  AND longitude BETWEEN -4 AND 9
  AND temperature_qc = 0
LIMIT 1000
""").to_pandas_dataframe()
```

## The notebooks

### Start

| | |
|---|---|
| <img src="images/01-quickstart.png" width="320" alt="Quickstart: 3.5 billion ocean measurements, no download"> | **[01. Quickstart: 3.5 billion ocean measurements, no download](notebooks/01-quickstart.ipynb)**<br>What is in the World Ocean Database instance of Beacon?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/01-quickstart.ipynb) |

### Queries

| | |
|---|---|
| <img src="images/02-query-filters.png" width="320" alt="Query filters: time, depth and region"> | **[02. Query filters: time, depth and region](notebooks/02-query-filters.ipynb)**<br>How do I select measurements by time, depth and region?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/02-query-filters.ipynb) |

### Visualizations

| | |
|---|---|
| <img src="images/03-maps.png" width="320" alt="Maps: where the ocean was measured"> | **[03. Maps: where the ocean was measured](notebooks/03-maps.ipynb)**<br>Where are the 3.5 billion measurements?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/03-maps.ipynb) |
| <img src="images/04-profiles-and-sections.png" width="320" alt="Profiles and sections: temperature below the surface"> | **[04. Profiles and sections: temperature below the surface](notebooks/04-profiles-and-sections.ipynb)**<br>How does temperature change with depth?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/04-profiles-and-sections.ipynb) |
| <img src="images/05-time-series.png" width="320" alt="Time series: one location through time"> | **[05. Time series: one location through time](notebooks/05-time-series.ipynb)**<br>How does the sea surface near Bermuda change with time?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/05-time-series.ipynb) |

### Science use cases

> ⚠️ **DEMONSTRATION ONLY. THESE ARE NOT SCIENTIFIC RESULTS.**
> The use case notebooks show how to use Beacon. Their methods are simple on purpose and have no peer review. Do not use the numbers or the figures as scientific evidence, and do not cite them.

| | |
|---|---|
| <img src="images/06-use-case-warming-trend.png" width="320" alt="Use case: is the North Atlantic getting warmer?"> | **[06. Use case: is the North Atlantic getting warmer?](notebooks/06-use-case-warming-trend.ipynb)**<br>Does the upper 700 m of the North Atlantic get warmer?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/06-use-case-warming-trend.ipynb) |
| <img src="images/07-use-case-seasonal-cycle.png" width="320" alt="Use case: how deep does the summer go?"> | **[07. Use case: how deep does the summer go?](notebooks/07-use-case-seasonal-cycle.ipynb)**<br>How large is the seasonal cycle, and how deep does it go?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/07-use-case-seasonal-cycle.ipynb) |
| <img src="images/08-use-case-data-coverage.png" width="320" alt="Use case: 100 years of ocean observation"> | **[08. Use case: 100 years of ocean observation](notebooks/08-use-case-data-coverage.ipynb)**<br>How did ocean observation grow in 100 years?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/08-use-case-data-coverage.ipynb) |

### Export and local analysis

| | |
|---|---|
| <img src="images/09-export-and-local-query.png" width="320" alt="Export a subset and query it on your laptop"> | **[09. Export a subset and query it on your laptop](notebooks/09-export-and-local-query.ipynb)**<br>How do I continue on my laptop with a subset?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/09-export-and-local-query.ipynb) |
| <img src="images/10-beacondb-local-wod.png" width="320" alt="BeaconDB: query raw WOD NetCDF files on your laptop"> | **[10. BeaconDB: query raw WOD NetCDF files on your laptop](notebooks/10-beacondb-local-wod.ipynb)**<br>How do I analyze World Ocean Database files on my laptop, with no server?<br><br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maris-development/beacon-world-ocean-database/blob/main/notebooks/10-beacondb-local-wod.ipynb) |

## The data

The [World Ocean Database](https://www.ncei.noaa.gov/products/world-ocean-database) (WOD) of NOAA NCEI is the largest public collection of ocean profile data. The instance holds 3 497 194 792 measurements from 1770 to 2026.

Beacon reads the raw WOD NetCDF files in place. The table `easy_wod` is a view on those files with clear column names: position, time, depth, temperature, salinity, oxygen, nutrients and a quality flag for each parameter. See [docs/easy_wod_schema.md](docs/easy_wod_schema.md) for all columns and the view definition.

## What to expect from the speed

The times in the notebooks are real measurements on the public instance.

- A query with a time filter returns in seconds: 1 to 12 seconds in these notebooks.
- A query on all years scans the full table and needs about one minute. A region filter alone does not make it faster.

## Fair use

The instance is a shared public service. Add a filter and a `LIMIT` to row queries. Use aggregates for large questions. Run a full-table query one time and keep the result.

## Run the notebooks on your computer

```bash
git clone https://github.com/maris-development/beacon-world-ocean-database.git
cd beacon-world-ocean-database
pip install -r requirements.txt
jupyter lab
```

Python 3.11 or later is necessary.

## The website

The notebooks are also a website: <https://maris-development.github.io/beacon-world-ocean-database/>. GitHub builds it from the `main` branch with [Jupyter Book](https://jupyterbook.org/). The build uses the saved outputs of the notebooks and sends no query to the instance.

To see the website on your computer (Node.js is necessary):

```bash
pip install jupyter-book==2.2.0
jupyter book start
```

## More about Beacon

Beacon is an open source query engine for scientific data. It queries NetCDF, Zarr, Parquet and other files in place, with SQL. [MARIS](https://www.maris.nl/) develops it.

- Source code: <https://github.com/maris-development/beacon>. Give it a star if these notebooks help you.
- Documentation: <https://docs.beacon-datalake.org/>
- Python client: [`beacon-api` on PyPI](https://pypi.org/project/beacon-api/) and its [documentation](https://docs.beacon-datalake.org/docs/2.1.0/connect/python.html)
- BeaconDB, the engine as a Python package (beta): [`beacondb` on PyPI](https://pypi.org/project/beacondb/) and its [quick start](https://docs.beacon-datalake.org/docs/2.1.0/beacondb/getting-started.html)
- How Beacon reads WOD ragged NetCDF files: [NetCDF reference](https://docs.beacon-datalake.org/docs/2.1.0/formats/netcdf-reference#ragged-files)
- Other public Beacon instances: [available nodes](https://docs.beacon-datalake.org/available-nodes/available-nodes)
- Example setups for your own Beacon server: <https://github.com/maris-development/beacon-example>
- Questions and problems: [issues of this repo](https://github.com/maris-development/beacon-world-ocean-database/issues)

## License

The notebooks and the code in this repo have the MIT license. See the `LICENSE` file. The data belong to the World Ocean Database of NOAA NCEI.
