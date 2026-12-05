# Controls and Compliance Checklist

**Organisation:** Botium Toys  
**Framework:** NIST CSF + PCI-DSS + GDPR + SOC 2  
**Date:** 2024

---

## Part 1: Controls Assessment

For each control, mark whether it is currently in place (Yes / No) and assign a priority
for implementation if not in place.

### Administrative Controls

| Control | In Place | Priority if Missing | Notes |
|---------|:--------:|--------------------:|-------|
| Least privilege | ❌ | **Critical** | All employees can access all data |
| Separation of duties | ❌ | High | No role-based access control implemented |
| Security policies documented | ✅ | — | Minimal; needs updating |
| Security awareness training | ❌ | High | No formal training programme |
| Password policy (complexity) | ❌ | High | Minimum 8 chars only; no complexity requirement |
| Background checks (new hires) | ✅ | — | Conducted for all employees |

### Technical Controls

| Control | In Place | Priority if Missing | Notes |
|---------|:--------:|--------------------:|-------|
| Firewall | ✅ | — | Rules review overdue |
| Intrusion Detection System (IDS) | ❌ | **Critical** | No detection capability |
| Encryption (data at rest) | ❌ | **Critical** | Customer PII and payment data unencrypted |
| Encryption (data in transit) | ✅ | — | HTTPS on e-commerce site |
| Antivirus / EDR | ✅ | — | Installed, signatures outdated |
| Backups | ❌ | **Critical** | No regular backup process |
| Password management system | ❌ | High | No centralised management |
| Legacy system patching | ❌ | High | No formal patch schedule |
| CCTV / Physical monitoring | ✅ | — | Operational |
| Access controls (physical locks) | ✅ | — | Server room locked |
| Fire detection | ✅ | — | Sprinklers and alarms in place |

### Operational Controls

| Control | In Place | Priority if Missing | Notes |
|---------|:--------:|--------------------:|-------|
| Disaster recovery plan | ❌ | **Critical** | No DRP in place |
| Incident response plan | ❌ | **Critical** | No IRP documented |
| Change management process | ❌ | Medium | Ad hoc changes with no review |
| Vendor management programme | ❌ | Medium | No formal third-party assessment |

---

## Part 2: Compliance Checklist

### PCI-DSS (Payment Card Industry Data Security Standard)
Applies because Botium Toys accepts, processes, and stores payment card data.

| Requirement | Compliant | Gap |
|-------------|:---------:|-----|
| Authorised users only access cardholder data | ❌ | All employees have access |
| Cardholder data stored securely | ❌ | No encryption at rest |
| Encryption implemented for card data transmission | ✅ | HTTPS in place |
| Password management policies in place | ❌ | Minimal policy, no enforcement |
| Antivirus installed and maintained | ⚠️ | Installed; signatures outdated |

**PCI-DSS Verdict:** Non-compliant — high risk of fines and payment card breach

### GDPR (General Data Protection Regulation)
Applies because Botium Toys serves EU customers.

| Requirement | Compliant | Gap |
|-------------|:---------:|-----|
| EU customers' data privacy protected | ❌ | No encryption; excessive access |
| Breach notification plan (72-hour rule) | ❌ | No IRP means no notification plan |
| Data classified and inventoried | ❌ | No data classification programme |
| Privacy policies enforced | ⚠️ | Privacy policy exists; enforcement weak |

**GDPR Verdict:** Non-compliant — exposure to significant fines

### SOC 2 (Trust Services Criteria)
Relevant for internal controls over financial reporting and operations.

| Criteria | Compliant | Gap |
|----------|:---------:|-----|
| Security — access controls | ❌ | No least privilege; no IDS |
| Availability — uptime and recovery | ❌ | No DRP or backups |
| Confidentiality — data protection | ❌ | No encryption |
| Integrity — data accuracy | ⚠️ | No change management process |

---

## Recommendations (Priority Order)

### Critical (address within 30 days)
1. **Implement least privilege access** — restrict data access to those with business need
2. **Encrypt cardholder and customer PII data** — AES-256 at rest minimum
3. **Deploy IDS** — Suricata or Snort for network detection; EDR for endpoints
4. **Create and test a Disaster Recovery Plan** — including off-site backups
5. **Document and test an Incident Response Plan** — assign roles, define escalation

### High (address within 90 days)
6. **Enforce password policy** — 12+ chars, complexity, MFA for privileged accounts
7. **Deploy password manager** — eliminate shared/reused passwords
8. **Schedule legacy system patching** — monthly minimum; track EOL dates
9. **Launch security awareness training** — mandatory annual, quarterly phishing sims

### Medium (address within 180 days)
10. **Formalise vendor management** — third-party risk assessments before engagement
11. **Implement change management** — approval workflow for all infrastructure changes
12. **Conduct full data classification exercise** — inventory, classify, apply controls
