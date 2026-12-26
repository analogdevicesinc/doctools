<!-- lastmod 2015-04-27 -->
<!-- image -->

<!-- image -->

## Typical Applications

The HMC788LP2E is ideal for:

- Cellular/3G &amp; LTE/WiMAX/4G
- LO Driver Applications
- Microwave Radio
- Test &amp; Measurement Equipment
- UWB Communications

## Functional Diagram

<!-- image -->

## Electrical Specifications, Vcc = 5V, T A = +25° C

| Parameter | Parameter | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Gain | DC - 6.0 GHz 6.0 - 10.0 GHz | 12 9 | 14 12 |  | dB dB |
| Gain Variation Over Temperature | DC - 6.0 GHz 6.0 - 10.0 GHz |  | 0.012 0.025 |  | dB/ °C dB/ °C |
| Return Loss Input | DC - 6.0 GHz 6.0 - 10.0 GHz |  | 16 9 |  | dB dB |
| Return Loss Output | DC - 6.0 GHz 6.0 - 10.0 GHz |  | 9 15 |  | dB dB |
| Reverse Isolation | DC - 10.0 GHz |  | 25 |  | dB |
| Output Power for 1 dB Compression (P1dB) | DC - 6.0 GHz 6.0 - 10.0 GHz | 18 15 | 20 18 |  | dBm dBm |
| Output Third Order Intercept (IP3) | DC - 6.0 GHz 6.0 - 10.0 GHz |  | 30 27 |  | dBm dBm |
| Noise Figure | DC - 6.0 GHz 6.0 - 10.0 GHz |  | 7 9 |  | dB |
| Supply Current (Icq) | Supply Current (Icq) |  | 76 |  | mA |

Note:  Data taken with broadband bias tee on device output.

v03.0913

## HMC788LP2E

## pHEMT GAIN BLOCK MMIC AMPLIFIER, DC - 10 GHz

## Features

P1dB Output Power: +20 dBm

Output IP3: +30 dBm

Gain: 14 dB

50 Ohm I/O's

6 Lead 2x2 mm DFN SMT Package: 4 mm 2

## General Description

The  HMC788LP2E  is  a  GaAs  pHEMT  Gain  Block MMIC  SMT  DC  to  10  GHz  amplifier.  This  2x2  mm DFN  packaged  amplifier  can  be  used  as  either  a cascadable 50 Ohm gain stage or to drive the LO port of many of HIttite's single and double-balanced mixers with up to +20 dBm output power. The HMC788LP2E offers  14  dB  of  gain  and  an  output  IP3  of  +30  dBm while  requiring  only  76  mA  from  a  +5V  supply.  The Darlington feedback pair exhibits reduced sensitivity to normal process variations and yields excellent gain stability  over  temperature  while  requiring  a  minimal number of external bias components.

<!-- image -->

v03.0913

<!-- image -->

Broadband Gain &amp; Return Loss

<!-- image -->

Input Return Loss vs. Temperature

<!-- image -->

Reverse Isolation vs. Temperature

<!-- image -->

## HMC788LP2E

## pHEMT GAIN BLOCK MMIC AMPLIFIER, DC - 10 GHz

<!-- image -->

Output Return Loss vs. Temperature

<!-- image -->

Noise Figure vs. Temperature

<!-- image -->

<!-- image -->

<!-- image -->

P1dB vs. Temperature

<!-- image -->

Power Compression @ 1 GHz

<!-- image -->

Output IP3 vs. Temperature  [1]

<!-- image -->

[1] +5 dBm / Tone Output Power v03.0913

## HMC788LP2E

## pHEMT GAIN BLOCK MMIC AMPLIFIER, DC - 10 GHz

Psat vs. Temperature

<!-- image -->

Power Compression @ 10 GHz

<!-- image -->

Gain &amp; Power vs. Supply Voltage @ 1 GHz

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [1] |
| - | - | - | - | - |
| HMC788LP2E | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL1 [2] | 788 XXXX |

- [1] 4-Digit lot number XXXX
- [2] Max peak reflow temperature of 260 °C

v03.0913

<!-- image -->

## Absolute Maximum Ratings

| Collector Bias Voltage (Vcc) | +7V |
| - | - |
| RF Input Power (RFIN)(Vs = +5V) | +15 dBm |
| Junction Temperature | 150 °C |
| Continuous Pdiss (T = 85 °C) (derate 10.4 mW/°C above 85 °C) | 0.68W |
| Thermal Resistance (junction to ground paddle) | 96 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1A |

## Outline Drawing

<!-- image -->

## HMC788LP2E

## pHEMT GAIN BLOCK MMIC AMPLIFIER, DC - 10 GHz

## Typical Supply Current

| Vcc (V) | Icq (mA) |
| - | - |
| 4.5 | 64 |
| 5.0 | 76 |
| 5.5 | 88 |

<!-- image -->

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

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 4, 6 | N/C | The pins are not connected internally; however, all data shown herein was measured with these pins connected to RF/DC ground externally. |  |
| 2 | RFIN | This pin is DC coupled. An off chip DC blocking capacitor is required. |  |
| 5 | RFOUT | RF output and DC Bias for the output stage. |  |
| 3 | GND | This pin and exposed ground paddle must be connected to RF/DC ground. |  |

## Application Circuit

v03.0913

## pHEMT GAIN BLOCK MMIC AMPLIFIER, DC - 10 GHz

<!-- image -->

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 129550  [1]

| Item | Description |
| - | - |
| J1 - J2 | PC Mount SMA Connector |
| J5, J6 | DC Pin |
| C1, C2 | 0.01 µF Capacitor, 0502 Pkg. |
| C3 | 100 pF Capacitor, 0402 Pkg. |
| C4 | 2.2 µF Case A Pkg. |
| R1 | 0 Ohm Resistor, 0402 Pkg. |
| L1 | Inductor, Conical 6.35 µH |
| U1 | HMC788LP2E |
| PCB [2] | 129549 Evaluation PCB |

[2] Circuit Board Material: Rogers 4350

The circuit board used in the application should use RF circuit  design  techniques.  Signal  lines  should have 50 Ohm impedance while the package ground leads  and  exposed  paddle  should  be  connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect  the  top  and  bottom  ground  planes.  The evaluation board should be mounted to an appropriate heat sink. The evaluation circuit board shown is available from Hittite upon request.

v03.0913

## HMC788LP2E

## pHEMT GAIN BLOCK MMIC AMPLIFIER, DC - 10 GHz