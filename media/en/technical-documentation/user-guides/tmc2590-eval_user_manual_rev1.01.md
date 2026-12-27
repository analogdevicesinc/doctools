<!-- lastmod 2023-09-13 -->
## TMC2590-EVAL Evaluation Board

The TMC2590-EVAL is designed for evaluating all features of the TMC2590-TA. The evaluation board is part of TRINAMICs user-friendly plug-in system for chip evaluation. Just connect the TMC2590EVAL with Landungsbruecke, the associated base board to start driving a motor in position or velocity mode.

Document Revision V1.1 · 2020-AUGUST-13

<!-- image -->

- Laboratory Automation

## Applications

- Manufacturing
- Robotics
- Semiconductor Handling
- Factory Automation
- Test &amp; Measurement

## Features

- High voltage range from 5V up to 60V DC operating range
- 2-phase stepper motor up to 3.1A RMS coil current (4.4A peak)
- Standalone operation or SPI for advanced configuration options
- Step/Dir interface
- Highresolution upto256microsteps per full step
- Stall detection using sensorless StallGuard2™
- Life Science
- Liquid Handling
- Biotechnology

<!-- image -->

## Simplified Block Diagram

©2020 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| ✶ | ●❡/a116/a116✐♥❣ ❙/a116❛/a114/a116❡❞ | ✸ |
| - | - | - |
|  | 1.1 First Start-Up . . . . . . . . . . . . . | 4 |
| ✷ | ❍❛/a114❞✇❛/a114❡ ■♥❢♦/a114♠❛/a116✐♦♥ | ✺ |
| ✸ | ❊✈❛❧✉❛/a116✐♦♥ ❋❡❛/a116✉/a114❡/a115 ✐♥ /a116❤❡ ❚▼❈▲✲■❉❊ 3.1 . . . . . . . . . . . . | ✻ |
|  | Velocity Mode . . . . . . . . | 6 7 |
| 3.2 | Position Mode StallGuard2™ | 8 |
| 3.3 3.4 | . . . . Tuning . . . . . . . . . . | 9 |
|  | CoolStep™ Tuning . . . . . . . . |  |
| ✹ | ❘❡✈✐/a115✐♦♥ ❍✐/a115/a116♦/a114② | ✶✶ |

.

.

.

11

<!-- image -->

4.1

Document Revision . . .

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

## 1 Getting Started

- TMC2590-EVAL

## You need

- Landungsbruecke or Startrampe with latest firmware (We recommend the Landungsbruecke as it offers faster USB communication.)
- Stepper motor · USB interface
- 1 x Eselsbruecke
- Power Supply ·
- Latest TMCL-IDE V3.0 and PC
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
5. The TMCL-IDE includes a dialogue for diagnostic tasks. Further, the dialogue provides an overview of the connected motion controller and driver chips. Thus, a window pops up immediately after connecting the evaluation kit the first time. The window shows the actual status of the connections. The second tab of the dialogue offers the possibility to choose basic settings or to reset the module to factory defaults.

Figure 2: Firmware Version

<!-- image -->

<!-- image -->

<!-- image -->

Figure 3: Landungsbruecke Dialogue

<!-- image -->

## 2 Hardware Information

The files can be downloaded from the evaluation boards' website directly at ❤/a116/a116♣/a115✿✴✴✇✇✇✳/a116/a114✐♥❛♠✐❝✳❝♦♠✴ /a115✉♣♣♦/a114/a116✴❡✈❛❧✲❦✐/a116/a115✴ .

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. Typically, the ECAD files are in KiCAD format. Some (older) evaluation boards may only be available in Eagle, Altium, or PADS format. Please check schematics for Jumper settings and input/output connector description.

Note If files are missing on the website or something is wrong please send us a note.

<!-- image -->

## 3 Evaluation Features in the TMCL-IDE

This chapter gives some hints and tips on using the functionality of the TMCL-IDE, e.g., how to use the velocity mode or some feature-based tools.

Note In order to achieve good settings please refer to descriptions and flowcharts in the TMC2590-TA data sheet. The register browser of the TMCL-IDE provides helpful information about any currently selected parameter. Beyond that, the data sheet explains concepts and ideas which are essential for understanding how the registers are linked together and which setting will fit for which kind of application. For getting more familiar with the evaluation kit in the beginning of your examinations, drive the motor using velocity mode and/or positioning mode first. Beyond this, the direct mode function can be used. This way, TMCL commands can be sent to the evaluation board system.

## 3.1 Velocity Mode

To move the motor in velocity mode, open the velocity mode tool by clicking the appropriate entry in the tool tree. In the velocity mode tool you can enter the desired velocity and acceleration and then move the motor using the arrow buttons. The motor can be stopped at any time by clicking the stop button. Open the velocity graph tool to get a graphical view of the actual velocity.

## Note

In order to get a more accurate graphical velocity view, close the register browser window when using the velocity graph.

<!-- image -->

Figure 4: Driving the motor in velocity mode (TMCL-IDE provides similar view for TMC2590-EVAL)

<!-- image -->

## 3.2 Position Mode

Open the position graph tool to get a graphical view of the actual position.

To move the motor in position mode, open the position mode tool by clicking the appropriate entry in the tool tree. In the position mode tool you can enter a target position and then start positioning by clicking the Absolute or Relative Move button. The speed and acceleration used for positioning can also be adjusted here.

Note In order to get a more accurate graphical position view, close the register browser window when using the position graph.

<!-- image -->

Figure 5: Driving the motor in position mode (TMCL-IDE provides similar view for TMC2590-EVAL)

<!-- image -->

## 3.3 StallGuard2™ Tuning

To tune StallGuard2™ properly you need to set the current for the motor first, e.g. 1A RMS. After that you specify the velocity to run the motor with. This could be 75 rpm as in this example. You can use the TMCL IDE to calculate the velocity with the "Parameter calculator" tool shown in the list on the left when connecting the board.

Figure 6: TMCL IDE v3.0.20.0 Parameter calculator

<!-- image -->

In the TMCL IDE you can use the CoolStep™ &amp; StallGuard2™ graph where the StallGuard2™ value is shown in blue. There are two parameters that need tuning for proper StallGuard2™ use. StallGuard2™ Threshold (SGT), will need to be tuned by raising or lowering the SGT value. The goal of SGT it so have it hit 0 before a stall occurs. If the SGT is too high, a step loss will occur and you need to lower it. In the picture you see two regions. In the first region the SGT value was too high. It was set to 10 and with loading the motor you can see the value does not reach 0. In the second region the SGT value was set to 4 which results in hitting the 0 axis just short before the motor stalls.

Figure 7: CoolStep™ &amp; StallGuard2™ window

<!-- image -->

With optimal StallGuard2™ settings you can optionally activate CoolStep™.

<!-- image -->

## 3.4 CoolStep™ Tuning

With the TMCL IDE and the EVAL-KIT you have a powerful tool to find your CoolStep™ to run your motor most energy efficient and cool. To tune it, please open the CoolStep™ &amp; StallGuard2™ or StallGuard4™ window you'll find on the left of the IDE when you have connected the EVAL board. On the CoolStep™ tab you will see below picture by default.

Figure 8: CoolStep™ &amp; StallGuard2™ (or StallGuard4™ ) window

<!-- image -->

CoolStep™ will get activated as soon as you change the "Hysteresis start" value higher than 0 and enter a "Threshold speed" value higher than 0.

<!-- image -->

Figure 9: CoolStep™ &amp; StallGuard2™ (or StallGuard4™ ) window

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

| 1.1 | 2020-AUG-13 | LH | Updated feature list |
| - | - | - | - |
| 1.0 | 2019-AUG-16 | LH | Initial creation. |

Table 1: Document Revision

<!-- image -->