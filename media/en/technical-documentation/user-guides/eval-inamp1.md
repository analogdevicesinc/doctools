<!-- lastmod 2026-01-22 -->
<!-- image -->

## General Description

This user guide describes generic evaluation boards that can  be  used  to  evaluate  several  Analog  Devices,  Inc., instrumentation amplifiers. For information on the performance  of  a  specific  instrumentation  amplifier,  see the data sheet for that instrumentation amplifier.

## EVAL-INAMP-RZ

The EVAL-INAMP-RZ is designed for evaluating instrumentation amplifiers in the legacy pinout. This board can be used to evaluate the AD8421, AD8422, AD8428, AD8429, AD8229, AD8227, AD8226, AD8228, and AD8221 instrumentation amplifiers. In addition to the basic in-amp connection, circuit options enable the user to adjust the offset voltage, apply an output reference, or provide shield drivers with user-supplied components.

## EVAL-INAMP-RMZ

The  EVAL-INAMP-RMZ  board  is  identical  to  the  EVALINAMP-RZ board, except that it features the MSOP pinout. This board can be used to evaluate the AD8422, AD8421, AD8227, AD8226, AD8228, AD8220, AD8222, and AD8236 in MSOP packages.

## EVAL-AD8422ACPZ

The  EVAL-AD8422ACPZ  board  is  similar  to  the  EVALINAMP-RZ  and  EVAL-INAMP-RMZ  boards  in  terms  of schematic functionality. EVAL-AD8422ACPZ, however, is explicitly  designed  for  the  AD8422ACPZ  or  the  LFCSP package  pinout.  Features  like  on-board  supply  and  onboard  reference  circuit  are  also  available  in  the  EVALAD8422ACPZ.

## Instrumentation Amplifiers Evaluation Board User Guide

## Features and Benefits

- Plug-and-play  evaluation  board  using  USB  power source
- Flexible power options -USB or external DC source
- Edge-mounted Banana connectors provisions
- On-board Reference Buffer

## Applicable Boards to this UG

| MODEL NAME | PACKAGE |
| - | - |
| EVAL-INAMP-RZ | 8-SOIC |
| EVAL-INAMP-RMZ | 8-MSOP |
| EVAL-AD8422ACPZ | 8-LFCSP |

Ordering Information appears at end of data sheet.

## EV Kit Photo

## EVAL-INAMP-RZ

<!-- image -->

## EVAL-INAMP-RMZ

<!-- image -->

## EVAL-AD8422ACPZ

<!-- image -->

Table 1. Jumper Connection Guide

| JUMPER | DEFAULT CONNECTION | FEATURE |
| - | - | - |
| P1 | 1-2 | Connects +V S to on-board power P15V |
| P2 | 1-2 | Connects -V S to on-board power N15V |

## Setup and Operation

## EVAL-INAMP-RZ, EVAL-INAMP-RMZ, and EVAL-AD8422ACPZ Circuit Options

## On Board Supply using USB connection

By default, EVAL-INAMP-RZ, EVAL-INAMP-RMZ, and EVALAD8422ACPZ's power supply is connected to the on -board ±15V supply. The microUSB provides a 5V supply for the board, and with the board's power system, the +5V is then boosted to ±16V using ADP5070 (U1) and regulated to ±15V using LT3032. To utilise the on-board supply, ensure jumpers P1 and P2 are positioned to 1 and 2. The board also features a red LED indicator (PWR\_LED) that indicates when the micro-USB power is connected.

## External Power Supply

EVAL-INAMP-RZ, EVAL-INAMP-RMZ, and EVAL-AD8422ACPZ also provide test points for external supply connections: VCC (for positive rail supply) and V EE  (for negative rail supply). After connecting the external supplies to the test points, position jumpers P1 and P2 at positions two and three. Test points V CC  and V EE  can also be converted to a single-supply configuration by connecting V CC  to the positive supply rail and V EE  to GND. To determine the appropriate external voltage level, refer to the part's data she et to avoid operating beyond the limits and damaging the amplifier.

## On Board Reference Amplifier

The  EVAL-INAMP-RZ,  EVAL-INAMP-RMZ,  and  EVAL-AD8422ACPZ  also  feature  an  on-board  reference  amplifier OP1177. By default, the reference path of the instrumentation amplifier is connected to GND. To use the OP1177, solder down a 0 Ω resistor to R11 and remove R10. By default, the output of OP1177 is configured at the midpoint of +V S  and VS to optimize the maximum dynamic range of the instrumentation amplifier.

For EVAL-AD8422ACPZ, the default output of the reference amplifier is configured at +2.5V. To modify this voltage level, the user can adjust the resistor combinations R4 and R5. Please see Table 2 below for suggested resistor combinations.

## Table 2. Sample Resistor Combinations

| OP1177 Output | R4 | R5 |
| - | - | - |
| +2.5V (default) | 5k Ω | 1kΩ |
| +10V | 1kΩ | 2kΩ |
| +7.5V | 1kΩ | 1kΩ |
| +5V | 2kΩ | 1kΩ |

Aside from the additional reference amplifier, users can also utilise an external supply to adjust the reference voltage to meet their specific requirements, using the test point EXT\_REF.

## Gain Adjustment

Traditional  instrumentation  amplifiers  modify  their  gain  using  an  external  resistor.  Using  R3,  users  can  modify  the instrumentation amplifier's gain setting. If  an  external  resistor  is  not  installed,  the  default  gain  of  the  instrumentation amplifier will apply. For the gain resistor values, please refer to the respective data sheet of the instrumentation amplifier.

## EVAL-AD8422ACPZ Quick Start

## Hardware Needed

1.  EVAL-AD8422ACPZ kit
- a) EVAL-AD8422ACPZ board
- b) Micro-USB connector
2.  2-channel waveform generator
3.  DC power supply
4.  Oscilloscope
5.  Grabber-to-grabber connectors

## On-board Supply Using Micro-USB Power

1. Verify if the jumpers are placed in their default positions. Refer to Table 1 for default jumper positions.
2. Using a 2-channel waveform generator, connect channel A to V IN+  and channel B to V IN- .
3. Configure channel A to a +5Vpk, f = 1kHz, and channel B to +5Vpk 180 phase shift.
4. Connect the micro-USB to the board and to a USB-A port. Ensure the USB-A port is connected to a laptop/computer or any DC adaptor that has a rating of 5V. Check if LED\_PWR is ON.
5. Turn on the waveform generator and observe the OUT test point using an oscilloscope.

<!-- image -->

## AD8422 Transfer Function

<!-- formula-not-decoded -->

For a +5Vpk input signal, G = 1, and V REF = 0, AD8422's V OUT will be as follows:

<!-- formula-not-decoded -->

EVAL-AD8422ACPZ is by default configured to a gain of 1. To modify the gain setting, install a gain resistor at R3. To calculate  the  gain  resistor  for  the  AD8422,  use  the  following  formula  for  RG.  For  sample  resistor  values  and  their corresponding gain, refer to Table 3 . For boards EVAL-INAMP-RZ and EVAL-INAMP-RMZ, refer to the respective product data sheet.

## AD8422 Gain Resistor Computation

<!-- formula-not-decoded -->

6.  Turn off the waveform generator, then unplug the micro-USB connector.

## Table 3. Example Gain Resistor Value

| R G | GAIN |
| - | - |
| 19.6kΩ | 2.010 |
| 4.99kΩ | 4.968 |
| 2.21kΩ | 9.959 |
| 1.05kΩ | 19.86 |
| 402Ω | 50.25 |
| 200Ω | 100.0 |
| 100Ω | 199.0 |
| 39.2Ω | 506.1 |
| 20Ω | 991.0 |

## External Power Supply

7. To use an external power supply, position jumpers P1 and P2 to 2 and 3.
8. Connect the positive terminal of a DC power supply to test point V CC  and the negative terminal to test point V EE . Configure the DC power supply to +5V and -5V.
9. Using a 2-channel waveform generator, connect channel A to V IN+  and channel B to V IN- .
10.  Configure channel A to a +2.5Vpk, f = 1kHz and channel B to +2.5Vpk, 180 phase shift.
11.  Turn on the DC power supply.
12.  Turn on the waveform generator and observe the OUT test point using an oscilloscope.

<!-- image -->

## AD8422 Transfer Function

<!-- formula-not-decoded -->

For a +2Vpk input signal, G = 1, and V REF = 0, AD8422's V OUT will be as follows:

<!-- formula-not-decoded -->

13.  Turn off the waveform generator and DC power supply.

## On-board Reference Buffer Amplifier

14.  Ensure default JP positions -P1 and P2 in positions 1 and 2.
15.  To use the on-board reference buffer, uninstall R10 and install a 0 Ω resistor in place of R11.
16.  Using a 2-channel waveform generator, connect channel A to V IN+  and channel B to V IN- .
17.  Configure channel A to a +5Vpk, f = 1kHz and channel B to +5Vpk, 180 phase shift.
18.  Connect the micro-USB to the board and to a USB-A port. Ensure the USB-A port is connected to a laptop/computer or any DC adaptor that has a rating of 5V. Check if LED\_PWR is ON.
19.  Turn on the waveform generator and observe the OUT test point using an oscilloscope.

<!-- image -->

## AD8422 Transfer Function

<!-- formula-not-decoded -->

For a +5Vpk input signal, G = 1, and V REF = 2.5, AD8422's V OUT will be as follows:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

20.  To modify the gain setting, install a gain resistor at R3. For EVAL-AD8422ACPZ, refer to Table 3 . For boards EVALINAMP-RZ and EVAL-INAMP-RMZ, refer to the respective product data sheet.
21.  Turn off the waveform generator, then unplug the micro-USB connector.

## EVAL-INAMP-RZ and EVAL-INAMP-RMZ

For a quick start to EVAL-INAMP-RZ and EVAL-INAMP-RMZ, refer to the EVAL-AD8422ACPZ Quick Start section. Refer to the section below for an overview of the differences in the default settings of the board.

## Table 4. Default Settings (Differences)

|  | EVAL-AD8422ACPZ | EVAL-INAMP-RZ | EVAL-INAMP-RMZ |
| - | - | - | - |
| V IN+ | J1 | J2 | J2 |
| V IN- | J2 | J1 | J1 |
| A1 | AD8422ACPZ | Not installed | Not installed |
| R4 | 5kΩ | 1kΩ | 1kΩ |
| R5 | 1kΩ | 1kΩ | 1kΩ |

## Ordering Information

| MODEL | TYPE |
| - | - |
| EVAL-INAMP-RZ | SOIC package EV Kit |
| EVAL-INAMP-RMZ | MSOP package EV Kit |
| EVAL-AD8422ACPZ | LFCSP package EV Kit |

## Bill of Materials

## EVAL-INAMP-RZ

| PART | QTY | DESCRIPTION |
| - | - | - |
| PCB | 1 | PCB |
| A2 | 1 | OP1177ARMZ PREC SINGLE LNOISE LOW IN BIAS CUR OP AMP |
| C8, C10, C21, C22 | 4 | CAP CER 10µF 50V 10% X5R 1206 LOW ESR |
| C5, C12 | 2 | CAP CER 22µF 25V 20% X7R 1210 |
| C13, C18 | 2 | CAP CER 1µF 25V 10% X7R 0603 AEC-Q200 |
| C14, C15 | 2 | CAP CER 0.01µF 25V 5% C0G 0603 EXTREME LOW ESR |
| C4, C6, C19, C20, C23 | 5 | CAP CER 0.1µF 50V 10% X7R 0603 AEC-Q200 LOW ESR |
| C7, C28 | 2 | CAP CER 1µF 10V 10% X7R 0603 |
| C44, C47 | 2 | CAP CER 10µF 25V 10% X7S 0805 |
| C54 | 1 | CAP CER 1000pF 50V 10% X7R 0402 AEC-Q200 LOW ESR |
| C55 | 1 | CAP CER 4700pF 50V 10% X7R 0402 |
| C9 | 1 | CAP CER 10µF 6.3V 20% X7R 0603 |
| D1, D2 | 2 | DIODE SCHOTTKY BARRIER RECTIFIER |
| E1 | 1 | IND FERRITE BD |
| EXT_REF | 1 | CONN-PCB TEST POINT BLUE |
| GND, V CC , V EE | 3 | CONN-PCB SOLDER TERMINAL TEST POINT TURRET 0.094" MTG. HOLE PCB 0.062' THK |
| GND1, GND2, GND3 | 3 | CONN-PCB TST PNT BLK |
| J1, J2 | 2 | CONN-PCB JACK BNC R/A 50 Ω |
| J3 | 1 | CONN-PCB COAX SMA END LAUNCH |
| L1 | 1 | IND SMT POWER |
| L2 | 1 | IND POWER SHIELDED WIREWOUND 8.2UH 20% 1MHZ 0.849A 0.416 Ω AEC-Q200 |
| L5 | 1 | IND POWER COIL |
| OUT | 1 | CONN-PCB TST PNT WHITE |
| P1, P2 | 2 | CONN-PCB 3POS MALE HDR UNSHROUDED SINGLE ROW, 2MM PITCH, 3MM SOLDER TAIL |
| P3 | 1 | CONN-PCB MICROUSB RECEPTACLE |
| PWR_5V, V IN- | 2 | CONN-PCB TEST POINT BROWN |
| PWR_LED | 1 | LED GREEN SURFACE MOUNT |
| R1, R2, R6, R10, R12, R13, R16, R19 | 8 | RES SMD 0 Ω JUMPER 1/10W 0603 AEC-Q200 |
| R9, R14, R15, R18, R21, R22, R60 | 7 | RES SMD 0Ω JUMPER 1/10W 0603 |
| R23 | 1 | RES SMD 140 Ω 1% 1/10W 0402 AEC-Q200 |
| R4, R5 | 2 | RES SMD 1K Ω 1% 1/10W 0402 AEC-Q200 |
| R41 | 1 | RES SMD 249K Ω 1% 1/16W 0402 |
| R42 | 1 | RES SMD 3.09K Ω 1% 1/10W 0402 AEC-Q200 |
| R52 | 1 | RES SMD 18.2K Ω 1% 1/10W 0402 AEC-Q200 |
| R53 | 1 | RES SMD 64.9K Ω 1% 1/10W 0402 AEC-Q200 |
| R54 | 1 | RES SMD 3.57K Ω 1% 1/10W 0402 AEC-Q200 |
| R55 | 1 | RES SMD 10K Ω 1% 1/10W 0402 AEC-Q200 |
| R58 | 1 | RES SMD 68.1K Ω 1% 1/10W 0402 AEC-Q200 |
| R7, R80 | 2 | RES SMD 30.1KΩ 1% 1/10W 0402 AEC -Q200 |
| R8, R81 | 2 | RES SMD 18.7KΩ 1% 1/10W 0402 AEC -Q200 |
| U1 | 1 | ADP5070ACPZ DC-DC SWITCH REG WITH INDEPENDENT POSITIVE AND NEGATIVE OUTPUTS |
| U2 | 1 | LT3032EDE-15 POS/NEG LOW NOISE LDO REG, 15V OUT |
| V IN+ | 1 | CONN-PCB TEST POINT RED |

## EVAL-INAMP-RMZ

| PART | QTY | DESCRIPTION |
| - | - | - |
| PCB | 1 | PCB |
| A2 | 1 | OP1177ARMZ PREC SINGLE LNOISE LOW IN BIAS CUR OP AMP |
| C8, C10, C21, C22 | 4 | CAP CER 10µF 50V 10% X5R 1206 LOW ESR |
| C5, C12 | 2 | CAP CER 22µF 25V 20% X7R 1210 |
| C13, C18 | 2 | CAP CER 1µF 25V 10% X7R 0603 AEC-Q200 |
| C14, C15 | 2 | CAP CER 0.01µF 25V 5% C0G 0603 EXTREME LOW ESR |
| C4, C6, C19, C20, C23 | 5 | CAP CER 0.1µF 50V 10% X7R 0603 AEC-Q200 LOW ESR |
| C7, C28 | 2 | CAP CER 1µF 10V 10% X7R 0603 |
| C44, C47 | 2 | CAP CER 10µF 25V 10% X7S 0805 |
| C54 | 1 | CAP CER 1000pF 50V 10% X7R 0402 AEC-Q200 LOW ESR |
| C55 | 1 | CAP CER 4700pF 50V 10% X7R 0402 |
| C9 | 1 | CAP CER 10µF 6.3V 20% X7R 0603 |
| D1, D2 | 2 | DIODE SCHOTTKY BARRIER RECTIFIER |
| E1 | 1 | IND FERRITE BD |
| EXT_REF | 1 | CONN-PCB TEST POINT BLUE |
| GND, V CC , V EE | 3 | CONN-PCB SOLDER TERMINAL TEST POINT TURRET 0.094" MTG. HOLE PCB 0.062' THK |
| GND1, GND2, GND3 | 3 | CONN-PCB TST PNT BLK |
| J1, J2 | 2 | CONN-PCB JACK BNC R/A 50 Ω |
| J3 | 1 | CONN-PCB COAX SMA END LAUNCH |
| L1 | 1 | IND SMT POWER |
| L2 | 1 | IND POWER SHIELDED WIREWOUND 8.2µH 20% 1MHZ 0.849A 0.416 Ω AEC-Q200 |
| L5 | 1 | IND POWER COIL |
| OUT | 1 | CONN-PCB TST PNT WHITE |
| P1, P2 | 2 | CONN-PCB 3POS MALE HDR UNSHROUDED SINGLE ROW, 2MM PITCH, 3MM SOLDER TAIL |
| P3 | 1 | CONN-PCB MICROUSB RECEPTACLE |
| PWR_3.6V, V IN- | 2 | CONN-PCB TEST POINT BROWN |
| PWR_LED | 1 | LED GREEN SURFACE MOUNT |
| R1, R2, R6, R10, R12, R13, R16, R19 | 8 | RES SMD 0 Ω JUMPER 1/10W 0603 AEC-Q200 |
| R9, R14, R15, R18, R21, R22, R60 | 7 | RES SMD 0 Ω JUMPER 1/10W 0603 |
| R20 | 1 | RES SMD 140 Ω 1% 1/10W 0402 AEC-Q200 |
| R4 | 1 | RES SMD 1K Ω 1% 1/10W 0603 AEC-Q200 |
| R41 | 1 | RES SMD 249K Ω 1% 1/16W 0402 |
| R42 | 1 | RES SMD 3.09K Ω 1% 1/10W 0402 AEC-Q200 |
| R5 | 1 | RES SMD 1K Ω 1% 1/10W 0402 AEC-Q200 |
| R52 | 1 | RES SMD 18.2K Ω 1% 1/10W 0402 AEC-Q200 |
| R53 | 1 | RES SMD 64.9K Ω 1% 1/10W 0402 AEC-Q200 |
| R54 | 1 | RES SMD 3.57K Ω 1% 1/10W 0402 AEC-Q200 |
| R55 | 1 | RES SMD 10K Ω 1% 1/10W 0402 AEC-Q200 |
| R58 | 1 | RES SMD 68.1K Ω 1% 1/10W 0402 AEC-Q200 |
| R7, R80 | 2 | RES SMD 30.1K Ω 1% 1/10W 0402 AEC-Q200 |
| R8, R81 | 2 | RES SMD 18.7K Ω 1% 1/10W 0402 AEC-Q200 |
| U1 | 1 | ADP5070ACPZ DC-DC SWITCH REG WITH INDEPENDENT POSITIVE AND NEGATIVE OUTPUTS |
| U2 | 1 | LT3032EDE-15 POS/NEG LOW NOISE LDO REG, 15V OUT |

## EVAL-AD8422ACPZ

| PART | QTY | DESCRIPTION |
| - | - | - |
| PCB | 1 | PCB |
| A1 | 1 | AD8422ACPZ HI- PERF LOW POWER RAIL-RAIL PREC INSTRUMENTATION AMP |
| A2 | 1 | OP1177ARMZ PREC SINGLE LNOISE LOW IN BIAS CUR OP AMP |
| C8, C10, C21, C22 | 4 | CAP CER 10µF 50V 10% X5R 1206 LOW ESR |
| C5, C12 | 2 | CAP CER 22µF 25V 20% X7R 1210 |
| C13, C18 | 2 | CAP CER 1µF 25V 10% X7R 0603 AEC-Q200 |
| C14, C15 | 2 | CAP CER 0.01µF 25V 5% C0G 0603 EXTREME LOW ESR |
| C4, C6, C19, C20, C23 | 5 | CAP CER 0.1µF 50V 10% X7R 0603 AEC-Q200 |
| C7, C28 | 2 | CAP CER 1uF 10V 10% X7R 0603 |
| C44, C47 | 2 | CAP CER 10µF 25V 10% X7S 0805 |
| C54 | 1 | CAP CER 1000pF 50V 10% X7R 0402 AEC-Q200 LOW ESR |
| C55 | 1 | CAP CER 4700pF 50V 10% X7R 0402 |
| C9 | 1 | CAP CER 10µF 6.3V 20% X7R 0603 |
| D1, D2 | 2 | DIODE SCHOTTKY BARRIER RECTIFIER |
| E1 | 1 | IND FERRITE BD |
| EXT_REF | 1 | CONN-PCB TEST POINT BLUE |
| GND, V CC , V EE | 3 | CONN-PCB SOLDER TERMINAL TEST POINT TURRET 0.094" MTG. HOLE PCB 0.062' THK |
| GND1, GND2, GND3 | 3 | CONN-PCB TST PNT BLK |
| J1, J2 | 2 | CONN-PCB JACK BNC R/A 50 Ω |
| J3 | 1 | CONN-PCB COAX SMA END LAUNCH |
| L1 | 1 | IND SMT POWER |
| L2 | 1 | IND POWER SHIELDED WIREWOUND 8.2µH 20% 1MHZ 0.849A 0.416 Ω AEC-Q200 |
| L5 | 1 | IND POWER COIL |
| OUT | 1 | CONN-PCB TST PNT WHITE |
| P1, P2 | 2 | CONN-PCB 3POS MALE HDR UNSHROUDED SINGLE ROW, 2MM PITCH, 3MM SOLDER TAIL |
| P3 | 1 | CONN-PCB MICROUSB RECEPTACLE |
| PWR_5V, V IN- | 2 | CONN-PCB TEST POINT BROWN |
| PWR_LED | 1 | LED GREEN SURFACE MOUNT |
| R1, R2, R6, R10, R12, R13, R16, R19 | 8 | RES SMD 0 Ω JUMPER 1/10W 0603 AEC-Q200 |
| R9, R14, R15, R18, R21, R22, R60 | 7 | RES SMD 0 Ω JUMPER 1/10W 0603 |
| R20 | 1 | RES SMD 140 Ω 1% 1/10W 0402 AEC-Q200 |
| R4 | 1 | RES SMD 5K Ω 0.1% 1/10W 0603 |
| R41 | 1 | RES SMD 249K Ω 1% 1/16W 0402 |
| R42 | 1 | RES SMD 3.09K Ω 1% 1/10W 0402 AEC-Q200 |
| R5 | 1 | RES SMD 1K Ω 1% 1/10W 0402 AEC-Q200 |
| R52 | 1 | RES SMD 18.2K Ω 1% 1/10W 0402 AEC-Q200 |
| R53 | 1 | RES SMD 64.9K Ω 1% 1/10W 0402 AEC-Q200 |
| R54 | 1 | RES SMD 3.57K Ω 1% 1/10W 0402 AEC-Q200 |
| R55 | 1 | RES SMD 10K Ω 1% 1/10W 0402 AEC-Q200 |
| R58 | 1 | RES SMD 68.1K Ω 1% 1/10W 0402 AEC-Q200 |
| R7, R80 | 2 | RES SMD 30.1K Ω 1% 1/10W 0402 AEC-Q200 |
| R8, R81 | 2 | RES SMD 18.7K Ω 1% 1/10W 0402 AEC-Q200 |
| U1 | 1 | ADP5070ACPZ DC-DC SWITCH REG WITH INDEPENDENT POSITIVE AND NEGATIVE OUTPUTS |
| U4 | 1 | LT3032EDE-15 POS/NEG LOW NOISE LDO REG, 15VOUT |
| V IN+ | 1 | CONN-PCB TEST POINT RED |

## EV Kit Schematic

## EVAL-INAMP-RZ

<!-- image -->

<!-- image -->

## EVAL-INAMP-RMZ

<!-- image -->

<!-- image -->

## EVAL-AD8422ACPZ

<!-- image -->

<!-- image -->

## EV Kit PCB Layout

## EVAL-INAMP-RZ

EVAL-INAMP-RZ PCB Layout -Layer 1

<!-- image -->

EVAL-INAMP-RZ PCB Layout -Layer 2 GND

EVAL-INAMP-RZ PCB Layout -Layer 3 PWR

<!-- image -->

## EVAL-INAMP-RMZ

EVAL-INAMP-RMZ -Top Silkscreen

<!-- image -->

EVAL-INAMP-RZ PCB Layout -Layer 4

+

f

EVAL-INAMP-RMZ -Bottom Silkscreen

0H2

VHEVD 0E MHV1.2 b022IBTE

+

DEAICE2

<!-- image -->

EVAL-INAMP-RMZ PCB Layout -Layer 1

<!-- image -->

EVAL-INAMP-RMZ PCB Layout -Layer 3 PWR

EVAL-INAMP-RMZ PCB Layout -Layer 2 GND

<!-- image -->

EVAL-INAMP-RMZ PCB Layout -Layer 4

<!-- image -->

## EVAL-AD8422ACPZ

EVAL-AD8422ACPZ -Top Silkscreen

<!-- image -->

EVAL-AD8422ACPZ PCB Layout -Layer 1

2Hog

EVAL-AD8422ACPZ -Bottom Silkscreen

寸

O :0:

?

000.000.

EVAL-AD8422ACPZ PCB Layout -Layer 2 GND

+

2ECONDVBA 2IDE

HEVD 0E MHVL.2 b022IBTE:

+

DEAICE?

寸

to

EVAL-AD8422ACPZ PCB Layout -Layer 3 PWR

<!-- image -->

EVAL-AD8422ACPZ PCB Layout -Layer 4

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/25 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY RESULT FROM ITS USE. SPECIFICATIONS ARE SUBJECT TO CHANGE WITHOUT NOTICE. NO LICENSE, EITHER EXPRESSED OR IMPLIED, IS  GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING  TO  ANY  COMBINATION,  MACHINE,  OR  PROCESS,  IN  WHICH ADI  PRODUCTS  OR  SERVICES  ARE  USED.  TRADEMARKS  AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.