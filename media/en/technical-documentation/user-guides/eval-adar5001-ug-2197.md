<!-- lastmod 2024-04-18 -->
<!-- image -->

## Evaluating the ADAR5001 10 GHz to 40 GHz, 2-Way RF Splitter Combiner

## EVALUATION BOARD PHOTOGRAPHS

<!-- image -->

Figure 1. ADAR5001-EVALZ Primary Side

<!-- image -->

002

Figure 2. ADAR5001-EVALZ Secondary Side

## FEATURES

- 4-layer, Rogers RO 4350B
- 2.92 mm connectors
- Microstrip traces
- Through, open, and short calibration paths (depopulated)

## EVALUATION KIT CONTENTS

- ADAR5001-EVALZ evaluation board

## EQUIPMENT NEEDED

- RF network analyzer

## GENERAL DESCRIPTION

ADAR5001-EVALZ is a copper clad, 4-layer printed circuit board (PCB) fabricated from 0.254 mm (10 mil) thick, Rogers 4350B. The central core is prepreg, and there is an unused FR4 layer on the underside, which forms a nominal thickness of 1.574 mm (62 mils). The P1, P2, and SUM ports on the ADAR5001-EVALZ are populated with 2.92 mm, female coaxial connectors, and the corresponding microstrip RF traces have a 50 Ω characteristic impedance. To calibrate board trace losses, a through calibration path is provided between the J6 and J7 connectors. Open and short paths are provided on the J5 and J4 connectors. Connectors J4, J5, J6 and J7 are de-populated and must be added to use the calibration traces. Refer to Table 1 and Figure 3 for the through calibration path performance.

For full details on the ADAR5001, see the ADAR5001 data sheet, which must be consulted in conjunction with this user guide when using the ADAR5001-EVALZ.

## TABLE OF CONTENTS

| Features................................................................ |  |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................1 |  |

## REVISION HISTORY

3/2024-Revision 0: Initial Version

| Operating the ADAR5001-EVALZ......................... | 3 |
| - | - |
| Evaluation Board Schematic and Artwork............. | 4 |
| Ordering Information..............................................5 |  |
| Bill of Materials...................................................5 |  |

## OPERATING THE ADAR5001-EVALZ

A 2-port network analyzer is required to evaluate the ADAR5001EVALZ. The through, open, and short lines can be used to de-embed the board trace losses, but these lines must be first populated with RF connectors. Table 1 and Figure 3 show the insertion loss and return loss of the through path.

Figure 3. Return Loss and Insertion Loss of the Through Calibration Path, 10 GHz to 40 GHz

<!-- image -->

Table 1. Insertion Loss of the Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 10 | -0.83 |
| 11 | -0.91 |
| 12 | -1.01 |
| 13 | -1.06 |
| 14 | -1.14 |
| 15 | -1.23 |
| 16 | -1.27 |
| 17 | -1.29 |
| 18 | -1.40 |
| 19 | -1.47 |
| 20 | -1.46 |
| 21 | -1.59 |
| 22 | -1.68 |
| 23 | -1.61 |
| 24 | -1.73 |
| 25 | -1.81 |
| 26 | -1.75 |
| 27 | -1.89 |
| 28 | -1.96 |
| 29 | -1.90 |
| 30 | -1.98 |
| 31 | -2.07 |
| 32 | -2.09 |
| 33 | -2.13 |
| 34 | -2.28 |
| 35 | -2.39 |
| 36 | -2.42 |

Table 1. Insertion Loss of the Through Calibration Path (Continued)

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 37 | -2.72 |
| 38 | -3.29 |
| 39 | -3.93 |
| 40 | -4.96 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 4. ADAR5001-EVALZ Schematic

<!-- image -->

Figure 5. ADAR5001-EVALZ Assembly Drawing

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2. Bill of Materials for the ADAR5001-EVALZ

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| J1, J2, J3 | PCB connectors, end launch, edge-mount, 2.92 mm jack | Signal Microwave | ELF40-001 |
| U1 | 10 GHz to 40 GHz, 2-way power splitter combiner | Analog Devices, Inc. | ADAR5001ACBZ |
| J4, J5, J6, J7 (DNI) | PCB connectors, end launch, edge-mount, 2.92 mm jack (DNI) | Signal Microwave | ELF40-001 (DNI) |

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->