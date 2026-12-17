#!/usr/bin/env bash
# Simulates Hadoop locally: cat | mapper | sort | reducer
# Run from the tp07-hadoop-mapreduce folder.
set -e
echo "== WordCount =="
cat data/wordcount.txt | python3 src/wc_mapper.py | sort | python3 src/wc_reducer.py
echo; echo "== Check-ins by department =="
cat data/campus_events.csv | python3 src/campus_mapper.py | sort | python3 src/campus_reducer.py
echo; echo "== Events by type =="
cat data/campus_events.csv | python3 src/eventtype_mapper.py | sort | python3 src/campus_reducer.py
echo; echo "== Late check-ins (> 08:15:00 UTC) =="
cat data/campus_events.csv | python3 src/late_mapper.py | sort | python3 src/identity_reducer.py
