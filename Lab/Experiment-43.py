# Experiment 43: Validate IoT Device Identity Records

import re
from datetime import date

TODAY = date(2026, 12, 20)
MIN_FIRMWARE = (2, 1, 0)

def version(v):
    return tuple(int(x) for x in v.split("."))

devices = [
    {"id": "DEV-1001", "mac": "A4:CF:12:9B:00:11", "fw": "2.3.1", "cert_expiry": date(2027, 5, 1)},
    {"id": "DEV-1002", "mac": "A4:CF:12:9B:00:12", "fw": "1.9.4", "cert_expiry": date(2027, 2, 1)},
    {"id": "DEV-1003", "mac": "A4:CF:12:9B:00:13", "fw": "2.2.0", "cert_expiry": date(2026, 9, 30)},
    {"id": "SENSOR7",  "mac": "A4-CF-12-9B-00-14", "fw": "2.2.0", "cert_expiry": date(2027, 1, 1)},
    {"id": "DEV-1001", "mac": "A4:CF:12:9B:00:11", "fw": "2.3.1", "cert_expiry": date(2027, 5, 1)},
]

seen_ids, seen_macs = set(), set()
for d in devices:
    problems = []
    if not re.fullmatch(r"DEV-\d{4}", d["id"]):
        problems.append("invalid device ID format")
    if not re.fullmatch(r"([0-9A-F]{2}:){5}[0-9A-F]{2}", d["mac"]):
        problems.append("invalid MAC address format")
    if version(d["fw"]) < MIN_FIRMWARE:
        problems.append(f"firmware {d['fw']} is below the minimum 2.1.0")
    if d["cert_expiry"] < TODAY:
        problems.append(f"certificate expired on {d['cert_expiry']}")
    if d["id"] in seen_ids or d["mac"] in seen_macs:
        problems.append("duplicate identity (possible cloned device)")
    seen_ids.add(d["id"]); seen_macs.add(d["mac"])
    print(f"{d['id']:<10}{'VALID' if not problems else 'REJECT'}")
    for p in problems:
        print("     -", p)