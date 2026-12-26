<!-- lastmod 2015-09-10 -->
<!-- image -->

## AD8143-EVALZ/AD8145-EVALZ User Guide UG-862

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the AD8143/AD8145 High Speed, Triple Differential Receivers with Comparators

## FEATURES

Full featured evaluation board for the AD8143/AD8145 Uses Cat-5 or SMA as inputs and VGA or SMA as outputs ±5 V operation

## EVALUATION KIT CONTENTS

AD8143-EVALZ/AD8145-EVALZ evaluation board Instruction guide for user guide download

## EQUIPMENT NEEDED

Signal source or video pattern generator and signal analyzer Power supply: ±5 V/1 A Cat-5 cable or SMA to SMA cable for inputs Male to male VGA cable or SMA to SMA cable for outputs Display or monitor

## GENERAL DESCRIPTION

The AD8143 and AD8145 are triple, low cost, differential to single-ended receivers, specifically designed for receiving red, green, and blue (RGB) signals over a twisted pair cable or differential printed circuit board (PCB) traces. These products can also receive any type of analog signal or high speed data transmission. Two auxiliary comparators with hysteresis are provided on both products to decode video sync signals encoded on the received common-mode voltages. These comparators receive digital signals or can be used as general-purpose comparators.

The AD8143 and AD8145 can be used in conjunction with the AD8133 and AD8134 triple differential drivers to provide a complete, low cost solution for RGB signals over Category-5 (Cat-5) UTP cable applications, including keyboards, videos, and mouses (KVM).

The excellent common-mode rejection of both the AD8143 and AD8145 allows the use of low cost, unshielded, twisted pair cables in noisy environments.

The AD8143 has a wide power supply range from single +5 V supply to ±12 V, which allows a wide common-mode range. The wide common-mode input range of the AD8143 maintains signal integrity in systems where the ground potential is a few volts different between the driver and receiver ends without using isolation transformers. The AD8143 is stable at a gain of 1. Closedloop gain is easily set using external resistors.

The AD8145 can be configured for a differential to single-ended gain of 1 or 2 by connecting the GAIN\_x pin of each channel to the respective output (gain = 1), or by connecting it to a reference voltage (gain = 2), which is normally grounded. On the AD8145, a REF\_x input is provided on each channel that allows designers to level shift the output signals.

Both the AD8143 and AD8145 are available in a 5 mm × 5 mm, 32-lead LFCSP. The AD8143 is rated to work over the extended industrial temperature range of -40°C to +85°C, while the AD8145 can work over the extended industrial temperature range of -40°C to +105°C. Only the AD8145 has an automotive grade version that is qualified for use in automotive applications.

This user guide provides the supporting documents for the evaluation of the AD8143/AD8145. Consult the AD8143 and AD8145 data sheets, which provide additional information, when working with the evaluation board.

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Photograph and Block Diagram...................... 3 |
| Evaluation Board Hardware............................................................ 4 |
| Introduction.................................................................................. 4 |

## REVISION HISTORY

9/15-Revision 0: Initial Version

| Power Supply..................................................................................4 |
| - |
| Analog Inputs.................................................................................4 |
| Analog Output...............................................................................4 |
| DIS/PD Logic Input ......................................................................4 |
| Quick Start Guide..........................................................................4 |
| Evaluation Board Schematics and Artwork...................................6 |
| Bill of Materials..................................................................................8 |

## EVALUATION BOARD PHOTOGRAPH AND BLOCK DIAGRAM

Figure 1.

<!-- image -->

13363-001

## EVALUATION BOARD HARDWARE INTRODUCTION

The AD8143-EVALZ/AD8145-EVALZ evaluation board allows the user to evaluate the AD8143/AD8145 using both SMA and UTP cables. Figure 2 shows the typical bench setup used to evaluate the triple differential receivers with comparators.

## POWER SUPPLY

This evaluation board requires a typical ±12 V power supply for testing the AD8143 and a ±5 V power supply for testing the AD8145. Both the AD8143 and AD8145 need a minimum power supply of 4.5 V . Connect the supplies as shown in Figure 2.

## ANALOG INPUTS

Drive the inputs, either the SMA inputs (INPB, INNB, INPG, INNG, INPR, and INNR) or the Cat-5 UTP input (P1), with a waveform generator, a video pattern generator, or a signal source from a video driver.

## ANALOG OUTPUT

For RLOAD = 150 Ω, either the SMA outputs (OUTB, OUTG, and OUTR) or the VGA output (J1) of this evaluation board produce a voltage of approximately ±3.5 V for both the AD8143 and the AD8145. Check the waveform signal from this output using a signal analyzer, such as an oscilloscope or a display/monitor.

## DIS/PD LOGIC INPUT

Pin DIS/PD, represented by SW1, is a logic input used to reduce power consumption when either the AD8143 or the AD8145 is not in use and does not place the output in a high-Z state when asserted. Enable the AD8143 and AD8145 by pulling SW1 to the positive supply.

## QUICK START GUIDE

To begin, take the following steps:

1. Remove the AD8143/AD8145 from the box.
2. Connect +5 V to VCC, -5 V to VEE, and GND to the center pin of P2.

Using the AD8147/AD8148 video driver as input, take the following steps:

1. Connect +5 V to VS+, -5 V to VS-, and GND to the center pin of P3 of the AD8147/AD8148 evaluation board.
2. Connect a video signal from a monitor/laptop or video pattern generator via the VGA port (P1 of the AD8147/ AD8148 evaluation board).
3. Connect a Cat-5 UTP cable between P2 of the AD8147/ AD8148 evaluation board and P1 of the AD8143/AD8145 evaluation board.
4. Connect a VGA cable between the J1 connector of the AD8143/AD8145 evaluation board and the output monitor to see the video output signal.
5. Turn on the power supply with ±5 V. The typical current of VCC/VS+ is 143 mA, and VEE/VS- is -122 mA.

Using a different analog signal as an input signal, take the following steps:

1. Connect a differential input signal that is typically ±2.5 V in INPB and INNB, INPG and INNG, or INPR and INNR through the SMA to SMA connector between a signal generator or video pattern generator and the differential inputs.
2. Connect an oscilloscope or a display/monitor to J1 through the VGA connector.
3. Turn on the power supply with ±5 V.
4. Turn on the input source. J1 must produce the signal from the inputs depending on the configured gain.

Figure 2. Typical AD8143-EVALZ/AD8145-EVALZ Evaluation Board Setup

<!-- image -->

13363-002

AGND

Figure 3. AD8143-EVALZ/AD8145-EVALZ Evaluation Board Schematic

<!-- image -->

<!-- image -->

Figure 4. AD8143-EVALZ/AD8145-EVALZ Evaluation Board, Front View

<!-- image -->

13363-005

Figure 5. AD8143-EVALZ/AD8145-EVALZ Evaluation Board, Rear View

## BILL OF MATERIALS

Table 1. AD8143 Bill of Materials

| Item | Qty | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 19 | R6, R7, R18, R24, R29, R32 to R35, R39, R41 to R46, R51, R57, R58 | 0, R0402 | Multicomp | 0402WGF0000TCE |
| 2 | 3 | R1, R20, R22 | 75, R0402 | Panasonic | ERJ-2RKF75R0X |
| 3 | 5 | R36, R37, R48, R49, R52 | 1k, R0402 | Panasonic | ERJ-2RKF1001X |
| 4 | 2 | R30, R31 | 30.1, R0402 | Panasonic | ERJ-2RKF30R1X |
| 5 | 6 | R2 to R5, R12, R13 | 49.9, R0402 | Panasonic | ERJ-2RKF49R9X |
| 6 | 1 | R50 | 475, R0402 | Panasonic | ERJ-2RKF4750X |
| 7 | 2 | C1, C2 | 10 μF, 3528 | AVX | TAJB106K020RNJ |
| 8 | 4 | C3, C5, C7, C8 | 0.1 μF, C0402 | Murata | GRM155R71C104KA88D |
| 9 | 3 | C4, C11, C12 | 0.01 μF, C0402 | TDK | C1005X8R1E103K |
| 10 | 2 | C10, C13 | 47 pF, C0402 | Murata | GCM1555C1H470JZ13D |
| 11 | 1 | Z1 | AD8143, 32CSP5X5 | Analog Devices, Inc. | AD8143ACPZ |
| 12 | 13 | CINMA, CINMB, CINPA, CINPB, INMB, INMG, INMR, INPB, INPG, INPR, OUTB, OUTG, OUTR | SMACONRAA1, SMASMT | Rosenberger | 32K243-40ML5 |
| 13 | 4 | GND1 to GND4 | Test point, TP1 | Keystone Electronics Corp. | 5006 |
| 14 | 1 | J1 | CON15_FEM, CONN_A012 | TE Connectivity | 1-1734530-1 |
| 15 | 1 | P1 | RJ45 | TE Connectivity | RJ45-8X |
| 16 | 1 | P2 | 3-pin | Molex | 22-11-2032 |
| 17 | 1 | SW1 | SIP3 | Molex | 22-03-2031 |
| 18 | 1 | VCC | Test point, TP1 | Keystone Electronics Corp. | 5000 |
| 19 | 1 | VEE | Test point, TP1 | Keystone Electronics Corp. | 5004 |
| 20 | 4 | C6, C9, C14, C15 | Variable, C0402 | Do not insert | Do not insert |
| 21 | 1 | CR1 | MAZ80470, SC76 |  |  |
| 22 | 17 | R8 to R11, R21, R25 to R28, R38, R47, R53, R55, R56, R59 to R62 | Variable, R0402 | Do not insert | Do not insert |
| 23 | 3 | R14, R19, R23 | Variable, 3299W | Do not insert | Do not insert |
| 24 | 4 | R15 to R17, R40 | 499, R0402 | Panasonic | ERJ-2RKF4990X |
| 25 | 1 | R54 | R0402 | Do not insert | Do not insert |
| 26 | 2 | R63, R64 | 0, R0402 | Multicomp | 0402WGF0000TCE |
| 27 | 1 | Z2 | NL27WZ16, SOT23_6 | ONSemiconductor | NL27WZ16DFT2G |

Table 2. AD8145 Bill of Materials

| Item | Qty | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 22 | R6, R7, R15, R18, R24, R29 to R35, R39, R41 to R46, R63, R64, R51 | 0, R0402 | Multicomp | 0402WGF0000TCE |
| 2 | 3 | R1, R20, R22 | 75, R0402 | Panasonic | ERJ-2RKF75R0X |
| 3 | 4 | R36, R37, R48,R49 | 1k, R0402 | Panasonic | ERJ-2RKF1001X |
| 4 | 2 | R57, R58 | 30.1, R0402 | Panasonic | ERJ-2RKF30R1X |
| 5 | 6 | R2 to R5, R12, R13 | 49.9, R0402 | Panasonic | ERJ-2RKF49R9X |
| 6 | 1 | R50 | 475, R0402 | Panasonic | ERJ-2RKF4750X |
| 7 | 2 | C1, C2 | 10 μF, 3528 | AVX | TAJB106K020RNJ |
| 8 | 2 | C3, C5 | 0.1 μF, C0402 | Murata | GRM155R71C104KA88D |
| 9 | 2 | C11, C12 | 0.01 μF, C0402 | TDK | C1005X8R1E103K |
| 10 | 2 | C10, C13 | 47 pF, C0402 | Murata | GCM1555C1H470JZ13D |
| 11 | 1 | Z1 | AD8145, 32CSP5X5 | Analog Devices | AD8145ACPZ |
| 12 | 13 | CINMA, CINMB, CINPA, CINPB, INMB, INMG, INMR, INPB, INPG, INPR, OUTB, OUTG, OUTR | SMACONRAA1, SMASMT | Rosenberger | 32K243-40ML5 |
| 13 | 4 | GND1 to GND4 | Test point, TP1 | Keystone Electronics Corp. | 5006 |
| 14 | 1 | J1 | CON15_FEM, CONN_A012 | TE Connectivity | 1-1734530-1 |
| 15 | 1 | P1 | RJ45 | TE Connectivity | RJ45-8X |
| 16 | 1 | P2 | 3-pin | Molex | 22-11-2032 |
| 17 | 1 | SW1 | SIP3 | Molex | 22-03-2031 |
| 18 | 1 | VCC | Test point, TP1 | Keystone Electronics Corp. | 5000 |
| 19 | 1 | VEE | Test point, TP1 | Keystone Electronics Corp. | 5004 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG13363-0-9/15(0)

<!-- image -->