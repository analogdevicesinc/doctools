<!-- lastmod 2015-04-22 -->
<!-- image -->

## Typical Applications

This hmC-Alh382 is ideal for:

- Short Haul / High Capacity Links
- Wireless LANs
- Military &amp; Space

## Functional Diagram

<!-- image -->

GaAs HEMT LOW NOISE AMPLIFIER, 57 - 65 GHz

## Features

noise figure: 3.8 dB

p1dB: +12 dBm

Gain: 21 dB

supply Voltage: +2.5V

50 ohm matched input/output

Die size: 1.55 x 0.73 x 0.1 mm

## General Description

The  hmC-Alh382  is  a  high  dynamic  range,  four stage GaAs  hemT  mmiC  low  noise Amplifier (lnA) which operates between 57 and 65 Ghz. The hmC-Alh382  features  21  dB  of  small  signal  gain, 4  dB  of  noise  figure  and  an  output  power  of  +12 dBm  at  1dB  compression  from a +2.5V supply voltage.  All  bond  pads  and  the  die  backside  are  Ti/ Au metallized and the amplifier device is fully passivated for  reliable  operation.  This  versatile  lnA is  compatible  with  conventional  die  attach  methods, as well as thermocompression and thermosonic wirebonding,  making  it  ideal  for  MCM  and  hybrid microcircuit  applications.  All  data  shown  herein  is measured with the chip in a 50 ohm environment and contacted with rf probes.

## Electrical Specifications, T A = +25° C, Vdd = 2.5V, Idd = 64 mA*

| parameter | min. | Typ. | max. | Units |
| - | - | - | - | - |
| frequency range | 57 - 65 | 57 - 65 | 57 - 65 | Ghz |
| Gain | 19 | 21 |  | dB |
| noise figure |  | 4 | 5.5 | dB |
| input return loss |  | 12 |  | dB |
| output return loss |  | 10 |  | dB |
| output power for 1 dB Compression (p1dB) |  | 12 |  | dBm |
| supply Current (idd)(Vdd= 2.5V,Vgg= -0.3V Typ.) |  | 64 | 100 | mA |

*Unless otherwise indicated, all measurements are from probed die

[2] Adjust Vgg between -1V to +0.3V (Typ. -0.2V) to achieve idd total  = 64 mA

v03.1210

<!-- image -->

v03.1210

Linear Gain vs. Frequency

<!-- image -->

Input Return Loss vs. Frequency

<!-- image -->

## GaAs HEMT LOW NOISE AMPLIFIER, 57 - 65 GHz

Noise Figure vs. Frequency

<!-- image -->

Output Return Loss vs. Frequency

<!-- image -->

<!-- image -->

v03.1210

## Wideband Linear Gain

<!-- image -->

## Wideband Output Return Loss

<!-- image -->

## Absolute Maximum Ratings

| Drain Bias Voltage | +5.5 Vdc |
| - | - |
| Gate Bias Voltage | -1 to +0.3 Vdc |
| Channel Temperature | 180 °C |
| Thermal resistance (channel to die bottom) | 108.4 °C/w |
| Continuous pdiss (T= 85 °C) (derate 9.2 mw/°C above 85 °C) | 0.87w |
| rf input power | -5 dBm |
| storage Temperature | -65 to +150 °C |
| operating Temperature | -55 to +85 °C |

GaAs HEMT LOW NOISE AMPLIFIER, 57 - 65 GHz

## Wideband Input Return Loss

<!-- image -->

<!-- image -->

<!-- image -->

## Outline Drawing

<!-- image -->

## Die Packaging Information [1]

| standard | Alternate |
| - | - |
| GP-5 (Gel Pack) | [2] |

[1] Refer to the 'Packaging Information' section for die packaging dimensions.

[2] For alternate packaging information contact Hittite Microwave Corporation.

## Pad Descriptions

| pad number | function | Description | interface schematic |
| - | - | - | - |
| 1 | rfin | This pad is AC coupled and matched to 50 ohms. |  |
| 2 | rfoUT | This pad is AC coupled and matched to 50 ohms. |  |
| 3 | Vdd | power supply Voltage for the amplifier. see assembly for required external components. |  |
| 4 | Vgg | Gate control for amplifier. please follow 'mmiC Amplifier Bias- ing procedure' application note. see assembly for required external components. |  |
| Die bottom | GnD | Die bottom must be connected to rf/DC ground. |  |

## noTes:

1.  All Dimensions Are in inChes [mm].
2.  TYpiCAl BonD pAD is .004' sQUAre.
3.  BACKsiDe meTAlliZATion:  GolD.
4.  BACKsiDe meTAl is GroUnD.
5.  BonD pAD meTAlliZATion:  GolD.
6.  ConneCTion noT reQUireD for UnlABeleD BonD pADs.
7.  oVerAll Die siZe ±.002'

v03.1210

GaAs HEMT LOW NOISE AMPLIFIER, 57 - 65 GHz

<!-- image -->

## Assembly Diagram

<!-- image -->

v03.1210

GaAs HEMT LOW NOISE AMPLIFIER, 57 - 65 GHz v03.1210

<!-- image -->

GaAs HEMT LOW NOISE AMPLIFIER, 57 - 65 GHz

## Mounting &amp; Bonding Techniques for Millimeterwave GaAs MMICs

The die should be attached directly to the ground plane eutectically or with conductive epoxy (see hmC general handling, mounting, Bonding note).

50 Ohm Microstrip transmission lines on 0.127mm (5 mil) thick alumina thin film substrates are recommended for bringing rf to and from the chip (Figure 1).  If 0.254mm (10 mil) thick alumina thin film substrates must be used,  the die should be raised 0.150mm (6 mils) so that the surface of the die is coplanar with the surface of the substrate.  one way to accomplish this is to attach the 0.102mm (4 mil) thick die to a 0.150mm (6 mil) thick molybdenum heat spreader (moly-tab) which is then attached to the ground plane (figure 2).

microstrip substrates should be placed as close to the die as possible in order to minimize bond wire length.  Typical die-to-substrate spacing is 0.076mm to 0.152 mm (3 to 6 mils).

## Handling Precautions

Follow these precautions to avoid permanent damage.

Storage: All bare die are placed in either waffle or Gel based esD protective containers, and then sealed in an esD protective bag for shipment. once the sealed esD protective bag has been opened, all die should be stored in a dry nitrogen environment.

Cleanliness: handle the chips in a clean environment. Do noT attempt to clean the chip using liquid cleaning systems.

Static Sensitivity: Follow ESD precautions to protect against ESD strikes.

Transients: suppress instrument and bias supply transients while bias is applied. Use shielded signal and bias cables to minimize inductive pick-up.

General Handling: handle the chip along the edges with a vacuum collet or with a sharp pair of bent tweezers. The surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fingers.

## Mounting

The chip is back-metallized and can be die mounted with AuSn eutectic preforms or with electrically conductive epoxy. The mounting surface should be clean and flat.

Eutectic Die Attach:  A 80/20 gold tin preform is recommended with a work surface temperature of 255 °C and a tool temperature of 265 °C.  when hot 90/10 nitrogen/hydrogen gas is applied, tool tip temperature should be 290 °C. Do noT expose the chip to a temperature greater than 320 °C for more than 20 seconds.  no more than 3 seconds of scrubbing should be required for attachment.

epoxy Die Attach:  Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fillet is observed around the perimeter of the chip once it is placed into position.  Cure epoxy per the manufacturer's schedule.

## Wire Bonding

rf bonds made with 0.003' x 0.0005' ribbon are recommended.  These bonds should be thermosonically bonded with a force of 40-60 grams.  DC bonds of 0.001' (0.025 mm) diameter, thermosonically bonded, are recommended. Ball bonds should be made with a force of 40-50 grams and wedge bonds at 18-22 grams.  All bonds should be made with a nominal stage temperature of 150 °C.  A minimum amount of ultrasonic energy should be applied to achieve reliable bonds.  All bonds should be as short as possible, less than 12 mils (0.31 mm).

<!-- image -->

<!-- image -->