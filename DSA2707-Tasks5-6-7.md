# DSA2707 Information Security and Privacy — Slot D Tasks 5, 6 and 7

**Name:** A M RAKESH | **Register Number:** 192424393 | **Programme:** B.Tech AIDS (3rd Year) | **Date:** 29-12-2026
**Department of Artificial Intelligence and Data Science, SIMATS**
Case organisation: NexaPay (fictional fintech used for modelling). Numbers are expected values from stated assumptions, not real measurements.

## Task 5 — Model Phishing / Social-Engineering Campaign

Assumptions: 500 emails, 18% click, 30% of clickers submit credentials; email filter blocks 80%; MFA blocks 95% of takeovers.

| Stage / scenario | Calculation | Expected count |
|---|---|---|
| Clicked | 500 × 0.18 | 90 |
| Submitted (baseline takeovers) | 90 × 0.30 | 27 |
| Filter only | 500 × 0.20 × 0.18 × 0.30 | 5.4 |
| MFA only | 27 × 0.05 | 1.35 |
| Filter + MFA | 5.4 × 0.05 | 0.27 (99% reduction) |

Techniques: **Phishing** (bulk fake NexaPay login mail), **Spear phishing** (researched mail to finance lead naming a real settlement), **Pretexting** (fake IT-audit caller asking for a one-time code), **Baiting** (free bonus USB drives / fake QR), **Tailgating** (courier-uniform stranger following staff through badge door).

Awareness indicators/targets: simulation click rate < 5%, submission rate < 1%, reporting rate > 70%, time to first report < 15 min, repeat clickers < 2%, MFA coverage 100%.

## Task 6 — Build DoS / DDoS Impact Model

Capacity 10,000 req/s; normal 3,000 req/s; attack 20,000 bots × 2 = 40,000 req/s; total 43,000 req/s = **430% utilisation**; legitimate served = 10,000 × 3,000/43,000 ≈ **698 req/s** (76.7% lost).

Classes: volumetric (amplification floods link), protocol (SYN flood exhausts state), application-layer (expensive valid requests). DoS = single source (blockable); DDoS = distributed (needs upstream absorption).

SYN flood: 40 SYN/s, backlog 1,024, expiry 60 s → fills in 1,024/40 = **25.6 s**; steady demand 40 × 60 = **2,400** > 1,024. Fix: SYN cookies (stateless), shorter timeouts, SYN proxy.

Mitigations: scrubbing (90% scrubbed → 4,000 attack + 3,000 legit = 7,000 req/s = **70% utilisation**), CDN/anycast, rate limiting, blackholing (last resort — completes attacker's goal for that IP), autoscaling/graceful degradation.

Minimum scrubbing = (attack − 7,000)/attack:

| Bots | Attack req/s | Minimum scrubbing |
|---|---|---|
| 20,000 | 40,000 | 82.5% |
| 50,000 | 100,000 | 93% |
| 100,000 | 200,000 | 96.5% |
| 150,000 | 300,000 | 97.67% |
| 200,000 | 400,000 | 98.25% |

## Task 7 — Risk Frameworks + Qualitative Risk Register

Comparison: **NIST SP 800-30** (deep threat modelling, RMF support), **ISO/IEC 27005** (ISMS-aligned, auditable, best for ISO 27001 partner demands), **OCTAVE** (asset/workshop focused, business engagement). Recommendation: ISO 27005 governing cycle + NIST threat depth + OCTAVE asset workshops.

Assumed NexaPay assets: A1 Customer PII/KYC database, A2 Payment API/gateway, A3 Employee accounts/endpoints, A4 Cloud infrastructure/IAM, A5 Source code/CI-CD, A6 Office premises/network rooms.

Scoring: Risk = Likelihood × Impact (each 1–5). Thresholds: 1–4 Low, 5–9 Medium, 10–14 High, 15–25 Critical.

| ID/Asset | Threat → Vulnerability | L | I | Score |
|---|---|---|---|---|
| R1/A3 | Phishing → password reuse, MFA not universal | 4 | 5 | 20 Critical |
| R2/A1 | Attacker → unpatched DB/exposed backup | 3 | 5 | 15 Critical |
| R3/A2 | DDoS → single-region API | 4 | 4 | 16 Critical |
| R4/A4 | Leaked key → over-privileged IAM | 3 | 4 | 12 High |
| R5/A5 | Supply chain → unsigned builds | 2 | 5 | 10 High |
| R6/A3 | Ransomware → unpatched endpoints | 4 | 3 | 12 High |
| R7/A6 | Tailgating → weak badge discipline | 3 | 3 | 9 Medium |
| R8/A1 | Insider misuse → excess KYC access | 2 | 4 | 8 Medium |
| R9/A2 | Credential stuffing → no bot defence | 3 | 5 | 15 Critical |
| R10/A4 | Public cloud bucket → misconfiguration | 2 | 3 | 6 Medium |

Top-5 treatment: R1 Mitigate (universal MFA/filtering/training → residual 8), R3 Mitigate+Transfer (scrubbing/anycast + insurance/SLA → 6), R2 Mitigate (patching/encryption/tokenisation → 5), R9 Mitigate (bot defence/breached-password screening → 8), R4 Mitigate/Avoid (remove standing keys, least privilege → 4). R10 accept with automated monitoring; no Critical risk may be accepted.

Controls: Administrative (policy/training; audit review; IR plan), Technical (MFA/patching/WAF/SYN cookies; SIEM/EDR; isolate/revoke/restore), Physical (badges/mantraps; CCTV/alarms; escort/re-badge) — preventive/detective/corrective respectively.

## References
NIST SP 800-30 Rev.1; ISO/IEC 27005:2022; OCTAVE (CMU SEI); NIST SP 800-63B.
