# SOC 2 Remediation Roadmap & POA&M
## LastPass — Post-Breach Control Remediation Plan
### Analyst: Ashwatha Narayan | May 2026

---

## Overview

This POA&M outlines a prioritized 12-month remediation roadmap addressing
critical SOC 2 Trust Services Criteria gaps identified following the 2022
dual security incidents. Recommendations are mapped to specific TSC criteria
and MITRE ATT&CK techniques observed in the breach.

**Total Estimated Investment: $3M–$5M**
**Target: SOC 2 Type II Re-certification within 12 months**

---

## Phase 1 — Immediate Response (Days 1–30)
*Close the gaps that directly caused the breach*

| ID | Action | TSC | MITRE | Cost | Priority |
|---|---|---|---|---|---|
| P1-01 | Enforce MDM on all devices accessing production | CC6.8 | T1200 | $100K | Critical |
| P1-02 | Rotate all AWS keys and credentials immediately | CC6.1 | T1552 | $20K | Critical |
| P1-03 | Audit and fix all alert routing configurations | CC7.2 | T1562 | $5K | Critical |
| P1-04 | Deploy pre-commit secrets scanning in CI/CD | CC6.1 | T1552.001 | $15K | Critical |
| P1-05 | Revoke all personal/business vault password sharing | CC6.1 | T1078 | $5K | Critical |
| P1-06 | Patch all known CVEs on devices accessing production | CC7.1 | T1068 | $30K | Critical |

**Phase 1 Total: ~$175K**

---

## Phase 2 — Short-term Hardening (Days 31–90)
*Build detection and access control capabilities*

| ID | Action | TSC | MITRE | Cost | Priority |
|---|---|---|---|---|---|
| P2-01 | Deploy PAM for all privileged access to production keys | CC6.3 | T1078.003 | $150K | Critical |
| P2-02 | Implement CSPM (Prisma Cloud or Wiz) | CC6.6 | T1526 | $200K/yr | High |
| P2-03 | Deploy unified SIEM with validated alert routing | CC7.2 | T1562.001 | $300K/yr | Critical |
| P2-04 | Implement anomaly detection on backup access | CC7.5 | T1530 | $100K | Critical |
| P2-05 | Encrypt all customer metadata fields | C1.2 | T1005 | $150K | High |
| P2-06 | Deploy tamper-proof EDR on all endpoints | CC6.8 | T1562.001 | $120K | Critical |
| P2-07 | Implement third-party software policy | CC9.2 | T1195 | $20K | High |

**Phase 2 Total: ~$840K**

---

## Phase 3 — Strategic Improvements (Days 91–180)
*Build sustainable security program*

| ID | Action | TSC | MITRE | Cost | Priority |
|---|---|---|---|---|---|
| P3-01 | Implement zero-trust architecture | CC6.6 | T1021 | $500K | High |
| P3-02 | Deploy UEBA for insider threat detection | CC7.5 | T1078 | $200K | High |
| P3-03 | Establish formal security review for org transitions | CC3.4 | T1199 | $50K | High |
| P3-04 | Implement automated compliance monitoring | CC4.1 | — | $150K | High |
| P3-05 | Deploy secrets management vault (HashiCorp Vault) | CC6.1 | T1552 | $100K | Critical |
| P3-06 | Conduct red team exercise | CC7.4 | — | $200K | High |

**Phase 3 Total: ~$1.2M**

---

## Phase 4 — Maturity & Re-certification (Days 181–365)
*Achieve SOC 2 Type II re-certification*

| ID | Action | TSC | Cost | Priority |
|---|---|---|---|---|
| P4-01 | Engage SOC 2 auditor for readiness assessment | All | $75K | High |
| P4-02 | Conduct internal SOC 2 audit across all TSC | All | $100K | High |
| P4-03 | Board-level security governance program | CC1.1 | $50K | High |
| P4-04 | Annual security awareness training program | CC1.4 | $30K | High |
| P4-05 | Achieve SOC 2 Type II re-certification | All | $150K | Critical |
| P4-06 | Publish transparency report on remediation | CC2.3 | $20K | Medium |

**Phase 4 Total: ~$425K**

---

## Risk Reduction Timeline

| Timeframe | Current Risk | Target Risk | Key Milestone |
|---|---|---|---|
| Day 30 | Critical | High | MDM + key rotation + secrets scanning |
| Day 90 | High | High | PAM + SIEM + CSPM operational |
| Day 180 | High | Moderate | Zero-trust + UEBA deployed |
| Day 365 | Moderate | Low | SOC 2 Type II re-certified |

---

## KPIs & Success Metrics

| Metric | Current | 90-Day Target | 12-Month Target |
|---|---|---|---|
| Devices with MDM | ~0% | 100% | 100% |
| Key rotation cycle | Never | 90 days | Automated |
| Alert routing validated | No | Yes | Quarterly |
| CVE patch time (critical) | 2+ years | 14 days | 7 days |
| Privileged sessions recorded | 0% | 100% | 100% |
| Cleartext secrets in code | Present | Zero | Zero |
| SOC 2 certification | Lapsed | In progress | Achieved |

---

## MITRE ATT&CK Techniques Addressed

| Technique | ID | Control Remediation |
|---|---|---|
| Valid Accounts | T1078 | PAM + MFA + no password reuse |
| Credentials in Files | T1552.001 | Secrets scanning + HashiCorp Vault |
| Exploitation for Privilege Escalation | T1068 | Patch management — 7-day SLA |
| Impair Defenses | T1562.001 | Tamper-proof EDR + MDM |
| Data from Cloud Storage | T1530 | Anomaly detection on backup access |
| Cloud Service Discovery | T1526 | CSPM continuous monitoring |
| Remote Services | T1021 | Zero-trust network access |

---

*Remediation Roadmap by Ashwatha Narayan*
*Frameworks: AICPA SOC 2 TSC | MITRE ATT&CK Enterprise v14*
*May 2026*
