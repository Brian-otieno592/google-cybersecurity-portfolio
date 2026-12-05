# Network Incident Report

**Date:** 2024  
**Analyst:** Brian Otieno  
**Incident Type:** Brute Force / Website Compromise  
**Affected System:** yummyrecipesforme.com (fictional)

---

## Executive Summary

A former employee used a brute-force attack to gain access to the web host admin panel
using the default admin password. The attacker embedded malicious JavaScript in the
website's source code, which prompted visitors to download and run a file that
redirected their browsers to a fake version of the site (greatrecipesforme.com)
serving malware.

---

## Timeline

| Time | Event |
|------|-------|
| 14:18 | Multiple failed login attempts to admin panel from external IP |
| 14:23 | Successful login to admin panel (brute force succeeded) |
| 14:25 | Website source code modified — malicious JS injected |
| 14:30 | Visitors prompted to download "browser update" file |
| 14:32 | Downloaded file executes; browser redirected to greatrecipesforme.com |
| 15:45 | Several customer complaints received about browser behavior |
| 16:00 | IT team notified; website taken offline for investigation |

---

## Technical Analysis

### Attack Vector
- **Initial access:** Brute force against admin panel (default password used)
- **Impact:** Code injection modifying website source
- **Delivery:** Drive-by download prompted to all site visitors
- **C2/Redirect:** DNS redirect to attacker-controlled domain

### DNS Analysis
Packet capture showed DNS queries for `greatrecipesforme.com` originating from
customer machines after visiting the compromised site. The attacker registered
a lookalike domain and pointed it to a server serving malware.

```
14:32:11  192.168.x.x  → DNS query:   greatrecipesforme.com (A record)
14:32:11  DNS server   → DNS response: greatrecipesforme.com → 203.0.113.42
14:32:12  192.168.x.x  → HTTP GET http://greatrecipesforme.com/update.exe
```

### HTTP Analysis
- Initial legitimate request to `yummyrecipesforme.com`
- JavaScript prompt embedded in page response: "Your browser is out of date — click here to update"
- Download of `browser_update.exe` from the malicious domain
- Followed by DNS resolution and HTTP requests to `greatrecipesforme.com`

### Protocol Layers Involved
| Layer | Protocol | Observation |
|-------|---------|-------------|
| L7 Application | HTTP, DNS | Malicious redirect and download |
| L4 Transport | TCP (HTTP), UDP (DNS) | Standard — attacker used normal protocols |
| L3 Network | IP | Traffic to external attacker-controlled IP |
| L2 Data Link | Ethernet | Normal — no L2 anomalies |

---

## Root Causes

1. **Default admin password** — admin panel used default credentials; no password policy
2. **No MFA** on admin panel
3. **No IDS/WAF** to detect brute-force login attempts or code injection
4. **No rate limiting** on login form

---

## Recommendations

| Priority | Recommendation |
|----------|---------------|
| Critical | Change all admin credentials immediately; enforce strong password policy |
| Critical | Enable MFA on all admin and management interfaces |
| Critical | Restore website from last known-good backup |
| High | Deploy WAF to detect and block injection attacks |
| High | Implement account lockout (5 failures → 15-min lockout) |
| High | Monitor DNS for lookalike domains (typosquatting detection) |
| Medium | File integrity monitoring on web server files |
| Medium | Regular security scanning of website code |

---

## Lessons Learned

This attack was entirely preventable. Default credentials combined with no MFA
and no login rate limiting made the admin panel trivially accessible.
The attacker used normal web protocols (HTTP, DNS) which would not be blocked
by a basic firewall — an IDS or WAF tuned for brute-force patterns was essential.
