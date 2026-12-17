#!/usr/bin/env python3
"""Generate a synthetic campus_events CSV (default 20000 rows).
Usage: python3 scripts/gen_big_csv.py [rows] > data/campus_events_big.csv
"""
import sys
import random
from datetime import datetime, timedelta

rows = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
random.seed(42)  # reproducible
types = ["check-in", "check-in", "check-in", "open-course", "library-entry"]
depts = ["Computer Science", "Mathematics", "Physics"]
start = datetime(2026, 11, 10, 7, 30, 0)

print("event_id,student_id,event_type,department,event_time")
for i in range(1, rows + 1):
    t = start + timedelta(seconds=random.randint(0, 3 * 3600))
    print(f"{i},S{random.randint(100, 999)},{random.choice(types)},"
          f"{random.choice(depts)},{t.strftime('%Y-%m-%dT%H:%M:%SZ')}")
