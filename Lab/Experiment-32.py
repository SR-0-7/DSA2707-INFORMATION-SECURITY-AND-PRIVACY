# Experiment 32: Audit Basic Web Security Headers

REQUIRED = {
    "Strict-Transport-Security": "forces HTTPS connections",
    "Content-Security-Policy":   "limits sources of scripts (XSS defence)",
    "X-Content-Type-Options":    "blocks MIME sniffing",
    "X-Frame-Options":           "prevents clickjacking",
    "Referrer-Policy":           "limits referrer leakage",
}
LEAKY = ["Server", "X-Powered-By"]

def audit(site, headers):
    present = {h.lower() for h in headers}
    missing = [h for h in REQUIRED if h.lower() not in present]
    leaks = [f"{h}: {headers[h]}" for h in LEAKY if h in headers]
    score = max(0, (len(REQUIRED) - len(missing)) * 20 - 5 * len(leaks))
    grade = "A" if score >= 80 else "B" if score >= 60 else "C" if score >= 40 else "F"
    print(f"{site}  ->  score {score}/100, grade {grade}")
    for h in missing: print(f"   MISSING  {h:<27} ({REQUIRED[h]})")
    for l in leaks:   print(f"   LEAK     {l}")

audit("secure.example.com", {
    "Strict-Transport-Security": "max-age=31536000", "Content-Security-Policy": "default-src 'self'",
    "X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY", "Referrer-Policy": "no-referrer"})
print()
audit("legacy.example.com", {"Server": "Apache/2.4.18", "X-Powered-By": "PHP/5.6",
                           "X-Frame-Options": "SAMEORIGIN"})