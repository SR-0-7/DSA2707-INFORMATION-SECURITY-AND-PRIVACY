# Experiment 40: Illustrate Secure Multiparty Computation

import random

random.seed(5)
P = 2**61 - 1
secrets = {"A": 52000, "B": 61000, "C": 58000}
parties = list(secrets)

def share(secret, n):
    parts = [random.randrange(P) for _ in range(n - 1)]
    parts.append((secret - sum(parts)) % P)
    return parts

# shares[i][j] = share that party i sends to party j
shares = {p: share(v, len(parties)) for p, v in secrets.items()}
print("Shares of A's salary (look random):", [s % 10**6 for s in shares["A"]], "(last 6 digits)")

partials = {}
for j, p in enumerate(parties):
    partials[p] = sum(shares[q][j] for q in parties) % P      # party p adds the shares it received
    print(f"Party {p} publishes partial sum : {partials[p] % 10**6} (last 6 digits)")

total = sum(partials.values()) % P
print("Recovered total salary :", total)
print("Actual total (check)    :", sum(secrets.values()))