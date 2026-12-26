<!-- lastmod 2020-06-22 -->
<!-- image -->

## EVAL-ADA4622-2ARZ User Guide UG-1818

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADA4622-2 Low Bias Current, Single-Supply, Rail-to-Rail Output, Precision Op Amp

## FEATURES

Full featured evaluation board for dual low bias current amplifiers in narrow-body SOIC Enables quick prototyping User defined circuit configuration Edge mounted SMA connector provisions Easy connection to test equipment and other circuits Available provision for photodiode for quick evaluation Connections available for photodiode bias

Guard trace available to minimize leakage

## GENERAL DESCRIPTION

This user guide describes the EV AL-ADA4622-2ARZ evaluation board, which allows users to test the ADA4622-2 but can also be used for other dual, low bias current amplifiers that come in an 8-lead standard small outline package (SOIC\_N). The design of this evaluation board emphasizes simplicity and ease of use. Provisions are available on the board to interface easily to test equipment.

The EVAL-ADA4622-2ARZ uses a combination of surfacemount technology (SMT) in Case Size 0603, with the exception of bypass capacitors and termination resistors. The EVALADA4622-2ARZ evaluation board also features a variety of unpopulated resistor and capacitor pads that provide the user with multiple choices and extensive flexibility for different application circuits.

The evaluation board also has a provision for photodiode sensors, allowing easy configuration of a transimpedance amplifier (TIA). The layout is optimized with provisions for guarding to ensure low leakage and low parasitic capacitance for TIA applications.

Full specifications of the ADA4622-2 can be found in the ADA4622-2 data sheet, available from Analog Devices, which must be consulted in conjunction with this user guide when using the EVAL-ADA4622-2ARZ.

## EVAL-ADA4622-2ARZ EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

UG-1818

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| General Description......................................................................... 1 |
| EVAL-ADA4622-2ARZ Evaluation Board Photograph.............. 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Quick Start Operation...................................... 3 |

Overview  ........................................................................................ 3

## REVISION HISTORY

6/2020-Revision 0: Initial Version

<!-- image -->

## [EVAL-ADA4622-2ARZ User Guide](https://www.analog.com/eval-ADA4622-2?doc=EVAL-ADA4622-2ARZ-UG-1818.pdf)

| Power-Up Procedure ....................................................................3 |
| - |
| Transimpedance Amplifier (TIA) Configuration.....................3 |
| Evaluation Board Schematics and Artwork...................................4 |
| Ordering Information.......................................................................6 |

Bill of Materials  ..............................................................................6

## EVALUATION BOARD QUICK START OPERATION OVERVIEW

This section outlines the basic configuration of the EVALADA4622-2ARZ board to test basic functionality of the device. Provisions are included on the board so that it is highly configurable for any application. The connectors available on the board provide an easy interface to various bench equipment.

## Power Supply

The EVAL-ADA4622-2ARZ uses turret connectors for the power supply connections. The board comes installed with 0.1 µF and 10 µF decoupling capacitors on both supplies. Apply the positive supply to the VS+ connector and the negative supply to the VS- connector.

## Amplifier Configuration

Both channels on the EVAL-ADA4622-2ARZ board are configured in a noninverting configuration with a gain of 1 by default. Preinstalled resistors accommodate this configuration. Figure 2 shows the default connections on the board.

Figure 2. Default Connection

<!-- image -->

## POWER-UP PROCEDURE

To begin using the EVAL-ADA4622-2ARZ board, use the following procedure:

1. Set the power supplies to 15 V , -15 V , and ground, and connect to the VS+, VS-, and GND turrets, respectively.
2. Connect an oscilloscope to the OUTA and OUTB Subminiature Version A (SMA) connectors.
3. Connect an input signal source to INA+ and INB+. Set the signal source to the preferred amplitude and frequency. Keep the amplitude within the input voltage range of the device to ensure proper operation.
4. Turn on the power supplies, then turn on the input signal source.

The oscilloscope now reads the same amplitude and frequency as the input signal.

## TRANSIMPEDANCE AMPLIFIER (TIA) CONFIGURATION

The low input bias current and low input capacitance of the ADA4622-2 amplifier makes this device a good choice for transimpedance configurations. The evaluation board has an on-board provision for a photodiode (radial package) on both channels of the amplifier. The evaluation board is fabricated with a guard trace around the -IN x pin to ensure minimal leakage when evaluating in a transimpedance configuration. R1 for Channel A and R2 for Channel B provide quick connections of the guard trace to the noninverting pin of the amplifier in an inverting TIA configuration.

When operating in a TIA configuration, a bias voltage can be applied to VPDA or VPDB. If no bias voltage needs to be applied, install a 0 Ω resistor at RPDA or RPDB to connect the anode of the photodiode to ground. For this TIA configuration, install the photodiode at either PDA or PDB, along with the feedback resistor at RFA and RFB, for Channel A and Channel B, respectively. A capacitor at C5 and C12 can be added for stability of the circuit.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

GUARD

TRACE

GRDA

INA-

2 3

INA+

2 3

4 5

4 5

TP\_INA-

RT1

TP\_INA+

RT2

8

V+

V-

4

VS+

R3

R5

R4

0Ω

R6

C3

0.1µF

U1

ADA4622-2ARZ

VS- C1

0.1µF

R7

0Ω

C

PDA

A

VPDA

C4

RPDA

INA+

R1

Figure 3. Channel A Circuit Connections

<!-- image -->

Figure 4. Channel B Circuit Connections

C6

10µF

C2

10µF

Figure 5. Power and Ground Connections

Rev. 0 | Page 4 of 6

C5

RFA

0Ω

R9

INA- C7

CFA

0Ω

2

GND1

U1

GND3

1

R01

3

0Ω

ADA4622-2ARZ

GND2

R02

0Ω

RSA

CSA

GND4

RLA

GND5

TP\_OUTA

OUTA

CLA

5 4 3 2

GND6

24010-005

24010-003

<!-- image -->

Figure 6. Assembly Drawing, Primary Side

Figure 7. Layout Pattern, Primary Side

<!-- image -->

Figure 8. Layout Pattern, Secondary Side

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1.

| Quantity | Reference Designator | Description | Supplier | PartNumber |
| - | - | - | - | - |
| 1 | U1 | 8-lead SOIC | Analog Devices, Inc. | ADA4622-2ARZ |
| 2 | C1, C3 | Ceramic capacitors, X7R, 0603, 0.1 µF, 50 V | Vishay | VJ0603Y104KXAAC31X |
| 2 | C2, C6 | Ceramic capacitors, X5R, 0603, 10 µF, 50 V | TDK | C3216X5R1H106K160AB |
| 10 | C4, C5, C7, C11, C12, C13, CLA, CLB, CSA, CSB | User defined capacitors, 0603 | Not applicable | Not applicable |
| 12 | CFA, CFB, R4, R7, R8, R15, RFA, RFB, RO1, RO2, RO3, RO4 | 0 Ωresistors, 0603 | Panasonic | ERJ-3GEY0R00V |
| 16 | R1, R2, RPDA, RPDB, R3, R5, R6, R9, R10, R14, R16, R17, RLA, RLB, RSA, RSB | User defined resistors, 0603 | Not applicable | Not applicable |
| 4 | RT1, RT2, RT3, RT4 | User defined resistors, 1206 | Not applicable | Not applicable |
| 3 | GND,VS+,VS- | Connectors, solder terminal turrets | Mill-Max | 2501-2-00-80-00-00-07-0 |
| 2 | GND1, GND2 | Test points, black | Components Corporation | TP-104-01-00 |
| 2 | PDA, PDB | User defined photodiodes | Not applicable | Not applicable |
| 6 | INA+, INA-, INB+, INB-, OUTA, OUTB | Coaxial SMA end launches | Cinch Connectivity Solutions | 142-0701-801 |
| 16 | GND1, GND2, GND3, GND4, GND5, GND6, GRDA, GRDB,TP_INA+, TP_INA-, TP_INB+, TP_INB-, TP_OUTA, TP_OUTB, VPDA,VPDB | Connectors, PCBtest points | Keystone Electronics | 5115 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. UG24010-6/20(0)

<!-- image -->

<!-- image -->