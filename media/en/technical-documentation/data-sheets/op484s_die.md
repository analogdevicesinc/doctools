<!-- lastmod 2022-03-29 -->
<!-- image -->

## 1.0 SCOPE

This specification documents the detailed requirements for Analog Devices space qualified die including die qualification as described for Class K in MIL-PRF-38534, Appendix C, Table C-II except as modified herein.

The manufacturing flow described in the STANDARD DIE PRODUCTS PROGRAM brochure at http://www.analog.com/aerospace is to be considered a part of this specification.

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/OP484

- 2.0 Part Number. The complete part number(s) of this specification follow:

Part Number

## Description

OP484-000C                Precision, Rail to Rail Input and Output, Quad Operational Amplifier

Radiation Tested, Precision, Rail to Rail Input and Output, Quad Operational Amplifier

OP484R000C

## 3.0 Die Information

## 3.1 Die Dimensions

| Die Size | Die Thickness | Bond Pad Metalization |
| - | - | - |
| 80 mil x 110 mil | 19 mil ± 2 mil | Al/Cu |

## 3.2 Die Picture

<!-- image -->

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable. However,  no  responsibility  is  assumed  by  Analog  Devices  for  its  use,  nor  for  any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective companies.

## Precision, Rail to Rail Input and Output,

## Quad Operational Amplifier

OP484S

1. OUTPUT A
2. -INPUT A
3. +INPUT A
4. +Vs
5. +INPUT B
6. -INPUT B
7. OUTPUT B
8. OUTPUT C
9. -INPUT C
10. +INPUT C
11. -Vs
12. +INPUT D
13. -INPUT D
14. OUTPUT D

## OP484S

## 3.3 Absolute Maximum Ratings 1/

| Supply Voltage | ....................................................................................... | ....................................................................................... | ±18V |
| - | - | - | - |
| Differential Input Voltage ........................................................................ | Differential Input Voltage ........................................................................ | Differential Input Voltage ........................................................................ | ±0.6V |
| Input Voltage | ....................................................................................... | ....................................................................................... | ±18V |
| Duration ................................................................. | Duration ................................................................. | Output Short Circuit | Indefinite |
| Range | Range | Storage Temperature | -65 ° C to +150 ° C |
| Operating Temperature Range | Operating Temperature Range |  | -55 ° C to +125 ° C |
| Junction Temperature (T J ).............................................................. ......... | Junction Temperature (T J ).............................................................. ......... | Junction Temperature (T J ).............................................................. ......... | +150°C |

Absolute Maximum Ratings Notes:

- 1/ Stresses above the absolute maximum rating may cause permanent damage to the device.  Extended operation at the maximum levels may degrade performance and affect reliability.

## 4.0 Die Qualification

In accordance with class-K version of MIL-PRF-38534, Appendix C, Table C-II, except as modified herein.

- (a) Qual Sample Size and Qual Acceptance Criteria - 10/0
- (b) Qual Sample Package - DIP
- (c) Pre-screen electrical test over temperature performed post-assembly prior to die qualification.

| Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics |
| - | - | - | - | - | - |
| Parameter | Symbol | Conditions 1/ | Limit Min | Limit Max | Units |
| V S = +5V, V CM = 2.5V | V S = +5V, V CM = 2.5V | V S = +5V, V CM = 2.5V | V S = +5V, V CM = 2.5V | V S = +5V, V CM = 2.5V | V S = +5V, V CM = 2.5V |
| Input Offset Voltage | V OS |  |  | 200 | µ V |
| Input Offset Current | I OS | 2/ |  | 50 | nA |
| Input Bias Current | I B | 2/ |  | 350 | nA |
| Input Voltage Range | IVR |  | 1 | 4 | V |
| CommonModeRejection Ratio | CMRR | V CM = IVR | 86 |  | dB |
| Output High Voltage | V OH | I L =1mA | 4.8 |  | V |
| Output Low Voltage | V OL | I L =1mA |  | 125 | mV |
| Large Signal Voltage Gain | A VO | R L ≥ 2kΩ V OUT = 1V to 4V | 50 |  | V/mV |
| Supply Current 3/ | I SY | V OUT = 2.5V |  | 5.8 | mA |
| V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V |
| Input Offset Voltage | V OS |  |  | 150 | µ V |
| Input Offset Current | I OS |  |  | 50 | nA |
| Input Bias Current | I B |  |  | 350 | nA |

| Table I - Dice Electrical Characteristics (Continued) | Table I - Dice Electrical Characteristics (Continued) | Table I - Dice Electrical Characteristics (Continued) | Table I - Dice Electrical Characteristics (Continued) | Table I - Dice Electrical Characteristics (Continued) | Table I - Dice Electrical Characteristics (Continued) |
| - | - | - | - | - | - |
| Parameter | Symbol | Conditions 1/ | Limit Min | Limit Max | Units |
| V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V | V S = ±15V, V CM = 0V |
| Input Voltage Range | IVR |  | -15 | +15 |  |
| CommonModeRejection Ratio | CMRR | V CM = IVR | 80 |  | dB |
| Power Supply Rejection Ratio | PSRR | V S = ±2V to ±18V | 90 |  | dB |
| Large Signal Voltage Gain | A VO | R L ≥ 2kΩ V OUT = ±10V | 150 |  | V/mV |
| Supply Current 2/ | I SY | V OUT = 0V |  | 8 | mA |

Table I Notes:

- 1/ TA = 25 ° C, unless otherwise specified.
- 2/ Guaranteed by VS = ±15V test.
- 3/ ISY limit = total all four amplifiers.

| Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples | Table II - Electrical Characteristics for Qual Samples |
| - | - | - | - | - | - | - | - |
| Parameter | Symbol | Conditions | Conditions | Sub- groups | Limit Min | Limit Max | Units |
| V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V | V S = +5V,V CM = 2.5V |
| Input Offset Voltage | V OS |  |  | 1 |  | 200 | µ V |
| Input Offset Voltage | V OS |  |  | 2, 3 |  | 400 | µ V |
| Input Offset Voltage | V OS |  | M, D, L, R 3/ | 1 |  | 600 | µ V |
| Input Offset Current | I OS | 1/ |  | 1, 2, 3 |  | 50 |  |
| Input Offset Current | I OS |  | M, D, L, R 3/ | 1 |  | 400 |  |
| Input Bias Current | I B |  |  | 1 |  | 350 | nA |
| Input Bias Current | I B | 1/ | 1/ | 2, 3 |  | 575 |  |
| Input Bias Current | I B |  | M, D, L, R 3/ | 1 |  | 3000 |  |
| CommonModeRejection Ratio 4/ | CMRR | V CM = 1V to 4V | V CM = 1V to 4V | 1, 2, 3 | 86 |  | dB |
| Output High Voltage 4/ | V OH | I L =1mA | I L =1mA | 4 | 4.8 |  | V |
| Output Low Voltage 4/ | V OL | I L =1mA | I L =1mA | 4 |  | 125 | mV |
| Large Signal Voltage Gain | A VO | R L ≥ 2kΩ | R L ≥ 2kΩ | 4 | 50 |  | V/mV |
| Large Signal Voltage Gain | A VO | V OUT = 1V to 4V | V OUT = 1V to 4V | 5, 6 | 25 |  | V/mV |
| Large Signal Voltage Gain | A VO | R L ≥ 10kΩ V OUT = 1V to 4V | M, D, L, R 3/ | 4 | 25 |  | V/mV |
| Supply Current 2/ | I SY | V OUT = 2.5V | V OUT = 2.5V | 1 |  | 5.8 | mA |
| Supply Current 2/ | I SY |  | M, D, L, R 3/ | 1 |  | 5.85 | mA |
| V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V | V S = ±15V,V CM = 0V |
| Input Offset Voltage 4/ | V OS |  |  | 1 |  | 250 | µ V |
|  | V OS |  |  | 2, 3 |  | 500 | µ V |
| Average Input Offset Voltage Drift 4/ | TCV OS |  |  | 8 |  | 2.5 | µ V/°C |
| Input Offset Current 4/ | I OS |  |  | 1, 2, 3 |  | 50 | nA |
|  | I |  |  | 1 |  | 350 | nA |
| Input Bias Current 4/ | B |  |  | 2, 3 |  | 575 | nA |
| CommonModeRejection Ratio 4/ | CMRR | V CM = -15V to +15V | V CM = -15V to +15V | 1, 2, 3 | 80 |  | dB |
| Power Supply Rejection Ratio 4/ | PSRR | V S = ±2V to ±18V | V S = ±2V to ±18V | 1, 2, 3 | 90 |  | dB |
| Large Signal Voltage Gain 4/ | A VO | R L ≥ 2kΩ | R L ≥ 2kΩ | 4 | 150 |  | V/mV |
|  |  | V OUT = ±10V V OUT = | 0V | 5, 6 1 | 75 | 8 |  |
| Supply Current 2/ 4/ | I SY | V S = ±18V, V OUT = 0V | V S = ±18V, V OUT = 0V | 1, 2, 3 |  | 9 | mA |

## Table II Notes:

1/ Guaranteed by VS = ±15V test.

2/ limit = total all four amplifiers.

3/ ISY Devices tested at 100Krad irradiation.

4/ Parameter not tested post irradiation.

## OP484S

| Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) | Table III - Life Test Endpoint and Delta Parameter (Product is tested in accordance with Table II with the following exceptions) |
| - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | Sub- groups | Burn In Limit Min | Burn In Limit Max | Life Test Limit Min | Life Test Limit Max | Life Test Delta | Units |
| Input Offset Voltage S | V OS | 1 |  | 500 |  | 750 | ±250 | µV |
| V = ±15V | V OS | 2, 3 |  |  |  | 1000 |  | µV |
| Input Bias Current V S = ±15V | I B | 1 |  | 450 |  | 550 | ±100 | nA |
| Input Bias Current V S = ±15V | I B | 2, 3 |  |  |  | 775 |  | nA |
| Input Offset Current V S = ±15V | I OS | 1 |  | 60 |  | 100 | ±40 | nA |
| Input Offset Current V S = ±15V | I OS | 2, 3 |  |  |  | 100 |  | nA |
| Input Offset Voltage V S = +5V | V OS | 1 |  | 300 |  | 450 |  | µV |
| Input Offset Voltage V S = +5V | V OS | 2, 3 |  |  |  | 650 |  | µV |

## 5.0 Life Test/Burn-In Information

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B or C.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

| Rev | Description of Change | Date |
| - | - | - |
| A | Initiate | April 01, 2001 |
| B | Update web address | Jan. 25, 2002 |
| C | Add radiation part number. Update web address | Feb. 10, 2003 |
| D | Update header/footer and add to 1.0 scope description. | March 5, 2008 |
| E | Add Junction Temperature (T J )....+150°C to 3.3-Absolute Max Ratings section & aligned/centered Table II | April 3, 2008 |
| F | Updated Section 4.0c note to indicated pre-screen temp testing being performed. | June 5 2009 |
| G | Updated fonts and size to ADI standards. Touched up die picture for clarity. | Oct 3, 2011 |
| H | VOH (min) Limit Change for V S = +5V, Vcm=2.5V at Table I and Table II. | Feb 15, 2018 |
| I | Average Input Offset Voltage Drift Change at Table II | March 14, 2022 |

<!-- image -->