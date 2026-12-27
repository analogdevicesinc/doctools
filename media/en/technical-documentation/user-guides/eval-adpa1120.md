<!-- lastmod 2025-10-21 -->
<!-- image -->

## Evaluating the ADPA1120 4.5W (36.5dBm), 8GHz to 12GHz, GaN Power Amplifier

## FEATURES

- 2-layer Rogers 4350B evaluation board with heat spreader
- End launch 2.92mm jack RF connectors
- Through calibration path (depopulated)
- Drain or gate pulsing capability

## EVALUATION KIT CONTENTS

- ADPA1120-EVALZ evaluation board
- 30V drain pulser board

## EQUIPMENT NEEDED

- Pulse generator
- Oscilloscope, Keysight DSOX3034T or equivalent
- 32V, 1A power supply, Keysight E3634A or equivalent
- -4V power supply
- Keysight 1147B current probe or equivalent
- Keysight N2820A current probe or equivalent
- RF signal generator
- Directional coupler
- RF power sensor
- RF power meter
- RF attenuator
- Spectrum analyzer

## DOCUMENTS NEEDED

- ADPA1120 data sheet

## GENERAL DESCRIPTION

The ADPA1120-EVALZ consists of a 2-layer printed circuit board (PCB) fabricated from a 10mil thick, Rogers 4350B copper clad mounted to an aluminum heat spreader. The heat spreader assists in providing thermal relief to the device as well as mechanical support to the PCB. Mounting holes on the heat spreader allow the spreader to be attached to a heatsink. Alternatively, the spreader can be clamped to a hot and cold plate. The RFIN and RFOUT ports on the ADPA1120-EVALZ are populated by 2.92mm (K) female coaxial connectors. The ADPA1120-EVALZ is populated with components suitable for use over the entire operating temperature range of the device. To calibrate board trace losses, a through calibration path is provided between the J5 and J6 connectors. J5 and J6 must be populated with 2.92mm (K) coaxial connectors to use the through calibration path.

Ground, power, and gate control are provided by two 24-pin headers (P3 and P4) on the ADPA1120-EVALZ. The pinouts for these two headers are shown in Table 1.

RF traces on the ADPA1120-EVALZ are 50Ω, grounded, coplanar waveguide. The package ground leads and the exposed paddle connect directly to the ground plane. Multiple vias connect the top and bottom ground planes with particular focus on the area directly beneath the ground paddle to provide adequate electrical conduction and thermal conduction to the heat spreader.

The ADPA1120-EVALZ ships with a drain pulser board that assists with control and application of a pulsed drain bias. The ADPA1120EVALZ also ships with an extender board that can interconnect the pulser board and evaluation board, providing a cutout to allow drain-current monitoring with a current probe. The extender board also allows the ADPA1120-EVALZ to be inserted into an oven without having to insert the pulser board.

For full details on the ADPA1120, see the ADPA1120 data sheet, which must be consulted in conjunction with this user guide when using the ADPA1120-EVALZ.

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Photographs..............................3 |  |
| Header Pinout........................................................4 |  |
| Insertion Loss of the Through Calibration Path..... | 5 |
| Operating the ADPA1120-EVALZ with the Drain Bias Pulser Board...................................... | 6 |
| Setup..................................................................7 |  |

## REVISION HISTORY

10/2025-Revision 0: Initial Version

| Operation............................................................8 |  |
| - | - |
| Operating the ADPA1120-EVALZ with a |  |
| Pulsed Gate Voltage............................................9 |  |
| Setup..................................................................9 |  |
| Operation..........................................................10 |  |
| Making Average to Pulsed Approximations.........11 |  |
| Evaluation Board Schematic and Artwork........... | 12 |
| Ordering Information............................................13 |  |
| Evaluation Boards............................................13 |  |
| Bill of Materials.................................................13 |  |

## EVALUATION BOARD PHOTOGRAPHS

<!-- image -->

Figure 1. ADPA1120-EVALZ Evaluation Board, Primary Side

<!-- image -->

Figure 2. ADPA1120-EVALZ Evaluation Board, Secondary Side

<!-- image -->

Figure 3. Pulser Board, Primary Side

Figure 4. Pulser Board, Secondary Side

<!-- image -->

Figure 5. ADPA1120-EVALZ Evaluation Board with Extender Board and Pulser Board

<!-- image -->

## HEADER PINOUT

The schematic for the ADPA1120-EVALZ is shown in Figure 10, and the ADPA1120-EVALZ contains two headers, P3 and P4, and Table 1 describes the pinout of these headers.

Table 1. P3 and P4 Header Connections on the ADPA1120-EVALZ

| Header | Header Pin Number | Header Pin Name |
| - | - | - |
| P3 | 3, 5, 7, 9, 10, 11, 12, 13, 14, 15, 17, 19, 21, 22, 23, 24 | GND VGG |
|  | 16, 18, 20 |  |
|  | 4, 6, 8 | Not connected |
|  | 2 | VDET_BIAS |
|  | 1 | VDET |
| P4 | 1, 2, 3, 4, 5, 7, 9, 11, 12, 13, 14, 15, 16, 17, 19, 21 | GND |
|  | 6, 8, 10 | Not connected |
|  | 18 | VDD1_2 |
|  | 20 | VDD3 |
|  | 22 | VDD4 |
|  | 23 | VREF |
|  | 24 | VREF_BIAS |

## INSERTION LOSS OF THE THROUGH CALIBRATION PATH

To calibrate board trace losses, a through calibration path is provided between the J5 and J6 connectors. J5 and J6 must be populated with 2.92mm, (K) RF connectors to use the through calibration path. Figure 6 shows the insertion loss, input return loss, and output return loss of the through calibration path. Table 2 lists the insertion loss of the through path vs. frequency.

Figure 6. Insertion Loss, Input Return Loss, and Output Return Loss vs. Frequency of the Through Calibration Path

<!-- image -->

Table 2. Insertion Loss of Through Calibration Path

| Frequency (GHz) | Insertion Loss (dB) |
| - | - |
| 6 | -0.4 |
| 7 | -0.41 |
| 8 | -0.49 |
| 9 | -0.50 |
| 10 | -0.55 |
| 11 | -0.66 |
| 12 | -0.71 |
| 13 | -0.75 |
| 14 | -0.84 |
| 15 | -0.89 |
| 16 | -0.97 |

## OPERATING THE ADPA1120-EVALZ WITH THE DRAIN BIAS PULSER BOARD

The ADPA1120-EVALZ ships with a drain bias pulser board. A schematic of the pulser board is shown in Figure 7. The pulser board has two primary components. The IRFZ48NSTRLPBF is a 55V, 64A, metal-oxide semiconductor field effect transistor (MOSFET) that switches the drain voltage to the ADPA1120 on and off, and the MIC5021YN is a high-side, negative channel metal-oxide semiconductor (NMOS), static switch driver that controls the MOSFET.

The pulser board plugs into the P3 and P4 headers of ADPA1120EVALZand can be configured to provide a pulsed drain voltage and a negative gate control voltage to control the biasing of the ADPA1120.

Table 3. Pulser Board Connections to the ADPA1120

| Header | Header Pin Number | Header Pin Name |
| - | - | - |
| J1 | Not applicable (BNC connector) | VDD |
| J2 | Not applicable (BNC connector) | SENSE |
| J3 | Not applicable (BNC connector) | VG1 |
| J4 | Not applicable (BNC connector) | PULSE |
| J5 | Not applicable (Subminiature A (SMA) connector) | PULSED_VDD |

Figure 7. Analog Devices, Inc., Pulser Board Schematic

| Header | Header Pin Number | Header Pin Name |
| - | - | - |
| VREFBIAS | Not applicable (surface-mount test point) | VREF_BIAS |
| VREF | Not applicable (surface-mount test point) | VREF |
| VDET | Not applicable (surface-mount test point) | VDET |
| VDETBIAS | Not applicable (surface-mount test point) | VDET_BIAS |
| P1 | 1 2 3, 5, 7, 9, 10, 11, 12, 13, 14, 15, 17, 19, 21, 22, 23, 24 4, 6, 8 | VDET VDETBIAS GND PULSED_VDD |
| P2 | 1, 2, 3, 4, 5, 7, 9, 11, 12, 13, 14, 15, 16, 17, 19, 21 6, 8, 10 18, 20, 22 23 24 | GND VG1 PULSED_VDD VREF VREF_BIAS |

<!-- image -->

<!-- image -->

<!-- image -->

Table 3. Pulser Board Connections to the ADPA1120 (Continued)

## OPERATING THE ADPA1120-EVALZ WITH THE DRAIN BIAS PULSER BOARD

## SETUP

The connections required to use the ADPA1120-EVALZ with the drain bias pulser board are shown in Figure 8. Before applying any bias or signals, plug the pulser board into the extender board and plug the extender board into the ADPA1120-EVALZ as shown in Figure 5. The P1 and P2 headers of the pulser board plug into the J2 and J1 headers of the extender board, and the J3 and J4 headers of the extender board plug into the P3 and P4 headers of the ADPA1120-EVALZ. The extender board is not strictly necessary but does serve the two following benefits:

- Contains a notched out section (the gold strip as shown in Figure 5) where a current clamp can be attached.
- Allows the ADPA1120-EVALZ to be inserted into a temperature chamber while the pulser board remains outside.

All external supply voltages and control signals are applied to the pulser board through the J1 through J4 connectors, which are listed in Table 3.

The gate control voltage applied to the J3 connector passes directly through the pulser board and drives the VGG1-2, VGG3 and VGG4 pins of the ADPA1120. Because the VDD and GND lines carry currents up to 1A, the use of heavy gauge, twisted pair wires is recommended to minimize voltage drops. To observe the pulsed drain voltage (PULSED\_VDD) that drives the VDDx pins of the ADPA1120, connect an oscilloscope to the J5 coaxial connector on the pulser board.

Connect a pulse generator that can generate 0V to 5V pulses with a pulse width of 100µs and a duty cycle of 10% to the J4 connector.

To observe and measure the drain current and the RF output power of the ADPA1120, use a current probe and a pulsed RF power meter. If these methods are not available, make approximations as described in the Making Average to Pulsed Approximations section.

Figure 8. Drain Pulsing Setup

<!-- image -->

## OPERATING THE ADPA1120-EVALZ WITH THE DRAIN BIAS PULSER BOARD

## OPERATION

Take the following steps to power up (unless otherwise stated, all signals are applied to the pulser board):

1. Set the voltage on the J4 connector, PULSE, to 0V.
2. Set the voltage on the J3 connector, VG1, to -4V.
3. Set the voltage on the J1 connector, VDD, to 20V.
4. Turn on the J4 connector, PULSE (0V/5V, 100µs, 10% duty cycle).
5. Increase the voltage on the J3 connector, VG1, between -3V and -1V until the target pulsed quiescent current (I DQ ) is reached (nominally 50mA).
6. Apply the RF input signal to the RFIN connector of the ADPA1120-EVALZ. Trigger the RF source so that the RF is applied only during the time the drain pulse is high.

Take the following steps to power down:

1. Turn off the RF input signal.
2. Set the voltage on the J3 connector, VG1, to -4V.
3. Turn off the J4 connector, PULSE (set to 0V).
4. Set the voltage on the J1 connector, VDD, to 0V.
5. Set the voltage on the J3 connector, VG1, to 0V.

## OPERATING THE ADPA1120-EVALZ WITH A PULSED GATE VOLTAGE

## SETUP

The connections required to use the ADPA1120-EVALZ with the drain bias pulser board are shown in Figure 9. Before applying any bias or signals, plug the pulser board into the extender board and plug the extender board into the ADPA1120-EVALZ as shown in Figure 5. The P1 and P2 headers of the pulser board plug into the J2 and J1 headers of the extender board, and the J3 and J4 headers of the extender board plug into the P3 and P4 headers of the ADPA1120-EVALZ. The extender board is not strictly necessary but does serve the two following benefits:

- Contains a notched out section (the gold strip as shown in Figure 5) where a current clamp can be attached.
- Contains a header on the gate path for inserting a high-sensitivity current probe to measure gate current. Remove the 0 Ω resistor connected in parallel with the header to enable accurate measurement.
- Allows the ADPA1120-EVALZ to be inserted into a temperature chamber while the pulser board remains outside.

All external supply voltages and control signals are applied to the pulser board through the J1 through J4 connectors, which are listed in Table 3.

The gate control voltage applied to the J3 connector passes directly through the pulser board and drives the VGG1-2, VGG3 and VGG4 pins of the ADPA1120. Because the VDD and GND lines carry currents up to 1A, the use of heavy gauge, twisted pair wires is recommended to minimize voltage drops. To observe the pulsed drain voltage (PULSED\_VDD) that drives the VDDx pins of the ADPA1120, connect an oscilloscope to the J5 coaxial connector on the pulser board.

Connect a pulse generator that can generate -4V to -1V pulses with a pulse width of 100µs and a duty cycle of 10% to the J4 connector. If the pulse generator has a 50Ω output impedance, C16 on the ADPA1120-EVALZ evaluation board must be removed. However, if the output impedance of the pulse generator is low impedance, C16 may remain installed.

To observe and measure the drain current and the RF output power of the ADPA1120, use a current probe and a pulsed RF power meter. If these methods are not available, make approximations as described in the Making Average to Pulsed Approximations section.

Figure 9. Gate Pulsing Setup

<!-- image -->

## OPERATING THE ADPA1120-EVALZ WITH A PULSED GATE VOLTAGE

## OPERATION

Take the following steps to power up:

1. Set the voltage on the J1 connector, VDD, to 0V.
2. Set the voltage on the J3 connector, VG1, to -4V.
3. Set VDD to 20V.
4. Turn on the gate voltage pulse (VG1 pulsing between -4V and approximately -3V, 100μs , 10% duty cycle).
5. Set the voltage on the J4 connector, PULSE, to 5V.
6. Fine tune the gate voltage pulse high voltage between -3V and -1V to achieve the desired pulsed I DQ (nominally 50mA) while maintaining the pulse off voltage level at -4V.
7. Apply the RF input signal to the RFIN connector of the ADPA1120-EVALZ. Trigger the RF source so that the RF is applied only during the time the gate pulse is high.

Take the following steps to power down:

1. Turn off the RF signal.
2. Turn off the pulse to VGG (VGG = -4V).
3. Set VDD to 0 V.
4. Increase the pulse to VGG to 0V.

## MAKING AVERAGE TO PULSED APPROXIMATIONS

Instruments that can be triggered are required to measure the RF power, drain current, and power added efficiency (PAE) accurately under pulsed operation. When such instrumentation is not available, use averaging and approximations. The most common approximations involve measuring the average values and then adjusting those values to account for the duty cycle. These approximations can result in errors because of limited measurement bandwidths of instruments and/or the inclusion of on and off transients and/or partial periods in the measurement.

To ensure that partial periods do not contribute significant errors to the measurements, perform averaging over a large number of pulse periods. The results of such approximations can vary with the instruments and settings used. Therefore, experimentation can be necessary to achieve credible and repeatable results. When it is not possible to make pulse triggered measurements, the only pulse connection required is the connection from the pulse generator to the J4 connector of the pulser (see Figure 8).

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 10. ADPA1120-EVALZ Schematic

<!-- image -->

Figure 11. ADPA1120-EVALZ Assembly Drawing (J5 and J6 Not Installed)

<!-- image -->

## ORDERING INFORMATION

## EVALUATION BOARDS

## Table 4. Evaluation Boards

| Models 1 | Description |
| - | - |
| ADPA1120-EVALZ | Evaluation Board |

1 Z = RoHS-Compliant Part.

## BILL OF MATERIALS

## Table 5. Bill of Materials

| Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - |
| C1 | 10nF ceramic capacitors, 16V, 5%, X7R, 0402 | AVX Corporation | 0402YC103JAT2A |
| C3, C5, C10 | 1000pF ceramic capacitors, 50V, 5%, X7R, 0402 | KEMET Corporation | C0402C102J5RACAUTO |
| C16 | 2.2μF ceramic capacitors, 16V, 10%, X7S, 0603, low ESR | TDK | GA3E1X7S1C225K080A C |
| C4 | 100pF ceramic capacitor, 50V, 5%, C0G, 0402 | TDK | C1005NP01H101J050BA |
| C6, C7 | 1pF ceramic capacitors, 25V, ±0.1pF, C0G, 0402 (not installed) | AVX Corporation | 04023A1R0BAT2A |
| J5, J6 | 2.92mm (K) RF connectors, jack, EDGE_LAUNCH (not installed) | Winchester Interconnect | 25-146-1000-92 |
| P3, P4 | Printed circuit board (PCB) connector, surface-mount, 24-position, male header, unshrouded double row ST, 2.54mm pitch | Samtec, Inc. | TSM-112-01-L-DV |
| RFIN, RFOUT | K connectors, jack, EDGE_LAUNCH | Winchester Interconnect | 25-146-1000-92 |
| R1, R16 | 40.2kΩ, surface-mounted device (SMD) resistors, 1%, 1/16W, 0402 | Panasonic | ERJ-2RKF4022X |
| R10, R11, R13 | 3.6Ω SMD resistors, 5%, 1/10W, 0402, AEC-Q200 | Panasonic | ERJ-U02J3R6X |
| U1 | 4.5W (36.5dBm), 8GHz to 12GHz, gallium nitride (GaN) power amplifier | Analog Devices | ADPA1120AEHZ |
| Not Applicable | Aluminum heatsink, 2.51in × 1.91in | Not applicable | Not applicable |

## ORDERING INFORMATION

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->