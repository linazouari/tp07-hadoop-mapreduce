# TP07 Report — Hadoop MapReduce
Lina Zouari Ahmed — Big Data Analytics, Master 2 IA & Data Science

## Results table (fill with YOUR measured values)
| Run | Input size | Mappers | Reducers | Runtime | Observations |
|---|---|---|---|---|---|
| WordCount | `<TODO>` | `<TODO>` | 1 (default) | `<TODO>` | `<TODO>` |
| Dept counts (default) | `<TODO>` | `<TODO>` | `<TODO>` | `<TODO>` | `<TODO>` |
| Dept counts, 2 reducers | `<TODO>` | `<TODO>` | 2 | `<TODO>` | `<TODO>` |
| Dept counts + combiner | `<TODO>` | `<TODO>` | `<TODO>` | `<TODO>` | map output vs reduce input records: `<TODO>` |
| Late check-ins, map-only | `<TODO>` | `<TODO>` | 0 | `<TODO>` | `<TODO>` |
| Dept counts, 20k rows | `<TODO>` | `<TODO>` | `<TODO>` | `<TODO>` | `<TODO>` |

Verified expected outputs on the provided data: Computer Science 3, Mathematics 3, Physics 3 (total 9); check-in 9, open-course 2, library-entry 1; 4 late check-ins (S204 ×3, S411).
Note: the TP statement says Mathematics = 2 — the data contains 3 Mathematics check-ins (rows 2, 6, 12).

## Answers
**1. HDFS / YARN / MapReduce.** HDFS stores data (NameNode = metadata, DataNodes = blocks). YARN schedules/allocates cluster resources (ResourceManager, NodeManagers, containers). MapReduce is the programming model/engine that executes the computation as map and reduce tasks inside YARN containers.

**2. Data flow.** File in HDFS → InputFormat creates input splits → RecordReader turns each split into records → map tasks emit intermediate key-value pairs → (optional combiner) → partitioner assigns keys to reducers → shuffle and sort → reduce tasks aggregate → output written as part files in the HDFS output directory.

**3. Streaming mapper input / WordCount pairs.** The Streaming mapper reads text lines from stdin (TextInputFormat's byte-offset key is not passed to the script by default; it only sees the line text). WordCount emits `(word, 1)` as `word<TAB>1`.

**4. Shuffle and Sort.** Map outputs are partitioned, transferred to reducers, merged and sorted by key so that each reducer receives each key with all its values grouped. All values of a key must reach the same reducer, otherwise partial aggregates would be split across reducers and the result would be wrong.

**5. Partitioner.** It decides which reducer receives each key (default: hash of key modulo number of reducers). If a custom partitioner sent one key to several reducers, that key's values would be split, giving partial/duplicated results.

**6. Combiner.** It aggregates locally on the map side, so fewer records cross the network. It is safe when the operation is associative and commutative (sum, count, max) and its output has the same format as the map output. Hadoop may run it zero, one or many times, so correctness must not depend on it; averages need (sum, count) pairs.

**7. One reducer vs two vs map-only.** `<TODO: base on your observations — number of part files (part-r-00000, part-r-00001, part-m-00000), identical totals, runtime on small data dominated by startup overhead>`

**8. Existing output directory.** Hadoop refuses it to avoid silently overwriting or mixing results of previous jobs and to keep the output commit safe/atomic.

**9. Splits vs mappers.** One map task is created per input split (not per block by definition; usually split size ≈ block size). A large file yields several splits; several small files yield at least one mapper each. So it is not always one mapper per file: a big file gets many, and a tiny file gets one.

**10. TP06 (Spark Structured Streaming) vs TP07 (MapReduce).**
| Aspect | Spark Structured Streaming | Hadoop MapReduce |
|---|---|---|
| Model | continuous micro-batch/stream | batch job |
| Input | Kafka | files in HDFS |
| Latency | seconds / near-real-time | minutes+ (job startup, disk I/O) |
| State | managed state + checkpointing | stateless tasks; recovery by task re-execution |
| Use case | live alerts, monitoring | large historical/offline analysis |

**11. Choice.** (a) Continuous campus alerts → Spark Structured Streaming with Kafka (low latency, windows, state). (b) Nightly analysis of a very large historical dataset → batch processing over HDFS (MapReduce, or Spark batch); latency is not critical and throughput/fault tolerance matter.

**12. Two problems encountered.** `<TODO: write 2 REAL problems, the evidence (error message / log / counter) and the fix>`

## Experiment notes (fill from your runs)
- A: `<TODO>`
- B: `<TODO: map output records vs reduce input records, without/with combiner>`
- C: `<TODO: why map-only writes part-m-* directly and does no reducer-side grouping>`
- D: `<TODO: input size, map tasks, reduce tasks, elapsed time; no performance claim from a single run>`
