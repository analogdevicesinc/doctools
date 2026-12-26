<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit 579A features the LTC2600 octal 16-bit DAC. This device establishes a new board density benchmark for 16-bit DACs and advances performance standards for output drive, crosstalk and load regulation in single supply, voltage-output multiple DACs.

The DC579A has many features for evaluating the performance of the LTC2600. Onboard 5V and 4.096V precision references are  provided,  and  the  LTC2600  may  be  powered by the 5V reference for evaluating rail-to-rail operation.

## PERFORMANCE SUMMARY

| PARAMETER | CONDITIONS | VALUE |
| - | - | - |
| Resolution |  | 16 Bits |
| Monotonicity | V CC = 5V, V REF = 4.096V | 16 Bits |
| Differential Nonlinearity | V CC = 5V, V REF = 4.096V | ±1LSB |
| Integral Nonlinearity | V CC = 5V, V REF = 4.096V | ±12LSB Typical |
| Load Regulation | V CC = V REF = 5V, Mid-Scale I OUT = ±15 mA | 2LSB/mA Max |
| DC Crosstalk | Due to Load Current Change on Any Other Channel | 3.5µV/mA |

## BOARD PHOTO

<!-- image -->

Figure 1. DC579A Demo Board

<!-- image -->

## DEMO MANUAL DC579A

## LTC2600 Octal 16-Bit DAC

Another feature of this board is the onboard LTC2428 20bit ADC for monitoring DAC output voltage. The 16ppm total error of this device is adequate for taking meaningful measurements of various LTC2600 parameters.

Design  files  for  this  circuit  board  are  available  at http://www.linear.com/demo

L , L T , L TC, L TM, µModule, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## QUICK START PROCEDURE

- n Connect the DC579A to a DC590 USB serial controller using the supplied 14-conductor ribbon cable.
- n Connect the DC590 to a host PC with a standard USB A/B cable.
- n Run the evaluation software supplied with the DC590 or  download  it  from  www.linear.com/software.  The correct control panel will be loaded automatically.
- n Click the COLLECT button to begin outputting codes to the DACs and reading back the resulting output voltage for each DAC.

Complete software documentation is available from the Help menu item, as features may be added periodically.

Figure 2. Evaluation Software

<!-- image -->

troller board. Selecting the 5V reference for V CC and V REF allows  characterization  of  rail-to-rail  operation  of  the LTC2600.

## ANALOG CONNECTIONS

DAC Outputs : The eight DAC outputs from the LTC2600 are brought out to turrets labeled DAC A through DAC H. These may be connected to external instruments or other circuitry. DAC outputs are not in alphabetical order on the circuit board.

dc579af

<!-- image -->

## HARDWARE SETUP

## JUMPERS

JP1 (ADC Disable): Set to ON for normal operation, with the onboard ADC enabled. For very sensitive noise measurements, the ADC may be disabled. The software will then display a positive full-scale reading.

JP2 (V REF  Select): Either a 5V or 4.096V reference can be selected. To apply an external reference through the VREF  turret, remove this jumper.

JP3 (V CC  Select): V CC  is taken either from the onboard 5V reference or the 5V regulated supply from the con-

## HARDWARE SETUP

VREF : The  V REF   turret  is  connected  directly  to  the  reference terminals of the LTC2600 and LTC2428 ADC. When one of the  onboard  references  is  being  used,  the  reference  voltage may be monitored at this point. An external reference may also be applied to this turret after removing JP2.

## GROUNDING AND POWER CONNECTIONS

Power (V CC ): Normally the DC579A is powered by the DC590  controller.  V CC   can  be  supplied  to  this  turret, however the power supply on DC590 must be disabled!

Refer to the DC590 Quick Start Guide for more details on this mode of operation.

Grounding :  Separate  power  and  signal  grounds  are  provided. Any large currents drawn from the DAC outputs should be returned to power ground. Also, if an external power supply is connected, power ground should be used. Signal ground is connected to the exposed ground planes at the top and bottom edges of the board, and to the two turrets labeled 'Gnd.' Use signal ground as the reference point for measurements and connections to external circuits.

Figure 3. DC579A Setup

<!-- image -->

VCC  may be slightly lower than V REF , which may affect the full-scale error. Selecting the 5V reference as the source for V CC  overcomes this, however the total current that the LTC2600 can source will be limited to approximately 5mA.

Using an external  power  supply  is  highly  recommended  for these experiments, especially those that draw significant current. Refer to the DC590 Quick Start Guide for details.

## RESOLUTION

The onboard LTC2428 ADC has an input resolution of 6μV. This will easily resolve a 1LSB (76μV for V REF  = 5V,

dc579af

<!-- image -->

## EXPERIMENTS

The following experiments are intended to demonstrate some of the outstanding features of the LTC2600. All can be  performed  using  the  onboard  LTC2428  to  monitor the DAC output voltage. The indicated output voltage will typically agree with an HP3458A voltmeter to five digits. If a DAC will be sinking or sourcing a significant current, then the output voltage should be measured as close to the DAC as possible.

Most of the data sheet specifications use a 4.096V reference, so this is the preferred reference to use for these experiments. Using the 5V reference has the limitation that

<!-- image -->

## EXPERIMENTS

62.5μV for V REF  = 4.096V) change in the LTC2600 output. Set  one  of  the  DAC  channels  to  a  voltage  close  to  mid-scale. Select the FINE slider on the control panel with the mouse and use the right and left arrow keys to step the output by single LSBs. The change should be clearly visible in the output graph. Note: It may be necessary to wait for the graph to clear if a large step has just occurred. This can be sped up by disabling all other DAC channels in the software by unchecking them.

## INTEGRAL NONLINEARITY

A  rough  measurement  of  INL  can  be  taken  using  the  onboard ADC. Measure one of the LTC2600 outputs at code 256 and 65,535 and calculate the slope and intercept using a spreadsheet. Next, take several readings at intermediate points. The readings should not deviate from the calculated line by more than 64LSBs, and they will typically be within 12LSBs.

## LOAD REGULATION/DC OUTPUT IMPEDANCE

Select 'Regulator' for V CC  source. Set one of the outputs to mid-scale (code 32768). Source or sink 15mA from one of the DAC outputs by pulling it to power ground or VCC  with an appropriate value resistor. The voltage change should be less than 2.25mV, corresponding to an output

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 1 | 1 | C10 | CAP., CHIP, NPO, 100pF, 50V | AVX, 06035A101JAT0603 |
| 2 | 7 | C1-C6, C9 | CAP., CHIP, X7R, 0.1µF, 16V | AVX, 0603YC104MAT1A0603 |
| 3 | 1 | C8 | CAP., CHIP, X5R, 1µF, 16V | TAIYO YUDEN, EMK212BJ105MG0805 |
| 4 | 1 | C7 | CAP., CHIP, X5R, 4.7µF, 6.3V | TAIYO YUDEN, JMK212BJ475MG0805 |
| 5 | 13 | TP3-TP15 | TURRET, TESTPOINT, 0.064" | MILL-MAX, 2308-2 |
| 6 | 0 | TP1, TP2, TP16 | OPT. |  |
| 7 | 3 | JP1-JP3 | HEADER, 3-PIN, 1 ROW, 0.079" | COMM-CON, 2802S-03-G1 |
| 8 | 3 | FOR (JP1-JP3 ) | SHUNT, 0.079" CENTER | COMM-CON, CCIJ2MM-138G |
| 9 | 1 | J1 | CONNECTOR, DUAL 2x7, 0.079" | MOLEX, 87331-1420 |
| 10 | 1 | R8 | RES., CHIP, 22Ω, 5% | AAC, CR16-220JM0603 |
| 11 | 3 | R1, R3, R4 | RES., CHIP, 4.99k, 1% | AAC, CR16-4991FM0603 |
| 12 | 4 | R2, R5, R6, R7 | RES., CHIP, 7.5k, 5% | AAC, CR16-752JM0603 |
| 13 | 1 | U2 | I.C., OCTAL, 16-BIT DAC | LINEAR TECHNOLOGY, LTC2600CGN, SSOP-16 |

dc579af

<!-- image -->

impedance of 0.15Ω. Output impedance is typically less than 0.030Ω. Note: Measure DAC voltage at the output pin if using a voltmeter.

## ZERO-SCALE ERROR

Set  one  of  the  DACs  to  code  0.  The  measured  output  should be less than 9mV, and will typically be less than 1mV.

## OFFSET ERROR

Set  one  of  the  DACs  to  code  256.  The  output  voltage  should be within 1mV of the correct value, or V REF  × 256/65535.

## GAIN ERROR

Set one of the DACs to code 65,535. The output voltage should be within 0.7% of V REF , and will typically be within 0.2%.

## DC CROSSTALK

Set all DACs to mid-scale. Connect a 250Ω resistor from one output to V CC  or power ground (to sink or source 10mA, respectively, when the 5V reference is being used). A given output should not change by more than 3.5μV per milliamp of output current in all other DACs combined.

## PARTS LIST

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 14 | 1 | U3 | I.C., 8-CHANNEL 20-BIT ADC | LINEAR TECHNOLOGY, LTC2428CG, SSOP-28 |
| 15 | 1 | U5 | I.C., MICROPOWER PRECISION LOW DROPOUT | LINEAR TECHNOLOGY, LT1461ACS8-4, SO8 |
| 16 | 1 | U4 | I.C., PRECISION REFERENCE | LINEAR TECHNOLOGY, LT1236ACS8-5, SO8 |
| 17 | 1 | U1 | I.C., SERIAL EEPROM | MICROCHIP, 24LC025, TSSOP-8 |

<!-- image -->

<!-- image -->

## DEMO MANUAL DC579A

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