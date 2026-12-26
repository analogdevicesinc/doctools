<!-- lastmod 2023-06-07 -->
<!-- image -->

## Evaluating the ADXL358 Low Noise, Low Drift, Low Power, 3-Axis MEMS Accelerometer

## FEATURES

- 2 sets of spaced vias for populating 6-pin headers
- Easily attaches to prototyping board or PCB
- Small size and board stiffness minimizes impact on the user system and acceleration measurements

## EQUIPMENT NEEDED

- External host processor

## DOCUMENTS NEEDED

- ADXL358 data sheet

## GENERAL DESCRIPTION

The EVAL-ADXL358BZ and EVAL-ADXL358CZ are evaluation boards that allow quick evaluation of the performance of the ADXL358 low noise, low power, 3-axis, MEMS accelerometer. The EVAL-ADXL358BZ is an analog output accelerometer that supports ±10 g and ±20 g ranges whereas the EVAL-ADXL358CZ supports the ±10 g and ±40 g ranges.

These evaluation boards are ideal for evaluating the ADXL358 in an existing system because the stiffness and the small size of these evaluation boards minimize the effect of the boards on both the system and acceleration measurements.

Full details on the ADXL358 are available in the ADXL358 data sheet, which should be consulted in conjunction with this user guide when using these evaluation boards.

Note that the layout for the EVAL-ADXL358BZ and EVALADXL358CZ applies to the EVAL-ADXL358Z.

## EVALUATION BOARD PHOTOGRAPHS

<!-- image -->

Figure 1. EVAL-ADXL358Z Top

<!-- image -->

002

Figure 2. EVAL-ADXL358Z Angle

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |
| Evaluation Board Hardware...................................3 |  |

## REVISION HISTORY

5/2023-Revision 0: Initial Version

| Circuit Description..............................................3 |
| - |
| Handling Considerations....................................3 |
| Evaluation Board Schematic..............................4 |
| Ordering Information..............................................5 |
| Bill of Materials...................................................5 |

## EVALUATION BOARD HARDWARE

The EVAL-ADXL358BZ and EVAL-ADXL358CZ allow users to access the individual connections of the ADXL358. Each of the evaluation boards includes decoupling capacitors for the supplies, a few discrete resistors that provide isolation on the V 1P8ANA and V1P8DIG pins, and two 6-pin headers. Refer to the ADXL358 data sheet for more details on the specific pin definitions. The power supplies for the ADXL358 are decoupled using multiple 0.1 µF and 1 µF ceramic (0603) capacitors.

The EVAL-ADXL358BZ and EVAL-ADXL358CZ have 0.1 µF capacitors on each axis output to set the output low-pass filter with a cutoff frequency of 50 Hz and two 3-position jumpers to configure RANGE and MODE (tied to the ADXL358 STBY pin). The two 6-pin headers provide access to all other pins.

Header P1 provides access to V DDIO (used to set the RANGE pin and the STBY levels on the ADXL358), V DD (which supplies the ADXL358 V SUPPLY pin), V SS /V SSIO (supply common connection), and X OUT , Y OUT , and Z OUT , as shown in Figure 3.

Figure 3. EVAL-ADXL358Z Functional Block Diagram for Header P1

<!-- image -->

Header P2 provides access to V 1P8ANA , V 1P8DIG , TEMP, ST1, ST2, and V SS (supply common connection), as shown in Figure 4.

Figure 4. EVAL-ADXL358Z Functional Block Diagram for Header P2

<!-- image -->

The vias or headers allow the evaluation boards to attach to either a prototyping breadboard or a printed circuit board (PCB) in an existing user system. Four holes are provided in the corners of the evaluation boards for mechanical attachment of the evaluation boards in many applications. The analog output of the ADXL358 must be connected to a band limited analog-to-digital converter (ADC).

The dimensions of the evaluation boards are 0.8 in. × 0.8 in.

## CIRCUIT DESCRIPTION

The evaluation board schematic of the EVAL-ADXL358BZ and EVAL-ADXL358CZ is shown in Figure 5. The ADXL358 has two power modes. These modes can be powered either by integrated, low dropout (LDO) regulators or by external user-supplied 1.8 V regulated supplies. Refer to the ADXL358 data sheet for more information.

## HANDLING CONSIDERATIONS

The EVAL-ADXL358BZ and EVAL-ADXL358CZ are not reverse polarity protected. Reversing any of the supply connections, including the V SS and the V SSIO pins, can cause damage to the ADXL358.

Dropping the evaluation boards on a hard surface can generate several thousand g of acceleration, which can exceed the ADXL358 data sheet absolute maximum limits.

## EVALUATION BOARD HARDWARE

## EVALUATION BOARD SCHEMATIC

Note that the layout for the EVAL-ADXL358BZ and EVAL-ADXL358CZ applies to the EVAL-ADXL358Z.

Figure 5. EVAL-ADXL358BZ/EVAL-ADXL358CZ Schematic

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1. Bill of Materials for the EVAL-ADXL358Z

| Qty | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 1 | U1 | Low noise, low drift, low power, 3-axis MEMS accelerometer | Analog Devices, Inc. | ADXL358B/ADXL358C |
| 7 | C1 to C4, C6, C8, C10 | Capacitors, ceramic, 0.1 μF, 50 V, 10%, X7R, 0603 | Cal-Chip | GMC10X7R104K50NT |
| 4 | C5, C7, C9, C11 | Capacitors, ceramic, 1.0 μF, 10 V, 10%, X7R, 0603 | Cal-Chip | GMC10X7R105K10NT |
| 2 | R1, R2 | Resistors, 1 kΩ, 0.1 W, 1%, 0603 | Chip Technologies | CR0603F1001T1LF |
| 2 | MODE, RANGE | Jumpers, 3-position, through hole | HSM | C2100-03ASGAS0R |
| 2 | P1, P2 | Headers, male, nonshrouded, 2 × 3, 0.1 in. spacing, through hole, do not insert | FCI | 67996-206HLF |
| 1 | PCB | EVAL-ADXL358BZ/EVAL-ADXL358CZ | Intempco | 301-1149 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->