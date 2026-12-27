<!-- lastmod 2026-04-02 -->
<!-- image -->

## Evaluation Board for the 24-Lead LGA MEMS Switches

## FEATURES

- 24-lead, 3mm × 3mm LGA evaluation board for MEMS switches
- Easily changeable socket for the main device
- SMA connectors for the input and output of signals
- Integrated Arduino shield support

## EVALUATION KIT CONTENTS

- EVAL-24LGA33EBZ

## DOCUMENTS NEEDED

- Data sheet for the device being evaluated

## EQUIPMENT NEEDED

- A compatible 24-lead 3mm × 3mm LGA MEMS switch
- DC power supply for external voltage input (if not using the on-board Micro-USB port)
- Signal generator for applying analog or digital input signals
- Digital multimeter (DMM) for measuring voltages across test points or device pins

## GENERAL DESCRIPTION

The EVAL-24LGA33EBZ enables easy evaluation of the 24-lead land grid array (LGA) MEMS switches in the Switches and Multiplexers Portfolio that are purchased separately. The board is supplied with a socket to secure a 24-lead LGA micro electromechanical systems (MEMS) switch to the evaluation board without the need for soldering.

Figure 1 shows the EVAL-24LGA33EBZ evaluation board. A 24lead LGA MEMS switch can be easily inserted into the central socket of the evaluation board that is designed for flexible testing of various switch configurations. Each MEMS switch pin connects to a header (K1 to K24), allowing users to route signals, tie pins to ground, or configure the pins as needed. K1 to K15 support general input/output (I/O) or ground connections. The EVAL-24LGA33EBZ supports two logic control modes: parallel logic control using K20 to K23 or serial peripheral interface (SPI) from a connected Arduino board using K16 to K19. The logic control mode is selected through K24, where connecting it to GND enables parallel logic control mode and connecting it to VDD enables the MEMS switch SPI. The EVAL-24LGA33EBZ has Subminiature Version A (SMA) connectors (J1 to J19) that connect directly to the MEMS switch pins and are used for signal access, allowing users to easily apply or monitor control signals during testing. There are multiple power options on the board providing power supplies to the evaluation board. A twoscrew terminal connector can be used to provide V DD connection directly to the MEMS switch from an external supply to a regulated 3.3V derived from the Micro-USB connector or compatible Arduino board.

The full specifications of the device under test (DUT) are available in the corresponding product data sheet, which must be consulted with the EVAL-24LGA33EBZ user guide when using the EVAL-24LGA33EBZ.

## TABLE OF CONTENTS

| Features................................................................ 1 | Power Supply.....................................................4 |
| - | - |
| Evaluation Kit Contents......................................... 1 | Link Headers......................................................4 |
| Documents Needed...............................................1 | SMA Connectors................................................4 |
| Equipment Needed................................................1 | Input Signal Traces............................................ 4 |
| General Description...............................................1 | Evaluation Board Schematic and Artwork............. 5 |
| Evaluation Board Photograph................................3 | Ordering Information............................................12 |
| Evaluation Board Hardware...................................4 | Bill of Materials.................................................12 |
| REVISION HISTORY |  |
| 3/2026-Rev. 0 to Rev. A |  |
| Changes to Features Section.......................................................................................................................... 1 | Changes to Features Section.......................................................................................................................... 1 |
| Changes to Equipment Needed Section..........................................................................................................1 | Changes to Equipment Needed Section..........................................................................................................1 |
| Changes to General Description Section.........................................................................................................1 | Changes to General Description Section.........................................................................................................1 |
| Changes to Link Headers Section and Table 1................................................................................................4 | Changes to Link Headers Section and Table 1................................................................................................4 |
| Changes to SMA Connectors Section............................................................................................................. 4 | Changes to SMA Connectors Section............................................................................................................. 4 |
| Changes to Figure 3........................................................................................................................................ 5 | Changes to Figure 3........................................................................................................................................ 5 |

10/2025-Revision 0: Initial Version

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-24LGA33EBZ Evaluation Board Photograph

<!-- image -->

## EVALUATION BOARD HARDWARE

## POWER SUPPLY

Power for the EVAL-24LGA33EBZ can be supplied via Micro-USB or an external source connected to the P3 screw terminal. This allows flexibility when Micro-USB power is insufficient or isolation is needed. Header K25 selects the power source, switching between Micro-USB derived 3.3V and external input.

## LINK HEADERS

The EVAL-24LGA33EBZ includes link headers K1 to K24, each corresponding to a pin on the 24-lead LGA MEMS switch, allowing flexible configuration for evaluation. Headers K1 to K15 are 2-pin links typically used to tie pins to GND or leave them floating for signal input via the associated SMA connectors. K24 selects the control mode, connecting it to GND enables parallel logic control, while VDD enables SPI control. K16 to K19 enable SPI control mode from the micro controller (Arduino). K20 to K23 parallel control of the MEMS switch logic inputs (IN1 to IN4) by connecting them to either VDD or GND. Finally, header K25 selects the power supply, switching between Micro-USB derived 3.3V or an external screw terminal input. A summary of these functions is provided in Table 1.

Table 1. Link Header Descriptions

| Label | Position | Description |
| - | - | - |
| K1 to K15 | Inserted | Connects the MEMS switch RF pins to GND |
|  | Removed | Leaves the MEMS switch RF pins floating |
| K16 to K19 | A | Routes the micro controller (Arduino) SPI output (SDO. CSB, SCK, SDI) to the MEMS switch |
|  | B | Routes parallel logic control inputs to the MEMS switch (IN1 to IN4) |

Table 1. Link Header Descriptions (Continued)

| Label | Position | Description |
| - | - | - |
| K20 to K23 | A | High (Parallel control logic input, IN1-IN4) |
|  | B | Low (Parallel control logic input, IN1-IN4) |
| K24 | A | High (Enables SPI logic control mode) |
|  | B | Low (Enables parallel logic control mode) |
| K25 | A | USB +3.3V (Power supply) |
|  | B | EXT_VDD (Screw terminal input power supply) |

## SMA CONNECTORS

The EVAL-24LGA33EBZ features SMA connectors (J1 to J19), each mapped to a pin on the 24-lead LGA MEMS switch, enabling direct access for injecting or monitoring DC signals without soldering. This is especially useful when pins are configured as inputs or outputs. The EVAL-24LGA33EBZ also includes labeled test points (TP1 to TP21) for easy probing of key signals and power rails. Test points are color-coded for quick identification: yellow for signals, black for ground, and red for VDD. Combined with configurable link headers, this setup supports flexible and efficient evaluation.

## INPUT SIGNAL TRACES

Each trace includes three sets of 0603-compatible pads: two for placing loads to ground and one in series with the signal path. A 0 Ω resistor is preinstalled in series and can be replaced with a user-defined value, allowing the implementation of a simple RC filter.

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 2. EVAL-24LGA33EBZ Schematic, Page 1

<!-- image -->

Figure 3. EVAL-24LGA33EBZ Schematic, Page 2

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

<!-- image -->

<!-- image -->

<!-- image -->

Figure 4. EVAL-24LGA33EBZ Schematic, Page 3

<!-- image -->

<!-- image -->

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. EVAL-24LGA33EBZ Silkscreen

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 6. EVAL-24LGA33EBZ Top Layer

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 7. EVAL-24LGA33EBZ Layer 2

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 8. EVAL-24LGA33EBZ Layer 3

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 9. EVAL-24LGA33EBZ Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 to C16 | 10µF, 10V, X5R, ceramic capacitors, do not insert (DNI) | TDK | C1608X5R1A106M080AC |
| C17 | 1nF, 100V, X7R, ceramic capacitor | AVX Corporation | 06031C102KAT2A |
| C18 to C19 | 0.1µF, 50V, X7R, ceramic capacitors | Samsung | CL10B104KB8NNNC |
| C20 to C21 | 1µF, 16V, X7R, ceramic capacitors | Murata | GCM188R71C105KA64 |
| DS1 | Red, 630nm, light-emitting diode (LED) indication | Kingbright Electronic | APTD2012LSURCK |
| J1 to J19 | SMA connectors, jack, female socket, 50Ω | Cinch Connectivity Solutions | 142-0701-201 |
| K1 to K15 | Connector headers, through hole, 2-position | Harwin | M20-9990245 |
| K16 to K25 | Connector headers, through hole, 3-position | Harwin | M20-9990345 |
| P1 | 2-position wire to board terminal block (screwless) | Phoenix Contact | 1706170 |
| P2 | Mini-USB AB, USB 2.0 receptacle connector, 5-position, surface mount, right angle | Samtec Inc. | MUSB-05-F-AB-SM-A |
| P3 | 2-position wire to board terminal block (screw) | Lumberg | KRM 02 |
| P4 | 6-position receptacle connector | Samtec Inc. | SSQ-106-03-G-S |
| P5 | 10-position receptacle connector | Samtec Inc. | SSQ-110-03-G-S |
| P6 to P7 | 8-position receptacle connectors | Samtec Inc. | SSQ-108-03-G-S |
| P8 | 6-position receptacle connector (three positions per row) (DNI) | Samtec Inc. | SSQ-103-04-G-D |
| R1 to R16 | 0Ω jumper chip resistors | Vishay | ERJ-3GEY0R00V |
| R17 to R20 | 10kΩ thin film resistors | Multicomp (SPC) | MCTF0603TTX1002 |
| R21 to R35 | 1.8kΩ, ±1%, 0.1W, 1/10W chip resistors (DNI) | Yageo | RC0603FR-071K8L |
| R36 | 100kΩ, ±1%, 0.1W, 1/10W chip resistor | Yageo | RC0603FR-07100KL |
| R37 to R41 | 100kΩ, ±1%, 0.1W, 1/10W chip resistors (DNI) | Yageo | RC0603FR-07100KL |
| R42 | 750Ω, ±1%, 0.1W, 1/10W chip resistor | Vishay | CRCW0603750RFKEA |
| TP1 to TP15 | Test points (yellow) | Keystone Eelectronics | 5004 |
| TP16 to TP20 | Test points (black) | Keystone Eelectronics | 5001 |
| TP21 | Test point (red) | Vero Technologies | 20-313137 |
| U1 | 50 mA, high voltage, micropower linear regulator | Analog Devices, Inc. | ADP1720ARMZ-3.3-R7 |
| U2 | Electrically erasable programmable read-only memory (EEPROM) IC, 32Kbit | Microchip Technology | 24AA32A-I/SN |
| X1 | 24-pin LGA, 3 × 3 socket | Plastronics | 24QHC40A01 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->