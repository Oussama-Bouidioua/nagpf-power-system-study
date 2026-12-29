# Open items

All items below are open.

| No. | Item | Needed to close | Who supplies it | Source |
|---|---|---|---|---|
| 1 | Re-check of Rev 0 on disk (0.4 kV bus A 95.28 %, total 3.746 MVA) | Run the untouched Rev 0 model and record both values | Me (ETAP model) | Register R068 |
| 2 | Rating tab of TR5P5_0P4_A and TR5P5_0P4_B | Screenshot or export of the Rating tab | Me (ETAP model) | Phase 5 log |
| 3 | TR30 and 1 MVA transformer vector group (Dyn is assumed) | Transformer data | Transformer vendor or owner specification; none exists for a hypothetical facility, so it stays assumed | Register R067 |
| 4 | Source of the 12.21 % locked-rotor power factor (kit value 0.16) | Imp tab screenshot of NAG_001 | Me (ETAP model) | Phase 5 log |
| 5 | Phase 4 RTF reports not included | Export the reports and compare the values | Me (ETAP) | Register R050 |
| 6 | S3 report (Rev 1 with cables) not included | Export the report and compare the values | Me (ETAP) | Register R030-R036 |
| 7 | S2 not run in sensitivity runs R3 and R5 | Run S2 and read the named bus rows | Me (ETAP) | Phase 6 log |
| 8 | R4 and R6 not run (optional) | Run them, or keep as not done | Me (ETAP) | Phase 6 log |
| 9 | Utility short-circuit level and X/R (500 MVA, X/R 10 assumed); independence of the two feeders | Utility data | Grid operator; none exists for a hypothetical facility, so it stays assumed | Register R066 |
| 10 | Cable reference temperature (90 °C datasheet, 75 °C printed) | Decide the temperature and re-check the ETAP input | Me (ETAP, datasheet) | Register R029 |

## AutoCAD corrections recommended, not applied

None of them changes a number.

| No. | Correction | Needed to close | Who supplies it | Source |
|---|---|---|---|---|
| A1 | E-002: cable label order | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A2 | E-002: NAG_002B grey colour | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A3 | E-002 and where shown: change Dyn to TBD | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A4 | "to E-003" wording | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A5 | E-007: cable labels | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A6 | E-001: add date | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A7 | E-004: C19 label | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |
| A8 | UPS room on the plot plan | Edit the drawing and re-plot | Me (AutoCAD) | Drawing review notes |

## Disagreements between files

| Subject | Value A and source | Value B and source | Required action | Source |
|---|---|---|---|---|
| Source of S3 I"k 9.432 kA | Register R030: Phase 1 log, S3 section | The Phase 1 log shows S3 with cables as not done; 9.432 appears in the Phase 4 log and workbook. 22.511 kA (R033) was found only in the register and the Phase 4 ETAP guide | Export the S3 report | Files named in the row |
| LV cables needing breaker let-through data | Register R049 and Phase 4 workbook: C16, C17, C20 | Phase 1 workbook: C17, C20 only (different fault levels) | Confirm which list applies | Files named in the row |
| Phase 4 hand values | Phase 4 log: A4 35.765 kA, six of seven cases within tolerance | Phase 4 workbook v2: A4 22.07 kA after correcting my error | Re-issue the log with the v2 values | Files named in the row |
| 0.4 kV bus B range in Phase 4 log | 96.636 to 96.835 % | Corrected log: 96.636 % is the bus; 96.835 % is Bus14 | Correct the log line | Files named in the row |
| MV cable withstand | Phase 1 workbook (hand-estimated fault levels): all MV cables pass | Phase 4 workbook (ETAP levels, coupler closed): C01-C04, C08, C10 fail | Use the Phase 4 workbook | Files named in the row |
| Status labels | Label set REF, ASM, TBD, ETAP, HAND, CALC | Some workbook cells use "calc", "ETAP setting", "REF/ASM", "ETAP (Rev 0)" | Harmonise in a later workbook revision | Files named in the row |
