# Experiment 48: Check Model Input for Adversarial-Like Outliers

import statistics

features = ["sepal_len", "sepal_wid", "petal_len", "petal_wid"]
train = [[5.1, 3.5, 1.4, 0.2], [4.9, 3.0, 1.4, 0.2], [6.3, 3.3, 6.0, 2.5], [5.8, 2.7, 5.1, 1.9],
         [7.1, 3.0, 5.9, 2.1], [6.4, 3.2, 4.5, 1.5], [5.5, 2.3, 4.0, 1.3], [5.0, 3.4, 1.5, 0.2],
         [6.7, 3.1, 4.7, 1.5], [5.7, 2.8, 4.1, 1.3]]
VALID_MIN, VALID_MAX = 0.0, 10.0                    # physical limits in centimetres

stats = [(statistics.mean(col), statistics.stdev(col)) for col in zip(*train)]

def screen(x):
    reasons = []
    for name, v, (m, s) in zip(features, x, stats):
        z = (v - m) / s
        if not VALID_MIN <= v <= VALID_MAX:
            reasons.append(f"{name}={v} outside valid range")
        elif abs(z) > 3:
            reasons.append(f"{name}={v} is extreme (z = {z:.1f})")
    return reasons

tests = {"typical flower": [5.9, 3.0, 4.2, 1.3],
         "perturbed input": [5.9, 3.0, 4.2, 9.5],
         "impossible value": [5.9, -2.0, 4.2, 1.3]}
for label, x in tests.items():
    r = screen(x)
    print(f"{label:<17}{'ACCEPT' if not r else 'REJECT'}")
    for reason in r:
        print("     -", reason)