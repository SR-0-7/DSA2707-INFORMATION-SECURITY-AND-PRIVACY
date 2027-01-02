# Experiment 35: Apply Data Minimization

PURPOSE_FIELDS = {
    "newsletter": {"email"},
    "delivery":   {"name", "address", "phone"},
    "age_check":  {"date_of_birth"},
}

submitted = {"name": "Ravi Kumar", "email": "ravi@example.com", "phone": "9000000001",
             "address": "12 Lake Road, Chennai", "date_of_birth": "1995-04-12",
             "religion": "Hindu", "income": "900000"}

def minimise(data, purpose):
    allowed = PURPOSE_FIELDS[purpose]
    kept = {k: v for k, v in data.items() if k in allowed}
    dropped = sorted(set(data) - set(kept))
    return kept, dropped

for purpose in PURPOSE_FIELDS:
    kept, dropped = minimise(submitted, purpose)
    reduction = len(dropped) / len(submitted) * 100
    print(f"Purpose: {purpose}")
    print("   kept   :", kept)
    print("   dropped:", ", ".join(dropped), f"({reduction:.0f}% less data stored)")