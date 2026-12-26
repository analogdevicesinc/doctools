<!-- lastmod 2016-01-27 -->
<!-- image -->

## ADP2387-EVALZ User Guide UG-786

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADP2387 20 V, 6 A Synchronous, Step-Down, DC-to-DC Regulator

## FEATURES

Input voltage: 4.5 V to 20 V ±1% output voltage accuracy Integrated MOSFET: 44 mΩ typical/11 mΩ typical Continuous output current: 6 A Programmable current-limit threshold Programmable switching frequency: 200 kHz to 1.4 MHz Precision enable and power good External compensation Internal soft start with external adjustable option Startup into a precharged output

## GENERAL DESCRIPTION

The ADP2387-EVALZ evaluation board is a complete 6 A, 20 V , step-down regulator solution that allows users to evaluate the performance of the ADP2387 with a near ideal printed circuit board (PCB) layout.

The programmable current-limit function allows the inductor to be optimized by output current. The peak current-limit threshold is preset to 9 A to ensure the 6 A output current capability.

The switching frequency can be programmed between 200 kHz and 1.4 MHz, which provides the possibility for a stackable multiphase power solution.

The output of the ADP2387-EVALZ evaluation board is preset to 3.3 V , and the switching frequency is set to 600 kHz. Different output voltage settings can be achieved by changing the appropriate passive components. The ambient temperature operating range is -40°C to +85°C.

Full details on the ADP2387 regulator are provided in the ADP2387 data sheet, available from Analog Devices, Inc., which should be consulted in conjunction with this user guide when working with this evaluation board.

## EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

12862-006

## UG-786

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| General Description......................................................................... | 1 |
| Evaluation Board Photograph......................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Using the Evaluation Board............................................................. | 3 |
| Powering Up.................................................................................. | 3 |
| Measuring Evaluation Board Performance .................................. | 3 |

## REVISION HISTORY

1/16-Revision A: Initial Version

| Modifying the Board.....................................................................4 |
| - |
| Evaluation Board Schematic and Artwork.....................................5 |
| Schematic........................................................................................5 |
| PCB Layout ....................................................................................6 |
| Ordering Information.......................................................................7 |
| Bill of Materials..............................................................................7 |

## USING THE EVALUATION BOARD POWERING UP

The ADP2387-EVALZ evaluation board is supplied fully assembled and tested. Before applying power to the evaluation board, follow the procedures in this section.

## Jumper J5 (Enable)

Use one of the following methods to enable or to disable the regulator:

-  To enable the regulator, short the middle pin of J5, EN, to high.
-  To disable the regulator, short the middle pin of J5, EN, to GND.

## Input Power Source

If the input power source includes a current meter, use that meter to monitor the input current. Connect the positive terminal of the power source to J6 (VIN) of the evaluation board, and the negative terminal of the power source to J13 (GND) of the evaluation board.

If the power source does not include a current meter, connect a current meter in series with the input source voltage. Connect the positive lead (+) of the power source to the positive (+) ammeter terminal, the negative lead (-) of the power source to J13 (GND), and the negative lead (-) of the ammeter to J6 (VIN).

## Output Load

Before connecting the load, ensure that the board is turned off. Connect an electronic load or resistor to set the load current.

Connect the positive terminal of the load to J9 (VOUT) of the evaluation board and connect the negative terminal of the load to J12 (GND).

## Input and Output Voltmeter

Measure the input and output voltages using voltmeters. Make sure that the voltmeters are connected to the appropriate terminals of the evaluation board and not to the load or power source. If the voltmeters are not connected directly to the evaluation board, the measured voltages are incorrect due to the voltage drop across the leads and/or connections between the evaluation board, the power source, and/or the load.

To measure the input voltage, connect the positive terminal of the voltmeter to J7 (VIN\_SENSE) and the negative terminal to J11 (GND\_SENSE). Likewise, to measure the output voltage, connect the positive terminal of the voltmeter to J8 (VOUT\_SENSE) and the negative terminal to J14 (GND\_SENSE).

## Turning On the Evaluation Board

When the power source and load are connected to the evaluation board, it can be powered for operation.

Perform the following steps to turn on the board:

1. Ensure that the power source voltage is &gt;4.5 V and &lt;20 V .
2. Ensure that EN is high, and monitor the output voltage.
3. Turn on the load, check that it is drawing the proper load current, and verify that the output voltage maintains its regulation.

## MEASURING EVALUATION BOARD PERFORMANCE

## Measuring the Switching Waveform

To observe the switching waveform with an oscilloscope, place the oscilloscope probe tip at Test Point J10 (SW) with the probe ground at J2 (GND). Set the scope to dc with the appropriate voltage and time divisions. The switching waveform limits alternate approximately between 0 V and the input voltage.

## Measuring Load Regulation

Test the load regulation by observing the change in the output voltage with increasing output load current. To minimize the voltage drop, use short low resistance wires.

## Measuring Line Regulation

Vary the input voltage and examine the change in the output voltage with a fixed output current.

## Line Transient Response

Generate a step input voltage change and observe the behavior of the output voltage using an oscilloscope.

## Load Transient Response

Generate a load current transient at the output and observe the output voltage response using an oscilloscope. Attach the current probe to the wire between the output and the load to capture the current transient waveform.

## Measuring Efficiency

The efficiency (η) is measured by comparing the input power with the output power.

<!-- formula-not-decoded -->

Measure the input and output voltages as close as possible to the input and output capacitors to reduce the effect of voltage drop.

## Measuring Inductor Current

Measure the inductor current by removing one end of the inductor from its pad and connecting a current loop in series. A current probe can be connected onto this wire.

## Measuring Output Voltage Ripple

To observe the output voltage ripple, place the oscilloscope probe across the output capacitor with the probe ground lead connected to the negative (-) capacitor terminal and the probe tip placed at the positive (+) capacitor terminal. Set the oscilloscope to ac, 10 mV/division, 2 µs/division time base, and 20 MHz bandwidth.

A standard oscilloscope probe has a long wire ground clip. For high frequency measurements, this ground clip picks up high frequency noise and injects it into the measured output ripple. Figure 2 shows an easy way to measure the output ripple properly. Remove the oscilloscope probe sheath and wrap an unshielded wire around the oscilloscope probe. By keeping the ground length of the oscilloscope probe as short as possible, the true ripple can be measured.

12862-007

Figure 2. Measuring Output Voltage Ripple

<!-- image -->

## MODIFYING THE BOARD

To modify the ADP2387 evaluation board configuration, unsolder and/or replace or remove the appropriate passive components or jumpers on the board.

## Changing the Output Voltages

The output voltage set points of the ADP2387 can be changed by replacing the R8 and R6 resistors with the resistor values shown in Table 1.

## Table 1. Resistive Divider for Various Output Voltages

| VOUT(V) | R8, ±1%(kΩ) | R6, ±1%(kΩ) |
| - | - | - |
| 1.0 | 10 | 15 |
| 1.2 | 10 | 10 |
| 1.5 | 15 | 10 |
| 1.8 | 20 | 10 |
| 2.5 | 47.5 | 15 |
| 3.3 | 10 | 2.21 |
| 5.0 | 22 | 3 |

To limit output voltage accuracy degradation due to the FB pin bias current (0.1 µA maximum) to less than 0.5% (maximum), ensure that the bottom divider string resistor, R6, is less than 30 kΩ.

The value of the top resistor (R8) is calculated using the following equation:

<!-- formula-not-decoded -->

When the output voltage is changed, the values of the inductor (L1), the output capacitors (C9, C10, and C11), and the compensation components (R7, C2, and C3) must be recalculated and changed to ensure stable operation (see the ADP2387 data sheet for details on external component selection).

## Changing the Switching Frequency

The switching frequency (fSW) set point can be changed by replacing the R5 resistor with a different value, as shown in the following equation:

<!-- formula-not-decoded -->

A 215 kΩ resistor sets the frequency to 300 kHz, and a 100 kΩ resistor sets the frequency to 600 kHz.

When the switching frequency is changed, the values of the inductor (L1), the output capacitors (C9, C10, and C11), and the compensation networks (R7, C2, and C3) must be recalculated and changed for stable operation (see the ADP2387 data sheet for details on external component selection).

## Changing the Soft Start Time

The soft start time of the ADP2387 on the evaluation board is programmed to 4 ms.

To change the soft start time (tSS), replace the C1 capacitor value using the following equation:

<!-- formula-not-decoded -->

## Changing the Peak Current-Limit Threshold

The peak current-limit threshold of ADP2387 can be changed by replacing the R4 resistor with a different value, as shown in the following equation:

<!-- formula-not-decoded -->

A 44.2 kΩ resistor sets the current-limit threshold to 9.2 A, a 66.5 kΩ resistor sets the current-limit threshold to 6.1 A, and a 133 kΩ resistor sets the current-limit threshold to 2.9 A.

By programming the peak current-limit threshold at different levels, the value and size of the inductor (L1) can be optimized based on actual applications.

## EVALUATION BOARD SCHEMATIC AND ARTWORK SCHEMATIC

Figure 3. Evaluation Board Schematic for the ADP2387

<!-- image -->

## UG-786

## PCB LAYOUT

Figure 4. Layer 1, Component Side

<!-- image -->

Figure 5. Layer 3, Power Plane

<!-- image -->

12862-004

Figure 6. Layer 2, Ground Plane

<!-- image -->

12862-005

Figure 7. Layer 4, Bottom Side

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 2.

| Qty | Reference Designator | Description | Part |
| - | - | - | - |
| 1 1 1 2 1 1 2 1 1 1 1 4 2 1 2 1 1 | C1 C2 C3 C4, C12 C5 C6 C7, C8 C9 C10 C11 L1 R1, R3, R9, R10 R2, R5 R6 R4, R7 R8 U1 | 22 nF, 16 V, capacitor, 0603 4.7 pF, 50 V, capacitor, 0603 1200 pF, 50 V, capacitor, 0603 Optional, capacitor, 0603 1 µF, 16 V, capacitor, 0603 0.1 µF, 16 V, capacitor, 0603 10 µF, 25 V, capacitor, 1206 47 µF, 6.3 V, capacitor, 1210 100 µF, 6.3 V, capacitor, 1210 Optional, capacitor, 1210 Inductor, FDVE1040, L = 2.2 µH, I RAT = 11.4 A, DCR = 6.1mΩ Optional, resistor, 0603 100 kΩ, 1%, resistor, 0603 2.21 kΩ, 1%, resistor, 0603 44.2 kΩ, 1%, resistor, 0603 10 kΩ, 1%, resistor, 0603 20 V, 6 A, synchronous, step-down regulator, 24-lead, LFCSP_WQ, | Number/Vendor GRM188R71C223KA01D/Murata GRM1885C1H4R7CZ01D/Murata GRM188R71H122KA01D/Murata Optional/Murata GRM188R61C105KA93D/Murata GRM188R71C104KA01D/Murata GRM31CR61E106MA12L/Murata GRM32ER70J476KE19L/Murata GRM32ER60J107ME20L/Murata Optional/Murata FDVE1040-2R2M/Toko Optional/Vishay Dale CRCW0603100KFKEA/Vishay Dale CRCW06032K21FKEA/Vishay Dale CRCW060344K2FKEA/Vishay Dale CRCW060310K0FKEA/Vishay Dale ADP2387/Analog Devices, Inc. |

UG-786

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014-2016 Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks  are  the  property  of  their  respective  owners. UG12862-0-1/16(A)

<!-- image -->