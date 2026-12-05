# SQL Security Investigation Report

**Analyst:** Brian Otieno  
**Tool:** MySQL  
**Scenario:** Investigating a potential security incident at a fictional company

---

## Background

The security team was notified of suspicious activity. Potential issues:
1. A possible security incident after business hours on 2022-05-08
2. Machines requiring security patch updates — specifically in certain departments

---

## Task 1: Retrieve All Failed Login Attempts After Business Hours

Business hours end at 18:00. I need all failed login attempts on 2022-05-08 after 18:00.

**Query:**
```sql
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00:00'
  AND success = 0
  AND login_date = '2022-05-08';
```

**Output (sample):**
```
+----------+------+------------+-----------+---------+-----------+---------+
| event_id | username | login_date | login_time | country | ip_address | success |
+----------+------+------------+-----------+---------+-----------+---------+
|    112   | jlansky | 2022-05-08 | 19:19 | MEXICO | 192.168.56.1 | 0 |
|    125   | dkot    | 2022-05-08 | 20:50 | USA    | 192.168.90.5 | 0 |
|    138   | bisles  | 2022-05-08 | 21:19 | USA    | 192.168.69.3 | 0 |
+----------+------+------------+-----------+---------+-----------+---------+
```

**Finding:** 3 failed logins after business hours on the date in question.

---

## Task 2: Retrieve All Login Attempts on Specific Dates

There was suspicious activity on 2022-05-08 AND 2022-05-09. Retrieve all attempts on either date.

**Query:**
```sql
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-08'
   OR login_date = '2022-05-09';
```

**Alternative using BETWEEN:**
```sql
SELECT *
FROM log_in_attempts
WHERE login_date BETWEEN '2022-05-08' AND '2022-05-09';
```

**Finding:** 75 total login attempts across both dates — 20 failed.

---

## Task 3: Retrieve Login Attempts Outside Mexico

The suspicious activity came from outside Mexico. I need to investigate logins
from countries other than Mexico.

**Query:**
```sql
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'MEX%';
```

> `LIKE 'MEX%'` matches both 'MEXICO' and 'MEX' as they appear in the data.

**Finding:** Returned logins from USA, CANADA, and other countries.
Unusual pattern: multiple failed attempts from the same Canadian IP within 2 minutes.

---

## Task 4: Retrieve Employees in Marketing Department — East Building

Need to identify Marketing employees in the East building for targeted patch rollout.

**Query:**
```sql
SELECT *
FROM employees
WHERE department = 'Marketing'
  AND office LIKE 'East%';
```

**Finding:** 7 employees in Marketing — East building offices (East-170, East-320, etc.)

---

## Task 5: Retrieve Employees in Finance or Sales

Finance and Sales departments need a different security patch.

**Query:**
```sql
SELECT *
FROM employees
WHERE department = 'Finance'
   OR department = 'Sales';
```

**Finding:** 71 employees across Finance and Sales require this patch.

---

## Task 6: Retrieve All Employees NOT in IT

A security update needs to be applied to all departments except IT.

**Query:**
```sql
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
```

**Finding:** 161 employees outside IT need the update.

---

## Task 7: Cross-Reference — Employees with Failed After-Hours Logins

Correlate employees with failed login attempts to identify insider threat candidates.

**Query:**
```sql
SELECT
    e.employee_id,
    e.username,
    e.department,
    e.office,
    COUNT(l.event_id) AS failed_attempts,
    MAX(l.login_time) AS last_failed
FROM employees e
JOIN log_in_attempts l
    ON e.username = l.username
WHERE l.success = 0
  AND l.login_time > '18:00:00'
GROUP BY e.employee_id, e.username, e.department, e.office
HAVING failed_attempts > 1
ORDER BY failed_attempts DESC;
```

**Finding:** 2 employees had multiple failed after-hours attempts — flagged for review.

---

## Summary of Findings

| Task | Scope | Key Finding |
|------|-------|-------------|
| 1 | After-hours failures 2022-05-08 | 3 failed attempts (19:00–21:19) |
| 2 | 2-day login activity | 75 logins, 20 failures |
| 3 | Non-Mexico logins | Unusual Canadian IP pattern detected |
| 4 | Marketing East | 7 employees require patch |
| 5 | Finance + Sales | 71 employees require patch |
| 6 | Non-IT | 161 employees require update |
| 7 | Cross-reference | 2 employees flagged for insider threat review |
