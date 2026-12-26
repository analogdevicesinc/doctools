<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

The LTC ® 2448 is an 8-/16-channel, high speed, 24-bit ∆∑ ADC  with  ten  selectable  speed/resolution  modes  from 6.9Hz/280nV RMS  to 3.5kHz/25μV RMS . Key DC specifications include 5ppm INL, 5μV offset, 10ppm full-scale error and 20nV/°C offset drift. In the 6.9Hz/280nV RMS  mode, an input normal mode rejection of 50Hz and 60Hz noise is  better  than  a  87dB.  The  accuracy  (offset,  full-scale, linearity, drift) and power dissipation are independent of the speed selected.

## LTC2448: 24-Bit, High Speed, 8-/16-Channel Δ∑ ADC with Selectable Speed/Resolution

easy evaluation of the LTC2448 and may be connected directly to the target application's analog signals while using the DC590 USB serial controller board and supplied software to measure performance. The exposed ground planes allow proper grounding to prototype circuitry. After evaluating with LTC's software, the digital signals can be connected to the application's processor/controller for development of the serial interface.

DC845A is a member of Linear Technology's QuikEval™ family of demonstration boards. It is designed to allow

## BoarD photo

<!-- image -->

Design  files  for  this  circuit  board  are  available  at http://www.linear.com/demo

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks and QuikEval is a trademark of Linear Technology Corporation. All other trademarks are the property of their respective owners.

Figure 1. DC845A Connection Diagram

<!-- image -->

## Quick start proceDure

- n Connect the DC845A to a DC590 USB serial controller using the supplied 14-conductor ribbon cable.
- n Connect the DC590 to a host PC with a standard USB A/B cable.
- n Run the evaluation software supplied with the DC590, or  download  it  from  www.linear.com/software.  The correct program will be loaded automatically.
- n Click  the  COLLECT button to start reading the input voltage.
- n Click the slider at the bottom of the strip chart display to change the oversample ratio (OSR) which will, in turn, change the data output rate.

Figure 1. DC847A Evaluation Software

<!-- image -->

Tools are available for logging data, changing reference voltage, changing the number of points in the strip chart and histogram, and changing the number of points averaged for the DVM display.

dc845af

<!-- image -->

## harDware setup

## JumpErS

Jp1,  Jp3 :  Select  the  source  for  REF + and  REF -,  respectively. REF +  can be 5.00V from the on-board LT1236 reference (default) or supplied externally. REF -can be ground (0V, default) or supplied externally.

Jp2: Select the source for analog COM input, either tied to ground or supplied externally to the COM turret post.

Jp4: Trigger mode; either normal (default) or externally triggered.

Jp7: Trigger input signal. Pin 1 is a 5V logic signal, Pin 2 is ground. When trigger mode is selected on JP3, a rising edge starts a new conversion. Note: Since a conversion cannot be terminated once started, this signal can only be used to slow down the conversion rate.

## CONNECTION TO THE DC590 uSB SErIAL CONTrOLLEr

J2 is the power and digital interface connector. Connect to  the  DC590  USB  serial  controller  with  the  supplied 14-conductor ribbon cable.

## ANALOG CONNECTIONS

Channels  0-7  have  1μF  capacitors  from  the  inputs  to ground. Channels 8-15 do not have capacitors installed, however there are pads for these capacitors on the back of the board. The reason for this is that some applications benefit from a large capacitance at the inputs while others require no capacitance.

Analog signal connections are made via the row of turret posts along the edge of the board. Also, if connecting the board to an existing circuit, the exposed ground planes

## experiments

## INpuT NOISE

Solder  a  short  wire  from  CH0  to  CH1.  Set  the  demo  software to OSR32768 (6.8 samples per second) and check the 2× box. Noise should be approximately 0.056ppm of V REF (280nV).  Next,  select  different  oversample  ratios.  Measured noise for each oversample ratio should be close to the values given in the LTC2448 data sheet.

<!-- image -->

along the edges of the board may be used to form a solid connection between grounds.

GND : Ground turrets are connected directly to the internal analog ground plane.

pWr GND : Power ground; connected to the power return trace.

VCC :  This  is  the  supply  for  the  ADC.  Do  not  draw  any  power from this  point.  External  power  may  be  applied  to  this  point after disabling the switching supply on the DC590. If the DC590 USB serial controller is being used, the voltage must be regulated 5V only, as the isolation circuitry will also be powered from this supply. See the DC590 Quick Start Guide for details.

rEF + , rEF -: These turrets are connected to the LTC2448 REF +   and  REF -pins.  If  the  on-board  reference  is  being  used, the  reference  voltage  may  be  monitored  from  this  point.  An external reference may be connected to these terminals if JP1 and JP3 are configured for external reference.

Note:  The  REF + and  REF -terminals  are  decoupled  to ground with 0.1μF and 10μF capacitors in parallel. Thus, any source connected to these terminals must be able to drive a capacitive load and have very low impedance at DC. Examples are series references that require an output capacitor and C-load stable op amps, such as the LT1219 and LT1368.

CH0-CH15 :  Differential  inputs  to  the  LTC2448.  These inputs may be configured either as single-ended inputs with respect to the COM pin, or adjacent pairs may be configured as differential inputs (CH0-1, CH2-3, etc.).

See note about loading capacitors on CH0-7.

## COmmON mODE rEJECTION

Tie  the  two  inputs  (still  connected  together  from  the previous  experiment)  to  ground  through  a  short  wire, and note the indicated voltage. Tie the inputs to REF + ; the difference should be less than 5μV due to the 120dB CMRR of the LTC2448.

dc845af

## experiments

## INpuT NOrmAL mODE rEJECTION

The LTC2448's SINC4 digital filter is trimmed to strongly reject both 50Hz and 60Hz line noise when operated with the internal conversion clock and oversample ratio 32768 (6.8  samples  per  second).  To  measure  input  normal mode rejection, connect COM to a 2.5V source such as an LT1790-2.5 reference or a power supply. Connect any other input (CH0-CH15) to the same supply through a 10k resistor. Apply a 10Hz, 2V peak-to-peak sine wave to the input through a 1µF capacitor.

Select OSR32768 (6.8 samples per second) and 2× mode in the demo software and start taking data. The input noise

## parts List

| ITEm | QTY | rEFErENCE | pArT DESCrIpTION | mANuFACTurEr/pArT NumBEr |
| - | - | - | - | - |
| 1 | 4 | C3, C7, C10, C13 | CAP., CHIP, X7R, 00.01µF, 16V | AVX, 0603YC103KAT1A, 0603 |
| 2 | 3 | C11, C14, C15 | CAP., CHIP, X7R, 0.1µF, 16V | AVX, 0603YC104MAT1A, 0603 |
| 3 | 10 | C1, C4, C6, C16-C21, C29 | CAP., CHIP, X5R, 1µF, 10V | TAIYO YUDEN, LMK107BJ105MG, 0603 |
| 4 | 3 | C2, C9, C12 | CAP., CHIP, X5R, 4.7µF, 6.3V | TAIYO YUDEN, JMK212BJ475MG, 0805 |
| 5 | 1 | C8 | CAP., CHIP, X5R, 10µF, 6.3V | TDK, C2012X5R0J106M, 0805 |
| 6 | 0 | C22-C28 | OPT. |  |
| 7 | 24 | TP1-TP6, TP8, TP10-TP12, TP14-TP27 | TURRET, TESTPOINT, 0.064" | MILL-MAX, 2308-2 |
| 8 | 0 | TP13, TP28, TP29 | OPT. (SURFACE MOUNT PAD ONLY ) |  |
| 9 | 4 | JP1-JP4 | HEADER, 3-PIN, 1 ROW, 0.079" | COMM-CON, 2802S-03G2 |
| 10 | 4 | FOR (JP1-JP4) | SHUNT, 0.079" CENTER | COMM-CON, CCIJ2MM-138GW |
| 11 | 0 | JP7 | OPT. |  |
| 12 | 0 | J1 (OPT.) | CONN., SMA COAXIAL, STRAIGHT JACK | CONNEX, 132134 |
| 13 | 1 | J2 | HEADER, VERTICAL DUAL, 2x7, 0.079" | MOLEX, 87831-1420 |
| 14 | 1 | R7 | RES., CHIP, 100, 5% | AAC, CR16-101JM, 0603 |
| 15 | 3 | R8, R9, R10 | RES., CHIP, 4.99k, 1% | VISHAY CRCW0603 |
| 16 | 2 | R5, R11 | RES., CHIP, 10k, 5% | AAC, CR16-103JM, 0603 |
| 17 | 0 | R6 | OPT. |  |
| 18 | 1 | U1 | I.C., 24-BIT 8-/16-CHANNEL DELTA SIGMA ADCs | LINEAR TECHNOLOGY, LTC2448UHF, 38QFN |
| 19 | 1 | U4 | I.C., PRECISION REFERENCE | LINEAR TECHNOLOGY, LT1236ACS8-5, SO8 |
| 20 | 1 | U3 | I.C., SERIAL EEPROM | MICROCHIP, 24LC025-I/ST, TSSOP-8 |
| 21 | 1 | U2 | I.C., NONINVERTING MULTIPLEXER | FAIRCHILD, NC7SZ157P6X, SC70 |
| 22 | 1 | U5 | I.C., SINGLE D FLIP-FLOP | ON SEMICONDUCTOR, NL17SZ74US, US8 |

dc845af

<!-- image -->

will be quite large, and the graph of output vs time should show large variations.

Next, slowly increase the frequency to 55Hz. The noise should be almost undetectable in the graph. Note that the indicated noise in ppm may still be above that of the data sheet specification because the inputs are not connected to a DC source.

Change the OSR to 16384 (13.75 samples  per  second).  The noise will increase substantially, as the first notch at this OSR is at 110Hz. Increase the signal generator frequency to 110Hz, and the noise will drop again.

## schematic Diagram

Figure 3. 24-Bit High Speed 8-/16-Channel Delta Sigma ADC

<!-- image -->

<!-- image -->

dc845af

## DEMO MANUAL DC845A

## DEMONSTRATION BOARD IMPORTANT NOTICE

Linear Technology Corporation (LTC) provides the enclosed product(s) under the following AS IS conditions:

This demonstration board (DEMO BOARD) kit being sold or provided by Linear Technology is intended for use for ENGINEErING DEVELOpmENT Or EVALuATION purpOSES ONLY and is not provided by LTC for commercial use. As such, the DEMO BOARD herein may not be complete in terms of required design-, marketing-, and/or manufacturing-related protective considerations, including but not limited to product safety measures typically found in finished commercial goods. As a prototype, this product does not fall within the scope of the European Union directive on electromagnetic compatibility and therefore may or may not meet the technical requirements of the directive, or other regulations.

If this evaluation kit does not meet the specifications recited in the DEMO BOARD manual the kit may be returned within 30 days from the date of delivery for a full refund. THE FOREGOING WARRANTY IS THE EXCLUSIVE WARRANTY MADE BY THE SELLER TO BUYER AND IS IN LIEU OF ALL OTHER WARRANTIES, EXPRESSED, IMPLIED, OR STATUTORY, INCLUDING ANY WARRANTY OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE. EXCEPT TO THE EXTENT OF THIS INDEMNITY, NEITHER PARTY SHALL BE LIABLE TO THE OTHER FOR ANY INDIRECT , SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES.

The user assumes all responsibility and liability for proper and safe handling of the goods. Further , the user releases LTC from all claims arising from the handling or use of the goods. Due to the open construction of the product, it is the user's responsibility to take any and all appropriate precautions with regard to electrostatic discharge. Also be aware that the products herein may not be regulatory compliant or agency certified (FCC, UL, CE, etc.).

No License is granted under any patent right or other intellectual property whatsoever. LTC assumes no liability for applications assistance, customer product design, software performance, or infringement of patents or any other intellectual property rights of any kind.

LTC currently services a variety of customers for products around the world, and therefore this transaction is not exclusive .

please read the DEmO BOArD manual prior to handling the product . Persons handling this product must have electronics training and observe good laboratory practice standards. Common sense is encouraged .

This notice contains important safety information about temperatures and voltages. For further safety concerns, please contact a L TC application engineer .

Mailing Address:

Linear Technology 1630 McCarthy Blvd. Milpitas, CA 95035

Copyright © 2004, Linear Technology Corporation dc845af

<!-- image -->

<!-- image -->