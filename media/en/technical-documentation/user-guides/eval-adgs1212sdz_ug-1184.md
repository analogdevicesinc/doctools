<!-- lastmod 2017-09-11 -->
<!-- image -->

## [EVAL-ADGS1212SDZ User Guide UG-1184](http://www.analog.com/EVAL-ADGS1212?doc=EVAL-ADGS1212SDZ-UG-1184.pdf)

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADGS1212 for SPI Interface, Quad SPST Switch, Low QINJ, Low CON, ±15 V/+12 V, Mux Configurable

## FEATURES

SPI interface with error detection

Includes CRC error detection, invalid read or write address detection, and SCLK count error detection Analog supply voltages Dual-supply: ±15 V Single-supply: +12 V PC control in conjunction with the evaluation software EVAL-SDP-CB1Z SDP

## EVALUATION KIT CONTENTS

EVAL-ADGS1212SDZ

## EQUIPMENT NEEDED

ACE software with EVAL-ADGS1212SDZ plug in

EVAL-SDP-CB1Z controller board DC voltage source

±15 V for dual-supply

+12 V for single-supply

Optional digital logic supply: 3.3 V

Analog signal source

Method to measure voltage, such as a digital multimeter (DMM)

## DOCUMENTS NEEDED

[ADGS1212 data sheet](http://www.analog.com/ADGS1212?doc=EVAL-ADGS1212SDZ-UG-1184.pdf)

## GENERAL DESCRIPTION

The EVAL-ADGS1212SDZ is the evaluation board for the ADGS1212. The ADGS1212 is a low QIN, low CON, quad single-pole, single throw (SPST) switch controlled by a serial peripheral interface (SPI). The SPI has robust error detection features, including cyclic redundancy check (CRC) error detection, invalid read or write address detection, and serial clock (SCLK) count error detection. It is possible to daisy-chain multiple ADGS1212 devices together to enable the configuration of multiple devices with a minimal amount of digital lines. The ADGS1212 also supports burst mode that decreases the time between SPI commands.

Figure 1 shows the EVAL-ADGS1212SDZ typical evaluation board setup. The EVAL-ADGS1212SDZ is controlled by the EVAL-SDP-CB1Z system demonstration platform (SDP), which connects to a PC via a USB port. The ADGS1212 is on the center of the evaluation board and wire screw terminals are provided to connect to each of the source and drain pins. Three screw terminals power the device and, if required, a fourth terminal provides users with a defined digital logic supply voltage. Alternatively, the digital logic supply voltage can be supplied from the SDP.

Full specifications of the ADGS1212 can be found in the ADGS1212 data sheet available from Analog Devices, Inc., and should be consulted in conjunction with this user guide when using the evaluation board.

The evaluation board interfaces to the USB port of a PC via the SDP board. The EVAL-SDP-CB1Z board (SDP-B controller board) is available for order at: www.analog.com/SDP-B.

## UG-1184

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Evaluation Kit Contents................................................................... |
| Equipment Needed........................................................................... |
| Documents Needed.......................................................................... |
| General Description......................................................................... |
| Revision History ............................................................................... |
| EVAl-ADGS1212SDZ Evaluation Board Layout.......................... |
| Evaluation Board Hardware............................................................ |
| Power Supplies .............................................................................. |
| Input Signals.................................................................................. |
| Link Options ................................................................................. |

## REVISION HISTORY

9/2017-Revision 0: Initial Version

## [EVAL-ADGS1212SDZ User Guide](http://www.analog.com/EVAL-ADGS1212?doc=EVAL-ADGS1212SDZ-UG-1184.pdf)

| Evaluation Board Software...............................................................5 |
| - |
| Installing the Software..................................................................5 |
| Initial Set Up..................................................................................5 |
| Block Diagram and Description......................................................6 |
| Memory Map.................................................................................7 |
| Evaluation Board Schematics and Artwork...................................8 |
| Ordering Information.................................................................... 12 |
| Bill of Materials........................................................................... 12 |

## EVAL-ADGS1212SDZ EVALUATION BOARD LAYOUT

Figure 1.

<!-- image -->

16200-001

## EVALUATION BOARD HARDWARE POWER SUPPLIES

Connector J1 provides access to the supply pins of the ADGS1212. VDD, GND, and VSS on J1 terminal block link to the appropriate pins on the ADGS1212. For dual-supply voltages, the evaluation board can be powered from ±15 V . For single-supply voltages, the GND and VSS terminals must connect together and power the evaluation board from 12 V . Additionally, the SDP supplies 3.3 V to the VL pin of the ADGS1212 when Link LK1 is in Position B. When using a method other than the SDP to control the ADGS1212, supply between 2.7 V and 5.5 V to the VL pin of the ADGS1212 via the EXT\_VL screw terminal input on J1. LK1 must be in Position A.

## INPUT SIGNALS

Provided are two screw connectors, J2 and J3, to connect to both the source and drain pins of the ADGS1212. Additional subminiature version B (SMB) connector pads are available if extra connections are required.

Each trace on the source and drain pins includes two sets of 0603 pads, which can place a load on the signal path to ground.

## Table 2. Link Functions

| LinkNumber | Function |
| - | - |
| LK1 | This link selects the source of theV L voltage supplied to the ADGS1212. Position A selects EXT_VL from J1. Position B selects the 3.3V from the SDP. |
| LK2 | This link selects how a hardware reset is performed. Position A indicates the SW1 push button can perform a hardware reset. Position B indicates the SDP can perform a hardware reset. |

A 0 Ω resistor is placed in the signal path and can be replaced with a user defined value. The resistor combined with the 0603 pads can create a simple resistor capacitor filter.

## LINK OPTIONS

The EVAL-ADGS1212SDZ evaluation board provides several link options that must be set at the required operating conditions before using it. T able 1 describes the positioning of the links necessary for controlling the evaluation board via the SDP board using a PC and external power supplies. Table 2 describes the functions of these link options.

LK1 must be in Position B to avoid damaging the SDP when using it in conjunction with the EVAL-ADGS1212SDZ.

Table 1. Link Options for SDP Control (Default)

| LinkNumber | Option |
| - | - |
| LK1 | B |
| LK2 | B |

## EVALUATION BOARD SOFTWARE

## INSTALLING THE SOFTWARE

The EVAL-ADGS1212SDZ evaluation board uses the Analog Devices Analysis Control Evaluation (ACE) software. ACE is a desktop software application that facilitates the control and evaluation of multiple evaluation systems.

ACE installs the required SDP drivers and .NET Framework 4 by default. Install ACE before connecting the SDP. Find ACE software and comprehensive instructions on its installment and use at the Analog Devices website, www.analog.com/ACE.

After the installation is finished, the EVAL-ADGS1212SDZ evaluation board plug ins appear when opening ACE.

## INITIAL SET UP

To set up the EVAL-ADGS1212SDZ evaluation board, complete the following steps:

1. Connect the EVAL-ADGS1212SDZ evaluation board to the SDP board and connect the SDP board to the PC via a USB cable.
2. Power the evaluation board as described in the Power Supplies section.
3. Run the ACE application. The EVAL-ADGS1212SDZ board plug ins appear in the attached hardware section of the Start tab.
4. Double click on the ADGS1212SDZ Board plug in to open the evaluation board view shown in Figure 2.
5. Double click the ADGS1212 icon in Figure 2 to access the chip block diagram. Figure 3 shows the basic functionality and main functions of the EVAL-ADGS1212SDZ evaluation board.

<!-- image -->

16200-002

Figure 2. Evaluation Board View of the EVAL-ADGS1212SDZ

16200-003

Figure 3. Chip Block Diagram View for the ADGS1212

<!-- image -->

## BLOCK DIAGRAM AND DESCRIPTION

The similar appearance of the EVAL-ADGS1212SDZ software to the functional block diagram of the ADGS1212 data sheet renders it easy to correlate the board functions of the EVALADGS1212SDZ with the description of the functional block diagram in the data sheet. The ADGS1212 data sheet provides comprehensive descriptions for each function, block, register, and setting.

Table 3 describes the blocks and their functions pertaining to the evaluation board. The full screen block diagram shown in Figure 4 shows the functionality of each block.

16200-004

Figure 4. EVAL-ADGS1212SDZ Block Diagram with Labels

<!-- image -->

Table 3. Block Diagram Functions

| Label | Function |
| - | - |
| A | The dropdown menus configure SW1 to SW4 as open or closed. |
| B | The INVALIDRWENABLE , SCLKCOUNTENABLE , and CRC ENABLE check boxes enable or disable the error detection features on the SPI interface. |
| C | The BURSTMODEENABLE check box enables or disables burst mode. |
| D | The RWERRORFLAG , SCLKERRORFLAG , and CRCERRORFLAG indicators illuminate red when the relevant error flags are asserted in the error flags register. |
| E | The Clear Flags button clears the error flags register. |
| F | The Apply Changes button applies all modified values to the devices. |

## [EVAL-ADGS1212SDZ User Guide](http://www.analog.com/EVAL-ADGS1212?doc=EVAL-ADGS1212SDZ-UG-1184.pdf)

## MEMORY MAP

From the Memory Map button, all registers are fully accessible and can be edited at a bit level (see Figure 5 and Figure 6). Bits shaded in dark gray are read-only bits and inaccessible from ACE. All other bits are toggled. The Apply Changes button transfers data modifications to the device.

UG-1184

All changes here correspond to the block diagram. For example, if the internal register bit is enabled, it displays as enabled on the block diagram. Bolded bits or registers represent modified values that have not been transferred to the evaluation board. After clicking Apply Changes , the data is transferred to the evaluation board and no longer appears as bolded.

16200-005

16200-006

Figure 5. ADGS1212 Memory Map

<!-- image -->

Figure 6. ADGS1212 Memory Map with Unapplied Changes in the SW\_DATA Register

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 7. EVAL-ADGS1212SDZ Schematic 1

<!-- image -->

Figure 8. EVAL-ADGS1212SDZ Schematic 2

<!-- image -->

16200-008

16200-007

Figure 9. EVAL-ADGS1212SDZ Schematic 3

<!-- image -->

Figure 10. EVAL-ADGS1212SDZ Silk Screen

<!-- image -->

16200-010

16200-009

Figure 11. EVAL-ADGS1212SDZ Top Layer

<!-- image -->

Figure 12. EVAL-ADGS1212SDZ Layer 2

<!-- image -->

16200-011

16200-012

16200-013

16200-014

Figure 13. EVAL-ADGS1212SDZ Layer 3

<!-- image -->

Figure 14. EVAL-ADGS1212SDZ Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 4.

| Reference Designator | Description |
| - | - |
| C1 to C2 C3 to C6, C8 C7 D1 to D4 S1 to S4 T1 to T8 GND1, GND2 J1 to J3 J4 J5 LK1, LK2 R2 to R7, R12 to R15, R17, R18, R21, R22, R27, R28, R32, R34, R35 R8 to R11, R16, R19, R20, R23 to R26, R33 R1 R29 R30, R31 SW1 U1 U2 | 50V tantalum capacitors, 10 µF, Dsize 50 V, X7R multilayer ceramic capacitors, 0.1 µF, 0603 Capacitor, 10 µF, 0805, 16V Not placed Not placed Red test points Black test points 4-pin terminal blocks, 5 mmpitch 120 way connector, 0.6 mmpitch Through hole, header, 4 × 2, 2.54mm 3-pin single inline (SIL) headers and shorting link Not placed Resistors, 0 Ω, 0603,1% Resistor, 10 kΩ, 0.063 W, 1%, 0603 Resistor, 1 kΩ, 0.063 W, 1%, 0603 Resistor, 100 kΩ, 0.063 W, 1%, 0603 Surface-mount device (SMD) push button switch ADGS1212, SPI interface, quad SPST switch ADG819, 1.8V to 5.5 V, 2:1 multiplexer and SPDT switch |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2017  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. UG16200-0-9/17(0)

<!-- image -->