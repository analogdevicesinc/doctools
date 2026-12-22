<!-- lastmod 2015-01-26 -->
<!-- image -->

## 1.0 SCOPE

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL-PRF-38535 Level V except as modified herein.

The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification. http://www.analog.com/aerospace

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete datasheet for commercial product grades can be found at www.analog.com/MUX16

## 2.0 Part Number . The complete part number(s) of this specification follow:

Part Number

## Description

| MUX16-903T | 16-channel JFET analog multiplexer |
| - | - |
| MUX16-903TC | 16-channel JFET analog multiplexer |
| MUX16-913T | Radiation Tested, 16-channel JFET analog multiplexer |
| MUX16-913TC | Radiation Tested, 16-channel JFET analog multiplexer |

Package Description:

Letter

(see figure 1 for terminal connections)

Descriptive designator

T

TC

Case Outline (Lead Finish per MIL-PRF-38535)

GDIP1-T28

CQCC1-N28

28-Lead ceramic dual-in-line package (CERDIP)

28 terminal leadless chip carrier (LCC)

## 3.0 Absolute Maximum Ratings . (TA = 25°C, unless otherwise noted)

| Positive supply voltage ................................................................................................ | +18V |
| - | - |
| Negative supply voltage................................................................................................ | -18V |
| Logic input voltage ................................................................................(-4V | or V EE ) to V CC |
| Analog input voltage | .....................................................................V EE - 20V to V CC + 20V |
| Maximum current through any pin ..............................................................................25mA |  |
| Storage temperature range ......................................................................... | -65°C to +150°C |
| Power dissipation (P D ) | ............................................................................................1200mW |
| Lead temperature (soldering, 60 seconds) ................................................................+300°C |  |
| Junction temperature (T J )..........................................................................................+150°C |  |
| Thermal resistance, junction to case ( θ JC )............................................. | See MIL-STD-1835 |
| Thermal resistance, Junction to ambient ( θ JA ) |  |
| Case T.......................................................................................................... | 55°C/W |
| Case TC...................................................................................................... | 108°C/W |

2.1

## 16-channel JFET analog multiplexer

MUX16

Figure 1 - Terminal connections .

| Function |
| - |
| V CC |
| n.c. |
| n.c. |
| S16 |
| S15 |
| S14 |
| S13 |
| S12 |
| S11 |
| S10 |
| S9 |
| GND |
| n.c. |
| A3 |
| A2 |
| A1 |
| A0 |
| Enable |
| S1 |
| S2 |
| S3 |
| S4 |
| S5 |
| S6 |
| S7 |
| S8 |
| V EE |
| Drain |

Figure 2 - Truth Table

| A3 | A2 | A1 | A0 | ENABLE | "ON" Channel |
| - | - | - | - | - | - |
| X | X | X | X | L | None |
| L | L | L | L | H | 1 |
| L | L | L | H | H | 2 |
| L | L | H | L | H | 3 |
| L | L | H | H | H | 4 |
| L | H | L | L | H | 5 |
| L | H | L | H | H | 6 |
| L | H | H | L | H | 7 |
| L | H | H | H | H | 8 |
| H | L | L | L | H | 9 |
| H | L | L | H | H | 10 |
| H | L | H | L | H | 11 |
| H | L | H | H | H | 12 |
| H | H | L | L | H | 13 |
| H | H | L | H | H | 14 |
| H | H | H | L | H | 15 |
| H | H | H | H | H | 16 |

## 4.0 Electrical Table :

| Parameter See notes at end of table | Symbol | Conditions V S = ±15V unless otherwise specified | Sub- group | Limit Min | Limit Max | Units |
| - | - | - | - | - | - | - |
| Positive supply current | I CC |  | 1 |  | 19 | mA |
| Positive supply current | I CC |  | 2, 3 |  | 24 | mA |
| Negative supply current | I EE |  | 1 | -7.0 |  |  |
| Negative supply current | I EE |  | 2, 3 | -8.2 |  |  |
| Digital input current | I IN | V IN = 0.4V to 15V | 1 |  | ±10 | μ A |
| Digital input current | I IN | V IN = 0.4V to 15V | 2, 3 |  | ±20 | μ A |
| Digital "0" enable current | I IN(EN) | V IN(EN) = 0.4V | 1 |  | ±10 |  |
| Digital "0" enable current | I IN(EN) | V IN(EN) = 0.4V | 2, 3 |  | ±20 |  |
| "ON" resistance | R ON | -10V < V S < +10V, I S = 200 μ A | 1 |  | 380 | Ω |
| "ON" resistance | R ON | -10V < V S < +10V, I S = 200 μ A | 2, 3 |  | 500 | Ω |
| "ON" resistance change with | Δ R ON / | -10V < V S < +10V, I S = 200 μ A | 1, 2 |  | 5.0 | % |
| change in source voltage 1/ | Δ V SOURCE |  | 3 |  | 7.0 | % |
| R ON match between switches 4/ | R ON | V S = 0V, I S = 200 μ A | 1, 2 |  | 15 | % |
| R ON match between switches 4/ | MATCH |  | 3 |  | 18 | % |

## MUX16

## 4.0 Electrical Table (Cont'd)

| Parameter See notes at end of table | Symbol | Conditions V S = ±15V unless otherwise specified | Conditions V S = ±15V unless otherwise specified | Sub- group | Limit Min | Limit Max | Units |
| - | - | - | - | - | - | - | - |
| Analog voltage range 1/ | V A |  |  | 1, 2, 3 | ±10 |  | V |
| Source current (OFF) | I S(OFF) | VS = +10V, VD = -10V 3/ | VIL = 0.8V | 1, 3 |  | ±1 | nA |
| Source current (OFF) | I S(OFF) | VS = +10V, VD = -10V 3/ | VIL = 0.7v | 2 |  | ±25 | nA |
| Drain current (OFF) | I D(OFF) | VS = +10V, VD = -10V 3/ | VIL = 0.8V | 1, 3 |  | ±1 | nA |
| Drain current (OFF) | I D(OFF) | VS = +10V, VD = -10V 3/ | VIL = 0.7v | 2 |  | ±75 | nA |
| Leakage current, switch (ON) | I S(ON) + | VS =VD = +10V, VIH = 2V | VS =VD = +10V, VIH = 2V | 1, 3 |  | ±1 | nA |
| Leakage current, switch (ON) | I D(ON) | 3/ | 3/ | 2 |  | ±75 | nA |
| Digitial "0" input voltage 1/ | VIL |  |  | 1, 3 |  | 0.8 | V |
| Digitial "0" input voltage 1/ | VIL |  |  | 2 |  | 0.7 | V |
| Digital "1" input voltage 1/ | VIH |  |  | 1, 2, 3 | 2.0 |  | V |
| Functional testes 2/ |  |  |  | 1, 2, 3 |  |  |  |
| Switching time | t PHL | V S1 = +10V,V S16 = -10V, R L = | V S1 = +10V,V S16 = -10V, R L = | 9 |  | 2.0 | μ S |
| Switching time | t PLH | 10M Ω , C L = 10pF, see fig. 5 &6 | 10M Ω , C L = 10pF, see fig. 5 &6 | 10, 11 |  | 3.5 | μ S |
| Enable delay "ON" | t ON(EN) | V S1 = -10V, C L = 10pF, | V S1 = -10V, C L = 10pF, | 9 |  | 2.0 | μ S |
| Enable delay "ON" | t ON(EN) | R L = 1K Ω , see fig. 6 &7 | R L = 1K Ω , see fig. 6 &7 | 10, 11 |  | 3.0 | μ S |
| Enable delay "OFF" | t OFF(EN) |  |  | 9 |  | 0.5 | μ S |
| Enable delay "OFF" | t OFF(EN) |  |  | 10, 11 |  | 1.0 | μ S |
| Break-before-make delay | t OPEN | VS1 = VS8 = -1V, see fig. 6 &8 | VS1 = VS8 = -1V, see fig. 6 &8 | 9 | 0.2 |  | μ S |

## TABLE I NOTES:

- 1/ Guaranteed, if not tested, to the specified limits
- 2/ Verified by leakage tests
- 3/ Conditions applied to leakage tests insure worst case leakages.
- 4/ RON MATCH specified as a percentage of RAVERAGE where:

<!-- formula-not-decoded -->

1 = i with N = number of channels, Ri = each channel's "ON" resistance.

## 4.1 Electrical Test Requirements :

| Table II | Table II |
| - | - |
| Test Requirements | Subgroups (in accordance with MIL-PRF-38535, Table III) |
| Interim Electrical Parameters | 1 |
| Final Electrical Parameters | 1, 2, 3, 9 1/ 2/ |
| Group A Test Requirements | 1, 2, 3, 9, 10, 11 |
| Group C end-point electrical parameters | 1 2/ |
| Group D end-point electrical parameters | 1 |
| Group E end-point electrical parameters | 1 |

- 1/ PDA applies to Subgroup 1 only. Delta limits are excluded from PDA
- 2/ See table III for delta limits.

## 4.2 Table III. Burn-in test delta limits .

| Table III | Table III | Table III | Table III |
| - | - | - | - |
| TEST TITLE | ENDPOINT LIMIT | DELTA LIMIT | UNITS |
| R ON | 380 | 50 | Ohm |

## 5.0 Life Test/Burn-In Circuit:

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

Figure 5 - Switching time test circuit

<!-- image -->

Figure 6 - Switching time waveforms

<!-- image -->

Figure 7 - Enable delay time test circuit

<!-- image -->

Figure 8 - Break-before-make test circuit

<!-- image -->

## MUX16

| Rev | Description of Change | Date |
| - | - | - |
| A | Initiate | June 30, 2000 |
| B | Change t OPEN from 2.0 μ S min to 0.2 μ S min (typo) | March 21, 2001 |
| C | Update web address. Renumber Figures into sequential order. | Feb. 18, 2002 |
| D | Update web address. Delete burn-in and rad circuits | June 20, 2003 |
| E | Update header/footer &add to 1.0 Scope description | Feb. 22,2008 |

<!-- image -->