# Experiment 33: Anonymize Personal Identifiers

import hmac, hashlib

SECRET = b"org-secret-key"

def pseudonym(value):
    return "U" + hmac.new(SECRET, value.encode(), hashlib.sha256).hexdigest()[:8]

def age_band(age):
    lo = age // 10 * 10
    return f"{lo}-{lo + 9}"

records = [
    {"name": "Anita Rao",  "email": "anita@mail.com", "age": 34, "pin": "600042", "diagnosis": "Diabetes"},
    {"name": "Karthik S",  "email": "karthik@mail.com", "age": 41, "pin": "600101", "diagnosis": "Asthma"},
    {"name": "Meera Iyer", "email": "meera@mail.com", "age": 38, "pin": "600042", "diagnosis": "Diabetes"},
]

anonymised = [{"id": pseudonym(r["email"]), "age_band": age_band(r["age"]),
               "pin": r["pin"][:3] + "***", "diagnosis": r["diagnosis"]} for r in records]

print("ORIGINAL:")
for r in records: print("  ", r)
print("ANONYMISED:")
for r in anonymised: print("  ", r)