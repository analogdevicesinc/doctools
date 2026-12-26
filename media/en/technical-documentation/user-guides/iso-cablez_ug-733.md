<!-- lastmod 2014-12-12 -->
<!-- image -->

## ISO-CABLEZ User Guide UG-733

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## [ISO-CABLEZ User Guide](http://www.analog.com/ISO-CABLEZ?doc=ISO-CABLEZ_UG-733.pdf)

## GENERAL DESCRIPTION

The ISO-CABLEZ isolated serial interface board is used to communicate with certain Analog Devices, Inc., evaluation boards for customer evaluation. The isolated serial input/output interface is required to communicate between two systems that require galvanic isolation between two different ground planes The ISO-CABLEZ isolated serial interface board provides connectivity through the USB-SDP-CABLEZ to the PC, allowing the USB-SDP-CABLEZ to be used to evaluate the evaluation board from the PC application. The ISO-CABLEZ design has isolated power, I 2 C, and serial peripheral interface (SPI) capabilities.

For more information on the ISO-CABLEZ isolated serial interface board, go to www.analog.com/ISO-CABLEZ.

## ISO-CABLEZ ISOLATED SERIAL INTERFACE BOARD PHOTOGRAPH

<!-- image -->

Figure 1.

## FEATURES

Isolated communication

I 2 C

SPI

GPIO

Isolated power

USB to isolated serial interface

## HARDWARE REQUIREMENT

Serial input/output interface USB-SDP-CABLEZ

12485-001

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Hardware Requirement.................................................................... 1 |
| General Description......................................................................... 1 |
| ISO-CABLEZ Isolated Serial Interface Board Photograph......... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Description......................................................... 3 |

## REVISION HISTORY

8/14-Revision 0: Initial Version

| Evaluation Board Hardware.............................................................4 |
| - |
| Connectors and LED Functions..................................................4 |
| Evaluation Board Schematics and Artwork...................................5 |
| Ordering Information.......................................................................8 |

Bill of Materials  ..............................................................................8

## EVALUATION BOARD DESCRIPTION

The ISO-CABLEZ isolated serial interface board is required to communicate between two systems that require galvanic isolation between two different ground planes, such as applications that have a large ground level difference between the evaluation board and the PC or microcontroller.

The USB-SDP-CABLEZ is usually referenced to a 0 V ground plane, whereas the evaluation board is referenced to a different ground plane. In this case, the I 2 C signals, SPI signals, and digital input and output signals that go to and from the evaluation board must also be isolated. The ISO-CABLEZ isolator board block diagram is shown in Figure 2 and details the capabilities of the board.

Analog Devices provides a range of various isolators using i Coupler® technology. The ISO-CABLEZ isolation board includes the following isolators:

- The ADuM1250 is used to demonstrate the I 2 C isolation.
- The ADuM5402 provides quad-channel digital isolation with iso Power®. When the primary side is powered, the iso Power device powers the isolated side of the board.
- The ADuM3152 provides 7-channel digital isolation optimized for isolated SPI interfaces.

Figure 2. ISO-CABLEZ Isolated Serial Interface Board Block Diagram

<!-- image -->

Figure 3. Board Setup for Evaluating One Evaluation Board

<!-- image -->

The ISO-CABLEZ is powered by the 5 V power supply from the USB-SDP-CABLEZ. The ADuM5402 only needs power from one side and can provide power across the isolation barrier via the integrated dc-to-dc converter. The ADuM1250 and ADuM3152 must be powered from both the primary and secondary sides. The primary side is powered by the USB-SDPCABLEZ, and the secondary side is powered by the ADuM5402 isolated power. The 10-way connectors (J1 and J2) are used to connect the ISO-CABLEZ board with the USB-SDP-CABLEZ dongle to connect the evaluation board to a PC.

Figure 3 shows how to connect the ISO-CABLEZ to one evaluation board. Only one ISO-CABLEZ isolated serial interface board is required for multiple evaluation board cascade setup.

## EVALUATION BOARD HARDWARE CONNECTORS AND LED FUNCTIONS

## Table 1. LED Functions

| LED | Description |
| - | - |
| ISO_PWR | Secondary side board power; yellow LED. |

## Table 2. Connector Functions

| Connector | Description |
| - | - |
| J1 | Connect J1 with the USB-SDP-CABLEZ dongle. |
| J2 | Connect J2 with the 10-way Micro-MaTch ribbon cable to link to the evaluation board. |

## Table 3. 10-Pin Connector Assignments for J1

| Pin No. | PinName | Description |
| - | - | - |
| 1 | PC_I2C_SCL | I 2 C serial clock. |
| 2 | PC_GND | Ground connection. |
| 3 | PC_I2C_SDA | I 2 C serial data. |
| 4 | PC_VBUS_5V | Voltage bus. Connected directly to the USB 5V supply. |
| 5 | PC_SPI_MISO | SPI master in, slave out data. |
| 6 | PC_GPIO | General-purpose input/output. |
| 7 | PC_SPI_SCLK | SPI clock. |
| 8 | PC_SPI_MOSI | SPI master out, slave in data. |
| 9 | PC_SPI_CS_A | SPI Chip Select A. |
| 10 | PC_GND | Ground connection. |

## Table 4. 10-Pin Connector Assignments for J2

| Pin No. | PinName | Description |
| - | - | - |
| 1 | ISO_SCL | I 2 C serial clock. |
| 2 | ISO_GND | Ground connection. |
| 3 | ISO_SDA | I 2 C serial data. |
| 4 | ISO_5V | Voltage bus. Connected directly to the USB 5V supply. |
| 5 | ISO_MISO | SPI master in, slave out data. |
| 6 | ISO_GPIO1 | General-purpose input/output. |
| 7 | ISO_SCLK | SPI clock. |
| 8 | ISO_MOSI | SPI master out, slave in data. |
| 9 | ISO_CS_A | SPI Chip Select A. |
| 10 | ISO_GND | Ground connection. |

## EVALUATION BOARD SCHEMATICS AND ARTWORK

PCGND

<!-- image -->

Figure 5. ISO-CABLEZ, PC Side and Isolated Side

<!-- image -->

Rev. 0 | Page 6 of 9

Figure 8. ISO-CABLEZ Layer 3

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 5.

| Designator | Description | Stock Code |
| - | - | - |
| C1, C5 | SMDcapacitor | FEC 1288204 |
| C2 to C4, C6 to C11, C16 to C24, C26 | SMDcapacitor | FEC 1692286 |
| C12 to C15, C25 | SMDcapacitor | FEC 1833845 |
| D1 | Zener diode, 5.6 V,3W | FEC 1431162 |
| ISO_PWR | LED, yellow, 0603, SMD | FEC 1685069 |
| J1, J2 | 10-way, female SMDMicro-MaTch | FEC 3784745 |
| R1 | Resistor, 10 kΩ, 0.063 W, 1%, 0603 | FEC 9330399 |
| R2 to R5, R7 to R10 | Resistor, 100 kΩ, 0.063 W, 1%, 0402 | FEC 1358096 |
| R6 | SMDresistor | FEC 2059231RL |
| R11, R20, R21 | Resistor, 2.2 kΩ, 0.063 W, 1%, 0402 | FEC 1358051 |
| R12, R13 | Resistor, 100 Ω, 0.063 W, 1%, 0402 | FEC 1358015 |
| R14, R16, R22 | Resistor, 10 kΩ, 0.063 W, 1%, 0402 | FEC 1358069 |
| R15, R28, R50, R52 | Resistor, 0805, 1%,0Ω | FEC 9333681 |
| R17, R18 | Resistor, 0 Ω, 0603 | Do not insert |
| R19, R23 to R26, R30, R31 | Resistor, 0603, 1%,0Ω | FEC 9331662 |
| R27, R48, R49 | Resistor, 100 kΩ, 0.1 W, 1%, 0805 | FEC 9332405 |
| R29 | Resistor, 100 kΩ, 0.063 W, 1%, 0603 | FEC 9330402 |
| R42, R43 | Resistor, 0 Ω, 0603 | Do not insert |
| R46 | Resistor, 1.8 kΩ, 0.063 W, 1%, 0603 | FEC 9330712 |
| R47 | Resistor, 100 Ω, 0.1 W, 1%, 0805 | FEC 9332375 |
| R51 R53 | Resistor, 1.1 kΩ, 0.063 W, 1%, 0603 Resistor, 11 kΩ, 0.1 W, 1%, 0805 | FEC 9330445 FEC 9332456 |
| T1 | Test point, ISO_GPIO_IN | Do not insert |
| T2 | Test point, ISO_GPIO_SEL | Do not insert |
| T3 | Test point, ISO_GPIO_OUT | Do not insert |
| T4 | Test point, ISO_GPIO1 | Do not insert |
| T5,T6,T11,T13,T14,T19toT21,T24,T26,T27 | Test point, keep free of solder | Do not insert |
| T7 | Test point, SCL1 | Do not insert |
| T8 | Test point, SDA1 | Do not insert |
| T9 | Test point, SDA_IN | Do not insert |
| T10 | Test point, SCL_IN | Do not insert |
| T12 | Test point, PC_I2C_SCL | Do not insert |
| T15 | Test point, PC_GPIO_SEL | Do not insert |
| T16, T17 | Test point, PCGND | Do not insert |
| T18 | Test point, ISO_3V3 | Do not insert |
| T22, T23 | Test point, ISO_GND | Do not insert |
| U1 | PCF8574, input/output expander, 8-bit, 16-lead SOIC | FEC 1690393 |
| U2 | Digital isolator | ADuM1250ARZ |
| U3 | Digital isolator | ADuM5402ARWZ |
| U4, U12, U17 | Analog switch; single; single-pole, double throw (SPDT); 6-leadSC70 | ADG849YKSZ-REEL7 |
| U5 | IC, EEPROM, serial 64 kb, SMD, MSOP8 | FEC 1331335 |
| U6, U8 | Voltage regulator | ADP3338AKCZ-3.3RL7 |
| U7 | Digital isolator | ADuM3152ARSZ |
| U9 | Programmable supervisory IC | ADM6306D131ARJZ1R7 |
|  | Bidirectional, logic level translator | ADG3304BRUZ |
| U11, U15 |  | FEC 1295310RL |
| U13 U14 | Low capacitance ESD protection 8-channel, I 2 C bus multiplexer with reset | FEC 2212121 |
| U16 | Bidirectional, I 2 C buffer with enable/ready signals | FEC 1627455 (US) |

## NOTES

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to ADI the Evaluation  Board  at that  time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS  IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG12485-0-8/14(0)

<!-- image -->