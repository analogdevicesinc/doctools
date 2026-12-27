<!-- lastmod 2025-03-04 -->
<!-- image -->

## General Description

The  MAX2081600D  evaluation  kit  (EV  kit)  is  a  fully assembled and tested surface-mount daughter board that contains  all  the  components  necessary  to  evaluate  the MAX20816 when plugged into a compatible main board.

The  MAX20816  is  a  PMBus ™ -compatible,  multiphase voltage regulator controller for low-voltage high-current AI applications. This dual-loop controller supports 16 phases in  total,  with  independent  pulse-width  modulated  (PWM) control signals and current-sense signals. Phase configuration  for  each  output  rail  is  set  using  PMBus  to match  the  configuration  of  the  main  board.  The  IC  is packaged in a 56-pin, 7mm x 7mm TQFN.

Windows ®  based graphical-user interface (GUI) software is available for use with the EV kit and can be downloaded from  the Evaluation  Hardware  &amp;  Software page  on  the Analog Devices website under the Evaluation &amp; Development Platforms section. Windows 10 or a newer Windows operating system is required to use the EV kit software.

## MAX2081600D EV Kit Files

| FILE | DESCRIPTION |
| - | - |
| UPD_GUI_x.x.x.zip | Graphical user interface (GUI) |

program

PMBus is a trademark of SMIF, Inc.

Windows is a registered trademark of Microsoft, Inc.

Ordering Information appears at end of data sheet.

## MAX2081600D Evaluation Kit

Evaluates:MAX20816

## Features and Benefits

- High Power Density and Efficiency
- Smart Power-Stage Support
- Integrated Output Current Monitor
- 16-ph N+M Dual-Loop Multiphase Architecture
- High-Speed Digital Interface
- PWMVID and AVSBus Support
- Telemetry Through PMBus
- Digitally Programmable Configuration
- Input Voltage, Current, and Power Monitoring
- Power-Stage Temperature Monitoring and Reporting
- Fault, Command, and Data Logging (Black Box Feature)
- Digital GPIO (OCP, OTW, VR Settled Indicators)
- Advanced Power Management
- Orthogonal Current Rebalance for Phase-Current Balance During Transients
- Programmable Phase Firing Order
- Protection Features
- Input and Bias Supply Undervoltage Protection
- Overcurrent Protection
- Password Protection
- Proven PCB Layout
- Fully Assembled and Tested

## MAX2081600D EV Kit Photos

Figure 1. MAX2081600D EV Kit Board Top

<!-- image -->

Figure 2. MAX2081600D EV Kit Board Bottom

<!-- image -->

## Quick Start

## Required Equipment

- MAX2081600DEVKIT#
- One main board and its power supplies
- MAXUPDGEN1EVKIT#  dongle  to  PMBus  interface (order separately)
- Unified Power GUI (GUI software)

## Procedure

The MAX2081600D EV kit is fully assembled and tested. Use the following steps to install the EV kit software, make required hardware connections, and start operation of the kit.  The  EV  kit  software  can  be  run  without  hardware attached. Note that after communication is established, the IC can still  be  configured  correctly  for  desired  operation mode.  Make  sure  the  PC  is  connected  to  the  internet throughout  the  process  so  that  the  USB  driver  can  be automatically installed.

Caution:  Do  not  turn  on  the  power  supply  until  all connections are completed.

1.  Contact an Analog Devices account representative to request access to download the latest version of the Unified  Power  GUI  software.  Save  the  software  to  a temporary folder and unpack the zip file.
2.  Install the GUI software on the computer by running the UnifiedPowerGUISetupX.X.X.exe program inside the temporary  folder.  This  copies  the  program  files  and creates  an  icon  in  the  Windows Start menu.  The software requires the .NET Framework 4.5 or later. If connected  to the internet,  Windows  automatically updates the .NET Framework as needed.
3.  Connect the USB cable from the PC to the MAXUPDGEN1EVKIT# dongle. Connect the adapter ribbon cable to the main board.
4. Generate  bias  supply  for  the  controller,  other  logic circuits, and power stages.
5.  Check main board user guide to setup and turn on main board.
6. Start  the  GUI  software,  selecting  Start|All  programs| AnalogDevices|Unified\_Power\_GUI Evaluation Kit Tool.

## Detailed Description of Hardware

The MAX2081600D EV kit is a fully assembled and tested daughter  board.  When  plugged  into  a  compatible  main board, it can be used to evaluate the performance of the MAX20816 and up to 16-phase multiphase power solution for low-voltage, high-current AI applications. Higher current main boards can have up to 32-phases with two parallel power-stages per phase, or up to 48-phases with three parallel power-stages per phase.

The combined solution provides high output current with high  efficiency,  fast  load-transient  response,  low  ripple, and low noise. The EV kit provides PMBus for telemetry to demonstrate  the  full  functionality  of  the  MAX20816  and smart power stage.

Unused phases can be disabled by PMBus configuration, allowing a single electrical design to be used for multiple applications with different output currents. A common PCB layout can be used with phases left unpopulated for lower output currents.

## MAX2081600D EV Kit Package

The  MAX2081600D  EV  kit  should  be  used  with  the following documents:

- MAX20816 Data Sheet
- MAX2081600DEVKIT# Data Sheet (this document)
- MAXUPDGEN1EVKIT# Software User's Guide

These  documents,  or  links  to  them,  are  included  in  the MAX2081600D  EV  Kit  Package.  The  latest  versions  of these  documents  can  also  be  found  by  going  to  the Product Evaluation Boards and Kits page on the Analog Devices website and entering 'MAX2081600DEVKIT#' as the part number:

This package contains useful documentation and links that serve  as  a  guide  for  evaluation  and  development.  The package includes examples and drivers to start communication through the PMBus interface. For further information, refer to the MAXUPDGEN1EVKIT# Software User's Guide.

## MAX20816 Controller

The  MAX20816  controller  implements an orthogonal current-rebalancing feature to provide active and dynamic current  sharing  between  different  phase  currents.  This feature maintains current balance during load transients, even  at  load  frequencies  close  to  the  VR  switching frequency and its harmonics. The MAX20816 integrates all of  the  control-loop  components  that  were  previously externally  mounted.  The  following  regulator  parameters are digitally selected:

- Switching frequency (300kHz to 1.3MHz)
- Loadline (0.105mΩ to 1.510mΩ); refer to MAX20816 data sheet for details on range and steps
- System OCL (1314A max using 5μA/A pow er stages); refer to MAX20816 data sheet for details
- Modulator ramp rate (0.4V/μs to 1.9V/μs, 0.1V/μs LSB)
- AMS ramp rate (0.125V/μs to 4.25V/μs)
- Current-loop zero (8.4kHz to 45.5kHz)
- Voltage-loop zero (9.6kHz to  159.2kHz,  no-droop configuration only)
- RP (6 5Ω to 7641Ω)

## Detailed Description of Software

The  MAX20816  supports  the  standard  PMBus  protocol and  high-speed  PWMVID  and  AVSBus  protocols.  The Unified Power GUI software is designed to work with the MAX20816.  The  software  GUI  presents  system-level information on the Dashboard tab (see Figure 3 ). This view collects  basic  information  for  all  ADI  PMBus  devices detected on the bus. This tab configures a switch button to enable live PMBus telemetry in rolling plots, a status fault LED,  and  a  clear  fault  button.  For  detailed  information about a particular device, click the subtab for that device's target address. This opens a view with a set of further subtabs specific to that  device.  The  available sub-tabs vary depending on the GUI version and the connected device's capability, but typically include Command Monitor, Command Configure, Command Faults, and Settings.

## Dashboard

When VR is regulating, toggle Poll  [Y/N] to  the  right  to display  telemetry.  Rails  A  and  B  can  be  monitored independently (see Figure 4 and Figure 5 ).

Telemetry data is refreshed and updated periodically.

## Command Monitor

Commands  related  to  monitoring  are  displayed  here. These are read-only registers.

## Command Configure

Commands  related  to  basic  configuration  are  displayed here.  To  change  the  values  of  the  registers,  type  the desired values in the text box or adjust the scrollbar, given that register is writeable.

After  the  value  in  the  textbox  is  edited,  clicking Enter automatically updates that specific register value. There is no need to click Read Once to update the display.

If a register value is changed by adjusting the scrollbar or clicking '+' or ' -', the register value is updated automatically without any extra steps.

## Command Fault

Commands  related  to basic faults or warnings are displayed here.

## Settings

Commands related to miscellaneous settings are displayed here.

## Phases and Frequency Settings

## Number of Phases

Sets the number of populated phases on each rail.

Change this parameter only when the VR is not regulating (both enable pins are low).

After setting the number of populated phases for both rails, the unused phases will be crossed out.

## Frequency

Sets  the  switching  frequency  of  each  rail.  Only  the frequency of  the  highest  phase  of  that  rail  matters.  The other frequency settings are not used.

After  editing  the  switching  frequency  value  and  clicking Enter , the value is automatically updated.

## MAX2081600D EV Kit GUI

Figure 3. Unified Power GUI Dashboard

<!-- image -->

Figure 4. Unified Power GUI MAX20816 Rail A Tab

<!-- image -->

## MAX2081600D EV Kit GUI (continued)

Figure 5. Unified Power GUI MAX20816 Rail B Tab

<!-- image -->

## Table 1. Jumper Connection Guide

| JUMPER | DEFAULT CONNECTION | FEATURE |
| - | - | - |
| J1 | Unconnected | J1 (pins 1 and 2) is the probe header for CTRL_VDDIO. |
| J2 | Unconnected | J2 (pins 1 and 2) is the probe header for AIMON. J2 (pins 3 and 4) is the probe header for BIMON. |
| J3 | Pins 1 and 2 connected, pins 3 and 4 connected | With the default connection, the controller is in two-resistor mode. Default resistors select Scenario 1 with a PMBus address offset of 4. To select other scenarios at power up, remove the shunts across pins 1 and 2 and pins 3 and 4, and solder appropriate resistors on R51 and R52. For one-resistor mode, remove the shunt across pins 1 and 2. Either keep shunt across pins 3 and 4 installed and change R3 to an appropriate value, or remove the shunt across pins 3 and 4, and solder an appropriate resistor on R52. |
| J6 | Pins 1 and 3 connected, pins 4 and 6 connected | With the default connection, controller dual-function pin 17 is in Fault mode, and dual-function pin 51 is in IINSEN mode. To have pin 17 in PMBUS_A mode and pin 51 in VAUX mode, change J6 to have pins 3 and 5 connected and pins 2 and 4 connected. Also make sure the scenario settings in 0xCD_1[6] and 0xD3[6] match the jumper selection. |
| J7 | Pins 1 and 2 connected, pins 3 and 4 connected | J7 (pins 1 and 2) connects PT_BTSNS from the main board to CTRL_BTSEN. J7 (pins 3 and 4) connects PT_ATSNS from the main board to CTRL_ATSEN. |

## Ordering Information

| PART | TYPE |
| - | - |
| MAX2081600DEVKIT# | EV Kit |

#Denotes RoHS-compliant.

## MAX2081600D EV Kit Bill of Materials

| ITEM | PART | DNI/D NP | QTY | MFG PART # | MANUFACTURER | VALUE | DESCRIPTION |
| - | - | - | - | - | - | - | - |
| 1 | C1 | - | 1 | C1005X7S0J225K0 50BC; GRM155C70J225K E11 | TDK; MURATA | 2.2UF | CAP; SMT (0402); 2.2UF; 10%; 6.3V; X7S; CERAMIC |
| 2 | C3, C9 | - | 2 | C1005X7R1C104K 050BC;ATC530L10 4KT16;0402YC104 KAT2A;C0402X7R 160- 104KNE;CL05B104 KO5NNNC;GRM15 5R71C104KA88;C1 005X7R1C104K;C C0402KRX7R7BB1 04;EMK105B7104K V;CL05B104KO5;C 0402C104K4RAC7 | TDK; AMERICAN TECHNICAL CERAMICS; AVK; VENKEL LTD.; SAMSUNG ELECTRONICS; MURATA; TDK; YAGEO PHICOMP; TAIYO YUDEN; SAMSUNG ELECTRONICS; KEMET | 0.1UF | CAP; SMT (0402); 0.1UF; 10%; 16V; X7R; CERAMIC |
| 3 | C5 | - | 1 | C0402C102J5RAC | KEMET | 1000PF | CAP; SMT (0402); 1000PF; 5%; 50V; X7R; CERAMIC |
| 4 | C6 | - | 1 | GRM155R72A221 KA01 | MURATA | 220PF | CAP; SMT (0402); 220PF; 10%; 100V; X7R; CERAMIC |
| 5 | C7 | - | 1 | GRM155R61A106 ME44;GRM155R61 A106ME11;0402ZD 106MAT2A;CL05A | MURATA; MURATA; AVX; SAMSUNG | 10UF | CAP; SMT (0402); 10UF; 20%; 10V; X5R; CERAMIC |
| 6 | C8, C14- C16, C185, C332 | - | 6 | 106MP5NUNC GRM155R71E104 KE14;C1005X7R1 E104K050BB;TMK 105B7104KVH;CG J2B3X7R1E104K0 50BB | MURATA; TDK; TAIYO YUDEN; TDK | 0.1UF | CAP; SMT (0402); 0.1UF; 10%; 25V; X7R; CERAMIC |
| 7 | C10 | - | 1 | C1005X5R1E105K 050;GRM155R61E 105KA12 | TDK; MURATA | 1UF | CAP; SMT (0402); 1UF; 10%; 25V; X5R; CERAMIC |
| 8 | C255 | - | 1 | C0402C103K3RAC ;GRM155R71E103 KA01;C1005X7R1 E103K050BB | KEMET; MURATA; TDK | 0.01UF | CAP; SMT (0402); 0.01UF; 10%; 25V; X7R; CERAMIC; |
| 9 | J1 | - | 1 | TSW-102-16-T-S | SAMTEC | TSW- 102-16- T-S | CONNECTOR; MALE; THROUGH HOLE; TSW SERIES; 0.025 SQ POST HEADER; STRAIGHT; 2PINS |
| 10 | J2 | - | 1 | TSM-102-01-T-DV | SAMTEC | TSM- 102-01- T-DV | CONNECTOR; MALE; SMT; .025IN SQ POST HEADER; STRAIGHT; 4PINS |
| 11 | J3, J7 | - | 2 | TSW-102-07-L-D | SAMTEC | TSW- 102-07- L-D | CONNECTOR; MALE; THROUGH HOLE; TSW SERIES; STRAIGHT; 4PINS |

| 12 | J5 | - | 1 | TSM-103-01-T-DV | SAMTEC | TSM- 103-01- T-DV | CONNECTOR; MALE; SMT; SMT .025IN SQ POST HEADER; STRAIGHT; 6PINS |
| - | - | - | - | - | - | - | - |
| 13 | J6 | - | 1 | TSW-103-07-L-D | SAMTEC | TSW- 103-07- L-D | CONNECTOR; MALE; THROUGH HOLE; THROUGH HOLE 0.025 POST HEADER; STRAIGHT; 6PINS |
| 14 | J8 | - | 1 | 6.78E+08 | MOLEX | 6.78E+ 08 | CONNECTOR; MALE; HIGH SPEED CONNECTOR 1.27MM PITCH VERTICAL SMT SOLDER TAIL; STRAIGHT; 7PINS |
| 15 | J9, J10 | - | 2 | TSW-101-07-L-S | SAMTEC | TSW- 101-07- L-S | CONNECTOR; MALE; THROUGH HOLE; TSW SERIES; STRAIGHT; 1PIN |
| 16 | J55 | - | 1 | 91910-21131LF | AMPHENOL | 91910- 21131L F | CONNECTOR; MALE; SMT; CONAN CONNECTOR ASSEMBLY; STRAIGHT; 31PINS |
| 17 | J56 | - | 1 | 91910-21141LF | AMPHENOL | 91910- 21141L F | CONNECTOR; MALE; SMT; CONAN CONNECTOR ASSEMBLY; STRAIGHT; 41PINS ; |
| 18 | R1, R4- R7, R16- R21, R23- R30, R50, R131, R132, R167, R168, R209, | - | 26 | ERJ-2GE0R00 | PANASONIC | 0 | RES; SMT (0402); 0; JUMPER; JUMPER; 0.1000W |
| 19 | R2, R40 | - | 2 | CRCW04024K99F K | VISHAY DALE | 4.99K | RES; SMT (0402); 4.99K; 1%; +/-100PPM/DEGC; 0.0630W |
| 20 | R3 | - | 1 | ERJ-2RKF1271 | PANASONIC | 1.27K | RES; SMT (0402); 1.27K; 1%; +/-100PPM/DEGC; 0.1000W ; |
| 21 | R8-R15, R241- R248 | - | 16 | ERJ-2RKF1000 | PANASONIC | 100 | RES; SMT (0402); 100; 1%; +/- 100PPM/DEGC; 0.1000W |
| 22 | R41 | - | 1 | PNM0402E2502BS | VISHAY DALE | 25K | RES; SMT (0402); 25K; 0.10%; +/-25PPM/DEGK; 0.0500W |
| 23 | R69 | - | 1 | CRCW04024K75F K | VISHAY DALE | 4.75K | RES; SMT (0402); 4.75K; 1%; +/-100PPM/DEGC; 0.0630W |
| 24 | R134 | - | 1 | CRCW040219K6F K | VISHAY DALE | 19.6K | RES; SMT (0402); 19.6K; 1%; +/-100PPM/DEGC; 0.0630W |
| 25 | R136, R152 | - | 2 | ERJ-2RKF10R0 | PANASONIC | 10 | RES; SMT (0402); 10; 1%; +/- 100PPM/DEGC; 0.1000W |
| 26 | R137 | - | 1 | RC0402FR- 071KL;MCR01MZP F1001 | YAGEO; ROHM SEMICONDUCTO R | 1K | RES; SMT (0402); 1K; 1%; +/- 100PPM/DEGC; 0.0630W |
| 27 | R150 | - | 1 | CRCW04021R00F K | VISHAY DALE | 1 | RES; SMT (0402); 1; 1%; +/- 100PPM/DEGC; 0.0630W |
| 28 | R151 | - | 1 | CRCW0402332RF K | VISHAY DALE | 332 | RES; SMT (0402); 332; 1%; +/- 100PPM/DEGC; 0.0630W |

| 29 | SU, SU1, SU3-SU6 | - | 6 | S1100-B;SX1100- B;STC02SYAN | KYCON; KYCON; SULLINS ELECTRONICS CORP. | SX110 0-B | TEST POINT; JUMPER; STR; TOTAL LENGTH=0.24IN; BLACK; INSULATION=PBT;PHOSPHOR BRONZE CONTACT=GOLD PLATED |
| - | - | - | - | - | - | - | - |
| 30 | U1 | - | 1 | MAX20816AATN+ | ANALOG DEVICES | MAX20 816AA TN+ | EVKIT PART; IC; DUAL- OUTPUT MULTIPHASE HIGH- CURRENT PWMVID AND AVSBUS CONTROLLER; PACKAGE OUTLINE DRAWING 21-0144; LAND PATTERN DRAWING: 90-0042; PACKAGE CODE: T5677+2 |
| 31 | U11 | - | 1 | MAX40010TAUT+ | ANALOG DEVICES | MAX40 010TA UT+ | IC; AMP; 76V PRECISION; HIGH-VOLTAGE; CURRENT- SENSE AMPLIFIER; GAIN=20V/V; SOT23-6 |
| 32 | PCB | - | 1 | MAX20816DAUGH TERCARD | ANALOG DEVICES | PCB | PCB:MAX20816DAUGHTERCA RD |
| 33 | C2, C4 | DNP | 0 | GRM155R71E104 KE14;C1005X7R1 E104K050BB;TMK 105B7104KVH;CG J2B3X7R1E104K0 50BB | MURATA; TDK; TAIYO YUDEN; TDK | 0.1UF | CAP; SMT (0402); 0.1UF; 10%; 25V; X7R; CERAMIC |
| 34 | J4 | DNP | 0 | PEC16DAAN | SULLINS ELECTRONICS CORP. | PEC16 DAAN | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT; 32PINS |
| 35 | R22, R35, R42-R45 | DNP | 0 | CRCW0402100KF K;RC0402FR- 07100KL | VISHAY; YAGEO | 100K | RES; SMT (0402); 100K; 1%; +/- 100PPM/DEGC; 0.0630W |
| 36 | R31-R34, R46-R49, R51, R52 | DNP | 0 | ERJ-2GE0R00 | PANASONIC | 0 | RES; SMT (0402); 0; JUMPER; JUMPER; 0.1000W |
| 37 | R36-R39 | DNP | 0 | ERJ-2RKF1000 | PANASONIC | 100 | RES; SMT (0402); 100; 1%; +/- 100PPM/DEGC; 0.1000W |

## MAX2081600D EV Kit Schematic

<!-- image -->

## MAX2081600D EV Kit Schematic (continued)

<!-- image -->

## MAX2081600D EV Kit PCB Layout

<!-- image -->

MAX2081600D EV Kit Component Placement Guide -Top Silkscreen

<!-- image -->

MAX2081600D EV Kit PCB Layout -Top

MAX2081600D EV Kit PCB Layout -Layer 2

<!-- image -->

MAX2081600D EV Kit PCB Layout -Layer 3

<!-- image -->

## MAX2081600D EV Kit PCB Layout (continued)

<!-- image -->

MAX2081600D EV Kit PCB Layout -Layer 4

<!-- image -->

MAX2081600D EV Kit PCB Layout -Layer 5

MAX2081600D EV Kit PCB Layout -Layer 6

<!-- image -->

MAX2081600D EV Kit PCB Layout -7

<!-- image -->

## MAX2081600D EV Kit PCB Layout (continued)

MAX2081600D EV Kit PCB Layout -Bottom

<!-- image -->

MAX2081600D EV Kit Component Placement Guide -Bottom Silkscreen

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 3/24 | Initial release | - |

## Notes

ALLINFORMATIONCONTAINEDHEREINISPROVIDED"ASIS"WITHOUTREPRESENTATIONORWARRANTY.NORESPONSIBILITYIS ASSUMEDBYANALOGDEVICESFORITSUSE,NORFORANYINFRINGEMENTSOFPATENTSOROTHERRIGHTSOFTHIRDPARTIESTHAT IMPLIED,ISGRANTEDUNDERANYADIPATENTRIGHT,COPYRIGHT,MASKWORKRIGHT,ORANYOTHERADIINTELLECTUALPROPERTY REGISTEREDTRADEMARKSARETHEPROPERTYOFTHEIRRESPECTIVEOWNERS.