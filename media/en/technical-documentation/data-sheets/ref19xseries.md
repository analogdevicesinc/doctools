<!-- lastmod 2015-01-26 -->
<!-- image -->

Data Sheet

## FEATURES

Temperature coefficient: 5 ppm/°C maximum High output current: 30 mA Low supply current: 45 µA maximum Initial accuracy: ±2 mV maximum 1 Sleep mode: 15 µA maximum Low dropout voltage Load regulation: 4 ppm/mA Line regulation: 4 ppm/V Short-circuit protection

## APPLICATIONS

Portable instruments ADCs and DACs Smart sensors Solar powered applications

Loop-current-powered instruments

## GENERAL DESCRIPTION

The REF19x series precision band gap voltage references use a patented temperature drift curvature correction circuit and laser trimming of highly stable, thin-film resistors to achieve a very low temperature coefficient and high initial accuracy.

The REF19x series is made up of micropower, low dropout voltage (LDV) devices, providing stable output voltage from supplies as low as 100 mV above the output voltage and consuming less than 45 µA of supply current. In sleep mode, which is enabled by applying a low TTL or CMOS level to the SLEEP pin, the output is turned off and supply current is further reduced to less than 15 µA.

The REF19x series references are specified over the extended industrial temperature range (-40°C to +85°C) with typical performance specifications over -40°C to +125°C for applications, such as automotive.

All electrical grades are available in an 8-lead SOIC package; the PDIP and TSSOP packages are available only in the lowest electrical grade.

## TEST PINS

Test Pin 1 and Test Pin 5 are reserved for in-package Zener zap. To achieve the highest level of accuracy at the output, the Zener zapping technique is used to trim the output voltage. Because each unit may require a different amount of adjustment, the resistance value at the test pins varies widely from pin to pin and from part to part. The user should leave Pin 1 and Pin 5 unconnected.

Figure 1. 8-Lead SOIC\_N and TSSOP Pin Configuration (S Suffix and RU Suffix)

<!-- image -->

Figure 2. 8-Lead PDIP Pin Configuration (P Suffix)

<!-- image -->

Table 1. Nominal Output Voltage

| Part Number | Nominal OutputVoltage (V) |
| - | - |
| REF191 | 2.048 |
| REF192 | 2.50 |
| REF193 | 3.00 |
| REF194 | 4.50 |
| REF195 | 5.00 |
| REF196 | 3.30 |
| REF198 | 4.096 |

## Precision Micropower,

## Low Dropout Voltage References

[REF19x Series](http://www.analog.com/REF19xSeries)

## REF19x Series

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| General Description......................................................................... | 1 |
| Test Pins ............................................................................................. | 1 |
| Revision History ............................................................................... | 3 |
| Specifications..................................................................................... | 4 |
| Electrical Characteristics-REF191@T A = 25°C.................... | 4 |
| Electrical Characteristics-REF191 @-40°C ≤ +85°C........... | 5 |
| Electrical Characteristics-REF191@ -40°C ≤ T A ≤ +125°C................................................................... | 6 |
| Electrical Characteristics-REF192@T A = 25°C.................... | 6 |
| Electrical Characteristics-REF192 @-40°C ≤ T A ≤ +85°C ......................................................................................................... | 7 |
| Electrical Characteristics-REF192 @-40°C ≤ T A ≤ +125°C ......................................................................................................... | 7 |
| Electrical Characteristics-REF193@T A = 25°C.................... | 8 |
| Electrical Characteristics-REF193 @-40°C ≤ T A ≤ +85°C ......................................................................................................... | 8 |
| Electrical Characteristics-REF193@T A ≤ -40°C ≤ +125°C ......................................................................................................... | 9 |
| Electrical Characteristics-REF194@T A = 25°C.................... | 9 |
| Electrical Characteristics-REF194 @-40°C ≤ T A ≤ +85°C ....................................................................................................... | 10 |
| Electrical Characteristics-REF194 @-40°C ≤ T A ≤ +125°C ....................................................................................................... | 10 |
| Electrical Characteristics-REF195@T A = 25°C.................. | 11 |
| Electrical Characteristics-REF195 @-40°C ≤ T A ≤ +85°C ....................................................................................................... | 11 |
| Electrical Characteristics-REF195 @-40°C ≤ T A ≤ +125°C ....................................................................................................... | 12 |
| Electrical Characteristics-REF196@T A = 25°C.................. | 12 |
| Electrical Characteristics-REF196 @-40°C ≤ T A ≤ +85°C ....................................................................................................... | 13 |

....................................................................................................... 13

| Electrical Characteristics-REF196 @-40°C ≤ T A ≤ +125°C ....................................................................................................... 13 |
| - |
| Electrical Characteristics-REF198@T A = 25°C.................. 14 |
| Electrical Characteristics-REF198 @-40°C ≤ T A ≤ +85°C ....................................................................................................... 14 |
| Electrical Characteristics-REF198 @-40°C ≤ T A ≤ 125°C15 |
| Absolute Maximum Ratings ......................................................... 16 |
| Thermal Resistance.................................................................... 16 |
| ESD Caution................................................................................ 16 |
| Typical Performance Characteristics ........................................... 17 |
| Applications Information.............................................................. 20 |
| Output Short-Circuit Behavior ................................................ 20 |
| Device Power Dissipation Considerations.............................. 20 |
| Output Voltage Bypassing......................................................... 20 |
| Sleep Mode Operation............................................................... 20 |
| Basic Voltage Reference Connections ..................................... 20 |
| Membrane Switch-Controlled Power Supply............................. 20 |
| Solder Hear Effect ...................................................................... 21 |
| Current-Boosted References with Current Limiting............. 21 |
| Stacking Reference ICs for Arbitrary Outputs....................... 22 |
| Precision Current Source .......................................................... 23 |
| Switched Output 5 V/3.3V Reference..................................... 23 |
| Kelvin Connections.................................................................... 24 |
| Fail-Safe 5 VReference.............................................................. 24 |
| Low Power, Strain Gage Circuit ............................................... 25 |
| Outline Dimensions....................................................................... 26 |
| Ordering Guide .......................................................................... 27 |

## Data Sheet

## REVISION HISTORY

| 9/11-Rev. Kto Rev. L | 9/11-Rev. Kto Rev. L |
| - | - |
| 2.................................................................................................4 | 2.................................................................................................4 |
| Table Change to Condition Column for Dropout Voltage Parameter, |  |
| Resistors Section..............................................................................22 |  |
| Change to Operating Temperature Range, Table 23...................16 |  |
| 7/10-Rev. J to Rev.K | 7/10-Rev. J to Rev.K |
| Add Note 1, Features Section...........................................................1 |  |
| Changes to Note 1, Table 2...............................................................4 |  |
| Changes to Note 1, Table 5...............................................................6 |  |
| Changes to Note 1, Table 8...............................................................8 |  |
| Changes to Note 1, Table 11.............................................................9 |  |
| Changes to Note 1, Table 14...........................................................11 |  |
| Changes to Note 1, Table 17...........................................................12 |  |
| Changes to Note 1, Table 20...........................................................14 |  |
| Moved Figure 22..............................................................................20 |  |
| Added Figure 23, Solder Heat Effect Section, and Figure 24; | Added Figure 23, Solder Heat Effect Section, and Figure 24; |
| Renumbered Sequentially ..............................................................21 Moved Negative Precision Reference Without Precision |  |
| Section....................................23 |  |
| Moved Precision Current Source |  |
| Moved Kelvin Connections Section | .............................................24 |
| Moved Figure 32..............................................................................25 |  |
| Updated Outline Dimensions........................................................26 |  |
| Changes to Ordering Guide...........................................................27 |  |
| 3/08-Rev. I to Rev. J | 3/08-Rev. I to Rev. J |
| Changes to General Description.....................................................1 |  |
| Changes to Specifications Section...................................................4 |  |
| Deleted Wafer Test Limits Section................................................14 |  |
| Changes to Table 23, Thermal Resistance Section, and Table 24.............................................................................................16 |  |
| Changes to Figure |  |
| 6.........................................................................17 Changes to Device Power Dissipation | 6.........................................................................17 Changes to Device Power Dissipation |
| Considerations Section...................................................................20 |  |
| Changes to Current-Boosted References with Current Limiting Section ..............................................................................21 |  |

## REF19x Series

Changes to Precision Current Source Section ............................  22

Changes to Figure 28 ......................................................................  23

Changes to Figure 30 ......................................................................  24

Changes to Low Power, Strain Gage Circuit Section  ..................  25

Changes to Ordering Guide  ...........................................................  27

9/06-Rev. H to Rev. I

Updated Format ................................................................. Universal

Changes to Table 25 ........................................................................  16

Changes to Figure 6 ........................................................................  16

Changes to Figure 10, Figure 12, Figure 14, and Figure 26 .......  17

Changes to Figure 18 ......................................................................  18

Changes to Figure 20 ......................................................................  19

Changes to Figure 23 ......................................................................  20

Changes to Figure 25 ......................................................................  21

Updated Outline Dimensions  ........................................................  25

Changes to Ordering Guide  ...........................................................  26

6/05-Rev. G to Rev. H

Updated Format ................................................................. Universal

Changes to Caption in Figure 7  .....................................................  16

Updated Outline Dimensions  ........................................................  25

Changes to Ordering Guide  ...........................................................  26

7/04-Rev. F to Rev. G

Changes to Ordering Guide  .............................................................  4

3/04-Rev. E to Rev. F

Updated Absolute Maximum Rating  ..............................................  4

Changes to Ordering Guide  ...........................................................  14

Updated Outline Dimensions  ........................................................  24

1/03-Rev. D to Rev. E

Changes to Figure 3 and Figure 4 .................................................  15

Changes to Output Short Circuit Behavior .................................  17

Changes to Figure 20 ......................................................................  17

Changes to Figure 26 ......................................................................  19

Updated Outline Dimensions  ........................................................  23

1/96-Revision 0: Initial Version

## SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS-REF191 @ TA = 25°C

@ VS = 3.3 V , TA = 25°C, unless otherwise noted.

## Table 2.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INITIAL ACCURACY 1 | V O |  |  |  |  |  |
| E Grade |  | I OUT =0mA | 2.046 | 2.048 | 2.050 | V |
| F Grade |  |  | 2.043 |  | 2.053 | V |
| G Grade |  |  | 2.038 |  | 2.058 | V |
| LINE REGULATION 2 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 3.0V≤V S ≤ 15 V, I OUT =0mA |  | 2 | 4 | ppm/V |
| F and G Grades |  |  |  | 4 | 8 | ppm/V |
| LOAD REGULATION 2 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.0V,0mA≤I OUT ≤30mA |  | 4 | 10 | ppm/mA |
| F and G Grades |  |  |  | 6 | 15 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.0 V, I LOAD =2mA |  |  | 0.95 | V |
|  |  | V S = 3.3 V, I LOAD =10mA |  |  | 1.25 | V |
|  |  | V S = 3.6 V, I LOAD =30mA |  |  | 1.55 | V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C |  | 1.2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz | 20 |  |  | µV p-p |

## ELECTRICAL CHARACTERISTICS-REF191 @ -40°C ≤ +85°C

@ VS = 3.3 V , -40°C ≤ TA ≤ +85°C, unless otherwise noted.

## Table 3.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 | 5 | ppm/°C |
| F Grade |  |  |  | 5 | 10 | ppm/°C |
| G Grade 3 |  |  |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 3.0V≤V S ≤ 15 V, I OUT =0mA |  | 5 | 10 | ppm/V |
| F and G Grades |  |  |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.0V,0mA≤I OUT ≤25mA |  | 5 | 15 | ppm/mA |
| F and G Grades |  |  |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.0 V, I LOAD =2mA |  |  | 0.95 | V |
|  |  | V S = 3.3 V, I LOAD =10mA |  |  | 1.25 | V |
|  |  | V S = 3.6 V, I LOAD =25mA |  |  | 1.55 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF191 @ -40°C ≤ TA ≤ + 125°C

@ VS = 3.3 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 4.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 |  | ppm/°C |
| F Grade |  |  |  | 5 |  | ppm/°C |
| G Grade 3 |  |  |  | 10 |  | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 3.0V≤V S ≤ 15 V, I OUT =0mA |  | 10 |  | ppm/V |
| F and G Grades |  |  |  | 20 |  | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.0V,0mA≤I OUT ≤20mA |  | 10 |  | ppm/mA |
| F and G Grades |  |  |  | 20 |  | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.3 V, I LOAD =10mA |  |  | 1.25 | V |
| DROPOUTVOLTAGE |  | V S = 3.6 V, I LOAD =20mA |  |  | 1.55 | V |

## ELECTRICAL CHARACTERISTICS-REF192 @ TA = 25°C

@ VS = 3.3 V , TA = 25°C, unless otherwise noted.

## Table 5.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INITIAL ACCURACY 1 | V O |  |  |  |  |  |
| E Grade |  | I OUT =0mA | 2.498 | 2.500 | 2.502 | V |
| F Grade |  |  | 2.495 |  | 2.505 | V |
| G Grade |  |  | 2.490 |  | 2.510 | V |
| LINE REGULATION 2 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 3.0V≤V S ≤ 15 V, I OUT =0mA |  | 2 | 4 | ppm/V |
| F and G Grades |  |  |  | 4 | 8 | ppm/V |
| LOAD REGULATION 2 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.0V,0mA≤I OUT ≤30mA |  | 4 | 10 | ppm/mA |
| F and G Grades |  |  |  | 6 | 15 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.5 V, I LOAD =10mA |  |  | 1.00 | V |
|  |  | V S = 3.9 V, I LOAD =30mA |  |  | 1.40 | V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C |  | 1.2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz |  | 25 |  | µV p-p |

## ELECTRICAL CHARACTERISTICS-REF192 @ -40°C ≤ TA ≤ +85°C

@ VS = 3.3 V , -40°C ≤ TA ≤ +85°C, unless otherwise noted.

## Table 6.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 | 5 | ppm/°C |
| F Grade |  |  |  | 5 | 10 | ppm/°C |
| G Grade 3 |  |  |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 3.0V≤V S ≤ 15 V, I OUT =0mA |  | 5 | 10 | ppm/V |
| F and G Grades |  |  |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.0V,0mA≤I OUT ≤25mA |  | 5 | 15 | ppm/mA |
| F and G Grades |  |  |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.5 V, I LOAD =10mA |  |  | 1.00 | V |
|  |  | V S = 4.0 V, I LOAD =25mA |  |  | 1.50 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF192 @ -40°C ≤ TA ≤ +125°C

@ VS = 3.3 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 7.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 |  | ppm/°C |
| F Grade |  |  |  | 5 |  | ppm/°C |
| G Grade 3 |  |  |  | 10 |  | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 3.0V≤V S ≤ 15 V, I OUT =0mA |  | 10 |  | ppm/V |
| F and G Grades |  |  |  | 20 |  | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.0V,0mA≤I OUT ≤20mA |  | 10 |  | ppm/mA |
| F and G Grades |  |  |  | 20 |  | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.5 V, I LOAD =10mA |  |  | 1.00 | V |
|  |  | V S = 4.0 V, I LOAD =20mA |  |  | 1.50 | V |

## ELECTRICAL CHARACTERISTICS-REF193 @ TA = 25°C

@ VS = 3.3 V , TA = 25°C, unless otherwise noted.

## Table 8.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INITIAL ACCURACY 1 G Grade | V O | I OUT =0mA | 2.990 | 3.0 | 3.010 | V |
| LINE REGULATION 2 G Grade | ∆V O /∆V IN | 3.3V,≤V S ≤ 15 V, I OUT =0mA |  | 4 | 8 | ppm/V |
| LOAD REGULATION 2 G Grade | ∆V O /∆V LOAD | V S = 5.0V,0mA≤I OUT ≤30mA |  | 6 | 15 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.8 V, I LOAD =10mA V S = 4.0 V, I LOAD =30mA |  |  | 0.80 1.00 | V V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C |  | 1.2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz |  | 30 |  | µV p-p |

## ELECTRICAL CHARACTERISTICS-REF193 @ -40°C ≤ TA ≤ +85°C

@ VS = 3.3 V , TA = -40°C ≤ TA ≤ +85°C, unless otherwise noted.

## Table 9.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 G Grade 3 | TCV O /°C |  |  |  |  |  |
|  |  | I OUT =0mA |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| G Grade |  | 3.3V≤V S ≤ 15 V, I OUT =0mA |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| G Grade |  | V S = 5.0V,0mA≤I OUT ≤25mA |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.8 V, I LOAD =10mA |  |  | 0.80 | V |
|  |  | V S = 4.1 V, I LOAD =30mA |  |  | 1.10 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF193 @ TA ≤ -40°C ≤ +125°C

@ VS = 3.3 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 10.

| Parameter | Symbol | Condition | Typ | Max | Unit |
| - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 G Grade 3 | TCV O /°C |  |  |  |  |
|  |  | I OUT =0mA | 10 |  | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |
| G Grade |  | 3.3V≤V S ≤ 15 V, I OUT =0mA | 20 |  | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |
| G Grade |  | V S = 5.0V,0mA≤I OUT ≤20mA | 10 |  | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 3.8 V, I LOAD =10mA |  | 0.80 | V |
|  |  | V S = 4.1 V, I LOAD =20mA |  | 1.10 | V |

## ELECTRICAL CHARACTERISTICS-REF194 @ TA = 25°C

@ VS = 5.0 V , TA = 25°C, unless otherwise noted.

Table 11.

| Parameter | Symbol | Condition | Typ | Max | Unit |
| - | - | - | - | - | - |
| INITIAL ACCURACY 1 | V O |  |  |  |  |
| E Grade |  | I OUT =0mA | 4.5 | 4.502 | V |
| G Grade |  |  |  | 4.510 | V |
| LINE REGULATION 2 | ∆V O /∆V IN |  |  |  |  |
| E Grade |  | 4.75V≤V S ≤ 15 V, I OUT =0mA | 2 | 4 | ppm/V |
| G Grade |  |  | 4 | 8 | ppm/V |
| LOAD REGULATION 2 | ∆V O /∆V LOAD |  |  |  |  |
| E Grade |  | V S = 5.8V,0mA≤I OUT ≤30mA | 2 | 4 | ppm/mA |
| G Grade |  |  | 4 | 8 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 5.00 V, I LOAD =10mA |  | 0.50 | V |
|  |  | V S = 5.8 V, I LOAD =30mA |  | 1.30 | V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C | 2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz | 45 | µV | p-p |

## ELECTRICAL CHARACTERISTICS-REF194 @ -40°C ≤ TA ≤ +85°C

@ VS = 5.0 V , TA = -40°C ≤ TA ≤ +85°C, unless otherwise noted.

## Table 12.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 | 5 | ppm/°C |
| G Grade 3 |  |  |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 4.75V≤V S ≤ 15 V, I OUT =0mA |  | 5 | 10 | ppm/V |
| G Grade |  |  |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.80V,0mA≤I OUT ≤25mA |  | 5 | 15 | ppm/mA |
| G Grade |  |  |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 5.00 V, I LOAD =10mA |  |  | 0.5 | V |
|  |  | V S = 5.80 V, I LOAD =25mA |  |  | 1.30 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF194 @ -40°C ≤ TA ≤ +125°C

@ VS = 5.0 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 13.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 E Grade | TCV O /°C |  |  |  |  |  |
|  |  | I OUT =0mA |  | 2 |  | ppm/°C |
| G Grade 3 |  |  |  | 10 |  | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 4.75V≤V S ≤ 15 V, I OUT =0mA |  | 5 |  | ppm/V |
| G Grade |  |  |  | 10 |  | ppm/V |
| LOAD REGULATION | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.80V,0mA≤I OUT ≤20mA |  | 5 |  | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 5.10 V, I LOAD =10mA |  | 0.60 |  | V |
|  |  | V S = 5.95 V, I LOAD =20mA |  |  | 1.45 | V |

## ELECTRICAL CHARACTERISTICS-REF195 @ TA = 25°C

@ VS = 5.10 V , TA = 25°C, unless otherwise noted.

Table 14.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INITIAL ACCURACY 1 | V O |  |  |  |  |  |
| E Grade |  | I OUT =0mA | 4.998 | 5.0 | 5.002 | V |
| F Grade |  |  | 4.995 |  | 5.005 | V |
| G Grade |  |  | 4.990 |  | 5.010 | V |
| LINE REGULATION 2 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 5.10V≤V S ≤ 15 V, I OUT =0mA | 2 |  | 4 | ppm/V |
| F and G Grades |  |  | 4 |  | 8 | ppm/V |
| LOAD REGULATION 2 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 6.30V,0mA≤I OUT ≤30mA | 2 |  | 4 | ppm/mA |
| F and G Grades |  |  | 4 |  | 8 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 5.50 V, I LOAD =10mA |  |  | 0.50 | V |
|  |  | V S = 6.30 V, I LOAD =30mA |  |  | 1.30 | V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C |  | 1.2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz |  | 50 |  | µV p-p |

## ELECTRICAL CHARACTERISTICS-REF195 @ -40°C ≤ TA ≤ +85°C

@ VS = 5.15 V , TA = -40°C ≤ TA ≤ +85°C, unless otherwise noted.

Table 15.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 | 5 | ppm/°C |
| F Grade |  |  |  | 5 | 10 | ppm/°C |
| G Grade 3 |  |  |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 5.15V≤V S ≤ 15 V, I OUT =0mA |  | 5 | 10 | ppm/V |
| F and G Grades |  |  |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 6.30V,0mA≤I OUT ≤25mA |  | 5 | 10 | ppm/mA |
| F and G Grades |  |  |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 5.50 V, I LOAD =10mA |  |  | 0.50 | V |
| DROPOUTVOLTAGE |  | V S = 6.30 V, I LOAD =25mA |  |  | 1.30 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF195 @ -40°C ≤ TA ≤ +125°C

@ VS = 5.20 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 16.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 |  | ppm/°C |
| F Grade |  |  |  | 5 |  | ppm/°C |
| G Grade 3 |  |  |  | 10 |  | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 5.20V≤V S ≤ 15 V, I OUT =0mA |  | 5 |  | ppm/V |
| F and G Grades |  |  |  | 10 |  | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 6.45V,0mA≤I OUT ≤20mA |  | 5 |  | ppm/mA |
| F and G Grades |  |  |  | 10 |  | ppm/mA |
| DROPOUTVOLTAGE | V S - V O | V S = 5.60 V, I LOAD =10mA |  |  | 0.60 | V |
|  |  | V S = 6.45 V, I LOAD =20mA |  |  | 1.45 | V |

## ELECTRICAL CHARACTERISTICS-REF196 @ TA = 25°C

@ VS = 3.5 V , TA = 25°C, unless otherwise noted.

## Table 17.

| Parameter | Symbol | Condition | Typ | Max | Unit |
| - | - | - | - | - | - |
| INITIAL ACCURACY 1 G Grade | V O | I OUT =0mA | 3.3 | 3.310 | V |
| LINE REGULATION 2 G Grade | ∆V O /∆V IN | 3.50V≤V S ≤ 15 V, I OUT =0mA | 4 | 8 | ppm/V |
| LOAD REGULATION 2 G Grade | ∆V O /∆V LOAD | V S = 5.0V,0mA≤I OUT ≤30mA | 6 | 15 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 4.1 V, I LOAD =10mA V S = 4.3 V, I LOAD =30mA | 1.00 | 0.80 | V V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C | 1.2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz | 33 |  | µV p-p |

## ELECTRICAL CHARACTERISTICS-REF196 @ -40°C ≤ TA ≤ +85°C

@ VS = 3.5 V , TA = -40°C ≤ TA ≤ +85°C, unless otherwise noted.

## Table 18.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 3 | TCV O /°C |  |  |  |  |  |
| G Grade |  | I OUT =0mA |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| G Grade |  | 3.5V≤V S ≤ 15 V, I OUT =0mA |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| G Grade |  | V S = 5.0V,0mA≤I OUT ≤25mA |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 4.1 V, I LOAD =10mA |  |  | 0.80 | V |
|  |  | V S = 4.3 V, I LOAD =25mA |  |  | 1.00 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF196 @ -40°C ≤ TA ≤ +125°C

@ VS = 3.50 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 19.

| Parameter | Symbol | Condition | Min Typ Max | Unit |
| - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 G Grade 3 | TCV O /°C | I OUT =0mA | 10 | ppm/°C |
| LINE REGULATION 4 G Grade | ∆V O /∆V IN | 3.50V≤V S ≤ 15 V, I OUT =0mA | 20 | ppm/V |
| LOAD REGULATION 4 G Grade | ∆V O /∆V LOAD | V S = 5.0V,0mA≤I OUT ≤20mA | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 4.1 V, I LOAD =10mA V S = 4.4 V, I LOAD =20mA | 0.80 1.10 | V V |

## ELECTRICAL CHARACTERISTICS-REF198 @ TA = 25°C

@ VS = 5.0 V , TA = 25°C, unless otherwise noted.

Table 20.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INITIAL ACCURACY 1 | V O |  |  |  |  |  |
| E Grade |  | I OUT =0mA | 4.094 | 4.096 | 4.098 | V |
| F Grade |  |  | 4.091 |  | 4.101 | V |
| G Grade |  |  | 4.086 |  | 4.106 | V |
| LINE REGULATION 2 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 4.5V≤V S ≤ 15 V, I OUT =0mA | 2 |  | 4 | ppm/V |
| F and G Grades |  |  | 4 |  | 8 | ppm/V |
| LOAD REGULATION 2 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.4V,0mA≤I OUT ≤30mA | 2 |  | 4 | ppm/mA |
| F and G Grades |  |  | 4 |  | 8 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 4.6 V, I LOAD =10mA |  |  | 0.502 | V |
|  |  | V S = 5.4 V, I LOAD =30mA |  |  | 1.30 | V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours @125°C | 1.2 |  |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz | 40 |  |  | µV p-p |

## ELECTRICAL CHARACTERISTICS-REF198 @ -40°C ≤ TA ≤ +85°C

@ VS = 5.0 V , -40°C ≤ TA ≤ +85°C, unless otherwise noted.

Table 21.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 | 5 | ppm/°C |
| F Grade |  |  |  | 5 | 10 | ppm/°C |
| G Grade 3 |  |  |  | 10 | 25 | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 4.5V≤V S ≤ 15 V, I OUT =0mA |  | 5 | 10 | ppm/V |
| F and G Grades |  |  |  | 10 | 20 | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.4V,0mA≤I OUT ≤25mA |  | 5 | 10 | ppm/mA |
| F and G Grades |  |  |  | 10 | 20 | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 4.6 V, I LOAD =10mA |  |  | 0.502 | V |
|  |  | V S = 5.4 V, I LOAD =25mA |  |  | 1.30 | V |
| SLEEP PIN |  |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  |  | V |
| Logic High Input Current | I H |  |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  |  | 45 | µA |
| Sleep Mode |  | No load |  |  | 15 | µA |

## ELECTRICAL CHARACTERISTICS-REF198 @ -40°C ≤ TA ≤ + 125°C

@ VS = 5.0 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

Table 22.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O /°C |  |  |  |  |  |
| E Grade |  | I OUT =0mA |  | 2 |  | ppm/°C |
| F Grade |  |  |  | 5 |  | ppm/°C |
| G Grade 3 |  |  |  | 10 |  | ppm/°C |
| LINE REGULATION 4 | ∆V O /∆V IN |  |  |  |  |  |
| E Grade |  | 4.5V≤V S ≤ 15 V, I OUT =0mA |  | 5 |  | ppm/V |
| F and G Grades |  |  |  | 10 |  | ppm/V |
| LOAD REGULATION 4 | ∆V O /∆V LOAD |  |  |  |  |  |
| E Grade |  | V S = 5.6V,0mA≤I OUT ≤20mA |  | 5 |  | ppm/mA |
| F and G Grades |  |  |  | 10 |  | ppm/mA |
| DROPOUTVOLTAGE | V S -V O | V S = 4.7 V, I LOAD =10mA |  | 0.60 |  | V |
|  |  | V S = 5.6 V, I LOAD =20mA |  |  | 1.50 | V |

## ABSOLUTE MAXIMUM RATINGS

Table 23.

| Parameter | Rating |
| - | - |
| Supply Voltage | -0.3V to +18V |
| Output toGND | -0.3V toV S + 0.3V |
| Output to GNDShort-Circuit Duration | Indefinite |
| Storage Temperature Range PDIP, SOIC Package | -65°C to +150°C |
| Operating Temperature Range REF19x | -40°C to +125°C |
| Junction Temperature Range PDIP, SOIC Package | -65°C to +150°C |
| LeadTemperature (Soldering 60 sec) | 300°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for worst-case conditions; that is, θJA is specified for the device in socket for PDIP and is specified for the device soldered in the circuit board for the SOIC and TSSOP packages.

## Table 24.

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 8-Lead PDIP (N) | 103 | 43 | °C/W |
| 8-Lead SOIC (R) | 158 | 43 | °C/W |
| 8-LeadTSSOP (RU) | 240 | 43 | °C/W |

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. REF195 Output Voltage vs. Temperature

<!-- image -->

Figure 4. REF195 Load Regulator vs. ILOAD

<!-- image -->

Figure 5. REF195 Line Regulator vs. VIN

Figure 6. TCVOUT Distribution

<!-- image -->

Figure 7. Supply Current vs. Temperature

<!-- image -->

00371-008

Figure 8. SLEEP Pin Current vs. Temperature

<!-- image -->

## REF19x Series

<!-- image -->

Figure 9. Ripple Rejection vs. Frequency

<!-- image -->

Figure 10. Ripple Rejection vs. Frequency Measurement Circuit

<!-- image -->

Figure 11. Output Impedance vs. Frequency

<!-- image -->

Figure 12. Load Transient Response

<!-- image -->

Figure 13. Load Transient Response Measurement Circuit

Figure 14. Power-On Response Time

<!-- image -->

Figure 15. Power-On Response Time Measurement Circuit

<!-- image -->

## Data Sheet

Figure 16. SLEEP Response Time

<!-- image -->

Figure 17. SLEEP Response Time Measurement Circuit

<!-- image -->

## REF19x Series

00371-018

Figure 18. Line Transient Response

<!-- image -->

00371-019

Figure 19. Load Current vs. REF195 Dropout Voltage

<!-- image -->

## APPLICATIONS INFORMATION

## OUTPUT SHORT-CIRCUIT BEHAVIOR

The REF19x family of devices is totally protected from damage due to accidental output shorts to GND or to VS. In the event of an accidental short-circuit condition, the reference device shuts down and limits its supply current to 40 mA.

<!-- image -->

## DEVICE POWER DISSIPATION CONSIDERATIONS

The REF19x family of references is capable of delivering load currents to 30 mA with an input voltage that ranges from 3.3 V to 15 V . When these devices are used in applications with large input voltages, exercise care to avoid exceeding the maximum internal power dissipation of these devices. Exceeding the published specifications for maximum power dissipation or junction temperature can result in premature device failure. The following formula should be used to calculate the maximum junction temperature or dissipation of the device:

<!-- formula-not-decoded -->

where TJ and TA are the junction and ambient temperatures, respectively; PD is the device power dissipation; and θ JA is the device package thermal resistance.

## OUTPUT VOLTAGE BYPASSING

For stable operation, low dropout voltage regulators and references generally require a bypass capacitor connected from their VOUT pins to their GND pins. Although the REF19x family of references is capable of stable operation with capacitive loads exceeding 100 µF, a 1 µF capacitor is sufficient to guarantee rated performance. The addition of a 0.1 µF ceramic capacitor in parallel with the bypass capacitor improves load current transient performance. For best line voltage transient performance, it is recommended that the voltage inputs of these devices be bypassed with a 10 µF electrolytic capacitor in parallel with a 0.1 µF ceramic capacitor.

## SLEEP MODE OPERATION

All REF19x devices include a sleep capability that is TTL/CMOSlevel compatible. Internally, a pull-up current source to VS is connected at the SLEEP pin. This permits the SLEEP pin to be driven from an open collector/drain driver. A logic low or a 0 V condition on the SLEEP pin is required to turn off the output stage. During sleep, the output of the references becomes a high impedance state where its potential would then be determined by external circuitry. If the sleep feature is not used, it is recommended that the SLEEP pin be connected to VS (Pin 2).

## BASIC VOLTAGE REFERENCE CONNECTIONS

The circuit in Figure 21 illustrates the basic configuration for the REF19x family of references. Note the 10 µF/0.1 µF bypass network on the input and the 1 µF/0.1 µF bypass network on the output. It is recommended that no connections be made to Pin 1, Pin 5, Pin 7, and Pin 8. If the sleep feature is not required, Pin 3 should be connected to VS.

Figure 21. Basic Voltage Reference Connections

<!-- image -->

## MEMBRANE SWITCH-CONTROLLED POWER SUPPLY

With output load currents in the tens of mA, the REF19x family of references can operate as a low dropout power supply in hand-held instrument applications. In the circuit shown in Figure 22, a membrane on/off switch is used to control the operation of the reference. During an initial power-on condition, the SLEEP pin is held to GND by the 10 kΩ resistor. Recall that this condition (read: three-state) disables the REF19x output. When the membrane on switch is pressed, the SLEEP pin is momentarily pulled to VS, enabling the REF19x output. At this point, current through the 10 kΩ resistor is reduced and the internal current source connected to the SLEEP pin takes control. Pin 3 assumes and remains at the same potential as VS. When the membrane off switch is pressed, the SLEEP pin is momentarily connected to GND, which once again disables the REF19x output.

Figure 22. Membrane Switch Controlled Power Supply

<!-- image -->

Figure 23. Classification Profile (Not to Scale)

<!-- image -->

## CURRENT-BOOSTED REFERENCES WITH CURRENT LIMITING

Whereas the 30 mA rated output current of the REF19x series is higher than is typical of other reference ICs, it can be boosted to higher levels, if desired, with the addition of a simple external PNP transistor, as shown in Figure 25. Full-time current limiting is used to protect the pass transistor against shorts.

<!-- image -->

00371-023

Figure 25. Boosted 3.3 V Referenced with Current Limiting

In this circuit, the power supply current of reference U1 flowing through R1 to R2 develops a base drive for Q1, whose collector provides the bulk of the output current. With a typical gain of 100 in Q1 for 100 mA to 200 mA loads, U1 is never required to furnish more than a few mA, so this factor minimizes temperature-related drift. Short-circuit protection is provided by Q2, which clamps the drive to Q1 at about 300 mA of load current, with values as shown in Figure 25. With this separation of control and power functions, dc stability is optimum, allowing most advantageous use of premium grade REF19x devices for U1. Of course, load

## SOLDER HEAT EFFECT

The mechanical stress and heat effect of soldering a part to a PCB can cause output voltage of a reference to shift in value. The output voltage of REF195 shifts after the part undergoes the extreme heat of a lead-free soldering profile, like the one shown in Figure 23. The materials that make up a semiconductor device and its package have different rates of expansion and contraction. The stress on the dice has changed position, causing shift on the output voltage, after exposed to extreme soldering temperatures. This shift is similar but more severe than thermal hysteresis.

Typical result of soldering temperature effect on REF19x output value shift is shown in Figure 24. It shows the output shift due to soldering and does not include mechanical stress.

<!-- image -->

## REF19x Series

management should still be exercised. A short, heavy, low dc resistance (DCR) conductor should be used from U1 to 6 to the VOUT Sense Point S, where the collector of Q1 connects to the load, Point F .

Because of the current limiting configuration, the dropout voltage circuit is raised about 1.1 V over that of the REF19x devices, due to the VBE of Q1 and the drop across Current Sense Resistor R4. However, overall dropout is typically still low enough to allow operation of a 5 V to 3.3 V regulator/reference using the REF196 for U1 as noted, with a VS as low as 4.5 V and a load current of 150 mA.

The requirement for a heat sink on Q1 depends on the maximum input voltage and short-circuit current. With VS = 5 V and a 300 mA current limit, the worst-case dissipation of Q1 is 1.5 W , less than the TO-220 package 2 W limit. However, if smaller TO-39 or TO-5 package devices, such as the 2N4033, are used, the current limit should be reduced to keep maximum dissipation below the package rating. This is accomplished by simply raising R4.

A tantalum output capacitor is used at C1 for its low equivalent series resistance (ESR), and the higher value is required for stability. Capacitor C2 provides input bypassing and can be an ordinary electrolytic.

Shutdown control of the booster stage is an option, and when used, some cautions are needed. Due to the additional active devices in the VS line to U1, a direct drive to Pin 3 does not work as with an unbuffered REF19x device. To enable shutdown control, the connection from U1 to Q2 is broken at the X, and Diode D1 then allows a CMOS control source, VC, to drive U1 to 3 for on/off operation. Startup from shutdown is not as clean under heavy load as it is in basic REF19x series, and can require several milliseconds under load. Nevertheless, it is still effective and can fully control 150 mA loads. When shutdown control is used, heavy capacitive loads should be minimized.

## NEGATIVE PRECISION REFERENCE WITHOUT PRECISION RESISTORS

In many current-output CMOS DAC applications where the output signal voltage must be the same polarity as the reference voltage, it is often necessary to reconfigure a current-switching DAC into a voltage-switching DAC using a 1.25 V reference, an op amp, and a pair of resistors. Using a current-switching DAC directly requires an additional operational amplifier at the output to reinvert the signal. A negative voltage reference is then desirable because an additional operational amplifier is not required for either reinversion (current-switching mode) or amplification (voltage-switching mode) of the DAC output voltage. In general, any positive voltage reference can be converted into a negative voltage reference using an operational amplifier and a pair of matched resistors in an inverting configuration. The disadvantage to this approach is that the largest single source of error in the circuit is the relative matching of the resistors used.

The circuit illustrated in Figure 26 avoids the need for tightly matched resistors by using an active integrator circuit. In this circuit, the output of the voltage reference provides the input drive for the integrator. To maintain circuit equilibrium, the integrator adjusts its output to establish the proper relationship between the VOUT and GND references. Thus, any desired negative output voltage can be selected by substituting for the appropriate reference IC. The sleep feature is maintained in the circuit with the simple addition of a PNP transistor and a 10 kΩ resistor.

<!-- image -->

Figure 26. Negative Precision Voltage Reference Uses No Precision Resistors One caveat to this approach is that although rail-to-rail output amplifiers work best in the application, these operational amplifiers require a finite amount (mV) of headroom when required to provide any load current; consider this issue when choosing the negative supply for the circuit.

## STACKING REFERENCE ICs FOR ARBITRARY OUTPUTS

Some applications may require two reference voltage sources that are a combined sum of standard outputs. The circuit in Figure 27 shows how this stacked output reference can be implemented. Two reference ICs are used, fed from a common unregulated input, VS. The outputs of the individual ICs are connected in series, as shown in Figure 27, which provide two output voltages, VOUT1 and VOUT2. VOUT1 is the terminal voltage of U1, whereas VOUT2 is the sum of this voltage and the terminal voltage of U2. U1 and U2 are chosen for the two voltages that supply the required outputs (see Table 1). If, for example, both U1 and U2 are REF192s, the two outputs are 2.5 V and 5.0 V .

Figure 27. Stacking Voltage References with the REF19x

<!-- image -->

Although this concept is simple, some cautions are needed. Because the lower reference circuit must sink a small bias current from U2 (50 µA to 100 µA), plus the base current from the series PNP output transistor in U2, either the external load of U1 or R1 must provide a path for this current. If the U1 minimum load is not well defined, Resistor R1 should be used, set to a value that conservatively passes 600 µA of current with the applicable VOUT1 across it. Note that the two U1 and U2 reference circuits are locally treated as macrocells, each having its own bypasses at input and output for best stability. Both U1 and U2 in this circuit can source dc currents up to their full rating. The minimum input voltage, VS, is determined by the sum of the outputs, VOUT2, plus the dropout voltage of U2. A related variation on stacking two 3-terminal references is shown in Figure 28, where U1, a REF192, is stacked with a 2-terminal reference diode, such as the AD589. Like the 3-terminal stacked reference shown in Figure 27, this circuit provides two outputs, VOUT1 and VOUT2, which are the individual terminal voltages of D1 and U1, respectively. Here this is 1.235 V and 2.5 V , which provides a VOUT2 of 3.735 V . When using 2-terminal reference diodes, such as D1, the rated minimum and maximum device currents must be observed, and the maximum load current from VOUT1 can be no greater than the current setup by R1 and VO (U1). When VO (U1) is equal to 2.5 V , R1 provides a 500 µA bias to D1, so the maximum load current available at VOUT1 is 450 µA or less.

Figure 28. Stacking Voltage References with the REF192

<!-- image -->

## PRECISION CURRENT SOURCE

In low power applications, the need often arises for a precision current source that can operate on low supply voltages. As shown in Figure 29, any one of the devices in the REF19x family of references can be configured as a precision current source. The circuit configuration illustrated is a floating current source with a grounded load. The output voltage of the reference is bootstrapped across RSET, which sets the output current into the load. With this configuration, circuit precision is maintained for load currents in the range from the reference's supply current (typically 30 µA) to approximately 30 mA. The low dropout voltage of these devices maximizes the current source's output voltage compliance without excess headroom.

Figure 29. A Low Dropout, Precision Current Source

<!-- image -->

## SWITCHED OUTPUT 5 V/3.3 V REFERENCE

Applications often require digital control of reference voltages, selecting between one stable voltage and a second. With the sleep feature inherent to the REF19x series, switched output reference configurations are easily implemented with little additional hardware.

The circuit in Figure 30 shows the general technique, which takes advantage of the output wire-OR capability of the REF19x device family. When off, a REF19x device is effectively an open circuit at the output node with respect to the power supply. When on, a REF19x device can source current up to its current rating, but sink only a few µA (essentially, just the relatively low current of the internal output scaling divider). Consequently, when two devices are wired together at their common outputs, the output voltage is the same as the output voltage for the on device. The off state device draws a small standby current of 15 µA (maximum), but otherwise does not interfere with operation of the on device, which can operate to its full current rating. Note that the two devices in the circuit conveniently share both input and output capacitors, and with CMOS logic drive, it is power efficient.

OUTPUT TABLE

| U1/U2 | V C * | V OUT (V) |
| - | - | - |
| REF195/ REF196 | HIGH LOW | 5.0 3.3 |
| REF194/ REF195 | HIGH LOW | 4.5 5.0 |

Figure 30. Switched Output Reference

<!-- image -->

## REF19x Series

Using dissimilar REF19x series devices with this configuration allows logic selection between the U1/U2-specified terminal voltages. For example, with U1 (a REF195) and U2 (a REF196), as noted in the table in Figure 30, changing the CMOS-compatible VC logic control voltage from high to low selects between a nominal output of 5.0 V and 3.3 V , and vice versa. Other REF19x family units can also be used for U1/U2, with similar operation in a logic sense, but with outputs as per the individual paired devices (see the table in Figure 30). Of course, the exact output voltage tolerance, drift, and overall quality of the reference voltage is consistent with the grade of individual U1 and U2 devices.

Due to the nature of the wire-OR, one application caveat should be understood about this circuit. Because U1 and U2 can only source current effectively, negative going output voltage changes, which require the sinking of current, necessarily take longer than positive going changes. In practice, this means that the circuit is quite fast when undergoing a transition from 3.3 V to 5 V , but the transition from 5 V to 3.3 V takes longer. Exactly how much longer is a function of the load resistance, RL, seen at the output and the typical 1 µF value of C2. In general, a conservative transition time is approximately several milliseconds for load resistances in the range of 100 Ω to 1 kΩ. Note that for highest accuracy at the new output voltage, several time constants should be allowed (for example, &gt;7.6 time constants for &lt;1/2 LSB error @ 10 bits).

## KELVIN CONNECTIONS

In many portable applications where the PCB cost and area go hand-in-hand, circuit interconnects are very often narrow. These narrow lines can cause large voltage drops if the voltage reference is required to provide load currents to various functions. The interconnections of a circuit can exhibit a typical line resistance of 0.45 mΩ/square (for example, 1 oz. Cu).

In applications where these devices are configured as low dropout voltage regulators, these wiring voltage drops can become a large source of error. To circumvent this problem, force and sense connections can be made to the reference through the use of an operational amplifier, as shown in Figure 31. This method provides a means by which the effects of wiring resistance voltage drops can be eliminated. Load currents flowing through wiring resistance produce an I-R error (ILOAD × RWIRE) at the load. However, the Kelvin connection overcomes the problem by including the wiring resistance within the forcing loop of the op amp. Because the op amp senses the load voltage, op amp loop control forces the output to compensate for the wiring error and to produce the correct voltage at the load. Depending on the reference device chosen, operational amplifiers that can be used in this application are the OP295, OP292, and OP183.

Figure 31. Low Dropout, Kelvin-Connected Voltage Reference

<!-- image -->

## FAIL-SAFE 5 V REFERENCE

Some critical applications require a reference voltage to be maintained at a constant voltage, even with a loss of primary power. The low standby power of the REF19x series and the switched output capability allow a fail-safe reference configuration to be implemented rather easily. This reference maintains a tight output voltage tolerance for either a primary power source (ac line derived) or a standby (battery derived) power source, automatically switching between the two as the power conditions change.

The circuit in Figure 32 illustrates this concept, which borrows from the switched output idea of Figure 30, again using the REF19x device family output wire-OR capability. In this case, because a constant 5 V reference voltage is desired for all conditions, two REF195 devices are used for U1 and U2, with their on/off switching controlled by the presence or absence of the primary dc supply source, VS. VBAT is a 6 V battery backup source that supplies power to the load only when VS fails. For normal (VS present) power conditions, VBAT sees only the 15 µA (maximum) standby current drain of U1 in its off state.

In operation, it is assumed that for all conditions, either U1 or U2 is on, and a 5 V reference output is available. With this voltage constant, a scaled down version is applied to the Comparator IC U3, providing a fixed 0.5 V input to the negative input for all power conditions. The R1 to R2 divider provides a signal to the U3 positive input proportionally to VS, which switches U3 and U1/U2, dependent upon the absolute level of VS. In Figure 32, Op Amp U3 is configured as a comparator with hysteresis, which provides clean, noise-free output switching. This hysteresis is important to eliminate rapid switching at the threshold due to VS ripple. Furthermore, the device chosen is the AD820, a rail-to-rail output device. This device provides high and low output states within a few mV of VS, ground for accurate thresholds, and compatible drive for U2 for all VS conditions. R3 provides positive feedback for circuit hysteresis, changing the threshold at the positive input as a function of the output of U3.

Figure 32. Fail-Safe 5 V Reference

<!-- image -->

For VS levels lower than the lower threshold, the output of U3 is low, thus U2 and Q1 are off and U1 is on. For VS levels higher than the upper threshold, the situation reverses, with U1 off and both U2 and Q1 on. In the interest of battery power conservation, all of the comparison switching circuitry is powered from VS and is arranged so that when VS fails, the default output comes from U1.

For the R1 to R3 values, as shown in Figure 32, lower/upper VS switching thresholds are approximately 5.5 V and 6 V , respectively. These can be changed to suit other VS supplies, as can the REF19x devices used for U1 and U2, over a range of 2.5 V to 5 V of output. U3 can operate down to a VS of 3.3 V , which is generally compatible with all REF19x family devices.

## LOW POWER, STRAIN GAGE CIRCUIT

<!-- image -->

As shown in Figure 33, the REF19x family of references can be used in conjunction with low supply voltage operational amplifiers, such as the OP492 or the OP747, in a self-contained strain gage circuit in which the REF195 is used as the core. Other references can be easily accommodated by changing circuit element values. The references play a dual role, first as the voltage regulator to provide the supply voltage requirements of the strain gage and the operational amplifiers, and second as a precision voltage reference for the current source used to stimulate the bridge. A distinct feature of the circuit is that it can be remotely controlled on or off by digital means via the SLEEP pin.

Figure 33. Low Power, Strain Gage Circuit

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-001

CONTROLLING DIMENSIONSARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN. CORNER LEADS MAY BE CONFIGURED AS WHOLE OR HALF LEADS.

Figure 34. 8-Lead Plastic Dual In-Line Package [PDIP] P-Suffix (N-8)

Dimensions shown in inches and (millimeters)

(RU-8)

<!-- image -->

Dimensions shown in millimeters COMPLIANT TO JEDEC STANDARDS MS-012-AA

<!-- image -->

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 36. 8-Lead Standard Small Outline Package [SOIC\_N] Narrow Body S-Suffix (R-8)

Dimensions shown in millimeters and (inches)

070606-A

## ORDERING GUIDE

## REF19x Series

| Model 1 | Temperature Range | Package Description | Package Option | Ordering Quantity |
| - | - | - | - | - |
| REF191ES | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF191ES-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF191ESZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF191ESZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF191GS | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF191GS-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF191GSZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF191GSZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192ES | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF192ES-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192ES-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF192ESZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF192ESZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192ESZ-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF192FS | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF192FS-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192FS-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF192FSZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF192FSZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192FSZ-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF192GPZ | -40°C to +85°C | 8-Lead PDIP | P-Suffix (N-8) |  |
| REF192GRUZ | -40°C to +85°C | 8-LeadTSSOP | RU-8 |  |
| REF192GRUZ-REEL7 | -40°C to +85°C | 8-LeadTSSOP | RU-8 | 1,000 |
| REF192GS | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF192GS-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192GS-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF192GSZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF192GSZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF192GSZ-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF193GSZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF193GSZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF194ES | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF194ESZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF194ESZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF194GS-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF194GS-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF194GSZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF194GSZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF194GSZ-REEL7 | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 1,000 |
| REF195ES | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF195ES-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF195ESZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF195ESZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF195FS | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF195FS-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF195FSZ | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) |  |
| REF195FSZ-REEL | -40°C to +85°C | 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF195GPZ | -40°C to +85°C | 8-Lead PDIP | P-Suffix (N-8) |  |
| REF195GRU-REEL7 | -40°C to +85°C | 8-LeadTSSOP | RU-8 | 1,000 |
| REF195GRUZ | -40°C to +85°C | 8-LeadTSSOP | RU-8 |  |
| REF195GRUZ-REEL7 | -40°C to +85°C | 8-LeadTSSOP | RU-8 | 1,000 |

## REF19x Series

## Data Sheet

| Model 1 | Temperature Range | Package Description | Package Option | Ordering Quantity |
| - | - | - | - | - |
| REF195GS REF195GS-REEL REF195GS-REEL7 REF195GSZ REF195GSZ-REEL REF195GSZ-REEL7 | -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C | 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N | S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) | 2,500 1,000 2,500 1,000 |
| REF196GRUZ-REEL7 REF196GSZ | -40°C to +85°C -40°C to +85°C | 8-LeadTSSOP 8-Lead 8-Lead | RU-8 S-Suffix (R-8) S-Suffix (R-8) | 1,000 |
| REF196GSZ-REEL REF196GSZ-REEL7 | -40°C to +85°C -40°C to +85°C -40°C to +85°C | SOIC_N SOIC_N 8-Lead SOIC_N | S-Suffix (R-8) | 2,500 |
| REF198ES REF198ES-REEL REF198ESZ REF198ESZ-REEL REF198ESZ-REEL7 REF198FS-REEL REF198FSZ REF198FSZ-REEL | -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C | 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N 8-Lead SOIC_N | S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) | 1,000 2,500 |
| REF198GRUZ REF198GS REF198GS-REEL | -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C -40°C to +85°C | 8-Lead SOIC_N 8-Lead SOIC_N 8-LeadTSSOP 8-LeadTSSOP 8-Lead SOIC_N 8-Lead SOIC_N | S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) S-Suffix (R-8) RU-8 RU-8 S-Suffix (R-8) S-Suffix (R-8) | 2,500 1,000 2,500 |
|  |  |  | S-Suffix (R-8) |  |
|  |  |  |  | 2,500 |
| REF198GSZ REF198GSZ-REEL | -40°C to +85°C -40°C to +85°C | 8-Lead SOIC_N 8-Lead SOIC_N | S-Suffix (R-8) |  |
|  | -40°C to +85°C |  |  |  |
|  |  |  |  | 2,500 |
| REF198GRUZ-REEL7 |  |  |  |  |
|  |  |  |  | 2,500 |
|  |  |  |  | 2,500 |

<!-- image -->