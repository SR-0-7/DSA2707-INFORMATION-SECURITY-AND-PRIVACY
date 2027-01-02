# Experiment 47: Detect Data Poisoning in a Training Dataset

import math, random, statistics

random.seed(11)
def cluster(cx, cy, label, n):
    return [(random.gauss(cx, 0.8), random.gauss(cy, 0.8), label) for _ in range(n)]

data = cluster(2, 2, 0, 20) + cluster(8, 8, 1, 20)
poison_idx = {40, 41, 42, 43}
data += [(2.1, 1.8, 1), (1.7, 2.4, 1), (8.3, 7.9, 0), (30.0, -20.0, 1)]

def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def knn_majority(i, k=5):
    others = sorted((j for j in range(len(data)) if j != i), key=lambda j: dist(data[i], data[j]))
    labels = [data[j][2] for j in others[:k]]
    return max(set(labels), key=labels.count)

centres = {}
for c in (0, 1):
    pts = [p for p in data if p[2] == c]
    centres[c] = (statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts))
median_d = {c: statistics.median(dist(p, centres[c]) for p in data if p[2] == c) for c in (0, 1)}

flagged = {}
for i, p in enumerate(data):
    reasons = []
    if knn_majority(i) != p[2]:
        reasons.append("label disagrees with neighbours")
    if dist(p, centres[p[2]]) > 4 * median_d[p[2]]:
        reasons.append("far outlier for its class")
    if reasons:
        flagged[i] = reasons

print(f"Dataset size: {len(data)} samples ({len(poison_idx)} poisoned)")
for i, r in flagged.items():
    x, y, lab = data[i]
    print(f"  sample {i:>2} ({x:6.1f},{y:6.1f}) label {lab}: {'; '.join(r)}")
caught = poison_idx & set(flagged)
false_alarms = set(flagged) - poison_idx
print(f"Poisoned samples caught: {len(caught)}/{len(poison_idx)}; false alarms: {len(false_alarms)}")