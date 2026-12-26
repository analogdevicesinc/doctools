<!-- lastmod 2017-03-01 -->
<!-- image -->

## Typical Applications

The HMC347ALP3E is ideal for:

- Basestation Infrastructure
- Fiber Optics &amp; Broadband Telecom
- Microwave Radio &amp; VSAT
- Military Radios, Radar, &amp; ECM
- Test Instrumentation

## Functional Diagram

<!-- image -->

## HMC347ALP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

## Features

High Isolation:  &gt;54 dB up to 3 GHz

&gt;44 dB up to 10 GHz

Low Insertion Loss: 1.8 dB @ 10 GHz

Non-Reflective Design

3x3 mm QFN SMT Package

## General Description

The HMC347ALP3E is a broadband high  isolation  non-reflective  GaAs  pHEMT  SPDT switch in low cost leadless QFN surface mount plastic package. Covering DC to 14 GHz, the switch offers high isolation and low insertion loss. The switch features &gt;54 dB isolation up to 3 GHz and &gt;44 dB isolation up to 13 GHz. The switch operates using complementary negative control voltage logic lines of -5/0V and requires no bias supply.

## Electrical Specifications, T A = +25° C, With 0/-5V Control, 50 Ohm System

| Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 3.0 GHz DC - 6.0 GHz DC - 12.0 GHz DC - 14.0 GHz |  | 1.5 1.7 1.9 2.0 | 1.9 2.1 2.4 2.5 | dB dB dB dB |
| Isolation | DC - 3.0 GHz DC - 6.0 GHz DC - 12.0 GHz DC - 14.0 GHz | 50 44 40 34 | 54 48 44 40 |  | dB dB dB dB |
| Return Loss RFC 'On State' | DC - 6.0 GHz DC - 14.0 GHz | 14 12 | 17 17 |  | dB dB |
| Return Loss RF1, RF2 'Off State' | DC - 6.0 GHz DC - 14.0 GHz | 23 15 | 26 18 |  | dB dB |
| Input Power for 1 dB Compression | 0.5 - 14.0 GHz | 24 | 29 |  | dBm |
| Input Third Order Intercept (Two-Tone Input Power= +7 dBm Each Tone) | 0.5 - 14.0 GHz | 42 | 47 |  | dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 14 GHz |  | 2 10 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Application Support: Phone: 1-800-ANALOG-D

v02.0217

<!-- image -->

Insertion Loss

<!-- image -->

Return Loss

<!-- image -->

## HMC347ALP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

<!-- image -->

0.1 and 1 dB Input Compression Point

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

v02.0217

<!-- image -->

v02.0217

## Absolute Maximum Ratings

| RF Input Power (Vctl = -5V) | +27 dBm |
| - | - |
| Control Voltage Range (A & B) | +0.5V to -7.5 Vdc |
| Hot Switch Power Level (Vctl = -5 V) | +23 dBm |
| Channel Temperature | 150 °C |
| Terminated Power Level (Vctl = -5V) | +25dBm |
| Thermal Resistance (Insertion Loss Path) | 118 °C/W |
| Thermal Resistance (Terminated Path) | 200 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -55 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

## Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to -0.5V @10 uA Max. |
| High | -5V @3uA Typ. to -7V @40 uA Max (± 0.5 Vdc) |

## Truth Table

| Control Input | Control Input | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFC to RF1 | RFC to RF2 |
| High | Low | On | Off |
| Low | High | Off | On |

<!-- image -->

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC347ALP3E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [1] | H347A XXXX |

- [1] Max peak reflow temperature of 260 °C

[2] 4-Digit lot number XXXX

v02.0217

<!-- image -->

## GaAs MMIC SPDT NON-REFLECTIVE

SWITCH, DC - 14 GHz

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 5, 9, 12, 16 | N/C | This pin should be connected to PCB RF ground to maximize isolation |  |
| 2, 4, 6, 8, 13, 15 | GND | Package bottom has exposed metal paddle that must also be connected to PCB RF ground. |  |
| 3, 7, 14 | RFC, RF1, RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if RF line potential is not equal to 0V. |  |
| 10 | CTLB | See truth table and control voltage table. |  |
| 11 | CTLA | See truth table and control voltage table. |  |

## Suggested Driver Circuit

<!-- image -->

v02.0217

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for EV1HMC347ALP3  [1]

| Item | Description |
| - | - |
| J1 - J3 | PCB Mount SRI SMA Connector |
| J4 - J6 | DC Pin |
| R1 - R2 | 100 Ohm Resistor, 0603 Pkg. |
| U1 | HMC347ALP3E SPDT Switch |
| PCB [2] | 107521 Evaluation PCB |

[2] Circuit Board Material: Rogers 4350

v02.0217

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

The circuit board used in the application should be generated with proper RF circuit design techniques. Signal  lines  at  the  RF  port  should  have  50  Ohm impedance  and  the  package  ground  leads  and package  bottom  should  be  connected  directly  to the ground plane similar to that shown above. The evaluation  circuit  board  shown  above  is  available from Analog Devices Inc. upon request.