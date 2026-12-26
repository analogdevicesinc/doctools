<!-- lastmod 2020-09-21 -->
<!-- image -->

## ADL8104-EVALZ Evaluation Board User Guide UG-1813

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADL8104 Wideband, High Linearity, Low Noise Amplifier, 0.4 GHz to 7.5 GHz

## FEATURES

4-layer, Rogers 4350B and Isola 370HR evaluation board End launch, 3.5 mm RF connectors Through calibration path (depopulated)

## EVALUATION KIT CONTENTS

ADL8104-EVALZ evaluation board

## EQUIPMENT NEEDED

RF signal generator RF spectrum analyzer RF network analyzer 5 V, 300 mA power supply

## GENERAL DESCRIPTION

The ADL8104-EVALZ consists of a 4-layer printed circuit board (PCB) fabricated from 10 mil thick, Rogers 4350B and Isola 370HR, copper clad, forming a nominal thickness of 62 mils. The RFIN and RFOUT ports on the ADL8104-EVALZ are populated with 3.5 mm, female coaxial connectors, and the corresponding RF traces have a 50 Ω characteristic impedance. The ADL8104EVALZ is populated with components suitable for use over the entire -40°C to +85°C operating temperature range of the ADL8104. To calibrate board trace losses, a through calibration path is provided between the J1 and J2 connectors. J1 and J2 must be populated with RF connectors to use the through calibration path. Refer to Table 1 and Figure 3 for the through calibration path performance.

Access the ADL8104-EVALZ ground path and VDD pin through the surface-mount technology (SMT) test point connectors, GND and VDD. A supplementary test point for VBIAS is included for simple access on the RBIAS pin (see Figure 5 for the test point locations).

The RF traces on the ADL8104-EVALZ are 50 Ω, grounded, coplanar waveguide. The package ground leads and the exposed pad connect directly to the ground plane. Multiple vias connect the top and bottom ground planes with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction to the heat sink.

The power supply decoupling capacitors on the ADL8104-EV ALZ represent the configuration used to characterize and qualify the device.

For full details on the ADL8104, see the ADL8104 data sheet, which must be consulted in conjunction with this user guide when using the ADL8104-EVALZ.

## EVALUATION BOARD PHOTOGRAPHS

Figure 1. ADL8104-EVALZ Primary Side

<!-- image -->

Figure 2. ADL8104-EVALZ Secondary Side

<!-- image -->

23891-001

23891-002

UG-1813

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| Evaluation Board Photographs....................................................... 1 |
| Revision History ............................................................................... 2 |

## REVISION HISTORY

9/2020-Revision 0: Initial Version

## ADL8104-EVALZ Evaluation Board User Guide

| Operating the ADL8104-EVALZ ....................................................3 |
| - |
| Recommended Bias Sequencing .................................................3 |
| Evaluation Board Schematic and Artwork.....................................4 |
| Ordering Information.......................................................................5 |

Bill of Materials  ..............................................................................5

## OPERATING THE ADL8104-EVALZ

A 5 V , 300 mA power supply is required to provide the bias to the ADL8104 when using the ADL8104-EVALZ. Connect the 5 V power supply to the SMT test points labeled VDD and VBIAS. Connect the ground reference to the GND test point.

Refer to the ADL8104 data sheet for the recommended resistor values to achieve different supply currents. The default value of the external resistor, R2, connected on the ADL8104-EVALZ is 90.9 Ω, which is the same value used to characterize the ADL8104.

The following bias conditions are recommended to achieve the performance specified in the ADL8104 data sheet: VDD = 5 V , supply current (IDQ) = 150 mA, and RBIAS = 90.9 Ω.

## RECOMMENDED BIAS SEQUENCING

## During Power-Up

To power up, follow this bias sequence:

1. Set VDD and VBIAS to 5 V.
2. Apply the RF signal.

## During Power-Down

To power down, follow this bias sequence:

1. Turn off the RF signal.
2. Set VDD and VBIAS to 0 V.

Figure 3. Insertion Loss and Return Loss of the Through Calibration Path

<!-- image -->

Table 1. Insertion Loss of the Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) | Input Return Loss (dB) | Output Return Loss (dB) |
| - | - | - | - |
| 0.4 | 0.0 | -33.8 | -34.5 |
| 0.6 | 0.0 | -31.0 | -32.0 |
| 0.8 | 0.0 | -28.9 | -30.2 |
| 1.0 | 0.0 | -27.5 | -29.0 |
| 1.5 | 0.0 | -25.2 | -26.5 |
| 2.0 | 0.0 | -24.4 | -25.4 |
| 2.5 | 0.0 | -25.1 | -25.3 |
| 3.0 | 0.0 | -27.8 | -26.7 |
| 3.5 | 0.0 | -35.4 | -33.3 |
| 4.0 | -0.1 | -32.0 | -33.8 |
| 4.5 | -0.1 | -23.8 | -24.1 |
| 5.0 | -0.2 | -19.6 | -19.7 |
| 5.5 | -0.2 | -17.2 | -17.5 |
| 6.0 | -0.2 | -16.4 | -16.4 |
| 6.5 | -0.2 | -16.8 | -16.9 |
| 7.0 | -0.2 | -18.8 | -18.7 |
| 7.5 | -0.2 | -23.1 | -22.8 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

<!-- image -->

J1

DNI

142-0701-851

GND

THROUGH CALIBRATION

Figure 4. ADL8104-EVALZ Schematic

DNI

J2

2

3

GND

1

4

23891-005

Figure 5. ADL8104-EVALZ Assembly Drawing (J1 and J2 are Not Installed)

1

4

142-0701-851

GND

3

2

23891-004

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2.

| Reference Designator | Description | Manufacturer | PartNumber |
| - | - | - | - |
| C1, C3 | Ceramic capacitors, 0402, surface-mount device (SMD), multilayer, 1000 pF | TDK Corporation | CGJ2B2X7R1E102K050BA |
| C2 | Ceramic capacitors, 0402, SMD, 1 μF | AVX Corporation | 04026D105KAT2A |
| RFIN, RFOUT | Connectors, 3.5 mm, jack edge | SRI ConnectorGageCo. | 21-146-1000-01 |
| VDD, GND,VBIAS | Connectors, SMT test points | Keystone Electronics | 5016 |
| J1, J2 | Connectors, 3.5 mm, jack edge, do not install (DNI) | SRI ConnectorGageCo. | 21-146-1000-01 |
| R1 | Resistor, 0402, SMDchip, precision, 90.9 Ω, DNI | Panasonic | ERJ-2RKF90R9X |
| R2 | Resistor, 0402, SMDchip, precision, 90.9Ω | Panasonic | ERJ-2RKF90R9X |
| R4 | Resistor, 0402, SMDchip jumper,0Ω | Multicomp Pro | MC00625W040210R |
| U1 | Gallium arsenide (GaAs), pseudomorphic high electron mobility transistor (pHEMT), monolithic microwave integrated circuit (MMIC), 0.4 GHz to 7.5 GHz, low noise amplifier | Analog Devices, Inc. | ADL8104 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG23891-9/20(0)

<!-- image -->