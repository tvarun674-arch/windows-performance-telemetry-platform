import argparse
import csv
import json
import math
import time
import psutil


def counters():
    disk = psutil.disk_io_counters()
    return time.monotonic(), psutil.cpu_stats().ctx_switches, (
        disk.read_bytes + disk.write_bytes if disk else None)


def capture(count, interval):
    if count < 1 or interval <= 0:
        raise ValueError('Positive interval and count required')
    start, switches, disk = counters()
    for _ in range(count):
        cpu = psutil.cpu_percent(interval)
        now, total, current = counters()
        dt = now - start
        rate = None
        if None not in (current, disk):
            rate = round(max(0, current-disk)/dt/1048576, 3)
        yield dict(epoch=time.time(), cpu=cpu, memory=psutil.virtual_memory().percent,
                   disk_mib_s=rate, switches_s=round(max(0, total-switches)/dt))
        start, switches, disk = now, total, current


def summary(rows):
    result = {}
    for metric in ('cpu', 'memory', 'disk_mib_s', 'switches_s'):
        values = sorted(r[metric] for r in rows if r[metric] is not None)
        if values:
            result[metric] = dict(p95=values[math.ceil(.95*len(values))-1], peak=values[-1])
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--count', type=int, default=60)
    parser.add_argument('--interval', type=float, default=1)
    args = parser.parse_args()
    rows = []
    with open('trace.csv', 'w', newline='') as f:
        for row in capture(args.count, args.interval):
            if not rows:
                writer = csv.DictWriter(f, fieldnames=row.keys())
                writer.writeheader()
            writer.writerow(row)
            f.flush()
            rows.append(row)
    print(json.dumps(summary(rows), indent=2))
