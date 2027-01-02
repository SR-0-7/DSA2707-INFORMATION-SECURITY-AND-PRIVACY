# Experiment 34: Mask Sensitive Data

import re

def mask_card(n):
    d = re.sub(r"\D", "", n)
    return "*" * (len(d) - 4) + d[-4:]

def mask_email(e):
    user, domain = e.split("@")
    return user[0] + "*" * (len(user) - 1) + "@" + domain

def mask_phone(p):
    return p[:2] + "*" * (len(p) - 4) + p[-2:]

def mask_aadhaar(a):
    d = re.sub(r"\s", "", a)
    return "XXXX XXXX " + d[-4:]

def mask_pan(p):
    return "*" * 6 + p[-4:]

customer = {"Card": ("4111 1111 1111 1111", mask_card),
            "Email": ("priyadarshini@example.com", mask_email),
            "Phone": ("9876543210", mask_phone),
            "Aadhaar": ("1234 5678 9012", mask_aadhaar),
            "PAN": ("ABCDE1234F", mask_pan)}

print(f"{'Field':<9}{'Original':<28}{'Masked'}")
for field, (value, fn) in customer.items():
    print(f"{field:<9}{value:<28}{fn(value)}")