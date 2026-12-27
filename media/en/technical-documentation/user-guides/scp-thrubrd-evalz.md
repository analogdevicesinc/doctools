<!-- lastmod 2021-01-19 -->
<!-- image -->

## DESCRIPTION

Demonstration  circuit  SCP-THRUBRD-EVALZ  acts  as  a straight-through connection within a power tree. It mainly serves as a spacer in systems where the quantity of series connections  differs  among  adjacent  channels.  Figure  2 shows an example of the board used this way.

Like all boards in the Signal Chain Power series, this board is designed to be easily plugged into other SCP boards to form a complete signal chain power system, enabling fast evaluation  of  low  power  signal  chains.  To  evaluate  this board, some universal SCP hardware is required, namely:

SCP-INPUT-EVALZ

SCP-FILTER-EVALZ

SCP-OUTPUT-EVALZ

SCP-1X2BKOUT-EVALZ

SCP-1X5BKOUT-EVALZ

SCP-5X1-EVALZ

Table 1. Performance Summary

| SYMBOL | PARAMETER | NOTES | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V IN(MAX) | Max Input Voltage |  |  |  | 50 | V |
| V OUT(MAX) | Max Output Voltage | Output Capacitor Rating Limited Replace for higher V OUT |  |  | 50 | V |
| I OUT(MAX) | Max Output Current |  |  |  | 2 | A |

## BOARD IMAGE

Figure 1. SCP-THRUBRD-EVALZ Evaluation Board

<!-- image -->

## Signal Chain Power Series Thru-Board Configuration

To  properly  evaluate  SCP  series  demo  boards,  you  will need  the  SCP  Configurator  companion  software.  SCP Configurator can help you choose the right board and topology for your design.

## Design files for this circuit board are available.

All registered trademarks and trademarks are property of their respective owners.

## QUICK START PROCEDURE

Demonstration circuit SCP-THRUBRD-EVALZ is easy to set up to evaluate the performance of any SCP hardware configuration.

1. The  SCP-THRUBRD-EVALZ is  a  simple  pass-through board that allows you to fill the gap in a power tree solution.
2. Connect  the  SCP-INPUT-EVALZ  and  SCP-OUTPUTEVALZ boards to the SCP board under evaluation and connect the input board to a voltage source, V SOURCE . Connect the output board to a voltmeter  or  dynamic load.  Slowly  raise  the  input  voltage  until  the  SCPTHRUBRD-EVALZ powers up the device under test into regulation  and  sweep  V SOURCE through  the  desired range of operation.

NOTE: Make sure that the input voltage is always within spec. If using a dynamic load to measure output voltage, make sure the load is initially set to zero.

3. Check for proper output voltages. The output should be regulated at the programmed value (±5%).
4. Once the proper output voltage is established, power off V SOURCE and similarly test other boards in the SCP system until all elements have been individually verified prior to assembling into the final circuit configuration.

NOTE: When measuring the input or output voltage ripple, use the optional SMA connector locations available on the input, output, 1 ´ 5, 1 ´ 2, and 5 ´ 1 breakout boards.  Avoid  using  the  test  point  connections  with long scope leads.

Figure 2. Sample Power tree solution using SCP boards, including the SCP-THRUBRD-EVALZ utilized as a spacer .

<!-- image -->

## CONFIGURATION SETTINGS

Demonstration  circuit  SCP-THRUBRD-EVALZ  acts  as  a straight-through connection within a power tree. It mainly serves as a spacer in systems where the quantity of series connections  differs  among  adjacent  channels.  Figure  2 shows an example of the board used this way.

## THROUGH BOARD CONFIGURATION

The thru board is designed to fill in blank spaces that can arise use when adjacent power rails require differing numbers  of  intermediate  boards  between  5:1  integration boards. There are no special configuration requirements for this board. It will carry power , negative or positive, on pins  1  and  3.  Since  the  positive  and  negative  rails  are shorted, ensure any buck boards configured as inverting supplies are correctly configured prior to connecting.

## FREQUENCY RESPONSE

The SCP-THRUBRD-EVALZ has a parasitic capacitance of roughly 38pF at 100MHz. This should be accounted for when making noise measurements as a difference with final application results.

Figure 3. Swept spectrum power plot of filter board; series components shorted across; RBW: 100kHz; VBW: 100kHz.

<!-- image -->

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 1 | 1 | PCB | PCB | ANALOG DEVICES 08_051912b |
| 2 | 1 | INPUT | CONN MALE 3POS 2.54MM PITCH R/A | SULLINS PBC03SBAN |
| 3 | 1 | OUTPUT | CONN FEMALE 3POS 2.54MM PITCH R/A | SULLINS PPPC031LGBN-RC |

## SCHEMATIC DIAGRAM

<!-- image -->

Information furnished by Analog Devices is believed to be accurate and reliable. However , no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Information furnished by Analog Devices is believed to be accurate and reliable. However , no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices.

## DEMO MANUAL SCP-THRUBRD-EVALZ

Rev. 0

5

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device. Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer , assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer , their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer . Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT . ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT , OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT . Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW . This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->

<!-- image -->

<!-- image -->