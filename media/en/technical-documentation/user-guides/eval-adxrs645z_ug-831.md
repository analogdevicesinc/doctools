<!-- lastmod 2015-05-21 -->
<!-- image -->

## EVAL-ADXRS645Z User Guide

UG-831

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADXRS645 High Temperature, Vibration Rejecting ±2000°/sec Gyroscope

## FEATURES

Compact breakout board for ADXRS645 High temperature compliant bill of materials (175°C) Solder link options

## GENERAL DESCRIPTION

The EVAL-ADXRS645Z is a simple, compact breakout board that facilitates quick performance evaluation of the high temperature ADXRS645 ±2000°/sec analog output single-axis rate gyroscope. Use this evaluation board to evaluate performance on the bench, over temperature, and to facilitate system integration.

The EVAL-ADXRS645Z has two sets of 5-lead, 0.1 inch pin spaced plated through holes that make electrical connections between the ADXRS645 and the existing system. The EV ALADXRS645Z also provides four mounting holes for mechanical attachment of the board to the application.

The dimensions of the EV AL-ADXRS645Z are 1.275 inch × 1.275 inch (32.38 mm × 32.38 mm) with two sets of mounting holes. The outer set of holes is 0.15 inch (3.81 mm) in diameter and arranged in a 1.0 inch × 1.0 inch (25.4 mm × 25.4 mm) square around the center of the printed circuit board (PCB).

Figure 1 and Figure 2, respectively, show the EV AL-ADXRS645Z board layout and schematic. Table 1 lists the parts that are popu-

## EVALUATION BOARD LAYOUT

<!-- image -->

13131-001

Figure 1.

lated on the board. All parts in the Bill of Materials section (including polyimide laminate PCB) are rated for high temperature, 175°C, for short duration testing at elevated temperatures. The assembly has not been qualified for extended use at high temperatures.

The schematic and board layout, as well as the board itself, indicate the pin names for easy identification. For additional information on the pin functions, refer to the ADXRS645 data sheet.

R2 is a solder link jumper that connects VRATIO to the VCC input (see Figure 2) on the board. R2 is installed by default and must be removed if a separate VRATIO is desired.

A resistor can be installed in the R1 footprint to extend the measurement range of the device. Refer to the ADXRS645 data sheet for more information on this feature.

## EVALUATION BOARD SCHEMATIC

<!-- image -->

13131-002

Figure 2. EVAL-ADXRS645Z Schematic

## ORDERING INFORMATION

## BILL OF MATERIALS

See Table 1 for the EV AL-ADXRS645Z parts list. These parts are factory installed unless otherwise noted.

Table 1.

## NOTES ON HANDLING

The EVAL-ADXRS645Z is not reverse polarity protected. Reversing the power supply or applying inappropriate voltages to any pin (outside those listed in the ADXRS645 data sheet) may damage the EVAL-ADXRS645Z.

| Reference Designator | Description | Value | Manufacturer | Part Number |
| - | - | - | - | - |
| U1 | BL_TIP |  | Analog Devices, Inc. | ADXRS645HDYZ |
| C1, C2, C5, C7 | 1206 | 100 nF | Kemet | C1206H104J3GACTU |
| C3, C4, C6 | 0805 | 33 nF | Kemet | C0805H333J3GACTU |
| C8, C9 | 7343 | 22 μF | AVX | THJD226K035R0300 |
| R1 | 0805, do not install, for range extension |  |  |  |
| R2 | 0603, solder link installed | Jumper |  |  |
| J1, J2 | Do not install |  | Samtec, Inc. | HTSW-106-07-F-S |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG13131-0-5/15(0)

<!-- image -->