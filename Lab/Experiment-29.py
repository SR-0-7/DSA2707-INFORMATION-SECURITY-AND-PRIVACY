# Experiment 29: Model a Vulnerability Severity Matrix

LEVELS = ["Low", "Medium", "High"]
matrix = {
    ("Low", "Low"): "Low",       ("Low", "Medium"): "Low",       ("Low", "High"): "Medium",
    ("Medium", "Low"): "Low",    ("Medium", "Medium"): "Medium", ("Medium", "High"): "High",
    ("High", "Low"): "Medium",   ("High", "Medium"): "High",     ("High", "High"): "Critical",
}

print("Exploitability (rows) vs Impact (columns)")
print(f"{'':<12}" + "".join(f"{l:<11}" for l in LEVELS))
for e in LEVELS:
    print(f"{e:<12}" + "".join(f"{matrix[(e, i)]:<11}" for i in LEVELS))

vulns = [("Outdated JavaScript library",  "Medium", "Low"),
         ("Unauthenticated remote code execution", "High", "High"),
         ("Verbose error messages",       "High", "Low"),
         ("Stored XSS in admin panel",    "Medium", "High")]
order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}

print("\nPrioritised vulnerability list:")
for name, e, i in sorted(vulns, key=lambda v: order[matrix[(v[1], v[2])]]):
    print(f"  {matrix[(e, i)]:<9} {name}  (exploitability={e}, impact={i})")