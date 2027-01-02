# Experiment 31: Evaluate Cloud Shared Responsibility

layers = ["Data", "Identity and access", "Application", "Operating system",
          "Network controls", "Hypervisor", "Physical datacentre"]
P, C, S = "Provider", "Customer", "Shared"
model = {
    "IaaS": [C, C, C, C, C, P, P],
    "PaaS": [C, C, C, P, S, P, P],
    "SaaS": [C, S, P, P, P, P, P],
}

print(f"{'Layer':<22}" + "".join(f"{m:<11}" for m in model))
for i, layer in enumerate(layers):
    print(f"{layer:<22}" + "".join(f"{model[m][i]:<11}" for m in model))

def customer_duties(service):
    return [l for l, who in zip(layers, model[service]) if who in (C, S)]

for m in model:
    duties = customer_duties(m)
    print(f"\n{m}: customer is responsible (fully or partly) for {len(duties)} of {len(layers)} layers")
    print("   ", ", ".join(duties))