# Experiment 24: Build a Simple Intrusion Detection Rule

from collections import defaultdict

events = [(t, "198.51.100.7", 20 + t, "") for t in range(1, 9)]        # scanner
events += [
    (3,  "192.0.2.20",   80, "GET /index.html"),
    (12, "192.0.2.21",   80, "GET /item?id=1' OR 1=1 --"),
    (15, "192.0.2.22",   80, "GET /../../etc/passwd"),
    (20, "192.0.2.20",  443, "GET /about"),
]

SIGNATURES = {"' OR 1=1": "SQL injection", "../": "Path traversal", "/etc/passwd": "Sensitive file access"}
WINDOW, PORT_LIMIT = 10, 5

alerts = []
by_src = defaultdict(list)
for t, src, port, payload in events:
    by_src[src].append((t, port))
    for sig, name in SIGNATURES.items():
        if sig in payload:
            alerts.append(f"[SIGNATURE] {name} from {src}: {payload}")

for src, items in by_src.items():
    for start, _ in items:
        ports = {p for t, p in items if start <= t < start + WINDOW}
        if len(ports) >= PORT_LIMIT:
            alerts.append(f"[THRESHOLD] Port scan from {src}: {len(ports)} ports within {WINDOW}s")
            break

print(f"{len(alerts)} alerts raised")
for a in alerts:
    print(" ", a)