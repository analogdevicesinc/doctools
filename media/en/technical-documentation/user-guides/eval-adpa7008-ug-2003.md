<!-- lastmod 2026-02-10 -->
<!-- image -->

## Evaluating the ADPA7008 20 GHz to 54 GHz, GaAs, pHEMT, 31 dBm (1 W) Power Amplifier

## FEATURES

- 2-layer Rogers 4003C evaluation board with heat spreader
- End launch 2.9 mm RF connectors
- Through calibration path

## EVALUATION KIT CONTENTS

- 2-layer Rogers 4003C evaluation board with heat spreader

## EQUIPMENT NEEDED

- RF signal generator
- RF spectrum analyzer
- RF network analyzer
- 5 V, 2.5 A power supply
- -1.5 V, 10 mA power supply

## GENERAL DESCRIPTION

The ADPA7008-EVALZ consists of a 2-layer printed circuit board (PCB) fabricated from 10 mil thick Rogers 4003C copper clad mounted to an aluminum heat spreader. The heat spreader assists in providing thermal relief to the ADPA7008 as well as mechanical support to the PCB. Mounting holes on the heat spreader allow it to be attached to larger heat sinks for improved thermal management. The RFIN and RFOUT ports are populated by 1.85 mm female coaxial connectors, and their respective RF traces are of 50 Ω characteristic impedance. The ADPA7008-EVALZ is populated with components suitable for use over the entire operating temperature range of the ADPA7008.

RF traces are 50 Ω grounded coplanar waveguide. Package ground leads and the exposed pad connect directly to the ground plane. Multiple vias are used to connect the top and bottom ground planes, with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction to the heat spreader.

The power supply decoupling capacitors shown in the Figure 4 represent the configuration that was used to characterize and qualify the device. It is possible to reduce the number of capacitors; however, this reduction varies by system. It is instead recommended to first remove or combine the largest capacitors that are farthest from the device.

Consult the ADPA7008 data sheet in conjunction with this user guide when working with the ADPA7008-EVALZ board.

## ADPA7008-EVALZ EVALUATION BOARD PHOTOGRAPHS

Figure 1. Primary Side

<!-- image -->

Figure 2. Secondary Side

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ 1 Evaluation Kit Contents......................................... 1 Equipment Needed................................................1 General Description...............................................1 | Operating the ADPA7008-EVALZ..........................3 Through Calibration Path .................................. Evaluation Board Schematic and Artwork............. 4 Ordering Information..............................................5 |
| - | - |
|  | 3 |
| ADPA7008-EVALZ Evaluation Board | Bill of Materials...................................................5 |
| Photographs........................................................ 1 |  |
| REVISION HISTORY | REVISION HISTORY |
| 2/2026-Rev. 0 to Rev. A | 2/2026-Rev. 0 to Rev. A |
| Change to Features Section............................................................................................................................1 | Change to Features Section............................................................................................................................1 |
| Change to Evaluation Kit Contents Section.....................................................................................................1 | Change to Evaluation Kit Contents Section.....................................................................................................1 |
| Change to General Description Section...........................................................................................................1 | Change to General Description Section...........................................................................................................1 |
| Changes to Figure 4........................................................................................................................................ 4 | Changes to Figure 4........................................................................................................................................ 4 |

7/2021-Revision 0: Initial Version

## OPERATING THE ADPA7008-EVALZ

The ADPA7008 operates by externally biasing the gate voltage. Adjust VGG1 within the -1.5 V to 0 V range through J5 or VGG2 within the -1.5 V to 0 V range through the J6 header to set the target drain current.

See the ADPA7008 data sheet for the bias sequencing information.

Ground and gate control voltages are accessed through two 10 -pin headers (see Table 1 for the header pinout).

Table 1. J5 and J6 Header Connections to the ADPA7008

| Header Pin No. | ADPA7008 Pin |
| - | - |
| J5 |  |
| 1 | VGG1 |
| 5, 7, 9 | VDD1, VDD3, VDD5, respectively |
| 10 | VREF |
| 2, 3, 4, 6, 8 1 | GND 1 |
| J6 |  |
| 2 | VGG2 |
| 6, 8, 10 | VDD2, VDD4, VDD6, respectively |
| 9 | VDET |
| 1, 3, 4, 5, 7 1 | GND 1 |

## THROUGH CALIBRATION PATH

To calibrate out board trace losses, a through (thru) calibration path is provided between J1 and J2. J1 and J2 must be populated with RF connectors to use the through calibration path.

Figure 3 shows the plot of the data in Table 2 of the through calibration path (J1 to J2). See Figure 4 for the evaluation board schematic.

Figure 3. Insertion Loss and Return Loss of Through Calibration Path

<!-- image -->

Table 2. Insertion Loss and Return Loss of Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 0.01 | -0.01 |
| 1 | -0.18 |
| 5 | -0.54 |
| 10 | -0.92 |
| 15 | -1.20 |
| 20 | -1.51 |
| 25 | -1.87 |
| 30 | -2.02 |
| 35 | -2.20 |
| 40 | -2.45 |
| 45 | -2.73 |
| 50 | -3.08 |
| 55 | -3.52 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 4. ADPA7008-EVALZ Evaluation Board Schematic

<!-- image -->

Figure 5. ADPA7008-EVALZ Assembly Drawing (Note That J1 and J2 Are Not Installed)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 3.

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1, C2, C3, C4, C5, C6, C21, C23 C7, C8, C9, C10, C11, C12, C13, C14, C15, C16, C17, C18, J1, J2 RFIN, RFOUT J5, J6 R1, R2 | Ceramic capacitors, C0G, 100 pF Ceramic capacitors, X7R, 0.01 µF Tantalum capacitors, 4.7 µF CONN-PCB, 1.85 MM, Coax, 50 Ω, 67 CONN-PCB, 1.85 MM Coax, 50 Ω, 67 Connectors, PCB header, vertical, dual 10 - position, 2 mm pitch | Kemet Yageo AVX HIROSE HIROSE Molex Panasonic | C0402C101J5GACTU CC0603KRX7R9BB103 |
| C19, C26 |  |  |  |
| C29, C31 |  |  | TAJA475K020RNJ |
|  | GHZ | ELECTRIC CO. | HV-LR-SR2(12) |
|  | GHZ | ELECTRIC CO. | HV-LR-SR2(12) |
|  | row, |  | 87759-1014 |
|  | Resistors, precision, thick film chip, 100 kΩ |  | ERJ-2RKF1003X |
| U1 | Gallium arsenide (GaAs), pseudomorphic high electron mobility transfer (pHEMT), monolithic microwave integrated circuit (MMIC), 1 W, 20 GHz to 54 GHz power amplifier | Analog Devices, Inc. | ADPA7008AEHZ |
| Not applicable | Aluminum heat spreader, 02.51 in. × 1.9 in. | Not applicable | Not applicable |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->