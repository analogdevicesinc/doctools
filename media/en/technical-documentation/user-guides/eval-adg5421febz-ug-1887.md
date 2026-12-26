<!-- lastmod 2020-10-30 -->
<!-- image -->

## EVAL-ADG5421FEBZ Evaluation Board User Guide UG-1887

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADG5421F ±60 V Fault Protection and Detection, 11 Ω RON, Dual SPST Switch

## FEATURES

Supply voltages Dual supply: ±5 V to ±22 V Single supply: 8 V to 44 V Protected against overvoltage on the source pins Signal voltages up to -60 V and +60 V LED for visual overvoltage indication Parallel interface compatible with 1.8 V logic

## EVALUATION KIT CONTENTS

EVAL-ADG5421FEBZ evaluation board

## DOCUMENTS NEEDED

[ADG5421F data sheet](http://www.analog.com/ADG5421F?doc=EVAL-ADG5421FEBZ-UG-1887.pdf)

EVAL-ADG5421FEBZ user guide

## EQUIPMENT NEEDED

DC voltage source

±5 V to ±22 V for dual supply

8 V to 44 V for single supply

Optional digital voltage source: 5 V

Analog signal source

Method to measure voltage, such as a digital multimeter (DMM)

## TYPICAL EVALUATION BOARD SETUP

POWER SUPPLY

Figure 1. EVAL-ADG5421FEBZ (on Right), Power Supply, and Signal Generator

<!-- image -->

## GENERAL DESCRIPTION

The EVAL-ADG5421FEBZ is the evaluation board for the ADG5421F, which features two SPST switch channels. The ADG5421F has overvoltage fault detection and protection circuitry on the source pins and is protected against signals up to -60 V and +60 V in both the powered and unpowered states.

Figure 1 shows the EV AL-ADG5421FEBZ in a typical evaluation setup. The ADG5421F is soldered to the center of the evaluation board, and 2-wire screw terminals are provided to connect to each of the source and drain pins. Three screw terminals are used to power the device, with a fourth terminal used to provide a user defined digital voltage to supply the LED, which is mounted to provide visual indication of the fault status of the switch.

For full details on the ADG5421F, see the ADG5421F data sheet, which must be consulted in conjunction with this user guide when using this evaluation board.

## UG-1887

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Documents Needed.......................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| General Description......................................................................... 1 |
| Typical Evaluation Board Setup...................................................... 1 |
| Revision History ............................................................................... 2 |
| Getting Started.................................................................................. 3 |
| Evaluation Board Setup Procedure............................................ 3 |
| Evaluation Board Hardware............................................................ 4 |

## REVISION HISTORY

10/2020-Revision 0: Initial Version

## EVAL-ADG5421FEBZ Evaluation Board User Guide

| Power Supply..................................................................................4 |
| - |
| Input Signals...................................................................................4 |
| Output Signals ...............................................................................4 |
| Jumper Settings..................................................................................5 |
| Link Headers and 0 ΩResistors..................................................5 |
| SMB Connectors............................................................................5 |
| Evaluation Board Schematics and Artwork...................................6 |
| Ordering Information.......................................................................8 |
| Bill of Materials..............................................................................8 |

## GETTING STARTED

## EVALUATION BOARD SETUP PROCEDURE

The EVAL-ADG5421FEBZ operates independently and does not require any additional evaluation boards or software to operate. An on-board ADP7142 low dropout (LDO) linear regulator is provided as the digital power supply for the light emitting diodes (LEDs) and to manually control the ADG5421F.

The J1 connector supplies the EVAL-ADG5421FEBZ with a dual power supply of ±5 V to ±22 V or a single supply of +8 V to +44 V . For single supply, connect the EVAL-ADG5421FEBZ VSS pin and GND pin together on J1. If the VDD pin voltage is greater than 40 V , remove the R6 resistor to protect the on-board ADP7142 LDO linear regulator and move the R10 resistor to the R11 pad (where the R11 resistor can be populated, if required) to use an alternative digital voltage supply connected to the EXT\_VL pin on J1.

UG-1887

To set up the EVAL-ADG5421FEBZ to perform a functionality test, take the following steps:

1. Connect a power supply to the J1 connector. If a single supply is required, connect the EVAL-ADG5421FEBZ VSS pin and GND pin together on J1.
2. Control the digital signals for the switch channel on the ADG5421F by using the LK1 and LK2 switches.
- a. In Position LO, the switches are open and present as an open-circuit.
- b. In Position HI, the switches are closed and present with a resistance of approximately 11 Ω.
3. The green LED lights up to indicate that the switch is operating normally.

Figure 2. EVAL-ADG5421FEBZ Block Diagram

<!-- image -->

## EVALUATION BOARD HARDWARE

Use the EVAL-ADG5421FEBZ to evaluate the operation of the ADG5421F. Figure 1 shows a typical evaluation setup where only a power supply and signal generator are required. Figure 2 shows the block diagram of the main components of the evaluation board.

By using the EVAL-ADG5421FEBZ, the ADG5421F can pass signals from either the source or drain connectors. The source pins have fault detection circuitry that reacts to an overvoltage event. During an overvoltage event, the switches turn off, and the FF pin pulls low. See the ADG5421F data sheet for more details.

## POWER SUPPLY

Connector J1 provides access to the supply pins of the ADG5421F. VDD, GND, and VSS link to the appropriate pins on the ADG5421F. For dual-supply voltages, the EVALADG5421FEBZ can be powered from ±5 V to ±22 V. For single-supply voltages, the GND and VSS terminals must be connected together, and the EVAL-ADG5421FEBZ can be powered from 8 V to 44 V . The on-board ADP7142 LDO linear regulator is provided for the digital control voltage. A secondary voltage source can be connected to the EXT\_VL terminal of the EVAL-ADG5421FEBZ and used as the digital control voltage. To use the EXT\_VL terminal of the EVAL-ADG5421FEBZ, move the R10 resistor to the R11 pad. Do not expose the onboard ADP7142 LDO linear regulator to voltages greater than 40 V. Remove the R6 resistor and supply an alternative digital voltage via the EXT\_VL terminal of the EVAL-ADG5421FEBZ, if required.

## INPUT SIGNALS

Two 2-pin screw connectors (J2 and J3) are provided to connect to both the source and drain pins of the ADG5421F. Additional Subminiature Version B (SMB) connectors are available if extra connections are required. The ADG5421F is overvoltage protected on the source side, and each source terminal (S1 and S2) can be presented with a voltage of up to +60 V or -60 V . See the ADG5421F data sheet for more details.

Each trace on the source and drain side includes two sets of 0603 pads, which can be used to place a load on the signal path to ground. A 0 Ω resistor is placed in the signal path and can be replaced with a user defined value. The resistor combined with the gold pin connectors can be used to create a simple RC filter.

The ADG5421F uses a parallel interface to control the operation of the switch channel. The switch operation can be manually controlled using the headers on LK1 and LK2, or an external controller can be interfaced directly to the control pins by using the SMB connectors (IN1 and IN2) and removing the link headers on LK1 and LK2.

## OUTPUT SIGNALS

The FF pin is an open-drain output that indicates when the device is operating normally or whether there is an overvoltage fault on one of the source pins. For visual indication, LEDs are mounted on the EVAL-ADG5421FEBZ. When the device operates normally, the FF pin remains high (with a pull-up resistor required), and LED1 illuminates green. If an overvoltage occurs at any of the source pins, the FF pin pulls low, and LED2 illuminates red.

## JUMPER SETTINGS

## LINK HEADERS AND 0 Ω RESISTORS

The on-board link headers (LK1 to LK2) can control the ADG5421F manually. On-board 0 Ω, 300 Ω, and 1 kΩ resistors configure the digital control voltage and isolate the LEDs from the rest of the system. Table 1 lists the link headers and resistors and explains how each is used on the EVAL-ADG5421FEBZ.

The LK1 and LK2 link headers control the ADG5421F switch channels. Place the link header in Position LO to open the switch and place the link header in Position HI to close the switch.

The R6 resistor connects the VIN pin of the on-board ADP7142 LDO linear regulator to the VDD terminal supply of the EVALADG5421FEBZ. Remove the R6 resistor to protect the LDO linear regulator from voltages higher than 40 V . Move the 0 Ω R10 resistor to the R11 pad to use an alternative digital voltage connected to the EXT\_VL terminal of the EV AL-ADG5421FEBZ.

The R2 and R3 resistors connect the FF pin of the ADG5421F to the LED controls, and the R4 and R5 resistors connect the LEDs to the digital power supply node, VL

## Table 1. Link Headers and Resistors Descriptions

| Label | Position | Description |
| - | - | - |
| LK1 | LO HI | S1/D1 switchopen S1/D1 switch closed |
| LK2 | LO HI | S2/D2 switchopen S2/D2 switch closed |
| R1 | Inserted Removed | 1 kΩ pull-up resistor at the FF pin Noexternal pull-up resistor at the FF pin |
| R2, R3 | Inserted Removed | FF pin connected to LED1 and LED2 FF pindisconnectedfromLED1andLED2 |
| R4, R5 | Inserted Removed | LED1 andLED2connectedtotheVLnode LED1 and LED2 disconnected from VL node |
| R6 | Inserted Removed | LDO regulator powered up LDO regulator unpowered |
| R10 | Inserted | On-board LDO regulator digital voltage |
| R11 | Inserted | EXT_VL digital voltage |

## SMB CONNECTORS

The parallel interface of the ADG5421F can either be controlled manually using the LK1 and LK2 link headers or accessed by using the IN1 and IN2 SMB connectors. To use the SMB connectors, remove the LK1 and LK2 link headers. To access the ADG5421F FF digital output, use the FF SMB connector.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 4. EVAL-ADG5421FEBZ Evaluation Board Schematic-Page 1

<!-- image -->

25184-004

## EVAL-ADG5421FEBZ Evaluation Board User Guide

<!-- image -->

Figure 5. EVAL-ADG5421FEBZ Silkscreen

<!-- image -->

25184-005

25184-006

Figure 6. EVAL-ADG5421FEBZ Top Layer

<!-- image -->

Figure 7. EVAL-ADG5421FEBZ Layer 2

Figure 8. EVAL-ADG5421FEBZ Layer 3

<!-- image -->

Figure 9. EVAL-ADG5421FEBZ Bottom Layer

<!-- image -->

25184-008

25184-009

## ORDERING INFORMATION

## BILL OF MATERIALS

## Table 2.

| Reference Designator | Description | Manufacturer |  |
| - | - | - | - |
| C1, C2 C3, C4, C7, C5, C6 D1, D2, FF, GND1, J1 J2, J3 LED1 | 10 µF tantalum capacitors, 50 V, SizeD 0.1 µF, multilayer, ceramic capacitors, 50V 4.7 µF, multilayer, ceramic capacitors 50 Ω, SMB sockets Test points, black 4-pin terminal block, 5 mmpitch 2-pin terminal blocks, 5 mmpitch LED, surface-mount diode (SMD), green LED, SMD, red 3-pin headers and shorting links Transistors, N-channel enhancement mode field | AVX Murata TDK Amphenol Vero Camdenboss Camdenboss Kingbright Kingbright Harwin ONSEMI | PartNumber TAJD106K050RNJ GRM188R71H104KA93D C2012X5R1H475K125AB SMB1251B1-3GT30G-50 20-2137 CTB5000/4 CTB5000/2 KP-2012SGC KP-2012EC |
| C8 |  |  |  |
| IN1, IN2, S1, S2 |  |  |  |
| GND2 |  | Technologies |  |
|  |  | LTD |  |
|  |  | LTD |  |
| LED2 |  |  |  |
| LK1, LK2 |  |  | M20-9990345 |
| Q1, Q2 | effect transistor (MOSFET), 60 V, 0.23 A, SOT-23 |  | NDS7002A |
| R1 | Resistor, 1 kΩ, 0.063W | Multicomp (SPC) | MC0063W060311K |
| R6, R10 | 0 Ωresistors | Panasonic | ERJ-6GEY0R00V |
| R2, R3, R7,R8,R12toR15 | 0 Ωresistors | Multicomp (SPC) | MC0603WG00000T5E-TC |
| R4, R5 | Resistors, 300 Ω, 0.1W | Yageo | RC0805JR-07300RL |
| TP1 toTP5 | Test points, red | Vero Technologies | 20-313137 |
| U1 | ±60V fault protection and detection,11ΩR ON , dual SPST switch | Analog Devices, Inc. | ADG5421F |
| U2 | 40 V, 200 mA, low noise, CMOS LDO linear regulator | Analog Devices | ADP7142AUJZ-5.0 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG25184-10/20(0)

<!-- image -->