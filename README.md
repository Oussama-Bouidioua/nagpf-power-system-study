# North African Gas Processing Facility (NAGPF): electrical study of a hypothetical plant

A personal study of a hypothetical onshore gas processing facility in the Algerian Sahara (30 / 5.5 / 0.4 kV, 50 Hz).
It covers my ETAP runs for load flow, short circuit and motor starting, with hand checks, cable screening, essential-power hand sizing and seven AutoCAD sheets.
It is not a SONATRACH facility, not a design and not for construction; all facility data are assumed.

![Single-line diagram, 30 kV and 5.5 kV (sheet E-002)](docs/img/e002_sld_30kv_5p5kv.png)

Sheet E-002, presentation copy: labels repositioned and voltage levels coloured; no data changed. Drawing corrections are still open; see [open items](docs/open_items.md).

## Main results

| Result | Value | Label | Main assumptions | Source |
|---|---|---|---|---|
| Bus voltage, normal operation (S1): 5.5 kV A / 0.4 kV A / 0.4 kV B | 97.631 / 94.954 / 96.636 % | ETAP | Load data; 0.4 kV A is 0.046 point below the assumed 95 % screen | Register R006, R008, R009 |
| Three-phase fault I"k: 5.5 kV A / 0.4 kV A / 0.4 kV B | 9.432 / 22.103 / 24.096 kA | ETAP, from log only | Utility 500 MVA, X/R 10 | [Phase 4 log](logs/phase4_log.txt) |
| Fault I"k at 30 kV with both incomers paralleled | 18.113 kA | ETAP, from log only | Two separate 500 MVA sources | [Phase 4 log](logs/phase4_log.txt) |
| NAG_001 (1800 kW) direct-on-line start: motor / 5.5 kV A / 0.4 kV A | 82.9 / 83.6 / 81.1 % | ETAP | Static study; 80 % minimum is my assumption | [Phase 5 log](logs/phase5_log_final.txt) |
| Same start, LV load terminals Bus16 / Bus18 | 79.96 / 79.76 %, both below 80 % | ETAP | Cable lengths assumed | [Phase 5 log](logs/phase5_log_final.txt) |
| 30 kV cables, paralleled case: required / installed | about 127 / 95 mm², fails | HAND | Clearing time 1 s, k = 143 | Phase 4 workbook, Cable_Withstand |
| LV cables C16, C17, C20: fault withstand | Not determined; breaker let-through data needed | HAND | Clearing time 0.2 s | Register R049; Phase 4 workbook, Cable_Withstand |
| UPS / DC battery / diesel | 30 kVA, 150 Ah / 200 Ah / 300 kVA (17 % transient dip estimate) | HAND | All loads, factors and autonomies assumed; not simulated | Phase 7 workbook |

**Cable adequacy depends on assumed inputs.** All cases below use an assumed 1 s clearing time.

| Case | Fault level | Required section | Installed | Label | Source |
|---|---|---|---|---|---|
| 5.5 kV, TR30 Vk 6 % instead of 8 % | 11.375 kA | 80 mm² | 70 mm², fails | CALC | Register R071, R076 |
| 5.5 kV, utility 1500 MVA | 10.255 kA | 72 mm² | 70 mm², fails | CALC | Register R070, R076 |
| 5.5 kV, 30 kV coupler closed (C08, C10) | 10.085 kA | 70.5 mm² | 70 mm², fails | HAND | Phase 4 workbook, Cable_Withstand |
| 30 kV, utility 1500 MVA | 22.895 kA | 160 mm² | 95 mm², fails | CALC | Register R070, R076 |

Required section: S = I"k × √t / k, with t = 1 s and k = 143.

## Scope and limits

- Utility level, equipment data, cable lengths, loads, derating factors and clearing times are assumed.
- Only three-phase faults were studied.
- This is not a protection-coordination study and not an arc-flash study. Earthing is not designed.
- Motor starting is static. Torque and acceleration time were not assessed.
- Hand checks use the same inputs as the ETAP model. Agreement checks data entry and method; it does not show that the design is suitable.
- No standard was opened for the maintenance intervals, and no standards compliance is claimed.
- The S3 report and the Phase 4 RTF reports are not included, so those values come from my logs and workbooks only.
- Nobody else has reviewed this study.

## Work status

File names keep my original working phase numbers (1, 4 to 8), so they are not consecutive.

| Work package | Status | Open or not done | Source |
|---|---|---|---|
| Cables C01–C20 in ETAP; 230 V split of NAG_007 (150 kW) into five panels by hand | Closed | Cable reference temperature (90 °C datasheet, 75 °C printed) | [Phase 1 log](logs/phase1_log_corrected.txt), Phase 1 workbook |
| Short circuit: eight cases, hand and ETAP agree within 0.6 % | Closed | RTF reports not included. My first hand version was wrong in case A4; corrected | Phase 4 workbook v2 |
| NAG_001 starting, static | Closed | Source of 12.21 % locked-rotor power factor (kit value 0.16) | [Phase 5 log](logs/phase5_log_final.txt) |
| Sensitivities R1 (250 MVA), R2 (1500 MVA), R3 (Vk 6 %), R5 (constant kVA approximation, 80/20) | Closed | R4 and R6 not done (optional). S2 not run in R3 and R5 | [Phase 6 log](logs/phase6_log_final.txt), Register R069–R076 |
| UPS, DC and diesel sizing | Hand sizing only | No simulation | Phase 7 workbook |
| Maintenance and failure impact | Document written | Intervals assumed | Phase 8 document |
| E-001 to E-007, drawn by me in AutoCAD 2023 | Drawn | Eight minor corrections not applied; none changes a number | [drawings/](drawings/index.md) |

All open items are listed in [docs/open_items.md](docs/open_items.md).

## Folder map

```
README.md            this page
CHANGELOG.md         one entry per phase
LICENSE.md           educational use note
docs/                report, open items, traceability, images
data/                workbooks, results register, schema
scripts/             Phase 6 hand script
drawings/            sheets E-001 to E-007 and sheet index
logs/                study logs as plain text
maintenance/         Phase 8 maintenance and failure-impact document
```

Start with: [report](docs/report.md) ([PDF](docs/report.pdf)), [open items](docs/open_items.md), [traceability](docs/traceability.md), [data schema](data/SCHEMA.md), [drawing index](drawings/index.md), [changelog](CHANGELOG.md), [license note](LICENSE.md).

## Reproducing the hand calculations

```
python scripts/phase6_hand_calc.py
```

The script reproduces only the Phase 6 hand values. Other hand calculations live as formulas in the workbooks in `data/`. ETAP results cannot be reproduced from this repository because the ETAP project is not included.

## Status labels

| Label | Meaning | Source |
|---|---|---|
| ETAP | Read from my ETAP report or run | Results Register, README sheet |
| HAND | My hand calculation (workbook or script) | Results Register, README sheet |
| CALC | Arithmetic from ETAP values | Results Register, README sheet |
| ASM | My assumption | Results Register, README sheet |
| REF | Taken from a source I opened | Results Register, README sheet |
| TBD | Not known | Results Register, README sheet |

"From log only" means the original ETAP report was not available to check the value.

## Author

Oussama Bouidioua. Master's graduate in Electrical Engineering (Electrical Networks), University 20 August 1955 – Skikda.
