<!-- lastmod 2016-09-11 -->
<!-- image -->

Data Sheet

## FEATURES

7 dB typical insertion loss Single positive control line 50 dB typical isolation Input third-order intercept (IP3): 40 dBm CMOS-compatible control Nonreflective topology Hermetically sealed module Field replaceable K-type connectors Operating temperature: -55°C to +85°C

## APPLICATIONS

Base station infrastructure Fiber optics and broadband telecommunications Microwave radios and VSATs Military radios, radars, and electronic counter measures (ECM) Test instrumentation

## GENERAL DESCRIPTION

The HMC-C583 is a 0.1 GHz to 40 GHz, gallium arsenide (GaAs), pseudomorphic high electron mobility transfer (pHEMT), IC single-pole, single-throw (SPST) switch housed in a miniature hermetic module. This wideband switch features 7 dB typical insertion loss, 50 dB typical isolation, and 40 dBm input IP3.

## 0.1 GHz to 40 GHz, SPST Switch

[HMC-C583](http://www.analog.com/HMC-C583?doc=HMC-C583.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The switching on/off time is 10 ns typical. A single control voltage input, toggled between 0 V and 5 V , selects the switch state. Removable K-type connectors can be detached to allow direct connection of the input/output pins of the module to a microstrip or coplanar circuit.

## HMC-C583

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| ESD Caution.................................................................................. 4 |

## REVISION HISTORY

9/2016-Revision 0: Initial Version

| Pin Configuration and Function Descriptions..............................5 |
| - |
| Interface Schematics .....................................................................5 |
| Typical Performance Characteristics ..............................................6 |
| Theory of Operation .........................................................................7 |
| Applications Information.................................................................8 |
| Outline Dimensions..........................................................................9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS

VDD = 5 V, VCTL = 0 V or 5 V , TA = 25°C, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| INSERTION LOSS |  |  | 7 | 10 | dB | 0.1 GHz to 40 GHz |
| ISOLATION |  |  |  |  |  | Includes insertion loss |
|  |  | 40 | 50 |  | dB | 0.1 GHz to 40 GHz |
| INPUT POWER FOR 0.1 dB COMPRESSION | P0.1dB |  |  |  |  |  |
|  |  |  | 5 |  | dBm | 0.1 GHz to 0.5 GHz |
|  |  |  | 21 |  | dBm | 0.5 GHz to 40 GHz |
| INPUTTHIRD-ORDER INTERCEPT | IP3 |  |  |  |  |  |
|  |  |  | 20 |  | dBm | 0.1 GHz to 2 GHz |
|  |  |  | 40 |  | dBm | 2 GHz to 40 GHz |
| RETURN LOSS |  |  | 10 |  | dB | 0.1 GHz to 40 GHz |
| SUPPLY INPUT | V DD | 4.5 | 5 | 5.5 | V |  |
| CONTROL INPUTS |  |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |  |
| High | V INH |  | 3.5 toV DD |  | V |  |
| Low | V INL |  | 0 to 1.5 |  | V |  |
| Input Current | I IN |  | ±20 |  | µA | V IN = 0V orV DD |
| SWITCHING CHARACTERISTICS |  |  |  |  |  |  |
| Rise Time/Fall Time | t RISE /t FALL |  | 1 |  | ns | 10%/90% radio frequency (RF) |
| OnTime/Off Time | t ON /t OFF |  | 10 |  | ns | 50%VCTL to 10%/90% RF |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Supply Input (V DD ) | 5.8V |
| Control Voltage (VCTL) | V DD ± 0.5V |
| RF Input Power |  |
| 0.1 GHz to 0.5 GHz | 5dBm |
| 0.5 GHz to 2 GHz | 18dBm |
| 2 GHz to 40 GHz | 25dBm |
| Hot Switch Power Level |  |
| 0.1 GHz to 0.5 GHz | 3dBm |
| 0.5 GHz to 2 GHz | 16dBm |
| 2 GHz to 40 GHz | 23dBm |
| Operating Temperature Range | -55°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| ESD Rating, Human Body Model (HBM) | Class 1A (>250 V) |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | RF1 | RF Input/Output 1. This pin is dc-coupled and matched to 50 Ω. Blocking capacitors are required if the RF line potential is not equal to 0V dc. |
| 2 | V DD | Positive Supply Voltage, 5V DC. |
| 3 | VCTL | Control Pin. |
| 4 | GND | Power Supply Ground. |
| 5 | RF2 | RF Input/Output 2. This pin is dc-coupled and matched to 50 Ω. Blocking capacitors are required if the RF line potential is not equal to 0V dc. |

## INTERFACE SCHEMATICS

Figure 5. VCTL Interface Schematic

<!-- image -->

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 6. Insertion Loss vs. Frequency at Various Temperatures

<!-- image -->

Figure 7. Isolation vs. Frequency at Various Temperatures

<!-- image -->

Figure 8. Input 0.1 dB Compression (Low Frequency)

<!-- image -->

Figure 9. Return Loss vs. Frequency at Various Temperatures for RF1, RF2

Figure 10. IP3 vs. Frequency at Various Temperatures

<!-- image -->

Figure 11. Input 0.1 dB Compression (High Frequency)

<!-- image -->

## THEORY OF OPERATION

Applying a TTL-level voltage to the VCTL pin provides an insertion loss between the RF1 and RF2 connectors from 7 dB typical to 10 dB typical. When the HMC-C583 is in a high insertion loss state, both the RF1 and RF2 pins are internally terminated to 50 Ω.

The low state level is a voltage between 0 V and 1.5 V , and the high state level is a voltage between 3.5 V and VDD.

| Table 4. VCTL Level | Typical Insertion Loss Level (dB) |
| - | - |
| Low | 7 |
| High | 50 |

## APPLICATIONS INFORMATION

In Figure 12, the HMC-C583 makes an RF pulse modulator. In this application circuit, the HMC-C583 modulates the amplitude of the output of the synthesized RF signal generator.

This type of circuit can create modulated RF signals for various applications, which is only one of the many applications of the HMC-C583.

Figure 12. Typical Application Circuit

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

PKG-000000

## ORDERING GUIDE

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 13. 5-Lead Module with Connector Interface [MODULE] (ML-5-1)

Dimensions shown in inches and (millimeters)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC-C583 | -55°C to +85°C | 5-Lead Module with Connector Interface [MODULE] | ML-5-1 |

<!-- image -->