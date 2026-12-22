<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

Demonstration circuit 961 features an L T ® 1994, low noise, low distortion, fully differential amplifier . The LT1994 is a high precision, very low noise, low distortion, fully differential input/output amplifier (see Table 1). The LT1994's output common mode voltage is independent of the input common mode voltage, and is adjustable by applying a voltage on the V OCM  pin. The DC961 board contains an LT1994 amplifier configured as a unity gain differential amplifier with 499Ω feedback and input resistors. Gains greater than one require changing the input resistors to a value lower than 499Ω (refer to Figure 2). In addition, DC961 has surface mount pads and traces for resistors and capacitors for building first and second order fully differential filter circuits. The differential outputs of DC961 can be configured with a first order RC network for driving the differential inputs of an analog-to-digital converter (ADC).

<!-- image -->

Figure 1. DC961B

<!-- image -->

## DeMo MAnuAL Dc961B

## LT1994 Low Noise, Low Distortion, Fully Differential Amplifier/Driver

Connection to the differential input and output of a DC961 is through SMA connectors. Onboard jumpers configure the DC961 for dual or single power supply operation. The differential input of a DC961 is AC coupled with 1µF capacitors for ease of use as a dual or a single supply circuit. DC coupling to the DC961 input is provided through the shorting of the input capacitors with 0Ω surface-mount resistor jumpers.

Table 1. LT1994 Noise and Distortion

| Differential Input Referred Voltage Noise Density | 3nV/ RT Hz |
| - | - |
| Distortion, 2V P-P Differential Input, V S = 3V, f IN = 1MHz, R LOAD = 800Ω 2nd Harmonic | 99dBc |
| 3rd Harmonic | 96dBc |

## Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo/DC961B

- L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Analog Devices, Inc. All other trademarks are the property of their respective owners.

Figure 2. Typical Application for an LT1994

<!-- image -->

## Quick test proceDure

## A. Single-Ended Input to Differential Output

1. Connect to a DC961 a dual power supply, a function generator and an oscilloscope as shown in Figure 3 (the 50Ω termination on J2 input is used to balance the 50Ω generator impedance on J1 input).
2. Set the function generator for a 1V P-P , 100kHz sinewave and turn on the power supply.
3. The channel 2 input of the oscilloscope is in phase with the DC961 input and the channel 1 input is 180 degrees out of phase with the DC961 input. The single-ended output shown on channel 1 or 2 is a 0.5V P-P  sinewave (a 1V P-P differential output).

Note 1: The LT1994 can directly drive at least a 25pF capacitive load at each output. However the LT1994 can drive directly a low frequency sinewave (100kHz or less) into a capacitive load of up to 100pF. In this Quick Test Procedure,  the  output  signal  is  a  sinewave  and  each LT1994 output drives the capacitance of a 24 inch or less cable plus the input capacitance of the oscilloscope input, a capacitive load of 70pF (30pF per foot for the coax cable and 10pF for the oscilloscope input). For testing the transient response of the LT1994 to a squarewave or a pulse, use a 10x low capacitance oscilloscope probe to monitor the DC961 output at J3 or J4.

Figure 3. Single-Ended Input to Differential Output Quick Test Setup

<!-- image -->

## Quick test proceDure

<!-- image -->

DC961b F04

Figure 4. Input and Output Common Mode Quick Test Setup

## B.  DC  Coupled  Inputs  and  Output  Common  Mode Voltage Adjustment

1. On the DC961, install 0603 0Ω resistors at R1 and R10 to short input capacitors C8 and C12 respectively (see DC961 schematic).
2. Connect DC961 as shown in Figure 4 (JP1 to PWR\_ON, JP2 to SINGLE, and JP3 to EXT V OCM ).
3. Apply an input signal with a DC offset (V IN CM) 0V to V +  -1.25V. The output common mode (V OCM ) can be set independently of the V IN CM from 1.1V to V + -0.8V. This adjustment is made by applying a DC voltage at EXT V OCM .

## Quick test proceDure

## C. Driving the Analog Inputs of an ADC

Figure 5 shows the DC961 output components when driving an ADC. Optimum values for the DC961 output components when driving an LTC2202/LTC2203 or LTC2245/ LTC2246 ADC.

Figure 5. DC961 Output Component Values

<!-- image -->

## D. Using a DC961 to Implement a Fully Differential, Second Order Lowpass Filter .

Figure 6. A DC961 Configured as a Second Order Lowpass Filter

<!-- image -->

Figure 7. Fully Differential, 2nd Order , Lowpass Filter Design Schematic

<!-- image -->

## Quick test proceDure

## Design Procedure

The following procedure is from the LT1994 data sheet. The design schematic resistor and capacitor designators have the following correspondence with the DC961 resistor and capacitor designators:

| Design Schematic | DC961 |
| - | - |
| R11 | Z1 |
| R21 | R3 |
| R31 | R9 |
| C11 | C11 |
| C21 | C5 |
| C22 | C6 |
| R12 | Z2 |
| R22 | R7 |
| R32 | R8 |

## Differential 2nd Order Butterworth Lowpass Filter

<!-- formula-not-decoded -->

Component Calculation:

<!-- formula-not-decoded -->

- = C11
1.  Calculate  an  absolute  value  for  C2  (C2 abs )  using  a specified -3dB frequency

<!-- formula-not-decoded -->

2. Select a standard 5% capacitor value nearest the absolute value for C2(C1 = 10 · C2)
3. Calculate R3, R2 and R1 using the standard 5% C2 value, the specified f 3dB  and the specified passband gain (G N ):

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## DEMO MANUAL DC961B

## DEMONSTRATION BOARD IMPORTANT NOTICE

Linear Technology Corporation (LTC) provides the enclosed product(s) under the following AS IS conditions:

This demonstration board (DEMO BOARD) kit being sold or provided by Linear Technology is intended for use for ENGINEERING DEVELOPMENT OR EVALUATION PURPOSES ONLY and is not provided by LTC for commercial use. As such, the DEMO BOARD herein may not be complete in terms of required design-, marketing-, and/or manufacturing-related protective considerations, including but not limited to product safety measures typically found in finished commercial goods. As a prototype, this product does not fall within the scope of the European Union directive on electromagnetic compatibility and therefore may or may not meet the technical requirements of the directive, or other regulations.

If this evaluation kit does not meet the specifications recited in the DEMO BOARD manual the kit may be returned within 30 days from the date of delivery for a full refund. THE FOREGOING WARRANTY IS THE EXCLUSIVE WARRANTY MADE BY THE SELLER TO BUYER AND IS IN LIEU OF ALL OTHER WARRANTIES, EXPRESSED, IMPLIED, OR STATUTORY, INCLUDING ANY WARRANTY OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE. EXCEPT TO THE EXTENT OF THIS INDEMNITY, NEITHER PARTY SHALL BE LIABLE TO THE OTHER FOR ANY INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES.

The user assumes all responsibility and liability for proper and safe handling of the goods. Further, the user releases LTC from all claims arising from the handling or use of the goods. Due to the open construction of the product, it is the user's responsibility to take any and all appropriate precautions with regard to electrostatic discharge. Also be aware that the products herein may not be regulatory compliant or agency certified (FCC, UL, CE, etc.).

No License is granted under any patent right or other intellectual property whatsoever. LTC assumes no liability for applications assistance, customer product design, software performance, or infringement of patents or any other intellectual property rights of any kind.

LTC currently services a variety of customers for products around the world, and therefore this transaction is not exclusive .

Please read the DEMO BOARD manual prior to handling the product . Persons handling this product must have electronics training and observe good laboratory practice standards. Common sense is encouraged .

This notice contains important safety information about temperatures and voltages. For further safety concerns, please contact a LTC application engineer.

Mailing Address:

Linear Technology 1630 McCarthy Blvd. Milpitas, CA 95035

Copyright © 2004, Linear Technology Corporation

<!-- image -->

<!-- image -->