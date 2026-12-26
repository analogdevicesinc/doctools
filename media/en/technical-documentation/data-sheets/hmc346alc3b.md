<!-- lastmod 2017-07-12 -->
<!-- image -->

## Typical Applications

The HMC346ALC3B is ideal for:

- Test Instrumentation
- Fiber Optics &amp; Broadband Telecom
- Microwave Radio &amp; VSAT
- Military Radios, Radar, &amp; ECM

## Functional Diagram

## HMC346ALC3B

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 18 GHz

## Features

Wide Bandwidth:  DC - 18 GHz

Low Phase Shift vs. Attenuation

30 dB Attenuation Range

Simplified Voltage Control

RoHS Compliant 3 x 3 mm SMT Package

## General Description

<!-- image -->

The HMC346ALC3B is an absorptive Voltage Variable Attenuator (VVA) in a leadless 'Pb free' RoHS compliant  SMT  mount  ceramic  package  operating  from DC - 18 GHz.  It features an on-chip reference attenuator  for  use  with  an  external  op-amp  to  provide simple  single  voltage  attenuation  control,  0  to  -5V. The device is ideal in designs where an analog DC control  signal  must  control  RF  signal  levels  over  a 30  dB  amplitude  range.  The  HMC346ALC3B  allows the use of surface mount manufacturing techniques.

## Electrical Specifications, T A = +25° C, 50 Ohm system

| Parameter | Parameter | Min | Typical | Max | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 10 GHz DC - 14 GHz DC - 18 GHz |  | 2.0 2.8 3.3 | 2.5 3.2 4.0 | dB dB dB |
| Attenuation Range | DC - 12 GHz DC - 18 GHz | 26 20 | 30 24 |  | dB dB |
| Return Loss | DC - 18 GHz |  | 10 |  | dB |
| Input Power for 0.25 dB Compression (0.5 - 18 GHz) | Min. Atten: Atten. >2 dB: |  | +5 +4 |  | dBm dBm |
| Input Third Order Intercept (0.5 - 18 GHz) (Two-tone Input Power = -8 dBm Each Tone) | Min. Atten: Atten. >2 dB: |  | +30 +8 |  | dBm dBm |
| Switching Characteristics | tRISE, tFALL (10/90% RF): tON, tOFF (50% CTL to 10/90% RF): |  | 8 16 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

v02.0717

<!-- image -->

v

0

2

.

7

1

Insertion Loss vs. Temperature

<!-- image -->

Return Loss vs. Attenuation

<!-- image -->

Relative Phase vs. Attenuation

<!-- image -->

A

L

B

R

I

E

V

G

a

A

s

M

I

C

V

O

L

T

A

G

E

-

z

A

T

E

N

U

A

T

O

R

,

D

C

-

1

8

G

H

Relative Attenuation

<!-- image -->

18

Relative Attenuation vs. Control Voltage @ 10 GHz

<!-- image -->

Input IP3 vs. Attenuation*

18

<!-- image -->

<!-- image -->

v02.0717

Input IP2 vs. Attenuation*

<!-- image -->

0.25 dB Compression vs. Attenuation

<!-- image -->

## HMC346ALC3B

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 18 GHz

Second Harmonic vs. Attenuation, Pin = -8 dBm

<!-- image -->

1 dB Compression vs. Attenuation

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC346ALC3B | Alumina, White | Gold over Nickel | MSL3 [1] | 346A XXXX |

v02.0717

## Absolute Maximum Ratings

| RF Input Power | +18 dBm |
| - | - |
| DCVoltage on I Pin | +/- 0.8V |
| Control Voltage Range | 0.3 to -6V |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| Junction Temperature | +175 °C |
| Junction to Case Thermal Resistance | 10 °C/W |
| ESD Sensitivity (HBM) | Class 1A |

<!-- image -->

## Outline Drawing

<!-- image -->

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 18 GHz

| State | Bias Condition |
| - | - |
| V1 | -5 to 0V @9mATypical. |
| V2 | -5 to 0V @9mATypical. |

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

12-Terminal Ceramic Leadless Chip Carrier [LCC]

(E-12-4)

Dimensions shown in millimeters.

12-Terminal Ceramic Leadless Chip Carrier [LLC] (E-12-4)

<!-- image -->

Dimensions shown in millimeters

03-02-2017-A

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 3, 7, 9 | GND | Package bottom has exposed metal paddle that must also be connected to PCB RF ground. |  |
| 2, 8 | RF1 RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required if the RF line potential is not equal to 0V. |  |
| 4, 6 | V2, V1 | Control input (master). |  |
| 5 | I | Control input (slave). | 600 |
| 10, 11, 12 | N/C | This pin may be connected to PCB RF/DC ground. Performance will not be affected. |  |

## Single-Line Control Driver

<!-- image -->

External op-amp control circuit maintains impedance match while attenuation is varied.  Input control ranges from 0 Volts (min. attenuation) to -5.0 Volts (max. attenuation.)

Application Support: Phone: 1-800-ANALOG-D

v02.0717

## HMC346ALC3B

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 18 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation EV1HMC346ALC3B  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA RF Connector |
| J3 - J7 | DC Pin |
| U1 | HMC346ALC3B VVA |
| PCB [2] | 109739-1 Evaluation PCB |

The  circuit  board  used  in  the  application  should be  generated  with  proper  RF  circuit  design  techniques.  Signal lines at the RF ports should be 50 Ohm  impedance  and  the  package  ground  leads and package bottom should be connected directly to the PCB RF ground plane, similar to that shown above.  The evaluation circuit board shown above is available from Analog Devices Inc. upon request.

v02.0717

## GaAs MMIC VOLTAGE-VARIABLE ATTENUATOR, DC - 18 GHz