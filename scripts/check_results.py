"""Recalculate the published comparison from the bundled held-out predictions."""
import csv
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_rows(relative_path):
    with (ROOT / relative_path).open(newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    daily = read_rows("data/FINAL_2020_Daily_Analysis.csv")
    keys = {(r["station_id"], r["date_utc"]) for r in daily}
    stations, days = map(set, zip(*keys))
    assert len(stations) == 18 and len(days) == 322
    assert len(keys) == len(daily) == len(stations) * len(days)
    print(f"{len(stations)} stations, {len(days)} shared days, {len(keys):,} station-days")

    predictions = read_rows("data/interpolation_predictions.csv")
    metrics = read_rows("results/overall_metrics.csv")
    by_depth = defaultdict(list)
    for row in predictions:
        by_depth[row["depth"]].append(row)
    for depth in ("ISU12", "ISU24"):
        rows = by_depth[depth]
        assert len(rows) == len(keys) and {(r["station_id"], r["date"]) for r in rows} == keys
        for label, field in [("OK", "ok_predicted"), ("IDW", "idw_predicted"), ("Baseline", "baseline_predicted")]:
            errors = [float(r[field]) - float(r["observed"]) for r in rows]
            rmse = math.sqrt(sum(e * e for e in errors) / len(errors))
            if label != "Baseline":
                reference = next(r for r in metrics if r["Depth"] == depth and r["Model"] == label)
                assert math.isclose(rmse, float(reference["RMSE"]), abs_tol=1e-10)
            print(f"{depth:5s}  {label:8s}  RMSE {rmse:.4f} m³/m³")


if __name__ == "__main__":
    main()
