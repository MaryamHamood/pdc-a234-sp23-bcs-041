# pdc-a234-sp23-bcs-041
CSC334 Parallel and Distributed Computing - Maryam Hamood (SP23-BCS-041)

Run every command from the repository root (Python 3.10+). Use Linux or WSL for the .sh scripts.

    python gen_log.py SP23-BCS-041 log.txt
    python gen_image.py SP23-BCS-041 image.raw

| Part | Command | Produces |
|---|---|---|
| I | `python run_part1.py` | results.csv, summary*.json, pipeline_trace.csv, timing table |
| II | `python election/test_failover.py` | election_log.txt, election_log_before_kill.txt |
| III | `bash gpu/run_kaggle.sh` (Kaggle, GPU T4) | kernel_metrics_*.json, diagnostics |
| IV | `bash cloud_edge/run_cloud_edge.sh user@VM_IP key.pem` | edge, transfer and cloud timings |
| V | `pip install pyspark` then `bash mapreduce/run_spark.sh 120` (Java 17+) | mapreduce_metrics*.json, UIs on :8080 and :4040 |

For Part II by hand, start `python election/node.py --id K` for K = 0..4 in five terminals.
