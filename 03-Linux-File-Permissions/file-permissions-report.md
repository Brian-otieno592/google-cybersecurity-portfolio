# File Permissions in Linux — Portfolio Report

**Analyst:** Brian Otieno  
**Environment:** Ubuntu Linux  
**Scenario:** Reviewing and correcting file permissions for a research team directory structure

---

## Scenario Description

The research team at a fictional organisation uses a shared directory at `/home/researcher2/projects`.
I was asked to review the existing permissions and ensure they align with the principle of
least privilege — no user or group should have more access than their role requires.

---

## Step 1: Check Existing Permissions

```bash
researcher2@ubuntu:~$ ls -la /home/researcher2/projects
```

**Output:**

```
total 32
drwxr-xr-- 3 researcher2 research_team 4096 May  5 17:38 .
drwxr-xr-x 3 researcher2 research_team 4096 May  5 17:38 ..
-rw-rw-rw- 1 researcher2 research_team 1212 May  5 17:38 project_k.md
-rw-r-xr-- 1 researcher2 research_team  643 May  5 17:38 project_m.md
-rw-rw-r-- 1 researcher2 research_team  277 May  5 17:38 project_r.md
drwxr-x--x 2 researcher2 research_team 4096 May  5 17:38 drafts/
-rwx--x--x 1 researcher2 research_team  128 May  5 17:38 .project_x.md
```

---

## Step 2: Interpret the Permission Strings

The 10-character permission string breaks down as:

```
-rw-rw-rw-
│└──┘└──┘└─┘
│ user group other
└─ file type (- = regular file, d = directory)
```

| File | Permissions | Issue |
|------|------------|-------|
| `project_k.md` | -rw-rw-rw- | **World-writable** — anyone on the system can modify |
| `project_m.md` | -rw-r-xr-- | **Other has execute** on a data file — not needed |
| `project_r.md` | -rw-rw-r-- | Group write OK; other read-only is acceptable |
| `drafts/` | drwxr-x--x | **Other has execute on dir** — allows traversal; should not |
| `.project_x.md` | -rwx--x--x | **Hidden file with execute bit** for all — suspicious |

---

## Step 3: Apply Corrections

### Fix `project_k.md` — remove world write
```bash
researcher2@ubuntu:~/projects$ chmod o-w project_k.md
```
Before: `-rw-rw-rw-`  
After:  `-rw-rw-r--`

### Fix `project_m.md` — remove execute for group and other (data file, not script)
```bash
researcher2@ubuntu:~/projects$ chmod g-x,o-x project_m.md
```
Before: `-rw-r-xr--`  
After:  `-rw-r--r--`

### Fix `drafts/` directory — remove other execute (no need to traverse)
```bash
researcher2@ubuntu:~/projects$ chmod o-x drafts/
```
Before: `drwxr-x--x`  
After:  `drwxr-x---`

### Fix `.project_x.md` — hidden file should not have execute; restrict to owner only
```bash
researcher2@ubuntu:~/projects$ chmod u-x,g-rwx,o-rwx .project_x.md
```
Before: `-rwx--x--x`  
After:  `-rw-------`

---

## Step 4: Verify Final State

```bash
researcher2@ubuntu:~/projects$ ls -la
```

```
total 32
drwxr-xr-- 3 researcher2 research_team 4096 May  5 17:45 .
drwxr-xr-x 3 researcher2 research_team 4096 May  5 17:38 ..
-rw-rw-r-- 1 researcher2 research_team 1212 May  5 17:45 project_k.md
-rw-r--r-- 1 researcher2 research_team  643 May  5 17:45 project_m.md
-rw-rw-r-- 1 researcher2 research_team  277 May  5 17:38 project_r.md
drwxr-x--- 2 researcher2 research_team 4096 May  5 17:45 drafts/
-rw------- 1 researcher2 research_team  128 May  5 17:45 .project_x.md
```

---

## Summary of Changes

| File | Before | After | Reason |
|------|--------|-------|--------|
| `project_k.md` | -rw-rw-rw- | -rw-rw-r-- | Removed world-write |
| `project_m.md` | -rw-r-xr-- | -rw-r--r-- | Removed execute from non-script |
| `drafts/` | drwxr-x--x | drwxr-x--- | Removed other traverse |
| `.project_x.md` | -rwx--x--x | -rw------- | Restricted hidden file to owner-only |

---

## Principle Applied

**Least Privilege:** Every user and group was given the minimum permissions needed
to perform their role. World-writable files were eliminated entirely.
Execute bits were removed from files that are not programs.
The hidden file was locked down to prevent unauthorised access or execution.
