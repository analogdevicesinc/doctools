<!-- lastmod 2026-02-27 -->
<!-- image -->

## Evaluation Board for 24-Lead LGA MEMS Switches

## GENERAL DESCRIPTION

The EVAL-24LGA54EBZ enables easy evaluation of the 24-lead land grid array (LGA) MEMS switches in the Switches and Multiplexers Portfolio that are purchased separately. The board is supplied with a socket to secure a 24-lead LGA micro electromechanical systems (MEMS) switch to the evaluation board without the need for soldering.

Figure 1 shows the EVAL-24LGA54EBZ evaluation board. A 24lead LGA MEMS switch can be easily inserted into the central socket of the evaluation board that is designed for flexible testing of various switch configurations. Each MEMS switch pin connects to a header (K1 to K17), allowing users to route signals, tie pins to ground, or configure the pins as needed. K7 to K13 support general input/output (I/O) or ground connections. The EVAL-24LGA54EBZ supports the following two logic control modes: parallel logic digital control using K14 to K17 or serial peripheral interface (SPI) from a connected Arduino board using K1 to K4. The logic control mode is selected through K5, where connecting it to GND enables parallel logic control mode and connecting it to VDD enables the MEMS switch SPI. The EVAL-24LGA54EBZ has Subminiature Version A (SMA) connectors (J1 to J11) that connect directly to the MEMS switch pins and are used for signal access, allowing users to easily apply or monitor control signals during testing. There are multiple power options on the board for providing power supplies to the evaluation board. A two-screw terminal connector can be used to provide V DD connection directly to the MEMS switch from an external supply or a regulated 3.3V derived from the Micro-USB connector or compatible Arduino board.

The full specifications of the device under test (DUT) are available in the corresponding product data sheet, which must be consulted with the EVAL-24LGA54EBZ user guide when using the EVAL-24LGA54EBZ.

## FEATURES

- 24-lead, 5mm × 4mm LGA evaluation board for MEMS switches
- Easily changeable socket for the main device
- SMA connectors for the input and output of signals
- Integrated Arduino shield support

## EVALUATION KIT CONTENTS

- EVAL-24LGA54EBZ

## DOCUMENTS NEEDED

- Data sheet for the device being evaluated

## EQUIPMENT NEEDED

- A compatible 24-lead 5mm × 4mm LGA MEMS switch
- DC power supply for external voltage input (if not using the on-board Micro-USB port)
- Signal generator for applying analog or digital input signals
- Digital multimeter (DMM) for measuring voltages across test points or device pins

## TABLE OF CONTENTS

| Features................................................................ 1 | Link Headers......................................................4 |
| - | - |
| Evaluation Kit Contents......................................... 1 | SMA Connectors................................................4 |
| Documents Needed...............................................1 | Input Signal Traces............................................ 4 |
| Equipment Needed................................................1 | Evaluation Board Schematic and Artwork............. 5 |
| General Description...............................................1 | Ordering Information............................................11 |
| Evaluation Board Photograph................................3 | Bill of Materials................................................. 11 |
| Evaluation Board Hardware...................................4 | Notes................................................................12 |
| Power Supply.....................................................4 |  |
| REVISION HISTORY |  |
| 2/2026-Rev. 0 to Rev. A |  |
| Changes to Features Section.......................................................................................................................... 1 | Changes to Features Section.......................................................................................................................... 1 |
| Changes to Equipment Needed Section..........................................................................................................1 | Changes to Equipment Needed Section..........................................................................................................1 |
| Changes to General Description Section.........................................................................................................1 | Changes to General Description Section.........................................................................................................1 |
| Moved Figure 1................................................................................................................................................3 | Moved Figure 1................................................................................................................................................3 |
| Changes to Link Headers Section and Table 1................................................................................................4 | Changes to Link Headers Section and Table 1................................................................................................4 |
| Change to SMA Connectors Section...............................................................................................................4 | Change to SMA Connectors Section...............................................................................................................4 |
| Changes to Figure 2........................................................................................................................................ 5 | Changes to Figure 2........................................................................................................................................ 5 |

10/2025-Revision 0: Initial Version

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-24LGA54EBZ Evaluation Board Photograph

<!-- image -->

## EVALUATION BOARD HARDWARE

## POWER SUPPLY

Power for the EVAL-24LGA54EBZ can be supplied via Micro-USB or an external source connected to the P7 screw terminal. This allows flexibility when the Micro-USB power is insufficient or isolation is needed. Header K18 selects the power source, switching between Micro-USB derived 3.3V and external input.

## LINK HEADERS

The EVAL-24LGA54EBZ includes link headers K1 to K18, each corresponding to a pin on the 24-lead LGA MEMS switch, allowing flexible configuration for evaluation. Headers K7 to K13 are 2-pin links typically used to tie pins to GND or leave them floating for signal input via the associated SMA connectors. K5 selects the control mode, connecting it to GND enables internal logic control while VDD enables SPI control. K1 to K4 enable SPI model control from the micro controller (Arduino). K14 to K17 allow parallel control of the MEMS switch logic inputs (IN1 to IN4) by connecting them to either VDD or GND. K6 is attached to external voltage drive enable (EXTD\_EN) pin. If the EXTD\_EN pin is high, the MEMS switch internal 10MHz oscillator and voltage boost is disabled. In this case, an 80V DC voltage must be input into VCP pin to drive the switches via the parallel logic interface. See the MEMS switch data sheet for more information on driving the EXTD\_EN pin. Finally, header K18 selects the power supply, switching between Micro-USB derived 3.3V or an external screw terminal input. A summary of these functions is provided in Table 1.

Table 1. Link Header Descriptions

| Label | Position | Description |
| - | - | - |
| K1 to K4 | A | Routes the micro controller (Arduino) SPI output (SDO, CSB, SCK, SDI) to the MEMS switch |
| K5 | A | High (Enables SPI logic control mode) |

Table 1. Link Header Descriptions (Continued)

| Label | Position | Description |
| - | - | - |
| K6 | B A | Low (Enables parallel logic control mode) High (EXTD_EN High) |
| K7 to K13 | Inserted | Connects the MEMS switch RF pins to GND |
| K14 to K17 | A | High (Parallel control logic input, IN1-IN4) |
| K18 | A B | USB +3.3V (Power supply) EXT_VDD (Screw terminal input power supply) |

## SMA CONNECTORS

The EVAL-24LGA54EBZ features SMA connectors (J1 to J11), each mapped to a pin on the 24-lead LGA MEMS device, enabling direct access for injecting or monitoring DC signals without soldering. This is especially useful when pins are configured as inputs or outputs. The EVAL-24LGA54EBZ also includes 13 labeled test points (TP1 to TP13) for easy probing of key signals and power rails. Test points are color-coded for quick identification: yellow for signals, black for ground, and red for VDD. Combined with configurable link headers, this setup supports flexible and efficient evaluation.

## INPUT SIGNAL TRACES

Each trace includes three sets of 0805- and 0603-compatible pads, two for placing loads to ground and one in series with the signal path. A 0 Ω resistor is preinstalled in series and can be replaced with a user-defined value, allowing the implementation of a simple RC filter.

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 2. EVAL-24LGA54EBZ Schematic, Page 1

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 3. EVAL-24LGA54EBZ Schematic, Page 2

<!-- image -->

Figure 4. EVAL-24LGA54EBZ Silkscreen

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. EVAL-24LGA54EBZ Top Layer

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 6. EVAL-24LGA54EBZ Layer 2

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 7. EVAL-24LGA54EBZ Layer 3

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 8. EVAL-24LGA54EBZ Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 C2 to C8, C11 C9 TO C10 DS1 J1 TO J11 K1 to K6, K14 to K7 to K13 P1 P2, P5 | 0.1µF, ±10%, 50V ceramic capacitor, X7R, 0603 10µF capacitors-do not install (DNI) 1µF, ±10%, 16V ceramic capacitors, X7R, 0603 Red 626nm LED indication SMA connector jacks, female socket 50Ω through hole solder Connector headers, Through Hole 3 position, 0.100" (2.54mm) Connector headers, Through Hole 2 position, 0.100" (2.54mm) 6-position receptacle connector, 0.100" (2.54mm) through hole gold 8-position receptacle connectors, 0.100" (2.54mm) through hole 6-position receptacle connector, 0.100" (2.54mm) through hole gold 1-position receptacle connector, 0.100" (2.54mm) through hole gold Mini-USB-A, Mini-USB-B, USB 2.0 on-the-go (OTG) receptacle | Samsung Not Applicable Kyocera Avx Broadcom Limited Cinch Connectivity Johnson Harwin Inc. Harwin Inc. Samtec Inc. Samtec Inc. Samtec Inc. Samtec Inc. Molex | CL10B104KB8NNNC Not Applicable 0603YC105KAT2A HSMS-C170 142-0701-201 M20-9990345 M20-9990245 SSQ-106-03-G-S SSQ-108-03-G-S |
|  |  | Solutions |  |
| K18 |  |  |  |
|  | gold |  |  |
| P3 |  |  | SSQ-103-04-G-D |
| P4 |  |  | SSQ-110-03-G-S |
| P6 | connector 5-position surface mount |  | 56579-0576 |
| P7 | 2-position, wire to board, terminal block, horizontal with board 0.197" through hole | Lumberg Inc | KRM 02 |
| P8 | 2-position, wire to board, terminal block, horizontal with board 0.150" through hole | Phoenix Contact | 1706170 |
| R1 to R6 | Fixed resistors, thin film, 0.1W, 10kΩ, 100V | Mullticomp (SPC) | MCTF0603TTX1002 |
| R7, R10, R12 | 100kΩ, ±1%, 0.1W, 1/10W chip resistors, 0603 (1608 Metric), thick film | YAGEO | RC0603FR-07100KL |
| R8 to R9, R11 | 100kΩ resistors-DNI | YAGEO | RC0603FR-07100KL |
| R13, R23 to R28 R14 to R21 | 1/10W, 1.8kΩ resistors-DNI 0Ω jumper, chip resistors, 0603 (1608 metric), automotive, AEC-Q200, thick film | Panasonic | ERJ-3GEY0R00V |
| R22 TP1 to TP3 | 750Ω, ±1%, 0.1W, 1/10W chip resistor, 0603 (1608 metric), thick film Red PCB test points | Vishay Dale Vero Technologies | CRCW0603750RFKEA 20-313137 |
| TP9 to TP13 | Black PC test points, compact, phosphor bronze, silver plating, through hole | Keystone Electronics | 5006 |
| TP4 to TP8 | Yellow PC test points, miniature, phosphor bronze, silver plating, through hole | Keystone Electronics | 5004 |
| U1 | Electrically erasable programmable read-only memory (EEPROM) | Microchip Technology | 24AA32A-I/SN |
|  | Memory, IC, 32K-bit |  |  |
| U2 | 50mA, high voltage, micropower linear regulator | Analog Devices Inc. | ADP1720ARMZ-3.3-R7 |
| X1 | 24-pin, 5mm × 4mm socket | Plastronics | 24LQ50AW15040 |

## ORDERING INFORMATION

## NOTES

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->