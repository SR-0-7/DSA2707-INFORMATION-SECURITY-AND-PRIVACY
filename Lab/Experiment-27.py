# Experiment 27: Demonstrate Secure Input Validation

import html, re

def valid_username(v): return re.fullmatch(r"[A-Za-z0-9_]{3,16}", v) is not None
def valid_email(v):    return re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", v) is not None
def valid_age(v):      return v.isdigit() and 18 <= int(v) <= 120
def safe_comment(v):   return html.escape(v.strip())[:200]

tests = [
    ("username", "priya_01",              valid_username),
    ("username", "admin'; DROP TABLE--",  valid_username),
    ("email",    "user@example.com",      valid_email),
    ("email",    "user@@bad",             valid_email),
    ("age",      "25",                    valid_age),
    ("age",      "-5 OR 1=1",             valid_age),
]
for field, value, fn in tests:
    print(f"{field:<9}{value!r:<26}{'VALID' if fn(value) else 'REJECTED'}")

attack = "<script>alert('XSS')</script>"
print("\nRaw comment    :", attack)
print("Encoded output :", safe_comment(attack))