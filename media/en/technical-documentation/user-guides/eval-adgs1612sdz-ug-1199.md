<!-- lastmod 2018-01-31 -->
<!-- image -->

## EVAL-ADGS1612SDZ User Guide UG-1199

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADGS1612 SPI Interface, 1 Ω RON, ±5 V, 12 V, 5 V, 3.3 V, Mux Configurable, Quad SPST Switch

## FEATURES

SPI interface with error detection Includes CRC, invalid read/write address, and SCLK count

error detection

Analog supply voltages

Dual-supply: ±3.3 V to ±8 V

Single-supply: 3.3 V to 16 V

PC control in conjunction with the evaluation software EVAL-SDP-CB1Z SDP

## PACKAGE CONTENTS

EVAL-ADGS1612SDZ

## DOCUMENTS NEEDED

[ADGS1612 data sheet](http://www.analog.com/ADGS1612?doc=EVAL-ADGS1612-UG-1199.pdf)

## EQUIPMENT NEEDED

EVAL-SDP-CB1Z controller board

ACE software with EVAL-ADGS1612SDZ plug-in DC voltage source

±5.5 V for dual-supply

12 V, 5V, 3.3V for single-supply

Optional digital logic supply: 3.3 V

Analog signal source

Method to measure voltage, such as a digital multimeter (DMM)

## GENERAL DESCRIPTION

The EVAL-ADGS1612SDZ is the evaluation board for the ADGS1612. The ADGS1612 is an i CMOS, quad single-pole, single-throw (SPST) switch controlled by a serial peripheral interface (SPI). The SPI has robust error detection features. These are cyclic redundancy check (CRC) error detection, invalid read/ write address detection, and serial clock (SCLK) count error detection. It is possible to daisy-chain multiple ADGS1612 devices together. This enables the configuration of multiple devices with a minimal amount of digital lines. The ADGS1612 also supports burst mode that decreases the time between SPI commands.

Figure 1 shows the EVAL-ADGS1612SDZ in a typical evaluation setup. The EV AL-ADGS1612SDZ is controlled by the system demonstration platform (SDP) which connects to a PC via a USB port. The ADGS1612 is on the center of the evaluation board and wire screw terminals are provided to connect to each of the source and drain pins. Three screw terminals power the device and a fourth terminal provides users with a defined digital logic supply voltage, if required. Alternatively, the digital logic supply voltage can be supplied from the SDP.

Full specifications on the ADGS1612 are available in the ADGS1612 data sheet available from Analog Devices, Inc., and should be consulted in conjunction with this user guide when using the evaluation board.

The evaluation board interfaces to the USB port of a PC via the SDP board. The EVAL-SDP-CB1Z board (SDP-B controller board) is available to order on the Analog Devices website at www.analog.com.

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Package Contents.............................................................................. |
| Documents Needed.......................................................................... |
| Equipment Needed........................................................................... |
| General Description......................................................................... |
| Revision History ............................................................................... |
| ADGS1612 Evaluation Board Layout ............................................ |
| Evaluation Board Hardware............................................................ |
| Power Supplies .............................................................................. |
| Input Signals.................................................................................. |

## REVISION HISTORY

1/2018-Revision 0: Initial Version

<!-- image -->

| Link Options..................................................................................4 |
| - |
| Evaluation Board Software...............................................................5 |
| Installing the Software..................................................................5 |
| Initial Set Up..................................................................................5 |
| Block Diagram And Description.....................................................5 |
| Memory Map.................................................................................6 |
| Evaluation Board Schematics and Artwork...................................7 |
| Ordering Information.................................................................... 11 |
| Bill of Materials........................................................................... 11 |

## ADGS1612 EVALUATION BOARD LAYOUT

Figure 1.

<!-- image -->

16263-001

## EVALUATION BOARD HARDWARE

## POWER SUPPLIES

Connector J1 provides access to the supply pins of the ADGS1612. VDD, GND, and VSS on J1 link to the corresponding pins on the ADGS1612. For dual-supply voltages, the evaluation board can be powered from ±3.3 V to ±8 V. For single-supply voltages, the GND and VSS terminals must connect together and power the evaluation board with 3.3 V to 16 V . Additionally, 3.3 V is supplied to the VL pin of the ADGS1612 by the SDP when Link LK1 is in Position B. When controlling the ADGS1612 by another method other than the SDP , supply between 2.7 V and 5.5 V to the VL pin of the ADGS1612 via the EXT\_VL screw terminal input on J1. LK1 must be in Position A.

## INPUT SIGNALS

Two screw connectors, J2 and J3, are provided to connect to both the source and drain pins of the ADGS1612. Additional subminiature Version B (SMB) connector pads are available if extra connections are required.

Each trace on the source and drain side includes two sets of 0603 pads, which can place a load on the signal path to ground.

## Table 2. Link Functions

A 0 Ω resistor is placed in the signal path and can be replaced with a user defined value. The resistor, combined with the 0603 pads, can create a simple resistor-capacitor (RC) filter.

## LINK OPTIONS

A number of link options are provided on the EV ALADGS1612SDZ board that must be set for the required operating conditions before using. Table 1 describes the positions of the links to control the evaluation board via the SDP board using a PC and external power supplies. The functions of these link options are described in detail in Table 2.

When using the SDP in conjunction with the EVALADGS1612SDZ, LK1 must be in Position B to avoid damage to the SDP.

Table 1. Link Options for SDP Control (Default)

| Link Number | Option |
| - | - |
| LK1 | B |
| LK2 | B |

| Link Number | Function |
| - | - |
| LK1 | This link selects the source of theV L voltage supplied to the ADGS1612. Position A selects EXT_VL from J1. Position B selects 3.3V from the SDP. |
| LK2 | This link selects the source of the digital input of theADG819whichisusedtoperform ahardware reset of theADGS1612. Position A indicates the SW1 push button performs a hardware reset. Position B indicates the SDP can perform a hardware reset. |

## EVALUATION BOARD SOFTWARE

## INSTALLING THE SOFTWARE

The EVAL-ADGS1612SDZ evaluation board uses the Analog Devices Analysis Control Evaluation (ACE) software. ACE is a desktop software application that allows the evaluation and control of multiple evaluation systems.

The ACE installer installs the necessary SDP drivers and .NET Framework 4 by default. Install ACE before connecting the SDP . The ACE software and access to full instructions on how to install and use ACE can be found on the Analog Devices website.

After the installation is finished, the EVAL-ADGS1612SDZ evaluation board plug-ins appear when opening ACE.

## INITIAL SET UP

To set up the evaluation board, complete the following steps:

1. Connect the evaluation board to the SDP board and connect the SDP board to the computer via a USB cable.
2. Power the evaluation board as described in the Power Supplies section.
3. Run the ACE application. The EVAL-ADGS1612SDZ board plug-ins appear in the attached hardware section of the Start tab.
4. Double-click on the evaluation board plug-in to open the evaluation board view seen in Figure 2.
5. The chip block diagram can be accessed by double-clicking on the ADGS1612 chip (see Figure 2). This view provides a basic representation of functionality of the evaluation board. The main functions are labeled in Figure 3.

16263-002

Figure 2. Evaluation Board View of the EVAL-ADGS1612SDZ

<!-- image -->

16263-003

Figure 3. Chip Block Diagram View for the ADGS1612

<!-- image -->

## BLOCK DIAGRAM AND DESCRIPTION

The EVAL-ADGS1612SDZ software is organized so that it appears similar to the functional block diagram shown in the data sheet. In this way, it is easy to correlate the functions on the EVAL-ADGS1612SDZ board with the full description of each block, register, and settings is given in the ADGS1612 data sheet.

Some of the blocks and their functions are described here as they pertain to the evaluation board. The full screen block diagram, shown in Figure 4, describes the functionality of each block.

16263-004

Figure 4. EVAL-ADGS1612SDZ Block Diagram with Labels

<!-- image -->

## Table 3. Block Diagram Functions

| Label | Function |
| - | - |
| A | The drop-down menus configure SW1 to SW4 as open or closed. |
| B | The INVALIDRWENABLE , SCLKCOUNTENABLE , and CRC ENABLE checkboxes enable or disable the error detection features on the SPI interface. |
| C | The BURSTMODEENABLE checkbox enables or disables burst mode. |
| D | The RWERRORFLAG , SCLK ERROR , and CRC ERRORFLAG indicators illuminate red if flags assert in the error flags register. |
| E | The Clear Flags button clears the error flags register. |
| F | Apply Changes button applies all modified values to the devices. |

## Memory Map

All registers are fully accessible from the memory map tab; this allows registers to be edited at a bit level (see Figure 5 and Figure 6). The bits shaded in dark gray are read only bits and cannot be accessed from ACE; all other bits are toggled. The Apply Changes button transfers data to the device.

All changes here correspond to the block diagram; for example, if the internal register bit is enabled, it displays as enabled on the block diagram. Any bits or registers that are bold are modified values that have not been transferred to the evaluation board. After clicking Apply Changes , the data is transferred to the evaluation board.

16263-005

16263-006

Figure 5. ADGS1612 Memory Map

<!-- image -->

Figure 6. ADGS1612 Memory Map with Unapplied Changes in the SW\_DATA Register

<!-- image -->

| Address(Hex) 0001 | Name | Data (Hex) | Data(Binary) | Data(Binary) | Data(Binary) | Data(Binary) | Data(Binary) | Data(Binary) | Data(Binary) | Data(Binary) |
| - | - | - | - | - | - | - | - | - | - | - |
| Address(Hex) 0001 | Name | Data (Hex) | 0 |  |  | 1 |  |  |  |  |
| 0002 | ERR_CONFIG | 06 | 0 | D |  | 0 | 1 |  |  |  |
| 0003 | *ERR_FLAGS | 00 | 0 | 0 | 0 | 0 |  | 0 | D |  |
| 0005 | BURST_EN | 00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |
| 00OB | SOFT_RESETB | 00 | 0 | 0 | 0 0 | 0 | 0 | 0 | 0 |  |
| 0025 | DAISY_CHAIN_EN | 00 | 0 | 0 | 0 0 | 0 | 0 | 0 | 0 |  |
| 006C | ERR_FLAGS_RESET | A9 |  |  |  |  |  |  |  |  |

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

16263-009

Figure 10. EVAL-ADGS1612SDZ Silk Screen

<!-- image -->

Figure 11. EVAL-ADGS1612SDZ Top Layer

<!-- image -->

Figure 12. EVAL-ADGS1612SDZ Layer 2

<!-- image -->

16263-011

16263-012

<!-- image -->

Figure 13. EVAL-ADGS1612SDZ Layer 3

<!-- image -->

16263-013

16263-014

Figure 14. EVAL-ADGS1612SDZ Bottom Layer

## ORDERING INFORMATION

## BILL OF MATERIALS

## Table 4.

| Reference Designator | Description |
| - | - |
| C1toC2 C3toC6,C8 C7 D1toD4 S1toS4 T1 toT8 GND1,GND2 J1 to J3 J4 J5 LK1, LK2 R2to R7, R12toR15, R17, R18, R21, R22, R27, R28, R32, R34, R35 R8to R11, R16, R19, R20, R23toR26, R33 R1 R29 R30, R31 SW1 U1 U2 U3 | 50Vtantalum capacitors, 10 µF, Dsize 50V, X7Rmultilayer ceramic capacitors, 0.1 µF, 0603 Capacitor, 10 µF, 0805,16V Not placed Not placed Redtest points Black test points 4-pin terminal blocks,5mmpitch 120-wayconnector, 0.6mmpitch Throughhole,header,4×2,2.54mm 3-pin single inline (SIL) header andshorting links Not placed Resistors, 0Ω, 0603,1% Resistor, 10kΩ, 0.063W, 1%, 0603 Resistor, 1kΩ, 0.063W, 1%, 0603 Resistors, 100kΩ, 0.063W, 1%, 0603 Surfacemountdesign (SMD)push button switch ADGS1612, SPI controlled, quadSPSTswitch ADG819, 1.8V to 5.5V, 2:1 multiplexer/single-pole, double 32kΩ, I 2 CserialEEPROM |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the  'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology  Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE  EVALUATION BOARD INCLUDING,  BUT NOT  LIMITED TO, THE IMPLIED WARRANTY  OF  MERCHANTABILITY, TITLE,  FITNESS  FOR  A  PARTICULAR PURPOSE  OR NONINFRINGEMENT  OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2018  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. UG16263-0-1/18(0)

<!-- image -->