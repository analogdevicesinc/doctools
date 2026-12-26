<!-- lastmod 2017-04-11 -->
<!-- image -->

## ADP2360CP-EVALZ User Guide

UG-930

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADP2360 DC-to-DC Switching Regulator

## FEATURES

Input voltage range: 4.5 V to 60 V Output voltage: 3.3 V Power good output

## EVALUATION KIT CONTENTS

[ADP2360CP-EVALZ evaluation board](http://www.analog.com/EVAL-ADP2360?doc=ADP2360CP-EVALZ-UG-930.pdf)

## ADDITIONAL EQUIPMENT NEEDED

DC power supply Multimeters for voltage and current measurements

Electronic load (ELOAD) or resistive load

## GENERAL DESCRIPTION

The ADP2360CP-EVALZ evaluation board demonstrates the functionality of the ADP2360 dc-to-dc converter.

Use this evaluation board to evaluate simple device measurements, such as line regulation, load regulation, and efficiency. The evaluation board provides a power-good output and other features, such as soft start time. The maximum inductor current can be modified by changing component values.

Full specifications for the ADP2360 dc-to-dc converter are available in the product data sheet, which should be consulted in conjunction with this user guide when working with the evaluation board.

## EVALUATION BOARD

<!-- image -->

14190-001

Figure 1. ADP2360CP-EVALZ LFCSP Evaluation Board

## UG-930

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Additional Equipment Needed....................................................... 1 |
| General Description......................................................................... 1 |
| Evaluation Board .............................................................................. 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware............................................................ 3 |
| Measurement Setup.......................................................................... 4 |

## REVISION HISTORY

## 4 /2017-Rev. 0 to Rev. A

Changes to Features Section, Additional Equipment Needed

Section, and General Description Section .................................... 1

Changes to Evaluation Board Hardware Section ......................... 3

Changed Evaluation Board Schematic Section to Evaluation

Board Schematic and Artwork Section ......................................... 6

Moved Figure 7 ................................................................................. 6

Deleted Evaluation Board Layout Section  ..................................... 7

Changes to Bill of Materials Section and Table 2 ......................... 8

5/2016-Revision 0: Initial Version

| Output Voltage Measurements........................................................5 |
| - |
| Line Regulation..............................................................................5 |
| Load Regulation ............................................................................5 |
| Efficiency........................................................................................5 |
| Evaluation Board Schematic and Artwork.....................................6 |
| Ordering Information.......................................................................8 |
| Bill of Materials..............................................................................8 |

Bill of Materials  ..............................................................................8

## EVALUATION BOARD HARDWARE

The evaluation board is configured to provide a 3.3 V output from a 4.5 V to 60 V input. Table 2 lists the components for the ADP2360CP-EVALZ evaluation board. Table 1 lists the evaluation board functions and descriptions.

Table 1. Evaluation Board Function Descriptions

| Jumper/ConnectorMnemonic | Description |
| - | - |
| VIN | Power supply to the ADP2360.This connector can be connected to a supply between 4.5V and 60 V. |
| VOUT | Output from the ADP2360.The output voltage is 3.3V in the default configuration. |
| GND1, GND2 | Ground. |
| EN | Precision enable. The EN pin is compared to an internal precision reference to enable the regulator output. Connect this jumper to the on position to turn on the regulator. Connect this jumper to the off position or remove this jumper to turn the regulator off (an internal pull-down is present in the ADP2360). An external enable can be connected to the center pin. |
| PG | Power-good output.This pin is anopen-drain, power-good indicator and is pulled uptoVINbythePGresistor. As a 22 MΩresistor pulls up the PG pin, a high impedance meter is required for accurate measurement. This resistor value is selected to minimize power when the device is not enabled. |
| SW | Switch node. This node allows the switching waveform to be viewed on an oscilloscope. |

The evaluation board allows the end user to customize the design including modification of the soft start and peak current settings; refer to the ADP2360 data sheet to obtain alternative component values.

Figure 2 outlines the evaluation board features available to the user.

14190-002

Figure 2. Evaluation Board Features

<!-- image -->

## MEASUREMENT SETUP

The setup in Figure 3 is suggested for evaluating the device. For efficiency measurements, an additional voltmeter connected between GND1 and VIN is preferred to ensure that the voltage is measured as close to the device as possible and to eliminate voltage drop from the power lead impedance.

14190-003

Figure 3. Measurement Setup

<!-- image -->

## OUTPUT VOLTAGE MEASUREMENTS

For basic output voltage accuracy measurements, connect the evaluation board to a voltage source and a voltmeter. Use a resistor or an electronic load as the load for the regulator.

When using a resistive load, ensure that the resistor has an adequate power rating to handle the expected power dissipation. Ensure that the voltage source can supply up to 500 mA.

Complete the following steps to connect to a voltage source and voltmeter:

1. Connect the negative (-) terminal of the voltage source to the GND1 terminal.
2. Connect the positive (+) terminal of the voltage source to the VIN terminal.
3. Connect a load between the VOUT terminal and the GND1 terminal.
4. Connect the voltmeter in parallel with the load resistor.

Turn the voltage source on and move the EN jumper to the on position.

If long power leads are used from the power supply, especially at higher loads, connect a large capacitor (5000 μF or more) across the VIN terminal to prevent losses from lead inductance. Measure the input voltage at these terminals or use a power supply with a 4-wire supply and sense arrangement.

## LINE REGULATION

For line regulation measurements, monitor the regulator output while its input is varied. For good line regulation, the output must change as little as possible with varying input levels. It is possible to repeat this measurement under different load conditions. During line regulation tests, keep the power supply leads short and remove any additional input capacitor. Figure 4 shows the typical line regulation performance of the ADP2360 at both the output and feedback pins.

Figure 4. Line Regulation, VOUT = 3.3 V Fixed, RITH = 0 Ω, Load= 10 mA

<!-- image -->

## LOAD REGULATION

For load regulation measurements, monitor the regulator output while the load is varied. For good load regulation, the output must change as little as possible with varying loads. The input voltage must be held constant during this measurement. Keep power leads short during this test and use a power supply with remote sense.

## EFFICIENCY

For efficiency measurements, monitor the regulator input and output while the load is varied. The input voltage must be held constant during this measurement. Keep power leads short during this test and use a power supply with remote sense. Connect ammeters in series with the input and output. Connect voltmeters to the printed circuit board (PCB) side of the ammeter and measure the voltage across the input and output terminals. For the best results, measure the voltage across the input and output capacitors. If possible, particularly at low currents, trigger the meters simultaneously and set to average readings for a period of a few hundred milliseconds or more. Averaging the readings removes the switching ripple and skip mode effects. Figure 5 shows typical efficiency curves.

Figure 5. Efficiency vs. Load, VOUT = 3.3 V Fixed, RITH = 0 Ω, TA = 25°C

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 6. Evaluation Board Schematic for the ADP2360

<!-- image -->

Figure 7. PCB Top Copper Layer

<!-- image -->

Figure 8. PCB Bottom Copper Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

N/A in Table 2 means not applicable.

Table 2.

| Reference Designator | Package | Description | Value | Tolerance | Voltage | Part Number | Manufacturer |
| - | - | - | - | - | - | - | - |
| U1 | LFCSP | ADP2360 LFCSP | ADP2360 | N/A | Adjustable | ADP2360ACPZ-R7 | Analog Devices, Inc. |
| COUT | 2220 | Output capacitor | 10 μF | 10% | 50V | GRM32ER71H106KA12L | Murata |
| L1 | WE-TPC | Inductor | 100 μH | 30% | N/A | 744043101 | Würth |
| RFB1 | 0805 | Top feedback resistor | 357 kΩ | 1% | N/A | N/A | N/A |
| RFB2 | 0805 | Bottomfeedback resistor | 115 kΩ | 1% | N/A | N/A | N/A |
| RITH | 0805 | Maximuminductor current selection resistor | 0Ω | 1% | N/A | N/A | N/A |
| RPG | 0805 | Power-good resistor | 22MΩ | 1% | N/A | N/A | N/A |
| CIN | 2220 | Input capacitor | 10 μF | 20% | 100V | C5750X7S2A106M230KB | TDK |
| CFF | 0603 | Feedforward capacitor | 10 pF | 5% | 50V | GRM1885C1H100JA01D | Murata |
| CSS | 0603 | Soft start capacitor | 10 nF | 10% | 50V | GRM188R71H103KA01D | Murata |
| VIN,VOUT,GND1, GND2,EN,PG | N/A | Pin headers | N/A | N/A | N/A | N/A | N/A |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device .  Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2016-2017 Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks  are  the  property  of  their  respective  owners. UG14190-0-4/17(A)

<!-- image -->