<!-- lastmod 2015-04-22 -->
<!-- image -->

## Typical Applications

This HMC-ALH482 is ideal for:

-  Wideband Communication Systems
-  Surveillance Systems
-  Point-to-Point Radios
-  Point-to-Multi-Point Radios
-  Military &amp; Space
-  Test Instrumentation

## Functional Diagram

## GaAs HEMT MMIC LOW NOISE AMPLIFIER, 2 - 22 GHz

## Features

Noise Figure: 1.7 dB @ 2-12 GHz

Noise Figure: 2.2 dB @ 12-22 GHz

Gain: 16 dB @ 12 GHz

P1dB Output Power: +14 dBm

Supply Voltage: +4V @ 45 mA

Die Size: 2.04 x 1.2 x 0.1 mm

## General Description

<!-- image -->

The HMC-ALH482 is a GaAs MMIC HEMT Low Noise Wideband  Amplifi  er  die  which  operates  between  2 and 22 GHz. The amplifi  er provides 16 dB of gain, 1.7 dB noise fi  gure up to 12 GHz and +14 dBm of output power at 1 dB gain compression while requiring only 45 mA from a +4V supply voltage. The HMC-ALH482 amplifi  er is ideal for integration into Multi-ChipModules (MCMs) due to its small size.

## Electrical Specifi  cations*,  T A = +25° C, Vdd= +4V

| Parameter | Min. | Typ. | Max. | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - | - | - |
| Frequency Range |  | 2 - 12 |  |  | 12 - 22 |  | GHz |
| Gain | 15 | 16 |  | 15 | 16 |  | dB |
| Gain Variation over Temperature |  | 0.01 |  |  | 0.01 |  | dB / °C |
| Noise Figure |  | 1.7 | 2.5 |  | 2.2 | 3 | dB |
| Input Return Loss |  | 8 |  |  | 6 |  | dB |
| Output Return Loss |  | 10 |  |  | 5 |  | dB |
| Output Power for 1 dB Compression |  | 14 |  |  | 14 |  | dBm |
| Supply Current (Idd) (Vdd = 4V, Vgg = -0.2V Typ.) |  | 45 |  |  | 45 |  | mA |

v04.1009

<!-- image -->

v04.1009

Linear Gain vs. Frequency

<!-- image -->

Input Return Loss vs. Frequency

<!-- image -->

## GaAs HEMT MMIC LOW NOISE AMPLIFIER, 2 - 22 GHz

Noise Figure vs. Frequency

<!-- image -->

Output Return Loss vs. Frequency

<!-- image -->

<!-- image -->

v04.1009

## Absolute Maximum Ratings

| Drain Bias Voltage | +5 Vdc |
| - | - |
| Drain Bias Current | 60 mA |
| RF Input Power | 5 dBm |
| Gate Bias Voltage | -1 to 0.3 Vdc |
| Channel Temperature | 180 °C |
| Continuous Pdiss (T = 85 °C) derate 4.7 mW/ °C above 85 °C | 0.45W |
| Thermal Resistance (channel to die bottom) | 213.3 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -55 to +85 °C |

## Outline Drawing

<!-- image -->

## Die Packaging Information [1]

| Standard | Alternate |
| - | - |
| GP-2 (Gel Pack) | [2] |

## NOTES:

1.  ALL DIMENSIONS ARE IN INCHES [MM].
2.  TYPICAL BOND PAD IS .004' SQUARE.
3.  BACKSIDE METALLIZATION:  GOLD.
4.  BACKSIDE METAL IS GROUND.
5.  BOND PAD METALLIZATION:  GOLD.
6.  CONNECTION NOT REQUIRED FOR UNLABELED BOND PADS.

7. OVERALL DIE SIZE ±.002'

## GaAs HEMT MMIC LOW NOISE AMPLIFIER, 2 - 22 GHz

<!-- image -->

<!-- image -->

## Pad Descriptions

| Pad Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | RFIN | This pad is AC coupled and matched to 50 Ohms. |  |
| 2 | RFOUT | This pad is AC coupled and matched to 50 Ohms. |  |
| 3 | Vdd | Power Supply Voltage for the amplifier. See assembly for required external components. |  |
| 4 | Vgg | Gate control for amplifier. Please follow 'MMIC Amplifier Bias- ing Procedure' application note. See assembly for required external components. |  |
| Die bottom | GND | Die bottom must be connected to RF/DC ground. |  |

v04.1009

## GaAs HEMT MMIC LOW NOISE AMPLIFIER, 2 - 22 GHz

<!-- image -->

## Assembly Diagram

<!-- image -->

Note 1:  Bypass caps should be 100 pF (approximately) ceramic (single-layer) placed no farther than 30 mils from the amplifi  er.

Note 2:  Best performance obtained from use of &lt;10 mil (long) by 3 by 0.5mil ribbons on input and output.

v04.1009

## GaAs HEMT MMIC LOW NOISE AMPLIFIER, 2 - 22 GHz

<!-- image -->

v04.1009

## GaAs HEMT MMIC LOW NOISE AMPLIFIER, 2 - 22 GHz

## Mounting &amp; Bonding Techniques for Millimeterwave GaAs MMICs

The die should be attached directly to the ground plane eutectically or with conductive epoxy (see HMC general Handling, Mounting, Bonding Note).

50 Ohm Microstrip transmission lines on 0.127mm (5 mil) thick alumina thin fi  lm substrates are recommended for bringing RF to and from the chip (Figure 1).  If 0.254mm (10 mil) thick alumina thin fi  lm substrates must be used,  the die should be raised 0.150mm (6 mils) so that the surface of the die is coplanar with the surface of the substrate.  One way to accomplish this is to attach the 0.102mm (4 mil) thick die to a 0.150mm (6 mil) thick molybdenum heat spreader (moly-tab) which is then attached to the ground plane (Figure 2).

Microstrip substrates should be placed as close to the die as possible in order to minimize bond wire length.  Typical die-to-substrate spacing is 0.076mm to 0.152 mm (3 to 6 mils).

## Handling Precautions

Follow these precautions to avoid permanent damage.

Storage: All bare die are placed in either Waffle or Gel based ESD protective containers, and then sealed in an ESD protective bag for shipment. Once the sealed ESD protective bag has been opened, all die should be stored in a dry nitrogen environment.

Cleanliness: Handle the chips in a clean environment. DO NOT attempt to clean the chip using liquid cleaning systems.

Static  Sensitivity: Follow  ESD  precautions  to  protect  against  ESD strikes.

Transients: Suppress instrument and bias supply transients while bias is  applied.  Use  shielded  signal  and  bias  cables  to  minimize  inductive pick-up.

<!-- image -->

<!-- image -->

General Handling: Handle the chip along the edges with a vacuum collet or with a sharp pair of bent tweezers. The surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fi  ngers.

## Mounting

The chip is back-metallized and can be die mounted with AuSn eutectic preforms or with electrically conductive epoxy. The mounting surface should be clean and fl  at.

Eutectic Die Attach:  A 80/20 gold tin preform is recommended with a work surface temperature of 255 °C and a tool temperature of 265 °C.  When hot 90/10 nitrogen/hydrogen gas is applied, tool tip temperature should be 290 °C. DO NOT expose the chip to a temperature greater than 320 °C for more than 20 seconds.  No more than 3 seconds of scrubbing should be required for attachment.

Epoxy Die Attach:  Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fi  llet is observed around the perimeter of the chip once it is placed into position.  Cure epoxy per the manufacturer's schedule.

## Wire Bonding

RF bonds made with 0.003' x 0.0005' ribbon are recommended.  These bonds should be thermosonically bonded with a force of 40-60 grams.  DC bonds of 0.001' (0.025 mm) diameter, thermosonically bonded, are recommended. Ball bonds should be made with a force of 40-50 grams and wedge bonds at 18-22 grams.  All bonds should be made with a nominal stage temperature of 150 °C.  A minimum amount of ultrasonic energy should be applied to achieve reliable bonds.  All bonds should be as short as possible, less than 12 mils (0.31 mm).