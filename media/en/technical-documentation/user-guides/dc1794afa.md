<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

Demonstration circuit 1794A is an isolated RS485/RS422 μModule ® transceiver  +  power  featuring  the  L TM ® 2885.  The demo circuit is a 6500V RMS  galvanically isolated RS485/ RS422 transceiver interface. The demo circuit features an EMI optimized circuit configuration and printed circuit board layout.  The  demo circuit  operates  from  a  single external  supply  on  V CC .  The  part  generates  the  output

## perForMAnce sUMMArY (T A  = 25°C)

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V CC | Input Supply Range | LTM2885 | 4.5 | 5 | 5.5 | V |
| V CC2 | Output Voltage | I LOAD = 0mA to 100mA, DE = 0V | 4.75 | 5 |  | V |
| f MAX | Maximum Data rate | SLO = V CC2 | 20 |  |  | Mbps |
| V IORM | Maximum Working Insulation Voltage | GND to GND2 | 890 600 |  |  | V DC V RMS |
|  | Common Mode Transient Immunity |  | 50 |  |  | kV/µs |

## operAting principles

The LTM2885 contains an isolated DC/DC converter , delivering power to V CC2  at 5V from the input supply, V CC . Isolation  is  maintained  by  the  separation  of  GND  and  GND2, which significant operating voltages and transients can exist without affecting the operation of the L TM2885. The logic side ON pin enables or shuts down the LTM2885. RS485/RS422 signaling is controlled by the logic inputs DE, DI, TE and RE . Connection to the transceiver pins (A, B, Y and Z) allows full- or half-duplex operation on the isolated  side  of  the  demo  circuit.  A  full-/half-duplex  jumper is included on the demo circuit to ease setting the system configuration. The SLO pin configures the slew rate of the driver output pins Y and Z.

<!-- image -->

## DEMO MANUL DC1794A

## LTM2885 Isolated RS485/RS422 µModule Transceiver + Power

voltage V CC2  and communicates all necessary signaling across the isolation barrier using L TC's isolator µModule technology.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo

L , L T , L TC, L TM, µModule, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

Data is transmitted out the driver pins Y and Z from the input DI with DE set on. Data is received through the difference in A and B to the output RO with RE set on.

The L TM2885 µModule and demo circuit has  been  designed and optimized for low RF emissions. To this end some features of the L TM2885 are not available for evaluation on the demo circuit, primarily to minimize the size of the demo board and to limit the number of I/O connections. The logic supply voltage, V L , is tied to V CC  on the demo circuit. All control signals are selectable by jumper programming only, including ON, RE , DE, TE and SLO . The spare logic channel D IN  to D OUT is not available.

## operAting principles

EMI mitigation techniques used include the following:

1. Board/ground  plane  size  has  been  minimized.  This reduces the dipole antenna formed between the logic side and isolated side ground planes.
2. Top signal routing and ground floods have been optimized to reduce signal loops, minimizing differential mode radiation.
4. Optional  discrete  bridge  capacitors  (C3,  C4)  can  be mounted between GND2 and GND. The discrete capacitors provide additional attenuation at frequencies below 300MHz as shown in Figure 1. Capacitors are safety rated type Y1, manufactured by Vishay, part # VY115K31Y5SQ63V0.
3. A high ESR tantalum capacitor is included to minimize board resonances and prevent voltage spikes due to hot plugging of the input supply voltage.

6

0

EMI performance is shown in Figure 1, measured using a Gigahertz T ransverse Electromagnetic (GTEM) cell and method detailed in IEC 61000-4-20, 'Testing and Measurement Techniques-Emission and Immunity Testing in T ransverse Electromagnetic Waveguides'.

7

0

8

0

9

0

Dc1794A F01

Figure 1. DC1794A Radiated Emissions

<!-- image -->

1

0

1

0

2

0

3

0

4

0

5

0

0

0

1

0

2

0

3

0

4

0

5

0

6

0

<!-- image -->

## qUick stArt proceDUre

Demonstration circuit 1794A is easy to set up and evaluate the performance of the LTM2885. Refer to Figure 2 for proper measurement equipment setup and follow the procedure below.

NOTE: When measuring the input or output voltage ripple or high speed signals, care must be taken to avoid a long ground lead on the oscilloscope probe.

1. Install jumpers in following positions: (all are default except JP5 and JP6)

JP1 (TE pin) place in ON position

JP2 (DE pin) place in ON position

JP3 ( RE pin) place in ON position

JP4 (ON pin) place in ON position

JP5 ( SLO pin) place in OFF position

JP6 (Duplex header) place in HALF DUPLEX position

<!-- image -->

Figure 2. Demo Board Setup

<!-- image -->

2. With power off, connect the input power supply to V CC and GND turrets.
3. Turn on the power at the input.

NOTE: Make sure that the input voltage does not exceed 6V .

4. Check for the proper output voltage. V CC2  = 5V , this can be measured between probe points V CC2  and GND2.
5. Once the proper output voltage is  established,  connect  a function generator to TXD turret and set to square wave with a low of 0V , high = V CC . Set frequency to 10MHz (20Mbps). Enable output of function generator .
6. Connect oscilloscope to RXD turret and observe 10MHz waveform.  This  demonstration  shows  data  that  is transmitted from TXD, loops back through half-duplex connection, and out of RXD.

## pcB lAYoUt

Layer 1. Top Layer

<!-- image -->

## pArts list

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 1 | U1 | I.C., LTM2885IY | LINEAR LTM2885IY#PBF |
| Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) | Hardware/Components (For Demo Board Only) |
| 2 | 1 | C1 | CAP ., TANT 10μF 16V 10% 3216 | AVX TAJA106K016RNJ |
| 3 | 4 | E1-4 | TURRET | MILL-MAX 2501-2-00-80-00-00-07-0 |
| 4 | 2 | J1 | TERMINAL BLOCK, 2 POSITION, 3.5mm, HEADER | WÜRTH 691214110002 |
| 5 | 5 | JP1-5 | HEADER, 1 × 3 0.1" | WÜRTH 61300311121 |
| 6 | 1 | JP6 | HEADER, 2 × 3 0.1' | WÜRTH 61300621121 |
| 7 | 5 | JP1-5 | SHUNT, 1 × 2 0.1", BLACK | WÜRTH 60900213421 |
| 8 | 1 | JP6 | SHUNT, 2 × 2 0.1', BLACK | WÜRTH 60910213421 |
| 9 | 2 | L1-2 | COMMON MODE CHOKE | WÜRTH 744232222 |
| 10 | 0 | C2-3 | OPTIONAL, CAP ., X1Y1, 150pF 10% 760VAC | VISHAY VY1151K31Y5SQ63V0 |
| 11 | 0 | C4-5 | OPTIONAL |  |

dc1794afa

<!-- image -->

Layer 2. Bottom Layer

<!-- image -->

## scheMAtic DiAgrAM

<!-- image -->

<!-- image -->

dc1794afa

## DEMO MANUAL DC1794A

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