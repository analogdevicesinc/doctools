<!-- lastmod 2023-05-09 -->
<!-- image -->

## Evaluation Board for the 16-Lead LFCSP Devices in the Switches and Multiplexers Portfolio

## FEATURES

- 16-lead, 4 mm × 4 mm LFCSP evaluation board
- Easily changeable clamshell socket for the main device
- Gold pin connectors for the addition of passive components
- SMB connectors for the input and output of signals
- Additional space on board for prototyping

## EVALUATION KIT CONTENTS

- EVAL-16LFCSPEBZ

## DOCUMENTS NEEDED

- Data sheet for the device being evaluated

## EQUIPMENT NEEDED

- Device being evaluated
- DC voltage source
- Analog signal source
- Method to measure voltage, such as a digital multimeter (DMM)

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-16LFCSPEBZ

<!-- image -->

## GENERAL DESCRIPTION

The EVAL-16LFCSPEBZ enables easy evaluation of the 16-lead lead frame chip scale package (LFCSP) devices in the Switches and Multiplexers Portfolio that are purchased separately. The EVAL-16LFCSPEBZ is supplied with a clamshell socket to secure a 16-lead LFCSP device to the evaluation board without the need for soldering. In addition, there are three sets of gold pin connectors in each trace, for board flexibility and reusability for multiple evaluations.

Figure 1 shows the EVAL-16LFCSPEBZ. A 16-lead LFCSP device can be inserted into the socket in the center of the evaluation board. Each device pin has a corresponding three-pin header link, from K1 to K16. This can either be connected to an external signal source by removing the corresponding link or use the link to choose between V DD or GND. A wire screw terminal, J5, supplies the V DD and GND. The Subminiature Version B (SMB) connectors on the EVAL-16LFCSPEBZ allow additional external signals to be supplied to the device. In addition, there is a perfboard space and two 16-lead LFCSP pads (3 mm x 3 mm and 2.1 mm x 2.1 mm) available on top of the EVAL-16LFCSPEBZ for prototyping.

The full specifications of the device under test (DUT) are available in the corresponding product data sheet, which must be consulted with the EVAL-16LFCSPEBZ user guide when using the EVAL-16LFCSPEBZ.

## TABLE OF CONTENTS

Features................................................................ 1

Evaluation Kit Contents......................................... 1

Documents Needed...............................................1

Equipment Needed................................................1

General Description...............................................1

Evaluation Board Photograph................................1

Evaluation Board Hardware...................................3

## REVISION HISTORY

4/2023-Revision 0: Initial Version

| Power Supply.....................................................3 |  |
| - | - |
| Link Headers......................................................3 |  |
| SMB Connectors................................................3 |  |
| Input Signal Traces............................................ | 3 |
| Evaluation Board Schematic and Artwork............. | 4 |
| Ordering Information..............................................7 |  |
| Bill of Materials...................................................7 |  |

## EVALUATION BOARD HARDWARE

## POWER SUPPLY

The J5, a wire screw terminal, provides the V DD and GND supplies to the board. The V DD and GND supplies can be selected for each device pin by setting the link headers to either V DD or GND. When a VSS supply is needed, apply the voltage directly to the V SS or GND pin of the device by removing the corresponding link.

## LINK HEADERS

The link headers supply the DUT with either V DD or GND. The headers are designated K1 to K16 with the number corresponding to the pin number of the device. Table 1 summarizes the link headers and how they function on the EVAL-16LFCSPEBZ.

Table 1. Link Header Descriptions

| Label | Position | Description |
| - | - | - |
| K1 to K16 | H (high) L (low) | V DD GND |

## SMB CONNECTORS

There are four SMB connectors on the EVAL-16LFCSPEBZ, J1 to J4, with each having an adjacent gold pin connector. When an SMB cable is connected to one of these SMB connectors, the input signal becomes available on the corresponding gold pin connector. Apply this input signal to the relevant device pin by forming a connection from the SMB gold pin connector to a gold pin connector found on the relevant trace.

## INPUT SIGNAL TRACES

Each trace includes three sets of gold pin connectors with 0805and 0603-compatible pads (two sets that can place a load on the signal path to ground, and another set that is in series with the signal path). The three sets of gold pin connectors can create a simple RC filter.

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 2. EVAL-16LFCSPEBZ Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 3. EVAL-16LFCSPEBZ Silkscreen

<!-- image -->

Figure 4. EVAL-16LFCSPEBZ Top Layer

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. EVAL-16LFCSPEBZ Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 | 0.1 µF, 50 V, X7R, ceramic capacitor | TDK | CGA3E2X7R1H104K080AA |
| C2 | 10 µF, 16 V, tantalum capacitor | AVX | TAJB106K016RNJ |
| C3 to C50 | Receptacle with a standard tail | Mill-Max | 6275-0-15-15-15-27-04-0 |
| J1 to J4 | SMB sockets | Cinch Connectivity Solutions | 131-3701-271 |
| J5 | 2-pin terminal block (5 mm pitch) | Wurth Electronik | 691102710002 |
| K1 to K16 | Jumper blocks using 3-pin single inline package (SIP) header | Harwin | M20-9990345 |
| K17 to K20 | 1-pin header | Samtec, Inc. | TSW-101-08-G-S |
| T1 to T16 | Test points | Vero Technologies | 20-313137 |

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->