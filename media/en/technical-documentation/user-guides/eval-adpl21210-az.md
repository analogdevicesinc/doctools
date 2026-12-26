<!-- lastmod 2026-02-13 -->
<!-- image -->

## DESCRIPTION

Evaluation  circuit  EVAL-ADPL21210-AZ  is  a  2.1MHz, SOT-23  DC/DC  converter  featuring  the  ADPL21210. The  Boost  Circuit  is  designed  to  convert  a  5V  input to a 12V output at 300mA maximum load. The EVALADPL21210-AZ is designed to demonstrate the soft-start feature, advantages of the 2.1MHz switching frequency, the  internal  2.1MHz/1.1A  switch,  wide  input  voltage range and small circuit size. The EVAL-ADPL21210-AZ is intended for space-conscious applications such as digital cameras, cellular phones, palmtop computers, and liquid crystal display (LCD) displays. The 2.1MHz switching frequency, 1.1A integrated switch, small circuit size, and low

## ADPL21210

## 2.1MHz, SOT-23 DC/DC Converter

component count make the ADPL21210 suitable for use in many other applications, such as PC cards, miniature disk drives, variable digital subscriber line (xDSL) power supplies, flash memory products, and local 5V or 12V supplies.

Read the ADPL21210 data sheet before using or making any hardware changes to the EVAL-ADPL21210-AZ evaluation board.

[Design files for this circuit board are available.](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/eval-adpl21210-az.html)

All registered trademarks and trademarks are the property of their respective owners.

## Specifications are at T A  = 25°C PERFORMANCE SUMMARY

| PARAMETERS FOR BOOST CONVERTER | CONDITIONS | VALUE |
| - | - | - |
| Input Voltage |  | 5V |
| Output Voltage, V OUT | V IN = 5V, I OUT = 0A to 300A | 12V ±2% |
| Maximum Output Current |  | 300mA |
| Typical Output Ripple, V OUT | V IN = 5V, I OUT = 300mA | 50mV P-P |
| Typical Efficiency | V IN = 5V, I OUT = 300mA | 86% |

## QUICK START PROCEDURE

The EVAL-ADPL21210-AZ is easy to set up for evaluating the ADPL21210's performance. See Figure 1 for proper measurement equipment setup, and use the following procedure:

Figure 1. Proper Measurement Equipment Setup

<!-- image -->

NOTE: When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the input or output voltage ripple by touching the probe tip directly across the V IN or V OUT  and GND terminals. See Figure 2 for the proper scope probe technique.

1. Place the jumper in the following positions: JP1 On
2. With power off, connect the input power supply to V IN and GND.
3. Turn on the power at the input.

NOTE: Ensure that the input voltage does not exceed 5V.

4. Check for the proper output voltages.

NOTE: If  there is no output, temporarily disconnect the load to ensure that the load is not set too high.

NOTE: Once the proper output voltages are established, adjust the loads within the operating range and observe the output voltage regulation, ripple voltage, efficiency, and other parameters directly across the V IN  or V OUT  and GND terminals. See Figure 2 for the proper scope probe technique.

Figure 2. Measuring Output Voltage Ripple

<!-- image -->

## ORDERING INFORMATION

| PART | TYPE |
| - | - |
| EVAL-ADPL21210-AZ | Evaluation Board |

## EVAL-ADPL21210-AZ BILL OF MATERIALS

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 1 | N/A | PCB | PCB Manufacturing |
| 2 | 2 | C1, C5 | CAP ., CER., 1µF, 16V, 10%, X7R, 0805 | AVX Corporation, 0805YC105KAT2A |
| 3 | 1 | C12 | CAP ., CER., 0.1µF, 16V, 10%, X7R, 0603 | Würth Elektronik, 885012206046 |
| 4 | 1 | C2 | CAP ., CER., 2.2µF, 16V, 10%, X7R, 1206 | Yageo, CC1206KKX7R7BB225 |
| 5 | 1 | C3 | CAP ., CER., 10pF, 16V, 10%, C0G, 0402 | AVX Corporation, 0402YA100KAT2A |
| 6 | 1 | C4 | CAP ., SMT (1206), 4.7µF; 10%, 16V, X7R, Ceramic | Kemet, C1206C475K4RAC |
| 7 | 1 | D1 | Diode, Schottky, 20V, 1A, SOD123F , AEC-Q101 | Nexperia, PMEG2010EH,115 |
| 8 | 1 | JP1 | Connector, through Hole, Female Header, Straight, 2mm Pitch, 3pins | Adam Tech, 2PH1-03-UA |
| 9 | 1 | L1 | IND, SMD, Drum Core, Wirewound, 10µH, 1.15A, 180M Ω | Bourns, SDR0403-6R8ML |
| 10 | 1 | R1 | RES, SMT (0402), 115K, 1%, ±100PPM/°C, 0.0630W | Yageo, RC0402FR-07115KL |
| 11 | 1 | R2 | RES, SMT (0402), 13.3K, 1%, ±100PPM/°C, 0.0630W | Vishay, CR0402-16W-1332FT |
| 12 | 4 | TP1, TP2, TP3, TP4 | CONN-PCB, Solder Terminal Turrets for Clip Leads, Swage Mount | Mill-Max, 2308-2-00-44-00-00-07-0 |
| 13 | 1 | U1 | Custom, IC, Boost Regulator TSOT-23; ADPL21210 | Analog Devices, ADPL21210EUJZ |
| Mechanical Component List | Mechanical Component List | Mechanical Component List | Mechanical Component List | Mechanical Component List |
| 1 | 0 | N/A | Shunt, MINI, Open Top, 4.50mm | Adam Tech, MS2A-G |
| 2 | 0 | MECH1, MECH2, MECH3, MECH4 | Standoff; BRD Support Snap Lock/Screw Mount Nylon, 15mm Long, 6.6 OD, 3.2 ID | Keystone, 9032 |

## EVAL-ADPL21210-AZ SCHEMATIC DIAGRAM

Figure 3. EVAL-ADPL21210-AZ Schematic Diagram

<!-- image -->

## EVAL-ADPL21210-AZ PCB LAYOUT DIAGRAMS

004

Figure 4. EVAL-ADPL21210-AZ Component Placement GuideTop Silkscreen

<!-- image -->

006

<!-- image -->

Figure 6. EVAL-ADPL21210-AZ PCB Layout-Internal 2

<!-- image -->

005

Figure 5. EVAL-ADPL21210-AZ PCB Layout-Top View

007

Figure 7. EVAL-ADPL21210-AZ PCB Layout-Internal 3

<!-- image -->

## EVAL-ADPL74101-AZ PCB LAYOUT DIAGRAMS

<!-- image -->

Figure 8. EVAL-ADPL21210-AZ PCB Layout-Bottom View

<!-- image -->

009

Figure 9. EVAL-ADPL21210-AZ Component Placement GuideBottom Silkscreen

## REVISION HISTORY

| REV | DATE | DESCRIPTION | PAGE NUMBER |
| - | - | - | - |
| 0 | 1/26 | Initial release | - |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device. Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer , assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer , their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer . Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT . ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT , OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT . Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW . This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

Rev. 0

<!-- image -->

<!-- image -->