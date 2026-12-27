<!-- lastmod 2015-09-24 -->
<!-- image -->

## Evaluation Board User Guide UG-861

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the AD8147/AD8148 Triple Differential Drivers for Wideband Video

## FEATURES

Full featured evaluation board for the AD8147/AD8148 Uses VGA as input and Cat-5 as output Single 5 V or dual ±2.5 V/±5 V operation

## EVALUATION KIT CONTENTS

AD8147-EVALZ/AD8148-EVALZ evaluation board Instruction guide for user guide download

## EQUIPMENT NEEDED

Signal source or video pattern generator and signal analyzer Power supply options: +5 V/1 A, ±2.5 V/1 A, or ±5 V/1 A Female to male VGA cable for input

Cat-5 cable for output

## GENERAL DESCRIPTION

The AD8147/AD8148 are high speed triple, differential or single-ended input to differential output drivers. The AD8147 has a fixed gain of 2, and the AD8148 has a fixed gain of 4. The AD8147 and AD8148 devices are designed for the highest resolution component video signals but can be used for any type of analog signals or high speed data transmission over either a Category 5 UTP (Cat-5) cable or differential printed circuit board (PCB) transmission lines.

These drivers can be used with the AD8145 triple, differential to single-ended receiver, and the AD8117 crosspoint switch, to produce a video distribution system capable of supporting UXGA or 1080p signals.

Manufactured on the Analog Devices, Inc., second generation XFCB bipolar process, the drivers have large signal bandwidths of 700 MHz and fast slew rates. They have an internal commonmode feedback feature that provides output amplitude and phase matching that is balanced to -60 dB at 50 MHz, suppressing even order harmonics and minimizing radiated electromagnetic interference (EMI).

Both the AD8147 and AD8148 encode vertical and horizontal sync signals on the common-mode voltages of the outputs. All outputs can be independently set to low voltage states to be used with series diodes for line isolation, allowing easy, differential multiplexing over the same twisted pair cable.

The AD8147/AD8148 are available in a 24-lead LFCSP and operate over a temperature range of -40°C to +85°C.

This user guide provides all supporting documents for evaluating the AD8147/AD8148. Consult the AD8147 and AD8148 data sheets, which provide additional information, when working with the evaluation board.

## EVALUATION BOARD PHOTOGRAPH AND BLOCK DIAGRAM

Figure 1.

<!-- image -->

13362-001

## UG-861

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Evaluation Kit Contents................................................................... |
| Equipment Needed........................................................................... |
| General Description......................................................................... |
| Evaluation Board Photograph and Block Diagram...................... |
| Revision History ............................................................................... |
| Evaluation Board Hardware............................................................ |

Introduction .................................................................................. 3

## REVISION HISTORY

9/15-Revision 0: Initial Version

| Power Supply..................................................................................3 |
| - |
| Analog Inputs ................................................................................3 |
| Analog Output...............................................................................3 |
| Output Pull-Down (OPD) Logic Input......................................3 |
| Quick Start Guide..........................................................................3 |
| Evaluation Board Schematics and Artwork...................................4 |
| Bill of Materials..................................................................................6 |

## EVALUATION BOARD HARDWARE

## INTRODUCTION

The AD8147-EVALZ/AD8148-EVALZ evaluation board allows the user to easily evaluate the AD8147/AD8148 in both single and dual supply operation and through a Cat-5 UTP cable.

Figure 2 shows the typical bench setup used to evaluate the triple differential drivers.

## POWER SUPPLY

This evaluation board requires either a single +5 V or a dual ±2.5 V/±5 V power supply. Connectors J1 and J2 in the evaluation board must be set according to the supply used. If using a ±5 V power supply, follow the connections shown in Figure 2.

## ANALOG INPUTS

Drive the input, P1, with a video pattern generator, a video signal, or any signal source that can provide an input voltage of ±5 V for a ±5 V supply and 0 V to 5 V for single 5 V or ±2.5 V supply.

## ANALOG OUTPUT

The output of the evaluation board, P2, produces differential red (R), green (G), and blue (B) signals that are approximately ±3 V for ±5 V supplies and approximately ±1 V using ±2.5 V supplies. The waveform signal from this output can be checked using a signal analyzer, such as an oscilloscope or a display/monitor.

## OUTPUT PULL-DOWN (OPD) LOGIC INPUT

The OPD pin is a binary input that controls the state of the outputs. Its binary input level is referenced to GND. When the OPD input is driven to its low state, the output is enabled and operates normally. When the OPD input is driven to its high state, the outputs of the drivers are forced to a low voltage, thus presenting high impedance.

<!-- image -->

DC POWER SUPPLY

Figure 2. Typical Evaluation Setup

## QUICK START GUIDE

To begin, take the following steps:

1. Remove the AD8147/AD8148 from the box.
2. Connect +5 V to VS+, -5 V to VS-, and GND to GND (the center pin of P3).
3. Connect a shunt onto the ±5 V or +5 V side of both J1 and J2. Connect another shunt on the opposite side of OPD of J3.
4. Connect a video signal from a monitor/laptop or video pattern generator on P1 (VGA port).

Using the AD8143/AD8145 video receiver, take the following steps:

1. Connect +5 V to VCC, -5 V to VEE, and GND to the center pin of P2 of the AD8143/AD8145 evaluation board.
2. Connect a Cat-5 UTP cable between P2 and P1 of the AD8143/AD8145 evaluation board.
3. Connect an oscilloscope or a display/monitor to J1 of the AD8143/AD8145 evaluation board through a VGA cable.
4. Turn on the power supply. The typical current of VCC/VS+ is 143 mA; the typical current of VEE/VS- is -122 mA.
5. The output must produce the same signal as the input.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 3. Evaluation Board Schematic

<!-- image -->

Figure 4. AD8147-EVALZ/AD8148-EVALZ Evaluation Board, Front Side

<!-- image -->

13362-003

13362-005

Figure 5. AD8147-EVALZ/AD8148-EVALZ Evaluation Board, Rear Side

<!-- image -->

## BILL OF MATERIALS

Table 1.

| Item | Qty | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 6 | R23, R25, R27, R29, R31, R33 | Resistor, standard thick film chip, R0402, 442Ω | Vishay | CRCW0402442RFKED |
| 2 | 6 | R24, R26, R28, R30, R32, R34 | 487Ω | Bourns | CR0402-FX-4870GLF |
| 3 | 6 | C1, C3, C5, C7, C9, C11 | 30 pF | Murata | GRM1555C1H300FA01D |
| 4 | 6 | C2, C4, C6, C8, C10, C12 | Capacitor, ceramic chip mono, C0G, 0402, 18 pF | Murata | GJM1555C1H180JB01 |
| 5 | 3 | R9, R12, R19 | Resistor, precision thick film chip, R0402, 82.5Ω | Panasonic | ERJ-2RKF82R5X |
| 6 | 3 | R5, R10, R11 | Precision thick film chip, R0402, 39.2Ω | Panasonic | ERJ-2RKF39R2X |
| 7 | 1 | R21 | 316Ω | Vishay | CRCW0402316RFKED |
| 8 | 1 | R22 | Resistor, standard thick film chip, R0402, 2.87 kΩ | Vishay | CRCW04022K87FKED |
| 9 | 9 | C13 to C21 | Capacitor, ceramic chip, X8R, C0402 0.01 μF | TDK | C1005X8R1E103K |
| 10 | 2 | C1, C2 | Capacitor, tantalum,C3528,10μF | AVX | TAJB106K016R |
| 11 | 3 | J1 to J3 | Connector-PCB header, 2.54 mm, 3 position vertical | Molex | 22-03-2031 |
| 12 | 1 | P3 | Connector-PCB header, friction lock, 3 position | Molex | 22-11-2032 |
| 13 | 1 | P1 | D-sub connector plug, male pins, 15 position through hole, right angle solder | TE Connectivity | 5749767-1 |
| 14 | 1 | P2 | Connector-PCB unfiltered modification jack | TE Connectivity | RJ45-8X |
| 15 | 1 | R20 | Resistor, variable, 3/8'square top, adjustable, 1k | Bourns | 3299W-1-102LF |
| 16 | 1 | U1 | Analog Devices IC triple differential driver for wideband video | Analog Devices | AD8147ACPZ/AD8148ACPZ |
| 17 | 2 | R1, R3 | Resistor, precision thick film chip, R0402, 301Ω | Panasonic | ERJ-2RKF3010X |
| 18 | 2 | CR1, CR2 | Diode surface mount, fast switching array | Diodes Incorporated | BAS16TW-7-F |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG13362-0-9/15(0)

<!-- image -->