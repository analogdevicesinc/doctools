<!-- lastmod 2016-04-27 -->
<!-- image -->

## Typical Applications

The HMC244AG16 is ideal for:

- Telecom Infrastructure
- Military Radios, Radar &amp; ECM
- Space Applications
- Test Instrumentation

## Functional Diagram

<!-- image -->

## HMC244AG16

v0 2 .0116

## GaAs MMIC SP4T NON-REFLECTIVE SWITCH, DC - 4 GHz

## Features

Low Insertion Loss:  0.9 dB

Non-Reflective Design

Integrated 2:4 TTL Decoder

Single Positive Supply:  Vdd = +5V, +3V

16 Lead Hermetic SMT Package

## General Description

The HMC244AG16 is a non-reflective SP4T switch in a  16  lead  glass/metal  (hermetic)  package.  Covering DC  to  4  GHz,  the  switch  offers  30~50  dB  isolation and a low insertion loss of 0.9 dB through 3 GHz. A 2:4  TTL/CMOS compatible decoder is integrated on the switch requiring only 2 control lines and a positive 5V bias to select each path, replacing 8 control lines normally required by GaAs SP4T switches.

## Electrical Specifications, T A = +25° C, With 0/+5V Control, 50 Ohm System

| Parameter | Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - | - |
| Insertion Loss | Insertion Loss | DC - 1.0 GHz DC - 3.0 GHz DC - 3.5 GHz DC - 4.0 GHz |  | 0.6 0.9 1.0 1.2 | 0.9 1.1 1.4 1.8 | dB dB dB dB |
| Isolation | Isolation | DC - 1.0 GHz DC - 2.0 GHz DC - 3.0 GHz DC - 4.0 GHz | 40 36 30 24 | 45 40 35 28 |  | dB dB dB dB |
| Return Loss | 'On State' | DC - 3.5 GHz DC - 4.0 GHz |  | 22 16 |  | dB dB |
| Return Loss | RF 1 -4 'Off State' | 0.2 - 4.0 GHz 0.5 - 4.0 GHz |  | 10 15 |  | dB dB |
| Input Power for 1 dB Compression | Input Power for 1 dB Compression | 0.5 - 4.0 GHz | 24 | 28 |  | dBm |
| Input Third Order Intercept (Two-Tone Input Power = +10 dBm Each Tone) | Input Third Order Intercept (Two-Tone Input Power = +10 dBm Each Tone) | 0.5 - 3.0 GHz 0.5 - 4.0 GHz | 43 40 | 47 45 |  | dBm dBm |
| Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | Switching Characteristics tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 4.0 GHz |  | 40 150 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Speciflcations subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Application Support: Phone: 1-800-ANALOG-D

<!-- image -->

Insertion Loss

<!-- image -->

## Return Loss

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

## HMC244AG16

v0 2 .0116

## GaAs MMIC SP4T NON-REFLECTIVE SWITCH, DC - 4 GHz

<!-- image -->

0.1 and 1 dB Input Compression Point

<!-- image -->

0.1 and 1 dB Input Compression Point, 3V

<!-- image -->

<!-- image -->

## Absolute Maximum Ratings

| Bias Voltage Range (Port Vdd) | +7.0 Vdc |
| - | - |
| Control Voltage Range (A & B) | -0.5V to Vdd +1 Vdc |
| Channel Temperature | 150 °C |
| Thermal Resistance (Insertion Loss Path) | 171 °C/W |
| Thermal Resistance (Terminated Path) | 332 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| Maximum Input Power Vdd = +5 Vdc | +20 dBm (0.05 - 0.5 GHz) +27 dBm (0.5 - 3.5 GHz) |

<!-- image -->

## HMC244AG16

v0 2 .0116

## GaAs MMIC SP4T NON-REFLECTIVE SWITCH, DC - 4 GHz

## Bias Voltage &amp; Current

| Vdd Range= +5 Vdc ±10% | Vdd Range= +5 Vdc ±10% | Vdd Range= +5 Vdc ±10% |
| - | - | - |
| Vdd (Vdc) | Idd (Typ) (mA) | Idd (Max) (mA) |
| +5 | 3 | 7.0 |
| +3 | 7 | 7.0 |

## TTL/CMOS Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to +0.8 Vdc @0.5 µA Typ. |
| High | +2.0 to +Vdd @70 µA Typ. |

## Truth Table

| Control Input | Control Input | Signal Path State |
| - | - | - |
| A | B | RF COM to: |
| Low | Low | RF1 |
| High | Low | RF2 |
| Low | High | RF3 |
| High | High | RF4 |

<!-- image -->

## Outline Drawing

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 3, 5, 10, 12, 13, 14, 16 | GND | Package bottom has exposed metal paddle that must also be connected to PCB RF ground. |  |
| 2, 4, 9, 11, 15 | RF4, RF3, RF2, RF1, RFC | These pins are DC coupled and matched to 50 Ohms. Blocking capacitors are required. |  |
| 6 | Vdd | Supply Voltage +5 Vdc ±10% |  |
| 7 | B | See truth table and control voltage table. |  |
| 8 | A | See truth table and control voltage table. |  |

## HMC244AG16

v0 2 .0116

## GaAs MMIC SP4T NON-REFLECTIVE SWITCH, DC - 4 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB EV1HMC244AG16  [1]

| Item | Description |
| - | - |
| J1 - J5 | PCB Mount SMA RF Connector |
| J6 - J8 | DC Pin |
| C1 - C5 | 330 pF Capacitors, 0402 Pkg. |
| U1 | HMC244AG16 SP4T Switch |
| PCB [2] | 103137 Evaluation PCB |

The circuit board used in the application should be generated with proper RF circuit design techniques. Signal  lines  at  the  RF  port  should  have  50  ohm impedance  and  the  package  ground  leads  and package  bottom  should  be  connected  directly  to the ground plane similar to that shown above. The evaluation  circuit  board  shown  above  is  available from Analog Devices upon request.

v0 2 .0116

## GaAs MMIC SP4T NON-REFLECTIVE SWITCH, DC - 4 GHz