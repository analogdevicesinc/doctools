<!-- lastmod 2015-12-01 -->
<!-- image -->

## FEATURES

44 V supply maximum rating ±15 V analog signal range Low RON (60 Ω) Low leakage (0.5 nA) Break before make switching Low power dissipation Available in a 16-lead SOIC package Replaces DG201A, HI-201

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly and test site One fabrication site Enhanced product change notification Qualification data available on request

## GENERAL DESCRIPTION

The ADG201A-EP is a monolithic CMOS device comprising four independently selectable switches. They are designed on an enhanced LC 2 MOS process, which gives an increased signal handling capability of ±15 V . These switches also feature high switching speeds and low RON.

The ADG201A-EP exhibits break before make switching action. Inherent in the design is low charge injection for minimum transients when switching the digital inputs.

Full details about this enhanced product are available in the ADG201A data sheet, which should be consulted in conjunction with this data sheet.

## LC 2 MOS Quad SPST Switches

ADG201A-EP

## FUNCTIONAL BLOCK DIAGRAM

09249-001

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Extended signal range of ±15 V .
2. Operates with 15 V single supply voltages.
3. Low leakage: 500 pA.

## Table 1. Truth Table

| INx | Switch Condition |
| - | - |
| 0 | On |
| 1 | Off |

## ADG201A-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

2/11-Revision 0: Initial Version

| Dual Supply....................................................................................3 |
| - |
| Absolute Maximum Ratings ............................................................4 |
| ESD Caution...................................................................................4 |
| Pin Configuration and Function Descriptions..............................5 |
| Test Circuits........................................................................................6 |
| Outline Dimensions..........................................................................7 |
| Ordering Guide .............................................................................7 |

## SPECIFICATIONS

## DUAL SUPPLY

VDD = +15 V ± 10%, VSS = -15 V ± 10%, GND = 0 V. All specifications -55°C to +125°C, unless otherwise noted.

## Table 2.

| Parameter | +25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range On Resistance (R ON ) R ON vs.V D (V S ) R ON Drift R ON Match | ±15 60 90 20 0.5 5 | ±15 145 | V Ωtyp Ωmax %typ %/°C typ %typ | -10V≤V S ≤+10V,I DS =1mA;seeFigure 3 V S = 0 V, I DS =1mA |
| LEAKAGE CURRENTS |  |  |  |  |
| Source Off Leakage, I S (Off) Drain Off Leakage, I D (Off) Channel On Leakage, I D , I S (On) DIGITAL INPUTS Input High Voltage,V INH Input LowVoltage,V INL Input Current, I INL or I INH t OPEN t ON 1 t OFF 1 Off Isolation Channel-to-Channel Crosstalk C S (Off) C D (Off) C D , C S (On) C IN Digital input Capacitance Q INJ Charge Injection POWER SUPPLY I DD | ±0.5 ±2.0 ±0.5 ±2.0 ±0.5 ±2.0 | ±100 ±100 ±200 2.4 0.8 1 | nA typ nA max nA typ nA max nA typ nA max V min V max μA max | V D = ±14 V,V S = ∓ 14 V; see Figure 4 V D = ±14 V,V S = ∓ 14 V; see Figure 4 V D = ±14 V; see Figure 5 |
| DYNAMIC CHARACTERISTICS |  |  |  |  |
|  | 30 250 80 80 5 |  | ns typ ns max ns max dB typ dB typ pF typ pF typ pF typ pF typ pC typ mAtyp mAmax | See Figure 6 See Figure 6 See Figure 6 V S =10Vp-p,f=100kHz,R L =75Ω;seeFigure 8 See Figure 9 |
| I SS | 5 16 5 20 0.1 |  | mAtyp mAmax | R S = 0 Ω, C L = 1000 pF,V S = 0 V; see Figure 7 |
|  | 300 |  |  |  |
| Power Dissipation | 0.6 | 2 0.2 33 | mWmax | Digital inputs=V INL orV INH |

1  Sample tested at 25°C to ensure compliance.

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toV SS | 44V |
| V DD toGND | 25V |
| V SS toGND | -25V |
| Analog Inputs 1 | V SS - 0.3V toV DD + 0.3V |
| Digital Inputs 1 | V SS - 2V toV DD + 2V or20mA (whichever occurs first) |
| Pulsed Current, S orD | 70 mA(pulsed at 1 ms, 10% duty cycle maximum) |
| Continuous Current, S orD | 30mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Power Dissipation |  |
| Up to +75°C | 470mW |
| Derates above +75°C by | 6 mW/°C |
| Lead Soldering |  |
| Reflow, Peak Temperature | 260 (+0/-5)°C |
| Time at Peak Temperature | 20 sec to 40 sec |

1 Overvoltages at IN, S, or D are clamped by internal diodes. Current should be limited to the maximum ratings given.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Only one absolute maximum rating may be applied at a time.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | IN1 | Logic Control Input. |
| 2 | D1 | Drain Terminal. Can be an input or output. |
| 3 | S1 | Source Terminal. Can be an input or output. |
| 4 | V SS | Most Negative Power Supply. This pin is used in dual-supply applications only and should be tied to ground in single-supply applications. |
| 5 | GND | Ground (0 V) Reference. |
| 6 | S4 | Source Terminal. Can be an input or output. |
| 7 | D4 | Drain Terminal. Can be an input or output. |
| 8 | IN4 | Logic Control Input. |
| 9 | IN3 | Logic Control Input. |
| 10 | D3 | Drain Terminal. Can be an input or output. |
| 11 | S3 | Source Terminal. Can be an input or output. |
| 12 | NC | No Connect. Not internally connected. |
| 13 | V DD | Most Positive Power Supply. |
| 14 | S2 | Source Terminal. Can be an input or output. |
| 15 | D2 | Drain Terminal. Can be an input or output. |
| 16 | IN2 | Logic Control Input. |

## ADG201A-EP

## TEST CIRCUITS

I DS

Figure 8. Off Isolation

<!-- image -->

Figure 9. Channel-to-Channel Crosstalk

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AC

CONTROLLING DIMENSIONSARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 10. 16-Lead Standard Small Outline Package [SOIC\_N] Narrow Body

(R-16)

Dimensions shown in millimeters and (inches)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG201ASRZ-EP | -55°C to +125°C | 16-Lead Standard Small Outline Package [SOIC_N] | R-16 |
| ADG201ASRZ-EP-RL7 | -55°C to +125°C | 16-Lead Standard Small Outline Package [SOIC_N] | R-16 |

## ORDERING GUIDE

1  Z =RoHS Compliant Part.

060606-A

## ADG201A-EP

NOTES

<!-- image -->