<!-- lastmod 2024-03-10 -->
<!-- image -->

## EVAL-ADM1278EBZ User Guide UG-601

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## ADM1278 Evaluation Board User Guide

## GENERAL DESCRIPTION

The EVAL-ADM1278EBZ is a compact, full featured evaluation board for the ADM1278. The board layout provides a clear visual of all the peripheral components and the hot swap power path. The layout also maximizes the ability of the board to dissipate heat for some of the key components on the power path, allowing the evaluation of very high current hot swap setups.

Four sense-resistor slots and six multipackage FET slots provide great flexibility and allow a wide range of application setups.

Multiple test points allow easy access to all critical points/pins. Seven LEDs provide direct visual indication on variations in the board status, such as supply input, output, IC power-good output, fault output, current sense output, and general-purpose outputs (GPO). An AD7291 8-channel, I 2 C, 12-bit, successive approximation analog-to-digital converter (SAR ADC) allows users to measure voltages such as CSOUT and other pin voltages, as well as to read ambient board temperature through an I 2 C bus in real time.

The kit supports I 2 C communication, allowing users to communicate with the ADM1278. The evaluation kit also supports cascade setup so multiple evaluation boards can be connected together and share the same I 2 C bus.

The boards are fully compatible with the ADM1278 evaluation software tool, which can be downloaded from the ADM1278 product page.

Users need a USB-SDP-CABLEZ USB-to-I 2 C dongle to use the evaluation software tools.

The standard evaluation kit is prepopulated and tested with a 12 V, 73 A hot swap design capable of working with a 3 mF output capacitor.

Complete specifications for the ADM1278 are available in the ADM1278 data sheet, available from Analog Devices, which should be consulted in conjunction with this user guide when using the evaluation board.

## FEATURES

Fully functional support evaluation kit for the ADM1278 Populated and tested with 12 V, 73 A, 3 mF design Special N-MOSFET footprint suits different packages Supports up to 4 sense resistors in parallel Supports up to 6 FETs in parallel LED indicated status outputs Wide input voltage range of up to 20 V FET temperature measurement capability Supports cascade setup for multiple boards Toggle and push-button switch for easy input control PMBus communication supported

## PACKAGE CONTENTS

[EVAL-ADM1278EBZ evaluation board](http://www.analog.com/ADM1278?doc=EVAL-ADM1278EBZ_UG-601.pdf)

## ADDITIONAL HARDWARE NEEDED

Serial I/O interface USB-SDP-CABLEZ (not included in the evaluation kit and should be ordered separately) Only one dongle is required in multiple board cascade setup

## SOFTWARE NEEDED

Analog Devices, Inc., hot swap and power monitoring evaluation software

## EVALUATION BOARD CONNECTION DIAGRAM

<!-- image -->

## UG-601

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Package Contents.............................................................................. 1 |
| Additional Hardware Needed......................................................... 1 |
| Software Needed............................................................................... 1 |
| Evaluation Board Connection Diagram........................................ 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Quick Start Guide............................................................................. 3 |
| Evaluation Board Description......................................................... 4 |

## REVISION HISTORY

## 12/14-Rev. 0 to Rev. A

Changes to Quick Start Guide Section .......................................... 3

Change to Evaluation Board Description Section........................ 4

Changes to Table 1  ............................................................................ 5

Changes to Figure 13  ........................................................................ 9

Changes to Figure 14  ...................................................................... 10

Changes to Table 6  .......................................................................... 14

## 7/14-Revision 0: Initial Version

Board Specifications......................................................................5

Evaluation Board Hardware  .............................................................6

Switch, Jumper, and LED Functions  ...........................................6

Test Plots  .............................................................................................7

Evaluation Board Schematics and Artwork ...................................9

Ordering Information  .................................................................... 14

Bill of Materials  ........................................................................... 14

Related Links  ............................................................................... 18

## QUICK START GUIDE

To set up and start using the evaluation board, take the following steps:

1. Download the hot swap and power monitor software from www.analog.com/hotswaptools (see the UG-353 user guide for more information).
2. Connect the evaluation board (EVAL-ADM1278EBZ) to a PC through the 10-way connector and USB-SDP-CABLEZ.
3. Connect the power supply to the evaluation board (EVALADM1278EBZ) using thick wires suitable for the current levels to be observed.
4. To confirm that the boards are configured correctly, set the output of the power supply to 12 V with less than 1 A current limit and with no load capacitance. If the boards are configured correctly, the green LED, labeled PWRGD on the EVAL-ADM1278EBZ, should illuminate.
5. Push the ENABLE switch to the off position or press the push-button on the EVAL-ADM1278EBZ. The green LED, labeled PWRGD, should turn off and then turn back on again when re-enabled.
6. If a fault event occurs (for example, a short circuit during operation), the red LED, labeled FAULT, illuminates. This fault can be cleared by toggling the ENABLE pin after the fault condition has been removed.
7. Disable the hot swap using the Hot Swap Control section of the Basic Operation tab of the GUI. Disabling the hot swap turns off the green LED (PWRGD) on the evaluation board.
8. Manually program the sense resistor value, if required, using the options in the GUI.
9. Check that the voltage and current measurements are as expected (for example, VIN = 12 V) in the Power Monitor tab of the software GUI.

## EVALUATION BOARD DESCRIPTION

The EVAL-ADM1278EBZ is designed to demonstrate several features of the ADM1278. A simplified drawing of the evaluation board is shown in Figure 2.

The EVAL-ADM1278EBZ is connected to a PC using a USBSDP-CABLEZ dongle for I 2 C communication.

The EVAL-ADM1278EBZ is shown in Figure 1. To minimize inductance, use thick wires between the power supply and the EVAL-ADM1278EBZ board connector. The PWRGD, VIN, and VOUT LEDs illuminate green after the board is powered.

The board is intended to be plugged into a system where load capacitance already exists. Two through-hole vias are provided to allow the placement of a load capacitor on the board when testing the board outside of a real system. All testing performed on the board was done with a 3 mF load capacitor.

The EVAL-ADM1278EBZ uses a 10 nF CTIMER1 capacitor to maintain a 1 ms FET safe operating area (SOA). The undervoltage and overvoltage thresholds were set using resistor dividers. A resistor divider was also used on the ISET pin to set the current limit to approximately 73 A. The constant power level was set to 180 W to allow the board to power up while maintaining the FET SOA at all times. These values can all be fine-tuned further if necessary.

Figure 2. Basic Block Diagram

<!-- image -->

11757-002

The EVAL-ADM1278EBZ has the capability to mimic power throttling by allowing the user to set a programmable threshold on CSOUT. There is a resistor divider on the board to set the CSOUT within the input threshold range of the ADC, and another resistor divider is used to set it within the input threshold range of the comparator. When the CSOUT voltage exceeds the comparator threshold programmed by the AD5622 digital-toanalog converter (DAC) (via the evaluation software), an alert signal is asserted. The yellow LED (D2) illuminates to mimic this alert signal. The fast response time of the CSOUT pin to a load step (typically 10 µs) makes it suitable for fast alerts to overcurrent events. For example, it can be used to drive the fast PROCHOT pin of an Intel® processor for power throttling.

<!-- image -->

For the best current sensing accuracy with the footprint shown in Figure 5, chip resistors without a nickel barrier layer (usually green in color) are recommended. The data in this user guide may not be applicable to all resistors, and results may vary depending on resistor composition and size. Alternative resistors should be tested independently. It is the responsibility of the user to ensure the layout dimensions and structure of the footprint comply with individual SMT manufacturing requirements. Analog Devices does not accept responsibility for any issues that may arise as a result of using this footprint.

## BOARD SPECIFICATIONS

Table 1.

| Parameter | TypicalValue | Unit |
| - | - | - |
| Load Capacitance | 3000 | µF |
| Circuit Breaker Current | 69.5 | A |
| Regulation Current | 73 | A |
| Start-Up Current Limit | 8.0 | A |
| Constant Power Foldback | 180 | W |
| Ambient Temperature | 60 | °C |
| UV Falling Threshold | 9.26 | V |
| UV Rising Threshold | 9.81 | V |
| OV Rising Threshold | 16.4 | V |
| PWRGD Falling Threshold | 10.3 | V |
| TIMER Regulation | 167 | µs |

Figure 4. Multipackage N-MOSFET Footprint

<!-- image -->

Figure 5. Recommended Sense Resistor Footprint

<!-- image -->

## EVALUATION BOARD HARDWARE

## SWITCH, JUMPER, AND LED FUNCTIONS

## Table 2. Connector Functions

| Connector | Description |
| - | - |
| VIN1, VIN2, VIN3 | Hot swap line voltage input, which also powers the board. Input voltage is 4.5V to 20V. For low voltage operations, provide auxiliary power input through Connector VCC. |
| VOUT1,VOUT2,VOUT3 | Hot swap line voltage output. |
| GND | Board commonground. |
| SK1 | 10-way connector for USB-SDP-CABLEZ. |
| SK2 | Bottom cascade connector; connect with the Micro-MaTch ribbon cable to link with another EVAL-ADM1278EBZboard. |
| SK4 | Top cascade connector; connect with the Micro-MaTch ribbon cable to link with another EVAL-ADM1278EBZboard. |

## Table 3. Switch Functions

| Switch | Description |
| - | - |
| S1 | Toggle switch for the ENABLE pin. |
| S2 | Push-button switch for the ENABLE pin. |

## Table 4. LED Functions

| LED | Description |
| - | - |
| D2 | CSOUT comparator output, active high; yellow |
| D3 | FAULT, active low; red |
| D4 | GPO1, active high; blue |
| D5 | GPO2, active high; blue |
| D6 | Power good, active high; green |
| D7 | Board input power; green |
| D8 | Board output power; green |

## Table 5. On-Board ICs

| IC | Description |
| - | - |
| U1 | ADM1278, main IC |
| U2 | ADP1720ARMZ-3.3, 4V to 28V input, 3.3 V, 50 mAoutput LDO; powering EEPROM |
| U3 | 64 Kb I 2 C EEPROM |
| U4 | AD7291, ±1°C accurate, 8-channel, I 2 C, 12-bit SAR ADC with temperature sensor |
| U6 | ADCMP370AKSZ, general-purpose comparator with open-drain output |
| U7 | AD5622YKSZ, 2.7V to 5.5 V, 12-bit nano DAC® with I 2 C-compatible interface |
| U5 | ADR435ARMZ, ultralow noise XFET® 5V output |

## TEST PLOTS

<!-- image -->

11757-005

Figure 6. Power Up with 3 mF Load Capacitor and No DC Load

11757-019

<!-- image -->

Figure 7. Power Up into 0.6 Ω DC Load (Start-Up Current Circuit Break Limit = 6.5 A)

Figure 8. Overcurrent Shutdown

<!-- image -->

Figure 9. Output Short Circuit

<!-- image -->

11757-007

11757-008

<!-- image -->

Figure 10. Output Short Circuit (Zoom-In)

Figure 11. Power Up into Short

<!-- image -->

Figure 12. Power Up into 0.6 Ω DC Load with Start-Up Current Limit Disabled

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

Rev. A | Page 9 of 18

Figure 14. Evaluation Board Schematic 2

<!-- image -->

11757-013

Figure 15. Top Layer 1

<!-- image -->

11757-014

Figure 16. Inner Layer 2

<!-- image -->

11757-015

Figure 17. Inner Layer 3

<!-- image -->

11757-016

Figure 18. Bottom Layer

<!-- image -->

11757-017

Figure 19. Assembly Top

<!-- image -->

11757-018

Figure 20. Assembly Bottom

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 6.

| Reference Designator | Description | Manufacturer/Part Number |
| - | - | - |
| 3V3 | Test point | Do not insert |
| 5V | Test point | Do not insert |
| AGND | Test point | FEC 8731128 |
| AGND1 | Test point | Do not insert |
| AGND2 | Test point | FEC 8731128 |
| C1 | Unpopulated capacitor (0603) | Do not insert |
| C2 | Unpopulated capacitor (0603) | Do not insert |
| C3 | Capacitor, 22 nF, 50V, X7R, 0603 | FEC 3019755 |
| C4 | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| C5 | Capacitor, 1 µF, 25V, X7R, 0805 | FEC 1637035 |
| C6 | Capacitor, 1 µF, 25V, X7R, 0805 | FEC 1637035 |
| C7 | Capacitor, 1 µF, 25V, X5R, 0603 | FEC 1288256 |
| C8 | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| C9 | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| C10 | Capacitor, 1 µF, 25V, X5R, 0603 | FEC 1288256 |
| C11 | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| C12 | Unpopulated capacitor (0603) | Do not insert |
| C14 | Capacitor, 1 µF, 25V, X5R, 0603 | FEC 1288256 |
| C18 | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| CDCAP | Capacitor, 1 µF, 25V, X5R, 0603 | FEC 1288256 |
| CISET | Capacitor, 10 nF, 50V, X7R, 0603 | FEC 1414609 |
| CLOAD | Load capacitor | Do not insert |
| COV | Capacitor, 10 nF, 50V, X7R, 0603 | FEC 1414609 |
| CPSET | Capacitor, 10 nF, 50V, X7R, 0603 | FEC 1414609 |
| CSOUT | Red test point | Do not insert |
| CTEMP | Capacitor, ceramic, 10 pF, 50V, C0G/NP0, 0603 | FEC 1414601 |
| CTIMER1 | Capacitor, 10 nF, 50V, X7R, 0603 | FEC 722236 |
| CTIMER2 | Unpopulated capacitor (0603) | Do not insert |
| CUV | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| CVCAP | Capacitor, 1 µF, 25V, X7R, 0805 | FEC 1637035 |
| CVCC | Capacitor, 1 µF, 25V, X7R, 0805 | FEC 1637035 |
| CVDD1 | Capacitor, 10 µF, 6.3 V, X7R, 0805 | FEC 2112846 |
| CVDD2 | Capacitor, 100 nF, 50V, X7R, 0603 | FEC 1288255 |
| CVDRIVE | Capacitor, 10 µF, 6.3 V, X7R, 0805 | FEC 2112846 |
| CVREF | Capacitor, 10 µF, 6.3 V, X7R, 0805 | FEC 2112846 |
| D1 | TVS, 13V, SMC diode, SMCJ13A | FEC 1467622 |
| D2 | LED, SMD, yellow, 0805 | FEC 1318247 |
| D3 | LED, SMD, red, 0805 | FEC 1318244 |
| D4 | LED, SMD, blue, 0805 | FEC 8529876 |
| D5 | LED, SMD, blue, 0805 | FEC 8529876 |
| D6 | LED, SMD, green, 0805 | FEC 1318243 |
| D7 | LED, SMD, green, 0805 | FEC 1318243 |
| D8 | LED, SMD, green, 0805 | FEC 1318243 |
| D9 | Zener diode, 2.7 V, 0.5 W, SOD-123 BZT52C5V1-V-GS08 | FEC 1902432 |
| ENABLE | Test point | Do not insert |
| GATE | Test point | Do not insert |
| GND | Terminal, screw, vertical | Digi-Key 7691K-ND |
| GND2 | Test point | FEC 8731128 |

| Reference Designator | Description | Manufacturer/Part Number |
| - | - | - |
| GND3 | Test point | FEC 8731128 |
| GND4 | Test point | FEC 8731128 |
| GPO1 | Test point | Do not insert |
| GPO2 | Test point | Do not insert |
| HS+ | Test point | Do not insert |
| HS- | Test point | Do not insert |
| ISET | Test point | Do not insert |
| ISTART | Test point | Do not insert |
| MCLK | Test point | Do not insert |
| MDAT | Test point | Do not insert |
| MO+ | Test point | Do not insert |
| MO- | Test point | Do not insert |
| OV | Test point | Do not insert |
| PSET | Test point | Do not insert |
| PWRGD | Red test point | Do not insert |
| Q1 | MOSFET, N-Ch, 25V, 100 A, LFPAK PSMN0R9-25YLC SOT669-CUSTOM | Digi-Key 568-6720-1-ND |
| Q2 | MOSFET, N-Ch, 25V, 100 A, LFPAK PSMN0R9-25YLC SOT669-CUSTOM | Digi-Key 568-6720-1-ND |
| Q3 | MOSFET, N-Ch, 25V, 100 A, LFPAK PSMN0R9-25YLC SOT669-CUSTOM | Do not insert |
| Q4 | MOSFET, N-Ch, 25V, 100 A, LFPAK PSMN0R9-25YLC SOT669-CUSTOM | Digi-Key 568-6720-1-ND |
| Q5 | MOSFET, N-Ch, 25V, 100 A, LFPAK PSMN0R9-25YLC SOT669-CUSTOM | Do not insert |
| Q6 | MOSFET, N-Ch, 25V, 100 A, LFPAK PSMN0R9-25YLC SOT669-CUSTOM | Do not insert |
| Q7 | MOSFET, N-Ch, 60V, 0.115 A, SOT23 2N7002-7-F | FEC 1713823 |
| Q8 | MOSFET, N-Ch, 60V, 0.115 A, SOT23 2N7002-7-F | FEC 1713823 |
| Q9 | MOSFET, N-Ch, 60V, 0.115 A, SOT23 2N7002-7-F | FEC 1713823 |
| Q10 | MOSFET, N-Ch, 60V, 0.115 A, SOT-23 2N7002-7-F | FEC 1713823 |
| Q11 | MOSFET, N-Ch, 60V, 0.115 A, SOT-23 2N7002-7-F | FEC 1713823 |
| Q12 | MOSFET, N-Ch, 60V, 0.115 A, SOT-23 2N7002-7-F | FEC 1713823 |
| QT1 | NPN transistor, SOT-23 MMBT3904 | FEC 1757935 |
| QT2 | NPN transistor, SOT-23 MMBT3904 | FEC 1757935 |
| QT3 | NPN transistor, SOT-23 MMBT3904 | FEC 1757935 |
| QT4 | NPN transistor, SOT-23 MMBT3904 | FEC 1757935 |
| QT5 | NPN transistor, SOT-23 MMBT3904 | FEC 1757935 |
| QT6 | PNP transistor, (SOT-23) MMBT3904 | FEC 9846832 |
| R1 | Resistor, 0603, 0.25 W, 10Ω | FEC 1738878 |
| R1A | Resistor, 0603, 0.1 W, 10Ω | FEC 1469751 |
| R1C | Unpopulated resistor (0603) | Do not insert |
| R1D | Unpopulated resistor (0603) | Do not insert |
| R2 | Resistor, 0603, 0.1W,0Ω |  |
|  |  | FEC 1469739 |
| R2B | Resistor, 0603, 0.1 W, 10Ω | FEC 1469751 |
| R2C | Unpopulated resistor (0603) | Do not insert |
| R2D | Unpopulated resistor (0603) | Do not insert |
| R3 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
|  | Resistor, 0603, 0.1 W, 10Ω | FEC 1469751 |
| R3A R3B | Resistor, 0603, 0.1 W, 10Ω | FEC 1469751 |
| R3C | Unpopulated resistor (0603) | Do not insert |
| R3D | Unpopulated resistor (0603) | Do not insert |
| R3V3B R3V3T | Resistor, 0603, 0.1 W, 150 kΩ kΩ | FEC 2122639 |
|  | Resistor, 0603, 0.1 W, 100 | FEC 1469649 |
| R4 R4A | Unpopulated resistor (0603) Resistor, 0603, 0.1 W, 10Ω | Do not insert FEC 1469751 |
| R4B | Resistor, 0603, 0.1 W, 10Ω | FEC 1469751 |

| Reference Designator | Description | Manufacturer/Part Number |
| - | - | - |
| R4C | Unpopulated resistor (0603) | Do not insert |
| R4D | Unpopulated resistor (0603) | Do not insert |
| R5 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R5VB | Resistor, 0603, 0.1 W, 66.5 kΩ | FEC 2122597 |
| R5VT | Resistor, 0603, 0.1 W, 100 kΩ | FEC 1469649 |
| R6 | Unpopulated resistor (0603) | Do not insert |
| R7 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R8 | Resistor, 0603, 0.25 W, 10Ω | FEC 1738878 |
| R9 | Resistor, 0603, 0.25 W, 10Ω | FEC 1738878 |
| R10 | Resistor, 0603, 0.25 W, 10Ω | FEC 1738878 |
| R11 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R12 | Resistor, 0603, 0.1 W, 1 kΩ | FEC 1469740 |
| R13 | Resistor, 0603, 0.1 W, 100 kΩ | FEC 1469649 |
| R14 | Resistor, 0603, 0.1 W, 100 kΩ | FEC 1469649 |
| R15 | Unpopulated resistor (0603) | Do not insert |
| R16 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R17 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R18 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| R19 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R20 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| R21 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R22 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| R23 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R24 | Resistor, 0603, 0.1 W, 100 kΩ | FEC 1469649 |
| R25 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| R26 | Resistor, 0603, 0.25 W, 10Ω | FEC 1738878 |
| R27 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R28 | Resistor, 0603, 0.1 W, 1 kΩ | FEC 1469740 |
| R29 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R30 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R31 | Resistor, 0603, 0.25 W, 10Ω | FEC 1738878 |
| R32 | Unpopulated resistor (0603) | Do not insert |
| R33 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R34 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R35 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R36 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R37 | Unpopulated resistor (0603) | Do not insert |
| R38 | Unpopulated resistor (0603) | Do not insert |
| R39 | Unpopulated resistor (0603) | Do not insert |
| R40 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R41 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R42 | Resistor, 0603, 0.1W,0Ω | Do not insert |
| R43 | Resistor, 0603, 0.1W,0Ω | Do not insert |
| R44 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| R45 | Unpopulated resistor (0603) | Do not insert |
| R46 | Resistor, 0805, 0.33 W, 1 kΩ | FEC 1738959 |
| R47 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R48 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| R49 | Unpopulated resistor (0603) | Do not insert |
| R50 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| R51 R52 | Resistor, 0603, 0.1 W, 100 kΩ Resistor, 0603, 0.1W,0Ω | FEC 1469649 FEC 1469739 |
| R53 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |

| Reference Designator | Description | Manufacturer/Part Number |
| - | - | - |
| R54 | Unpopulated resistor (0603) | Do not insert |
| R55 | Unpopulated resistor (0603) | Do not insert |
| R56 | Unpopulated resistor (0603) | Do not insert |
| R57 | Unpopulated resistor (0603) | Do not insert |
| R58 | Unpopulated resistor (0603) | Do not insert |
| RCSOUT1 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| RCSOUT2 | Resistor, 0603, 0.1 W, 13 kΩ | FEC 1652839 |
| RCSOUT3 | Resistor, 0603, 0.25 W, 10 kΩ | FEC 1738918 |
| RCSOUT4 | Resistor, 0603, 0.1 W, 3.92 kΩ | FEC 2138394 |
| RGATE | Resistor, 0805, 0.125W,0Ω | FEC 1469846 |
| RISET1 | Resistor, 0603, 0.063 W, 100 kΩ | FEC 9330402 |
| RISET2 | Resistor, 0603, 0.1 W, 51.1 kΩ | FEC 2059473 |
| RISTART1 | Resistor, 0603, 0.063 W, 100 kΩ | FEC 9330402 |
| RISTART2 | Resistor, 0603, 0.1 W, 5.62 kΩ | FEC 2138405 |
| ROUV | Unpopulated resistor (0603) | Do not insert |
| ROV1 | Resistor, 0603, 0.1 W, 51.1 kΩ | FEC 2059473 |
| ROV2 | Resistor, 0603, 0.1 W, 3.32 kΩ | FEC 2059362 |
| RPSET1 | Resistor, 0603, 0.063 W, 100 kΩ | FEC 9330402 |
| RPSET2 | Resistor, 0603, 0.1 W, 11.5 kΩ | FEC 1469753 |
| RPWGIN1 | Resistor, 0603, 0.1 W, 51.1 kΩ | FEC 2059473 |
| RPWGIN2 | Resistor, 0603, 0.1 W, 5.49 kΩ | FEC 2138404 |
| RSENSE1 | Sense resistor (2512 case size) | FEC 1292504 |
| RSENSE2 | Sense resistor (2512 case size) | FEC 1292504 |
| RSENSE3 | Sense resistor (2512 case size) | Do not insert |
| RSENSE4A | Sense resistor (2512 case size) | Do not insert |
| RSENSE4B | Sense resistor (2512 case size) | Do not insert |
| RUV2 | Resistor, 0603, 0.1 W, 6.19 kΩ | FEC 2059387 |
|  | Resistor, 0603, 10Ω |  |
| RVCC |  | FEC 1738878 |
| RVIN1 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| RVIN3 | Resistor, 0603, 0.1W,0Ω | FEC 1469739 |
| RVOUT1 RVOUT2 | Resistor, 0603, 0.1 W, 1 kΩ Unpopulated resistor (0603) | FEC 1469740 Do not insert |
| S1 | SPDT slide switch | FEC 1123875 |
| S2 | Push button, 2.8 mm×3.8mm,vertical push | 1605470 |
| SK1 | 10-way Micro-MaTch | FEC FEC 148600 |
| SK2 | 8-way Micro-MaTch | FEC 148593 |
| SK3 | Header, right angle, 1 row, 3-way, SIP-3P , 2.54mm | Do not insert |
| SK4 | 8-way, female, PTH socket, Micro-MaTch | FEC 148593 |
| TEMP | Test point | Do not insert |
| TIMER | Test point | Do not insert |
| U1 U2 | ADM1278 hot swap controller and digital power and energy monitor 50 mA, high voltage, micropower linear regulator, 3.3V | ADM1278-2ACPZ ADP1720ARMZ-3.3-R7 |
| U3 | IC, EEPROM, serial 64KB, SMD, MSOP8 | FEC 1331335 |
| U4 | 8-channel, I 2 C, 12-bit SAR ADC with temperature sensor | AD7291BCPZ |
| U5 | Ultralow noise XFET voltage references | ADR435ARMZ |
| U6 U7 | Comparator 12-bit DAC | ADCMP370AKSZ-REEL AD5622YKSZ-2500RL7 |
|  |  | insert |
| UV | Test point | Do not |
| VBUS VCAP | Test point Test point | Do not insert Do not insert |
| VCC | Test point | Do not insert |

| Reference Designator | Description | Manufacturer/Part Number |
| - | - | - |
| VIN1 | Terminal, screw, vertical | Digi-Key 7691K-ND |
| VIN2 | Terminal, screw, vertical | Digi-Key 7691K-ND |
| VIN3 | Terminal, screw, vertical | Digi-Key 7691K-ND |
| VOUT1 | Terminal, screw, vertical | Digi-Key 7691K-ND |
| VOUT2 | Terminal, screw, vertical | Digi-Key 7691K-ND |
| VOUT3 | Terminal, screw, vertical | Digi-Key 7691K-ND |
| FAULT | Test point | Do not insert |
| SPISS | Test point | Do not insert |

## RELATED LINKS

| Resource | Description |
| - | - |
| AD5622 | Product page, 2.7V to 5.5 V, 12-bit nano DAC® with I 2 C-compatible interface |
| AD7291 | Product page, ±1°C accurate, 8-channel, I 2 C, 12-bit SAR ADC with temperature sensor |
| ADCMP370 | Product page, general-purpose comparator with open-drain output |
| ADM1278 | Product page, hot swap controller and digital power and energy monitor with PMBus interface |
| ADP1720 | Product page, 4V to 28V input, 3.3 V, 50 mAoutput LDO; powering EEPROM |
| ADR435 | Product page, ultralow noise XFET® 3.5 µV p-p at 2.5V output |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG11757-0-12/14(A)

<!-- image -->