# Protocol Analysis Notes

**Scenario:** yummyrecipesforme.com network traffic capture  
**Tool:** tcpdump / Wireshark

---

## DNS Traffic Analysis

```
# Normal DNS lookup (expected)
14:30:01.123456 IP 192.168.1.50 > 8.8.8.8: 42345+ A? yummyrecipesforme.com (43)
14:30:01.234567 IP 8.8.8.8 > 192.168.1.50: 42345 1/0/0 A 203.0.113.100 (59)

# Suspicious DNS lookup (attacker domain)
14:32:11.000001 IP 192.168.1.50 > 8.8.8.8: 42987+ A? greatrecipesforme.com (43)
14:32:11.111234 IP 8.8.8.8 > 192.168.1.50: 42987 1/0/0 A 203.0.113.42 (59)
```

**Observations:**
- DNS lookup for `greatrecipesforme.com` only appeared after visiting the legitimate site
- The lookalike domain resolves to a different IP from the legitimate site
- TTL on the malicious domain record was very short (60 seconds) — typical of fast-flux

---

## HTTP Traffic Analysis

```
# Download of malicious file
14:32:12 GET /browser_update.exe HTTP/1.1
Host: greatrecipesforme.com
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...

14:32:13 HTTP/1.1 200 OK
Content-Type: application/octet-stream
Content-Length: 1234567
```

**Red flags:**
- Executable file (.exe) downloaded via HTTP (not HTTPS)
- Prompted by JavaScript on a food recipes website (unusual)
- File size ~1.2 MB — consistent with a dropper/loader

---

## Wireshark Filters Used

```wireshark
# Show all DNS traffic
dns

# Find the malicious domain
dns.qry.name contains "greatrecipesforme"

# Show all HTTP traffic
http

# Show file downloads
http.request.uri contains ".exe"

# Follow a specific TCP stream: right-click any packet → Follow → TCP Stream
```

---

## tcpdump Commands Used

```bash
# Capture to file
tcpdump -i eth0 -w capture.pcap

# Read and filter for DNS only
tcpdump -r capture.pcap -n port 53

# Read and filter for HTTP
tcpdump -r capture.pcap -n 'port 80 or port 8080' -A | head -100

# Show connections to external IPs only
tcpdump -r capture.pcap -n 'not net 192.168.0.0/16'
```

---

## OSI Layer Mapping of the Attack

```
L7 Application  ─── HTTP (drive-by download), DNS (lookalike domain)
                     Malicious JS in HTML response
L6 Presentation ─── No TLS (HTTP not HTTPS) — traffic readable in plaintext
L5 Session      ─── TCP sessions to attacker server
L4 Transport    ─── TCP (HTTP download), UDP (DNS queries)
L3 Network      ─── Attacker IP: 203.0.113.42 (not in RFC 1918)
L2 Data Link    ─── Standard Ethernet — no anomalies at this layer
L1 Physical     ─── Standard — no physical tampering
```
