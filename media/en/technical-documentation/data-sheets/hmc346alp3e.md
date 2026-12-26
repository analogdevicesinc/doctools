<!-- lastmod 2017-07-12 -->
<!-- image -->

## Typical Applications

The HMC346ALP3E is ideal for:

- Basestation Infrastructure
- Fiber Optics &amp; Broadband Telecom
- Microwave Radio &amp; VSAT
- Military Radios, Radar, &amp; ECM
- Test Instrumentation

## Functional Diagram

## HMC346ALP3E

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

## Features

Wide Bandwidth:  DC - 14 GHz

Low Phase Shift vs. Attenuation

30 dB Attenuation Range

Simplified Voltage Control

3 x 3 x 1 mm SMT Package

## General Description

<!-- image -->

The HMC346ALP3E is an absorptive Voltage Variable Attenuator (VVA) in low cost leadless surface mount plastic package operating from DC - 14 GHz. It features  an  on-chip  reference  attenuator  for  use  with an external op-amp to provide simple single voltage attenuation control, 0 to -5V.  The device is ideal in designs where an analog DC control signal must control RF signal levels over a 30 dB amplitude range.

## Electrical Specifications, T A = +25° C, 50 Ohm system

| Parameter | Parameter | Min | Typical | Max | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 10GHz DC - 14 Ghz |  | 2.6 2.7 | 3.1 3.2 | dB dB |
| Attenuation Range | DC - 10 GHz DC - 14 GHz | 27 23 | 30 28 |  | dB dB |
| Return Loss | DC - 14 GHz | 5 | 10 |  | dB |
| Switching Characteristics | tRISE, tFALL (10/90% RF): tON, tOFF (50% CTL to 10/90% RF): |  | 8 16 |  | ns ns |
| Input Power for 0.25 dB Compression (0.5 -14GHz) | Min. Atten: Atten. >2 dB: |  | +10 +5 |  | dBm dBm |
| Input Third Order Intercept (0.5 - 14 GHz) (Two-tone Input Power = -8 dBm Each Tone) | Min. Atten: Atten. >2 dB: |  | +30 +10 |  | dBm dBm |

v02.0717

<!-- image -->

v02.0717

Insertion Loss vs. Temperature

<!-- image -->

## Return Loss vs. Attenuation

<!-- image -->

Relative Phase

<!-- image -->

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

Relative Attenuation

<!-- image -->

Relative Attenuation vs. Control Voltage @ 10 GHz

<!-- image -->

Input IP3 vs. Attenuation*

<!-- image -->

<!-- image -->

v02.0717

Input IP2 vs. Attenuation*

<!-- image -->

0.25 dB Compression vs. Attenuation

<!-- image -->

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

Second Harmonic vs. Attenuation, Pin = -8 dBm

<!-- image -->

1 dB Compression vs. Attenuation

<!-- image -->

<!-- image -->

v02.0717

## Absolute Maximum Ratings

| RF Input Power | +18 dBm |
| - | - |
| DCVoltage on I Pin | +/- 0.8V |
| Control Voltage Range | +0.3 to -6V |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| Junction Temperature | +175 °C |
| Junction to CaseThermal Resistance | 10 °C/W |
| ESD Sensitivity | Class 1A |

## Outline Drawing

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

| State | Bias Condition |
| - | - |
| V1 | -5 to 0V @9mAtypical. |
| V2 | -5 to 0V @9mAtypical. |

<!-- image -->

16-Lead Lead Frame Chip Scale Package [LFCSP]

3 x 3 mm Body and 0.85 mm Package Height

(HCP-16-1)

Dimensions shown in millimeters

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC346ALP3E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [1] | H346A XXXX |

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 3, 7, 10, 12 | GND | Package bottom has exposed metal paddle that must also be connected to PCB RF ground. |  |
| 2, 11 | RF1 RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if the RF line potential is not equal to 0V. |  |
| 4, 9, 13, 14, 15, 16 | N/C | This pin should be connected to PCB RF ground. |  |
| 5, 8 | V2, V1 | Control input (master). |  |
| 6 | I | Control input (slave). | 600 |

## Single-Line Control Driver

<!-- image -->

External op-amp control circuit maintains impedance match while attenuation is varied.  Input control ranges from 0 Volts (min. attenuation) to -5.0 Volts (max. attenuation.)

v02.0717

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation EV1HMC346ALP3  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA RF Connector |
| J3 - J6 | DC Pin |
| U1 | HMC346ALP3E VVA |
| PCB [2] | 105695 Evaluation PCB |

The  circuit  board  used  in  the  application  should be  generated  with  proper  RF  circuit  design  techniques.  Signal lines at the RF ports should be 50 Ohm  impedance  and  the  package  ground  leads and package bottom should be connected directly to the PCB RF ground plane, similar to that shown above.  The evaluation circuit board shown above is available from Analog Devices Inc. upon request.

v02.0717

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 14 GHz