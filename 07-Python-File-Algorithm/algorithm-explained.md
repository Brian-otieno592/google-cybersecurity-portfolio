# Algorithm Explanation — IP Allow-List Updater

**Author:** Brian Otieno

---

## What the Algorithm Does

The organisation maintains a text file (`allow_list.txt`) containing the IP addresses
that are allowed to access a restricted subnetwork containing sensitive patient data.

A separate `remove_list` is maintained by the security team. When employees leave,
change roles, or when access needs to be revoked for any reason, their IP addresses
are added to the `remove_list`.

This algorithm:
1. Reads the allow-list file
2. Converts the contents to a Python list
3. Removes any IP addresses that appear in the remove-list
4. Writes the updated list back to the file

---

## Step-by-Step Walkthrough

### Step 1: Define the import file name and remove list

```python
import_file = "allow_list.txt"
remove_list = ["192.168.97.226", "192.168.158.170", "192.168.201.40", "192.168.58.57"]
```

The `import_file` variable stores the name of the file to update.
The `remove_list` holds the IP addresses to remove.

---

### Step 2: Open the file and read its contents

```python
with open(import_file, "r") as file:
    ip_addresses = file.read()
```

The `with` keyword ensures the file is closed automatically after reading,
even if an error occurs. The `.read()` method returns the file contents as a string.

---

### Step 3: Convert the string to a list

```python
ip_addresses = ip_addresses.split()
```

`.split()` without arguments splits on any whitespace (spaces, newlines).
This turns `"192.168.1.1\n192.168.1.2\n"` into `["192.168.1.1", "192.168.1.2"]`.
A list allows us to use the `.remove()` method.

---

### Step 4: Iterate through the remove list and remove matching IPs

```python
for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)
```

The `if element in ip_addresses` guard prevents a ValueError if an IP in the
remove_list doesn't appear in the allow-list (defensive programming).

---

### Step 5: Convert the list back to a string

```python
ip_addresses = "\n".join(ip_addresses)
```

`.join()` takes a list and joins the elements with the specified separator.
`"\n"` puts each IP address on its own line — matching the original file format.

---

### Step 6: Write the updated list back to the file

```python
with open(import_file, "w") as file:
    file.write(ip_addresses)
```

Opening with `"w"` mode overwrites the file content completely.
The `with` statement closes the file cleanly after writing.

---

## Why Each Design Choice Matters

| Choice | Why |
|--------|-----|
| `with open(...)` | Ensures file is always closed — prevents file handle leaks |
| `.split()` | Handles both space and newline separators — more robust |
| `if element in ip_addresses` guard | Prevents crashing if remove_list has an IP not in the file |
| `.join()` to write back | Preserves the original one-IP-per-line format |
| Opening with `"w"` | Overwrites cleanly — no risk of duplicate entries |
