# Experiment 52: Generate a Security Compliance Scorecard

POINTS = {"Implemented": 1.0, "Partial": 0.5, "Missing": 0.0}

controls = {
    "Access control": [("MFA for all admins", 3, "Implemented"),
                       ("Quarterly access review", 2, "Partial"),
                       ("Password policy enforced", 2, "Implemented")],
    "Data protection": [("Encryption at rest", 3, "Implemented"),
                        ("Encrypted backups tested", 2, "Missing"),
                        ("Data retention schedule", 1, "Partial")],
    "Network security": [("Firewall rules reviewed", 2, "Implemented"),
                         ("Intrusion detection in place", 3, "Partial"),
                         ("Network segmentation", 2, "Missing")],
    "Incident response": [("IR plan documented", 3, "Implemented"),
                          ("Annual IR drill", 2, "Missing")],
}

def rating(pct):
    return "Compliant" if pct >= 85 else "Partially compliant" if pct >= 60 else "Non-compliant"

earned_all = weight_all = 0
backlog = []
print(f"{'Domain':<20}{'Score':>8}   Rating")
for domain, items in controls.items():
    earned = sum(w * POINTS[s] for _, w, s in items)
    weight = sum(w for _, w, _ in items)
    earned_all += earned
    weight_all += weight
    pct = earned / weight * 100
    print(f"{domain:<20}{pct:>7.1f}%   {rating(pct)}")
    backlog += [(w, domain, name, s) for name, w, s in items if s != "Implemented"]

overall = earned_all / weight_all * 100
print(f"{'OVERALL':<20}{overall:>7.1f}%   {rating(overall)}")
print("\nRemediation backlog (highest weight first):")
for w, domain, name, status in sorted(backlog, key=lambda b: -b[0]):
    print(f"  [weight {w}] {domain}: {name} ({status})")