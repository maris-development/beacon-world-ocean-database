# The `easy_wod` table

Instance: `https://beacon-wod.maris.nl` (Beacon 2.1.0). Checked on 2026-12-18.

- Rows: 3 497 194 792 (`SELECT COUNT(depth) FROM easy_wod`, 74 s).
- Time range: 1770-01-01 to 2026-02-12 (`SELECT MIN(time), MAX(time)`, 65 s).
- One row is one depth level of one cast. Cast columns repeat on each row.
- A parameter with no value is null. Filter with `<parameter>_qc = 0` to get accepted values only.
- Units from the WOD file attributes: temperature in °C, oxygen and nitrate in µmol/kg. Salinity has no unit. The units of the other parameters are not verified here. See the WOD documentation of NCEI.

## Columns

| Column | Type | Meaning |
|---|---|---|
| `cast_id` | int32 | WOD unique cast number |
| `cruise_id` | string | WOD cruise identifier |
| `dataset` | string | WOD dataset, for example `glider` |
| `platform` | string | Platform name, can be empty |
| `country` | string | Country of the data source |
| `institute` | string | Institute, can be empty |
| `time` | timestamp | Time of the cast |
| `longitude` | float32 | Degrees east, -180 to 180 |
| `latitude` | float32 | Degrees north, -90 to 90 |
| `depth` | float32 | Depth of the level in meters, 0 or more |
| `bottom_depth` | float32 | Sea floor depth in meters, can be null |
| `temperature` | float32 | Temperature in degrees Celsius |
| `temperature_qc` | int8 | WOD flag, 0 = accepted |
| `temperature_instrument` | string | Instrument of the temperature sensor |
| `salinity` | float32 | Salinity |
| `salinity_qc` | int8 | WOD flag, 0 = accepted |
| `pressure` | float32 | Pressure in dbar, can be null |
| `oxygen` | float32 | Oxygen in µmol/kg |
| `oxygen_qc` | float64 | WOD flag, 0 = accepted, null if no value |
| `chlorophyll` | float32 | Chlorophyll |
| `chlorophyll_qc` | float64 | WOD flag |
| `nitrate` | float32 | Nitrate in µmol/kg |
| `nitrate_qc` | float64 | WOD flag |
| `phosphate` | float32 | Phosphate |
| `phosphate_qc` | float64 | WOD flag |
| `silicate` | float32 | Silicate |
| `silicate_qc` | float64 | WOD flag |
| `ph` | float32 | pH |
| `ph_qc` | float64 | WOD flag |
| `alkalinity` | float32 | Alkalinity |
| `alkalinity_qc` | float64 | WOD flag |

## Source

`easy_wod` is a view on the external table `default`. That table reads the raw WOD ragged NetCDF files of NCEI.
The view gives clear column names and keeps only rows with a valid position, time and depth, and a minimum of one accepted parameter.

```sql
CREATE VIEW "easy_wod" AS
SELECT
    -- cast identity
    wod_unique_cast                  AS cast_id,
    "WOD_cruise_identifier"          AS cruise_id,
    dataset                          AS dataset,
    "Platform"                       AS platform,
    country                          AS country,
    "Institute"                      AS institute,

    -- position and time
    time                             AS time,
    lon                              AS longitude,
    lat                              AS latitude,
    z                                AS depth,
    "Bottom_Depth"                   AS bottom_depth,

    -- physical parameters
    "Temperature"                    AS temperature,
    "Temperature_WODflag"            AS temperature_qc,
    "Temperature_Instrument"         AS temperature_instrument,
    "Salinity"                       AS salinity,
    "Salinity_WODflag"               AS salinity_qc,
    "Pressure"                       AS pressure,

    -- biogeochemical parameters
    "Oxygen"                         AS oxygen,
    "Oxygen_WODflag"                 AS oxygen_qc,
    "Chlorophyll"                    AS chlorophyll,
    "Chlorophyll_WODflag"            AS chlorophyll_qc,
    "Nitrate"                        AS nitrate,
    "Nitrate_WODflag"                AS nitrate_qc,
    "Phosphate"                      AS phosphate,
    "Phosphate_WODflag"              AS phosphate_qc,
    "Silicate"                       AS silicate,
    "Silicate_WODflag"               AS silicate_qc,
    "pH"                             AS ph,
    "pH_WODflag"                     AS ph_qc,
    "Alkalinity"                     AS alkalinity,
    "Alkalinity_WODflag"             AS alkalinity_qc
FROM "default"
WHERE time IS NOT NULL
  AND lat BETWEEN -90 AND 90
  AND lon BETWEEN -180 AND 180
  AND z >= 0
  AND z_WODflag = 0
  AND (
        "Temperature_WODflag" = 0
     OR "Salinity_WODflag"    = 0
     OR "Oxygen_WODflag"      = 0
     OR "Chlorophyll_WODflag" = 0
     OR "Nitrate_WODflag"     = 0
     OR "Phosphate_WODflag"   = 0
     OR "Silicate_WODflag"    = 0
     OR "pH_WODflag"          = 0
     OR "Alkalinity_WODflag"  = 0
  );
```
