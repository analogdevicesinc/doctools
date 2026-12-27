<!-- lastmod 2024-01-11 -->
<!-- image -->

## Evaluating the ADL5507 10 MHz to 12 GHz, 55 dB Logarithmic RF Power Detector

## FEATURES

- Full-featured evaluation board for the ADL5507
- -56 dBm to -1 dBm RF power detection range (±1 dB error at 3.6 GHz RF input)
- Positive/negative slope output response controlled by jumper
- 2.7 V to 3.45 V operation

## EVALUATION KIT CONTENTS

- ADL5507-EVALZ evaluation board

## EQUIPMENT NEEDED

- 3.3 V DC power supply (Keysight E3631A)
- RF signal generator (Keysight E8257D)
- DC voltmeter (Keysight 34401A)
- Low-loss RF coaxial cables
- RF connector adapters
- RF power attenuator (6 dB attenuation or higher)
- DC connection cables

## DOCUMENTS NEEDED

- ADL5507 data sheet

## GENERAL DESCRIPTION

The ADL5507-EVALZ provides efficient evaluation of the ADL5507 10 MHz to 12 GHz logarithm RF power detector. The ADL5507 has a wide input power dynamic range of 55 dB. Its output DC voltage responds linear-in-dB to the RF signal level applied at its input. The output can be configured to respond to increasing RF input levels positively or negatively. The ADL5507-EVALZ provides easy connections for the DC power supply, RF input signal, and the logarithmic output voltage.

For full details on the ADL5507, refer to ADL5507 data sheet. Consult the ADL5507 data sheet in conjunction with this user guide when using the ADL5507-EVALZ evaluation board.

UG-2161

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photograph................................3 |  |
| Test Equipment Requirements.............................. | 4 |
| DC Power Supply...............................................4 |  |

## REVISION HISTORY

11/2023-Revision 0: Initial Version RF Signal Source............................................... 4

RF Power Attenuator..........................................4

DC Voltmeter...................................................... 4

Evaluation Board Test Setup................................. 5

Quick Test Procedure............................................ 6

Evaluation Board Schematics and Artwork........... 7

Ordering Information............................................15

Bill of Materials................................................. 15

<!-- image -->

## EVALUATION BOARD PHOTOGRAPH

Figure 1. ADL5507-EVALZ Evaluation Board Photograph

<!-- image -->

## TEST EQUIPMENT REQUIREMENTS

## DC POWER SUPPLY

The ADL5507-EVALZ evaluation board requires a single 2.7 V to 3.45 V DC power supply. The typical current consumption of the ADL5507-EVALZ is approximately 12 mA. A Keysight E3631A power supply can be used to power the evaluation board.

## RF SIGNAL SOURCE

An analog RF signal generator, such as the Keysight E8257D, that is capable of producing a continuous wave (CW) test signal with a minimum of 12 GHz output frequency and -70 dBm to +15 dBm output power is required to fully evaluate the ADL5507-EVALZ evaluation board. The RFIN port on the ADL5507-EVALZ is a female, 26.5 GHz, SMA connector. Appropriate adapter and cable may be required to mate the signal generator's RF output port to the evaluation board's RFIN input port.

## RF POWER ATTENUATOR

A 6 dB or larger RF power attenuator placed at the ADL5507-EVALZADL5507-EVALZ evaluation board's RFIN port improves the board input matching. At frequencies below 5 GHz, the evaluation board's input return loss is higher than 10 dB, and the RF attenuator is optional but recommended. However, at frequencies above 5 GHz, the RF attenuator should always be used to ensure good input matching and to minimize signal reflection to the RF signal source. The RF power attenuator should be rated to at least 12 GHz and should be placed immediately after the evaluation board RFIN connector. Be sure to account for the additional attenuation when evaluating the ADL5507.

## DC VOLTMETER

The ADL5507-EVALZ evaluation board's VLOG output voltage range is approximately 0 V to 1.2 V. The Keysight 34401A 6½ digit DMM can be used to measure the output voltage of the ADL5507-EVALZ.

## EVALUATION BOARD TEST SETUP

Figure 2. ADL5507-EVALZ Basic Test Setup

<!-- image -->

## QUICK TEST PROCEDURE

The ADL5507-EVALZ evaluation board is designed for quick and easy evaluation of the ADL5507 Logarithmic RF Power detector. To identify each test equipment and connection, see Figure 2.

The ADL5507-EVALZ can be disabled with the three-pin jumper block P1 . Short the jumper to location DIS to disable the ADL5507. Short the jumper to location EN to enable the ADL5507 in positive slope mode, i.e., increasing RF power input results in increasing detector VLOG output voltage. Remove the jumper entirely to enable the ADL5507 in negative slope, i.e., increasing RF input power results in decreasing output voltage.

To evaluate the ADL5507, take the following steps:

1. With the 3.3 V DC power supply's output turned off, connect its positive output to the VPOS turret on the ADL5507-EVALZ evaluation board and its negative output to the GND turret.
2. With the RF signal generator's output turned off, connect its RF output port to the evaluation board's SMA RFIN port through

an RF coaxial cable and power attenuator. The RF power attenuator should be placed immediately at the evaluation board RFIN connector. Carefully mate the connectors. Appropriate connector adapters may be required.

3. Connect the evaluation board's VLOG output to the digital voltmeter.
4. Turn on the 3.3 V power supply.
5. Short the evaluation board jumper P1 to location EN to enable the ADL5507 in positive slope mode, or remove the jumper to enable the ADL5507 in negative slope mode.
6. Turn on the RF signal generator's RF output and apply RF signal at desire frequency and power. Measure the ADL5507's VLOG output voltage on the digital voltmeter.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 3. ADL5507-EVALZ, Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 4. ADL5507-EVALZ, Top Layer

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 5. ADL5507-EVALZ, Layer 2, GND

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

?

Figure 6. ADL5507-EVALZ, Layer 3, Power

## EVALUATION BOARD SCHEMATICS AND ARTWORK

O

Figure 7. ADL5507-EVALZ, Bottom Layer

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 8. ADL5507-EVALZ, Top Silkscreen

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

<!-- image -->

2ECONDVBA 2IDE

Figure 9. ADL5507-EVALZ, Bottom Silkscreen

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

010

Figure 10. ADL5507-EVALZ, Layer Stack up

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1. Bill of Materials for ADL5507-EVALZ

| Qty | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 0 | C1 | Capacitor, 0402, optional 1 | N/A 2 | N/A 2 |
| 1 | C2 | Capacitor, ceramic, 100 pF, 5%, C0G, 50 V, 0402 | TDK | C1005NP01H101J050BA |
| 2 | C3, C4 | Capacitors, ceramic, 0.1 μF, 10%, X7R, 16 V, 0402 | American Technical Ceramics | 530L104KT16T |
| 0 | C5 | Capacitor, 0402, optional 1 | N/A 2 | N/A 2 |
| 1 | DUT | IC, ADL5507 | Analog Devices, Inc | ADL5507ACBZ |
| 0 | ENBL | PCB connector, optional 1 | N/A 2 | N/A 2 |
| 1 | GND | Test point, black | Keystone | 5006 |
| 1 | P1 | PCB connector, unshrouded HDR, single row, 3 positions | Samtec | TSW-103-07-F-S |
| 1 | R1A | Resistor, thick-film, 51 Ω, 1%, 1/20 W, 0201 | Panasonic | ERJ-1GNF51R0C |
| 0 | R1B | Resistor, 0201, optional 1 | N/A 2 | N/A 2 |
| 1 | R2 | Resistor, thick-film, 49.9 Ω, 1%, 1/10 W, 0402 | Panasonic | ERJ-2RKF49R9X |
| 0 | R3, R4, R5 | Resistors, 0402, optional 1 | N/A 2 | N/A 2 |
| 1 | RFIN | PCB connector, coaxial, SMA end launch, edge mount | Cinch | 142-0761-871 |
| 1 | VLOG | PCB connector, coaxial, SMA end launch, edge mount | Cinch | 142-0701-851 |
| 3 | VPOS | Test point, red | Keystone | 5005 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->