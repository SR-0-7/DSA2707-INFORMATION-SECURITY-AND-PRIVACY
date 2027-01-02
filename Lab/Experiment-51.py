# Experiment 51: Create a Security Incident Response Classifier

RULES = {
    "Ransomware": (["ransom", "encrypted files", "bitcoin"], 1,
                   "Isolate affected hosts from the network"),
    "Data breach": (["exfiltrat", "leaked", "database dump", "stolen data"], 1,
                    "Preserve logs and notify the incident lead"),
    "Denial of service": (["flood", "ddos", "traffic spike", "unavailable"], 2,
                          "Enable rate limiting and contact the ISP or CDN"),
    "Malware": (["malware", "trojan", "virus", "antivirus alert"], 2,
                "Quarantine the endpoint"),
    "Unauthorised access": (["brute force", "failed login", "unauthori", "privilege"], 3,
                            "Reset credentials and review access logs"),
    "Phishing": (["phishing", "suspicious email", "fake login"], 3,
                 "Block sender and warn users"),
}
ESCALATE = ["production", "customer data", "executive"]

def classify(report):
    text = report.lower()
    scores = {c: sum(k in text for k in kws) for c, (kws, _, _) in RULES.items()}
    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "Unclassified", "P4", "Assign to analyst for manual review"
    _, base, action = RULES[best]
    priority = base - 1 if base > 1 and any(e in text for e in ESCALATE) else base
    return best, f"P{priority}", action

reports = [
    "Users report files renamed and a ransom note demanding bitcoin on a file server",
    "Employee received a suspicious email with a fake login page",
    "Production website unavailable due to a massive traffic spike and flood of requests",
    "Multiple failed login attempts and brute force against the VPN gateway",
    "Antivirus alert for a trojan on an executive laptop",
    "Printer is out of toner",
]
for r in reports:
    cat, pr, act = classify(r)
    print(f"{pr}  {cat:<20} {r[:62]}")
    print(f"      first action: {act}")