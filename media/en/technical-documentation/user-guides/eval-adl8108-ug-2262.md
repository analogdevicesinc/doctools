<!-- lastmod 2024-10-30 -->
<!-- image -->

Evaluating the ADL8108 1 GHz to 8 GHz, Low Noise Amplifier with Integrated Temperature Sensor and Enable and Disable Function

## FEATURES

- 4-layer, Rogers 4350B and Isola 370HR evaluation board
- End launch, 2.92 mm RF connectors
- Through calibration path (depopulated)

## EVALUATION KIT CONTENTS

- ADL8108-EVALZ evaluation board

## EQUIPMENT NEEDED

- RF signal generator
- RF spectrum analyzer
- RF network analyzer
- 5 V, 300 mA power supply

## GENERAL DESCRIPTION

The ADL8108-EVALZ is a 4-layer printed circuit board (PCB) fabricated from 10 mil thick, Rogers 4350B and Isola 370HR, copper clad, forming a nominal thickness of 62 mils. The RFIN and RFOUT ports on the ADL8108-EVALZ are populated with 2.92 mm, female coaxial connectors, and the corresponding RF traces have a 50 Ω characteristic impedance. The ADL8108-EVALZ is populated with components suitable for use over the entire -40°C to +85°C operating temperature range of the ADL8108. To calibrate board trace losses, a through calibration path is provided between the J1 and J2 connectors. J1 and J2 must be populated with RF connectors to use the through calibration path. Refer to Table 1 and Figure 4 for the through calibration path performance.

Access the ADL8108-EVALZ ground path and VDD pin through the surface-mount technology (SMT) test point connectors, GND and VDD. A supplementary test point for VRBIAS is included for simple access on the RBIAS pin (see Figure 6 for the test point locations).

The RF traces on the ADL8108-EVALZ are 50 Ω, grounded, coplanar waveguide. The package ground leads and the exposed pad connect directly to the ground plane. Multiple vias connect the top and bottom ground planes with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction.

The power supply decoupling capacitors on the ADL8108-EVALZ represent the configuration used to characterize and qualify the device.

For full details on the ADL8108, see the ADL8108 data sheet, which must be consulted in conjunction with this user guide when using the ADL8108-EVALZ.

## EVALUATION BOARD PHOTOGRAPHS

Figure 1. ADL8108-EVALZ Primary Side

<!-- image -->

Figure 2. ADL8108-EVALZ Secondary Side

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ |  |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |

## REVISION HISTORY

10/2024-Revision 0: Initial Version Operating the ADL8108-EVALZ............................ 3

Recommended Bias Sequencing.......................4

Evaluation Board Schematic and Artwork............. 5

Ordering Information..............................................7

Bill of Materials................................................... 7

## OPERATING THE ADL8108-EVALZ

A 5 V, 300 mA power supply is required to provide the bias to the ADL8108 when using the ADL8108-EVALZ. Connect the 5 V power supply to the SMT test points, VDD and VBTEMP. Connect the ground reference to the GND test point. To measure the output voltage of the integrated temperature sensor, connect a digital voltage meter to the VTEMP SMT test point. To disable the ADL8108 using the VPD pin of the ADL8108-EVALZ, increase the voltage on the VPD pin to at least 1.9 V. To dynamically evaluate the enable or disable response time, remove R1, install a Subminiature Version A (SMA) connector on J3, and install a 50 Ω resistor on R5.

Then, apply an enable or disable signal to J3 from a digital pulse generator.

Refer to the ADL8108 data sheet for the recommended resistor values to achieve different supply currents. The default value of the external resistor, R3, connected on the ADL8108-EVALZ is 1270 Ω, which is the same value used to characterize the ADL8108.

The following bias conditions are recommended to achieve the performance specified in the ADL8108 data sheet: V DD = 5 V, total supply current (I DQ ) = 90 mA, and bias resistance (R BIAS ) = 1270 Ω.

Figure 3. ADL8108-EVALZ Operating Block Diagram

<!-- image -->

## OPERATING THE ADL8108-EVALZ

## RECOMMENDED BIAS SEQUENCING

## During Power-Up

To power up the ADL8108-EVALZ, take the following bias sequencing steps:

1. Connect the power supply to VDD and VBTEMP.
2. Set the VDD and VBTEMP supply to 5 V.
3. Apply the RF input signal.

## During Power-Down

To power down the ADL8108-EVALZ, take the following bias sequencing steps:

1. Turn off the RF input signal.
2. Set the VDD and VBTEMP supply to 0 V.

Figure 4. Insertion Loss and Return Loss of the Through Calibration Path

<!-- image -->

Table 1. Insertion Loss of the Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 1 | -0.005 |
| 2 | -0.075 |
| 3 | -0.11 |
| 4 | -0.154 |
| 5 | -0.177 |
| 6 | -0.202 |
| 7 | -0.235 |
| 8 | -0.281 |
| 9 | -0.351 |
| 10 | -0.424 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. ADL8108-EVALZ Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 6. ADL8108-EVALZ Assembly Drawing (J1, J2, and J3 Are Not Installed)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2. Bill of Materials

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1, C3, C5, C6 | Capacitors, ceramic, 1000 pF, 16 V, 10%, X7R, 0402 | Yageo | CC0402KRX7R7BB102 |
| C2 | Capacitor, ceramic, 0.1 μF, 16 V, 10%, X7R, 0402 | Kemet | C0402C104K4RACTU |
| RFIN, RFOUT | Connectors, 2.92 mm, jack edge | SRI Connector Gage Co. | 25-146-1000-92 |
| VDD, GND, VRBIAS, VTEMP, VBTEMP, VPD | Connectors, SMT test points | Keystone Electronics | 5016 |
| J1, J2, J3 | Connectors, 2.92 mm, jack edge, do not install (DNI) | SRI Connector Gage Co. | 25-146-1000-92 |
| R1 | Resistor, 0402, SMD chip, precision, 0 Ω | Panasonic | ERJ-2GE0R00X |
| R2 | Resistor, 0402, SMD chip, precision, 1.27 kΩ | Panasonic | ERJ-2RKF1271X |
| R3 | Resistor, 0402, SMD chip, precision, 0 Ω, DNI | Panasonic | ERJ-2GE0R00X |
| R4 | Resistor, 0402, SMD chip, DNI | Not available | Not available |
| R5 | Resistor, 0402, SMD chip, precision, 50 Ω, DNI | Vishay | FC0402E50R0FST1 |
| U1 | 1 GHz to 8 GHz, low noise amplifier with integrated temperature sensor and enable and disable function | Analog Devices, Inc. | ADL8108ACPZN |

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->