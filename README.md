# Soil moisture agreement and spatial interpolation in Iowa

**Quazi Umme Rukiya · University of Iowa · SEES 3520 final project**

I compared NASA SMAP root-zone soil moisture with Iowa State University sensors at 12 and 24 inches, then tested how well station measurements could predict soil moisture at held-out locations. Screening records from 2020–2025 yielded **18 stations on 322 shared days in 2020**, or 5,796 station-days at each depth.

## Building a comparable station network

### 1. Audit the stations and match measurements by day

I started with **29 Iowa State University stations**. I checked the station roster, measurement depths, missing records, and availability of usable time series. Six stations dropped out before the annual coverage assessment. For the remaining **23**, I matched daily UTC station observations to SMAP root-zone estimates across 72 monthly exports. I kept the 12-inch and 24-inch readings separate throughout.

### 2. Identify sensors that reported the same value for weeks

A sensor can have an observation every day and still provide little information about changes in soil moisture. I examined each station and depth for consecutive days with exactly the same reading. A missing day or a change in value broke the run. I compared **14-, 30-, and 60-day** thresholds and used the 30-day scenario for station selection. I preserved the original measurements and masked flagged intervals in separate columns. The flags identify readings for review, since a flat series alone cannot establish instrument failure.

![Soil moisture time series at OSTI4 illustrating prolonged constant readings](figures/sensor-qc.png)

*At OSTI4, the 30-day rule flagged 1,969 of 2,192 valid days at 12 inches and 1,978 at 24 inches. Only 223 and 214 days, respectively, remained at those depths.* [Quality-control retention by station, depth, and threshold](results/qc-retention.csv)

### 3. Select the year and stations using shared coverage

A station-day qualified only when **SMAP and both sensor depths** had usable values on the same UTC date. I calculated each station’s annual coverage against all 365 or 366 calendar days, then compared years using stations with **at least 95% coverage**.

| Candidate year | Eligible stations | Days shared by every eligible station |
|---|---:|---:|
| 2020 | 18 | 322 |
| 2021 | 18 | 261 |
| 2022 | 16 | 319 |
| 2023 | 14 | 288 |
| 2024 | 14 | 346 |
| 2025 | 14 | 330 |

I chose **2020** because it tied for the largest network and had 61 more shared days than 2021. Although 2024 had 346 shared days, only 14 stations qualified. In 2020, five of the 23 screened stations fell below the coverage threshold. The remaining 18 each had at least 95% coverage individually. Requiring all 18 to report on exactly the same dates yielded **322 of 366 days (88%)**, or **11,592 station–depth comparisons**. Three retained stations carried a high-bias review flag. Their inclusion kept the selection focused on coverage without screening away disagreement with SMAP.

![Station-by-year coverage for days with SMAP and both screened sensor depths](figures/station-coverage.png)

[Selection decisions for all 29 stations](results/station-selection.csv) · [Annual coverage and eligible station IDs](results/year-ranking.csv)

### 4. Check spatial coverage and shared satellite pixels

The 18 retained stations occupied **17 distinct SMAP pixels**. Two ground stations therefore shared a satellite estimate. I examined their geographic distribution and used spatially grouped cross-validation to assess interpolation at held-out locations.

![Locations of the Iowa stations and native SMAP pixels used for comparison](figures/station-network.png)

## Soil moisture agreement and landscape context

The mean station-level bias (SMAP minus ISU) was **+0.003 m³/m³ at 12 inches** and **+0.036 m³/m³ at 24 inches**. The deeper measurements tracked temporal variation despite the larger average offset. I also examined soil texture, land-cover composition, and terrain as potential explanations for spatial differences in agreement. These correlations describe patterns within this station network.

![Environmental variables and station validation metrics in the 2020 network](figures/environmental-correlations.png)

## Mapping daily station soil moisture across Iowa

### Inverse distance weighting

I estimated soil moisture on a 3 km grid from nearby station measurements, weighting each station by inverse distance raised to a power. I tested powers from **0.50 to 5.00 in steps of 0.25** using spatially grouped cross-validation and used **2.25** for the final maps. I generated **644 daily rasters** (322 shared dates × two depths), checked their spatial and temporal coverage, and averaged the available dates for the annual and April–October maps. The April–October summaries use 186 shared dates.

![Annual and growing-season IDW soil moisture maps at the two station depths](figures/idw-annual-seasonal.png)

*The four panels compare depths and periods on the same Iowa grid. The annual means represent the dates that passed the common-network screen.*

![Spatial coverage diagnostics for statewide IDW interpolation](figures/idw-spatial-coverage.png)

*The coverage diagnostics show where the observing network provides less local support. Grid spacing describes the map output; station spacing determines how much local variation the observations can resolve.*

### Ordinary kriging

I estimated empirical semivariograms for each depth and fitted theoretical models to describe how similarity changed with distance. For cross-validation, I fitted the variogram using the training stations in each fold and predicted at the same held-out spatial groups used for IDW. The statewide example below pairs each moisture estimate with its model-based kriging variance.

![Representative-day ordinary kriging predictions and model-based kriging variance for both depths](figures/kriging-prediction-variance.png)

*The moisture maps describe the predicted field. The variance panels show uncertainty implied by the fitted variogram and station geometry. Held-out station errors provide the independent check on those estimates.*

## Predicting soil moisture at held-out stations

![Cross-validation RMSE by sensor depth for ordinary kriging, inverse distance weighting, and the training mean](figures/interpolation-rmse.svg)

Both spatial methods improved on the training mean. At 12 inches, ordinary kriging and inverse distance weighting (IDW) gave nearly identical errors. At 24 inches, IDW had the lower pooled error. Station-level tests showed no consistent advantage for either method. [Validation metrics](results/overall_metrics.csv)

The empirical variograms summarize how dissimilar station observations became with separation distance at each depth. They support the spatial modeling step that preceded evaluation on held-out stations.

![Depth-specific empirical variograms for Iowa soil moisture observations](figures/variograms.png)

### How consistent were the differences?

![Matched cross-validation performance for ordinary kriging and IDW](figures/kriging-idw-performance.png)

![Station-level differences in kriging and IDW prediction errors by depth](figures/station-rmse-differences.png)

I compared errors at the same stations and dates, examined seasonal performance, tested station-level differences, and checked residual spatial autocorrelation with Moran’s I. The paired station tests gave *p* = 0.966 at 12 inches and *p* = 0.551 at 24 inches. The pooled ranking therefore did not translate into a consistent station-by-station advantage. Nominal 95% kriging intervals covered **93.9%** of held-out observations at 12 inches and **89.3%** at 24 inches. Uncertainty was more understated at the deeper sensor. [Paired inference](results/paired_inference_exploratory.csv) · [Seasonal performance](results/seasonal_metrics.csv) · [Uncertainty calibration](results/kriging_cv_uncertainty_calibration.csv) · [Residual spatial autocorrelation](results/station_residual_morans_I.csv)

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
