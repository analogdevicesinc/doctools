<!-- lastmod 2017-01-13 -->
<!-- image -->

## Typical Applications

The HMC784AMS8GE is ideal for:

- Cellular/4G Infrastructure
- WiMAX, WiBro &amp; Fixed Wireless
- Automotive Telematics
- Mobile Radio
- Test Equipment

## Functional Diagram

Electrical Specifications,

<!-- image -->

## T A = +25° C, Vctl = 0/Vdd, Vdd = +5V (Unless Otherwise Stated), 50 Ohm System

| Parameter | Parameter | Frequency | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - | - |
| Insertion Loss | Insertion Loss | DC - 1.0 GHz DC - 2.0 GHz DC - 2.5 GHz DC - 3.0 GHz DC - 4.0 GHz |  | 0.3 0.3 0.4 0.4 0.7 | 0.6 0.8 0.9 1.0 1.5 | dB dB dB dB dB |
| Isolation | Isolation | DC - 4.0 GHz | 24 | 28 |  | dB |
| Return Loss (On State) | DC - 1.0 GHz DC - 2.0 GHz DC - 3.0 GHz DC - 4.0 GHz |  |  | 30 26 20 14 |  | dB dB dB dB |
| Input Power for 0.1dB Compression | Vdd = +3V Vdd = +5V Vdd = +8V | 1.0 - 4.0 GHz |  | 31 36 38 |  | dBm dBm dBm |
| Input Power for 1dB Compression | Vdd = +3V Vdd = +5V Vdd = +8V | 0.1 - 4.0 GHz | 32 35 38 | 33 38 40 |  | dBm dBm dBm |
| Input Third Order Intercept (Two-tone input power = +27 dBm each tone) | 0.02 - 0.1 GHz 0.1 - 2.0 GHz 0.1 - 3.0 GHz 0.1 - 4.0 GHz |  |  | 61 62 60 |  | dBm dBm dBm dBm |
|  |  |  |  | 61 |  |  |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Speciflcations subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  Inc., One Technology Way, P.O. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · Order online at www.analog.com Application Support: Phone: 1-800-ANALOG-D

v01.0117

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

## Features

Input P1dB: +40 dBm @ Vdd = +8V

High Third Order Intercept: +60 dBm

Positive Control: +3 to +8 V

Low Insertion Loss: 0.3 dB

MSOP8G Package: 14.8 mm 2

## General Description

The HMC784AMS8GE is a high power SPDT switch in an 8-lead MSOPG package for use in transmit-receive  applications  which  require  very  low  distortion  at high input signal power levels. The device can control  signals  from  DC  to  4  GHz.  The  design  provides exceptional intermodulation performance; &gt; +60 dBm third  order  intercept  at  +5V  bias.  RF1  and  RF2  are reflective shorts when 'OFF'. On-chip circuitry allows single positive supply operation from +3 Vdc to +8 Vdc at very low DC current with control inputs compatible with CMOS logic families.

<!-- image -->

v01.0117

<!-- image -->

Insertion Loss vs. Vdd

<!-- image -->

Return Loss

<!-- image -->

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

<!-- image -->

Isolation vs. Vdd

<!-- image -->

RF1 to RF2 Isolation

<!-- image -->

Input P1dB vs. Vdd

<!-- image -->

v01.0117

<!-- image -->

<!-- image -->

<!-- image -->

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

4

<!-- image -->

<!-- image -->

Input IP3 vs. Tone Power @ Vdd = +8V

<!-- image -->

<!-- image -->

v01.0117

Input IP3 vs. Temperature 27 dBm Tones, Vdd = +3V

<!-- image -->

Input IP3 vs. Temperature 27 dBm Tones, Vdd = +8V

<!-- image -->

Input IP3 vs. Tone Power @ Vdd = +5V

<!-- image -->

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

4

<!-- image -->

<!-- image -->

<!-- image -->

v01.0117

## Bias Voltage &amp; Current

| Vdd (V) | Typical Idd (µA) |
| - | - |
| +3 | 0.5 |
| +5 | 2 |
| +8 | 20 |

## Truth Table

| Control Input (Vctl) | Control Input (Vctl) | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFC to RF1 | RFC to RF2 |
| High | Low | Off | On |
| Low | High | On | Off |

## Absolute Maximum Ratings

| RF Input Power (Vdd = +8V, 50 Ohm source & load impedances) | +39 dBm (T = +85 °C) |
| - | - |
| Supply Voltage Range (Vdd) (Vctl = 0V) | -0.2 to +9V |
| Control Voltage Range (A & B) | -0.2 to Vdd +0.5V |
| Channel Temperature | 150 °C |
| Continuous Pdiss (T = 85 °C) (derate 25 mW/°C above 85 °C) | 1.217W |
| Thermal Resistance (Channel to ground paddle) | 53.4 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Rating | Class 1A HBM |

Note: DC blocking capacitors are required at ports RFC, RF1  and  RF2.  Their  value  will  determine  the  lowest transmission frequency.

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

## Control Voltages &amp; Currents

| State | Vdd = +3V (µA) | Vdd = +5V (µA) | Vdd = +8V (µA) |
| - | - | - | - |
| Low (0 to +0.2V) | 0.5 | 2.0 | 20 |
| High (Vdd ±0.2V) | 0.1 | 0.1 | 0.1 |

<!-- image -->

<!-- image -->

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [1] |
| - | - | - | - | - |
| HMC784AMS8GE | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [2] | H784A XXXX |

- [1] 4-Digit lot number XXXX
- [2] Max peak reflow temperature of 260 °C

v01.0117

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

<!-- image -->

## HMC784AMS8GE

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | A | See truth table and control voltage table. |  |
| 2 | B | See truth table and control voltage table. |  |
| 3, 5, 8 | RFC, RF1, RF2 | This pin is DC coupled and matched to 50 Ohms. Blocking capacitors are required. |  |
| 4 | Vdd | Supply Voltage |  |
| 6, 7 | GND | Package bottom must also be connected to PCB RF ground. |  |

## Typical Application Circuit

## Notes:

1.   Set logic gate and switch Vdd:
2. For Vdd = +3V to +7V, use HCT series logic to provide a TTL driver interface.

For Vdd = +3V to +8V, use NXP Hex Inverter, HEF 4069UB or similar.

2.  Control inputs A/B can be driven directly with CMOS logic with Vdd of +3 to +8 Volts applied to the CMOS logic gates and to pin 4 of the RF switch.
3.  DC Blocking capacitors are required for each RF port as shown.  Capacitor value determines lowest frequency of operation.
4.  Highest RF signal power capability is achieved with V set to +8V.  The switch will operate properly (but at lower RF power capability) at bias voltages down to +3V.

<!-- image -->

v01.0117

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz

<!-- image -->

## Evaluation Circuit Board

<!-- image -->

## List of Materials for Evaluation EV1HMC784AMS8G  [1]

| Item | Description |
| - | - |
| J1 - J3 | PCB Mount SMA RF Connector |
| J4 - J7 | DC Pin |
| C1 - C3 | 100 pF capacitor, 0402 Pkg. |
| C4 | 10 KpF capacitor, 0603 Pkg. |
| R1 - R3 | 100 Ohm Resistor, 0402 Pkg. |
| U1 | HMC784AMS8GE T/R Switch |
| PCB [2] | 104122 Evaluation PCB |

The  circuit  board  used  in  the  final  application should be generated with proper RF circuit design techniques. Signal lines at the RF port should have 50 Ohm impedance and the package ground leads and package bottom should be connected directly to  the  ground  plane  similar  to  that  shown  above. The evaluation circuit board shown above is available from Analog Devices Inc. upon request.

v01.0117

## HMC784AMS8GE

## GaAs MMIC 10 WATT T/R SWITCH DC - 4 GHz