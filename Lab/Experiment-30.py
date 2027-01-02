# Experiment 30: Create a Threat Model Table

model = [
    ("Spoofing", "Login page",
     "Stolen credentials used to impersonate a user", "Multi-factor authentication"),
    ("Tampering", "API requests",
     "Price parameter modified in transit", "TLS and server-side validation"),
    ("Repudiation", "Payment log",
     "User denies placing an order", "Signed, append-only audit logs"),
    ("Information disclosure", "Database",
     "Unencrypted backup is stolen", "Encryption at rest, access control"),
    ("Denial of service", "Web server",
     "Request flood exhausts resources", "Rate limiting and CDN"),
    ("Elevation of privilege", "Admin panel",
     "Normal user reaches admin function", "Role-based access control checks"),
]
property_violated = {
    "Spoofing": "Authentication", "Tampering": "Integrity", "Repudiation": "Non-repudiation",
    "Information disclosure": "Confidentiality", "Denial of service": "Availability",
    "Elevation of privilege": "Authorisation"}

print(f"{'Threat':<24}{'Property':<17}{'Component':<14}{'Mitigation'}")
print("-" * 95)
for threat, comp, example, fix in model:
    print(f"{threat:<24}{property_violated[threat]:<17}{comp:<14}{fix}")
    print(f"{'':<24}  e.g. {example}")