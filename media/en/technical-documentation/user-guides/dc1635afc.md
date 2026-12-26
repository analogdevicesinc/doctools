<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit 1635A features the L TC ® 4412HVIS6 and L TC4414EMS8, low loss  PowerPath™ controllers.  Each controller is capable of automatically switching between primary and auxiliary power sources for a single output. There are two electrically isolated circuits, one for each IC, for  independent  evaluation.  The  L TC4412  circuit  is  intended for  lower  current  loads,  while  the  L TC4414  circuit  is  capable of driving larger PMOS devices for higher current loads.

The input supply voltage ranges are from 2.5V to 36V for LTC4412 and 5V to 36V for L TC4414. As initially  configured with the default MOSFET , the LTC4412 circuit maximum input voltage is 18V . The L TC4412 and LTC4414 circuit current limits are 2A and 8A respectively.

## PERFORMANCE SUMMARY

## LTC4412/LTC4414: Dual Low Loss High Voltage PowerPath Controllers

The primary power paths can be controlled with external logic applied to the CTL pins. PowerPath status can be monitored using the  STAT  pins.  Evaluation  of  higher  current or more complex sourcing systems can be accomplished by installing  additional  ICs,  as  well  as  paralleling  the  inputs and/or outputs using the optional supplied pads. Multiple standard MOSFET package options are also available on each circuit for evaluation convenience.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo/DC1635A

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks and PowerPath is a trademark of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## Specifications are at T A  = 25°C

| PARAMETER | CONDITIONS | VALUE | UNIT |
| - | - | - | - |
| Minimum LTC4412 Input Voltage | V IN1 | 2.5 | V |
| Maximum LTC4412 Input Voltage | V IN1 and V AUX1 | 18 | V |
| LTC4412 Maximum Current | MOSFET Limited | 2 | A |
| Minimum LTC4414 Input Voltage | V IN2 and V AUX2 | 5 | V |
| Maximum LTC4414 Input Voltage | V IN2 and V AUX2 | 36 | V |
| LTC4414 Maximum Current | MOSFET Limited | 8 | A |

<!-- image -->

## QUICK START PROCEDURE

Demonstration circuit 1635A is easy to set up to evaluate the performance of LTC4412 and LTC4414. Refer to Figure 1  for  proper  measurement  equipment  setup  of  both  circuits and follow the procedures below.

## LTC4412 Circuit

1. With  all  power  off,  connect  auxiliary  (V AUX1 )  and  primary (V IN1 ) power supplies capable of 2A each, the system load and meters as shown in Figure 1.
2. Preset the system load to 0A and the input supplies to 0V , 0A current limit.
3. Connect the system load to the output terminals, V OUT1 and GND1.
4. Turn on the supplies, setting the current limit up to 2A. Adjust the voltages to the desired value, up to 18V . The higher voltage of the two supplies should appear at the output.
5. Turn the load on and adjust as necessary.
6. Adjust  the  supplies  and  observe  how  the  output  switches over to follow the higher voltage of the two sources.

## LTC4414 Circuit

1. With  all  power  off,  connect  auxiliary  (V AUX2 )  and  primary (V IN2 ) power supplies capable of 8A each, the system load, and meters as shown in Figure 1.
2. Preset the system load to 0A and the input supplies to 0V , 0A current limit.
3. Connect the system load to the output terminals, V OUT2 and GND2.
4. Turn on the supplies, setting the current limit up to 8A. Adjust the voltages to the desired value, up to 36V . The higher voltage of the two supplies should appear at the output.
5. Turn the load on and adjust as necessary.
6. Adjust  the  supplies  and  observe  how  the  output  switches over to follow the higher voltage of the two sources.

## Optional

7. For improved current handling, install additional MOSFETs, select from different package footprints, or shunt the two circuits at V IN , V OUT  and GND.
8. For  source-load  back-to-back  isolation,  remove  jumpers JMP1 and JMP2, and/or JMP3 and JMP4, then install additional MOSFETs back-to-back as shown in Figure 2.
9. For external control of the primary source power path, remove the 0Ω jumper on the CTL1 or CTL2 pin, R2 or R5 respectively. Apply the logic-control signal on CTL1 or CTL2 as necessary.

<!-- image -->

## QUICK START PROCEDURE

<!-- image -->

Figure 1. Test Setup of DC1635A

<!-- image -->

## QUICK START PROCEDURE

Figure 2a. Standard Configurations with Automatic Switchover Between Sources

<!-- image -->

Figure 2b. Optional, Fully-Isolated Configurations with External Logic Control

<!-- image -->

Diodes shown are body diodes of their respective MOSFETs. Do not install extra diodes or the operation of the power paths may be compromised.

dc1635afc

<!-- image -->

## QUICK START PROCEDURE

<!-- image -->

Figure 2c. Optional, High Side Switch with Logic Control and Status Output (Requires 0Ω Jumper Across Drain-Source Pins of Q7)

Figure 2d. Optional, High Current Dual Battery Load Sharing with Automatic Switchover and Status Output

<!-- image -->

<!-- image -->

Figure 2e. Optional, Dual Battery Charging with Logic Select and Status Output

<!-- image -->

dc1635afc

## SCHEMATIC DIAGRAMS

<!-- image -->

dc1635afc

<!-- image -->

## SCHEMATIC DIAGRAMS

<!-- image -->

<!-- image -->

dc1635afc

## SCHEMATIC DIAGRAMS

<!-- image -->

dc1635afc

<!-- image -->

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 4 | C OUT1 , C IN1 , C OUT2 , C IN2 | CAP ., X7R, 0.1µF , 50V , 10% 0805 | AVX, 08055C104KAT2A |
| 2 | 1 | Q1 | DUAL P-CHAN., 20V/4.5A | VISHAY, SiA921EDJ-T1-GE3 |
| 3 | 2 | Q2, Q3 | MOSFET P-CHAN., 40V/10A | VISHAY, Si7463DP-T1-GE3 |
| 4 | 1 | R1 | RES., CHIP , 690k, 1%, 0603 | VISHAY, CRCW0603690KFKEA |
| 5 | 1 | R3 | RES., CHIP , 100k, 1%, 0603 | VISHAY, CRCW0603100KFKEA |
| 6 | 2 | R5, R6 | RES., CHIP , 0Ω, 0603 | VISHAY, CRCW06030000Z0EA |
| 7 | 1 | U1 | I.C., LTC4412HVIS6 | LINEAR TECH., LTC4412HVIS6#PBF |
| 8 | 1 | U2 | I.C., LTC4414EMS8 | LINEAR TECH., LTC4414EMS8#PBF |
| Additional Circuit Components | Additional Circuit Components | Additional Circuit Components | Additional Circuit Components | Additional Circuit Components |
| 1 | 0 | Q6, Q12, Q13 | OPT | VISHAY, SiA921EDJ-T1-GE3 |
| 2 | 0 | Q4, Q5, Q7, Q8, Q14, Q15 | OPT | VISHAY, Si7463DP-T1-GE3 |
| 3 | 0 | Q16, Q17, Q18, Q19 | OPT | VISHAY, Si7905DN-T1-E3 |
| 4 | 4 | JMP1, JMP2, JMP3, JMP4 | JUMPER, 1206 | TEPRO, RN6087 |
| 5 | 2 | R2, R4 | RES., CHIP , 560k, 1%, 0603 | VISHAY, CRCW0603560KFKEA |
| 6 | 0 | JMP5, JMP6, JMP7, JMP8 | RES., 0603 OPT |  |
| 7 | 0 | U3 | I.C., LTC4414EMS8 OPT | LINEAR TECH., LTC4414EMS8#PBF |
| 8 | 0 | U4 | I.C., LTC4412HVIS6 OPT | LINEAR TECH., LTC4412HVIS6#PBF |
| Hardware-For Demo Board Only | Hardware-For Demo Board Only | Hardware-For Demo Board Only | Hardware-For Demo Board Only | Hardware-For Demo Board Only |
| 1 | 18 | E1, E2, E3, E4, E5, E6, E7, E8, E9, E10 | TEST POINT , TURRET , 0.095" | MILL-MAX, 2501-2-00-80-00-00-07-0 |
|  |  | E11, E12, E13, E14, E15, E16, E17, E18 | TEST POINT , TURRET , 0.095" | MILL-MAX, 2501-2-00-80-00-00-07-0 |
| 2 | 12 | J1, J2, J3, J4, J5, J6, J7, J8, J10, J11, J12 | BANANA JACK | KEYSTONE, 575-4 |
| 3 | 4 | (STAND OFF) | STAND OFF , NYLON 0.25" | KEYSTONE, 8831 (SNAP ON) |

dc1635afc

<!-- image -->

<!-- image -->

## DEMO MANUAL DC1635A

## DEMO MANUAL DC1635A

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

Copyright © 2004, Linear Technology Corporation dc1635afc

<!-- image -->

<!-- image -->