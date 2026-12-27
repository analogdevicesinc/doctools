<!-- lastmod 2023-11-10 -->
<!-- image -->

## EV2HMC788ALP2, HMC788A Evaluation Board with Surface-Mount Wideband Bias Tee User Guide

## FEATURES

- 4-layer, Rogers 4350B and Isola 370HR evaluation board
- On-board wideband surface-mount bias tee
- End launch, 3.5 mm RF connectors
- Through calibration path (depopulated)

## EVALUATION KIT CONTENTS

- EV2HMC788ALP2 evaluation board

## EQUIPMENT NEEDED

- RF signal generator
- RF spectrum analyzer
- RF network analyzer
- 5 V, 200 mA power supply

## GENERAL DESCRIPTION

The EV2HMC788ALP2 consists of a 4-layer printed circuit board (PCB) fabricated from 10 mil thick, Rogers 4350B and Isola 370HR, copper clad, forming a nominal thickness of 62 mils and includes a surface mount wideband bias tee circuit. The RFIN and RFOUT ports on the EV2HMC788ALP2 are populated with 3.5 mm, female coaxial connectors, and the corresponding RF traces have a 50 Ω characteristic impedance. The EV2HMC788ALP2 is populated with components suitable for use over the entire -40°C to +85°C operating temperature range of the HMC788A. To calibrate board trace losses, a through calibration path is provided between the J1 and J2 connectors. J1 and J2 must be populated with RF connectors to use the through calibration path. Refer to Figure 3 and Table 1 for the through calibration path performance.

Access the EV2HMC788ALP2 ground path and RF OUT /V CC pin through the surface-mount technology (SMT) test point connectors, GND and VCC (see Figure 11 for the test point assembly).

The RF traces on the EV2HMC788ALP2 are 50 Ω, grounded, coplanar waveguide. The package ground leads and the exposed pad connect directly to the ground plane. Multiple vias connect the top and bottom ground planes with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction to the heat spreader.

For full details on the HMC788A, see the HMC788A data sheet, which must be consulted in conjunction with this user guide when using the EV2HMC788ALP2.

## EVALUATION BOARD PHOTOGRAPHS

Figure 1. EV2HMC788ALP2 Primary Side

<!-- image -->

Figure 2. EV2HMC788ALP2 Secondary Side

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ |  |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |
| Operating the EV2HMC788ALP2..........................3 |  |

## REVISION HISTORY

10/2023-Revision 0: Initial Version Recommended Bias Sequencing.......................3

EV2HMC788ALP2 Typical Response................... 4

Evaluation Board Schematic and Artwork............. 5

Ordering Information..............................................6

Bill of Materials................................................... 6

## OPERATING THE EV2HMC788ALP2

A 5 V, 200 mA power supply is required to provide the bias to the HMC788A when using the EV2HMC788ALP2. Connect the 5 V power supply to the SMT test point labeled VCC. Connect the ground reference to the GND test point.

The following bias conditions are recommended to achieve the performance specified in the HMC788A data sheet: VCC = 5 V, total current (I CC ) = 76 mA.

## RECOMMENDED BIAS SEQUENCING

## During Power-Up

To power up, follow this bias sequence:

1. Set VCC to 5 V.
2. Apply the RF signal.

## During Power-Down

To power down, follow this bias sequence:

1. Turn off the RF signal.
2. Set VCC to 0 V.

Figure 3. Insertion Loss and Return Loss of the Through Calibration Path, 0 GHz to 12 GHz

<!-- image -->

Table 1. Insertion Loss of the Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 0.01 | 0.049 |
| 0.1 | -0.014 |
| 0.5 | -0.036 |
| 1.0 | -0.073 |
| 2.0 | -0.14 |
| 3.0 | -0.188 |
| 4.0 | -0.236 |
| 5.0 | -0.292 |
| 6.0 | -0.358 |
| 7.0 | -0.425 |
| 8.0 | -0.486 |
| 9.0 | -0.54 |
| 10 | -0.627 |
| 11 | -0.733 |
| 12 | -0.872 |

For the typical response of the EV2HMC788A using the calibration path, see the EV2HMC788ALP2 Typical Response section.

## EV2HMC788ALP2 TYPICAL RESPONSE

<!-- image -->

Figure 4. Gain vs. Frequency at Various Temperatures, 0.01 GHz to 2 GHz

<!-- image -->

Figure 5. Input Return Loss vs. Frequency at Various Temperatures, 0.01 GHz to 2 GHz

<!-- image -->

Figure 6. Output Return Loss vs. Frequency at Various Temperatures, 0.01 GHz to 2 GHz

<!-- image -->

Figure 7. Broadband Gain vs. Frequency at Various Temperatures, 2 GHz to 12 GHz

Figure 8. Input Return Loss vs. Frequency at Various Temperatures, 2 GHz to 12 GHz

<!-- image -->

Figure 9. Output Return Loss vs. Frequency at Various Temperatures, 2 GHz to 12 GHz

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 10. EV2HMC788ALP2 Schematic

<!-- image -->

Figure 11. EV2HMC788ALP2 Assembly Drawing (J1 and J2 are Not Installed)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2.

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1, C5 C3 C4 C20, C21 L2 RFIN, RFOUT VCC, GND J1, J2 U1 | Ceramic capacitors, 0201, surface-mount device (SMD), 0.1 μF Ceramic capacitors, C0G (NP0), 0201, SMD, general-purpose, 10 pF Ceramic capacitors, X7R, 0402, SMD, soft termination, 0.1 μF Ceramic capacitors, 0201, SMD, 0.1 μF, do not install (DNI) Chip inductor, 0402, 1.5 Ω DCR, 230 mA, 0.9 μH, 5% Connectors, 3.5 mm, jack edge Connectors, SMT test points Connectors, 3.5 mm, jack edge, DNI Gallium arsenide (GaAs), pseudomorphic high electron mobili- | American Technical Ceramics Murata TDK American Technical Ceramics Coilcraft Inc. SRI Connector Gage Co. Keystone Electronics SRI Connector Gage Co. Analog Devices, Inc. | 531Z104KTR16T GRM0335C1E100JA01D C1005X7R1H104K050BE 531Z104KTR16T 0402DF-901XJRW 21-146-1000-01 5016 21-146-1000-01 HMC788ALP2E |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->