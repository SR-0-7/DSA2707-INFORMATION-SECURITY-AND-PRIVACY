# DSA2707 – Information Security and Privacy (Slot D)
## Assignment 1 – Tasks 3 and 4 (Policy Models, Passwords and Malware)

**Name:** A M RAKESH | **Register Number:** 192424393 | **Programme:** B.Tech AIDS (3rd Year), SIMATS | **Date:** 29-12-2026

**Session:** Session 4 – Assignment 1 Tasks 3-4


## Task 3 – Compare and Justify Security Policy Models (4 Marks)


## 3.1 The Five-Clause NexaPay Security Policy

A security policy states what must be protected and the rules everyone follows; models such as Bell–LaPadula and Biba are formal ways to enforce parts of it. NexaPay's policy is summarised in five clauses, each mapped to the mechanism that enforces it. A clause without a mechanism is only a wish, so the mapping column is the heart of this task.

| Clause | Policy statement | Enforcing mechanism |
|---|---|---|
| 1. Access | Access to customer/payment data is role-based and least-privilege; admins use separate privileged accounts | IAM with RBAC, PAM vault, quarterly access recertification |
| 2. Authentication | MFA is mandatory for staff, merchants and sensitive customer actions; passwords follow length-based rules | MFA (authenticator/FIDO2), breached-password screening, lockout + rate limiting |
| 3. Data protection | Restricted data is encrypted in transit and at rest; card data is tokenised; data is classified and labelled | TLS 1.3, AES-256, tokenisation, DLP, classification labels |
| 4. Acceptable use & devices | Only managed, patched, encrypted devices access internal systems; personal email/USB export of customer data is prohibited | MDM/EDR, disk encryption, DLP rules, USB control |
| 5. Incident & audit | Suspected incidents are reported within one hour; all privileged and payment actions are logged and reviewed | SIEM, immutable audit logs, IR runbook, on-call rota |


## 3.2 Model Comparison: Bell–LaPadula, Biba, Clark–Wilson, RBAC

| Model | Main goal | Core rule | Strength | Weakness | Fit for NexaPay |
|---|---|---|---|---|---|
| Bell–LaPadula | Confidentiality | No read up, no write down | Prevents data leaking to lower levels | Ignores integrity; rigid levels | KYC/card data classification |
| Biba | Integrity | No read down, no write up | Prevents low-integrity data corrupting high-integrity data | Ignores confidentiality | Ledger and settlement integrity |
| Clark–Wilson | Commercial integrity | Well-formed transactions via certified procedures; separation of duties | Matches business processes and audit | Complex to implement fully | Payments, refunds, settlement approval |
| RBAC | Manageable access | Permissions assigned to roles, roles to users | Scales, easy to audit and revoke | Role explosion if unmanaged | Day-to-day staff/merchant access |


## 3.3 Justification – A Hybrid Model for NexaPay

No single model fits a payments company. Bell–LaPadula thinking protects confidentiality of KYC and card data: a support agent (lower clearance) must not read Restricted data, and a finance user must not write Restricted data down into an unprotected spreadsheet. Biba thinking protects integrity in the opposite direction: untrusted input from the public API (low integrity) must not directly write into the ledger (high integrity) without validation. Clark–Wilson fits the money movement itself best: a refund is a well-formed transaction executed only by a certified procedure, with separation of duties — the person who creates a settlement cannot be the person who approves it. RBAC is the practical enforcement layer that makes all of this administrable for hundreds of staff and merchants.

The justified design is therefore hybrid: RBAC for everyday access, Bell–LaPadula-style classification for confidentiality, Biba-style validation boundaries for integrity, and Clark–Wilson procedures with separation of duties for financial transactions. This matches the five policy clauses: Clause 1 is RBAC, Clause 3 is classification/encryption, and Clause 5 provides the audit trail Clark–Wilson requires.


## Task 4 – Quantify Password-Cracking Risk and Malware Countermeasures (4 Marks)


## 4.1 Password Space and Cracking-Time Model

Password strength is quantified by the size of the search space. For a password of length L chosen uniformly from an alphabet of size N, the space is N^L and an attacker testing R guesses per second needs on average half the space: expected time = N^L / (2R). Two attacker speeds are used: online guessing against a rate-limited login (R = 10/second, illustrative) and offline cracking of a stolen fast hash on GPUs (R = 10^10/second, illustrative). Real human passwords are not uniform, so dictionary and breached-password attacks succeed far sooner — which is why the policy below combines length, screening and MFA.

| Password type | Space N^L | Online @10/s (avg) | Offline @10^10/s (avg) | Verdict |
|---|---|---|---|---|
| 8 chars, lowercase (26^8) | 2.1 x 10^11 | ~330 years | ~10 seconds | Unsafe offline |
| 8 chars, mixed 94^8 | 6.1 x 10^15 | ~9.6 million years | ~3.5 days | Weak offline |
| 12 chars, mixed 94^12 | 4.8 x 10^23 | — | ~760,000 years | Strong |
| 5-word passphrase (7776^5) | 2.8 x 10^19 | — | ~45 years | Strong & memorable |
| 6-digit PIN (10^6) | 1,000,000 | ~14 hours | instant | Only with lockout + device binding |

Worked example: 94^8 = 6.1 x 10^15; half the space at 10^10 guesses/second is 3.05 x 10^15 / 10^10 = 305,000 seconds, about 3.5 days. Length dominates: adding four characters multiplies the space by 94^4 (about 78 million), turning days into hundreds of thousands of years. Slow password hashing (bcrypt/Argon2) cuts the offline rate by orders of magnitude, and MFA makes even a cracked password insufficient on its own.


## 4.2 Authentication Policy Derived from the Numbers

- Minimum 12 characters or a 5-word passphrase; no forced periodic expiry (it causes weaker choices).
- Screen new passwords against breached-password lists; block common and company-related words.
- Store passwords with Argon2/bcrypt and unique salts; never fast hashes.
- MFA mandatory for staff/merchants and sensitive customer actions; rate-limit and lock out online guessing.

## 4.3 Malware Classification and Countermeasures

| Malware type | How it spreads / behaves | NexaPay impact | Countermeasures |
|---|---|---|---|
| Virus | Attaches to files, spreads when executed | Corrupted files, downtime | EDR/antivirus, patching, email filtering |
| Worm | Self-propagates over network vulnerabilities | Rapid platform-wide infection | Patching, segmentation, firewall rules |
| Trojan / RAT | Disguised as legitimate software; remote control | Credential theft, fraud | App allow-listing, user training, EDR |
| Ransomware | Encrypts data, demands payment | Service halt, data loss | Immutable backups, segmentation, least privilege |
| Spyware / keylogger | Silently records input and screens | Password and card theft | EDR, MFA, browser isolation for admins |
| Rootkit | Hides deep in OS/boot process | Persistent undetected access | Secure boot, integrity monitoring, rebuild |
| Botnet agent | Device controlled for DDoS/spam | Attack source, IP blacklisting | Egress filtering, DNS security, monitoring |
| Cryptominer | Uses CPU/GPU to mine currency | Cost, performance loss | EDR, resource alerts, allow-listing |

The table shows a pattern: almost every malware type is blunted by the same small set of fundamentals — patching, EDR on managed devices, least privilege, segmentation, tested backups and MFA. Exotic tools add little if these basics are missing, which is why the Task 9 architecture funds fundamentals first.


## 4.4 Conclusion

Task 3 justified a hybrid policy model — RBAC enforced daily, Bell–LaPadula classification for confidentiality, Biba validation boundaries for integrity, and Clark–Wilson well-formed transactions with separation of duties for money movement — mapped clause-by-clause to mechanisms. Task 4 quantified why length and slow hashing matter (8 mixed characters fall in about 3.5 days offline; 12 characters resist for hundreds of thousands of years) and classified malware with countermeasures. Policy, numbers and controls now agree with each other and with Tasks 1–2.


## 4.5 Worked Policy Scenario – Merchant Settlement Change

A concrete scenario tests the hybrid model. A merchant requests changing the bank account for settlements — exactly the fraud in Task 2, Incident 2. Under RBAC, only the Merchant Operations role can open a settlement-change case, and only Finance can approve it, so one compromised account cannot complete the fraud (separation of duties, Clark–Wilson). The change is a well-formed transaction: it requires MFA re-authentication, a cooling-off period, notification to the merchant's previously registered email and phone, and a signed audit entry. Bell–LaPadula classification prevents the new bank details (Restricted) being copied into an unprotected ticket note. Biba-style validation ensures untrusted input from the merchant portal cannot write directly to the settlement table without passing the certified procedure. One scenario exercises all four models, which is why the hybrid is justified rather than decorative.


## 4.6 Password Policy Enforcement and User Experience

Quantified policy fails if users route around it. NexaPay therefore pairs the 12-character/passphrase rule with a password manager for staff, single sign-on to reduce password count, and MFA that is fast (authenticator push or FIDO2 key) rather than SMS where possible, since SMS is vulnerable to SIM swap. Customer authentication is risk-based: normal payments from a recognised device are smooth, while a new device, unusual amount or new payee triggers step-up verification. Security that respects user experience gets adopted; security that fights it gets bypassed, and a bypassed control protects nothing.

| Measure | Effect on cracking risk | User impact |
|---|---|---|
| 12+ chars / passphrase | Offline time from days to millennia | Low with password manager |
| Argon2 slow hashing | Offline rate cut by orders of magnitude | None visible |
| Breached-password screening | Blocks credential stuffing | Occasional re-choice at signup |
| MFA (FIDO2/authenticator) | Cracked password alone is useless | Seconds per sensitive action |
| Rate limiting + lockout | Online guessing infeasible | Rare, only after failures |


## 4.7 Malware Defence in Depth – Incident Walkthrough

Consider ransomware arriving through a phishing attachment on a support PC. Email filtering and attachment sandboxing are the first chance to stop it. If it runs, EDR behavioural detection quarantines mass file encryption. Least privilege means the support account cannot reach the ledger database or backup console, so encryption is contained to one endpoint. Network segmentation prevents lateral movement to payment servers. Immutable, tested backups allow restoration without paying ransom, and SIEM alerts start the incident-response runbook within the hour. No single layer is perfect; together they convert a company-ending event into a bad afternoon. This walkthrough is the practical meaning of defence in depth for Task 9's architecture.


## 4.8 Limitations

The cracking model assumes uniform random passwords and stated attacker speeds; human-chosen passwords are weaker, and future hardware is faster, so margins must be generous. Policy models are idealisations — real RBAC accumulates exceptions, and classification labels are only as good as staff discipline. Malware classification also blurs in practice, since modern attacks chain a trojan, a keylogger and ransomware in one campaign. The framework therefore emphasises detection and recovery alongside prevention.


## 4.9 Access Control Matrix Example

RBAC becomes concrete in an access control matrix. Rows are roles, columns are resources, and cells state permitted operations. The matrix is reviewed quarterly; any cell that cannot be justified by a job task is removed. Separation of duties appears as a rule that no single role holds both Create and Approve on settlements.

| Role | Customer KYC | Ledger | Settlements | Admin console |
|---|---|---|---|---|
| Support agent | Read (masked) | No access | No access | No access |
| Merchant operations | Read | Read | Create case | No access |
| Finance | No access | Read + reconcile | Approve | No access |
| System admin | No access | No access | No access | Manage via PAM |
| Auditor | Read (logged) | Read | Read | Read logs |


## 4.10 Security Awareness and Human Factors

Policy models and password mathematics assume people follow them, so training is a control, not an extra. NexaPay runs short, role-specific training: support staff learn social-engineering resistance and never to ask customers for OTPs; developers learn secure coding and secret handling; finance staff learn settlement-fraud patterns. Phishing simulations measure click and report rates, and reporting is rewarded rather than punished, because a fast report can stop a campaign. The acceptance target from Task 1 — click rate below 5% — makes training measurable like any technical control.


## 4.11 Incident Response Link to Policy

Clause 5 of the policy connects prevention to response. When prevention fails, the runbook defines severity levels, who can freeze settlements, how customers and regulators are notified, and how evidence is preserved. Tabletop exercises rehearse a phishing-led settlement fraud and a ransomware outage twice a year. A policy that only describes prevention is incomplete; response speed determines how much of the quantified loss in later tasks is actually realised.


## 4.12 Summary of Tasks 3-4

Tasks 3-4 converted the Task 1 blueprint into enforceable policy: five clauses mapped to mechanisms, a justified hybrid of Bell-LaPadula, Biba, Clark-Wilson and RBAC, password rules derived from cracking mathematics, and malware countermeasures grounded in fundamentals. The framework now has assets, threats, policy and quantified authentication risk, ready for the phishing, DoS and risk-register analysis that follows.


## 4.13 Metrics for Policy Effectiveness

A policy is managed through metrics reviewed monthly: MFA enrolment and bypass counts, percentage of accounts with excessive privilege found in recertification, patch latency for critical vulnerabilities, phishing click and report rates, mean time to detect and respond, and backup-restore test results. Each metric has an owner and a threshold that triggers action. Without metrics, management cannot tell whether the hybrid model is working or merely documented, and the ROSI estimates in Task 8 cannot be validated against reality.

| Metric | Target | Action if missed |
|---|---|---|
| MFA coverage (staff/admin) | 100% | Block access until enrolled |
| Critical patch latency | <= 14 days | Emergency change window |
| Phishing click rate | < 5% | Targeted retraining |
| Access recertification | Quarterly, 100% roles | Revoke unreviewed access |
| Restore test | Quarterly success | Fix backup process immediately |


## 4.14 Final Remarks

Security policy, authentication strength and malware defence are often taught separately, but at NexaPay they are one system: the policy states the rules, the mathematics sizes the authentication, and the malware table shows what happens when either fails. Keeping those three views consistent is the main achievement of Tasks 3-4 and the bridge to quantified risk in Tasks 5-7.


## References

[1] W. Stallings, Cryptography and Network Security — access control models, malware. [2] NIST SP 800-63B, Digital Identity Guidelines: Authentication. [3] OWASP Authentication Cheat Sheet. Attacker speeds and NexaPay values are illustrative classroom assumptions.

