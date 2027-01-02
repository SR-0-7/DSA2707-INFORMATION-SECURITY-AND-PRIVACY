# Experiment 50: Apply Least-Privilege Permission Review

HIGH_RISK = {"admin_panel", "delete_db", "manage_users"}

granted = {
    "asha":  {"read_db", "write_db", "delete_db", "admin_panel"},
    "ravi":  {"read_db", "write_db", "manage_users"},
    "meena": {"read_db", "read_reports"},
    "kumar": {"read_db", "write_db", "admin_panel"},
}
used_90_days = {
    "asha":  {"read_db", "write_db"},
    "ravi":  {"read_db", "write_db"},
    "meena": {"read_db", "read_reports"},
    "kumar": set(),
}

total = removable = 0
for user, perms in granted.items():
    used = used_90_days.get(user, set())
    unused = perms - used
    total += len(perms)
    removable += len(unused)
    print(f"{user}")
    if not used:
        print("   DORMANT ACCOUNT: no activity in 90 days -> disable the account")
    for p in sorted(unused):
        priority = "PRIORITY" if p in HIGH_RISK else "normal  "
        print(f"   revoke [{priority}] {p}")
    if not unused:
        print("   no changes needed")
print(f"\nPrivileges that can be removed: {removable} of {total} ({removable / total * 100:.0f}%)")