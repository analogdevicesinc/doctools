<!-- lastmod 2024-08-08 -->
<!-- image -->

## General Description

The MAX25512B evaluation kit (EV kit) demonstrates the MAX25512B  integrated  4-channel,  high-brightness  LED (HB LED) driver with I 2 C interface for automotive displays.

The EV kit operates from a DC supply voltage between 3V and 36V, and the switching frequency can be either set at 2.2MHz or at 400kHz. The EV kit can only be configured to operate in I 2 C mode. Spread-Spectrum mode (SSM) is enabled  by  default  for  EMI  improvement,  but  it  can  be disabled by acting on a register bit. The EV kit demonstrates phase-shifted pulse-width modulation (PWM)  dimming.  Dimming  can  be performed either externally using a PWM signal applied to the DIM PCB pad or internally by programming the desired dimming frequency  and  individual  duty  cycle  through  I 2 C.  The hybrid dimming feature can be enabled through a register bit  to  reduce  EMI.  The  EV  kit  features  a  LED  current foldback option either as a function of the temperature, by means of a NTC sensor (not provided), or through analog dimming. I 2 C-programmable automatic fading functionality is also available.

Finally,  the  EV  kit  demonstrates  short-LED,  open-LED, LED short-to-ground, boost output short-to-ground/ undervoltage and overvoltage, and overtemperature fault protection.

For operation at switching frequencies other than 2.2MHz or  400kHz,  the  external  components  should  be  chosen according to the calculations in the IC data sheet.

The EV kit provides an I 2 C interface that can operate in conjunction with the MINIQUSB+ adapter board or a thirdparty I 2 C controller. The EV kit also includes Windows ® compatible software that provides a simple graphical user interface (GUI) for exercising the features of the IC.

## MAX25512B EV Kit Files

| FILE | DESCRIPTION |
| - | - |
| MAX25512BGUISetupV10.exe | Windows GUI Installer |

Ordering Information appears at end of data sheet.

## MAX25512B Evaluation Kit

Evaluates: MAX25512B

## Features and Benefits

- Demonstrates Robustness of MAX25512B
- Wide 3V to 36V Input Operating Range (up to 40V Load Dump)
- Powers HB LEDs (up to Four Strings) for Medium-toLarge-Sized LCD Displays in Automotive and Display Backlight Applications
- 400kHz to 2.2MHz Resistor-Programmable Switching Frequency with Spread-Spectrum Option
- Phase-Shift Dimming Option
- Demonstrates Cycle-by-Cycle Current Limit and Thermal-Shutdown Features
- Demonstrates Wide Dimming Ratio
- Demonstrates  Hybrid  Dimming  for  Better  EMI  and Acoustic Performance and Higher Dimming Ratio
- Demonstrates  Fade  in/out for  Smooth  Brightness Transition
- Designed to Show Thermal Foldback Function
- I 2 C Programmability
- Dedicated GUI
- Proven PCB and Thermal Design
- Fully Assembled and Tested

## Quick Start

## Required Equipment

- MAX25512B EV kit
- 3V to 36V, 10A DC power supply
- Two digital voltmeters (DVMs)
- Four series-connected HB LED strings (9 LEDs each) rated to no less than 120mA
- Current probe to measure the HB LED current
- MINIQUSB+ interface board with USB cable
- Windows-compatible PC with a spare USB port

Note: In the following sections, software-related items are identified by bolding. Text in bold refers to items directly from  the  EV  kit  software.  Text  in bold  and  underlined refers to items from the Windows operating system.

## Procedure

The EV kit is fully assembled and tested. Use the following steps below to verify board operation.

## Caution:  Do  not  turn  on  the  power  supply  until  all connections are completed.

- 1) Install the EV kit software (GUI) on your PC by running the MAX25512BGUISetupV10.exe program. The EV kit software application will be installed together with the required MINIQUSB+ drivers.
- 2) Verify  that  jumper  J21  is  closed  (2.2MHz  switching frequency selected).
- 3) Verify  that  jumper  J1  is  closed  (DS1  green  LED connected).
- 4) Verify that jumpers J23 and J27 have shunts installed across  pins  1-2  and  2-3,  respectively  (5V  external regulator enabled).
- 5) Verify that jumpers J10 and J20 have shunts installed across  pins  12  (IC's  RSDT  and  TEMP  pins  both connected to V18).
- 6) Verify  that  jumper  J17  is  closed  (FAULT  signaling through DS2 red LED enabled).
- 7) Verify  that  a  shunt  is  installed  across  pins  1-2  on jumper J2 (device enabled).
- 8) Verify  that  a  shunt  is  installed  across  pins  1-3  on jumper JMP1 (100mA current per channel selected).
- 9) Verify  that  jumpers  JMP3,  JMP6,  JMP7,  and  JMP9 have shunts installed across pins 1-2 (bleed resistors connected, all current sinks enabled).
- 10) Connect the MINIQUSB+ interface board's P3 header to the J24 header on the EV kit.
- 11) Connect the positive terminal of the power supply to the IN PCB pad. Connect the negative terminal of the power supply to a PGND PCB pad.
- 12) Connect  a  DVM  across  the  OUT1  and  GND  PCB pads.
- 13) Connect  the  four  LED  strings  from  BOOST  to  the OUT1, OUT2, OUT3, and OUT4 PCB pads.
- 14) Clip the current probe across the channel 1 HB LED+ wire to measure the LED current.
- 15) Turn on the power supply and set it to 12V. The green LED (DS1) should be on at this point.
- 16) Launch the EV kit software application.
- 17) From  the  EV  kit  software  toolbar,  select Device  → Scan for  Address .  The  GUI  scans  the  I 2 C  bus  for available target addresses on the bus and selects the first one (in this case, the MAX25512B I 2 C address). Press OK once  the  MAX25512B  I 2 C  address  has been found.
- 18) Verify that the status bar in the bottom-right corner of the  GUI  displays EV  Kit:  Connected ,  as  shown  in Figure 1 .
- 19) Check ENA to  activate  the  driver  in  the 0x02 ISET register group box.
- 20) Measure the voltage from each of the OUT\_ PCB pads to PGND  and  verify  that the lowest voltage is approximately 0.7V.
- 21) Measure the LED current using the current probe and verify all channels.
- 22) For more details on how to use the GUI and all the features available, click on the GUI Help menu item.

## MAX25112B EV Kit Photo

<!-- image -->

## MAX25112B EV Kit GUI

Figure 1. MAX25512B EV Kit Software (GUI) Main Window

<!-- image -->

## Detailed Description of Hardware

The MAX25512B EV kit demonstrates the MAX25512B HB LED driver with an integrated step-up DC-DC preregulator followed by four linear current sinks to drive up to four strings of LEDs. The preregulator switches at 2.2MHz (or at 400kHz) and  operates  as  a  current-mode-controlled  regulator,  providing  up  to  480mA  for  the  linear  current  sinks  as  well  as overvoltage  protection.  The  cycle-by-cycle  current  limit  is  internally  fixed  at  5.3A,  while  resistors  R4  and  R5  set  the overvoltage protection voltage to 35V. The preregulator power section consists of inductor L2 and switching diode D1. The EV kit circuit operates from a 3V DC supply voltage up to the HB LED forward string voltage. The circuit handles load-dump conditions up to 40V.

The EV kit circuit demonstrates ultra-low shutdown current when the EN pin of the device is pulled to ground by shorting the EN PCB pad to ground. Each of the four linear current sinks (OUT1 -OUT4) is capable of operating up to 40V, sinking up to 120mA per channel.

Each of the four chan nels' linear current sinks is configurable for 120mA, 100mA, 50mA, or 20mA, or can be disabled independently either by acting on 0x0F DISABLE register group box or by acting on jumpers JMP3, JMP6, JMP7, and JMP9 which are used to disable outputs selectively when the HB LED string is not connected. The EV kit features PCB pads to facilitate connecting HB LED strings for evaluation. The BOOST PCB pads provide connections for connecting each HB LED string's anode to the DC -DC preregulator output. The OUT1 -OUT4 PCB pads provide connections for connecting each HB LED string's cathode to the respective current sink. Capacitors C18, C23, C24, and C25 are optional and can be included on the design to prevent oscillations and  provide  stability  when  using  long,  untwisted  HB LED connecting cables during lab evaluation. These capacitors are not required if the connection between the LED driver and the HB LEDs is a low-inductance connection.

A DIM PCB pad is provided for using a digital PWM signal to control the brightness of the HB LEDs. Test points are also provided for easy access to the device's V18 regulator output as well as the IN and NGATE pins and the NTC sensor nongrounded terminal.

## SDA and SCL Voltages

The SDA and SCL voltage supplies can be selected between the VCC\_EXT voltage and the fixed 3.3V provided by the MINIQUSB+. Alternatively, the user can force an external voltage as digital reference (see Table 1 ).

Table 1. SDA and SCL Supply (J26 and J30-J31)

| SHUNT POSITION | SHUNT POSITION | SHUNT POSITION | SDA AND SCL SUPPLY |
| - | - | - | - |
| J26 | J30 | J31 | SDA AND SCL SUPPLY |
| Open* | Open* | Open* | 3.3V (with MINIQUSB+ connected) |
| Open | Closed | Closed | VCC_EXT |
| 1-External SDA 2-External SCL 3-External GND | Open | Open | Externally provided |

*Default position.

## Power LED Enable

A green LED (DS1) is used to indicate that the EV kit is powered on. The LED can be disconnected from the power supply, allowing precise current-consumption evaluation. See Table 2 for shunt positions.

## Table 2. DS1 Enable (J1)

| SHUNT POSITION | DS1 POWER LED |
| - | - |
| Closed* | Connected |
| Open | Disconnected |

## Enable (EN)

The EV kit features an enable input that can be used to enable/disable the device and place it in shutdown mode. To enable the EV kit whenever power is applied to IN, place the jumper across pins 1-2 on jumper J2. To enable the EV kit using an external enable signal, place the jumper across pins 2-3 on J2 and apply a logic signal on the EV kit EN PCB

input pad. A 1MΩ pull -down resistor on the EV kit pulls the EN input to ground in the event that J2 is left open or the EN signal is high impedance. Refer to the Enable section in the MAX25512B IC data sheet for additional information. See Table 3 for J2 jumper settings.

## Table 3. Enable (J2)

| SHUNT POSITION | EN PIN | EV KIT OPERATION |
| - | - | - |
| 1-2* | Connected to IN | Enabled when IN is powered |
| 2-3 | Connected to EN PCB pad | Enabled/disabled by signal on EN PCB pad |

## Logic Supply (VCC\_EXT)

VCC\_EXT voltage must be provided to ensure proper operation of device's DIM and FLTB pins. (SDA and SCL pins can also be optionally pulled up to the same voltage.) If enabled through J23 and J27 jumpers, an on-board linear regulator generates a fixed 5V to pull up the above-mentioned pins. Alternatively, an external logic supply can be used. See Table 4 for J23 and J27 jumper settings.

Table 4. VCC\_EXT Generation (J23 and J27)

| SHUNT POSITION | SHUNT POSITION | VCC_EXT SUPPLY |
| - | - | - |
| J23 | J27 |  |
| 1-2* | 2-3* | 5V (provided by on-board regulator) |
| 2-3 | 1-2 | Externally provided |

## Switching Frequency

Jumper J21 is used to set the switching frequency of the MAX25512B to either 2.2MHz or 400kHz. When J21 is closed, the switching frequency is set to 2.2MHz. When J21 is open, the switching frequency is nominally 400kHz.

The EV kit is optimized for 2.2MHz switching operation by default. When selecting a switching frequency of 400kHz, L2 should be changed to 22µH to maintain acceptable efficiency. Other component value adjustments may be needed.

The spread-spectrum feature can be enabled/disabled by checking/unchecking SS\_OFF in the 0x0E SETTING register group box. It is also possible to select the amount of spread by checking (±4%)/unchecking (±6%) SSL in  the 0x0E SETTING register group box.

Note: To change the amount of spread, spread spectrum must be first disabled by checking SS\_OFF . After the amount of spread has been selected, spread spectrum can be reenabled by unchecking SS\_OFF .

Refer to the Oscillator Frequency/External Synchronization and Spread Spectrum sections in the MAX25512B IC data sheet for more information. See Table 5 for J21 jumper settings.

## Table 5. Switching Frequency (J21)

| SHUNT POSITION | RT PIN | EV KIT OPERATION |
| - | - | - |
| Closed* | RT connected to GND through 64.9k Ω // 14.3k Ω resistor | 2.2MHz switching frequency |
| Open | RT connected to GND through 64.9k Ω resistor | 400kHz switching frequency |

*Default position.

## HB LED Current

The EV kit features jumper JMP1 to configure the device's current sinks on all four channels. Place a shunt on JMP1 to configure the current-sink limits according to Table 6 .

To reconfigure the circuit for another current-sink threshold, replace resistor R28, leave JMP1 open, and use the following equation to calculate a new value for the desired current:

where ILED is the desired HB LED current per string (in amperes) and R28 is the new resistor value (in ohms) for obtaining the desired HB LED current. If the HB LED current is reconfigured to a different value, other components on the EV kit may need to be modified. Refer to the MAX25512B IC data sheet to calculate other component values.

Table 6. LED Current (JMP1)

| SHUNT POSITION | ISET RESISTOR SETTING | LED CURRENT SINK SETTING |
| - | - | - |
| 1-3* | 75k Ω // 18.7k Ω | 100mA |
| 1-2 | 75k Ω // 15k Ω | 120mA |
| 1-4 | 75k Ω // 49.9k Ω | 50mA |
| Open | 75k Ω | 20mA |

Figure 2. *Default position .

## 1-Channel, 4 Current-Sink Disabling

The EV kit features jumpers JMP3, JMP6, JMP7, and JMP9, which are used to put each OUT\_ current sink in one of three operating states:

- Normal operation; i.e., OUT\_ connected to the corresponding ring on the board edge and LEDs connected from there to the preregulator output VOUT
- OUT\_ connected through a 10kΩ resistor to GND and thus disabled
- OUT\_ shorted to GND, used to test fault detection

To disable a channel, install a jumper in the channel's res pective jumper across pins 1-3, connecting the OUT\_ to ground through a 10kΩ resistor. See Table 7 for jumper settings. The 100kΩ bleed resistors are installed to prevent the OUT\_ leakage current from dimly turning on large LED strings even when the DIM signal is low. Note that each channel can be alternatively disabled through I 2 C by acting on 0x0F DISABLE register group box.

Table 7. Selecting OUT\_ Channels Operating State (JMP3, JMP6, JMP7, and JMP9)

| OUT_ | JUMPER | SHUNT POSITION | CHANNEL OPERATION |
| - | - | - | - |
| OUT1 | JMP9 | 1-2* | Channel 1 operational; connect an HB LED string** between VOUT and OUT1. Bleed resistor connected. |
| OUT1 | JMP9 | 1-3*** | Channel 1 not used. OUT1 current sink disabled. |
| OUT1 | JMP9 | 1-4 | Channel 1 shorted to GND to simulate a fault. |
| OUT2 | JMP7 | 1-2* | Channel 2 operational; connect an HB LED string** between VOUT and OUT2. Bleed resistor connected. |
| OUT2 | JMP7 | 1-3*** | Channel 2 not used. OUT2 current sink disabled. |
| OUT2 | JMP7 | 1-4 | Channel 2 shorted to GND to simulate a fault. |
| OUT3 | JMP6 | 1-2* | Channel 3 operational; connect an HB LED string** between VOUT and OUT3. Bleed resistor connected. |
| OUT3 | JMP6 | 1-3*** | Channel 3 not used. OUT3 current sink disabled. |
| OUT3 | JMP6 | 1-4 | Channel 3 shorted to GND to simulate a fault. |
| OUT4 | JMP3 | 1-2* | Channel 4 operational; connect an HB LED string** between VOUT and OUT4. Bleed resistor connected. |
| OUT4 | JMP3 | 1-3*** | Channel 4 not used. OUT4 current sink disabled. |
| OUT4 | JMP3 | 1-4 | Channel 4 shorted to GND to simulate a fault. |

## HB LED Digital Dimming Control

The EV kit features a DIM PCB input pad for connecting an external digital PWM signal. LED current can also be linearly varied either between 100% and 0% by acting on the ADIM slider bar or between 100% and 37% by acting on the ICAL slider bar.

Apply a digital PWM signal with a 0.4V logic-low level (or less) and 1.6V logic-high level (or greater). The DIM signal frequency should be at least 100Hz. To adjust the HB LED brightness either through PWM dimming or through analog dimming, vary the relevant signal duty cycle from 0% to 100% and maintain a minimum PWM pulse width of 300ns. Apply the digital PWM signal to the DIM PCB pad.

PWM dimming can also be performed by programming the desired dimming level through I 2 C. External dimming is enabled by default at each device's power up. To disable it, first uncheck DIM\_EXT in the 0x03 IMODE register group box, then select one of the available dimming frequencies in the FPWM section contained in the 0x0E SETTING register group box. Individual channel brightness levels can finally be selected by acting on the TON1 -TON4 slider bars.

Note: To ensure that correct brightness levels are selected in internal dimming mode, each TON\_ slider bar must be zeroed at each device's power up.

For additional information on the device's digital dimming feature, refer to the Dimming section in the MAX25512B IC data sheet.

## Hybrid Dimming Operation

The hybrid dimming feature can be used both with external and internal dimming. The device will determine whether the LED current is to be dimmed by reducing the LED current or by chopping the LED current  (depending on the hybrid dimming threshold set in the HDIM\_THR section contained in the 0x03 IMODE register group box). To enable the hybrid dimming feature, check HDIM in the 0x03 IMODE register group box.

For additional information on the device's hybrid dimming feature, refer to the Hybrid Dimming section in the MAX25512B IC data sheet.

## Phase-Shift Operation

The EV kit demonstrates the phase-shifting feature of the IC. When MAX25512B is used on the EV kit, phase-shift is enabled by default at each device's power up. To disable it, uncheck PSEN in the 0x02 ISET register group box. This operation must be always performed before enabling any LED string.

When phase shifting is enabled, each current sink's turn -on is separated by 360º/n, where n is the number of enabled strings. When phase shifting is disabled, the dimming of each string is controlled by the DIM input (or by the FPWM and TON\_ settings if internal dimming is enabled), and all current sinks turn on and off at the same time.

## LED Current Foldback Option

The EV kit demonstrates the temperature-foldback feature of the IC. A shunt on jumper J20 allows to connect the device's TEMP pin to an NTC sensor (NTCLE100E3103G or a similar NTC device) through R46 resistor according to Table 8 . The selected NTC sensor can be installed on the EV kit using the J22 pins.

When the NTC senses a temperature higher than a limit value (set by R47), the LED current will be linearly reduced with increasing temperature down to 20% of its initial value. Temperature values which would result in a LED current lower than 20% of its initial value will cause the complete turning off of the current sinks.

For additional information on the device's temperature foldback operation, refer to the Temperature Foldback section in the MAX25512B IC data sheet.

## Table 8. TEMP Pin Connection (J20)

| SHUNT POSITION | TEMP PIN | EV KIT OPERATION |
| - | - | - |
| 1-2* | TEMP connected to NTC through 2k Ω resistor | Temperature foldback disabled |
| 2-3 | TEMP connected to V18 | Temperature foldback enabled |

*Default position.

## Fault-Indicator Output ( FLT )

The EV kit features the device's open -drain FLT output. The FLT signal is pulled up to VCC\_EXT by resistor R48. FLT goes  low  when  an  open-LED  or  shorted-LED  string  is  detected,  during  thermal  warning/shutdown  or  during  boost undervoltage/overvoltage events. Keep jumper J17 closed to allow DS2 red LED enabling in case FLT goes low. For additional information on the FLT signal, refer to the Fault Protection section in the MAX25512B IC data sheet.

## Shorted-LED Detection and Protection

The short-LED threshold can be set through I 2 C in the SLDET section contained in the 0x0E SETTING register group box. A shorted LED is detected when the following condition is satisfied:

VOUT\_1-4  &gt; V SLDET

Alternatively, the short-LED threshold can be programmed through the RSDT input. R18 and R19 form a resistor-divider from V18 to RSDT to GND. A shorted LED is detected when the following condition is satisfied:

VOUT\_1-4  &gt; 12 x V RSDT

When the short-LED threshold is reached, the affected current sink is disabled to reduce excess power dissipation and the FLT indicator asserts low. The short-LED detection feature is regulated through jumper J10. See Table 9 for jumper settings.

## Table 9. Short-LED Detection (J10)

| SHUNT POSITION | RSDT PIN | EV KIT OPERATION |
| - | - | - |
| 1-2* | Connected to V18 | Short-LED detection regulated through I 2 C |
| 2-3 | Connected to R18/R19 resistor-divider | Short-LED detection regulated through resistor-divider |

*Default position.

## Overvoltage Detection and Protection

The  resistors  (R4  and  R5)  connected  to  BSTMON  are  configured  for  a  VOUT\_OVP  of  35V,  which  then  equals  the maximum converter output (VOUT) voltage. During an open-LED string condition, the converter output ramps up to the output  overvoltage  threshold.  Capacitor  C3  can  be  added  to  provide  noise  filtering  to  the  overvoltage  signal.  To reconfigure the circuit for a different voltage, replace resistor R4 with a different value using the following equation:

R4 = [(V OUT\_OVP  / 0.95) - 1] x R5

where R5 is 10kΩ, VOUT\_OVP is the overvoltage -protection threshold desired, and R4 is the new resistor value for obtaining the desired overvoltage protection. Refer to the Open-LED Management and Overvoltage Protection section in the MAX25512B IC data sheet for additional information.

## Fading Function

The fading option feature can be enabled for all dimming conditions (external or internal, with or without hybrid dimming) by checking FADE\_IN\_OUT in the 0x10 FADING register group box. With fading enabled, any dimming duty cycle change is applied incrementally, following an exponential increase/decrease with a gain of 6.25% (or 12.5% if FADE\_GAIN is checked) per dimming cycle sequence.

Depending on the value set in the TDIM section, the user is also able to set a delay, after which each duty cycle update will be carried out. The fading duty cycle update occurs every 2 TDIM  dimming cycles, where 2 TDIM  can be equal to one of the following values: 1, 2, 4, 8, 16, or 32.

Refer  to  the Automatic  Fade-In/Fade-Out  During  Dimming section  in  the  MAX25512B  IC  data  sheet  for  additional information.

## Ordering Information

| PART | TYPE |
| - | - |
| MAX25512BEVKIT# | EV Kit |

#Denotes RoHS-compliant.

## MAX25512B EV Kit Bill of Materials

| PART | DNI | MFG PART # | QTY | DESCRIPTION |
| - | - | - | - | - |
| BOOST, BOOST1, DIM, EN, EXT_LOGIC, FLT, GND, GND1-GND3, IN, OUT1- OUT4, PGND, PGND1, PGND2, SCL, SDA, SYNC, VTEMP | - | 9020 BUSS | 22 | EVK KIT PARTS; MAXIM PAD; WIRE; NATURAL; SOLID; WEICO WIRE; SOFT DRAWN BUS TYPE- S; 20AWG |
| C2, C6, C16, C21 | - | UMK107BJ105KA; C1608X5R1H105K080AB; CL10A105KB8NNN; GRM188R61H105KAAL; UMK107ABJ105KAH | 4 | CAP; SMT (0603); 1UF; 10%; 50V; X5R; CERAMIC |
| C4 | - | C1608X7S2A104K080AB | 1 | CAP; SMT (0603); 0.1UF; 10%; 100V; X7S; CERAMIC |
| C5, C26 | - | C1210C475K5RAC; GRM32ER71H475KA88; CNC6P1X7R1H475K250AE; CL32B475KBUYNN | 2 | CAP; SMT (1210); 4.7UF; 10%; 50V; X7R; CERAMIC |
| C9, C10 | - | EEE-TG1H470UP | 2 | CAP; SMT (CASE_F); 47UF; 20%; 50V; ALUMINUM-ELECTROLYTIC |
| C11 | - | GCM188R71H332KA37 | 1 | CAP; SMT (0603); 3300PF; 10%; 50V; X7R; CERAMIC |
| C14 | - | C0603C105K4RAC; C1608X7R1C105K080AC; EMK107B7105KA; CGA3E1X7R1C105K080AC; 0603YC105KAT2A; 0603B105K160X | 1 | CAP; SMT (0603); 1UF; 10%; 16V; X7R; CERAMIC |
| C17 | - | GRM32ER71H106KA12; CL32B106KBJNNN; UMJ325KB7106KMH; 12105C106K4Z2A; C3225X7R1H106K250AC | 1 | CAP; SMT (1210); 10UF; 10%; 50V; X7R; CERAMIC |
| C19 | - | CGA2B3X7R1H104K050BB; GCM155R71H104KE02; CGA2B3X7R1H104K050BE | 1 | CAP; SMT (0402); 0.1UF; 10%; 50V; X7R; CERAMIC |
| C20 | - | GRM188R71C683KA01 | 1 | CAP; SMT (0603); 0.068UF; 10%; 16V; X7R; CERAMIC |
| C22 | - | GRM1885C1H102JA01; C1608C0G1H102J080AA; GCM1885C1H102JA16 | 1 | CAP; SMT (0603); 1000PF; 5%; 50V; C0G; CERAMIC |
| C27 | - | TMK212AB7475K; C2012X7R1E475K125AB; GRM21BZ71E475KE15 | 1 | CAP; SMT (0805); 4.7UF; 10%; 25V; X7R; CERAMIC |
| C28 | - | C0603H101J5GAC | 1 | CAP; SMT (0603); 100PF; 5%; 50V; C0G; CERAMIC |
| C31 | - | C0603C100K1GAC | 1 | CAP; SMT (0603); 10PF; 10%; 100V; C0G; CERAMIC |
| C33 | - | GRM033C71C104KE14 | 1 | CAP; SMT (0201); 0.1UF; 10%; 16V; X7S; CERAMIC |
| C34, C38, C40 | - | GCJ188R71H104KA12; GCM188R71H104K; CGA3E2X7R1H104K080AA; CGA3E2X7R1H104K080AD; CL10B104KB8WPN | 3 | CAP; SMT (0603); 0.1UF; 10%; 50V; X7R; CERAMIC |
| C226 | - | C2012X7R1H225K125AC | 1 | CAP; SMT (0805); 2.2UF; 10%; 50V; X7R; CERAMIC |
| D1 | - | B540CQ-13-F | 1 | DIODE; SCH; SMC; PIV=40V; IF=5A |
| D3 | - | CMPD914E | 1 | DIODE; SWT; SMT (SOT23-3); PIV=150V; IF=0.1A |

| D4 | - | B160B-13-F | 1 | DIODE; SCH; SMB (DO-214AA); PIV=60V; IF=1A |
| - | - | - | - | - |
| DS1 | - | LGL29K-F2J1-24-Z | 1 | DIODE; LED; SMARTLED; GREEN; SMT; PIV=1.7V; IF=0.02A |
| DS2 | - | LS L29K-G1J2-1-Z | 1 | DIODE; LED; SMART; RED; SMT (0603); PIV=1.8V; IF=0.02A; -40 DEGC TO +100 DEGC |
| INPUT, NGATE, NTC, TP1, TP2, V18 | - | 5011 | 6 | TEST POINT; PIN DIA=0.125IN; TOTAL LENGTH=0.445IN; BOARD HOLE=0.063IN; BLACK; PHOSPHOR BRONZE WIRE SILVER PLATE FINISH; |
| J1, J17, J21, J22, J30, J31 | - | PBC02SAAN | 6 | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT; 2PINS |
| J2, J10, J20, J23, J26, J27 | - | PEC03SAAN | 6 | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT; 3PINS |
| J24 | - | 803-87-020-20-001101 | 1 | EVKIT PART-CONNECTOR; FEMALE; TH; DOUBLE ROW; 2.54MM; RIGHT ANGLE SOLDER TAIL; MATING PIN DIA 0.76MM; RIGHT ANGLE; 20PINS; |
| J25 | - | HTSW-112-11-G-S-RA | 1 | CONNECTOR; MALE; THROUGH HOLE; SQUARE POST HEADER; RIGHT ANGLE; 12PINS ; |
| JMP1, JMP3, JMP6, JMP7, JMP9 | - | PEC04SAAN | 5 | CONNECTOR; MALE; THROUGH HOLE; BREAKAWAY; STRAIGHT; 4PINS |
| L1 | - | XAL4020-601ME | 1 | INDUCTOR; SMT; CORE MATERIAL= COMPOSITE; 0.60UH; TOL=+/-20%; 11.7A |
| L2 | - | MSS1278-103ML | 1 | INDUCTOR; SMT; FERRITE CORE; 10UH; TOL=+/-20%; 5.7A |
| Q1 | - | NVMFS5C677NLT1G | 1 | TRAN; NCH; POWER MOSFET; SO-8FL; PD-(3.5W); I-(36A); V- (60V) |
| Q2 | - | SI1317DL-T1-GE3 | 1 | TRAN; P-CHANNEL 20V (D-S) MOSFET; PCH; SOT-323; PD- (0.5W); I-(-1.4A); V-(-20V) |
| Q3 | - | MMBT3904LT3G | 1 | TRANSISTOR, NPN, SOT-23, PD=0.225W, IC=0.2A, VCEO=40V |
| R2 | - | CRCW06033K00FK; ERJ-3EKF3001 | 1 | RES; SMT (0603); 3K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R3 | - | CRCW08050000ZS; RC2012J000 | 1 | RES; SMT (0805); 0; JUMPER; JUMPER; 0.1250W |
| R4 | - | RG2012N-364-W | 1 | RES; SMT (0805); 360K; 0.05%; +/- 10PPM/DEGC; 0.1250W |
| R5 | - | TNPW080510K0BE; ERA-6YEB103V | 1 | RES; SMT (0805); 10K; 0.10%; +/- 25PPM/DEGK; 0.1250W |
| R6 | - | 301-10K-RC | 1 | RES; SMT (0603); 10K; 5%; +/- 200PPM/DEGC; 0.0630W |
| R9 | - | CRCW06031M00FK; MCR03EZPFX1004 | 1 | RES; SMT (0603); 1M; 1%; +/- 100PPM/DEGC; 0.1000W |
| R11 | - | LRC-LRZ2010LF-R000 | 1 | RES; SMT (2010); 0; JUMPER; CURRENT SENSE |

| R18 | - | ERJ-3EKF1692; RC0603FR-0716K9 | 1 | RES; SMT (0603); 16.9K; 1%; +/- 100PPM/DEGC; 0.1000W |
| - | - | - | - | - |
| R19, R27, R29, R36, R38, R41, R45, R48 | - | CHPHT0603K1002FGT | 8 | RES; SMT (0603); 10K; 1%; +/- 100PPM/DEGC; 0.0125W |
| R23, R34, R37, R43 | - | CRCW0603100KFK; RC0603FR-07100KL; RC0603FR-13100KL; ERJ-3EKF1003; AC0603FR- 07100KL | 4 | RES; SMT (0603); 100K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R26 | - | CRCW060310R0FK; MCR03EZPFX10R0; ERJ- 3EKF10R0 | 1 | RES; SMT (0603); 10; 1%; +/- 100PPM/DEGC; 0.1000W |
| R28 | - | TNPW060375K0BE; 2312-201-77503 | 1 | RES; SMT (0603); 75K; 0.10%; +/- 100PPM/DEGC; 0.1000W |
| R30 | - | CRCW060315K0FK | 1 | RES; SMT (0603); 15K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R31, R54, R57, R60, R61, R66-R69, R76 | - | CRCW06030000Z0 | 10 | RES; SMT (0603); 0; JUMPER; JUMPER; 0.1000W |
| R32 | - | ERJ-3EKF1872; CRCW060318K7FK | 1 | RES; SMT (0603); 18.7K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R33 | - | WFMB2010R0500F | 1 | RES; SMT (2010); 0.05; 1%; +/- 50PPM/DEGC; 2W |
| R40 | - | CRCW060349K9FK; ERJ-3EKF4992 | 1 | RES; SMT (0603); 49.9K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R46 | - | RNCP0603FTD2K00 | 1 | RES; SMT (0603); 2K; 1%; +/- 100PPM/DEGC; 0.1250W |
| R47 | - | ERJ-3EKF1402; CRCW060314K0FK; AC0603FR- 0714KL | 1 | RES; SMT (0603); 14K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R49 | - | ERA-3ARB102 | 1 | RES; SMT (0603); 1K; 0.10%; +/- 10PPM/DEGC; 0.1000W |
| R51 | - | ERJ-3EKF1432 | 1 | RES; SMT (0603); 14.3K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R52 | - | ERJ-3EKF6492 | 1 | RES; SMT (0603); 64.9K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R53 | - | ERA-3AEB104; AT0603BRD07100KL | 1 | RES; SMT (0603); 100K; 0.10%; +/- 25PPM/DEGC; 0.1000W |
| R55 | - | CRCW06032K0FK; ERJ-3EKF2001; RC0603FR- 072KL; CRCW06032K00FK | 1 | RES; SMT (0603); 2K; 1%; +/- 100PPM/DEGC; 0.1000W |
| R62, R63 | - | TNPW06031K50BE; ERA-3YEB152V | 2 | RES; SMT (0603); 1.5K; 0.10%; +/- 25PPM/DEGK; 0.1000W |
| SPACER1-SPACER4 | - | 9032 | 4 | MACHINE FABRICATED; ROUND- THRU HOLE SPACER; NO THREAD; M3.5; 5/8IN; NYLON |
| U1 | - | MAX16910CASA8/V+ | 1 | IC; VREG; EXPOSED PAD 0.2A, AUTOMOTIVE, ULTRA-LOW QUIESCENT CURRENT, LINEAR REGULATOR; NSOIC8 150MIL |
| U2 | - | MAX25512BATGA/V+ | 1 | EVKIT PART - IC; MAX25512; 4- CHANNEL LOW-VOLTAGE 120MA WHITE LED BACKLIGHT DRIVER WITH INTEGRATED BOOST CONVERTER; PACKAGE OUTLINE NUMBER: 21-0139; LAND PATTERN NUMBER: 90- 0022; PACKAGE CODE: T2044 |
| PCB | - | MAX25512B | 1 | PCB:MAX25512B |
| C3, C39, C50, C18, C23-C25 | DNI | N/A | 0 | CAPACITOR; SMT (0603); OPEN; FORMFACTOR |

| C7, C8 | DNI | C1210C475K5RAC; GRM32ER71H475KA88; CNC6P1X7R1H475K250AE; CL32B475KBUYNN | 0 | CAP; SMT (1210); 4.7UF; 10%; 50V; X7R; CERAMIC |
| - | - | - | - | - |
| C15, C30, C32 | DNI | C2012X7R1H225K125AC | 0 | CAP; SMT (0805); 2.2UF; 10%; 50V; X7R; CERAMIC |
| C35 | DNI | N/A | 0 | CAPACITOR; SMT (0805); OPEN; FORMFACTOR |
| C41 | DNI | GRM1885C1H102JA01; C1608C0G1H102J080AA; GCM1885C1H102JA16 | 0 | CAP; SMT (0603); 1000PF; 5%; 50V; C0G; CERAMIC |
| C42-C49 | DNI | GRM1885C1H102FA01 | 0 | CAP; SMT (0603); 1000PF; 1%; 50V; C0G; CERAMIC |
| R1 | DNI | LRC-LRZ2010LF-R000 | 0 | RES; SMT (2010); 0; JUMPER; CURRENT SENSE |
| R7 | DNI | CRCW060347K0FKEAHP | 0 | RES; SMT (0603); 47K; 1%; +/- 100PPM/DEGC; 0.2500W |
| R58 | DNI | N/A | 0 | RESISTOR; 0805; OPEN; FORMFACTOR |
| R70 | DNI | CRCW06031M00FK; MCR03EZPFX1004 | 0 | RES; SMT (0603); 1M; 1%; +/- 100PPM/DEGC; 0.1000W |
| R72-R75 | DNI | CRCW060347R0FK | 0 | RES; SMT (0603); 47; 1%; +/- 100PPM/DEGC; 0.1000W |

## MAX25512B EV Kit Schematic

<!-- image -->

## MAX25512B EV Kit Schematic (continued)

<!-- image -->

## MAX25512B EV Kit PCB Layout

<!-- image -->

MAX25512B EV Kit Component Placement Guide -Top Silkscreen

<!-- image -->

MAX25512B EV Kit PCB Layout -Layer 2

MAX25512B EV Kit PCB Layout -Top

<!-- image -->

MAX25512B EV Kit PCB Layout -Layer 3

<!-- image -->

## MAX25512B EV Kit PCB Layout (continued)

MAX25512B EV Kit PCB Layout -Bottom

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 6 /24 | Initial release | - |

## Notes

ALL INFORMATION  CONTAINED HEREIN IS PROVIDED "AS IS"" WITHOUT REPRESENTATION OR WARRANTY. NO RESPONSIBILITY IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY RESULT FROM ITS USE. SPECIFICATIONS ARE SUBJECT TO CHANGE WITHOUT NOTICE. NO LICENCE, EITHER EXPRESSED OR  IMPLIED,  IS  GRANTED  UNDER  ANY  ADI  PATENT  RIGHT,  COPYRIGHT,  MASK  WORK  RIGHT,  OR  ANY  OTHER  ADI  INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS WHICH ADI PRODUCTS ALL INFORMATION CONTAINED HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS  OR  SERVICES  ARE  USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS.