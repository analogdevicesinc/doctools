<!-- lastmod 2026-03-16 -->
<!-- image -->

## TMC5262-EVKIT

Evaluation Kit for TMC5262 -A Fully-Integrated Smart Stepper Motor Driver/Controller

## General Description

The TMC5262-EVKIT includes the TMC5262-EVAL board together  with  the  Eselsbruecke  and  Landungsbruecke interface  boards  as  part  of  the  ADI  Trinamic ™ TMCL ecosystem.

The TMC5262 is  a  smart,  high-performance,  single-axis 2-phase stepper motor controller and driver IC designed for  NEMA  17,  NEMA  23,  and  NEMA  24  stepper  motor applications.  The  TMC5262  features  two  fully-integrated 65V  H-bridges  rated  for  up  to  4.25A RMS   (6A FS )  motor current  and  lossless  integrated  current  sensing  (ICS), eliminating the need for external MOSFETs and currentsense resistors.

The  integrated  position  and  velocity  controller,  together with the flexible EightPoint ramp generator, automatically positions the motor and minimizes jerk in motion profiles. Advanced motion control technologies such as StealthChop+ ™ ,  StallGuard+ ™ ,  CoolStep+ ™ ,  µDcStep, SpreadCycle,  StallGuard2 ™ and  CoolStep ™ ,  combined with  256-microsteps  operation,  further  improve  motion quality, efficiency, and motor performance.

The device supports SPI, STEP/DIR, incremental encoder, and reference switch interfaces, while extensive diagnostic, monitoring, and protection functions, including real-time  on-chip  scope  interface  (RT-OCSI),  simplify system development and debugging.

The  TMC5262-EVAL  board  enables  evaluation  of  the TMC5262 using TMCL-IDE or  the  PyTrinamic ™ Python package.

## Evaluation Kit Photo

## Features and Benefits

- Highly Integrated 2-Phase Stepper Motor Driver SoC
- 4.5V to 65V DC Voltage Range
- Up to 4.25A RMS  and 6A FS  Current Capability
- Integrated 65V H-Bridges with low RDS (ON) (HS + LS): 0.08Ω (typ) (T A = 25°C)
- Integrated Lossless Current Sensing (ICS)
- Advanced Motion and Motor Control
- EightPoint Ramp for Minimized-Jerk Motion
- 256-Microsteps
- StealthChop+, StallGuard+, CoolStep+, µDcStep
- SpreadCycle, StallGuard2, CoolStep
- Passive Braking and Freewheeling Modes
- Flexible Control and Feedback Interfaces
- SPI for Configuration, Control, and Diagnostics
- STEP/DIR and Incremental Encoder Interfaces
- Reference Switch Inputs
- Integrated Protection and Diagnostics
- RT-OCSI

## TMC5262-EVKIT Contents

| ITEM | DESCRIPTION |
| - | - |
| TMC5262-EVAL | TMC5262 Evaluation Board |
| Landungsbruecke | PC Interface Board |
| Eselsbruecke | Bridge Connection Board |

Ordering Information appears at end of user guide.

<!-- image -->

## Getting Started

## Required Items

- TMC5262-EVAL (included)
- Landungsbruecke board (included) with the latest TMC-EvalSystem firmware
- Eselsbruecke board (included)
- A compatible motor (for example, a Qmot stepper motor)
- Power supply (4.5V to 65V; power connector included in the kit)
- Cables to interface the motor, encoders, and the power supply
- USB-C data cable
- PC with the latest TMCL-IDE (the integrated development environment for ADI Trinamic ™ modules)
- TMC5262 data sheet \_

## Precautions

- Follow the safe electrostatic discharge (ESD) practices.
- Ensure the working area is nonconductive to prevent shorting of exposed pins on the underside of circuit boards.
- Do not exceed the board's maximum rated supply voltage.
- Do not connect or disconnect the motor while the board is powered.
- Make sure that the used board, cables, and motor are in a good state before using them.
- Ensure to use the appropriate protection while working with high voltages. In some countries, voltages higher than 50V are considered dangerous.
- Do not touch the power stage section of the board during operation as it can get hot.
- Do not touch the IC on the board.

## Connecting the Peripherals

To connect the peripherals and first power on, do the following steps:

1.  Unpack  the  Landungsbruecke,  Eselsbruecke,  and  TMC5262-EVAL  boards  and  inspect  each  board  for  shipping damage. The motor-output and power-supply connectors, along with pin-header jumpers are preinstalled.
2.  Interface  the  TMC5262-EVAL  with  the  Landungsbruecke  through  the  Eselsbruecke  bridge  board,  as  shown  in Evaluation Kit Photo . While connecting the boards, both the Landungsbruecke and the TMC5262-EVAL must not be powered. Make sure that every pin in the connector is connected to its corresponding header. The working area is nonconductive to prevent shorting of pins on the backside of the boards.
3. Plug the selected motor to connector J203, which is labelled as MOTOR on the board's silkscreen ( Figure 4 ). Observe the correct order of the motor phases.
4. (Optional)  Plug  the  ABN  Encoder  to  pin  header  J204,  which  is  labelled  as  ENCODER  on  the  board's  silkscreen ( Figure 4 ).
5.  Connect the Landungsbruecke board to the computer through a USB cable.
6. Plug the power supply cable to Connector J202, which is labelled as SUPPLY on the board's silkscreen ( Figure 4 ). Make sure that the power supply is off and the polarity of the cables is correct before plugging it to the board.

Note: Voltages above 50V are considered dangerous in some countries. Keep the work area clean and do not touch the board while powered on. Keep in mind that the power stage section of the board can get hot during operation.

The board is now ready to proceed to the next steps. Continue with the following section, but do not turn on the power supply yet.

## TMCL-IDE Quick Start

1.  Make sure the latest version of the TMCL-IDE is installed on the computer. The latest version can be downloaded from TMCL-IDE . Open the IDE, the board is detected automatically, and it appears in the Device tree , as shown in Figure 1 . If the board is not automatically detected, manually select it by following the steps shown in Figure 2 .
2.  Turn on the power supply now.
3.  A quick-start wizard is available for configuring StallGuard2, StealthChop+, or µStep. Click the entry shown in Figure 3 . The wizard provides an easy guide to set up the TMC5262 with the connected motor.
4.  Once the wizard launches, follow the steps provided.

Figure 1. TMCL-IDE Device Tree

<!-- image -->

Figure 2. TMCL-IDE, Manual Selection of a Board

<!-- image -->

Figure 3. TMCL-IDE Wizard Pool Selection

<!-- image -->

For further instructions and clarifications on how to use the IDE, see the TMCL-IDE Manual , which can be accessed by clicking Help on the menu bar.

<!-- image -->

## Detailed Hardware Description

When reviewing  this  section,  see  the Appendix ,  which  contains  the  TMC5262-EVAL  BOM,  schematics,  mechanical dimensions, and PCB layout.

## Component Placement Drawing

Figure 4. TMC5262-EVAL Component Placement and Silkscreen

<!-- image -->

## Onboard Connectors and Pin Headers

The TMC5262-EVAL has one power, one motor connector, and three pin headers. These can be found in the component placement drawing in Figure 4 and are described in detail in Table 1 .

Table 1. TMC5262-EVAL Available Connectors

| REF_DES | SILKSCREEN LABEL | CONNECTOR TYPE | DESCRIPTION |
| - | - | - | - |
| J201 |  | 2.54mm female pin header 22x2 (W+P 46-3492-44-3-00-10-PPTR) | Main IO connector to interface with the Landungsbruecke through the Eselsbruecke bridge board. A detailed view of this connector is given in Figure 5 . |
| J202 | SUPPLY | Terminal block 2 position (Molex 395221002) | Connector for the main power supply input. |
| J203 | MOTOR | Terminal block 4 position (Molex 395221004) | Connector for the A1, A2, B1 and B2 phases of the motor. |
| J301 | REF | 2.54mm pin header 4x1 | Connector for the reference switch inputs. This connector is referenced to V CC_IO and includes 4.7kΩ pull -up resistors on all its inputs. |
| J204 | ENCODER | 2.54mm pin header 5x1 | Connector for the ABN encoder. This connector is always referenced to 5V and includes 4.7kΩ pull -up resistors on all its inputs. The input signals get translated into the appropriate IO level. |
| J302 | DIAG | 2.54mm pin header 3x1 | Connector for DIAG output. |

## Additional Connectors

In addition to the connectors shown in Table 1, some unpopulated THM test points are available in the TMC5262-EVAL. See the component placement drawing in Figure 4 . The additional connectors are described in Table 2 .

Table 2. TMC5262-EVAL Additional Connectors

| REF_DES | SILKSCREEN LABEL | CONNECTOR TYPE | DESCRIPTION |
| - | - | - | - |
| PTH205 and PTH206 | + V M and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the main supply voltage and ground. |
| PTH207 and PTH208 | +5V_V M and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the 5V_V M line and ground. |
| PTH209 and PTH210 | +5V and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the 5V line and ground. |
| PTH211 and PTH212 | + V CC_IO and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the selected IO supply voltage and ground. |

<!-- image -->

## Landungsbruecke Connector

The Landungsbruecke connector section of the TMC5262-EVAL schematics is shown in Figure 5 . Level-shifted control signals are interfaced through the Landungsbruecke, (for example, the DRV\_ENN, SLEEPN, and CLK input pins). The UART and SPI communication signals are linked through this connector too.

Figure 5. TMC5262-EVAL Schematics Detail of the Landungsbruecke Connector

<!-- image -->

## VCC\_IO Selection

The TMC5262-EVAL includes the ability to select the input/output (IO) supply voltage to either 3.3V or 5V, which is accomplished by mounting a 0Ω resistor on R201 or R202. By default, the TMC5262 -EVAL R202 is connected to the 3.3V supply.

Using  a  3.3V  IO  supply  voltage  is  required  when  the  Landungsbruecke  board  is  employed  as  the  main  controller. However, if a 5V IO supply voltage is needed for a standalone operation without the Landungsbruecke board, simply unmount R202 and mount it back at R201. For reference, see Figure 6 and the TMC5262-EVAL design files.

Figure 6. TMC5262-EVAL Schematics Detail of the IO Supply Circuit

<!-- image -->

## Ordering Information

| PART | TYPE |
| - | - |
| TMC5262-EVKIT | Evaluation Kit |

## Appendix

## TMC5262-EVAL Bill of Materials

| ITEM | REF_DES | QTY | MFG PART # | MANUFACTURER | DESCRIPTION |
| - | - | - | - | - | - |
| 1 | C201, C202, C203 | 3 | EEU-FS1K271LB | Panasonic Corp. | Aluminum electrolytic capacitors, through hole, 270µF, 80V, 20% |
| 2 | C205, C213, C302, C308 | 4 | 0603ZD105KAT2A | AVX Corp. | Ceramic capacitors, SMD, 1µF, 10V, 10%, X5R, 0603 |
| 3 | C206 | 1 | CL10B475KQ8NQNC | Samsung Group | Ceramic capacitor, SMD, 4.7µF, 6.3V, 10%, X7R, 0603 |
| 4 | C207, C212, C307 | 3 | C0603C104K8RACAUTO | Kemet Corp. | Ceramic capacitors, SMD, 100nF, 10V, 10%, X7R, 0603 |
| 5 | C214, C215, C216 | 3 | 06035A150KAT2A | AVX Corp. | Ceramic capacitors, SMD, 15pF, 50V, 5%, C0G/NP0, 0603 |
| 6 | C301 | 1 | C0603C223K1RACTU | Kemet Corp. | Ceramic capacitor, SMD, 22nF, 100V, 10%, X7R, 0603 |
| 7 | C303, C304, C305, C306 | 4 | 08051C105K4T2A | AVX Corp. | Ceramic capacitors, SMD, 1µF, 100V, 10%, X7R, 0805 |
| 8 | C309 | 1 | CC0603KRX7R5BB225 | Yageo Corp. | Ceramic capacitor, SMD, 2.2µF, 6.3V, 10%, X7R, 0603 |
| 9 | D201 | 1 | SMBJ70A-13-F | Diodes Inc. | TVS diode, 113V breakdown voltage, 5.3A, DO-214AA |
| 10 | D301, D302 | 2 | BAT54A-7-F | Diodes Inc. | Schottky diodes array, series configuration, 30V, 0.2A, SOT-23-3 |
| 11 | J201 | 1 | 3492-44-3-00-10-PPTR | W+P Products Gmbh | Receptacle connector, vertical, shrouded, 44 positions, 2 rows, 2.54mm pitch, SMD |
| 12 | J202 | 1 | 395221002 | Molex | Header connector, right-angle, shrouded, 2 positions, 5.0mm pitch, through hole |
| 13 | J203 | 1 | 395221004 | Molex | Header connector, right-angle, shrouded, 4 positions, 5.0mm pitch, through hole |
| 14 | J204 | 1 | 087-1-005-S-XS0-1260 | Binder Group | Header connector, vertical, 5 positions, 2.54mm pitch, through hole |
| 15 | J301 | 1 | 087-1-004-0-S-XS0-1260 | Binder Group | Header connector, vertical, 4 positions, 2.54mm pitch, through hole |
| 16 | R202, R306, R307 | 3 | CR16-000-ZL | ASJ Components | Resistors, SMD, 0Ω, 0.1W, 0603 |
| 17 | R203, R204, R205, R301, R302, R303 | 6 | ERJ-3EKF4701V | Panasonic Corp. | Resistors, SMD, 4.7kΩ, 1%, 0.1W, 0603, automotive grade |
| 18 | R206, R207, R208 | 3 | ASC0603-1K0FT5 | TT Electronics PLC | Resistors, SMD, 1kΩ, 1%, 0.1W, 0603, automotive grade |
| 19 | R308 | 1 | CR16-1202-FK | ASJ Components | Resistor, SMD, 12kΩ, 1%, 0.1W, 0603 |
| 20 | U201 | 1 | ADP122AUJZ-3.3-R7 | Analog Devices, Inc. | IC, linear voltage regulator, fixed output, 3.3V, 300mA, TSOT-23-5 |
| 21 | U202 | 1 | AT25128B-SSHL-B | Microchip Technology Inc. | EEPROM memory, 128Kb, SPI interface, 20MHz, SO-8 |
| 22 | U203 | 1 | 74LVC3G17DC,125 | Nexperia | Noninverting buffer, 74LVC family, push- pull output, 5.5V, 3 channels, VSSOP-8 |
| 23 | U301 | 1 | TMC5262AFV+ | Analog Devices, Inc. | IC, 2-phase stepper motor driver, 4.5V to 65V supply, SPI interface, FCQFN-30 |
| 24 | Plug for J202 | 1 | 395200002 | Molex | Plug connector for J202, 2 positions, 5.0mm pitch, cable mount |
| 25 | Plug for J203 | 1 | 395200004 | Molex | Plug connector for J203, 4 positions, 5.0mm pitch, cable mount |

## TMC5262-EVAL Schematics

<!-- image -->

## TMC5262-EVAL Schematics (continued)

<!-- image -->

## TMC5262-EVAL Schematics (continued)

<!-- image -->

## TMC5262-EVAL Mechanical Dimensions

Figure 7. TMC5262-EVAL Mechanical Dimensions

<!-- image -->

## TMC5262-EVAL PCB Layout

Figure 8. TMC5262-EVAL Component Placement Guide -Top Silkscreen

<!-- image -->

Figure 9. TMC5262-EVAL Component Placement Guide -Bottom Silkscreen

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 10/25 | Initial release | - |
| 1 | 2/26 | Updated part to TMC5262-EVAL throughout document Corrected orderable part number to TMC5262-EVKIT Corrected reference to design files download in Detailed Description of Hardware | 1, 2, 5 - 8 2, 9, 11 - 13 5 |
| 2 | 10/26 | Updated the Document Title , General Description , Features and Benefits , and added the Evaluation Kit Photo sections. Updated the Required Items , Precautions , and Connecting the Peripherals, and TMCL- IDE Quick Start sub-sections in the Getting Started section. Updated Table 1 and Table 2 , Landungsbruecke Connector , and V CC_IO Selection sub sections in the Detailed Hardware Description section. Deleted the footnote in the Ordering Information section. Updated the TMC5262-EVAL Bill of Materials table in the Appendix section. Updated the heading from TMC2262-EVKIT Schematic to TMC5262-EVAL Schematics in the Appendix section. Added the TMC5262-EVAL Mechanical Dimensions in the Appendix section. Updated the heading from TMC2262-EVKIT PCB Layout to TMC5262-EVAL PCB Layout in the Appendix section. | 1 to 14 |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.