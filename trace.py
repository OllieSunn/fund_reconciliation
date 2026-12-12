"""Review possible explanations. A matching amount alone is not proof."""

from decimal import Decimal
from itertools import combinations


def relative_error_bp(total: float, target: float, epsilon: float = 0.01) -> float:
    """Absolute discrepancy in basis points, with a small denominator floor."""
    denominator = max(abs(target), epsilon)
    return abs(total - target) / denominator * 10000.0


def _has_ancestor_conflict(row_ids: tuple[str, ...], ancestor_of: dict[str, set]) -> bool:
    """Never count a position together with its own components."""
    s = set(row_ids)
    for r in row_ids:
        if ancestor_of.get(r, set()) & s:
            return True
    return False


def candidates(rows, gap, ancestor_of=None):
    if len(rows) > 15:
        raise ValueError("Narrow the selection to one small group first.")
    matches = []
    for size in (1, 2, 3):
        for group in combinations(rows, size):
            ids = [row["id"] for row in group]
            if _has_ancestor_conflict(ids, ancestor_of or {}):
                continue
            if gap and sum(Decimal(str(row["gbp"])) for row in group) == abs(
                Decimal(str(gap))
            ):
                matches.append(ids)
    return matches
