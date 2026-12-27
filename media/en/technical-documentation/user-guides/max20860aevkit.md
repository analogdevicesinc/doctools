<!-- lastmod 2025-03-27 -->
<!-- image -->

## General Description

The  MAX20860A  evaluation  kit  (EV  kit)  is  a  reference platform designed for the evaluation of the MAX20860A, a dual-phase,  compact,  fully  integrated,  highly  efficient, step-down  DC-DC  switching  regulator  IC.  The  IC  is packaged  in  a  36-pin,  4.25mm  x  10mm  FC2QFN.  The MAX20860A is a 60A capable point-of-load (PoL) regulator that can pair with external smart power stages to increase the load current delivery capability, up to 90A or 120A. For more information, refer to the MAX20860A IC data sheet.

The EV  kit is a fully assembled and tested  PCB implementation  of  the  MAX20860A.  Jumper  pins,  test points, and input/output connectors are included to provide a flexible and  convenient  use  for a wide  range  of applications.

## Features and Benefits

- 5V to 16V Input Voltage Range
- 0.4V to 5.8V Output Voltage Range
- 308kHz to 2MHz Switching Frequency
- High Efficiency and Power Density
- Low Component Count
- Single-Output 2-Phase Operation (Optional 3-Phase or 4-Phase Operation with External Power Stages)
- PMBus and AVSBus Protocol Support
- Optimized Performance
- Proven PCB Layout
- Fully Assembled and Tested

Ordering Information appears at end of data sheet.

PMBus and AVSBus are trademarks of SMIF, INC.

Windows is a registered trademark of Microsoft Corp.

## MAX20860A Evaluation Kit

Evaluates: MAX20860A

## Quick Start

## Required Equipment

- MAX20860A EV Kit
- 5V to 16V Power Supply with Optional 3.3V External Power Supply
- 0 to 120A Load
- Digital Voltmeters
- Oscilloscope and Probes

Note: In the following sections, software-related items are identified by bolding . Text in bold refers to items directly from  the  EV  kit  software.  Text  in bold  and  underlined refers to items from the Windows operating system.

## Procedure

The MAX20860A EV kit may be available in different smart power  stages  and  phase  configurations.  Verify  that  the correct EV kit is used for each testing by referring to Table

## 1 .

For 2-phase operation:

1. Visit  the  Analog  Devices  website  to  download  and install  the  latest  version  of  the Unified  Power  GUI software .
2. Verify that the correct EV kit with intended the phase count preset is used.
3. Connect  the  USB  cable  from  the  PC  to  the  Unified Power Dongle (UPD) interface adapter.
4. Connect the adapter ribbon cable from the UPD to the matching header J5 on the EV kit for  PMBus communication. Ensure that J5-Pin 1 is adjacent to the red marking on the ribbon cable. If applicable, connect the SATA cable from the UPD to the J3 header socket for AVSBus communication.
5. Connect a powered-off 5V to 16V input supply to TP1 (positive terminal) and TP2 (negative terminal). Optionally, connect supply sense leads  to  TP20 (positive  sense)  and  TP14  (negative  sense)  for  best accuracy.  If  external  bias  is  preferred,  connect  a powered-off 3.3V power supply to TP3  (positive terminal) and TP4 (negative terminal) with jumper J2 installed.
6. Connect the load to the output by using edge connector J1 (positive on top and negative on bottom) or by the screw terminals J11/J16 (positive terminal) and J12/J17 (negative terminal).

7. Connect the V OUT  scope probe/voltmeter to J15 or J10 to measure the output voltage.
8. Turn on the input power supply and, if applicable, the 3.3V power supply for external biasing.
9. Start  the  GUI  software .  The Dashboard window should appear as shown in Figure 3.
11.  Observe that V OUT  = 1V. Then, adjust load current to the desired testing level.
12.  For efficiency measurements, J8 pin headers are used to  measure  V IN ,  and  J9  pin  headers  are  used  to measure V OUT .
10.  Position the SW1 toggle switch to enable the IC.

## Table 1. EV Kit Variants and Preset Configurations

| PART # | PCB SILKSCREEN LABEL | PHASE CONFIGURATIONS | EXTERNAL POWER STAGES |
| - | - | - | - |
| MAX20860CL2EVKIT# | MAX20860A_CL_EVKIT_X | 2-ph, 2 x 30A | Not installed |

## MAX20860A EV Kit Board Photos

Figure 1. MAX20860A EV Kit Board Photo -Top

<!-- image -->

Figure 2. MAX20860A EV Kit Board Photo -Bottom

<!-- image -->

## Table 2. Jumper Connection Guide

| JUMPER | DEFAULT CONNECTION | FEATURE |
| - | - | - |
| J7 | Not installed | Install for optional PMBUS pull-up voltage selection. |
| J2 | Not installed | Install for external 3.3V input. |

Default options are bold.

Figure 3. Analog Devices Unified Power GUI Software Dashboard Window

<!-- image -->

## Detailed Description of Software

The Unified Power GUI software presents system-level information on the Dashboard tab.  This  view  collects  basic information for all compatible PMBus devices found on the bus. This tab presents an overview of the system telemetry data and rolling plots of output voltage, input voltage, output current, and temperature data.

For detailed information on a particular device, click on the tab with that device's target address. This opens a view to a set of device-specific pages, as shown in Figure 4 .  Typical available pages include, but are not limited to Command Monitor , Command Configure , Command Faults , and Command Store .

The Command Monitor page shows detailed telemetry data from the device along with full contents of READ\_register and STATUS\_register commands. Click Read Once or Auto Read button to refresh register values once or periodically, respectively.

The Command Configure page allows the user to configure commonly used PMBus command registers, which includes both standard and Analog Devices-specific PMBus commands.

The Command Faults page allows the user to clear both fault and warning flags. Clicking the CLEAR\_FAULTS button causes the PMBus controller to send the CLEAR\_FAULTS PMBus command to the device.

The Command Store page  allows  the  user  to  enable/disable  the  Write  Protection  function  and  save/load  specific configuration. Configuration settings for an individual device can be saved to or restored from an external hex file. When saving and loading configuration settings, make sure the device is disabled.

The AVSBus Setting page, as shown in Figure 5 , allows the user to configure AVSBus control and commands, and to read back relevant AVSBus telemetry data. Additionally, the page embeds a consecutive read/write feature through which a  user  can  add  read/write  commands  and  indicate  iteration  in  the  loop  window  to  execute  consecutive  read/write commands.

Note: The MAX20860 A EV kit is also compatible with the MAXPOWERTOOL002.

Figure 4. Detailed View for One Device; Command Monitor Page

<!-- image -->

Figure 5. Detailed View for One Device; AVSBus Settings Page

<!-- image -->

## Detailed Description of Hardware

The MAX20860A EV kit should be used with the following documents:

- MAX20860A Data Sheet
- MAX20860A PMBus Command Set User Guide
- MAX20860A EV Kit Data Sheet (This Document)

For the latest versions of these documents, refer to the MAX20860A product page .

## Output Enable (OE)

The OE is used to enable/disable the IC switching and output voltage. On the EV kit, the OE signal is controlled by SW1 and can be bypassed digitally through the PMBUS register.

## Output-Voltage Selection

The MAX20860A EV kit with 2-phase preset configurations is set up to initially boot to an output voltage of 1V by default. For different output voltage selections, it can be accomplished by placing a voltage divider in the feedback path as shown in the following equation or by changing the reference voltage (V REF ). The device has adjustable bootup reference voltage that can be configured based on different predefined scenarios. For more information, refer to the Predefined Scenarios table ( Table 5) in the MAX20860A IC data sheet.

<!-- formula-not-decoded -->

where:

VOUT = Output voltage

VREF = Reference voltage (adjustable by pinstrap resistor or PMBus)

RFB1 = Top divider resistor

RFB2 = Bottom divider resistor

## Soft-Start

When VDDH and EN are above their rising thresholds, soft-start begins and switching is enabled. The soft-start ramp time is determined by the soft startup slew rate setting which can be set by resistor pin-strap programming or digitally through the PMBus. For more information, refer to the MAX20860A PMBus Command Set User Guide as well as the Predefined  Scenarios table  ( Table  5) and  the Startup  and  Shutdown section  in  the  MAX20860A  IC  data  sheet . Additionally, the device can support smooth startup with the output prebiased.

## Switching Frequency

The switching frequency of the regulator is a programmable parameter that can be set based on the R\_PGM1 resistor values. For an EV kit with 2-phase preset configurations, the switching frequency is set to 500kHz by default. For more information, refer to the Predefined Scenarios table ( Table 5 ) in the MAX20860A IC data sheet.

## Pin-Strap Programmability

The MAX20860A offers the flexibility of various control settings configurations using PGMx resistors to meet different application requirements. To change different resistor programming settings, R\_PGM0 and R\_PGM1 (R21 and R22, respectively) can be modified on the EV kit according to the MAX20860A IC data sheet. For more information, refer to the PGM0 PMBus Address Selection, PGM1 POCP and Scenario Selection, and Predefined Scenarios tables ( Tables 3 -5 ) in the MAX20860A IC data sheet.

## Status Monitoring

When the part is actively regulating and the output voltage has reached its target level, PGOOD pin will be pulled high. In all other conditions, including enabled but in a fault state, the PGOOD pin will be pulled low to indicate device fault. For more information, refer to the MAX20860A IC data sheet.

## Input-Voltage Monitoring

The input supply can be monitored on dedicated test points: TP20 for VDDH and TP14 for GND on the EV kit

## Switching-Voltage Monitoring

The switching waveform for the first  and fourth  phase,  if  applicable,  can  be  monitored  on  LX1  and  LX4  test  points, respectively. Due to space constraints, the second and third phase do not have associated test points, but they can be monitored by probing their respective inductor pads on the PCB.

## Output-Voltage Monitoring

Test point headers J10 and J15 can be used to monitor the output voltage waveform. For high-frequency output voltage ripple measurement, it is recommended to probe the output signal near the IC's output sensing point.

Note: These test points should not be used for loading.

## Efficiency Testing

For efficiency measurement, the J8 (VIN\_SNS) and J9 (VOUT\_EFF\_SNS) header test points are provided to measure VIN  and V OUT , respectively.

## Bode Plot

A 10Ω resistor is preinstalled between the V OUT  sense point and SNSP pin to measure the Bode stability plot. TP19 and TP21 test points are provided on the board to probe across the 10Ω resistor for small signal injection and perform small signal Bode measurement for V OUT .

## Ordering Information

| PART | TYPE | PHASE CONFIGURATION |
| - | - | - |
| MAX20860CL2EVKIT# | EV kit | 2-phase, 2 x 30A |

#Denotes RoHS-compliant.

## MAX20860A EV Kit Bill of Materials

| ITEM | REF DES | DNI/D NP | QTY | MFG PART # | MANUFACTURER | VALUE | DESCRIPTION |
| - | - | - | - | - | - | - | - |
| 1 | ALRTB, SCL, SDA, TP5-TP9, TP11, TP17- TP19, TP21 | - | 13 | 5012 | KEYSTONE | N/A | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; WHITE; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN; NOT FOR COLD TEST |
| 2 | C1, C118 | - | 2 | GRM155R71E 104ME14 | MURATA | 0.1UF | CAP; SMT (0402); 0.1UF; 20%; 25V; X7R; CERAMIC |
| 3 | C8, C82 | - | 2 | 6TPF330M9L | PANASONIC | 330UF | CAP; SMT (7343); 330UF; 20%; 6.3V; TANTALUM |
| 4 | C14, C15, C41, C46, C51, C56, C61, C66, C71, | - | 11 | TPSD107K02 0R0085 | AVX | 100UF | CAP; SMT (7343); 100UF; 10%; 20V; TANTALUM |
| 5 | C16 | - | 1 | GRM21BZ70J 226ME44;GM C21X7R226M 6R3NT | MURATA; CAL-CHIP ELECTRONIC INC. | 22UF | CAP; SMT (0805); 22UF; 20%; 6.3V; X7R; CERAMIC; NOTE: PURCHASE DIRECT FROM THE MANUFACTURER |
| 6 | C17 | - | 1 | C0402C102K5 GAC | KEMET | 1000P F | CAP; SMT (0402); 1000PF; 10%; 50V; C0G; CERAMIC |
| 7 | C18, C19, C116, C117 | - | 4 | GRM155R71H 332KA01 | MURATA | 3300P F | CAP; SMT (0402); 3300PF; 10%; 50V; X7R; CERAMIC |
| 8 | C20, C21 | - | 2 | CL05B224KP 5NNN | SAMSUNG ELECTRONICS | 0.22UF | CAP; SMT (0402); 0.22UF; 10%; 10V; X7R; CERAMIC |
| 9 | C22, C23 | - | 2 | TMK107B710 5KA;06033C1 05KAT2A;C16 08X7R1E105 K080AE;CL10 B105KA8NNN | TAIYO YUDEN; AVX; TDK; SAMSUNG ELECTRO- MECHANICS | 1UF | CAP; SMT (0603); 1UF; 10%; 25V; X7R; CERAMIC |
| 10 | C24-C33 | - | 10 | CL31X226KA HN3N;GRM31 CC81E226KE 11 | SAMSUNG; MURATA | 22UF | CAP; SMT (1206); 22UF; 10%; 25V; X6S; CERAMIC |
| 11 | C34, C35, C39, C52, C57, C60, C62, C67, C69, C72, C73, | - | 14 | GRM31CD80J 107ME39 | MURATA | 100UF | CAP; SMT (1206); 100UF; 20%; 6.3V; X6T; CERAMIC |

| ITEM | REF DES | DNI/D NP | QTY | MFG PART # | MANUFACTURER | VALUE | DESCRIPTION |
| - | - | - | - | - | - | - | - |
|  | C77, C79, C80 |  |  |  |  |  |  |
| 12 | C36 | - | 1 | GRM155R71E 104KE14;C10 05X7R1E104 K050BB;TMK 105B7104KV H;CGJ2B3X7 R1E104K050 BB | MURATA; TDK; TAIYO YUDEN; TDK | 0.1UF | CAP; SMT (0402); 0.1UF; 10%; 25V; X7R; CERAMIC |
| 13 | C64 | - | 1 | GRM31CR60J 107KE39 | MURATA | 100UF | CAP; SMT (1206); 100UF; 10%; 6.3V; X5R; CERAMIC |
| 14 | C85, C86 | - | 2 | CL05B105KQ 5NQNC;GRM 155R70J105K A12 | SAMSUNG ELECTRONICS; MURATA | 1UF | CAP; SMT (0402); 1UF; 10%; 6.3V; X7R; CERAMIC |
| 15 | C87 | - | 1 | GRM188Z71C 225KE43;EMK 107BB7225KA | MURATA; TAIYO YUDEN | 2.2UF | CAP; SMT (0603); 2.2UF; 10%; 16V; X7R; CERAMIC |
| 16 | C88, C89 | - | 2 | C1005X6S0G 475M050 | TDK | 4.7UF | CAP; SMT (0402); 4.7UF; 20%; 4V; X6S; CERAMIC |
| 17 | C90, C110 | - | 2 | C0402H101J5 GAC | KEMET | 100PF | CAP; SMT (0402); 100PF; 5%; 50V; C0G; CERAMIC |
| 18 | D1-D3 | - | 3 | MBRS540T3G | ON SEMICONDUCTOR | MBRS5 40T3 | DIODE; SCH; SURFACE MOUNT SCHOTTKY POWER RECTIFIER; SMC; PIV=40V; IF=5A |
| 19 | DS1 | - | 1 | LGL29K- G2J1-24-Z | OSRAM | LGL29 K- G2J1- 24-Z | DIODE; LED; SMARTLED; GREEN; SMT; PIV=1.7V; IF=0.02A |
| 20 | J2, J8- J10 | - | 4 | PCC02SAAN | SULLINS | PCC02 SAAN | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT THROUGH; 2PINS; -65 DEGC TO +125 DEGC |
| 21 | J3 | - | 1 | 6.78E+08 | MOLEX | 6.78E+ 08 | CONNECTOR; MALE; HIGH SPEED CONNECTOR 1.27MM PITCH VERTICAL SMT SOLDER TAIL; STRAIGHT; 7PINS |
| 22 | J5 | - | 1 | TSW-108-07- T-D | SAMTEC | TSW- 108-07- T-D | CONNECTOR; MALE; THROUGH HOLE; TSW SERIES; 0.0125INCH SQUARE POST HEADER; STRAIGHT; 16PINS |
| 23 | J7 | - | 1 | PCC03SAAN | SULLINS | PCC03 SAAN | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT THROUGH; 3PINS; -65 DEGC TO +125 DEGC |
| 24 | J11, J12, J16, J17 | - | 4 | 7808 | KEYSTONE | 7808 | TERMINAL; BODY LENGTH=0.67IN; BODY WIDTH=0.47IN; HEIGHT=0.45IN; SCRW; BRASS |
| 25 | J13, J14 | - | 2 | UPS-08-01- 01-L-RA | SAMTEC | UPS- 08-01- 01-L- RA | CONNECTOR; FEMALE; THROUGH HOLE; DUAL LEAF POWER HEADER; RIGHT ANGLE; 8PINS |
| 26 | J15 | - | 1 | 131-3701-266 | JOHNSON COMPONENTS | 131- 3701- 266 | CONNECTOR; MALE; THROUGH HOLE; SMB JACK VERTICAL PCB MOUNT; STRAIGHT; 5PINS |

| ITEM | REF DES | DNI/D NP | QTY | MFG PART # | MANUFACTURER | VALUE | DESCRIPTION |
| - | - | - | - | - | - | - | - |
| 27 | L1 | - | 1 | CL1208-2- 100TR-R | EATON POWERING BUSINESS WORLDWIDE | CL120 8-2- 100TR- R | EVKIT PART - INDUCTOR; SMT; N/A; CL1208-2-100TR-R; 20%; 56A; CUSTOM PART; 4 PIN INDUCTOR WITH 8 ELECTRICAL PADS |
| 28 | LX1 | - | 1 | USE FOR COLD TEST: 5015 | KEYSTONE | N/A | TEST POINT; SMT; PIN LENGTH=0.135IN; PIN WIDTH=0.07IN; PIN HEIGHT=0.06IN; SILVER; PHOSPHOR BRONZE WITH SILVER PLATE CONTACT; USE FOR COLD TEST |
| 29 | Q1 | - | 1 | BSS138 | ON SEMICONDUCTOR | BSS13 8 | TRAN; LOGIC LEVEL ENHANCEMENT MODE FIELD EFFECT TRANSISTOR; NCH; SOT-23; PD-(0.36W); I-(0.22A); V-(50V); -55 DEGC TO +150 DEGC |
| 30 | R1, R2 | - | 2 | RN73C1E1K0 B | TE CONNECTIVITY | 1K | RES; SMT (0402); 1K; 0.10%; +/- 10PPM/DEGC; 0.0630W |
| 31 | R3 | - | 1 | 9C04021A10R 0FL | YAGEO | 10 | RES; SMT (0402); 10; 1%; +/- 100PPM/DEGC; 0.0630W |
| 32 | R15, R43, R45, R46 | - | 4 | ERJ- 2RKF1002 | PANASONIC | 10K | RES; SMT (0402); 10K; 1%; +/- 100PPM/DEGC; 0.1000W; NOTE: THESE PARTS HAVE 20 WEEKS LEAD TIME; MANUFACTURING DELAYS HAVE BEEN REPORTED ON THIS PRODUCT |
| 33 | R16 | - | 1 | ERJ- 2RKF2002 | PANASONIC | 20K | RES; SMT (0402); 20K; 1%; +/- 100PPM/DEGC; 0.1000W |
| 34 | R17 | - | 1 | ERJ-P08J101 | PANASONIC | 100 | RES; SMT (1206); 100; 5%; +/- 200PPM/DEGC; 0.6600W |
| 35 | R18 | - | 1 | ERJ- 3EKF2100 | PANASONIC | 210 | RES; SMT (0603); 210; 1%; +/- 100PPM/DEGK; 0.1000W |
| 36 | R19, R20 | - | 2 | CRCW04022 R20FK | VISHAY DALE | 2.2 | RES; SMT (0402); 2.2; 1%; +/- 100PPM/DEGC; 0.0630W |
| 37 | R21 | - | 1 | CRCW040295 R3FK | VISHAY DALE | 95.3 | RES; SMT (0402); 95.3; 1%; +/- 100PPM/DEGC; 0.0630W |
| 38 | R22 | - | 1 | RCC- 0402PW2000 F | INTERNATIONAL MANUFACTURING SERVICE | 200 | RES; SMT (0402); 200; 1%; +/- 100PPM/DEGC; 0.0630W |
| 39 | R23*, R24*, R25, R26 | - | 4 | RC0402JR- 070RL; CR0402-16W- 000RJT | YAGEO PHYCOMP; VENKEL LTD. | 0 | RES; SMT (0402); 0; 5%; JUMPER; 0.0630W |
| 40 | R27, R32-R34, R44, R47 | - | 6 | ERJ- 2GE0R00 | PANASONIC | 0 | RES; SMT (0402); 0; JUMPER; JUMPER; 0.1000W |
| 41 | R41 | - | 1 | TNPW040249 R9BE;RG100 5P-49R9-B- T;ERA- 2AEB49R9 | VISHAY; SUSUMU CO LTD.; PANASONIC | 49.9 | RES; SMT (0402); 49.9; 0.10%; +/-25PPM/DEGC; 0.0630W |
| 42 | SPACER 1- SPACER | - | 4 | 9032 | KEYSTONE | 9032 | MACHINE FABRICATED; ROUND-THRU HOLE SPACER; NO THREAD; M3.5; 5/8IN; NYLON |
| 43 | 4 SU1 | - | 1 | 2SN-BK-G | SAMTEC | 2SN- BK-G | TEST POINT; JUMPER; STR; TOTAL LENGTH=0.175IN; BLACK; |

| ITEM | REF DES | DNI/D NP | QTY | MFG PART # | MANUFACTURER | VALUE | DESCRIPTION |
| - | - | - | - | - | - | - | - |
|  |  |  |  |  |  |  | INSULATION=PBT;PHOSPHOR BRONZE CONTACT=GOLD PLATED |
| 44 | SW1 | - 1 |  | GT21MCBE | C&K COMPONENTS | GT21M CBE | SWITCH; DPDT; THROUGH HOLE; 20V; 0.4VA; GT SERIES; SEALED ULTRAMINIATURE TOGGLE SWITCH; RCOIL= 0.05 OHM; RINSULATION=10G OHM; C&K COMPONENTS |
| 45 | TP1-TP4 | - | 4 | 6095 | KEYSTONE | 6095 | CONNECTOR; FEMALE; PANELMOUNT; NON- INSULATED RECESSED HEAD BANANA JACK; STRAIGHT THROUGH; 1PIN |
| 46 | TP10, TP13- TP16 | - | 5 | 5011 | KEYSTONE | N/A | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; BLACK; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; RECOMMENDED FOR BOARD THICKNESS=0.062IN; NOT FOR COLD TEST |
| 47 | TP12, TP20, TP22 | - | 3 | 5010 | KEYSTONE | N/A | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; RED; PHOSPHOR BRONZE WIRE SIL; NOT FOR COLD TEST |
| 48 | U1 | - | 1 | MAX20860AA FX+ | ANALOG DEVICES | MAX20 860AA FX+ | EVKIT PART - IC; DUAL-PHASE SCALABLE INTEGRATED STEP-DOWN REGULATOR WITH PMBUS AND AVSBUS; PACKAGE OUTLINE DRAWING: 21-100686; LAND PATTERN: 90- 100243; PACKAGE CODE: L364A10F+1 |
| 49 | PCB | - | 1 | MAX20860AC L | ANALOG DEVICES | PCB | PCB:MAX20860ACL |
| 50 | C2, C9* | DNP | 2 | C0402C220K5 RAC7867 | KEMET | 22PF | CAP; SMT (0402); 22PF; 10%; 50V; X7R; CERAMIC |
| 51 | C3, C10, C91, C98 | DNP | 4 | GRM155R71E 104ME14 | MURATA | 0.1UF | CAP; SMT (0402); 0.1UF; 20%; 25V; X7R; CERAMIC |
| 52 | C4, C11* | DNP | 2 | C0402C102K5 GAC | KEMET | 1000P F | CAP; SMT (0402); 1000PF; 10%; 50V; C0G; CERAMIC |
| 53 | C5, C12 | DNP | 2 | CL05B105KQ 5NQNC;GRM 155R70J105K A12 | SAMSUNG ELECTRONICS; MURATA | 1UF | CAP; SMT (0402); 1UF; 10%; 6.3V; X7R; CERAMIC |
| 54 | C6, C13 | DNP | 2 | CL05B224KP 5NNN | SAMSUNG ELECTRONICS | 0.22UF | CAP; SMT (0402); 0.22UF; 10%; 10V; X7R; CERAMIC |
| 55 | C7, C37, C38, C40, C42-C45, C47-C50, C53-C55, C58, C59, C63, C65, C68, C70, | DNP | 24 | GRM31CD80J 107ME39 | MURATA | 100UF | CAP; SMT (1206); 100UF; 20%; 6.3V; X6T; CERAMIC |

| ITEM | REF DES | DNI/D NP | QTY | MFG PART # | MANUFACTURER | VALUE | DESCRIPTION |
| - | - | - | - | - | - | - | - |
| 56 | C74, C75, C78 C83, C84 | DNP 2 | 6TPF330M9L | PANASONIC | 330UF |  | CAP; SMT (7343); 330UF; 20%; 6.3V; TANTALUM |
| 57 | C92, C99 | DNP | 2 | TMK107B710 5KA;06033C1 05KAT2A;C16 08X7R1E105 K080AE;CL10 B105KA8NNN | TAIYO YUDEN; AVX; TDK; SAMSUNG ELECTRO- MECHANICS | 1UF | CAP; SMT (0603); 1UF; 10%; 25V; X7R; CERAMIC |
| 58 | C93-C97, C100- C104 | DNP | 10 | CL31X226KA HN3N;GRM31 CC81E226KE 11 | SAMSUNG; MURATA | 22UF | CAP; SMT (1206); 22UF; 10%; 25V; X6S; CERAMIC |
| 59 | C105, C106 | DNP | 2 | C1005X6S0G 475M050 | TDK | 4.7UF | CAP; SMT (0402); 4.7UF; 20%; 4V; X6S; CERAMIC |
| 60 | C107, C108 | DNP | 2 | C0402C472J5 RAC;0402B47 2J500C;GRM 155R71H472J A01 | KEMET; WALSIN TECHNOLOGY CORPORATION; MURATA | 4700P F | CAP; SMT (0402); 4700PF; 5%; 50V; X7R; CERAMIC |
| 61 | C109, C112 | DNP | 2 | C0402C101K5 GAC; C1005C0G1H 101K050BA | KEMET; TDK | 100PF | CAP; SMT (0402); 100PF; 10%; 50V; C0G; CERAMIC |
| 62 | C111 | DNP | 1 | C0402C473J8 RAC | KEMET | 0.047U F | CAP; SMT (0402); 0.047UF; 5%; 10V; X7R; CERAMIC |
| 63 | C113- C115 | DNP | 3 | 04023A4R7B AT2A | AVX | 4.7PF | CAP; SMT (0402); 4.7PF; 25V; C0G; CERAMIC |
| 64 | LX4 | DNP | 1 | USE FOR COLD TEST: 5015 | KEYSTONE | N/A | TEST POINT; SMT; PIN LENGTH=0.135IN; PIN WIDTH=0.07IN; PIN HEIGHT=0.06IN; SILVER; PHOSPHOR BRONZE WITH SILVER PLATE CONTACT; USE FOR COLD TEST |
| 65 | R4, R9* | DNP | 2 | CRCW04024 R70FK | VISHAY DALE | 4.7 | RES; SMT (0402); 4.7; 1%; +/- 100PPM/DEGC; 0.0630W |
| 66 | R5-R7, R10*-R12 | DNP | 6 | RC0402JR- 070RL; CR0402-16W- 000RJT | YAGEO PHYCOMP; VENKEL LTD. | 0 | RES; SMT (0402); 0; 5%; JUMPER; 0.0630W |
| 67 | R8, R13 | DNP | 2 | 9C04021A10R 0FL | YAGEO | 10 | RES; SMT (0402); 10; 1%; +/- 100PPM/DEGC; 0.0630W |
| 68 | R14 | DNP | 1 | ERJ-P08J101 | PANASONIC | 100 | RES; SMT (1206); 100; 5%; +/- 200PPM/DEGC; 0.6600W |
| 69 | R28, R29 | DNP | 2 | CRCW040249 9RFK | VISHAY DALE | 499 | RES; SMT (0402); 499; 1%; +/- 100PPM/DEGC; 0.0630W |
| 70 | R30, R31, R42 | DNP | 3 | ERJ- 2GE0R00 | PANASONIC | 0 | RES; SMT (0402); 0; JUMPER; JUMPER; 0.1000W |
| 71 | R35-R40 | DNP | 6 | TNPW040249 R9BE;RG100 5P-49R9-B- T;ERA- 2AEB49R9 | VISHAY; SUSUMU CO LTD.; PANASONIC | 49.9 | RES; SMT (0402); 49.9; 0.10%; +/-25PPM/DEGC; 0.0630W |
| 72 | U2, U3 | DNP | 2 | MAX20766 | ANALOG DEVICES | MAX20 766 | EVKIT PART-IC; HPQFN16; MAX20766; PACKAGE OUTLINE: 21-0986 |

## MAX20860A EV Kit Schematics

<!-- image -->

## MAX20860A EV Kit Schematics (continued)

<!-- image -->

## MAX20860A EV Kit Schematics (continued)

<!-- image -->

## MAX20860A EV Kit Schematics (continued)

<!-- image -->

## MAX20860A EV Kit Schematics (continued)

<!-- image -->

## MAX20860A EV Kit PCB Layouts

<!-- image -->

MAX20860A EV Kit Component Placement Guide -Top Silkscreen

<!-- image -->

MAX20860A EV Kit PCB Layout -Layer 2

MAX20860A EV Kit PCB Layout -Top

<!-- image -->

MAX20860A EV Kit PCB Layout -Layer 3

<!-- image -->

<!-- image -->

MAX20860A EV Kit PCB Layout -Layer 4

<!-- image -->

MAX20860A EV Kit PCB Layout -Layer 6

MAX20860A EV Kit PCB Layout -Layer 5

<!-- image -->

MAX20860A EV Kit PCB Layout -Layer 7

<!-- image -->

MAX20860A EV Kit PCB Layout -Layer 8

<!-- image -->

MAX20860A  EV  Kit  Component  Placement  Guide -Bottom Silkscreen

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 3/25 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.