# DSA2707 – Information Security and Privacy (Slot D)
## Assignment 1 – Tasks 1 and 2 (NexaPay Security Framework)

**Name:** A M RAKESH | **Register Number:** 192424393 | **Programme:** B.Tech AIDS (3rd Year), SIMATS | **Date:** 29-12-2026

**Session:** Session 3 – Assignment 1 Tasks 1-2


## Task 1 – Security Enquiry and Architecture Blueprint (4 Marks)


## 1.1 Security Enquiry: Questions Before Design

NexaPay is a digital payments provider with a mobile app, merchant APIs, a transaction-processing platform and a support/operations team. Before designing controls, a security enquiry establishes facts: What data do we hold and where? Who can access it, including vendors and APIs? Which laws and standards apply (for payments, PCI DSS for card data and data-protection law for personal data)? What incidents have occurred or nearly occurred? What is the business impact of one hour of downtime or one breached database? The answers below form the asset inventory that every later task reuses. All values are illustrative classroom assumptions.


## 1.2 Asset Inventory, Owners and Classification

| Asset | Owner | Classification | CIA importance |
|---|---|---|---|
| Customer KYC & profiles | Head of Customer Operations | Confidential | C: High, I: High, A: Medium |
| Card/bank payment data | Chief Technology Officer | Restricted (PCI DSS) | C: Critical, I: Critical, A: High |
| Transaction ledger & settlements | Head of Finance | Confidential | C: High, I: Critical, A: High |
| Mobile app & payment APIs | Product Engineering Lead | Internal / Public interface | C: Medium, I: High, A: Critical |
| Cloud servers & databases | Infrastructure Lead | Confidential | C: High, I: High, A: Critical |
| Employee/admin credentials | Chief Information Security Officer | Restricted | C: Critical, I: High, A: Medium |
| API keys & source code | Product Engineering Lead | Restricted | C: Critical, I: High, A: Medium |
| Support tickets & call recordings | Head of Customer Operations | Confidential | C: High, I: Medium, A: Low |

Ownership matters because the owner approves access, reviews classification, and accepts residual risk. Classification drives handling: Restricted data is encrypted, never emailed, and access-logged; Confidential data is access-controlled; Internal data stays inside company systems. Without this table, controls in later tasks would have nothing concrete to protect.


## 1.3 Threats Mapped to Assets (CIA Matrix)

| Threat | Main asset targeted | C | I | A | Example impact |
|---|---|---|---|---|---|
| Phishing / credential theft | Employee & customer accounts | ● |  |  | Account takeover, fraudulent payments |
| SQL injection / API abuse | Payment database, APIs | ● | ● |  | Data leak, altered balances |
| Ransomware | Servers, ledger backups | ● | ● | ● | Encryption of systems, service halt |
| DDoS attack | App & payment APIs |  |  | ● | Payments unavailable, merchant loss |
| Insider misuse | Ledger, settlements, KYC | ● | ● |  | Theft, privacy breach |
| Man-in-the-middle | App-to-server traffic | ● | ● |  | Intercepted or altered transactions |
| Lost/stolen device | Support/admin endpoints | ● |  |  | Cached data and session exposure |

The matrix shows why a single control cannot suffice: confidentiality threats need encryption and access control, integrity threats need signing, validation and reconciliation, and availability threats need redundancy and scrubbing. This is the analytical basis for defence in depth in Task 9.


## 1.4 Architecture Blueprint

The blueprint is a layered architecture. Edge layer: CDN/WAF and DDoS scrubbing in front of the app and APIs, TLS 1.3 everywhere. Application layer: API gateway with rate limiting and OAuth 2.0 tokens, input validation, secure coding and code review. Identity layer: central IAM, MFA for all staff and customers on sensitive actions, least-privilege roles, privileged-access management for admins. Data layer: encryption at rest (AES-256) and in transit, tokenisation of card data, database segmentation, immutable backups. Monitoring layer: SIEM with centralised logs, fraud rules on transactions, alerting and incident-response runbooks. Governance layer: policies, training, vendor reviews and quarterly access recertification.

| Layer | Key controls | Protects against |
|---|---|---|
| Edge | WAF, DDoS scrubbing, TLS 1.3 | DDoS, injection, interception |
| Application | API gateway, validation, rate limits | API abuse, injection, bots |
| Identity | IAM, MFA, least privilege, PAM | Phishing, account takeover, insider |
| Data | Encryption, tokenisation, backups | Breach impact, ransomware |
| Monitoring | SIEM, fraud rules, IR runbooks | Late detection, fraud |
| Governance | Policy, training, audits | Human error, drift, non-compliance |


## 1.5 Acceptance Criteria

- 100% of staff and admin accounts enrolled in MFA; zero shared admin accounts.
- Card data tokenised; no raw card numbers stored in application databases (PCI DSS scope verified by scan).
- Backup restore test succeeds quarterly within the recovery-time objective; results logged.
- Critical patches applied within 14 days; quarterly vulnerability scan with no critical findings open beyond SLA.
- Phishing simulation click rate below 5% after training; SIEM alerts triaged within one hour.

## Task 2 – Classify Security Attacks and Map to Security Goals (4 Marks)


## 2.1 Classification Method

Attacks are classified as passive (the attacker only observes; the system is not altered — eavesdropping, traffic analysis) or active (the attacker modifies, fabricates, interrupts or replays — masquerade, replay, modification, denial of service, following the X.800 categories). Each incident is then mapped to the security goal it violates: confidentiality, integrity, availability, authenticity or non-repudiation. Six NexaPay incidents are analysed below; values are illustrative.


## 2.2 Six Incidents Classified

| # | Incident | Passive / Active (X.800) | Goal violated | Justification |
|---|---|---|---|---|
| 1 | Attacker sniffs unencrypted support traffic and reads customer phone numbers | Passive – eavesdropping | Confidentiality | Data observed only; nothing altered, so detection is hard; fix is encryption |
| 2 | Phishing page steals a merchant's password; attacker logs in and changes settlement bank account | Active – masquerade + modification | Authenticity, Integrity | Impersonation plus unauthorised change of payout details |
| 3 | Captured valid payment request is resent to debit a customer twice | Active – replay | Integrity, Non-repudiation | A genuine message reused out of context; needs nonce/timestamp and idempotency keys |
| 4 | Botnet floods the payment API with 43,000 requests/second | Active – denial of service | Availability | Legitimate payments cannot be processed; no data read or changed |
| 5 | Attacker analyses encrypted traffic timing/volume to infer salary-day transaction peaks | Passive – traffic analysis | Confidentiality (metadata) | Content hidden but patterns leak business information |
| 6 | Disgruntled support agent exports KYC documents to personal email | Active – insider exfiltration (masquerade of authorised access) | Confidentiality | Authorised access abused; needs DLP, least privilege, monitoring |


## 2.3 Lookup Test – Applying the Classification to New Cases

A lookup test checks that the classification rules work on unseen cases. Case A: malware on a cashier PC silently records keystrokes and sends passwords out weekly. Observation plus exfiltration alters the system state (malware installed), so it is active (masquerade-enabling), violating confidentiality and authenticity. Case B: an attacker alters a merchant's displayed QR code so payments go to the attacker's account. This is active modification, violating integrity and authenticity. Case C: a competitor counts NexaPay's public API response times to estimate growth. Only public behaviour is observed, so it is passive traffic analysis with low confidentiality impact. The rule that decides each case is simple: did the attacker change, inject, replay or block anything? If yes, active; if they only watched, passive.


## 2.4 Ambiguous Case and Discussion

An ambiguous case is a credential-stuffing attack using passwords leaked from another website. The attacker does not modify NexaPay's systems and uses the normal login interface, which feels passive, but each login attempt is an active masquerade attempt against authenticity, and successful logins lead to active fraud. I classify it as active (masquerade) because the attacker interacts with and changes session state, even though the stolen data came from elsewhere. Similarly, ransomware begins with passive reconnaissance but is classified active overall because encryption destroys availability and integrity. Classification follows the harmful action, not the quiet preparation.


## 2.5 Countermeasure Summary and Conclusion

| Attack class | Primary countermeasures |
|---|---|
| Passive eavesdropping / traffic analysis | TLS everywhere, VPN for support, padding/rate shaping where needed |
| Masquerade / phishing | MFA, phishing-resistant keys, training, DMARC, anomaly detection |
| Replay | Nonces, timestamps, idempotency keys, signed requests |
| Modification | Digital signatures, integrity checks, reconciliation, change alerts |
| Denial of service | Scrubbing, rate limiting, autoscaling, anycast CDN |
| Insider exfiltration | Least privilege, DLP, access logging, joiner-mover-leaver process |

Task 1 established what NexaPay owns, who owns it, and the layered blueprint to protect it, with testable acceptance criteria. Task 2 showed that classifying attacks as passive or active and mapping them to security goals points directly to the right countermeasure family. Together they form the foundation for the policy comparison and password quantification in Tasks 3–4.


## 2.6 Attack Trees for the Two Highest-Risk Goals

An attack tree shows how an attacker reaches a goal through alternative paths, which helps choose controls that cut many paths at once. For the goal steal customer funds, paths include phishing a customer, credential stuffing, SIM-swap against SMS codes, exploiting an API authorisation flaw, and insider manipulation of settlements. MFA with phishing-resistant factors cuts the first three paths; API authorisation testing cuts the fourth; separation of duties cuts the fifth. For the goal stop the payment service, paths include volumetric DDoS, application-layer request floods, ransomware, and a failed deployment. Scrubbing, rate limiting, immutable backups and staged releases address each path respectively. The lesson is that controls should be chosen by how many attack paths they break, not by product category.

| Attacker goal | Paths | Controls that cut most paths |
|---|---|---|
| Steal customer funds | Phishing, credential stuffing, SIM swap, API flaw, insider | FIDO2 MFA, breached-password screening, API authz tests, separation of duties |
| Stop payment service | DDoS, request flood, ransomware, bad deployment | Scrubbing, rate limits, immutable backups, staged release + rollback |
| Steal KYC database | SQL injection, stolen admin credentials, insider export, backup theft | Parameterised queries, PAM + MFA, DLP, encrypted backups |


## 2.7 Security Services and Mechanisms (X.800)

X.800 defines security services — authentication, access control, data confidentiality, data integrity and non-repudiation — delivered by mechanisms such as encipherment, digital signatures, access-control lists, data-integrity checks, authentication exchange, traffic padding, routing control and notarisation. Mapping NexaPay's needs to services prevents gaps: customer login needs authentication and access control; card data needs confidentiality; the ledger needs integrity and non-repudiation; the API needs availability protection, which X.800 treats weakly and modern practice adds through scrubbing and redundancy. A service with no mechanism is an unmet requirement; a mechanism serving no service is wasted cost.


## 2.8 Prioritisation and Residual Risk

Not every threat can be reduced to zero. After the blueprint controls, residual risks remain: a determined insider with legitimate access, a zero-day in a third-party library, and social engineering of customers outside NexaPay's systems. These are handled by detection and response — SIEM alerting, fraud rules that freeze suspicious payouts, customer education, and an incident-response plan with rehearsed roles. Accepting residual risk consciously, with an owner and a review date, is different from ignoring it. Tasks 5–9 quantify the largest residual risks so management can decide how much more to spend.


## 2.9 Conclusion of Tasks 1–2

The enquiry produced an owned, classified asset inventory; the CIA matrix and attack classification showed which goals each threat endangers; the blueprint answered with layered controls and acceptance criteria; attack trees and the X.800 mapping checked for gaps. The foundation is complete and consistent, ready for policy models in Task 3.


## 2.10 Data Flow and Trust Boundaries

A data-flow view complements the asset inventory. Customer data enters through the mobile app and merchant APIs, crosses the edge (WAF/API gateway) into application services, and reaches the ledger and KYC stores in a segmented data zone. Support staff access a separate admin zone through PAM; nothing in the public zone can initiate a connection directly to the data zone. Each crossing is a trust boundary where authentication, authorisation, validation and logging are enforced. Drawing these boundaries during the enquiry prevents the classic error of a flat network in which one compromised web server reaches every database.

| Zone | Contents | Boundary controls |
|---|---|---|
| Public / edge | CDN, WAF, DDoS scrubbing | TLS, rate limiting, bot rules |
| Application | API gateway, payment services | OAuth tokens, input validation, authz checks |
| Data | Ledger, KYC, token vault | Encryption, DB firewall, no direct public access |
| Admin | Support tools, PAM jump host | MFA, session recording, least privilege |
| Monitoring | SIEM, log store | One-way log shipping, immutable storage |


## 2.11 Threat Modelling Method

Threats were enumerated with STRIDE — Spoofing, Tampering, Repudiation, Information disclosure, Denial of service and Elevation of privilege — applied to each data flow. Spoofing maps to masquerade and phishing; tampering to modification of amounts and settlement details; repudiation to disputed payments, answered by signed logs; information disclosure to eavesdropping and exfiltration; denial of service to API flooding; elevation of privilege to insider and API authorisation flaws. STRIDE guarantees the six incidents in Task 2 are not a random list but a systematic coverage of the ways NexaPay can be harmed, and it gives later tasks a shared vocabulary.


## 2.12 Compliance Mapping

The blueprint also maps to obligations: PCI DSS requires protecting stored card data (tokenisation), encrypting transmission (TLS), restricting access by need-to-know (RBAC), tracking access (logging) and testing security regularly (scans and penetration tests). Data-protection law requires lawful purpose, minimisation, breach notification and customer rights over personal data, which the classification and retention rules support. Designing to these mappings from Task 1 avoids expensive retrofitting when an audit arrives.


## 2.13 Risk Heat Summary

Combining likelihood and impact from the CIA matrix, the highest risks are phishing-led account takeover and API abuse (high likelihood, high impact), followed by ransomware and DDoS (medium likelihood, critical impact), then insider exfiltration and traffic analysis. This ordering justifies the spending sequence in later tasks: identity controls first, then application and availability engineering, then detection maturity.


## References

[1] W. Stallings, Cryptography and Network Security — X.800 attacks, services and mechanisms. [2] NIST Cybersecurity Framework 2.0. [3] PCI DSS v4.0 (card-data protection). NexaPay values are illustrative classroom assumptions.

