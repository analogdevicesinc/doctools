<!-- lastmod 2014-12-09 -->
<!-- image -->

## ADM7170ACP-EVALZ/ADM7171ACP-EVALZ/ ADM7172ACP-EVALZ

UG-684

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADM7170, ADM7171, and ADM7172

## GENERAL DESCRIPTION

The ADM7170ACP-EVALZ/ADM7171ACP-EVALZ/ ADM7172ACP-EVALZ is an evaluation board used to demonstrate the functionality of the ADM7170, ADM7171, and ADM7172

linear regulators.

Simple device measurements, such as line and load regulation, dropout, and ground current, can be demonstrated with just a single voltage source, a voltmeter, an ammeter, and load resistors.

For more details about the linear regulators, visit www.analog.com.

## FEATURES

Input voltage range: 2.3 V to 6.5 V

Output current range: 0 mA to 2 A (500 mA for ADM7170, 1 A for ADM7171, 2 A for ADM7172)

Output voltage accuracy: ±0.75% for ADM7170, -0.5%/+1% for ADM7171/ADM7172

Operating temperature range: -40°C to +125°C Output voltage can also be adjusted up with two external resistors from any fixed output voltage option VOUT = VOUT(FIXED) × (1 + R1/R2 )

## EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

12252-001

UG-684

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| General Description......................................................................... | 1 |
| Evaluation Board Photograph......................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Evaluation Board Hardware and Schematic ................................. | 3 |
| Evaluation Board Configurations .............................................. | 3 |
| Output Voltage Measurements ....................................................... | 4 |

## REVISION HISTORY

8/14-Revision 0: Initial Version Line Regulation  ..............................................................................5

Load Regulation ............................................................................5

Dropout Voltage ............................................................................5

Ground Current Measurements ......................................................6

Ground Current Consumption ...................................................6

Ordering Information  .......................................................................7

Bill of Materials  ..............................................................................7

## EVALUATION BOARD HARDWARE AND SCHEMATIC

## EVALUATION BOARD CONFIGURATIONS

The evaluation board comes supplied with different components depending on which version is ordered. Components common to all versions are C1, C2, C3, JP1, and JP2. Resistor R1 and Resistor R2 are used to adjust the output voltage above any fixed voltage option. C4 and R3 are optional components for the noise reduction network.

The output voltage is set by

VOUT = VOUT(FIXED ) × (1 + R1/R2 )

Figure 2 shows the schematic of this evaluation board configuration.

Figure 2. Evaluation Board Schematic

<!-- image -->

Table 1. Evaluation Board Hardware Components

| Component | Function | Description |
| - | - | - |
| U1 | Linear regulator | ADM7170,ADM7171,orADM7172 linear regulator. Component varies depending on the evaluation board type ordered. |
| C1 | Input capacitor | 4.7 μF input bypass capacitor. |
| C2 | Output capacitor | 4.7 μF output capacitor. Required for stability and transient performance. |
| C3 | Soft start capacitor | Set soft start time to limit inrush current. |
| C4 | Noise reduction capacitor | 1 μF, noise reduction network with R3. |
| R1 | Output divider | 45.3 kΩ, sets output voltage to 3.0V with R2. |
| R2 | Output divider | 30.1 kΩ, sets output voltage to 3.0V with R1. |
| R3 | Noise Reduction resistor | 3.01 kΩ, noise reduction network with C4. |
| JP1 | Jumper | Connects EN to VIN for automatic startup. |
| JP2 | Jumper | Connects SENSE pin to output for fixed output options. |

12252-002

## OUTPUT VOLTAGE MEASUREMENTS

Figure 3. Output Voltage Measurement

<!-- image -->

Figure 3 show how the evaluation board can be connected to a voltage source and a voltmeter for basic output voltage accuracy measurements. A resistor can be used as the load for the regulator. Ensure that the resistor has a power rating adequate to handle the power expected to be dissipated across it. An electronic load can also be used as an alternative. Ensure that the voltage source can supply enough current for the expected load levels.

Use the following steps to connect to a voltage source and voltmeter:

1. Connect the negative terminal (-) of the voltage source to one of the GND pads on the evaluation board.
2. Connect the positive terminal (+) of the voltage source to the VIN pad of the evaluation board.
3. Connect a load between the VOUT pad and one of the GND pads.
4. Connect the negative terminal (-) of the voltmeter to one of the GND pads.
5. Connect the positive terminal (+) of the voltmeter to the VOUT pad.

The voltage source can now be turned on. If JP1 is inserted (connecting EN to VIN for automatic startup), the regulator powers up.

If the load current is large, the user needs to connect the voltmeter as close as possible to the output capacitor to reduce the effects of IR drops.

12252-003

## LINE REGULATION

For line regulation measurements, the regulator's output is monitored while its input is varied. For good line regulation, the output must change as little as possible with varying input levels. To ensure that the device is not in dropout during this measurement, VIN must be varied between VOUTNOM + 0.5 V (or 2.3 V, whichever is greater) and VINMAX. For example, for an ADM7170/ADM7171/ADM7172 with fixed 2.5 V output, VIN needs to be varied between 3.0 V and 6.5 V . This measurement can be repeated under different load conditions. Figure 4 shows the typical line regulation performance of an ADM7170/ ADM7171/ADM7172 with fixed 2.5 V output.

Figure 4. Output Voltage vs. Input Voltage

<!-- image -->

## LOAD REGULATION

For load regulation measurements, the regulator's output is monitored while the load is varied. For good load regulation, the output must change as little as possible with varying load. The input voltage must be held constant during this measurement. The load current can be varied from 0 mA to 2 A. Figure 5 shows the typical load regulation performance of an ADM7170/ ADM7171/ADM7172 with fixed 2.5 V output for an input

voltage of 3.0 V .

Figure 5. Output Voltage vs. Load Current

<!-- image -->

## DROPOUT VOLTAGE

Dropout voltage can be measured using the configuration shown in Figure 3. Dropout voltage is defined as the input-to-output voltage differential when the input voltage is set to the nominal output voltage. This applies only for output voltages greater than 2.3 V. Dropout voltage increases with larger loads. For more accurate measurements, a second voltmeter can be used to monitor the input voltage across the input capacitor. The input supply voltage may need to be adjusted to account for IR drops, especially if large load currents are used. Figure 6 shows a typical curve of dropout voltage measurements with different load currents.

Figure 6. Dropout Voltage vs. Load Current

<!-- image -->

## GROUND CURRENT MEASUREMENTS

Figure 7. Ground Current Measurement

<!-- image -->

Figure 7 shows how the evaluation board can be connected to a voltage source and an ammeter for ground current measurements. A resistor can be used as the load for the regulator. Ensure that the resistor has a power rating adequate to handle the power expected to be dissipated across it. An electronic load can be used as an alternative. Ensure that the voltage source used can supply enough current for the expected load levels.

Use the following steps to connect to a voltage source and ammeter:

1. Connect the positive terminal (+) of the voltage source to the VIN pad on the evaluation board.
2. Connect the positive terminal (+) of the ammeter to one of the GND pads of the evaluation board.
3. Connect the negative terminal (-) of the ammeter to the negative (-) terminal of the voltage source.
4. Connect a load between the negative (-) terminal of the voltage source and the VOUT pad of the evaluation board.

The voltage source can now be turned on. If JP1 is inserted (connecting EN to VIN for automatic startup), the regulator powers up.

## GROUND CURRENT CONSUMPTION

Ground current measurements can determine how much current the internal circuits of the regulator are consuming while the circuits perform the regulation function. To be efficient, the regulator needs to consume as little current as possible.

Typically, the regulator uses the maximum current when supplying its largest load level (2 A). Figure 8 shows the typical ground current consumption for various load levels at an input voltage of 3.0 V for an output voltage of 2.5 V .

Figure 8. Ground Current vs. Load Current

<!-- image -->

When the device is disabled (EN = GND), the ground current drops to less than 3 µA.

## ADM7170ACP-EVALZ/ADM7171ACP-EVALZ/ADM7172ACP-EVALZ User Guide

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2.

| Qty | Reference Designator | Description | Manufacturer/Vendor | Vendor Part Number |
| - | - | - | - | - |
| 1 | U1 | ADM7170,ADM7171,orADM7172 linear regulator | Analog Devices, Inc. | ADM7170ACP, ADM7170ACP, or ADM7170ACP |
| 2 | C1, C2 | Capacitor, MLCC, 4.7 μF, 16 V, 0805, X5R | Murata (or equivalent) |  |
| 1 | C3 | Capacitor, MLCC, 0805 case |  |  |
| 1 | C4 | Capacitor, MLCC, 1 μF, 16 V, 0805, X5R | Murata (or equivalent) |  |
| 2 | JP1, JP2 | Header, single, STR, 2 pins | Sullins Connector Solutions | PEC02SAAN |
| 1 | R1 | 45.3 kΩ, resistor, 1%, 0603 case |  | CRCW0603xxxxF |
| 1 | R2 | 30.1 kΩ, resistor, 1%, 0603 case |  |  |
| 1 | R3 | 3.01 kΩ, resistor, 1%, 0603 case |  |  |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014  Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks are the property  of their respective owners. UG12252-0-8/14(0)

<!-- image -->