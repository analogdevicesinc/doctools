<!-- lastmod 2025-08-08 -->
<!-- image -->

## Evaluating the ADXL357B Low Noise, Low Drift, Low Power 3-Axis MEMS Accelerometer

## FEATURES

- 2 sets of spaced vias for population of 5-pin headers
- Easily attached to a prototyping board or PCB
- Small size and board stiffness minimize the impact on the system and acceleration measurement

## EVALUATION KIT CONTENTS

- EVAL-ADXL357B evaluation board
- 10-pin Harwin connector, M80-8541042

## ONLINE RESOURCES

- ADXL357B data sheet

## GENERAL DESCRIPTION

The EVAL-ADXL357B is a simple evaluation board that allows quick evaluation of the performance of the ADXL357B, low noise, low power accelerometer. The EVAL-ADXL357B is ideal for evaluating the ADXL357B in an existing system because the stiffness and the small size of the EVAL-ADXL357B minimize the effect of the board on both the system and acceleration measurements.

The ADXL357B is a low noise density, low 0 g offset drift, low power, 3-axis microelectromechanical system (MEMS) accelerometer with selection measurement ranges (±10 g , ±20 g , and ±40 g ). The ADXL357B offers industrial leading noise, minimal offset drift over temperature, and long-term stability, enabling precision applications with minimal calibration.

The low drift, low noise, and low power ADXL357B enables accurate tilt measurement in an environment with high vibration, such as airborne inertial measurement units (IMUs). The low noise over higher frequencies is ideal for wireless condition monitoring.

The ADXL357B multifunction pin names are referenced only by their relevant function for either the serial peripheral interface (SPI) or limited I 2 C interface.

For full details on the ADXL357B, see the ADXL357B data sheet, which can be consulted in conjunction with this user guide when using the EVAL-ADXL357B evaluation board.

## EVALUATION BOARD PHOTOGRAPHS

<!-- image -->

Figure 1. EVAL-ADXL357B Evaluation Board Photograph (Top)

<!-- image -->

002

Figure 2. EVAL-ADXL357B Evaluation Board Photograph (Angle)

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Online Resources..................................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |
| Evaluation Board Hardware...................................3 |  |

## REVISION HISTORY

3/2024-Revision 0: Initial Version

| Evaluation Board Circuitry..................................3 |
| - |
| Handling Considerations....................................3 |
| Evaluation Board Schematic................................. 4 |
| Ordering Information..............................................5 |
| Bill of Materials...................................................5 |

## EVALUATION BOARD HARDWARE

The EVAL-ADXL357B allows users to access the individual connections of the ADXL357B and includes decoupling capacitors for the supplies, a few discrete resistors that provide isolation on the V 1P8ANA and V 1P8DIG pins, and two 6-pin headers. Refer to the ADXL357B data sheet for more details on the specific pin definitions. The power supplies for the ADXL357B are decoupled using 1 μF ceramic capacitors.

The EVAL-ADXL357B uses two 6-pin headers to provide access to all pins. The P1 header provides access to VDDIO, VDD (which connects to the ADXL357B V SUPPLY pin), V SS /V SSIO (supply common connection), INT1, INT2, and DRDY, as shown in Figure 3.

Figure 3. P1 Header Connections

<!-- image -->

The P2 header provides access to V1P8ANA, CS\_N/DCL, V1P8DIG, SCLK/VSSIO, MOIS/SDA, and MISO/ASEL, as shown in Figure 4.

Figure 4. P2 Header Connections

<!-- image -->

The vias or headers allow the EVAL-ADXL357B to attach to either a prototyping breadboard or a printed circuit board (PCB) in an existing user system. Four holes are provided in the corners of the EVAL-ADXL357B for mechanical attachment of the EVALADXL357B in many applications. An external host processor is required for communication with the ADXL357B.

The dimensions of the EVAL-ADXL357B are 0.8 in × 0.8 in.

## EVALUATION BOARD CIRCUITRY

The ADXL357B has two power modes. The device can be powered either by integrated, low dropout (LDO) regulators or by external user supplied 1.8 V regulated supplies. Refer to the ADXL357B data sheet for more information.

## HANDLING CONSIDERATIONS

The EVAL-ADXL357B is not reverse polarity protected. Reversing of any of the supply connections, including the V SS and V SSIO pins, can cause damage to the ADXL357B.

Dropping the EVAL-ADXL357B on a hard surface can generate several thousand g of acceleration, which can exceed the ADXL357B data sheet absolute maximum limits.

## EVALUATION BOARD SCHEMATIC

Figure 5. EVAL-ADXL357B Evaluation Board Schematic

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

## Table 1. Bill of Materials

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 1 | U2 | IC-ADI low noise, high g , low power, low drift 3-axis accelerometer prelim | Analog Devices, Inc. | ADXL357BBEZ-RL |
| 2 | C1, C3 | Ceramic capacitor, 1 μF, 16 V, 10%, X8R 0805 | TDK | C2012X8R1C105K125AB |
| 2 | C2, C4 | Ceramic capacitor, 0.1 μF, 16 V, 10%, X7R 0805 | Yageo | CC0805KRX7R7BB104 |
| 2 | P1, P2 | Connector-PCB, 6 POS unshrouded header, header 2.54 mm, solder straight through hole | Adam Tech | PH2-06-UA |
| 2 | R1, R2 | Resistor surface-mount device (SMD), 100 KΩ, 1%, 1/8 W, 0805, AEC-Q200 | Panasonic | ERJ-6ENF1003V |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->