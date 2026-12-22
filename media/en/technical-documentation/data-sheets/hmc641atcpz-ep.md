<!-- lastmod 2017-11-07 -->
<!-- image -->

## Enhanced Product

## FEATURES

Broadband frequency range: 0.1 GHz to 20 GHz Nonreflective 50 Ω design Low insertion loss: 3.0 dB up 20 GHz High isolation: 40 dB up 20 GHz High input linearity at 250 MHz to 20 GHz P1dB: 24 dBm typical, VSS = -5 V IP3: 41 dBm typical High power handling, VSS = -5 V 26.5 dBm through path 23 dBm terminated path Integrated 2 to 4 line decoder 24-lead, 4 mm × 4 mm LFCSP ESD sensitivity, HBM: 250 V (Class 1A)

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Test instrumentation

Microwave radios and very small aperture terminals (VSATs) Military radios, radars, and electronic counter measures (ECMs) Broadband telecommunications systems

## GENERAL DESCRIPTION

The HMC641ATCPZ-EP is a general-purpose, nonreflective, single-pole, four-throw (SP4T) switch manufactured using a gallium arsenide (GaAs) process. This switch offers high isolation, low insertion loss, and on-chip termination of the isolated ports.

The switch operates with a negative supply voltage range of -5 V to -3 V and requires two negative logic control voltages.

## 0.1 GHz to 20 GHz, GaAs,

## Nonreflective, SP4T Switch

[HMC641ATCPZ-EP](http://www.analog.com/HMC641ALP4E?doc=HMC641ATCPZ-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM HMC641ATCPZ-EP

Figure 1.

<!-- image -->

The HMC641ATCPZ includes an on-chip, binary 2 to 4 line decoder that provides logic control from two logic input lines.

The HMC641ATCPZ comes in a 24-lead, 4 mm × 4 mm LFCSP and operates from 0.1 GHz to 20 GHz.

Additional application and technical information can be found in the HMC641ALP4E data sheet.

## [HMC641ATCPZ-EP](http://www.analog.com/HMC641ALP4E?doc=HMC641ATCPZ-EP.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Power Derating Curves................................................................ 4 |

## REVISION HISTORY

## 11/2017-Rev. 0 to Rev. A

Changes to Reflow (MSL3 Rating) Parameter, Table 2  ................ 4

Changes to Ordering Guide ............................................................ 8

8/2017-Revision 0: Initial Version

## Enhanced Product

| ESD Caution...................................................................................4 |
| - |
| Pin Configuration and Function Descriptions..............................5 |
| Interface Schematics .....................................................................5 |
| Truth Table .....................................................................................6 |
| Typical Performance Charcteristics ................................................7 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

VSS = -3 V or -5 V, control voltage (VCTRL) = 0 V or VSS, case temperature (TCASE) = 25°C, and 50 Ω system, unless otherwise noted.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE | f |  | 0.1 |  | 20 | GHz |
| INSERTION LOSS |  |  |  |  |  |  |
| Between RFC and RF1 to RF4 (On) |  | 0.1 GHz to 12 GHz |  | 2.0 |  | dB |
|  |  | 12 GHz to 20 GHz |  | 3.0 |  | dB |
| ISOLATION |  |  |  |  |  |  |
| Between RFC and RF1 to RF4 (Off) |  | 0.1 GHz to 12 GHz | 30 | 42 |  | dB |
|  |  | 12 GHz to 20 GHz | 30 | 40 |  | dB |
| RETURN LOSS |  |  |  |  |  |  |
| RFC and RF1 to RF4 (On) |  | 0.1 GHz to 12 GHz |  | 18 |  | dB |
|  |  | 12 GHz to 20 GHz |  | 17 |  | dB |
| RF1 to RF4 (Off) |  | 0.1 GHz to 20 GHz |  | 13 |  | dB |
| SWITCHING |  |  |  |  |  |  |
| Rise Time and Fall Time | t RISE , t FALL | 10% to 90% of radio frequency (RF) output |  | 30 |  | ns |
| OnTime and Off Time | t ON , t OFF | 50%V CTRL to 90% of RF output |  | 100 |  | ns |
| INPUT LINEARITY 1 |  | 250 MHz to 20 GHz |  |  |  |  |
| 1 dB Power Compression | P1dB | V SS = -5V | 20 | 24 |  | dBm |
|  |  | V SS = -3V |  | 22 |  | dBm |
| Third-Order Intercept | IP3 | 10dBmpertone, 1MHzspacing |  | 41 |  | dBm |
|  |  | V SS = -5V |  |  |  |  |
|  |  | V SS = -3V |  | 41 |  | dBm |
| SUPPLY |  | V SS pin |  |  |  |  |
| Voltage | V SS |  | -5 |  | -3 | V |
| Current | I SS |  |  | 1.7 | 5 | mA |
| DIGITAL CONTROL INPUTS |  | CTRLA and CTRLB pins |  |  |  |  |
| Voltage | V CTRL |  |  |  |  |  |
| Low | V INL | V SS = -5V | -3 |  | 0 | V |
|  |  | V SS = -3V | -1 |  | 0 | V |
| High | V INH | V SS = -5V | -5 |  | -4.2 | V |
|  |  | V SS = -3V | -3 |  | -2.2 | V |
| Current | I CTRL |  |  |  |  |  |
| Low | I INL |  |  | 30 |  | µA |
| High | I INH |  |  | 0.5 |  | µA |

1  Input linearity performance degrades at frequencies less than 250 MHz.

## ABSOLUTE MAXIMUM RATINGS

For recommended operating conditions, see Table 1.

Table 2.

| Parameter | Rating |
| - | - |
| Negative Supply Voltage (V SS ) | -7V |
| Digital Control Input Voltage RF 1 | V SS - 0.5V to + 1V |
| Input Power (f = 250MHz to 20 GHz, T CASE = 85°C) V SS = -5V Through Path Terminated Path Hot Switching | 26.5dBm 23dBm 20dBm |
| Through Path Terminated Path Hot Switching | 21dBm |
| V SS = -3V | 20dBm 17dBm |
| Temperature |  |
| Junction, T J Case, T CASE | 150°C |
| Storage Reflow (MSL3 Rating) 2 | -55°C to +125°C |
| to Case Thermal Resistance, | -65°C to +150°C 260°C |
| Junction θ JC Through Path |  |
|  | 201°C/W |
| Terminated Path | 321°C/W |
| Electrostatic Discharge (ESD) Human Body Model (HBM) |  |
| Sensitivity | 250V (Class |
|  | 1A) |

1 For power derating at frequencies less than 250 MHz, see Figure 2, and for the maximum input power vs. the case temperature, see Figure 3.

2  See the Ordering Guide section.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## POWER DERATING CURVES

Figure 2 shows power derating vs. frequency at &lt;250 MHz, and Figure 3 shows the maximum power dissipation vs. the case temperature.

Figure 2. Power Derating at Frequencies Less than 250 MHz

<!-- image -->

Figure 3. Maximum Input Power vs. Case Temperature (TCASE)

<!-- image -->

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

16174-004

<!-- image -->

## Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 5, 6, 13, 18 | NIC | Not Internally Connected. The pins are not connected internally; however, all data shown in this data sheet is measured with these pins connected to RF/dc ground externally. |
| 2, 4, 7, 9, 10, 12, 17, 19, 21, 22, 24 | GND | Ground. These pins must be connected to the RF/dc ground of the printed circuit board (PCB). |
| 3 | RFC | RF CommonPort.This pin is dc-coupled and matched to 50 Ω. A dc blocking capacitor is required if the RF line potential is not equal to 0V dc. See Figure 5 for the interface schematic. |
| 8 | RF4 | RF4 Port. This pin is dc-coupled and matched to 50 Ω.A dc blocking capacitor is required if the RF line potential is not equal to 0V dc. See Figure 5 for the interface schematic. |
| 11 | RF3 | RF3 Port. This pin is dc-coupled and matched to 50 Ω.A dc blocking capacitor is required if the RF line potential is not equal to 0V dc. See Figure 5 for the interface schematic. |
| 14 | V SS | Negative Supply Voltage Pin. See Figure 6 for the interface schematic. |
| 15 | CTRLB | Control Input 2 Pin. See Table 4 for the control voltage truth table. See Figure 6 for the interface schematic. |
| 16 | CTRLA | Control Input 1 Pin. See Table 4 for the control voltage truth table. See Figure 6 for the interface schematic. |
| 20 | RF2 | RF2 Port. This pin is dc-coupled and matched to 50 Ω.A dc blocking capacitor is required if the RF line potential is not equal to 0V dc. See Figure 5 for the interface schematic. |
| 23 | RF1 | RF1 Port. This pin is dc-coupled and matched to 50 Ω.A dc blocking capacitor is required if the RF line potential is not equal to 0V dc. See Figure 5 for the interface schematic. |
|  | EPAD | Exposed Pad. The exposed pad must be connected to the RF/dc ground of the PCB. |

## INTERFACE SCHEMATICS

Figure 5. RFC to RF4 Interface Schematic

<!-- image -->

Figure 6. CTRLA, CTRLB, and VSS Interface Schematic

<!-- image -->

## [HMC641ATCPZ-EP](http://www.analog.com/HMC641ALP4E?doc=HMC641ATCPZ-EP.pdf)

## TRUTH TABLE

Table 4. Control Voltage Truth Table

| Digital Control Input | Digital Control Input | RF Paths | RF Paths | RF Paths | RF Paths |
| - | - | - | - | - | - |
| CTRLA | CTRLB | RFC to RF1 | RFC to RF2 | RFC to RF3 | RFC to RF4 |
| High | High | Insertion loss (on) | Isolation (off) | Isolation (off) | Isolation (off) |
| Low | High | Isolation (off) | Insertion loss (on) | Isolation (off) | Isolation (off) |
| High | Low | Isolation (off) | Isolation (off) | Insertion loss (on) | Isolation (off) |
| Low | Low | Isolation (off) | Isolation (off) | Isolation (off) | Insertion loss (on) |

## TYPICAL PERFORMANCE CHARCTERISTICS

Figure 7. Insertion Loss Between RFC and RF1 vs. Frequency for Various Temperatures

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

Dimensions shown in millimeters

| Model 1 | Temperature Range | MSL Rating 2 | Package Description | Package Option |
| - | - | - | - | - |
| HMC641ATCPZ-EP-PT | -55°C to +125°C | MSL3 | 24-Lead Lead Frame Chip Scale Package [LFCSP] | CP-24-22 |
| HMC641ATCPZ-EP-RL7 | -55°C to +125°C | MSL3 | 24-Lead Lead Frame Chip Scale Package [LFCSP] | CP-24-22 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

2  See the Absolute Maximum Ratings section.

<!-- image -->

10-04-2016-A