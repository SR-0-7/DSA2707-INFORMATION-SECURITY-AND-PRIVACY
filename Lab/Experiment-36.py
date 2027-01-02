# Experiment 36: Demonstrate Differential Privacy with Laplace Noise

import random

random.seed(42)

def laplace(scale):
    return random.expovariate(1 / scale) - random.expovariate(1 / scale)

TRUE_COUNT = 130
SENSITIVITY = 1

print(f"True count = {TRUE_COUNT}")
print(f"{'epsilon':<9}{'noisy answer':<15}{'avg error (2000 runs)':<24}{'privacy level'}")
for eps in [0.1, 0.5, 1.0, 5.0]:
    scale = SENSITIVITY / eps
    noisy = TRUE_COUNT + laplace(scale)
    avg_err = sum(abs(laplace(scale)) for _ in range(2000)) / 2000
    strength = "high" if eps <= 0.5 else "medium" if eps <= 1 else "low"
    print(f"{eps:<9}{noisy:<15.1f}{avg_err:<24.2f}{strength}")