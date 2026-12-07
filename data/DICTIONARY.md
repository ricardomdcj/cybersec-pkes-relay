# Data dictionary

What every file under `data/` contains, column by column. The procedure that produces the files is in
`TESTING.md`; the campaigns are described in `runs/README.md`.

All times are measured with `esp_timer` (1 µs resolution) on the board that writes the line. No line
uses a clock shared between boards: every interval is taken on a single board.

## Folder layout

| Path | Content |
|---|---|
| `runs/<session>/` | One bench session: `<YYYYmmdd-HHMMSS>_<label>-session`. |
| `runs/<session>/<campaign>/capture_COM8.log` | Vehicle (verifier) UART during one 50-round campaign. |
| `runs/<session>/<campaign>/manifest.json` | Campaign metadata (below). |
| `runs/<session>/chain_COM5_COM6_COM7.log` | Relay A (COM5), key (COM6) and Relay B (COM7) UART, read passively. Relay sessions only. |
| `runs/<session>/hold_COM8.log` | Helper that held the vehicle in reset while the relays came up. Relay sessions only. |
| `runs/<session>/key_COM6.log` | Key UART during a direct (baseline) campaign. Baseline sessions only. |
| `runs/_invalid/<session>/`, `runs/_invalid/aborted/<session>/` | Invalid campaigns (e.g. the vehicle connected to the key directly in a relay session) and aborted sessions, kept with their logs. The reason is in `INDEX.csv`; `runs/_invalid/README.md` explains each one. |
| `runs/INDEX.csv` | One row per campaign and per aborted session (below). |
| `analysis-20261118/` | Outputs of the analysis scripts used by the papers (below). |
| `baseline_20261116-220429.log`, `relayed_20261116-220429.log`, `utf8/`, `analysis/` | First captures (20 rounds, CSV v1); see `README.md`. |
| `SHA256SUMS.txt` | SHA-256 of every file above (below). |

## `runs/INDEX.csv`

Written by `tools/run_index.py`. One row per campaign; aborted sessions have one row with empty campaign fields.

| Column | Meaning |
|---|---|
| `session` | Session folder name. |
| `campaign` | Campaign folder name inside the session; empty for an aborted session. |
| `status` | `valid`, `invalid` or `aborted`. Only `valid` rows enter the analysis. |
| `reason` | Why a row is `invalid` or `aborted`; empty for `valid`. |
| `started` | Campaign start, local time with UTC offset (ISO 8601). |
| `condition` | Analysis group the campaign belongs to (the name used by `tools/analyze_conditions.py`). |
| `label` | Label sent to the vehicle with `RUN label=...`. |
| `car_key_m` | Car-to-key distance in metres, measured with a tape measure in a straight line on the table. |
| `tunnel` | `direct` (no relay) or the relay transport with the layout note, e.g. `unicast, A-B 2 m`. |
| `relay_mode` | `none`, `unicast` or `broadcast` (ESP-NOW addressing between the relays). |
| `tx_power` | Relay transmit power: `default`, or `2 dBm` when `TXPOW 8` was applied. |
| `rounds`, `ok`, `timeout` | Rounds in the campaign, rounds answered and authenticated, rounds with no answer within 2 s. |
| `csvb` | Number of `CSVB` lines in the chain log (relayed rounds seen by Relay B); 0 for direct campaigns. |
| `firmware_commit`, `firmware_build` | Vehicle firmware from its `RUN_META` line. `+mod` means uncommitted files in the build tree. |
| `folder` | Path of the campaign (or of the aborted session) from the repo root. |

## `manifest.json` (one per campaign)

Written by `tools/capture_run.py`.

| Field | Meaning |
|---|---|
| `run_id`, `label`, `dist_m`, `port` | Campaign folder name, label, car-to-key distance (m), vehicle COM port. |
| `started_local`, `ended_local` | Start and end of the capture, local time. |
| `reset_rts` | Whether the vehicle was reset through RTS before the campaign. |
| `commands_sent` | The UART commands sent to the vehicle (`RUN ...`, `START`). |
| `firmware_commit`, `firmware_build` | From the vehicle's `RUN_META` line. |
| `csv_schema` | `v2` for every campaign under `runs/`. |
| `run_cmd_seen_in_log` | Whether the vehicle echoed the `RUN` command. |
| `rows_received`, `rows_ok`, `rows_timeout` | Counts of `CSV` rows, `OK` rows and `TIMEOUT` rows. |
| `summary_line` | The vehicle's `=== ... ===` summary (below). |
| `complete` | Whether all 50 rounds were captured. |
| `captures` | Capture files of the campaign. |

## Log lines the tools parse

The tokens are fixed in English and must not be translated (see `CLAUDE.md`).

**`RUN_META` (every board, at boot):** `RUN_META: role=<vehicle|key|relay-a|relay-b> fw=<commit> build=<date time>`.

**Vehicle round, `CSV` (CSVHDR v2), one line per round:**

| Column | Unit | Meaning |
|---|---|---|
| `label` | | Campaign label. |
| `dist_m` | m | Car-to-key distance given with `RUN`. |
| `round` | | 1 to 50. |
| `nonce` | hex | First 4 bytes of the 16-byte challenge; joins the round across the boards. |
| `t_tx_us` | µs since vehicle boot | When the challenge was written. |
| `rtt_us` | µs | Challenge written to response notified, on the vehicle clock. `-1` for `TIMEOUT`. |
| `result` | | `OK` (HMAC matches, within 2 s), `FAIL` (HMAC mismatch within 2 s), `TIMEOUT` (no answer within 2 s). |
| `rssi_dbm` | dBm | RSSI of the vehicle's connection: to the key when direct, to Relay B when relayed. |
| `itvl_1_25ms` | 1.25 ms | Negotiated BLE connection interval (40 = 50 ms). |
| `mtu` | bytes | Negotiated ATT MTU. |

**Relay A, `CSVA`:** `CSVA,seq,nonce,turnaround_us,rssi,tx_failures`.
`turnaround_us` runs from the challenge written to the key to the key's notification (BLE A-key plus the HMAC
computed by the key). `rssi` is Relay A's connection to the key. `tx_failures` is the running count of ESP-NOW
sends not acknowledged.

**Relay B, `CSVB`:** `CSVB,seq,nonce,turnaround_us,rssi,turnaround_A_us,tx_failures`.
`turnaround_us` runs from the challenge received from the vehicle to the response notified to it (tunnel plus
the key side). `turnaround_A_us` is Relay A's turnaround, carried in the return frame. `seq` is the round number
assigned by Relay B. Older logs have 4 or 5 fields; the tools accept them.

**Other vehicle lines:** `grid start offset <us> us (connection interval <n> x 1.25 ms)` gives the random start
offset of the campaign (M-19). The summary is
`=== <label> dist=<m> n=<rounds> ok=<n> fail=<n> timeout=<n> disconnects=<n> | RTT us (answered): min=... avg=... max=... ===`.

**Relay B, latency sweep:** `DELAY set=<ms> ms (relay B, challenge path)` confirms the delay injected on the challenge.

## `analysis-20261118/`

| File | Written by | Content |
|---|---|---|
| `rounds.csv` | `tools/analyze_conditions.py` | One row per round of every valid campaign (columns below). |
| `summary.md` | `tools/analyze_conditions.py` | Outcomes, RTT, round legs and overhead per condition. |
| `paper_stats.md` | `tools/paper_stats.py` | Campaign-level statistics used in the papers (Mann-Whitney, Cliff's delta, cluster bootstrap, Holm, Wilson). |
| `cutoff.md` | `tools/analyze_cutoff.py` | Round-trip bound analysis (in-sample, held-out, replication). |
| `delay_sweep.md`, `delay_sweep.csv` | `tools/analyze_delay.py` | Success versus injected delay, with Wilson intervals. |
| `link_budget.md` | `tools/link_budget.py` | ESP-NOW range estimate from the datasheet sensitivities (a model, not a measurement). |
| `heldout-150ms-plan.md`, `replication-160ms-plan.md` | the authors | Plans committed before the held-out and replication campaigns. |
| `rtt_*.svg` | `tools/plot_runs.py` | Time series, histogram and box plot of the RTT. |

`rounds.csv` columns: `condition, label, dist_m, round, nonce, t_tx_us, result, rtt_us, rssi_dbm, itvl_1_25ms, mtu`
as in the vehicle `CSV` line, then the relay columns, empty for direct rounds: `turn_b_us` and `turn_a_us` (the
two turnarounds), `tunnel_us = turn_b_us - turn_a_us`, `vehicle_b_us = rtt_us - turn_b_us`, and
`txfailures_a`, `txfailures_b`. `tools/legs_by_campaign.py` turns these legs into campaign-level medians with
bootstrap intervals.

## `SHA256SUMS.txt`

One line per file git tracks under `data/`: `<sha256> *<path from the repo root>`. Written by
`python -I tools/make_sha256sums.py`; verify from the repo root with `sha256sum -c data/SHA256SUMS.txt`.
`.gitattributes` marks `data/**` as `-text`, so the bytes, and the sums, are the same on every platform.
