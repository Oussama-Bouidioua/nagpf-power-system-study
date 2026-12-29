# Electrical power system study of a hypothetical gas processing facility

NAGPF-RPT-001, Revision 1. Oussama Bouidioua.

## Document Information

**Table 1. Document control**

| Item | Value | Source |
|---|---|---|
| Document | NAGPF-RPT-001 | this report |
| Revision | 1 | this report |
| Date | 27 December 2026 | this report |
| Project author | Oussama Bouidioua | this report |
| Study tool (as recorded) | ETAP 19.0.1C | this report |
| System | 30 / 5.5 / 0.4 kV and 400/230 V, 50 Hz, 50 °C design ambient [ASM] | this report |
| Status | Issued for information | this report |

## Abstract

This report presents the electrical power system study of a 30 / 5.5 / 0.4 kV gas-processing distribution network with a 3.245 MW operating demand [ETAP]. It covers load flow, three-phase short circuit to the IEC 60909 convention, motor starting, cable verification, sensitivity analysis, essential-power sizing and a seven-sheet drawing set. ETAP results agree closely with the hand calculations where both exist. All facility input data are assumptions [ASM]. The study shows that the base design does not yet meet its voltage and short-circuit withstand criteria, and it lists the actions to be studied.

Keywords: industrial power systems; load flow; IEC 60909; motor starting; cable sizing; single-line diagram; ETAP.

## Executive Summary

| Key results | Source |
|---|---|
| Operating demand: 3.245 MW, 1.892 Mvar, 3.756 MVA, power factor 86.39 % lagging [ETAP] | Register; Phase 1, 4 and 5 logs |
| Fault levels: up to 24.096 kA at 0.4 kV; 18.113 kA at 30 kV if both incomers are paralleled [ETAP] | Register; Phase 1, 4 and 5 logs |
| Voltage: 0.4 kV bus A at 94.954 % (criterion 95 %); during compressor start, LV terminal at Bus18 79.76 % and NAG_001 motor terminals 82.95 % (criterion 80 %) [ETAP] | Register; Phase 1, 4 and 5 logs |
| Cables: current capacity and individual voltage drop satisfied; fault withstand not satisfied for several runs [HAND] | Register; Phase 1, 4 and 5 logs |
| Drawings: seven sheets, values consistent with the calculations (review check); eight minor drawing corrections open | Drawing review |

### Principal findings and actions

**Table 2. Principal findings and actions**

| No. | Finding | Action | Source |
|---|---|---|---|
| 1 | Paralleled 30 kV incomers raise the 30 kV fault level to 18.113 kA [ETAP] | To be studied | Results Register; Phase 4 and Phase 5 logs |
| 2 | Cable fault withstand: C01–C04, C08 and C10 short with coupler closed; C16 short; C17 and C20 unproven [HAND] | To be studied | Results Register; Phase 4 and Phase 5 logs |
| 3 | 0.4 kV bus A at 94.954 % against 95 % [ETAP] | To be studied | Results Register; Phase 4 and Phase 5 logs |
| 4 | NAG_001 start: LV terminals Bus16 79.96 % and Bus18 79.76 %; motor terminals 82.95 % [ETAP] | To be studied | Results Register; Phase 4 and Phase 5 logs |
| 5 | Loss of TR30_5P5_A stops the only compressor (single-line arrangement; not simulated) | To be studied | Results Register; Phase 4 and Phase 5 logs |

## 1. Introduction

### 1.1 Context

NAGPF is a hypothetical gas-processing facility in the Algerian Sahara, defined for a personal study. It is not a SONATRACH facility. All facility data, including utility strength, equipment impedances, cable lengths, loads and clearing times, are assumptions. The results illustrate an engineering method; they are not a design and are not to be used for construction or procurement.

### 1.2 Objectives

- Describe the network and its design basis.
- Verify load flow, fault levels, motor starting and cable selection against stated criteria.

- Check that the drawing set agrees with the calculations.
- Identify design weaknesses and list the actions to be studied.

### 1.3 Scope and exclusions

The study covers three-phase load flow and short circuit, direct-on-line starting of the main compressor motor, steady-state cable screening and hand sizing of essential-power systems. Protection coordination, arc flash, earth faults, harmonics and transient stability are excluded. The work was carried out with ETAP 19.0.1C (load flow, short circuit, motor starting), Microsoft Excel (hand calculations and schedules) and AutoCAD (drawings).

### 1.4 Structure of the report

| Chapter | Content | Source |
|---|---|---|
| 2 – 3 | Design basis and method | this report |
| 4 – 5 | Schedules and power system analysis | this report |
| 6 | Engineering drawings | this report |
| 7 – 8 | Findings, operation and maintenance | this report |
| 9 | Conclusions and actions | this report |
| Appendices | Hand checks | this report |

### 1.5 Abbreviations

| Term | Meaning | Source |
|---|---|---|
| ASM | Assumed value, to be confirmed before detailed design | this report |
| S1 / S2 | Normal operation / feeder A out with 30 kV coupler closed | this report |
| I"k, i_p | Initial symmetrical and peak short-circuit current (IEC 60909) | this report |
| FLC, I_z | Full-load current; derated cable ampacity | this report |
| Vk | Transformer impedance voltage | this report |
| DOL | Direct-on-line motor starting | this report |
| N.O. | Normally open | this report |
| TBD | To be determined | this report |

## 2. System Description and Design Basis

The facility takes two 30 kV utility feeders into separate bus sections. Each section supplies one 30/5.5 kV transformer, one 5.5 kV bus, one 5.5/0.4 kV transformer and one 0.4 kV bus. The only tie is the normally open 30 kV coupler. Side A carries the 1800 kW main compressor motor; side B carries the air-cooler group, the 230 V distribution and the UPS/charger load. Neutral earthing and protection coordination are outside this revision.

**Table 3. Basis of Design**

| Parameter | Basis | Status | Source |
|---|---|---|---|
| Voltage levels | 30 kV, 5.5 kV, 400/230 V; 50 Hz | Design basis | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Tie philosophy | 30 kV coupler N.O.; paralleled condition studied as a sensitivity | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Neutral earthing | Dyn transformers assumed; earthing to be designed | TBD | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Ambient / altitude | 50 °C; altitude unverified | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Utility | 500 MVA per feeder, X/R 10, independent | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Voltage factor c | 1.10 above 1 kV; 1.05 below 1 kV | ETAP setting | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Bus voltage screen | 95–105 % | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Cable drop screen | MV 2 %, LV 3 %, start 5 %; panel feeder 2 %, final 3 % | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Motor start | Terminals minimum 80 %, preferred 85 % | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Fault clearing | MV 1.0 s, LV 0.2 s; k = 143 | ASM; k from datasheet ratio | Phase 1, 4 and 5 workbooks; Phase 4 log |
| Cable derating | 0.788 (MV, 25→50 °C), 0.82 (LV, 30→50 °C), plus grouping | ASM | Phase 1, 4 and 5 workbooks; Phase 4 log |

## 3. Methodology

**Table 4. Governing equations**

| Quantity | Equation | No. | Source |
|---|---|---|---|
| Three-phase power | ![image1.png](img/image1.png) | (1) | IEC 60909 convention and workbook formulas |
| Motor full-load current | ![image2.png](img/image2.png) | (2) | IEC 60909 convention and workbook formulas |
| Transformer impedance | ![image3.png](img/image3.png) | (3) | IEC 60909 convention and workbook formulas |
| IEC 60909 initial current | ![image4.png](img/image4.png) | (4) | IEC 60909 convention and workbook formulas |
| Transformer correction | ![image5.png](img/image5.png) | (5) | IEC 60909 convention and workbook formulas |
| Peak current and fault power | ![image6.png](img/image6.png) | (6) | IEC 60909 convention and workbook formulas |
| Three-phase voltage drop | ![image7.png](img/image7.png) | (7) | IEC 60909 convention and workbook formulas |
| Ampacity | ![image8.png](img/image8.png) | (8) | IEC 60909 convention and workbook formulas |
| Adiabatic withstand | ![image9.png](img/image9.png) | (9) | IEC 60909 convention and workbook formulas |
| Static starting voltage | ![image10.png](img/image10.png) | (10) | IEC 60909 convention and workbook formulas |

Method: ETAP adaptive Newton-Raphson load flow (precision 0.0001); IEC 60909 three-phase, Method C; static DOL motor start over 3 s; one-variable sensitivity runs. Values are labelled [ETAP] (read from an ETAP run or report), [HAND] (hand or workbook calculation, including arithmetic on ETAP values) or [ASM] (assumption). A value with a [HAND] label and no ETAP value beside it was not simulated. Verification is comparison with hand or script calculations built on the same inputs. Agreement confirms data entry and method; the assumed input data remain to be confirmed. The cited standards define the methodological basis; formal compliance is not claimed.

## 4. Electrical Schedules

### 4.1 Load schedule

**Table 5. Load schedule (sheet E-005): ratings [ASM], FLC [HAND]**

| Tag | Bus (kV) | kW | FLC (A) | Status | Type | Source |
|---|---|---|---|---|---|---|
| NAG_001 | 5.5 A | 1800 | 219.9 | Duty | Motor, main compressor | Phase 1 workbook; sheet E-005 |
| NAG_002A | 5.5 A | 283 | 36.5 | Duty | Motor | Phase 1 workbook; sheet E-005 |
| NAG_002B | 5.5 B | 283 | 36.5 | Standby | Motor | Phase 1 workbook; sheet E-005 |
| NAG_003 | 0.4 B | 330 | 598.8 | Duty | Motor group 6 × 55 kW | Phase 1 workbook; sheet E-005 |
| NAG_004A | 0.4 A | 90 | 161.6 | Duty | Motor | Phase 1 workbook; sheet E-005 |
| NAG_004B | 0.4 B | 90 | 161.6 | Standby | Motor | Phase 1 workbook; sheet E-005 |
| NAG_005 | 0.4 A | 22 | 42.0 | Duty | Motor | Phase 1 workbook; sheet E-005 |
| NAG_006 | 0.4 A | 400 | 679.2 | Duty | Static, HVAC | Phase 1 workbook; sheet E-005 |
| NAG_007 | 0.4 B | 150 | 240.6 | Duty | Static, DB-MAIN-B | Phase 1 workbook; sheet E-005 |
| NAG_008 | 0.4 B | 60 | 96.2 | Duty | Static, UPS/charger | Phase 1 workbook; sheet E-005 |

NAG_002B and NAG_004B are standby units. Full-load currents were not simulated, except that ETAP prints 219.9 A for NAG_001.

![image11.png](img/image11.png)

Figure 1. Load ratings by tag and bus. Generated from the study data.

**Table 6. 230 V distribution boards (inputs [ASM]; currents and drops [HAND], not simulated)**

| Board | Connected kW | Demand kW | Feeder mm² / m | Line / worst-phase A | Drop % | Source |
|---|---|---|---|---|---|---|
| DB-LTG-B1 | 36 | 36 | 35 / 70 | 54.7 / 68.4 | 1.37 | Phase 1 workbook, Panels_230V |
| DB-LTG-B2 | 24 | 24 | 35 / 120 | 36.5 / 45.6 | 1.56 | Phase 1 workbook, Panels_230V |
| DB-OFF-B | 60 | 42 | 25 / 60 | 67.4 / 84.2 | 1.90 | Phase 1 workbook, Panels_230V |
| DB-WSP-B | 50 | 30 | 25 / 80 | 50.9 / 63.7 | 1.83 | Phase 1 workbook, Panels_230V |
| DB-MISC-B | 30 | 18 | 25 / 100 | 30.6 / 38.2 | 1.37 | Phase 1 workbook, Panels_230V |

### 4.2 Cable schedule and screening

**Table 7. Cable schedule and verification C01–C20 (30 kV 18/30 kV cable; 5.5 kV 6/10 kV; LV 0.6/1 kV; Cu/XLPE [ASM])**

| ID | Route | n × mm², m [ASM] | I design [HAND] / S1 [ETAP] (A) | I_z (A) [HAND] | ΔU % [HAND] | S_min normal / closed (mm²) [HAND] | Withstand [HAND] | Source |
|---|---|---|---|---|---|---|---|---|
| C01 | Grid A → 30 kV A | 1 × 95, 1000 | 72.1 / 59.6 | 292 | 0.11 | 64.1 / 126.7 | SHORT if closed | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C02 | Grid B → 30 kV B | 1 × 95, 1000 | 72.1 / 12.7 | 292 | 0.11 | 62.5 / 126.7 | SHORT if closed | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C03 | 30 kV A → TR30_A | 1 × 95, 30 | 121.2 / 59.6 | 292 | 0.01 | 64.1 / 126.7 | SHORT if closed | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C04 | 30 kV B → TR30_B | 1 × 95, 30 | 121.2 / 12.7 | 292 | 0.01 | 62.5 / 126.7 | SHORT if closed | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C05 | TR30_A → 5.5 A | 2 × 185, 30 | 661.3 / 325.3 | 756 | 0.05 | 66.0 / 70.5 | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C06 | TR30_B → 5.5 B | 2 × 185, 30 | 661.3 / 69.0 | 756 | 0.05 | 55.4 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C07 | 5.5 A → NAG_001 | 1 × 95, 150 | 219.9 / 225.9 | 278 | 0.28 | 66.0 / 70.5 | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C08 | 5.5 A → NAG_002A | 1 × 70, 100 | 36.5 / 37.4 | 227 | 0.04 | 66.0 / 70.5 | SHORT if closed | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C09 | 5.5 B → NAG_002B | 1 × 70, 100 | 36.5 / 0 | 227 | 0.04 | 55.4 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C10 | 5.5 A → TR04_A | 1 × 70, 50 | 105.0 / 62.3 | 227 | 0.06 | 66.0 / 70.5 | SHORT if closed | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C11 | 5.5 B → TR04_B | 1 × 70, 50 | 105.0 / 69.0 | 227 | 0.06 | 55.4 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C12 | TR04_A → 0.4 A | 3 × 400, 15 | 1443.4 / 856.2 | 1706 | 0.30 | 69.1 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C13 | TR04_B → 0.4 B | 3 × 400, 15 | 1443.4 / 949.3 | 1706 | 0.30 | 75.4 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C14 | 0.4 B → NAG_003 | 2 × 185, 60 | 598.8 / 627.7 | 692 | 1.18 | 75.4 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C15 | 0.4 A → NAG_004A | 1 × 70, 40 | 161.6 / 171.9 | 203 | 0.94 | 69.1 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C16 | 0.4 B → NAG_004B | 1 × 70, 40 | 161.6 / 0 | 203 | 0.94 | 75.4 / — | SHORT | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C17 | 0.4 A → NAG_005 | 1 × 10, 30 | 42.0 / 44.8 | 60 | 1.09 | 69.1 / — | UNPROVEN | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C18 | 0.4 A → NAG_006 | 2 × 240, 50 | 679.2 / 639.5 | 813 | 0.94 | 69.1 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C19 | 0.4 B → NAG_007 | 1 × 120, 50 | 240.6 / 230.4 | 291 | 1.11 | 75.4 / — | PASS | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |
| C20 | 0.4 B → NAG_008 | 1 × 35, 40 | 96.2 / 92.1 | 131 | 1.06 | 75.4 / — | UNPROVEN | Phase 1 workbook, Cable_Schedule; Phase 4 workbook, Cable_Withstand; Phase 1 corrected log |

“—” means the closed-coupler level was not calculated for that row. 30 kV coupler closure also raises side B levels; those are not tabulated. S1 currents for C09 and C16 are zero (standby units). ETAP cable voltage drops are compared in Appendix A.

![image12.png](img/image12.png)

Figure 2. Operating and design current against derated ampacity. Generated from the study data.

![image13.png](img/image13.png)

Figure 3. Steady voltage drop by cable against the screening limit. Generated from the study data.

![image14.png](img/image14.png)

Figure 4. Installed section against adiabatic requirement. Generated from the study data.

## 5. Power System Analysis

### 5.1 Load flow

**Table 8. Bus voltages [ETAP]**

| Bus | S1 (%) | S2 (%) | Source |
|---|---|---|---|
| 30 kV A | 99.905 | 99.885 | Phase 1 corrected log; Register R004-R009, R024 |
| 30 kV B | 99.980 | 99.885 | Phase 1 corrected log; Register R004-R009, R024 |
| 5.5 kV A | 97.631 | 97.610 | Phase 1 corrected log; Register R004-R009, R024 |
| 5.5 kV B | 99.475 | 99.380 | Phase 1 corrected log; Register R004-R009, R024 |
| 0.4 kV A | 94.954 | 94.934 | Phase 1 corrected log; Register R004-R009, R024 |
| 0.4 kV B | 96.636 | 96.540 | Phase 1 corrected log; Register R004-R009, R024 |

S1: coupler open, both feeders. S2: feeder A out, coupler closed; GRID_FEEDER_B carries 72.3 A and 3.757 MVA. S1 transformer loading: TR30_A 60.1 % of 5.153 MVA, TR30_B 12.8 %, TR5P5_A 57.9 %, TR5P5_B 65.4 % of 1 MVA [ETAP]. The derating of the 1 MVA units has not been checked (Rating tab, open).

### 5.2 Short circuit

**Table 9. Three-phase initial symmetrical current**

| Case | Bus | ETAP I"k (kA) | Hand I"k (kA) | Difference (hand − ETAP, % of ETAP) | Source |
|---|---|---|---|---|---|
| V0 | 5.5 kV A | 9.432 | 9.428 | −0.05 % | Phase 4 workbook, Summary; Phase 4 log |
| A1 | 30 kV A | 9.169 | 9.169 | 0.00 % | Phase 4 workbook, Summary; Phase 4 log |
| A2 | 30 kV B | 8.944 | 8.943 | −0.01 % | Phase 4 workbook, Summary; Phase 4 log |
| A3 | 5.5 kV B | 7.921 | 7.908 | −0.16 % | Phase 4 workbook, Summary; Phase 4 log |
| A4 | 0.4 kV A | 22.103 | 22.072 | −0.14 % | Phase 4 workbook, Summary; Phase 4 log |
| A5 | 0.4 kV B | 24.096 | 23.953 | −0.59 % | Phase 4 workbook, Summary; Phase 4 log |
| A6 | 30 kV A, closed | 18.113 | 18.112 | −0.01 % | Phase 4 workbook, Summary; Phase 4 log |
| A7 | 5.5 kV A, closed | 10.085 | 10.079 | −0.06 % | Phase 4 workbook, Summary; Phase 4 log |

Difference = (hand − ETAP) / ETAP, in %. A negative value means the hand value is lower than ETAP.

At 5.5 kV bus A (V0): i_p 22.511 kA, utility-plus-transformer branch 7.652 kA, motor contributions 1.439 (NAG_001), 0.241 (NAG_002A) and 0.104 kA (LV) [ETAP]. Hand values for the branches are in Appendix A.

![image15.png](img/image15.png)

Figure 5. Hand and ETAP fault currents, for the eight study cases. Generated from the study data.

### 5.3 Motor starting and sensitivity

[ETAP] At the start of NAG_001 the motor draws 1094.5 A at 12.21 % power factor. NAG_001 motor terminal voltage is 82.95 %, 5.5 kV bus A 83.64 % and 0.4 kV bus A 81.14 %; the hand values [HAND] are 83.0, 83.7 and 81.4 %. LV terminals fall to 79.96 % (Bus16) and 79.76 % (Bus18). After 3 s the voltages recover to 97.38 % (5.5 kV A) and 94.71 % (0.4 kV A). Side B is unaffected. Acceleration time and torque adequacy were not assessed.

![image16.png](img/image16.png)

Figure 6. Load-flow bus voltages and motor-start minimum voltages. Generated from the study data.

**Table 10. Sensitivity analysis [ETAP]; inputs [ASM]**

| Run | Change | I"k 30A / 5.5A / 0.4A / 0.4B (kA) [ETAP] | Voltage result [ETAP] | Source |
|---|---|---|---|---|
| R1 | Utility 250 MVA | 4.902 / 8.458 / 21.706 / 23.537 | Start: motor 81.2, Bus11 81.9, Bus13 79.6 % | Phase 6 log; Register R069-R075 |
| R2 | Utility 1500 MVA | 22.895 / 10.255 / 22.389 / 24.486 | Start: motor 84.1, Bus11 84.8, Bus13 82.5 % | Phase 6 log; Register R069-R075 |
| R3 | TR30 Vk 6 % | 9.180 / 11.375 / 22.719 / 24.926 | S1: 5.5 A 98.18, 0.4 A 95.50, 0.4 B 96.75 % | Phase 6 log; Register R069-R075 |
| R5 | Lumped loads with constant-power share | not run | S1: 5.5 A 97.64, 0.4 A 94.75, 0.4 B 96.50 % | Phase 6 log; Register R069-R075 |

The 0.4 kV screening verdict is not robust: Vk 6 % turns it into a pass, while constant-power loading deepens the failure [ETAP].

Cable adequacy depends on assumed inputs. With an assumed clearing time of 1 s, the 70 mm² 5.5 kV cables fail the withstand check with TR30 Vk 6 % (11.375 kA, 80 mm² needed) or with a 1500 MVA utility (10.255 kA, 72 mm² needed). With a 1500 MVA utility the 30 kV level is 22.895 kA and needs about 160 mm² against 95 mm² installed. Fault levels are [ETAP]; sections are [HAND], S = I"k·√t / k with t = 1 s and k = 143.

Run R5 replaces the static loads with lumped loads modelled as 80 % constant kVA and 20 % constant impedance (Phase 6 log; Register R075).

### 5.4 Essential power (hand sizing)

**Table 11. Essential-power summary [HAND], not simulated; loads and factors [ASM]. Source: Phase 7 workbook**

| System | Required | Selected | Source |
|---|---|---|---|
| 230 V UPS, 20 kW, 1 h | 27.8 kVA; 136.6 Ah | 30 kVA; 150 Ah | Phase 7 workbook |
| 110 V DC, 8 h, 54 cells | 178.7 Ah | 200 Ah | Phase 7 workbook |
| Charger input | 36.8 kW | within NAG_008 60 kW | Phase 7 workbook |
| Diesel, 161 kW essential load | 255.9 kVA (nameplate, after derating) | 300 kVA; dip 17.0 % vs 20 % limit; 966 L for 24 h | Phase 7 workbook |

## 6. Engineering Drawings

The drawing set NAGPF-E-001 to E-007 (A3, AutoCAD) documents the design. Tags, ratings, cable data and calculated values on the sheets agree with this report. Cable and bus labels have been repositioned for legibility; no data was changed. On the sheets, ratings and lengths are [ASM], currents [HAND], and voltages and fault levels [ETAP]. Sheet borders and title blocks are omitted to enlarge the content.

### 6.1 Drawing index

**Table 12. Drawing index**

| Sheet | Title | Main content | Source |
|---|---|---|---|
| E-001 | Cover, legend and notes | Drawing list, symbols, design notes | sheets E-001 to E-007 |
| E-002 | Single-line diagram 30 and 5.5 kV | Incomers, coupler, main transformers, MV loads | sheets E-001 to E-007 |
| E-003 | Single-line diagram 0.4 kV | LV buses, motors and static loads | sheets E-001 to E-007 |
| E-004 | 230 V distribution | Five final distribution boards | sheets E-001 to E-007 |
| E-005 | Load schedule | Ten loads with rating, current and duty | sheets E-001 to E-007 |
| E-006 | Cable schedule | Twenty power cables | sheets E-001 to E-007 |
| E-007 | Plot plan | Areas and cable routes (not to scale) | sheets E-001 to E-007 |

### 6.2 E-001: Cover, legend and notes

![image17.png](img/image17.png)

Figure 7. Sheet E-001: Cover, legend and notes.

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Index of the drawing set, symbol key and general notes. | Seven-sheet list; five symbols; voltage levels 30 / 5.5 / 0.4 kV, 400/230 V, 50 Hz, 50 °C. | Defines the common symbols and design basis for the set. | sheet E-001 |

### 6.3 E-002: Single-line diagram, 30 and 5.5 kV

![image18.png](img/image18.png)

Figure 8. Sheet E-002: Single-line diagram, 30 and 5.5 kV.

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Shows both incomers, the normally open coupler, the two main transformers and the MV loads. | Cables C01–C11; 6.3 MVA transformers, Vk 8 %; NAG_001 1800 kW; S1 voltages and fault levels. | The 30 kV coupler is normally open; paralleling the incomers must be prevented by interlocking. | sheet E-002 |

### 6.4 E-003: Single-line diagram, 0.4 kV

![image19.png](img/image19.png)

Figure 9. Sheet E-003: Single-line diagram, 0.4 kV.

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Shows the two low-voltage buses and their motor, static and board loads. | Cables C12–C20; 1 MVA transformers, Vk 6 %; 22.103 / 24.096 kA; standby unit marked. | No low-voltage tie; NAG_004B is the standby unit on the opposite bus. | sheet E-003 |

### 6.5 E-004: 230 V distribution

![image20.png](img/image20.png)

Figure 10. Sheet E-004: 230 V distribution.

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Shows the five final boards supplied from DB-MAIN-B. | Demand 36, 24, 42, 30 and 18 kW (150 kW total); feeder sizes and lengths. | Board values are demand figures (ASM). All five boards depend on 0.4 kV bus B. | sheet E-004 |

### 6.6 E-005: Load schedule

![image21.png](img/image21.png)

Figure 11. Sheet E-005: Load schedule.

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Register of the ten electrical loads. | Tag, bus, voltage, rating, full-load current, duty status and type. | NAG_002B and NAG_004B are the standby units. | sheet E-005 |

### 6.7 E-006: Cable schedule

![image22.png](img/image22.png)

Figure 12. Sheet E-006: Cable schedule.

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Register of the twenty power cables (Cu, XLPE). | Route, voltage grade, cross-section, conductors per phase and length. | Section changes: to be studied. | sheet E-006 |

### 6.8 E-007: Plot plan (not to scale)

![image23.png](img/image23.png)

Figure 13. Sheet E-007: Plot plan (not to scale).

| Purpose | Principal content | Engineering note | Source |
|---|---|---|---|
| Locates the main areas and the principal cable routes. | Substation, LV switchroom, compressor house, pump and fan area, control room and workshop. | Route lengths are assumed and match the cable schedule. | sheet E-007 |

## 7. Assessment and Findings

The findings below are to be addressed. All actions are to be studied; none has been simulated.

### 7.1 Technical findings

**Table 13. Technical findings and actions**

| ID | Finding | Action | Source |
|---|---|---|---|
| F-01 | With both incomers paralleled (18.113 kA [ETAP]), C01–C04 need 126.7 mm² [HAND] (95 mm² installed [ASM]) | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-02 | C16 needs 75.4 mm² [HAND] (70 installed [ASM]); C17 (10 mm²) and C20 (35 mm²) depend on the protective device | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-03 | 0.4 kV bus A at 94.954 %; LV terminals 93.8–94.1 % [ETAP] | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-04 | During compressor start: LV terminals Bus16 79.96 % and Bus18 79.76 %; NAG_001 motor terminals 82.95 %; 5.5 kV bus A 83.6 % [ETAP] | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-05 | Loss of TR30_5P5_A stops the only compressor (not simulated) | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-06 | 70 mm² at 5.5 kV has little withstand margin: short when coupler is closed, at Vk 6 % or at 1500 MVA [HAND] | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-07 | No 0.4 kV tie; all 230 V boards and UPS supply on bus B [ASM] | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-08 | C14 voltage drop at start 6.81 % against 5 % [HAND], not simulated | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-09 | Cumulative LV drop to the final circuits not established; screened by stage only [HAND], not simulated | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |
| F-10 | Earthing and protection coordination not yet defined | To be studied | Register; Phase 1, 4 and 5 workbooks and logs |

### 7.2 Data and studies required for detailed design

- Utility short-circuit level, X/R ratio and independence of the two 30 kV feeders.
- Transformer test data: impedance, X/R, vector group and derating at 50 °C.

- Cable route lengths, installation method and grouping.
- Protective-device clearing times and let-through energy; switchgear ratings.

- Motor torque and inertia data to confirm acceleration time.
- Protection coordination, earthing design and arc-flash study.

Open items:

- Re-check of the untouched Rev 0 model (95.28 %, 3.746 MVA).
- Rating tab of the two 1 MVA transformers.

- Source of the 12.21 % locked-rotor power factor in the ETAP model.
- Phase 4 RTF short-circuit reports.

- S3 short-circuit report (not included; the values appear in the Phase 4 log and workbook, while the Phase 1 log shows S3 with cables as not done).
- S2 load flow for sensitivity runs R3 and R5 (not accepted).

## 8. Operation and Maintenance

Summarised from the project maintenance plan. The effects follow from the single-line arrangement; intervals and limits are assumptions [ASM], not manufacturer or standard requirements.

**Table 14. Failure impact (maintenance plan); currents [HAND], not simulated**

| Failure | Effect | Response or point to raise | Source |
|---|---|---|---|
| One 30 kV feeder | Its bus section is dead until transfer | Open the lost incomer, then close the coupler (S2) | Phase 8 document |
| TR30_5P5_A | Loses 5.5 kV bus A and 0.4 kV bus A, including the only compressor | NAG_002B and NAG_004B available on side B; no spare compressor | Phase 8 document |
| TR30_5P5_B | Loses side B, all 230 V boards and the UPS/charger feed | UPS and DC on batteries (assumed 1 h and 8 h) | Phase 8 document |
| One TR5P5_0P4 unit | Its 0.4 kV bus is dead | No LV tie; start standbys where they exist | Phase 8 document |
| One cable of C05 or C12 | Remainder carries 325 A of about 378 A, or 856 A of about 1138 A | May stay in service at S1 load while the cause is found | Phase 8 document |
| One cable of C14 or C18 | Remainder would carry about 628 A of 346 A, or 640 A of 407 A | Overload: reduce load or isolate at once | Phase 8 document |
| Both feeders | Total loss of utility supply | Diesel for essential loads; changeover to the LV buses to be designed | Phase 8 document |

Planned maintenance priorities (intervals ASM): yearly thermography of switchgear and cable terminations; coupler interlock and transfer tests; relay injection tests every 1 to 2 years; battery discharge tests; and weekly to yearly diesel generator checks.

## 9. Conclusions and Recommendations

### 9.1 Project summary

The study models a dual-fed 30 / 5.5 / 0.4 kV industrial network with an S1 demand of 3.245 MW (3.756 MVA, power factor 86.39 % lagging) [ETAP]. The network is adequate for current-carrying capacity and individual-run voltage drop, but it is not yet acceptable against the voltage and short-circuit withstand criteria adopted for the study.

**Table 15. Assessment against the study criteria**

| Criterion | Result | Status | Source |
|---|---|---|---|
| Cable ampacity, C01–C20 | 20 of 20 adequate [HAND] | Met | Register; logs and workbooks |
| Steady voltage drop per cable run | 20 of 20 within screening limits [HAND] | Met | Register; logs and workbooks |
| 0.4 kV bus A voltage (minimum 95 %) | 94.954 % (S1), 94.934 % (S2) [ETAP] | Not met | Register; logs and workbooks |
| NAG_001 motor terminal voltage at start (minimum 80 %) | 82.95 % [ETAP] | Met | Register; logs and workbooks |
| LV terminal voltage at NAG_001 start (minimum 80 %) | Bus16 79.96 %, Bus18 79.76 % [ETAP] | Not met | Register; logs and workbooks |
| C14 drop during motor start (maximum 5 %) | 6.81 % [HAND] | Not met | Register; logs and workbooks |
| Fault withstand, normal operation | C16 short; C17 and C20 unproven [HAND] | Not met | Register; logs and workbooks |
| Fault withstand, 30 kV coupler closed | C01–C04, C08 and C10 short [HAND] | Not met | Register; logs and workbooks |
| Cumulative LV voltage drop | Screened by stage only; total not established | To be checked | Register; logs and workbooks |
| Drawings against study values | Values consistent; 8 minor corrections open | Met | Drawing review |

### 9.2 Actions to be studied

**Table 16. Actions to be studied**

| No. | Item | Action | Verification | Source |
|---|---|---|---|---|
| 1 | Paralleling of the 30 kV incomers | To be studied | Interlock logic and test | this report |
| 2 | Cable fault withstand | To be studied | Cable calculation | this report |
| 3 | 0.4 kV bus and LV terminal voltages | To be studied | ETAP load flow, full and light load | this report |
| 4 | Voltage dip at NAG_001 start | To be studied | ETAP dynamic start with torque data | this report |
| 5 | Supply after loss of one transformer | To be studied | Load flow, fault and start studies | this report |
| 6 | Protection, earthing and arc flash | To be studied | Separate studies | this report |

### 9.3 Limitations

Utility level, equipment impedances, cable lengths, loads, derating factors and clearing times are assumptions [ASM]. Only three-phase faults were studied. The actions listed are to be studied; none has been simulated. The study has not been independently reviewed and claims no standards compliance.

## References

Standards are listed as the methodological basis of the study.

- Eland Cables (N2XSEY, N2XH) and EES Cable: manufacturer cable datasheets.
- IEC (2009) IEC 60038: IEC standard voltages. Geneva: IEC.

- IEC (2009) IEC 60364-5-52: Selection and erection of electrical equipment – Wiring systems. Geneva: IEC.
- IEC (2016) IEC 60909-0: Short-circuit currents in three-phase a.c. systems. Geneva: IEC.

- IEEE (1993) IEEE Std 141: Recommended practice for electric power distribution for industrial plants. New York: IEEE.
- IEEE (2001) IEEE Std 242: Recommended practice for protection and coordination of industrial and commercial power systems. New York: IEEE.

- IEEE (2018) IEEE Std 1584: Guide for performing arc-flash hazard calculations. New York: IEEE.
- NAGPF-E-001 to E-007, Rev 1. Electrical single-line diagrams and schedules, NAGPF facility Project drawing set.

- Operation Technology, Inc. ETAP, version 19.0.1C [computer software].

## Appendix A. Hand Checks

### A.1 Arithmetic checks

Motor input power is P = P_rated/η and current is I = P/(√3·U·cos φ). Recomputed values match the schedule for all ten loads; static loads use η = 1.

**Table 17. Three-phase power and full-load current re-check [HAND] from [ASM] data, not simulated**

| Tag | Rated kW / η / pf | Input kW | kvar | kVA | FLC (A) | Source |
|---|---|---|---|---|---|---|
| NAG_001 | 1800 / 0.96 / 0.895 | 1875.0 | 934.5 | 2095.0 | 219.9 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_002A/B (each) | 283 / 0.94 / 0.865 | 301.1 | 174.6 | 348.1 | 36.5 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_003 | 330 / 0.925 / 0.86 | 356.8 | 211.7 | 414.8 | 598.8 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_004A/B (each) | 90 / 0.935 / 0.86 | 96.3 | 57.1 | 111.9 | 161.6 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_005 | 22 / 0.90 / 0.84 | 24.4 | 15.8 | 29.1 | 42.0 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_006 | 400 / 1 / 0.85 | 400.0 | 247.9 | 470.6 | 679.2 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_007 | 150 / 1 / 0.90 | 150.0 | 72.6 | 166.7 | 240.6 | Phase 1 workbook (inputs); arithmetic in this report |
| NAG_008 | 60 / 1 / 0.90 | 60.0 | 29.1 | 66.7 | 96.2 | Phase 1 workbook (inputs); arithmetic in this report |

**Table 18. Arithmetic checks [HAND] against recorded values**

| Check | Recomputed | Recorded | Result | Source |
|---|---|---|---|---|
| S1 P balance: motors + static + losses | 2.654 + 0.546 + 0.045 = 3.245 MW | 3.245 MW | Closes | Phase 1 corrected log; Register; workbooks |
| TR30_A loading | 3.096/5.153 = 60.1 %; /6.3 = 49.14 % | 60.1 % | Closes | Phase 1 corrected log; Register; workbooks |
| S3 Sk" and κ | √3·5.5·9.432 = 89.85 MVA; 22.511/(√2·9.432) = 1.688 | 89.85; 1.688 | Closes | Phase 1 corrected log; Register; workbooks |
| Cable Z % (100 MVA) | R·L/(n·Zbase), C01–C20 | Cable data | All 20 match | Phase 1 corrected log; Register; workbooks |
| Cable voltage drop | √3·I·L(R cos φ + X sin φ)/(nU) | Workbook | All 20 match | Phase 1 corrected log; Register; workbooks |
| Sensitivity hand calculation | Script | Script output | Identical | Phase 1 corrected log; Register; workbooks |

Operating-point notes. (i) The load-flow swing source ignores utility impedance; the motor-start run includes it, and its post-start voltages sit 0.247–0.251 point lower at all three levels [HAND, from ETAP values]. (ii) Static loads are constant-impedance, so they draw less at low voltage. The partial constant-power run lowered 0.4 kV bus A to 94.75 % [ETAP]. (iii) The 5.153 MVA transformer capability is an ETAP result from assumed derating inputs.

### A.2 Hand and ETAP comparisons

**Table 19. Load flow and load: hand and ETAP**

| Quantity | Hand | ETAP | Difference | Note | Source |
|---|---|---|---|---|---|
| 30 kV feeder A current, S1 | 59.5 A | 59.6 A | +0.1 A | ETAP − hand | Phase 1 corrected log, section 7; Phase 5 log |
| GRID_FEEDER_B current, S2 | 72.1 A | 72.3 A | +0.2 A | ETAP − hand | Phase 1 corrected log, section 7; Phase 5 log |
| 5.5 kV bus A voltage, S1 | 97.63 % | 97.631 % | match | As logged | Phase 1 corrected log, section 7; Phase 5 log |
| 0.4 kV bus A voltage, S1 | about 94.95 % | 94.954 % | match | As logged | Phase 1 corrected log, section 7; Phase 5 log |
| 0.4 kV bus B voltage, S1 | about 96.67 % | 96.636 % | within 0.04 point | As logged | Phase 1 corrected log, section 7; Phase 5 log |
| NAG_003 current, S1 | 627.7 A | 627.7 A | 0.0 A | ETAP − hand | Phase 1 corrected log, section 7; Phase 5 log |
| NAG_001 full-load current | 219.9 A | 219.9 A | 0.0 A | ETAP − hand | Phase 1 corrected log, section 7; Phase 5 log |

Difference = ETAP − hand, in the unit of the quantity. “match” and “within” repeat the wording of the log.

**Table 20. Motor starting of NAG_001: hand and ETAP**

| Quantity | Hand | ETAP | Difference | Note | Source |
|---|---|---|---|---|---|
| Motor terminals (Bus8) | 83.0 % | 82.95 % | −0.05 point | ETAP − hand, points | Phase 5 log, section 6 |
| 5.5 kV bus A | 83.7 % | 83.64 % | −0.06 point | ETAP − hand, points | Phase 5 log, section 6 |
| 0.4 kV bus A | 81.4 % | 81.14 % | −0.26 point | ETAP − hand, points (hand approximate) | Phase 5 log, section 6 |
| Starting current | 1095 A | 1094.5 A | −0.05 % | ETAP − hand, % of hand | Phase 5 log, section 6 |
| LV terminals Bus16 / Bus18 | — | 79.96 / 79.76 % | — | No hand value | Phase 5 log, section 6 |

Voltages: ETAP − hand, in percentage points. Starting current: (ETAP − hand) / hand, in %.

**Table 21. Fault contributions: hand and ETAP (kA)**

| Quantity | Hand | ETAP | Difference | Note | Source |
|---|---|---|---|---|---|
| 5.5 kV fault: utility + TR30 | 7.651 | 7.652 | +0.001 kA | ETAP − hand, kA | Phase 4 workbook, Summary; Register R031-R032, R046 |
| 5.5 kV fault: NAG_001 | 1.439 | 1.439 | 0.000 kA | ETAP − hand, kA | Phase 4 workbook, Summary; Register R031-R032, R046 |
| 5.5 kV fault: NAG_002A | 0.241 | 0.241 | 0.000 kA | ETAP − hand, kA | Phase 4 workbook, Summary; Register R031-R032, R046 |
| 5.5 kV fault: LV motors | 0.104–0.106 | 0.104 | within range | As logged | Phase 4 workbook, Summary; Register R031-R032, R046 |
| 0.4 kV fault: via TR5P5_0P4_A | 20.672 | 20.675 | −0.01 % | Hand − ETAP, % of ETAP | Phase 4 workbook, Summary; Register R031-R032, R046 |
| 0.4 kV fault: NAG_004A | 1.140 | 1.147 | −0.60 % | Hand − ETAP, % of ETAP | Phase 4 workbook, Summary; Register R031-R032, R046 |
| 0.4 kV fault: NAG_005 | 0.303 | 0.304 | −0.25 % | Hand − ETAP, % of ETAP | Phase 4 workbook, Summary; Register R031-R032, R046 |

Two conventions, stated in the Note column: 5.5 kV fault rows are ETAP − hand in kA; 0.4 kV branch rows are (hand − ETAP) / ETAP in %, calculated from unrounded hand values.

**Table 22. Cable voltage drop: hand and ETAP (%)**

| Quantity | Hand | ETAP | Difference | Note | Source |
|---|---|---|---|---|---|
| C01 CBL_GRIDA_30KV | 0.11 | 0.10 | −0.01 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C05 CBL_TR30A_SEC | 0.05 | 0.02 | −0.03 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C07 CBL_NAG001 | 0.28 | 0.28 | 0.00 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C12 CBL_TR04A_SEC | 0.30 | 0.18 | −0.12 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C13 CBL_TR04B_SEC | 0.30 | 0.20 | −0.10 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C14 CBL_NAG003 | 1.18 | 1.24 | +0.06 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C15 CBL_NAG004A | 0.94 | 1.00 | +0.06 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C17 CBL_NAG005 | 1.09 | 1.17 | +0.08 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C18 CBL_NAG006 | 0.94 | 0.88 | −0.06 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C19 CBL_NAG007 | 1.11 | 1.06 | −0.05 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |
| C20 CBL_NAG008 | 1.06 | 1.02 | −0.04 | ETAP − hand, points | Phase 1 workbook, Cable_Schedule; Phase 1 corrected log, section 4 |

Difference = ETAP − hand, in percentage points. Hand drops use design current; ETAP drops use S1 current, so they are not directly comparable.

**Table 23. Sensitivity runs: hand and ETAP**

| Quantity | Hand | ETAP | Difference | Note | Source |
|---|---|---|---|---|---|
| R1 I"k 30A (kA) | 4.90 | 4.902 | +0.04 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R1 I"k 5.5A (kA) | 8.45 | 8.458 | +0.09 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R1 I"k 0.4A (kA) | 21.67 | 21.706 | +0.17 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R1 I"k 0.4B (kA) | 23.39 | 23.537 | +0.63 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R2 I"k 30A (kA) | 22.90 | 22.895 | −0.02 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R2 I"k 5.5A (kA) | 10.25 | 10.255 | +0.05 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R2 I"k 0.4A (kA) | 22.36 | 22.389 | +0.13 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R2 I"k 0.4B (kA) | 24.34 | 24.486 | +0.60 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R3 I"k 30A (kA) | 9.18 | 9.180 | 0.00 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R3 I"k 5.5A (kA) | 11.37 | 11.375 | +0.04 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R3 I"k 0.4A (kA) | 22.69 | 22.719 | +0.13 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R3 I"k 0.4B (kA) | 24.79 | 24.926 | +0.55 % | ETAP − hand, % of hand | Phase 6 log; Register R069-R075 |
| R1 start: motor (%) | about 81.3 | 81.2 | −0.1 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R1 start: Bus11 (%) | about 82.1 | 81.9 | −0.2 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R1 start: Bus13 (%) | about 79.8 | 79.6 | −0.2 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R2 start: motor (%) | about 84.1 | 84.1 | 0.0 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R2 start: Bus11 (%) | about 84.9 | 84.8 | −0.1 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R2 start: Bus13 (%) | about 82.6 | 82.5 | −0.1 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R3 0.4 kV bus A, S1 (%) | about 95.5 | 95.50 | 0.00 point | ETAP − hand, points | Phase 6 log; Register R069-R075 |
| R5 0.4 kV bus A, S1 (%) | about 94.71 | 94.75 | +0.04 point | ETAP − hand, points (scaled estimate) | Phase 6 log; Register R069-R075 |

Fault currents: (ETAP − hand) / hand, in %. Voltages: ETAP − hand, in percentage points. This is the opposite sign to Table 9.
