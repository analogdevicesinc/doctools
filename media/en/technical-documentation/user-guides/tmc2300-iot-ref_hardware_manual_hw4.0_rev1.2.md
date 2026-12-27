<!-- lastmod 2023-09-13 -->
## TMC2300-IOT-REF Hardware Manual

TheTMC2300-IOT-REFallowsevaluationoftheTMC2300-LAsteppermotordriverforusageinbatterypowered IoT applications.

Document Revision V1.2 · 2021-JAN-13

<!-- image -->

## Applications

- Battery operated equipment
- IoT &amp; Handheld devices
- Printers, POS
- Toys

## Features

- 3.5V - 6V battery powered operation range
- 2-phase stepper motor up to 1.0A coil current
- Li-Ion cell charger via USB-C
- UART and USB-C for serial communication and programming
- ESP32-PICO-D4processorwithintegrated WiFi and BLE capabilites
- StealthChop2™ silent motor operation
- CoolStep™ smart current control
- Miniature 3D Printers
- Office and home automation
- Stall detection StallGuard4™ in StealthChop mode
- CCTV, Security · HVAC
- Mobile medical devices

<!-- image -->

## Simplified Block Diagram

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| 2 | Hardware Information 2.1 Onboard | 4 |
| - | - | - |
|  | Connectors . . . . | 4 5 |
| 2.2 | Onboard LEDs |  |
| 3 | Revision History 3.1 Document | 6 6 |
|  | Revision . |  |

3

<!-- image -->

1

Getting Started

## 1 Getting Started

- Your TMC2300-IOT-REF.

## You need

- Own stepper motor with 4-pin JST-PH connector
- (opt.) USB-2-UART cable (3.3V TTL) to connect to onboard UART (RX/TX) header
- USB-C cable

## Precautions

- Avoid bundling I/O wires with motor wires.
- Do not mix up connections or short-circuit pins.
- Do not exceed the maximum rated supply voltage!
- Do only use Li-Ion batteries with integrated protection!
- Do not use other battery types than Li-Ion with the board!
- The Li-Ion cell should be properly charged.
- Do not connect or disconnect the motor while powered! · START WITH POWER SUPPLY OFF!

<!-- image -->

## 2 Hardware Information

The files can be downloaded from the evaluation boards' website directly at out homepage: TRINAMIC Eval Kit homepage.

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. For the TMC2300-IOT-REF the CAD files are available in KiCAD format. Please check schematics for Jumper settings and input/output connector description.

Note If files are missing on the website or something is wrong please send us a note.

## 2.1 Onboard Connectors

The following connectors are available on the TMC2300-IOT-REF.

- USB-C Connector - used for charging the battery as well as programming the microcontroller.
- 4 pin and 10 pin headers - all signals are labeled on the back of the board
- 2 Pin battery connector
- Stepper motor connector - a 4-pin JST PH series connector that connects the TMC2300-LA motor driver outputs to the motor phases. Plug/unplug the motor only when the module is not powered!

<!-- image -->

Figure 1: Bottom side of the TMC2300-IOT-REF board

<!-- image -->

## 2.2 Onboard LEDs

Figure 2: TMC2300-IOT-REF Onboard LEDs (indentical on V3.0 and V4.0 boards)

<!-- image -->

- 3V3 (green) : This LED indicates the presence of the 3V3 power rail.
- CHRG (yellow) : This LED indicates that the battery is being charged.
- DIAG (white) : This LED is connected to the TMC2300 DIAG signal
- LINK (yellow) : This LED is connected to the ESP32 microcontroller. It is usable by the application code to signal an established connection.
- IO23 (red) : This LED is connected to the ESP32 microcontroller. It is usable by the application code to signal an error condition.
- IO18 (green) : This LED is connected to the ESP32 microcontroller. It is usable by the application code to signal a status (e.g. a heartbeat).

Note that you are free to use all LEDs connected to the ESP32 microcontroller for any other purpose in your program.

<!-- image -->

## 3 Revision History

## 3.1 Document Revision

Version Date Author Description

| 1.0 | 2020-09-11 | LH | Initial release. |
| - | - | - | - |
| 1.1 | 2020-09-30 | LH | Updated block diagram |
| 1.2 | 2021-01-13 | SK | Updated images for V4.0 hardware |

Table 1: Document Revision

<!-- image -->