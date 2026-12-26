<!-- lastmod 2017-11-09 -->
<!-- image -->

## EVAL-ADM3095EEPBZ User Guide UG-1116

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Certified Evaluation Board for the ADM3095E-EP RS-485 Transceiver with Level 4 DO-160G EMC and Full ±42 V Fault Protection

## FEATURES

DO-160G Section 25 ESD protection: ±15 kV air discharge Fully certified RS-485 bus pin protection for DO-160G EMC standards and test levels

Section 22 Lightning Waveform 3, Waveform 4/Waveform 1,

Waveform 5A pin injection, Level 4 protection RS-485 A pin and RS-485 B pin HBM ESD protection: &gt;±30 kV Provides A and B bus pin fault protection to ±42 V ac/dc peak Convenient connections for power supplies and signals

through screw terminal blocks

1.62 V to 5.5 V operating voltage range on VIO logic supply 3.0 V to 5.5 V operating voltage range on VCC Configurable through jumper connections Test points for measuring all signals

## EVALUATION KIT CONTENTS

EVAL-ADM3095EEPBZ evaluation board

## GENERAL DESCRIPTION

The EVAL-ADM3095EEPBZ can be used for evaluation of the ADM3095E-EP RS-485 transceiver with Level 4 DO-160G electromagnetic compatibility (EMC) and ±42 V fault protection for ±24 V supplies. Screw terminal blocks provide convenient connections for the power and signal connections.

The EVAL-ADM3095EEPBZ is configured through jumper connections. Jumper connections can enable or disable the RS-485 driver and receiver. Two power supplies, one supply for the VIO logic supply and one VCC supply for the RS-485 driver/receiver, can power the EVAL-ADM3095EEPBZ. When powering with only one power supply, the ADM3095E-EP VIO and VCC pins can connect with a convenient on-board jumper. In addition, test points are included for all power and signal lines.

For full details on the ADM3095E-EP , see the ADM3095E-EP data sheet, which must be consulted in conjunction with this user guide when using this evaluation board.

## CERTIFIED DO-160G EMC RS-485 EVALUATION BOARD

The EVAL-ADM3095EEPBZ evaluation board has been lab tested and certified to provide RS-485 A and RS-485 B bus pin protection against DO-160G standards and test levels for Section 22, Lightning Waveform 3, Waveform 4/Waveform 1, and Waveform 5A to Level 4, using 33 Ω or 47 Ω current limiting resistors to GND. The ADM3095E-EP was also tested and confirmed to provide robust protection against DO-160G, Section 25 electrostatic discharge (ESD), with ±15 kV ESD air discharge protection. The EVAL-ADM3095EEPBZ can withstand high voltage faults to ±42 V ac/dc peak on the RS-485 A and RS-485 B bus pins.

## EVAL-ADM3095EEPBZ PHOTOGRAPH

Figure 1.

<!-- image -->

## UG-1116

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| General Description......................................................................... 1 |
| Certified DO-160GEMC RS-485 Evaluation Board................... 1 |
| EVAL-ADM3095EEPBZ Photograph............................................ 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware............................................................ 3 |
| Test Setup....................................................................................... 3 |
| Jumper Settings............................................................................. 3 |

## REVISION HISTORY

8/2017-Revision 0: Initial Version

## [EVAL-ADM3095EEPBZ User Guide](http://www.analog.com/EVAL-ADM3095E?doc=EVAL-ADM3095EEPBZ-UG-1116.pdf)

| Termination and Pull-Up/Pull-Down Resistors .......................4 |
| - |
| Decoupling and Reservoir Capacitors........................................4 |
| Robust DO-160GEMC RS-485 Evaluation Board...................4 |
| Certified DO-160GEMC Protection .........................................4 |
| DO-160G ADM3095E-EP Test Details.......................................4 |
| Evaluation Board Schematics and Artwork...................................6 |
| Ordering Information.......................................................................8 |
| Bill of Materials..............................................................................8 |

## EVALUATION BOARD HARDWARE

## TEST SETUP

The EVAL-ADM3095EEPBZ is shown in Figure 2 with the default jumper settings on LK1 and LK2 (driver and receiver enabled), power connections on J1, input signal connection on J3, and probes attached to RXD, TXD, A, and B for a loopback test.

## JUMPER SETTINGS

Use jumpers on the evaluation board to configure the inputs to the ADM3095E-EP (see Table 1). Do not place multiple jumper blocks on LK1 and LK2 because the input sources can be shorted together. For each link, a single jumper block can move from one position to another, as specified in Table 1.

Figure 2. Basic Operation of the Evaluation Board for the ADM3095E-EP Level 4 DO-160G EMC and ±42 V Peak AC/DC Supply Fault Protected RS-485 Transceiver

<!-- image -->

Table 1. Jumper Configurations

| Link | Connection | Description |
| - | - | - |
| LK1 | A | Connects the driver enable input (DE) of the ADM3095E-EP to VIO. This setting enables the driver. the driver enable input (DE) of the ADM3095E-EP to GND.This setting disables the driver. the driver enable input (DE) of the ADM3095E-EP to the J3-2 terminal block connector. the driver enable input (DE) of the ADM3095E-EP to the receiver enable input (RE); that is, the |
|  | B | Connects |
|  | C | Connects |
|  | D | Connects input for both RE and DE is set by LK1. This setting ensures that when the driver is enabled, the receiver is disabled; and when the driver is disabled, the receiver is enabled. |
| LK2 | A | Connects the receiver enable input (RE) of the ADM3095E-EP to VIO. This setting disables the receiver. |
|  | B | Connects the receiver enable input (RE) of the ADM3095E-EP to GND.This setting enables the receiver. |
|  | C | Connects the receiver enable input (RE) of the ADM3095E-EP to the J3-3 terminal block connector. |
| LK3 | Connected Not connected | Connects the VIO trace to theVCC trace. The EVAL-ADM3095EEPBZ can be powered from one power supply only. The VIO andVCC traces are not connected. The EVAL-ADM3095EEPBZ must be powered from two power supplies: one for the VIO and one for the VCC. |

## TERMINATION AND PULL-UP/PULL-DOWN RESISTORS

The EVAL-ADM3095EEPBZ includes the R1 footprint for fitting a termination resistor between the A and B driver outputs and receiver inputs. By default, the 120 Ω resistor (R1) between Pin A and Pin B, shown in Figure 6, is not on the EVAL-ADM3095EEPBZ. Remove this resistor if the EVALADM3095EEPBZ connects to a bus that already terminates at both ends. For more information about proper termination, see the AN-960 Application Note, RS-485/RS-422 Circuit Implementation Guide .

Although the ADM3095E-EP has a built-in receiver fail-safe for the bus idle condition, there are footprints on the EVALADM3095EEPBZ for fitting the R6 pull-up resistor to VCC on Pin A, as well as the R2 pull-down resistor to GND on Pin B. When connecting to other devices that require such external biasing resistors on the bus, these resistors can be fitted. The exact value required for a 200 mV minimum differential voltage in the bus idle condition depends on the VCC supply voltage (for example, 960 Ω for 3.3 V and 1440 Ω for 5 V).

For more information about the bus idle fail-safe, see the AN-960 Application Note, RS-485/RS-422 Circuit Implementation Guide .

## DECOUPLING AND RESERVOIR CAPACITORS

The EVAL-ADM3095EEPBZ uses the following decoupling and reservoir capacitors:

- C2 and C6 are 100 nF ceramic capacitors fitted between VCC (Pin 2) and GND (Pin 1), and between VIO (Pin 3) and GND (Pin 1), respectively. Pads for additional capacitors (C1 and C8) are unpopulated when the printed circuit board (PCB) is assembled.
- Additional 10 µF tantalum capacitors (C3 and C7) are added for the power supply inputs at the J1 connector.

## ROBUST DO-160G EMC RS-485 EVALUATION BOARD

The EVAL-ADM3095EEPBZ evaluation board has been lab tested and certified to provide RS-485 A and RS-485 B bus pin protection for the following DO-160G standards and test levels. For more information, see Table 2, Table 3, and Table 4.

- Protection against Section 22, Waveform 3 to Level 4 (1500 V, 60 A) using 47 Ω current limiting resistors on the A and B bus pins.
- Protection against Section 22, Waveform 4/Waveform 1 to Level 4 (750 V, 150 A) using 33 Ω current limiting resistors on the A and B bus pins.
- Protection against Section 22, Waveform 5A to Level 4 (750 V, 750 A) using 33 Ω current limiting resistors on the A and B bus pins.

The EVAL-ADM3095EEPBZ also provides protection against the following:

- Section 25 ESD to ±15 kV air discharge.
- Human body model (HBM) ESD to &gt;±30 kV.

## CERTIFIED DO-160G EMC PROTECTION

Table 2 details the open-circuit voltage (VOC) and short-circuit current (ISC) as specified in the DO-160G Section 22 lightning transient susceptibility standard for Waveform 3, Waveform 4/ Waveform 1, and Waveform 5A for pin injection testing. The peak currents for the DO-160G Level 4 tests are much greater than standard industrial surge IEC 61000-4-5 peak currents. The waveform shape and rise/decay times for the DO-160G standard are significantly longer than those specified by the IEC 61000-4-5 standard, as shown in Figure 3. Due to the high amounts of energy associated with the DO-160G, Section 22 lightning standard, the ADM3095E-EP was tested using external 33 Ω or 47 Ω A pin and B pin bus current limiting resistors for testing to GND. These resisters were required in addition to the ADM3095E-EP integrated EMC protection circuitry.

Figure 3. DO-160G Section 22 Waveform 1 and Waveform 5A, and IEC61000-4-5 Surge Waveform

<!-- image -->

## DO-160G ADM3095E-EP TEST DETAILS

Figure 4 and Figure 5 show the Waveform 3 test setup coupling/ decoupling network (CDN) and the Waveform 5A, Waveform 4/ Waveform 1 CDN, respectively. For testing to RS-485 bus side, GND, an additional 33 Ω or 47 Ω current limiting resistance is added on both the A and B bus pins. DO-160G, Section 22 testing is performed on one pin at a time. The test is not performed in common mode. Table 3 shows a summary of the ADM3095E-EP certified test results.

Table 2. DO-160G, Section 22, Pin Injection, Level 4 Compared to IEC 61000-4-5 Lightning Level 4

| Level | DO-160GWaveform 3 | DO-160GWaveform 4/Waveform 1 | DO-160GWaveform5A | IEC 61000-4-5 |
| - | - | - | - | - |
| 4 | 1500V, 60 A | 750 V, 150 A | 750 V, 750 A | 4000V, 49 A |
| 3 | 600 V, 24 A | 300 V, 60 A | 300 V, 300 A | 2000V, 24.5 A |

Table 3. DO-160G, Section 22, Pin Injection, Level 4 Certified Test Results

| Testing to | Current Limiting Resistor | DO-160GWaveform 3; 1500V,60A | DO-160GWaveform 4/ Waveform 1; 750V,150A | DO-160GWaveform 5A; 750V,750A |
| - | - | - | - | - |
| GND | 47 Ωor 33Ω | Pass with 47Ω | Pass with 33Ω | Pass with 33Ω |

Table 4. DO-160G, Section 22, Pin Injection, Level 3 Certified Test Results

Figure 4. DO-160G, Section 22, Waveform 3 Test Setup and Coupling Network

| Testing to | Current Limiting Resistor | DO-160GWaveform 3; 600V,24A | DO-160GWaveform 4/ Waveform 1; 300V,60A | DO-160GWaveform 5A; 300V,300A |
| - | - | - | - | - |
| GND | 33Ω | Pass | Pass | Pass |

<!-- image -->

Figure 5. DO-160G, Section 22, Waveform 5A, Waveform 4/Waveform 1 Test Setup and Coupling Network

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 6. EVAL-ADM3095EEPBZ Evaluation Board Schematic

<!-- image -->

Figure 7. EVAL-ADM3095EEPBZ Evaluation Board Silkscreen

<!-- image -->

Figure 8. EVAL-ADM3095EEPBZ Evaluation Board Top Layer

<!-- image -->

15649-009

Figure 9. EVAL-ADM3095EEPBZ Evaluation Board Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 5.

| Quantity | Reference Designator | Description | Supplier | Part No. |
| - | - | - | - | - |
| 4 | C1, C2, C6, C8 | Capacitors, 0603 size, 100 nF | AVX Corporation | 06033C104JAT2A |
| 2 | C3, C7 | Capacitors, tantalum, Case B, 10 µF | KEMET | B45196H3106K209 |
| 1 | R1 | Resistor, 120 Ω, 0805 size (not inserted) | TT Electronics Welwyn Components | WCR0805-120RFI |
| 2 | R2, R6 | Resistors, 1.2 kΩ, 0805 size (not inserted) | Panasonic | ERA6AEB122V |
| 2 | R3, R4 | Resistors, 33 Ω, 4121 size | TE Connectivity | SMW333RJT |
| 1 | LK1 | 8-pin (4 × 2), 2.54 mmheader and shorting block | Harwin | M20-9953646 |
| 1 | LK2 | 6-pin (3 × 2), 2.54 mmheader and shorting block | Harwin | M20-9983646 |
| 1 | LK3 | 2-pin (1 × 1), 2.54 mmheader and shorting block | Harwin | M20-9990246 |
| 3 | J1 | Connector, 3-way, 3-pin terminal blocks | CamdenBoss | CTB5000/3 |
| 1 | J3 | Connector, 4-way, 4-pin terminal block | Lumberg | KRM 04 |
| 2 | J5 | Connector, 3-way, 3-pin terminal blocks | Lumberg | KRM 03 |
| 7 | GND | Test points, black | Vero Technologies | 20-2137 |
| 6 | A, B, DE, RE, RXD,TXD | Test points, yellow | Vero Technologies | 20-313140 |
| 2 | VCC, VIO | Test points, red | Vero Technologies | 20-313137 |
| 1 | TXD1 | RH SMA connector | TE Connectivity | 5-1814400-1 |
| 1 | U1 | Level 4 EMC and full ±42V fault protected RS-485 transceiver | Analog Devices, Inc. | ADM3095EBRZ |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2017  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG15649-0-8/17(0)

<!-- image -->