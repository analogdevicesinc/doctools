<!-- lastmod 2022-08-02 -->
## MAX20754 Evaluation Kit

## General Description

This evaluation kit demonstrates the MAX20754 PMBus™ compatible, dual-output, multiphase power-supply controller. The  controller generates six pulse-width modulated  (PWM)  control  signals,  or  'phases.'  The MAX20754 evaluation kit (EV kit) is a two-output design, with four phases assigned to output 1 and the remaining two phases assigned to output 2. Both outputs use coupled inductor topologies. Coupled inductors reduce the effective  inductor  value  and  size  without  excessive ripple current, reducing required output capacitance, and improving transient response.

The EV kit also demonstrates the MAX20766 power-stage device. There are six MAX20766 devices, one per phase.

## Features

- Optimized for Single +10V to +16V Supply
- Onboard +3.3V Regulator (MAX17501)
- Generates Two Independent Outputs
- Output 1: 4-Phase, 1V, 100A
- Output 2: 2-Phase, 1V, 50A
- 500kHz Switching Frequency
- Independent Enable Switches
- PMBus Configuration and Control
- Compatible with Maxim's PowerTool™ GUI
-  Easy Connection to PC Using MAXPOW-
- ERTOOL002# (order separately)
- Status LEDs
-  Power-Good
- Power-Stage Fault
- SMBus Alert
- Proven PCB Layout
- Compensation Scheme Optimized for High Bandwidth
- Fully Tested and Assembled

PMBus is a trademark of SMIF, Inc.

PowerTool is a trademark of Maxim Integrated Products, Inc.

Evaluates: MAX20754 and MAX20766

## Quick Start

## Required Equipment

- 12V DC power supply capable of delivering 250W at the desired input voltage
- Windows PC with a spare USB port
- MAXPOWERTOOL002# USB to SMBus Interface (order separately)
- Maxim Digital PowerTool GUI software

## Optional Equipment

- AC/DC 'wall adapter' for convenient low-power eval -uation, connecting to J5 on the EV kit. For example:
- CUI p/n ETSA120500UC-P5P-SZ (12V, 5A, 60W max)
- CUI p/n EMSA120300-P5P-SZ (12V, 3A, 40W max)
- 300MHz four-channel oscilloscope
- BNC-to-SMB cables for convenient, low-noise oscil -loscope connection to the input and output voltage sense points. For example: CD International Tech -nology p/n BSB-174TPR-3.
- Electronic load capable of sinking 100A at 1V
- Two loads are required to test both outputs simultaneously
- Ask about the Maxim MINILOAD device
- Digital multimeter (DMM)

Ordering Information appears at end of data sheet.

<!-- image -->

## MAX20754 Evaluation Kit

## Procedure

Note: In the following sections, text in bold refers to items directly from the EV kit software.

The EV kit is fully assembled and tested. Follow the steps below to verify board operation. Caution: Do not turn on the power supply until all connections are completed.

- 1) Visit www.the Maxim Integrated website to download and install the latest version of the Digital PowerTool Software.
- 2) Connect the USB cable from the PC to the MAX -POWERTOOL002# interface adapter.
- 3) Connect the adapter ribbon cable to the matching header J13 on the EV kit, ensuring that J13-Pin 1 is adjacent to the red wire on the ribbon cable.
- 4) Connect the DC power supply positive lead to J6 and the negative lead to J7 (or use an AC-DC adapter through J5 using a center-positive 2.1mm I.D. x 5.5mm O.D. plug).
- 5) If available, connect the electronic load(s) to the outputs at screw terminals ST1, ST2, ST3, and ST4,

## Evaluates: MAX20754 and MAX20766

being careful to observe the VOUT and GND polarity indicated by the silkscreen labels.

- 6) If available, connect the oscilloscope to the EV kit for waveform analysis. Coaxial SMB cable connec -tions J8, J9, and J10 allow low-noise measurement of the input and output ripple waveforms. (Note that the input voltage signal at J8 is resistively attenuated 20:1 to protect oscilloscope inputs.)
- 7) Ensure that jumpers JP1 and JP2 have shunts installed.
- 8) Enable the external 12V supply.
- 9) Enable the onboard MAX17501 12V-to-3.3V sup -ply circuit with switch S5. This supplies 3.3V to the MAX20754, which in turn generates 1.8V power for the MAX20766 power stage devices.
- 10) Start the GUI software. The 'Dashboard' window should appear, as shown in Figure 1 .
- 11)  Enable the MAX20754 outputs by operating switches S2 and S3 on the EV kit, or by setting the OPERA -TION and ON\_OFF\_CONFIG commands in the PowerTool GUI.

Figure 1. Maxim PowerTool Graphical User Interface Software Dashboard Window

<!-- image -->

│

## MAX20754 Evaluation Kit

## Detailed Description of Software

The PowerTool software presents system-level information on the Dashboard tab. This view collects basic information for all  Maxim PMBus devices found on the bus. This tab configures sequencing and output voltage levels, and presents an overview of the system status. Clicking the Stop Communication button stops all PMBus transactions from the PowerTool GUI. To force detection of all active devices on the bus, click the Search for Devices button.

For  detailed  information  on  a  particular  device,  click  on the  sub-tab  for  that  device's  slave  address.  This  opens a  view  with  a  set  of  further  sub-tabs  specific  to  that device as shown in Figure 2 . The sub-tabs available vary depending on the GUI version and the connected device's capability,  but  typically  include Configuration , Monitor , Faults Set , and PMBus Command .

The Configuration tab  presents  the  most  commonly used  PMBus  command  data  in  human-readable  form. The  device  status  is  updated  by  continuous  polling  of these commands. Configuration settings for an individual device can be saved to or restored from an external file. PMBus command settings can be saved to or restored from the device's internal nonvolatile memory as well.

## Evaluates: MAX20754 and MAX20766

The Monitor tab  shows  continuously updated telemetry data from the device. Rolling plots of output voltage, input voltage, output current, and temperature data are shown, including indication of fault limits relative to the operating point.

The Faults  Set tab  allows  the  user  to  configure  and monitor  the  status  of  most  protection  and  warning functions. The fault levels and fault response commands are  configured  from  this  tab.  The  full  contents  of  the STATUS\_ register commands are available by clicking the View Fault/Warning bit by bit button. Fault and warning flags are cleared by clicking the Clear Fault/Warning button, which sends the CLEAR\_FAULTS PMBus command to the device.

The PMBus Command tab shows all supported PMBus commands in a series of sub-tabs, allowing detailed configuration and analysis of the command values. The user can view the command values in hexadecimal or decimal format by checking or clearing the Force Hex checkbox. The Use PEC checkbox enables or disables Packet Error Checking  for  all  GUI  communications.  Note  that  the command data is continuously updated by polling; typing a new value into the text boxes causes the new value to be sent to the device.

Figure 2. Detailed View for One Device; Configuration Sub-Tab

<!-- image -->

│

## MAX20754 Evaluation Kit

## Detailed Description of Hardware

The MAX20754 EV kit demonstrates a dual-output stepdown power supply solution, with one four-phase output and  one  two-phase  output,  both  of  which  make  use  of coupled  inductors.  This  solution  provides  high  outputcurrent with high efficiency, fast load-transient response, and low ripple and noise.

The  MAX20754  controller  automatically  interleaves  all PWM outputs assigned to a given output at even intervals. The first output is four-phase, resulting in 90° timing; the second output is two-phase, with 180° timing. Each PWM signal is connected to one MAX20766 dual power-stage device, operating in parallel configuration. This configuration is capable or supplying up to 25A per phase. Each powerstage  is  in  turn  connected  to  one  winding  of  a  coupled inductor.

## Table 1. Jumper JP1

| SHUNT POSITION | DESCRIPTION |
| - | - |
| Installed | MAX17501 +3.3V output connected to MAX20754 V DD3P3 input. |
| Not installed | MAX20754 can be powered by an external +3.3V supply at TP35. |

## Table 2. Jumper JP2

| SHUNT POSITION | DESCRIPTION |
| - | - |
| Installed | MAX17501 +3.3V output connected to AUX3P3 rail (ENx debounce and status LED logic, etc.). |
| Not installed | The AUX3P3 rail can be powered by an external +3.3V supply at pin 2 of JP2. |

## Table 3. Connector List

| REFERENCE DESIGNATOR | DESCRIPTION |
| - | - |
| J6 | Input supply positive voltage (+5V to +16V) |
| J7 | Input supply ground |
| ST1 | Rail 1 output positive voltage |
| ST2 | Rail 1 output ground |
| ST3 | Rail 2 output positive voltage |
| ST4 | Rail 2 output ground |
| J13 | Header for connection to MAXPOWERTOOL002# USB to SMBus interface. Pin 1: SCL Pin 3: SDA Pin 7: ALERT Even-numbered pins: Ground |
| J8 | SMB jack for input supply monitoring. This connection has a 1/20 resistive divider with 50Ω back- impedance. Connect to an oscilloscope with 20x scaling and ≥1MΩ input resistance. |
| J9 | SMB jack for rail 1 output voltage monitoring. This connection has 50Ω back-impedance. Connect to an oscilloscope with 1x scaling and ≥1MΩ input resistance. |
| J10 | SMB jack for rail 2 output voltage monitoring. This connection has 50Ω back-impedance. Connect to an oscilloscope with 1x scaling and ≥1MΩ input resistance. |
| J5 | Alternate input supply barrel connector, 2.1mm I.D. x 5.5mm O.D. barrel jack, center-positive. Do not exceed 5A current. |

│

## Evaluates: MAX20754 and MAX20766

The MAX20754 controller evenly shares the load current between  phases  in  a  given  output.  The  EV  kit  is configured to operate both outputs at 500kHz fundamental switching frequency, but can be modified to operate anywhere from 300kHz to 800kHz with appropriate compen -sation network changes. Both outputs are set to supply 1V. The maximum output current for output 1 is 100A, and for output 2 is 50A.

The output voltage, output rise-time and fall-time, switching frequency,  PMBus  address,  slope  compensation,  and maximum output current are set using only five external resistors, allowing simple setup and application configuration that does not require PMBus commands. Refer to the MAX20754 and MAX20766 integrated circuit data sheets for complete details on design and component selection.

## MAX20754 Evaluation Kit

## Table 4. Switches

| REFERENCE DESIGNATOR | FUNCTION |
| - | - |
| S5 | SPDT toggle switch. Enable MAX17501 +3.3V buck regulator to supply VDD3P3 Green light: output enabled |
| S4 | Momentary tactile switch; no function on MAX20754 |
| S2 | SPDT toggle switch. Enable Rail 1 output regulation. Green light: PGOOD1 pin high Amber light: ALERT pin asserted low Red light: FAULT pin asserted low (power stage fault detected) |
| S3 | SPDT toggle switch. Enable Rail 2 output regulation. Green light: PGOOD2 pin high Amber light: ALERT pin asserted low Red light: FAULT pin asserted low (power stage fault detected) |

## Table 5. Test Points

| REFERENCE DESIGNATOR | DESCRIPTION |
| - | - |
| TP21 | ALERT signal (open drain) |
| TP20 | FAULT signal (open drain) |
| TP36 | SDAsignal (open-drain) |
| TP37 | SCL signal (open-drain) |
| TP17 | EN1 signal (open drain) |
| TP38 | EN2 signal (open drain) |
| TP7 | Input supply positive voltage |
| TP8 | Input supply ground |
| TP19 | Input voltage sense point for efficiency measurements |
| TP22 | Input ground sense point for efficiency measurements |
| TP18 | PGOOD1 signal (open drain) |
| TP40 | PGOOD2 signal (open drain) |
| TP6 | PWM0 signal (rail 2) |
| TP5 | PWM1 signal (rail 1) |
| TP4 | PWM2 signal (rail 1) |
| TP3 | PWM3 signal (rail 1) |
| TP2 | PWM4 signal (rail 1) |
| TP1 | PWM5 signal (rail 2) |
| TP13 | Rail 1 loop-response (Bode plot) measurement positive injection point (see Schematic) |
| TP23 | Rail 1 loop-response (Bode plot) measurement negative injection point (see Schematic) |
| TP25 | Rail 1 output voltage efficiency measurement point |
| TP26 | Rail 1 output ground efficiency measurement point |

│

Evaluates: MAX20754 and MAX20766

## MAX20754 Evaluation Kit

Table 5. Test Points (continued)

| REFERENCE DESIGNATOR | DESCRIPTION |
| - | - |
| TP9 | Rail 1 output voltage feedback sense point (for line/load regulation accuracy measurement with DMM) |
| TP10 | Rail 1 output ground feedback sense point (for line/load regulation accuracy measurement with DMM) |
| TP14 | Rail 2 loop-response (Bode plot) measurement positive injection point (see Schematic) |
| TP24 | Rail 2 loop-response (Bode plot) measurement negative injection point (see Schematic) |
| TP27 | Rail 2 output voltage efficiency measurement point |
| TP28 | Rail 2 output ground efficiency measurement point |
| TP11 | Rail 2 output voltage feedback sense point (for line/load regulation accuracy measurement with DMM) |
| TP12 | Rail 2 output ground feedback sense point (for line/load regulation accuracy measurement with DMM) |
| TP34 | V DDS supply; +1.8V power to MAX20766 power stage, from MAX20754 integrated switcher output |
| TP35 | V DD3P3 supply; +3.3V power to MAX20754 integrated switcher |
| TP29, TP30, TP31, TP32, TP33, TP39 | Ground |

Evaluates: MAX20754 and MAX20766

## Typical Operating Characteristics

Figure 3. Output 1 Load Transient Response

<!-- image -->

Figure 4. Output 2 Load Transient Response

<!-- image -->

## Typical Operating Characteristics (continued)

Figure 5. Output 1 and Output 2 Ripple

<!-- image -->

Figure 6. Output 1 Bode Plot

<!-- image -->

## Typical Operating Characteristics (continued)

Figure 7. Output 2 Bode Plot

<!-- image -->

## Typical Operating Characteristics (continued)

Figure 8. Output 1 Efficiency

<!-- image -->

## Ordering Information

| PART | TYPE |
| - | - |
| MAX20754EVKIT6# | MAX20754 EV Kit |
| MAXPOWERTOOL002# | USB-to-SMBus Interface |

Figure 9. Output 2 Efficiency

<!-- image -->

│

## MAX20754 EV Kit Bill of Materials

NOTE: DNI--&gt; DO NOT INSTALL(PACKOUT) ; DNP--&gt; DO NOT PROCURE

| COMMENTS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| VALUE DESCRIPTION | CAPACITOR; SMT (0603); CERAMIC CHIP; 22UF; 4V; TOL=20%; TG=-55 DEGC TO +105 DEGC; TC=X6S | CAPACITOR; SMT (0402); CERAMIC CHIP; 0.1UF; 16V; TOL=10%; TG=-55 DEGC TO +125 DEGC; TC=X7R; | CAPACITOR; SMT (0402); CERAMIC CHIP; 100PF; 50V; TOL=5%; TG=-55 DEGC TO +125 DEGC; TC=C0G CAPACITOR; SMT (0402); CERAMIC CHIP; 1000PF; 50V; TOL=5%; MODEL=GRM SERIES; TG=-55 DEGC TO +125 DEGC; TC=X7R | CAPACITOR; SMT; 0402; CERAMIC; 68pF; 50V; 5%; C0G; -55degC to + 125degC; 0 +/-30PPM/degC CAPACITOR; SMT (0603); CERAMIC CHIP; 1UF; 6.3V; TOL=10%; MODEL=GRM SERIES; TG=-55 DEGC TO +85 | DEGC; TC=X5R; CAPACITOR; SMT (0402); CERAMIC; 0.22UF; 16V; TOL=10%; MODEL=GRM SERIES; TG=-55 DEGC TO +125 DEGC; TC=X7R | CAPACITOR; SMT; 0402; CERAMIC; 1200pF; 50V; 10%; X7R; -55degC to + 125degC; 0 +/-15% degC MAX. | CAPACITOR; SMT (1206); CERAMIC CHIP; 47UF; 16V; TOL=20%; TG=-55 DEGC TO +85 DEGC; TC=X5R | CAPACITOR; SMT (0402); CERAMIC CHIP; 220PF; 50V; TOL=5%; TG=-55 DEGC TO +125 DEGC; TC=C0G | CAPACITOR; SMT (0402); CERAMIC CHIP; 6800PF; 25V; TOL=10%; TG=-55 DEGC TO +85 DEGC; TC=X5R; AUTO | CAPACITOR; SMT (0402); CERAMIC CHIP; 8200PF; 25V; TOL=10%; MODEL=ECJ SERIES; TG=-55 DEGC TO +125 DEGC; TC=X7R | CAPACITOR; SMT (0603); CERAMIC; 1UF; 6.3V; TOL=10%; MODEL=GRM SERIES; TG=-55 DEGC TO +125 DEGC; TC=X7R; | CAPACITOR; SMT (0402); CERAMIC CHIP; 3300PF; 50V; TOL=10%; TG=-55 DEGC TO +125 DEGC; TC=X7R | CAPACITOR; SMT; 0402; CERAMIC; 1800pF; 50V; 10%; X7R; -55degC to + 125degC; 0 +/-15% degC MAX. | CAPACITOR; SMT (0402); CERAMIC CHIP; 0.022UF; 25V; TOL=10%; TG=-55 DEGC TO +125 DEGC; TC=X7R | CAPACITOR; SMT (1206); CERAMIC CHIP; 100UF; 6.3V; TOL=20%; TG=-55 DEGC TO +85 DEGC; TC=X5R | CAPACITOR; THROUGH HOLE-RADIAL LEAD; ELECTROLYTIC-OSCON; 330UF; 16V; TOL=20% | CAPACITOR; SMT (7343); TANTALUM CHIP; 100UF; 20V; TOL=20%; TG=-55 DEGC TO +105 DEGC LOW ESR | CAPACITOR; SMT (7343-43); CONDUCTIVE POLYMER; 33UF; 50V; TOL=20% | CAPACITOR; SMT (0402); CERAMIC CHIP; 0.01UF; 25V; TOL=10%; TG=-55 DEGC TO +125 DEGC; TC=X7R; |
|  | 22UF | 0.1UF | TDK 100PF 1000PF | 68PF 1UF | 0.22UF |  | 1200PF 47UF | 220PF | 6800PF | 8200PF | 1.0UF | 3300PF | 1800PF | 0.022UF | 100UF | 330UF | 100UF | 33UF | 0.01UF |
| MFG | MURATA | VENKEL LTD. KEMET; NIC COMPONENTS CORP.; YAGEO | PHICOMP; MURATA;TDK; MURATA | KEMET; MURATA MURATA | MURATA |  | MURATA TDK; MURATA | MURATA | TAIYO YUDEN | PANASONIC | MURATA; SAMSUNG ELECTRONICS | MURATA | VENKEL LTD. | KEMET; MURATA | TDK;MURATA | PANASONIC | PANASONIC | KEMET | KEMET;MURATA;T DK |
| QTY MFG PART # | GRM188C80G226MEA0 | 27 C0402X7R160-104KNE C0402C101J5GAC; NMC0402NPO101J; CC0402JRNPO9BN101; GRM1555C1H101JA01; | C1005C0G1H101J050BA; CGA2B2C0G1H101J050BA GRM155R71H102JA01 | C0402C680J5GAC; GRM1555C1H680JA01 | GRM188R60J105KA01 | GRM155R71C224KA12 | GRM155R71H122KA01 C3216X5R1C476M160AB; GRM31CR61C476ME44 | GRM1555C1H221JA01 | TMK105BJ682KVH | ECJ-0EB1E822K | GRM188R70J105KA01; CL10B105KQ8NNNC | GRM155R71H332KA01 | C0402X7R500-182KNP | C0402C223K3RAC; GRM155R71E223KA61 | C3216X5R0J107M160AB; GRM31CR60J107ME39 |  | 20TQC100MYF | T521X336M050ATE075 | C0402C103K3RAC;GRM155R71E103KA01;C 1005X7R1E103K050BB |
|  | 4 |  | 3 4 | 5 | 6 | 6 | 1 13 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 67 3 16SEP330M |  | 6 | - | 12 |
| REF_DES | C3-C5 | 2 C2, C6, C17, C18, C30, C31, C42, C50, C114-C116, C160-C165, C168, C169, C172, C173, C176, C177, C180, C181, C184, C185 | C90 C8-C10, C26 | 5 C11-C13, C15, C16 | 6 C19, C20, C32, C33, C43, C51 | 7 C21, C22, C35, C36, C44, C53 | 8 C25 C117, C118 | C89, C103-C111, 10 C28 | 11 C29 | C54 | C40, C112 | C41 | C46 | C49 | 17 C56, C62, C63, C65, C75-C88, C95- C101, C188-C202, C204-C211, C213- C222, C226-C234 | C57-C59 | C60, C61, C149-C152 | 20 C66, C67, C154-C159, C223 | 21 C69-C74, C91-C94, C203, C212 |
| ITEM | 1 C1, |  | 3 C7, C68, 4 |  |  |  |  | 9 C27, |  | 12 C37, | 13 | 14 | 15 | 16 |  | 18 | 19 |  |  |

## MAX20754 EV Kit Bill of Materials (continued)

| COMMENTS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| DESCRIPTION | CAPACITOR; SMT (0805); CERAMIC CHIP; 10UF; 16V; TOL=10%; TG=-55 DEGC TO +105 DEGC; TC=X6S | CAPACITOR; SMT (0603); CERAMIC CHIP; 10UF; 16V; TOL=10%; TG=-55 DEGC TO +85 DEGC; TC=X5R | CAPACITOR; SMT (0805); CERAMIC CHIP; 1UF; 25V; TOL=10%; MODEL=; TG=-55 DEGC TO +125 DEGC; TC=X7R- | DIODE; SCH; SURFACE MOUNT SCHOTTKY POWER RECTIFIER; SMC; PIV=40V; IF=5A | CONNECTOR; FEMALE; THROUGH HOLE; DUAL LEAF POWER HEADER; RIGHT ANGLE; 8PINS | CONNECTOR; FEMALE; THROUGH HOLE; DC POWER JACK; RIGHT ANGLE; 3PINS | MACHINE SCREW; THUMBSCREW; BANANA; 1/4-32IN; 11/32IN; NICKEL PLATED BRASS | CONNECTOR; MALE; THROUGH HOLE; SMB JACK VERTICAL PCB MOUNT; STRAIGHT; 5PINS | CONNECTOR; THROUGH HOLE; TSW SERIES; STRAIGHT; 16PINS CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT THROUGH; 2PINS; -65 DEGC TO +125 | DEGC INDUCTOR; SMT; SHIELDED; 1.2UH; TOL=+/-20%; 6.6A | INDUCTOR; SMT; 100NH; TOL=+/-20%; 56A INDUCTOR; SMT; MAGNETICALLY SHIELDED; 33UH; TOL=+/-20%; 1.3A | KIT; ASSY-STANDOFF; 1PC. STANDOFF/FEMALE-THREADED/HEX/6-32/1/4IN/NYLON; 1PC. SCREW/PHL/PAN/6-32/(1/4IN)/NYLON; STANDOFF LENGTH: 0.50INCH (12.7MM) | TRAN; ; NCH; SOT-23; PD-(0.33W); IC-(0.5A); VCEO-(60V); -55 DEGC TO +150 DEGC RESISTOR; 0603; 0.47 OHM; 1%; 300PPM; 0.1W; THICK FILM | 0 RESISTOR; 0402; 0 OHM; 0%; JUMPER; 0.2W; THICK FILM | 806 RESISTOR; 0402; 806 OHM; 1%; 100PPM; 0.0625W; THICK FILM RESISTOR; 0402; 1.78K OHM; 1%; 100PPM; 0.10W; THICK FILM | RESISTOR; 0402; 1.33K OHM; 1%; 100PPM; 0.063W; THICK FILM 649 RESISTOR; 0402; 649 OHM; 1%; 100PPM; 0.10W; THICK FILM |
| VALUE | 10UF | 10UF | 1UF | MBRS540T3 | UPS-08-01- 01-L-RA | PJ-102AH | 111-2223- 001 | 131-3701- 266 | TSW-108-07- L-D PCC02SAA N | 1.2UH | CL1208-2- 100TR-R 33UH | NYLON_ST ANDOFF_6- 32_1/4 | MICROELECTRONI 2N7002 0.47 |  | 1.78K | 1.33K |
| MFG | MURATA | MURATA | VENKEL LTD;TAIYO YUDEN;TAIYO YUDEN;MURATA | ON SEMI | SAMTEC | CUI INC. | EMERSON NETWORK POWER | JOHNSON COMPONENTS | SAMTEC | SULLINS COILCRAFT EATON | POWERING BUSINESS WORLDWIDE COILCRAFT | MAXIM DIODES | T CS;ON SEMICONDUCTOR ;MICRO COMMERCIAL COMPONENTS PANASONIC | VISHAY DRALORIC;VISHAY DALE | VISHAY DALE PANASONIC | VISHAY DALE PANASONIC |
| MFG PART # | 2 GRM21BC81C106KA73 | GRM188R61C106KAAL | 12 C0805X7R250-105KNE; TMK212BJ10; TMK212B7105KG; GRM21BR71E105KA99 | MBRS540T3G | UPS-08-01-01-L-RA | PJ-102AH | 111-2223-001 | 131-3701-266 | TSW-108-07-L-D | PCC02SAAN XAL4020-122ME | CL1208-2-100TR-R LPS6235-333MR | NYLON_STANDOFF_6-32_1/4 | 2N7002;2N7002;2N7002;2N7002 ERJ-3RQFR47 | CRCW04020000Z0EDHP; RCS04020000Z0 | CRCW0402806RFK ERJ-2RKF1781 | CRCW04021K33FK ERJ-2RKF6490 |
| QTY |  | 12 |  | 3 | 3 | 1 | 2 | 3 | 1 | 2 1 | 3 1 | 4 | 1 1 | 8 | 1 1 | 1 1 |
| DNI/ DNP | - | C119-C130 - | 24 C166, C167, C170, C171, C174, C175, C178, C179, C182, C183, C186, C187 - | D1-D3 - | J1-J3 - | J5 - | J6, J7 - | J8-J10 - | 30 J13 - | 31 JP1, JP2 - 32 L1 - | 33 L2, L3, L6 - 34 L5 - | MECH1-MECH4 - | Q1 - R1 - | R2, R64, R67, R68, R71, R110-R112 - | - - | - - |
| REF_DES | 22 C113, C225 | 23 |  | 25 | 26 | 27 | 28 | 29 |  |  |  | 35 | 36 37 | 38 | 39 R3 40 R4 | 41 R5 42 R6 |
| ITEM |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## MAX20754 EV Kit Bill of Materials (continued)

| COMMENTS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| VALUE DESCRIPTION | 34K RESISTOR; 0402; 34K OHM; 1%; 100PPM; 0.063W; THICK FILM | 2.49K RESISTOR; 0402; 2.49K OHM; 1%; 100PPM; 0.063W; THICK FILM | 20K RESISTOR; 0402; 20K OHM; 1%; 100PPM; 0.063W; THICK FILM | 10 RESISTOR; 0402; 10 OHM; 1%; 100PPM; 0.0625W; THICK FILM | 100K RESISTOR; 0402; 100K; 1%; 100PPM; 0.0625W; THICK FILM | 332 RESISTOR; 0402; 332 OHM; 1%; 100PPM; 0.0625W; THICK FILM | 402 RESISTOR; 0402; 402 OHM; 1%; 100PPM; 0.063W; THICK FILM | 1K RESISTOR; 0402; 1K; 1%; 100PPM; 0.0625W; THICK FILM | 499 RESISTOR; 0402; 499 OHM; 1%; 100PPM; 0.0625W; THICK FILM | 100 RESISTOR; 0402; 100 OHM; 1%; 100PPM; 0.063W; THICK FILM | 2.21K RESISTOR; 0402; 2.21K; 1%; 100PPM; 0.0625W; THICK FILM 332 RESISTOR; 0402; 332 OHM; 1%; 100PPM; 0.10W; THICK FILM | 787 RESISTOR; 0402; 787 OHM; 1%; 100PPM; 0.063W; THICK FILM |  | 150 RESISTOR; 0402; 150 OHM; 1%; 100PPM; 0.0625W; THICK FILM | 37.4K RESISTOR; 0402; 37.4K OHM; 1%; 100PPM; 0.063W; THICK FILM 1.4K RESISTOR; 0402; 1.4K OHM; 1%; 100PPM; 1/6W; THICK FILM | 715 RESISTOR; 0402; 715 OHM; 1%; 100PPM; 0.063W; THICK FILM 1 RESISTOR, 0402, 1 OHM, 1%, 100PPM, 0.0625W, THICK FILM | 887 RESISTOR; 0402; 887 OHM; 1%; 100PPM; 0.063W; THICK FILM | 0 RESISTOR; 0402; 0 OHM; 5%; JUMPER; 0.063W; THICK FILM | 52.3 RESISTOR; 0402; 52.3 OHM; 1%; 100PPM; 0.063W; THICK FILM | 49.9 RESISTOR; 0402; 49.9 OHM; 1%; 100PPM; 0.2W; THICK FILM |
| MFG | VISHAY DALE | VISHAY DALE | VISHAY DALE | VISHAY DALE;YAGEO | VISHAY;YAGEO | VISHAY DALE | VISHAY DALE | DALE;YAGEO PHICOMP;ROHM | SEMI VISHAY DALE | VISHAY DALE;PANASONIC; YAGEO PHYCOMP | VISHAY DALE | PANASONIC | VISHAY DALE | VISHAY DALE;YAGEO | VISHAY DALE VISHAY PHICOMP | VENKEL LTD.;VISHAY DALE VISHAY DALE | VENKEL LTD. | YAGEO PHYCOMP;VENKE L LTD. | VISHAY DALE | VISHAY DRALORIC |
| MFG PART # | CRCW040234K0FK | CRCW04022K49FK | CRCW040220K0FK | CRCW040210R0FK; 9C04021A10R0FL | CRCW0402100KFK;RC0402FR-07100KL | CRCW0402332RFK | CRCW0402402RFK | CRCW04021K00FK; RC0402FR- 071KL;MCR01MZPF1001 | CRCW0402499RFK | CRCW0402100RFK; 9C04021A1000FL; | RC0402FR-07100RL | CRCW04022K21FK ERJ-2RKF3320 | CRCW0402787RFK | CRCW0402150RFK; 9C04021A1500FL | CRCW040237K4FK CRCW04021K40FK; RC0402FR-071K4L DALE;YAGEO | CR0402-16W-7150FT; CRCW0402715RFK CRCW04021R00FK | CR0402-16W-8870FT | RC0402JR-070RL; CR0402-16W-000RJT | CRCW040252R3FK | CRCW040249R9FKEDHP |
| QTY | 1 | 1 | 1 | 6 | 13 | 2 | 2 | 7 | 6 |  | 1 | 1 1 | 1 | 3 | 1 1 | 1 2 | 1 | 2 | 1 | 2 |
| DNI/ DNP | R7 - | R8 - | R9 - | R10, R11, R25, R26, R41, R50 - | R13, R14, R39, R59, R84, R85, R88, R90, R92, R93, R98, R99, R102 - | R16, R44 - | 49 R17, R45 - | R18, R19, R35, R36, R46, R57, R61 - | R20, R21, R37, R38, R47, R58 - |  | 52 R23 - - | R24 R27 - | 55 R34 - | 56 R40, R104, R105 - | 57 R48 - - | 59 R51 - - | R56 - | R60, R63 - | R62 - | R65, R69 - |
| ITEM REF_DES | 43 | 44 | 45 | 46 | 47 | 48 |  | 50 | 51 |  |  | 53 54 |  |  | 58 R49 | 60 R53, R54 | 61 | 62 | 63 | 64 |

## MAX20754 EV Kit Bill of Materials (continued)

| COMMENTS |  |  |  |  |  |  |  | APAD RED | (TP13,TP14,TP23, TP24:BPAD) (TP17,TP38:WHITE) | APAD |  | ORANGE | YELLOW | APAD | (TP8,TP10,TP12, TP31,TP32,TP39: BLACK) (TP29,TP30:BLACK) | (TP33:BLACK) (TP34:BLUE) |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| DESCRIPTION | 100 RESISTOR; 2512; 100 OHM; 1%; 100PPM; 1.0W; THICK FILM | RESISTOR; 0402; 2K; 1%; 100PPM; 0.0625W; THICK FILM | 221 RESISTOR; 0402; 221 OHM; 1%; 100PPM; 0.0625W; THICK FILM | G12JPCF SWITCH; SPDT; SMT; STRAIGHT; 28V; FULLY ILLUMINATED ULTRA-MINIATURE TOGGLE; RCOIL=0 OHM; RINSULATION=500M OHM; NKK SWITCHES | TL3301AF1 60QJ SWITCH; SPST; SMT; STRAIGHT; 250V; 0.05A; TACT SWITCH; RCOIL=0 OHM; RINSULATION=500M OHM; E- SWITCH | 7808 TERMINAL; BODY LENGTH=0.67IN; BODY WIDTH=0.47IN; HEIGHT=0.45IN; SCRW; BRASS | SNT-100-BK- TEST POINT; SHUNT AND JUMPER; STR; TOTAL LENGTH=6.10MM; BLACK; INSULATION=GLASS FILLED POLYESTER; CONTACT=PHOSPHOR BRONZE | TEST POINT; PIN DIA=0.1IN; TOTAL LENGTH=0.3IN; BOARD HOLE=0.04IN; WHITE; PHOSPHOR BRONZE WIRE SILVER; 5010 | TESTPOINT WITH 1.80MM HOLE DIA, RED, MULTIPURPOSE TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; WHITE; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; | BRONZE WIRE SILVER PLATE FINISH; TEST POINT; PIN DIA=0.1IN; TOTAL LENGTH=0.3IN; BOARD HOLE=0.04IN; RED; PHOSPHOR BRONZE | SILVER PLATE FINISH; | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; ORANGE; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; YELLOW; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; GREEN; PHOSPHOR WIRE N/A TEST POINT; PIN DIA=0.1IN; TOTAL LENGTH=0.3IN; BOARD HOLE=0.04IN; BLACK; PHOSPHOR WIRE SILVER PLATE FINISH; | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; BLACK; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; TESTPOINT;PINDIA=0.125IN;TOTALLENGTH=0.445IN;BOARDHOLE=0.063IN;BLUE;PHOSPHORBRONZEWIRE | BRONZE N/A SILVERPLATEFINISH; | WITH PMBUS INTERFACE AND INTERNAL BUCK CONVERTER; STANDARD PRODUCT; PACKAGE CODE: EVKIT PART-IC; HPQFN16; MAX20766; PACKAGE OUTLINE: 21-0986 | EVKIT PART - IC; CTRL; DUAL-OUTPUT; CONFIGURABLE MULTIPHASE POWER-SUPPLY CONTROLLER IC; CONV; ULTRA-SMALL; HIGH-EFFICIENCY; SYNCHRONOUS STEP-DOWN DC-DC CONVERTER; TDFN10- EP | IC; NAND; TINY LOGIC UHS DUAL 2-INPUT NAND GATE; OPEN DRAIN OUTPUT; VSSOP8 | T4877+4; PACKAGE OUTLINE NO.: 21-0144; PACKAGE LAND PATTERN DRAWING NO.: 90-0130; TQFN48-EP |
| VALUE |  | 2K | DALE | SWITCHES |  |  | G | N/A | N/A | N/A |  | N/A | N/A |  | N/A |  | MAX20754E MAX20766 | MAX17501E ATB+ | N/A NC7WZ38K 8X | TMA1+ |
| MFG | VISHAY DALE | VISHAY DALE;KOA SPEER | VISHAY | NKK | E-SWITCH | KEYSTONE | SAMTEC | KEYSTONE N/A | KEYSTONE | KEYSTONE | KEYSTONE | KEYSTONE | KEYSTONE | KEYSTONE | KEYSTONE | KEYSTONE | MAXIM | MAXIM | FAIRCHILD SEMICONDUCTOR | MAXIM |
| MFG PART # | CRCW2512100RFK | CRCW04022K00FK;RK73H1ETTP2001F | CRCW0402221RFK |  | TL3301AF160QJ |  | SNT-100-BK-G | 5002 | 7808 | 5011 | 5127 | 5010 5013 | 5012 | 5126 |  | 5014 5001 | MAX20754ETMA1+ | MAX17501EATB+ | 5000 |  |
|  |  |  |  | G12JPCF |  |  |  |  |  |  |  |  |  |  |  |  | MAX20766 |  | NC7WZ38K8X |  |
| QTY | 2 | - 4 | - 2 | - 3 | - 1 | - 4 | 2 | 8 4 | - | 2 - | 3 - | 1 | 6 1 | 3 | 8 | 2 | 1 | 1 | - 3 | - - 6 |
| DNI/ DNP |  | R95 | R106 |  |  |  | - | - - | - | - | - | - | TP17, - | - | TP31, TP32, | TP34 |  | - |  |  |
| REF_DES | R66, R70 |  | R94, | S3, S5 |  | ST1-ST4 | SU2 | TP1-TP6, TP36, TP37 TP9, TP11, TP35 | TP13, TP14, TP23, TP24, | TP18, TP40 | TP25, TP27 |  |  | TP26, TP28 | TP10, TP12, TP29, TP30 | TP33, |  |  | U10, U14 |  |
|  | 65 | R86, R87, | R103, | 68 S2, | 69 S4 | 70 | 71 SU1, | 72 73 TP7, | TP38 | 75 | 76 TP19, | 77 TP20 | TP21 |  | 80 TP8, TP39, | 81 | 82 U1 U2-U7 | 84 U8 | 85 U9, |  |
| ITEM |  |  |  |  |  |  |  |  |  |  |  |  | 78 | 79 TP22, |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  | 74 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | 67 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | 66 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 83 |

## MAX20754 EV Kit Bill of Materials (continued)

<!-- image -->

| COMMENTS |  |  | - |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - | - | - |
| VALUE DESCRIPTION | IC; AND; NC7SZ08; TINYLOGIC; ULTRA HIGH SPEED; TWO-INPUT AND GATE ; MICROPAK | IC; INV; TINYLOGIC UHS INVERTER WITH SCHMITT TRIGGER INPUT; SOT23-5 | IC; OR; TINY LOGIC; UHS DUAL 2-INPUT OR GATE; US8-8 PCB:MAX20754HGR42 | STANDOFF; FEMALE-THREADED; HEX; 6-32; LENGTH=1/2IN; HEXWIDTH=1/4IN; NYLON | MACHINE SCREW; PHILLIPS; PAN; 6-32; 1/4IN; NYLON | 68PF CAPACITOR; SMT; 0402; CERAMIC; 68pF; 50V; 5%; C0G; -55degC to + 125degC; 0 +/-30PPM/degC CAPACITOR; SMT (0402); CERAMIC; 0.1UF; 16V; TOL=10%; MODEL=GRM SERIES; TG=-55 DEGC to +85 DEGC; TC=X5R | CAPACITOR; SMT (0402); CERAMIC CHIP; 100PF; 50V; TOL=5%; TG=-55 DEGC TO +125 DEGC; TC=C0G | CAPACITOR; SMT (1206); CERAMIC CHIP; 100UF; 6.3V; TOL=20%; TG=-55 DEGC TO +85 DEGC; TC=X5R | 0 RESISTOR; 0402; 0 OHM; 0%; JUMPER; 0.2W; THICK FILM | RESISTOR; 0402; 1.4K OHM; 1%; 100PPM; 1/6W; THICK FILM |
|  | NC7SZ08L6 X | NC7SZ14M 5X | NC7WZ32K 8X PCB | N/A | N/A | 0.1UF | 100PF | 100UF |  | 1.4K |
| MFG | FAIRCHILD SEMICONDUCTOR | FAIRCHILD SEMICONDUCTOR | FAIRCHILD SEMICONDUCTOR MAXIM | KEYSTONE | SUPPLY KEMET;MURATA | MURATA | KEMET;NIC COMPONENTS CORP.;YAGEO PHICOMP;MURAT A;TDK;TDK | TDK;MURATA | VISHAY DRALORIC;VISHAY DALE | VISHAY DALE;YAGEO PHICOMP |
| QTY MFG PART # | 1 NC7SZ08L6X | 1 NC7SZ14M5X | 1 NC7WZ32K8X 1 MAX20754HGR42 | 4 1903C | 4 NY PMS 632 0025 PH 0 C0402C680J5GAC;GRM1555C1H680JA01 | 0 GRM155R61C104KA88 | 0 C0402C101J5GAC;NMC0402NPO101J;CC04 02JRNPO9BN101;GRM1555C1H101JA01;C1 005C0G1H101J050BA;CGA2B2C0G1H101J0 50BA | 0 C3216X5R0J107M160AB; GRM31CR60J107ME39 | 0 CRCW04020000Z0EDHP; RCS04020000Z0 | 0 CRCW04021K40FK; RC0402FR-071K4L |
| DNI/ DNP | - | - | - - | DNI | DNI DNP | DNP | DNP | DNP | R113 DNP | DNP |
| REF_DES | 86 U11 | 87 U12 | 89 PCB | MECH1-MECH4 | MECH1-MECH4 | C34, C47, C52 |  | C131-C148 | R12, R15, R28, R33, R52, | R29, R42 |
| ITEM |  |  | 88 U13 | 90 | 91 92 C14 | 93 | 94 C48 | 95 | 96 | 97 |

## MAX20754 EV Kit Schematic

<!-- image -->

│

## MAX20754 EV Kit Schematic (continued)

<!-- image -->

## MAX20754 EV Kit Schematic (continued)

<!-- image -->

## MAX20754 EV Kit Schematic (continued)

<!-- image -->

## MAX20754 EV Kit Schematic (continued)

<!-- image -->

## MAX20754 EV Kit Schematic (continued)

<!-- image -->

## MAX20754 EV Kit Schematic (continued)

<!-- image -->

## MAX20754 EV Kit PCB Layout Diagrams

MAX20754 EV Kit-Top Silkscreen

<!-- image -->

MAX20754 EV Kit-Level 2 GND

<!-- image -->

MAX20754 EV Kit-Top

<!-- image -->

MAX20754 EV Kit-Level 3 Signal

<!-- image -->

│

## MAX20754 EV Kit PCB Layout Diagrams (continued)

<!-- image -->

MAX20754 EV Kit-Level 4 Signal

<!-- image -->

MAX20754 EV Kit-Bottom

MAX20754 EV Kit-Level 5 GND

<!-- image -->

MAX20754 EV Kit-Bottom Silkscreen

<!-- image -->

│

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 2/19 | Initial release | - |

For pricing, delivery, and ordering information, please visit Maxim Integrated's online storefront at https://www.maximintegrated.com/en/storefront/storefront.html.

Maxim Integrated cannot assume responsibility for use of any circuitry other than circuitry entirely embodied in a Maxim Integrated product. No circuit patent licenses are implied. Maxim Integrated reserves the right to change the circuitry and speci¿cations without notice at any time.

│

Evaluates: MAX20754 and MAX20766