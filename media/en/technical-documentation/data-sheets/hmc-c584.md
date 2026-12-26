<!-- lastmod 2016-09-22 -->
<!-- image -->

Data Sheet

## FEATURES

1.0 dB LSB steps to 31 dB Single positive control line per bit ±1.0 dB typical bit error Input IP3: 43 dBm CMOS-compatible control Hermetically sealed module Field replaceable K-type connectors Operating temperature: -55°C to +85°C

## APPLICATIONS

Fiber optics and broadband telecommunications Microwave radios and VSATs Military radios, radars, and electronic counter measures (ECM) Space systems

Test instrumentation

## 0.1 GHz to 40 GHz, 31 dB,

## 5-Bit Digital Attenuator

[HMC-C584](http://www.analog.com/HMC-C584?doc=HMC-C584.pdf)

## GENERAL DESCRIPTION

The HMC-C584 is a 0.1 GHz to 40 GHz, 5-bit, gallium arsenide (GaAs) IC digital attenuator housed in a miniature hermetic module. This wideband attenuator features 7 dB typical insertion loss, 43 dBm input IP3, and bit values of 1 dB (LSB), 2 dB, 4 dB, 8 dB, and 16 dB for a total attenuation range of 31 dB. The attenuation accuracy of the device has a ±1.0 dB typical step error. Five control voltage inputs, toggled between 0 V and 5 V , are used to select each attenuation state. Removable K-type connectors can be detached to allow direct connection of the input/output pins of the module to a microstrip or coplanar circuit.

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## HMC-C584

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| General Description......................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Absolute Maximum Ratings............................................................ | 4 |
| ESD Caution.................................................................................. | 4 |

## REVISION HISTORY

9/2016-Revision 0: Initial Version

| Pin Configuration and Function Descriptions..............................5 |
| - |
| Typical Performance Characteristics ..............................................6 |
| Theory of Operation .........................................................................7 |
| Applications Information.................................................................8 |
| Outline Dimensions..........................................................................9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS

VDD = 5 V, VSS = -5 V , VCTL = 0 V/5 V , TA = 25°C, unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| INSERTION LOSS |  |  |  |  |  |
| 0.1 GHz to 30 GHz |  | 7 | 9.5 | dB |  |
| 30 GHz to 40 GHz | 4 | 8 | 10.5 | dB |  |
| ATTENUATION RANGE |  |  |  |  | Normalized to insertion loss |
| 0.1 GHz to 40 GHz | 24 | 31 | 35 | dB |  |
| ATTENUATION ACCURACY |  |  |  |  |  |
| 0.1 GHz to 30 GHz |  |  |  |  |  |
| 1 dB to 8 dB States |  | ±0.5 + 5%of maximum attenuation setting |  | dB |  |
| 16 dB to 31 dB States |  | ±0.6 + 6%of maximum attenuation setting |  | dB |  |
| 30 GHz to 40 GHz |  |  |  |  |  |
| 1 dB to 8 dB States |  | ±0.8 + 8%of maximum attenuation setting |  | dB |  |
| 16 dB to 31 dB States |  | ±1.0 + 10% of maximum attenuation setting |  | dB |  |
| INPUT POWER FOR 0.1 dB COMPRESSION |  |  |  |  |  |
| 0.1 GHz to 0.5 GHz |  | 20 |  | dB |  |
| 0.5 GHz to 40 GHz |  | 25 |  | dB |  |
| INPUT IP3 |  |  |  |  |  |
| 0.1 GHz to 0.5 GHz |  | 40 |  | dB |  |
| 0.5 GHz to 40 GHz |  | 43 |  | dB |  |
| RETURN LOSS |  |  |  |  | RF1 and RF2 |
| 0.1 GHz to 40 GHz |  | 10 |  | dB |  |
| V DD | 4.5 | 5 | 5.5 | V |  |
| V SS | -5.5 | -5 | -4.5 | V |  |
| CONTROL INPUTS |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |
| High (V INH ) |  | 3.5 to 5 |  | V |  |
| Low (V INL ) |  | 0 to 1.5 |  | V |  |
| Input Current (I IN ) |  | ±5 |  | µA | V IN = 0V orV CC |
| SWITCHING CHARACTERISTICS |  |  |  |  |  |
| Rise Time (t RISE )/Fall Time (t FALL ) |  | 60 |  | ns | 10%/90%RF |
| OnTime (t ON )/Off Time (t OFF ) |  | 90 |  | ns | 50% CTL to 10%/90%RF |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| V DD | 7V |
| V SS | -7V |
| Control Voltage (V1 to V5) | V DD + 0.5V |
| RF Input Power | 25 dBm |
| Operating Temperature Range | -55°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| ESD Rating (HBM) | Class 1A (>250 V) |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

12966-002

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | RF1 | RF Input/Output 1. This pin is dc-coupled and matched to 50 Ω. Blocking capacitors are required if the RF line potential is not equal to 0V dc. |
| 2 | V SS | Negative Supply Voltage, 5V DC. |
| 3 | GND | Power Supply Ground. |
| 4 | V5 | Control Pin for the 16 dB Attenuation State. |
| 5 | V DD | Positive Supply Voltage, 5V DC. |
| 6 | RF2 | RF Input/Output 2. This pin is dc-coupled and matched to 50 Ω. Blocking capacitors are required if the RF line potential is not equal to 0V dc. |
| 7 | V4 | Control Pin for the 8 dB Attenuation State. |
| 8 | V3 | Control Pin for the 4 dB Attenuation State. |
| 9 | V2 | Control Pin for the 2 dB Attenuation State. |
| 10 | V1 | Control Pin for the 1 dB Attenuation State. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. Insertion Loss

<!-- image -->

Figure 4. Normalized Attenuation

<!-- image -->

Figure 5. State Error vs. Frequency

<!-- image -->

Figure 6. Return Loss for RF1, RF2

Figure 7. Step Error vs. Frequency

<!-- image -->

Figure 8. Relative (S21) Phase vs. Frequency

<!-- image -->

## THEORY OF OPERATION

Any combination of the states listed in Table 4 provides an attenuation level approximately equal to the sum of the bits selected from 0 dB to 31 dB.

Table 4. Attenuation Level Truth Table

A low state level is a voltage between 0 V and 1.5 V . A high state level is a voltage between 3.5 V and 5.0 V .

| ControlVoltage Input State Level | ControlVoltage Input State Level | ControlVoltage Input State Level | ControlVoltage Input State Level | ControlVoltage Input State Level |  |
| - | - | - | - | - | - |
| V1, 1 dB | V2, 2 dB | V3, 4 dB | V4, 8 dB | V5, 16 dB | Attenuation State, RF1 to RF2 |
| Low | Low | Low | Low | Low | Reference insertion loss |
| High | Low | Low | Low | Low | 1 dB |
| Low | High | Low | Low | Low | 2 dB |
| Low | Low | High | Low | Low | 4 dB |
| Low | Low | Low | High | Low | 8 dB |
| Low | Low | Low | Low | High | 16 dB |
| High | High | High | High | High | 31 dB |

## APPLICATIONS INFORMATION

In Figure 9, the HMC-C584 is used to make a variable gain amplifier. In this application circuit, the HMC-C584 is used to vary the amplitude of the signal feeding the amplifier over a

31 dB dynamic range. This type of circuit can be used to adjust the overall gain for temperature or frequency. This is only one of the many applications of the HMC-C584.

Figure 9. Typical Application Circuit

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

PKG-000000

## ORDERING GUIDE

MOUNTING SPACER

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 10. 10-Lead Module with Connector Interface [MODULE]

(HML-10-1)

Dimensions shown in inches and (millimeters)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC-C584 | -55°C to +85°C | 10-Lead Module with Connector Interface [MODULE] | HML-10-1 |

<!-- image -->

04-14-2015-A