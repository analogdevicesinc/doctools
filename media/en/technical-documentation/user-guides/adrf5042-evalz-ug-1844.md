<!-- lastmod 2020-07-17 -->
<!-- image -->

## ADRF5042-EVALZ User Guide UG-1844

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADRF5042 Nonreflective, 100 MHz to 44 GHz, Silicon SP4T Switch

## FEATURES

Contains the ADRF5042 device and application circuitry

2.4 mm RF connectors DC test points for supply and control Through line for calibration

## EQUIPMENT NEEDED

DC power supplies

Network analyzer

## GENERAL DESCRIPTION

The ADRF5042-EVALZ (see Figure 1) is designed to evaluate the features and performance of the ADRF5042 100 MHz to 44 GHz, nonreflective, SP4T switch manufactured in the silicon on insulator (SOI) process.

For full details on the ADRF5042, see the ADRF5042 data sheet, which must be consulted in conjunction with this user guide when using the ADRF5042-EVALZ.

## ADRF5042-EVALZ EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

24473-001

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| ADRF5042-EVALZ Evaluation Board Photograph ..................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware............................................................ 3 |
| RF Inputs and Outputs ................................................................ 3 |

## REVISION HISTORY

7 /2020-Revision 0: Initial Version

<!-- image -->

| Power Supply and Control Inputs...............................................3 |
| - |
| Test Procedure....................................................................................4 |
| Evaluation Board Schematic and Assembly Drawing ..................5 |
| Ordering Information.......................................................................6 |

Bill of Materials  ..............................................................................6

## EVALUATION BOARD HARDWARE

The ADRF5042-EVALZ is a connectorized evaluation board assembled with the ADRF5042 device and application circuitry. All components are placed on the primary side of evaluation board. An assembly drawing for the evaluation board is shown in Figure 5. An evaluation board schematic is provided in Figure 4. Table 1 provides the bill of materials (BOM) list for the evaluation board components.

## RF INPUTS AND OUTPUTS

The RF input and output ports (RFC, RF1 to RF4) are connected through 50 Ω transmission lines to the 2.4 mm RF connectors.

The through calibration line, THRU CAL, calibrates out the board loss effects from the ADRF5042-EVALZ measurements to determine the device performance at the pins of the IC. Figure 2 shows the typical through calibration line loss for the ADRF5042-EVALZ at room temperature, as well as the embedded and de-embedded insertion loss for the ADRF5042.

## POWER SUPPLY AND CONTROL INPUTS

Two power supply ports are connected to the VDD and VSS test points on the ADRF5042-EVALZ, and the ground reference is connected to the GND test point. On the VDD and VSS supply traces, a 100 pF bypass capacitor filters high frequency noise. Unpopulated component positions are available for applying extra bypass capacitors.

Four control ports are connected to the EN, LS, V1, and V2 test points. The ADRF5042-EVALZ has provisions for the RC filter to eliminate dc-coupled noise, if needed by the application.

Figure 2. Insertion Loss vs. Frequency

<!-- image -->

## TEST PROCEDURE

The ADRF5042-EVALZ is shipped assembled and tested. Figure 3 provides a basic test setup diagram to measure the scattering parameter response of the ADRF5042. To complete the test setup and verify the operation of the ADRF5042-EVALZ, follow these steps:

1. Connect the GND test point to the ground terminal of all power supplies.
2. Connect the VDD and VSS test points to the voltage output terminal of the +3.3 V and -3.3 V dc power supplies, respectively.
3. Connect the EN, LS, V1, and V2 test points to the voltage output or ground terminal of another 3.3 V dc power supply.
4. Connect the RFC, RF1, RF2, and RF3 ports to a calibrated four-port network analyzer. Terminate the RF4 port with a 50 Ω load.
5. Turn on the power supplies connected to the VDD and VSS test points.
6. Turn on the power supply connected to the EN, LS, V1, and V2 test points.
7. Measure the scattering parameters.

<!-- image -->

Figure 3. Scattering Parameter Test Setup Diagram

<!-- image -->

24473-003

## EVALUATION BOARD SCHEMATIC AND ASSEMBLY DRAWING

Figure 5. ADRF5042-EVALZ Assembly Drawing

<!-- image -->

24473-004

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1. Bill of Materials for ADRF5042-EVALZ

| Qty | Reference Designator | Description | Manufacturer | PartNumber |
| - | - | - | - | - |
| 5 | RFC, RF1 to RF4 | 2.4 mmRFconnectors | Hirose | H2.4-LR-SR2(12) |
| 2 | THRU1,THRU2 | 2.4 mmRFconnectors (do not insert) | Hirose | H2.4-LR-SR2(12) |
| 7 | VDD, VSS, EN, LS, V1, V2, GND | Through hole, hold mount test points (various colors) | Keystone | 5005 to 5009 |
| 2 | C1, C2 | 100 pF capacitors, 50 V, 0402 package | Murata | GCM1555C1H101JA16D |
| 6 | C3, C4, C5, C7, C9, C11 | 100 pF capacitors, 50 V, 0402 package (do not insert) | Murata | GCM1555C1H101JA16D |
| 4 | R1 to R4 | 0 Ωresistors, 0402 package | Panasonic | C0402C101J5GACTU |
| 1 | U1 | SP4T switch | Analog Devices, Inc. | ADRF5042 |
| 1 | PCB | Printed circuit board (PCB) | Analog Devices | 08-51382B |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. UG244737 /20(0)

<!-- image -->

<!-- image -->