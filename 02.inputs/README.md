# Input data manifest

Every dataset entered here records what it is, where it came from, its licence as read
from the source on a stated date, and the saved code that fetched it. Raw data are
gitignored, so this manifest and the retrieval code are the reproducible record.
Integrity hashes go in `SHA256SUMS.txt` beside the data.

Public data only unless Seamus approves an exception in writing. An approved exception is
recorded here with the licence text as read and the conditions of use.

On 2 December 2026 the study widened from the Okanagan basin to the six BC Wildfire Service
fire centres of British Columbia. The province inputs come first below. The basin inputs
follow them, because the manuscript still holds the chunks that fetched them.

## Province inputs

Each file below is written by the named chunk of `01.manuscript/manuscript.qmd` to
`02.inputs/bc/` or `02.inputs/weather/`, which git ignores, so none is committed. The date
given for each file is its modification date on this drive. The licences were read from the
BC Data Catalogue API on 2026-12-16.

The files draw on three sources.

1. BCWS Weather Data Mart, `https://www.for.gov.bc.ca/ftp/HPR/external/!publish/BCWS_DATA_MART/`.
   The catalogue record "BC Wildfire Active Weather Stations and Data",
   `https://catalogue.data.gov.bc.ca/dataset/bc-wildfire-active-weather-stations`, lists the
   Data Mart files as its own resource under the licence "Access Only". Keys
   `bcws2026datamart` and `bcws2026stations`.
2. BC Wildfire Fire Centres, `WHSE_LEGAL_ADMIN_BOUNDARIES.DRP_MOF_FIRE_CENTRES_SP`,
   `https://catalogue.data.gov.bc.ca/dataset/bc-wildfire-fire-centres`, read through the BC
   Data Catalogue WFS, `https://openmaps.gov.bc.ca/geo/pub/wfs`, licence "Access Only". Key
   `bcws2026firecentres`.
3. BC Wildfire Fire Incident Locations, Historical,
   `WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_INCIDENTS_SP`,
   `https://catalogue.data.gov.bc.ca/dataset/bc-wildfire-fire-incident-locations-historical`,
   read through the same WFS for 1991 to 2025, licence "Open Government Licence - British
   Columbia". Key `bcws2026incidents`.

"Access Only" is licence 22 of the catalogue. It does not allow redistribution without the
Province's written permission, so no file that copies weather values, station locations or
fire centre boundaries leaves this drive.

The files, in the order the chunks write them, are these.

1. `bc/stations/1991.csv` to `bc/stations/2025.csv`, 35 files dated 2026-12-03, from
   `province-stations`. The Data Mart's provincial station table for each season. "Access
   Only".
2. `bc/fire-centres.json`, 21 MB, dated 2026-12-03, from `province-stations`. The six fire
   centre polygons. "Access Only".
3. `bc/station-fire-centre.csv`, from `province-stations`. Code, name, latitude, longitude,
   elevation and fire centre of the 440 stations in the station tables. It copies station
   locations, so "Access Only" applies.
4. `bc/station-seasons.csv`, from `province-stations`. Observed hours, the longest gap and
   the completeness flag of each station and season. It holds counts and no weather values.
5. `weather/bcws-bc-hourly.csv`, 3.0 GB, dated 2026-12-02, from `fetch-fire-weather-bc`.
   Hourly weather from the Data Mart at the 191 stations with 15 or more complete seasons.
   "Access Only".
6. `bc/bc-retrieval-log.csv`, from `fetch-fire-weather-bc`. Rows seen, rows kept and
   seconds taken for each Data Mart season from 1987 to 2025.
7. `bc/series/`, 764 files, four for each of the 191 stations, from `compute-fwi-series-bc`.
   Daily codes and indices (`.daily.csv`), hourly coverage (`.coverage.csv`), the hour that
   carried the daily codes (`.tz.csv`) and the comparison with the Service's operational
   FWI1987 codes (`.opcheck.csv`).
8. `bc/fwi-series-daily.csv`, 237 MB, from `compute-fwi-series-bc`. The daily codes and
   indices of the three series at 190 stations, joined from `bc/series/`. It holds the
   station code and name, the date and the computed values, and no weather values.
9. `bc/seasonal-metrics.csv` and `bc/threshold-percentiles.csv`, from
   `build-seasonal-metrics-bc`. The seasonal metrics of each station, series and season, and
   the percentile each fixed threshold took in each station's reference record. The same call
   also writes `bc/basin-daily.csv`, which no province chunk reads.
10. `bc/centre-daily.csv`, from `build-ignition-series-bc`. The daily mean Fire Weather Index
    of each fire centre's core stations under the three series, from 1998.
11. `bc/incidents-bc.gpkg`, 33 MB, dated 2026-12-03, from `build-ignition-series-bc`. Every
    incident of 1991 to 2025 with its point location. Open Government Licence - British
    Columbia.
12. `bc/centre-ignitions-daily.csv`, from `build-ignition-series-bc`. Daily ignitions in each
    fire centre from 1998, by cause, for all sizes, 1 ha or more and 4 ha or more. Only
    incidents of `FIRE_TYPE` "Fire" count.
13. `bc/incidents-centre.csv`, from `bc-incident-centres`. Number, year, type, ignition date,
    cause, size and fire centre of each incident, with no coordinates.
14. `bc/incidents-bc-fc.gpkg`, 36 MB, dated 2026-12-03. No chunk of the manuscript now
    writes or reads it.

The province tables the manuscript cites are committed under `derived/` with the prefix
`bc-`.

## Basin inputs

These were fetched for the Okanagan basin study, from August 2026.

| Folder | Dataset | Source | Licence | Notes |
|---|---|---|---|---|
| `spatial/` | `study-area.gpkg`, eight layers, `basin`, `ignitions`, `lakes`, `streams`, `places`, `stations`, `era5_grid`, `province` | BC Data Catalogue WFS, `https://openmaps.gov.bc.ca/geo/pub/wfs`, retrieved 2026-08-14 by `05.scripts/fetch_study_area.R`. Object names are in the script and in the layer list below. | Open Government Licence, British Columbia, except the `stations` and `province` layers, which are "Access Only" | Study-area geometry for the basin methods figure. `era5_grid` is not downloaded. It is a constructed 0.1 degree graticule that showed the support of a candidate gridded weather input. That candidate was set aside on 2026-08-15 in favour of the station network, which carries hourly precipitation, and the graticule is no longer drawn. Integrity hashes in `spatial/MD5SUMS.txt`. |
| `spatial/` | `dem-z9.tif`, 99 m digital elevation model over the basin and a 5 km margin | AWS Terrain Tiles, zoom 9, via `elevatr::get_elev_raster`, retrieved 2026-08-14 | Terrain Tiles are public domain, sourced from SRTM and national datasets | Relief for the hillshade of the basin figure only. Not an analysis input. |
| none, read from the R package | Natural Earth Admin 1 – States, Provinces at 1:10m, the British Columbia polygon | Natural Earth, `https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-1-states-provinces/`, read through the `rnaturalearthhires` R package 1.0.0.9000 on 2026-12-05 | Public domain. The terms of use page, read 2026-12-05, states "All versions of Natural Earth raster + vector map data found on this website are in the public domain." | Land outline of the province study map. The fire centre and province layers are legal boundaries that take in the Strait of Georgia and Hecate Strait, so the fire centres are clipped to this outline to show the coast. |
| `weather/` | `bcws-okanagan-hourly.csv`, hourly fire weather observations at the five BC Wildfire Service stations inside the basin | BCWS Weather Data Mart, `https://www.for.gov.bc.ca/ftp/HPR/external/!publish/BCWS_DATA_MART/`, retrieved 2026-08-15 by `05.scripts/fetch_fire_weather.py` | "Access Only". The catalogue record "BC Wildfire Active Weather Stations and Data" lists the Data Mart files as its own resource under that licence, read 2026-11-19 and again 2026-12-16. Not redistributed. | The basin weather record. Hourly temperature, relative humidity, wind speed and precipitation, plus the FWI1987 codes BC Wildfire Service computed operationally at the time, used as an independent check on this project's implementation. Seasons 1987 to 2023 are annual province-wide files, and 2024 onward are one file per day. The retrieval streams each response and discards non-basin rows as they arrive, so no provincial file is stored. Retrieval log at `derived/fire-weather-retrieval-log.csv`. |
| `searches/` | `ads-pass-one-records.csv`, 2,010 bibliographic records with abstracts | NASA ADS API, retrieved 2026-08-14 by `05.scripts/ads_pass_one_retrieve.py` | Personal API token, research use. Abstracts are publisher text and are not redistributed | Prior-work review, pass one. Screening is done against this file, and the committed artefacts are the search log and the decisions under `derived/`. |

The layers taken from the BC Data Catalogue came from these objects.
`WHSE_BASEMAPPING.FWA_WATERSHED_GROUPS_POLY`,
`WHSE_LAND_AND_NATURAL_RESOURCE.PROT_HISTORICAL_INCIDENTS_SP`,
`WHSE_BASEMAPPING.FWA_LAKES_POLY`, `WHSE_BASEMAPPING.FWA_STREAM_NETWORKS_SP`,
`WHSE_LEGAL_ADMIN_BOUNDARIES.ABMS_MUNICIPALITIES_SP`,
`WHSE_LAND_AND_NATURAL_RESOURCE.PROT_WEATHER_STATIONS_SP`,
`WHSE_LEGAL_ADMIN_BOUNDARIES.ABMS_PROVINCE_SP`. The incident record's own metadata note
reads "Not to be used for legal purposes", and it is used here only to locate and count
ignitions.

## Bibliography keys

Each dataset above is cited in the manuscript under the key given here, so the manifest and
the bibliography cannot drift. Catalogue titles and owners were read from the BC Data
Catalogue API on 2026-09-12, and the fire centres on 2026-12-05.

| Dataset | Key |
|---|---|
| Freshwater Atlas watershed groups | `geobc2026fwagroups` |
| Freshwater Atlas lakes | `geobc2026fwalakes` |
| Freshwater Atlas stream network | `geobc2026fwastreams` |
| BC Major Watersheds | `geobc2026majorwatersheds` |
| Water Survey of Canada sub-sub-drainage areas | `wsc2026subsubdrainage` |
| Municipalities | `bc2026municipalities` |
| Province outline | `geobc2026province` |
| BC Wildfire active weather stations | `bcws2026stations` |
| BC Wildfire fire centres | `bcws2026firecentres` |
| BC Wildfire fire incident locations, historical | `bcws2026incidents` |
| BCWS Weather Data Mart | `bcws2026datamart` |
| AWS Terrain Tiles | `aws2026terraintiles` |
| Natural Earth Admin 1 – States, Provinces | `naturalearth2026admin1` |
| NG-CFFDRS reference implementation | `nrcan2026cffdrsng` |
| CRAN package cffdrs 1.9.2 | `wang2026cffdrspkg` |

## Derived

Derived products state the script or manuscript chunk that builds them, whether they are
regenerable, and whether they are committed. Those under `derived/` are committed and
documented in `derived/README.md`. For the basin, `study-area-counts.csv` and
`ignitions-by-season.csv` are written by `05.scripts/fetch_study_area.R` and are the only
source of the basin study-area numbers.

## Streaming or on-demand

Crossref, `https://api.crossref.org`, queried 2026-08-15 by
`05.scripts/verify_references.py` to resolve and verify every bibliographic entry before it
enters `04.references/references.bib`. Public API, no authentication, polite pool with a
mailto header. Nothing is stored except the verification table at
`derived/reference-verification.csv`. Any source read at analysis time rather than
downloaded is recorded here, with its access terms and any redistribution limit.
