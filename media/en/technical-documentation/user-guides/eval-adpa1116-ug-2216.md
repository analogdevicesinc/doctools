<!-- lastmod 2024-05-06 -->
<!-- image -->

## Evaluating the ADPA1116 0.3 GHz to 6 GHz, 39.5 dBm, GaN Power Amplifier

## ADPA1116-EVALZ EVALUATION BOARD PHOTOGRAPHS

Figure 1. ADPA1116-EVALZ Evaluation Board, Primary Side

<!-- image -->

Figure 2. ADPA1116-EVALZ Evaluation Board, Secondary Side

<!-- image -->

## FEATURES

- 2-layer Rogers 4350B evaluation board with heat spreader
- End launch, SMA, RF connectors
- Through calibration path (depopulated)

## EVALUATION KIT CONTENTS

- ADPA1116-EVALZ evaluation board

## EQUIPMENT NEEDED

- RF signal generator
- RF spectrum analyzer
- RF network analyzer
- 28 V, 2 A power supply
- 0 V to -6 V, 100 mA power supply
- RF attenuator: ≥20 dB, 20 W
- RF coupler: 30 dB, 20 W
- RF power meter and power sensor
- Thermal plate or heatsink

## GENERAL DESCRIPTION

The ADPA1116-EVALZ is a 2-layer printed circuit board (PCB) fabricated from a 10 mil thick Rogers 4350B copper clad mounted to an aluminum heat spreader. The heat spreader provides thermal relief to the ADPA1116 and mechanical support to the PCB. Mounting holes on the heat spreader allow it to be attached to larger heatsinks for improved thermal management. The RFIN and RFOUT ports are populated by Subminiture Version A (SMA) female coaxial connectors, and their respective RF traces are of 50 Ω characteristic impedance. The ADPA1116-EVALZ is populated with components suitable for use over the entire operating temperature range of the ADPA1116.

The RF traces are 50 Ω grounded coplanar waveguide, and the package ground leads connect directly to the ground plane. Multiple vias are used to connect the top and bottom ground planes. Multiple vias under the package paddle ensure adequate electrical and thermal conduction.

The power supply decoupling capacitors shown in Figure 6 represent the configuration that was used to characterize the device.

For full details on the ADPA1116, see the ADPA1116 data sheet, which should be consulted in conjunction with this user guide when using the ADPA1116-EVALZ evaluation board.

## TABLE OF CONTENTS

| Features................................................................ |  |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| General Description...............................................1 |  |
| ADPA1116-EVALZ Evaluation Board Photographs........................................................ | 1 |
| Operating the ADPA1116-EVALZ.......................... | 3 |

## REVISION HISTORY

4/2024-Revision 0: Initial Version Power-Up Sequence.......................................... 3

Power-Down Sequence......................................3

Test Setup Diagrams..........................................3

Through Calibration Path .................................. 5

Evaluation Board Schematic and Artwork............. 6

Ordering Information..............................................8

Bill of Materials................................................... 8

## OPERATING THE ADPA1116-EVALZ

The DC connections required to operate the ADPA1116-EVALZ are accessed through the VGG1, VDD, and ground surface-mount test points, see Table 1 for the pin descriptions.

Table 1. Header Connections to the ADPA1116

| Header Pin No. | Mnemonic |
| - | - |
| Not Applicable (Surface-Mount Test Point) | VGG1 |
| Not Applicable (Surface-Mount Test Point) | VDD |
| Not Applicable (Surface-Mount Test Point) | GND |

Attach the ADPA1116-EVALZ to a thermal plate or a heatsink and then complete the power-up and power-down sequences that follow to evaluate the performance of the ADPA1116.

## TEST SETUP DIAGRAMS

Figure 3 and Figure 4 show the power and S-parameter test setups, respectively.

Figure 3. Power Test Setup Diagram

<!-- image -->

## POWER-UP SEQUENCE

Take the following steps to power up:

1. Apply -6 V to the VGG1 surface-mount test point.
2. Apply 28 V to the VDD surface-mount test point.
3. Adjust VGG1 between -3 V and -1 V to achieve a quiescent current (I DQ ) of 300 mA. The nominal gate voltage is approximately -2 V.
4. Apply the RF signal to the RFIN connector of the ADPA1116.

## POWER-DOWN SEQUENCE

Take the following steps to power down:

1. Turn off the RF signal.
2. Set VGG1 to -6 V.
3. Set VDD to 0 V.
4. Set VGG1 to 0 V.

## OPERATING THE ADPA1116-EVALZ

Figure 4. S-Parameter Test Setup Diagram

<!-- image -->

## OPERATING THE ADPA1116-EVALZ

## THROUGH CALIBRATION PATH

To calibrate out board trace losses, a through (THRU) calibration path is provided between J1 and J2. Both J1 and J2 must be populated with RF connectors to use the through (THRU) calibration path.

Figure 5 shows the plot of the data in Table 2 of the through (THRU) calibration path (J1 to J2). See Figure 6 for the evaluation board schematic.

Figure 5. Insertion Loss and Return Loss of Through Calibration Path

<!-- image -->

Table 2. Insertion Loss of Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 0.3 | -0.21 |
| 0.6 | -0.21 |
| 1.0 | -0.19 |
| 1.5 | -0.18 |
| 2.0 | -0.24 |
| 2.5 | -0.33 |
| 3.0 | -0.33 |
| 3.5 | -0.28 |
| 4.0 | -0.32 |
| 4.5 | -0.43 |
| 5.0 | -0.54 |
| 5.5 | -0.62 |
| 6 | -0.59 |

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 6. ADPA1116-EVALZ Evaluation Board Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 7. ADPA1116-EVALZ Assembly Drawing (Note That J1 and J2 Are Not Installed)

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 3. ADPA1116-EVALZ Bill of Materials

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 | Ceramic capacitor, 4.7 μF, X7R, 16 V, 10%, 0805 | TDK | C2012X7R1C475K125AB |
| C2, C5, C6 | Ceramic capacitors, 1000 pF, X7R, 100 V, 10%, 0402 | Murata | GRM155R72A102KA01D |
| C3, C4 | Ceramic capacitors, 0.1 μF, X5R, 50 V, 10%, 0402 | YAGEO | CC0402KRX5R9BB104 |
| Not Applicable | Heat spreader | Not applicable | Not applicable |
| VGG1, VDD, GND | Surface-mount test points | Keystone Electronics | 5016 |
| R5 | Resistor, 220 Ω, 0.1%, 1/16 W, 0402, AEC-Q200, high reliability | Panasonic | ERA-2AEB221X |
| RFIN, RFOUT | SMA, connectors, jack, EDGE_LAUNCH | Cinch Connectivity Solutions | 142-0701-851 |
| J1, J2 | SMA, connectors, jack, EDGE_LAUNCH (not installed) | Cinch Connectivity Solutions | 142-0701-851 |
| U1 | 0.3 GHz to 6 GHz, 39.5 dBm, GaN power amplifier | Analog Devices, Inc. | ADPA1116ACGZN |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->