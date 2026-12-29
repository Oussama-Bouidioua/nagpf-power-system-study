# Data schema

Workbooks are the originals (author metadata cleared). Input labels are in the Status or Status / note columns.
Labels: REF, ASM, TBD, ETAP, HAND, CALC. Some workbook cells use longer forms such as "ETAP setting", "calc", "REF/ASM" or "ETAP (Rev 0)".
Some register rows cite ETAP reports (LF_S1, LF_S2, MS) that are not included in this repository.

## NAGPF_Rev1_Phase1_Workbook.xlsx

| Sheet | What it holds | Columns | Source |
|---|---|---|---|
| README | Purpose, rules and label key | text notes | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet README |
| Global_ASM | Global assumptions and factors | Parameter, Value, Unit, Status, Basis / note | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Global_ASM |
| Fault_Levels | Hand short-circuit levels used for cable withstand checks | Parameter, Value, Unit, Status, Note | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Fault_Levels |
| Rev0_Reference | Rev 0 reference results (frozen) | Item, Value, Unit, Status, Source | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Rev0_Reference |
| S3_Verified_vs_Open | Rev 0 S3: quantities I verified versus three items that stay unresolved | Quantity, Hand value, ETAP Rev 0, Difference (%), Status, Note | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet S3_Verified_vs_Open |
| Rev0_Model | Rev 0 model data used by Rev 1 (from the Rev 0 kit workbook) | Tag, HV bus, LV bus, Rating (MVA), HV kV, LV kV, Vk (%), X/R, Rated current LV side (A), Rated current HV side (A), Status | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Rev0_Model |
| CableLib | Cable library (datasheet values) | Key, Type, Size (mm²), R_ac 90 °C (ohm/km), X 50 Hz (ohm/km), I in air, base ambient (A), S.C.C. 1 s (kA), R_dc 20 °C (ohm/km), Implied k (A·√s/mm²), R status, X status, Ampacity status | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet CableLib |
| Cable_Schedule | Rev 1 cable schedule (all lengths, sizes, types and factors are ASM) | ID, From, To, Service, Un (kV), Type, Size (mm²), n, Length (m), Grouping factor, Design current (A), pf (load), I_LR (A), Start pf, Base ampacity (A), Derating, Derated ampacity, all n (A), Margin, Ampacity check, R (ohm/km), X (ohm/km), Voltage drop steady (%), Limit (%), Drop check, Voltage drop at start (%), Start check, I"k at origin (kA), Clearing time (s), S_min (mm²), Withstand check, ETAP cable tag, Status of inputs | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Cable_Schedule |
| Panels_230V | 230 V single-phase distribution: disaggregation of NAG_007 (150 kW lighting and small power, bus B) | Panel, Description, Connected (kW), Demand factor, Demand (kW), pf, Demand (kVA), Demand (kvar), Balanced line current (A), Worst-phase current (A), Feeder size (mm²), Length from DB-MAIN-B (m), Derated ampacity, 4-core (A), Ampacity check, Voltage drop (%), Limit (%), Drop check, Status | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Panels_230V |
| ETAP_Input | Values to enter in ETAP Rev 1 (cable editor) | Cable tag (ETAP ID), From element, To element, Un (kV), Cable data basis, Size (mm²), Qty per phase, Length (m), R (ohm/km), X (ohm/km), Design current (A), Status, Equivalent R = R/Qty (ohm/km), Equivalent X = X/Qty (ohm/km), ETAP entry rule | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet ETAP_Input |
| Parallel_Check | Parallel-cable test: does ETAP apply the Qty (parallel runs) automatically? | Cable, Qty n, Length (m), R per cable (ohm/km), X per cable (ohm/km), pf, Un (kV), Design current (A), Expected drop at design current, if ETAP applies parallel (%), Expected drop at design current, if ETAP does NOT apply parallel (%), ETAP total cable current, S1 (A), ETAP cable voltage drop, S1 (%), Expected drop at that current: parallel applied (%) / not applied (%), Verdict | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Parallel_Check |
| Sens_C01 | Sensitivity of the assumed 30 kV feeder length (C01 = C02 = 1000 m, ASM) | Length (m), Cable R at 30 kV (ohm), Cable X at 30 kV (ohm), Steady drop at S2 current (%), Grid + cable + TR30 contribution at 5.5 kV bus A (kA), Change vs 1000 m (%), Estimated I"k at 5.5 kV bus A (kA), Rev 0 motor contribution added unchanged | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Sens_C01 |
| Open_Items | Items not closed | #, Item, Affects, Needed from, Current placeholder, Priority | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Open_Items |
| Sources | Sources and what was checked | ID, Source, Used for, What I verified, What I did NOT verify | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Sources |
| Checks | Automatic checks | Check, Computed, Expected / limit, Result | NAGPF_Rev1_Phase1_Workbook.xlsx, sheet Checks |

## NAGPF_Rev1_Phase4_Workbook.xlsx

| Sheet | What it holds | Columns | Source |
|---|---|---|---|
| README | Purpose, rules and label key | text notes | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet README |
| Inputs | Input data | Name, Description, Level (kV), R (ohm/km), X (ohm/km), Length (m), n, R (ohm), X (ohm), Size (mm²), Status | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet Inputs |
| Fault_Cases | Fault-current branch tables | Element, R (ohm), X (ohm), G, B, Note | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet Fault_Cases |
| Summary | Hand results and ETAP comparison (v2) | Case, Fault bus, Condition, Hand I"k (kA), ETAP I"k (kA), Difference (%), Status, Notes, I"k used for cable check (kA) | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet Summary |
| Cable_Withstand | Cable short-circuit withstand re-check with the Phase 4 fault levels | Cable, Tag, Un (kV), Size (mm²), n, Fault case used, I"k (kA), t (s), S_min (mm²), Check (normal), Closed-coupler case, I"k closed (kA), S_min closed (mm²), Check (closed) | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet Cable_Withstand |
| Open_Items | Items not closed | #, Item, Priority | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet Open_Items |
| Sources | Sources and what was checked | Source, Used for, Verified | NAGPF_Rev1_Phase4_Workbook.xlsx, sheet Sources |

## NAGPF_Rev1_Phase5_Workbook.xlsx

| Sheet | What it holds | Columns | Source |
|---|---|---|---|
| README | Purpose, rules and label key | text notes | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet README |
| Inputs | Input data | Name, Description, Value, Unit, Status, Note | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet Inputs |
| Hand_Start | Hand calculation: voltage during the start of NAG_001 | Case, S"kQ (MVA), Utility impedance included (1/0), Tap (1 = DOL), Utility R at 5.5 kV (ohm), Utility X at 5.5 kV (ohm), Supply R Rs (ohm), Supply X Xs (ohm), Zms R (ohm), Zms X (ohm), /Zms/² (ohm²), Re(Zs/Zms), Im(Zs/Zms), V0 L-N (V), Numerator re, Numerator im, /V_bus/ L-N (V), 5.5 kV bus A during start (%), Motor terminals during start (%), Start current (A), Start current (x FLC), 0.4 kV bus A during start (approx, %), Motor torque vs full-voltage start (V²) | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet Hand_Start |
| Criteria_Check | Hand results against the assumed criteria, and ETAP comparison | Location, Minimum (ASM, %), Preferred (ASM, %), Hand DOL base (%), Hand DOL, utility ignored (%), Hand status, ETAP minimum during start (%), Hand base vs ETAP (points), Comparison status, ETAP status vs criteria | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet Criteria_Check |
| ETAP_Forms | Settings and run record (ETAP run) | Item, Value, Note | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet ETAP_Forms |
| Open_Items | Items not closed | #, Item, Priority | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet Open_Items |
| Sources | Sources and what was checked | Source, Used for, Verified | NAGPF_Rev1_Phase5_Workbook.xlsx, sheet Sources |

## NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx

| Sheet | What it holds | Columns | Source |
|---|---|---|---|
| README | Purpose, rules and label key | text notes | NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx, sheet README |
| UPS_230V | 230 V AC UPS and its battery | Load, kW, pf, kvar, kVA, Status / note | NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx, sheet UPS_230V |
| DC_110V | 110 V DC system and its battery | Parameter, Value, Unit, Status, Basis / note | NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx, sheet DC_110V |
| Chargers | Charger / rectifier input, compared with NAG_008 (60 kW in the model) | Parameter, Value, Unit, Status, Basis / note | NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx, sheet Chargers |
| Diesel | Emergency diesel generator (loss of both 30 kV feeders) | Load, kW, pf, kvar, kVA, Status / note | NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx, sheet Diesel |
| Open_Items | Items not closed | text notes | NAGPF_Rev1_Phase7_UPS_DC_Diesel.xlsx, sheet Open_Items |

## NAGPF_Rev1_Results_Register.xlsx

| Sheet | What it holds | Columns | Source |
|---|---|---|---|
| README | Purpose, rules and label key | text notes | NAGPF_Rev1_Results_Register.xlsx, sheet README |
| Register | One row per recorded result | ID, Phase, Item, Value, Unit, Source, Label, Status, Note | NAGPF_Rev1_Results_Register.xlsx, sheet Register |
