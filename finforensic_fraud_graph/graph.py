"""Lightweight graph analytics for transfer networks."""

from __future__ import annotations

from collections import defaultdict

def analyze(rows, threshold=0):
    """Return degree-ranked nodes and simple mutual-transfer pairs."""
    degree = defaultdict(int)
    volume = defaultdict(float)
    seen_pairs = set()
    mutual = []
    for row in rows:
        src, dst = row.get("from"), row.get("to")
        if not src or not dst:
            continue
        amount = abs(float(row.get("amount", 0)))
        degree[src] += 1
        degree[dst] += 1
        volume[src] += amount
        volume[dst] += amount
        pair = tuple(sorted((src, dst)))
        if pair in seen_pairs and pair not in mutual:
            mutual.append(pair)
        seen_pairs.add(pair)
    ranked = [{"node": n, "degree": d, "volume": round(volume[n], 2)}
              for n, d in sorted(degree.items(), key=lambda kv: -kv[1])]
    return {"summary": f"{len(ranked)} nodes", "nodes": ranked[:20],
            "mutual_pairs": [list(p) for p in mutual]}
