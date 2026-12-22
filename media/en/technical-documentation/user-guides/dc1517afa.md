<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTION

Demonstration circuit 1517A is a monolithic high voltage isolated  fl  yback  converter  featuring  the  L T3511.  This  demo circuit is designed for a 5V isolated output from an input voltage range of 36V to 75V . The maximum output current is  up  to  300mA.  The  circuit  doesn't  require  an  opto-isolator , due to the output voltage being sensed directly from the primary side transformer winding. A third winding off the transistor is used to bias the L T3511 for highest effi  ciency.

The fl  yback converter requires a minimum load to maintain  good  regulation.  A  Zener  diode  is  placed  between VOUT + and V OUT -to clamp output voltage to ~7.5V if the minimum load requirement is not met. Depending on the input  voltage  and  the  output  regulation  requirement,  a 15mA to 20mA minimum load is usually suffi  cient.

This demo circuit uses a diode-Zener clamp to limit the peak spike voltage due to transformer leakage inductance. A diode-Zener clamp is more effi  cient than a RCD clamp.

The LT3511 operates in boundary mode and also provides output voltage temperature compensation.

## PERFORMANCE SUMMARY

(T A  = 25°C)

| PARAMETER | CONDITIONS | VALUE | UNITS |
| - | - | - | - |
| Minimum Input Supply Voltage |  | 36 | V |
| Maximum Input Supply Voltage |  | 75 | V |
| Output Voltage | I OUT = 300mA | 5 | V |
| Output Voltage Tolerance | I OUT = 300mA | ±5 | % |
| Switching Frequency | V IN = 36V , I OUT = 300mA | 150 | kHz |
|  | V IN = 75V , I OUT = 300mA | 220 | kHz |
| Maximum Output Current |  | 300 | mA |
| Efficiency | V IN = 36V , I OUT = 300mA | 84 | % |

<!-- image -->

## DEMO MANUAL DC1517A

## LT3511: Monolithic High Voltage Isolated Flyback Converter

The LT3511 data sheet gives a complete description of the part,  operation  and  application  information.  The  data  sheet must be read in conjunction with this quick start guide.

## Design  fi  les  for  this  circuit  board  are  available  at http://www.linear .com/demo

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

<!-- image -->

DC1517A F01

Figure 1. DC1517A Effi  ciency

## QUICK START PROCEDURE

Demonstration circuit 1517A is easy to set up to evaluate the performance of the LT3511. Refer to Figure 2 for proper measurement equipment setup and to follow the procedure below:

Note: When measuring the input or output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the input or output voltage ripple by touching the probe tip directly across the VIN  and GND or V OUT + and V OUT -terminals.

Note: Make sure GND and V OUT -are not connected together accidently, such as by two oscilloscope probes.

1. With power off, connect the input power supply to V IN and GND.
2. Connect a load of 300mA or less to V OUT + and V OUT -terminals (not GND).
3. Turn on the power at the input.

4. Check for the proper output voltage (5V). Note: If there is no output, temporarily disconnect the load to make sure that the load is not set too high.

5. Once the  proper  output  voltage  is  established,  adjust  the load and input within the operating ranges and observe the output voltage regulation, ripple voltage, effi  ciency and other parameters.

Figure 2. Proper Measurement Equipment Setup

<!-- image -->

## PARTS LIST

| ITEM | QUANTITY | REFERENCE | DESCRIPTION | MANUFACTURERS PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 1 | C2 | Capacitor , X7R, 1µF 100V , 10%, 1206 | Murata, GRM31CR72A105KA01L |
| 2 | 1 | C3 | Capacitor , X5R, 47µF 10V , 10%,1210 | Murata, GRM32ER61A476KE20L |
| 3 | 1 | C5 | Capacitor , Electrolytic, 10µF 100V | SUNCON, 100CE10BS |
| 4 | 1 | C9 | Capacitor , X7R, 4.7µF 16V , 10%, 0805 | Taiyo Yuden, EMK212137475KG |
| 5 | 1 | C10 | Capacitor , X7R, 3300pF , 50V , 0402 | AVX, 04025C332KAT2A |
| 6 | 1 | D1 | Diode, Schottky, SOD-323 | Diodes Inc. SBR140S3 |
| 7 | 1 | D2 | Diode, SOD-123 | Diodes Inc. BAV21W-7-F |
| 8 | 1 | D4 | Zener Diode, SOD-123 | ON Semiconductor, MMSZ5266BT1G |
| 9 | 1 | D5 | Zener Diode, SOD-123 | Central Semiconductor, CMHZ5236B |
| 10 | 1 | R3 | Resistor , Chip, 806k, 1%, 0805 | Vishay, CRCW0805806KFKEA |

dc1517afa

<!-- image -->

## PARTS LIST

| ITEM | QUANTITY | REFERENCE | DESCRIPTION | MANUFACTURERS PART NUMBER |
| - | - | - | - | - |
| 11 | 1 | R4 | Resistor , Chip, 169k, 1%, 0603 | Vishay, CRCW0603169KFKEA |
| 12 | 2 | R5, R7 | Resistor , Chip, 31.6k, 1%, 0402 | Vishay, CRCW040231K6FKED |
| 13 | 1 | R6 | Resistor , Chip, 69.8k, 1%, 0402 | Vishay, CRCW040269K8FKED |
| 14 | 1 | R8 | Resistor , Chip, 10k, 1%, 0402 | NIC, NRC04F1002TRF |
| 15 | 1 | T1 | Transformer | Würth, 750311558 |
| 16 | 1 | U1 | I.C., LT3511EMS, 16-Pin MSOP | Linear Technology, LT3511EMS |
| Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components | Additional Demo Board Circuit Components |
| 1 | 1 | C6 | Capacitor , X7R, 1000pF 2000V , 10%,1206 | AVX 1206GC102KAT1A |
| 2 | 0 | C7 (Optional) | Capacitor , 0402 |  |
| 3 | 1 | D3 | Diode, Schottky, SOD-323 | Central Semiconductor, CMDSH-3 TR |
| 4 | 1 | R9 | Resistor , Chip, 20, 1%, 0402 | Vishay, CRCW040220R0FKED |
| Hardware, for Demo Board Only | Hardware, for Demo Board Only | Hardware, for Demo Board Only | Hardware, for Demo Board Only | Hardware, for Demo Board Only |
| 1 | 6 | E1-E6 | Testpoint, Turret, .095" | MILL-MAX, 2501-2-00-80-00-00-07-0 |

## SCHEMATIC DIAGRAM

<!-- image -->

dc1517afa

<!-- image -->

<!-- image -->

## DEMO MANUAL DC1517A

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