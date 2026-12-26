<!-- lastmod 2015-01-26 -->
<!-- image -->

## SCOPE

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL-PRF-38535 Level V except as modified herein.

The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification. This brochure may be found at: http://www.analog.com/aeroinfo.

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at http://www.analog.com/ADG201.

- . The complete part number(s) of this specification follow:

Part Number

Description

ADG201-803Q

High speed quad SPST CMOS analog switch

## . 2.1

Letter Q

Descriptive designator GDIP1-T16

Case Outline (Lead Finish per MIL-PRF-38535) 16-Lead ceramic dual-in-line package (CERDIP)

Figure 1 - Terminal connections.

<!-- image -->

## High Speed Quad s SPST CMOS Analog Switch

ADG201S

## Notes:

1/ Stresses above those listed under "Absolute Maximum Ratings" may cause permanent damage to the device. This is a stress rating only and functional operation of the device at these or any other conditions above those indicated in the operational sections of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

2/ If VSS is open circuited with VDD and GND applied, the VSS pin will be pulled positive, exceeding the Absolute Maximum Ratings. If this possibility exists, a Schottky diode from VSS to GND (cathode end to GND) ensures that the Absolute Maximum Ratings will be observed.

- 3/ Overvoltage at IN, S, or D will be clamped by diodes. Current should be limited to 20mA (see above).

## :

Thermal Resistance, cerdip (Q) Package Junction-to-Case (  JC) = 35°C/W Max Junction-to-Ambient (  JA) = 120°C/W Max

## Absolute Maximum Ratings . 1/  (TA = 25°C, unless otherwise noted)

| V DD to V SS .................................................................................................................................44V |
| - |
| V DD to GND.....................................................................................................................-0.3V, 25V |
| V SS to GND 2/...............................................................................................................+0.3V, -25V |
| Analog Inputs 3/ |
| Voltage at S, D ....................................................................................V SS -2V to V DD +2V or 20mA, whichever comes first |
| Current at S, D ..........................................................................................................20mA |
| Continuous Current, S or D .......................................................................................20mA |
| Pulsed Current, S or D (1mS Duration, 10% duty cycle) ..........................................70mA |
| Digital Inputs 3/ |
| Voltage at IN, WR................................................................................V SS - 4V to V DD +4V or 20mA, whichever comes first Current at IN ..............................................................................................................20mA |
| dissipation.................................................................................................................470mW |
| Power |
| Storage Temperature Range................................................................................. -65°C to +150°C |
| Lead Temperature (Soldering, 10 sec.) ...............................................................................+300°C |
| Junction Temperature (T J )……………………………………………………….……………….+175°C |

## :

| TABLEI | TABLEI | TABLEI | TABLEI | TABLEI | TABLEI | TABLEI |
| - | - | - | - | - | - | - |
| Parameter | Symbol Symbol | Conditions1/ -55°C≤TA≤+125°C | Subgroup |  | Units |  |
| Parameter | Symbol Symbol | Conditions1/ -55°C≤TA≤+125°C | Subgroup | Max. | Units |  |
| Analog Signal range | Vs | 3/ | 4 4 | ±15 | V V |  |
| Onresistance | RDs (ON) | Vs=±10V,lD=1mA,VIn=0.8V | 1 1 | 50 | Ohm Ohm |  |
| Onresistance | RDs (ON) | Vs=±10V,lD=1mA,VIn=0.8V | 2,3 2,3 | 75 |  |  |
| Source OFF leakage current | Is(OFF) | VD=±14V, Vs=±14V, Vin=2.4V | 1 1 | ±1.0 | nA nA |  |
| Source OFF leakage current | Is(OFF) | VD=±14V, Vs=±14V, Vin=2.4V | 2,3 2,3 | ±60 | nA nA |  |
| Drain OFF leakage current | ID(OFF) | VD=±14V, Vs=±14V, Vin =2.4V | 1 1 | ±1.0 | nA nA |  |
| Drain OFF leakage current | ID(OFF) | VD=±14V, Vs=±14V, Vin =2.4V | 2,3 2,3 | ±60 | nA nA |  |
| Channel ON leakage current | ID (ON) | VD = Vs = ±14V, Vin = 0.8V | 1 1 | ±1.0 | nA nA |  |
| Channel ON leakage current | ID (ON) | VD = Vs = ±14V, Vin = 0.8V | 2,3 2,3 | ±60 | nA nA |  |
| Lowlevel input voltage 4/ | ViIL |  | 7,8 7,8 | 0.8 | V V |  |
| Highlevel input voltage 4/ | VIH |  | 7,8 7,8 |  | V V |  |
| Input leakage current (low) | IliL IiL | Vin under test = 1.oV, All other VIn = 16.5V | 1,2,3 1,2,3 | ±1.0 | μA μA |  |
| Input leakage current (high) | liH liH | Vinundertest=16.5V,Allother VIn = 1.0V, Vs = ±17V | 1,2,3 | ±1.0 | μA μA |  |
| Positivesupplycurrent | + | Vin=3.0Vor0.8Vforallswitches | 1,2,3 | 10 | mA |  |
| Negative supply current | I- | Vin=2.4Vor0.8Vfor all switches | 1,2,3 | -6 | mA |  |
| Switchontime | toN | RL = 1KΩ, CL=35pF, ViH=+3V, VIL=0V, Vs =±10V see figure 3 | 9 | 50 | nS |  |
| Switchontime | toN | RL = 1KΩ, CL=35pF, ViH=+3V, VIL=0V, Vs =±10V see figure 3 | 10,11 | 65 | nS |  |
| Switch off time | toFF | RL = 1KQ, CL=35pF, ViH=+3V, Vi=0V, Vs =±10V see figure 3 | 9 | 50 | nS |  |
| Switch off time | toFF | RL = 1KQ, CL=35pF, ViH=+3V, Vi=0V, Vs =±10V see figure 3 | 10,11 | 65 | nS |  |

TABLE I NOTES:

1/ V+ = +15V, V- = -15V, unless otherwise specified

2/ The limiting terms "min" (minimum) and "max" (maximum) shall be considered to apply to magnitudes only. Negative current shall be defined as conventional current flow out of a device terminal.

3/ These parameters may not be tested, but shall be guaranteed to the limits specified in table I herein.

4/ Test not required if applied as a forcing function.

<!-- image -->

NOTE: Rise time and fall time ≤ 20 ns.

FIGURE 3. Switching waveforms.

## 4.1 Electrical Test Requirements:

| TABLE II | TABLE II |
| - | - |
| TestRequirements | Subgroups (in accordance with MIL- PRF-38535,TableIll) |
| InterimElectricalParameters | 1 |
| FinalElectricalParameters | 1,2, 3, 4,7,8 1/2/ |
| GroupA TestRequirements | 1,2,3,4,7,8,9,10,11 |
| Group C end-point electrical parameters | 1, 7 2/ |
| Group D end-point electrical parameters | 1, 7 |
| Group E end-point electrical parameters | na |

1/ PDA applies to subgroup 1. Exclude Deltas from PDA.

2/ See Table III for delta measure parameters and limits.

## Table Ill. Life Test/Burn-In test delta limits.

| TABLEIII | TABLEIII | TABLEIII | TABLEIII | TABLEIII |
| - | - | - | - | - |
| TESTTITLE TESTTITLE | BURN-INLIMIT BURN-IN LIMIT | LIFETESTLIMIT | DELTA LIMITS | UNITS |
| RDS(ON) | 50 50 | 65 | ±15 | Q |
| ID(OFF) | ±1 ±1 | ±2 | ±1 | nA |
| (NO)O Is(oN) + ID(ON) | ±1 ±1 | ±2 | ±1 | nA |

## Life Test/Burn-In Circuit:

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B or C.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

## 6.0 MIL-STD-38535QMLVe exceptions:

- 6.1 Full WLA per MIL-STD-883 TM 5007 is not available for this product fabricated in a QMLQ wafer process facility. SEM Inspection only is available per MIL-STD-883, TM2018.

## ADG201S

| Rev | Description of Change Description of Change | Date |
| - | - | - |
| A | Initiate | July30,2001 |
| B | Updatewebaddress | Feb.18,2002 |
| C | Updatewebaddress. | June20,2003 |
| D | ClarifySEMvs.WLA availabilityforQMLQfabprocess | Nov.8,2007 |
| E | Update header/footer& add to 1.0Scope description. | Feb.26,2008 |
| F | AddJunctionTemperature(TJ)...175°Cto3.0AbsoluteMaxRating,add-55°C≤TA ≤+125°CtoTablel,removeTestcircuitfromFIGURE3 | March28,2008 |
| G | Formatdocumenttocurrentstandard. | January20,2014 |
| H | CorrecttypofromADG201HStoADG201S | January 24,2014 |

<!-- image -->