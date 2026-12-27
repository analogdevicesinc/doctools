<!-- lastmod 2021-01-19 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit SCP-ADP5070-EVALZ is a dual output  DC-DC  converter  designed  to  create  a  dual  polarity regulated voltage for powering several signal chains. The positive  regulator  provides  15V/1A  of  output  while  the negative regulator delivers -15V/300mA.

## Signal Chain Power ADP5070 Dual Output Boost/Inverter

To  properly  evaluate  SCP  series  demo  boards,  you  will need  the  SCP  Configurator  companion  software.  SCP Configurator can help you choose the right board and topology for your design.

Like all boards in the Signal Chain Power series, this board is designed to be easily plugged into other SCP boards to form a complete signal chain power system, enabling fast evaluation  of  low  power  signal  chains.  To  evaluate  this board, some universal SCP hardware is required, namely:

SCP-INPUT-EVALZ SCP-OUTPUT-EVALZ SCP-1X5BKOUT-EVALZ SCP-THRUBRD-EVALZ

SCP-FILTER-EVALZ

SCP-1X2BKOUT-EVALZ

SCP-5X1-EVALZ

Table 1. Performance Summary

| SYMBOL | PARAMETER | NOTES | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V IN(MAX) | Max Input Voltage |  |  |  | 15 | V |
| V OUT(MAX) | Max Output Voltage | Positive V OUT |  |  | 39 | V |
|  |  | Negative V OUT |  |  | -39 |  |
| I OUT(MAX) | Max Output Current | Positive V OUT |  |  | 1 | A |
|  |  | Negative V OUT |  |  | 0.6 |  |

## BOARD IMAGE

Note that this Demo Manual does not cover details important to the operation and configuration regarding the ADP5070. Please refer  to  the  ADP5070  datasheet  for  a complete description of the part.

## Design files for this circuit board are available.

All registered trademarks and trademarks are property of their respective owners.

Figure 1. SCP-ADP5070-EVALZ Board

<!-- image -->

## QUICK START PROCEDURE

Demonstration circuit SCP-ADP5070-EVALZ is easy to set up to evaluate the performance of any SCP hardware configuration.

1. The  SCP-ADP5070-EVALZ  ships  with  default  output voltages of 15V and -15V , respectively. To change the output  voltage,  see  'Configuration  Settings'  section, and modify the board accordingly. Be sure to check for open  connections  or  solder  shorts  after  making  any modifications.
2. Connect  the  SCP-INPUT-EVALZ  and  SCP-OUTPUTEVALZ  boards  to  the  SCP-ADP5070-EVALZ  (refer  to Figure  2)  and  connect  the  input  board  to  a  voltage source, V SOURCE . Connect the output board to a voltmeter or dynamic load. Slowly raise the input voltage until the SCP-ADP5070-EVALZ powers up into regulation and sweep V SOURCE  through the desired range of operation.

NOTE: Make sure that the input voltage is always within spec. If using a dynamic load to measure output voltage, make sure the load is initially set to zero.

3. Check for proper output voltages. The output should be regulated at the programmed value (±5%).
4. Once the proper output voltage is established, power off V SOURCE  and similarly test other boards in the SCP system until all elements have been individually verified prior to assembling into the final circuit configuration.

NOTE: When measuring the input or output voltage ripple, use the optional SMA connector locations available on the input, output, 1 ´ 5, 1 ´ 2, and 5 ´ 1 breakout boards.  Avoid  using  the  test  point  connections  with long scope leads.

Figure 2. Proper Measurement Equipment Setup (Use SMA connectors for Measuring Input or Output Ripple)

<!-- image -->

## CONFIGURATION SETTINGS

Demonstration circuit SCP-ADP5070-EVALZ is a dual output  DC-DC  converter  designed  to  create  a  dual  polarity regulated voltage for powering several signal chains. The positive  regulator  provides  15V/1A  of  output  while  the negative regulator delivers -15V/300mA.

Each output of the SCP-ADP5070-EVALZ is resistor-programmable from |5V| to |39V|. The board can be also configured to drive VIOC-capable linear regulators.

## OUTPUT VOLTAGE PROGRAMMING

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Table 2. Resistor Selection Guide for Common Output Voltages

| &#124;V OUT &#124; (V) | R FT1 ( Ω ) | R FB1 ( Ω ) | R FT2 ( Ω ) | R FB2 ( Ω ) |
| - | - | - | - | - |
| 5.0 | 105k | 20.0k | 115k | 15.8k |
| 5.5 | 107k | 18.2k | 226k | 28.7k |
| 6.0 | 71.5k | 11.0k | 113k | 13.3k |
| 6.5 | 97.6k | 13.7k | 93.1k | 10.2k |
| 7.0 | 78.7k | 10.2k | 392k | 40.2k |
| 7.5 | 115k | 13.7k | 169k | 16.2k |
| 8.0 | 102k | 11.3k | 110k | 10.0k |
| 8.5 | 162k | 16.9k | 137k | 11.8k |
| 9.0 | 205k | 20.0k | 162k | 13.3k |
| 9.5 | 150k | 13.7k | 137k | 10.7k |
| 10.0 | 115k | 10.0k | 137k | 10.2k |
| 11.0 | 255k | 20.0k | 174k | 11.8k |
| 12.0 | 140k | 10.0k | 115k | 7.15k |
| 13.0 | 210k | 13.7k | 280k | 16.2k |
| 14.0 | 165k | 10.0k | 255k | 13.7k |
| 15.0 | 442k | 24.9k | 232k | 11.8k |
| 16.0 | 215k | 11.3k | 210k | 10.0k |
| 17.0 | 232k | 11.5k | 255k | 11.5k |
| 18.0 | 215k | 10.0k | 267k | 11.3k |
| 19.0 | 232k | 10.2k | 280k | 11.3k |
| 20.0 | 255k | 10.7k | 294k | 11.3k |
| 25.0 | 357k | 11.8k | 442k | 13.7k |
| 30.0 | 365k | 10.0k | 412k | 10.7k |
| 35.0 | 590k | 13.7k | 511k | 11.5k |
| 39.0 | 487k | 10.2k | 200k | 40.2k |

## ENABLE PIN CONFIGURATION

The EN1 and EN2 pins are tied to the optional SCP Run/Sequence headers P1 and P2. To create a harness for this function,  use  Molex  part  0510650300  with  crimp  pin 50212-8000.

The pins allow for a high, low or precision adjustment for undervoltage lockout (UVLO) if desired. To set both channels high with pinstrapping (default), use 0 W for R3 and R5. To use an active run signal, use a 100k W resistor for either pull-up or pull-down resistors R3, R4, R5 and R6 and use the drive signal from connectors P1 and P2. Table 6 contains additional startup sequence options.

If precision UVLO operation is desired, program the enable pins such that:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

With 100k W internal R HYST , size R4 and R6 such that:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## VOLTAGE INPUT-TO-OUTPUT CONTROL (VIOC) IMPLEMENTATION

To implement the VIOC function for both regulators, set R17 and R18 to 0 W , respectively. Refer to the 'Configuration  Settings'  section  in  the  Demo  Manual  for  the  lowdropout (LDO) linear regulator board and use the following configuration for this board.

## Table 3. VIOC Cross-Reference Designators

| VIOC SETTING REFERENCES | R BOT | R TOP | R MAX |
| - | - | - | - |
| +V OUT Reference Designators | R FB1 | R FT1 | R15 |
| -V OUT Reference Designators | R FB2 | R FT2 | R16 |

## Positive VIOC Equations

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

I SINK  is the current through R MAX , typically 15µA, so R BOT should be sized such that the divider current runs a minimum of 100µA to minimize the I SINK  error term.

## Negative VIOC Equations

<!-- formula-not-decoded -->

V MAX ( ) LDOIN =

<!-- formula-not-decoded -->

Because the V LDOIN  term is simply the sum of the final output  voltage  after  the  LDO  and  the  difference  the ADP5070 is adding on top, it can be helpful to take the desired final output voltage, add (or subtract for negative voltages) 1.0V , and then look up that voltage-resistor combination from Table 2.

RMAX can then be obtained by figuring out the difference between the maximum and nominal output voltage of the ADP5070, divided by the current through the internal R BOT resistor , which is 0.8V/R BOT .

## FREQUENCY , SYNC AND SLEW RATE CONFIGURATION

## Table 4. Slew Rate Configuration Settings

| RATE | EFFICIENCY | R13 | R14 |
| - | - | - | - |
| Fast | Higher | Open | Open |
| Nominal | Nominal | 0 W | Open |
| Slow | Lower | Open | 0 W |

## Table 5. Frequency/Sync Configuration

| RATE | R9 | R10 | R11 |
| - | - | - | - |
| 2.4MHz | 0 W | Open | Open |
| 1.2MHz | Open | 0 W | Open |
| Clock Sync | Open | Open | 0 W |

## Table 6. Startup Sequence Configuration

| MODE | R7 | R8 | EN1 | EN2 |
| - | - | - | - | - |
| Manual | Open | Open | High | High |
| Tracking | 0 W | Open | High | __ ­ |
| Seq 1-2 | Open | 0 W | __ ­ | Low |
| Seq 2-1 | Open | 0 W | Low | __ ­ |

## PARTS LIST

Note 1. These items are not stuffed (DNI).

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 1 | 1 | PCB | PCB | ANALOG DEVICES 08_051364b |
| 2 | 1 | CC1 | CAP CER 47nF 16V X7R 0603 | YAGEO CC0603KRX7R7BB473 |
| 3 | 1 | CC2 | CAP CER 68nF 16V X7R 0603 | AVX 0603YC683KAZ2A |
| 4 | 4 | C FF1 , C FF2 , C HF3 , C HF4 | RES TBD 0402 (Note 1) | N/A |
| 5 | 1 | C IN1 | CAP 10uF 25V CER X7R 1206 | TAIYO YUDEN TMK316B7106KL-TD |
| 6 | 2 | C OPT1 , C | CAP TBD CER 0603 (Note 1) | TBD |
| 7 | 2 | OPT2 C OUT1 , C OUT2 | CAP CER 10UF 50V X5R 1206 | SAMSUNG CL31A106MBHNNNE |
| 8 | 2 | C OUT1B , C OUT2B | CAP TBD CER 1206 (Note 1) | TBD |
| 9 | 2 | C VREF , C VREG | CAP 1uF 10V CER X7R 0603 | SAMSUNG CL10B105KP8NNNC |
| 10 | 2 | D1, D2 | DIODE SCHOTTKY BARRIER RECTIFIER | DIODES INC DFLS240-7 |
| 11 | 1 | D3 | DIODE ZENER, 6.0V , 500mW | DIODES INC MMSZ5233B-7-F |
| 12 | 1 | INPUT | CONN MALE 3POS 2.54MM PITCH R/A | SULLINS PBC03SBAN |
| 13 | 1 | L1 | 6.8uH 3.9A 74.1mOHM INDUCTOR | COILCRAFT XAL4030-682MEC |
| 14 | 1 | L2 | 15uH 2.8A 120mOHM INDUCTOR | COILCRAFT XAL4040-153MEB |
| 15 | 2 | OUTPUT1, OUTPUT2 | CONN FEMALE 3POS 2.54MM PITCH R/A | SULLINS PPPC031LGBN-RC |
| 16 | 2 | P1, P2 | CONN-PCB 3POS HEADER WIRE TO BRD ASSY STRAIGHT2MM PITCH (Note 1) | MOLEX 53253-0370 |
| 17 | 1 | R1 | RES 14.3k 1%THICK FILM 0805 | PANASONIC ERJ-6ENF1432V |
| 18 | 11 | R4, R6, R7, R8, R10, R11, R12, R13, R14, R17, R18 | RES THICK FILM 0805 (Note 1) | N/A |
| 19 | 5 | R3, R5, R9, R15, R16 | RES 0.0 5% STANDARD THICK FILM CHIP | VISHAY CRCW08050000Z0EA |
| 20 | 1 | R2 | RES 11.0k 1%THICK FILM 0805 | PANASONIC ERJ-6ENF1102V |
| 21 | 1 | R C1 | RES 12.0k 1%THICK FILM 0603 | PANASONIC ERJ-3EKF1202V |
| 22 | 1 | R C2 | RES 10.0k 1%THICK FILM 0603 | PANASONIC ERJ-3EKF1002V |
| 23 | 1 | R FB1 | RES 137k 1%THICK FILM 0805 | PANASONIC ERJ-6ENF1373V |
| 24 | 1 | R FB2 | RES 118k 1%THICK FILM 0805 | PANASONIC ERJ-6ENF1183V |
| 25 | 2 | R FF1 , R FF2 | RES TBD THICK FILM 0402 (Note 1) | TBD |
| 26 | 1 | R FT1 | RES 2.43M 1% THICK FILM 0805 | YAGEO RC0805FR-072M43L |
| 27 | 1 | R FT2 | RES 2.32M 1% THICK FILM 0805 | YAGEO RC0805FR-072M32L |
| 28 | 1 | SYNC | CONN-PCB STRAIGHT SMA PCB DIE CAST (Note 1) | TE CONNECTIVITY 5-1814832-1 |
| 29 | 1 | U1 | IC-ADI 1A/0.6A, DC TO DC SWITCHING REGULATOR WITH INDEPENDENT POSITIVE AND NEGATIVE OUTPUTS | ANALOG DEVICES ADP5070AREZ |
| 30 | 2 | VIOC1, VIOC2 | CONN FEMALE 2POS 2.54MM PITCH R/A | SULLINS PPPC021LGBN-RC |

## DEMO MANUAL SCP-ADP5070-EVALZ

## SCHEMATIC DIAGRAM

<!-- image -->

## DEMO MANUAL SCP-ADP5070-EVALZ

<!-- image -->

7

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device. Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer , assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer , their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer . Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT . ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT , OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT . Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW . This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

Rev. 0

<!-- image -->

<!-- image -->