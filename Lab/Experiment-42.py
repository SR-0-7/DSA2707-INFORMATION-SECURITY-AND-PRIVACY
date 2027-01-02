# Experiment 42: Create a Consent and Purpose Checker

from datetime import date

TODAY = date(2026, 12, 20)
register = {
    "u101": {"marketing": {"granted": True,  "expires": date(2027, 6, 1)},
             "analytics": {"granted": True,  "expires": date(2026, 11, 30)},
             "profiling": {"granted": False, "expires": None}},
    "u102": {"marketing": {"granted": True,  "expires": date(2027, 3, 1)}},
}

def can_process(user, purpose):
    rec = register.get(user, {}).get(purpose)
    if rec is None:
        return False, "no consent recorded for this purpose"
    if not rec["granted"]:
        return False, "consent refused or withdrawn"
    if rec["expires"] and rec["expires"] < TODAY:
        return False, f"consent expired on {rec['expires']}"
    return True, "valid consent"

requests = [("u101", "marketing"), ("u101", "analytics"), ("u101", "profiling"),
            ("u102", "analytics"), ("u102", "marketing"), ("u999", "marketing")]
for user, purpose in requests:
    ok, why = can_process(user, purpose)
    print(f"{user:<6}{purpose:<11}{'ALLOW' if ok else 'BLOCK'}  - {why}")