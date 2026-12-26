<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

v05.1008

## Typical Applications

The HMC346LP3 / HMC346LP3E is ideal for:

- Basestation Infrastructure
- Fiber Optics &amp; Broadband Telecom
- Microwave Radio &amp; VSAT
- Military Radios, Radar, &amp; ECM
- Test Instrumentation

## Functional Diagram

## HMC346LP3 / 346LP3E

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

## Features

Wide Bandwidth:  DC - 14 GHz

Low Phase Shift vs. Attenuation

30 dB Attenuation Range

Simplifi  ed Voltage Control

3 x 3 x 1 mm SMT Package

## General Description

<!-- image -->

The  HMC346LP3  &amp;  HMC346LP3E  are  pabsorptive  Voltage  Variable  Attenuators  (VVA)  in  low  cost leadless  surface  mount  plastic  packages  operating from  DC  -  14  GHz.  It  features  an  on-chip  reference attenuator for use with an external op-amp to provide simple  single  voltage  attenuation  control,  0  to  -3V. The device is ideal in designs where an analog DC control signal must control RF signal levels over a 30 dB amplitude range. This VVA is an excellent alternative to the HMC121C8.

## Electrical Specifi  cations, T A = +25° C, 50 ohm system

| Parameter | Parameter | Min | Typical | Max | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 10 GHz DC - 14 GHz |  | 1.7 2.8 | 2.2 3.3 | dB dB |
| Attenuation Range | DC - 10 GHz DC - 14 GHz | 27 22 | 30 27 |  | dB dB |
| Return Loss | DC - 14 GHz | 5 | 10 |  | dB |
| Switching Characteristics | tRISE, tFALL (10/90% RF): tON, tOFF (50% CTL to 10/90% RF): |  | 2 8 |  | ns ns |
| Input Power for 0.25 dB Compression (0.5 - 8 GHz) | Min. Atten: Atten. >2 dB: |  | +8 -4 |  | dBm dBm |
| Input Third Order Intercept (0.5 - 8 GHz) (Two-tone Input Power = -8 dBm Each Tone) | Min. Atten: Atten. >2 dB: |  | +25 +10 |  | dBm dBm |

<!-- image -->

v05.1008

<!-- image -->

## Insertion Loss vs. Temperature

<!-- image -->

Return Loss vs. Attenuation

<!-- image -->

Relative Phase

<!-- image -->

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

## Relative Attenuation

<!-- image -->

Relative Attenuation vs. Control Voltage @ 10 GHz

<!-- image -->

Input IP3 vs. Attenuation*

<!-- image -->

<!-- image -->

<!-- image -->

Input IP2 vs. Attenuation*

<!-- image -->

0.25 dB Compression vs. Attenuation

<!-- image -->

a

r

e

l

i

a

v05.1008

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

<!-- image -->

Second Harmonic vs. Attenuation, Pin = -8 dBm

<!-- image -->

<!-- image -->

v05.1008

<!-- image -->

## Absolute Maximum Ratings

| RF Input Power | +18 dBm |
| - | - |
| Control Voltage Range | +1 to -5V |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [3] |
| - | - | - | - | - |
| HMC346LP3 | Low Stress Injection Molded Plastic | Sn/Pb Solder | MSL1 [1] | 346 XXXX |
| HMC346LP3E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [2] | 346 XXXX |

- [1] Max peak refl  ow temperature of 235 °C
- [2] Max peak refl  ow temperature of 260 °C
- [3] 4-Digit lot number XXXX

<!-- image -->

<!-- image -->

## NOTES:

1.  LEADFRAME MATERIAL: COPPER ALLOY
2.  DIMENSIONS ARE IN INCHES [MILLIMETERS]
3.  LEAD SPACING TOLERANCE IS NON-CUMULATIVE
4.  PAD BURR LENGTH SHALL BE 0.15mm MAXIMUM. PAD BURR HEIGHT SHALL BE 0.05mm MAXIMUM.
5.  PACKAGE WARP SHALL NOT EXCEED 0.05mm.
6.  ALL GROUND LEADS AND GROUND PADDLE MUST BE SOLDERED TO PCB RF GROUND.
7.  REFER TO HITTITE APPLICATION NOTE FOR SUGGESTED LAND PATTERN.

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 3, 7, 10, 12 | GND | Package bottom has exposed metal paddle that must also be connected to PCB RF ground. |  |
| 2, 11 | RF1 RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if the RF line potential is not equal to 0V. |  |
| 4, 9, 13, 14, 15, 16 | N/C | This pin should be connected to PCB RF ground. |  |
| 5, 8 | V2, V1 | Control input (master). |  |
| 6 | I | Control input (slave). |  |

## Single-Line Control Driver

<!-- image -->

External op-amp control circuit maintains impedance match while attenuation is varied.  Input control ranges from 0 Volts (min. attenuation) to -3.0 Volts (max. attenuation.)

v05.1008

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 105709  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA RF Connector |
| J3 - J6 | DC Pin |
| U1 | HMC346LP3 / HMC346LP3E VVA |
| PCB [2] | 105695 Evaluation PCB |

The  circuit  board  used  in  the  fi  nal  application should be generated with proper RF circuit design techniques.  Signal lines at the RF ports should be 50 ohm impedance and the package ground leads and package bottom should be connected directly to the PCB RF ground plane, similar to that shown above.  The evaluation circuit board shown above is available from Hittite Microwave Corporation upon request.

v05.1008

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz