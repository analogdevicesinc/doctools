<!-- lastmod 2023-09-13 -->
## TMC2226-EVAL Evaluation Board

TheTMC2226-EVALallowsevaluationoftheTMC2226incombinationwiththeTRINAMICevaluation board system, or as stand-alone-board. It uses the standard schematic and offers several options in order to test different modes of operation.

Document Revision V1.0 · 2020-APR-19

## Applications

- Printers, POS
- Compatible Design Upgrade · 3D Printers

<!-- image -->

## Simplified Block Diagram

- 2-phase stepper motor up to 2A RMS coil current

## Features

- Supply Voltage 5...28V DC · UART
- Step/Dir interface
- 1...256 microsteps
- StealthChop2™ silent PWM mode
- StallGuard4™ smartcurrentcontrol
- SpreadCycle™ smart mixed decay
- CoolStep™ smart current control
- Office and home automation
- CCTV, Security
- Textile, Sewing Machines
- ATM, Cash Recycler · Lab Automation
- HVAC

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

|  | 1.1 | 1.1 |  |
| - | - | - | - |
|  |  | First Start-Up . . . . . | 4 |
| 2 | Hardware Information 2.1 . | Hardware Information 2.1 . | 5 |
|  |  | Onboard Jumpers . | 5 |
| 3 | Evaluation Features in the TMCL-IDE 3.1 Velocity Mode . . . . . . . . . . . . | Evaluation Features in the TMCL-IDE 3.1 Velocity Mode . . . . . . . . . . . . | 6 |
|  |  |  | 6 7 |
|  | 3.2 | Position Mode . . . . . . . | 8 |
|  | 3.3 | ChipClick |  |
|  | 3.4 3.5 | . . . . StallGuard4™ Tuning . . | 9 |
|  |  | CoolStep™ Tuning | 10 |
| 4 | Revision History 4.1 | Revision History 4.1 | 12 12 |
|  |  | Document Revision . |  |

3

<!-- image -->

1

Getting Started

## 1 Getting Started

- TMC2226-EVAL

## You need

- Landungsbruecke with latest firmware. (The Startrampe does not support the UART interface.)
- Stepper motor (e.g. QMot line) · USB interface
- Eselsbruecke bridge board
- Power Supply ·
- Latest TMCL-IDE V3.0 and PC
- Cables for interface, motors and power

Figure 1: Getting started

<!-- image -->

## Precautions

- Avoid bundling I/O wires with motor wires.
- Do not mix up connections or short-circuit pins.
- Do not exceed the maximum rated supply supply voltage!
- Do not connect or disconnect the motor while powered! · START WITH POWER SUPPLY OFF!

<!-- image -->

## 1.1 First Start-Up

2. Open the TMCL-IDE and connect the Landungsbruecke via USB to the computer. For Windows 8 and higher is no driver needed, on Windows 7 machines the TMCL-IDE is installing the driver automatically.
1. Make sure that the latest version of the TMCL-IDE 3.0 is installed. The TMCL-IDE can be downloaded from www.trinamic.com/support/software/tmcl-ide/.
3. Verify that the Landungsbruecke is using the latest firmware version. The firmware version is shown in the connected device tree.
4. The TMCL-IDE 3.0 needs room to show all important information and to provide a good overview. Therefore, arrange the main window related to your needs. We recommend using full screen. For evaluation boards it is essential to have access to the registers. Therefore open up the Register Browser (left side). For a better view click top right on the normal icon to get a maximized register browser window.
5. The TMCL-IDE includes a dialogue for diagnostic tasks. Further, the dialogue provides an overview of the connected motion controller and driver chips. A window pops up immediately after connecting the evaluation kit the first time. The window shows the actual status of the connections. The second tab of the dialogue offers the possibility to choose basic settings or to reset the module to factory defaults.

Figure 2: Firmware Version

<!-- image -->

<!-- image -->

<!-- image -->

Figure 3: Landungsbruecke Dialogue

<!-- image -->

## 2 Hardware Information

The files can be downloaded from the evaluation boards' website directly at out homepage: TRINAMIC Eval Kit homepage.

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. Typically, the ECAD files are in KiCAD format. Some (older) evaluation boards may only be available in Eagle, Altium, or PADS format. Please check schematics for Jumper settings and input/output connector description.

Note If files are missing on the website or something is wrong please send us a note.

## 2.1 Onboard Jumpers

The TMC2226-Eval board has two jumpers to select between Step/Direction source between MCU and external pin header (lower right corner).

<!-- image -->

## 3 Evaluation Features in the TMCL-IDE

This chapter gives some hints and tips on using the functionality of the TMCL-IDE, e.g., how to use the velocity mode or some feature-based tools.

Note In order to achieve good settings please refer to descriptions and flowcharts in the TMC2226-SA data sheet. The register browser of the TMCL-IDE provides helpful information about any currently selected parameter. Beyond that, the data sheet explains concepts and ideas which are essential for understanding how the registers are linked together and which setting will fit for which kind of application. For getting more familiar with the evaluation kit in the beginning of your examinations, drive the motor using velocity mode and/or positioning mode first. Beyond this, the direct mode function can be used. This way, TMCL commands can be sent to the evaluation board system.

## 3.1 Velocity Mode

To move the motor in velocity mode, open the velocity mode tool by clicking the appropriate entry in the tool tree. In the velocity mode tool you can enter the desired velocity and acceleration and then move the motor using the arrow buttons. The motor can be stopped at any time by clicking the stop button. Open the velocity graph tool to get a graphical view of the actual velocity.

## Note

In order to get a more accurate graphical velocity view, close the register browser window when using the velocity graph.

<!-- image -->

Figure 4: Driving the motor in velocity mode (TMCL-IDE provides similar view for TMC2226-EVAL)

<!-- image -->

## 3.2 Position Mode

Open the position graph tool to get a graphical view of the actual position.

To move the motor in position mode, open the position mode tool by clicking the appropriate entry in the tool tree. In the position mode tool you can enter a target position and then start positioning by clicking the Absolute or Relative Move button. The speed and acceleration used for positioning can also be adjusted here.

Note In order to get a more accurate graphical position view, close the register browser window when using the position graph.

<!-- image -->

Figure 5: Driving the motor in position mode (TMCL-IDE provides similar view for TMC2226-EVAL)

<!-- image -->

## 3.3 ChipClick

To configure the control pins for the TMC2226-EVAL, open the ChipClick tool by clicking the appropriate entry in the tool tree. To view a description of a pins possible configurations, hover the mouse over the pin in the graphical view. To change the pins state, click on it.

<!-- image -->

Figure 6: Configuring the control pins of a TMC2209 (similar for other ICs).

<!-- image -->

## 3.4 StallGuard4™ Tuning

To tune StallGuard4™ properly you need to set the current for the motor first, e.g. 1A RMS. After that you specify the velocity to run the motor with. This could be 75 rpm as in this example. You can use the TMCL IDE to calculate the velocity with the "Parameter calculator" tool shown in the list on the left when connecting the board.

Figure 7: TMCL IDE v3.0.20.0 Parameter calculator

<!-- image -->

In the TMCL IDE you can use the CoolStep™ &amp; StallGuard4™ graph where the StallGuard4™ value is shown in blue. There are two parameters that need tuning for proper StallGuard4™ use. StallGuard4™ Threshold (SGT), will need to be tuned by raising or lowering the SGT value. The goal of SGT it so have it hit 0 before a stall occurs. If the SGT is too high, a step loss will occur and you need to lower it. In the picture you see two regions. In the first region the SGT value was too high. It was set to 10 and with loading the motor you can see the value does not reach 0. In the second region the SGT value was set to 4 which results in hitting the 0 axis just short before the motor stalls.

Figure 8: CoolStep™ &amp; StallGuard4™ window

<!-- image -->

With optimal StallGuard4™ settings you can optionally activate CoolStep™.

<!-- image -->

## 3.5 CoolStep™ Tuning

With the TMCL IDE and the EVAL-KIT you have a powerful tool to find your CoolStep™ to run your motor most energy efficient and cool. To tune it, please open the CoolStep™ &amp; StallGuard2™ or StallGuard4™ window you'll find on the left of the IDE when you have connected the EVAL board. On the CoolStep™ tab you will see below picture by default.

Figure 9: CoolStep™ &amp; StallGuard2™ (or StallGuard4™ ) window

<!-- image -->

CoolStep™ will get activated as soon as you change the "Hysteresis start" value higher than 0 and enter a "Threshold speed" value higher than 0.

<!-- image -->

Figure 10: CoolStep™ &amp; StallGuard2™ (or StallGuard4™ ) window

<!-- image -->

The above values activate CoolStep™ but the values can be fine tuned to make CoolStep™ work reliable and in a way as you need it in your application. For that it is important to understand what each setting is doing.

- Current down step : Current down steps defines the speed of the current to drop down after load gets released from the motor shaft.
- Current minimum : The current minimum setting will be the lowest current when CoolStep™ is activated. With 1A RMS the current will either be reduced to a quarter or to the half of this current when no or less force is applied to the motor shaft.
- Current up step : This setting defines the step height when hitting the lower StallGuard2™ or StallGuard4™ threshold (Hysteresis start).
- Hysteresis start : This setting defines the switching point, related to the StallGuard2™ or StallGuard4™ value, to boost up the current by one step.
- Hysteresis width : This setting defines the area of the StallGuard2™ or StallGuard4™ threshold (Hysteresis end).

<!-- image -->

## 4 Revision History

## 4.1 Document Revision

Version Date Author Description

| 1.0 | 2020-APR-19 | SK | Initial release. |
| - | - | - | - |

Table 1: Document Revision

<!-- image -->