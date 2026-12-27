<!-- lastmod 2023-04-18 -->
<!-- image -->

## Evaluating the 5.7 kV RMS ADuM340E/ADuM341E/ADuM342E Quad Digital Isolators

## FEATURES

- Simplified evaluation of the ADuM340E/ADuM341E/ADuM342E digital isolator family
- U4 not inserted to allow evaluation of other supported i Coupler digital isolator in 16-lead SOIC\_W package
- Enable controls
- Small, easy configuration optimized for rapid evaluation on breadboards/prototype boards
- Test points can be fitted to measure all signals

## EVALUATION KIT CONTENTS

- EVAL-ADuM34XEEBZ

## SUPPORTED i COUPLER DEVICES

- ADuM340E/ADuM341E/ADuM342E

## EQUIPMENT NEEDED

- Oscilloscope
- Signal generator
- 2.25 V to 5.5 V supply
- Breadboard/prototype board

## DOCUMENTS NEEDED

- ADuM340E/ADuM341E/ADuM342E data sheet

## GENERAL DESCRIPTION

The EVAL-ADuM34XEEBZ evaluation board supports simplified, efficient evaluation of the 5.7 kV rms ADuM340E/ADuM341E/ADuM342E family of i Coupler ®  digital isolators. The EVAL-ADuM34XEEBZ board also grants the ability to examine multiple other 16-lead SOIC\_W i Coupler digital isolators via the unpopulated U4, which provides the user a JEDEC standard 16-Lead SOIC\_W pad layout and routing appropriate for the evaluation of supported devices.

The EVAL-ADuM34XEEBZ board features V shaped grooves between each component (U1 to U4) that allow the user to split the PCB into sections and examine a specific device of their choice on a breadboard or similar prototyping board for ease of use. If U4 is populated with a different supported device, refer to the appropriate device data sheet.

Power and the inputs/outputs can be connected either directly to the pin header connectors or onto a prototyping board.

## EVALUATION BOARD PHOTOGRAPH

Figure 1. EVAL-ADuM34XEEBZ Photograph

<!-- image -->

Enable controls are provided via the pin headers, which can be configured via a digital input, or the user can refer to the schematic in Figure 2 and populate the pull-up resistors on the V E1 /V E2 pins. The pull-ups on the V Ex pins are not inserted by default. The 100 kΩ value in the schematic may need to be changed depending on the application needs.

The EVAL-ADuM34XEEBZ board follows printed circuit board (PCB) design practices, including a ground plane on each side of the isolation barrier. No other electromagnetic interference (EMI) or noise mitigation design features are included on this board.

Full specifications for the device under test (DUT) are available in the corresponding ADuM340E/ADuM341E/ADuM342E data sheet, which must be consulted in conjunction with this user guide when using the evaluation board.

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Supported i Coupler Devices..................................1 |  |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| Evaluation Board Photograph................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Hardware...................................3 |  |
| PCB Evaluation Functions..................................3 |  |

## REVISION HISTORY

1/2023-Revision 0: Initial Version

| Connectors.........................................................3 |
| - |
| Data Input/Output Structures..............................3 |
| Bypass on the PCB............................................3 |
| High Voltage Capability......................................3 |
| Power Input........................................................3 |
| Evaluation Board Schematics and Artwork........... 4 |
| Ordering Information..............................................9 |
| Bill of Materials...................................................9 |

## EVALUATION BOARD HARDWARE

## PCB EVALUATION FUNCTIONS

The EVAL-ADuM34XEEBZ board comes with bypass capacitors, header pins, and ADUM340E/ADUM341E/ADUM342E (U1 to U3) installed. The PCB features multiple test points and footprints for pull-up resistors that are not fitted by default. The compatible i Coupler digital isolator for U4 must be ordered and installed separately. The U4 footprint is compatible with triple and quad channel i Coupler standard data isolator devices with on/off keying (OOK) architecture, such as the ADuM130D/ADuM130E/ADuM131D/ADuM131E, ADuM140D/ ADuM140E/ADuM141D/ADuM141E/ADuM142D/ADuM142E, ADuM230D/ADuM230E/ADuM231D/ADuM231E, and ADuM240D/ADuM240E/ADuM241D/ADuM241E/ADuM242D/ADuM242E in 16lead SOIC\_W packages.

The evaluation board features V shaped grooves between each component (U1 to U4) that allow the user to split the PCB into smaller sections and evaluate a device of their choice on a breadboard/prototype board.

## CONNECTORS

The EVAL-ADuM34XEEBZ PCB supports both connections made directly to the 8-pin headers or connections made to a prototyping/bread board in which the EVAL-ADuM34XEEBZ is mounted. The 8-pin header connectors for the evaluation board are located on the bottom of the PCB and are spaced appropriately to ensure compatibility with a range of standard 0.1 in. (2.54 mm) pitch spaced bread boards. The PCB can also be separated into smaller sections to evaluate a specific device and channel configuration as needed.

## DATA INPUT/OUTPUT STRUCTURES

Digital input and output signals are connected via the P1 to P8 8-pin headers to allow connections from the EVAL-ADuM34XEEBZ

to a signal generator. Each side of each i Coupler digital isolator has an 8-pin header that is used for power, ground, and data I/O connections.

Refer to the schematic, Figure 2, to distinguish between the power and the data input/output for the corresponding device.

## BYPASS ON THE PCB

Optional 10 µF power-supply decoupling capacitors are installed by default on the power lines of the PCB. These capacitors can be removed if not required by the user application. The PCB also features optimal 0.1 µF bypass capacitors for both DUT power-supply pins, located close to the i Coupler digital isolator.

## HIGH VOLTAGE CAPABILITY

The purpose of this PCB is to allow the user rapid evaluation of the ADuM340E/ADuM341E/ADuM342E family of digital isolators. Do not rely on the evaluation board for safety functions.

## POWER INPUT

Each side of the i Coupler standard data isolator requires an off board power source. The power source must be independent if common-mode voltages are applied across the isolation barrier, or damage may occur to the power supply. Divided power and ground planes are present on the layers of the PCB on each side of the isolation barrier shown in Figure 3 and Figure 4. Power connects to V DD1 for Side 1 and to V DD2 for Side 2. Refer to the schematic, Figure 2, to see the appropriate power pins on the connectors.

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 2. EVAL-ADuM34XEEBZ Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 3. EVAL-ADuM34XEEBZ Component Side, Layer 1

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 4. EVAL-ADuM34XEEBZ, Layer 2

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 6. Bottom Silkscreen

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1. EVAL-ADuM34XEEBZ Bill of Materials

| Qty. | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 0 | TP1 to TP4, TP6 to TP9, TP12 to TP15, TP18 to TP21 | Test points, black (not installed) | Keystone Electronics | 5006 |
| 0 | U4 | 5.7 kV rms quad digital isolator (not installed) | Analog Devices, Inc. |  |
| 0 | R1 to R7 | Resistor, surface-mount device (SMD), 100 kΩ, 1%, ½ W, 0805, AEC-Q200 (not installed) | Vishay | CRCW0805100KFKEAHP |
| 1 | U1 | Quad channel digital isolator | Analog Devices | ADUM340E1BRWZ |
| 1 | U2 | Quad channel digital isolator | Analog Devices | ADUM341E1BRWZ |
| 1 | U3 | Quad channel digital isolator | Analog Devices | ADUM342E1BRWZ |
| 8 | C1, C2, C5, C6, C9, C10, C13, C14 | Ceramic capacitor, 0.1 µF, 50 V, 5%, X7R, 0805 | KEMET | C0805C104J5RACTU |
| 8 | C3, C4, C7, C8, C11, C12, C15, C16 | Ceramic capacitor, 10 µF, 25 V, 10%, X5R, 0805 | Murata | GRM21BR61E106KA73L |
| 8 | P1 to P8 | 8-pin headers, 0.1 inch spacing | Samtec | TSW-108-08-G-S |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->