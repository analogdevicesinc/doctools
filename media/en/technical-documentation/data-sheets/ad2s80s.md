<!-- lastmod 2018-02-16 -->
Friday, Apr 4, 2008 10:41 AM /

<!-- image -->

## 1.0 SCOPE

.

Letter     Descriptive designator

GDIP2-T40

Case Outline (Lead Finish per MIL-PRF-38535)

40-Lead ceramic dual-in-line package (SIDEBRAZED)

| 3.0 | Absolute Maximum Ratings . (T A = 25°C, unless otherwise noted) |
| - | - |
|  | +VS to GND 1, 2 ...............................................................................................................+14V |
|  | -VS to GND 1, 2 ................................................................................................................-14V 2 |
|  | +VL to GND ...................................................................................................................+VS |
|  | Digital Input Voltage to GND 2 .......................................................................... -0.4V to +VL |
|  | Demod I/P ...........................................................................................................+14V to -VS |
|  | Integrator I/P........................................................................................................+14V to -VS |
|  | VCO Input ..........................................................................................................+14V to -VS 3, 4 |
|  | VREF to GND ...............................................................................................+14V to -VS |
|  | Analog Input Voltage (SIN, COS) to GND.......................................................+14V to -VS |
|  | Power Dissipation .................................................................................................... 860mW |
|  | Storage Temperature Range........................................................................-65°C to +150°C |
|  | Operating Temperature Range ...................................................................-55°C to +125°C Junction Temperature (T J )..........................................................................+150°C |

1

The device should be powered up as follows: -VS should be applied before or simultaneously with the +VS. VL can be applied at any time with respect to +VS and -VS.

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL-PRF-38535 Level V except as modified herein. The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification. http://www.analog.com/aerospace This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/AD2S80 2.0 Part Number . The complete part number(s) of this specification follow: Part Number Description AD2S80-703D Variable Resolution Resolver-to-Digital Converter 2.1 Case Outline D 3.0 Absolute Maximum Ratings . (TA = 25°C, unless otherwise noted) OBSOLETE

2

3

4

## Variable Resolution Resolver-to-Digital Converter

AD2S80

GND refers to ANALOG GND; ANALOG GND must be externally connected to DIGITAL GND.

SIGNAL GND is internally connected to ANALOG GND.

SIN, COS, and REF input voltage may be present without +VS, -VS, or +VL.

## 3.1 Thermal Characteristics:

Thermal Resistance, D (sidebrazed) Package Junction-to-Case ( Θ JC) = 11°C/W Max Junction-to-Ambient ( Θ JA) = 48°C/W Max

## 3.2 Functional Block Diagram:

<!-- image -->

## 3.3 Terminal Assignments:

OBSOLETE

<!-- image -->

## 4.0 Electrical Table : (See notes at end of table)

| Table I | Table I | Table I | Table I | Table I | Table I | Table I |
| - | - | - | - | - | - | - |
| Parameter | Symbol | Conditions 1/ | Sub- group | Limit Min | Limit Max | Units |
| Angular Accuracy 2/ |  | V S = ±10.8V, SCI=SC2=High V S = ±13.2V, SC1=SC2=High 16 bit resolution | 1, 2, 3 |  | ±8 | Arc mins |
| Missing Codes 2/ |  | V S = ±10.8V, SCI=SC2=High V S = ±13.2V, SC1=SC2=High 16 bit resolution | 1 2, 3 |  | ±4 ±6 | Codes |
| Total effective angular offset |  | Output data nulled by application of offset current to integrator input | 1, 2, 3 |  | ±800 | nA |
| Integrator output range |  | 1 mA load | 1, 2, 3 | ±8 |  | V |
| Integrator output range |  | ±V S = 10.8V, 1 mA load | 1, 2, 3 | ±7 |  | V |
| Demod O/P Scaling 2/ |  |  | 1, 2, 3 | 90 | 110 | nA/Bit |
| VCO Maximum Rate |  |  | 4, 5, 6 |  | 1.0 | MHz |
| VCO Gain Scaling |  | Measured with VCO input, Current of ±10 µ A | 4, 5, 6 | 7110 | 8690 | Hz/ µ A |
| VCO Linearity 6/ |  | VCO measured at 10 points over the frequency range 0 to 1MHz OBSOLETE | 4, 5, 6 |  | ±3 | % |
| VCO Total Effective Offset |  | Measured with 68K Ω Input R | 1, 2 3 |  | 380 400 | nA |
| Digital Inputs High Voltage 3/ | V IH | ±V S = 10.8V | 1, 2, 3 | 2.0 |  | V |
| Digital Inputs Low Voltage 3/ | V IL | ±V S = 13.2V | 1, 2, 3 |  | 0.8 |  |
| Digital Inputs High Current 3/ | I IH | ±V S = 13.2V, V L = 5.5V V IH = 5.5V | 1, 2, 3 |  | ±100 | µ A |
| Digital Inputs Low Current 3/ | I IL | ±V S = 13.2V, V L = 5.5V V IL = 0V | 1, 2, 3 |  | ±100 |  |
| Digital Inputs Low Voltage 4/ | V IL | ENABLE = HIGH | 1, 2, 3 |  | 1.0 | V |
| Digital Inputs Low Current 4/ | I IL | ENABLE = HIGH | 1, 2, 3 | -400 |  | µ A |
| Digital Outputs High Voltage 5/ | V OH | V L = 4.5V, I OH = 100 µ A | 1, 2, 3 | 2.4 |  | V |
| Digital Outputs Low Voltage 5/ | V OL | V L = 5.5V, I OL = 1.2mA | 1, 2, 3 |  | 0.4 |  |
| High Level Three State Leakage Current | I OZH | V OH = 5.0V, V L = 5.5V | 1, 2, 3 |  | ±100 | µ A |
| Low level Three State Leakage Current | I OZL | V OL = 0V, V L = 5.5V | 1, 2, 3 |  | ±100 |  |
| Busy Pulse Width | t BUSY |  | 9, 10, 11 | 200 | 600 | nS |
| Power Supply Current | +I S | ±V S = ±13.2V | 1, 2, 3 |  | 30 | mA |
| Power Supply Current | -I S |  | 1, 2, 3 | -30 |  |  |
| Power Supply Current | +I L | V L = 5.5V | 1, 2, 3 |  | 1.5 |  |

- 2/ VSIN, VCOS = 2 VRMS Maximum at 5KHz, VREF = 2 VRMS at 5KHz.
- 3/ DB1-DB16, INHIBIT , ENABLE , BYTE SELECT
- 4/ Digital inputs SC1, SC2, DATA LOAD are internally pulled up to +VS.
- 5/ DB1-DB16, RIPPLE CLOCK, DIRECTION.
- 6/ VCO linearity is expressed as % (percentage) of reading.

## 4.1 Electrical Test Requirements :

| Table II | Table II |
| - | - |
| Test Requirements | Subgroups (in accordance with MIL-PRF-38535, Table III) |
| Interim Electrical Parameters | 1, 4, 9 |
| Final Electrical Parameters | 1, 2, 3, 4, 5, 6, 9, 10, 11 1/ |
| Group A Test Requirements | 1, 2, 3, 4, 5, 6, 9, 10, 11 |
| Group C end-point electrical parameters | 1, 4, 9 |
| Group D end-point electrical parameters | 1, 4, 9 |
| Group E end-point electrical parameters | Not applicable |

1/ PDA applies to Subgroup 1. 5.0 Life Test/Burn-In Circuit: 5.1 HTRB is not applicable for this drawing. 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B. 5.3 Steady state life test is per MIL-STD-883 Method 1005. OBSOLETE

| AD2S80 |
| - |

OBSOLETE

| Rev | Description of Change | Date |
| - | - | - |
| A | Initiate | Oct. 12, 2000 |
| B | Update web address | Feb. 7, 2002 |
| C | Add subgroups 4, 5, 6, 9, 10, 11 to table II | Mar. 19, 2002 |
| D | Update web address. Delete burn-in circuit. | June 26, 2003 |
| E | Update header/footer and add to 1.0 Scope description. | March 11, 2008 |
| F | Add Junction Temperature (T J )....+150°C to section 3.0-Absolute Max. Ratings | April 3, 2008 |

© 2008 Analog Devices, Inc. All rights reserved. Trademarks and

registered trademarks

companies.

Printed in the U.S.A.

are the property of their respective

3/08

<!-- image -->