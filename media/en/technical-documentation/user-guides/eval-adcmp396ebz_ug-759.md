<!-- lastmod 2015-03-26 -->
<!-- image -->

## EVAL-ADCMP396EBZ User Guide UG-759

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for ADCMP396 Quad Comparator with Accurate Reference Output

## DEVICE DESCRIPTION

The ADCMP396 is a quad rail-to-rail input low power comparator suitable for general-purpose applications. The ADCMP396 consumes only 41.61 µA of supply current making it ideal for battery-powered systems.

The ADCMP396 has a common-mode input range of 200 mV beyond rails, a typical offset voltage of 1 mV across the full common-mode range, and an undervoltage lockout (UVLO) monitor. In addition, the design of the comparator allows a defined output state upon power-up, it generates a logic low output while the supply is still below the UVLO threshold.

The ADCMP396 incorporates a 1 V ± 0.9% buffered reference voltage over line, load, and temperature.

## FEATURES

Positive and negative voltage monitoring LED indicated voltage output status Test points for easy probing

## PACKAGE CONTENTS

[EVAL-ADCMP396EBZ evaluation board](http://www.analog.com/ADCMP396?doc=EVAL-ADCMP396EBZ_UG-759.pdf)

## EVALUATION BOARD DESCRIPTION

The EVAL-ADCMP396EBZ features accurate positive and negative voltage monitoring with 0.9% accuracy. The evaluation board uses LEDs to indicate an overvoltage or undervoltage event in both positive and negative voltage being monitored.

## EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Package Contents.............................................................................. 1 |
| Evaluation Board Description......................................................... 1 |
| Device Description........................................................................... 1 |
| Evaluation Board Photograph......................................................... 1 |
| Revision History ............................................................................... 2 |

Evaluation Board Hardware ............................................................ 3

## REVISION HISTORY

12/14-Revision 0: Initial Version

| Positive and Negative Voltage Monitoring.................................3 |
| - |
| Positive and Negative Voltage Monitoring Example ................4 |
| Switch, Jumper, LED, and Connector Functions ......................5 |
| Evaluation Board Overview.............................................................6 |
| Evaluation Board Schematic and Artwork.....................................7 |
| Ordering Information.......................................................................9 |

Bill of Materials  ..............................................................................9

## EVALUATION BOARD HARDWARE

## POSITIVE AND NEGATIVE VOLTAGE MONITORING

When monitoring a positive supply, the desired nominal operating voltage for monitoring is denoted by VM, IM is the nominal current through the resistor divider, VOV is the overvoltage trip point, and VUV is the undervoltage trip point.

Figure 2 illustrates the positive voltage monitoring input connection. Three external resistors, R1, R2, and R3, divide the positive voltage for monitoring, VM+, into high-side voltage, VPH, and low-side voltage, VPL.

Figure 2. Positive Undervoltage/Overvoltage Monitoring Configuration

<!-- image -->

To trigger an overvoltage condition, the low-side voltage (in this case, VPL) must exceed the VREF threshold. The low-side voltage, VPL, is given by Equation 1:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where + + = + + M M I V R3 R2 R1

Therefore, R3, which sets the desired trip point for the overvoltage monitor, is calculated using Equation 2:

<!-- formula-not-decoded -->

To trigger the undervoltage condition, the high-side voltage, VPH, must be less than the VREF threshold. The high-side voltage, VPH, is given by Equation 3:

<!-- formula-not-decoded -->

Because R3 is already known, R2 can be expressed as follows:

<!-- formula-not-decoded -->

When R2 and R3 are known, R1 is calculated using Equation 5:

<!-- formula-not-decoded -->

If VM+, IM+, VOV+, or VUV+ change, each step must be recalculated. Figure 3 shows the circuit configuration for the negative supply voltage monitoring. To monitor a negative voltage, a reference voltage is required to connect to the end node of the voltage divider circuit, in this case REF.

Figure 3. Negative Undervoltage/Overvoltage Monitoring Configuration

<!-- image -->

Equation 2, Equation 4, and Equation 5 need some minor modifications for use with negative voltage monitoring. The reference voltage, VREF, is added to the overall voltage drop; it must therefore be subtracted from VM-, VUV-, and VOV- before using each in negative voltage monitoring.

Three external resistors, R4, R5, and R6, divide the positive voltage for monitoring, VM-, into the high-side voltage, VNH, and low-side voltage, VNL.

To trigger an overvoltage condition, the monitored voltage must be more negative than the nominal voltage, the high-side voltage (in this case, VNH) must be more negative than ground. The high-side voltage, VNH, is given by Equation 6:

<!-- formula-not-decoded -->

Therefore, R4, which sets the desired trip point for the overvoltage monitor, is calculated using Equation 7:

<!-- formula-not-decoded -->

To trigger an undervotlage condition, the monitored voltage must be more positive than the nominal voltage, the low-side voltage (in this case, VNL) must be more positive than ground. Equation 8 gives the low-side voltage, VNL:

<!-- formula-not-decoded -->

Because R4 is already known, R5 can be expressed as follows:

<!-- formula-not-decoded -->

When R4 and R5 are known, R6 is calculated using the following formula:

<!-- formula-not-decoded -->

## POSITIVE AND NEGATIVE VOLTAGE MONITORING EXAMPLE

The EVAL-ADCMP396EBZ is designed to monitor 3.3 V ± 10% both in positive and negative polarities.

The nominal voltage for the EVAL-ADCMP396EBZ is 3.3 V and the nominal current through the resistor divider is 5 µA for positive voltage monitoring and -5 µA for negative voltage monitoring.

For the positive voltage monitoring, threshold VOV+ and VUV+ are 3.63 V and 2.97 V, respectively. The VREF used is the 1 V reference of the ADCMP396. Use Equation 2 for R3.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Because R3 is already known, compute for R2 using Equation 4,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

When both R2 and R3 are known, compute for R1 using Equation 5,

<!-- formula-not-decoded -->

When both R4 and R5 are known, compute for R6 using Equation 10,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Calculated resistor values are replaced with the following standard values:

<!-- formula-not-decoded -->

Because the resistor values were changed, the actual overvoltage and undervoltage trip points are changed. The actual VOV and VUV thresholds can be computed by the following formulas:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

For the negative voltage monitoring, thresholds for VOV- and VUV- are -3.63 V and -2.97 V, respectively. Negative voltage monitoring also uses the 1 V reference of the ADCMP396 as VREF. Compute for R4 using Equation 7:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Because R4 is already known, compute for R5 using Equation 9,

R5

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The demo board uses LEDs to indicate if an overvoltage or an undervoltage scenario happened. Table 1 the truth table of the demo board light indication.

Table 1. Demo Board Light Indication Truth Table

| Monitored Voltage | Fault | DS1 | DS2 | DS3 | DS4 |
| - | - | - | - | - | - |
| V M+ | V OV |  |  |  |  |
|  | V UV |  |  |  |  |
| V M- | V OV |  |  |  |  |
|  | V UV |  |  |  |  |

## SWITCH, JUMPER, LED, AND CONNECTOR FUNCTIONS

## Table 2. Pin Header Functions

| Connector | Description |
| - | - |
| V CC | Supply connector. Connect 2.3 V to 5.5 V. |
| EXT_VPULL | Input pin for the pull-up voltage. |
| EXT_VREF | Input pin for an external reference voltage. |
| VM+ | Input pin for the positive voltage being monitored. |
| VM- | Input pin for the negative voltage being monitored. |
| OUTA | Output pin of Channel A. |
| OUTB | Output pin of Channel B. |
| OUTC | Output pin of Channel C. |
| OUTD | Output pin of Channel D. |

## Table 3. LED Functions

| LED | Description |
| - | - |
| DS1 | This LED used to indicate an undervoltage event in the positive voltage. |
| DS2 | This LED used to indicate an overvoltage event in the positive voltage. |
| DS3 | This LED used to indicate an overvoltage event in the negative voltage. |
| DS4 | This LED used to indicate an undervoltage event in the negative voltage. |

## Table 4. Test Points

| Test Point | Description |
| - | - |
| VPH VPL VNH VNL TP_REF TP_VREF TP_VPULL TP_VCC TP_VM+ TP_VM- GND1 GND2 | Positive high-side voltage. Positive low-side voltage. Negative high-side voltage. Negative low-side voltage. ADCMP396reference test point. Reference voltage used for the resistor dividers. External pull-up voltage. Supply voltage. Positive voltage. Negative voltage. Ground. Ground. |

## EVALUATION BOARD OVERVIEW

Figure 4. Evaluation Board Simplified Schematic

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 5. Evaluation Board Schematic

<!-- image -->

12657-005

Figure 6. Evaluation Board Top Side Layout

<!-- image -->

12657-007

Figure 7. Evaluation Board Bottom Side Layout

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 5.

| Reference Designator | Part Description | Part Number |
| - | - | - |
| U1 | Quad comparator with accurate reference output | ADCMP396ARZ |
| C1, C3, C5 | Capacitor, 0.1 µF,0603,10%,100V | GCM188R72A104KA64D |
| C2, C4, C6 | Capacitor,1µF,0603,10%,100V | GRM188R71A105KA61D |
| DS1 to DS4 | LED, red | VLMS30J1L2-GS08 |
| R1 | Resistor, 432 kΩ, 0805 | ERA-6AEB4323V |
| R2 | Resistor, 40.2 kΩ, 0805 | PAT0805E4022BST1 |
| R3 | Resistor, 180 kΩ, 0805 | RC0805JR-07180KL |
| R4 | Resistor, 184 kΩ, 0805 | PAT0805E1843BST1 |
| R5 | Resistor, 29.4 kΩ, 0805 | ERJ-6ENF2942 |
| R6 | Resistor, 634 kΩ, 0805 | ERA-6AEB6343V |
| R7, R9, R11, R14 | Resistor, 10 kΩ, 0603 | ERA-3YEB103V |
| R8, R10, R12,R13 | Resistor, 1 kΩ, 0603 | ERJ-3EKF1001V |
| R15, R18, R19, R22, R23, R26, R27, R30, R31, R35, R36, R39, R40, R42, R44, R46, R48 to R52 | Resistor, 0 Ω, 0603 | ERJ-3GEY0R00V |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG12657-0-12/14(0)

<!-- image -->