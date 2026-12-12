"""Scale the detail to the share actually owned, then compare like with like."""

from decimal import Decimal
from trace import relative_error_bp
from typing import NamedTuple

from matching import suggest


class Break(NamedTuple):
    path: str
    source: str
    expected: Decimal
    detail: Decimal
    gap: Decimal
    bp: float | None
    cells: str


def compare(path, source, expected, rows, weight):
    detail = sum(row.amount for row in rows) * weight
    gap = detail - expected
    bp = relative_error_bp(float(detail), float(expected)) if expected else None
    cells = ", ".join(row.cell for row in rows)
    return Break(" / ".join(path), source, expected, detail, gap, bp, cells)


def expand(groups, name, expected, weight, source, path=()):
    if name in path:
        raise ValueError("Circular ownership: " + " / ".join(path + (name,)))
    if name not in groups:
        raise ValueError(f"Missing {name}. Check spelling against {suggest(name,groups)}")
    rows = groups[name]
    path = path + (name,)
    yield compare(path, source, expected, rows, weight)
    for row in rows:
        if row.kind == "Fund":
            yield from expand(
                groups, row.name, row.amount * weight, weight * row.share, row.cell, path
            )


def review(groups, nav=100000):
    checks = list(expand(groups, "Root", Decimal(nav), Decimal(1), "NAV"))
    visited = {check.path.split(" / ")[-1] for check in checks}
    if visited != set(groups):
        raise ValueError("Unreachable fund in workbook")
    return checks


def leaves(groups, name="Root", weight=Decimal(1), path=()):
    if name in path:
        raise ValueError("Circular ownership")
    for row in groups[name]:
        if row.kind == "Fund":
            yield from leaves(groups, row.name, weight * row.share, path + (name,))
        else:
            yield row.kind, row.amount * weight, row.cell
