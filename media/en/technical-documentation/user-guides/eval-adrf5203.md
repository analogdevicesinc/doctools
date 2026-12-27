<!-- lastmod 2026-07-17 -->
<!-- image -->

## Evaluation of the ADRF5203 DC to 12GHz, Differential, Nonreflective, Silicon SPDT Switch

## FEATURES

- Full-featured evaluation board for the ADRF5203
- Easy connection to the test equipment
- Thru line for calibration

## EQUIPMENT NEEDED

- DC power supplies
- Network analyzer

## GENERAL DESCRIPTION

The ADRF5203 is a differential SPDT switch with DC input range ±8V manufactured in the silicon process.

This user guide describes the ADRF5203-EVALZ evaluation board, designed to evaluate the features and performance of the ADRF5203. Figure 1 shows a photograph of the evaluation board.

Full specifications on the ADRF5203 are available in the ADRF5203 data sheet from Analog Devices, Inc. Consult the data sheet with this user guide when using the ADRF5203-EVALZ evaluation board.

## ADRF5203-EVALZ EVALUATION BOARD PHOTOGRAPH

Figure 1. ADRF5203-EVALZ Evaluation Board Photograph

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ 1 Equipment Needed................................................1 General Description...............................................1 1 | RF Inputs and Outputs ......................................4 5 |
| - | - |
|  | Test Procedure...................................................... |
|  | Biasing Sequence.............................................. 5 |
| ADRF5203-EVALZ Evaluation Board Photograph | Evaluation Board Schematic and Assembly |
| Evaluation Board Hardware...................................3 | Diagram...............................................................6 |
| Overview............................................................ 3 | Ordering Information..............................................8 |
| Board Layout......................................................3 | Evaluation Boards..............................................8 |
| Power Supply and Control Inputs.......................3 | Bill of Materials...................................................8 |
| REVISION HISTORY | REVISION HISTORY |
| 7/2026-Rev. 0 to Rev. A | 7/2026-Rev. 0 to Rev. A |
| Changes to Figure 5........................................................................................................................................ 6 | Changes to Figure 5........................................................................................................................................ 6 |
| Changes to Table 5..........................................................................................................................................8 | Changes to Table 5..........................................................................................................................................8 |

10/2025-Revision 0: Initial Version

## EVALUATION BOARD HARDWARE

## OVERVIEW

The ADRF5203-EVALZ is a connectorized board, assembled with the ADRF5203 and its application circuitry. All components are placed on the primary side of the ADRF5203-EVALZ. An assembly drawing for the ADRF5203-EVALZ is shown in Figure 6, and an evaluation board schematic is shown in Figure 5.

## BOARD LAYOUT

The ADRF5203-EVALZ is designed using RF circuit design techniques on a 4-layer printed circuit board (PCB). The PCB stack-up is shown in Figure 2.

Figure 2. Evaluation Board Stack-Up

<!-- image -->

The outer copper layers are 1.5mil thick, and the inner layers are 0.7mil thick.

All RF and DC traces are routed on the top copper layer, whereas the inner and bottom layers are grounded planes that provide a solid ground for the RF transmission lines. The top dielectric material is 8mil Rogers RO4003, offering optimal high-frequency performance. The middle and bottom dielectric materials provide mechanical strength. The total board thickness is 62mil, which allows edge launch RF connectors to be placed at the board edges.

The RF transmission lines are designed using a coplanar waveguide (CPWG) model with a width of 14mil and a ground spacing of 7mil to have a single-ended characteristic impedance of 50Ω. Ground via fences are arranged on both sides of the CPWG to improve isolation between nearby RF lines and other signal lines.

The exposed ground pad of the ADRF5203, which is soldered on the PCB ground pad, is the main thermal conduit for heat dissipation. The PCB ground pad is densely populated with filled, through vias to provide the lowest possible thermal resistance path from the top to the bottom of the PCB. The connections from the package ground leads to ground are kept as short as possible.

## POWER SUPPLY AND CONTROL INPUTS

The ADRF5203-EVALZ has two power-supply inputs, three digital control inputs, and a ground, as shown in Table 1. The DC test points are populated on VDD, VSS, CTRL, EN and HIGHZ. The ground reference must be connected to GND. A 12V supply is connected to the DC test points on VDD, and a -12V supply is connected to the DC test points on VSS. Connect CTRL, EN and HIGHZ to 3.3V or 0V. The typical supply current consumption for the ADRF5203 is +19mA from VDD and -18mA from VSS.

The VDD and VSS supply pins of the ADRF5203 are decoupled with 100μF capacitors.

Table 1. Power-Supply and Control Inputs

| Test Points | Description |
| - | - |
| VDD | Positive supply voltage |
| VSS | Negative supply voltage |
| CTRL | Control input voltage |
| EN | Enable input voltage |
| HIGHZ | High-Z control voltage |
| GND | Ground |

## EVALUATION BOARD HARDWARE

## RF INPUTS AND OUTPUTS

The ADRF5203-EVALZ has 10 edge-mounted, 2.92mm connectors for the RF inputs and outputs, as shown in Table 2.

Table 2. RF Inputs and Outputs

| 2.92mm Connectors | Description |
| - | - |
| RFCP | RF common positive port |
| RFCN | RF common negative port |
| RF1P | RF Throw 1 positive port |
| RF1N | RF Throw 1 negative port |
| RF2P | RF Throw 2 positive port |
| RF2N | RF Throw 2 negative port |
| THRU1 | Thru line input and output |
| THRU2 | Thru line input and output |
| THRU3 | Thru line input and output |
| THRU4 | Thru line input and output |

The through calibration line, connecting the THRU1, THRU2, THRU3, and THRU4 RF connectors, calibrates out the board loss effects from the measurement of the ADRF5203-EVALZ to determine the device performance at the pins of the IC. Figure 3 shows the typical board loss for the ADRF5203-EVALZ at room temperature, as well as the embedded and de-embedded insertion loss for the ADRF5203.

Figure 3. Insertion Loss vs. Frequency

<!-- image -->

## TEST PROCEDURE

## BIASING SEQUENCE

To bias up the ADRF5203-EVALZ, perform the following steps:

1. Ground the GND test point.
2. Bias up the VDD test point.
3. Bias up the VSS test point
4. Bias up the CTRL, EN, and HIGHZ test points.
5. Apply the RF input signal.

The ADRF5203-EVALZ is shipped fully assembled and tested. Figure 4 provides a basic test setup diagram to evaluate the s-parameters using a network analyzer. Perform the following steps to complete the test setup and to verify the operation of the ADRF5203-EVALZ:

1. Connect the GND test point to the ground terminal of the power supply.
2. Connect the VDD test point to the voltage-output terminal of the +12V DC power supply.
3. Connect the VSS test point to the voltage-output terminal of the -12V DC power supply.
4. Connect the CTRL, EN, and HIGHZ test points to the voltageoutput terminal of the 3.3V DC power supply. The ADRF5203 can be configured in different modes by connecting the CTRL test point to 3.3V or 0V, as shown in Table 3.
5. Connect a calibrated network analyzer to the RFCP, RFCN, RF1P, RF1N, RF2P, and RF2N 2.92mm connectors. If the network analyzer port count is not enough, terminate unused RF ports with 50Ω. Sweep the frequency from 10MHz to 15GHz and set the power to -10dBm.

Additional test equipment is required to fully evaluate the functions and performance of the ADRF5203.

For third-order intercept point evaluation, use two signal generators and a spectrum analyzer. A high-isolation balun power combiner is also recommended.

Table 3. Control Voltage Truth Table

| Digital Control | Inputs | RF Paths 1 |
| - | - | - |
| EN | CTRL | RF2 to RFC |
| Low | Low | Insertion loss (on) |
| Low | High | Isolation (off) |
| High | Low | Isolation (off) |
| High | High | Isolation (off) |

For power compression evaluation and power handling evaluation, use a 2-channel power meter and a signal generator. A high enough power amplifier is also recommended at the input. Test accessories, such as baluns, couplers, and attenuators, must have enough power handling.

Note that the measurements performed at the 2.92mm connectors of the ADRF5203-EVALZ include the losses of the 2.92mm connectors and the PCB. The thru line must be measured to calibrate out the effects on the ADRF5203-EVALZ. The thru line is the summation of an RF input line and an RF output line that are connected to the ADRF5203-EVALZ and equal in length.

Figure 4. Test Setup Diagram

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ASSEMBLY DIAGRAM

Figure 5. ADRF5203-EVALZ Evaluation Board Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ASSEMBLY DIAGRAM

Figure 6. ADRF5203-EVALZ Evaluation Board Assembly Diagram

<!-- image -->

00

## ORDERING INFORMATION

## EVALUATION BOARDS

Table 4. Evaluation Boards

| Model 1 | Description |
| - | - |
| ADRF5203-EVALZ | Evaluation Board |

## BILL OF MATERIALS

Table 5. Bill of Materials for ADRF5203-EVALZ

| Quantity | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 2 | R6, R7 | 0Ω resistors, surface-mounted device (SMD), jumper, 1/10W, 0402, AEC-Q200 | Panasonic | ERJ-2GE0R00X |
| 5 | C1, C4, C6, C7, C8 | 100pF ceramic capacitors, 50V, 5%, C0G, 0402, AEC-Q200 | Murata | GCM1555C1H101JA16D |
| 5 | C2, C9, C11, C12, C13 | 0.01μF ceramic capacitors, 50V, 10%, X7R, 0402, AEC-Q200 | Murata | GCM155R71H103KA55D |
| 2 | C3, C10 | 10μF ceramic capacitors, 10V, 20%, X5R, 0402 | Murata | GRM155R61A106ME11D |
| 2 | C15, C16 | 100μF tantalum capacitors, 25V, 20%, 7343-43, 0.3Ω | Avx | TAJE107M025RNJ |
| 4 | CTRL, EN, HIGHZ, VCM1, VCM2, VDD, VSS, GND | Connector, PCB test points | Components Corporation | TP104-01-xx |
| 6 | RFCP, RFCN, RF1P, RF1N, RF2P, RF2N | Edge-mount 2.92mm connectors | SRI Connector Gage Co. | 25-146-1000-92 |
| 1 | U1 | DC to 12GHz, differential, nonreflective, silicon SPDT switch | Analog Devices, Inc | ADRF5203BCPZN |
| 1 | PCB | ADRF5203-EVALZ | Analog Devices | BR-065972 |
| 4 | THRU1, THRU2, THRU3, THRU4 | Edge-mount 2.92mm connectors, do not install (DNI) | SRI Connector Gage Co. | 25-146-1000-92 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->