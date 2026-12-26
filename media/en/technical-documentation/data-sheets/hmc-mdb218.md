<!-- lastmod 2015-04-22 -->
<!-- image -->

## Typical Applications

This HMC-MDB218 is ideal for:

-  Short-Haul / High Capacity Radios
-  SATCOM
-  Military Radar, ECM &amp; EW
-  Sensors
-  Test &amp; Measurement Equipment

## Functional Diagram

<!-- image -->

## HMC-MDB218

## GaAs MMIC SUB-HARMONIC IRM MIXER, 54 - 64 GHz

## Features

Wide IF Bandwidth: DC - 3 GHz

RF Frequency: 54 to 64 GHz

LO Frequency: 27 to 32 GHz

High Image Rejection: 30 dB

Passive; No DC Bias Required

Die Size: 1.54 x 1.41 x 0.1 mm

## General Description

The HMC-MDB218 is a sub-harmonically pumped (x2) MMIC Mixer which can be used as either an image reject mixer (IRM) or a single sideband upconverter. This  passive  MMIC  mixer  is  fabricated  with  GaAs Heterojunction Bipolar Transistor (HBT) Shottky diode technology.    For  downconversion  applications,  an external quadrature hybrid can be used to select the desired  sideband  while  rejecting  image  signals.  All bond pads and the die backside are Ti/Au metallized and the Shottky devices are fully passivated for reliable operation.  The HMC-MDB218 Sub Harmonic IRM is compatible  with  conventional  die  attach  methods, as well as thermocompression and thermosonic wire  bonding,  making  it  ideal  for  MCM  and  hybrid microcircuit  applications.    All  data  shown  herein  is measured with the chip in a 50 Ohm environment and contacted with RF probes.

## Electrical Specifications*, T A = 25 °C, IF = 1 GHz, LO = +10 dBm

| Parameter | Min. | Typ. | Max. | Units |
| - | - | - | - | - |
| Frequency Range, RF |  | 54 - 64 |  | GHz |
| Frequency Range, LO |  | 27 - 32 |  | GHz |
| Frequency Range, IF |  | DC - 3 |  | GHz |
| Conversion Loss |  | 12.5 | 14 | dB |
| 1 dB Compression (Input) |  | -2 |  | dBm |
| Image Rejection |  | 30 |  | dB |
| LO to RF Isolation |  | 30 |  | dB |
| LO to IF Isolation |  | 30 |  | dB |
| IP3 (Input) |  | 7 |  | dBm |
| Amplitude Balance |  | 0.3 |  | dB |
| Phase Balance |  | 1 |  | Deg |

v02.1023

<!-- image -->

v02.1023

## Downconverter Conversion Loss  [1]

<!-- image -->

IF Port Return Loss  [2]

<!-- image -->

## Absolute Maximum Ratings

| LO Drive | 16 dBm |
| - | - |
| Storage Temperature | -65 °C to 150 °C |
| Operating Temperature | -55 °C to 85 °C |

Note 1: Measured Performance Characteristics (T OP = 25°C)

Note 2: Single side band measurement without 90º hybrid, and second IF port terminated.

## HMC-MDB218

## GaAs MMIC SUB-HARMONIC IRM MIXER, 54 - 64 GHz

## RF Port Return Loss  [2]

<!-- image -->

[1]  LO = 27 - 30 GHz

IF = 1 GHz

PLO = +10 dBm

PRF = -20 dBm

[2]  LO = 29.5 GHz,    PLO = 10 dBm

<!-- image -->

<!-- image -->

## Outline Drawing

v02.1023

## HMC-MDB218

## GaAs MMIC SUB-HARMONIC IRM MIXER, 54 - 64 GHz

<!-- image -->

## Die Packaging Information [1]

| Standard | Alternate |
| - | - |
| GP-2 (Gel Pack) | [2] |

[1] Refer to the 'Packaging Information' section for die packaging dimensions.

[2] For alternate packaging information contact Analog Devices, Inc.

Die inspected to meet MIL-STD-883 Method 2010, condition B.

## Pad Descriptions

| Pad Number | Function | Pin Description | Interface Schematic |
| - | - | - | - |
| 1, 3 | IF1, IF2 | This pad is DC coupled. |  |
| 2 | RF | This pad is DC coupled and matched to 50 Ohms. |  |
| 4 | LO | This pad is DC coupled and matched to 50 Ohms. |  |

## NOTES:

1.  ALL DIMENSIONS ARE IN INCHES [MM].
2.  TYPICAL BOND PAD IS .004' SQUARE.
3.  BACKSIDE METALLIZATION: GOLD.
4.  BACKSIDE METAL IS GROUND.
5.  BOND PAD METALLIZATION: GOLD.
6.  CONNECTION NOT REQUIRED FOR UNLABELED BOND PADS.
7. OVERALL DIE SIZE ±.002'

<!-- image -->

## Application Circuits

Application circuit 1 shows the mixer equivalent circuit. Application Circuit 2 depicts the mixer with a 90°hybrid used to achieve signal image rejection. All RF parameters are specified with an ideal 90° hybrid on IF output ports. Conversion loss is measured (on wafer) at IF1 and/or IF2 (Application Circuit 1) with the second IF port terminated into 50 ohms. Three dB is then added to compensate for an ideal hybrid. The IP3 is stated as an input IP3 number and is obtained via a two-tone measurement.

## Application Circuit 1

<!-- image -->

## Application Circuit 2

<!-- image -->

v02.1023

## GaAs MMIC SUB-HARMONIC IRM MIXER, 54 - 64 GHz

<!-- image -->

## Assembly Diagram

<!-- image -->

v02.1023

GaAs MMIC SUB-HARMONIC IRM MIXER, 54 - 64 GHz v02.1023

<!-- image -->

## GaAs MMIC SUB-HARMONIC IRM MIXER, 54 - 64 GHz

## Mounting &amp; Bonding Techniques for Millimeterwave GaAs MMICs

The die should be attached directly to the ground plane eutectically or with conductive epoxy (see HMC general Handling, Mounting, Bonding Note).

50 Ohm Microstrip transmission lines on 0.127mm (5 mil) thick alumina thin film substrates are recommended for bringing RF to and from the chip (Figure 1).  If 0.254mm (10 mil) thick alumina thin film substrates must be used,  the die should be raised 0.150mm (6 mils) so that the surface of the die is coplanar with the surface of the substrate.  One way to accomplish this is to attach the 0.102mm (4 mil) thick die to a 0.150mm (6 mil) thick molybdenum heat spreader (moly-tab) which is then attached to the ground plane (Figure 2).

Microstrip substrates should be placed as close to the die as possible in order to minimize bond wire length.  Typical die-to-substrate spacing is 0.076mm to 0.152 mm (3 to 6 mils).

## Handling Precautions

Follow these precautions to avoid permanent damage.

Storage: All bare die are placed in either Waffle or Gel based ESD protective containers, and then sealed in an ESD protective bag for shipment. Once the sealed ESD protective bag has been opened, all die should be stored in a dry nitrogen environment.

Cleanliness: Handle the chips in a clean environment. DO NOT attempt to clean the chip using liquid cleaning systems.

Static Sensitivity: Follow ESD precautions to protect against ESD strikes.

Transients: Suppress instrument and bias supply transients while bias is applied. Use shielded signal and bias cables to minimize inductive pickup.

General Handling: Handle the chip along the edges with a vacuum collet

<!-- image -->

<!-- image -->

or with a sharp pair of bent tweezers. The surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fingers.

## Mounting

The chip is back-metallized and can be die mounted with AuSn eutectic preforms or with electrically conductive epoxy. The mounting surface should be clean and flat.

Eutectic Die Attach: A 80/20 gold tin preform is recommended with a work surface temperature of 255 °C and a tool temperature of 265 °C.  When hot 90/10 nitrogen/hydrogen gas is applied, tool tip temperature should be 290 °C. DO NOT expose the chip to a temperature greater than 320 °C for more than 20 seconds.  No more than 3 seconds of scrubbing should be required for attachment.

Epoxy Die Attach: Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fillet is observed around the perimeter of the chip once it is placed into position.  Cure epoxy per the manufacturer's schedule.

## Wire Bonding

RF bonds made with 0.003' x 0.0005' ribbon are recommended.  These bonds should be thermosonically bonded with a force of 40-60 grams.  DC bonds of 0.001' (0.025 mm) diameter, thermosonically bonded, are recommended. Ball bonds should be made with a force of 40-50 grams and wedge bonds at 18-22 grams.  All bonds should be made with a nominal stage temperature of 150 °C.  A minimum amount of ultrasonic energy should be applied to achieve reliable bonds.  All bonds should be as short as possible, less than 12 mils (0.31 mm).