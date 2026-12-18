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
