<!-- lastmod 2020-10-12 -->
<!-- image -->

## ADPA7007-EVALZ User Guide UG-1685

One Technology Way · P.O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADPA7007 20 GHz to 44 GHz, GaAs, pHEMT, 31.5 dBm (&gt;1 W), MMIC Power Amplifier

## FEATURES

2-layer Rogers 4350B evaluation board with heat sink End launch 2.9 mm RF connectors Through calibration path

## EVALUATION KIT CONTENTS

2-layer Rogers 4350B evaluation board with heat sink

## EQUIPMENT NEEDED

RF signal generator RF spectrum analyzer RF network analyzer 5 V, 2.5 A power supply Externally biased mode, -1.5 V, 100 mA power supply

## GENERAL DESCRIPTION

The ADPA7007-EVALZ consists of a 2-layer printed circuit board (PCB) fabricated from 10 mil thick Rogers 4350B copper clad mounted to an aluminum heat sink. The ADPA7007EVALZ uses the same PCB as the ADPA7005-EVALZ but with the ADPA7007 populated on the board. The heat sink assists in providing thermal relief to the ADPA7007 as well as mechanical support to the PCB. Mounting holes on the heat sink allow it to be attached to larger heat sinks for improved thermal management. The RFIN and RFOUT ports are populated by 2.9 mm female coaxial connectors and their respective RF traces are of 50 Ω characteristic impedance. The board is populated with components suitable for use over the entire operating temperature range of the device.

RF traces are 50 Ω grounded coplanar waveguide. Package ground leads and the exposed pad connect directly to the ground plane. Multiple vias are used to connect the top and bottom ground planes, with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction to the heat sink.

The power supply decoupling capacitors on the evaluation board represent the configuration that was used to characterize and qualify the device. The number of capacitors can be reduced but this scope varies from system to system. The general guidance is to first remove or combine the largest capacitors that are farthest from the device.

Consult the ADPA7007 data sheet in conjunction with this user guide when working with the ADPA7007-EVALZ board.

## ADPA7007-EVALZ EVALUATION BOARD PHOTOGRAPHS

Figure 1. Primary Side

<!-- image -->

Figure 2. Secondary Side

<!-- image -->

22179 -002

## UG-1685

## TABLE OF CONTENTS

| Features.............................................................................................. 1 |
| - |
| Evaluation Kit Contents .................................................................. 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| ADPA7007-EVALZ Evaluation Board Photographs..................... 1 |
| Revision History ............................................................................... 2 |

## REVISION HISTORY

10/2020-Revision 0: Initial Version

<!-- image -->

## [ADPA7007-EVALZ User Guide](https://www.analog.com/eval-adpa7007?doc=adpa7007-evalz-ug-1685.pdf)

| Operating the ADPA7007-EVALZ.................................................3 |
| - |
| Through Calibration Path............................................................3 |
| Evaluation Board Schematic and Artwork....................................4 |
| Ordering Information.......................................................................5 |

Bill of Materials .............................................................................5

## OPERATING THE ADPA7007-EVALZ

The ADPA7007 operates in externally biased mode. For the externally biased configuration, adjust VGG1 within -1.5 V to 0 V through J5 and VGG2 within -1.5 V to 0 V through the J6 header to set the target drain current.

See the ADPA7007 data sheet for bias sequencing information.

Ground and gate control voltages are accessed through two 10-pin headers (see Table 1 for the header pinout).

Table 1. J5 and J6 Header Connections to the ADPA7007

| Header Pin No. | ADPA7007 Pin |
| - | - |
| J5 |  |
| 1 | VREF |
| 2, 4, 6 | V DD1 , V DD3 , V DD5 , respectively |
| 10 | V GG1 |
| 3, 5, 7, 8, 9 1 | GND 1 |
| J6 |  |
| 2 | VDET |
| 1, 3, 5 | V DD2 , V DD4 , V DD6 , respectively |
| 9 | V GG2 |
| 4, 6, 7, 8, 10 1 | GND 1 |

## THROUGH CALIBRATION PATH

To calibrate out board trace losses, a through (thru) calibration path is provided between J1 and J2. J1 and J2 must be populated with RF connectors to use the through calibration path.

Figure 3 shows the plot of the data in Table 2 of the through calibration path (J1 to J2). See Figure 4 for the evaluation board schematic.

Figure 3. Insertion Loss and Return Loss of Through Calibration Path

<!-- image -->

Table 2. Insertion Loss and Return Loss of Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 0.01 | -0.01 |
| 1 | -0.14 |
| 5 | -0.35 |
| 10 | -0.60 |
| 15 | -0.84 |
| 20 | -1.06 |
| 25 | -1.29 |
| 30 | -1.58 |
| 35 | -1.82 |
| 40 | -2.1 |
| 45 | -2.59 |
| 50 | -3.03 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. ADPA7007-EVALZ Assembly Drawing (Note That J1 and J2 Are Not Installed)

<!-- image -->

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 3.

| Reference Designator | Description | Manufacturer | PartNumber |
| - | - | - | - |
| C1, C2, C3, C4, C5, C6, C21, C23 C7, C8, C9, C10, C11, C12, C19, C26 C13, C14, C15, C16, C17, C18, C29, C31 J1, J2 J3, J4 J5, J6 R1, R2 U1 | Ceramic capacitor C0G, 100 pF Ceramic capacitor X7R, 0.01 µF Tantalum capacitor, 4.7 µF Connectors, 2.9 mm, K jack edge, not installed Connectors, 2.9 mm, K jack edge Connector, PCB header, vertical, dual row, 10-position, 2 mmpitch Resistor, precision, thick film chip, 100 kΩ Gallium arsenide (GaAs), pseudomorphic high electron mobility transfer (pHEMT), monolithic microwave integrated circuit (MMIC), >1 W, 20 GHz to 44 GHz power amplifier | Kemet Yageo AVX SRI Connector Gage Co SRI Connector Gage Co Molex Panasonic Analog Devices, Inc. | C0402C101J5GACTU CC0603KRX7R9BB103 TAJA475K020RNJ 25-146-1000-92 25-146-1000-92 87759-1014 ERJ-2RKF1003X ADPA7007AEHZ |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED  TO  THE  EVALUATION  BOARD  INCLUDING,  BUT  NOT  LIMITED  TO,  THE  IMPLIED  WARRANTY  OF  MERCHANTABILITY,  TITLE,  FITNESS  FOR  A  PARTICULAR  PURPOSE  OR  NONINFRINGEMENT  OF INTELLECTUAL  PROPERTY  RIGHTS.  IN  NO  EVENT  WILL  ADI  AND  ITS  LICENSORS  BE  LIABLE  FOR  ANY  INCIDENTAL,  SPECIAL,  INDIRECT,  OR  CONSEQUENTIAL  DAMAGES  RESULTING  FROM  CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG22179-10/20(0)

<!-- image -->