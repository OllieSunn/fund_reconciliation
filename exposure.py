"""Keep invested amounts, market exposure and margin separate."""

from collections import defaultdict


def by_asset(leaves):
    totals = defaultdict(int)
    for kind, amount, cell in leaves:
        totals[kind] += amount
    return dict(totals)


def futures_overlay(equity, contracts, price, multiplier, posted_margin):
    # Signed contracts. Posted margin is already included in cash.
    notional = contracts * price * multiplier
    return {
        "Equity holdings": equity,
        "Index futures notional": notional,
        "Net equity notional": equity + notional,
        "Cash posted as margin": posted_margin,
    }
