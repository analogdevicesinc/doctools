<!-- lastmod 2018-08-21 -->
<!-- image -->

## Typical applications

The HMC270AMS8GE is ideal for DC - 8.0 GHz applications:

- CATV
- MMDS &amp; WirelessLAN
- Wireless Local Loop

## Functional Diagram

<!-- image -->

## HMC270AMS8GE

v03.0818

## Gaas MMIC sPDT sWITCH NON-REFLECTIVE, DC -8 GHz

## Features

Broadband Performance: DC - 8 GHz

Very High Isolation: 45 dB @ 6 GHz

Non-Reflective Design

Low Cost MSOP-8 Package: 14.8 mm 2

## General Description

The HMC270AMS8GE are broad-band non-reflective GaAs SPDT switches in 8 lead MSOP grounded base surface  mount  plastic  packages.  Covering  DC  to  8 GHz, the switch offers excellent isolation from 70 to 35 dB. The negative control voltage of -5 volts allows operation down to DC. If positive control is required along  with  high  isolation,  see  the  DC  to  3.5  GHz HMC284AMS8GE non-reflective SPDT.

## Electrical specifications, T a = +25° C, With 0/-5V Control, 50 Ohm system

| Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 2.0 GHz DC - 6.0 GHz DC - 8.0 GHz |  | 0.8 1.0 2.4 | 1.2 1.7 2.8 | dB dB dB |
| Isolation | DC - 2.0 GHz DC - 4.0 GHz DC - 6.0 GHz DC - 8.0 GHz | 43 42 37 28 | 53 52 45 33 |  | dB dB dB dB |
| Return Loss | DC - 2.0 GHz DC - 6.0 GHz DC - 8.0 GHz | 11 9 7 | 14 12 10 |  | dB dB dB |
| Return Loss RF1, RF2 | DC - 2.0 GHz DC - 6.0 GHz DC - 8.0 GHz | 15 13 10 | 20 18 15 |  | dB dB dB |
| Input Power for 1 dB Compression | 0.5 - 8.0 GHz | 24 | 28 |  | dBm |
| Input third Order Intercept (Two-Tone Input Power = +10 dBm Each Tone) | 0.5 - 8.0 GHz | 37 | 42 |  | dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 8.0 GHz |  | 15 50 |  | ns ns |

<!-- image -->

## Insertion Loss

<!-- image -->

## Return Loss

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

## HMC270AMS8GE

v03.0818

## Gaas MMIC sPDT sWITCH NON-REFLECTIVE, DC -8 GHz

<!-- image -->

0.1 and 1 dB Input Compression Point

<!-- image -->

## Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to -0.2V @0.5 uA Typ. |
| High | -5V @2uA Typ. to -7V @15 uA Typ (±0.5 Vdc) |

<!-- image -->

## absolute Maximum Ratings

| Max RF Input Power, Vctl = -5V Insertion Loss Path Terminated Path | +29 dBm 25.5 dBm |
| - | - |
| Control Voltage Range | +0.5 to -7 Vdc |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| Thermal Resistance |  |
| Insertion Loss Path | 143 °C/W |
| Terminated Path | 183 °C/W |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC270AMS8GE | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [1] | H270A XXXX |

## HMC270AMS8GE

v03.0818

## Gaas MMIC sPDT sWITCH NON-REFLECTIVE, DC -8 GHz

## Truth Table

| Control Input | Control Input | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFC to RF1 | RFC to RF2 |
| High | Low | ON | OFF |
| Low | High | OFF | ON |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

<!-- image -->

<!-- image -->

## suggested Driver Circuit

<!-- image -->

Simple driver using inexpensive standard logic ICs provides fast switching using minimum DC current while translating from standard positive voltage TTL or CMOS logic to negative voltage GaAs IC logic.

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | A | See truth table and control voltage table. |  |
| 2 | B | See truth table and control voltage table. |  |
| 3, 5, 8 | RFC, RF1, RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if RF line potential is not equal to 0V. |  |
| 4, 6, 7 | GND | This pin must be connected to RF/DC ground. |  |

## HMC270AMS8GE

v03.0818

## Gaas MMIC sPDT sWITCH NON-REFLECTIVE, DC -8 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB EV1HMC270aMs8G [1]

| Item | Description |
| - | - |
| J1 - J3 | PCB Mount SMA RF Connector |
| J4 - J5 | DC Pin |
| R1 - R2 | 100 Ohm Resistor, 0402 Pkg. |
| U1 | HMC270AMS8GE SPDT Switch |
| PCB [2] | 104518 Evaluation PCB |

The  circuit  board  used  in  the  application  should be  generated  with  proper  RF  circuit  design  techniques.  Signal  lines  at  the  RF  ports  should  have 50 Ohm impedance and the package ground leads and exposed ground paddle should be connected directly  to  the  ground  plane  similar  to  that  shown above.  The evaluation circuit board shown above is available from Analog Devices Inc. upon request.

## HMC270AMS8GE

v03.0818

## Gaas MMIC sPDT sWITCH NON-REFLECTIVE, DC -8 GHz

<!-- image -->

## HMC270AMS8GE

v03.0818

Gaas MMIC sPDT sWITCH NON-REFLECTIVE, DC -8 GHz