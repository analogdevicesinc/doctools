<!-- lastmod 2025-03-25 -->
<!-- image -->

## Evaluating the ADL8113 10MHz to 12GHz Low Noise Amplifier with 10MHz to 14GHz Bypass Switches

## FEATURES

- 4-layer, Rogers 4350B and Isola 370HR evaluation board
- End launch, 2.92mm RF connectors
- Through calibration path (depopulated)

## EVALUATION KIT CONTENTS

- ADL8113-EVALZ evaluation board

## EQUIPMENT NEEDED

- RF signal generator
- RF spectrum analyzer
- RF network analyzer
- 5V, 300mA power supply
- +3.3V and -3.3V, 100mA power supplies

## GENERAL DESCRIPTION

The ADL8113-EVALZ consist of a 4-layer printed circuit board (PCB) fabricated from 0.254mm (10mil) thick, Rogers 4350B and Isola 370HR, copper clad, forming a nominal thickness of 1.60mm (63mils). The RFIN and RFOUT ports on the ADL8113-EVALZ are populated with 2.92mm, female coaxial connectors. The ADL8113EVALZ is populated with components suitable for use over the entire -40°C to +85°C operating temperature range of the ADL8113. To calibrate board trace losses, two through calibration paths are provided. Install RF connectors in the J5, J6, J11, and J12 positions to use the through calibration paths. Refer to Table 1 for the through calibration RF path performance.

Access the ADL8113-EVALZ power supply and digital control pins through the surface-mount technology (SMT) test point connectors, VDD PA, VBIAS, GND, VDD\_SW, VSS, VA, and VB.

The RF traces on the ADL8113-EVALZ are 50Ω, grounded, coplanar waveguides. The package ground leads and the exposed pad connect directly to the ground plane. Multiple vias connect the top and bottom ground planes with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction to the ADL8113-EVALZ.

Figure 5 shows the ADL8113-EVALZ schematic and configuration used to characterize and qualify the device.

For full details on the ADL8113, see the ADL8113 data sheet, which must be consulted in conjunction with this user guide when using the ADL8113-EVALZ.

## EVALUATION BOARD PHOTOGRAPHS

Figure 1. ADL8113-EVALZ Primary Side

<!-- image -->

Figure 2. ADL8113-EVALZ Secondary Side

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ |  |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |

## REVISION HISTORY

3/2025-Revision 0: Initial Version Operating the ADL8113-EVALZ.............................3

Recommended Bias Sequencing.......................4

Evaluation Board Schematic and Artwork............. 5

Ordering Information..............................................7

Bill of Materials................................................... 7

## OPERATING THE ADL8113-EVALZ

Connect a +3.3V, 10mA and a -3.3V, 100mA power supply to the VDD\_SW and VSS test points of the ADL8113-EVALZ to provide biasing to the VDD2 and VSS2 pins of the ADL8113. Connect the ground reference to the GND test point, and connect a 5V, 300mA power supply to the VDD PA SMT test point. The VBIAS test point can be leveraged to apply 5V. It is not required for this test point to be biased for normal operation because R2 acts as a 0Ω jumper between both paths. To enable the two digital control input pins, VA and VB, connect to either a 0V (GND) or 3.3V supply. Refer to the truth table in the ADL8113 data sheet for the appropriate digital control configurations.

Connect a signal generator and spectrum analyzer to the evaluation board as shown in Figure 3. If the bias level of the input or output signals are not equal to 0V, an external DC block must be inserted.

Figure 3. ADL8113-EVALZ Operating Block Diagram

<!-- image -->

Refer to the ADL8113 data sheet for the recommended resistor values to set the different supply currents. The default value of the external resistor, R1, connected on the ADL8113-EVALZ is 280Ω, which is the same value used to characterize the ADL8113.

The following bias conditions are recommended to achieve the performance specified in the ADL8113 data sheet:

- VDD1 = 5V
- Total supply current (I DQ ) = 110mA
- Bias resistance signal (R BIAS ) = 280Ω

## OPERATING THE ADL8113-EVALZ

## RECOMMENDED BIAS SEQUENCING

## During Power-Up

To power up the ADL8113-EVALZ, take the following bias sequencing steps:

1. Set the VDD\_SW supply to 3.3V.
2. Set the VSS supply to -3.3V.
3. Set the VDD PA supply to 5V.
4. Set the VA supply to either 0V (GND) or 3.3V.
5. Set the VB supply to either 0V (GND) or 3.3V.
6. Apply the RF input signal.

## During Power-Down

To power down the ADL8113-EVALZ, take the following bias sequencing steps:

1. Turn off the RF input signal.
2. Set the VB supply to 0V (GND).
3. Set the VA supply to 0V (GND).
4. Set the VDD PA supply to 0V.
5. Set the VSS supply to 0V.
6. Set the VDD\_SW supply to 0V.

Figure 4. Return Loss and Insertion Loss of the J6 to J5 and from the J11 to J12 Through Calibration Paths

<!-- image -->

Table 1. Insertion Loss of the J6 to J5 and from the J11 to J12 Through Calibration Paths

|  | Insertion Loss (dB) | Insertion Loss (dB) |
| - | - | - |
| Frequency (GHz) | Short (J6 to J5) | Long (J11 to J12) |
| 0.01 | +0.001 | -0.025 |
| 0.10 | -0.009 | -0.044 |
| 1.0 | -0.03 | -0.136 |
| 2.0 | -0.06 | -0.211 |
| 3.0 | -0.09 | -0.259 |
| 4.0 | -0.12 | -0.312 |
| 5.0 | -0.15 | -0.379 |
| 6.0 | -0.18 | -0.443 |
| 7.0 | -0.22 | -0.507 |
| 7.6 | -0.24 | -0.551 |
| 8.0 | -0.25 | -0.579 |
| 9.0 | -0.29 | -0.647 |
| 10.0 | -0.34 | -0.717 |
| 11.0 | -0.39 | -0.775 |
| 12.0 | -0.43 | -0.832 |
| 13.0 | -0.47 | -0.905 |
| 14.0 | -0.52 | -0.987 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. ADL8113-EVALZ Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 6. ADL8113-EVALZ Assembly Drawing (J5, J6, J11, and J12 Are Not Installed)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2. Bill of Materials

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 | Capacitor, ceramic, 10pF, 25V, 5%, C0G, 0201 | Murata | GRM0335C1E100JA01D |
| VDD PA, VBIAS, GND, VDD_SW, VSS | Connectors, SMT test points | Keystone Electronics | 5016 |
| J1 (RFIN), J2 (RFOUT), J7 (OUT A), J8 (IN A), J9 (OUT B), J10 (IN B) | Connectors, 2.92mm, jack edge | SRI Connector Gage Co. | 25-146-1000-92 |
| J6, J5, J11, J12 | Connectors, 2.92mm, jack edge (not installed) | SRI Connector Gage Co. | 25-146-1000-92 |
| R1 | Resistor, 280Ω, 1%, 1/10W, 0402 | Panasonic | ERJ-2RKF2800X |
| R2 | Resistor, 0Ω, 1%, 1/10W, 0402 | Panasonic | ERJ-2GE0R00X |
| U1 | 10MHz to 12GHz low noise amplifier with 10MHz to 14GHz bypass switches | Analog Devices, Inc. | ADL8113 |

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->