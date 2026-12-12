"""Build the entire fictional workbook in memory. No external input needed."""

from openpyxl import Workbook

# Amounts belong to each fund, before multiplying by the investor's share.
ROWS = [
    ("Root", "Reserve", "Cash", "20,000", None),
    ("Root", "North", "Fund", 50000, 0.50),
    ("Root", "South", "Fund", 30000, 0.25),
    ("North", "Bills", "Bond", 40000, None),
    ("North", "Orchard", "Fund", 60000, 0.50),
    ("Orchard", "Asset A", "Equity", 68000, None),
    ("Orchard", "Asset B", "Bond", 48000, None),
    ("South", "Asset C", "Equity", 124000, None),
]


def workbook():
    book = Workbook()
    sheet = book.active
    sheet.title = "Valuation"
    sheet.append(["Illustrative portfolio", "30 June 2026"])
    sheet.append([])
    sheet.append([" Fund ", "Holding", "Asset class", "Market value", "Ownership"])
    for row in ROWS:
        sheet.append(row)
    return book
