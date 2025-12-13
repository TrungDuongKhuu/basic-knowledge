#!/usr/bin/env python3
import sys

total = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split("\t")
    if len(parts) != 2:
        continue
    try:
        total += int(parts[1])
    except ValueError:
        continue

print(f"Total ASEAN Deaths\t{total}")




