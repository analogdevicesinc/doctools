<!-- lastmod 2023-09-13 -->
## TMC6100-EVAL Evaluation Kit

Document Revision V1.00 · 2021-Feb-01

The TMC6100-EVAL is designed for evaluating all features of the TMC6100. The evaluation board is part of TRINAMICs user-friendly plug-in system for chip evaluation. Just connect the TMC6100EVAL with Landungsbruecke, the associated base board. Therefore, use the dedicated connector board, called Eselsbruecke. Eselsbruecke offers test points for every connector pin.

<!-- image -->

- PMSM FOC drives

## Applications

- BLDC motors
- CNC Machines

## Simplified Block Diagram

- Robotics
- Industrial Drives
- LEV
- 3-phaseBLDC/PMSMmotorwithup to 10A coil current

## Features

- GateDriveProgrammable0.5A/1A/1.5A
- SPI Interface for diagnostics / configuration
- Supply Voltage 12...48V (55V max)
- Optional BBM logic for single line control
- Full Protection &amp; programmable Diagnostics
- ProgrammableControlInterfacewith 3 or 6 line drive
- Onboard Current Shunt Amplifiers
- Factory Automation · Blowers
- Pumps

<!-- image -->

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

- TMC6100-EVAL

## You need

- Landungsbruecke or Startrampe with latest firmware. We recommend the Landungsbruecke as it offers faster USB communication.
- 1x Eselsbruecke adapter board
- Latest TMCL-IDE (please download from www.trinamic.com) and PC
- TMC4671-EVAL (Hardware FOC Controller)
- USB interface
- BLDC motor
- Power Supply
- Cables for interface, motors and power

Figure 1: TMC6100-EVAL -Kit view

<!-- image -->

The Landungsbruecke operates on USB Power Supply. All other voltages are generated from +VM. Kit works only, when +VM is applied.

<!-- image -->

NOTICE

## Precautions

- Avoid bounding I/O wires with motor wires.
- Do not mix up connections or short-circuit pins.
- Do not exceed the maximum rated supply supply voltage!
- Please check schematics for Jumper settings and input/output connector description. · START WITH POWER SUPPLY OFF!
- Do not connect or disconnect the motor while powered!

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

6. There is 1 solder option on the TMC6100-EVAL as highlighted in red in the image below. It allows for changing the VCCIO between 3.3V and 5V.Resistor R402 (0 Ω) selects VCCIO = 3.3V and is assembled by default. R401 is not assembled in this case.If R401 (0 Ω) is assembled instead of R402, then VCCIO = 5V.

Figure 4: Solder jumper on the TMC6100-EVAL

<!-- image -->

## 2 Hardware Information

The files can be downloaded from the evaluation boards' website directly at ❤/a116/a116♣/a115✿✴✴✇✇✇✳/a116/a114✐♥❛♠✐❝✳❝♦♠✴ /a115✉♣♣♦/a114/a116✴❡✈❛❧✲❦✐/a116/a115✴ .

All design files for our evaluation boards are available for free. The TMC6100-EVAL has been done with KiCAD. We offer the original ECAD files, Gerber data, the BOM, and PDF copies.

Note If files are missing on the website or something is wrong please send us a note.

<!-- image -->

## 3 Revision History

## 3.1 Document Revision

Version Date Author Description

| 1.00 | 2019-12-20 | SK | Initial release. |
| - | - | - | - |

Table 1: Document Revision

<!-- image -->