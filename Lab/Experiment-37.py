# Experiment 37: Implement a k-Anonymity Grouping Check

from collections import Counter

rows = [(23, "600001", "Flu"), (27, "600002", "Asthma"), (29, "600003", "Flu"),
        (34, "600101", "Diabetes"), (36, "600102", "Flu"), (38, "600103", "Asthma"),
        (41, "600201", "Diabetes"), (45, "600202", "Flu")]

def generalise(age, pin, band, digits):
    lo = age // band * band
    return (f"{lo}-{lo + band - 1}" if band > 1 else str(age), pin[:digits] + "*" * (6 - digits))

TARGET_K = 3
levels = [(1, 6), (10, 4), (30, 3)]       # (age band width, PIN digits kept)

for band, digits in levels:
    groups = Counter(generalise(a, p, band, digits) for a, p, _ in rows)
    k = min(groups.values())
    print(f"Age band {band:>2}, PIN digits {digits}: {len(groups)} groups, k = {k}  ->  "
          f"{'satisfies' if k >= TARGET_K else 'fails'} {TARGET_K}-anonymity")
    if k >= TARGET_K:
        for g, n in sorted(groups.items()):
            print("    group", g, "has", n, "records")
        break