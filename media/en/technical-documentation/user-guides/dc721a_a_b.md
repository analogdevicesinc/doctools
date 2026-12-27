<!-- lastmod 2021-04-07 -->
## DESCRIPTION

Demonstration circuits 721A-A and 721A-B are high current step-down converters for Intel VRM/VRD10 and VRM9 processor power applications. The demo circuits feature the current-mode PolyPhase TM  controllers LTC3738CUHF and LTC3731CUH.  The input voltage is from 8V to 14V and the output voltage is controlled by the VID setting. DC721A-A is a 6-phase LTC3738 and LTC3731 supply that can provide up to 120A output current. DC721A-B is a single LTC3738 3-phase 65A output supply. Both LTC3738CUHF and LTC3731CUH controllers are in the QFN packages to minimize the supply footprint size and improve the thermal performance.

Table 1. Performance Summary (T A  = 25 C)

| PARAMETER | TEST CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage |  | 8V |
| Maximum Input Voltage |  | 14V |
| Output Voltage V OUT | Controlled by VID setting: VRM9: 1.100V-1.850V, 25mV VID step VRM/VRD10: 0.8375V-1.6000V, 12.5mV VID step | Meet Intel VRM9 and VRM/VRD10 static and transient specifications |
| Maximum Continuous Output Current | DC721A-A, 6-phase LTC3738+3731 design | 120 A DC |
| Maximum Continuous Output Current | DC721A-B, 3-phase LTC3738 design | 65 A DC |
| Efficiency | DC721A-A, V IN = 12V, V OUT =1.5V VID , I OUT = 120A | 87.6% Typical, See Figure 1 |
| Efficiency | DC721A-B, V IN = 12V, V OUT =1.5V VID , I OUT = 65A | 87.6% Typical |
| Output Voltage Load Line | DC721A-A, V IN = 12V, V OUT =1.35V VID | See Figure 2 |
| Output Load Transient Response | DC721A-A, V IN = 12V, V OUT =1.5V VID | See Figure 3 |

## QUICK START PROCEDURE

Demonstration circuits 721A-A and 721A-B are easy to set up to evaluate the performance of the LTC3738CUHF and  LTC3731CUH.  Refer  to  Figure  4  for  proper  measurement equipment setup and follow the procedure below:

1. Place jumpers in the following positions:

<!-- image -->

## LTC3738CUHF and LTC3731CUH

The LTC3738 controller has 6 VID pins to program the output voltage according to Intel VRM9 or VRM/VRD10 requirement. Accurate active voltage positioning (AVP) is implemented with LTC3738 to meet Intel s tight load line regulation requirement. Optional 0.1% external voltage reference and external Op-Amp compensation circuits are also available on DC721A-A and DC721A-B for applications requiring &lt;0.5% output voltage regulation accuracy and optimum transient response.

## Design  files  for  this  circuit  board  are  available.  Call the LTC factory.

LTC, PolyPhase are trademarks of Linear Technology Corporation

| +5V Select | INT 5V | DLC BIAS | DLC | VRM SELECT |
| - | - | - | - | - |
| INT | ON | OFF | OFF | VRM10 |

2. With power off, connect the input power supply to Vin and GND. Connect an active load to V OUT+  and V OUT-. Preset the load to 0A.
3. Set the VID dip-switch S1 as follows:

| B4 | B3 | B2 | B1 | B0 | B5 |
| - | - | - | - | - | - |
| 0 | 1 | 1 | 1 | 0 | 1 |

NOTE: Make  sure  that  the  input  voltage  does  not  exceed 14V.

4. Turn on the power at the input. Check for the proper output  voltages.  With  above  VID  setting,  the  output voltage should be within 1.450V-1.500V at 0A load.
5. Once the proper output voltages are established, adjust the loads within the operating range and observe the output voltage regulation, ripple voltage, efficiency and  other  parameters.  With  above  VID  setting,  the output  voltage  should  be  within  1.391V-1.441V  at 65A load current.

<!-- image -->

NOTE: The  maximum  current  of  DC721A-A  is  120A and DC721A-B is 65A. A cooling fan is needed to limit board temperature rise if output current is higher than 50A for DC721A-B or 90A for DC721A-A.

<!-- image -->

Figure 1. Measured efficiency vs. load current

<!-- image -->

Figure 2. Output load line meets Intel VRD10 spec

<!-- image -->

Figure 3 Load transient @ 12V IN , 1.5V O of DC721A-A

<!-- image -->

<!-- image -->

Figure 4. Test Setup of DC721A-A and DC721A-B

<!-- image -->

DC721A-A   6 Phase 120A

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

| Item | Qty Reference | Part Description | Manufacture/Part# |
| - | - | - | - |
| 1 | 13&#124;CIN1-CIN6,C2,C12, | Cap.,X5R 10uF 16V 20% | TaiyoYudenEMK325BJ106MN |
| 2 | C21,C27,C37,C46,C74 | Cap.,Alum270uF 16V 20% | OSCON16SP270M |
| 3 | CIN7 | Cap.,POSCAP 330uF 2.5V 20% | SANYO2R5TPE330M9 |
| 4 | 10 COUT1-COUT10 3 COUT11,COUT12,COUT13 | Cap.,X5R 22uF 6.3V 10% | TaiyoYudenJMK316BJ226KL-T |
| 5 | 0 COUT15,COUT14 (Opt) | Cap.,X5R 22uF 6.3V 10% | TaiyoYudenJMK316BJ226KL-T |
| 6 | 5 COUT16,COUT17,C60,C73,C75 | Cap.,X5R 1uF 16V 20% | TaiyoYudenEMK212BJ105MG |
| 7 | 21 COUT18-COUT38 | Cap.,X5R 100uF 6.3V 20% | TDKC3225X5R0J107M |
| 9 | 12 C1,C7,C10,C18,C20,C22, | Cap.,X5R 1uF 10V 20% | TaiyoYudenLMK107BJ105MA |
|  | C25,C32,C35,C43,C47,C64 8C3,C9,C13,C17,C26,C34, | Cap.,NPO 1000pF 25V 5% | AVX06033A102JAT1A |
| 10 11 | C38,C42 C4,C6,C14,C29,C31,C39,C71 | Cap.,X5R 0.22uF 16V 20% | TaiyoYudenEMK107BJ224MA |
| 12 | C5 6 C8,C19,C23,C33,C44,C48 | Cap.,X5R 22uF 6.3V 20% | AVX06033A270JAT1A TaiyoYudenJMK325BJ226MM-T |
| 13 |  | Cap.,NPO 27pF 25V 5% |  |
| 14 | C11,C36,C49,C56,C62,C63,C6 | Cap.,X5R 4.7uF 16V 20% | TaiyoYudenEMK316BJ475ML |
| 15 | 5 | Cap.,X7R 0.01uF 25V 10% | AVX06033C103KAT2A |
|  | C15,C24,C40,C54,C57 |  |  |
| 16 | C16 | Cap.,NPO47pF 50V 10% | AVX06035A470KAT1A |
| 17 | 0 C28,C55,C69,C76(Opt) C30 | Cap.,TBD Cap.,NPO330pF25V5% | AVX06033A331JAT1A |
| 18 19 20 | 2 C50,C68 7 C51-C53,C58,C59,C65,C67 | Cap,NPO100pF25V5% Cap., X7R 0.1uF 16V 10% | AVX06033A101JAT2A AVX0603YC104KAT1A |
|  | 2 C61,C41 |  |  |
| 21 |  | Cap.,NPO 10pF 25V 10% | AVX06033A100KAT2A |
| 22 | C70 | Cap.,NPO 22pF 50V 10% | AVX06035A220KAT1A |
| 23 | 2 C72,C45 | Cap.,X7R2200pF 25V20% | AVX06033C222MAT2A |
| 24 | 2 D7,D1 | Schottky(Comm-Anode)Diode | Diode Inc.BAT54A-7 |
| 25 | 6 D2,D4,D6,D8,D10,D11 | Schottky Rect.，20V/3Amp | Diodes Inc.B320A |
| 26 | 2 D9,D3 | Schottky Diode Zener Diode，5.1V | DiodesInc.BAT54W OnSemi.MMBZ5231B |
| 27 28 | D12 D13 | Schottky (Dual)Diode,BAT54S | ZetexBAT54S-7 |
| 29 | 2 D15,D16 | Diode Schotkky，40V | DiodesInc.B0540W-7 |
| 30 31 | D17 | Schottky Diode，Super-Mini Diode Schotkky，30V | Central Semi.Corp CMDSH-3-LTC DiodesInc.B0530W-7 |
|  | D18 | Headers,3 Pins 2mm Ctrs. | CommConnConInc.2802S-03G2 |
| 32 | 6 6JP1-JP6 |  |  |
| 33 | 6XJP1-XJP6 | SHUNT，.079"CENTER | COMM-CONCCIJ2MM-138GW |
| 34 | 6J1-J4,J6,J7 | Stud, Testpin | PEM KFH-032-10 |
| 35 | 2 J8,J5 | BNC Connector Inductor, 0.50uH | Connex 112404 Pulse PG0006.601 |
| 36 | 6&#124;L1-L6 | Inductor， 10uH | SumidaCMD4D08-100MC |
| 37 | L7 |  | SumidaS2275315 |
| 38 |  | Inductor, 10uH |  |
| 40 | [L8 | Mosfet N-Chan.,30V | RenesasHAT2168H |
| 39 | 1 L9 12 Q1,Q2,Q5,Q6,Q9,Q10,Q13 | Inductor，15uH | TOKOA914BYW-150M |
| 41 | Q14,Q17,Q18,Q22,Q23 12 | Mosfet N-Chan.，30V | RenesasHAT2165H |
|  | Q3,Q4,Q7,Q8,Q11,Q12,Q15, Q16,Q20,Q21,Q24,Q25 |  |  |
| 42 | Q26 | Trans., NPN | ZetexFMMT619 |
| 43 | 2 Q28,Q27 | Mosfet, N-Channel 30V | SiliconixSUD50N03-10 |
| 44 | Q29 | Trans., PNP Res., Chip 3.40K 0.1W 1% | ZetexFMMT718 AACCR16-3401FM |
| 45 46 | R1 R2 | Res.,Chip 1K 0.1W 1% | AACCR16-1001FM |
| 47 |  | Jumper, Chip 0 Ohm 1/16W 5% | AAC CJ06-000M |
|  | R3,R16R27R31,R38R41,R71 |  |  |

Page 1 - of - 2

<!-- image -->

| 48 | 6R4,R10,R20,28R39,R47 | Res.,Chip 0.002 1W 1% | PanasonicERJM1WTF2M0U |
| - | - | - | - |
| 49 | 15 R5,R7-R9,R11-R13,R19, | Res.,Chip 10 0.1W 5% | AACCR16-100JM |
|  | R32,R34,R35R37,R40,R42,R73 |  |  |
| 50 | 2R33,R6 | Res.,Chip 1 OHM 0.06W 5% | AACCR16-1R0JM |
| 51 | 1 R14 | Res.,Chip 357K 0.1W 1% | AACCR16-3573FM |
| 52 | 4 R15,R21,R23,R77 | Res., Chip 10K 0.1W 5% | AACCR16-103JM |
| 53 | 0 R17,R25,R6,R51,R67,R9,R8 | Res., TBD | (Opt) |
| 54 | 1 R18 | Res., Chip 121K 0.1W 1% | AAC CR16-1213FM |
| 55 | 3 R22,R55,R70 | Res.,Chip 1K 0.06W 5% | AAC CR16-102JM |
| 56 | 9 R24,R79,R81-R87 | Res.,Chip 100K 0.1W 5% | AAC CR16-104JM |
| 57 | 3 R26,R56,R63 | Res.,Chip 2K 0.1W 5% | AACCR16-202JM |
| 58 | 1 R29 | Res.,( Chip 100 0.06W 5% | AAC CR16-101JM |
| 59 | 1R30 | Res.,( Chip 124 0.1W 1% | VishayCRCW0603100124Ohms |
| 60 | 1R44 | Res.,( Chip 1.50K 0.1W 1% | AACCR16-1501FM |
| 61 | 1R48 | Res.,( Chip390K 0.1W 5% | AACCR16-394JM |
| 62 | 1R49 | Res.,Chip 39K 0.1W 5% | AACCR16-393JM |
| 63 | 1 R50 | Res.,Chip 3.9K 0.1W 5% | AACCR10-392JM |
| 64 | 2 R52,R57 | Pot.11Turns 50K | Bourns3313J-1-503E |
| 65 | 1 R53 | Pot.11 Turns 20K | Bourns3313J-1-203E |
| 66 | 1 R54 | Res., Chip 1.5K 0.1W 5% | AACCR16-152JM |
| 67 | 4 R58,R59,R60,R1 | ReS.,LRC 0.010 0.5W 1% | IRCLRF2010-01-R010-F |
| 68 | 1 R62 | Res.,( Chip 115K 0.1W 1% | AACCR16-1153FM |
| 69 | 1 R64 | Res.,( Chip13.3K 0.1W 1% | AACCR16-1332FM |
| 70 | 1 R65 | Res.,( Chip 10.7K 0.1W 1% | AACCR16-1072FM |
| 71 | 1 R66 | Res.,( Chip 1.10K 0.1W 1% | AACCR16-1101FM |
| 72 | 1 R68 | Res.,( Chip 10K 0.1W 1% | AACCR16-1002FM |
| 73 | 0 R72 (Opt) | Res., Chip 12.1K 0.1W 1% | AAC CR16-1212FM |
| 74 | 0R74,R88 (Opt) | Res., Chip 8.06K 0.1W 1% | AACCR16-8061FM |
| 75 | 1 R75 | Res.,Chip 6.65K 0.06W 1% | AACCR16-6651FM |
| 76 | 1R76 | Res.,Chip 20K 0.1W 1% | AACCR16-2002FM |
| 77 | 1S1 | SMD switch, 6-pos. | Apem DM-06 |
| 78 | 13 TP1-TP13 | Turret, Testpoint | MillMax2501-2 |
| 79 | 1 U1 | I.C., Voltage Reg. | Linear Tech.Corp.LTC3731CUH |
| 80 | 1U2 | I.C., Voltage Reg. | LinearTech.Corp.LTC3738CUHF |
| 81 | 1U3 | I.C., Dual Op-Amp | LinearTech.Corp.LT1361CS8 |
| 82 | 1U4 | I.C., FeedbackAmp | Linear Tech.Corp.LT1210CR |
| 83 | 1U5 | I.C., Low Pwr Timer | TexasInst.TLC555ID |
| 84 | 1U6 | I.C., Volt.Reg. | LinearTech.Corp.LT1930ES5 |
| 85 | 1U7 | I.C., Volt. Ref. | Linear Tech.Corp.LT1634BCMS8-1.25 |
| 86 | 1U8 | I.C., Op Amp | Linear Tech.Corp.LT1800CS5 |
| 87 | 1U9 | I.C., Volt. Reg. | Linear Tech.Corp.LT1616ES6 |
| 88 | 1VR1 | 1.C., Volt. Ref. | Linear Tech.Corp.LT1004CS8-1.2 |
| 89 | 12 | NUT，BRASSNUTS#10-32 | ANY#10-32 |
| 90 | 6 | RING，LUG RING #10 | KEYSTONE #10 |
| 91 | 6 | WASHER,TINPLATEDBRASS | ANY#10 |
| 92 | 4 | SCREW,#4-40,1/4" | ANY |
| 93 94 | 4 1 | STANDOFF，#4-40 1/2" FAB,PRINTEDCIRCUITBOARD | MICROPLASTICS14HTSP003 DEMOCIRCUIT#721A |
| 95 | 2 | STENCIL (TOP&BOTTOM) | STENCIL721A |

<!-- image -->

DC721A-B   3 Phase 65A

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

| Item | Qty | Reference | PartDescription | Manufacture/Part# |
| - | - | - | - | - |
| 2 | 7 | CIN4-CIN6,C27,C37,C46,C74 | Cap.,X5R10uF 16V 20% | TaiyoYudenEMK325BJ106MN |
| 3 | 1 | CIN7 | Cap., Alum 270uF 16V 20% | OSCON16SP270M |
| 4 | 5 | COUT1-COUT5, | Cap.,POSCAP330uF2.5V20% | SANYO2R5TPE330M9 |
| 6 | 3 | COUT11,COUT12,COUT13 | Cap.,X5R 22uF 6.3V10% | TaiyoYudenJMK316BJ226KL-T |
| 8 | 5 | COUT16,COUT17,C60,C73,C75 | Cap.,X5R 1uF 16V 20% | TaiyoYudenEMK212BJ105MG |
| 9 | 21 | COUT18-COUT38 | Cap.,X5R 100uF 6.3V 20% | TDKC3225X5R0J107M |
| 18 | 7 | C20,C25,C32,C35,C43,C47,C64 | Cap., X5R 1uF 10V 20% | TaiyoYudenLMK107BJ105MA |
| 19 | 4 | C29,C31,C39,C71 | Cap.,X5R 0.22uF 16V 20% | TaiyoYudenEMK107BJ224MA |
| 20 | 1 | C30 | Cap.,NPO330pF25V5% | AVX06033A331JAT1A |
| 21 | 3 | C33,C44,C48 | Cap.,X5R 22uF 6.3V20% | TaiyoYudenJMK325BJ226MM-T |
| 22 | 4 | C34,C38,C42,C45 | Cap.,NPO1000pF25V5% | AVX06033A102JAT1A |
| 23 | 6 | C36,C49,C56,C2,C63,C66 | Cap.,X5R 4.7uF 16V 20% | TaiyoYudenEMK316BJ475ML |
| 24 | 3 | C40,C54,C57 | Cap., X7R 0.01uF 25V 10% | AVX06033C103KAT2A |
| 25 | 3 | C41,C50,C68 | Cap,NPO100pF 25V5% | AVX06033A101JAT2A |
| 26 | 7 | C51-C53,C58,C59,C65,C7 | Cap.,X7R 0.1uF 16V 10% | AVX0603YC104KAT1A |
| 28 | 1 | C61 | Cap.,NPO10pF 25V10% | AVX06033A100KAT2A |
| 29 | 1 | C70 | Cap.,NPO22pF50V10% | AVX06035A220KAT1A |
| 30 | 1 | C72 | Cap.,X7R2200pF25V20% | AVX06033C222MAT2A |
| 34 | 1 | D7 | Schottky(Comm-Anode）Diode | Diode Inc.BAT54A-7 |
| 35 36 | 3 1 | D8,D10,D11 D9 | Schottky Rect.，20V/3Amp Schottky Diode | DiodesInc.B320A DiodesInc.BAT54W |
| 37 | 1 | D12 | Zener Diode，5.1V | OnSemi.MMBZ5231B |
| 38 | 1 | D13 | Schottky (Dual)Diode, BAT54S | ZetexBAT54S |
| 39 | 2 | D15,D16 | Diode Schotkky，40V | Diodes Inc.B0540W-7 |
| 40 | 1 | D17 | Schottky Diode, Super-Mini | Central Semi.Corp CMDSH-3-LTC |
| 41 | 1 | D18 | Diode Schotkky，30V | Diodes Inc.B0530W-7 |
| 42 | 6 | JP1,JP2,JP3,JP4,JP5,JP | Headers,3 Pins 2mm Ctrs. | CommConnConInc.2802S-03G2 |
| 43 | 6 | XJP1-XJP6 | SHUNT，.079"CENTER | COMM-CONCCIJ2MM-138GW |
| 44 | 6 | J1,J2,J3,J4,J6,J7 | Stud, Testpin | PEM KFH-032-10 |
| 45 | 2 | J8,J5 | BNC Connector | Connex 112404 |
| 47 48 | 3 1 | L4,L5,L6 L7 | Inductor, 0.50uH Inductor, 10uH | Pulse PG0006.601 SumidaCMD4D08-100MC |
| 49 | 1 | L8 | Inductor, 10uH | SumidaS2275315 |
| 50 | 1 | L9 | Inductor, 15uH | TOKOA914BYW-150M |
| 53 | 6 | Q13,Q14,Q17,Q18,Q22,Q23 | Mosfet N-Chan.,30V | Renesas HAT2168H RenesasHAT2165H |
| 54 | 6 | Q15,Q16,Q20,Q21,Q24,Q25 | Mosfet N-Chan., 30V |  |
| 55 | 1 | Q26 | Trans., NPN | ZetexFMMT619 |
| 56 | 2 | Q28,Q27 | Mosfet, N-Channel 30V | SiliconixSUD50N03-10 |
| 57 | 1 | Q29 | Trans., PNP | ZetexFMMT718 |
|  |  | R12,R19,R32,R34,R35,R37, |  |  |
| 64 | 9 |  | Res., Chip 10 0.1W 5% | AAC CR16-100JM |
|  |  | R40,R42,R73 |  |  |
| 69 | 2 | R21,R77 | Res.,Chip 10K 0.1W 5% | AAC CR16-103JM |
| 70 | 5 | R22,R55,R70R89/*C26R90/*C28 | Res., Chip 1K 0.06W 5% | AACCR16-102JM |
| 71 | 9 | R24,R79,R81-R7 | Res.,Chip100K 0.1W 5% | AAC CR16-104JM |
| 73 | 4 | R27,R31,R8,R71 | Jumper,Chip0Ohm1/16W5% | AACCJ06-000M |
| 74 | 3 | R28,R39,R47 | Res.,Chip 0.002 1W 1% | PanasonicERJM1WTF2MOU |
| 75 | 1 | R29 | Res.,( Chip 100 0.06W 5% | AACCR16-101JM |
| 76 | 1 | R30 | Res., Chip 249 0.1W 1% | AACCR16-2490FM |
| 77 | 1 | R33 | Res., Chip 1 OHM 0.06W 5% | AACCR16-1R0JM |
| 78 | 2 | R44,R68 | Res., Chip 10K0.1W1% | AACCR16-1002FM |

<!-- image -->

| Item | Qty | Reference | PartDescription | ManufactureIPart# |
| - | - | - | - | - |
| 79 | 1 | R48 | Res.,Chip 390K 0.1W 5% | AACCR16-394JM |
| 80 | 1 | R49 | Res.,Chip 39K 0.1W 5% | AACCR16-393JM |
| 81 | 1 | R50 | Res.,Chip 3.9K 0.1W 5% | AACCR10-392JM |
| 82 | 2 | R52,R57 | Pot.11 Turns 50K | Bourns3313J-1-503E |
| 83 | 1 | R53 | Pot.11 Turns 20K | Bourns3313J-1-203E |
| 84 | 1 | R54 | Res., Chip 1.5K 0.1W 5% | AACCR16-152JM |
| 85 | 2 | R56,R63 | Res.,Chip 2K 0.1W 5% | AAC CR16-202JM |
| 86 | 4 | R58,R59,R0,R1 | ReS.,LRC 0.010 0.5W 5% | IRCLR2010-01-R010-J |
| 87 | 1 | R62 | Res., Chip 115K 0.1W 1% | AACCR16-1153FM |
| 88 | 1 | R64 | Res.,Chip 13.3K 0.1W 1% | AACCR16-1332FM |
| 89 | 1 | R65 | Res., Chip 10.7K 0.1W 1% | AACCR16-1072FM |
| 90 | 1 | R66 | Res.,Chip 1.10K 0.1W 1% | AACCR16-1101FM |
| 93 | 1 | R75 | Res.,Chip 6.65K 0.06W 1% | AACCR16-6651FM |
| 94 | 1 | R76 | Res.,Chip 20K 0.1W 1% | AACCR16-2002FM |
| 95 | 1 | S1 | SMD switch, 6-pos. | ApemDM-06 |
| 96 | 10 | TP1,TP2,TP6-TP13 | Turret,Testpoint | MillMax 2501-2 |
| 99 | 1 | U2 | I.C., Voltage Reg. | LinearTech.Corp.LTC3738CUHF |
| 100 | 1 | U3 | I.C., Dual Op-Amp | Linear Technology Corp.LT1361CS8 |
| 101 | 1 | U4 | I.C., Feedback Amp | Linear Tech. Corp. LT1210CR |
| 102 | 1 | U5 | I.C., Low Pwr Timer | TexasInst.TLC555ID |
| 103 | 1 | U6 | I.C., Volt.Reg. | Linear Tech.Corp.LT1930ES5 |
| 104 | 1 | U7 | I.C., Volt. Ref. | Linear Tech.Corp.LT1634BCMS8-1.25 |
| 105 | 1 | U8 | I.C., Op Amp | Linear Tech.Corp.LT1800CS5 |
| 106 | 1 | U9 | I.C., Volt. Reg. | Linear Tech.Corp.LT1616ES6 |
| 107 | 1 | VR1 | I.C.,Volt. Ref. | Linear Tech.Corp. LT1004CS8-1.2 |
| 108 | 12 |  | NUT，BRASSNUTS#10-32 | ANY#10-32 |
| 109 | 6 |  | RING,LUG RING #10 | KEYSTONE#10 |
| 110 | 6 |  | WASHER,TINPLATEDBRASS | ANY#10 |
| 111 | 4 |  | SCREW,#4-40, 1/4" | ANY |
| 112 | 4 |  | STANDOFF，#4-401/2" | MICROPLASTICS14HTSP003 |
| 113 | 1 |  | FAB,PRINTEDCIRCUITBOARD | DEMOCIRCUIT#721A |
|  |  |  | STENCIL (TOP&BOTTOM) | STENCIL721A |
| 114 | 2 |  |  |  |
|  |  | NOTE:*Reference DesignatoronPCB | NOTE:*Reference DesignatoronPCB |  |

<!-- image -->