# Traceability of the main results

Register row R0nn is sheet Register, row nn+1, in `data/NAGPF_Rev1_Results_Register.xlsx`.
A hand value that agrees with ETAP checks data entry and method. It does not show that the design is suitable.

| Result | Value and unit | Case | Label | Source | Assumptions |
|---|---|---|---|---|---|
| S1 voltage, 5.5 kV A / 0.4 kV A / 0.4 kV B | 97.631 / 94.954 / 96.636 % | S1 | ETAP | [corrected Phase 1 log](../logs/phase1_log_corrected.txt) section 4; Register R006, R008, R009 | Load and cable data ASM |
| S1 total demand | 3.245 MW / 1.892 Mvar / 3.756 MVA | S1 | ETAP | Register R010 | Load data ASM |
| S2 voltage, 0.4 kV A / B | 94.934 / 96.540 % | S2 | ETAP | Register R024 | Coupler closed, feeder A out |
| I"k 30 kV A / B | 9.169 / 8.944 kA | A1, A2 | ETAP, from log only | [Phase 4 log](../logs/phase4_log.txt) run 1; Register R039, R040 | 500 MVA, X/R 10 |
| I"k 5.5 kV A / B | 9.432 / 7.921 kA | V0, A3 | ETAP, from log only | Phase 4 log run 1; Register R038, R041 | Rev 0 value without cables 9.565 kA |
| I"k 0.4 kV A / B | 22.103 / 24.096 kA | A4, A5 | ETAP, from log only | Phase 4 log run 1; Register R042, R043 | c = 1.05 below 1 kV |
| I"k 30 kV A, paralleled | 18.113 kA | A6 | ETAP, from log only | Phase 4 log run 2; Register R044 | Two separate 500 MVA sources |
| NAG_001 start: motor / 5.5 kV A / 0.4 kV A | 82.947 / 83.640 / 81.137 % | DOL, static | ETAP | [Phase 5 log](../logs/phase5_log_final.txt) section 3; Register R055-R057 | Locked-rotor pf 12.21 % |
| LV terminals during start, Bus16 / Bus18 | 79.96 / 79.76 % | DOL, static | ETAP | Phase 5 log section 3; Register R060 | 80 % minimum ASM |
| 30 kV cable section required, paralleled | about 127 mm² (95 installed) | A6, 1 s | HAND | Phase 4 workbook, Cable_Withstand; Register R049 | t = 1 s ASM, k = 143 |
| Sensitivity R1, 250 MVA: I"k 30 / 5.5 / 0.4A / 0.4B | 4.902 / 8.458 / 21.706 / 23.537 kA | R1 | ETAP | [Phase 6 log](../logs/phase6_log_final.txt); Register R069 | Utility ASM |
| Sensitivity R2, 1500 MVA: I"k 30 / 5.5 / 0.4A / 0.4B | 22.895 / 10.255 / 22.389 / 24.486 kA | R2 | ETAP | Phase 6 log; Register R070 | Utility ASM |
| Sensitivity R3, Vk 6 %: 5.5 kV A I"k; 0.4 kV A voltage | 11.375 kA; 95.50 % | R3, S1 | ETAP | Phase 6 log; Register R071, R074 | S2 not valid |
| Sensitivity R5: 0.4 kV A voltage | 94.75 % | R5, S1 | ETAP | Phase 6 log; Register R075 | 80/20 constant kVA / constant Z |
| UPS / battery | 30 kVA / 150 Ah | 230 V, 1 h | HAND | Phase 7 workbook, UPS_230V; Register R078, R080 | Loads, factors, autonomy ASM |
| DC battery | 200 Ah | 110 V, 8 h | HAND | Phase 7 workbook, DC_110V; Register R082 | ASM |
| Diesel; transient dip | 300 kVA; 17 % | Essential load | HAND | Phase 7 workbook, Diesel; Register R085, R086 | ASM |
