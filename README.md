# LastPass — SOC 2 Readiness Gap Assessment

A SOC 2 Type II readiness assessment of LastPass following the 2022 dual security incidents — one of the most damaging SaaS breaches in history.

> **The core paradox:** LastPass held SOC 2 Type II certification at the time of the breach. This assessment answers: how does a certified company suffer a breach of this magnitude? The answer is why compliance does not equal security.

> **Disclaimer:** Based entirely on publicly available information: the [ICO Monetary Penalty Notice (Nov 2025)](https://ico.org.uk/action-weve-taken/enforcement/2025/11/lastpass-uk-ltd/), LastPass incident disclosures, Mandiant forensic findings, and verified press reports. No proprietary information was used.

![Dashboard preview](docs/dashboard_preview.png)

---

## Why this case

- **79-day undetected attack window** across the two incidents
- **18-day alert delay** caused by a misconfigured email distribution list
- **SOC 2 certified at time of breach** — the central lesson of the assessment
- **£1.2M ICO fine (Nov 2025)** — [UK GDPR Art. 5(1)(f) and 32(1)(f) infringements affecting ~1.6M UK customers](https://ico.org.uk/action-weve-taken/enforcement/2025/11/lastpass-uk-ltd/)
- **$24.5M class action settlement (Dec 2025)**
- **CVE-2020-5741 unpatched for 2+ years** on the engineer's personal device used to access production keys

## Assessment scope

| Document | Framework | Key finding |
|---|---|---|
| [Executive summary](docs/executive_summary.md) | SOC 2 TSC | Overall maturity 1.3/5 — Critical |
| [SOC 2 gap analysis](docs/soc2_gap_analysis.md) | AICPA TSC | CC7 scored 0.5/5 — worst performing |
| [Risk register](data/soc2_risk_register.csv) | NIST SP 800-30 | 15 risks — 9 Critical, 6 High |
| [Remediation roadmap](docs/remediation_roadmap.md) | SOC 2 TSC + MITRE ATT&CK | $3M–$5M, 12-month plan |

---

## Critical findings

**1. Personal device access to production keys.** A senior DevOps engineer — one of only four with vault decryption access — used an unmanaged personal computer running a Plex instance vulnerable to CVE-2020-5741 (unpatched 2+ years) to access production encryption keys. No MDM, no patch policy, no personal-device controls.

**2. AWS keys not rotated after Incident 1.** Despite knowing credentials may have been compromised, LastPass did not rotate AWS access keys. The attacker reused them in Incident 2 to access S3 backup buckets containing customer vault data.

**3. 18-day alert routing failure.** AWS GuardDuty detected unauthorized S3 access on October 15 and 22; the SOC did not receive the alerts until November 2. Root cause: an outdated GoTo/LastPass transition email distribution list that was never reviewed.

**4. Cleartext credentials in source code.** Exfiltrated repositories contained embedded cleartext credentials — a CC6.1 violation preventable with basic pre-commit secrets scanning.

**5. EDR tampered without alert.** The EDR on the developer's laptop was silently tampered with and never alerted. A security control that can be disabled without triggering an alert is not a functioning control.

## SOC 2 maturity scores

| Trust Services Criteria | Score | Rating |
|---|---|---|
| CC1 Control Environment | 1.5/5 | High |
| CC2 Communication | 1.0/5 | Critical |
| CC3 Risk Assessment | 1.0/5 | Critical |
| CC6 Access Controls | 1.0/5 | Critical |
| CC7 System Operations | 0.5/5 | Critical |
| CC8 Change Management | 2.0/5 | High |
| CC9 Risk Mitigation | 1.0/5 | Critical |
| A1 Availability | 2.0/5 | High |
| C1 Confidentiality | 1.0/5 | Critical |
| PI1 Processing Integrity | 2.0/5 | High |
| **Overall** | **1.3/5** | **Critical** |

Scoring methodology follows NIST SP 800-30 Rev 1 semi-quantitative scoring; each rating is traceable to a documented finding in the gap analysis.

---

## Repository structure

```
lastpass-soc2-assessment/
├── data/
│   └── soc2_risk_register.csv      # 15-risk register with TSC mapping
├── docs/
│   ├── executive_summary.md        # Board-level executive summary
│   ├── soc2_gap_analysis.md        # Full SOC 2 TSC gap analysis
│   └── remediation_roadmap.md      # 12-month POA&M with MITRE mapping
└── dashboard/
    └── app.py                      # Interactive Streamlit dashboard
```

Run the dashboard: `pip install streamlit plotly pandas && streamlit run dashboard/app.py`

## Key insight — compliance does not equal security

SOC 2 Type II requires an auditor to test controls over a period of time — but auditors test what they can see. They cannot test for controls that degrade after the audit period, organizational transitions that create monitoring gaps, or personal devices that were never in scope. SOC 2 is the floor. Continuous control monitoring, validated alert routing, and zero-tolerance secrets management are what actually prevent breaches.

## Frameworks applied

AICPA SOC 2 Trust Services Criteria (all five categories) · NIST SP 800-30 Rev 1 · MITRE ATT&CK Enterprise v14 · UK GDPR Article 32 (ICO regulatory context)

## Related projects

- [Lurie Children's Hospital GRC Assessment](https://github.com/Ashwatha4502/lurie-grc-assessment) — HIPAA + NIST CSF 2.0
- [Rhysida IR Investigation](https://github.com/Ashwatha4502/rhysida-ir-investigation) — incident response
- [A-ACAF](https://github.com/Ashwatha4502/a-acaf-agent-assurance) — AI agent control assurance

---

**Ashwatha Narayan Raman** · MS Cybersecurity, Northeastern University
[LinkedIn](https://linkedin.com/in/ashwathanarayan) · raman.as@northeastern.edu

*Sources: [ICO MPN, 20 Nov 2025](https://ico.org.uk/action-weve-taken/enforcement/2025/11/lastpass-uk-ltd/) · LastPass incident disclosures · Mandiant forensic findings · verified press reports*
