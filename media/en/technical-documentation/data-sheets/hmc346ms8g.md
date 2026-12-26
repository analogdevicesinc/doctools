<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

## Typical Applications

This attenuator is ideal for use as a VVA for DC - 8 GHz applications:

- Point-to-Point Radio
- VSAT Radio

## Functional Diagram

## HMC346MS8G / 346MS8GE

## GaAs MMIC SMT VOLTAGE-VARIABLE ATTENUATOR, DC - 8 GHz

## Features

Wide Bandwidth:  DC - 8 GHz Low Phase Shift vs. Attenuation

32 dB Attenuation Range

## General Description

<!-- image -->

The HMC346MS8G &amp; HMC346MS8GE are  absorptive Voltage Variable Attenuators (VVA) in 8 lead  surface-mount packages operating from DC - 8 GHz.  It features an on-chip reference attenuator for use with an external op-amp to provide simple single voltage attenuation  control,  0  to  -3V.  The  device  is  ideal  in designs where an analog DC control signal must control  RF  signal  levels  over  a  30  dB  amplitude  range. Applications  include  AGC  circuits  and  temperature compensation  of  multiple  gain  stages  in  microwave point-to-point and VSAT radios.

## Electrical Specifi  cations, T A = +25° C, 50 ohm system

| Parameter | Parameter | Min | Typical | Max | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 8 GHz |  | 1.5 | 2.5 | dB |
| Attenuation Range | DC - 8 GHz | 27 | 32 |  | dB |
| Return Loss | DC - 8 GHz | 5 | 10 |  | dB |
| Switching Characteristics | tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) |  | 2 8 |  | ns ns |
| Input Power for 0.25 dB Compression (0.5 - 8 GHz) | Min. Atten. Atten. >2 dB |  | +8 -2 |  | dBm dBm |
| Input Third Order Intercept (0.5 - 8 GHz) (Two-tone Input Power = -8 dBm Each Tone) | Min. Atten. Atten. >2 dB |  | +25 +10 |  | dBm dBm |

v07.1008

<!-- image -->

v07.1008

<!-- image -->

## Insertion Loss vs. Temperature

<!-- image -->

Return Loss vs. Attenuation

<!-- image -->

Relative Phase

<!-- image -->

## HMC346MS8G / 346MS8GE

## GaAs MMIC SMT VOLTAGE-VARIABLE ATTENUATOR, DC - 8 GHz

Relative Attenuation

<!-- image -->

Relative Attenuation vs. Control Voltage @ 4 GHz

<!-- image -->

Relative Attenuation vs. Control Voltage @ 8 GHz

<!-- image -->

<!-- image -->

<!-- image -->

Input Third Order Intercept vs Attenuation*

<!-- image -->

0.25 dB Compression vs. Attenuation

<!-- image -->

## HMC346MS8G / 346MS8GE

## GaAs MMIC SMT VOLTAGE-VARIABLE ATTENUATOR, DC - 8 GHz

Input Second Order Intercept vs. Attenuation*

<!-- image -->

1 dB Compression vs. Attenuation

<!-- image -->

## Second Harmonic vs. Attenuation

<!-- image -->

a

r

e

l

i

a

v07.1008

<!-- image -->

v07.1008

<!-- image -->

## Absolute Maximum Ratings

| RF Input Power | +18 dBm |
| - | - |
| Control Voltage Range | +1 to -5 V |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [3] |
| - | - | - | - | - |
| HMC346MS8G | Low Stress Injection Molded Plastic | Sn/Pb Solder | MSL1 [1] | H346 XXXX |
| HMC346MS8GE | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [2] | H346 XXXX |

- [1] Max peak refl  ow temperature of 235 °C
- [2] Max peak refl  ow temperature of 260 °C
- [3] 4-Digit lot number XXXX

<!-- image -->

<!-- image -->

## NOTES:

1.  LEADFRAME MATERIAL: COPPER ALLOY
2.  DIMENSIONS ARE IN INCHES [MILLIMETERS].
3.  DIMENSION DOES NOT INCLUDE MOLDFLASH OF 0.15mm PER SIDE.
4.  DIMENSION DOES NOT INCLUDE MOLDFLASH OF 0.25mm PER SIDE.
5.  ALL GROUND LEADS AND GROUND PADDLE MUST BE SOLDERED TO PCB RF GROUND.

<!-- image -->

## GaAs MMIC SMT VOLTAGE-VARIABLE ATTENUATOR, DC - 8 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 8 | RF1 RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if RF line potential is not equal to 0V. |  |
| 2, 7 | GND | This pin must be DC grounded. |  |
| 3, 6 | V2, V1 | Control Input (Master). |  |
| 4 | I | Control Input (Slave). |  |
| 5 | N/C | Not Connected. |  |

## Single-Line Control Driver

<!-- image -->

External op-amp control circuit maintains impedance match while attenuation is varied.  Input control ranges from 0 Volts (min. attenuation) to -2.5 Volts (max. attenuation.)

v07.1008

## GaAs MMIC SMT VOLTAGE-VARIABLE ATTENUATOR, DC - 8 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 104091  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA RF Connector |
| J3 - J7 | DC PIN |
| U1 | HMC346MS8G / HMC346MS8GE |
| PCB [2] | 104089 Eval Board |

The  circuit  board  used  in  the  fi  nal  application should be generated with proper RF circuit design techniques.  Signal lines at the RF ports should be 50 ohm impedance and the package ground leads and package bottom should be connected directly to the PCB RF ground plane, similar to that shown above.  The evaluation circuit board shown above is available from Hittite Microwave Corporation upon request.

v07.1008

## GaAs MMIC SMT VOLTAGE-VARIABLE ATTENUATOR, DC - 8 GHz