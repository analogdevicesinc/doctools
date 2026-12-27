<!-- lastmod 2024-12-03 -->
<!-- image -->

## AD8410ARM-10-EVALZ

Evaluating the AD8410A10, -2 V to 70 V Wide Input Voltage Range, 2.2 MHz High Bandwidth, Current-Sense Amplifier with PWM Rejection

## General Description

The  AD8410ARM-10-EVALZ  is  designed  to  aid  in  the evaluation of the 10-lead MSOP AD8410A current-sense amplifier. It is designed for easy configuration of different operational  modes  and  allow  for  load  flexibility.  A  shunt resistor (R1) with a maximum standard size of 2818 can be soldered to both boards.

The AD8410ARM-10-EVALZ accommodates the AD8410A-10 in a mini small outline package (MSOP). The AD8410ARM-10-EVALZ  is  hereafter  referred  to  as  the AD8410A-10 evaluation board in this user guide.

Full specifications of the AD8410A-10 are available in the AD8410A data sheet. Refer to this user guide when using the AD8410A-10 evaluation board.

## Features and Benefits

- Enables Quick Breadboarding and Prototyping
- Easily  Configurable  for  Unidirectional  or  Bidirectional Operation
- Includes Provision for Current-Sense Shunt Resistor
- Easy Connection to Test Equipment
- Includes Provisions for an Input Filter and an Output Filter
- Decoupled Supply Line

## Applications

- In-phase or high-side current sensing:
- -Motor control in BLDC motors, low-inductance motors
- -Bidirectional 48 V to 12 V DC-DC converters
- -Solenoid controls
- -Power rail monitoring
- Low-side current sensing

## Evaluation Kit Contents

- AD8410ARM-10-EVALZ

## Documents Needed

- AD8410A data sheet

## Evaluation Board Photographs

Figure 1. Top View of AD8410A-10 Evaluation Board

<!-- image -->

Figure 2. Bottom View of AD8410A-10 Evaluation Board

<!-- image -->

| TABLE OF CONTENTS |
| - |
| General Description ............................................................................................................................................................1 |
| Features and Benefits.........................................................................................................................................................1 |
| Applications.........................................................................................................................................................................1 |
| Evaluation Kit Contents.......................................................................................................................................................1 |
| Evaluation Board Photographs ...........................................................................................................................................1 |
| Documents Needed ............................................................................................................................................................1 |
| Quick Start ..........................................................................................................................................................................3 |
| Power Supplies ...............................................................................................................................................................3 |
| Components....................................................................................................................................................................3 |
| Setting the Reference Voltage ........................................................................................................................................3 |
| Unidirectional Operation ..............................................................................................................................................4 |
| Bidirectional Operation ................................................................................................................................................4 |
| External Referenced Output ........................................................................................................................................4 |
| Input Filter .......................................................................................................................................................................5 |
| AD8410A-10 Evaluation Board Schematic .........................................................................................................................6 |
| Ordering Information ...........................................................................................................................................................7 |
| Bill Of Materials ...............................................................................................................................................................7 |
| Revision History ..................................................................................................................................................................8 |

## Quick Start

By default, V REF 1 is connected to V S  and V REF 2 is connected to the GND pin. This split supply configuration sets the output to midsupply and allows bidirectional current sensing. On the AD8410A-10 evaluation board, connect 5 V to the VS test point, connect the ground of the supply to the AGND test point. Connect the -VIN test point to the ground and place a 0.1 V differential volt age between the +VIN test point and the -VIN test point. This small 0.1 V differential input voltage represents the voltage drop across the shunt resistor that is used in the application.

<!-- formula-not-decoded -->

After the AD8410A-10 evaluation board is powered, the output reads as:

<!-- formula-not-decoded -->

Remove the ground connection from the -VIN test point and connect to the +VIN test point. Then swap the input differential voltage leads (move the lead on the +VIN test point to the -VIN test point and move the lead that was on the -VIN test point to the +VIN test point). The output then reads as:

<!-- formula-not-decoded -->

## Power Supplies

The AD8410A-10 has  a  power-supply  operating  range  from  2.9  V  to  5.5  V.  Power  is  applied  to  the  VS  test  point. Decoupling capacitors of 10 µF and 0.1 µF are preinstalled on the AD8410A-10 evaluation board.

Figure 3. Connections to Terminal Blocks

<!-- image -->

## Components

The AD8410A-10 can be used for a variety of current monitoring applications. The AD8410A-10 evaluation board has a provision for a current-sense shunt resistor with a maximum standard size of 2818. There are also provisions for setting the reference voltage as well as with 0805 footprints for a capacitive-load, a resistive load, an input electromagnetic interference (EMI) filter, and an output filter. Terminal blocks (P1 and P2) are provided to allow easy wiring and evaluation.

## Setting the Reference Voltage

Three resistor spaces (R10, R11, and R12) are on the right side of the AD8410A-10 on the AD8410A-10 evaluation board. These three resistors are used to set V REF 1. Fill only one of these resistor spaces at a time with a 0 Ω, 0805 resistor. Table 1 shows the resistor spaces that must be filled with 0 Ω to set V REF 1.

Three resistor spaces (R6, R7, and R8) are on the left side of the AD8410A-10 on the AD8410A evaluation board. They are used to set V REF 2. Fill only one of these resistor spaces at a time with a 0 Ω, 0805 resistor. Table 2 shows for the resistor spaces that must be filled with 0 Ω to set V REF 2.

## Table 1. VREF1 Pin Connections

| PIN | R10 | R11 | R12 |
| - | - | - | - |
| GND | ✕ | ✕ | ✓ |
| V S | ✕ | ✓ | ✕ |
| EXT1 | ✓ | ✕ | ✕ |

## Table 2. VREF2 Pin Connections

| PIN | R6 | R7 | R8 |
| - | - | - | - |
| EXT2 | ✕ | ✕ | ✓ |
| V S | ✕ | ✓ | ✕ |
| GND | ✓ | ✕ | ✕ |

## Unidirectional Operation

For unidirectional operation, set the output at the negative rail (near ground) or at the positive rail (near the supply voltage) when the differential voltage is 0 V. To set the AD8410A-10 evaluation board for a ground referenced output, solder the 0 Ω re sistor on the left side of the AD8410A10 in the R6 space and the 0 Ω resistor on the right side of the AD8410A -10 in the R12 space.

To set the AD8410A10 evaluation board for a supply voltage referenced output, solder the 0 Ω resistor on the left side of the AD8410A10 in the R7 space and the 0 Ω resistor on the right side of the AD8410A -10 in the R11 space.

## Bidirectional Operation

For bidirectional operation, set the output at half scale for equal range in both directions. To configure the output to be at midsupply in the presence of 0 A of current through the shunt resistor on the AD8410A-10 evaluation board, solder the 0 Ω resisto r on the left side of the AD8410A10 in the R6 space and the 0 Ω resistor on the right side of the AD8410A -10 in the R11 space.

By default, the output of the AD8410A-10 evaluation board is biased at midsupply.

Table 3 shows which resistor must be filled with a 0 Ω resistor to set the AD8410A -10 evaluation board for different operations. In unidirectional operation, it can be a ground-referenced output and a supply voltage-referenced output. In the bidirectional operation, set the output to midsupply.

## Table 3. Operation Connection

| MODE | R6 | R7 | R11 | R12 |
| - | - | - | - | - |
| UNIDIRECTIONAL Ground Referenced | ✓ | ✕ | ✕ | ✓ |
| UNIDIRECTIONAL Supply Voltage Referenced | ✕ | ✓ | ✓ | ✕ |
| BIDIRECTIONAL Midsupply | ✓ | ✕ | ✓ | ✕ |

## External Referenced Output

An external supply can also be used to set the reference voltage. To bias the output to a single external supply, solder a 0 Ω resistor on the left side of the AD8410A -10 in the R8 space and solder a 0 Ω resistor on the right side of the AD8410A -

10 in the R10 space. The external supply voltage can then be applied to any one of the EXTx test points on the AD8410A10 evaluation board. This configuration biases the output to the external supply.

The external supply can also be divided by 2 and used as a reference level. For this reference level, solder a 0 Ω resistor on the left side of the AD8410A10 in the R6 space. Then desolder the resistor in the R9 space and solder the 0 Ω resistor on the right side of the AD8410A-10 in the R10 space. Apply the external supply to the EXT1 test point or EXT1 terminal block input, and the output of the AD8410A-10 is referenced to half of the external supply.

Two separate external supplies can also be used to set the reference for the output. Desolder the 0 Ω resistor from the R9 space. Solder the 0 Ω resistor on the left side of the AD8410A -10 in the R8 space and solder the 0 Ω resistor on the right side of the AD8410A-10 in the R10 space. Apply the first external supply, V EXT 1, to the EXT1 test point or EXT1 terminal block input. Apply the second external supply, V EXT 2, to the EXT2 test point or EXT2 terminal block input. This configuration refers the output to:

<!-- formula-not-decoded -->

## Input Filter

The AD8410A-10 evaluation board includes provisions for components that are necessary for an input filter. By default, R2 and R3 are 0 Ω, 0805 resistors and C1, C2, and C3 are left unpopulated. It is required to filter at the input of the devic e to  reduce EMI. The EMI specifications vary depending on the application. Filtering at the input is preferred because filtering at the output changes the low output impedance seen by the components attached to the output of the AD8410A10.  The  +IN  and  -IN  inputs of  the  AD8410A-10  have  balanced  input bias currents. This means that the input series resistors, R2 and R3, must be the same measured value to not have a large offset voltage added on the output of the device as a result of R2 and R3. It is recommended to keep R2 and R3 below 100 Ω.

The EMI filter has two bandwidths: differential (BW DIFF ) and common mode (BW CM ). The differential bandwidth defines the frequency response of the filter with a differential input signal applied between the amplifier's +IN and -IN inputs. C1 and C3 must be the same value for the following equations.

The -3 dB differential bandwidth for the filter is:

<!-- formula-not-decoded -->

The common-mode bandwidth defines what a commonmode RF signal experiences between ground and the amplifier's +IN and -IN inputs when they are tied together.

The -3 dB common-mode bandwidth for the filter is:

<!-- formula-not-decoded -->

Keep the resistor values to a 1% tolerance and the filter capacitors to a 5% tolerance to assist with reducing AC commonmode rejection (CMR) errors. Ensure C2 is at least 10× larger than C1 or C3 to reduce AC CMR errors, which are caused by component mismatching.

Figure 1 shows the top view and Figure 2 shows the bottom view of the AD8410ARM-10-EVALZ evaluation board. Figure 4 shows the default schematic of the AD8410A-10 evaluation board.

## AD8410A-10 Evaluation Board Schematic

Figure 4. AD8410AWBRMZ-10 Evaluation Board Schematic

<!-- image -->

## Ordering Information

## Bill Of Materials

## Table 4. Bill of Materials

| ITEM | QTY | REFERENCE DESIGNATOR | DESCRIPTION | MANUFACTURER, PART NUMBER |
| - | - | - | - | - |
| 1 | 1 | U1 | IC, High voltage, high bandwidth, current-sense amplifier, automotive | Analog Devices Inc., AD8410AWBRMZ- 10 |
| 2 | 2 | +VIN, -VIN | Connectors-PCB, test point white | Keystone Electronics, 5002 |
| 3 | 4 | AGND, GND1, GND2, GND3 | Connectors-PCB, test point black | Keystone Electronics, 5001 |
| 4 | 1 | C4 | Capacitor, CER, 0.1 μF, 50 V, 10%, X7R, 1206 | Yageo, CC1206KRX7R9BB104 |
| 5 | 1 | C5 | Capacitor, TANT, 10 μF, 16 V, 10%, 3528-20 | AVX Corporation, TAJB106K016RNJ |
| 6 | 4 | EXT1, EXT2, OUT, VS | Connectors-PCB, test point red | Keystone Electronics, 5000 |
| 7 | 1 | P1 | Connector-PCB, terminal block VERT, 5 mm pitch | On Shore Technology, OSTTC030162 |
| 8 | 1 | P2 | Connector-PCB, terminal block, 5 mm pitch, 3.5 mmsolder tail | On shore Technology, OSTTC040162 |
| 9 | 6 | R2, R3, R4, R6, R10, R11 | Resistors, SMD, 0 Ω, 1/10 W, 0805 | Multicomp (SPC), MC 0.1 W0805 0R |
| 10 | 4 | Standard Grip | Miscellaneous, Bumper cylindrical, size 0.312" Dia (7.92 mm), thickness 0.215" (5.46 mm), black with adhesive | 3M, SJ61A6 |
| 11 | 5 | C1, C2, C3, C6, C7 | Not installed, Capacitors, C0805 | Not Applicable |
| 12 | 1 | R1 | Not installed, Resistor, 2818 | Vishay, WSHM2818R0500FEA |
| 13 | 5 | R5, R7, R8, R9, R12 | Not installed, Resistors, R0805 | Not Applicable |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/24 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.