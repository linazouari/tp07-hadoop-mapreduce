# TP07 — Practical Data Processing with Apache Hadoop MapReduce

Module: Big Data Analytics — Master 2 IA & Data Science — University of Eloued (2026/2027)
Author: Lina Zouari Ahmed

## 1. Environment (fill from your own terminal output)
| Item | Value |
|---|---|
| OS | Windows + WSL2 / Ubuntu `<TODO: lsb_release -d>` |
| Hadoop version | `<TODO: hadoop version>` |
| Java version | `<TODO: java -version>` |
| Python version | `<TODO: python3 --version>` |
| Mode | pseudo-distributed `<TODO: confirm>` |
| Streaming JAR | `<TODO: path returned by find>` |

## 2. Assumptions
- All data is synthetic. Timestamps are UTC; "late" means strictly after 08:15:00 UTC.
- Only Python standard-library modules are used.
- The NameNode is never formatted on an existing environment.

## 3. Structure
```
data/        wordcount.txt, campus_events.csv (campus_events_big.csv is generated, not uploaded)
src/         wc_mapper.py wc_reducer.py campus_mapper.py campus_reducer.py
             eventtype_mapper.py late_mapper.py identity_reducer.py
scripts/     local_test.sh (local simulation), gen_big_csv.py (Experiment D)
output/      local copies of results
screenshots/ evidence
report.md    answers + results table
```

## 4. Commands
```bash
export STREAMING_JAR=<TODO exact path>
# Task 1
hdfs dfs -mkdir -p /user/$USER/tp07/input /user/$USER/tp07/reference
hdfs dfs -put -f data/wordcount.txt data/campus_events.csv /user/$USER/tp07/input/
# Task 2
hadoop jar "$STREAMING_JAR" -files src/wc_mapper.py,src/wc_reducer.py \
  -mapper "python3 wc_mapper.py" -reducer "python3 wc_reducer.py" \
  -input /user/$USER/tp07/input/wordcount.txt -output /user/$USER/tp07/wordcount-output
# Task 3A
hadoop jar "$STREAMING_JAR" -files src/campus_mapper.py,src/campus_reducer.py \
  -mapper "python3 campus_mapper.py" -reducer "python3 campus_reducer.py" \
  -input /user/$USER/tp07/input/campus_events.csv -output /user/$USER/tp07/department-counts
# Task 3B
hadoop jar "$STREAMING_JAR" -files src/eventtype_mapper.py,src/campus_reducer.py \
  -mapper "python3 eventtype_mapper.py" -reducer "python3 campus_reducer.py" \
  -input /user/$USER/tp07/input/campus_events.csv -output /user/$USER/tp07/event-type-counts
# Task 3C
hadoop jar "$STREAMING_JAR" -files src/late_mapper.py,src/identity_reducer.py \
  -mapper "python3 late_mapper.py" -reducer "python3 identity_reducer.py" \
  -input /user/$USER/tp07/input/campus_events.csv -output /user/$USER/tp07/late-checkins
# Task 4 — A (2 reducers), B (combiner), C (map-only), D (scale): see report.md
```

## 5. Results
`<TODO: paste your real outputs>`

## 6. Notes
The TP text lists Mathematics = 2 and `in` = 1, but the provided data gives Mathematics = 3
(rows 2, 6, 12) and `in` = 2 (lines 2 and 3). The totals 3+3+3 = 9 match the check-in = 9 of Objective B.
