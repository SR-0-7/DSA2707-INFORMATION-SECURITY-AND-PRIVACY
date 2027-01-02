# Experiment 26: Check HTTPS URL Scheme

import ipaddress
from urllib.parse import urlparse

def check(url):
    u = urlparse(url)
    issues = []
    if u.scheme != "https":
        issues.append(f"scheme '{u.scheme}' is not encrypted")
    if u.username:
        issues.append("embedded credentials (real host is '" + (u.hostname or "") + "')")
    host = u.hostname or ""
    try:
        ipaddress.ip_address(host)
        issues.append("host is a raw IP address")
    except ValueError:
        pass
    if "xn--" in host:
        issues.append("punycode host (possible look-alike domain)")
    return issues

urls = ["https://www.example.com/login",
        "http://shop.example.com/pay",
        "https://example.com@evil.test/verify",
        "https://192.0.2.10/admin",
        "https://xn--pple-43d.com/signin"]

for url in urls:
    problems = check(url)
    print(url)
    print("   ", "SAFE SCHEME" if not problems else "RISKY: " + "; ".join(problems))