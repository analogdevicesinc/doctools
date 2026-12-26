<!-- lastmod 2023-07-28 -->
<!-- image -->

## Evaluating the ADL8102 Wideband, Low Noise Amplifier, Single Positive Supply, 1 GHz to 20 GHz

## FEATURES

- 2-layer Rogers 4350B evaluation board
- End launch, 2.9 mm RF connectors
- Through calibration path (depopulated)

## EVALUATION KIT CONTENTS

- ADL8102-EVALZ evaluation board

## EQUIPMENT NEEDED

- RF signal generator
- RF spectrum analyzer
- RF network analyzer
- 5 V, 500 mA power supply

## DOCUMENTS NEEDED

- ADL8102 data sheet

## GENERAL DESCRIPTION

The ADL8102-EVALZ is a 2-layer printed circuit board (PCB) fabricated from 10 mil thick, Rogers 4350B, and copper clad.

The RFIN and RFOUT ports on the ADL8102-EVALZ are populated with 2.9 mm, female coaxial connectors, and the corresponding RF traces have a 50 Ω characteristic impedance. The ADL8102-EVALZ is populated with components suitable for use over the entire -40°C to +85°C operating temperature range.

To calibrate board trace losses, a through calibration path, THRUCAL, is provided between the J1 and J2 connectors. J1 and J2 must be populated with RF connectors to use the through calibration path. For the through calibration path performance, see Table 1 and Figure 3.

Access the ADL8102-EVALZ ground path and the VDD pin through the surface-mount technology (SMT) test point connectors, GND, and VDD. A supplementary test point for VBIAS is included for simple access on the RBIAS pin (for the test point locations, see Figure 5).

The RF traces on the ADL8102-EVALZ are 50 Ω, grounded, coplanar waveguide. The package ground leads and the exposed pads connect directly to the ground plane. Multiple vias connect the top and bottom ground planes with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction.

The power-supply decoupling capacitors on the ADL8102-EVALZ represent the configuration used to characterize and qualify the device.

Full specifications on the ADL8102 are available in the ADL8102 data sheet available from Analog Devices, Inc., and must be consulted with this user guide when using the ADL8102-EVALZ evaluation board.

## ADL8102-EVALZ EVALUATION BOARD PHOTOGRAPHS

Figure 1. ADL8102-EVALZ Primary Side

<!-- image -->

Figure 2. ADL8102-EVALZ Secondary Side

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ |  |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| General Description...............................................1 |  |
| ADL8102-EVALZ Evaluation Board Photographs. | 1 |

## REVISION HISTORY

7/2023-Revision 0: Initial Version

| Operating the ADL8102-EVALZ............................ | 3 |
| - | - |
| Recommended Bias Sequencing.......................3 |  |
| Evaluation Board Schematic and Artwork............. | 4 |
| Ordering Information..............................................5 |  |
| Bill of Materials...................................................5 |  |

## OPERATING THE ADL8102-EVALZ

A 5 V, 500 mA power supply is required to provide the bias to the ADL8102 when using the ADL8102-EVALZ. Connect the 5 V power supply to the VDD test point. Connect the ground reference to the GND test point.

For the recommended resistor values to achieve different supply currents, refer to the ADL8102 data sheet. The default value of the external resistor, R2, connected on the ADL8102-EVALZ is 1150 Ω, which is the same value used to characterize the ADL8102.

The following bias conditions are recommended to achieve the performance specified in the ADL8102 data sheet: supply voltage (V DD ) = 5 V, quiescent current (I DQ ) = 110 mA, and bias resistance (R BIAS ) = 1150 Ω.

## RECOMMENDED BIAS SEQUENCING

## During Power-Up

To power up the ADL8102-EVALZ, follow this bias sequence:

1. Connect the VDD power supply.
2. Set the VDD supply to 5 V.
3. Apply the RF input signal.

## During Power-Down

To power down the ADL8102-EVALZ, follow this bias sequence:

1. Turn off the RF input signal.
2. Set the VDD supply to 0 V.

Figure 3. Insertion Loss and Return Loss of the Through Calibration Path

<!-- image -->

Table 1. Insertion Loss of the Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) | Input Return Loss (dB) | Output Return Loss (dB) |
| - | - | - | - |
| 1 | -0.03 | -43.9 | -50.70 |
| 3 | -0.14 | -35.6 | -41.40 |
| 5 | -0.26 | -32.32 | -30.77 |
| 7 | -0.36 | -25.39 | -25.08 |
| 9 | -0.43 | -33.40 | -31.92 |
| 11 | -0.53 | -22.17 | -22.16 |
| 13 | -0.67 | -17.38 | -17.26 |
| 15 | -0.70 | -20.14 | -20.03 |
| 17 | -0.74 | -28.62 | -29.02 |
| 19 | -1.01 | -14.44 | -14.75 |
| 21 | -1.17 | -13.91 | -14.02 |
| 23 | -1.11 | -22.94 | -27.57 |
| 25 | -1.59 | -10.48 | -10.65 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

<!-- image -->

VBIAS

Figure 4. ADL8102-EVALZ Schematic

<!-- image -->

Figure 5. ADL8102-EVALZ Assembly Drawing (J1 and J2 Are Not Installed)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2. ADL8102-EVALZ Bill of Materials

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 C2 C3 C4 RFIN, RFOUT VDD, GND, VBIAS J1, J2 R1 R2 U1 | Ceramic capacitor, 1000 pF, 50 V, 10%, X7R, 0402, do not install (DNI) Capacitor, 100 pF, 50 V, 5%, 0402 Capacitor, 1000 pF, 50 V, 10%, 0402 Ceramic capacitor, 1 μF, 25 V, 10%, X5R, 0402 Connectors, 2.9 mm, jack edge Connectors, SMT test points Connectors, 2.9 mm, jack edge, do not install (DNI) Resistor, 1.15 kΩ, surface-mount device (SMD), 0.1%, 1/16 W, 0402 Resistor, 0 Ω, SMD, jumper, 1/10 W, 0402 Gallium arsenide (GaAs), pseudomorphic high electron mobility transistor (pHEMT), monolithic microwave integrated circuit (MMIC), 1 GHz to 22 GHz | TDK Corporation TDK Corporation TDK Corporation TDK Corporation SRI Connector Gage Co. Keystone Electronics SRI Connector Gage Co. Yageo Panasonic Analog Devices, Inc. | CGA2B2X7R1H102K050BA C1005NP01H101J050BA CGA2B2X7R1H102K050BA C1005X5R1E105K050BC 25-146-1000-92 5016 25-146-1000-92 RT0402BRD071K15L ERJ-2GE0R00X ADL8102 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->