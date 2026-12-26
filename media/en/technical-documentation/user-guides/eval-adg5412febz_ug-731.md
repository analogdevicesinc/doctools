<!-- lastmod 2015-08-18 -->
<!-- image -->

## EVAL-ADG5412FEBZ User Guide

UG-731

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADG5412F, Overvoltage Protected Quad SPST

## FEATURES

Supply voltages Dual supply: ±5 V to ±22 V Single supply: 8 V to 44 V Protected against overvoltage on source pins Signal voltages up to -55 V and +55 V LED for visual overvoltage indication Parallel interface compatible with 3 V logic On-board LDO regulator for digital supply and control,

if required

## EVALUATION KIT CONTENTS

[EVAL-ADG5412FEBZ evaluation board](http://www.analog.com/EVAL-ADG5412F?doc=EVAL-ADG5412FEBZ_UG-731.pdf)

## DOCUMENTS NEEDED

ADG5412F data sheet EVAL-ADG5412FEBZ user guide

## EQUIPMENT NEEDED

DC voltage source ±22 V for dual supply 44 V for single supply Optional digital voltage source: 3 V to 5 V Analog signal source Method to measure voltage, such as a DMM

## GENERAL DESCRIPTION

The EVAL-ADG5412FEBZ is the evaluation board for the ADG5412F, which features four independently controlled single-pole/single-throw (SPST) switches. The ADG5412F has overvoltage detection and protection circuitry on the source pins and is protected against signals up to -55 V and +55 V in both the powered and unpowered states.

Figure 1 shows the EVAL-ADG5412FEBZ in a typical evaluation setup. The ADG5412F is soldered to the center of the evaluation board, and four wire screw terminals are provided to connect to each of the source and drain pins. Three screw terminals are used to power the device, with a fourth terminal used to provide a user defined digital voltage, if required. Alternatively, a low dropout (LDO) regulator is provided for 5 V digital voltage control and to supply the LED, which is mounted to provide visual indication of the fault status of the switch.

Full specifications on the ADG5412F are available in the product data sheet, which should be consulted in conjunction with this user guide when using the evaluation board.

## TYPICAL EVALUATION SETUP

Figure 1. EVAL-ADG5412FEBZ (on Right), Power Supply, and Signal Generator

<!-- image -->

## UG-731

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Documents Needed.......................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| Typical Evaluation Setup ................................................................. 1 |
| Revision History ............................................................................... 2 |
| Getting Started.................................................................................. 3 |
| Evaluation Board Setup Procedure ............................................ 3 |
| Evaluation Board Hardware............................................................ 4 |

## REVISION HISTORY

## 8/15-Rev. 0 to Rev. A

| Added Evaluation Board Schematics and Artwork Section and |
| - |
| Figure 3 to Figure 9........................................................................... 6 |
| Added Ordering Information Section, Bill of Materials Section, |

and Table 2  ......................................................................................... 8

## 10/14-Revision 0: Initial Version

| Power Supply..................................................................................4 |
| - |
| Input Signals...................................................................................4 |
| Output Signals ...............................................................................4 |
| Jumper Settings..................................................................................5 |
| Link Headers..................................................................................5 |
| SMB Connectors............................................................................5 |
| Evaluation Board Schematics and Artwork...................................6 |
| Ordering Information.......................................................................8 |
| Bill of Materials..............................................................................8 |

## GETTING STARTED

## EVALUATION BOARD SETUP PROCEDURE

The EVAL-ADG5412FEBZ evaluation board is designed to be operated independently and does not require any additional evaluation boards or software to operate. An on-board LDO regulator is provided as the digital power supply for the LED and to manually control the ADG5412F.

Supply the evaluation board with a dual power source of up to ±22 V or a single supply of up to 44 V by connecting VSS and GND together. If VDD is greater than 28 V , remove the header on Link LK6 to protect the on-board LDO regulator, and change the header on LK5 to Position A to use an alternative digital voltage supply connected to DC\_V1.

A simple functionality test can be set up as follows:

1. Connect a power supply to J3. Connect VSS and GND together if a single supply is required.
2. Insert the header for LK6 to use the on-board LDO regulator, and place the header for LK5 to Position B.
3. LK1 through LK4 control the digital signals for each switch on the ADG5412F.
- a. In Position A, the switch is open and presents as an open circuit.
- b. In Position B, the switch is closed and presents with a resistance of approximately 10 Ω.
4. The LED lights up to indicate that the switch is operating normally.

Figure 2. EVAL-ADG5412FEBZ Block Diagram

<!-- image -->

## EVALUATION BOARD HARDWARE

The operation of the ADG5412F is evaluated using the EVALADG5412FEBZ. Figure 1 shows a typical evaluation setup where only a power supply and signal generator are required. Figure 2 shows the block diagram of the main components of the evaluation board.

Using this evaluation board, the ADG5412F is used to pass signals from either the source or drain connectors. The source pins have fault detection circuitry that react to an overvoltage event. During an overvoltage event, the switch is turned off, and the FF pin is pulled low. See the ADG5412F data sheet for more details.

## POWER SUPPLY

Connector J3 provides access to the supply pins of the ADG5412F. VDD, GND, and VSS link to the appropriate pins on the ADG5412F. For dual supply voltages, the evaluation board can be powered from ±5 V to ±22 V . For single supply voltages, the GND and VSS terminals must be connected together, and the evaluation board can be powered from 8 V to 44 V . Additionally, an on-board LDO regulator is provided for digital control voltage. A secondary voltage source can be connected to DC\_V1 and used as the digital control voltages. To use DC\_V1, place the header of LK5 into Position A. Do not expose the onboard LDO regulator to voltages greater than 28 V; remove LK6 and supply an alternative digital voltage via DC\_V1, if required.

## INPUT SIGNALS

Two 4-pin screw connectors are provided to connect to both the source and drain pins of the ADG5412F. Additional SMB connector pads are available if extra connections are required. The ADG5412F is overvoltage protected on the source side, and each source terminal (S1 to S4) can be presented with a voltage of up to +55 V or -55 V . See the ADG5412F data sheet for more details.

Each trace on the source and drain side includes two sets of gold pin connectors, which can be used to place a load on the signal path to ground. A 0 Ω resistor is placed in the signal path and can be replaced with a user defined value. The resistor combined with the gold pin connectors can be used to create a simple resistor-capacitor (RC) filter.

The ADG5412F uses a parallel interface to control the operation of the switches. The switch operation can be manually controlled using the headers on LK1 to LK4, or an external controller can be interfaced directly to the control pins by using the SMB connectors (IN1 to IN4) and removing the link headers on LK1 to LK4.

## OUTPUT SIGNALS

The only output from the ADG5412F is the FF pin. This pin indicates the operating state of the device. On the evaluation board, the FF pin controls the operation of the LED. When the device is operating normally, the FF pin remains high, and the LED turns on. If an overvoltage is presented to any of the source pins, the FF pin is pulled low, and the LED turns off. An SMB connector is provided to interface the evaluation board with an external controller, and two gold pin connectors are provided to connect a pull-up resistor between the FF signal and the digital supply.

## JUMPER SETTINGS

## LINK HEADERS

The link headers are used to control the ADG5412F manually, to configure the digital control voltage, and to isolate the LED from the rest of the system. Table 1 shows a summary of the link headers and how they are used on the evaluation board.

LK1 to LK4 are used to control the switches of the ADG5412F. Position A opens each switch, and Position B closes the switch.

LK6 connects the on-board LDO regulator to the VDD supply. Remove this header to protect the LDO regulator from voltages higher than 28 V . Change the header on LK5 to Position A to use an alternative digital voltage connected to DC\_V1.

LK8 connects the LED to the digital power supply, and LK7 connects the FF pin of the ADG5412F to the LED control.

## SMB CONNECTORS

The parallel interface of the ADG5412F is controlled manually using the link headers of LK1 to LK4, or it can be accessed using the SMB connectors, IN1 to IN4. To use the SMB connectors, remove the link headers of LK1 to LK4. The FF SMB connector is used to access the FF digital output from the ADG5412F.

Table 1. Link Header Descriptions

| Link Header | Position | Description |
| - | - | - |
| LK1 | A B | S1/D1 switch open S1/D1 switch closed |
| LK2 | A B | S2/D2 switch open S2/D2 switch closed |
| LK3 | A B | S3/D3 switch open S3/D3 switch closed |
| LK4 | A B | S4/D4 switch open S4/D4 switch closed |
| LK5 | A B | On-board LDO regulator digital voltage DC_V1 digital voltage |
| LK6 | Inserted Removed | LDO regulator powered up LDO regulator unpowered |
| LK7 | Inserted Removed | FF pin connected to LED FF pin disconnected from LED |
| LK8 | Inserted Removed | LED connected to digital supply LED isolated |

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

Figure 3. ADG5412F Evaluation Board Schematic-Page 1

<!-- image -->

Figure 4. ADG5412F Evaluation Board Schematic-Page 1

<!-- image -->

<!-- image -->

[Figure 5. EVAL-ADG5412FEBZ Silkscreen](http://www.analog.com/EVAL-ADG5412F?doc=EVAL-ADG5412FEBZ_UG-731.pdf)

<!-- image -->

[Figure 6. EVAL-ADG5412FEBZ Top Layer](http://www.analog.com/EVAL-ADG5412F?doc=EVAL-ADG5412FEBZ_UG-731.pdf)

Figure 7. EVAL-ADG5412FEBZ Layer 2

<!-- image -->

Figure 8. EVAL-ADG5412FEBZ Layer 3

<!-- image -->

12482-009

Figure 9. EVAL-ADG5412FEBZ Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2.

| Reference Designator | Description | Manufacturer Part No. | Stock Code |
| - | - | - | - |
| C1 to C8 | Socket pin, PCB, PK100 (two pins only) | 66-3472 GRM188R61H105KAALD GRM188R60J105KA01D TAJD106K050RNJ GRM188R71H104KA93D | FEC 329563 |
| C9 | Capacitor, MLCC, X5R, 1 µF, 50 V, 0603 |  | FEC 1845736 |
| C10 | Capacitor, MLCC, X5R, 1 µF, 6.3vV, 0603 |  | FEC 9527699 |
| C11, C12 | 50V tantalum capacitor, Dsize |  | FEC 143-2387 |
| C13 to C16 | 50 V, X7R, multilayer ceramic capacitor, 0603 size |  | FEC 882-0023 |
| D1 to D4 | 50 Ω, SMB socket | SMB1251B1-3GT30G-50 | Do not insert |
| FF | 50 Ω, SMB socket | SMB1251B1-3GT30G-50 | FEC 1111349 |
| GND1, GND2 | Black test point | 20-2137 | FEC 873-1128 (pack of 100; 1 pack per 50 boards) |
| IN1 to IN4 | 50 Ω, SMB socket | SMB1251B1-3GT30G-50 | FEC 1111349 |
| J1 to J3 | 4-pin terminal block (5 mmpitch) | CTB5000/4 | FEC 151791 |
| LED1 | LED, SMD, green, 0805 | KP-2012SGC | FEC 1318243 |
| LK1 to LK5 | 3-pin, SIL header and shorting link | M20-9990345 & M7567-05 | FEC 1022248 & 150410 |
| LK6 to LK8 | 2-pin (0.1" pitch) header and shorting shunt | M20-9990246 | FEC 1022247 & 150-411 |
| Q1 | Transistor, N-channel MOSFET, 60 V, 0.23 A, SOT-23 | BSS138N | FEC 115-6434 |
| R1 to R8 | Resistor, 0603 1%0R | MC0063W06030R | FEC 9331662 |
| R9 | Resistor, 1 kΩ, 0.063 W, 1%, 0603 | MC0063W060311K | FEC 9330380 |
| R10 to R18 | Socket pin, PCB, PK100 (two pins only) | 66-3472 | FEC 329563 |
| S1 to S4 | 50 Ω, SMB socket | SMB1251B1-3GT30G-50 | Do not insert |
| T1 to T9 | Red test point | 20-313137 | FEC 873-1144 (pack of 100 ) |
| U1 | Quad, SPST switch | ADG5412FBRUZ | ADG5412FBRUZ |
| U2 | 50 mA, high voltage, micropower linear regulator, 5V | ADP1720ARMZ-5-R7 | ADP1720ARMZ-5-R7 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014-2015 Analog Devices, Inc. All rights reserved. Trademarks and registered trademarks are the property of their respective owners. UG12482-0-8/15(A)

<!-- image -->