<!-- lastmod 2015-07-07 -->
<!-- image -->

Data Sheet

## FEATURES

Rail-to-rail output Gain bandwidth product: 4 MHz typical Low offset voltage: 175 μV Unity-gain stable High slew rate: 4.0 V/μs typical Low noise: 3.9 nV/√Hz typical

## GENERAL DESCRIPTION

The OP284 die is available only through this specification.

The OP284 is a dual operational amplifier, featuring a 4 MHz bandwidth and rail-to-rail inputs and outputs. It is guaranteed to operate in single-supply from 3 V to 36 V , or dual-supply from ±1.5 V to ±18 V .

This amplifier is superb for single-supply applications requiring both ac and precision dc performance. The combination of wide bandwidth, low noise, and precision makes the OP284 useful in a wide variety of applications, including filters and instrumentation.

For application information, please refer to the OP284 package product data sheet and webpage.

The OP284CHIPS die is specified for 25°C operations only.

## Precision Rail-to-Rail

## Input and Output Operational Amplifier

[OP284CHIPS](http://www.analog.com/OP284?doc=OP284CHIPS.pdf)

## OP284 CHIP DIMENSIONS AND PAD LAYOUT

12642-001

Figure 1. OP284 Metal Mask Die Image

<!-- image -->

## Table 1. Die Physical Characteristics

| Parameter | Value |
| - | - |
| Die Size | 63.9 mils × 90.6 mils |
| Back Grind Thickness | 19 mils |
| Bond Pad Opening Size | 104μm×104μm |
| Top Metal Composition | AlCu |
| Passivation | OxyNitride |
| Polyimide | 21μm |
| Die Marker | 1446Y |
| Substrate Bias | V- |

## OP284CHIPS

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| General Description......................................................................... 1 |
| OP284 Chip Dimensions and Pad Layout..................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics,V SY = ±15.0 V................................... 3 |

## REVISION HISTORY

12/14-Rev. 0 to Rev. A

Changes to Table 4  ............................................................................ 5

9/14-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Outline Dimensions..........................................................................5 |
| Die Pad Descriptions ....................................................................5 |
| Ordering Guide .............................................................................5 |

## SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS, VSY = ±15.0 V

VSY = ±15.0 V, VCM = 0 V, VOUT = 0 V, TA = +25°C, unless otherwise noted.

## Table 2.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  |  | 175 | μV |
| Offset Voltage Drift | ∆V OS /∆T |  |  | 0.3 |  | μV/°C |
| Input Bias Current | I B |  |  |  | 150 | nA |
| Input Offset Current | I OS |  |  |  | 50 | nA |
| Input Voltage Range |  |  | -15 |  | +15 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = -15.0V to +15.0V | 80 | 90 |  | dB |
| Large Signal Voltage Gain | A VO | -10.0V≤V O ≤+10.0V, R L =2kΩ | 150 | 1000 |  | V/mV |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage High | V OH | I L = 1.0mA | 14.8 |  |  | V |
| Output Voltage Low | V OL | I L = 1.0mA |  |  | -14.875 | V |
| Short-Circuit Current | I OUT |  | -10 |  | +10 | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V SY = ±2V to ±18V | 90 |  |  | dB |
| Supply Current per Amplifier | I SY | V O = 0V |  |  | 2.0 | mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 2 kΩ | 2.4 | 4.0 |  | V/µs |
| Gain Bandwidth Product | GBP |  |  | 4.25 |  | MHz |
| Phase Margin | ΦM |  |  | 50 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.3 |  | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 3.9 |  | nV/√Hz |
| Current Noise Density | i n |  |  | 0.4 |  | pA/√Hz |

## ABSOLUTE MAXIMUM RATINGS

## Table 3.

| Parameter | Rating |
| - | - |
| Supply Voltage | ±18V |
| Input Voltage | V-≤V IN ≤V+ |
| Differential Input Voltage 1 | ±0.6V |
| OutputShort-CircuitDurationtoGND | Indefinite |
| Functional Temperature Range | -40°C to +125°C |

1 Limit the input current to less than 5 mA to prevent degradation or destruction of the input devices.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## OUTLINE DIMENSIONS

## DIE PAD DESCRIPTIONS

Die center is the reference location at 0.0 μm × 0.0 μm. Pad coordinates are to the center of each pad. Waffle pack orientation is the chamfer corner to the OUTA pad.

## Table 4. Pad Mnemonics, Function Descriptions, and Coordinates

| Mnemonic | Description | Pad Coordinates (μm) |
| - | - | - |
| OUTA | Output of Channel A. | -660 × +780 |
| -INA | Negative Input Channel A. | -608 × +149 |
| +INA | Positive Input Channel A. | -608 × -107 |
| V- Pad | Negative Power Supply. Substrate is connected to V-. | -662 × -780 |
| +INB | Positive Input Channel B. | +590 × -800 |
| -INB | Negative Input Channel B. | +586 × -424 |
| OUTB | Output Channel B. | 570 × 437 |
| V+ | Positive Power Supply. | 590 × 802 |
| NC | No Connect-Factory Use Only. | -664 × -490 |
| NC | No Connect-Factory Use Only. | 524 × 0 |

## ORDERING GUIDE

| Model | FunctionalTemperature Range | Package Option/Count | Package Option |
| - | - | - | - |
| OP284CHIPS | -40°C to +125°C | Waffle Pack/221 | DIE |

<!-- image -->