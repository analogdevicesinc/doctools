<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

Demonstration circuit 1245A features the LTM ® 4616, the high  efficiency,  high  density,  dual  output  switch  mode power module. The rated load current is 8A for each channel, while derating is necessary for certain V IN , V OUT , and thermal conditions. By applying a  clock  signal  to  the  CLKIN pin,  the  module's  switching  frequency  may  be  synchronized from 0.75MHz to 2.25MHz. The same clock frequency is available at the CLKOUT pin with the phase relationship between CLKIN and CLKOUT determined by the PHMODE pin.  This  feature  can  be  used  not  only  to  reduce  undesirable

## perForMAnce sUMMArY (T A  = 25°C)

| PARAMETER | CONDITIONS | VALUE |
| - | - | - |
| Input Voltage Range |  | 2.7V to 5.5V |
| Output Voltage V OUT1 V OUT2 | V IN = 3.3V , I OUT1 = 8A I OUT2 = 8A | 1.8 ±2% 1.2 ±2% |
| Maximum Continuous Output Current | Derating Is Necessary for Certain V IN , V OUT , and Thermal Conditions, See Data Sheet for Details | 8A DC Each Channel |
| Default Operating Frequency |  | 1.5MHz |
| Efficiency | V IN = 5V , V OUT1 = 1.8V , V OUT2 = 1.2V , 8A Per Channel | 77.5%, See Figure 3 for More Information |
| Load Transient | V IN = 3.3V , V OUT1 =1.8V; V OUT2 = 1.2V | See Figures 4 and 5 for Details |

## BoArD photo

<!-- image -->

## LTM4616 Dual 2.7VIN(MIN), 8A Step-Down µModule Regulator

frequency harmonics but also to parallel the two channels of L TM4616 or even multiple L TM4616s and LTM4608s to provide higher output currents. The LTM4616 data sheet must be read in conjunction with this demo manual prior to working on or modifying demo circuit DC1245A.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo/DC1245A

L , L T , L TC, L TM, µModule, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

<!-- image -->

## qUick stArt proceDUre

Demonstration circuit 1245A is an easy way to evaluate the performance of the LTM4616. Please refer to Figure 1 for proper measurement equipment setup and follow the procedure below:

1. Place jumpers in the following positions for a typical 1.8V OUT  and 1.2V OUT  application:
2. With power off, connect the input power supply, load and meters as shown in Figure 1. Preset the load to 0A and V IN  supply within the 2.7V to 5.5V operating range.
3. Turn on the power at the input. The output voltage at VO1 +  and VO1 -  should be 1.8V ±2% and the voltage at VO2 + and VO2 -  should be 1.2V ±2%.
4. Once the proper output voltage is established, adjust the load within the operating range and observe the output voltage regulation, ripple voltage, efficiency and other parameters. To measure input and output ripple, please refer to Figure 2 for proper setup.
5. To synchronize channel 1 to an external clock, please apply the desired clock signal to CLKIN and SGND1. The external clock signal should have amplitude of at least 2V but less than V IN .
6. V OUT1  can track another supply connected at TP20 as determined by resistors R6 and R17. V OUT2  is set up to  track  V OUT1   in  a  manner  determined  by  resistors R15 and R16. By default both resistor pairs have been selected to support coincident tracking. Please refer to Figure 6 for reference.

| PHMODE2 | MARGINING2 | RUN2 | MARGINING1 |
| - | - | - | - |
| 2PH | NO | ON | NO |
| TRACK1 | PHMODE1 | MODE | RUN1 |
| DISABLED | 2PH | BURST | ON |

Figure 1. Test Setup of DC1245A

<!-- image -->

Figure 2. Proper Scope Probe Placement for Measuring Input or Output Ripple

<!-- image -->

## Overall Efficiency vs Load Current

Figure 3. Measured Overall Supply Efficiency with Different V IN

<!-- image -->

dc1245afa

<!-- image -->

## qUick stArt proceDUre

7. Channel 2 is set up to synchronize to the CLKOUT signal of channel 1. The default phase difference is 180°. Please refer to data sheet for how to set up PHMODE1 and PHMODE2 for paralleling more than 2 channels.

<!-- image -->

Figure 4. Measured Load T ransient Response for 1.8V OUT (4A Step, 25% to 75%)

<!-- image -->

Figure 5. Measured Load T ransient Response for 1.2V OUT (4A Step, 25% to 75%)

<!-- image -->

Figure 6. Measured T racking Performance of V OUT1  and V OUT2 (with 2A Load Current)

<!-- image -->

dc1245afa

## pArts list

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 4 | CIN1, CIN2, CO13, CO23 | Capacitor , X5R, 22µF , 6.3V , 20%, 1206 | AVX, 12066D226MAT2A |
| 2 | 1 | CIN4 | Capacitor , OS-CON, 150µF , 10V , E7 Size | Sanyo, 10SVPA150MAA |
| 3 | 4 | CO11, CO12, CO21, CO22 | Capacitor , X5R, 100µF , 6.3V , 20%, 1210 | AVX, 12106D107MAT2A |
| 4 | 1 | RSET1 | Resistor , Chip, 4.99k, 1/16W, 1%, 0402 | Vishay, CRCW04024K99FKED |
| 5 | 1 | RSET2 | Resistor , Chip, 10k, 1/16W, 1%, 0402 | Vishay, CRCW040210K0FKED |
| 6 | 1 | U1 | IC LTM4616EV 144-Pin LGA | Linear Technology, LTM4616EV |
| Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components |
| 1 | 0 | CO14, CO15, CO24, CO25 (OPT) | Capacitor , 1210-3743 |  |
| 2 | 2 | R7, R5 | Resistor , Chip, 100k, 1/16W, 5%, 0402 | Vishay, CRCW0402100KJNED |
| 3 | 0 | R9, R11, R19 (OPT) | Resistor , Chip, 0402 |  |
| 4 | 0 | CTHP1, CTHP2, C1, CFF2, CSP (OPT) | Capacitor , 0402 |  |
| 5 | 1 | CFF1 | Capacitor , C0G, 47pF , 50V , 10%, 0402 | AVX, 04025A470KAT2A |
| 6 | 1 | R17 | Resistor , Chip, 4.99k, 1/16W, 1%, 0402 | Vishay, CRCW04024K99FKED |
| 7 | 3 | R15, R16, R6 | Resistor , Chip, 10k, 1/16W, 1%, 0402 | Vishay, CRCW040210K0FKED |
| 8 | 1 | R18 | Resistor , Chip, 0, 1/16W, 0402 | Vishay, CRCW04020000Z0ED |
| Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) |
| 1 | 0 | CIN3(OPT) | Capacitor , 1210-3743 |  |
| 2 | 5 | JP1, JP2, JP3-JP5 | 2 × 3, 0.079 Double Row Header | Samtec, TMM103-02-L-D |
| 3 | 3 | JP6, JP7, JP9 | Header 3-Pin 0.079 Single Row | Samtec, TMM103-02-L-S |
| 4 | 8 | JP1-JP7, JP9 | Shunt, 0.079" Center | Samtec, 2SN-BK-G |
| 5 | 15 | TP1, TP2, TP7-TP10, TP12, TP14-TP18, TP20-TP22 | Testpoint, Turret, 0.094" Pbf | Mill-Max, 2501-2-00-80-00-00-07-0 |
| 6 | 2 | TP6, TP3 | Stud, Test Pin | PEM KFH-032-10 |
| 7 | 4 | TP6, TP3 | Nut, Brass Nuts #10-32 | Any #10-32 |
| 8 | 2 | TP6, TP3 | Ring, Lug Ring #10 | Keystone #10 |
| 9 | 2 | TP6, TP3 | Washer, Tin Plated Brass | Any #10 |
| 10 | 4 | TP4, TP5, TP11, TP13 | Jack Banana | Keystone, 575-4 |
| 11 | 4 | (STAND-OFF) | Stand-Off, Nylon 0.50" | Keystone, 8833(SNAP ON) |

dc1245afa

<!-- image -->

## scheMAtic DiAgrAM

<!-- image -->

<!-- image -->

## DEMO MANUAL DC1245A

dc1245afa

## DEMO MANUAL DC1245A

## DEMONSTRATION BOARD IMPORTANT NOTICE

Linear Technology Corporation (LTC) provides the enclosed product(s) under the following AS IS conditions:

This demonstration board (DEMO BOARD) kit being sold or provided by Linear Technology is intended for use for ENGINEERING DEVELOPMENT OR EVALUATION PURPOSES ONLY and is not provided by LTC for commercial use. As such, the DEMO BOARD herein may not be complete in terms of required design-, marketing-, and/or manufacturing-related protective considerations, including but not limited to product safety measures typically found in finished commercial goods. As a prototype, this product does not fall within the scope of the European Union directive on electromagnetic compatibility and therefore may or may not meet the technical requirements of the directive, or other regulations.

If this evaluation kit does not meet the specifications recited in the DEMO BOARD manual the kit may be returned within 30 days from the date of delivery for a full refund. THE FOREGOING WARRANTY IS THE EXCLUSIVE WARRANTY MADE BY THE SELLER TO BUYER AND IS IN LIEU OF ALL OTHER WARRANTIES, EXPRESSED, IMPLIED, OR STATUTORY, INCLUDING ANY WARRANTY OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE. EXCEPT TO THE EXTENT OF THIS INDEMNITY, NEITHER PARTY SHALL BE LIABLE TO THE OTHER FOR ANY INDIRECT , SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES.

The user assumes all responsibility and liability for proper and safe handling of the goods. Further , the user releases LTC from all claims arising from the handling or use of the goods. Due to the open construction of the product, it is the user's responsibility to take any and all appropriate precautions with regard to electrostatic discharge. Also be aware that the products herein may not be regulatory compliant or agency certified (FCC, UL, CE, etc.).

No License is granted under any patent right or other intellectual property whatsoever. LTC assumes no liability for applications assistance, customer product design, software performance, or infringement of patents or any other intellectual property rights of any kind.

LTC currently services a variety of customers for products around the world, and therefore this transaction is not exclusive .

Please read the DEMO BOARD manual prior to handling the product . Persons handling this product must have electronics training and observe good laboratory practice standards. Common sense is encouraged .

This notice contains important safety information about temperatures and voltages. For further safety concerns, please contact a L TC application engineer .

Mailing Address:

Linear Technology 1630 McCarthy Blvd. Milpitas, CA 95035

Copyright © 2004, Linear Technology Corporation dc1245afa

<!-- image -->

<!-- image -->