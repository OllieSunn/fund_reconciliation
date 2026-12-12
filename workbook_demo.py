from pathlib import Path

from example import workbook
from excel_reader import read_sheet
from exposure import by_asset, futures_overlay
from look_through import leaves, review
from report import render

if __name__ == "__main__":
    book = workbook()
    groups = read_sheet(book.active)
    checks = review(groups)
    totals = by_asset(leaves(groups))
    overlay = futures_overlay(totals.get("Equity", 0), -2, 1000, 5, 1500)
    for check in checks:
        if check.gap:
            print(check.path, check.gap, check.source, check.cells)
    book.save("fictional.xlsx")
    Path("review.html").write_text(render(checks, totals, overlay), encoding="utf-8")
