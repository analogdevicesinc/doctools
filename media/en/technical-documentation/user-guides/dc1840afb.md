<!-- lastmod 2021-04-07 -->
<!-- image -->

## Description

Demonstration kit DC1840A is a 12-port Type 2 power sourcing  equipment  (PSE)  composed  of  a  DC1682A daughter card and DC1680A mother board. The kit is used for evaluation of the L TC4270B and L TC4271 PSE chipset. Up to 12 powered devices (PDs) can be connected and powered from this system using a single power supply. A DC590 is connected to the DC1680A for I 2 C interfacing with QuikEval™. This demonstration manual provides a Quick Start Procedure, a DC1682A overview, a DC1680A

## BoarD photo

<!-- image -->

dc1840afb

<!-- image -->

## DEMO MANUAL DC1840A

## DC1682A and DC1680A LTC4270/LTC4271 12-Port PSE with Digital Isolation

overview, schematics, BOMs, and layout printouts. Other available supporting documents for the DC1840A are the LTC4270/LTC4271 Layout Guide and the LTC4271 PSE Demo Software Users Manual.

Design  files  for  this  circuit  board  are  available  at http://www.linear .com/demo

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks and QuikEval is a trademark of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## Quick start proceDure

Demonstration  kit  DC1840A  includes  the  DC1682A daughter card and DC1680A mother board. The kit is set up for evaluating the L TC4270/LTC4271. Follow the procedure below and refer to Figures 1 through 4 for proper equipment setup.

1. On the DC1682A set AUTO jumper JP1 to HI (Figure 1) to enable AUTO pin mode.
2. On the DC1682A set MID jumper JP2 to LO (Figure 1) to disable midspan mode.
3. Align  pin  1  of  the  34-pin  male  connector  on  the  DC1682A with  pin  1  of  the  34-pin  female  connector  on  the DC1680A (Figure 2). Pin 12  is  polarized  to  assist  with  the
4. alignment. Carefully push the DC1682A straight down until  the  two  34-pin  connectors  are  flush  with  each  other .
4. On the DC1680A, connect a supply with the positive rail to POS and negative rail to NEG (Figure 3). Use a power supply capable of sourcing the maximum load expected (12 ports × 850mA ≥ 10.2A). Ramp the supply up to 55V .
5. Connect up to 12 PDs to the DC1680A, J4 (Figure 3).
6. The  DC590 is optionally  connected to  the  DC1680A connector J5 with a 14-pin ribbon cable (Figure 3). A GUI for  the  L TC4270/L TC4271  is  brought  up  by  QuikEval for I 2 C interfacing from a PC (Figure 4).

Figure 1. DC1682A Backside. Setting AUTO and MID Jumpers

<!-- image -->

Figure 2. Inserting the DC1682A into J1 of the DC1680A

<!-- image -->

dc1840afb

<!-- image -->

## Quick start proceDure

<!-- image -->

Figure 3. DC1680A Basic Setup

<!-- image -->

Figure 4. System Setup with the DC590, DC1680A, DC1682A and 55V Power Supply

<!-- image -->

dc1840afb

## Demonstration circuit 1682a operation

## 12-Port PSE Daughter Card with Digital Isolation

Demonstration  circuit  1682A  (Figure  5)  features  the LTC4270/LTC4271 chipset on a compact daughter card with  digital  isolation.  The  L TC4270/L TC4271  chipset  is a  12-port  power  sourcing  equipment  (PSE)  controller designed for use in IEEE 802.3at Type 1 and Type 2 (high power) compliant Power over Ethernet (PoE) systems. A transformer  isolated  communication  protocol  replaces expensive opto-couplers and complex isolated 3.3V  supply resulting in significant BOM cost savings. The LTC4270/ LTC4271 chipset delivers lowest-in-industry heat dissipation  by  utilizing  low  R ON   external  MOSFETs  and  0.25Ω  sense resistors, eliminating the need for expensive heat sinks.

Advanced power management features in the LTC4270/ LTC4271 chipset include: per port 12-bit current monitoring ADCs, DAC programmable current limit, and versatile quick shutdown of preselected ports. PD discovery uses a proprietary  dual  mode  4-point  detection  mechanism  ensuring excellent immunity from false PD detection. Midspan PSEs are supported with 2-event classification and a two second backoff timer . The L TC4270/LTC4271 includes an I 2 C serial interface operable up to 1MHz.

The  DC1682A  demonstrates  proper  LTC4270/LTC4271 board layout that is approximately the height and width of a 2 × 6 RJ45 connector . The compact layout is made possible by the  small  package  size  of  key  components.  The LTC4270 is in a 7mm × 8mm QFN, while the LTC4271 is in a 4mm × 4mm QFN. Each port has a FDMC3612 MOSFET in a 3mm × 3mm power33 package.

The daughter card inserts in the DC1680A mother board through J1, a polarized 34-pin connector . Isolated 3.3V and logic control signals are brought in on this connector . Also connected at J1 is the PoE V EE  supply from the mother board and 12 PSE controlled outputs.

Figure 5. DC1682A 12-Port PSE Daughter Card with Digital Isolation Features the LTC4270 and LTC4271

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1682a operation

## Board Layout

Proper board layout  is  crucial  for  proper  L TC4270/L TC4271 chipset operation, robustness, and accuracy. When laying out, pay attention to parts placement, Kelvin sensing, power paths, and copper fill. It is imperative to follow the LTC4270/LTC4271 Layout Guide document when laying out the board.

## Isolation and Power Supplies

The LTC4270/LTC4271 chipset provides communication across  an  isolation  barrier  through  a  data  transformer (Figure 6). This eliminates the need for expensive optocouplers. All digital pins reside on the digital ground reference and are isolated from the analog PoE supply. A 3.3V supply for V DD  and an isolated V EE  supply are connected to the DC1682A through the 34-pin connector .

<!-- image -->

Figure 6. DC1682A Digital and Analog Isolation

<!-- image -->

## Demonstration circuit 1682a operation

## I 2 C Communication and Addressing

The LTC4271 internal registers are accessed via I 2 C to  read and/or write configuration, status, and interrupt registers. The I 2 C lines SDAOUT , SDAIN and SCL connect to the 34-pin connector (Figure 7). Subsequently, the I 2 C bus is accessed on the DC1680A.

The  LTC4270/LTC4271  chipset  has  an  address  of (A 6 10A3 A 2 A1 A 0 b), where A 6 , A 3 , A 2 , A 1 , and A 0  are the logic  state  of  the  AD6,  AD3,  AD2,  AD1,  and  AD0  pins respectively. On the DC1682A, AD0 and AD1 are tied low with pull-down resistors. AD2, AD3 and AD6 are brought out to the 34-pin connector (Figure 7) and set with three switches on the DC1680A.

Figure 7. DC1682A LTC4271 I 2 C and Address Connections

<!-- image -->

## I/O LED Indicators

The DC1682A features four LEDs to indicate the states of the  L TC4270/L TC4271  chipset  general  purpose  input  output pins. These pins are configured as inputs or outputs via I 2 C. GP1 and GP0 are referenced to DGND and driven by the LTC4271 when set as outputs (Figure 8). XIO0 and XIO1 are referenced to V EE  and are driven by the L TC4270 when set as outputs (Figure 9). J2 provides test points for access to these I/Os.

<!-- image -->

Figure 8. DC1682A, LTC4270 General Purpose I/O LED Indicators

<!-- image -->

Figure 9. DC1682A, LTC4271 General Purpose I/O LED Indicators

<!-- image -->

Figure 10. DC1682A AUTO and MID Jumpers

<!-- image -->

## Demonstration circuit 1682a operation

## AUTO and MID Jumpers

The  AUTO  and  MID  pins  of  the  L TC4271  are  set  by jumpers  JP1  and  JP2  respectively  on  the  DC1682A (Figure 10). Setting JP1 to HI enables the AUTO pin mode in the L TC4270/L TC4271 chipset. J2 provides test points for access to AUTO and MID.

In  AUTO  pin  mode  (JP1  high),  the  L TC4270/L TC4271 chipset internal I 2 C registers default to the AUTO pin high state after a software or hardware reset, or system power on. The LTC4270/71 chipset autonomously detects, powers on and disconnects power to PDs without the need for I 2 C host control.

Setting JP1 to LO disables AUTO pin mode and sets the LTC4270/LTC4271  chipset  to  a  low  current  shutdown mode. An I 2 C host controller can then be used to configure the L TC4270/LTC4271 chipset to semi-auto mode for controlled PSE operation or to manual mode for test purposes.

Setting JP2 to HI enables the midspan mode detection backoff timer in the L TC4270/LTC4271 chipset. For endpoint PSEs, set JP2 to LO to disable midspan mode.

For  quick  PSE  evaluation  in  AUTO  pin  mode  with MIDSPAN disabled, set  JP1  HI  and  JP2  LO  on  the  DC1682A.

<!-- image -->

Figure 11. DC1682A, 1 of 12 Ports Outputs. S1B Protection Diodes Located on the DC1680A

<!-- image -->

## S1B Diodes Port Protection

Ethernet ports can be subject to significant ESD events when long data cables, each potentially charged to thousands of volts, are plugged into the low impedance of the RJ45 jack. To protect against damage, each port requires a  pair  of  clamp  diodes;  one  to  AGND  and  one  to  V EE (Figure 11). An additional surge suppressor is required for each LTC4270 chip from V EE  to AGND. The diodes at the ports steer harmful surges into the supply rails, where they are absorbed by the surge suppressor and the V EE bypass capacitance. The surge suppressor has the additional benefit of protecting the L TC4270 from transients on the V EE  supply.

S1B  diodes  work  well  as  port  clamp  diodes.  The  two S1B diodes per port are a part of the LTC4270/LTC4271 application. These components are not on the DC1682A due to space constraints but are shown in Figure 11 for completeness.

In addition to the S1B diodes, a SMAJ58A or equivalent is  recommended  for  the  V EE   surge  suppressor  placed directly across the AGND and V EE  pins on the L TC4270.

## Demonstration circuit 1680a operation

Demonstration circuit 1680A is a 12-Port, IEEE802.3at Type 1 and Type 2 PoE PSE mother board. This board accepts  various  PSE  daughter  cards  featuring  Linear Technology PSE controllers. The DC1680A is capable of powering up to 12 PDs.

## Daughter Card Insertion Precautions

When inserting or removing the daughter card into the DC1840A, verify all supplies and LEDs are off. Push the card straight down for insertion or pull straight up for removal to avoid bending the connector pins. Follow the instructions in the Quick Start Procedure for alignment.

## VEE  Supply

Connect a power supply for V EE   with  the  positive  rail  to  POS and negative rail to NEG as shown in Figure 3 of the Quick Start Procedure. Set the voltage within the range in Table 1 depending on whether the application is a Type 1 or Type 2. Choose a power supply rating and set the current limit high enough to provide power for the maximum number of PDs connected and to meet each PD power requirements.

Table 1. DC1680A V EE  Power Range for Type 1 and Type 2 PSEs

| PSE TYPE | V EE SUPPLY RANGE | MAX DELIVERED PORT POWER | POWER SUPPLY* |
| - | - | - | - |
| Type 1 | 45V to 57V | 13W | 300W |
| Type 2 | 51V to 57V | 25.5W | 600W |

## PD Connection

PDs are connected using an Ethernet cable to any of the 12 ports at the 2×6, RJ45 connector J4 on the DC1680A (Figure 3). J4 has an integrated Ethernet transformer and common mode termination for each port. Test points for port outputs OUT1 through OUT12 are provided.

## DC1680A USER FEATURES

Refer to Figure 12 and Figure 13 for the following user features.

## Onboard 3.3V Supply

The DC1680A has an onboard V DD33  digital supply generated from the V EE supply.  V DD33   is  tied  to  AGND,  and  DGND is a negative voltage referenced to AGND. If an external 3.3V supply is to be used, contact Linear Technology Applications for proper connection.

## VEE  and V DD33  LED Indicators

LEDs for V EE  and V DD33  indicate if voltage is present at these supplies. Verify these LEDs are off before inserting or removing the daughter card.

## Digital Connections

The  DC1680A  has  connections  for  I 2 C  control  from  a host  controller .  The  DC590  is  optionally  connected  to the DC1680A at J5 through a 14-pin ribbon cable. The QuikEval software will automatically detect the DC1680A and open the LTC4271 GUI. Refer to the LTC4271 PSE Demo Software User Manual document for instructions on using the GUI. A second 14-pin ribbon cable can be connected to J6 for I 2 C expansion to another DC1680A board  with  slight  board  modifications.  Contact  Linear Technology Applications for instructions.

Digital test points include SCL, SDA, DGND, INT , MSD , and RESET . I 2 C address pin AD6, AD3, and AD2 are set with a 3-bit switch SW3.

## Midspan PSE

The  DC1840A  can  be  configured  as  a  midspan  PSE. Upstream switch data comes in to J3. Data and PoE go out to a PD at J4. Set both MID and AUTO pins logic high.

<!-- image -->

## Demonstration circuit 1680a operation

## MSD and RESET Pushbuttons

Pushbutton switch SW1, when pressed, pulls the RESET pin of the daughter card logic low. The PSE controller is then held inactive with all  ports  off  and  all  internal  registers reset  to  their  power-up  states.  When  SW1 is released, RESET is  pulled  high,  and  the  PSE  begins  normal  operation.

Pushbutton switch SW2 when pressed pulls the maskable shutdown input ( MSD ) pin of the daughter card logic low. When pressed, all  ports  that  have  their  corresponding  mask bit set in the mconfig register of the PSE controller will be shutdown. These ports must then be manually re-enabled via I 2 C or by resetting the PSE.

<!-- image -->

Figure 12. DC1680A Connections and Supply LEDs

<!-- image -->

<!-- image -->

## Demonstration circuit 1680a operation

## Interrupt LED

A red LED indicates when the INT line is pulled logic low by the daughter card. When the interrupt is cleared (high) via I 2 C servicing, the LED is turned off.

## Port 1 Through 12 Power LED Indicators

Each PSE port has a green LED indicator to show when PoE power is present at the port. The LEDs are driven by the respective port OUT voltage.

## DC1680A System Setup

Figure  14  shows  a  basic  DC1680A  system  setup.  The DC1682A daughter card is inserted in the 34-pin connector J1. A power supply is connected to V EE  with banana cables.  The  DC590  connects  with  14-pin  ribbon  cable to the DC1680A and to a PC via USB. On the PC a GUI communicates with the board. At the PSE output, PDs are connected. A sample PD demo board is shown in Figure 14.

<!-- image -->

Figure 13. DC1680A Address Switch, Pushbutton Switches, INT LED, and Port Power LEDs

<!-- image -->

## Demonstration circuit 1680a operation

<!-- image -->

Figure 14. DC1680A and DC1682A System Setup with Power Supply, DC590 and PD Demo Board

<!-- image -->

## Demonstration circuit 1682a Layout

Top Silkscreen

<!-- image -->

Layer 1: Top Layer

<!-- image -->

Layer 2: V EE  Plane 1

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1682a Layout

Layer 3: V EE  Plane 2

<!-- image -->

Layer 4: Bottom Layer

<!-- image -->

Bottom Silkscreen

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1680a Layout

## Top Silkscreen

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1680a Layout

Layer 1: Top Layer

<!-- image -->

<!-- image -->

## Demonstration circuit 1680a Layout

Layer 2: AGND, CGND Plane 1

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1680a Layout

Layer 3: SIG, AGND, CGND Plane 2

<!-- image -->

<!-- image -->

## Demonstration circuit 1680a Layout

Layer 4: SIG, AGND, CGND Plane 3

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1680a Layout

Layer 5: SIG, CGND, CGND Plane 4

<!-- image -->

<!-- image -->

## Demonstration circuit 1680a Layout

## Layer 6: Bottom Layer

<!-- image -->

dc1840afb

<!-- image -->

## Demonstration circuit 1680a Layout

## Bottom Silkscreen

<!-- image -->

<!-- image -->

dc1840afb

## parts List

## DC1682A

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 12 | C1 TO C12 | CAP, X7R, 0.22µF, 100V, 10% 0805 | AVX, 08051C224KAT2A |
| 2 | 1 | C19 | CAP, X7R, 1µF, 100V, 10% 1206 | AVX, 12061C105KAT2A |
| 3 | 3 | C20, C22, C23 | CAP, X7R, 1µF, 16V, 10% 0603 | AVX, 0603YC105KAT2A |
| 4 | 3 | C21, C25, C26 | CAP, X7R, 0.1µF, 25V, 10% 0603 | AVX, 06033C104KAT2A |
| 5 | 1 | C24 | CAP, X7R, 2nF, 2kV, 10% 1808 | AVX, 1808GC202KAT2A |
| 6 | 1 | D1 | TVS, 58V, SMA | DIODES, SMAJ58A |
| 7 | 1 | D26 | DIODE, 100V, B1100 SMA | DIODES, B1100-13-F |
| 8 | 4 | D2 TO D5 | LED, GREEN, 0603 | LITE ON, LTST-C190KGKT |
| 9 | 2 | JP1, JP2 | 3-PIN 0.079 SINGLE ROW HEADER | SAMTEC, TMM103-02-L-S |
| 10 | 2 | XJP1, XJP2 | SHUNT, 0.079" CENTER | SAMTEC, 2SN-BK-G |
| 11 | 1 | J1 | CON, 2mm, 34-PIN, RIGHT ANGLE | SAMTEC, TMM134-01-T-S-RA |
| 12 | 0 | J2 (OPT) | 2×5, 0.079 DOUBLE ROW HEADER |  |
| 13 | 12 | Q1 TO Q12 | N-CH, 100V, 7.5A, Power 33 | FAIRCHILD, FDMC3612 |
| 14 | 1 | Q13 | NPN TRANSISTOR, BC846AS, SOT-363 | DIODES, BC846AS-7 |
| 15 | 48 | RL1, RK1, RJ1, RI1, RH1, RG1, RF1, RE1, RD1, RC1, RB1, RA1, RL2, RK2, RJ2, RI2, RH2, RG2, RF2, RE2, RD2, RC2, RB2, RA2,RL3, RK3, RJ3, RI3, RH3, RG3, RF3, RE3, RD3, RC3, RB3, RA3, RL4, RK4, RJ4, RI4, RH4, RG4, RF4, RE4, RD4, | RES, CHIP, 1Ω, 1/16W, 1% 0603 | NIC, NRC06F1R00TRF |
| 16 | 3 | R7, R8, R9 | RES, CHIP, 0Ω, 1/16W, 1% 0603 | VISHAY, CRCW06030000Z0EA |
| 17 | 0 | R26, R27 (OPT) | RES, 0603 |  |
| 18 | 8 | R13, R14, R15, R16, R21, R22, R23, R24 | RES, CHIP, 100, 1/16W, 1% 0603 | NIC, NRC06F1000TRF |
| 19 | 2 | R28, R29 | RES, CHIP, 560, 1/16W, 5% 0603 |  |
| 20 | 2 | R30, R31 | RES, CHIP, 27k, 1/8W, 5% 0805 |  |
| 21 | 2 | R32, R33 | RES, CHIP, 1k, 1/16W, 5% 0603 |  |
| 22 | 1 | T1 | TRANSFORMER, ETHERNET, 10/100 | MIDCOM WURTH, 7490100143 |
| 23 | 1 | U1 | IC, DIGITAL PSE CONTROLLER 24-LEAD 4mm × 4mm QFN | LINEAR TECHNOLOGY, LTC4271IUF#TRPBF |
| 24 | 1 | U2 | IC, 12-PORT PSE CONTROLLER 52-LEAD 7mm × 8mm QFN | LINEAR TECHNOLOGY, LTC4270BIUKG#TRPBF |
| 25 | 2 | STENCIL |  |  |

dc1840afb

<!-- image -->

## parts List

## DC1680A

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components | Required Circuit Components |
| 1 | 2 | J7, J8 | JACK BANANA | KEYSTONE, 575-4 |
| 2 | 1 | C1 | CAP, ALUM, 47µF, 100V H13 size | PANASONIC, EEEFK2A470AQ |
| 3 | 3 | C2, C13, C14 | CAP, X7R, 0.1µF 25V, 10% 0603 | AVX, 06033C104KAT2A |
| 4 | 3 | C3, C11, C12 | CAP, X7R, 1µF 16V, 10% 0603 | TDK, C1608X7R1C105K |
| 5 | 1 | C4 | CAP, X7R, 0.01µF 50V, 10% 0603 | AVX, 06035C103KAT2A |
| 6 | 1 | C5 | CAP, X5R, 10µF, 16V, 10% 0805 | AVX, 0805YD106KAT2A |
| 7 | 1 | C6 TO C9 | CAP, X7R, 1nF, 2kV, 10% 1808 | TDK, C4520X7R3D102K |
| 8 | 1 | C10 | CAP, X7R, 1µF, 100V, 10% 1210 | AVX, 12101C105KAT2A |
| 9 | 1 | CLD1 | RES., CHIP, 20k, 1/4W, 5%, 1206 | VISHAY, CRCW120620K0JNEA |
| 10 | 1 | D1 | ZENER DIODE, 6.2V, SOD-123 | ON SEMICONDUCTOR, MMSZ4691T1G |
| 11 | 3 | D2, D3, D4 | DIODES, S5BC SMC | DIOSES, S5BC-13-F |
| 12 | 1 | D5 | VOLTAGE SUPPRESSORS, 1.5SMC62A SMC | VISHAY, 1.5SMC62A |
| 13 | 24 | D6 TO D29 | RECTIFIERS, S1B, 100V, SMA | FAIRCHILD, S1B |
| 14 | 1 | D31 | ZENER DIODE, DDZ9688, 4.7V, SOD-123 | DIODES, DDZ9688-7 |
| 15 | 2 | F1, F2 | FUSE, 10A, 154 SERIES | LITTLEFUSE, 0154010 |
| 16 | 17 | E1 TO E17 | TESTPOINT, TURRET, 0.061" PBF | MILL-MAX, 2308-2-00-80-00-00-07-0 |
| 17 | 1 | J1 | CONNECTOR, 2mm BOX SOCKET, 34-PIN | SAMTEC, MMS-134-02-T-SV |
| 18 | 0 | J2 (OPT) | HEADER, POWER, |  |
| 19 | 1 | J3 | CONNECTOR, SS-73100-046 RJ45 | BEL STEWART CONNECTOR, SS-73100-046 |
| 20 | 1 | J4 | INTEGRATED CONNECTOR MODULES | TYCO, 1840374-1 |
| 20 | 1 | J4 | INTEGRATED CONNECTOR MODULES | BEL STEWART CONNECTOR, 0854-2X6R-AH (ALTERNATE) |
| 20 | 1 | J4 | INTEGRATED CONNECTOR MODULES | DELTA, 12M0350-R (ALTERNATE) |
| 21 | 2 | J5, J6 | CONNECTOR, HD2X7-079 | MOLEX, 87831-1420 |
| 22 | 13 | LED1 TO LED13 | LED, GREEN | ROHM SML-010FTT86L |
| 23 | 1 | LED14 | LED, RED | ROHM SML-010VTT86L |
| 24 | 1 | LED15 | LED, AMBER | ROHM SML-010DTT86L |
| 25 | 12 | Q1 TO Q12 | MOSFET, P-CH, 30V Si2343CDS | VISHAY, Si2343CDS |
| 26 | 2 | Q13, Q14 | PNP TRANSISTOR, ZXTP19100CG, SOT-223 | ZETEX, ZXTP19100CGTA |
| 27 | 3 | REP1, REP2, R6 | RES, CHIP, 5.1k, 1/16W, 5%, 0603 | AAC, CR16-5101FM |
| 28 | 12 | RD1 TO RD12 | RES, CHIP, 2M, 1/16W, 5%, 0603 | VISHAY, CRCW06032M00JNEA |
| 29 | 12 | RE1 TO RE12 | RES, CHIP, 10M, 1/16W, 5%, 0603 | YAGEO, RC0603FR-0710ML |
| 30 | 13 | RL1 TO RL12, R7 | RES, CHIP, 1.5k, 1/16W, 5%, 0603 | AAC, CR16-152JM |
| 31 | 2 | R1, R2 | RES, CHIP, 470, 1/16W, 5%, 0603 | VISHAY, CRCW0603470RJNEA |
| 32 | 0 | R3, R4, R16, R17 (OPT) | RES, 0603 |  |
| 33 | 1 | R5 | RES, CHIP, 100k, 1/8W, 5%, 0805 | VISHAY, CRCW0603100KJNEA |
| 34 | 8 | R8 TO R15 | RES, CHIP, 3.9k, 1/4W, 5%, 1206 | VISHAY, CRCW12063K90JNEA |

dc1840afb

<!-- image -->

## parts List

## DC1680A

| ITEM | QTY | REFERENCE | PART DESCRIPTION | MANUFACTURER/PART NUMBER |
| - | - | - | - | - |
| 35 | 2 | R18, R19 | RES, CHIP, 0, 1/16W, 0603 | VISHAY, CRCW06030000Z0EA |
| 36 | 2 | R20, R21 | RES, CHIP, 1k, 1/8W, 5%, 0805 | AAC, CR10-102JM |
| 37 | 0 | R22, R23 (OPT) | RES, 0805 |  |
| 38 | 2 | SW1, SW2 | SWITCH, PUSH BOTTOM | WÜRTH, 434123050816 |
| 39 | 1 | SW3 | SWITCH, 219-3MST | CTS ELECTRIC COMPONENTS, 219-3MST |
| 40 | 10 | E18 TO E27 | TESTPOINT, TURRET, 0.094" PBF | MILL-MAX, 2501-2-00-80-00-00-07-0 |
| 41 | 1 | U4 | IC, 24LC025, TSSOP-8 | MICROCHIP, 24LC025 I /ST |
| 42 | 1 | U5 | IC, LT1761ES5-3.3, SOT23-5 | LINEAR, LT1761ES5-3.3#TR |
| 43 | 2 | STENCIL |  |  |
| 44 | 5 | MH1 TO MH5 | STAND-OFF, NYLON 0.75" | KEYSTONE, 8834 (SNAP ON) |

<!-- image -->

## Dc1682a schematic Diagram

<!-- image -->

<!-- image -->

D

E

M

O

A

N

U

L

C

1

8

4

0

dc1840afb

## Dc1680a schematic Diagram

<!-- image -->

dc1840afb

<!-- image -->

## Dc1680a schematic Diagram

<!-- image -->

<!-- image -->

dc1840afb

## DEMO MANUAL DC1840A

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

Copyright © 2004, Linear Technology Corporation dc1840afb

<!-- image -->