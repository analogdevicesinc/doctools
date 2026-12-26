<!-- lastmod 2020-01-24 -->
<!-- image -->

<!-- image -->

## Typical Applications

The HMC245AQS16 / 245AQS16E is ideal for:

- Basestation Infrastructure
- CATV / DBS
- Wireless Local Loop
- Test Equipment

## Functional Diagram

<!-- image -->

## Electrical Specifications,

T A = +25° C, For TTL Control and Vdd= +5V in a 50 Ohm System

| Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Insertion Loss | DC - 2.0 GHz DC - 3.0 GHz DC - 3.5 GHz |  | 0.7 0.8 1.1 | 1.0 1.3 1.5 | dB dB dB |
| Isolation | DC - 1.0 GHz DC - 2.0 GHz DC - 2.5 GHz DC - 3.5 GHz | 40 35 31 26 | 46 42 40 32 |  | dB dB dB dB |
| Return Loss 'On State' | DC - 1.5 GHz DC - 3.5 GHz |  | 23 17 |  | dB dB |
| Return Loss RF1 - 3 'Off State' | 0.3 - 3.5 GHz 0.5 - 3.5 GHz |  | 12 15 |  | dB dB |
| Input Power for 1 dB Compression | 0.3 - 2.5 GHz 0.3 - 3.5 GHz | 26 25 | 29 28 |  | dBm |
| Input Third Order Intercept (Two-tone Input Power = +10 dBm each tone) | 0.3 - 2.5 GHz 0.3 - 3.5 GHz | 44 40 | 48 44 |  | dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | 0.3 - 3.5 GHz |  | 40 150 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Speciflcations subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Application Support: Phone: 1-800-ANALOG-D

v01.0120

## HMC245AQS16E

## GaAs MMIC SP3T Non-REFLECTIVE SWITCH, DC - 3.5 GHz

## Features

Low Insertion Loss: 0.7 dB @ 2.0 GHz

Non-Reflective Design

Integrated 2:3 TTL Decoder

'All Off' Isolation State

Single Positive Supply: Vdd = +5V

16 Lead QSOP SMT Package

## General Description

The  HMC245AQS16E  is  a  low  cost  non-reflective SP3T switches in 16-lead QSOP surface  mount packages. Covering DC to 3.5 GHz, the switch offers 30 to 40 dB isolation and a low insertion loss of 0.7 dB.   A 2:3  TTL/CMOS compatible decoder is integrated on the switch requiring only 2 control lines and a single +5V bias to select each path, replacing 6 control lines normally required by GaAs SP3T switches.

<!-- image -->

v01.0120

<!-- image -->

Insertion Loss vs. Temperature

<!-- image -->

Return Loss

<!-- image -->

0.1 and 1 dB Input Compression Point

<!-- image -->

## HMC245AQS16E

## GaAs MMIC SP3T Non-REFLECTIVE SWITCH, DC - 3.5 GHz

Isolation

<!-- image -->

Off State Isolation

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

<!-- image -->

<!-- image -->

## Bias Voltage &amp; Current

| Vdd Range= +5 Vdc ±10% | Vdd Range= +5 Vdc ±10% | Vdd Range= +5 Vdc ±10% |
| - | - | - |
| Vdd (Vdc) | Idd (Typ) (mA) | Idd (Max) (mA) |
| +5 | 2.2 | 6.0 |

## TTL/CMOS Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to +0.8 Vdc @0.2 µA Typ. |
| High | +2.0 to +5 Vdc @35 µA Typ. |

v01.0120

## HMC245AQS16E

## GaAs MMIC SP3T Non-REFLECTIVE SWITCH, DC - 3.5 GHz

## Truth Table

| Control Input | Control Input | Signal Path State |
| - | - | - |
| A | B | RF COM to: |
| Low | Low | RF1 |
| High | Low | RF2 |
| Low | High | RF3 |
| High | High | All Off |

<!-- image -->

## Outline Drawing

v01.0120

<!-- image -->

## Absolute Maximum Ratings

| Bias Voltage Range (Port Vdd) | +7.0 Vdc |
| - | - |
| Control Voltage Range (A & B) | -0.5V to Vdd +1 Vdc |
| Channel Temperature | 150 °C |
| Thermal Resistance Insertion Loss Path Terminated Path | 150 °C/W 297 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| Maximum Input Power Vdd = +5 Vdc Insertion Loss Path Terminated Path | +28.5 dBm +23.4 dBm |
| ESD Sensitivity (HBM) | Class 1A |

<!-- image -->

16-Lead Shrink Small Outline Package [QSOP]

(RQ-16)

Dimensions shown in inches and (millimeters)

<!-- image -->

## Package Information

| Part Number | Package Body Material | Leadframe Plating | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC245AQS16E | RoHS-compliant Low Stress Injection Molded Plastic Silica and Silicon Impregnated | 100% Matte Tin | MSL1 [1] | H245A XXXX |

## HMC245AQS16E

## GaAs MMIC SP3T Non-REFLECTIVE SWITCH, DC - 3.5 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 6, 12, 14 | RF3, RF2, RF1, RFC | This pin is DC coupled and matched to 50 Ohms. Blocking capacitors are required. |  |
| 2 - 5, 7, 11, 13, 15, 16 | GND | This pin must be connected to PCB RF ground to maximize isolation. |  |
| 8 | Vdd | Supply Voltage +5 Vdc ±10% |  |
| 9 | B | See truth table and control voltage table. |  |
| 10 | A | See truth table and control voltage table. |  |

v01.0120

## HMC245AQS16E

## GaAs MMIC SP3T Non-REFLECTIVE SWITCH, DC - 3.5 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB EV1HMC245AQS16  [1]

| Item | Description |
| - | - |
| J1 - J4 | PCB Mount SMA RF Connector |
| J5 - J8 | DC Pin |
| C1 - C4 | 100 pF Capacitor, 0402 Pkg. |
| C5 | 10k pF Capacitor, 0603 Pkg. |
| U1 | HMC245AQS16 / 245AQS16E SP3T Switch |
| PCB [2] | 106536 Evaluation PCB |

The circuit board used in the application should be generated with proper RF circuit design techniques. Signal  lines  at  the  RF  port  should  have  50  ohm impedance and the package ground leads should be connected directly to the ground plane similar to that shown above. The evaluation circuit board shown  above  is  available  from  Analog  Devices upon request.

v01.0120

## GaAs MMIC SP3T Non-REFLECTIVE SWITCH, DC - 3.5 GHz