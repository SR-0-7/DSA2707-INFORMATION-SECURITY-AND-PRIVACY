# Experiment 38: Compare Data Privacy Compliance Requirements

import textwrap

laws = {
    "GDPR (EU)": {
        "Scope": "Any organisation processing data of people in the EU/EEA",
        "Legal basis": "Six lawful bases, e.g. consent, contract, legitimate interests",
        "Regulator": "National data protection authorities",
        "Maximum penalty": "EUR 20 million or 4% of global turnover",
    },
    "CCPA/CPRA (California)": {
        "Scope": "For-profit businesses meeting size or data thresholds, serving California residents",
        "Legal basis": "Notice at collection; opt-out of sale or sharing",
        "Regulator": "California Privacy Protection Agency and Attorney General",
        "Maximum penalty": "Per-violation civil penalties (inflation adjusted)",
    },
    "DPDP Act 2023 (India)": {
        "Scope": "Digital personal data processed in India, or abroad to offer goods or services in India",
        "Legal basis": "Consent, or specified 'legitimate uses'",
        "Regulator": "Data Protection Board of India",
        "Maximum penalty": "Up to Rs. 250 crore per instance",
    },
}

for law, attrs in laws.items():
    print(f"== {law}")
    for k, v in attrs.items():
        print(textwrap.fill(f"{k}: {v}", width=88, initial_indent="   ", subsequent_indent="      "))

rights = {
    "GDPR (EU)":              {"access", "correction", "erasure", "portability", "objection"},
    "CCPA/CPRA (California)": {"access", "correction", "erasure", "portability", "opt-out of sale"},
    "DPDP Act 2023 (India)":  {"access", "correction", "erasure", "grievance redressal"},
}
operating_in = ["GDPR (EU)", "DPDP Act 2023 (India)"]
combined = set().union(*(rights[l] for l in operating_in))
print("\nOrganisation operating in:", " + ".join(operating_in))
print("Rights it must support   :", ", ".join(sorted(combined)))