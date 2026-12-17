<!-- lastmod 2021-03-17 -->
<!-- image -->

## SCOPE

This specification documents the detailed requirements for Analog Devices space qualified die including die qualification as described for Class K in MIL-PRF-38534, Appendix C, Table C-II except as modified herein.

The manufacturing flow described in the STANDARD DIE PRODUCTS PROGRAM brochure at http://www.analog.com/marketSolutions/militaryAerospace/pdf/Die\_Broc.pdf is to be considered a part of this specification.

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/OP07

- The complete part number(s) of this specification follow: 2.0

Part Number

## Description

OP07-000C

Ultra-Low Offset Voltage Operational Amplifier

OP07R000C

Radiation Tested Ultra-Low Offset Voltage Operational Amplifier

## 3.0 Die Information

## 3.1 Die Dimensions

| DieSize | DieThickness | Bond Pad Metalization |
| - | - | - |
| 57 mil x93 mil | 19mil±2mil | AI/Cu |

## 3.2 Die Picture

<!-- image -->

## Ultra-Low Offset Voltage Operational Amplifier

OP07

Rev.I

InformationfurnishedbyAnalog gDevicesisbelievedtobeaccurateandreliable. However,noresponsibilityisassumedbyAnalog gDevicesforitsuse,norforany infringementsofpatentsorotherrightsofthirdpartiesthatmayresultfromitsuse. Specificationssubjecttochangewithoutnotice.Nolicenseisgrantedbyimplication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registeredtrademarksarethepropertyoftheirrespectivecompanies.

1. VIO TRIM
2. -INPUT
3. +INPUT
4. -VS
5. NC
6. OUTPUT
7. +VS
8. VIO TRIM

## OP07

## 3.3 AbsoluteMaximum Ratings 1

| Supply Voltage (V S ) .............................................. .......... ±22V dc |
| - |
| Input Voltage (V IN ) 2/......................................................... ±22V dc |
| Differential Input Voltage .................................... ............±30V dc |
| Output Short Circuit Duration…......................................... Indefinite |
| Storage Temperature Range ............................................-65°C to +150°C Junction Temperature………………………...............…...…+150°C |
| Ambient Operating Temperature Range.......................... -55°C to +125°C |

Absolute Maximum Ratings Notes:

1/  Stresses above the absolute maximum rating may cause permanent damage to the device. Extended operation at the maximum levels may degrade performance and affect reliability.

2/  For supply voltage less than ±22V, the absolute maximum input voltage is equal to the supply  voltage.

## Die e Qualification

In accordance with class-K version of MIL-PRF-38534, Appendix C, Table C-II, except as modified herein.

- (a) Qual Samples Size and Qual Acceptance Criteria - 10/0
- (b) Qual Sample Package - DIP
- (c) Pre-screen electrical test over temperature performed post-assembly prior to die qualification.

| TableI-DiceElectricalCharacteristics | TableI-DiceElectricalCharacteristics | TableI-DiceElectricalCharacteristics | TableI-DiceElectricalCharacteristics | TableI-DiceElectricalCharacteristics | TableI-DiceElectricalCharacteristics |
| - | - | - | - | - | - |
| Parameter | bol Symbol | Conditions 1/ | Limit Min | Limit Max | Units |
| Input Offset Voltage | Vio |  | -25 | +25 | μV |
| InputBiasCurrent | +liB |  | -2 | +2 | nA |
| InputBiasCurrent | -liB |  | -2 | +2 | nA |
| Input Offset Current | lo |  | -2 | +2 | nA |
| Power Supply Rejection Ratio | PSRR | Vs=±3Vto ±18V | -10 | 10 | μV/v |
| Input VoltageRange | IVR |  | ±13 |  | V |
| CommonMode Rejection Ratio | CMRR | Vcm = IVR | 110 |  | dB |
| Supply Current |  | No Load |  | 4 | mA |
| OutputVoltageSwing | Vop | RL =1k Q | ±10 |  | V |
| OutputVoltageSwing | Vop | RL= 2k Ω | ±12 |  | V |
| Open Loop Voltage Gain | Avs | Vout = ±10V, RL = 2kQ | 300 |  | V/mV |
| Slew Rate | +SR, -SR | VIn = ±5V, Avs = 1 | 0.08 |  | V/us |

Table I Notes:

1/ VS = ±15V, VCM = 0V, and TA = 25°C, unless otherwise specified.

| Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples | Table Il - Electrical Characteristics for Qual Samples |
| - | - | - | - | - | - | - | - |
| Parameter | Symbol | Conditions 1 | Conditions 1 | Sub- groups | Limit Min | Limit Max | Units |
| Input Offset Voltage |  |  |  | 1 | -25 | 25 | μV μV |
| Input Offset Voltage | Vio Vio |  |  | 2,3 | 09- | 60 | μV μV |
| Input Offset Voltage |  |  | M, D, L. R 3/ M, D, L. R 3/ | 1 | -400 | 400 | μV μV |
| Input Offset Current | lio lio |  | Vcm= OV  VcM=OV | 1 | -2 | 2 | nA nA |
| Input Offset Current |  |  |  | 2,3 | - | 4 | nA nA |
| Input Offset Current |  |  | M, D, L. R 3/ M, D, L.R 3/ | 1 | -25 | 25 | nA nA |
| Supply Current 2/ |  |  |  | 1 |  | 4 | mA mA |
| Supply Current 2/ | Is Is |  |  | 2,3 |  | 5 | mA mA |
| Supply Current 2/ |  |  | M, D, L. R 3/ M, D, L. R 3/ | 1 |  | 4 | mA mA |
| Input Offset Voltage Temperature Sensitivity 2/ | △VIO/△t △VIO/△t |  |  | 2,3 | -0.6 -0.6 | 0.6 | μV/℃ μV/°℃ |
| Input Voltage Range 2/ | IVR IVR |  |  | 1, 2, 3 | -13 -13 | 13 | V V |
|  |  |  |  | 1 | -10 -10 | 10 | μV/v μV/v |
| Power Supply Rejection Ratio 2/ | PSRR PSRR |  | Vs=±3Vto±18V Vs = ±3Vto ±18V | 2,3 | -20 -20 | 20 |  |
| Input Offset Adjustment Range 2/ | +VIOADJ |  |  | 1 | 0.5 |  | mV |
| Input Offset Adjustment Range 2/ | -VIOADJ |  |  | 1 |  | -0.5 | mV |
| Output Voltage Swing 2/ | Vop | RL = 1kQ | RL = 1kQ | 1,2,3 | -10 | 10 | V |
| Output Voltage Swing 2/ |  | RL = 2kQ | RL = 2kQ | 1,2,3 | -12 | 12 | V |
| Open Loop Voltage Gain | Avs | Vout = ±10V,RL= 2kQ | Vout = ±10V,RL= 2kQ | 1 | 300 |  | V/mV |
| Open Loop Voltage Gain |  |  |  | 2,3 | 200 |  | V/mV |
|  |  |  | M, D, L. R 3/ | 1 | 100 |  |  |
| Common Mode Rejection Ratio 2/ | CMRR |  | VcM=IVR | L 2,3 | 110 106 |  | dB |
| SlewRate2/ | ±SR | VIn=±5V,AV=1 | VIn=±5V,AV=1 | 4 | 0.08 |  | V/uS |

## Table II Notes:

- 1/ VS = ±15V and VCM = 0V, unless otherwise specified.
- 2/ This parameter not tested post irradiation.
- 3/ Devices tested at 100Krad irradiation.

| TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) | TableIll-LifeTestEndpointandDeltaParameter (Product is tested in accordance with Table ll with the following exceptions) |
| - | - | - | - | - | - | - | - | - |
| Parameter |  | Sub- sdnou6 | Post Burn In Limit | Post Burn In Limit | PostLifeTestLimit | PostLifeTestLimit | Life Test Delta | Units |
| Parameter |  | Sub- sdnou6 | Min | Max | Min | Max | Life Test Delta | Units |
| Input Offset Voltage | Vio Vio | 4 | -60 | 60 | -135 | 135 | ±75 | μV |
| Input Offset Voltage | Vio Vio | 5, 6 |  |  | -170 | 170 |  | μV |
| Input Bias Current | +lB +liB | 1 | -3 -3 | +3 +3 | -4 | +4 | ±1 ±1 | nA nA |
| Input Bias Current | +lB +liB | 2,3 |  |  | -6 | +6 |  | nA nA |
| Input Bias Current | -lB -lIB | 1 | -3 -3 | +3 +3 | -4 | +4 | ±1 ±1 | nA nA |
| Input Bias Current | -lB -lIB | 2,3 |  |  | -6 | +6 |  | nA nA |
| Input Offset Current | lio lio | 1 | -3 -3 | +3 +3 | -4 | +4 |  | nA nA |
| Input Offset Current | lio lio | 2,3 |  |  | -6 | +6 |  | nA nA |

## 5.0 Life Test/Burn-In Information

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B or C.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

| Rev | Description of Change | Date |
| - | - | - |
| A | Initiate | 2 Nov.2001 |
| B | Change PSRR range from ±4.5 to ±20V to ±3 to ±18V on Table 1. Update web address | 20 Dec. 2001 |
|  | Add radiation part. Update web address | Feb.10, 2003 |
| D | Die picture labeled incorrectly, update to current revision. | July 22, 2003 |
| E | Update 1.0 Scope description. | 23 Jul.2007 |
| F | Update header/footer & add to 1.0 scope description. | Feb.13,2008 |
| G | Add Junction Temperature....+150°C to 3.3 Absolute Max. Ratings | March 31, 2008 |
| H |  | June 5, 2009 |
|  | Updated fonts and sizes to ADl standards | Sept 27, 2011 |

<!-- image -->