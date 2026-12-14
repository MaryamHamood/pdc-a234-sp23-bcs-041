"""Runs every Part-I configuration 5 times and prints median timings."""
import csv, os, statistics, subprocess, sys
from collections import defaultdict

py = sys.executable
if os.path.exists("results.csv"):
    os.remove("results.csv")
for _ in range(5):
    subprocess.run([py, "pipeline/baseline.py"], check=True)
    for n in (1, 2, 4, 8):
        subprocess.run([py, "pipeline/data_parallel.py", str(n)], check=True)
        subprocess.run([py, "pipeline/threaded.py", str(n)], check=True)
    subprocess.run([py, "pipeline/pipeline.py"], check=True)

runs = defaultdict(list)
for r in csv.DictReader(open("results.csv")):
    runs[(r["mode"], int(r["workers"]))].append(float(r["elapsed_seconds"]))
base = statistics.median(runs[("baseline", 1)])
print(f"\n{'mode':<15}{'N':>3}{'median_s':>10}{'speedup':>9}{'lines/s':>12}")
for (mode, n), t in sorted(runs.items()):
    m = statistics.median(t)
    print(f"{mode:<15}{n:>3}{m:>10.3f}{base / m:>9.2f}{500000 / m:>12,.0f}")
