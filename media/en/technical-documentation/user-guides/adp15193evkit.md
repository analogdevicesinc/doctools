<!-- lastmod 2026-06-30 -->
<!-- image -->

## FEATURES

- 2.6V to 5.5V operating voltage range
- Up to 20A current capability
- Integrated 1mΩ power MOSFET
- Current reporting without external sense resistor
- Adjustable slew rate control
- Configurable undervoltage lockout
- Output pre-charge detection
- Quick output discharge
- Power good output
- Thermal shutdown
- Proven PCB layout
- Fully assembled and tested

## EVALUATION KIT CONTENTS

- ADP15193EVKIT evaluation board
- 4-inch patch cable

## DOCUMENTS NEEDED

- ADP15193 data sheet

## GENERAL DESCRIPTION

The ADP15193EVKIT provides a proven design to evaluate the ADP15193 hot-swap e-fuse with an integrated 20A MOSFET. The ADP15193EVKIT kit uses the ADP15193 in a 2mm x 3mm FC2QFN.

## Evaluating the ADP15193

## ADP15193EVKIT EVALUATION BOARD 3D RENDERING

001

Figure 1. Evaluation Board (Front)

<!-- image -->

002

Figure 2. Evaluation Board (Back)

<!-- image -->

## User Guide

## TABLE OF CONTENTS

## [ADP15193EVKIT](https://www.analog.com/adp15193evkit)

| Features................................................................ 1 | Current Monitor (IMON)......................................4 |
| - | - |
| Evaluation Kit Contents......................................... 1 | Total MOSFET on Resistance............................5 |
| Documents Needed...............................................1 | Board Configurations..........................................5 |
| General Description...............................................1 | Board Controls................................................... 5 |
| ADP15193EVKIT Evaluation Board 3D | Signal Monitoring................................................5 |
| Rendering............................................................1 | Board Specifications..............................................6 |
| Quick Start Guide.................................................. 3 | Test Plots...............................................................7 |
| Detailed Description of Hardware..........................4 | Thermal Image...................................................... 9 |
| Safe Circuit Breaker Threshold..........................4 | Telemetry Accuracy............................................. 10 |
| Setting Retry Delay Time (RETRY_DLY)........... 4 | Evaluation Board Schematics and Artwork..........11 |
| Timer (TMR).......................................................4 | Ordering Information............................................15 |
| Setting the Output Slew Rate (GATE)................4 | Evaluation Boards............................................15 |
| Undervoltage Lockout........................................ 4 | Bill of Materials.................................................15 |
| Overvoltage Lockout.......................................... 4 |  |
| REVISION HISTORY |  |
| 7/2026-Rev. 2 to Rev. 3 |  |
| Changes to Table 5 .......................................................................................................................................15 | Changes to Table 5 .......................................................................................................................................15 |
| Deleted Potential Future Boards Section and Table 6; Renumbered Sequentially........................................15 | Deleted Potential Future Boards Section and Table 6; Renumbered Sequentially........................................15 |
| Changes to Table 5........................................................................................................................................15 | Changes to Table 5........................................................................................................................................15 |
| Added Potential Future Products Section and Table 6; Renumbered Sequentially.......................................15 | Added Potential Future Products Section and Table 6; Renumbered Sequentially.......................................15 |
| 5/2026-Rev. 0 to Rev. 1 | 5/2026-Rev. 0 to Rev. 1 |
| Changed EVAL-ADP15193 to ADP15193EVKIT (Throughout)....................................................................... 1 | Changed EVAL-ADP15193 to ADP15193EVKIT (Throughout)....................................................................... 1 |
| Changes to Figure 1........................................................................................................................................ 1 | Changes to Figure 1........................................................................................................................................ 1 |
| Changes to Figure 3........................................................................................................................................ 3 | Changes to Figure 3........................................................................................................................................ 3 |
| Changes to Figure 12.....................................................................................................................................11 | Changes to Figure 12.....................................................................................................................................11 |
| Changes to Table 5........................................................................................................................................15 | Changes to Table 5........................................................................................................................................15 |

3/2026-Revision 0: Initial Version

## QUICK START GUIDE

The ADP15193EVKIT is fully assembled and tested. Follow the steps below to verify board operation.

Caution: Do not turn on the power supply until all connections are completed.

1. Turn on the power supply and set the supply to 3.3V, then disable the power supply.
2. Connect the positive terminal of the power supply to the IN+ terminal, using the M5 screw provided. Connect the negative terminal of the power supply to the GND terminal.
3. Connect the positive load terminal of the load (initially off) to the OUT+ terminal, using the M5 screw provided. Connect the
4. negative load terminal to the same GND terminal as the power supply.
4. Enable the power supply.
5. Verify that the voltage between the OUT+ and GND terminals equals the input voltage.
6. Verify that the internal regulator voltage ( REG ) is approximately 1.8V.
7. Turn on the load. Increase the current above 20A and verify that the circuit breaker disconnects the load from the input supply.
8. The ADP15193EVKIT is now ready for evaluation.

Figure 3. ADP15193EVKIT Connection Diagram

<!-- image -->

## DETAILED DESCRIPTION OF HARDWARE

The ADP15193EVKIT provides a proven design to evaluate the ADP15193. The ADP15193EVKIT can be conveniently connected between the system power and the load using the provided M5 screws for the input and output. The ADP15193EVKIT operates between 2.6V and 5.5V (depending on the version) up to 20A load current capability.

Table 1. Input Voltage Range

| Model | Input range |
| - | - |
| ADP15193AAFB+ | 2.8V to 3.6V |
| ADP15193BAFB+ | 2.8V to 3.6V |
| ADP15193CAFB+ | 2.6V to 5.5V |
| ADP15193DAFB+ | 2.8V to 3.6V |

## SAFE CIRCUIT BREAKER THRESHOLD

All ADP15193 versions have a fixed safe CB threshold, set to approximately 22A. This threshold is not based on the IMON level.

ADP15193B, C and D, in addition to the CB, have two OCP thresholds, based on the IMON levels; for RIMON = 1.5kΩ

- Slow: I LOAD &gt; 13A - about 1ms delay
- Fast: I LOAD &gt; 19A - about 2µs delay.

## SETTING RETRY DELAY TIME (RETRY\_DLY)

The ADP15193EVKIT allows the user to evaluate the following retry/delay scenarios:

- J\_RTR and RTR2G headers not shorted - RETRY\_DLY pin floating (Case 1)
- J\_RTR shorted - The pin is connected to CR capacitor (Case 2)
- RTR2G shorted - The pin shorted to GND (Case 3)

Case 1: Auto-retry is set internally to approximately 100ms.

Case 2: Auto-retry timing is controlled by the external CR capacitor.

Case 3: Auto-retry is disabled; the DUT latches off during a fault.

## TIMER (TMR)

TMR pin has an 100nF capacitor connected to ground. An additional 100nF can be added by shorting J\_TMR.

t TMR is timer duration.

<!-- formula-not-decoded -->

CTMR is the external capacitor between the TMR pin and GND.

One capacitor: t TMR = 16ms

Two capacitors: t TMR = 32ms

## SETTING THE OUTPUT SLEW RATE (GATE)

On the evaluation board, CG1 (10nF) is connected from GATE to GND, controlling the inrush current during startup.

<!-- formula-not-decoded -->

An additional 10nF capacitor (CG2) can be added in parallel to CG1 by shorting J\_CG.

BANK1 is 660µF, while BANK2 is 990µF.

Using BANK1, I INRUSH ≅ 330mA (CG1) and 203mA (CG1IICG2).

Using BANK1 II BANK2, I INRUSH ≅ 825mA (CG1) and 507mA (CG1IICG2).

ADP15193 internal circuitry makes sure that the inrush current does not exceed 500mA, regardless of the CG value for ADP15193A/B/C.

## UNDERVOLTAGE LOCKOUT

The undervoltage protection is built-in and it depends on the chip variant.

Table 2. Input UVLO Levels

| Model | Input UVLO |
| - | - |
| ADP15193AAFD+T | 2.75V |
| ADP15193BAFD+T | 2.64V |
| ADP15193CAFD+T | 2.54V |
| ADP15193DAFD+T | 2.64V |

## OVERVOLTAGE LOCKOUT

The overvoltage protection is built-in, and it is not user-defined. For ADP15193, the overvoltage threshold is not user-adjustable, and it depends on the chip variant.

Table 3. OVLO Levels

| Model | Input OVLO |
| - | - |
| ADP15193AAFD+T | 3.75V |
| ADP15193BAFD+T | 3.75V |
| ADP15193CAFD+T | 5.7V |
| ADP15193DAFD+T | 3.75V |

## CURRENT MONITOR (IMON)

The ADP15193 IMON pin is the output of an accurate current sense amplifier and provides a source current proportional to the load current flowing into the main switch. The factory-trimmed current ratio is set to 42µA/A. On the ADP15193EVKIT, the IMON current is converted to voltage by the RIMON (825Ω, 0.1% for ADP15193A and 1.5kΩ, 0.1% for ADP15193B, C and D). To minimize the noise in a normal application, RIMON is placed near to an MCU or an ADC.

## DETAILED DESCRIPTION OF HARDWARE

## TOTAL MOSFET ON RESISTANCE

The ADP15193EVKIT makes it easy to measure the MOSFET ON resistance by measuring the voltage drop across the Kelvin-sense test points K\_SNS\_P and K\_SNS\_N for a known current.

RDS\_ON is the MOSFET ON resistance. I LOAD is the load current. VK\_SNS\_P and VK\_SNS\_N are the voltages at the respective test

<!-- formula-not-decoded -->

points.

## BOARD CONFIGURATIONS

Input and output can be configured as follows:

1. Output: Output capacitance Bank 1 (660µF) or Bank 1 + Bank 2 (1650µF)
2. Input: Input capacitance absent (VX-CX not shorted) or input capacitance present (VX-CX shorted) - E-Fuse mode.

## BOARD CONTROLS

Using the jumpers supplied with the kit, DUT behavior can be altered:

1. Board enable: The board is enabled when the DISABLE jumper absent and disabled when the DISABLE jumper is present.
2. TMR control: 100nF when J\_TMR header is not shorted, 200nF when it is.
3. RETRY\_DLY control: The pin is floating when J\_RTR is not shorted, 330nF to GND when it is.
4. Retry disable: Shorting the RTR2G header (RETRY\_DLY pin is connected to GND), the DUT does not recover from a fault, regardless of the J\_RTR jumper status.
5. GATE control: C GATE is 10nF when the J\_CG is not shorted and 20nF when it is.

## SIGNAL MONITORING

DUT operation can be monitored using the on-board test-points:

1. The pair VIN\_RS and GND\_RS are used as power supply remote sense, if available.
2. IN is used to scope the input voltage supply.
3. OUT is used to scope the output voltage.
4. PG is used to scope the power-good status.
5. The pair K\_SNS\_P and K\_SNS\_N are used to Kelvin sense the voltage drop across the power FET and determine the R DS\_ON .
6. IMON is used to sense the reported load current based on the IMON gain (typ. 42µA/A) and the R IMON . The R IMON is 825Ω (0.1%) when using ADP15193A and 1.5kΩ (0.1%) for ADP15193B, C and D. The reason for the difference is to enable the user to test the slow and fast OCP, available only for the B, C, and D versions.

## BOARD SPECIFICATIONS

## Table 4. DUT Operation Range on ADP15193EVKIT

| Parameter | Typical Value | Unit |
| - | - | - |
| Load Capacitance | 660 and 1650 (selectable) | µF |
| Rising UVLO Threshold | 2.54, 2.64 or 2.75 | V |
| Rising OVLO Threshold | 3.75 or 5.7 | V |
| UV Turn ON Threshold | 2.9 | V |
| Start-Up Current Limit (ADP15193EVKITA, B, and C) | 500 | mA |
| Start-Up Current Limit (ADP15193EVKITD) | 800 | mA |
| Maximum Load Current | 20 | A |
| Power-Good Threshold | 0.9 | VIN |
| Quick Output Discharge Current | 150 | mA |
| Maximum Ambient Temperature | 125 | °C |
| Thermal Shutdown | 150 | °C |

## TEST PLOTS

<!-- image -->

Figure 4. Power Up with BANK1 (1600µF) Load Capacitor and No DC Load - CG1IICG2, CT1

Figure 5. Power Up with BANK1 (1600µF) Load Capacitor and No DC Load - CG1, CT1

<!-- image -->

Figure 6. Power Up into a Short Circuit (Detail)

<!-- image -->

## TEST PLOTS

Figure 7. Overcurrent Stepping the Load from 15A to 30A

<!-- image -->

Figure 8. Severe Overcurrent (200A); COUT = 20µF

<!-- image -->

## THERMAL IMAGE

Figure 9. ADP15193EVKIT Thermal Image [°C] with 20A Current Under Natural Air Flow for 30 minutes

<!-- image -->

## TELEMETRY ACCURACY

Figure 10. IMON Error [%] Measured Across 30 Boards (25°C), Load Between 3A and 20A

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 11. ADP15193EVKIT Evaluation Board Schematics

<!-- image -->

Figure 12. Silkscreen Top

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 13. Top Layer

<!-- image -->

Figure 14. Layer 2

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 15. Layer 3

<!-- image -->

Figure 16. Layer 4, 5

<!-- image -->

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 17. Bottom Layer

<!-- image -->

Figure 18. Silk Screen Bottom (Mirrored)

<!-- image -->

## ORDERING INFORMATION

## EVALUATION BOARDS

## Table 5. Evaluation Boards

| Model | Description |
| - | - |
| ADP15193AEVKIT# | Evaluation Board for ADP15193A |
| ADP15193BEVKIT# | Evaluation Board for ADP15193B |
| ADP15193CEVKIT# | Evaluation Board for ADP15193C |
| ADP15193DEVKIT# | Evaluation Board for ADP15193D |

## BILL OF MATERIALS

Table 6. Bill of Materials 1

| Item | Quantity | Description | Reference Designtor | Part Number | Manufacturer | Value |
| - | - | - | - | - | - | - |
| 1 | 17 | Test point AGND0, AGND1, GATE, GND0,GND1, GND_RS, IMON, IN,K_SNS_N, K_SNS_P, OUT,PG, REG, RTR_DLY, TMR, UV,VIN_RS | 5011 | Keystone Electronics |  | N/A |
| 2 | 5 | Receptacle, jack, banana B, CX, C_MINUS, C_PLUS, | VX 575-4 |  | Keystone Electronics | 575-4 |
| 3 | 6 | Capacitor tantalum polymer, 330μF, 10V, 2917 | CB1, CB2, CB3, CB4, CB5, CIN | 10TCE330M | Panasonic | 330μF |
| 4 | 3 | Capacitor, surface-mount device (SMD) (0402), 10000pF, 10%, 50V, X7R, ceramic | CG1, CG2, CUV | CGA2B3X7R1H103K050BB | TDK | 10nF |
| 5 | 1 | Capacitor, SMD (0402), 0.33μF, | CR | C1005X5R1E334M050BB | TDK | 0.33μF |
| 6 | 1 | Capacitor, SMD (0402), 1μF, X7R | CREG | GRM155Z71A105KE01 | Murata | 1μF |
| 7 | 2 | Capacitor, SMD ,(0402), 0.1μF, 10%; 50V, X7R, ceramic | CT1, CT2 | C1005X7R1H104K050BB; GRM155R71H104KE14; C1005X7R1H104K050BE; | TDK, Murata, Taiyo Yuden | 0.1μF |
| 8 | 5 | Connector, male, through hole, single row, straight | DISABLE, J_CG, J_RTR,J_TMR, RTR2G | 800-10-002-10-001000 | Mill-Max | 800-10-002-10-0010 00 |
| 9 | 3 | Threaded bush, M5 | GND, IN+, OUT+ | 7460408 | Würth Elektronik | 7460408 |
| 10 | 1 | IC, hot swap solutions with current report output; FC2QFN10-6EP | HS | ADP15193X (where X can be A, B, C or D) | Analog Devices, Inc. | ADP15193X |
| 11 | 1 | Resistor, SMD (0402), 52.3kΩ, 0.1%, +/-25PPM/DEGC; 0.0630W | RDWN | ERA-2AEB5232 | Panasonic | 52.3kΩ |
| 12 | 1 | Resistor,SMD (0402), 825Ω, 0.10%, +/-10PPM/DEGC, 0.0630W (ADP15193A) | RIMON | ERA-2ARB8250 | Panasonic | 825Ω |
|  |  | Resistor, SMD (0402), 1.5kΩ, 0.10%, +/-10PPM/DEGC, 0.0630W (ADP15193B, C, and D) |  | ERA-2AEB152X | Panasonic | 1.5kΩ |
| 13 | 1 | Resistor, SMD (0402), 100kΩ, 0.10%, +/-25PPM/DEGK, 0.0630W | RUP | TNPW0402100KBE | Vishay | 100kΩ |
| 14 | 1 | Resistor, SMD (0603), 0Ω | R_ZERO | RK73Z1JT | Koa Speer | 0Ω |
| 15 | 1 | Transient voltage suppressor diode 7.5VWM 12.9VC SOD128 | TVS | PTVS7V5P1UP,115 | Nexperia | 7.5V |
| 16 | 4 | Stand-off WA-SMSI SMD steel spacer | STD1, STD2, STD3, STD4 | 9774040360R | Würth Elektronik | 9774040360R |

1 Parts may be substituted with equivalent parts.

## ORDERING INFORMATION

## NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->