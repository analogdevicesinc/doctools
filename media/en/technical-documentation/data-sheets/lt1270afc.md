<!-- lastmod 2018-03-19 -->
<!-- image -->

## FEATURES

- n Wide Input Voltage Range: 3.5V to 30V
- n Low Quiescent Current: 7mA
- n Internal 8A Switch (10A for LT1270A)
- n Very Few External Parts Required
- n Self-Protected Against Overloads
- n Shutdown Mode Draws Only 100 m A Supply Current
- n Flyback-Regulated Mode Has Fully Floating Outputs
- n Can be Externally Synchronized (See LT1072 Data Sheet)
- n Comes in Standard 5-Pin TO-220 Package

## APPLICATIO  S U

- n High Efficiency Buck Converter
- n PC Power Supply with Multiple Outputs
- n Battery Upconverter
- n Negative-to-Positive Converter

## USER NOTE:

This  data  sheet  is  only  intended  to  provide  specifications,  graphs  and  a  general  functional description of the LT1270A/LT1270. Application circuits are included to show the capability of the LT1270A/LT1270. A complete design manual (AN-19) should be obtained to assist in developing new designs. AN-19 contains a comprehensive discussion of both the LT1070 and the external components  used  with  it,  as  well  as  complete  formulas  for  calculating  the  values  of  these components. AN-19 can also be used for the LT1270A/LT1270 by factoring in the higher switch current rating and higher operating frequency.

A comprehensive CAD program called SwitcherCad is also available. Contact the local sales office in your area or the factory direct.

## TYPICAL APPLICATIO U

## High Efficiency † Buck Converter

<!-- image -->

<!-- image -->

## 8A and 10A High Efficiency Switching Regulators

## DESCRIPTIO U

The LT1270A/LT1270 are monolithic high power switching regulators. Identical to the popular LT1070, except for switching frequency (60kHz) and higher switch current, they can be operated in all standard switching configurations including buck, boost, flyback, and inverting. A high current, high efficiency switch is included on the die along with all oscillator, control, and protection circuitry. Integration of all functions allows the LT1270A/LT1270 to be built in a standard TO-220 power package. This makes it extremely easy to use and provides 'bust proof' operation similar to that obtained with 3-pin linear regulators.

The LT1270A/LT1270 operate with supply voltages from 3.5V to 30V, and draw only 7mA quiescent current. By utilizing current-mode switching techniques, they provide excellent AC and DC load and line regulation.

The LT1270A/LT1270 use adaptive anti-sat switch drive to allow  very  wide  ranging  load  currents  with  no  loss  in efficiency.  An  externally  activated  shutdown  mode  reduces total supply current to 100 m A typical for standby operation.

<!-- image -->

1270afc

## A U G W A W U W RA BSOLUTE XI TI S

## (Note 1)

## ELECTRICAL C C HARA TERISTICS

The

| Supply Voltage ....................................................... | 30V |
| - | - |
| Switch Output Voltage ............................................ | 60V |
| Feedback Pin Voltage (Transient, 1ms) ................ | - 15V |
| Operating Junction Temperature Range LT1270AC/LT1270C (Oper.)................ 0 C | to 125 C |
| LT1270AC/LT1270C (Short-Ckt) ......... 0 C | to 140 C |
| Storage Temperature Range ................ -65 c to | 150 C |
| Lead Temperature (Soldering, 10 sec)................ | 300 C |

## W U U PACKAGE/ORDER I FOR ATIO

<!-- image -->

Consult LTC Marketing for parts specified with wider operating temperature ranges.

l

denotes specifications which apply over the full operating tempera-

ture range, otherwise specifications are at T A  = 25 C. V IN  = 15V, V C  = 0.5V, V FB  = V REF , switch pin open, unless otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| V REF | Reference Voltage | Measured at Feedback Pin V C = 0.8V | l | 1.224 1.214 | 1.244 1.244 | 1.264 1.274 | V V |
| I B | Feedback Input Current | V FB = V REF |  |  | 350 | 750 1100 | nA nA |
| gm | Error Amplifier Transconductance | D l C = - 25 m A | l | 3000 2400 | 4400 | 6000 7000 | m mho m mho |
|  | Error Amplifier Source of Sink Current | V C = 1.5V | l | 150 120 | 200 | 350 400 | m A m A |
|  | Error Amplifier Clamp Voltage | Hi Clamp, V FB = 1V Lo Clamp, V FB = 1.5V |  | 1.80 0.25 |  | 2.30 0.52 | V V |
|  | Reference Voltage Line Regulation | 3V £ V IN £ V MAX , V C = 0.8V | l |  | 0.38 | 0.03 | %/V |
| A V | Error Amplifier Voltage Gain | 0.9V £ V C £ 1.4V |  | 500 | 800 |  | V/V |
|  | Minimum Input Voltage |  | l |  | 2.8 | 3.0 | V |
| I Q | Supply Current | 3V £ V IN £ V MAX , V C = 0.6V |  |  | 7 | 10 | mA |
|  | Control Pin Threshold | Duty Cycle = 0 | l | 0.70 0.50 | 0.90 | 1.08 1.25 | V V |
|  | Normal/Flyback Threshold on Feedback Pin |  |  | 0.40 | 0.45 | 0.54 | V |
| V FB | Flyback Reference Voltage | I FB = 50 m A | l | 15.0 14.0 | 16.3 | 17.6 18.0 | V V |
| V FB | Change in Flyback Reference Voltage | 0.05 £ I FB £ 1mA |  | 4.5 | 6.8 | 8.5 | V |
|  | Flyback Reference Voltage Line Regulation | I FB = 50 m A 3V £ V IN £ V MAX |  |  | 0.01 | 0.03 | %/V |
|  | Flyback Amplifier Transconductance (gm) | D l C = - 10 m A |  | 150 | 300 | 650 | m mho |
|  | Flyback Amplifier Source and Sink Current | V C = 0.6V Source I FB = 50 m A Sink | l l | 15 25 | 32 40 | 70 70 | m A m A |
| BV | Output Switch Breakdown Voltage | 3V £ V IN £ V MAX I SW = 1.5mA | l | 60 | 75 |  | V |
| V SAT | Output Switch ON Resistance (Note 2, 4) | T J £ 100 C T J £ 125 C |  |  | 0.12 | 0.18 0.22 | W W |
|  | Control Voltage to Switch Current Transconductance |  |  |  | 12 |  | A/V |
| LIM | Switch Current Limit (LT1270) (Note 4) | Duty Cycle = 50%, T J £ 100 C Duty Cycle = 80%, T J £ 100 C | l l | 8 6 |  | 16 14 | A A |

1270afc ELECTRICAL C C HARA TERISTICS The l denotes specifications which apply over the full operating temperature range, otherwise specifications are at T A  = 25 C. V IN  = 15V, V C  = 0.5V, V FB  = V REF , switch pin open, unless otherwise noted.

<!-- image -->

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| I LIM | Switch Current Limit (LT1270A) (Note 4) | Duty Cycle = 50%, T J £ 100 C Duty Cycle = 80%, T J £ 100 C | l l | 10.0 7.5 |  | 16.0 14.0 | A A |
| D I IN D I SW | Supply Current Increase During Switch-ON Time |  |  |  | 25 | 40 | mA/A |
| f | Switching Frequency |  | l | 50 50 | 60 | 70 70 | kHz kHz |
| DC MAX | Maximum Switch Duty Cycle |  |  | 80 | 92 | 95 | % |
|  | Flyback Sense Delay Time |  |  |  | 1.5 |  | m s |
|  | Shutdown Mode Supply Current | 3V £ V IN £ V MAX , V C = 0.05V |  |  | 100 | 400 | m A |
|  | Shutdown Mode Threshold Voltage | 3V £ V IN £ V MAX | l | 100 50 | 150 | 250 300 | mV mV |

Note 1: Absolute Maximum Ratings are those values beyond which the life of a device may be impaired.

Note 2: Measured with VC in Hi Clamp, VFB = 0.8V.

Note 3: For duty cycles (DC) between 50% and 80%, minimum guaranteed switch current is given by ILIM = 6.67 (1.7 - DC) for the LT1270 and ILIM = 8.33 (1.7 - DC) for the LT1270A.

Note 4: Minimum current limit is reduced by 0.5A at 125 C. 100 C test limits are guaranteed by correlation to 125 C tests.

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

## TYPICAL APPLICATIO  S U

<!-- image -->

Boost Converter (5V to 12V)

<!-- image -->

12V, 2A

<!-- image -->

1270afc

## TYPICAL APPLICATIO  S U

<!-- image -->

## PACKAGE DESCRIPTIO U

## T Package

5-Lead Plastic TO-220 (Standard)

(Reference LTC DWG # 05-08-1421)

<!-- image -->

## RELATED PARTS

| PART NUMBER | DESCRIPTION | COMMENTS |
| - | - | - |
| LT1074/HV | 4.4A (I OUT ), 100kHz, High Efficiency Step-Down DC/DC Converter | V IN : 7.3V to 45/64V, V OUT (min) = 2.21V, I Q = 8.5mA, I SD = 10 m A, DD-5/7, TO220-5/7 |
| LTC3414 | 4A (I OUT ), 4MHz, Synchronous Step-Down DC/DC Converter | V IN : 2.3V to 5.5V, V OUT (min) = 0.8V, I Q = 64 m A, I SD <1 m A, TSSOP20E |
| LT3430/LT3431 | 60V, 2.75A (I OUT ), 200/500kHz, High Efficiency Step-Down DC/DC Converter | V IN : 5.5V to 60V, V OUT (min) = 1.2V, I Q = 2.5mA, I SD = 30 m A, TSSOP16E |

1270afc

<!-- image -->