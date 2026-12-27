<!-- lastmod 2026-05-21 -->
<!-- image -->

## TMC2262-EVKIT

## Evaluation Kit for TMC2262 -A Fully-Integrated Smart Stepper Motor Driver

## General Description

The TMC2262-EVKIT includes the TMC2262-EVAL board together  with  the  Eselsbruecke  and  Landungsbruecke interface  boards  as  part  of  the  ADI  Trinamic ™ TMCL ecosystem.

The TMC2262 is  a  smart,  high-performance,  single-axis 2-phase stepper motor driver IC designed for NEMA 17, NEMA 23, and NEMA 24 stepper motor applications. The TMC2262  features  two  fully-integrated  65V  H-bridges rated  for  up  to  4.25A RMS   (6A FS )  motor  current  and lossless integrated current sensing (ICS), eliminating the need for external MOSFETs and current-sense resistors.

Advanced control technologies, including StealthChop+ ™ , StallGuard+ ™ , CoolStep+ ™ , µDcStep, SpreadCycle, StallGuard2 ™ ,  and CoolStep ™ ,  enhance motion quality, efficiency, and robustness. Combined with 256-microsteps operation,  passive  braking,  and  freewheeling  modes, these control technologies provide smooth, reliable operation while reducing power consumption and audible noise.

The  device  supports  both  SPI  and  STEP/DIR  control interfaces and includes extensive diagnostic, monitoring, and  protection  functions,  including  the  real-time  on-chip scope interface (RT-OCSI).

The  TMC2262-EVAL  board  enables  evaluation  of  the TMC2262 using TMCL-IDE or  the  PyTrinamic ™ Python package.

## Evaluation Kit Photo

## Features and Benefits

- Highly Integrated 2-Phase Stepper Motor Driver SoC
- 4.5V to 65V DC Voltage Range
- Up to 4.25A RMS  and 6A FS  Current Capability
- Integrated 65V H-Bridges with low RDS (ON) (HS + LS): 0.08Ω (typ) (T A = 25°C)
- Integrated Lossless Current Sensing (ICS)
- Advanced Motor Control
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

## TMC2262-EVKIT Contents

| ITEM | DESCRIPTION |
| - | - |
| TMC2262-EVAL | TMC2262 Evaluation Board |
| Landungsbruecke | PC Interface Board |
| Eselsbruecke | Bridge Connection Board |

Ordering Information appears at end of user guide.

<!-- image -->

## Getting Started

## Required Items

- TMC2262-EVAL (included)
- Landungsbruecke board (included) with the latest TMC-EvalSystem firmware
- Eselsbruecke board (included)
- A compatible motor (for example, a Qmot stepper motor)
- Power supply (4.5V to 65V; power connector included in the kit)
- Cables to interface the motor, encoders, and the power supply
- USB-C data cable
- PC with the latest TMCL-IDE (the integrated development environment for ADI Trinamic ™ modules)
- TMC2262 data sheet \_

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

1.  Unpack  the  Landungsbruecke,  Eselsbruecke,  and  TMC2262-EVAL  boards,  and  inspect  each  board  for  shipping damage. The motor-output and power-supply connectors, along with pin-header jumpers are preinstalled.
2.  Interface  the  TMC2262-EVAL  with  the  Landungsbruecke  through  the  Eselsbruecke  bridge  board,  as  shown  in Evaluation Kit Photo . While connecting the boards, both the Landungsbruecke and the TMC2262-EVAL must not be powered. Make sure that every pin in the connector is connected to its corresponding header. The working area is nonconductive to prevent shorting of pins on the backside of the boards.
3.  Configure the STEP/DIR interface. To route the STEP and DIR signals from the Landungsbruecke to the TMC2262, install the jumpers between pins 2 and 3 of headers J303 (DIR) and J304 (STEP), labelled as DIR and STEP on the board's silkscreen ( Figure 4 ). To use externally generated STEP/DIR signals, move both jumpers to pins 1 and 2 of J303 and J304, and connect the external signals through header J302, labelled as STEP/DIR on the board's silkscreen ( Figure 4 ). Ensure that the external signal source and evaluation board share a common ground. The STEP and DIR inputs operate at the V CC\_IO  logic level, which is typically 3.3V.
4. Plug the selected motor to connector J203, which is labelled as MOTOR on the board's silkscreen ( Figure 4 ). Observe the correct order of the motor phases.
5. (Optional) Plug the ABN Encoder to pin header J204, which is labelled as ENCODER on the board's silkscreen ( Figure 4 ).
6.  Connect the Landungsbruecke board to the computer through a USB cable.
7. Plug the power supply cable to Connector J202, which is labelled as SUPPLY on the board's silkscreen ( Figure 4 ). Make sure that the power supply is off and the polarity of the cables is correct before plugging it to the board.

Note: Voltages above 50V are considered dangerous in some countries. Keep the work area clean and do not touch the board while powered on. Keep in mind that the power stage section of the board can get hot during operation.

The board is now ready to proceed to the next steps. Continue with the following section, but do not turn on the power supply yet.

## TMCL-IDE Quick Start

1.  Make sure the latest version of the TMCL-IDE is installed on the computer. The latest version can be downloaded from TMCL-IDE . Open the IDE, the board is detected automatically, and it appears in the Device tree, as shown in Figure 1 . If the board is not automatically detected, select it manually by following the steps shown in Figure 2 .
2.  Turn on the power supply.
3.  A quick start guide to set up basic motor parameters, StealthChop+ and CoolStep+ is available. Click the entry as shown in Figure 3 . The wizard provides an easy guide to set up the TMC2262 with the connected motor.
4.  Once the wizard launches, follow the provided steps.

Figure 1. TMCL-IDE Device Tree

<!-- image -->

Figure 2. TMCL-IDE, Manual Selection of a Board

<!-- image -->

Figure 3. TMCL-IDE Wizard Pool Selection

<!-- image -->

For further instructions and clarifications on how to use the IDE, refer to the TMCL-IDE Manual , which can be accessed by clicking Help on the menu bar.

<!-- image -->

## Detailed Hardware Description

When reviewing  this  section,  see  the Appendix ,  which  contains  the  TMC2262-EVAL  BOM,  schematics,  mechanical dimensions, and PCB layout.

## Component Placement Drawing

Figure 4. TMC2262-EVAL Component Placement and Silkscreen

<!-- image -->

## Onboard Connectors and Pin Headers

The TMC2262-EVAL has one power, one motor connector, and five pin headers. These can be found in the component placement drawing in Figure 4 and are described in detail in Table 1 .

## Table 1. TMC2262-EVAL Available Connectors

| REF_DES | SILKSCREEN LABEL | CONNECTOR TYPE | DESCRIPTION |
| - | - | - | - |
| J201 |  | 2.54mm female pin header 22x2 (W+P 46-3492-44-3-00-10-PPTR) | Main IO connector to interface with the Landungsbruecke through the Eselsbruecke bridge board. A detailed view of this connector is given in Figure 5 . |
| J202 | SUPPLY | Terminal block 2 position (Molex 395221002) | Connector for the main power supply input. |
| J203 | MOTOR | Terminal block 4 position (Molex 395221004) | Connector for the A1, A2, B1, and B2 phases of the motor. |
| J204 | ENCODER | 2.54mm pin header 5x1 | Connector for the ABN encoder. This connector is always referenced to 5V and includes 4.7kΩ pull -up resistors on all its inputs. The input signals get translated into the appropriate IO level. |
| J301 | DIAG | 2.54mm pin header 3x1 | Connector for DIAG output. |
| J302 | STEP/DIR | 2.54mm pin header 3x1 | Connector for the external STEP/DIRECTION input. This connector is referenced to V CC_IO and includes 4.7kΩ pull -down resistors on all its inputs. |
| J303 | DIR | 2.54mm pin header 3x1 | Jumper selection for DIRECTION input between INTERNAL (Landungsbruecke Connector) and EXTERNAL (J302). |
| J304 | STEP | 2.54mm pin header 3x1 | Jumper selection for STEP input between INTERNAL (Landungsbruecke Connector) and EXTERNAL (J302). |

## Additional Connectors

In addition to the connectors shown in Table 1, some unpopulated THM test points are available in the TMC2262-EVAL. See the component placement drawing in Figure 4 . The additional connectors are described in Table 2 .

## Table 2. TMC2262-EVAL Additional Connectors

| REF_DES | SILKSCREEN LABEL | CONNECTOR TYPE | DESCRIPTION |
| - | - | - | - |
| PTH205 and PTH206 | +V M and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the main supply voltage and ground. |
| PTH207 and PTH208 | +5V_V M and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the 5V_V M line and ground. |
| PTH209 and PTH210 | +5V and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the 5V line and ground. |
| PTH211 and PTH212 | +V CC_IO and GND | Unpopulated THM test point. These are placed 2.54mm apart from each other, so a standard pin header could also be mounted. | Test points for the selected IO supply voltage and ground. |

<!-- image -->

## Landungsbruecke Connector

The Landungsbruecke connector section of the TMC2262-EVAL schematics is shown in Figure 5 . Control signals are interfaced  through  the  Landungsbruecke  (for  example,  the  DRV\_ENN,  SLEEPN,  and  CLK  input  pins).  The  SPI communication signals are linked through this connector too.

Figure 5. TMC2262-EVAL Schematics Detail of the Landungsbruecke Connector

<!-- image -->

## VCC\_IO Selection

The TMC2262-EVAL includes the ability to select the input/output (IO) supply voltage to either 3.3V or 5V, which is accomplished by mounting a 0Ω resistor on R201 or R202. By default, the TMC2262 -EVAL R202 is connected to the 3.3V supply.

Using  a  3.3V  IO  supply  voltage  is  required  when  the  Landungsbruecke  board  is  employed  as  the  main  controller. However, if a 5V IO supply voltage is needed for a standalone operation without the Landungsbruecke board, simply unmount R202 and mount it back at R201. For reference, see Figure 6 and the TMC2262-EVAL design files.

Figure 6. TMC2262-EVAL Schematics Detail of the IO Supply Circuit

<!-- image -->

## Ordering Information

| PART | TYPE |
| - | - |
| TMC2262-EVKIT | Evaluation Kit |

## Appendix

## TMC2262-EVAL Bill of Materials

| ITEM | REF_DES | QTY | MFG PART # | MANUFACTURER | DESCRIPTION |
| - | - | - | - | - | - |
| 1 | C201, C202, C203 | 3 | EEUFS1K271 | Panasonic Corp. | Aluminum electrolytic capacitors, through hole, 270µF, 80V, 20% |
| 2 | C205, C213, C302 | 3 | 0603ZD105KAT2A | AVX Corp. | Ceramic capacitors, SMD, 1µF, 10V, 10%, X5R, 0603 |
| 3 | C206 | 1 | CL10B475KQ8NQNC | Samsung Group | Ceramic capacitor, SMD, 4.7µF, 6.3V, 10%, X7R, 0603 |
| 4 | C207, C212 | 2 | C0603C104K8RACAUTO | Kemet Corp. | Ceramic capacitors, SMD, 100nF, 10V, 10%, X7R, 0603 |
| 5 | C214, C215, C216 | 3 | 06035A150KAT2A | AVX Corp. | Ceramic capacitors, SMD, 15pF, 50V, 5%, C0G/NP0, 0603 |
| 6 | C301 | 1 | C0603C223K1RACTU | Kemet Corp. | Ceramic capacitor, SMD, 22nF, 100V, 10%, X7R, 0603 |
| 7 | C303, C304, C305, C306 | 4 | 08051C105K4T2A | AVX Corp. | Ceramic capacitors, SMD, 1µF, 100V, 10%, X7R, 0805 |
| 8 | C307 | 1 | 0603YC104K4Z2A | AVX Corp. | Ceramic capacitor, SMD, 100nF, 16V, 10%, X7R, 0603 |
| 9 | C308 | 1 | CC0603KRX7R5BB225 | Yageo Corp. | Ceramic capacitor, SMD, 2.2µF, 6.3V, 10%, X7R, 0603 |
| 10 | D201 | 1 | SMBJ70A-13-F | Diodes Inc. | TVS diode, 113V breakdown voltage, 5.3A, DO-214AA |
| 11 | D301, D302 | 2 | BAT54S | On Semiconductor Corp. | Schottky diodes array, series configuration, 30V, 0.2A, SOT-23-3 |
| 12 | J201 | 1 | 3492-44-3-00-10-PPTR | W+P Products Gmbh | Receptacle connector, vertical, shrouded, 44 positions, 2 rows, 2.54mm pitch, SMD |
| 13 | J202 | 1 | 395221002 | Molex | Header connector, right-angle, shrouded, 2 positions, 5.0mm pitch, through hole |
| 14 | J203 | 1 | 395221004 | Molex | Header connector, right-angle, shrouded, 4 positions, 5.0mm pitch, through hole |
| 15 | J204 | 1 | 087-1-005-S-XS0-1260 | Binder Group | Header connector, vertical, 5 positions, 2.54mm pitch, through hole |
| 16 | J302, J303, J304 | 3 | 61300311121 | Wurth Electronik Group | Header connectors, vertical, 3 positions, 2.54mm pitch, through hole |
| 17 | R202, R308, R309 | 3 | CR16-000-ZL | ASJ Components | Resistors, SMD, 0Ω, 0.1W, 0603 |
| 18 | R203, R204, R205, R302, R303, R305 | 6 | ERJ-3EKF4701V | Panasonic Corp. | Resistors, SMD, 4.7kΩ, 1%, 0.1W, 0603, automotive grade |
| 19 | R206, R207, R208 | 3 | ASC0603-1K0FT5 | TT Electronics PLC | Resistors, SMD, 1kΩ, 1%, 0.1W, 0603, automotive grade |
| 20 | R301, R304 | 2 | ERJ-3EKF1501V | Panasonic Corp. | Resistors, SMD, 1.5kΩ, 1%, 0.1W, 0603, automotive grade |
| 21 | R310 | 1 | CR16-1202-FK | ASJ Components | Resistor, SMD, 12kΩ, 1%, 0.1W, 0603 |
| 22 | U201 | 1 | ADP122AUJZ-3.3-R7 | Analog Devices, Inc. | IC, linear voltage regulator, fixed output, 3.3V, 300mA, TSOT-23-5 |
| 23 | U202 | 1 | AT25128B-SSHL-B | Microchip Technology Inc. | EEPROM memory, 128Kb, SPI interface, 20MHz, SO-8 |
| 24 | U203 | 1 | 74LVC3G17DC,125 | Nexperia | Noninverting buffer, 74LVC family, push- pull output, 5.5V, 3 channels, VSSOP-8 |
| 25 | U301 | 1 | TMC2262AFV+ | Analog Devices, Inc. | IC, 2-phase stepper motor driver, 4.5V to 65V supply, SPI interface, FCQFN-30 |

## TMC2262-EVAL Schematics

<!-- image -->

## TMC2262-EVAL Schematics (continued)

<!-- image -->

## TMC2262-EVAL Schematics (continued)

<!-- image -->

## TMC2262-EVAL Mechanical Dimensions

Figure 7. TMC2262-EVAL Mechanical Dimensions

<!-- image -->

## TMC2262-EVAL PCB Layout

Figure 8. TMC2262-EVAL Component Placement Guide -Top Silkscreen

<!-- image -->

Figure 9. TMC2262-EVAL Component Placement Guide -Bottom Silkscreen

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 5/26 | Initial release | - |
| 1 | 10/26 | Updated the Document Title , General Description , Features and Benefits , and added the Evaluation Kit Photo sections. Updated the Required Items , Precautions , and Connecting the Peripherals sub-sections in the Getting Started section. Updated the figure's sequence in the TMCL-IDE Quick Start section. Updated Table 1 and Table 2 , Landungsbruecke Connector , and V CC_IO Selection sub- sections in the Detailed Hardware Description section. Deleted the footnote in the Ordering Information section. Updated the TMC2262-EVAL Bill of Materials table in the Appendix section. Updated the heading from TMC2262-EVKIT Schematic to TMC2262-EVAL Schematics in the Appendix section . Added the TMC2262-EVAL Mechanical Dimensions in the Appendix section . Updated the heading from TMC2262-EVKIT PCB Layout to TMC2262-EVAL PCB Layout in the Appendix section . | 1 to 14 |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.