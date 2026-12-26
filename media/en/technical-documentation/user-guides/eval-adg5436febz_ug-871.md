<!-- lastmod 2015-09-21 -->
<!-- image -->

## EVAL-ADG5436FEBZ User Guide UG-871

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADG5436F, Overvoltage Protected Dual SPDT Switch

## FEATURES

Supply voltages Dual supply: ±5 V to ±22 V Single supply: 8 V to 44 V Protected against overvoltage on source pins Signal voltages up to -55 V and +55 V LED for visual overvoltage indication Parallel interface compatible with 3 V logic On-board LDO regulator for digital supply and control, if required

## EVALUATION KIT CONTENTS

[EVAL-ADG5436FEBZ evaluation board](http://www.analog.com/EVAL-ADG5436FEBZ?doc=EVAL-ADG5436FEBZ_UG-871.pdf)

## DOCUMENTS NEEDED

ADG5436F data sheet EVAL-ADG5436FEBZ user guide

## EQUIPMENT NEEDED

DC voltage source ±22 V for dual supply 44 V for single supply Optional digital voltage source: 3 V to 5 V Analog signal source

Method to measure voltage, such as a digital multimeter (DMM)

## GENERAL DESCRIPTION

The EVAL-ADG5436FEBZ is the evaluation board for the ADG5436F, which features two independently controlled single-pole/double-throw (SPDT) switches. The ADG5436F has overvoltage detection and protection circuitry on the source pins and is protected against signals up to -55 V and +55 V in both the powered and unpowered states.

Figure 1 shows the EVAL-ADG5436FEBZ in a typical evaluation setup. The ADG5436F is soldered to the center of the evaluation board and screw terminals are provided to connect to each of the source and drain pins. Three screw terminals power the device with a fourth terminal that provides a user defined digital voltage if required. Alternatively, a low dropout (LDO) regulator is provided for 5 V digital voltage control and to supply the LED, which is mounted to provide visual indication of the fault status of the switch.

Full specifications on the ADG5436F are available in the product data sheet, which should be consulted in conjunction with this user guide when using the evaluation board.

## UG-871

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Documents Needed.......................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Connection Diagram........................................ 3 |
| Getting Started.................................................................................. 4 |
| Evaluation Board Setup Procedure ............................................ 4 |
| Evaluation Board Hardware............................................................ |

## REVISION HISTORY

9/15-Revision 0: Initial Version EVAL-ADG5436FEBZ User Guide

| Power Supply..................................................................................5 |
| - |
| Input Signals...................................................................................5 |
| Output Signals ...............................................................................5 |
| Jumper Settings..................................................................................6 |
| Link Headers......................................................................................6 |
| SMB Connectors............................................................................6 |
| Evaluation Board Schematics and Artwork...................................7 |
| Ordering Information.................................................................... 13 |
| Bill of Materials........................................................................... 13 |

## EVALUATION BOARD CONNECTION DIAGRAM

Figure 1. EVAL-ADG5436FEBZ (on the Right), Power Supply, and Signal Generator

<!-- image -->

## GETTING STARTED

## EVALUATION BOARD SETUP PROCEDURE

The EVAL-ADG5436FEBZ board is designed to operate independently and does not require any additional evaluation boards or software. An on-board LDO regulator is provided for digital control and supply voltage.

Supply the evaluation board with a dual supply power source of up to ±22 V or a single supply power source of up to 44 V. For single supply operation, connect VSS to GND using Connector J3.

Set up a simple functionality test as follows:

1. Connect a power supply to Connector J3. For single supply operation, connect VSS to GND using Connector J3.
2. Insert the header for LK6 to use the on-board LDO regulator and place the header for LK5 to Position B.
3. LK1 to LK3 control the digital signals for each switch on the ADG5436F.
4. In Position A, the switch is open (off).
5. In Position B, the switches SxA are closed (on) and has a resistance of approximately 10 Ω. The switches SxB are open (off).

Figure 2. EVAL-ADG5436FEBZ Block Diagram

<!-- image -->

## EVALUATION BOARD HARDWARE

The operation of the ADG5436F is evaluated using the EVALADG5436FEBZ. Figure 1 shows a typical setup where only a power supply and signal generator are required. Figure 2 shows a block diagram of the main components of the evaluation board.

The connectors on the board pass signals through the ADG5436F switch. The source pins have fault detection circuitry that reacts to an overvoltage. During an overvoltage event, the switch turns off and the FF pin pulls low. When an overvoltage event occurs on the selected source of A0/F0, A1/F1, or EN/F2, the SF pin pulls low. See the ADG5436F data sheet for further details.

## POWER SUPPLY

Connector J3 provides access to the supply pins of the ADG5436F. VDD, GND, and VSS link to the appropriate pins of the ADG5436F. For dual supply voltages, power the evaluation boards from ±5 V to ±22 V. For single supply voltages, connect the GND and VSS terminals and power the evaluation board with 8 V to 44 V. Additionally, an on-board LDO regulator is provided for digital control voltage. If necessary, connect a secondary voltage source to DC\_V1 and use it as the digital control voltage. To use DC\_V1, place the header of LK5 into Position A.

## INPUT SIGNALS

Two screw connectors are provided to connect both the source and drain pins of the ADG5436F. Additional subminiature Version V (SMB) connector pads are provided if extra connections are required.

The ADG5436F is overvoltage protected on the source side and the maximum voltage that can be applied to SxA and SxB is -55 V or +55 V. See the ADG5436F data sheet for more details.

Each trace on the source and drain side includes two sets of gold pin connectors that place a load on the signal path to ground.

A 0 Ω resistor is placed in the signal path and can be replaced with a user defined value. Use the resistor combined with the gold pin connectors to create a simple resistor/capacitor (RC) filter.

The ADG5436F uses parallel interface channels (IN1/F1 and IN2/F2) to control the operation of the switches. Use the headers on LK1 to LK3 to manually control the operation of the switches, or connect an external controller directly to the control pins by using the SMB connectors, IN1/F1, IN2/F2, and EN, and remove the link headers on LK1 to LK3.

## OUTPUT SIGNALS

There are two outputs on the ADG5436F. The FF pin indicates when the device is operating normally or whether there is an overvoltage fault on one of the source pins. The SF pin also indicates when an overvoltage fault occurs on one of the source pins and transitions low only when an overvoltage occurs on the channels selected by the IN1/F1 and IN2/F2 inputs. For visual indication, an LED is mounted on the evaluation board.

Use LK8 to connect the LED circuit. When the device is operating normally, the FF pin remains high and the LED turns on. If an overvoltage occurs at any of the source pins, the FF pin pulls low and the LED turns off.

The LK9 selector allows the user to choose which output controls the LED. Putting the header in Position A allows the FF pin to control the LED. In Position B, the SF pin controls the LED.

SMB connectors are provided to interface the evaluation board with external controllers, and two gold pin connectors are provided to connect a pull-up resistor between the FF and SF signals and the digital supply.

The DR pin allows the user to choose the state of the drain pin when the device is deactivated during an overvoltage event. The LK4 selector allows the user to choose between open circuit and pulling to rails.

## JUMPER SETTINGS

## LINK HEADERS

Use the link headers to control the ADG5436F manually, to configure the digital control voltage, and to isolate the LED from the system. Table 2 shows a summary of the link headers and how they are used on the evaluation board.

Use LK1 and LK2 to control the switches of the ADG5436F. Use LK3 to enable or disable the device.

Position A is tied to GND and sets the logic low, whereas Position B is tied to DC\_V1 and sets the logic high.

Table 1. ADG5436F Truth Table

| LK3 (EN) | LK1 (IN1/F1) | LK2 (IN2/F2) | ADG5436FSwitchStates |
| - | - | - | - |
| A | X 1 | X 1 | All switches off |
| B | B | B | S1A, S2A (on); S1B, S2B (off) |
| B | B | A | S1A, S2B (on); S1B, S2A (off) |
| B | A | B | S1B, S2A (on); S1BA, S2B (off) |
| B | A | A | S1B, S2B (on); S1A, S2A (off) |

LK4 allows the user to configure the state of the drain during an overvoltage condition.

LK6 connects the on-board LDO regular to the VDD supply. Remove the header to protect the LDO regulator from voltages higher than 28 V or to use an alternative digital control voltage. Change the header on LK5 to Position A to connect to DC\_V1.

LK8 connects the LED to the digital power supply and LK9 connects the FF or SF pin of the ADG5436F to the LED.

## SMB CONNECTORS

Control the parallel interface of the ADG5436F manually using the link headers of LK1 to LK3, or access the parallel interface using the SMB connectors IN1/F1, IN2/F2, and EN. To use the SMB connectors, remove the link headers of LK1 to LK3. Use the FF/SF SMB connectors to access the FF/SF digital outputs from the ADG5436F.

Table 2. Switch and 0 Ω Resistor Descriptions

| Link Header | Position | Description |
| - | - | - |
| LK1 | A B | Logic 0 on IN1/F1 pin Logic 1 on IN1/F1 pin |
| LK2 | A B | Logic 0 on IN2/F2 pin Logic 1 on IN2/F2 pin |
| LK3 | A B | All switches off (disabled) Device enabled (EN pin), switch function set by the IN1/F1 and IN2/F2 pins |
| LK4 | A B | V DD orV SS during an overvoltage Open circuit during an overvoltage |
| LK5 | A B | DC_V1 digital voltage On-board LDO regulator digital voltage |
| LK6 | Inserted Removed | LDO regulator powered up LDO regulator unpowered |
| LK8 | Inserted Removed | LED powered up LED unpowered |
| LK9 | A B | SF pin controls the LED FF pin controls the LED |

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 4. ADG5436F Evaluation Board Schematic (Part 2)

<!-- image -->

13450-003

Figure 5. EVAL-ADG5436FEBZ Silk Screen

<!-- image -->

13450-005

13450-006

Figure 6. EVAL-ADG5436FEBZ Top Layer

<!-- image -->

13450-007

Figure 7. EVAL-ADG5436FEBZ Layer 2

<!-- image -->

13450-008

Figure 8. EVAL-ADG5436FEBZ Layer 3

<!-- image -->

13450-009

Figure 9. EVAL-ADG5436FEBZ Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

## Table 3.

| Reference Designator | Description | Part Number | Stock Code |
| - | - | - | - |
| C1 to C6 | Socket pins, PCB, 2-pin only | 66-3472 | FEC 329563 |
| C9, C10 | Multilayer ceramic capacitors, X5R, 35 V, 0603, 4.7 μF | GRM188R6YA475KE15D | FEC 2426960 |
| C11, C12 | 50 V, tantalum capacitors, D, 10 μF | TAJD106K050RNJ | FEC 143-2387 |
| C13 to C16 | 50 V, X7R, multilayer ceramic capacitors, 0603, 0.1 μF | GRM188R71H104KA93D | FEC 882-0023 |
| D1, D2, S1A, S1B, S2A, S2B | 50 Ω, straight SMB sockets | SMB1251B1-3GT30G-50 | Do not insert |
| DR, EN, FF, IN1/F1, IN2/F2, SF | 50 Ω, straight SMB sockets | SMB1251B1-3GT30G-50 | FEC 1111349 |
| GND1, GND2 | Black test points | 20-2137 | FEC 873-1128 |
| J1, J2 | 3-pin terminal blocks (5 mmpitch) | CTB5000/3 | FEC 151790 |
| J3 | 4-pin terminal block (5 mmpitch) | CTB5000/4 | FEC 151791 |
| LED1 | LED, SMDgreen, 0805 | KP-2012SGC | FEC 1318243 |
| LK1 to LK5, LK9 | 3-pin, single in line header and shorting links | M20-9990345 andM7567-05 | FEC 1022248 and 150410 |
| LK6, LK8 | 2-pin, 0.1" pitch, header and shorting shunts | M20-9990246 | FEC 1022247 and 150-411 |
| Q1 | Transistor, N-MOSFET, 60V, 0.23 A, SOT-23 | BSS138N | FEC 115-6434 |
| R1 to R3, R7 to R9 | Resistors, 0603, 1%,0Ω | MC0063W06030R | FEC 9331662 |
| R4 to R6, R10 to R13, R15 | Socket pins, PCB, 2-pin only | 66-3472 | FEC 329563 |
| R14 | Resistor, 1 kΩ, 0.063 W, 1%, 0603 | MC0063W060311K | FEC 9330380 |
| T1 to T9 | Red test points | 20-313137 | FEC 873-1144 |
| U1 | High voltage, latch-up, proof dual SPDT switches | ADG5436FBRUZ | ADG5436FBRUZ |
| U2 | 5 V linear regulator, LDO | ADP7142AUJZ-5.0 | ADP7142AUJZ-5.0-R7 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG13450-0-9/15(0)

<!-- image -->