<!-- lastmod 2015-04-22 -->
<!-- image -->

## ADP2230CP-EVALZ User Guide

UG-738

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADP2230 Dual 2 MHz, 800 mA, Synchronous, Low Quiescent Current Buck Regulator

## FEATURES

Input voltage range: 2.3 V to 6.5 V Adjustable output voltage range: 0.8 V to 6 V Up to 94% efficiency Low quiescent current of 15 µA for both channels in power saving mode (PSM) Low shutdown current: 0.1 μA (typical) 100% duty cycle for low dropout operation SYNC pin switching frequency options 2 MHz fixed pulse-width modulation (PWM) mode 2 MHz PSM/PWM automatic transitioning mode External clock synchronization from 1.5 MHz to 2.5 MHz Enable input with precision thresholds for each output 180° phase shifted PWM outputs for minimum VIN ripple Current-limit and thermal shutdown (TSD) protection Quick output discharge (QOD) 10-lead, 3 mm × 3 mm × 0.75 mm LFCSP package

Operating temperature range: -40°C to +85°C

## EVALUATION BOARD PHOTOGRAPH

<!-- image -->

12499-001

[Figure 1. ADP2230CP-EVALZ](http://www.analog.com/ADP2230?doc=ADP2230CP-EVALZ_UG-738.pdf)

## GENERAL DESCRIPTION

The ADP2230 evaluation board aids in rapid testing of the performance of the ADP2230. The evaluation board ships with the adjustable output option, which allows testing to be performed on multiple output voltages. The board comes preconfigured with one output set to 1.2 V and one output set to 3.3 V . T o adjust the output, replace the set feedback resistors on the evaluation board.

For more information about the ADP2230 dual buck converter, see the ADP2230 data sheet.

## UG-738

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| General Description......................................................................... 1 |
| Evaluation Board Photograph......................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware and Schematic ................................. 3 |
| Evaluation Board Configurations .............................................. 3 |
| Output Voltage Measurements ....................................................... 4 |

## REVISION HISTORY

4/15-Revision 0: Initial Version

| Line Regulation..............................................................................5 |
| - |
| Load Regulation ............................................................................5 |
| PCB Layout Considerations.............................................................6 |
| Ordering Information.......................................................................7 |
| Bill of Materials..............................................................................7 |

Bill of Materials  ..............................................................................7

## EVALUATION BOARD HARDWARE AND SCHEMATIC

## EVALUATION BOARD CONFIGURATIONS

The ADP2230 evaluation board comes preset with two different output voltages. VOUT1 is set to 1.2 V and VOUT2 is set to 3.3 V . Change R1 to R4 to select different voltages. Figure 2 shows the evaluation board configuration.

Set the output voltages according to the following equations:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where VFB = 0.8 V (typical).

## Table 1. Evaluation Board Hardware Components

| Component | Function | Description |
| - | - | - |
| U1 | Dual buck IC | ADP2230 dual buck regulator |
| C1, C6 | Input capacitor | 10 µF input bypass capacitor, 1206 case |
| C2, C3 | Output capacitors | 10 µF output capacitors, 0805 case; required for stability and transient performance |
| C4, C5 | Output capacitors | Extra pads for additional output capacitance if desired, 1206 case; do not install by default |
| L1, L2 | Inductors | 2.2 µH inductors for buck regulators |
| R1, R2, R3, R4 | Setpoint resistors | Select R1 through R4 to set output voltages, 0603 case |
| R5, R6, R7, R8 | Resistors | Precision enable conditioning resistors, 0603 case; do not leave enable pins floating |

Figure 2. ADP2230 Evaluation Board Schematic

<!-- image -->

## OUTPUT VOLTAGE MEASUREMENTS

Figure 3. Output Voltage Measurement Setup

<!-- image -->

Figure 3 shows the ADP2230 evaluation board connected to a voltage source and voltmeters for basic output voltage accuracy measurements. Use resistors as the load for the regulator. Ensure that the resistors have a power rating adequate for handling the power expected to be dissipated across them. An electronic load can also be used as an alternative. In addition, ensure that the voltage source can supply enough current for the expected load levels. Follow these steps to connect to a voltage source and monitor output voltages:

1. Connect the negative (-) terminal of the voltage source to one of the GND pads on the evaluation board.
2. Connect the positive (+) terminal of the voltage source to the VIN pad on the evaluation board.
3. Connect a load between the VOUT1 pad and the GND pad and between the VOUT2 pad and the GND pad.
4. Connect the negative (-) terminals of the voltmeters or oscilloscopes to one of the GND pads.
5. Connect the positive (+) terminals of the voltmeters or oscilloscopes to VOUT1 and VOUT2.
6. Drive EN1 and EN2 high by connecting a jumper to enable the channel.
7. Drive SYNC high to force the device to operate in 2 MHz fixed PWM mode. Drive SYNC low to force the device to operate in 2 MHz PSM/PWM automatic transitioning mode. Apply an external clock between 1.5 MHz and 2.5 MHz to the SYNC pin to synchronize the ADP2230 switching to the applied external clock. Do not leave the SYNC pin floating.
8. Turn the voltage source on.

## LINE REGULATION

For line regulation measurements, the regulator outputs are monitored at the same time the regulator input is varied. For good line regulation, the outputs must change as little as possible with varying input levels. This measurement can be repeated under different load conditions. Figure 4 and Figure 5 show the typical line regulation performance of the ADP2230 1.2 V and 3.3 V outputs, respectively.

Figure 4. Line Regulation, VOUT = 1.2 V, Different Loads

<!-- image -->

Figure 5. Line Regulation, VOUT = 3.3 V, Different Loads

<!-- image -->

## LOAD REGULATION

For load regulation measurements, the regulator outputs are monitored at the same time the loads are varied. For good load regulation, the outputs must change as little as possible with varying loads. The input voltage must be held constant during this measurement. Vary the load currents from 0 mA to 800 mA per output. Figure 6 and Figure 7 show the typical load regulation performance of the ADP2230 1.2 V and 3.3 V outputs, respectively, in both PWM and auto modes.

Figure 6. Load Regulation, VOUT = 1.2 V

<!-- image -->

Figure 7. Load Regulation, VOUT = 3.3 V

<!-- image -->

## PCB LAYOUT CONSIDERATIONS

For high efficiency, good regulation, and stability with the ADP2230, a well designed printed circuit board (PCB) is required. Poor layout may affect the ADP2230 buck performance, causing electromagnetic interference (EMI), poor electromagnetic compatibility (EMC), ground bounce, and voltage losses.

To improve heat dissipation from the package, increase the amount of copper attached to the pins of the ADP2230.

Use the following guidelines when designing PCBs:

- Keep the low effective series resistance (ESR) input and output capacitors, C1 to C6, and the inductors, L1 and L2, as close as possible to the ADP2230. Avoid long trace lengths from the device to the capacitors because they add series inductance and may cause instability or increased ripple.
- Route the output voltage path away from the inductor and the SWx node to minimize noise and magnetic interference.
- Keep high current traces as short and as wide as possible.
- To prevent radiated noise injection, avoid routing high impedance traces near any node connected to SWx or near the inductor.
- Use a ground plane with several vias connected to the component side ground to reduce noise interference on sensitive circuit nodes.
- Use 0402 or 0603 capacitors to achieve the smallest possible footprint solution where board area is limited.

12499-008

Figure 8. PCB Layout, Top

<!-- image -->

12499-009

Figure 9. PCB Layout, Bottom

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2.

| Qty | Reference Designator | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 1 | U1 | ADP2230 dual, synchronous, 2MHzbuck | Analog Devices, Inc. | ADP2230ACPZ-R7 |
| 2 | C1, C6 | Capacitor, 10 µF, 16V, 1206 | Murata | GRM31CR61C106KA88L |
| 2 | C2, C3 | Capacitor, 10 µF, 16V, 0805 | Murata | GRM21BR61C106KE15 |
| 2 | C4, C5 | Capacitor-do not install | Not applicable | Not applicable |
| 2 | L1, L2 | Inductor, 2.2 µH, 1.35 A | Coilcraft | XFL3012-222MEB |
| 1 | R1 | Resistor, 499 kΩ, ±1%, 0603 | Vishay Dale | CRCW0603499KFKEA |
| 1 | R2 | Resistor, 1 MΩ, ±1%, 0603 | Vishay Dale | CRCW06031M00FKEA |
| 1 | R3 | Resistor, 432 kΩ, ±1%, 0603 | Vishay Dale | CRCW0603432KFKEA |
| 1 | R4 | Resistor, 137 kΩ, ±1%, 0603 | Vishay Dale | CRCW0603137KFKEA |
| 1 | R5 | Resistor, 1.82 MΩ, ±1%, 0603 | Vishay Dale | CRCW06031M82FKEA |
| 1 | R6 | Resistor, 10 MΩ, ±1%, 0603 | Vishay Dale | CRCW060310M0FKEA |
| 1 | R7 | Resistor, 0 Ω, ±1%, 0603 | Vishay Dale | WSL0603R0100FEA |
| 1 | R8 | Resistor-do not install | Not applicable | Not applicable |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG12499-0-4/15(0)

<!-- image -->