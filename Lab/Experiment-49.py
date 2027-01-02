# Experiment 49: Implement a Zero Trust Access Decision

ROLE_ACCESS = {"finance": {"payroll"}, "engineer": {"source_code", "wiki"}, "all": {"wiki"}}
SENSITIVITY = {"wiki": "low", "source_code": "medium", "payroll": "high"}

def decide(req):
    res = req["resource"]
    if not req["mfa"]:
        return "DENY", "identity not verified with MFA"
    if not req["device_compliant"]:
        return "DENY", "device fails health check"
    if res not in ROLE_ACCESS.get(req["role"], set()) | ROLE_ACCESS["all"]:
        return "DENY", "role not authorised for this resource"
    risk = 0
    risk += 2 if req["new_location"] else 0
    risk += 1 if not req["managed_network"] else 0
    risk += 1 if req["off_hours"] else 0
    if risk >= 3:
        return "DENY", f"context risk too high ({risk})"
    if risk >= 1 and SENSITIVITY[res] == "high":
        return "STEP-UP", f"sensitive resource with risk {risk}: ask for re-authentication"
    return "ALLOW", f"all checks passed (risk {risk})"

def req(user, role, resource, device_compliant=True, managed_network=True,
        new_location=False, off_hours=False):
    return dict(user=user, role=role, resource=resource, mfa=True,
                device_compliant=device_compliant, managed_network=managed_network,
                new_location=new_location, off_hours=off_hours)

requests = [
    req("asha",  "finance",  "payroll"),
    req("ravi",  "engineer", "payroll"),
    req("meena", "finance",  "payroll", managed_network=False, off_hours=True),
    req("kumar", "engineer", "source_code", device_compliant=False),
    req("divya", "engineer", "source_code", managed_network=False, new_location=True),
    req("john",  "engineer", "wiki"),
]
for r in requests:
    decision, why = decide(r)
    print(f"{r['user']:<6} -> {r['resource']:<12} {decision:<8} {why}")