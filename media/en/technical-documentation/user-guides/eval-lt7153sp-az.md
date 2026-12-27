<!-- lastmod 2025-05-20 -->
<!-- image -->

## General Description

The  demonstration  circuit  EVAL-LT7153SP-AZ  is  a  5V, ±25A  high  efficiency  synchronous  step-down  secondgeneration Silent Switcher ® with spread spectrum frequency modulation featuring the LT ® 7153SP. The demo board is designed for 0.5V output from a 2.7V to 5V input, capable of delivering ±25A to the load. The LT7153SP is a compact,  ultralow  emission,  high  efficiency,  and  high speed synchronous monolithic step-down switching regulator.  The  integrated  bypass  capacitors  optimize  all the  fast  current  loops  and  make  it  easier  to  minimize EMI/EMC emissions by reducing layout sensitivity. Selectable  spread  spectrum  mode  can  further  improve EMI/EMC performance. The unique constant frequency, controlled on-time, current mode architecture is ideal for high  step-down  ratio  applications  that  operate  at  high frequencies while demanding fast transient response.

## EVAL-LT7153SP-AZ

## 5V, ±25A High Efficiency Silent Switcher®2 Step-Down Regulator

pin on the demo board is grounded (JP5 at GND position) by default to disable the spread spectrum mode. To enable the  spread  spectrum  mode,  connect  JP5  to  INTVCC.  To synchronize to an external clock, move JP5 to SYNC and apply  the  external  clock  to  the  SYNC  terminal.  Connect JP6 (MODE)  to FCM  for forced continuous mode. Connecting  JP6  to  DCM  enables  the  Burst  Mode  for superior efficiency at low load currents.

Figure 3 shows the efficiency of the circuit at 3.3V input and 5V input in Burst Mode operation. Figure 4 shows the LT7153SP  thermal  performance  at  0.5V/25A  full  load conditions. Figure 5 shows the output ripple at 0.5V/25A full load conditions.

JP1 (RUN) is set to OFF at the default position. Place the JP1 at ON to activate LT7153SP. The state of the twophase mode pins (PHSMD1/ISEL, PHSMD2/ILIM) determines the current limit setting. Place JP2 and JP4 to GND for full 25A capability. For more details on current limit settings, refer to the Electrical Characteristics table on the LT7153SP data sheet.  JP3 (AVPSEL) is used to select between three different load lines (0.2%, 1%, and 1.5%). Program the LT7153SP switching frequency either through  the  oscillator  resistor  or  external  clock  over  a 400kHz to 5MHz range. The default frequency of demo circuit EVAL-LT7153SP-AZ is 1MHz. The SYNC/SPREAD

The demo board doesn't have an EMI filter installed, but it leaves footprints for the filter  components. Figure 6 and Figure 7 show the conducted and radiated EMI performance of the board. The figures show that the circuit passes the test with a wide margin. An inductor and input capacitors can be added in the EMI filter footprint to further reduce the EMI emission.

The LT7153SP data sheet gives a complete description of the part, operation, and applications information. Read the data sheet in conjunction with this demo manual for EVALLT7153SP-AZ. The LT7153SP is assembled in a 4mm x 7mm LQFN package with exposed pads for low thermal resistance.

## Performance Summary  Specifications are at TA = 25°C

| PARAMETER | SYMBOL | CONDITIONS | MIN | TYP | MAX | UNIT |
| - | - | - | - | - | - | - |
| Input Supply Range | V IN |  | 2.7 |  | 5 | V |
| Output Voltage | V OUT |  | 0.48 | 0.5 | 0.52 | V |
| Maximum Output Current | I OUT |  | 25 |  |  | A |
| Switching Frequency | f SW |  | 0.95 | 1 | 1.05 | MHz |
| Efficiency | EFF | V IN = 3.3V, V OUT = 0.5V, I OUT = 25A |  | 87.6 |  | % |

## Quick Start Procedure

The  demonstration  circuit  EVAL-LT7153SP-AZ  is  easy  to  set  up  to  evaluate  the  performance  of  LT7153SP. See Figure 1 for proper measurement equipment setup, and follow the procedure below:

NOTE: When measuring the input and output voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. See Figure 2 for the proper scope technique.

1.  Place JP1 in the ON position.
2.  With power off, connect the input power supply to VIN and GND.
3.  With power off, connect the load from VOUT to GND.
4.  Turn on the power supply at the input.

NOTE: Make sure that the input voltage does not exceed 5V.

5.  Check for the proper output voltage (VOUT = 0.5V). NOTE: If there is no output, temporarily disconnect the load to make sure that the load is not set too high or is

shorted.

6.  Once the proper output voltage is established, adjust the load within the operating ranges and observe the output voltage regulation, ripple voltage, efficiency, and other parameters.
7.  Add an external clock to the SYNC terminal when using the SYNC function (JP5 on the SYNC position). Choose the RT to set the LT7153SP switching frequency equal to or below the lowest SYNC frequency.

Figure 2. Scope Placement for Measuring Input and Output Voltage Ripple

<!-- image -->

## Typical Performance Characteristics

<!-- image -->

Figure 3. EVAL-LT7153SP-AZ 3.3V and 5V Efficiency vs. Load Current

Figure 4. Thermal Performance at VIN = 3.3V, VOUT = 0.5V, IOUT = 25A, fSW = 1MHz, Room Temperature = 25°C

<!-- image -->

Figure 5. VOUT Ripple at VIN = 3.3V, VOUT = 0.5V, IOUT = 25A (with 20MHz Scope Bandwidth)

<!-- image -->

## Conducted Emissions --Voltage Method Supply CISPR 32 (FB1 = 7427930, L3 = 470nH)

007

<!-- image -->

Figure 6. CISPR 32 Conducted Emissions VIN = 3.3V, VOUT = 0.5V, IOUT = 20A

<!-- image -->

008

Figure 7. CISPR 32 Radiated Emissions VIN = 3.3V, VOUT = 0.5V, IOUT = 20A

## LT7153SP EV Kit Schematic

<!-- image -->

## LT7153SP EV Kit Bill of Materials

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER | PART NUMBER |
| - | - | - | - | - | - |
| REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS |
| 1 | 6 | C6, C9, C10, C11, C15, C26 | CAP CER, 22 μ F, 6.3V, 20%, X6S, 0603, AEC-Q200 | MURATA | GRT188C80J226ME13D |
| 2 | 4 | C12, C13, C14, C31, C32 | CAP CER, 1 μ F, 6.3V, 10%, X7R, 0402, AEC-Q200 | MURATA | GRT155R70J105KE01D |
| 3 | 4 | C16, C17, C20, C25 | CAP CER, 22 μ F, 4V, 20%, X6S, 0402 | MURATA | GRM158C80G226ME01J |
| 4 | 5 | C19, C21, C22, C29, C30 | CAP CER, 100 μ F, 4V, 20%, X6S, 0805 | MURATA | GRM21BC80G107ME15K |
| 5 | 1 | C2 | CAP ALUM ELECT, 470 μ F, 6.3V, 20%, 6.3 x 7.7mm, AEC-Q200 | PANASONIC | EEEFTJ471XAP |
| 6 | 5 | C3, CIN1, CIN2, CSVIN, CVCC | CAP CER, 10 μ F, 6.3V, 20%, X6S, 0402 | MURATA | GRM155C80J106ME11D |
| 7 | 2 | C4, C5 | CAP CER, 47 μ F, 6.3V, 20%, X6S, 0805 | TAIYO YUDEN | JMK212BC6476MG-T |
| 8 | 2 | C7, C8 | CAP CER, 1 μ F, 4V, 10%, X7R, 0402 | MURATA | GRM155R70G105KA12D |
| 9 | 1 | CP | CAP CER, 10NF, 16V, 5%, X7R, 0402 | AVX CORPORATION | 0402YC103JAT2A |
| 10 | 1 | CSS | CAP CER, 4.7 μ F, 6.3V, 20%, X6S, 0402, AEC-Q200 | MURATA | GRT155C80J475ME13D |
| 11 | 1 | L1 | IND POWER SHIELDED WIREWOUND, 70NH, 10%, 100KHZ, 74A, 0.00017 Ω, DCR, AEC-Q200 | COILCRAFT INC. | SLC7649S-700KLC |
| 12 | 1 | Q1 | TRAN MOSFET N-CH, 25V, 70A | NEXPERIA | PSMN5R4-25YLDX |
| 13 | 3 | R1, R4, R5 | RES SMD 0 Ω, JUMPER 1/10W 0402, AEC-Q200 | PANASONIC | ERJ-2GE0R00X |
| 14 | 4 | R11, RT, RVCC1, RVCC2 | RES SMD 100K Ω, 1%, 1/10W, 0402, AEC-Q200 | PANASONIC | ERJ-2RKF1003X |
| 15 | 1 | R13 | RES SMD, 1MEG Ω, 1% ,1/10W, 0402, AEC-Q200 | PANASONIC | ERJ-2RKF1004X |
| 16 | 1 | R3 | RES SMD, 49.9 Ω , 1%, 1/10W, 0402, AEC-Q200 | PANASONIC | ERJ-2RKF49R9X |
| 17 | 1 | R9 | RES SMD 0.01 Ω , 1%, 2W, 1225, LONG SIDE TERMINAL | SUSUMU CO, LTD | KRL6432-C-R010-F-T1 |
| 18 | 1 | RC | RES SMD 2K Ω, 1%, 1/10W, 0402, AEC-Q200 | PANASONIC | ERJ-2RKF2001X |
| 19 | 1 | RSVIN | RES SMD 2.2 Ω , 5%, 1/16W, 0402, AEC-Q200 | VISHAY | CRCW04022R20JNED |
| 20 | 1 | U1 | IC-ADI 25A 5V SYNCHRONOUS STEP-DOWN REGULATOR | ANALOG DEVICES | LT7153SPAV#TRMPBF |
| ADDITIONAL CIRUCIT COMPONENTS THAT ARE NOT INSTALLED | ADDITIONAL CIRUCIT COMPONENTS THAT ARE NOT INSTALLED | ADDITIONAL CIRUCIT COMPONENTS THAT ARE NOT INSTALLED | ADDITIONAL CIRUCIT COMPONENTS THAT ARE NOT INSTALLED | ADDITIONAL CIRUCIT COMPONENTS THAT ARE NOT INSTALLED | ADDITIONAL CIRUCIT COMPONENTS THAT ARE NOT INSTALLED |
| 21 | 2 | C1,CC | DO NOT INSTALL ( TBD _C0402) | TBD0402 | TBD0402 |
| 22 | 5 | C18, C23, C24, | CAP CER, 100 μ F, 4V, 20%, X6S, 0805 | MURATA | GRM21BC80G107ME15K |

|  |  | C27, C28 |  |  |  |
| - | - | - | - | - | - |
| 23 | 1 | FB1 | IND FERRITE BEAD, 42 Ω , 25%, 100MHZ, 16A, 0.0006 Ω DCR | WURTH ELEKTRONIK | 7427930 |
| 24 | 1 | L3 | IND HIGH CURRENT 0.47 μ H/0.34 μ H, 20%, 15A, 0.00275 Ω, DCR, AEC-Q200 | WURTH ELEKTRONIK | 744316047 |
| 25 | 1 | R2 | DO NOT INSTALL (TBD_R0402), PLEASE USE SYM_3 AND/OR SYM_4 | TBD0402 | TBD0402 |
| 26 | 2 | R6,R7 | RES SMD 0 Ω, JUMPER 1/10W 0402, AEC-Q200 | PANASONIC | ERJ-2GE0R00X |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 5/25 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.