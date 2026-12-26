<!-- lastmod 2019-11-06 -->
<!-- image -->

## ADMV7320-EVALZ User Guide UG-1597

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADMV7320 81 GHz to 86 GHz, E-Band Upconverter SiP

## FEATURES

Simple power-up with on-board LDO regulators Gain tuning and device bias adjustment with potentiometers Option to bypass LDO regulators with connector jumpers

## EVALUATION KIT CONTENTS

ADMV7320-EVALZ Connector jumpers

## EQUIPMENT NEEDED

+5 V dc and -5 V dc power supplies Baseband signal generator RF signal generator E-band spectrum analyzer WR-12 waveguide

## GENERAL DESCRIPTION

The ADMV7320-EVALZ evaluation board incorporates the ADMV7320 with low dropout (LDO) regulators, potentiometers, and a waveguide back plate to allow quick and easy evaluation of the ADMV7320. The LDO regulators allow the ADMV7320 to be powered on by ±5 V dc supplies. Potentiometers allow gates tuning for various gain range.

## ADMV7320-EVALZ PHOTOGRAPH

Figure 1.

<!-- image -->

The ADMV7320 is a fully integrated system in package (SiP) inphase/quadrature (I/Q) upconverter that operates from 81 GHz to 86 GHz.

For full details, see the ADMV7320 data sheet, which must be consulted and used in conjunction with this user guide when using the ADMV7320-EVALZ.

20887-001

UG-1597

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Evaluation Kit Contents................................................................... | 1 |
| Equipment Needed........................................................................... | 1 |
| ADMV7320-EVALZ Photograph................................................... | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |

## REVISION HISTORY

11/2019-Revision A: Initial Version

<!-- image -->

| Evaulation Board Quick Start Procedures .....................................3 |
| - |
| Gain Tuning Procedure ................................................................4 |
| Evaluation Board Schematics...........................................................5 |
| Ordering Information.......................................................................8 |
| Bill of Materials..............................................................................8 |

## EVAULATION BOARD QUICK START PROCEDURES

The ADMV7320-EVALZ is equipped with LDO regulators to provide drains and gates biases. Only +5 V dc and -5 V dc power supplies are required to power up the chip. Note that the evaluation board is tuned to achieve a typical current level.

To ensure that damage does not occur, use the following sequence to power up:

1. Place jumpers on all pins of the J3 connector.
2. Place jumpers on all pins of the J1 connector, except Pin 1 and Pin 2.
3. Connect the -5 V dc power supply to the N5V test point and ground the supply to the nearest GND test point.
4. Connect the 5 V dc power supply to the P5V test point.
5. Turn on the -5 V dc supply and then turn on the +5 V dc supply.
6. Place jumpers on Pin1 and Pin2 of the J1 connector.
7. Connect VCTRL to the -5 V dc supply for maximum gain.
8. Adjust the dc voltages between -0.2 V and +0.2 V for the TXBB\_IN, TXBB\_IP, TXBB\_QN, and TXBB\_QP ports for LO nulling.

Figure 2. ADMV7320-EVALZ Lab Bench Setup

<!-- image -->

To power down the chip, use the following sequence:

1. Disconnect the -5 V dc supply on VCTRL.
2. Turn off the 5 V dc supply.
3. Turn off the -5 V dc supply.

20887-002

UG-1597

## GAIN TUNING PROCEDURE

Three different mechanisms are available to control the total gain of the transmitter (follow the gain tuning order in Table 1 to achieve the correct gain level for optimal performance).

Table 1. Gain Tuning Summary

| GainTuning Order | Gain Reduction Range (dB) | GainTuning | RecommendedGainTuningVoltage Range (V) |
| - | - | - | - |
| First | 0 to 10 | VGA_VCTRL12 | -5 to -1 |
| Second | 10 to 25 | VGA_VG345 andVGA_VG6 | -2 to 0 |
| Third | 25 to 40 | PA_VG1 | -2 to 0 |

## VGA\_VCTL12

The VGA\_VCTL12 pin is tied to the VCTRL test point. To achieve maximum gain, set the VCTRL test point to the -5 V dc supply. To achieve a gain reduction between 0 dB and 10 dB, adjust the VCTRL test point voltage between -5 V and -1 V (typical minimum gain for variable gain amplifier).

## VGA\_VG345 and VGA\_VG6

If further gain reduction is needed after conducting the first step in the gain tuning order, lower the ID\_VGA345 and ID\_VGA6 drain current levels, by adjusting VGA\_VG345 and VGA\_VG6 together, between -2 V and 0 V to achieve the proper gain level. The total current consumption of ID\_VGA345 and ID\_VGA6 can be lowered to 45 mA.

To tune VGA\_VG345 and VGA\_VG6 on ADMV7320-EVALZ, use the following sequence:

1. Power down the chip by turning off the 5 V dc supply and then turning off the -5 V dc supply.
2. The R36 potentiometer tunes VGA\_VG345 and VGA\_VG6. Place an ampere meter between Pin 9 and Pin 10 on J1 to monitor the ID\_VGA345 and ID\_VGA6 current.
3. Power up the chip by turning on the -5 V supply and then turning on the +5 V dc supply.
4. Adjust the R36 resistor to tune VGA\_VG345 and VGA\_VG6. The total current of VGA\_ID345 and VGA\_ID6 must not drop below 45 mA.

## PA\_VG1 Tuning

If further gain reduction is needed after conducting the first and second steps in the gain tuning order, lower the ID\_PA1 drain current level by adjusting PA\_VG1 between -2 V to 0 V to achieve the proper gain level. The current consumption of ID\_PA1 can be lowered to 100 mA.

To tune PA\_VG1 on ADMV7320-EVALZ, use the following sequence:

1. Power down the chip by turning off the +5 V dc supply and then turning off the -5 V dc supply.
2. The R47 potentiometer tunes the PA\_VG1 pin. Place an ampere meter between Pin 3 and Pin 4 on J1 to monitor the current of PA\_VD1.
3. Power up the chip by turning on the -5 V dc supply and then turning on the +5 V dc supply.
4. Adjust the R47 to tune PA\_VG1. The P1\_VD1 current must not drop below 100 mA for PA1 tuning.

## EVALUATION BOARD SCHEMATICS

Figure 3. ADMV7320-EVALZ Schematic, Page 1

<!-- image -->

Figure 4. ADMV7320-EVALZ Schematic, Page 2

<!-- image -->

Figure 5. ADMV7320-EVALZ Schematic, Page 3

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2.

| Qty. | Reference Designator | Description |
| - | - | - |
| 16 | C1 to C7, C10, C11, C13 to C19 | Capacitor, tantalum, 4.7 µF |
| 8 | C12, C22 to C24, C31 to C34 | Capacitor, ceramic, 1 nF |
| 12 | C9, C20, C21, C25 to C27, C29, C30, C36 to C38, C52 | Capacitor, ceramic, 4.7 µF |
| 16 | C8, C28, C35, C39 to C51 | Capacitor, ceramic, 2.2 µF |
| 2 | C53, C54 | Capacitor, ceramic, 3 pF |
| 2 | J1, J3 | Connector, miniature,2mm |
| 1 | LO_TX | Connector, RF, 2.92 mm, SRI 25-146-1000-92 |
| 7 | R1, R7, R11, R13, R15, R17, R39 | Resistor, chip, 4.99 kΩ |
| 1 | R10 | Resistor, chip, 150Ω |
| 8 | R12, R20, R22, R24, R26, R28, R42, R44 | Resistor, chip, 20 kΩ |
| 6 | R2, R8, R14, R16, R18, R40 | Resistor, chip, 2.15 kΩ |
| 7 | R19, R21, R23, R25, R27, R41, R43 | Resistor, chip, 499Ω |
| 1 | R29 | Resistor, chip,14Ω |
| 4 | R3 to R6 | Resistor, chip, 100 kΩ |
| 6 | R30 to R33, R45, R46 | Resistor, chip, 100Ω |
| 1 | R34 | Resistor, chip,43Ω |
| 5 | R35 to R37, R47, R48 | Potentiometer, trimmer, 500Ω |
| 1 | R38 | Resistor, chip, 475Ω |
| 1 | R9 | Resistor, chip, 3.48 kΩ |
| 5 | TXBB_IN, TXBB_IP, TXBB_QN, TXBB_QP, TX_ENVDET | Connector, SMA, JOHNSON 142-0701-851 |
| 1 | U1 | ADMV7320 |
| 7 | U6 to U10, U14, U15 | LDO, ADP7182ACPZ-R7 |
| 6 | U2 to U5, U11, U13 | LDO, ADM7172ACPZ-R7 |
| 1 | U12 | LDO, ADP7118ACPZN |
| 8 | DET1_OUT, DET2_OUT, DET1_REF, DET2_REF, VCTRL, VD_AMP_TX, N5V, P5V | Test point |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2019  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG20887-0-11/19(A)

<!-- image -->

<!-- image -->