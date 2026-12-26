<!-- lastmod 2015-04-22 -->
10

<!-- image -->

<!-- image -->

## Typical Applications

The HMC347LP3 / HMC347LP3E is ideal for:

- Basestation Infrastructure
- Fiber Optics &amp; Broadband Telecom
- Microwave Radio &amp; VSAT
- Military Radios, Radar, &amp; ECM
- Test Instrumentation

## Functional Diagram

<!-- image -->

## HMC347LP3 / 347LP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

## Features

High Isolation:  &gt;50 dB up to 3 GHz

&gt;45 dB up to 10 GHz

Low Insertion Loss: 1.6 dB @ 10 GHz

Non-Refl  ective Design

3x3 mm QFN SMT Package

## General Description

The  HMC347LP3  &amp;  HMC347LP3E  are  broadband high  isolation  non-refl  ective  GaAs  MESFET  SPDT switches  in  low  cost  leadless  QFN  surface  mount plastic packages. Covering DC to 14 GHz, the switch offers high isolation and low insertion loss. The switch features  &gt;50  dB  isolation  up  to  3  GHz  and  &gt;40  dB isolation  up  to  13  GHz.  The  switch  operates  using complementary negative control voltage logic lines of -5/0V and requires no bias supply.  This SPDT is an excellent alternative to the HMC132C8 SPDT.

## Electrical Specifi  cations, T A = +25° C, With 0/-5V Control, 50 Ohm System

| Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 3.0 GHz DC - 6.0 GHz DC - 12.0 GHz DC - 14.0 GHz |  | 1.5 1.6 1.6 1.9 | 1.9 2.0 2.1 2.4 | dB dB dB dB |
| Isolation | DC - 3.0 GHz DC - 6.0 GHz DC - 12.0 GHz DC - 14.0 GHz | 49 41 39 33 | 53 46 44 38 |  | dB dB dB dB |
| Return Loss 'On State' | DC - 6.0 GHz DC - 14.0 GHz | 10 8 | 13 13 |  | dB dB |
| Return Loss RF1, RF2 'Off State' | DC - 6.0 GHz DC - 14.0 GHz | 7 6 | 10 9 |  | dB dB |
| Input Power for 1 dB Compression | 0.5 - 14.0 GHz | 19 | 23 |  | dBm |
| Input Third Order Intercept (Two-Tone Input Power= +7 dBm Each Tone) | 0.5 - 14.0 GHz | 38 | 43 |  | dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 14 GHz |  | 3 6 |  | ns ns |

v06.0805

<!-- image -->

<!-- image -->

Insertion Loss

<!-- image -->

Return Loss

<!-- image -->

## HMC347LP3 / 347LP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

<!-- image -->

Isolation

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

v06.0805

<!-- image -->

v06.0805

<!-- image -->

## Absolute Maximum Ratings

| RF Input Power (Vctl = -5V) | +27 dBm |
| - | - |
| Control Voltage Range (A & B) | +0.5V to -7.5 Vdc |
| Hot Switch Power Level (Vctl = -5 V) | +23 dBm |
| Channel Temperature | 150 °C |
| Continuous Pdiss (T=85 °C) (derate 2mW/ °C above 85 °C) | 0.12W |
| Thermal Resistance (Insertion Loss Path) | 440 °C/W |
| Thermal Resistance (Terminated Path) | 540 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -55 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

## HMC347LP3 / 347LP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

## Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to -0.5V @10 uA Max. |
| High | -5V @10 uA Typ. to -7V @40 uA Typ. (± 0.5 Vdc) |

## Truth Table

| Control Input | Control Input | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFC to RF1 | RFC to RF2 |
| High | Low | On | Off |
| Low | High | Off | On |

<!-- image -->

<!-- image -->

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [3] |
| - | - | - | - | - |
| HMC347LP3 | Low Stress Injection Molded Plastic | Sn/Pb Solder | MSL1 [1] | 347 XXXX |
| HMC347LP3E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [2] | 347 XXXX |

- [1] Max peak refl  ow temperature of 235 °C
- [2] Max peak refl  ow temperature of 260 °C
- [3] 4-Digit lot number XXXX

## NOTES:

1.  LEADFRAME MATERIAL: COPPER ALLOY
2.  DIMENSIONS ARE IN INCHES [MILLIMETERS]
3.  LEAD SPACING TOLERANCE IS NON-CUMULATIVE.
4.  PAD BURR LENGTH SHALL BE 0.15mm MAXIMUM. PAD BURR HEIGHT SHALL BE 0.05mm MAXIMUM.
5.  PACKAGE WARP SHALL NOT EXCEED 0.05mm.
6.  ALL GROUND LEADS AND GROUND PADDLE MUST BE SOLDERED TO PCB RF GROUND.
7.  REFER TO HITTITE APPLICATION NOTE FOR SUGGESTED LAND PATTERN.

v06.0805

## HMC347LP3 / 347LP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

<!-- image -->

<!-- image -->

## Suggested Driver Circuit

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 5, 9, 12, 16 | N/C | This pin should be connected to PCB RF ground to maximize isolation |  |
| 2, 4, 6, 8, 13, 15 | GND | Package bottom has exposed metal paddle that must also be connected to PCB RF ground. |  |
| 3, 7, 14 | RFC, RF1, RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if RF line potential is not equal to 0V. |  |
| 10 | CTLB | See truth table and control voltage table. |  |
| 11 | CTLA | See truth table and control voltage table. |  |

v06.0805

## HMC347LP3 / 347LP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 105711  [1]

| Item | Description |
| - | - |
| J1 - J3 | PCB Mount SRI SMA Connector |
| J4 - J6 | DC Pin |
| R1 - R2 | 100 Ohm Resistor, 0603 Pkg. |
| U1 | HMC347LP3 / HMC347LP3E SPDT Switch |
| PCB [2] | 107521 Evaluation PCB |

[2] Circuit Board Material: Rogers 4350

The  circuit  board  used  in  the  fi  nal  application should be generated with proper RF circuit design techniques. Signal lines at the RF port should have 50 ohm impedance and the package ground leads and package bottom should be connected directly to the ground plane similar to that shown above. The evaluation  circuit  board  shown  above  is  available from Hittite Microwave Corporation upon request.

v06.0805

## HMC347LP3 / 347LP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 14 GHz