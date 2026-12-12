# Fund look-through in Python

The top line agrees at £100,000. Two errors cancel out underneath. I wanted to see the exact Excel cells behind each difference without having to open every fund by hand.

Start with [workbook_demo.py](workbook_demo.py). It builds a fictional workbook, reads the holdings and runs the checks. The inputs are small enough to verify with a calculator.

## Follow one holding

[North owns 50% of Orchard](example.py). The investor owns 50% of North. Orchard reports £68,000 in equities and £48,000 in bonds. At the investor’s 25% share that comes to £29,000. North’s valuation implies £30,000. The first difference on that path is £1,000 at Orchard.

This is the calculation inside [compare](look_through.py). The weight already includes every ownership fraction above the current fund.

```python
detail = sum(row.amount for row in rows) * weight
gap = detail - expected
```

| Question | Python to read |
|---|---|
| What if the header moves or an amount is blank? | [header and read_sheet](excel_reader.py) find the columns, validate numbers and retain cell references. |
| How do I avoid counting a fund and its assets twice? | [expand and leaves](look_through.py) check each level separately and aggregate only terminal positions. |
| What if two fund names are nearly identical? | [suggest](matching.py) ranks possible spelling matches. An unresolved name stops the calculation. |
| Could several rows explain the same amount? | [candidates](trace.py) checks groups of up to three rows from a shortlist of 15. It excludes parent and descendant combinations when given their relationships. |
| Does posting margin increase exposure? | [futures_overlay](exposure.py) separates signed notional from cash held as margin. |
| What can go wrong? | [Workbook tests](test_workbook.py) cover circular ownership, moved columns, invalid values, and source cells. |

## Run the two examples

Use Python 3.12. Run from this folder.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python workbook_demo.py
.venv/bin/python run.py
.venv/bin/python -m unittest
```

**Excel** · Open the generated fictional.xlsx and [review.html](review.html) locally. Expand each discrepancy to see the cells. Compare D8 with D9 and D10, then D6 with D11. The HTML uses [escaped text](report.py) and works offline.

**CSV** · The [eight input rows](holdings.csv) already reflect ownership. [visit](checks.py) checks the parent totals directly. Applying the ownership fractions again would understate the amounts. See the [check results](checks.csv).

![Two offsetting breaks](breaks.png)

## What the example leaves out

The £48,000 of equities and £10,000 short index notional give £38,000 net equity notional. The £1,500 of posted margin already sits in cash. This simplified example ignores beta, currency conversion and changes in ownership. A matching amount is a lead for investigation.

The column-letter conversion, name fragments, basis-point error and ancestor check are adapted from earlier Python utilities. The workbook, portfolio, labels, exposure scenario and tests were made for this public example with AI assistance. The search limits are illustrative.

## Optional desktop viewer

[desktop.py](desktop.py) reads the small CSV example. Run it with Tk installed and select holdings.csv. To build locally, install PyInstaller separately and run `python -m PyInstaller --onedir --windowed --name FundCheck desktop.py`. Build on each target platform. The command-line examples have been tested. Desktop packaging remains unverified.
