# DSA2707 – Information Security and Privacy (Slot D)
## Session 1 – Discussion about Assignment 1

**Name:** A M RAKESH | **Register Number:** 192424393 | **Programme:** B.Tech AIDS (3rd Year), SIMATS | **Date:** 29-12-2026

**Session:** Session 1 – Discussion about Assignment 1 (NexaPay Framework)


## 1. Purpose of This Discussion

This document records the Session 1 discussion about Assignment 1 for DSA2707 Information Security and Privacy. The assignment asks us to design and develop an integrated security-principles and risk-management framework for a scenario organisation, referred to in the brief as NexaPay, a digital payments company. Rather than answering isolated definitions, the assignment is one connected case: the same organisation, the same assets and the same threats are carried through every task, so a decision made in Task 1 must still make sense in Task 9. This discussion note therefore sets out what the assignment is really testing, how the nine tasks fit together, and the approach I will follow so that the final submission is consistent, evidence-based and defensible in a viva.

The central idea discussed in class is that information security is not a product that can be bought once; it is a management discipline that protects assets according to their value and the risk they face. A payments company is an ideal scenario because it holds money movement, customer identity data and transaction records, it is attractive to attackers, and it operates under regulatory and customer-trust pressure. Every control we propose must therefore be justified by a threat to a named asset, not added because it sounds modern.


## 2. The NexaPay Scenario – What We Are Protecting

NexaPay is treated as a mid-size digital payments provider offering a mobile app, merchant payment services, APIs for partner businesses and a back-office operations team. Its critical assets include customer accounts and KYC identity documents, payment card and bank details, transaction ledgers, merchant settlement records, application source code and API keys, employee credentials, and the availability of the payment platform itself. If any of these fail, the impact is not only technical: customers lose money or privacy, merchants lose settlements, regulators impose penalties, and trust — the real product of a payments company — is damaged.

| Asset group | Example assets | Why it matters to NexaPay |
|---|---|---|
| Customer data | KYC documents, phone numbers, account profiles | Privacy breach, identity theft, regulatory penalty |
| Financial data | Card/bank details, transaction ledger, settlements | Direct fraud, financial loss, audit failure |
| Platform | Mobile app, payment APIs, databases, cloud servers | Downtime stops revenue and merchant business |
| People & access | Employee/admin credentials, support accounts | Insider misuse, account takeover |
| Reputation | Customer and merchant trust, brand | Long-term loss of users even after recovery |


## 3. How the Nine Tasks Fit Together

The assignment is deliberately sequenced like a real security programme. Tasks 1–2 establish the foundation: identify assets, owners and threats, and classify attacks against security goals. Tasks 3–4 move to policy and people: compare security policy models and quantify password-cracking risk so authentication policy is based on numbers, not opinion. Tasks 5–7, already submitted, quantify phishing and denial-of-service impact and build a risk register with a 5x5 matrix. Tasks 8–9, also submitted, convert risk into money using SLE, ALE and ROSI and design a layered control architecture with a 30-60-90 day roadmap. Seen this way, the assignment tests one skill repeatedly: traceability — every control traces back to a risk, every risk to a threat, and every threat to an asset.

| Stage | Tasks | Question it answers |
|---|---|---|
| Understand | 1–2 | What do we own, who owns it, and how can it be attacked? |
| Govern | 3–4 | What rules and authentication strength do we enforce? |
| Quantify | 5–7 | How big is the phishing/DoS risk in numbers? |
| Decide | 8–9 | Which controls are worth their cost, and in what order? |


## 4. Security Principles Guiding the Framework

Four principles from the course will be applied consistently. First, the CIA triad — confidentiality, integrity and availability — plus authenticity and non-repudiation, which matter greatly for payments because a transaction must be provably genuine and undeniable. Second, defence in depth: no single control is trusted alone, so phishing-resistant MFA sits behind email filtering, and network segmentation sits behind a firewall. Third, least privilege: every user, service and API key receives only the access its job requires, for only as long as it requires it. Fourth, risk-based prioritisation: controls are funded in order of expected loss reduction per rupee, which is exactly what the ROSI calculation in Task 8 measures.

- Confidentiality – only authorised parties can read customer and payment data (encryption, access control).
- Integrity – transaction amounts and ledgers cannot be altered undetected (hashing, digital signatures, reconciliation).
- Availability – the payment service stays up under load and attack (redundancy, DDoS scrubbing, backups).
- Authenticity & non-repudiation – both parties can prove who authorised a payment (MFA, signed logs, audit trails).

## 5. Discussion Points Raised in Session 1

Three discussion points shaped my approach. First, asset ownership: an asset without a named owner is never patched, reviewed or retired, so Task 1 assigns an owner and a classification to every asset. Second, threat realism: the most likely attacks on NexaPay are not exotic zero-days but phishing, credential stuffing, API abuse and insider error, so the framework weights these heavily. Third, measurable acceptance criteria: a framework is only finished when we can test it, so each task ends with checks — for example, MFA coverage of 100% of admin accounts, restore-from-backup tested quarterly, and phishing click rate measured after training.

We also discussed the difference between a security enquiry (asking the right questions before designing anything: what data, where stored, who accesses it, what laws apply) and jumping straight to tools. Buying a firewall before knowing which assets face the internet is how organisations waste money and still get breached. The enquiry in Task 1 is therefore the foundation of the whole assignment.


## 6. My Approach and Expected Outcome

My approach is to keep one consistent NexaPay model across all tasks: the same asset names, the same illustrative values, and numbers that carry forward — for example, the phishing funnel and DDoS figures from Tasks 5–6 feed the ALE and ROSI figures in Task 8. All scenario numbers are labelled illustrative where they are assumed, calculations show their formulae, and limitations are stated honestly. The expected outcome is a framework a real payments company could adopt in phases: govern first, protect identities, segment and monitor the platform, and continuously measure whether risk is actually falling.


## 7. Conclusion

Session 1 clarified that Assignment 1 is a single integrated design exercise, not nine separate essays. Success means a coherent chain from assets and threats, through policy and quantified risk, to cost-justified layered controls with acceptance tests. This discussion note is the map; Tasks 1–9 are the territory, and they will be completed and submitted in that order with PDFs uploaded to the DSA2707 GitHub repository.


## 8. Stakeholders and Their Security Expectations

A framework succeeds only if it satisfies every stakeholder, and their expectations differ. Customers expect their money and identity data to be safe and payments to work instantly; they will not tolerate security steps that make every small payment painful, so controls must be risk-based — step-up authentication for unusual transactions, not friction everywhere. Merchants expect reliable settlement and clear dispute evidence. Regulators and auditors expect demonstrable compliance: PCI DSS for card data, data-protection law for personal data, and audit logs that prove who did what. Employees expect clear rules and tools that let them do their jobs without workarounds, because a policy that blocks normal work will be bypassed. Management expects risk reduced in proportion to cost, which is why later tasks express controls in rupees of expected loss avoided.

| Stakeholder | Main expectation | Framework response |
|---|---|---|
| Customers | Safe money, privacy, fast payments | MFA on sensitive actions, fraud monitoring, encryption |
| Merchants | Reliable settlement, dispute proof | Signed logs, reconciliation, availability engineering |
| Regulators | Compliance and auditability | PCI DSS scope control, audit trails, access reviews |
| Employees | Clear rules, usable tools | Training, SSO/MFA, least-privilege roles |
| Management | Risk reduction worth its cost | ALE/ROSI prioritisation, phased roadmap |


## 9. Risks of a Poorly Designed Framework

The discussion also covered failure modes. A framework copied from a template without the enquiry stage protects the wrong assets. Controls bought without owners decay: firewall rules nobody reviews, alerts nobody triages, backups nobody restores. Security treated as only an IT problem fails because phishing and insider error are people problems. Finally, a framework with no acceptance criteria cannot be improved, because nobody can tell whether risk fell. Each of these failure modes is designed out of the NexaPay framework by ownership, measurement and phased implementation.


## 10. Discussion Summary

In summary, Session 1 established the scenario, the integrated nature of the nine tasks, the guiding principles, and the stakeholder expectations. The framework will be judged by traceability and measurability, not by the number of tools named. With that map fixed, Task 1 begins the enquiry and blueprint, and each later task builds on it without contradiction.


## References

[1] W. Stallings, Cryptography and Network Security — security services, mechanisms and attacks. [2] NIST Cybersecurity Framework 2.0 — Govern, Identify, Protect, Detect, Respond, Recover. [3] ISO/IEC 27001:2022 — information security management systems. NexaPay is a classroom scenario; all values are illustrative and no real company data was used.

