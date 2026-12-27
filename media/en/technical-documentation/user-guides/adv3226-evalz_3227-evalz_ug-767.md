<!-- lastmod 2015-03-11 -->
<!-- image -->

## ADV3226-EVALZ/ADV3227-EVALZ User Guide

UG-767

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADV3226/ADV3227 Analog Crosspoint Switches

## FEATURES

Full-featured evaluation board for the ADV3226/ADV3227 On-board USB port for inputs and outputs control ±5 V operation

## EVALUATION KIT CONTENTS

ADV3226-EVALZ/ADV3227-EVALZ evaluation board Instruction guide for software download

## EQUIPMENT NEEDED

Signal source or video pattern generator and signal analyzer

Power supplies (5 V/1 A and ±5 V/1 A) PC running Windows XP only Type A to Type B USB 2.0 connector (recommended)

BNC-to-BNC connector for inputs and outputs

## SOFTWARE NEEDED

ADV3226/ADV3227 control software for 16 × 16 switch array

## GENERAL DESCRIPTION

The ADV3226/ADV3227 are high speed, 16 × 16 analog crosspoint switch matrices. They offer a -3 dB signal bandwidth of greater than 750 MHz and channel switch times of less than 20 ns with 1% settling.

The ADV3226/ADV3227 include 16 independent output buffers that can be placed into a high impedance state for paralleling crosspoint outputs to prevent off channels from loading the output bus. The ADV3226 has a gain of +1 and the ADV3227 has a gain of +2. They both operate on voltage supplies of ±5 V while consuming only 118 mA (ADV3226) or 133 mA (ADV3227) of idle current. Channel switching is performed via a serial digital control that can accommodate the daisy chaining of several devices or via a parallel control to allow updating of an individual output without reprogramming the entire array.

The ADV3226/ADV3227 are available in 100-lead LFCSP packages over the extended industrial temperature range of -40°C to +85°C. Some applications of these analog crosspoint switches include routing high speed video signals (NTSC, PAL, SECAM, YUV, RGB, MPEG, and wavelet), data communications, and telecommunications.

This user guide provides all of the supporting documents and software for the evaluation of the ADV3226/ADV3227. Full specifications on the ADV3226/ADV3227 are available in the product data sheet, which should be consulted in conjunction with this user guide when working with the evaluation board.

## UG-767

## TABLE OF CONTENTS

Features .............................................................................................. 1

Evaluation Kit Contents  ................................................................... 1

Equipment Needed ........................................................................... 1

Software Needed ............................................................................... 1

General Description ......................................................................... 1

Revision History ............................................................................... 2

Evaluation Board Photograph and Block Diagram...................... 3

Evaluation Board Hardware ............................................................ 4

Introduction .................................................................................. 4

## REVISION HISTORY

1/15-Revision 0: Initial Version ADV3226-EVALZ/ADV3227-EVALZ User Guide

| Power Supply..................................................................................4 |
| - |
| Analog Inputs.................................................................................4 |
| Analog Outputs .............................................................................4 |
| Thru Cal .........................................................................................4 |
| Evaluation Board Control Software................................................5 |
| Installing the Evaluation Software ..............................................5 |
| Evaluation Board Schematics and Artwork...................................6 |
| Ordering Information.................................................................... 10 |
| Bill of Materials........................................................................... 10 |

## EVALUATION BOARD PHOTOGRAPH AND BLOCK DIAGRAM

Figure 1.

<!-- image -->

## EVALUATION BOARD HARDWARE

## INTRODUCTION

The ADV3226-EVALZ/ADV3227-EVALZ evaluation board allows the user to easily evaluate the ADV3226/ADV3227 in their various modes and configurations. Figure 2 shows the typical bench setup used to evaluate the two analog crosspoint switches.

## POWER SUPPLY

This evaluation board requires a typical ±5 V power supply for the analog circuitry and a 5 V single supply for the digital circuitry. Connect the supplies as shown in Figure 2.

## ANALOG INPUTS

Drive any or all of the inputs, IN00 to IN15, with a waveform generator, a video pattern generator, or any signal source that can provide an input voltage between ±3 V for the ADV3226 and ±1.5 V for the ADV3227. Half of the inputs are 50 Ω terminated, and the other half are 75 Ω.

## ANALOG OUTPUTS

The 16 outputs, terminated with 75 Ω, of this evaluation board can be disabled simultaneously using the RESET button. The waveform signal from each or from all of the outputs can be checked using a signal analyzer such as an oscilloscope or television.

## THRU CAL

Printed circuit board (PCB) traces contribute errors in the system such as crosstalk, impedance mismatch, and reflection. To remove these errors, a response calibration method that uses a thru is used in this evaluation board. This thru cal is used primarily in network analyzers to compare the trace between J2 and J4 and the trace between J1 and J3 (which are the references, shown in the yellow boxes in Figure 2) to the PCB traces from and to the DUT. If there are errors or mismatch measured, they are corrected by the network analyzer.

<!-- image -->

## EVALUATION BOARD CONTROL SOFTWARE

This evaluation board is configured with a USB friendly interface to allow programmability of the ADV3226/ADV3227 registers.

Parallel and serial programming using the P1 and P3 connectors on the evaluation board is also possible. For more information on these two programming modes, see the ADV3226/ADV3227 data sheet.

## INSTALLING THE EVALUATION SOFTWARE

The following instructions describe the procedure to install the control software onto a Windows® PC running an XP operating system only.

Note that the software can be installed in other operating systems, such as Windows 7 or Windows 8; however, any commands by the user in the GUI are not read, and a dialog box appears as shown in Figure 3. The same dialog box appears when the software is activated but the USB connector is not connected to the evaluation board.

<!-- image -->

12710-003

Figure 3. Dialog Box Displaying an Error Message

To install the software, take the following steps:

1. Download the control software for the ADV3226/ADV3227 at ez.analog.com/docs/DOC-11380.
2. Extract the .zip file and open or run the .exe file. The graphic user interface (GUI) for the ADV3226/ADV3227 appears as shown in Figure 4. By default, all inputs and outputs are disabled even though an input signal is present at the input port of the evaluation board.

12710-004

Figure 4. GUI Window for ADV3226/ADV3227

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

PINS

VDD/VS S

ADJACEN T

BETWEE N

PLAC E

3M3314-2002

Figure 5. Serial, Parallel, and USB Interface Circuitry on the Evaluation Board

<!-- image -->

Figure 6. Device Under Test (DUT) Schematic on the Evaluation Board Rev. 0 | Page 7 of 11

<!-- image -->

12710-007

Figure 7. Decoupling Network on the Evaluation Board

<!-- image -->

Figure 8. ADV3226-EVALZ/ADV3227-EVALZ Evaluation Board, Top View

<!-- image -->

Figure 9. ADV3226-EVALZ/ADV3227-EVALZ Evaluation Board, Bottom View

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 1.

| Qty | Location | Description | Value | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 21 | A0toA3,D0toD4, CEB, CLK, AGND, AVCC, AVEE,DVCC, AGND1, DATAIN, RESETB, DATAOUT, | Connector, PCB, pin, Vector | K24AW.EYELETT15.23 | Vector | K24AW.EYELETT15.23 |
| 4 | AGND_B, AVCC_B, AVEE_B, DVCC_B | Connector, PCB, banana jack, uninsulated, STD (version 2 footprint) | 108-0740-001 | Johnson | 108-0740-001 |
| 3 | C1, C2, C4 | Capacitor, ceramic,Y5V | 0.1 µF | Panasonic | ECJ-1VF1H104Z |
| 32 | C10, C11, C13, C16, C19, C22, C25, C28, C31, C34, C37, C40, C43, C46, C49, C52, C55, C58, C61, C64, C67, C70, C72, C74, | Capacitor, ceramic | 0.01 µF | Panasonic | ECU-E1C103KBQ |
| 20 | C12, C15, C18, C21, C24, C27, C30, C33, C36, C39, C42, C45, C48, C51, C54, C57, | Capacitor, ceramic, X7R | 0.1 µF | Panasonic | ECY-29RE104KV |
| 26 | C14, C17, C20, C23, C26, C29, C32, C35, C38, C41, C44, C47, C50, C53, C56, C59, C62, C65, C68, C71, C73, C76, C79, C83, | Capacitor, ceramic | 1000 pF | Panasonic | ECU-E1E102KBQ |
| 2 | C3, C5 | Capacitor, ceramic, X7R | 10000 pF | Panasonic | ECU-V1H103KBV |
| 1 | C6 | Capacitor, ceramic, NP0 | 0.47 µF | Panasonic | ECJ-1VF1C474R |
| 2 | C7, C8 | Capacitor, ceramic | 22 pF | Phycomp | 0402CG220J9B200 |
| 1 | C9 | Capacitor, tantalum, chip | 10 µF | Avx | TPSD106K035R0125 |
| 3 | CR1 to CR3 | Diode, SMD, LED | CMD67-21VGC/TR8 (green) | Chicago Mini Lamp | CMD67-21VGC/TR8 |
| 1 | DUT1 | Generic, LFCSP100_12X12-6_ 9X6_9 footprint chip | GEN_LFCSP100_ 12X12-6_9X6_9 | Not applicable | GEN_LFCSP100_ 12X12-6_9X6_9 |
| 36 | J1 to J36 | Connector, PCB, coaxial, BNC, straight | STETCOJ01001A1944 | Stetco | J01001A1944 |
| 1 | P1 | Connector, PCB, header, SHRD, straight, 14P, male | 3M3314-2002 | 3M | 3314-2002 |
| 3 | P2, P5, P6 | Connector, PCB, Berg, jumper, straight, male, 2P | BERG69157-102 | Berg | 69157-102 |
| 1 | P3 | Connector, PCB, Berg header, straight, male, 6P | SAMTECTSW10608GS6PIN | Samtec | TSW-106-08-G-S |
| 1 | P4 | Connector, PCB, USB, Type B, R/A, thru hole | 4-1734376-8 | AMPBrand | 4-1734376-8 |
| 6 | R1 to R5, R11 | Resistor, film, SMD, 0402 | 0Ω | Panasonic | ERJ-2GE0R00X |
| 4 1 | R6 to R8, R10 | Resistor, precision, thick film chip, R0402 | 10 kΩ | (Phycomp) Panasonic | ERJ-2RKF1002X |
|  |  | Resistor, film, SMD, 0603 | 2 kΩ | Yageo | 9C06031A2001FKHFT |
| 8 | R12 R13 to R17, R19, R21, R22 | Resistor, precision, thick film chip, R0402 |  |  | ERJ-2RKF49R9X |
| 8 | R35,R37,R39toR44 | Resistor, precision, thick film chip, R0402 | 49.9Ω 75Ω | Panasonic Panasonic | ERJ-2RKF75R0X |

| Qty | Location | Description | Value | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | R9 | Resistor, precision, thick film chip, R0402 | 1MΩ | Panasonic | ERJ-3EKF1004V |
| 1 | RESET | Switch, SPST, ST, pushbutton | TP11SH9CBE | C&K Components | TP11SH9CBE |
| 2 | RN1 to RN4 | Resistor, network, 8-pin/4-resistor, surface mount | 22Ω | CTS | 742C083220JCT |
| 1 | U1 | IC, other, high performance USB microcontrollers | PIC18F4550-I/PT | Microchip Technology | PIC18F4550-I/PT |
| 1 | VUSB | Connector, PCB, test point, red | Red | Components Corporation | TP-104-01-02 |
| 1 | Y1 | IC, crystal oscillator | 20.000MHz | ECS | ECS-200-20-18 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG12710-0-1/15(0)

<!-- image -->