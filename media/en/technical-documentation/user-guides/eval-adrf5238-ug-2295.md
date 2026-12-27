<!-- lastmod 2025-01-16 -->
<!-- image -->

## Evaluation of the ADRF5238 High Isolation, Silicon SPDT, Nonreflective Switch, 0.1GHz to 13GHz

## FEATURES

- Full-featured evaluation board for the ADRF5238
- Easy connection to the test equipment
- Thru line for calibration

## EQUIPMENT NEEDED

- DC power supplies
- Network analyzer

## GENERAL DESCRIPTION

The ADRF5238 is a SPDT switch manufactured in the silicon process.

This user guide describes the ADRF5238-EVALZ evaluation board, designed to evaluate the features and performance of the ADRF5238. Figure 1 shows a photograph of the evaluation board.

Full specifications on the ADRF5238 are available in the ADRF5238 data sheet from Analog Devices, Inc. Consult the data sheet with this user guide when using the ADRF5238-EVALZ evaluation board.

## ADRF5238-EVALZ EVALUATION BOARD PHOTOGRAPH

Figure 1. ADRF5238-EVALZ Evaluation Board Photograph

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Equipment Needed................................................1 |  |
| General Description...............................................1 |  |
| ADRF5238-EVALZ Evaluation Board Photograph | 1 |
| Evaluation Board Hardware...................................3 |  |
| Overview............................................................ | 3 |
| Board Layout......................................................3 |  |
| Power Supply and Control Inputs.......................3 |  |

## REVISION HISTORY

12/2024-Revision 0: Initial Version RF Inputs and Outputs ...................................... 4

Test Procedure...................................................... 5

Biasing Sequence.............................................. 5

Evaluation Board Schematic and Assembly

Diagram............................................................... 6

Ordering Information..............................................7

Bill of Materials................................................... 7

## EVALUATION BOARD HARDWARE

## OVERVIEW

The ADRF5238-EVALZ is a connectorized board, assembled with the ADRF5238 and its application circuitry. All components are placed on the primary side of the ADRF5238-EVALZ. An assembly drawing for the ADRF5238-EVALZ is shown in Figure 6, and an evaluation board schematic is shown in Figure 5.

## BOARD LAYOUT

The ADRF5238-EVALZ is designed using RF circuit design techniques on a 4-layer printed circuit board (PCB). The PCB stack-up is shown in Figure 2.

Figure 2. Evaluation Board Stack-Up

<!-- image -->

The outer copper layers are 2.8mil thick, and the inner layers are 1.4mil thick.

All RF and DC traces are routed on the top copper layer, whereas the inner and bottom layers are grounded planes that provide a solid ground for the RF transmission lines. The top dielectric material is 10mil Rogers RO4350B, offering optimal high-frequency performance. The middle and bottom dielectric materials provide mechanical strength. The total board thickness is 62mil, which allows edge launch RF connectors to be placed at the board edges.

The RF transmission lines are designed using a coplanar waveguide (CPWG) model with a width of 18mil and a ground spacing of 13mil to have a characteristic impedance of 50Ω. Ground via fences are arranged on both sides of the CPWG to improve isolation between nearby RF lines and other signal lines.

The exposed ground pad of the ADRF5238, which is soldered on the PCB ground pad, is the main thermal conduit for heat dissipation. The PCB ground pad is densely populated with filled, through vias to provide the lowest possible thermal resistance path from the top to the bottom of the PCB. The connections from the package ground leads to ground are kept as short as possible.

## POWER SUPPLY AND CONTROL INPUTS

The ADRF5238-EVALZ has one power-supply input, two control inputs, and a ground, as shown in Table 1. The DC test points are populated on GND, VDD, EN, and CTRL. The ground reference must be connected to GND. The power supply (3.3V to 5V) is connected to the DC test point on VDD. Control inputs, EN and CTRL, are connected to 3.3V or 0V. The typical supply current consumption for the ADRF5238 is 400μA with a 5V supply and 200μA with a 3.3V supply voltage.

The VDD supply pin of the ADRF5238 are decoupled with 100pF capacitor.

Table 1. Power-Supply and Control Inputs

| Test Points | Description |
| - | - |
| V DD | Positive supply voltage |
| CTRL | Control input voltage |
| EN | Enable input voltage |
| GND | Ground |

## EVALUATION BOARD HARDWARE

## RF INPUTS AND OUTPUTS

The ADRF5238-EVALZ has five edge-mounted, 2.92mm connectors for the RF inputs and outputs, as shown in Table 2.

Table 2. RF Inputs and Outputs

| 2.92mm Connectors | Description |
| - | - |
| RFC | RF common port |
| RF1 | RF Throw Port 1 |
| RF2 | RF Throw Port 2 |
| THRU1 | Thru line input and output |
| THRU2 | Thru line input and output |

The through calibration line, connecting the THRU1 and THRU2 RF connectors, calibrates out the board loss effects from the measurements of the ADRF5238-EVALZ to determine the device performance at the pins of the IC. Figure 3 shows the typical board loss for the ADRF5238-EVALZ at room temperature, as well as the embedded and de-embedded insertion loss for the ADRF5238.

Figure 3. Insertion Loss vs. Frequency

<!-- image -->

## TEST PROCEDURE

## BIASING SEQUENCE

To bias up the ADRF5238-EVALZ, perform the following steps:

1. Ground the GND test point.
2. Bias up the VDD test point.
3. Bias up the CTRL test point.
4. Bias up the EN test point.
5. Apply an RF input signal.

The ADRF5238-EVALZ is shipped fully assembled and tested. Figure 4 provides a basic test setup diagram to evaluate the s-parameters using a network analyzer. Perform the following steps to complete the test setup and verify the operation of the ADRF5238EVALZ:

1. Connect the GND test point to the ground terminal of the power supply.
2. Connect the VDD test point to the voltage-output terminal of the 3.3V to 5V supply.
3. Connect the CTRL test point to the voltage-output terminal of the 3.3V supply. The ADRF5238 can be configured in different modes by connecting the CTRL test point to 3.3V or 0V, as shown in Table 3.
4. Connect the EN test point to the voltage-output terminal of the 3.3V supply. The ADRF5238 can be configured in different modes by connecting the EN test point to 3.3V or 0V, as shown in Table 3.
5. Connect a calibrated network analyzer to the RFC, RF1, and RF2 2.92mm connectors. If the network analyzer port count is not enough, terminate unused RF ports with 50Ω. Sweep the frequency from 10MHz to 15GHz and set the power to -10dBm.

Additional test equipment is required to fully evaluate the functions and performance of the ADRF5238.

Table 3. Control Voltage Truth Table

|  | Digital Control Inputs |  | RF Paths |
| - | - | - | - |
| EN | CTRL | RF1 to RFC | RF2 to RFC |
| Low | Low | Isolation (off) | Insertion loss (on) |
| Low | High | Insertion loss (on) | Isolation (off) |
| High | Low | Isolation (off) | Isolation (off) |
| High | High | Isolation (off) | Isolation (off) |

For third-order intercept point evaluation, use two signal generators and a spectrum analyzer. A high-isolation power combiner is also recommended.

For power compression evaluation and power handling evaluation, use a 2-channel power meter and a signal generator. A high enough power amplifier is also recommended at the input. Test accessories, such as couplers and attenuators, must have enough power handling.

Note that the measurements performed at the 2.92mm connectors of the ADRF5238-EVALZ include the losses of the 2.92mm connectors and the PCB. The thru line must be measured to calibrate out the effects on the ADRF5238-EVALZ. The thru line is the summation of an RF input line and an RF output line that are connected to the ADRF5238-EVALZ and equal in length.

Figure 4. Test Setup Diagram

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ASSEMBLY DIAGRAM

Figure 5. ADRF5238-EVALZ Evaluation Board Schematic

<!-- image -->

Figure 6. ADRF5238-EVALZ Evaluation Board Assembly Diagram

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 4. Bill of Materials for ADRF5238-EVALZ

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 2 | R1, R2 | 0Ω resistors, surface-mounted device (SMD), jumper, 1/8W, 0402 | Vishay | RCC04020000Z0ED |
| 1 | C1 | 100pF ceramic capacitor, 50V, 5%, C0G, 0402 | Murata | GCM1555C1H101JA16D |
| 3 | C5, C6, C7 | 0.01μF ceramic capacitors, 25V, 10%, X7R, 0201 | Passive Plus Inc. | 0201BB103KW250 |
| 4 | CTRL, EN, VDD, GND | Connector, PCB test points | Keystone | 5xxx |
| 3 | RFC, RF1, RF2 | Edge-mount 2.92mm connectors | SRI Connector Gage Co. | 25-146-1000-92 |
| 1 | U1 | High isolation, silicon SPDT, nonreflective switch, 0.1GHz to 13GHz | Analog Devices, Inc | ADRF5238BCPZN |
| 1 | PCB | ADRF5238-EVALZ | Analog Devices | BR-072447b |
| 1 | C2 | 4.7μF ceramic capacitor, 16V, 20%, X5R, 0402, do not install (DNI) | Samsung | CL05A475MO5NUNC |
| 2 | C3, C4 | 100pF ceramic capacitors, 50V, 5% C0G, 0402, DNI | Murata | GCM1555C1H101JA16D |
| 2 | C8, C9 | 0.01μF ceramic capacitors, 25V, 10%, X7R, 0201, DNI | Passive Plus Inc. | 0201BB103KW250 |
| 2 | THRU1, THRU2 | Edge-mount 2.92mm connectors, DNI | SRI Connector Gage Co. | 25-146-1000-92 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->