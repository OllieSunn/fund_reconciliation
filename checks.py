from collections import defaultdict


def group_rows(rows):
    groups = defaultdict(list)
    ids = set()
    for row in rows:
        key, p, c, v = [row[k].strip() for k in ("id", "parent", "item", "gbp")]
        if not key or not p or not c or key in ids or not v.isdecimal():
            raise ValueError("Bad source row or duplicate ID")
        ids.add(key)
        groups[p].append((key, c, int(v)))
    if not ids:
        raise ValueError("No holdings")
    return groups


def visit(groups, node, expected, source, seen):
    if node in seen:
        raise ValueError("Cycle or repeated fund")
    seen.add(node)
    children = groups[node]
    total = sum(value for _, _, value in children)
    ids = ",".join(key for key, _, _ in children)
    yield node, source, expected, total, total - expected, ids
    for key, child, amount in children:
        if child in groups:
            yield from visit(groups, child, amount, key, seen)


def reconcile(rows, control=100000):
    groups = group_rows(rows)
    seen = set()
    results = list(visit(groups, "ROOT", control, "NAV", seen))
    if seen != set(groups):
        raise ValueError("Unreachable group")
    return results
