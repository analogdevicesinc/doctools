<!-- lastmod 2016-03-02 -->
<!-- image -->

## Known Good Die

## FEATURES

2.25 V to 5.5 V operating voltage range Low power consumption (4 µA) High voltage (22 V) tolerance on inputs Push-pull output 50 nA input bias current 150 nA input offset current 9 mV input offset voltage Rail-to-rail, common-mode input range Specified over -40°C to +85°C temperature range 5-lead SC70 packaging Known Good Die (KGD): these die are fully guaranteed to data sheet specifications

## APPLICATIONS

Voltage detectors Battery management systems Analog-to-digital converters Low voltage applications Battery-powered electronics Portable equipment

## GENERAL DESCRIPTION

The ADCMP371-KGD is a general-purpose comparator with an input offset voltage of 9 mV (maximum) and low power consumption, which makes it ideal for battery-powered, portable equipment.

The ADCMP371-KGD has a push-pull output stage. The inputs on the ADCMP371-KGD can tolerate voltages up to 22 V , making it suitable for use as voltage detectors in portable equipment. Additional application and technical information can be found in the ADCMP371 data sheet.

## General-Purpose Comparators

[ADCMP371-KGD](http://www.analog.com/ADCMP371-KGD?doc=ADCMP371-KGD.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## ADCMP371-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| General Description......................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |

## REVISION HISTORY

4/15-Revision 0: Initial Version

## Known Good Die

| Absolute Maximum Ratings ............................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Pin Configuration and Function Descriptions..............................5 |
| Outline Dimensions..........................................................................6 |
| Die Specifications and Assembly Recommendations ..............6 |
| Ordering Guide .............................................................................6 |

## SPECIFICATIONS

VCC = full operating range, TA = -40°C to +85°C, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| SUPPLY |  |  |  |  |  |
| V CC Operating Voltage Range | 2.25 |  | 5.5 | V |  |
| Supply Current |  | 4 | 7 | µA |  |
| COMMON-MODEINPUT RANGE | 0 |  | V CC | V |  |
| INPUT OFFSET VOLTAGE |  |  | 9 | mV | V IN =V CC /2 |
| INPUT OFFSETVOLTAGE AVERAGE DRIFT |  | 5 |  | µV/°C | V CM = 0V |
| INPUT BIAS CURRENT |  |  | 50 | nA | V IN =V CC /2 |
| INPUT OFFSET CURRENT |  |  | 150 | nA | V IN =V CC /2 |
| OUTVOLTAGELOW |  |  | 0.4 | V | IN+ < IN-, I SINK = 1.2mA |
| OUTVOLTAGE HIGH | 0.8VCC |  |  | V | IN+ > IN-, I SOURCE = 500 µA |
| Output Rise Time |  | 30 |  | ns | C OUT = 15 pF |
| Output Fall Time |  | 45 |  | ns | C OUT = 15 pF |
| TIMING |  |  |  |  |  |
| Propagation Delay |  | 5 |  | µs | Input overdrive=10mV |
|  |  | 2 |  | µs | Input overdrive = 100mV |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 2.

| Parameter | Rating |
| - | - |
| V CC IN+, IN - OUT Operating Temperature Range Storage Temperature Range θ JA Thermal Impedance, SC70 Lead Temperature | - 0.3V to +6V - 0.3V to +25V - 0.3V toV CC + 0.3V - 40°C to +85°C - 65°C to +150°C 146°C/W |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pad Configuration

<!-- image -->

Table 3. Pad Function Descriptions

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | PadType | Description |
| - | - | - | - | - | - |
| 1 | -162 | +184 | V CC | Single | Power Supply. |
| 2 | -66 | +184 | NC | Single | No Connect. |
| 3 | +43 | +187 | IN+ | Single | Noninverting Input. |
| 4 | -66 | -228 | OUT | Single | Comparator Output, Push-Pull Type. |
| 5 | +73 | -226 | GND | Single | Ground. |
| 6 | +177 | -187 | IN- | Single | Inverting Input. |

## OUTLINE DIMENSIONS

03-05-2015- A

Figure 3. 6-Pad Bare Die [CHIP] (C-6-7) Dimensions shown in millimeter

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 4. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 520 × 620 | µm |
| Scribe Line Width | 80 × 80 | µm |
| Die Size | 600 × 700 | µm(maximum) |
| Thickness | 280 | µm |
| Bond Pad | 76 × 76 | µm(minimum) |
| Bond Pad Composition | 98.5 Al, 0.5 Cu, 1 | % |
| Backside | Bare | Not applicable |
| Passivation | Nitride | Not applicable |

## Table 5. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy adhesive |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Pin five first |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADCMP371-KGD-RL7 | -40°C to +85°C | 6-Pad Bare Die [CHIP] | C-6-7 |

<!-- image -->