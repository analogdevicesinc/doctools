<!-- lastmod 2021-04-07 -->
## Quick Start

- Demonstration Circuit 207A will generate 3.3V or 5V from an input voltage as low as 1Y. The first step of operation is to select the output voltage by setting jumper JP1.The input voltage range of this circuit is 1V to 5V. When programmed to generate 3.3V, the output will be regulated over a more limited input range of 1V to 3.5V. Attach a power supply between ground (pin GNDA or GNDB) and the Vn pin of the DC207A as shown in Figure 1. Tie the SHDN pin to the Vn pin to enable the LT1308. The output will appear on the Vour pin.
- Attach a suitable load between the Vour Pin and ground. The amount of current that the' DC207A will deliver depends on the input and output voltages. The circuit will deliver 300mA at 3.3V when powered from a NiCd cell (Vn -1.2V). It will deliver 850mA when converting 3.3 V to 5.0V.
- The DC207A can be shut down by tying the SHDN pin to ground. The LT1308 consumes less than 3uA when its SHDN pin is grounded. However, note that there is

FIGURE1.DC207AH0OKUPDIAGRAM

<!-- image -->

still a DC current path (through the inductor and diode) between Vn and Vour, allowing the load to draw additional current from the input supply.

- When measuring the efficiency of the DC207A, be careful to arrange the circuit as shown in Figure l. In particular, the input and output voltages should be measured at the pins of the DC207A, not at the input power source or the lpad. This will eliminate the voltage drop across the ammeters from the efficiency calculation.

<!-- image -->

## BILL OF MATERIALS

## DEMO CIRCUIT 207A

LT1308CS8

## 2A BOOST REGULATOR

(FOR 280 BOARDS)

| Kit Qty | 280 280 560 280 280 1960 280 280 280 280 280 280 280 840 | 280 |
| - | - | - |
| Manufacture/Part,# | AVX,TPSC476M010R0300 ,10BQ015 COMM C0NN, 3802S-03G2 TPSD107M010R065 AVX,0805YC223KATMA AVX,0805YG105ZATMA MILL-MAX2501-2 TOKO,636CY-4R7M TAD, CR10-5902FM TAD,CR10-3243FM TAD,CR10-1004FM TAD,CR10-473JM TAD,CR18-104JM TAD,CR18-XXXJM INT. RECT. INC., AVX, 10%,0805 16V,0805 10BQ015 CAP,47UF,10V,6032 7343 RES, 590K, 1%, 0805 RES, 324K, 1%, 0805 RES, 1.00M, 1%, 0805 RES, 47K,5%, 0805 1206 1206 .022UF,16V, 100UF,10V, 1UF, RECT DIODE, JMP,3PINS,100 RES, 100K, 5%,1 RES, TBD, 5%, Y5V, ,4.7UH CAP CAP. CAP, ND, | LINEAR TECH., LT1308CS8 |
| Part Description | IC, LT1308CS8, SO8 |  |
| Ref. Des. | LB1,VOUT,VIN,SHDN,GNDA,GNDB (OPT) R5,R6,R7 BO, B 2 8 6 P 2 8 R4 3 2 13 | 2UNSTUFFEDCOMPONENTS SHOULDBEFREEOFSOLDERAFTERASSEMBLY. 1OPTIONALAREUNSTUFFEDCOMPONENTS. NOTES:UNLESSOTHERWISESPECIFIED U1 |
| Qty |  | 15 |
| Item | 2 3 4 5 6 7 8 9 1 |  |

<!-- image -->

<!-- image -->

| 0.035 | 0.07 | 0.094 | 0.02 | 3Z15 |
| - | - | - | - | - |
| 3 | 2 |  | 9 | QTY&#124;SYM |
| 今 | 3 | X | + |  |
| PLTD | NPLTD | PLTD | PLTD | PLTD |

<!-- image -->

<!-- image -->

LINEAR TECHNOLOGY - DC207A TOP LAYER

## 2A BOOST REGULATOR

## LT1308CS8

DATE: 04-09-98

## LINEAR TECHNOL0GY - DC207A 2A BOOST REGULATOR DATE: 04-09-98 BOTTOM LAYER LT1308CS8

<!-- image -->

<!-- image -->

## 2A BOOST REGULATOR

LT1308CS8

DATE: 04-09-98

<!-- image -->

DATE: 04-09-98

<!-- image -->

<!-- image -->

## SPECIFICATION NOTICE

LT1308

April 1998

.LTC and LTare registered trademarks ot Linear Technology Corporation.

The specifications for the LT?1308 have been revised as shown in bold type below. For complete specifications, typical performance characteristics and applications information, please see the LT1308 data sheet.

## ABSOLUTE MAXIMUM RATInGS

Operating Temperature Range

Commercial

-20°℃ to 70°C

Extended Commercial (Note 1) ..... -40*C to 85*C

Industria! (Note 2).....

40°Cto85°C

## ELECTRICAL CHARACTERISTICS

Commercial Grade 0°C to 70°C. Vin = 1.1V, VshoN = Vin, TA = 25o℃ unlass otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| B | FB Pin Bias Current (Note 3) | VFB = VAEs |  | 27 | 80 | nA |
|  | Switch Current Limit (Note 4) | DC=40% | 2.0 | 2.5 |  | A |
|  |  | DC = 80% | 1.6 | 2 |  | A |
|  | LBl Input Bias Current (Note 5) | VLB=150mV |  | 5 | 30 | nA |
|  | Reverse Battery Current | (Note 6) |  | 750 |  | mA |

## Industrial Grade -40o℃ to 85°℃. Vin = 1.2V, VsHDN = Vin. Ta = 25o℃ uniess otherwisa noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
|  | FB Pin Bias Current (Note 3) |  |  | 27 | 80 | nA |
|  | Switch Current Limit (Note 4) | DC=40% DC =80% | 2.0 1.6 | 2.5 2 |  | A A |
|  | L8l Input Bias Current (Note 5) | VL9:= 150mV |  | 5 | 30 | nA |
|  | Reverse Battery Current | (Note 6) |  |  |  |  |

denoted on the data sheet).In addition,Cgrade devicespecifications are assured over the-40°℃to 85°C temperaturerange by design or correlation,but are not production tested.

Note 3: Bias current flows in to FB pin.

Nota 4:Switch current limit guaranteed by designand/or correlation to static test. Duty cycle affects current limit due to ramp generator (see Block Diagram).

Note 5: Bias current flows out of LBl pin.

Note 2: I grade specifications are guarantaed over the -40°C to 85°c temperature range.

Note 6: The LT1308 will withstand continuous application of 1.6V applied to GND pin while Vin and SW are grounded.

For further information regarding this specification notice contact:

Linear Technology Corporation 1630 McCarthy Blvd.

Milpitas, California 95035-7417

Attn: Product Marketing Manager

Phone: (408) 432-1900

<!-- image -->

## SPECIFICATION NOTICE

LT1308 April 1998

The specifications for the LT?1308 have been revised as shown in bold type below. For complete specifications, typical performance, characteristics and applications information, please see the LT1308 data sheet.

## ABSOLUTE MAXIMUM RATINGS

Operating Temperature Range

Commercial

.-20°C to 70°℃

Extended Commercial (Note 1) ....... --40oC to 85°C

Industrial (Note 2)...

.-40℃ to 85℃

## ELECTRICAL CHARACTERISTICS

Commercial Grade 0°C to 70o℃. Vin = 1.1V, VsHDN = Vin. TA = 25C unless otherwisa noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| B | FB Fin Bias Current (Note 3) | VFa=VREF |  | 27 | 80 | nA |
|  | Switch Current Limit (Note 4) | DC=40% DC = 80% | 2.0 1.6 | 2.5 2 |  | A A |
|  | LBt Input Bias Current (Note 5) | VLBI=150mV |  | 5 | 30 | nA |
|  | Feverse Battery Current | (Note 6) |  | 750 |  | mA |

## Industrial Grade -40°C to 85=C. Vin = 1.2V, VshDN = Vin. TA = 25°C unless otherwise noted.

| SYMBOL PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
|  | F3 Fin Bias Current (Note 3) |  | 27 | 80 | nA |
| Switch Current Limit (Note 4) | DC=40% DC= 80% | 2.0 1.6 | 2.5 2 |  | A A |
| [Bl Input Bias Current (Note 5) | VLBI=150mV |  | 5 | 30 | nA |
| Reverse Battery Current | (Note 6) |  |  |  |  |

Note 3:Bias current flows in to FBpin.

Nots 4:Switch current limit guaranteed by design and/or correlation to static test. Duty cycte affects current limit due to ramp generator (see Block Diagram).

- .Note 5: Bias current fows out of LBl pin. Note 6:The LTi308will withstand continucus application of 1.6V applied to GND pin while Vin and SW are grounded.

The ● denotes specifications which appiy over the full operating temperature range.

Note 1: C grade device specifications are guaranteed over the 0°C to 70°C temperature range (some parameters arg also guarantaed to -2o°c as denoted on the data sheet). in addition, C grade device specifications are assured over the -40oC to 85°C temperature range by design or correlation,but are not production tested.

Hote 2: 1 grade specifications ar8 guaranteed over the -40o℃ to 85°c temperature range.

For further information regarding this specification notice contact:

Linear Technology Corporation 1630 McCarthy Blvd.

Milpitas, California 95035-7417

Attn: Product Marketing Manager

Phone: (408) 432-1900