# WinPulse

Collect CPU and RAM percentages, disk throughput and context switches per second. The sampler writes trace.csv and reports nearest-rank P95 and peak values. Missing disk counters are left blank. Use --count 300 --interval 1 for a five-minute session. Compare traces under repeatable loads. Host-wide counters cannot attribute stalls to individual processes.

## Run locally

Use Python 3.12 in a virtual environment. Run from the repository root.

```powershell
python -m pip install -r requirements.txt
python -m unittest -v
python pulse.py --count 5 --interval 0.1
```

The Windows workflow runs on pushes, pull requests and manual dispatch. Check the Actions log for results.
