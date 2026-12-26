<!-- lastmod 2017-06-23 -->
<!-- image -->

## Typical Applications

The HMC574AMS8E is ideal for:

- Cellular/3G Infrastructure
- Private Mobile Radio Handsets
- WLAN, WiMAX &amp; WiBro
- Automotive Telematics
- Test Equipment

## Functional Diagram

Electrical Specifications,

<!-- image -->

## T A = +25° C, Vctl = 0/+5 Vdc, Vdd = +5 Vdc (Unless Otherwise Stated), 50 Ohm System

| Parameter | Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - | - |
| Insertion Loss | Insertion Loss | DC - 1.0 GHz DC - 2.0 GHz DC - 2.5 GHz DC - 3.0 GHz |  | 0.25 0.3 0.4 0.5 | 0.5 0.6 0.7 0.8 | dB dB dB dB |
| Isolation |  | DC - 1.0 GHz DC - 2.0 GHz DC - 2.5 GHz DC - 3.0 GHz | 26 24 21 16 | 30 28 25 20 |  | dB dB dB dB |
| Return Loss | Return Loss | DC - 1.0 GHz DC - 2.0 GHz DC - 2.5 GHz DC - 3.0 GHz |  | 35 30 25 22 |  | dB dB dB dB |
| Input Power for 1dB Compression Vctl = 0/+3V Vctl = 0/+5V | Vctl = 0/+8V | 0.5 - 3.0 GHz | 31 35 37 | 34 38 39 |  | dBm dBm dBm |
| Input Third Order Intercept P tone = Two-tone Input Power (Each Tone) | Vctl = 0/+3V, P tone = +23 dBm Vctl = 0/+5V, P tone = +27 dBm Vctl = 0/+8V, P tone = +27 dBm | 0.5 - 3.0 GHz |  | 63 63 63 |  | dBm dBm dBm |
| Switching Characteristics | tRISE, tFALL (10/90% RF) tON, tOFF (50% CTL to 10/90% RF) | DC - 3.0 GHz |  | 40 70 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Speciflcations subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Application Support: Phone: 1-800-ANALOG-D

v01.0316

## HMC574AMS8E

## GaAs MMIC 5 WATT T/R SWITCH DC - 3 GHz

## Features

Low Insertion Loss: 0.3 dB High Third Order Intercept:  +63 dBm Isolation: 30 dB Single Positive Supply: +3 to +8V SMT Package:  MSOP8

## General Description

The HMC574AMS8E  is  low-cost SPDT  switch in 8-lead MSOP  packages  for  use in transmit/ receive applications which requires very low distortion at high incident power levels. The device  can  control  signals  from  DC  to  3  GHz  and is especially suited for Cellular/3G infrastructure, WiMAX  and  WiBro  applications  with  only  0.3  dB typical  insertion  loss.  The  design  provides  5  watt power  handling  performance  and  +63  dBm  third order  intercept  at  +8  Volt  bias.  RF1  and  RF2  are reflective shorts when 'Off'.

<!-- image -->

## Insertion Loss

<!-- image -->

RF1 to RF2 Isolation

<!-- image -->

Input P0.1dB vs. Vdd

<!-- image -->

v01.0316

## HMC574AMS8E

## GaAs MMIC 5 WATT T/R SWITCH DC - 3 GHz

Isolation Between RFC &amp; RF1/RF2

<!-- image -->

Return Loss

<!-- image -->

Input P1dB vs. Vdd

<!-- image -->

4

<!-- image -->

v01.0316

Input IP3 vs. Input Power @ 900 MHz

<!-- image -->

Input Third Order Intercept

<!-- image -->

2nd &amp; 3rd Harmonics @ 900 MHz Vdd = +5 Volts

<!-- image -->

## GaAs MMIC 5 WATT T/R SWITCH DC - 3 GHz

Input IP3 vs. Input Power @ 1900 MHz

<!-- image -->

2nd &amp; 3rd Harmonics @ 900 MHz Vdd = +3 Volts

<!-- image -->

2nd &amp; 3rd Harmonics @ 900 MHz Vdd = +8 Volts

<!-- image -->

<!-- image -->

v01.0316

## Input P0.1dB vs. Vdd

<!-- image -->

## Absolute Maximum Ratings

| Max. Input Power V dd = 0/+8V | 0.5 - 2.5 GHz | 39 dBm |
| - | - | - |
| Bias Voltage Range (Vdd) | Bias Voltage Range (Vdd) | -0.2 to +10 Vdc |
| Control Voltage Range (A & B) | Control Voltage Range (A & B) | -0.2 to +Vdd Vdc |
| Channel Temperature | Channel Temperature | 150 °C |
| Continuous Pdiss ( T= + 85 °C) (derate 10 mW/°C above 85 °C) | Continuous Pdiss ( T= + 85 °C) (derate 10 mW/°C above 85 °C) | 0.775W |
| Thermal Resistance | Thermal Resistance | 83.9 °C/W |
| Storage Temperature | Storage Temperature | -65 to +150 °C |
| Operating Temperature | Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | ESD Sensitivity (HBM) | Class 1A |

<!-- image -->

## HMC574AMS8E

## GaAs MMIC 5 WATT T/R SWITCH DC - 3 GHz

## Input P1dB vs. Vdd

<!-- image -->

## Bias Voltage &amp; Current

| Vdd (Vdc) | Typical Idd (µA) |
| - | - |
| +3 | 0.5 |
| +5 | 1 |
| +8 | 20 |

## Control Voltages

| State | Bias Condition |
| - | - |
| Low | 0 to +0.2 Vdc @1µATypical |
| High | Vdd ± 0.2 Vdc @1µATypical |

## Truth Table

| Control Input (Vctl) | Control Input (Vctl) | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFC to RF1 | RFC to RF2 |
| High | Low | Off | On |
| Low | High | On | Off |

<!-- image -->

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC574AMS8E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [1] | H574A XXXX |

- [1] Max peak reflow temperature of 260 °C
- [2] 4-Digit lot number XXXX

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | A | See truth table and control voltage table. |  |
| 2 | B | See truth table and control voltage table. |  |
| 3, 5, 8 | RFC, RF1, RF2 | This pin is DC coupled and matched to 50 Ohm. Blocking capacitors are required. |  |
| 4 | Vdd | Supply Voltage. |  |
| 6, 7 | GND | This pin must be connected to RF/DC ground. |  |

v01.0316

## GaAs MMIC 5 WATT T/R SWITCH DC - 3 GHz

<!-- image -->

## HMC574AMS8E

<!-- image -->

## Typical Application Circuit

Notes:

1.   Set logic gate and switch Vdd = +3V to +5V and use HCT series logic to provide a TTL driver interface.
2.  Control inputs A/B can be driven directly with CMOS logic (HC) with Vdd of +3 to +8 Volts applied to the CMOS logic gates and to pin 4 of the RF switch.
3.  DC Blocking capacitors are required for each RF port as shown. Capacitor value determines lowest  frequency of operation.
4.  Highest RF signal power capability is achieved with Vdd set to +8V. The switch will operate properly (but at lower RF power capability) at bias voltages down to +3V.

## Evaluation Circuit Board

<!-- image -->

## HMC574AMS8E

## GaAs MMIC 5 WATT T/R SWITCH DC - 3 GHz

<!-- image -->

## List of Materials for Evaluation PCB EV1HMC574AMS8  [1]

| Item | Description |
| - | - |
| J1 - J3 | PCB Mount SMA RF Connector |
| J4 - J7 | DC Pin |
| C1 - C3 | 100 pF capacitor, 0402 Pkg. |
| C4 | 10,000 pF capacitor, 0603 Pkg. |
| R1, R2 | 100 Ohm resistor, 0402 Pkg. |
| U1 | HMC574AMS8E T/R Switch |
| PCB [2] | 104122 Evaluation PCB |

The  circuit  board  used  in  the  application  should be  generated  with  proper  RF  circuit  design  techniques. Signal lines at the RF port should have 50 Ohm  impedance  and  the  package  ground  leads and package bottom should be connected directly to  the  ground  plane  similar  to  that  shown  above. The evaluation circuit board shown above is available from Analog Devices Inc upon request.

v01.0316