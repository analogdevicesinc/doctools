<!-- lastmod 2015-01-26 -->
<!-- image -->

## SCOPE

This specification documents the detail requirements for space qualified product manufactured on Analog Devices, Inc.'s QML certified line per MIL-PRF-38535 Level V except as modified herein.

The manufacturing flow described in the STANDARD SPACE LEVEL PRODUCTS PROGRAM brochure is to be considered a part of this specification. http://www.analog.com/aerospace

This data sheet specifically details the space grade version of this product. A more detailed operational description and a complete data sheet for commercial product grades can be found at www.analog.com/MAT03

- The complete part number(s) of this specification follow:

Part Number

Description

MAT03-903L

Low noise, matched, dual PNP transistor

## 2.1 Case Outline.

Letter

Descriptive designator

Case Outline (Lead Finish per MIL-PRF-38535)

L

GDFP1-F10

10-Lead ceramic flatpack (cerpak)

| TerminalConnections1/ | TerminalConnections1/ |
| - | - |
| Terminal | 10leadflatpack |
| 1 | C1 |
| 2 | nc |
| 3 | B1 |
| 4 | nc |
| 5 | E1 |
| 6 | E2 |
| 7 | nc |
| 8 | B2 |
| 9 | nc |
| 10 | C2 |

Figure 1 - Terminal connections.

1/ Substrate is normally connected to the most negative circuit potential, but can be floated.

## LOW NOISE, MATCHED,

MAT03

## (TA = 25°C, unless otherwise noted) AbsoluteMaximumR

| Collector to base voltage (BV CBO ) ................................................................................................36V |  |
| - | - |
| Collector to emitter voltage (BV CEO ) .............................................................................................36V |  |
| Collector to collector voltage (BV CC ) ............................................................................................36V |  |
| Emitter to emitter voltage (BV EE )..................................................................................................36V |  |
| Collector current (I C )..................................................................................................................20mA |  |
| Emitter current (I E ).....................................................................................................................20mA |  |
| Total power dissipation 1/ .....................................................................................................500mW |  |
| Operating ambient temperature range.........................................................................-55 to | +125°C |
| Operating junction temperature range .....................................................................-55°C | to +125°C |
| Storage temperature range......................................................................................-65°C | to +150°C |
| Lead temperature (soldering, 60 sec) ....................................................................................+300°C |  |
| Dice junction temperature ......................................................................................................+150°C |  |

## 3.1

Thermal Resistance, cerpac (L) Package Junction-to-Case ( 4 JC) = 80°C/W Max Junction-to-Ambient ( 4 JA) = 180°C/W Max Derate linearly at 5.56 mW/°C for ambient temperatures above 70°C.

## Electrical Table:

| ' |  |  |
| - | - | - |
|  |  | P |
|  |  | P |
| ' ' |  | P |
| ' ' |  |  |
|  | P | P |
|  |  | : |
|  | P | P |
|  |  | Hz nV/ |
|  |  | Hz nV/ |
|  |  | Hz nV/ |
|  |  | Hz nV/ |

## Table I Notes:

1/ VCB = -15V, IC = 10 P A, unless otherwise specified.

- 2/ Current gain match ( ' hFE) is defined as: ' hFE = . 100 (0l]hggmin
- 3/ Guaranteed by VOS test (TCVOS = VOS/T for VOS &lt;&lt; VBE) (T = 298°K for TA = +25°C).

## 4.1

| Tablell | Tablell |
| - | - |
| TestRequirements | Subgroups(inaccordancewith MIL-PRF-38535,TableIII) |
| InterimElectricalParameters | 1 |
| FinalElectricalParameters | 1, 2, 3, 1/ 2/ |
| GroupATestRequirements | 1, 2, 3, 7 |
| GroupCend-pointelectricalparameters | 1 2/ |
| GroupDend-pointelectricalparameters | 1 |
| GroupEend-pointelectricalparameters | 1 |

- 1/ PDA applies to Subgroup 1. Delta's excluded from PDA.
- 2/ See Table III for delta parameters. See table I for conditions.

| P |
| - |
| P |

## Life Test/Burn-In Circuit:

- 5.1 HTRB is not applicable for this drawing.
- 5.2 Burn-in is per MIL-STD-883 Method 1015 test condition B.
- 5.3 Steady state life test is per MIL-STD-883 Method 1005.

## MAT03

| Rev | DescriptionofChange | Date |
| - | - | - |
| A | Initiate | 7/24/2000 |
| B | Page1:Updatewebaddress;correcttypofordicejunctiontemperature. Page2:changeRCpackagethetaJCfrom18to35°℃ Page3:deletetext"note1"undertableIconditions;changedeltahFEcondition frommAto·A;deletesubgroupsforTCvos;formatnotenumbersfortablel; changenote3from"ThisisthemaximumchangeinVoSmeasured atIC=10mA with VCB =OV"TO"Guaranteed by VOS test (TCvos=Vos/T forVos<<VBe)(T = 298°KforTA=+25°C)" Page4,Tablell:deletesubgroup7fromfinalelectricals Page5:addresistorvaluestoburn-infigure. | 1/22/2002 |
| C | ChangeR3ofBlcircuitfrom2.5Kto10Kohm | 4/17/2002 |
| D | Updatewebaddress.Deleteburn-incircuit. | 6/20/2003 |
| E | Updatepackageoffering | 10/10/2007 |
| F | Updateheader/footer&addto1.0scopedescription | 2/25/2008 |
| G | Removemin.rangeinDiceJunctionTemp | 3/28/2008 |
| H | RemoveobsoletepartnumberandupdateASDtoADlstandard | 11/10/11 |

<!-- image -->