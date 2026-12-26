<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

Demonstration circuit DC1477B features the L TM ® 4609EV , the high voltage, high efficiency, high density switch mode buck-boost  power  module.  The  LTM4609EV  regulates an  output  voltage  above,  below,  or  equal  to  the  input voltage.  DC1477B  accepts  an  input  voltage  from  10V to 36V with a preset output voltage of 30V at up to 3A. Derating  may  be  necessary  for  certain  V IN ,  V OUT ,  and thermal conditions. An optional input π filter is added on the DC1477B to minimize the input ripple. The switching frequency may be synchronized to an external clock from

## performance summary (T A  = 25°C)

| PARAMETER | CONDITIONS | VALUE |
| - | - | - |
| Minimum Input Voltage |  | 10V to 36V |
| Output Voltage V OUT |  | 30V ± 2% |
| Maximum Continuous Output Current | Derating is Necessary for Certain V IN , V OUT , and Thermal Conditions | 3ADC at 10V IN 8ADC at 24V IN 10ADC at V IN > 30V |
| Default Operating Frequency |  | 300kHz |
| Efficiency | V IN = 20V , V OUT = 30V , I OUT = 3A | 96.7%, See Figure 3 for More Information |

## BoarD photo

<!-- image -->

<!-- image -->

## LTM4609EV: 36VIN, 34VOUT Buck-Boost DC/DC µModule ® Regulator

200kHz to 400kHz to reduce undesirable frequency harmonics and/or parallel multiple modules for even higher output current. The LTM4609 data sheet must be read in conjunction with this demo manual prior to working on or modifying demo circuit DC1477B.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo/DC1477B

L , L T , L TC, L TM, µModule, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## Quick start proceDure

Demonstration circuit DC1477B is an easy way to evaluate the performance of the LTM4609EV . Please refer to Figure 1 for proper measurement equipment setup and follow the procedure below:

1. Place jumpers in the following positions for a typical 30VOUT  application:
2. With the power supply off, connect the input power supply, load and meters as shown in Figure 1. Preset the load to 0A and V IN  supply between 10V to 36V .
3. Turn  on  the  power  at  the  input.  The  output  voltage should be 30V ± 2%.
4. Once the proper output voltage  is  established,  adjust  the load within the operating range and observe the output voltage regulation, ripple voltage, efficiency and other parameters. A cooling fan and heat sink are necessary for V IN  &lt;10V and I OUT  = 3A.
5. To  measure  input  and  output  ripple,  please  refer  to Figure 2 for proper setup.
6. To adjust the switching frequency turn off the power supply and modify R6 and R7. Do not allow voltage at pin PLLFLTR to exceed 2.4V.
7. Inductor  and  R SENSE   should  be  modified  to  accommodate certain input and output condition. Refer to the data sheet for details.
8. The input filter formed by CIN2, L2 and L3, CIN3 and CIN4 is for the purpose of reducing the input voltage ripple.  The  magnetic  beads  L2  and  L3  are  not  necessary, but they help to reduce the high frequency ringings on the input supply significantly. See Figure 5 for details.
9. The optional  components Rsnb1 and Csnb1, Rsnb2 and Csnb2 can be used to form RC snubber circuits on the switching nodes, which may help to reduce the output ripple. Refer to the data sheet for details.

| RUN | CLOCK | MODE | START |
| - | - | - | - |
| ON | PROG | CCM | SSO |

<!-- image -->

## Quick start proceDure

<!-- image -->

Figure 1. Test Setup of DC1477B

<!-- image -->

Figure 2. Proper Scope Probe Placement for Measuring Input or Output Ripple

<!-- image -->

## Quick start proceDure

Figure 3. Measured Efficiency at Different V IN

<!-- image -->

dc147bfa

<!-- image -->

## Quick start proceDure

Figure 4. Measured Load T ransient Response (1.5A Step, 50% to 100%)

<!-- image -->

Figure 5. Input Voltage Ripple Measured at C IN1  with 300MHz BW Probe, with and without the Input Filter

<!-- image -->

dc147bfa

<!-- image -->

## parts List

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 1 | CSS | CAP ., 0.1µF , X7R, 25V , 10%, 0603 | AVX, 06033C104KAT2A |
| 2 | 1 | CIN1 | CAP ., ALUM. ELECT ., 100µF , 50V , 20%, ME -WX SERIES, THROUGH-HOLE, STRAIGHT-PIN | SUN ELECTRONIC INDUSTRIES CORPORATION, 50ME100WX+TS |
| 3 | 2 | CO3, CO4 | CAP ., 10µF , X7R, 35V , 10%, 1210 | MURATA, GRM32ER7YA106KA12L |
| 4 | 3 | CIN2, CIN3, CIN4 | CAP ., X7R, 4.7µF , 50V , 10%, 1206 | TAIYO YUDEN, UMK316BJ475KL-T |
| 5 | 2 | CO5, CO6 | CAP ., ALUM., 100µF , 35V , 20%, HVH SERIES | SUN ELECTRONIC INDUSTRIES CORPORATION, 35HVH100M |
| 6 | 1 | L1 | IND., POWER, 3.3µH, 20%, IHLP-5050FD-01 | VISHAY, IHLP5050FDER3R3M01 |
| 7 | 1 | R1 | RES., 100kΩ, 5%, 1/10W, 0603 | VISHAY, CRCW0603100KJNEA |
| 8 | 1 | R5 | RES., 2.74kΩ, 1%, 1/10W, 0603 | VISHAY, CRCW06032K74FKEA |
| 9 | 1 | R6 | RES., 4.64kΩ, 1%, 1/10W, 0603 | VISHAY, CRCW06034K64FKEA |
| 10 | 1 | R7 | RES., 1.21kΩ, 1%, 1/10W, 0603 | VISHAY, CRCW06031K21FKEA |
| 11 | 2 | RS1, RS2 | RES., PWR. METAL STRIP , 0.015Ω, 1%, 1/4W, 1206 | VISHAY, WSL1206R0150FEA |
| 12 | 1 | U1 | I.C., HIGH DENSITY, HIGH OUTPUT BUCK-BOOST µModule, 15mm × 15mm × 2.82mm, LGA | LINEAR TECH., LTM4609EV#PBF |
| Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components |
| 1 | 0 | CIN5, Csnb1, Csnb2, C07 (OPT) | CAP ., OPTION, 1206 | OPT . |
| 2 | 0 | C2, C4, C5, CP , CFF (OPT) | CAP ., OPTION, 0603 | OPT . |
| 3 | 0 | CO1, CO2, CO8 (OPT) | CAP ., OPTION, D3L | OPT . |
| 4 | 2 | D1, D2 | DIODE, ZENER, 4.7V , 5%, 250mW, SOD-323 | CENTRAL SEMI., CMDZ5230B TR LEAD FREE |
| 5 | 2 | L2, L3 | IND., HIGH CURRENT, 50Ω, 25%, 6A, 1806 | FAIR-RITE PRODUCTS CORP ., 2518065007Y6 |
| 6 | 1 | R2 | RES., 51kΩ, 5%, 1/10W, 0603 | VISHAY, CRCW060351K0JNEA |
| 7 | 1 | R8 | RES., 20kΩ, 1%, 1/10W, 0603 | VISHAY, CRCW060320K0FKEA |
| 8 | 0 | RS3, Rsnb1, Rsnb2 (OPT) | RES., OPTION, 1206 | OPT . |
| 9 | 0 | R9, RUVLO (OPT) | RES., OPTION, 0603 | OPT . |
| Hardware-For Demo Board Only | Hardware-For Demo Board Only | Hardware-For Demo Board Only | Hardware-For Demo Board Only | Hardware-For Demo Board Only |
| 1 | 2 | JP1, JP2 | CONN., HEADER, 1×3, 2mm | SAMTEC, TMM-103-02-L-S |
| 2 | 2 | JP3, JP4 | CONN., HEADER, 1×4, 2mm | SAMTEC, TMM-104-02-L-S |
| 3 | 4 | JP1, JP2, JP3, JP4 | SHUNT, 2mm | SAMTEC, 2SN-BK-G |
| 4 | 10 | TP1, TP4, TP5, TP7, TP9, TP11-TP15 | TEST POINT , TURRET , 0.094" MTG. HOLE | MILL-MAX, 2501-2-00-80-00-00-07-0 |
| 5 | 4 | TP2, TP3, TP8, TP10 | CONN., JACK, BANANA, NON-INSULATED, 0.218" | KEYSTONE, 575-4 |
| 6 | 4 | MH1, MH2, MH3, MH4 | STANDOFF , NYLON, SNAP-ON, 0.500" | KEYSTONE, 8833 (SNAP ON) |

dc147bfa

<!-- image -->

## schematic Diagram

<!-- image -->

<!-- image -->

## DEMO MANUAL DC1477B

<!-- image -->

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

Copyright © 2004, Linear Technology Corporation

<!-- image -->