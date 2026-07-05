# SOC 2 Type II Readiness Gap Analysis
## LastPass — Post-Breach Assessment
### Analyst: Ashwatha Narayan | May 2026

---

## Executive Summary

LastPass held SOC 2 Type II certification at the time of the 2022 breach.
This gap analysis evaluates compliance posture against AICPA Trust Services
Criteria following incidents affecting 30 million customers globally,
resulting in £1.2M ICO fine and $24.5M class action settlement.

**The core finding: Compliance does not equal security.**

---

## Breach Overview

- **Incident 1 (Aug 8–12):** Developer laptop compromised — 14 source code repos exfiltrated, EDR tampered silently
- **Incident 2 (Aug 12 – Oct 26):** DevOps personal PC compromised via Plex CVE-2020-5741 (unpatched 2+ years) — keylogger captured master password — AWS S3 vault backups exfiltrated
- **Attack window:** 79 days undetected
- **Alert delay:** 18 days due to misconfigured GoTo/LastPass transition email list

---

## SOC 2 TSC Assessment

| Criteria | Score | Rating | Key Finding |
|---|---|---|---|
| CC1 Control Environment | 1.5/5 | High | No board security governance |
| CC2 Communication | 1.0/5 | Critical | 18-day alert routing failure |
| CC3 Risk Assessment | 1.0/5 | Critical | Personal device risk never assessed |
| CC6 Access Controls | 1.0/5 | Critical | Cleartext creds in code, no PAM |
| CC7 System Operations | 0.5/5 | Critical | EDR tampered, GuardDuty alerts missed |
| CC8 Change Management | 2.0/5 | High | GoTo/LastPass transition not reviewed |
| CC9 Risk Mitigation | 1.0/5 | Critical | AWS keys not rotated after Incident 1 |
| A1 Availability | 2.0/5 | High | No tested BCP |
| C1 Confidentiality | 1.0/5 | Critical | Vault backups exfiltrated |
| PI1 Processing Integrity | 2.0/5 | High | Fragmented monitoring during transition |
| **OVERALL** | **1.3/5** | **Critical** | |

---

## Critical Control Failures

### CC6.1 — Credentials in Source Code
14 exfiltrated repositories contained cleartext embedded credentials.
Pre-commit secrets scanning (GitLeaks, truffleHog) would have prevented this entirely.

### CC6.8 — EDR Tampered Without Alert
Developer laptop EDR was silently disabled by attacker. An EDR that can be
tampered with without alerting is not a functioning control per CC6.8.

### CC7.1 — Unpatched CVE
CVE-2020-5741 (Plex Media Server) remained unpatched on a DevOps engineer's
personal device for over 2 years despite accessing production encryption keys.

### CC7.2 — Alert Routing Failure
AWS GuardDuty detected S3 exfiltration on Oct 15 and 22. SOC not notified
until Nov 2 — 18 days later. Root cause: outdated GoTo email distribution
list never updated during organizational transition.

### CC9.1 — Keys Not Rotated
After Incident 1, AWS access keys were not rotated despite known compromise risk.
Attacker reused same keys in Incident 2 to access customer vault backups.

---

## Top 5 Remediation Priorities

1. **MDM on all devices accessing production** — CC6.8 — 30 days — $100K
2. **Automated AWS key rotation (90-day cycle)** — CC6.1 — 30 days — $20K
3. **Pre-commit secrets scanning in CI/CD** — CC6.1 — 14 days — $15K
4. **Alert routing quarterly validation** — CC7.2 — 7 days — $5K
5. **PAM for privileged production access** — CC6.3 — 60 days — $150K

---

*Ashwatha Narayan | AICPA SOC 2 TSC | May 2026*
*Based on ICO MPN, LastPass disclosures, Mandiant findings*
