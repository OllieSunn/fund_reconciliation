"""Suggestions for a misspelt label. Never use a suggestion as a join key."""


def _ngrams(text: str, size: int = 2) -> set[str]:
    if not text:
        return set()
    if len(text) <= size:
        return {text}
    return {text[index : index + size] for index in range(len(text) - size + 1)}


def similarity(left, right):
    a = _ngrams(left.strip().casefold())
    b = _ngrams(right.strip().casefold())
    return len(a & b) / len(a | b) if a and b else 0


def suggest(label, names):
    ranked = [(similarity(label, name), name) for name in names]
    return sorted(ranked, reverse=True)[:3]
