<!-- lastmod 2025-12-03 -->
<!-- image -->

## Evaluation Board for the LTC2662 5-Channel, 300mA Current-Source-Output 16-Bit SoftSpan DACs

## FEATURES

- Full featured evaluation board for the LTC2662
- PC control in conjunction with the EVAL-SDP-CK1Z board

## EVALUATION KIT CONTENTS

- EVAL-LTC2662-ARDZ

## HARDWARE REQUIRED

- EVAL-SDP-CK1Z (SDP-K1) board (purchased separately)
- USB-C cable
- Programmable bench DC power supply (with -15V to +33V, 1.5A ratings)

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-LTC2662-ARDZ Evaluation Board

<!-- image -->

## GENERAL DESCRIPTION

This user guide explains the operation of the EVAL-LTC2662-ARDZ for the LTC2662 16-bit, 5-channel, current output DAC, enabling quick prototyping and reduced design time. The device features per-channel SoftSpan ™  configuration of 3.125mA to 300mA, a separate supply for each output, and an internal switch to allow any output pin to be connected to V-. The LTC2662 operates on 2.8V to 33V VDD supplies and includes a 1.25V internal low noise reference. Refer to the LTC2662 data sheet, which must be consulted in conjunction with this user guide when using the EVAL-LTC2662-ARDZ.

The evaluation board connects to a PC via SDP-K1 board or directly to microcontrollers via a PMOD connection (requiring SDP-K1 disconnection).

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Hardware Required............................................... | 1 |
| General Description...............................................1 |  |
| Evaluation Board Photograph................................1 |  |
| Evaluation Board Hardware...................................3 |  |
| Unboxing Hardware and Quick Setup................3 |  |
| Power Supplies.................................................. | 3 |
| Link Options....................................................... | 3 |

## REVISION HISTORY

10/2025-Revision 0: Initial Version On-Board Connectors........................................ 4

On-Board Reference.......................................... 4

Multiplexer Input and Output.............................. 4

On-Boards Loads............................................... 4

SPI PMOD Connector P6...................................4

Arduino Connector............................................. 5

Ordering Information..............................................6

Evaluation Board................................................ 6

## EVALUATION BOARD HARDWARE

## UNBOXING HARDWARE AND QUICK SETUP

For a quick evaluation of the board, the following steps should be taken:

1. Check that the jumpers are in correct positions as shown in Table 1 and Table 2.
2. Plug EVAL-LTC2662-ARDZ into EVAL-SDP-CK1Z.
3. Connect a dual power supply cable (+12V, -2V) from the bench top supply to the screw terminal P12 on the EVAL-LTC2662ARDZ and enable the supply source.
4. Connect a USB-C from the PC to the EVAL-SDP-CK1Z.

## POWER SUPPLIES

The EVAL-LTC2662-ARDZ provides an on-board regulator of 5.0V or 3.3V for VCC. The user should connect +12V, 1.5A and -2V, 0.5A to the V+ and V- of the screw terminal P12 on the evaluation board from an external bench top dual supply. See the On-Board Connectors section for connecting external supplies on VCC and VDDx.

## LINK OPTIONS

Follow the link connections in Table 1 for supply and output configurations. Refer to Table 2 for full link options.

Table 1. Quick Start Link Configuration

| Links | On-board Power Solution | External Supply |
| - | - | - |
| JP4, JP5, JP6, JP7, JP8 | A | B |
| JP2 | A | B |
| P13, P17 | Inserted | Removed |
| JP3, JP10, JP11, JP12, JP13 | Inserted | Inserted |

<!-- image -->

Figure 2. Powering the EVAL-LTC2662-ARDZ Evaluation Board

Table 2. Link Options

| Link No. | Description | Positions |
| - | - | - |
| JP4, JP5, JP6, JP7, JP8 | Selects the connection between the V+ supply or the VDDx screw connector. | A (default): Source LTC2662 VDDx from V+ of screw terminal P12. B: Source LTC2662 VDDx from terminals P11, P10, P9, P8, and P7, respectively. |
| JP3, JP10, JP11, JP12, JP13 | Selects the connection between on board load of 10Ω or the external load for the IDAC outputs | Inserted (default): On board loads used (R24, R23, R22, R21, and R20, respec- tively). Removed: External loads to be used through screw terminals (P22, P21, P20, P19, and P18, respectively). |
| JP2 | Selects the connection between the U5 (LT3082) output or the VCC_EXT screw connector to power VCC of LTC2662. | A (default): Source VCC from U5. B:Source VCC from terminal VCC_EXT. |
| P17 | Enable or disable the on-board VCC_LDO | Inserted (default) : Power on-board LDO U5 (VCC_LDO) using V+ supply. Removed : Disable on-board LDO U5 (VCC_LDO). |
| JP1 | Connect or disconnect the reference on the board. | Inserted : On board reference U4 used. Removed (default): Internal reference used. |
| P13 | Selects the connection between IOREF or VCC to power the IOVCC pin of the LTC2662. | Inserted (default): Source IOVCC from IOREF of Arduino shield connector P2. Removed: Source from PMOD connector P6 or from VCC of LTC2662 (install 0Ω on R30). |
| P16 | Choose between 5.0V or 3.3V for the on board VCC supply for LTC2662. | Removed (default): 5.0V. Inserted: 3.3V. |

## EVALUATION BOARD HARDWARE

## ON-BOARD CONNECTORS

A number of connectors are incorporated on the EVAL-LTC2662ARDZ. The functions of these connectors are described in Table 3.

Table 3. On-Board Connectors

| Connector Label | Voltage Supplies Description |
| - | - |
| P3 | External power supply for VCC pin of the LTC2662. Use when the on-board regulator supply VCC_LDO is not to be used. |
| P12 | External dual power supplies to the V+ and V- pins of the LTC2662. |
| P7, P8, P9, P10, P11 | External power supplies direct to the VDDx pins of the LTC2662 through the terminals. Use when the V+ supply from the terminal P12 is not to be used. |
| P6 | Digital interface pin header connector (PMOD). |
| P18, P19, P20, P21, P22 | External connection to OUTx outputs. |
| P24 | External VREF, 1.25V. |

## ON-BOARD REFERENCE

Following are the three options to drive the reference of the LTC2662.

- Internal reference: by default, the internal reference is enabled, with the resistor jumpers JP1 and JP14 being not installed.
- On-board reference: LT6656BCS6-1.25 (U4) can be used as the external reference. Do install 0Ω on JP1 and JP14.
- External source: a precision DC source can be sourced through the screw terminal P24 to drive the REF pin of the LTC2662. Do install 0Ω on JP14.

## MULTIPLEXER INPUT AND OUTPUT

The LTC2662 diagnostic feature allows for monitoring IOUTx output voltages, IOUTx output currents, supply rail voltages, VREF, and the internal die temperature of the device at the MUX pin through the test point TP6.

## ON-BOARDS LOADS

The evaluation board presents one resistive load of 10Ω for each OUTx output.

External loads can also be connected via the connectors P18, P19, P20, P21, and P22. Refer to Table 3 and Figure 3 for all the connectors on the board. Remove JP3, JP10, JP11, JP12, and JP13 if the loads on the board are not to be used.

There are pads for the capacitors C20, C21, C22, C23, and C24 on the bottom layer of the board. Capacitors can be installed on these pads for output noise filtering.

Figure 3. OUTx Connections

<!-- image -->

## SPI PMOD CONNECTOR P6

Figure 4 shows both a PMOD and connections for digital lines that serve as inputs and outputs to and from the external digital controller. Refer to Table 4 for descriptions of each pin number (digital line).

Figure 4. PMOD Connector P6 Pin Configuration

<!-- image -->

Table 4. PMOD Connector P6 Pin Descriptions

| Pin No. | Mnemonic |
| - | - |
| 1 | SPI_CS |
| 3 | SPI_MOSI |
| 5 | SPI_MISO |
| 7 | SPI_SCK |
| 9 | GND |
| 11 | IOVCC |
| 2 | FAULTN |
| 4 | LDACB |
| 6 | TGP |
| 8 | CLRB |
| 10 | GND |
| 12 | IOVCC |

## EVALUATION BOARD HARDWARE

## ARDUINO CONNECTOR

Table 5 details the digital signal names, functions, and digital header pin assignments mainly used for the EVAL-LTC2662-ARDZ.

Table 5. Arduino Header Connections

| Signal Name | Function | Header Pin | Pull-Up |
| - | - | - | - |
| SPI_CS | Serial peripheral interface (SPI) chip-select. | P4 Pin 3 | 49.9kΩ (R5) |
| SPI_MOSI | SPI serial data in (MOSI). | P4 Pin 4 |  |
| SPI_MISO | SPI serial data out (MISO). | P4 Pin 5 | 49.9kΩ (R29) |
| SPI_SCK | SPI serial clock. | P4 Pin 6 |  |
| SDA | Inter-IC bus (I 2 C) serial data. Used to read board ID data from the electrically erasable programmable read-only memory (EEPROM). | P4 Pin 9 | 2.7kΩ (R26) |
| SCL | I 2 C serial clock. Used to read board ID data from the EEPROM. | P4 Pin 10 | 2.7kΩ (R25) |
| LDACB | Active-low asynchronous DAC update pin. | P5 Pin 7 | 49.9kΩ (R3) |
| CLRB | Active-low asynchronous clear input. | P5 Pin 8 | 49.9kΩ (R4) |
| TGP | Asynchronous toggle pin. | P5 Pin 6 | 49.9kΩ (R2) |
| FAULTN | Active-low fault detection pin. | P5 Pin 4 | 4.99kΩ (R17) |

## ORDERING INFORMATION

## EVALUATION BOARD

| Model 1 | Description |
| - | - |
| EVAL-LTC2662-ARDZ | Evaluation Board |

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->