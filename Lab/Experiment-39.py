# Experiment 39: Demonstrate Privacy-Preserving Aggregation

from collections import defaultdict

records = [("Sales", s) for s in (42000, 45000, 47000, 51000, 39000, 44000)] + \
          [("IT", s) for s in (70000, 82000, 76000, 90000, 68000)] + \
          [("Legal", 95000), ("Legal", 88000), ("Executive", 250000)]

MIN_GROUP = 5
groups = defaultdict(list)
for dept, salary in records:
    groups[dept].append(salary)

print(f"{'Department':<12}{'Count':<7}{'Published average'}")
for dept, vals in groups.items():
    if len(vals) < MIN_GROUP:
        shown = f"SUPPRESSED (fewer than {MIN_GROUP} people)"
    else:
        shown = f"{round(sum(vals) / len(vals), -3):,.0f}"
    print(f"{dept:<12}{len(vals):<7}{shown}")