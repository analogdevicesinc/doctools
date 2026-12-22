<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit 780A is a constant-current 1.4MHz white  LED  driver  featuring  the  L T ® 1618.  The  board  is optimized for 3.5V LED forward voltage output at 320mA load current and a single lithium-ion input voltage range of 3.3V to 4.2V . With its high frequency, constant-current amplifier , internal power switch, low quiescent current, 1.4MHz  switching  frequency  and  thermally  enhanced package, the LT1618 is a very versatile and powerful IC for driving 1W LEDs (such as a Luxeon LED, not installed) that require either step-up and step-down capability from lithium-ion supplies or step-up capability from 2-cell 1.8V to  3.0V  supplies  used  in  very  compact  handheld  solutions.

The  LT1618  1.4MHz  switching  frequency  allows  all  of the components to be small, surface mount devices. The current-mode control topology creates fast transient response and good loop stability with a minimum number of external components. The constant-current amplifier provides constant-current sensing without the need of an

## PERFORMANCE SUMMARY (T A  = 25°C)

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Input Voltage Range |  | 3.3V to 4.2V |
| LED OFF Input Current | V IN = 3.6V, LED OFF | 4µA |
| V LED | V IN = 3.3V to 4.2V, BRIGHTNESS OFF, Luxeon LED | 3.2V |
|  | V IN = 3.3V to 4.2V, BRIGHTNESS ON, Luxeon LED | 3.4V |
| I LED | V IN = 3.3V to 4.2V, BRIGHTNESS OFF, Luxeon LED | 250mA |
|  | V IN = 3.3V to 4.2V, BRIGHTNESS ON, Luxeon LED | 500mA |
| LED Ripple Current | V IN = 3.6V | 35mA P-P |
| Switching Frequency | V IN = 3.3V to 4.2V | 1.4MHz |
| Efficiency | V IN = 3.6V, BRIGHTNESS OFF, Luxeon LED | 71% |
|  | V IN = 3.6V, BRIGHTNESS ON, Luxeon LED | 65% |

<!-- image -->

## DEMO MANUAL DC780A

## LT1618 Constant-Current 1.4MHz White LED Driver

external operational amplifier as used in other constantcurrent LED driver DC/DC converters.

The ON/OFF pushbutton is used to manually turn on the LED. The BRIGHTNESS pushbutton is used to pulse the LED in a brighter , higher current mode when the LED is ON. The I ADJ  terminal can be used to program the LED current. The V LED + and V LED -terminals can be used to monitor the LED forward voltage.

The LT1618 data sheet gives a complete description of the part including operation and applications information. The data sheet must be read in conjunction with this Quick Start Guide for demonstration circuit 780A.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## QUICK START PROCEDURE

Demonstration circuit 780A is easy to set up to evaluate the  performance  of  the  L T1618.  Refer  to  Figure  1  for proper  measurement  equipment  setup  and  follow  the procedure below:

NOTE: Make sure that the input voltage does not exceed 4.2V .

NOTE: The I ADJ  (current adjust) function is optional and its terminal can be left floating (disconnected) if not being used.

1. Connect the power supply (with power off) LED and meters as shown in Figure 1.
2. After all  connections are made, turn on input power and verify that the LED turns on when the ON/OFF button is depressed.

Figure 1. Proper Measurement Equipment Setup

<!-- image -->

NOTE: If the LED is not on, make sure that the current limit on the supply is not set too low.

3. While depressing the ON/OFF button, pulse the  BRIGHTNESS  button  (pulse  only  for  less  than  one  second intervals) and observe the LED brightness increasing in a flash-type manner .
4. Once the operation of the LED is established, adjust the supply within the operating range and observe the LED brightness, LED forward voltage, efficiency and other parameters.

<!-- image -->

## OPTIONAL FUNCTIONS

## I ADJ  (CURRENT ADJUST)

The ON/OFF and BRIGHTNESS pushbuttons are used to manually demonstrate how bright a LED is with  250mA and 500mA of LED current. For some applications, adjustable brightness at levels other than the two constant-current settings mentioned above is desirable.

Please see the LT1618 data sheet for more information on the I ADJ  pin function.

<!-- image -->

Figure 2. Implementation of the I ADJ  Function Using a 1.65V 10kHz PWM Signal and an RC Filter for LED Dimming.

<!-- image -->

## TIMER-CONTROLLED ON/OFF AND FLASH

The LT1618 has a SHDN pin that is used to control the LED ON/OFF function on demonstration circuit 780A. The ON/OFF momentary pushbutton is manually controlled. An external signal can be used to turn the LED ON and OFF by replacing the ON/OFF pushbutton and R6 pulldown resistor with an external signal. To control a pulse of extra-bright light (maximum current) another external signal can drive a low impedance MOSFET replacing the BRIGHTNESS momentary pushbutton. This is sometimes referred to as flash mode and torch mode (lower current, brightness OFF). Please see Figure 3 for details.

Figure 3. Implementation of the Flash and Torch Modes Using External Timing Devices. Flash Mode is 500mA Pulsed LED Current and Torch Mode is 250mA.

<!-- image -->

Figure 4. DC780A Typical Efficiency (T A  = 25°C) LED Used = L × HL - BW02

<!-- image -->

## OPTIONAL FUNCTIONS

<!-- image -->

400ns/DIV

Figure 5. DC780A LED Has Constant Current with Low Ripple. LED ON, BRIGHTNESS OFF . CH4 is LED Current 50mA/DIV

<!-- image -->

400ns/DIV

Figure 6. DC780A LED Has Constant Current with Low Ripple. LED ON, BRIGHTNESS ON. CH4 is LED Current 100mA/DIV

<!-- image -->

## OPTIONAL FUNCTIONS

<!-- image -->

Figure 7. DC780A LED Turn-On T ransient is Quick and without Overshoot. BRIGHTNESS OFF . CH1 is LED Forward Voltage, CH4 is LED Current 50mA/DIV

<!-- image -->

Figure 8. DC780A LED Turn-On T ransient is Quick and without Overshoot. BRIGHTNESS ON. CH1 is LED Forward Voltage, CH4 is LED Current 100mA/DIV

<!-- image -->

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 1 | C1 | CAP, X5R 1µF 10V 20% 0603 | TAIYO YUDEN LMK107BJ105MA |
| 2 | 1 | C2 | CAP, X5R 4.7µF 10V 20% 0805 | AVX 0805ZD475MAT |
| 3 | 1 | C3 | CAP, X5R 0.1µF 10V 10% 0402 | AVX 0402ZD104KAT |
| 5 | 1 | D2 | DIODE, SCHOTTKY BARRIER | PHILIPS PMEG2010EA |
| 7 | 1 | L1 | INDUCTOR, 10µH | COOPER SD25-100 |
| 8 | 1 | R1 | RES, 124k 1% 1/16W 0402 | AAC CR05-1243FM |
| 9 | 1 | R2 | RES, 866k 1% 1/16W 0402 | AAC CR05-8663FM |
| 10 | 1 | R3 | RES, 0.10Ω 1% 1/16W 0603 | AAC CRL16-R100FOM |
| 11 | 1 | R4 | RES, 2.2MΩ 5% 1/16W 0402 | AAC CR05-225JM |
| 12 | 1 | R5 | RES, 1MΩ 5% 1/16W 0402 | AAC CR05-105JM |
| 15 | 1 | U1 | IC, LT1618EDD | LINEAR TECHNOLOGY LT1618EDD |
| Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components |
| 1 | 0 | D1 | LED, OPT | OPT |
| 13 | 0 | R6 | RES, 0603 OPT | OPT |
| Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) |
| 14 | 2 | SW1, SW2 | SWITCH, MOMENTARY, PUSH BUTTON | PANASONIC EVQPJS05K |
| 6 | 5 | E1 TO E5 | TURRETS | MILL-MAX-2501-2 |

<!-- image -->

## SCHEMATIC DIAGRAM

<!-- image -->

<!-- image -->

dc780af

7

## DEMO MANUAL DC780A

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

<!-- image -->