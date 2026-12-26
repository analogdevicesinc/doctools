<!-- lastmod 2015-04-03 -->
<!-- image -->

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the AD5593R:

## 8-Channel, 12-Bit, Configurable ADC/DAC with On-Chip Reference

## ONLINE RESOURCES

Documents Needed

[AD5593R data sheet EVAL-AD5593RSDZ user guide](http://www.analog.com/AD5593R?doc=EVAL-AD5593RSDZ_UG-756.pdf)

## Required Software

AD5593R evaluation software (download from the EVAL-

AD5593RSDZ product page)

## FEATURES

Full featured evaluation board for the AD5593R On-board reference Various link options PC control in conjunction with Analog Devices, Inc., system

demonstration platform (SDP), EVAL-SDP-CB1Z

## EVALUATION KIT CONTENTS

AD5593R evaluation board

CD includes

Self-installing software that allows users to control the board and exercise all functions of the device

Electronic version of the EVAL-AD5593RSDZ user guide

## ADDITIONAL EQUIPMENT AND SOFTWARE NEEDED

EVAL-SDP-CB1Z system demonstration platform, includes a

USB cable PC running Windows XP SP2, Windows Vista, or Windows 7

with USB 2.0 port

## TYPICAL SETUP

Figure 1.

<!-- image -->

12635-001

## UG-756

## TABLE OF CONTENTS

Features .............................................................................................. 1

Evaluation Kit Contents  ................................................................... 1

Additional Equipment and Software Needed  ................................... 1

Online Resources .............................................................................. 1

Typical Setup ..................................................................................... 1

Revision History ............................................................................... 2

General Description ......................................................................... 3

Getting Started .................................................................................. 4

Installing the Software ................................................................. 4

Evaluation Board Setup Procedures  ........................................... 4

Evaluation Board Hardware ............................................................ 5

Power Supplies .............................................................................. 5

Digital Input And Output Signals .............................................. 5

## REVISION HISTORY

9/14-Revision 0: Initial Version

| Analog Input And Output Signals ..............................................5 |
| - |
| Link Configuration Options............................................................6 |
| Setup Conditions...........................................................................6 |
| Evaluation Board Circuitry..............................................................7 |
| How to Use the Software ..................................................................8 |
| Starting the Software.....................................................................8 |
| DAC Tab.........................................................................................9 |
| ADC Tab.........................................................................................9 |
| GPIO Tab..................................................................................... 10 |
| Simple Controls Tab................................................................... 10 |
| Evaluation Board Schematics........................................................ 11 |
| Ordering Information.................................................................... 13 |
| Bill Of Materials.......................................................................... 13 |

## GENERAL DESCRIPTION

This user guide details the operation of the evaluation board for the AD5593R 8-channel, 12-bit, configurable ADC/DAC with on-chip reference and SPI interface.

The evaluation board is designed to help customers quickly prototype new AD5593R circuits and reduce design time. The AD5593R operates from a single 2.7 V to 5.5 V supply and incorporates an internal 2.5 V reference to give an output voltage span of 2.5 V or 5 V . An external reference (a 2.5 V reference is provided on the evaluation board) can also be used to give an output from 0 V to VREF or 0 V to 2 × VREF.

Full data on the AD5593R can be found in the AD5593R data sheet, available from Analog Devices and should be consulted in conjunction with this user guide when using the evaluation board.

The evaluation board interfaces to the USB port of a PC via the SDP board. Software is supplied with the evaluation board to allow the user to program the AD5593R.

This evaluation board requires the EVAL-SDP-CB1Z board (SDP-B controller board), which is available for order on the Analog Devices website at www.analog.com.

## GETTING STARTED

## INSTALLING THE SOFTWARE

The evaluation kit for the AD5593R includes self-installing software on a CD. The software is compatible with Windows® XP, Windows Vista (32-bit version), and Windows 7 (32- and 64-bit versions). The software must be installed before connecting the SDP board to the USB port of the PC to ensure that the SDP board is recognized when it is connected to the PC.

To install the software, take the following steps:

1. Start the Windows operating system and insert the CD.
2. The installation software should open automatically. If it does not open automatically, run the setup.exe file from the CD.
3. After installation is completed, power up the evaluation board as described in the Power Supplies section.
4. Connect the evaluation board to the SDP board and connect the SDP board into the PC using the USB cable included in the box.
5. When the software detects the evaluation board, proceed through any dialog boxes that appear to finalize the installation.

## EVALUATION BOARD SETUP PROCEDURES

1. Connect the evaluation board to the SDP board, and connect the USB cable between the SDP board and the PC.
2. Power the SDP and evaluation boards by connecting 6 V to the J3 connector.

## EVALUATION BOARD HARDWARE

## POWER SUPPLIES

To use the evaluation board with the SDP board, a 6 V power supply is required, which is connected to Connector J3. The evaluation board can also be used without the SDP board. In this case, J2 is the power supply input for the VDD supply. A separate VLOGIC supply can be connected to J1 if required. LK11 selects the source for the AD5593R VLOGIC supply.

Both AGND and DGND inputs are provided on the board. The AGND and DGND planes are connected at one location close to the AD5593R. It is recommended that AGND and DGND not be connected elsewhere in the system to avoid ground loop problems.

All supplies are decoupled to ground with 10 µF tantalum and 0.1 µF ceramic capacitors.

Table 1. Power Supply Connectors

| Connector Number | Voltage |
| - | - |
| J1 | External,V LOGIC supply |
| J2 | Analog power supply,V DD |
| J3 | 6V board positive power supply |

## DIGITAL INPUT AND OUTPUT SIGNALS

When the SDP board is used to control the AD5593R evaluation board, the digital input signals are applied to Connector J4. When the SDP board is not being used, digital signals should be applied to the 10-way header, J5.

## ANALOG INPUT AND OUTPUT SIGNALS

The I/O pins of the AD5593R are available on SMB connectors, I/O0 to I/O7. These will be analog inputs or outputs depending on whether the I/O pins are configured as ADCs or DACs, respectively. I/O0 to I/O7 will be digital inputs or outputs if the I/O pins are configured as GPIOs.

Figure 2. Evaluation Board Block Diagram

<!-- image -->

## LINK CONFIGURATION OPTIONS

A number of link options are incorporated in the evaluation board and must be set for the required operating conditions before using the board. The functions of these link options are described in detail in Table 2.

## SETUP CONDITIONS

Take care before applying power and signals to the evaluation board to ensure that all link positions are as required by the operating mode. There are two modes in which to operate the evaluation board. The evaluation board can be operated in SDP controlled mode to be used with the SDP board, or the evaluation board can be used in standalone mode.

Table 2. Link Functions

| Link Number | Option | Default Position |
| - | - | - |
| LK1 | This link selects theV DD source for the AD5593R. Position A selects the internal voltage source (5V_VDD) from the ADP3331. Position B selects an external supply voltage (EXT_VDD). | A |
| LK2, LK4 to LK9, LK20 | These links connect a 100 kΩ pull-down resistor from the I/Ox pins to AGND.When a link is removed, the level of associated pin is determined by the configuration of the AD5593R. | Inserted |
| LK3 | This link selects the reference source for the AD5593R. Position A selects the on-board 2.5V reference as the reference source. Position B selects an off board voltage reference via the EXT_REF connector. This option should also be selected if the internal reference is to be used. | A |
| LK11 | This link selects the source of theV LOGIC supply for the AD5593R. Position A selects the 3.3V supply from the SDP board. Position B selects theV LOGIC supply from Connector J1. Position C selects theV DD supply determined by LK1. | A |

Table 2 shows the default positions in which the links are set when the evaluation board is packaged. When the board is shipped, it is assumed that you are going to operate the evaluation board with the SDP board (SDP controlled mode).

## EVALUATION BOARD CIRCUITRY

The AD5593R evaluation board allows the function and performance of the AD5593R to be easily tested. The evaluation board contains two voltage regulators, which generate the analog and digital power supplies and also power the SDP board if it is connected. The two regulators are powered via a 6 V supply attached to Connector J3. Alternatively, a separate supply can be attached via Connector J2. An optional VLOGIC supply can be connected to J1 if required.

Control of the AD5593R is typically performed by the SDP board, which is attached to J4. The SDP board allows the software provided with the kit to be to used configure the AD5593R and write/read data to/from the AD5593R.

When the SDP is not required, the control signals can be applied to the AD5593R by connecting them to the relevant pins on Connector J5.

In addition to the on-chip reference of the AD5593R an external, 2.5 V reference is also provided and can be connected to the AD5593R reference input/output pin (VREF) using LK3.

## HOW TO USE THE SOFTWARE

## STARTING THE SOFTWARE

To run the program, do the following:

3. Connect the evaluation board to the SDP board, and connect the USB cable between the SDP board and the PC.
4. Power the SDP board and evaluation board by connecting 6 V to the J3 connector.
5. Click Start &gt; All Programs &gt; Analog Devices &gt; AD5593R &gt; AD5593R Evaluation Software . When the software connects to the evaluation board, the message shown in Figure 3 displays.

Figure 3. Connection Message

<!-- image -->

If the SDP board is not connected to the USB port when the software is launched, a connectivity error displays (see Figure 4). Simply connect the evaluation board to the USB port of the PC, wait a few seconds, click Rescan , and follow the instructions.

Figure 4. Connectivity Error

<!-- image -->

Figure 6. Main Window, Block Diagram Tab

<!-- image -->

Rev. 0 | Page 8 of 14

Alternatively, the software can be used without an evaluation board. The software runs in simulation mode displaying expected outputs based on the input data. When the software runs, the user is first prompted to configure the AD5593R I/O pins as shown in Figure 5. The main window of the AD5593R evaluation software then opens, as shown in Figure 6. The user can click on the block diagram to access the DAC, ADC, and GPIO functions as well as other options such as enabling the internal reference.

Figure 5. Configuration Menu

<!-- image -->

## DAC TAB

The DAC tab (see Figure 7) gives the user access to the DAC functions. Each DAC has its own numeric control where a value can be loaded to the appropriate DAC. Clicking Update DAC Registers will load the data appropriately as determined by the setting of the LDAC Mode control box.

## ADC TAB

The ADC tab (see Figure 8) allows the user to select ADC channels on which to perform conversions. The REPEAT SEQUENCE checkbox should be set to take multiple samples. The user can select the number of samples per channel and the sample frequency. Clicking Take Samples will program the AD5593R for the desired sequence and take the appropriate number of samples. The data collected from the AD5593R is split into separate channels and displayed on the graph as a voltage. The user has the option to save the data to a comma delimited spreadsheet file.

Figure 7. DAC Tab

<!-- image -->

Figure 8. ADC Tab

<!-- image -->

## GPIO TAB

The GPIO tab allows the user to set the output levels for pins set as general-purpose outputs and read the levels of pins set as general-purpose inputs (see Figure 9).

## SIMPLE CONTROLS TAB

The Simple Controls tab allows the user to enter 24-bit values directly into the Write Array control. The 24-bit values are configured as the Pointer Byte followed by the most significant and least significant bytes respectively (see Figure 10).

These values can then be written to the AD5593R by clicking the Write Data button. Data can be read from the AD5593R registers using the Read Data button. The pointer byte determines which register is to be read and the data appears in the Read Array numeric indicator.

Any commands sent to the AD5593R that change the configuration of the AD5593R will not be reflected in the other tabs.

Figure 9. GPIO Tab

<!-- image -->

Figure 10. Simple Controls Tab

<!-- image -->

Rev. 0 | Page 10 of 14

## EVALUATION BOARD SCHEMATICS

Figure 11. AD5593R Schematic (Page 1 of 2)

<!-- image -->

Rev. 0 | Page 11 of 14

Figure 12. AD5593R Schematic (Page 2 of 2)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 3.

| Qty | Reference Designator | Description | Supplier/Part Number 1 |
| - | - | - | - |
| 7 | C1, C3, C5, C7, C8, C16, C20 | Capacitor, Case A, 10 µF, 10V | FEC 197-130 |
| 7 | C2, C4, C6, C11, C12, C15, C21 | Capacitor, 100 nF, 50V, 0603 | FEC 8820023 |
| 8 | C9, C10, C13, C17 to C19, C22, C23 | 0603 capacitor location | Do not insert |
| 1 | C14 | Capacitor, 0603, 1 µF, 10V | FEC 318-8840 |
| 1 | EXT_REF | Straight PCB mount SMB jack, 50Ω | FEC 1206013 |
| 1 | GL1 | Copper short | N/A |
| 8 | I/O0 to I/O7 | 50 Ωstraight SMB jack | FEC 1111349 |
| 3 | J1 to J3 | 2-pin terminal block (5 mmpitch) | FEC 151789 |
| 1 | J4 | 120-way female connector, 0.6 mmpitch | FEC 1324660 or Digi-Key H1219-ND |
| 1 | J5 | 10 pin (2 × 5) 0.1" pitch SMT header | FEC 1022244 (36-pin strip) |
| 1 | L1 | Ferrite bead | Digi-Key 490-1024-1-ND |
| 1 | LK1 | 4-pin (2 × 2) 0.1" header and shorting block | FEC 1022244 and FEC 150-411 (36-pin strip) |
| 8 | LK2, LK4 to LK9, LK20 | 2-pin (0.1" pitch) header and shorting shunt | FEC 1022247 and FEC 150-411 |
| 1 | LK3 | Jumper block using 3-pin SIP header | FEC 1022248 and FEC 150410 |
| 1 | LK11 | 3-way link option, insert 0 Ωin Position B | FEC 9331662 |
| 1 | R1 | Resistor 300 kΩ 1/10W1%0603 | Digi-Key 541-300KHCT-ND |
| 1 | R2 | Resistor, 1 MΩ, 1%, 0.063 W, 0603 | Digi-Key RMCF1/161MFRCT-ND |
| 1 | R3 | Resistor, 1.5 Ω, 5%, 0.063 W, 0603 | FEC 9331832 |
| 9 | R4, R6, R8, R10, R13, R15, R16, R20, R22 | 0603 resistor location | Do not insert |
| 13 | R5, R7, R9, R12, R14, R17 to R19, R21, R23, R24, R26, R27 | Resistor, 0603 100 kΩ,0.063 W, 1% | FEC 9330402 |
| 1 | R11 | Resistor, 0805 0.0Ω | FEC 9333681 |
| 1 | R25 | Resistor, 0603 2.2 kΩ, 0.063 W, 1% | FEC 9330810 |
| 9 | T00 to T07, TVREF | Red testpoint | FEC 8731144 (pack) |
| 1 | U1 | High accuracy, low quiescent current, LDO | ADP3331ARTZ |
| 1 | U2 | 32K I 2 C serial EEPROM | FEC 1331330 |
| 1 | U3 | +5V fixed, adjustable voltage regulator | ADP3367ARZ |
| 1 | U4 | Ultralow noise XFET voltage references | ADR431ARZ |
| 1 | U5 | 12-bit configurable ADC/DAC | AD5593RBRUZ |
| 2 | Screw1, Screw2 | Screw, cheese, nylon, M3X10, PK100 | FEC 7070597 |
| 2 | Nut1, Nut2 | Nut/washer, nylon, M3, PK100 | FEC 7061857 |

1 FEC is Farnell Electronics Components.

UG-756

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG12635-0-9/14(0)

<!-- image -->