<!-- lastmod 2018-08-16 -->
<!-- image -->

<!-- image -->

## Typical Applications

The HMC468ALP3E is ideal for:

- Cellular; UMTS/3G Infrastructure
- Fixed Wireless &amp; WLL
- Microwave Radio &amp; VSAT
- Test Equipment

## Functional Diagram

<!-- image -->

v01.0818

## 1dB LSB GaAs MMIC 3-BIT DIGITAL POSITIVE CONTROL ATTENUATOR, DC - 6GHz

## Features

1 dB LSB Steps to 7 dB

High IP3:  +55 dBm

- ± 0.25 dB Typical Bit Error

Single Control Line Per Bit

Single +5V Supply

16 Lead 3x3 mm SMT Package: 9 mm 2

## General Description

The  HMC468ALP3E  is  a  broadband  3-bit  GaAs IC  digital  attenuators  in  a  low  cost  leadless  surface  mount  package.  Covering  DC  to  6.0  GHz, the  insertion  loss  is  less  than  1  dB  typical  up  to  4 GHz.  The attenuator bit values are 1 (LSB), 2 and 4 dB for a total attenuation of  7 dB.  Attenuation accuracy is excellent at ±0.4 dB typical step error with an IIP3 of +55 dBm. Three control voltage inputs, toggled between 0 and +5V, are used to select each attenuation state.  A single Vdd bias of +5V is required.

## Electrical Specifications, T A = +25° C, With Vdd = +5V &amp; Vctl = 0/+5V

| Parameter | Frequency (GHz) | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 2.5 GHz 2.5 - 4.5 GHz 4.5 - 6.0 GHz |  | 0.5 0.7 0.9 | 1.0 1.2 1.4 | dB dB dB |
| Attenuation Range | DC - 6 GHz |  | 7 |  | dB |
| Return Loss (RF1 & RF2, All Atten. States) | DC - 6 GHz |  | 20 |  | dB |
| Attenuation Accuracy: (Referenced to Insertion Loss) | DC - 2.5 GHz 2.5 - 6.0 GHz 2.5 - 6.0 GHz | ± 0.2 + 2% of Atten. Setting Max. ± 0.3 + 3% of Atten. Setting Max. ± 0.4 + 4% of Atten. Setting Max. | ± 0.2 + 2% of Atten. Setting Max. ± 0.3 + 3% of Atten. Setting Max. ± 0.4 + 4% of Atten. Setting Max. | ± 0.2 + 2% of Atten. Setting Max. ± 0.3 + 3% of Atten. Setting Max. ± 0.4 + 4% of Atten. Setting Max. | dB dB dB |
| Input Power for 0.1 dB Compression | 0.25 - 6.0 GHz |  | 26 |  | dBm |
| Input Third Order Intercept Point (Two-Tone Input Power= 0 dBm Each Tone) | 0.25 - 6.0 GHz |  | 55 |  | dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 6 GHz |  | 60 80 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Speciflcations subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Application Support: Phone: 1-800-ANALOG-D

## HMC468ALP3E

Insertion Loss

<!-- image -->

<!-- image -->

v01.0818

## 1dB LSB GaAs MMIC 3-BIT DIGITAL POSITIVE CONTROL ATTENUATOR, DC - 6GHz

Return Loss RF1, RF2 (Only Major States are Shown)

Normalized Attenuation

<!-- image -->

(Only Major States are Shown)

Bit Error vs. Frequency

<!-- image -->

(Only Major States are Shown)

<!-- image -->

<!-- image -->

Bit Error vs. Attenuation State

<!-- image -->

Relative Phase vs. Frequency (Only Major States are Shown)

<!-- image -->

## HMC468ALP3E

<!-- image -->

<!-- image -->

## Step Error

Between Successive Attenuation States

<!-- image -->

v01.0818

## 1dB LSB GaAs MMIC 3-BIT DIGITAL POSITIVE CONTROL ATTENUATOR, DC - 6GHz

## Truth Table

| Control Voltage Input | Control Voltage Input | Control Voltage Input | Attenuation Setting RF1 - RF2 |
| - | - | - | - |
| V1 4 dB | V2 2 dB | V3 1 dB | Attenuation Setting RF1 - RF2 |
| High | High | High | Reference I.L. |
| High | High | Low | 1 dB |
| High | Low | High | 2 dB |
| Low | High | High | 4 dB |
| Low | Low | Low | 7 dB |
| Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. | Any combination of the above states will provide an attenuation approximately equal to the sum of the bits selected. |

## Bias Voltage &amp; Current

| Vdd Range= +5.0 Vdc ± 10% | Vdd Range= +5.0 Vdc ± 10% | Vdd Range= +5.0 Vdc ± 10% |
| - | - | - |
| Vdd (Vdc) | Idd (Typ.) (mA) | Idd (Max.) (mA) |
| +5.0 | 1.05 | 1.8 |

## TTL/CMOS Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to 0.8 Vdc @-0.05 uA Typ. |
| High | +2.0 to +5.0 Vdc @40 uA Typ. |

<!-- image -->

v01.0818

<!-- image -->

## 1dB LSB GaAs MMIC 3-BIT DIGITAL POSITIVE CONTROL ATTENUATOR, DC - 6GHz

## Absolute Maximum Ratings

| RF Input Power | +30 dBm |
| - | - |
| Control Voltage (V1 to V3) | -0.5 Vdc to Vdd +1 Vdc |
| Bias Voltage (Vdd) | +7 Vdc |
| Channel Temperature | 150 °C |
| Continuous Pdiss (T = 85 °C) (derate 10. 1mW/ °C above 85 °C) | 0.657W |
| Thermal Resistance | 99 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [1] |
| - | - | - | - | - |
| HMC468ALP3E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [2] | 468A XXXX |

- [2] Max peak reflow temperature of 260 °C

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

## HMC468ALP3E

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 3, 4, 8, 9, 10, 12 | N/C | These pins should be connected to PCB RF ground to maximize performance. |  |
| 2, 11 | RF1, RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required |  |
| 13 - 15 | V1 - V3 | See truth table and control voltage table. |  |
| 5 - 7 | ACG1 - ACG3 | External capacitor to ground is required. Select value for lowest frequency of operation. Place capacitor as close to pins as possible. |  |
| 16 | Vdd | Supply Voltage |  |
|  | GND | Package bottom has an exposed metal paddle that must be connected to RF/DC ground. |  |

## Application Circuit

v01.0818

## 1dB LSB GaAs MMIC 3-BIT DIGITAL POSITIVE CONTROL ATTENUATOR, DC - 6GHz

<!-- image -->

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 107302 - HMC468ALP3  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount SMA Connector |
| J3 - J7 | DC Pin |
| C1 | 1000 pF Capacitor, 0603 Pkg. |
| C2, C3 | 100 pF Capacitor, 0402 Pkg. |
| C4 | 3300 pF Capacitor, 0603 Pkg. |
| U1 | HMC468ALP3E Digital Attenuator |
| PCB [2] | 107300 Evaluation PCB |

[1] Reference this number when ordering complete evaluation PCB

[2] Circuit Board Material: Rogers 4350

The circuit board used in the application should use RF circuit  design  techniques.  Signal  lines  should have 50 Ohm impedance while the package ground leads  and  exposed  paddle  should  be  connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect  the  top  and  bottom  ground  planes.  The evaluation  circuit  board  shown  is  available  from Analog Devices, upon request.

v01.0818

## 1dB LSB GaAs MMIC 3-BIT DIGITAL POSITIVE CONTROL ATTENUATOR, DC - 6GHz

## HMC468ALP3E