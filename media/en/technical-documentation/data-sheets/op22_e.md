<!-- lastmod 2015-01-26 -->
<!-- image -->

## 1.0 SCOPE

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL-PRF-38535 Level V except as modified herein.

The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification. http://www.analog.com/aerospace

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/OP22

- 2.0 Part Number . The complete part number(s) of this specification follow:

Part Number

## Description

OP22-903J

Programmable Micropower Operational Amplifier

## 2.1 Case Outline .

Letter Descriptive designator Case Outline (Lead Finish per MIL-PRF-38535)

J MACY1-X8

8-Lead metal can (TO)

<!-- image -->

OP22 TO-99 (J)

Figure 1 - Terminal connections .

## Programmable Micropower Operational Amplifier

OP22

## 3.0 Absolute Maximum Ratings . (TA = 25°C, unless otherwise noted)

| Supply Voltage ............................................................................................................. ±18V |
| - |
| Power Dissipation.....................................................................................................500mW |
| Differential Input Voltage ............................................................................................ ±30V |
| Input Voltage.................................................................................................Supply Voltage |
| Operating Temperature Range ................................................................... -55°C to +125°C |
| Storage Temperature Range....................................................................... -65°C to +150°C |
| Lead Temperature (Soldering, 60 sec.) .....................................................................+300°C |
| Dice Junction Temperature (T J ) ................................................................. -65°C to +150°C |

## 3.1 Thermal Characteristics:

Thermal Resistance, TO-99 (J) Package Junction-to-Case ( Θ JC) = 45°C/W Max Junction-to-Ambient ( Θ JA) = 150 °C/W Max

## 4.0 Electrical Table :

| TABLE I | TABLE I | TABLE I | TABLE I | TABLE I | TABLE I | TABLE I |
| - | - | - | - | - | - | - |
| Parameter See notes at end of table | Symbol | Conditions Note 1 | Sub- group | Limit Min | Limit Max | Units |
| Input Offset Voltage | V OS |  | 1 2, 3 |  | 300 400 | μ V |
| Input Offset Current | I OS |  | 1 2, 3 |  | 1 1 | nA |
| Input Bias Current | I B | I SET = 1 μ A | 1, 2, 3 |  | ±5 |  |
| Input Voltage Range (Note 2) | IVR | SET | 1 2, 3 | -15 -15 | 13.5 13.2 | V |
| Input Voltage Range (Note 2) |  | V- = 0V, V+ = 5V | 1 2, 3 | 0 0 | 3.5 3.2 |  |
| Common-Mode Rejection | CMR |  | 1 | 100 |  | dB |
| Common-Mode Rejection |  | I SET = 1 μ A | 2, 3 | 80 |  |  |
| Common-Mode Rejection |  | I SET = 10 μ A | 2, 3 | 90 |  |  |
| Power Supply Rejection Ratio (Note 3) (No Load) | PSRR | V S = ±1.5V, ±15V Or V- = 0V, V+ = 3V to 30V | 1 2, 3 |  | 6 10 | μ V/V |
| Output Voltage Swing | V O | V S = ±1.5V, R L = 100K Ω , I SET = 1 μ A | 1 2, 3 | ±0.8 ±0.65 |  | V |
| Output Voltage Swing |  | V S = ±1.5V, R L = 10K Ω , I SET = 10 μ A | 1 2, 3 | ±0.8 ±0.65 |  |  |
| Output Voltage Swing |  | R L = 100K Ω , I SET = 1 μ A | 1 2, 3 | ±14.0 ±13.6 |  |  |
| Output Voltage Swing |  | R L = 10K Ω , I SET = 10 μ A | 1 2, 3 | ±14.0 ±13.6 |  |  |
| Large-Signal Voltage Gain | A VO | V O = ±10V, R L = 100K Ω , I SET = 1 μ A | 1 2, 3 | 1000 200 |  | V/mV |
| Large-Signal Voltage Gain |  | V O = ±10V, R L = 10K Ω , I SET = 10 μ A | 1 2, 3 | 1000 500 |  |  |

| Parameter See notes at end of table | Symbol | Conditions Note 1 | Sub- group | Limit Min | Limit Max | Units |
| - | - | - | - | - | - | - |
| Supply Current | I SY | V S = ±1.5V, I SET = 1 μ A | 1 2, 3 |  | 12.5 14 | μ A |
|  |  | I SET = 1 μ A | 1 2, 3 |  | 17 18 |  |
|  |  | V S = ±1.5V, I SET = 10 μ A | 1 2, 3 |  | 125 140 |  |
|  |  | I SET = 10 μ A | 1 2, 3 |  | 170 180 |  |

## NOTES:

- 1 VS = ±15V, RS = 50 Ω, VCM = 0V , Ι SET = 1μΑ or 10μΑ, Unless otherwise specified.
- 2 IVR is defined as the VCM range used for the CMR test.
- 3 VCM = 1.5V for Single Supply Test

## 4.1 Electrical Test Requirements :

| Table II | Table II |
| - | - |
| Test Requirements | Subgroups (in accordance with MIL-PRF-38535, Table III) |
| Interim Electrical Parameters | 1 |
| Final Electrical Parameters | 1, 2, 3, 4, 5, 6 1/ 2/ |
| Group ATest Requirements | 1, 2, 3, 4, 5, 6 |
| Group C end-point electrical parameters | 1 2/ |
| Group D end-point electrical parameters | 1 |
| Group E end-point electrical parameters | 1 |

- 1/ PDA applies to Subgroup 1. Delta's excluded from PDA.
- 2/ See Table III for delta parameters. See table I for conditions.

## 4.2 Table III. Burn-in test delta limits .

| Table III | Table III | Table III | Table III | Table III |
| - | - | - | - | - |
| TEST TITLE | BURN-IN ENDPOINT | LIFETEST ENDPOINT | DELTA LIMIT | UNITS |
| V OS 1/ | 300 | 375 | ±75 | μ V |
| I B 1/ | 5 | 6.5 | 1.5 | nA |
| I B 2/ | 30 | 36 | 6.0 | nA |

1/  ISET = 1

<!-- formula-not-decoded -->

2/   ISET = 10 μ A

## 5.0 Life Test/Burn-In Circuit:

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

| Rev | Description of Change | Date |
| - | - | - |
| A | Initiate | July 24, 2000 |
| B | Update web address | Feb. 18, 2002 |
| C | Update web address. Add note 1 to VOS on Table III. Delete BI circuits. | May 29, 2003 |
| D | Update package offering. | Oct. 10, 2007 |
| E | Update header/footer &add to 1.0 scope description. | Feb. 15,2008 |

<!-- image -->