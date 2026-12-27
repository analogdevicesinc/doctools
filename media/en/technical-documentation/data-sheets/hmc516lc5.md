<!-- lastmod 2017-07-14 -->
<!-- image -->

## Typical Applications

The HMC516LC5 is ideal for use as a LNA or driver amplifier for:

- Point-to-Point Radios
- Point-to-Multi-Point Radios &amp; VSAT
- Test Equipment and Sensors
- Military

## Functional Diagram

## HMC516LC5

## SMT PHEMT LOW NOISE AMPLIFIER, 9 - 18 GHz

## Features

Noise Figure: 2 dB

Gain: 20 dB

OIP3: +25 dBm

Single Supply: +3V @ 65 mA

50 Ohm Matched Input/Output

RoHS Compliant 5x5 mm Package

## General Description

<!-- image -->

The  HMC516LC5  is  a  high  dynamic  range  GaAs pHEMT MMIC Low Noise Amplifier (LNA) housed in a leadless 'Pb free' RoHS compliant SMT package. The  HMC516LC5  provides  20  dB  of  small  signal gain,  2  dB  of  noise  figure  and  has  an  output  IP3  of +25 dBm. The P1dB output power of +13 dBm enables the LNA to also function as a LO driver for balanced, I/Q or image reject mixers. The HMC516LC5  allows the use of surface mount manufacturing techniques.

## Electrical Specifications, T A = +25° C, Vdd 1, 2, 3 = +3V

| Parameter | Min. | Typ. | Max. | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - | - | - |
| Frequency Range |  | 9 - 12 |  |  | 12 - 18 |  | GHz |
| Gain | 17.5 | 20 |  | 18 | 20.5 |  | dB |
| Gain Variation Over Temperature |  | 0.015 | 0.025 |  | 0.015 | 0.025 | dB/ °C |
| Noise Figure |  | 2.0 | 2.5 |  | 2.0 | 2.5 | dB |
| Input Return Loss |  | 10 |  |  | 10 |  | dB |
| Output Return Loss |  | 12 |  |  | 12 |  | dB |
| Output Power for 1 dB Compression (P1dB) |  | 13 |  |  | 14 |  | dBm |
| Saturated Output Power (Psat) |  | 15 |  |  | 16 |  | dBm |
| Output Third Order Intercept (IP3) |  | 25 |  |  | 25 |  | dBm |
| Supply Current (Idd)(Vdd = +3V) |  | 65 | 88 |  | 65 | 88 | mA |

v05.0717

<!-- image -->

v05.0717

Broadband Gain &amp; Return Loss

<!-- image -->

Input Return Loss vs. Temperature

<!-- image -->

Noise Figure vs. Temperature

<!-- image -->

## HMC516LC5

## SMT PHEMT LOW NOISE AMPLIFIER, 9 - 18 GHz

Gain vs. Temperature

<!-- image -->

Output Return Loss vs. Temperature

<!-- image -->

Output IP3 vs. Temperature

<!-- image -->

<!-- image -->

v05.0717

P1dB vs. Temperature

<!-- image -->

Reverse Isolation vs. Temperature

<!-- image -->

## HMC516LC5

## SMT PHEMT LOW NOISE AMPLIFIER, 9 - 18 GHz

Psat vs. Temperature

<!-- image -->

Power Compression @ 12 GHz

<!-- image -->

Gain, Noise Figure &amp; Power vs. Supply Voltage @ 12 GHz

<!-- image -->

<!-- image -->

v05.0717

## Absolute Maximum Ratings

| Drain Bias Voltage (Vdd1, Vdd2, Vdd3) | +4 Vdc |
| - | - |
| RF Input Power (RFIN)(Vdd = +3.0 Vdc) | +5 dBm |
| Channel Temperature | 175 °C |
| Continuous Pdiss (T= 85 °C) (derate 14 mW/°C above 85 °C) | 1.17W |
| Thermal Resistance (channel to die bottom) | 76.9 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| HMC516LC5 | Alumina, White | Gold over Nickel | MSL3 [1] | H516 XXXX |

## SMT PHEMT LOW NOISE AMPLIFIER, 9 - 18 GHz

## Typical Supply Current vs. Vdd

| Vdd (V) | Idd (mA) |
| - | - |
| +2.5 | 61 |
| +3.0 | 65 |
| +3.5 | 69 |

Note: Amplifier will operate over full voltage range shown above.

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 2, 6 - 19, 23 - 24, 32 | GND | This pin may be connected to RF/DC ground. Performance will not be affected. |  |
| 4 | RFIN | This pin is AC coupled and matched to 50 Ohms. |  |
| 30, 28, 26 | Vdd1, 2, 3 | Power Supply Voltage for the amplifier. External bypass capacitors of 100 pF and 2.2 µF are required. |  |
| 21 | RFOUT | This pin is AC coupled and matched to 50 Ohms. |  |
| 3, 5, 20, 22, 25, 27, 29, 31 | GND | These pins and package bottom must be connected to RF/DC ground. |  |

## Application Circuit

| Component | Value |
| - | - |
| C1, C2, C3 | 100 pF |
| C4, C5, C6 | 2.2 µF |

<!-- image -->

v05.0717

## HMC516LC5

## SMT PHEMT LOW NOISE AMPLIFIER, 9 - 18 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 110431  [1]

| Item | Description |
| - | - |
| J1 - J2 | PCB Mount K Connector |
| J3 | 2 mm DC Header |
| C1 - C3 | 100 pF Capacitor, 0402 Pkg. |
| C4 - C6 | 2.2 µF Capacitor, Tantalum |
| U1 | HMC516LC5 Amplifier |
| PCB [2] | 109001 Evaluation PCB |

[2] Circuit Board Material: Rogers 4350

The circuit board used in the application should use RF circuit  design  techniques.  Signal  lines  should have 50 Ohm impedance while the package ground leads  and  exposed  paddle  should  be  connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect  the  top  and  bottom  ground  planes.  The evaluation board should be mounted to an appropriate heat sink. The evaluation circuit board shown is available from Analog Devices, upon request.

v05.0717

## HMC516LC5

## SMT PHEMT LOW NOISE AMPLIFIER, 9 - 18 GHz