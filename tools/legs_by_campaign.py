#!/usr/bin/env python3
"""Round-trip legs of the relayed rounds, with campaign-level bootstrap intervals.

Reads the rounds.csv that tools/analyze_conditions.py writes and splits each relayed round into
three legs, as tools/analyze_runs.py does:
  vehicle<->B  = vehicle RTT - turnaround of B   (BLE between the vehicle and Relay B, round trip)
  tunnel       = turnaround of B - turnaround of A  (ESP-NOW round trip + forwarding in both relays)
  A<->key      = turnaround of A                 (BLE between Relay A and the key, including the HMAC)
Each leg is a difference of intervals measured locally on one board, so no common clock is needed.

The unit is the campaign: the script takes the median of each leg per campaign, then reports the
median of the campaign medians with a 95 % cluster bootstrap interval (2000 resamples, seed 20261119),
the same settings as tools/paper_stats.py. A campaign is a run of consecutive rows of one condition
whose round counter restarts at 1. Medians of the legs do not add up to the median of the total.

Usage (from the repo root):
  python -I tools/analyze_conditions.py --out OUT
  python -I tools/legs_by_campaign.py OUT/rounds.csv
"""

import argparse
import csv
import random
import statistics

SEED = 20261119
RESAMPLES = 2000

GROUPS = {
    "2.24 m, all M-19": ["unicast A-B 2 M-19 (car-key 2.24)", "unicast A-B 2 held-out (car-key 2.24)",
                         "unicast A-B 2 replication (car-key 2.24)"],
    "0.99 m, M-19": ["unicast A-B 0.75 M-19 (car-key 0.99)"],
    "0.52 m, M-19": ["unicast A-B 0.52 M-19 (car-key 0.52)"],
}
DIRECT = {"2.24 m, all M-19": ["baseline 2.24 M-19", "baseline 2.24 held-out", "baseline 2.24 replication"]}
LEGS = [("rtt_us", "total"), ("vehicle_b_us", "vehicle<->B"), ("tunnel_us", "tunnel"), ("turn_a_us", "A<->key")]


def campaigns(rows):
    out, index = {}, {}
    for r in rows:
        c = r["condition"]
        if r["round"] == "1" or c not in index:
            index[c] = index.get(c, -1) + 1
        out.setdefault((c, index[c]), []).append(r)
    return out


def median_ms(rounds, key):
    vals = [float(r[key]) / 1000 for r in rounds if r["result"] == "OK" and r.get(key)]
    return statistics.median(vals) if vals else None


def bootstrap(vals):
    rnd = random.Random(SEED)
    meds = sorted(statistics.median([rnd.choice(vals) for _ in vals]) for _ in range(RESAMPLES))
    return meds[int(0.025 * RESAMPLES)], meds[int(0.975 * RESAMPLES) - 1]


def report(name, camps, legs):
    print(f"## {name} ({len(camps)} campaigns)")
    print("| Leg | median of campaign medians (ms) | 95 % CI | sd between campaigns |")
    print("|---|---|---|---|")
    for key, label in legs:
        meds = [m for m in (median_ms(c, key) for c in camps) if m is not None]
        lo, hi = bootstrap(meds)
        sd = statistics.stdev(meds) if len(meds) > 1 else 0.0
        print(f"| {label} | {statistics.median(meds):.1f} | {lo:.1f} to {hi:.1f} | {sd:.1f} |")
    print()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rounds_csv", help="rounds.csv written by tools/analyze_conditions.py")
    a = ap.parse_args(argv)
    rows = list(csv.DictReader(open(a.rounds_csv, encoding="utf-8")))
    camps = campaigns(rows)
    for name, conds in GROUPS.items():
        report(name + ", relayed", [v for (c, _), v in camps.items() if c in conds], LEGS)
    for name, conds in DIRECT.items():
        report(name + ", direct", [v for (c, _), v in camps.items() if c in conds], LEGS[:1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
