# Soil moisture agreement and spatial interpolation in Iowa

**Quazi Umme Rukiya · University of Iowa · SEES 3520 final project**

I compared NASA SMAP root-zone soil moisture with Iowa State University sensors at 12 and 24 inches, then tested how well station measurements could predict soil moisture at held-out locations. Screening records from 2020–2025 yielded **18 stations on 322 shared days in 2020**, or 5,796 station-days at each depth.

## Predicting soil moisture at held-out stations

![Cross-validation RMSE by sensor depth for ordinary kriging, inverse distance weighting, and the training mean](figures/interpolation-rmse.svg)

Both spatial methods improved on the training mean. At 12 inches, ordinary kriging and inverse distance weighting (IDW) gave nearly identical errors. At 24 inches, IDW had the lower pooled error. Station-level tests showed no consistent advantage for either method. [Validation metrics](results/overall_metrics.csv)

## Where did SMAP and station measurements differ?

SMAP estimates moisture across the 0–100 cm root zone. Each ground sensor samples a single depth, so differences reflect both depth and spatial scale.

A separate analysis mapped disagreement between SMAP and ISU. Spatial interpolation improved held-out prediction of **station bias** at both depths. The maps below show exploratory estimates of SMAP minus station soil moisture. Positive values indicate wetter SMAP estimates. Station RMSE was harder to predict, and its cross-validation results did not support mapping it statewide.

![Exploratory maps of SMAP minus ISU soil moisture bias across Iowa](figures/smap-bias-maps.png)

## Reproduce the comparison

From the repository root, run the following with Python 3. It uses only the standard library and the included CSV files.

```bash
python scripts/check_results.py
```

The script checks the common station–date sample, recalculates RMSE from the held-out predictions, and compares the results with the original exported metrics.

## Repository contents

| Location | Contents |
|---|---|
| [data](data/) | Final daily SMAP–ISU sample and matched kriging, IDW, and baseline predictions |
| [results](results/) | Agreement summaries, pooled and station-level interpolation metrics, seasonal diagnostics, and decisions on mapping disagreement |
| [notebooks](notebooks/) | Station screening, satellite extraction, interpolation, and validation workflows |
| [figures](figures/) | Final exploratory station-bias maps |

## Notebook workflow

| Phase | Analysis |
|---|---|
| 1 | Inventory station records, verify availability, and identify usable sensor depths |
| 2 | Extract monthly SMAP L4 root-zone records with Google Earth Engine. The monthly export workflow is in notebook 02b |
| 3 | Match satellite and station observations at daily resolution |
| 4, 4C, 4D | Evaluate depth-specific agreement, test quality-control sensitivity, and select stations and shared dates |
| 5–6 | Characterize land cover, terrain and soils, synthesize validation, and fit and evaluate IDW |
| 7 | Fit ordinary kriging and compare predictions against matched IDW and baseline predictions |
| 8 | Evaluate interpolation by season and station and assess uncertainty |
| 9 | Validate spatial predictions of station-level bias and RMSE and select map products |

The historical notebooks use Google Colab, Earth Engine and the original Google Drive directory structure. To rerun upstream processing, use a dedicated copy of the project folder, configure its paths, and supply your registered Earth Engine project wherever indicated. Some cells organize files or rebuild output directories. Full raw station archives, monthly Earth Engine exports and daily raster collections are external inputs or intermediate products. The local results check above runs independently of those resources.

## Data sources

- NASA SMAP L4 Global 3-hourly 9 km EASE-Grid Surface and Root Zone Soil Moisture Geophysical Data, Version 8. Earth Engine collection `NASA/SMAP/SPL4SMGP/008`. [NSIDC dataset](https://nsidc.org/data/spl4smgp/versions/8)
- Iowa State University station observations at 12 and 24 inches. [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/)
