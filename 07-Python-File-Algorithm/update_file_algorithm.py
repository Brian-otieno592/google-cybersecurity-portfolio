#!/usr/bin/env python3
"""
update_file_algorithm.py — IP Allow-List Updater
Portfolio Item 7: Python Algorithm for File Updates
Google Cybersecurity Certificate — Course 7

Scenario:
  A restricted subnetwork contains sensitive patient records.
  An 'allow_list.txt' file controls which IP addresses may access it.
  When employees leave or change roles, their IPs go into 'remove_list'.
  This script removes those IPs from the allow-list and updates the file.

Usage:
  python3 update_file_algorithm.py
  python3 update_file_algorithm.py --file allow_list.txt --remove 192.168.1.5 192.168.1.6
"""

import argparse
import os
import sys
from datetime import datetime


def read_allow_list(filepath: str) -> list:
    """Read the allow-list file and return a list of IP addresses."""
    if not os.path.exists(filepath):
        print(f"[ERROR] File not found: {filepath}")
        sys.exit(1)

    with open(filepath, "r") as file:
        ip_addresses = file.read()

    # Convert string to list (split on whitespace/newlines)
    ip_addresses = ip_addresses.split()
    return ip_addresses


def remove_ips(ip_addresses: list, remove_list: list) -> tuple:
    """
    Remove IPs in remove_list from ip_addresses.
    Returns (updated_list, actually_removed).
    """
    actually_removed = []

    for element in remove_list:
        if element in ip_addresses:
            ip_addresses.remove(element)
            actually_removed.append(element)
        else:
            print(f"  [SKIP] {element} not found in allow-list")

    return ip_addresses, actually_removed


def write_allow_list(filepath: str, ip_addresses: list) -> None:
    """Write the updated list back to the file (one IP per line)."""
    # Join list back to string with newline separator
    ip_addresses_string = "\n".join(ip_addresses)

    with open(filepath, "w") as file:
        file.write(ip_addresses_string)


def main():
    parser = argparse.ArgumentParser(
        description="Remove IPs from an allow-list file"
    )
    parser.add_argument(
        "--file", default="allow_list.txt",
        help="Path to the allow-list file (default: allow_list.txt)"
    )
    parser.add_argument(
        "--remove", nargs="+",
        help="IP addresses to remove (space-separated)"
    )
    args = parser.parse_args()

    # Default remove list (from the scenario)
    remove_list = args.remove or [
        "192.168.97.226",
        "192.168.158.170",
        "192.168.201.40",
        "192.168.58.57",
    ]

    import_file = args.file

    print(f"[*] Reading allow-list: {import_file}")
    ip_addresses = read_allow_list(import_file)
    print(f"[*] IPs in allow-list before update: {len(ip_addresses)}")

    print(f"[*] Removing {len(remove_list)} IP(s)...")
    ip_addresses, removed = remove_ips(ip_addresses, remove_list)

    write_allow_list(import_file, ip_addresses)

    print(f"\n[+] Update complete.")
    print(f"    Removed : {len(removed)} IP(s) — {removed if removed else 'none'}")
    print(f"    Remaining in allow-list: {len(ip_addresses)}")
    print(f"    File updated: {import_file}")


if __name__ == "__main__":
    main()
