# Relay attacks on BLE digital keys: a four-board measurement bench

Firmware, bench data, analysis scripts and paper sources for a measurement of a relay attack on a BLE
challenge-response, motivated by the PKES relay attack on cars. Four ESP32-2432S028R ("Cheap Yellow Display",
CYD) boards play the key, the verifier (the vehicle) and two relays that carry the GATT exchange through an
ESP-NOW tunnel. The relay forges distance, not identity: the key computes a fresh HMAC for every nonce, and the
relays only carry it.

Authors: Ricardo Magno do Carmo Júnior and Johny Francisco da Silva (PPG-EEL, UNIFEI). Licence: MIT (`LICENSE`).
Archived on Zenodo: [doi:10.5281/zenodo.24883631](https://doi.org/10.5281/zenodo.24883631) (always resolves to the latest version; cite it with `CITATION.cff`).

**Scope.** Everything here is a closed bench with the authors' own boards and a bench-only key. No vehicle,
phone or third-party device was a target. The results hold for this bench: an application-level GATT proxy,
not a link-layer or physical-layer relay, and not a smartphone key. See `SCOPE.md` and `LIMITATIONS.md`.

## What is where

| Path | Content |
|---|---|
| `key/`, `vehicle/`, `relays/` | ESP-IDF firmware of the key, the verifier and the two relays (one project, role A or B chosen at build time). |
| `components/` | Shared code: GATT contract and HMAC (`pkes_contract`), display and LED (`cyd`), serial OTA. |
| `tools/` | Capture, campaign, analysis, statistics and figure scripts (Python, standard library plus `pyserial`). |
| `data/` | Raw bench logs, manifests, the campaign index and the analysis outputs. `data/DICTIONARY.md` describes every file and column. |
| `marco5/artigo-final/` | Final article (Portuguese, IEEE Access template): `artigo-final-pt.tex` and the PDF. |
| `paper/pt`, `paper/en` | Short versions of the paper (Portuguese and English). |
| `TESTING.md` | Bench procedure: flashing, bring-up, campaign, analysis. |
| `phoneaskey/` | Legacy Android key app, kept as a historical artifact; not used in the measurements. |

## Bill of materials

| Qty | Item | Use |
|---|---|---|
| 4 | ESP32-2432S028R (CYD): classic ESP32 (BLE 4.2, 1M PHY only), 320x240 ST7789 display, RGB LED, CH340 USB-serial | Key, verifier, Relay A, Relay B |
| 4 | USB cable for the board (the CYD has a micro-USB port; some revisions also have USB-C) | Power, flashing and the UART log of each board |
| 1 | Windows PC with four free USB ports (or a powered hub) | Runs the campaign scripts and reads the four UARTs at once |
| - | Table space for the layouts: car-to-key 0.52, 0.99 and 2.24 m | Car-to-key distances measured with a tape measure, in a straight line on the table |

No other hardware is needed: the relays talk over ESP-NOW and every board is powered by its USB cable.

**Firmware in the published campaigns** (from the `RUN_META` lines of the logs): vehicle `1cf7f0c` (first
campaigns), `b79a463` (M-19 random start offset) and `d795f50+mod` (latency sweep and the 0.52 m M-19 series);
relays `1cf7f0c` and `8d27b6a` (the `DELAY` build). The key's `RUN_META` line is not in the captures, because
the key log was read after its boot. `data/runs/README.md` gives the firmware of every series.

## Reproducing the results

The analysis needs only Python and Git. The firmware toolchain is needed only to rebuild or flash the boards.

1. **Setup.** Python 3.14 (3.10 or later should work) and `python -m pip install -r requirements.txt`.
   Details, the ESP-IDF version and the LaTeX setup are in `CLAUDE.md`, section "Setup on a new machine".
2. **Check the data.** From the repo root: `sha256sum -c data/SHA256SUMS.txt` (Git Bash, Linux or macOS).
   `python -I tools/make_sha256sums.py --check` does the same check without `sha256sum`.
3. **Recompute the statistics.**
   ```
   python -I tools/analyze_conditions.py --out data/analysis-20261118   # rounds.csv, summary.md
   python -I tools/paper_stats.py                                      # paper_stats.md (campaign level)
   python -I tools/analyze_cutoff.py                                   # cutoff.md (160 ms bound)
   python -I tools/analyze_delay.py                                    # delay_sweep.md and .csv
   python -I tools/legs_by_campaign.py data/analysis-20261118/rounds.csv   # RTT legs (Table 13)
   ```
   These commands rewrite the files in `data/analysis-20261118/`; the bootstrap seeds are fixed, so the
   output is byte-identical to the published files and `git status` stays clean.
4. **Redraw the figures.** `python -I tools/make_paper_figures.py` writes the English figures into
   `paper/figures/`; `--lang pt --out marco5/artigo-final/figures` writes the Portuguese ones.
5. **Rebuild the article.** See `CLAUDE.md`, "Compiling the papers" (MiKTeX `pdflatex`, run twice).
6. **Run new campaigns.** Flash the four boards and follow `TESTING.md`; `tools/campaign/README.md` describes
   the campaign scripts. After a run, `python -I tools/run_index.py` updates `data/runs/INDEX.csv` and
   `python -I tools/make_sha256sums.py` updates the sums.

## Main results (bench only)

- The relay added about 280 ms to the honest round trip (279.5 ms at 2.24 m, 95 % CI 262.5 to 296.6 ms,
  28 campaigns per side) and every unicast relayed round authenticated.
- Almost all of that is in the two extra BLE links; the ESP-NOW tunnel costs about 25 ms.
- The verifier's 2 s timeout sets the relay's latency budget: with an injected delay, success falls below 50 %
  between 1650 and 1675 ms.
- A 160 ms bound fixed before a replication set rejected 0 of 500 honest rounds and accepted 2.6 % of the relayed ones.
- RSSI separated the two configurations by the layout (which device the verifier talks to), not by the relay.

## Use of generative AI

The authors used Claude (Anthropic), through Claude Code, to write and review firmware and scripts, compute
statistics, draw figures and draft text. The commits it assisted carry a `Co-Authored-By: Claude` line. The
measurements were made by the authors on the bench; the tool did not generate or alter data. The article's
declaration has the details.
