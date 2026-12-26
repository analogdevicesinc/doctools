<!-- lastmod 2025-05-27 -->
<!-- image -->

## General Description

The EVAL-LT83201-AZ demonstration board is an 18V, 1A  synchronous  Silent  Switcher ® 3  step-down  regulator with  ultra-low  noise,  high  efficiency,  and  high  power density. The input voltage range of the EVAL-LT83201-AZ is 3.9V to 18V. The default demo board setting is 3.3V for a 1A maximum DC output current with a 12V input. The LT83201 is a compact, ultra-low noise, ultra-low emission, high  efficiency,  and  high-speed  synchronous  monolithic step-down  switching  regulator.  The  uniquely  designed combination  of  the  ultra-low  noise  reference  and  thirdgeneration Silent Switcher architecture enables the LT83201  to  achieve  both  high  efficiency  and  excellent wideband noise performance. A minimum on-time of 15ns allows high VIN to low VOUT conversion at high switching frequency.

## EVAL-LT83201-AZ

## 18V, 1A Synchronous Step-Down Silent Switcher with Ultra-Low Noise Reference

measured with the following reference points: The peak IC case temperature and a point on the board, marked with a red 'X' as shown in the thermal picture in Figure 7 .

Program the LT83201 switching frequency either through the oscillator resistor or an external clock over a 300kHz to 6MHz range. The default frequency of the EVAL-LT83201AZ  demo  board  is  2MHz.  The  SYNC  pin  on  the  demo board is grounded by default for discontinuous conduction mode  (DCM)  to  allow  for  improvement  in  light  load efficiency. To synchronize to an external clock, move JP1 to  SYNC  and  apply  the  external  clock  to  the  SYNC terminal.  Select  the  forced  continuous  mode  (FCM)  by moving the JP1 shunt, respectively. Figure 1 shows the efficiency  of  the  circuit  at  5V  input  and  12V  input  in  the FCM operation (input from VIN terminal). Figure 2 shows the LT83201 temperature rising on the EVAL-LT83201-AZ demo board under 0.5A and 1A load conditions for the full input  voltage  range.  The  case  temperature  rise  was The  demo  board  has  an  electromagnetic  interference (EMI)  filter  installed  by  default  between  the  VIN  terminal and the IC. The EMI performance of the board is shown in Figure 3 . The red line in Radiated EMI Performance is the CISPR32 Class B limit.  In  addition  to  the  excellent  EMI performance,  the  regulator  also  features  ultra-low  noise over  a  wide  frequency  range,  as  shown  in Figure  4 . Figure 5 shows the output ripple of the EVAL-LT83201-AZ board.  The  underside  of  the  demo  board  features  a compatible  LTpowerAnalyzer  load  slammer  LB3058A socket, facilitating easy attachment for programmable load transients. Figure 6 shows the transient response of the EVAL-LT83201-AZ board when the LB3058A load slammer is connected via the on-board socket.

The LT83201 data sheet gives a complete description of the  LT83201  part,  including  operation  and  application information. Read the data sheet in conjunction with this demo manual for the EVAL-LT83201-AZ demo board. The LT83201 is assembled in a 3mm x 2mm x 0.75mm LFCSP package  with  exposed  ground  pads  for  low  thermal resistance.  The  layout  recommendations  for  low  EMI operation and maximum thermal performance are available in the LT83201 data sheet section PCB Layout Recommendations .

Design files for this circuit board are available in the Design Center at www.analog.com .

## Performance Summary (TA = 25°C)

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Input Voltage Range V IN |  | 3.9 |  | 18 | V |
| Output Voltage |  | 3.274 | 3.3 | 3.326 | V |
| Default Switching Frequency |  |  | 2 |  | MHz |
| Maximum Output Current | Derating Necessary for Certain V IN , V OUT , and Thermal Conditions | 1 |  |  | A |
| Efficiency | V IN = 12V F SW = 2MHz V OUT = 3.3V at I OUT = 1A |  | 89.5 |  | % |

## Typical Performance Characteristics

(Standard Demo Board at f SW  = 2MHz, MODE = FCM, T A  = +25°C, unless otherwise noted.)

<!-- image -->

Figure 1. Efficiency vs. Load Current (Input from VIN Terminal )

<!-- image -->

Figure 3. CISPR32 Radiated EMI Performance (VIN = 12V, VOUT = 3.3V, IOUT = 1A)

<!-- image -->

Figure 2. Case Temperature Rise vs. VIN

<!-- image -->

Figure 5. Output Voltage Ripple Measured Through J3. VIN = 12V, VOUT = 3.3V, IOUT = 1A, Enabled with a 200MHz BWL. Place a 50Ω resistor at R13 for clean ripple measurements.

<!-- image -->

Figure 6. Load Transient Response from 0.5A to 1A to 0.5A with a 0.5A/μs Slew Rate, V IN = 12V, VOUT = 3.3V. VOUT Measured Through J3.

<!-- image -->

007

Figure 7. Thermal Performance at VIN = 12V, VOUT = 3.3V, fSW = 2MHz, IOUT = 1A, TA = 25°C

<!-- image -->

## Quick Start Procedure

The EVAL-LT83201-AZ demo board is easy to set up to evaluate the performance of LT83201. See Figure 8 for a proper test setup and follow this test procedure.

NOTE : When measuring the input or output voltage ripple, be careful to avoid a long ground lead on the oscilloscope probe. For the input and output voltage ripple, measure them through the U.FL connectors -VIN\_SENSE (J1) and VO\_SENSE (J2), respectively. Figure 5 shows the output voltage ripple measured at the output capacitor C20 through the VO\_SENSE U.FL (J2) connector with a 50 Ω series reflection resistor (R13) .

1. Place JP1 on the FCM position.
2. With power off, connect the input power supply to VIN (TP6) and GND (TP7).
3. With power off, connect the load from VOUT (TP12) to GND (TP13).
4. Connect the digital multimeter (DMM) between the input test points: VIN\_SENSE (TP3) and GND SENSE (TP4) to monitor the input voltage. Connect DMM between VO\_SENSE (TP10) and GND SENSE (TP11) to monitor the output voltage.
5. Set the power supply voltage to 12V and the current limit to 0.2A-0.3A on first-time power-up and enable it.
6. Check for the proper output voltage (VOUT = 3.3V).
7. Once the input and output voltages are properly established, turn off power supply and set the proper current limit. Turn on the power supply again, check input and output voltages, and adjust the load current within the operating range of 0A to 1A maximum. Observe the output voltage regulation, output voltage ripples, switching node waveform, load transient response, and other parameters. (OPTIONAL) Attach the LB3058A load slammer via the on-board socket (P2) for easy load transient test setup.
8. Add an external clock to the SYNC terminal when using the SYNC function (JP1 on the SYNC position). Choose the RT resistor (R4) to set the LT83201 switching frequency at or below the lowest SYNC frequency.

Figure 8. Board Test Setup

<!-- image -->

## Bill of Materials

| ITEM | QTY | DESIGNATOR | DESCRIPTION | MANUFACTURER PART NUMBER |
| - | - | - | - | - |
| REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS | REQUIRED CIRCUIT COMPONENTS |
| 1 | 4 | C1, C12, C25, C26 | CAP., CER 1 μ F, 25V, 10%, X7R, 0603 AEC-Q200 | MURATA, GCM188R71E105KA64D |
| 2 | 1 | C11 | CAP., CER 82PF, 50V, 5%, C0G 0603 | AVX CORPORATION, 06035A820JAT2A |
| 3 | 1 | C13 | CAP., CER 0.1 μ F, 25V, 10%, X7R, 0603 | KEMET, C0603C104K3RACTU |
| 4 | 1 | C14 | CAP., CER 1 μ F, 35V, 10%, X7T, 0603, AEC-Q200 | MURATA, GCM188D7YA105KE36J |
| 5 | 1 | C16 | CAP., CER 10μF, 16V, 10%, X7S 0805 AEC -Q200 | MURATA, GCM21BC71C106KE36K |
| 6 | 1 | C19 | CAP., CER 2.2μF, 25V, 10%, X7S 0603 | MURATA, GRM188C71E225KE11D |
| 7 | 1 | C2 | CAP., CER 2.2μF, 25V, 10% X,7R, 0805 AEC -Q200 | MURATA, GCM21BR71E225KA73L |
| 8 | 1 | C20 | CAP., CER 22μF, 25V, 20%, X5R, 0805 | MURATA, GRM21BR61E226ME44K |
| 9 | 2 | C3, C6 | CAP., CER 22μF, 25V, 10%, X7R, 1210 | SAMSUNG, CL32B226KAJNNNE |
| 10 | 1 | C4 | CAP., ALUM POLY 100μF, 25V, 20%, 6.3x7.7mm, AEC-Q200, 0.03 Ω, 2000mA, 10000H | PANASONIC, EEHZA1E101XP |
| 11 | 1 | C5 | CAP., CER 4.7μF, 50V, 10%, X7R, 0805 | MURATA, GRM21BZ71H475KE15L |
| 12 | 2 | C7, C9 | CAP., CER 0.22μF, 25V, 10%, X7R, 0402, AEC-Q200, LOW ESR | TDK, CGA2B3X7R1E224K050BB |
| 13 | 1 | C8 | CAP., CER 6800pF, 25V, 1%, C0G, 0603, EXTREME LOW ESR | KEMET, C0603C682F3GACTU |
| 14 | 1 | FB1 | IND., FERRITE BEAD 60 Ω , 25%, 100MHz, 5.1A, 0.015 Ω, DCR 0603 | WURTH ELEKTRONIK, 74279228600 |
| 15 | 1 | L1 | IND., POWER SHIELDED WIREWOUND 2.2μH, 20%, 1MHZ, 2.6A, 0.066 Ω, DCR 1210 | MURATA, DFE322512F-2R2M=P2 |
| 16 | 1 | L2 | IND., POWER SHIELDED WIREWOUND 1 μ H, 20%, 100KHZ, 4A, 52.5M Ω, 1616 | VISHAY, IHLP1616ABER1R0M01 |
| 17 | 1 | R1 | RES SMD 1.1K Ω, 0.1%, 1/10W, 0603, AEC-Q200, HIGH RELIABILITY | PANASONIC, ERA-3AEB112V |
| 18 | 1 | R10 | RES., SMD 280K Ω, 1%, 1/10W, 0603, AEC-Q200 | PANASONIC, ERJ-3EKF2803V |
| 19 | 1 | R11 | RES., SMD 49.9K Ω, 1%, 1/10W, 0603, AEC-Q200 | PANASONIC, ERJ-3EKF4992V |
| 20 | 2 | R3, R12 | RES., SMD 100K Ω, 1%, 1/10W, 0603, AEC-Q200 | PANASONIC, ERJ-3EKF1003V |
| 21 | 2 | R13, R14 | RES., SMD 0 Ω, JUMPER 1/10W, 0603, AEC-Q200 PRECISION POWER | VISHAY, CRCW06030000Z0EA |
| 22 | 1 | R2 | RES., SMD 33.2K Ω, 0.1%, 1/10W, 0603, AEC-Q200 HIGH RELIABILITY | PANASONIC, ERA-3AEB3322V |
| 23 | 1 | R4 | RES., SMD 47.5K Ω, 1% 1/10W, 0603, AEC-Q200 | VISHAY, CRCW060347K5FKEA |

| 24 | 1 | R8 | RES., SMD 0.001 Ω , 1%, 1W, 1206 | BOURNS, CRK0612-FZ-R001E |
| - | - | - | - | - |
| 25 | 1 | R9 | RES., SMD 10 Ω, 1%, 1/10W, 0603, AEC-Q200 | PANASONIC, ERJ-3EKF10R0V |
| 26 | 1 | U1 | IC, 18V, 1A SYNC STEP-DOWN SILENT SWITCHER, LFCSP-15 | ANALOG DEVICES, LT83201AUDB |
| OPTIONAL CIRCUIT COMPONENTS | OPTIONAL CIRCUIT COMPONENTS | OPTIONAL CIRCUIT COMPONENTS | OPTIONAL CIRCUIT COMPONENTS | OPTIONAL CIRCUIT COMPONENTS |
| 1 | 0 | C10, C17, C22 | CAP., OPTION, 0603 |  |
| 2 | 0 | C15, C18 | CAP., OPTION, 0805 |  |
| 3 | 0 | C21 | CAP., OPTION, 1206 |  |
| 4 | 0 | R5, R7, R15, R16 | RES., OPTION, 0603 |  |
| HARDWARE - FOR EVALUTATION CIRCUIT ONLY | HARDWARE - FOR EVALUTATION CIRCUIT ONLY | HARDWARE - FOR EVALUTATION CIRCUIT ONLY | HARDWARE - FOR EVALUTATION CIRCUIT ONLY | HARDWARE - FOR EVALUTATION CIRCUIT ONLY |
| 1 | 1 | JP1 | CONN. SHUNT, 2POS, 0.100' PITCH, | SAMTEC INC., SNT-100-BK-G |
| 2 | 2 | J1, J2 | CONN., UMC, RCPT, STR, 50 Ω SMD | SAMTEC INC., RSP-122811-01 |
| 3 | 4 | MH1-MH4 | STANDOFF, NYLON, SNAP-ON, 15.9mm | KEYSTONE,8834 |
| 4 | 1 | P1 | CONN., HDR, MALE, 2x3, 2.54mm, VERT, ST, THT | SAMTEC INC., TSW-103-07-F-D |
| 5 | 1 | P2 | CONN., 60POS, CARD EDGE DUAL FEMALE, 0.8mm PITCH | SAMTEC INC., HSEC8-130-01-S-RA-TR |
| 6 | 14 | TP1-TP3, TP16 | TEST POINT, TURRET, 0.094" MTG, HOLE PCB 0.062" THK | MILL-MAX, 2501-2-00-80-00-00-07-0 |

## LT83201 EV Kit Schematic

<!-- image -->

009

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGE NUMBER |
| - | - | - | - |
| 0 | 3/25 | Initial Release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.