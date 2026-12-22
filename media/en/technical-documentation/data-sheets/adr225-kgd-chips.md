<!-- lastmod 2016-03-01 -->
<!-- image -->

## Known Good Die

## FEATURES

Extreme high temperature operation -40°C to +210°C Temperature coefficient: 40 ppm/°C typical Initial accuracy: ±2.4% (±60 mV maximum)

High output current: 10 mA Low supply current: 60 µA maximum Low dropout voltage

## APPLICATIONS

Downhole drilling and instrumentation Avionics Heavy industrial High temperature environments

## GENERAL DESCRIPTION

The ADR225-KGD-CHIPS is a precision 2.5 V band gap voltage reference specified for a high temperature operation of 210°C. It uses a micropower core topology and laser trimming of highly stable, thin film resistors to achieve a temperature coefficient of 80 ppm/°C (maximum) up to 210°C and an initial accuracy of 2.4% (±60 mV maximum). A maximum operating current of 60 µA and a low dropout voltage allow the ADR225-KGD-CHIPS to function very well in battery-powered equipment.

## High Temperature, 2.5 V

## Precision Voltage Reference

[ADR225-KGD-CHIPS](http://www.analog.com/adr225?doc=adr225-kgd-chips.pdf)

## METAL MASK DIE IMAGE

Figure 1.

<!-- image -->

The ADR225-KGD-CHIPS is a member of a growing series of high temperature qualified products offered by Analog Devices, Inc. For a complete selection table of the available high temperature products, see the high temperature product list and qualification data available at www.analog.com/hightemp.

Additional application and technical information can be found in the ADR225 data sheet.

## ADR225-KGD-CHIPS

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Metal Mask Die Image..................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

2/16-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Pin Configuration and Function Descriptions..............................5 |
| Outline Dimensions..........................................................................6 |
| Ordering Guide .............................................................................6 |

## SPECIFICATIONS

VIN = 3.3 V , V OUT = 2.5 V , T MIN &lt; T A &lt; T MAX , unless otherwise noted. Due to variations in assembly methods and normal yield loss, yield after packaging is not guaranteed for standard product dice.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| SUPPLY CURRENT | I SY | No load |  | 40 | 60 | μA |
| INITIAL ACCURACY 1 | V OUT | I OUT =0mA |  | ±5 | ±60 | mV |
|  |  |  |  |  | ±2.4 | % |
| TEMPERATURE COEFFICIENT 2 | TCV OUT | I OUT =0mA |  | 40 | 80 | ppm/°C |
| REGULATION |  |  |  |  |  |  |
| Line Regulation | ∆V OUT /∆V IN | 3.0V≤V S ≤ 15V, I OUT =0mA |  | 0.25 | 1.5 | mV/V |
| Load Regulation 3 | ∆V OUT /∆I LOAD | V S = 5.0V,0mA≤I OUT ≤10mA |  | 0.25 | 1.5 | mV/mA |
| VOLTAGE |  |  |  |  |  |  |
| Dropout Voltage | V S -V OUT | I LOAD =10mA |  |  | 1.00 | V |
| Noise Voltage | e N | 0.1 Hz to 10 Hz |  | 25 |  | μV p-p |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Supply Voltage | -0.3V to +18V |
| Output toGND | -0.3V toV S + 0.3V |
| Operating Temperature Range | -40°C to +210°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 2. Pad Configuration

| Pad No. | X-Axis (μm) | Y-Axis (μm) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | -368 | +587 | NC | No Connect. Do not connect to this pad. |
| 2a | -362 | +423 | V S | Input.The input must be connected to bothV S pads. |
| 2b | -360 | +18 | V S | Input.The input must be connected to bothV S pads. |
| 3 | -362 | -401 | GND | Ground. |
| 4 | -149 | -525 | NC | No Connect. Do not connect to this pad. |
| 5 | +345 | -577 | NC | No Connect. Do not connect to this pad. |
| 6 | +368 | -256 | NC | No Connect. Do not connect to this pad. |
| 7a | +330 | +36 | V OUT SENSE | Sense Output. The output must be connected to bothV OUT SENSE andV OUT FORCE pads. |
| 7b | +339 | +576 | V OUT FORCE | Force Output. The output must be connected to bothV OUT SENSE andV OUT FORCE pads. |
| 8 | -122 | +576 | NC | No Connect. Do not connect to this pad. |

## Table 3. Pad Function Descriptions 1

1 The die center is the reference location at 0.0 µm × 0.0 μm. The pad coordinates are to the center of each pad.

## OUTLINE DIMENSIONS

<!-- image -->

Figure 3. 8-Pad Bare Die [CHIP] (C-8-7) Dimensions shown in millimeters

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 920 × 1350 | μm |
| Scribe Line Width | 75 × 75 | μm |
| Die Size | 995 × 1425 | μm |
| Thickness | 483 | μm |
| Bond Pad | 92 × 86 | μm |
| Bond Pad Composition | AlCu (0.5) | % |
| Passivation | Oxynitride | Not applicable |
| Polyimide | None | Not applicable |
| Die Marker | 225 | Not applicable |
| Backside | GND | Not applicable |

## Table 4. Die Specifications

## Table 5. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy adhesive |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | GNDpad first |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADR225-KGD-CHIP | -40°C to +210°C | 8-Pad Bare Die [CHIP] | C-8-7 |

<!-- image -->

02-12-2016-A