"""Read a single holdings sheet. Keep the exact amount cell on every row."""

import re
from decimal import Decimal, InvalidOperation
from typing import NamedTuple


class Position(NamedTuple):
    parent: str
    name: str
    kind: str
    amount: Decimal
    share: Decimal | None
    cell: str


def _column_letter(column: int) -> str:
    if column < 1:
        raise ValueError("Column numbers start at 1")
    result = ""
    current = column
    while current:
        current, remainder = divmod(current - 1, 26)
        result = chr(65 + remainder) + result
    return result


def header(sheet):
    required = {"fund", "holding", "asset class", "market value", "ownership"}
    for number, row in enumerate(sheet.values, 1):
        labels = [str(value or "").strip().lower() for value in row]
        if required.issubset(labels):
            if any(labels.count(key) != 1 for key in required):
                raise ValueError("Duplicate column")
            return number, {key: labels.index(key) for key in required}
    raise ValueError("No valuation header found")


def number(value, cell):
    if "," in str(value) and not re.fullmatch(
        r"\d{1,3}(,\d{3})+(\.\d+)?", str(value).strip()
    ):
        raise ValueError(f"Invalid thousands separator at {cell}")
    try:
        amount = Decimal(str(value).replace(",", "").strip())
    except InvalidOperation as error:
        raise ValueError(f"Invalid amount at {cell}") from error
    if not amount.is_finite() or amount < 0:
        raise ValueError(f"Expected a non-negative number at {cell}")
    return amount


def position(data, cell):
    parent, name = [str(data[key] or "").strip() for key in ("fund", "holding")]
    kind = str(data["asset class"]).strip().title()
    if not parent or not name or kind not in {"Fund", "Equity", "Bond", "Cash"}:
        raise ValueError(f"Check labels at {cell}")
    share = None
    if kind == "Fund":
        share = number(data["ownership"], cell)
        if not 0 < share <= 1:
            raise ValueError(f"Check ownership on the row containing {cell}")
    elif data["ownership"] is not None:
        raise ValueError("Only a fund position takes an ownership fraction")
    return Position(parent, name, kind, number(data["market value"], cell), share, cell)


def read_sheet(sheet):
    start, columns = header(sheet)
    letter = _column_letter(columns["market value"] + 1)
    groups = {}
    for i, row in enumerate(sheet.iter_rows(min_row=start + 1, values_only=True), start + 1):
        if all(value is None for value in row):
            continue
        fields = {key: row[j] for key, j in columns.items()}
        item = position(fields, f"{sheet.title}!{letter}{i}")
        groups.setdefault(item.parent, []).append(item)
    return groups
