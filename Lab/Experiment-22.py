# Experiment 22: Create a Network Allowlist Firewall

import ipaddress

RULES = [
    ("10.0.0.0/24",     22,   "tcp"),   # SSH from the admin subnet
    ("0.0.0.0/0",       443,  "tcp"),   # HTTPS from anywhere
    ("192.168.1.10/32", 3306, "tcp"),   # database access from one host
]

def filter_packet(src, port, proto="tcp"):
    ip = ipaddress.ip_address(src)
    for net, p, pr in RULES:
        if ip in ipaddress.ip_network(net) and port == p and proto == pr:
            return "ALLOW"
    return "DENY"        # default deny

packets = [("10.0.0.15", 22, "tcp"), ("203.0.113.9", 22, "tcp"),
           ("203.0.113.9", 443, "tcp"), ("192.168.1.10", 3306, "tcp"),
           ("192.168.1.11", 3306, "tcp"), ("10.0.0.15", 53, "udp")]
for src, port, proto in packets:
    print(f"{src:<15} -> port {port:<5} {proto:<4} {filter_packet(src, port, proto)}")