<!-- lastmod 2018-03-02 -->
<!-- image -->

## Enhanced Product

## FEATURES

Broadband frequency range: 0.1 GHz to 8 GHz Nonreflective 50 Ω design Low insertion loss: 1.7 dB at 6 GHz High isolation: 36 dB at 6 GHz High input linearity at 250 MHz to 8 GHz P1dB: 28 dBm typical IP3: 44 dBm typical Integrated 2 to 4 line decoder 16-lead, 3 mm × 3 mm LFCSP package ESD HBM rating: 250 V (Class 1A)

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC

standard) Military temperature range (-55°C to +125°C) Controlled manufacturing baseline One assembly/test site Product change notification Qualification data available on request

## APPLICATIONS

Broadband telecommunications systems Fiber optics Switched filter banks Wireless Infrastructure below 8 GHz

## GENERAL DESCRIPTION

The HMC344ATCPZ-EP is a broadband, nonreflective, singlepole, four-throw (SP4T) switch manufactured using a gallium arsenide (GaAs) metal semiconductor field effect transistor (MESFET) process. This switch offers high isolation, low insertion loss, and on-chip termination of the isolated ports.

The switch operates with a negative supply voltage (VEE) range of -5 V to -3 V and requires two negative logic control voltages.

## 0.1 GHz to 8 GHz, GaAs, Nonreflective, SP4T Switch

[HMC344ATCPZ-EP](http://www.analog.com/HMC344ALP3E?doc=HMC344ATCPZ-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

HMC344ATCPZ-EP

<!-- image -->

The HMC344ATCPZ-EP includes an on-chip, binary two-line to four-line decoder that provides logic control from two logic input lines.

The HMC344ATCPZ-EP comes in a 3 mm × 3 mm, 16-lead LFCSP package and operates from a 0.1 GHz to 8 GHz frequency range.

Additional application and technical information can be found in the HMC344ALP3E data sheet.

## [HMC344ATCPZ-EP](http://www.analog.com/HMC344ALP3E?doc=HMC344ATCPZ-EP.pdf)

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

## REVISION HISTORY

3/2018-Revision 0: Initial Version

## Enhanced Product

| ESD Caution...................................................................................4 |
| - |
| Pin Configuration and Function Descriptions..............................5 |
| Interface Schematics .....................................................................6 |
| Typical Performance Charcteristics ................................................7 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

VEE = -3 V or -5 V , control voltage (VCTL) = 0 V or VEE, case temperature (TCASE) = 25°C, 50 Ω system, unless otherwise noted.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| FREQUENCYRANGE | f |  | 0.1 |  | 8 | GHz |
| INSERTION LOSS |  |  |  |  |  |  |
| Between RFC and RF1 to RF4 (On) |  | 0.1 GHz to 2 GHz |  | 1.4 | 2.0 | dB |
|  |  | 2 GHz to 4 GHz |  | 1.4 | 2.0 | dB |
|  |  | 4 GHz to 6 GHz |  | 1.7 | 2.2 | dB |
|  |  | 6 GHz to 8 GHz |  | 2.1 | 2.5 | dB |
| ISOLATION |  |  |  |  |  |  |
| Between RFC and RF1 to RF4 (Off) |  | 0.1 GHz to 2 GHz | 39 | 43 |  | dB |
|  |  | 2 GHz to 4 GHz | 33 | 37 |  | dB |
|  |  | 4 GHz to 6 GHz | 32 | 36 |  | dB |
|  |  | 6 GHz to 8 GHz | 28 | 32 |  | dB |
| RETURN LOSS |  |  |  |  |  |  |
| RFC and RF1 to RF4 (On) |  | 0.1 GHz to 2 GHz | 12 | 16 |  | dB |
|  |  | 2 GHz to 4 GHz | 12 | 16 |  | dB |
|  |  | 4 GHz to 6 GHz | 11 | 16 |  | dB |
|  |  | 6 GHz to 8 GHz | 6 | 11 |  | dB |
| RF1 to RF4 (Off) |  | 0.1 GHz to 8 GHz | 11 | 16 |  | dB |
| SWITCHING |  |  |  |  |  |  |
| Rise and Fall Time | t RISE , t FALL | 10% to 90% of radio frequency (RF) output |  | 35 |  | ns |
| On and Off Time | t ON , t OFF | 50%V CTL to 90% of RF output |  | 75 |  | ns |
| INPUT LINEARITY 1 |  | f = 250 MHz to 8 GHz |  |  |  |  |
| 1 dB Power Compression | P1dB | V EE = -5V | 23 | 28 |  | dBm |
|  |  | V EE = -3V |  | 25 |  | dBm |
| Third-Order Intercept | IP3 | 10 dBmper tone, 1 MHz spacing |  |  |  |  |
|  |  | V EE = -5V | 40 | 44 |  | dBm |
|  |  | V EE = -3V |  | 44 |  | dBm |
| SUPPLY |  | V EE pin |  |  |  |  |
| Voltage | V EE |  | -5 |  | -3 | V |
| Current | I EE |  |  | 2.5 | 6 | mA |
| DIGITALCONTROLINPUTS |  | CTLAand CTLB pins |  |  |  |  |
| Voltage | V CTL |  |  |  |  |  |
| Low | V INL | V EE = -5V | -3 |  | 0 | V |
|  |  | V EE = -3V | -1 |  | 0 | V |
| High | V INH | V EE = -5V | -5 |  | -4.2 | V |
|  |  | V EE = -3V | -3 |  | -2.2 | V |
| Current | I CTL |  |  |  |  |  |
| Low | I INL |  |  | 40 |  | µA |
| High | I INH |  |  | 0.10 |  |  |
| OPERATINGTEMPERATURE |  |  |  |  |  | µA |
|  |  |  | -55 |  | +125 | °C |

1  Input linearity performance degrades at frequencies less than 250 MHz.

## ABSOLUTE MAXIMUM RATINGS

For recommended operating conditions, see Table 1.

## Table 2.

| Parameter | Rating |
| - | - |
| Negative Supply Voltage (V EE ) | -7V |
| Digital Control Input Voltage Range RF Input Power (See Figure 2) f = 250 MHz to 8 GHz, T CASE = 85°C | V EE - 0.5V to +1V |
| V EE = -5V Through Path | 31 dBm |
| Terminated Path Hot Switching | 26.5dBm |
| V EE = -3V | 22 dBm |
| Through Path Terminated Path | 28 dBm |
| Hot Switching Temperature Junction, T J | 23.5dBm 19dBm |
| Storage | 150°C -65°C to +150°C |
| Reflow |  |
| Junction to Case Thermal Resistance, θ JC Through Path |  |
|  | 260°C |
|  | 107°C/W |
| Terminated Path Electrostatic Discharge (ESD) Sensitivity | 137°C/W |
| Human Body Model (HBM) |  |
|  | 250V (Class 1A) |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Figure 2. Maximum Input Power vs. Case Temperature Plot

<!-- image -->

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | RF4 | RF4 Port. This pin is dc-coupled and matched to 50 Ω.Adc blocking capacitor is required if the RF line potential does not equal 0V dc. |
| 2, 3, 10, 11, 13 | NIC | Not Internally Connected. These pins are not connected internally; however, all data shown in this data sheet is measured when these pins are connected to the RF/dc ground externally. |
| 4 | RF3 | RF3 Port. This pin is dc-coupled and matched to 50 Ω.Adc blocking capacitor is required if the RF line potential does not equal 0V dc. |
| 5, 14, 16 | GND | Ground. These pins connect to the RF/dc ground of the PCB. |
| 6 | V EE | Negative Supply Voltage Pin. |
| 7 | CTLB | Control Input 2 Pin. See Table 4 for the control voltage truth table. |
| 8 | CTLA | Control Input 1 Pin. See Table 4 for the control voltage truth table. |
| 9 | RF2 | RF2 Port. This pin is dc-coupled and matched to 50 Ω.Adc blocking capacitor is required if the RF line potential does not equal 0V dc. |
| 12 | RF1 | RF1 Port. This pin is dc-coupled and matched to 50 Ω.Adc blocking capacitor is required if the RF line potential does not equal 0V dc. |
| 15 | RFC | RF CommonPort.This pin is dc-coupled and matched to 50 Ω.Adc blocking capacitor is required if the RF line potential does not equal 0V dc. |
|  | EPAD | Exposed Pad. The exposed pad must be connected to the RF/dc ground of the PCB. |

## Table 4. Control Voltage Truth Table

| Digital Control Input | Digital Control Input | RF Paths | RF Paths | RF Paths | RF Paths |
| - | - | - | - | - | - |
| CTLA | CTLB | RFC to RF1 | RFC to RF2 | RFC to RF3 | RFC to RF4 |
| High | High | Insertion loss (on) | Isolation (off) | Isolation (off) | Isolation (off) |
| Low | High | Isolation (off) | Insertion loss (on) | Isolation (off) | Isolation (off) |
| High | Low | Isolation (off) | Isolation (off) | Insertion loss (on) | Isolation (off) |
| Low | Low | Isolation (off) | Isolation (off) | Isolation (off) | Insertion loss (on) |

## [HMC344ATCPZ-EP](http://www.analog.com/HMC344ALP3E?doc=HMC344ATCPZ-EP.pdf)

## INTERFACE SCHEMATICS

<!-- image -->

Figure 4. RFC and RF1 to RF4 Interface Schematic

Figure 5. CTLA and CTLB Interface Schematic

<!-- image -->

Figure 6. VEE Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARCTERISTICS

<!-- image -->

Figure 7. Insertion Loss vs. Frequency at Various Temperatures, Between RFC and RF1

Figure 8. Input Compression vs. Frequency at Various Temperatures, VEE = -5 V

<!-- image -->

Figure 9. Input Compression vs. Frequency at Various Temperatures, VEE = -3 V

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

02-23-2017-A

Figure 10. 16-Lead Lead Frame Chip Scale Package [LFCSP] 3 mm × 3 mm Body and 0.85 mm Package Height (CP-16-51)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC344ATCPZ-EP-PT | -55°C to +125°C | 16-Lead Lead Frame Chip Scale Package [LFCSP] | CP-16-51 |
| HMC344ATCPZ-EP-R7 | -55°C to +125°C | 16-Lead Lead Frame Chip Scale Package [LFCSP] | CP-16-51 |

## ORDERING GUIDE

1  All models are RoHS compliant parts.

<!-- image -->