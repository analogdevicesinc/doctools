<!-- lastmod 2020-04-07 -->
<!-- image -->

## [ADCMP380-EVALZ User Guide](https://www.analog.com/EVAL-ADCMP380?doc=ADCMP380-EVALZ-UG-1778.pdf)

UG-1778

One Technology Way · P.O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADCMP380-2 Ultralow Power Voltage Comparator with Reference

On-board ADCMP380-2 comparator with configurable hysteresis and an internal reference of 0.5 V with ±2.2% accuracy Separate voltage supply and input pin (INPUT) for low voltage monitoring Enable pin (EN) for input condition override

Built in LED for output monitoring

## EQUIPMENT NEEDED

Oscilloscope User defined VCC power supply User defined INPUT power supply

## DOCUMENTS NEEDED

[ADCMP380-2 data sheet](https://www.analog.com/ADCMP380?doc=ADCMP380-EVALZ-UG-1778.pdf)

## GENERAL DESCRIPTION

Through the system shown in Figure 2, the ADCMP380-EVALZ evaluates the ADCMP380-2 ultralow power voltage comparator that has a 0.5 V internal reference with ±2.2% accuracy. The internal precision reference and the low input leakage current of the ADCMP380-2 allows the user to monitor the voltage of interest accurately through circuit resistors (R1, R2, and R4). These resistors can be configured to add a desired hysteresis to the input and prevent oscillations at the output.

A separate supply for the ADCMP380-EVALZ INPUT pin can be used to achieve low voltage monitoring. The user can also place an external jumper on the ADCMP380-EVALZ VCC\_SEL pin to combine the voltage supply of the VCC pin and the monitoring INPUT pin on the ADCMP380-EVALZ.

## ADCMP380-EVALZ EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

The ADCMP380-EVALZ has an OUT pin that can be held low regardless of the ADCMP380-EVALZ INPUT pin state when an external jumper is placed on the ADCMP380-EVALZ EN pin, which shorts the EN pin to ground. A built in light emitting diode (LED) is placed at the ADCMP380-EVALZ OUT pin to monitor the pin status depending on the ADCMP380-EVALZ INPUT pin configuration.

The user can replace the on-board comparator with the ADCMP380-1 to have an internal reference of 1 V that is accurate up to ±1.6 %. The examples in this user guide only evaluate the ADCMP380-2. The level of monitored input and output voltages differ when using the ADCMP380-1 model.

For full details on the ADCMP380-2 and ADCMP380-1, see the ADCMP380 data sheet, which must be consulted in conjunction with this user guide when using the ADCMP380-EVALZ.

23472-001

## UG-1778

## TABLE OF CONTENTS

| Features.............................................................................................. 1 |
| - |
| Equipment Needed........................................................................... 1 |
| Documents Needed.......................................................................... 1 |
| ADCMP380-EVALZ Evaluation Board Photograph.................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |

## REVISION HISTORY

3/2020-Revision 0: Initial Version

<!-- image -->

| Evaluation Board Connection Diagram.........................................3 |
| - |
| Using the Evaluation Board.............................................................4 |
| Evaluation Board Schematic and Artwork....................................5 |
| Ordering Information.......................................................................6 |

Bill of Materials .............................................................................6

## EVALUATION BOARD CONNECTION DIAGRAM

Figure 2. ADCMP380-EVALZ Connection Diagram

<!-- image -->

23472-002

## USING THE EVALUATION BOARD

This section explains how to evaluate the performance of the ADCMP380-2 using the ADCMP380-EVALZ. For this procedure, refer to Figure 2, Figure 3, and Figure 4 and take the following steps:

1. Connect the power supplies and the oscilloscope to the ADCMP380-EVALZ, as shown in the Figure 2 connection diagram.
2. Use Channel 1, Channel 2, and Channel 3 on the oscilloscope to monitor the ADCMP380-EVALZ OUT pin, VCC pin, and INPUT pin, respectively.
3. Use an external jumper to short the ADCMP380-EVALZ LED pin and to monitor the OUT pin with the built in LED.
4. Set the ADCMP380-EVALZ VCC and INPUT supply pins to 3 V and 1 V, respectively.
5. Take the following steps to check the comparator output:
- a. Apply the voltage to the ADCMP380-EVALZ VCC and INPUT supply pins to turn on the built in LED and cause the ADCMP380-EVALZ OUT pin to go high.
- b. Use an external jumper to short the ADCMP380-EVALZ EN pin to ground. The built in LED turns off and the ADCMP380-EVALZ OUT pin goes low.
- c. Remove the external jumper from the ADCMP380-EVALZ EN pin. The built in LED turns from off to on and the ADCMP380-EVALZ OUT pin goes from low to high.
6. Take the following steps to check the comparator input:
- a. Vary the supply voltage of the ADCMP380-EVALZ INPUT pin slowly from 1 V to 0 V while monitoring the ADCMP380-EVALZ OUT pin waveform until the OUT pin goes low. Record the INPUT pin voltage at the point where the OUT pin goes low. This voltage is called the VIN FALLING of the INPUT pin.
- b. Vary the supply voltage of the ADCMP380-EVALZ INPUT pin slowly from 0 V to 1 V while monitoring the ADCMP380-EVALZ OUT pin waveform until the OUT pin goes high. Record the INPUT pin voltage at the point where the OUT pin goes high. This voltage is called the VIN RISING of the INPUT pin.

The VIN FALLING and VIN RISING values depend on the ADCMP380EVALZ INPUT pin voltage and the circuit resistors (R1, R2, and R4). The VIN FALLING and VIN RISING in the ADCMP380-EVALZ configuration must be 0.36345 V to 0.38655 V and 0.5379 V to 0.5621 V, respectively. Note that these values do not consider the resistor tolerance and the device built in hysteresis.

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 3. ADCMP380-EVALZ Schematic

<!-- image -->

Figure 4. ADCMP380-EVALZ Top Assembly

<!-- image -->

23472-003

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1.

| Qty | Reference Designator | Description | Manufacturer | PartNumber |
| - | - | - | - | - |
| 2 | C1, C2 | 0.1 μF capacitors | Murata | GRM188R71H104KA93 |
| 1 | D1 | LED | Lumex | SML-LXT0805IW-TR |
| 8 | J1 to J7, TP1 | Connector headers | Wurth Elektronik | 61304011121 |
| 1 | R1 | 499 Ω, 1%resistor | Vishay Dale | CRCW0603499RFKEA |
| 2 | R2, R4 | 4.99 kΩ, 1%resistors | Vishay Dale | CRCW06034K99FKEA |
| 1 | R3 | 24.9 kΩ, 1%resistor | Vishay Dale | CRCW060324K9FKEA |
| 1 | U1 | Ultralow power voltage comparator with reference | Analog Devices, Inc. | ADCMP380-2ACBZ-RL7 |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED  TO  THE  EVALUATION  BOARD  INCLUDING,  BUT  NOT  LIMITED  TO,  THE  IMPLIED  WARRANTY  OF  MERCHANTABILITY,  TITLE,  FITNESS  FOR  A  PARTICULAR  PURPOSE  OR  NONINFRINGEMENT  OF INTELLECTUAL  PROPERTY  RIGHTS.  IN  NO  EVENT  WILL  ADI  AND  ITS  LICENSORS  BE  LIABLE  FOR  ANY  INCIDENTAL,  SPECIAL,  INDIRECT,  OR  CONSEQUENTIAL  DAMAGES  RESULTING  FROM  CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2020 Analog Devices, Inc. All rights reserved. Trademarks and registered  trademarks  are  the  property  of  their  respective  owners. UG23472-3/20(0)

<!-- image -->