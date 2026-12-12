"""Small offline HTML report. All values from the workbook are escaped."""

from html import escape


def row(values):
    return "<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in values) + "</tr>"


def table(labels, rows):
    header = "".join(f"<th>{text}</th>" for text in labels)
    body = "".join(row(items) for items in rows)
    return f"<table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table>"


def issue(check):
    bp = f"{check.bp:.1f}" if check.bp is not None else "n/a"
    cells = escape(f"{check.source} vs {check.cells}")
    title = escape(f"{check.path}   {check.gap:+,.2f} GBP")
    return f"<details><summary>{title}</summary>{cells} · Absolute gap {bp} bp</details>"


def render(checks, totals, exposure):
    lines = [
        (c.path, f"{c.expected:,.2f}", f"{c.detail:,.2f}", f"{c.gap:+,.2f}") for c in checks
    ]
    return "".join(
        [
            '<!doctype html><meta charset="utf-8"><title>Fund review</title>',
            "<style>body{margin:5%;font:17px/1.6 system-ui;color:#16354a}table{border-collapse:collapse}td,th{padding:8px 18px;border-bottom:1px solid #ccdada;text-align:right}td:first-child,th:first-child{text-align:left}summary{cursor:pointer;color:#a74328}h2{color:#08786b}</style>",
            "<h1>Valuation review</h1>Fictional workbook · 30 June 2026 · GBP",
            table(["Path", "Control", "Detail", "Gap"], lines),
            "<h2>Open each discrepancy to see the source cells</h2>",
            *[issue(c) for c in checks if c.gap],
            "<h2>Underlying holdings</h2>",
            table(["Asset", "GBP"], totals.items()),
            "<h2>Illustrative overlay</h2>",
            table(["Measure", "GBP"], exposure.items()),
            "<p>Margin is part of cash. The short futures position changes exposure, not the valuation total.</p>",
        ]
    )
