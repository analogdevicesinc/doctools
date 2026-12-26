<!-- lastmod 2015-09-11 -->
<!-- image -->

## Typical Applications

The HMC528 is ideal for:

- Point-to-Point and Point-to-Multi-Point Radio
- Military Radar

## Functional Diagram

<!-- image -->

## HMC528

## GaAs MMIC I/Q MIXER

11 - 16 GHz

## Features

Wide IF Bandwidth: DC - 3.5 GHz

Image Rejection: 35 dB

LO to RF Isolation: 45 dB

High Input IP3: +27 dBm

## General Description

The HMC528 is a compact I/Q MMIC mixer which can be used as either an Image Reject Mixer or a Single Sideband Upconverter. The chip utilizes two standard Hittite  double balanced mixer cells and a 90 degree hybrid  fabricated  in  a  GaAs  MESFET  process.  All data shown below is taken with the chip mounted in a 50 Ohm test fi  xture and includes the effects of 1 mil diameter x 20 mil length bond wires on each port. A low frequency quadrature hybrid was used to produce a  100  MHz  USB  IF  output.  This  product  is  a  much smaller alternative to hybrid style Image Reject Mixers and Single Sideband Upconverter assemblies.

## Electrical Specifi  cations, T A = +25° C, IF= 100 MHz, LO = +19 dBm*

| Parameter | Min. | Typ. | Max. | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - | - | - |
| Frequency Range, RF/LO |  | 11 - 16 |  |  | 12.7 - 15.4 |  | GHz |
| Frequency Range, IF |  | DC - 3.5 |  |  | DC - 3.5 |  | GHz |
| Conversion Loss (As IRM) |  | 8 | 11 |  | 8 | 10 | dB |
| Image Rejection | 17 | 25 |  | 18 | 35 |  | dB |
| 1 dB Compression (Input) |  | +21 |  |  | +21 |  | dBm |
| LO to RF Isolation | 38 | 45 |  | 40 | 45 |  | dB |
| LO to IF Isolation | 18 | 22 |  | 20 | 24 |  | dB |
| IP3 (Input) |  | +25 |  |  | +27 |  | dBm |
| Amplitude Balance |  | 0.5 |  |  | 0.5 |  | dB |
| Phase Balance |  | 8 |  |  | 5 |  | Deg |

v01.0907

<!-- image -->

v01.0907

Conversion Gain vs. Temperature Data taken as IRM with External IF Hybrid

<!-- image -->

Conversion Gain vs. LO Drive

<!-- image -->

Input P1dB vs. Temperature

<!-- image -->

## GaAs MMIC I/Q MIXER

11 - 16 GHz v01.0907

Image Rejection vs. Temperature

<!-- image -->

Return Loss

<!-- image -->

Input IP3 vs. LO Drive

<!-- image -->

<!-- image -->

## Quadrature Channel Data Taken Without IF Hybrid

## Isolations

<!-- image -->

Amplitude Balance vs. LO Drive

<!-- image -->

Upconverter Performance Conversion Gain vs. LO Drive

<!-- image -->

IF Bandwidth*

<!-- image -->

Phase Balance vs. LO Drive

<!-- image -->

Upconverter Performance Sideband Rejection vs. LO Drive

<!-- image -->

## GaAs MMIC I/Q MIXER

11 - 16 GHz

<!-- image -->

## Harmonics of LO

| Freq. (GHz) | nLO Spur at RF Port | nLO Spur at RF Port | nLO Spur at RF Port | nLO Spur at RF Port |
| - | - | - | - | - |
| Freq. (GHz) | 1 | 2 | 3 | 4 |
| 10.5 | 43 | 49 | 58 | 79 |
| 11.5 | 49 | 47 | 61 | 61 |
| 12.5 | 50 | 51 | 63 | 53 |
| 13.5 | 49 | 52 | 67 | xx |
| 14.5 | 50 | 48 | 69 | xx |
| 15.5 | 49 | 54 | 71 | xx |

LO = +19 dBm

Values in dBc below input LO level measured at RF Port.

## Absolute Maximum Ratings

| RF / IF Input | +20 dBm |
| - | - |
| LO Drive | 27 dBm |
| Channel Temperature | 150°C |
| Continuous Pdiss (T=85°C) (derate 6.9 mW/°C above 85°C) | 452mW |
| Thermal Resistance (R TH ) (junction to die bottom) | 150 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -55 to +85 deg °C |

## Outline Drawing

<!-- image -->

For price, delivery, and to place orders, please contact Hittite Microwave Corporation: 20 Alpha Road, Chelmsford, MA 01824  Phone: 978-250-3343  Fax: 978-250-3373 Order On-line at www.hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

v01.0907

## GaAs MMIC I/Q MIXER

11 - 16 GHz

## MxN Spurious Outputs

|  | nLO | nLO | nLO | nLO | nLO |
| - | - | - | - | - | - |
| mRF | 0 | 1 | 2 | 3 | 4 |
| 0 | xx | -12 | 7 | 14 | xx |
| 1 | 24 | 0 | 51 | 59 | 70 |
| 2 | 79 | 73 | 74 | 79 | 91 |
| 3 | 87 | 102 | 99 | 86 | 97 |
| 4 | xx | 84 | 102 | 97 | 105 |

RF = 13.6 GHz @ -10 dBm

LO = 13.5 GHz @ +19 dBm

Data taken without IF hybrid

All values in dBc below IF power level

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

## Die Packaging Information [1]

| Standard | Alternate |
| - | - |
| GP-2 (Gel Pack) | [2] |

[1] Refer to the 'Packaging Information' section for die packaging dimensions.

[2] For alternate packaging information contact Hittite Microwave Corporation.

<!-- image -->

## Pad Descriptions

| Pad Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | RF | This pad is AC coupled and matched to 50 Ohms. |  |
| 4 | LO | This pad is AC coupled and matched to 50 Ohms. |  |
| 2 (5) | IF2 | This pad is DC coupled. For applications not requiring operation to DC, this port should be DC blocked externally using a series capacitor whose value has been chosen to pass the necessary IF frequency range. For operation to DC, this pad must not source/sink more than 3mA of current or die non-function and possible die failure will result. Pads 5 and 6 are alternate IF ports. |  |
| 3 (6) | IF1 | This pad is DC coupled. For applications not requiring operation to DC, this port should be DC blocked externally using a series capacitor whose value has been chosen to pass the necessary IF frequency range. For operation to DC, this pad must not source/sink more than 3mA of current or die non-function and possible die failure will result. Pads 5 and 6 are alternate IF ports. |  |
|  | GND | The backside of the die must be connected to RF/DC ground. |  |

## Assembly Diagrams

<!-- image -->

v01.0907

## GaAs MMIC I/Q MIXER

11 - 16 GHz v01.0907

<!-- image -->

## GaAs MMIC I/Q MIXER

11 - 16 GHz

## Mounting &amp; Bonding Techniques for Millimeterwave GaAs MMICs

The  die  should  be  attached  directly  to  the  ground  plane  eutectically  or  with conductive epoxy (see HMC general Handling, Mounting, Bonding Note).

50 Ohm Microstrip transmission lines on 0.127mm (5 mil) thick alumina thin fi  lm substrates are recommended for bringing RF to and from the chip (Figure 1). If 0.254mm (10 mil) thick alumina thin fi  lm substrates must be used, the die should be raised 0.150mm (6 mils) so that the surface of the die is coplanar with the surface of the substrate.  One way to accomplish this is to attach the 0.102mm (4 mil) thick die to a 0.150mm (6 mil) thick molybdenum heat spreader (moly-tab) which is then attached to the ground plane (Figure 2).

Microstrip substrates should be brought as close to the die as possible in order to minimize bond wire length.  Typical die-to-substrate spacing is 0.076mm (3 mils).

## Handling Precautions

Follow these precautions to avoid permanent damage.

Storage: All bare die are placed in either Waffle or Gel based ESD protective containers, and then sealed in an ESD protective bag for shipment. Once the sealed ESD protective bag has been opened, all die should be stored in a dry nitrogen environment.

Cleanliness: Handle the chips in a clean environment. DO NOT attempt to clean the chip using liquid cleaning systems.

Static Sensitivity: Follow ESD precautions to protect against ESD strikes.

Transients: Suppress instrument and bias supply transients while bias is applied. Use shielded signal and bias cables to minimize inductive pick-up.

General Handling: Handle the chip along the edges with a vacuum collet or with a sharp pair of bent tweezers. The surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fi  ngers.

## Mounting

The chip is back-metallized and can be die mounted with AuSn eutectic preforms or with electrically conductive epoxy. The mounting surface should be clean and fl  at.

<!-- image -->

<!-- image -->

Eutectic Die Attach: A 80/20 gold tin preform is recommended with a work surface temperature of 255 °C and a tool temperature of 265 °C.  When hot 90/10 nitrogen/hydrogen gas is applied, tool tip temperature should be 290 °C. DO NOT expose the chip to a temperature greater than 320 °C for more than 20 seconds.  No more than 3 seconds of scrubbing should be required for attachment.

Epoxy Die Attach: Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fi  llet is observed around the perimeter of the chip once it is placed into position.  Cure epoxy per the manufacturer's schedule.

## Wire Bonding

Ball or wedge bond with 0.025 mm (1 mil) diameter pure gold wire is recommended. Thermosonic wirebonding with a nominal stage temperature of 150 °C and a ball bonding force of 40 to 50 grams or wedge bonding force of 18 to 22 grams is recommended.  Use the minimum level of ultrasonic energy to achieve reliable wirebonds.  Wirebonds should be started on the chip and terminated on the package or substrate.  All bonds should be as short as possible &lt;0.31 mm (12 mils).