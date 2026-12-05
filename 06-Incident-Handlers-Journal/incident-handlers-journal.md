# Incident Handler's Journal

**Analyst:** Brian Otieno  
**Period:** 2024  
**Format:** Each entry follows NIST SP 800-61 documentation standards

---

## Journal Entry 1

**Date:** 2024-03-15  
**Entry Number:** 1  
**Incident Type:** Ransomware  

### Description

A small healthcare clinic's systems were locked by ransomware.
Employees discovered they could not access files when arriving at work.
A ransom note was displayed on all screens.

### Who, What, When, Where, Why

| Element | Details |
|---------|---------|
| **Who** | Unknown threat actor; ransomware group suspected |
| **What** | Ransomware encrypted all accessible files; ransom note demanded $15,000 in Bitcoin |
| **When** | Encrypted sometime between 22:00 (Friday) and 08:00 (Monday) |
| **Where** | All Windows workstations and the shared file server |
| **Why** | Financial gain; clinic is a soft target — small IT team, no EDR |

### Tools Used

| Tool | Purpose |
|------|---------|
| Wireshark | Analysing pcap from firewall to identify C2 traffic |
| VirusTotal | Submitting ransomware binary hash for identification |
| CISA KEV | Checking if the exploited CVE was on the known-exploited list |

### Notes

- Clinic did NOT pay the ransom; restored from last clean backup (Friday 18:00)
- Data loss: approximately 14 hours of records
- Backups were on a separate network segment — this is what saved them
- Entry point: phishing email with malicious .docm attachment opened Friday afternoon

---

## Journal Entry 2

**Date:** 2024-03-15  
**Entry Number:** 2  
**Incident Type:** Ransomware — Continued Investigation

### 5W Continuation

Reviewing the email logs and endpoint telemetry:

```
Timeline reconstruction:
  Friday 16:42 — Phishing email received by admin@clinic.org
  Friday 16:49 — Email opened; .docm attachment executed
  Friday 16:50 — Macro downloaded payload from hxxp://185.234.218[.]5/update.exe
  Friday 16:51 — Payload executed; established persistence (scheduled task)
  Friday 22:00 — Ransomware detonated (delayed execution)
  Monday 08:00 — Discovered by staff
```

### Indicators of Compromise (IoCs)

| Type | Value | Confidence |
|------|-------|-----------|
| Email sender | invoices@clinic-partner[.]com (lookalike) | High |
| Attachment | Invoice_March2024.docm | High |
| Payload hash (SHA-256) | 3a4b...f8c2 | High |
| C2 IP | 185.234.218[.]5 | High |
| Persistence | Scheduled task "WindowsUpdate" (non-standard) | High |

### MITRE ATT&CK Mapping

| Tactic | Technique | ID |
|--------|----------|-----|
| Initial Access | Phishing — Spearphishing Attachment | T1566.001 |
| Execution | User Execution — Malicious File | T1204.002 |
| Persistence | Scheduled Task | T1053.005 |
| C2 | Application Layer Protocol — Web Protocols | T1071.001 |
| Impact | Data Encrypted for Impact | T1486 |

---

## Journal Entry 3

**Date:** 2024-03-18  
**Entry Number:** 3  
**Incident Type:** Ransomware — Containment and Eradication

### Actions Taken

**Containment (short-term):**
- Isolated all affected workstations from network within 2 hours of discovery
- Blocked C2 IP (185.234.218[.]5) at perimeter firewall
- Revoked admin account credentials used for the scheduled task

**Eradication:**
- Wiped and reimaged all affected workstations from clean image
- Removed malicious scheduled task from all machines
- Rotated all credentials (AD domain-wide password reset)

**Recovery:**
- Restored from Friday 18:00 backup — 14 hours of data lost
- Verified backup integrity with SHA-256 hashes before restoration
- Systems back online by Tuesday 14:00 (approximately 54 hours downtime)

### Lessons Learned

1. **Email filtering** — a basic SPF/DKIM check would have flagged the lookalike domain
2. **Macro policies** — Office macros should be disabled by Group Policy for clinical staff
3. **EDR** — no endpoint detection tool was deployed; would have caught the payload execution
4. **Network segmentation** — backup server isolation saved the incident from being catastrophic
5. **Response time** — Friday-to-Monday gap means no one was watching; need weekend on-call

---

## Journal Entry 4

**Date:** 2024-04-02  
**Entry Number:** 4  
**Incident Type:** Unauthorised Access / Data Exposure

### Description

A web application log review revealed that an internal user accessed customer records
outside their job scope — specifically, records belonging to customers in a different
region than the user's assignment.

### 5W Summary

| Element | Details |
|---------|---------|
| **Who** | Internal employee — customer service representative |
| **What** | Accessed ~400 customer records outside their assigned region |
| **When** | Between 2024-03-25 and 2024-04-01 |
| **Where** | Customer database — web application front end |
| **Why** | Unknown — under HR/Legal investigation |

### Evidence Collected

```sql
-- Query used to identify scope of access
SELECT username, record_id, customer_region, access_time
FROM access_log
WHERE username = 'cs_user_42'
  AND customer_region != 'East-Africa'
ORDER BY access_time;

-- Result: 412 records accessed outside assigned region over 7 days
```

### Notes

- No data was exported or downloaded (confirmed by DLP system)
- Access was through legitimate credentials — no technical exploit involved
- Policy violation rather than external attack
- HR notified; account suspended pending investigation
- Access controls review: web application does not enforce region-based access — gap identified

---

## Journal Entry 5

**Date:** 2024-04-02  
**Entry Number:** 5  
**Incident Type:** Unauthorised Access — Post-Incident Reflection

### Lessons Learned

This incident exposed a **business logic vulnerability**: the application authenticated
the user correctly but did not enforce the data-access scope that the business policy
required. Technical authentication ≠ authorisation at the right granularity.

**Recommended controls:**
1. Implement row-level security in the database — users only receive rows in their region
2. Add DLP alerting for bulk record access (> 50 records in 10 minutes)
3. Regular access log reviews (automated anomaly detection, not just manual)
4. Update security training — employees should understand the scope of their data access

### Overall Reflections on This Journal

Maintaining structured journal entries during an incident forces discipline:
it makes you document *why* you made each decision, not just what you did.
That discipline is what separates a professional incident response from ad hoc firefighting.
The key insight from both incidents in this journal: **prevention is orders of magnitude
cheaper than recovery** — both in time and in trust.
