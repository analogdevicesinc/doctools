<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit  1333A  features  the  L TC ® 2640,  a 12-bit  SPI  DAC.  This  device  establishes  a  new  benchmark for size and integration of 12-bit DACs and onboard reference.

The DC1333A may be connected directly to the target application's analog signals while using the DC590 USB serial controller board and supplied software to measure

## DEMO BOARD VARIATIONS

| DEMO BOARD TYPE | LTC2640 VARIATION | RESOLUTION (BITS) | POWER-UP | FULL-SCALE |
| - | - | - | - | - |
| DC1333A-A | LTC2640AITS8-LM12 | 12 | Mid-Scale | 2.5V |
| DC1333A-B | LTC2640AITS8-LZ12 | 12 | Zero | 2.5V |
| DC1333A-C | LTC2640AITS8-HM12 | 12 | Mid-Scale | 4.096V |
| DC1333A-D | LTC2640AITS8-HZ12 | 12 | Zero | 4.096V |

## BOARD PHOTO

<!-- image -->

Figure 1. DC1333A Connection Diagram

<!-- image -->

## DEMO MANUAL DC13A

## LTC2640 Single 12-Bit SPI V OUT  DAC with Internal Reference

performance. After evaluating with Linear Technology's software, the digital signals can be connected to the end application's processor

Design  files  for  this  circuit  board  are  available  at http://www.linear.com/demo/DC1333A

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks and QuikEval is a trademark of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## QUICK START PROCEDURE

1. Connect the DC1333A to a DC590 USB serial controller using the supplied 14-conductor ribbon cable.
2. Connect the DC590 to the host PC with a standard USB A/B cable.
3. Run  the  QuikEval™  evaluation  software  supplied with  the  DC590  or  download  it  from  www.linear. com/software. The correct program will be loaded automatically.

Options are available to display the DAC output in voltage, hex code, or decimal count. Additionally, the reference voltage may be changed to reflect an actual measured value, such that the output voltage matches the theoretical output voltage. The reference mode may be changed from internal reference to external reference.

Features may be periodically added to the software. See the software's help menu for the latest information.

<!-- image -->

Figure 2. QuikEval Software

<!-- image -->

## HARDWARE SETUP

## JUMPERS

\_CLR/REF\_SEL: On the B and D versions of the demo board, this is not populated. On the A and C versions of the demo board, this is used to determine the reference input.

## ANALOG CONNECTIONS

DAC outputs are provided on the row of turret posts at the edge of the board.

<!-- image -->

## GROUNDING AND POWER CONNECTIONS

Power (V CC ): Normally, the DC1334A is powered by the DC590 controller. V CC  can be supplied to the 5V turret, however the power supply on the DC590 must be disabled! Refer to the DC590 Quick Start Guide for more details on this mode of operation.

Grounding: Three ground posts are provided.

## SCHEMATIC DIAGRAM

<!-- image -->

<!-- image -->

## REVISION HISTORY

| BOARD REV | DATE | DESCRIPTION | PAGE NUMBER |
| - | - | - | - |
| A | 04/16 | Corrected Part #s Removed BOM | 1 |

<!-- image -->

## DEMO MANUAL DC1333A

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