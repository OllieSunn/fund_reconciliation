import csv
from pathlib import Path

from chart import plot
from checks import reconcile

if __name__ == "__main__":
    with Path("holdings.csv").open() as f:
        rows = reconcile(csv.DictReader(f))
    with open("checks.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "fund",
                "control_id",
                "expected_gbp",
                "detail_gbp",
                "difference_gbp",
                "detail_ids",
            ]
        )
        writer.writerows(rows)
    plot(rows)
