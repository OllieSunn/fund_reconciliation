# Can two valuation breaks cancel out?

**Synthetic demonstration** · A fictional £100,000 portfolio at 30 June 2026.

The top-level total agrees. Opening each fund reveals £1,000 missing from Orchard’s detail and £1,000 extra in South. Summing the leaves alone would miss both.

![Signed differences by fund](breaks.png)

## Trace the first disagreement

Compare each parent valuation with its immediate children. At the root, £20,000 of reserves plus £50,000 in North and £30,000 in South agree with the control. North also agrees. In Orchard, rows 06 and 07 add to £29,000 against £30,000 on row 05. In South, row 08 reports £31,000 against £30,000 on row 03. Check the source and valuation date on each side before proposing a correction.

[Input rows](holdings.csv) → [Checks with source IDs](checks.csv). The signed difference is detail less control. Never add a fund position to its own underlying assets.

## Reproduce

Use Python 3.12 in this directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py
.venv/bin/python -m unittest
```

Tests cover offsetting discrepancies, a corrected case, duplicate IDs, invalid amounts, cycles and disconnected groups.

## Scope and limits

This AI-assisted example uses fictional records throughout.

Values are whole pounds already scaled to the investor. The input is a single tree with unique fund names. Shared funds, short positions, foreign exchange, rounding tolerances and changing ownership require further controls. A discrepancy identifies what to check, without assigning fault.

## Following a break

[checks.py](checks.py) groups each position under its parent. [trace.py](trace.py) can look for up to three lines that match the size of a break. Try the example in [test_run.py](test_run.py). Both £400 plus £600 and one £1,000 line fit the same discrepancy. I would check the source rows before choosing between them. The 15-row search cap is specific to this demo.

[chart.py](chart.py) draws the signed differences. For the optional desktop viewer, run `python desktop.py` with Tk installed and open holdings.csv. For a local build, install PyInstaller in the active environment and run `python -m PyInstaller --onedir --windowed --name FundCheck desktop.py`. Keep the example CSV separate for selection. Build on each target platform. Only the command-line example has been verified here.
