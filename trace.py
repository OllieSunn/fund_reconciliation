"""Small candidate sets for manual review only."""
from itertools import combinations

def candidates(rows, gap):
    if len(rows) > 15:
        raise ValueError('Narrow the selection to one small group first.')
    matches = []
    for size in (1, 2, 3):
        for group in combinations(rows, size):
            total = sum(int(row['gbp']) for row in group)
            if gap and total == abs(gap):
                matches.append([row['id'] for row in group])
    return matches
