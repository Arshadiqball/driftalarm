"""driftalarm — alert when a fixed set of answers changes."""
from __future__ import annotations


def alarm(last_week: dict, tonight: dict) -> list[str]:
    if not last_week and not tonight:
        raise ValueError("both sets are empty")
    changed = []
    for key in sorted(set(last_week) | set(tonight)):
        if last_week.get(key) != tonight.get(key):
            changed.append(key)
    return changed
