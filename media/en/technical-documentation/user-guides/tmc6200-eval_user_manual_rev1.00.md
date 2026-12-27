<!-- lastmod 2023-09-13 -->
## TMC6200-EVAL Evaluation Kit

Document Revision V1.00 · 2021-Feb-01

The TMC6200-EVAL is designed for evaluating all features of the TMC6200. The evaluation board is part of TRINAMICs user-friendly plug-in system for chip evaluation. Just connect the TMC6200EVAL with Landungsbruecke, the associated base board. Therefore, use the dedicated connector board, called Eselsbruecke. Eselsbruecke offers test points for every connector pin.

<!-- image -->

- PMSM FOC drives and BLDC motors

## Applications

- Robotics
- Industrial Drives
- CNC Machines
- LEV
- 3-phaseBLDC/PMSMmotorwithup to 10A coil current

## Features

- GateDriveProgrammable0.5A/1A/1.5A
- SPI Interface for diagnostics and configuration
- Supply Voltage 8...48V (55V max)
- Optional BBMbreak-before-makelogic for single line control
- ProgrammableControlInterfacewith 3 line or 6 line drive
- ProgrammableShortandOverload current threshold and retry
- Full Protection &amp; Diagnostics
- Blowers
- Integrated Current Shunt Amplifiers · Factory Automation
- Pumps

<!-- image -->

## Simplified Block Diagram

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| 1 . . . . | Getting Started First Start-Up . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |
| - | - |
| 1.1 | 3 4 |
| 2 Hardware Information | 5 |
| 3 Revision History 3.1 Document | 6 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |
| Revision |  |

6

<!-- image -->

## 1 Getting Started

- TMC6200-EVAL

## You need

- Landungsbruecke or Startrampe with latest firmware (from V3.06 on). We recommend the Landungsbruecke as it offers faster USB communication.
- TMC4671-EVAL (Hardware FOC Controller)
- 2 x Eselsbruecke
- BLDC motor with supported feedback system
- Power Supply
- USB interface
- Latest TMCL-IDE (please download from www.trinamic.com) and PC
- Cables for interface, motors and power

Figure 1: Getting started

<!-- image -->

The Landungsbruecke operates on USB Power Supply. All other voltages are generated from V\_M. Kit works only, when V\_M is applied.

<!-- image -->

NOTICE

## Precautions

- Avoid bounding I/O wires with motor wires.
- Do not mix up connections or short-circuit pins.
- Do not exceed the maximum rated supply supply voltage!
- Do not connect or disconnect the motor while powered! · START WITH POWER SUPPLY OFF!

## 1.1 First Start-Up

2. Open the TMCL-IDE and connect the Landungsbruecke or Startrampe via USB to the computer. For Windows 8 and higher is no driver needed, on Windows 7 machines the TMCL-IDE is installing the driver automatically.
1. Make sure that the latest version of the TMCL-IDE is installed. The TMCL-IDE can be downloaded from www.trinamic.com/support/software/tmcl-ide/.
3. Verify that the Landungsbruecke or Startrampe is using the latest firmware version. The firmware version is shown in the connected device tree.
4. The TMCL-IDE 3.0 needs room to show all important information and to provide a good overview. Therefore, arrange the main window related to your needs. We recommend using full screen. For evaluation boards it is essential to have access to the registers. Therefore open up the Register Browser (left side). For a better view click top right on the normal icon to get a maximized register browser window.

Figure 2: Firmware Version

<!-- image -->

<!-- image -->

5.

Figure 3: Landungsbruecke Dialogue

<!-- image -->

6. There are 2 solder options available on the TMC6200-EVAL as highlighted in the image below. The resistor in the small upper box allows changing VCCIO of TMC6200. If not assembled, VCCIO = 3,3V. If this 0 Ω resistor is assembled, VCCIO = 5V. In the larger box with label VOFS the offset voltage of the internal current shunt amplifiers can be selected. By default it is 5V/2. When moving the existing 1kΩ resistor to the left side solder pad VFOS is 3,3V/2.

Figure 4: Solder jumper on TMC6200-EVAL

<!-- image -->

## 2 Hardware Information

The files can be downloaded from the evaluation boards' website directly at ❤/a116/a116♣/a115✿✴✴✇✇✇✳/a116/a114✐♥❛♠✐❝✳❝♦♠✴ /a115✉♣♣♦/a114/a116✴❡✈❛❧✲❦✐/a116/a115✴ .

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. Typically, the ECAD files are in KiCAD format. Some (older) evaluation boards may only be available in Eagle, Altium, or PADS format. Please check schematics for Jumper settings and input/output connector description.

## Note

If files are missing on the website or something is wrong please send us a note.

<!-- image -->

## 3 Revision History

## 3.1 Document Revision

Version Date Author Description

| 1.00 | 2018-12-17 | SK | Initial release. |
| - | - | - | - |

Table 1: Document Revision

<!-- image -->