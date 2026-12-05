# Security Audit: Scope, Goals, and Risk Assessment

**Organisation:** Botium Toys (fictional scenario)  
**Audit Type:** Internal  
**Date:** 2024  
**Auditor:** Brian Otieno

---

## Scope

This audit covers Botium Toys' entire security programme, including:
- On-premises infrastructure supporting the company's main office
- Employee equipment (workstations, laptops, remote access devices)
- Internal network, internet access, and vendor management system
- E-commerce website maintained by an external partner

**Out of scope:** Third-party vendor environments, physical stores outside HQ

---

## Goals

1. Assess existing assets and identify controls in place
2. Identify compliance gaps against PCI-DSS, GDPR, and SOC 2
3. Complete a controls and compliance checklist
4. Provide recommendations to improve security posture

---

## Current Risk Assessment

**Risk Score:** 8 / 10 (High)

**Risk Description:**
Inadequate controls and compliance management. Botium Toys does not currently have
sufficient controls to protect business-critical assets, and there is a risk of fines
from regulatory bodies if the gaps are not addressed.

**Key Risk Factors:**
- All employees have access to internally stored data, including cardholder data
- No encryption for customer credit card information
- No IDS in place
- No disaster recovery plan or business continuity plan
- Password policy is minimal — not enforcing complexity requirements
- No centralised password management system
- No legacy system maintenance or end-of-life procedures
- Physical security in the main office is adequate (locks, CCTV)
- Fire detection systems are in place
