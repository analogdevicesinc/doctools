<!-- lastmod 2015-04-23 -->
<!-- image -->

## EV-ADF5355SD1Z User Guide UG-802

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADF5355 Frequency Synthesizer for Phase-Locked Loops

## FEATURES

Self contained board, including ADF5355 frequency synthesizer with integrated voltage controlled oscillator (VCO), differential 122.88 MHz temperature controlled crystal oscillator (TCXO), loop filter (5 kHz), USB interface, and voltage regulators

Windows-based software allows control of synthesizer functions from a PC

Externally powered by 6 V

## EQUIPMENT NEEDED

Windows-based PC with USB port for evaluation software System demonstration platform, serial only (SDP-S)

EVAL-SDP-CS1Z controller board

Power supply (6 V) Spectrum analyzer

50 Ω terminators

## EVALUATION KIT CONTENTS

[EV-ADF5355SD1Z](http://www.analog.com/EVAL-ADF5355?doc=EV-ADF5355SD1Z_UG-802.pdf)

USB cable

## ONLINE RESOURCES

Documents Needed

ADF5355 data sheet

[EV-ADF5355SD1Z user guide](http://www.analog.com/EVAL-ADF5355?doc=EV-ADF5355SD1Z_UG-802.pdf)

[PLL Software Installation Guide](http://www.analog.com/UG-476?doc=EV-ADF5355SD1Z_UG-802.pdf)

Required Software

Analog Devices, Inc., ADF5355 software, Version 0.46.1 or

higher (available for download at

[www.analog.com/ADF5355)](http://www.analog.com/ADF5355?doc=EV-ADF5355SD1Z_UG-802.pdf)

## EVALUATION BOARD PHOTOGRAPH

<!-- image -->

12936-001

[Figure 1. EV-ADF5355SD1Z](http://www.analog.com/EVAL-ADF5355?doc=EV-ADF5355SD1Z_UG-802.pdf)

## GENERAL DESCRIPTION

The EV-ADF5355SD1Z evaluates the performance of the ADF5355 frequency synthesizer with integrated VCO for phase-locked loops (PLLs). A photograph of the evaluation board is shown in Figure 1. The evaluation board contains the ADF5355 synthesizer with integrated VCO, a differential 122.88 MHz reference TCXO, a loop filter, a USB interface, power supply connectors, and subminiature Version A (SMA) connectors. A USB cable is included to connect the board to a PC USB port.

For easy programming of the synthesizer, download the Windows®-based software from www.analog.com/ADF5355.

This board requires an SDP-S (shown in Figure 1, but not supplied with the kit). The SDP-S allows software programming of the ADF5355 device.

## UG-802

## TABLE OF CONTENTS

Features .............................................................................................. 1

Equipment Needed ........................................................................... 1

Evaluation Kit Contents  ................................................................... 1

Online Resources .............................................................................. 1

General Description ......................................................................... 1

Evaluation Board Photograph  ......................................................... 1

Revision History ............................................................................... 2

Getting Started .................................................................................. 3

Software Installation Procedures  ................................................ 3

Evaluation Board Setup Procedures  ........................................... 3

Evaluation Board Hardware ............................................................ 4

Power Supplies .............................................................................. 4

## REVISION HISTORY

## 5/15-Rev. A to Rev. B

Moved Software Installation Procedures Section and Evaluation Board Setup Procedures Section .................................................... 3 Changes to Figure 8  .......................................................................... 9

## 4/15-Rev. 0 to Rev. A

Change to Figure 2 ........................................................................... 3 Changes to Figure 7  .......................................................................... 8 Changes to Figure 8  .......................................................................... 9 Changes to Figure 9  ........................................................................ 10

## 4/15-Revision 0: Initial Version

EV-ADF5355SD1Z User Guide

RF Output  .......................................................................................4

Loop Filter  ......................................................................................4

Reference Source ...........................................................................4

Default Configuration ..................................................................4

Evaluation Board Setup ................................................................5

Evaluation Board Software  ...............................................................6

Main Controls  ................................................................................6

Evaluation and Test ...........................................................................7

Evaluation Board Schematics and Artwork ...................................8

Ordering Information  .................................................................... 17

Bill of Materials  ........................................................................... 17

## GETTING STARTED

## SOFTWARE INSTALLATION PROCEDURES

See the ADF5355 product page for the EV-ADF5355SD1Z control software. For the software installation procedure, see the PLL Software Installation Guide.

UG-802

## EVALUATION BOARD SETUP PROCEDURES

To run the software,

1. Click the ADF5355 file on the desktop or from the Start menu.
2. On the Select Device and Connection tab, choose ADF5355 and SDP board (black) , and then click Connect (see Figure 2).
3. When connecting the board, allow 5 sec to 10 sec for the label on the status bar to change.

Under the File menu, the current settings can be saved to, and loaded from, a text file.

Figure 2. Software Front Panel Display-Select Device and Connection

<!-- image -->

12936-004

## EVALUATION BOARD HARDWARE

The EV-ADF5355SD1Z requires an SDP-S platform that uses the EVAL-SDP-CS1Z (SDP-B is not recommended).

The EV-ADF5355SD1Z schematics are shown in Figure 7, Figure 8, and Figure 9. The silkscreens for the evaluation board are shown in Figure 10 and Figure 11.

## POWER SUPPLIES

The board is powered by a 6 V power supply connected to the red and black banana connectors. Connect the red connector to a 6 V power supply and the black connector to ground.

The power supply circuitry allows the user two or three separate low dropout (LDO) regulators to feed the ADF5355 (using fewer LDO regulators increases the risk of spur contaminated dc feeds).

The charge pump and VCO supply pins are powered from a 5 V ADM7150 high performance, low noise regulator. The remaining supplies are powered from a 3.3 V ADM7150 high performance, low noise regulator.

LED1 indicates when the ADF5355 is powered on. Use Switch S1 to switch the 6 V power to the board on and off.

## RF OUTPUT

The EV-ADF5355SD1Z has one pair of SMA output connectors: RFOUTA+ and RFOUTA- (differential outputs). Because they are sensitive to impedance mismatch, connect the RF outputs to equal load impedances. If only one port of a differential pair is used, terminate the complementary port with an equal load terminator (in general, a 50 Ω terminator).

SMA RFOUTB is a single-ended RF output that operates from 6.8 GHz to 13.6 GHz. If only RFOUTB is used, power off RFOUTA+ and RFOUTA-. If left on, terminate both RFOUTA+ and RFOUTA- SMA connectors with 50 Ω terminators.

## LOOP FILTER

The loop filter schematic is included in the board schematic in Figure 7. Figure 3 shows the loop filter component placements. For lowest noise at 100 kHz offset, use the following components (that are inserted on the evaluation board) with a 0.9 mA charge pump current:

-  C60 = 22 nF, C59 = 0.47 μF, C61 = 10 nF, C73 = 10 pF
-  R14 = 220 Ω, R1 = 470 Ω

For lowest rms phase noise, use the following components with 0.9 mA charge pump current:

-  C60 = 1.2 nF, C59 = 33 nF, C61 = 390 pF, C73 = 10 pF
-  R14 = 1 kΩ, R17 = 3.3 kΩ

Figure 3. Loop Filter Placement

<!-- image -->

## REFERENCE SOURCE

The evaluation board contains a 122.88 MHz differential output TCXO from Vectron International. If preferred, the user may supply either a single-ended or differential reference input to the REFINA/REFINB SMA connectors. When using an external reference, remove R12 to disconnect the power rail from the TCXO.

To use a single-ended REFINx, connect a low noise 122.88 MHz reference source to SMA REFINB, and connect a 50 Ω terminator to SMA REFINA. Remove Resistor R27 (100 Ω). To use a differential REFINx, connect the differential signal to SMA REFINA and SMA REFINB. The differential REFINA/REFINB SMA connectors can operate to a 500 MHz input frequency.

In the schematic shown in Figure 7, the REFINA pin of U1 (ADF5355) is connected to SMA REFINB, and the REFINB pin of U1 (ADF5355) is connected to SMA REFINA. This schematic matches the evaluation board connections.

## DEFAULT CONFIGURATION

All components necessary for local oscillator generation are inserted on the board. This board is shipped with the ADF5355 synthesizer with an integrated VCO, a differential 122.88 MHz reference TCXO, and a 5 kHz loop filter (ICP = 0.9 mA).

## EVALUATION BOARD SETUP

Figure 4. Evaluation Setup Block Diagram

<!-- image -->

12936-006

## EVALUATION BOARD SOFTWARE

## MAIN CONTROLS

The Main Controls tab (see Figure 5) selects the RF and user configurable register settings. Consult the register descriptions in the ADF5355 data sheet for details. Default settings are recommended for most registers.

In RF Settings , ensure that VCOout (MHz) equals the VCO frequency. Set Output divider to give the required RFoutA± (MHz ).

Ensure that Reference freq equals the applied reference signal. The PFD frequency is calculated from the reference frequency, the R counter, the reference doubler, and the reference divide by 2. Ensure that the value in PFD (MHz) matches the value specified in the loop filter design.

In Register 4 , program CP current to match the value used for the loop filter design.

Figure 5. Software Front Panel Display-Main Controls

<!-- image -->

12936-005

## EVALUATION AND TEST

To evaluate and test the performance of the ADF5355, use the following procedure:

1. Install the ADF5355 software (see the PLL Software Installation Guide).
2. Follow the hardware driver installation procedure (Windows XP only).
3. Connect a 50 Ω terminator to RFOUTA-.
4. Connect the EV-ADF5355SD1Z board to the SDP-S board.
5. Connect the 6 V power supply to the banana connectors and power up the board using S1 (check that LED1 is on).
6. Connect the USB cable from the SDP-S board to the PC.
7. Run the ADF5355 software.
8. Select ADF5355 and SDP board (black) in the Select Device and Connection tab of the software front panel display window (see Figure 2).
9. Click the Main Controls tab, and set the VCOout (MHz) to a frequency of 6800 MHz and then click Write All Registers .
10. Connect the spectrum analyzer to SMA Connector RFOUTA+. See Figure 4 for a typical evaluation setup.
11. Measure the output spectrum and single sideband phase noise.

Figure 6 shows a phase noise plot of the SMA RFOUTA+ equal to 6.8 GHz.

Figure 6. Single Sideband Phase Noise

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 7. Evaluation Board Schematic-Page 1

<!-- image -->

Figure 8. Evaluation Board Schematic-Page 2

<!-- image -->

12936-010

Figure 9. Evaluation Board Schematic-Page 3

<!-- image -->

Figure 10. Evaluation Board Silkscreen-Top Side

<!-- image -->

<!-- image -->

12936-011

<!-- image -->

<!-- image -->

<!-- image -->

Figure 11. Evaluation Board Silkscreen-Reverse Side

<!-- image -->

12936-012

12936-013

Figure 12. Evaluation Board Layer 1-Primary

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Figure 13. Evaluation Board Layer 2-Ground

<!-- image -->

12936-014

<!-- image -->

<!-- image -->

<!-- image -->

Figure 14. Evaluation Board Layer 3-Power

<!-- image -->

12936-015

<!-- image -->

<!-- image -->

<!-- image -->

Figure 15. Evaluation Board Layer 4-Secondary

<!-- image -->

12936-016

## ORDERING INFORMATION BILL OF MATERIALS

Table 1.

| Reference Designator | Description | Value | Manufacturer | Part Number |
| - | - | - | - | - |
| C1, C2, C7, C8, C10, C11, C16, C20, C22 | Ceramic multilayer capacitor, X5R | 10 μF | TDK | C2012X5R1E106K085AC |
| C9, C12, C21, C47 | Ceramic capacitor, X7R | 1 μF | Allied Electronics | 0603YC105KAT2A |
| C4, C5, C13, C14, C18, C24 | Ceramic capacitor, X8R | 1 μF | TDK | C2012X8R1C105K125AB |
| C17 | Ceramic capacitor, X5R | 4.7 μF | TDK | C1608X5R1C475K080AC |
| C19 | Ceramic capacitor, X5R | 10 μF | TDK | C1608X5R1A106M080AC |
| C25, C28, C29, C31, C34, C37, C38, C43, C46, C48, C54 | RF/microwave capacitor, C0G | 10 pF | Allied Electronics | 04025U100GAT2A |
| C27, C30, C32, C36, C39 to C42 | Ceramic capacitor, C0G, 0402 | 1000 pF | Murata | GRM1555C1H102JA01 |
| C3, C6, C51 | Ceramic chip capacitor, RF | 10 pF | Allied Electronics | 0201ZK100GBSTR |
| C26, C33, C35, C45, C50, C53, C55, C58 | Ceramic capacitor, X7R | 0.1 μF | KEMET | C0402C104K4RACTU |
| C44 | Ceramic capacitor, NP0 | 100 pF | Yageo | 2238 867 15101 |
| C56, C57 | Ceramic capacitor, C0G, 0402 | 120 pF | Murata | GRM1555C1H121JA01 |
| C59 | Ceramic capacitor,Y5V | 0.47 μF | Murata | GRM188F51C474ZA01D |
| C60 | Ceramic capacitor | 22 nF | Allied | 0603YC223KAT2A |
| C61 | Ceramic capacitor, X7R | 10,000 pF | Yageo | CC0603KRX7R9BB103 |
| C71 | Solid tantalum electrolytic capacitor | 22 μF | Allied Electronics | TCJC226M025R0100 |
| C73 | Chip capacitor, C0G, 0603 | 10 pF | Murata | GRM1885C1H100JA01D |
| C74 to C76 | Tantalum chip capacitor | 100 μF | Allied Electronics | TAJB107K006R |
| CVP, CVRF, CAVDD, CDVDD, CVRF1, CVVCO, CVRVCO | Tantalum capacitor surface-mount device (SMD) | 22 μF | Allied Electronics | TAJB226K016R |
| CN1 | Connector printed circuit board (PCB), vertical type receptacleSMD |  | HIROSE | FX8-120S-SV(21) |
| DS1, LED1 | LED, 570 nm, SMD(green) |  | Avago | HSMG-C170 |
| GND | Connector PCB, single socket (black) |  | Technologies Del-Tron Precision, Inc. | 571-0100 |
| L1, L2 | Inductor chip | 7.4 nH | Coilcraft | 0302CS-7N4XJLU |
| SCL, SDA, TP1 to TP6, PDRF, TP_VP, MUXOUT, TP_VRF, TP_DVDD, TP_VRF1, TP_VVCO, TP_+3.3V, | Connector PCB, test point (yellow) |  | Components Corporation | TP-104-01-04 |
| P3 | Connector PCB, Header 3 |  | Molex | 22-28-4033 |
| R1, R4, R5, R12, R21, RV1 to RV3, RV6 to RV9, R3V3, RV11, RV12, RV14 to RV16, RV18 to RV20, RV25 to RV27, RV29 to RV31, | Film SMDresistor, 0603 | 0Ω | Multicomp | MC0603WG00000T5E-TC |
| RMUXOUT R11, R16, RMUX, RCPOUT, R_VREGVCO | Resistor thick film chip | 0Ω | Multicomp | 0402WGF0000TCE |
| R14 | Film SMDresistor, 0603 | 220Ω | Multicomp | MC0.063W 0603 1% 220R |
| R17 | Film SMDresistor, 0603 | 470Ω | Multicomp | MC0.063W 0603 1% 470R |

| Reference Designator | Description | Value | Manufacturer | Part Number |
| - | - | - | - | - |
| R18, R19, R23 R2 R22 R25, RLE, RCLK, R27 R32, R33 R6 RAVDD RE1, RE2 RE3 REFINA, REFINB RFOUTB, RFOUTA+, RFOUTA- S1 U1 UE1 VR2 VR3, VR5 VSUPPLY VSUPPLY_ALT Y1 | Film SMDresistor, 0603 Precision thick film chip, resistor R0603 Film SMDresistor, 0603 Precision thick film chip resistor, R0805 High-frequency thin film chip resistor Chip SMDresistor, 0201 Standard thick film chip resistor Precision thick film chip resistor, R0805 Precision thick film chip resistor, R0805 Do not install (TBD0603) 1 PCB, coaxial SMA, end launch connector PCB, SMAright angle jack connector Momentary single pole single throw switch IC, Analog Devices microwave wideband synthesizer with integratedVCO IC, 32 kB serial EEPROM IC, 800 mA, ultralow noise/high power supply rejection ratio (PSRR), RF linear regulator, 5.0 V output IC, 800 mA, ultralow noise/high PSRR, linear regulator, 3.3 V output Connector PCB, coaxial SMA, end launch (do not install) PCB, single socket (red) connector IC, crystal low voltage positive emitter coupled logic (LVPECL) | 1.8 kΩ | Multicomp Panasonic Multicomp Panasonic Vishay Panasonic Vishay Panasonic Panasonic Johnson Rosenberger Alcoswitch Analog Microchip Technology, Inc. Analog Analog | MC0.063W 0603 1%1K8 ERJ-3EKF1002V MC0.063W 0603 1%68R |
|  |  | 10 kΩ |  |  |
|  |  | 68Ω |  |  |
| RDATA |  | 1.5 kΩ |  | ERJ-6ENF1501V |
|  |  | 100Ω |  | FC0402E1000BST1 |
|  |  | 0Ω |  | ERJ-1GE0R00C |
|  |  | 5.1 kΩ |  | CRCW04025K10FKED |
|  |  | 1 kΩ |  | ERJ-6ENF1001V |
|  |  | 100 kΩ |  | ERJ-6ENF1003V |
|  |  |  |  | Do not install |
|  |  |  |  | 142-0701-801 |
|  |  |  |  | 32K243-40ML5 |
|  |  |  |  | TT11AGPC-1 |
|  |  |  | Devices | ADF5355BCPZ |
|  |  |  |  | 24LC32A-I/MS |
|  |  |  | Devices | ADM7150ACPZ-5.0 |
|  | RF |  | Devices | ADM7150ACPZ-3.3 |
|  |  |  |  | Do not install |
|  |  |  | Del-Tron Precision, Inc. | 571-0500 |
|  |  |  | Vectron International | VCC6-LAB-122M880000 |
| ZD1 | Zener diode, 6.8 V, SOT-23 |  | Philips | BZX84-C6V8 |

## NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015 Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks are the property of their respective owners. UG12936-0-5/15(B)

<!-- image -->