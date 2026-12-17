<!-- lastmod 2022-08-03 -->
## MAX15068 Evaluation Kit

## General Description

The MAX15068 evaluation kit (EV kit) provides a proven design to evaluate the MAX15068 dual ORing, single hotswap controller. The EV kit operates from a 4.8V to 18V range  and  provides  a  solution  for  evaluating  two  input supply  rail  applications  requiring  the  safe  insertion  and removal of circuit line cards from a live backplane. Each rail has an individual ideal diode and is connected to the load  through  a  single  hot-swap  MOSFET.  The  EV  kit uses the MAX15068ATP+ in a 4mm x 5mm, 20-pin TQFN package on a proven four-layer PCB design.

## Features and Benefits

- 4.8V to 18V Operating Voltage Range
- Banana Jacks for Input and Output Voltage
- Current Monitoring
- Programmable Slew-Rate Control
- Selectable Circuit-Breaker Threshold
- Configurable Undervoltage Lockout
- Adjustable Current-Limit Fault Delay
- FAULT and PG Outputs
- Enable Input
- Proven PCB Layout
- Fully Assembled and Tested

Ordering Information appears at end of data sheet.

Evaluates: MAX15068

## Quick Start

## Required Equipment

- MAX15068 EV kit
- Two 4.8V to 18V DC power supplies (PS1, PS2)
- Voltmeter

## Procedure

The EV kit is fully assembled and tested. Follow the steps below to verify board operation. Caution: Do not turn on the power supply until all connections are completed.

- 1) Verify that a shunt is installed across jumper JP1.
- 2) Verify  that  a  shunt  is  installed  across  pins  1-2  on jumper JP2.
- 3) Turn on power-supply PS1 and set the supply to 12V, then disable the power supply.
- 4) Turn on power-supply PS2 and set the supply to 12V, then disable the power supply.
- 5) Connect the positive  terminal  of  power-supply  PS1  to the IN1 banana jack on the EV kit. Connect the negative terminal of the power supply to the GND banana jack.
- 6) Connect the positive terminal of power-supply PS2 to the IN2 banana jack on the EV kit. Connect the negative terminal of the power supply to the GND banana jack.
- 7) Enable the power supplies.
- 8) Verify  that  the  voltage  between  the  OUT  and  GND banana jacks is 12V.
- 9) The EV kit is now ready for additional evaluation.

<!-- image -->

## MAX15068 Evaluation Kit

## Detailed Description of Hardware

The  MAX15068  EV  kit  provides  a  proven  design  to evaluate  the  MAX15068  dual  ORing,  single  hot-swap controller. The  EV kit  can  be  easily  connected  between two system power inputs and the load using the banana jacks  provided  for  the  input  and  output.  PCB  pads  are provided to monitor and control the device signals. The EV kit operates between 4.8V and 18V.

## Enable Input ( EN )

The  device's  enable  input  is  controlled  by  jumper  JP1. If a shunt is installed across JP1, a 10µA current source pulls  the EN pin  up  to  a  diode  drop  below  V S   and  the MOSFETs are not allowed to turn on. With this setting, a test point ( EN ) is also provided to drive the EN pin. If no shunt is installed across jumper JP1, the EN pin is forced to GND and hot-swap control is enabled. See Table 1 for JP1 settings.

## Priority Control Input (PC)

The  device  features  a  priority  control  input  pin  to  give priority to IN1 when the IN1 and IN2 supplies are equal. To enable priority control for IN1, set JP2 to pins 2-3 to connect the IN1 supply to a resistive divider to the PC pin of the device. To disable IN1 priority control and allow the IN2  ideal  diode  controller  to  operate  normally,  connect JP2 to pins 1-2 to connect the PC pin to GND. See Table 2 for JP2 settings.

## Table 1. JP1 Jumper Selection ( EN )

| SHUNT POSITION | EN PIN | HOT-SWAP CONTROL |
| - | - | - |
| Installed* | Connected to GND | Enabled |
| Not installed | Internal 10µA pullup | Disabled unless driven low externally |

## Table 2. JP2 Jumper Selection (PC)

| SHUNT POSITION | ON PIN | IN1 PRIORITY CONTROL |
| - | - | - |
| 1-2 | Connected to GND | Disabled |
| 2-3* | Connected to IN1 through resistor-divider R7/R8 | Enabled |

## ON Control Input

Jumper  JP3  controls  the  ON  input  of  the  device.  By installing a shunt on JP3, the CSP node connects to the ON  pin  through  resistive  divider  R3/R4.  A  rising  edge above 1.235V on the ON pin turns on the external hotswap MOSFET and a falling edge below 1.155V turns it off. If no shunt is installed across JP3, the ON pin is pulled to  GND through resistor  R3  and  the  EV  kit  is  disabled. See  Table  3  and  the Undervoltage  Lockout section  for JP3 settings.

## Circuit Breaker (CB)

The  device  features  a  programmable  current  limit  with a circuit-breaker function that protects the external MOSFETs against short circuits or excessive load current. The voltage across external sense resistor R51 is monitored by  an  electronic  circuit  breaker  and  active  current-limit amplifier. Jumper JP4 sets the current-limit threshold for the internal circuit breaker (CB) of the device. See Table 4 for JP4 settings.

## Timer Capacitor (CDLY)

Capacitor C4 is used to set the time-out delay for current limit before the external hot-swap MOSFET is turned off at a rate of 12ms/µF, with the duration of the off time set at 617msec/µF. As configured, the EV kit has a current-limit delay of 1.2ms and a turn-off time of 61.7ms.

## Table 3. JP3 Jumper Selection (ON)

| SHUNT POSITION | ON PIN | UVLO |
| - | - | - |
| Installed* | Connected to CSP through resistive divider R3/R4 | Configured through R3/R4 resistive divider |
| Not installed | Connected to GND through R3 | EV kit disabled |

## Table 4. JP4 Jumper Selection (CB)

| SHUNT POSITION | CB PIN CONNECTED TO | CIRCUIT BREAKER THRESHOLD (mV) |
| - | - | - |
| 1-2* | VS | 65 |
| Not connected | Open | 50 |
| 2-3 | GND | 35 |

* Default position.

Evaluates: MAX15068

│

## MAX15068 Evaluation Kit

## Setting the Output Slew Rate

An external capacitor (C5) is connected from GATE to GND of  the  IC  to  reduce  the  output  slew-rate  during  startup. During start-up, a 10µA (typ) current is sourced to enhance the MOSFET. C5 can be calculated according to the formula below:

<!-- formula-not-decoded -->

where  I GATE is  10µA  (typ),  ∆t  is  the  desired  rise  time, and ∆V GATE is the voltage at the source of the hot-swap MOSFET after turn-on is complete.

## Undervoltage Lockout

The EV kit provides an option to configure the undervoltagelockout threshold when a shunt is installed across jumper

## Evaluates: MAX15068

JP3. The undervoltage-lockout threshold for the device is configured by the CSP voltage level, divided by R4 and R3  at  the  ON  pin.  By  default,  the  undervoltage-lockout threshold is set to 4.8V.

## Analog Current Monitor Output (IPMON)

The device's IPMON pin has a 0 to 1.7V output voltage range  and  monitors  the  system  input  current  that  is sensed by the current flowing through sense resistor R51.

The voltage at IPMON is proportional to the input current by the following equation:

<!-- formula-not-decoded -->

where G IM  = 71.565.

│

## MAX15068 EV Kit Bill of Materials

|  |  | OPEN |  |  |  |  |  |  |  | IN1 | GND | IN2 | GND SENSEP | OUT |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| STATUS EVKIT-NOT TEST | FOR ACTIVE | EVKIT-NOT FOR TEST | EVKIT- CUSTOM | ACTIVE | NOT RECOMMEND ED | EVKIT-NOT FOR TEST | ACTIVE | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST EVKIT-NOT | FOR TEST EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST EVKIT-NOT | FOR TEST | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST |
| DESCRIPTION CAPACITOR; SMT (0603); CERAMIC CHIP; 0.1UF; 50V; TOL=10%; MODEL=; TG=-55 DEGC TO +125 DEGC; TC=X7R; NOT RECOMMENDED FOR NEW DESIGN USE 20-000u1-01 CAPACITOR; SMT; 0603; CERAMIC; 0.015uF; 50V; 10%; X7R; - | 55degC to + 125degC CAPACITOR; SMT (CASE_F); ALUMINUM-ELECTROLYTIC; 100UF; | 50V; TOL=20%; MODEL=CE-BS SERIES; TG=-40 DEGC TO +85 DEGC EVKIT USE ONLY;CAPACITOR; SMT (CASE_F); ALUMINUM- | ELECTROLYTIC; 100UF; 50V; TOL=20%; MODEL=CE-BS SERIES; TG=-40 DEGC TO +85 DEGC | CAPACITOR; SMT (0603); CERAMIC CHIP; 1UF; 16V; TOL=10%; MODEL=X7R; TG=-55 DEGC TO +125 DEGC; TC=+/- CAPACITOR; SMT; 0603; CERAMIC; 0.1uF; 25V; 10%; X7R; -55degC | to + 125degC; +/-15% from -55degC to +125degC; NOT RECOMMENDED FOR NEW DESIGN USE - 20-000u1-01 CAPACITOR; SMT (0603); CERAMIC CHIP; 0.1UF; 6.3V; TOL=10%; | MODEL=; TG=-55 DEGC TO +125 DEGC; TC=X7R; NOT RECOMMENDED FOR NEW DESIGN-USE 20-000u1-01 | TEST POINT; PIN DIA=0.1IN; TOTAL LENGTH=0.3IN; BOARD HOLE=0.04IN; RED; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN | DIODE; TVS; SMA; PIV=17V; IF=40A; -55 DEGC TO +150 DEGC | DIODE; LED; J-TYPE SERIES; YELLOWGREEN; SMD; PIV=4.0V; IF=0.015A | DIODE; LED; GW-TYPE SERIES; RED; SMD; PIV=4.0V; IF=0.015A RECEPTACLE; JACK; BANANA; 0.203IN [5.2MM] DIA X 0.218IN [5.5MM] L; 0.203D/0.218L; NICKEL PLATED BRASS | TERMINAL; TURRET; PIN DIA=0.090IN; TOTAL LENGTH=0.328IN; BOARD HOLE=0.094IN;TIN OVER NICKEL MATTE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN RECEPTACLE; JACK; BANANA; 0.203IN [5.2MM] DIA X 0.218IN | [5.5MM] L; 0.203D/0.218L; NICKEL PLATED BRASS RECEPTACLE; JACK; BANANA; 0.203IN [5.2MM] DIA X 0.218IN [5.5MM] L; 0.203D/0.218L; NICKEL PLATED BRASS | RECEPTACLE; JACK; BANANA; 0.203IN [5.2MM] DIA X 0.218IN [5.5MM] L; 0.203D/0.218L; NICKEL PLATED BRASS RECEPTACLE; JACK; BANANA; 0.203IN [5.2MM] DIA X 0.218IN | [5.5MM] L; 0.203D/0.218L; NICKEL PLATED BRASS TERMINAL; TURRET; PIN DIA=0.090IN; TOTAL | LENGTH=0.328IN; BOARD HOLE=0.094IN;TIN OVER NICKEL MATTE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN | TERMINAL; TURRET; PIN DIA=0.061IN; TOTAL LENGTH=0.240IN; BOARD HOLE=0.064IN;TIN OVER NICKEL MATTE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN |
| VALUE 0.1UF | 0.015UF | 100UF | 100UF | 1UF | 0.1UF | 0.1UF | N/A | 17V | LN1351CTR | LN1261CTR 575-4 | 2501-2-00-80- 00-00-07-0 | 575-4 | 575-4 575-4 | 575-4 | 2501-2-00-80- 00-00-07-0 | 2308-2-00-80- 00-00-07-0 |
| MFG ? | ? | ? | ? | ? | ? | ? | ? | DIODES INCORPORA TED | PANASONIC | PANASONIC KEYSTONE | ? | KEYSTONE | KEYSTONE KEYSTONE | KEYSTONE | ? | ? |
| PART # N/A | N/A | N/A | N/A | N/A | N/A | N/A | 5000 | SMAJ17A- 13-F | LN1351C TR | LN1261C TR 575-4 | 2501-2-00- 80-00-00- 07-0 | 575-4 | 575-4 575-4 | 575-4 | 2501-2-00- 80-00-00- 07-0 | 2308-2-00- 80-00-00- 07-0 |
| ENUMBER 20-000U1-91 | 20-0U015-14 | 20-0100U-01A | 20-0100U-01A | 20-0001U-63 | 20-000U1-03 | 20-000U1-R1 | 02- TPMINI5000- 00 | 30-SMAJ17A- 3F-00 | 30- LN1351CTR- 00 30- | LN1261CTR- 00 02-57541P-01 | 02- 250120080000 0070-00 | 02-57541P-01 | 02-57541P-01 02-57541P-01 | 02-57541P-01 | 02- 250120080000 0070-00 | 02- 230820080000 0070-00 |
| Status Pref | Pref | Pref | Pref | Pref | Pref | Pref | Pref | Pref | Pref | Pref Pref | Pref | Pref | Pref Pref | Pref | Pref | Pref |
| REF DES C1- C4,C6,C7,C10,C11,C1 3 | C5 | 2 C8,C9 | 1 C12 | 1 C14 | 1 C15 | 1 C16 | CB,VS,CP1,CP2,OG1, OG2,CDLY,GATE,IM ON,SENSEN | D1,D2 | D3 | E1 | 5 E2,E5,E6,E10,PROBE _GND | 1 E3 | 3 E4,E9,GND 1 E7 | E8 | EN,ON,PC,SENSEP | PG,FAULT |
| QTY 9 | 1 | 3 | 4 |  |  | 7 | 10 | 2 | 1 | 1 D4 1 | 13 | 15 | 16 | 1 | 4 | 19 2 |
| ITEM 1 | 2 |  |  | 5 | 6 |  | 8 | 9 | 10 | 11 12 |  | 14 |  | 17 | 18 |  |

Evaluates: MAX15068

## MAX15068 EV Kit Bill of Materials (continued)

| COMMENTS |  | IN1 | IN2 |  |  | OUT |  |  |  |  | MAX15068ATP+ |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| STATUS EVKIT- | CUSTOM | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST | ACTIVE | ACTIVE | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST ACTIVE ACTIVE ACTIVE ACTIVE ACTIVE EVKIT-NOT ACTIVE ACTIVE ACTIVE TEMPLATE EVKIT-NOT | EVKIT-NOT FOR TEST | EVKIT-NOT FOR TEST | EVKIT- CUSTOM |  |
| DESCRIPTION | TEST POINT; PAD DIA=0.06IN | TERMINAL; TURRET; PIN DIA=0.090IN; TOTAL LENGTH=0.328IN; BOARD HOLE=0.094IN;TIN OVER NICKEL MATTE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN | TERMINAL; TURRET; PIN DIA=0.090IN; TOTAL LENGTH=0.328IN; BOARD HOLE=0.094IN;TIN OVER NICKEL MATTE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT; 2PINS; -65 DEGC TO +125 DEGC | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT; 3PINS; -65 DEGC TO +125 DEGC | TERMINAL; TURRET; PIN DIA=0.090IN; TOTAL LENGTH=0.328IN; BOARD HOLE=0.094IN;TIN OVER NICKEL MATTE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN | TRAN; N-CHANNEL; 2.15 MILLIOHM LOGIC LEVEL MOSFET; NCH; LFPAK; PD-(141W); I-(100A); V-(30V) | TRAN; N-CHANNEL; 1.15 MILLIOHM LOGIC LEVEL MOSFET; NCH; LFPAK; PD-(137W); I-(100A); V-(30V) 10 RESISTOR; 0603; 10 OHM; 1%; 100PPM; 0.10W; THICK FILM 47 RESISTOR, 0603, 47 OHM, 1%, 100PPM, 0.10W, THICK FILM RESISTOR; 0603; 200K; 1%; 100PPM; 0.10W; THICK FILM RESISTOR, 0603, 560K OHM, 1%, 100PPM, 0.10W, THICK FILM RESISTOR; 0805; 3K; 1%; 100PPM; 0.125W; THICK FILM RESISTOR; 0603; 287K OHM; 1%; 100PPM; 0.10W; METAL FILM RESISTOR; 0603; 20K; 1%; 100PPM; 0.10W; THICK FILM RESISTOR; 0805; 1K; 1%; 100PPM; 0.125W; THICK FILM RESISTOR; 0603; 49.9 OHM; 1%; 100PPM; 0.10W; THICK FILM 0 RESISTOR; 0603; 0 OHM; 0%; JUMPER; 0.10W; THICK FILM RESISTOR; 2010; 0.003 OHM; 1%; 75PPM; 1.0W; METAL FILM | TEST POINT; JUMPER; STR; TOTAL LENGTH=0.24IN; BLACK; INSULATION=PBT;PHOSPHOR BRONZE CONTACT=GOLD PLATED | MACHINE FABRICATED; ROUND-STACKING SPACER NO THREAD ; NONE; 1/2IN; NYLON | EVKIT PART; IC; DUAL ORING, SINGLE HOT-SWAP CONTROLLER WITH ACCURATE POWER MONITORING PCB: EPCB15068 |  |
| VALUE | N/A | 2501-2-00-80- 00-00-07-0 | 2501-2-00-80- 00-00-07-0 | PEC02SAAN | PEC03SAAN | 2501-2-00-80- 00-00-07-0 | PSMN2R2- 30YLC | PSMN1R0- 30YLC 200K 560K 3K 287K 20K 1K 49.9 0.003 | SX1100-B | 8833 | MAX15068 PCB |  |
| MFG | ? | ? | ? | SULLINS | SULLINS | ? | NXP | NXP ? ? ? ? ? ? ? ? ? ? ? | KYCON | 8833 KEYSTONE | MAX1506 MAXIM MAXIM |  |
| MFG PART # | N/A | 250120080000 2501-2-00- 80-00-00- 07-0 | 2501-2-00- 80-00-00- 07-0 | PEC02SA AN | PEC03SA AN | 2501-2-00- 80-00-00- 07-0 | PSMN2R2- 30YLC | PSMN1R030Y PSMN1R0- 30YLC N/A N/A N/A N/A N/A N/A N/A N/A N/A N/A N/A | JMPFS1100B- SX1100-B |  | 8ATP+ |  |
| Var Status ENUMBER | Pref N/A | Pref 02- 0070-00 | Pref 02- 250120080000 0070-00 | Pref 01- PEC02SAAN2 P-21 01- | Pref PEC03SAAN3 P-21 | Pref 02- 250120080000 0070-00 90- | Pref PSMN2R230Y LC-21 90- | Pref LC-21 Pref 80-0010R-24 Pref 80-0047R-24 Pref 80-0200K-24 Pref 80-0560K-24 Pref 80-0003K-25 Pref 80-0287K-24 Pref 80-0020K-24 Pref 80-0001K-25 Pref 80-049R9-24 Pref 80-0000R-27 Pref 80-0R003-T7 02- | Pref 00 | Pref 02- SONA012RNT- 00 | Pref MAX15068AT P+ Pref EPCB15068 |  |
| REF DES | GDRV | IN1 | 1 IN2 | 2 JP1,JP3 | 2 JP2,JP4 | OUT | Q1,Q2 | 2 Q3,Q4 3 R1,R9,R10 1 R2 2 R3,R7 1 R4 2 R5,R6 1 R8 1 R11 1 R12 1 R13 2 R14,R15 1 RS1 | 4 SJP1-SJP4 | 4 STANDOFF1- STANDOFF4 | 1 U1 1 | 86 |
| QTY | 1 | 21 1 | 22 | 23 | 24 | 1 | 2 | 27 28 29 30 31 32 33 34 35 36 37 38 | 39 | 40 | 41 42 |  |
| ITEM | 20 |  |  |  |  | 25 | 26 |  |  |  |  | TOTAL |

## MAX15068 EV Kit Bill of Materials (continued)

<!-- image -->

Evaluates: MAX15068

Figure 1. MAX15068 EV Kit Schematic

<!-- image -->

## Evaluates: MAX15068

Figure 2. MAX15068 EV Kit Component Placement Guide-Component Side

<!-- image -->

## Evaluates: MAX15068

Figure 3. MAX15068 EV Kit PCB Layout-Component Side

<!-- image -->

Evaluates: MAX15068

Figure 4. MAX15068 EV Kit PCB Layout-GND Layer 2

<!-- image -->

## Evaluates: MAX15068

Figure 5. MAX15068 EV Kit PCB Layout-Signal/GND Layer 3

<!-- image -->

│

## Evaluates: MAX15068

Figure 6. MAX15068 EV Kit PCB Layout-Solder Side

<!-- image -->

│

## Ordering Information

| PART | TYPE |
| - | - |
| MAX15068EVKIT# | EV Kit |

# Denotes RoHS compliant.

Evaluates: MAX15068

## MAX15068 Evaluation Kit

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 1/14 | Initial release | - |
| 1 | 10/19 | Corrected Procedure, equations, and description. | All |

For pricing, delivery, and ordering information, please visit Maxim Integrated's online storefront at https://www.maximintegrated.com/en/storefront/storefront.html.

Maxim Integrated cannot assume responsibility for use of any circuitry other than circuitry entirely embodied in a Maxim Integrated product. No circuit patent licenses are impOied  0axim ,ntegrated reserYes the right to Fhange the FirFuitry and speFifiFations Zithout notiFe at any time

│

Evaluates: MAX15068