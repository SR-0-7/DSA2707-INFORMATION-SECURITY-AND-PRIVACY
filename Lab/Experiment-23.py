# Experiment 23: Analyze Authentication Logs for Repeated Failures

import re
from collections import Counter

logs = """Dec 20 10:01:11 srv sshd[101]: Failed password for root from 203.0.113.5 port 4022 ssh2
Dec 20 10:01:14 srv sshd[101]: Failed password for admin from 203.0.113.5 port 4023 ssh2
Dec 20 10:01:17 srv sshd[101]: Failed password for root from 203.0.113.5 port 4025 ssh2
Dec 20 10:01:20 srv sshd[101]: Failed password for ubuntu from 203.0.113.5 port 4027 ssh2
Dec 20 10:02:05 srv sshd[102]: Accepted password for priya from 10.0.0.8 port 5011 ssh2
Dec 20 10:03:40 srv sshd[103]: Failed password for priya from 10.0.0.8 port 5012 ssh2
Dec 20 10:04:02 srv sshd[104]: Accepted password for root from 203.0.113.5 port 4031 ssh2""".splitlines()

pattern = re.compile(r"(Failed|Accepted) password for (\S+) from (\S+)")
failures, successes = Counter(), []
for line in logs:
    m = pattern.search(line)
    if not m:
        continue
    status, user, ip = m.groups()
    if status == "Failed":
        failures[ip] += 1
    else:
        successes.append((user, ip))

THRESHOLD = 3
print("Failed logins per source:")
for ip, n in failures.most_common():
    print(f"  {ip:<15} {n}  {'<-- ALERT: possible brute force' if n >= THRESHOLD else ''}")
for user, ip in successes:
    if failures[ip] >= THRESHOLD:
        print(f"CRITICAL: successful login for '{user}' from {ip} after {failures[ip]} failures")