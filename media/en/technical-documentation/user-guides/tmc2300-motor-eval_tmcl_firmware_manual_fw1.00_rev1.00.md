<!-- lastmod 2025-09-05 -->
## TMC2300-MOTOR-EVAL TMCL ™ Firmware Manual

The TMC2300-MOTOR-EVAL allows evaluation of the TMC2300-LA stepper motor driver in combination with a small built-in permanent magnet stepper motor and powered by just a single Li-Ion cell.

Firmware Version V1.00 | Document Revision V1.00 · 2020-APR-23

<!-- image -->

## Applications

- Battery operated equipment
- IoT &amp; Handheld devices
- Printers, POS
- Toys
- Miniature 3D Printers
- Office and home automation

## Features

- Battery powered with onboard LiIon cell, max. external supply 4.5V
- 2-phase stepper motor up to 1.2A coil current (2A peak)
- Li-Ion cell charger via USB-C
- StealthChop2™ silent motor operation
- UART for access to TMCL-IDE, configuration, control, and programming
- Stall detection StallGuard4™ in StealthChop mode
- CoolStep™ smart current control
- CCTV, Security · HVAC
- Mobile medical devices

<!-- image -->

## Simplified Block Diagram

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| 2 | 2 | 2 |
| - | - | - |
| First Steps with TMCL 2.1 Basic Setup and | 5 | First Steps with TMCL 2.1 Basic Setup and |
| Getting Started 2.2 Using the TMCL Direct Mode | 5 6 6 | Getting Started 2.2 Using the TMCL Direct Mode |
| . . . . . . . 2.3 Changing Axis Parameters . . . . . . . . . 2.4 Testing with a simple TMCL Program . . TMCL and the TMCL-IDE -AnIntroduction 3.1 Binary Command Format . . . . . . . . . | 9 | . . . . . . . 2.3 Changing Axis Parameters . . . . . . . . . 2.4 Testing with a simple TMCL Program . . TMCL and the TMCL-IDE -AnIntroduction 3.1 Binary Command Format . . . . . . . . . |
|  | 9 |  |
|  | 10 |  |
| 3.1.1 Checksum Calculation | 3.1.1 Checksum Calculation | 3.1.1 Checksum Calculation |
| 3.2 Reply Format . . . . . . . . . . . | 11 11 | 3.2 Reply Format . . . . . . . . . . . |
| 3.2.1 Status Codes . . . . | 12 | 3.2.1 Status Codes . . . . |
| 3.3 Standalone Applications . . . . . 3.4 TMCL Command Overview . . . | 13 | 3.3 Standalone Applications . . . . . 3.4 TMCL Command Overview . . . |
| . . . . 3.5 TMCL Commands by Subject . . . . . . | 14 14 | . . . . 3.5 TMCL Commands by Subject . . . . . . |
| . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3.5.1 Motion Commands . . . . . . . . . . . . . . . . . . . . . 3.5.2 Parameter Commands . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3.5.1 Motion Commands . . . . . . . . . . . . . . . . . . . . . 3.5.2 Parameter Commands . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3.5.1 Motion Commands . . . . . . . . . . . . . . . . . . . . . 3.5.2 Parameter Commands . . . . . . . . . . . . . . . . . . . |
| . . | . . | . . |
|  | 14 |  |
|  | 15 |  |
| 3.5.3 Branch Commands . . . . . . . . . . . . . . . . 3.5.4 Calculation Commands . . . . . . . . . . . . . Detailed TMCL Command Descriptions . . . . . . . . . . . . . . . . . . | 15 | 3.5.3 Branch Commands . . . . . . . . . . . . . . . . 3.5.4 Calculation Commands . . . . . . . . . . . . . Detailed TMCL Command Descriptions . . . . . . . . . . . . . . . . . . |
|  | 16 |  |
|  | 16 |  |
| 3.6 . . . . | 3.6 . . . . | 3.6 . . . . |
| 3.6.1 ROR (Rotate Right) . . . . . 3.6.2 ROL (Rotate Left) . . . . . . | 17 | 3.6.1 ROR (Rotate Right) . . . . . 3.6.2 ROL (Rotate Left) . . . . . . |
| 3.6.3 MST (Motor Stop) . . . . | 18 | 3.6.3 MST (Motor Stop) . . . . |
| . . 3.6.4 MVP (Move to Position) . . | 19 | . . 3.6.4 MVP (Move to Position) . . |
| 3.6.5 SAP (Set Axis Parameter) . | 21 | 3.6.5 SAP (Set Axis Parameter) . |
| . . | 22 | . . |
| . . . 3.6.6 GAP (Get Axis Parameter) . . . . . | . . . 3.6.6 GAP (Get Axis Parameter) . . . . . | . . . 3.6.6 GAP (Get Axis Parameter) . . . . . |
| . 3.6.7 STAP (Store Axis Parameter) . . . . 3.6.8 RSAP (Restore Axis Parameter) . . . . | 23 | . 3.6.7 STAP (Store Axis Parameter) . . . . 3.6.8 RSAP (Restore Axis Parameter) . . . . |
|  | 24 25 |  |
| 3.6.9 SGP (Set Global Parameter) . . . | 3.6.9 SGP (Set Global Parameter) . . . | 3.6.9 SGP (Set Global Parameter) . . . |
| . 3.6.10 GGP (Get Global Parameter) . . . . | 26 27 | . 3.6.10 GGP (Get Global Parameter) . . . . |
| 3.6.11 STGP (Store Global Parameter) . 3.6.12 RSGP (Restore Global Parameter) . . . | 28 | 3.6.11 STGP (Store Global Parameter) . 3.6.12 RSGP (Restore Global Parameter) . . . |
| 3.6.13 CALC (Calculate) . . . . . . . . . . . . . | 29 | 3.6.13 CALC (Calculate) . . . . . . . . . . . . . |
| 3.6.14 COMP (Compare) . . . | 31 | 3.6.14 COMP (Compare) . . . |
| . . 3.6.15 JC (Jump conditional) . . . | 32 | . . 3.6.15 JC (Jump conditional) . . . |
| . 3.6.16 JA (Jump always) . . . . . . | 34 | . 3.6.16 JA (Jump always) . . . . . . |
| . . . . . 3.6.17 CSUB (Call Subroutine) . . . . . . . | 35 36 | . . . . . 3.6.17 CSUB (Call Subroutine) . . . . . . . |
| 3.6.18 RSUB (Return from Subroutine) | 3.6.18 RSUB (Return from Subroutine) | 3.6.18 RSUB (Return from Subroutine) |
| . . . . . 3.6.19 WAIT (Wait for an Event to occur) . . | 37 | . . . . . 3.6.19 WAIT (Wait for an Event to occur) . . |
| . . . . . . 3.6.20 STOP (Stop TMCL Program Execution - End | 39 | . . . . . . 3.6.20 STOP (Stop TMCL Program Execution - End |
| 3.6.21 CALCX (Calculate using the X Register) . . . | 40 | 3.6.21 CALCX (Calculate using the X Register) . . . |
| 3.6.22 AAP (Accu to Axis Parameter) . . . . . . . 3.6.23 AGP (Accu to Global Parameter) . . . . . | 42 | 3.6.22 AAP (Accu to Axis Parameter) . . . . . . . 3.6.23 AGP (Accu to Global Parameter) . . . . . |
| 3.6.24 CLE (Clear Error Flags) . . . . . . . . | 3.6.24 CLE (Clear Error Flags) . . . . . . . . | 3.6.24 CLE (Clear Error Flags) . . . . . . . . |
| 3.6.25 Customer specific Command | 46 | 3.6.25 Customer specific Command |
| . . . . . . . . Extensions (UF0...UF7 3.6.26 TMCL Control Commands . . . . . . . . . . . | 47 | . . . . . . . . Extensions (UF0...UF7 3.6.26 TMCL Control Commands . . . . . . . . . . . |
| Axis Parameters | 53 | Axis Parameters |
|  | 49 |  |
| 4 5 Global Parameters 5.1 Bank 0 . . . . . . . . . . | 53 | 4 5 Global Parameters 5.1 Bank 0 . . . . . . . . . . |

4

<!-- image -->

1

Features

5.2

Bank 2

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

54

| 6 TMCL Programming Techniques and Structure Initialization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 6 TMCL Programming Techniques and Structure Initialization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 55 55 |
| - | - | - |
| 6.1 6.2 | . . . . . 55 |  |
|  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| 6.3 6.4 | Main Loop . . . . . . . . . . . . . . . . . . . . Using Symbolic Constants . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Using Variables . . . . . . . . . . . . . . . . . | 55 56 |
| 6.5 | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 57 |
| Using Subroutines 6.6 | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| Combining Direct 6.7 | Mode and Standalone Mode . . . . . . . . . . . . . . . . . . . . . . . . . . . | 57 |
| Make the TMCL | Program start automatically . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 58 |
| 7 Figures Index |  | 59 |
| 8 Tables Index |  | 60 |
| 9 Supplemental 9.1 |  | 61 61 |
|  | Directives Producer Information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Copyright . . . . . . . | 61 |
| 9.2 | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| 9.3 | . . . . . . . . . . . Trademark Designations and Symbols . . . . . . . . . . . . . . . . . Target User . . . . . . . . . . . . . . . . | 61 61 |
| 9.4 | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| 9.5 9.6 | Disclaimer: Life Support Systems . . . . . . . . . . . . . . . . . . . . Disclaimer: Intended Use . . . . . | 61 |
| 9.7 | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 61 62 |
|  | Collateral Documents & Tools . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| 10 |  | 63 |
| Revision History 10.1 Firmware Revision 10.2 Document Revision | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 63 63 |
|  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |

<!-- image -->

## 1 Features

The TMC2300-MOTOR-EVALis an single axis controller/driver module for a 2-phase bipolar stepper motor. The module has been designed for coil currents up to 1.2A RMS and runs of a single 18650 Li-Ion cell on up to 5V DC supply voltage. The TMCL firmware of this module supports direct mode operation through the UART interface and also stand-alone TMCL programming.

## Main characteristics

- Battery powered with onboard Li-Ion cell, max. external supply 4.5V
- 2-phase stepper motor up to 1.2A coil current (2A peak)
- Li-Ion cell charger via USB-C
- StealthChop2™ silent motor operation
- UART for access to TMCL-IDE, configuration, control, and programming
- Stall detection StallGuard4™ in StealthChop mode
- CoolStep™ smart current control

## Software

TMCL remote controlled operation via UART interface and/or stand-alone operation via TMCL programming. PC-based application development software TMCL-IDE available for free. Please see also the separate Hardware Manual.

<!-- image -->

## 2 First Steps with TMCL

In this chapter you can find some hints for your first steps with the TMC2300-MOTOR-EVAL and TMCL. You may skip this chapter if you are already familiar with TMCL and the TMCL-IDE.

## Things that you will need

- Own stepper motor with 4-pin ST-PH connector or use the integrated motor (Goot Motor PM25S048-413)
- Your TMC2300-MOTOR-EVAL.
- Li-Ion battery of type 18650 ( with integrated protection ), not included in the kit
- USB-2-UART cable (3.3V TTL) to connect to onboard UART (RX/TX) header
- USB-C cable (just for charging the battery)
- Latest TMCL-IDE V3.x
1. First of all, you will need a PC with Windows (at least Windows 7) and the TMCL-IDE 3.x installed on it. If you do not have the TMCL-IDE installed on your PC then please download it from the TMCL-IDE product page of Trinamic's website (http://www.trinamic.com) and install it on your PC.

## 2.1 Basic Setup and Getting Started

2. Please also ensure that your TMC2300-MOTOR-EVAL is properly connected and the power supply is properly selected. Please see the TMC2300-MOTOR-EVAL hardware manual for instructions on how to do this. Do not connect or disconnect a motor to or from the module while the module is powered!
4. When the TMC2300-MOTOR-EVAL is connected properly it will be recognized by the TMCL-IDE in the connected devices tree so that it can be used. Verify that the TMC2300-MOTOR-EVAL is using the latest firmware version. The firmware version is shown in the connected device tree behind the module's name. Check the module page on the Trinamic website for new firmware versions.
3. Then, please start up the TMCL-IDE. After that you can connect your TMC2300-MOTOR-EVAL via the USB-2-UART interface and switch on the power supply (while the TMCL-IDE is running on your PC).

<!-- image -->

Figure 1: Firmware Version

<!-- image -->

5. The TMCL-IDE needs room to show all important information and to provide a good overview. Therefore, arrange the main window related to your needs. We recommend using full screen.

Figure 2: Firmware Version

<!-- image -->

## 2.2 Using the TMCL Direct Mode

In the Direct Mode tool you can choose a TMCL command, enter the necessary parameters and execute the command. For example, choose the command ROL (rotate left). Then choose the appropriate motor (motor 0 if your motor is connected to the motor 0 connector). Now, enter the desired speed. Try entering 500 rpm as the value and then click the Execute button. The motor will now run. Choose the MST (motor stop) command and click Execute again to stop the motor.

At first try to use some TMCL commands in direct mode. In the TMCL-IDE a tree view showing the TMC2300MOTOR-EVALandall tools available for it is displayed. Click on the Direct Mode entry of the tool tree. Now, the Direct Mode tool will pop up.

## 2.3 Changing Axis Parameters

Next you can try changing some settings (also called axis parameters) using the SAP command in direct mode. Choose the SAP command. Then choose the parameter type and the motor number. Last, enter the desired value and click execute to execute the command which then changes the desired parameter. The following table points out the most important axis parameters. Please see chapter 4 for a complete list of all axis parameters.

<!-- image -->

Most important axis parameters

Table 1: Most important Axis Parameters

| Number | Axis Parameter | Description | Range [Units] | Access |
| - | - | - | - | - |
| 0 | Target position | The desired target position in position mode | -2147483648 ...2147483647 [ µ steps] | RW |
| 1 | Actual position | The actual position of the motor. Stop the motor before overwriting it. Should nor- mally only be overwritten for reference po- sition setting. | -2147483648 ...2147483647 [ µ steps] | RW |
| 2 | Target speed | The desired speed in velocity mode. Not valid in position mode. | -32768 ...32767 [pps] | RW |
| 3 | Actual speed | The actual speed of the motor. | -32768 ...32767 [pps] | R |
| 4 | Maximum positioning speed | The maximum speed used for positioning ramps. | 0...32767 [pps] | RW |
| 5 | Maximum acceleration | Maximum acceleration in positioning ramps. Acceleration and deceleration value in velocity mode. | 0 ...2147483647 [pps 2 ] | RW |
| 6 | Maximum current | Motor current used when motor is running. The maximum value is 31 which means 100% of the maximum current of the mod- ule, and 0 means 3.125%. | 0...31 | RW |

## 2.4 Testing with a simple TMCL Program

Now, test the TMCL stand alone mode with a simple TMCL program. To type in, assemble and download the program, you will need the TMCL creator. This is also a tool that can be found in the tool tree of the TMCL-IDE. Click the TMCL creator entry to open the TMCL creator. In the TMCL creator, type in the following little TMCL program:

```
✶ ❙❆/a80 ✻✱ ✵✱ ✶✻ ✴✴/a115❡/a116 /a114 ✉ ♥ ❝✉/a114 /a114 ❡ ♥ /a116 ❙❆/a80 ✼✱ ✵✱ ✽ ✴✴/a115❡/a116 /a115 /a116 ❛ ♥ ❞ /a115 /a116 ✐ ❧ ❧ ❝✉/a114 /a114 ❡ ♥ /a116 ✸ ❙❆/a80 ✶✹✵✱ ✵✱ ✸✷ ✴✴/a115❡/a116 ♠✐❝/a114♦/a115 /a116 ❡ ♣ ♣ ✐ ♥ ❣ ❙❆/a80 ✶✹✶✱ ✵✱ ✶ ✴✴/a115❡/a116 ✐♥/a116 ❡ /a114 ♣ ♦ ❧ ❛ /a116 ✐ ♦ ♥ ✺ ❙■❖ ✵✱ ✷✱ ✶ ✴✴❡♥❛❜❧❡ /a116 ♠ ❝ ✷ ✸ ✵ ✵ ✼ ❙❆/a80 ✺✱ ✵✱ ✷✺✵✵ ✴✴/a115❡/a116 ❛❝❝❡❧❡/a114❛/a116✐♦♥ ✾ ❘❖❘ ✵✱ ✶✵✵✵✵ ✴✴/a114 ♦ /a116 ❛ /a116 ❡ ♠♦/a116 ♦ /a114 ✶✶ ❲❆■❚ ❚■❈❑❙ ✱ ✵✱ ✺✵✵ ✴✴✇❛✐/a116 ✺/a115 ✶✸ ▼❙❚ ✵ ✴✴/a115/a116 ♦ ♣ ♠♦/a116 ♦ /a114 ❙❚❖/a80 ✴✴/a115/a116 ♦ ♣ ♣/a114 ♦ ❣ /a114 ❛ ♠
```

After you have done that, take the following steps:

<!-- image -->

1. Click the Assemble icon (or choose Assemble from the TMCL menu) in the TMCL creator to assemble the program.
3. Click the Run icon (or choose Run from the TMCL menu) in the TMCL creator to run the program on the module.
2. Click the Download icon (or choose Download from the TMCL menu) in the TMCL creator to donwload the program to the module.

## Also try out the debugging functions in the TMCL creator:

2. Click the Animate button to see the single steps of the program.
1. Click on the Bug icon to start the debugger.
3. You can at any time pause the program, set or reset breakpoints and resume program execution.
4. To end the debug mode click the Bug icon again.

<!-- image -->

## 3 TMCL and the TMCL-IDE - An Introduction

The TMC2300-MOTOR-EVAL supports TMCL direct mode (binary commands). It also implements standalone TMCL program execution. This makes it possible to write TMCL programs using the TMCL-IDE and store them in the memory of the module.

As with most TRINAMIC modules the software running on the microprocessor of the TMC2300-MOTOREVAL consists of two parts, a boot loader and the firmware itself. Whereas the boot loader is installed during production and testing at TRINAMIC and remains untouched throughout the whole lifetime, the firmware can be updated by the user. New versions can be downloaded free of charge from the TRINAMIC website (http://www.trinamic.com).

In direct mode the TMCL communication over RS-232, RS-485, CAN, and USB follows a strict master/slave relationship. That is, a host computer (e.g. PC/PLC) acting as the interface bus master will send a command to the TMC2300-MOTOR-EVAL. The TMCL interpreter on the module will then interpret this command, do the initialization of the motion controller, read inputs and write outputs or whatever is necessary according to the specified command. As soon as this step has been done, the module will send a reply back over the interface to the bus master. Only then should the master transfer the next command.

Every command has a binary representation and a mnemonic. The binary format is used to send commands from the host to a module in direct mode, whereas the mnemonic format is used for easy usage of the commands when developing standalone TMCL applications using the TMCL-IDE (IDE means Integrated Development Environment).

Normally, the module will just switch to transmission and occupy the bus for a reply, otherwise it will stay in receive mode. It will not send any data over the interface without receiving a command first. This way, any collision on the bus will be avoided when there are more than two nodes connected to a single bus. The Trinamic Motion Control Language [TMCL] provides a set of structured motion control commands. Every motion control command can be given by a host computer or can be stored in an EEPROM on the TMCMmodule to form programs that run standalone on the module. For this purpose there are not only motion control commands but also commands to control the program structure (like conditional jumps, compare and calculating).

There is also a set of configuration variables for the axis and for global parameters which allow individual configuration of nearly every function of a module. This manual gives a detailed description of all TMCL commands and their usage.

Every command has a mnemonic and a binary representation. When commands are sent from a host to a module, the binary format has to be used. Every command consists of a one-byte command field, a one-byte type field, a one-byte motor/bank field and a four-byte value field. So the binary representation of a command always has seven bytes. When a command is to be sent via RS-232, RS-485, RS-422 or USB interface, it has to be enclosed by an address byte at the beginning and a checksum byte at the end. In these cases it consists of nine bytes.

<!-- image -->

## 3.1 Binary Command Format

The binary command format with RS-232, RS-485, RS-422 and USB is as follows:

✶✵

## TMCL Command Format

Table 2: TMCL Command Format

| Bytes | Meaning |
| - | - |
| 1 | Module address |
| 1 | Command number |
| 1 | Type number |
| 1 | Motor or Bank number |
| 4 | Value (MSB first!) |
| 1 | Checksum |

The checksum is calculated by accumulating all the other bytes using an 8-bit addition.

| Info | addition. |
| - | - |
| Note | When using the CAN interface, leave out the address byte and the checksum byte. With CAN, the CAN-ID is used as the module address and the checksum is not needed because CAN bus uses hardware CRC checking. |

## 3.1.1 Checksum Calculation

As mentioned above, the checksum is calculated by adding up all bytes (including the module address byte) using 8-bit addition. Here are two examples which show how to do this:

## Checksum calculation in C:

```
✉♥/a115 ✐ ❣ ♥ ❡ ❞ ❝❤❛/a114 ✐✱ ❈❤❡❝❦/a115✉♠ ❀ ✷ ✉♥/a115 ✐ ❣ ♥ ❡ ❞ ❝❤❛/a114 ❈♦♠♠❛♥❞❬✾❪❀ ✹ ✴✴❙❡/a116 /a116 ❤ ❡ ❈♦♠♠❛♥❞ ❛/a114 /a114 ❛ ② /a116 ♦ /a116 ❤ ❡ ❞❡/a115 ✐ /a114 ❡ ❞ ❝♦♠♠❛♥❞ ❈❤❡❝❦/a115✉♠ ❂ ❈♦♠♠❛♥❞❬✵❪❀ ✻ ❢♦/a114 ✭ ✐ ❂✶❀ ✐❁✽❀ ✐✰✰✮ ❈❤❡❝❦/a115✉♠ ✰❂ ❈♦♠♠❛♥❞❬✐❪❀ ✽ ❈♦♠♠❛♥❞❬✽❪❂❈❤❡❝❦/a115✉♠❀ ✴✴✐♥/a115❡/a114/a116 ❝❤❡❝❦/a115✉♠ ❛/a115 ❧❛/a115 /a116 ❜②/a116 ❡ ♦❢ /a116 ❤ ❡ ❝♦♠♠❛♥❞ ✴✴◆♦✇✱ /a115 ❡ ♥ ❞ ✐/a116 /a116 ♦ /a116 ❤ ❡ ♠♦❞✉❧❡
```

Checksum calculation in Delphi:

```
✈❛/a114 ✷ ✐✱ ❈❤❡❝❦/a115✉♠ ✿ ❜②/a116 ❡ ❀ ❈♦♠♠❛♥❞✿ ❛/a114 /a114 ❛ ② ❬ ✵ ✳ ✳ ✽ ❪ ♦❢ ❜②/a116 ❡ ❀ ✹ ✴✴❙❡/a116 /a116 ❤ ❡ ❈♦♠♠❛♥❞ ❛/a114 /a114 ❛ ② /a116 ♦ /a116 ❤ ❡ ❞❡/a115 ✐ /a114 ❡ ❞ ❝♦♠♠❛♥❞ ✻ ✴✴❈❛❧❝✉❧❛/a116❡ /a116 ❤ ❡ ❈❤❡❝❦/a115✉♠ ✿ ✽ ❈❤❡❝❦/a115✉♠ ✿❂ ❈♦♠♠❛♥❞ ❬✵❪❀ ❢♦/a114 ✐✿❂✶ /a116 ♦ ✼ ❞♦ ❈❤❡❝❦/a115✉♠ ✿❂ ❈❤❡❝❦/a115✉♠ ✰ ❈♦♠♠❛♥❞ ❬✐❪❀ ✶✵ ❈♦♠♠❛♥❞❬✽❪✿❂❈❤❡❝❦/a115✉♠❀ ✴✴◆♦✇✱ /a115 ❡ ♥ ❞ /a116 ❤ ❡ ❈♦♠♠❛♥❞ ❛/a114 /a114 ❛ ② ✭✾ ❜②/a116 ❡ /a115 ✮ /a116 ♦ /a116 ❤ ❡ ♠♦❞✉❧❡
```

<!-- image -->

## 3.2 Reply Format

Every time a command has been sent to a module, the module sends a reply. The reply format with RS232, RS-485, RS-422 and USB is as follows:

TMCL Reply Format

Table 3: TMCL Reply Format

| Bytes | Meaning |
| - | - |
| 1 | Reply address |
| 1 | Module address |
| 1 | Status (e.g. 100 means no error) |
| 1 | Command number |
| 4 | Value (MSB first!) |
| 1 | Checksum |

The checksum is also calculated by adding up all the other bytes using an 8-bit

| Info | addition. Do not send the next command before having received the reply! |
| - | - |
| Note | When using CAN interface, the reply does not contain an address byte and a checksum byte. With CAN, the CAN-ID is used as the reply address and the check- sum is not needed because the CAN bus uses hardware CRC checking. |

## 3.2.1 Status Codes

The reply contains a status code. The status code can have one of the following values:

TMCL Status Codes

| Code | Meaning |
| - | - |
| 100 | Successfully executed, no error |
| 101 | Command loaded into TMCL program EEPROM |
| 1 | Wrong checksum |
| 2 | Invalid command |
| 3 | Wrong type |
| 4 | Invalid value |
| 5 | Configuration EEPROM locked |
| 6 | Command not available |

Table 4: TMCL Status Codes

<!-- image -->

## 3.3 Standalone Applications

The module is equipped with a TMCL memory for storing TMCL applications. You can use the TMCLIDE for developing standalone TMCL applications. You can download a program into the EEPROM and afterwards it will run on the module. The TMCL-IDE contains an editor and the TMCL assembler where the commands can be entered using their mnemonic format. They will be assembled automatically into their binary representations. Afterwards this code can be downloaded into the module to be executed there.

<!-- image -->

## 3.4 TMCL Command Overview

This section gives a short overview of all TMCL commands.

Overview of all TMCL Commands Command Number

| Command | Number | Parameter | Description |
| - | - | - | - |
| ROR | 1 | <motor number>, <velocity> | Rotate right with specified velocity |
| ROL | 2 | <motor number>, <velocity> | Rotate left with specified velocity |
| MST | 3 | <motor number> | Stop motor movement |
| MVP | 4 | ABS&#124;REL, <motor number>, <posi- tion&#124;offset> | Move to position (absolute or rela- tive) |
| SAP | 5 | <parameter>, <motor number>, <value> | Set axis parameter (motion control specific settings) |
| GAP | 6 | <parameter>, <motor number> | Get axis parameter (read out motion control specific settings) |
| STAP | 7 | <parameter>, <motor number>, <value> | Store axis parameter (store motion control specific settings) |
| RSAP | 8 | <parameter>, <motor number> | Restore axis parameter (restore mo- tion control specific settings) |
| SGP | 9 | <parameter>, <bank number>, <value> | Set global parameter (module spe- cific settings e.g. communication set- tings or TMCL user variables) |
| GGP | 10 | <parameter>, <bank number> | Get global parameter (read out mod- ule specific settings e.g. communica- tion settings or TMCL user variables) |
| STGP | 11 | <parameter>, <bank number> | Store global parameter (TMCL user variables only) |
| RSGP | 12 | <parameter>, <bank number> | Restore global parameter (TMCL user variables only) |
| CALC | 19 | <operation>, <value> | Aithmetical operation between accu- mulator and direct value |
| COMP | 20 | <value> | Compare accumulator with value |
| JC | 21 | <condition>, <jump address> | Jump conditional |
| JA | 22 | <jump address> | Jump absolute |
| CSUB | 23 | <subroutine address> | Call subroutine |
| RSUB | 24 |  | Return from subroutine |
| WAIT | 27 | <condition>, <motor number>, <ticks> | Wait with further program execution |
| STOP | 28 |  | Stop program execution |
| CALCX | 33 | <operation> | Arithmetical operationbetweenaccu- mulator and X-register |

<!-- image -->

## 3.5.1 Motion Commands

Parameter Description

Table 5: Overview of all TMCL Commands

| AAP | 34 | <parameter>, <motor number> | Accumulator to axis parameter |
| - | - | - | - |
| AGP | 35 | <parameter>, <bank number> | Accumulator to global parameter |
| CLE | 36 | <flag> | Clear an error flag |

## 3.5 TMCL Commands by Subject

These commands control the motion of the motor. They are the most important commands and can be used in direct mode or in standalone mode.

Motion Commands

Table 6: Motion Commands

| Mnemonic | Command number | Meaning |
| - | - | - |
| ROL | 2 | Rotate left |
| ROR | 1 | Rotate right |
| MVP | 4 | Move to position |
| MST | 3 | Motor stop |

These commands are used to set, read and store axis parameters or global parameters. Axis parameters can be set independently for each axis, whereas global parameters control the behavior of the module itself. These commands can also be used in direct mode and in standalone mode.

Parameter Commands

## 3.5.2 Parameter Commands

| Mnemonic | Command number | Meaning |
| - | - | - |
| SAP | 5 | Set axis parameter |
| GAP | 6 | Get axis parameter |
| STAP | 7 | Store axis parameter |
| RSAP | 8 | Restore axis parameter |
| SGP | 9 | Set global parameter |
| GGP | 10 | Get global parameter |
| STGP | 11 | Store global parameter |
| RSGP | 12 | Restore global parameter |

Table 7: Parameter Commands

<!-- image -->

## 3.5.3 Branch Commands

These commands are used to control the program flow (loops, conditions, jumps etc.). Using them in direct mode does not make sense. They are intended for standalone mode only.

Branch Commands

Table 8: Branch Commands

| Mnemonic | Command number | Meaning |
| - | - | - |
| JA | 22 | Jump always |
| JC | 21 | Jump conditional |
| COMP | 20 | Compare accumulator with constant value |
| CSUB | 23 | Call subroutine |
| RSUB | 24 | Return from subroutine |
| WAIT | 27 | Wait for a specified event |
| STOP | 28 | End of a TMCL program |

These commands are intended to be used for calculations within TMCL applications. Although they could also be used in direct mode it does not make much sense to do so.

Calculation Commands

## 3.5.4 Calculation Commands

Table 9: Calculation Commands

| Mnemonic | Command number | Meaning |
| - | - | - |
| CALC | 19 | Calculate using the accumulator and a constant value |
| CALCX | 33 | Calculate using the accumulator and the X register |
| AAP | 34 | Copy accumulator to an axis parameter |
| AGP | 35 | Copy accumulator to a global parameter |

For calculating purposes there is an accumulator (also called accu or A register) and an X register. When executed in a TMCL program (in standalone mode), all TMCL commands that read a value store the result in the accumulator. The X register can be used as an additional memory when doing calculations. It can be loaded from the accumulator.

Whenacommandthat reads a value is executed in direct mode the accumulator will not be affected. This means that while a TMCL program is running on the module (standalone mode), a host can still send commands like GAP and GGP to the module (e.g. to query the actual position of the motor) without affecting the flow of the TMCL program running on the module.

<!-- image -->

## 3.6 Detailed TMCL Command Descriptions

The module specific commands are explained in more detail on the following pages. They are listed according to their command number.

## 3.6.1 ROR (Rotate Right)

## Internal function:

Themotorisinstructedtorotate with a specified velocity in right direction (increasing the position counter). The velocity is given in microsteps per second (pulse per second [pps]).

- First, velocity mode is selected.
- Then, the velocity value is transferred to axis parameter #2 (target velocity).

Related commands:

ROL, MST, SAP, GAP.

Mnemonic:

ROR &lt; axis &gt; , &lt; velocity &gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 1 | 0 | 0 | -2147483648...2147583647 |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Rotate right motor 0, velocity 500. Mnemonic: ROR 0, 500.

Binary Form of ROR 0, 51200

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 01 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | C8 h |
| Value (Byte 0) | 00 h |
| Checksum | CA h |

<!-- image -->

## 3.6.2 ROL (Rotate Left)

## Internal function:

The motor is instructed to rotate with a specified velocity in left direction (decreasing the position counter). The velocity is given in microsteps per second (pulse per second [pps]).

- First, velocity mode is selected.
- Then, the velocity value is transferred to axis parameter #2 (target velocity).

Mnemonic:

ROL &lt; axis &gt; , &lt; velocity &gt;

ROR, MST, SAP, GAP.

Binary Representation

Related commands:

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 2 | 0 | 0 | -2147483648...2147583647 |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Rotate left motor 0, velocity 500. Mnemonic: ROL 0, 500.

Binary Form of ROL 0, 51200

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 02 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | C8 h |
| Value (Byte 0) | 00 h |
| Checksum | CB h |

<!-- image -->

## 3.6.3 MST (Motor Stop)

Internal function: The velocity mode is selected. Then, the target speed (axis parameter #0) is set to zero.

The motor is instructed to stop with a soft stop.

Related commands:

ROR, ROL, SAP, GAP.

Mnemonic:

MST &lt; axis &gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 3 | 0 | 0 | 0 |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Mnemonic:

Stop motor 0.

MST 0.

Binary Form of MST 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 03 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 04 h |

<!-- image -->

## 3.6.4 MVP (Move to Position)

The range of the MVP command is 32 bit signed (-2147483648...2147483647). Positioning can be interrupted using MST, ROL or ROR commands.

With this command the motor will be instructed to move to a specified relative or absolute position. It will use the acceleration/deceleration ramp and the positioning speed programmed into the unit. This command is non-blocking - that is, a reply will be sent immediately after command interpretation and initialization of the motion controller. Further commands may follow without waiting for the motor reaching its end position. The maximum velocity and acceleration as well as other ramp parameters are defined by the appropriate axis parameters. For a list of these parameters please refer to section 4.

Three operation types are available:

- Starting a relative movement by means of an offset to the actual position. In this case, the new resulting position value must not exceed the above mentioned limits, too.
- Moving to an absolute position in the range from -2147483648...2147483647 ( -2 31 ... 2 31 -1 ).

## Note

The distance between the actual position and the new position must not be more than 2147483647 ( 2 31 -1 ) position steps . Otherwise the motor will run in the opposite direction in order to take the shorter distance (caused by 32 bit overflow).

Internal function: A new position value is transferred to the axis parameter #0 (target position). Related commands: SAP, GAP, MST.

Mnemonic:

MVP &lt; ABS|REL &gt; , &lt; axis &gt; , &lt; position|offset &gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 4 | 0 - ABS - absolute | 0 | < position > |
| 4 | 1 - REL - relative | 0 | < offset > |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Move motor 0 to position 90000.

Mnemonic:

MVP ABS, 0, 90000

<!-- image -->

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 04 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 01 h |
| Value (Byte 1) | 5F h |
| Value (Byte 0) | 90 h |
| Checksum | F5 h |

## Example

Move motor 0 from current position 10000 steps backward. Mnemonic: MVP REL, 0, -10000

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 04 h |
| Type | 01 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | FF h |
| Value (Byte 2) | FF h |
| Value (Byte 1) | D8 h |
| Value (Byte 0) | F0 h |
| Checksum | CC h |

<!-- image -->

## 3.6.5 SAP (Set Axis Parameter)

With this command most of the motion control parameters of the module can be specified. The settings will be stored in SRAM and therefore are volatile. That is, information will be lost after power off.

## Info

For a table with parameters and values which can be used together with this command please refer to section 4.

Internal function: The specified value is written to the axis parameter specified by the parameter number. Related commands: GAP, AAP.

## Binary representation

Mnemonic:

SAP &lt;parameter number&gt;, &lt;axis&gt;, &lt;value&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 5 | see chapter 4 | 0 | <value> |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

Example Set the maximum positioning speed for motor 0 to 51200 pps. Mnemonic: SAP 4, 0, 51200.

Binary Form of SAP 4, 0, 51200

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 05 h |
| Type | 04 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | C8 h |
| Value (Byte 0) | 00 h |
| Checksum | D2 h |

<!-- image -->

## 3.6.6 GAP (Get Axis Parameter)

Most motion / driver related parameters of the TMC2300-MOTOR-EVAL can be adjusted using e.g. the SAP command. With the GAP parameter they can be read out. In standalone mode the requested value is also transferred to the accumulator register for further processing purposes (such as conditional jumps). In direct mode the value read is only output in the value field of the reply, without affecting the accumulator.

Info

Internal function:

For a table with parameters and values that can be used together with this command please refer to section 4.

The specified value gets copied to the accumulator. SAP, AAP.

Related commands:

Mnemonic:

GAP &lt;parameter number&gt;, &lt;axis&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 6 | see chapter 4 | 0 | <value> |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | value read by this command |

## Example

Get the actual position of motor 0. Mnemonic: GAP 1, 0.

Binary Form of GAP 1, 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 06 h |
| Type | 01 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 08 h |

<!-- image -->

## 3.6.7 STAP (Store Axis Parameter)

This command is used to store TMCL axis parameters permanently in the EEPROM of the module. This command is mainly needed to store the default configuration of the module. The contents of the user variables can either be automatically or manually restored at power on.

Info For a table with parameters and values which can be used together with this command please refer to dection 4.

Internal function: The axis parameter specified by the type and bank number will be stored in the EEPROM.

Mnemonic:

STAP &lt;parameter number&gt;, &lt;bank&gt;

Related commands:

SAP, AAP, GAP, RSAP.

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 7 | see chapter 4 | 0 | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | 0 (don't care) |

## Example

Store axis parameter #6. Mnemonic: STAP 7, 6.

Binary Form of STAP 6, 12

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 07 h |
| Type | 06 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 0E h |

<!-- image -->

## 3.6.8 RSAP (Restore Axis Parameter)

With this command the contents of an axis parameter can be restored from the EEPROM. By default, all axis parameters are automatically restored after power up. An axis parameter that has been changed before can be reset to the stored value by this instruction.

Info For a table with parameters and values which can be used together with this command please refer to section 4.

Internal function: The axis parameter specified by the type and bank number will be restored from the EEPROM.

Mnemonic:

RSAP &lt;parameter number&gt;, &lt;bank&gt;

Related commands:

SAP, AAP, GAP, RSAP.

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 8 | see chapter 4 | 0 | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | 0 (don't care) |

## Example

Restore axis parameter #6. Mnemonic: RSAP 8, 6.

Binary Form of RSAP 8, 6

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 08 h |
| Type | 06 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 0A h |

<!-- image -->

## 3.6.9 SGP (Set Global Parameter)

With this command most of the module specific parameters not directly related to motion control can be specified and the TMCL user variables can be changed. Global parameters are related to the host interface, peripherals or application specific variables. The different groups of these parameters are organized in banks to allow a larger total number for future products. Currently, bank 0 is used for global parameters, and bank 2 is used for user variables. Bank 3 is used for interrupt configuration. All module settings in bank 0 will automatically be stored in non-volatile memory (EEPROM).

Info

For a table with parameters and values which can be used together with this command please refer to section 5.

Internal function: The specified value will be copied to the global parameter specified by the type and bank number. Most parameters of bank 0 will automatically be stored in non-volatile memory. Related commands: GGP, AGP.

Mnemonic:

SGP &lt;parameter number&gt;, &lt;bank&gt;, &lt;value&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 9 | see chapter 5 | 0/2/3 | <value> |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Set the serial address of the device to 3. Mnemonic: SGP 66, 0, 3.

Binary Form of SGP 66, 0, 3

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 09 h |
| Type | 42 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 03 h |
| Checksum | 4F h |

<!-- image -->

## 3.6.10 GGP (Get Global Parameter)

All global parameters can be read with this function. Global parameters are related to the host interface, peripherals or application specific variables. The different groups of these parameters are organized in banks to allow a larger total number for future products. Currently, bank 0 is used for global parameters, and bank 2 is used for user variables. Bank 3 is used for interrupt configuration.

Info

For a table with parameters and values which can be used together with this command please refer to section 5.

Internal function: The global parameter specified by the type and bank number will be copied to the accumulator register. Related commands: SGP, AGP.

Mnemonic:

GGP &lt;parameter number&gt;, &lt;bank&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 10 | see chapter 5 | 0/2/3 | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | value read by this command |

## Example

Get the serial address of the device. Mnemonic: GGP 66, 0.

Binary Form of GGP 66, 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 0A h |
| Type | 42 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 4D h |

<!-- image -->

## 3.6.11 STGP (Store Global Parameter)

This command is used to store TMCL global parameters permanently in the EEPROM of the module. This commandismainlyneededtostoretheTMCLuservariables (located in bank 2) in the EEPROM of the module, as most other global parameters (located in bank 0) are stored automatically when being modified. The contents of the user variables can either be automatically or manually restored at power on.

## Info

For a table with parameters and values which can be used together with this command please refer to dection 5.2.

Internal function: The global parameter specified by the type and bank number will be stored in the EEPROM.

Mnemonic:

STGP &lt;parameter number&gt;, &lt;bank&gt;

Related commands:

SGP, AGP, GGP, RSGP.

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 11 | see chapter 5.2 | 2 | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | 0 (don't care) |

## Example

Mnemonic:

Store user variable #42.

STGP 42, 2.

Binary Form of STGP 42, 2

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 0B h |
| Type | 2A h |
| Motor/Bank | 02 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 38 h |

<!-- image -->

## 3.6.12 RSGP (Restore Global Parameter)

With this command the contents of a TMCL user variable can be restored from the EEPROM. By default, all user variables are automatically restored after power up. A user variable that has been changed before can be reset to the stored value by this instruction.

For a table with parameters and values which can be used together with this command please refer to section 5.2.

| Info | command please refer to section 5.2. |
| - | - |

Internal function: The global parameter specified by the type and bank number will be restored from the EEPROM.

Mnemonic:

RSGP &lt;parameter number&gt;, &lt;bank&gt;

Related commands:

SGP, AGP, GGP, STGP.

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 12 | see chapter 5.2 | 2 | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | 0 (don't care) |

## Example

Restore user variable #42. Mnemonic: RSGP 42, 2.

Binary Form of RSGP 42, 2

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 0C h |
| Type | 2A h |
| Motor/Bank | 02 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 39 h |

<!-- image -->

## 3.6.13 CALC (Calculate)

A value in the accumulator variable, previously read by a function such as GAP (get axis parameter) can be modified with this instruction. Nine different arithmetic functions can be chosen and one constant operand value must be specified. The result is written back to the accumulator, for further processing like comparisons or data transfer. This command is mainly intended for use in standalone mode.

Related commands: CALCX, COMP, AAP, AGP, GAP, GGP, GIO.

## Binary representation

Mnemonic:

CALC &lt;operation&gt;, &lt;operand&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 19 | 0 ADD - add to accumulator 1 SUB - subtract from accumulator 2 MUL - multiply accumulator by 3 DIV - divide accumulator by 4 MOD-modulo divide accumulator by 5 AND - logical and accumulator with 6 OR - logical or accumulator with 7 XOR - logical exor accumulator with 8 NOT - logical invert accumulator 9 LOAD - load operand into accumulator | 0 (don't care) | <operand> |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | the operand (don't care) |

## Example

Multiply accumulator by -5000. Mnemonic: CALC MUL, -5000

<!-- image -->

Binary Form of CALC MUL, -5000

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 13 h |
| Type | 02 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | FF h |
| Value (Byte 2) | FF h |
| Value (Byte 1) | EC h |
| Value (Byte 0) | 78 h |
| Checksum | 78 h |

Reply (Status=no error, value=-5000:

| Field | Value |
| - | - |
| Host address | 02 h |
| Target address | 01 h |
| Status | 64 h |
| Instruction | 13 h |
| Value (Byte 3) | FF h |
| Value (Byte 2) | FF h |
| Value (Byte 1) | EC h |
| Value (Byte 0) | 78 h |
| Checksum | DC h |

<!-- image -->

## 3.6.14 COMP (Compare)

Internal function: The accumulator register is compared with the sepcified value. The internal arithmetic status flags are set according to the result of the comparison. These can then control e.g. a conditional jump. Related commands: JC, GAP, GGP, GIO, CALC, CALCX.

The specified number is compared to the value in the accumulator register. The result of the comparison can for example be used by the conditional jump (JC) instruction. This command is intended for use in standalone operation only.

Mnemonic:

COMP &lt;operand&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 20 | 0 (don't care) | 0 (don't care) | <operand> |

## Example

Jump to the address given by the label when the position of motor #0 is greater than or equal to 1000.

```
✶ ●❆/a80 ✶✱ ✵ ✴✴❣❡/a116 ❛❝/a116 ✉ ❛ ❧ ♣♦/a115 ✐ /a116 ✐ ♦ ♥ ♦❢ ♠♦/a116 ♦ /a114 ✵ ❈❖▼/a80 ✶✵✵✵ ✴✴❝♦♠♣❛/a114❡ ❛❝/a116 ✉ ❛ ❧ ✈❛❧✉❡ ✇✐/a116 ❤ ✶✵✵✵ ❏❈ ●❊✱ ▲❛❜❡❧ ✴✴❥✉♠♣ /a116 ♦ ▲❛❜❧❡ ✐❢ ❣/a114 ❡ /a116 ❡ /a114 ♦/a114 ❡/a113 ✉ ❛ ❧ /a116 ♦ ✶✵✵✵
```

## Binary Form of COMP 1000

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 14 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 03 h |
| Value (Byte 0) | E8 h |
| Checksum | 00 h |

✸

<!-- image -->

## 3.6.15 JC (Jump conditional)

Internal function: The TMCL program counter is set to the value passed to this command if the status flags are in the appropriate states.

The JC instruction enables a conditional jump to a fixed address in the TMCL program memory, if the specified condition is met. The conditions refer to the result of a preceding comparison. Please refer to COMP instruction for examples. This command is intended for standalone operation only.

Related commands: JA, COMP, WAIT, CLE.

Mnemonic: JC &lt;condition&gt;, &lt;label&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 21 | 0 ZE - zero 1 NZ - not zero 2 EQ - equal 3 NE - not equal 4 GT - greater 5 GE - greater/equal 6 LT - lower 7 LE - lower/equal 8 ETO - time out 9 EAL - external alarm 10 EDV - deviation | 0 (don't care) | <jump address> |
| 21 | error |  |  |
| 21 | error |  |  |
| 21 | 11 EPO - position error |  |  |
| 21 |  |  |  |
| 21 |  |  |  |
| 21 |  |  |  |
| 21 |  |  |  |
| 21 |  |  |  |
| 21 |  |  |  |
| 21 |  |  |  |
| 21 |  |  |  |

## Example

Jump to the address given by the label when the position of motor #0 is greater than or equal to 1000.

```
✶ ●❆/a80 ✶✱ ✵ ✴✴❣❡/a116 ❛❝/a116 ✉ ❛ ❧ ♣♦/a115 ✐ /a116 ✐ ♦ ♥ ♦❢ ♠♦/a116 ♦ /a114 ✵ ❈❖▼/a80 ✶✵✵✵ ✴✴❝♦♠♣❛/a114❡ ❛❝/a116 ✉ ❛ ❧ ✈❛❧✉❡ ✇✐/a116 ❤ ✶✵✵✵ ❏❈ ●❊✱ ▲❛❜❡❧ ✴✴❥✉♠♣ /a116 ♦ ▲❛❜❧❡ ✐❢ ❣/a114 ❡ /a116 ❡ /a114 ♦/a114 ❡/a113 ✉ ❛ ❧ /a116 ♦ ✳✳✳
```

```
✸ ✶✵✵✵ ✺ ▲❛❜❡❧✿ ❘❖▲ ✵✱ ✶✵✵✵
```

<!-- image -->

Binary form of JC GE, Label as-

| suming Label at address 10 | suming Label at address 10 |
| - | - |
| Field | Value |
| Target address | 01 h |
| Instruction number | 15 h |
| Type | 05 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 0A h |
| Checksum | 25 h |

<!-- image -->

## 3.6.16 JA (Jump always)

Internal function: The TMCL program counter is set to the value passed to this command.

Jump to a fixed address in the TMCL program memory. This command is intended for standalone operation only.

Related commands: JC, WAIT, CSUB.

Mnemonic: JA &lt;label&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 22 | 0 (don't care) | 0 (don't care) | <jump address> |

## Example

An infinite loop in TMCL:

```
✶ ▲♦♦♣✿ ▼❱/a80 ❆❇❙✱ ✵✱ ✺✶✷✵✵ ✸ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ▼❱/a80 ❆❇❙✱ ✵✱ ✵ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ❏❆ ▲♦♦♣
```

Binary form of the JA Loop command when the label Loop is at address 10:

Binary Form of JA Loop (assum-

| ing Loop at address 10) | ing Loop at address 10) |
| - | - |
| Field | Value |
| Target address | 01 h |
| Instruction number | 16 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 0A h |
| Checksum | 21 h |

```
✺
```

<!-- image -->

## 3.6.17 CSUB (Call Subroutine)

Internal function: the actual TMCL program counter value is saved to an internal stack, afterwards overwritten with the passed value. The number of entries in the internal stack is limited to 8. This also limits nesting of subroutine calls to 8. The command will be ignored if there is no more stack space left.

This function calls a subroutine in the TMCL program memory. It is intended for standalone operation only.

Related commands: RSUB, JA.

Mnemonic: CSUB &lt;label&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 23 | 0 (don't care) | 0 (don't care) | <subroutine address> |

## Example

Call a subroutine:

```
▲♦♦♣✿ ✷ ▼❱/a80 ❆❇❙✱ ✵✱ ✶✵✵✵✵ ❈❙❯❇ ❙✉❜❲ ✴✴❙❛✈❡ ♣/a114 ♦ ❣ /a114 ❛ ♠ ❝♦✉♥/a116❡/a114 ❛♥❞ ❥✉♠♣ /a116 ♦ ❧❛❜❡❧ ❙✉❜❲ ✹ ▼❱/a80 ❆❇❙✱ ✵✱ ✵ ❈❙❯❇ ❙✉❜❲ ✴✴❙❛✈❡ ♣/a114 ♦ ❣ /a114 ❛ ♠ ❝♦✉♥/a116❡/a114 ❛♥❞ ❥✉♠♣ /a116 ♦ ❧❛❜❡❧ ❙✉❜❲ ✻ ❏❆ ▲♦♦♣ ✽ ❙✉❜❲✿ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ✶✵ ❲❆■❚ ❚■❈❑❙ ✱ ✵✱ ✺✵ ❘❙❯❇ ✴✴❈♦♥/a116✐♥✉❡ ✇✐/a116 ❤ /a116 ❤ ❡ ❝♦♠♠❛♥❞ ❢♦❧❧♦✇✐♥❣ /a116 ❤ ❡ ❈❙❯❇ ❝♦♠♠❛♥❞
```

| (assuming SubW at address 100) | (assuming SubW at address 100) |
| - | - |
| Field | Value |
| Target address | 01 h |
| Instruction number | 17 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 64 h |
| Checksum | 7C h |

Binary form of CSUB SubW

<!-- image -->

## 3.6.18 RSUB (Return from Subroutine)

Internal function: the TMCL program counter is set to the last value saved on the stack. The command will be ignored if the stack is empty.

Return from a subroutine to the command after the CSUB command. This command is intended for use in standalone mode only.

Related commands: CSUB.

Mnemonic:

RSUB

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 24 | 0 (don't care) | 0 (don't care) | 0 (don't care) |

## Example

Please see the CSUB example (section 3.6.17). Binary form:

Binary Form of RSUB

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 18 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 19 h |

<!-- image -->

## 3.6.19 WAIT (Wait for an Event to occur)

- TICKS: Wait until the number of timer ticks specified by the &lt;ticks&gt; parameter has been reached.

This instruction interrupts the execution of the TMCL program until the specified condition is met. This command is intended for standalone operation only. There are five different wait conditions that can be used:

- POS: Wait until the target position of the motor specified by the &lt;motor&gt; parameter has been reached. An optional timeout value (0 for no timeout) must be specified by the &lt;ticks&gt; parameter.
- LIMSW: Wait until a limit switch of the motor specified by the &lt;motor&gt; parameter has been triggered. An optional timeout value (0 for no timeout) must be specified by the &lt;ticks&gt; parameter.
- REFSW: Wait until the reference switch of the motor specified by the &lt;motor&gt; parameter has been triggered. An optional timeout value (0 for no timeout) must be specified by the &lt;ticks&gt; parameter.
- RFS: Wait until the reference search of the motor specified by the &lt;motor&gt; field has been reached. An optional timeout value (0 for no timeout) must be specified by the &lt;ticks&gt; parameter.

The timeout flag (ETO) will be set after a timeout limit has been reached. You can then use a JC ETO command to check for such errors or clear the error using the CLE command.

Special case for the &lt;ticks&gt; parameter: When this parameter is set to -1 the contents of the accumulator register will be taken for this value. So for example WAIT TICKS, 0, -1 will wait as long as specified by the value store in the accumulator. The accumulator must not contain a negative value when using this option.

Internal function: the TMCL program counter will be held at the address of this WAIT command until the condition is met or the timeout has expired.

Related commands: JC, CLE.

Mnemonic: WAIT &lt;condition&gt;, &lt;motor number&gt;, &lt;ticks&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 27 | 0 TICKS - timer ticks | 0 (don't care) | <no. of ticks to wait 1 > |
| 27 | 1 POS - target position reached | <motor number> | <no. of ticks for timeout 1 > 0 for no timeout |
| 27 | 2 REFSW - reference switch | <motor number> | <no. of ticks for timeout 1 > 0 for no timeout |
| 27 | 3 LIMSW - limit switch | <motor number> | <no. of ticks for timeout 1 > 0 for no timeout |
| 27 | 4 RFS - reference search completed | <motor number> | <no. of ticks for timeout 1 > 0 for no timeout |

## Example

1 one tick is 10 milliseconds

<!-- image -->

Wait for motor 0 to reach its target position, without timeout. Mnemonic: WAIT POS, 0, 0

## Binary Form of WAIT POS, 0, 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 1B h |
| Type | 01 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 1D h |

<!-- image -->

## 3.6.20 STOP (Stop TMCL Program Execution - End of TMCL Program)

Internal function: Execution of a TMCL program in standalone mode will be stopped.

This command stops the execution of a TMCL program. It is intended for use in standalone operation only.

Related commands: none.

Mnemonic:

STOP

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 28 | 0 (don't care) | 0 (don't care) | 0 (don't care) |

## Example

Mnemonic:

STOP

Binary Form of STOP

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 1C h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 1D h |

Binary Representation

<!-- image -->

## 3.6.21 CALCX (Calculate using the X Register)

This instruction is very similar to CALC, but the second operand comes from the X register. The X register can be loaded with the LOAD or the SWAP type of this instruction. The result is written back to the accumulator for further processing like comparisons or data transfer. This command is mainly intended for use in standalone mode.

CALC, COMP, JC, AAP, AGP, GAP, GGP, GIO.

Mnemonic:

CALCX &lt;operation&gt;

Binary Representation

Related commands:

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 33 | 0 ADD - add X register to accumulator 1 SUB - subtract X register from accumulator 2 MUL - multiply accumulator by X register 3 DIV - divide accumulator by X register 4 MOD-modulo divide accumulator by X register 5 AND - logical and accumulator with X register 6 OR - logical or accumulator with X register 7 XOR - logical exor accumulator with X register 8 NOT - logical invert X register 9 LOAD - copy accumulator to X register 10 SWAP - swap accumulator and X register | 0 (don't care) | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Multiply accumulator and X register. Mnemonic: CALCX MUL

<!-- image -->

## Binary Form of CALCX MUL

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 21 h |
| Type | 02 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 24 h |

<!-- image -->

## 3.6.22 AAP (Accu to Axis Parameter)

The content of the accumulator register is transferred to the specified axis parameter. For practical usage, the accumulator has to be loaded e.g. by a preceding GAP instruction. The accumulator may have been modified by the CALC or CALCX (calculate) instruction. This commandis mainly intended for use in standalone mode.

## Info

For a table with parameters and values which can be used together with this command please refer to section 4.

Related commands: AGP, SAP, GAP, SGP, GGP, GIO, GCO, CALC, CALCX.

Mnemonic: AAP &lt;parameter number&gt;, &lt;motor number&gt;

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 34 | see chapter 4 | 0 | <value> |

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Position motor #0 by a potentiometer connected to analog input #0:

```
✶ ❙/a116 ❛ /a114 /a116 ✿ ●■❖ ✵✱✶ ✴✴❣❡/a116 ✈❛❧✉❡ ♦❢ ❛♥❛❧♦❣ ✐♥♣✉/a116 ❧✐♥❡ ✵ ✸ ❈❆▲❈ ▼❯▲✱ ✹ ✴✴♠✉❧/a116✐♣❧② ❜② ✹ ❆❆/a80 ✵✱✵ ✴✴/a116 /a114 ❛ ♥ /a115 ❢ ❡ /a114 /a114 ❡ /a115 ✉ ❧ /a116 /a116 ♦ /a116 ❛ /a114 ❣ ❡ /a116 ♣♦/a115 ✐ /a116 ✐ ♦ ♥ ♦❢ ♠♦/a116 ♦ /a114 ✵ ✺ ❏❆ ❙/a116 ❛ /a114 /a116 ✴✴❥✉♠♣ ❜❛❝❦ /a116 ♦ /a115 /a116 ❛ /a114 /a116
```

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 22 h |
| Type | 00 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 23 h |

<!-- image -->

## 3.6.23 AGP (Accu to Global Parameter)

The content of the accumulator register is transferred to the specified global parameter. For practical usage, the accumulator has to be loaded e.g. by a preceding GAP instruction. The accumulator may have been modified by the CALC or CALCX (calculate) instruction. This command is mainly intended for use in standalone mode.

Info

For an overview of parameter and bank indices that can be used with this command please see section 5.

AAP, SGP, GGP, SAP, GAP, GIO.

Mnemonic:

AGP &lt;parameter number&gt;, &lt;bank number&gt;

Binary Representation

Related commands:

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 35 | <parameter number> | 0/2/3 <bank number> | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Copy accumulator to user variable #42: Mnemonic: AGP 42, 2

Binary Form of AGP 42, 2

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 23 h |
| Type | 2A h |
| Motor/Bank | 02 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 50 h |

<!-- image -->

## 3.6.24 CLE (Clear Error Flags)

- ALL: clear all error flags.

This command clears the internal error flags. It is mainly intended for use in standalone mode. The following error flags can be cleared by this command (determined by the &lt;flag&gt; parameter):

- ETO: clear the timeout flag.
- EDV: clear the deviation flag.
- EAL: clear the external alarm flag.
- EPO: clear the position error flag.

## Related commands: JC, WAIT.

## Mnemonic:

CLE &lt;flags&gt;

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 36 | 0 ALL - all flags 1 - (ETO) timeout flag 2 - (EAL) alarm flag 3 - (EDV) deviation flag 4 - (EPO) position flag 5 - (ESD) shutdown flag | 0 (don't care) | 0 (don't care) |

Reply in Direct Mode

| Status | Value |
| - | - |
| 100 - OK | don't care |

## Example

Reset the timeout flag. Mnemonic: CLE ETO

Binary Representation Binary Form of CLE ETO

<!-- image -->

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 24 h |
| Type | 01 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 26 h |

<!-- image -->

## 3.6.25 Customer specific Command Extensions (UF0...UF7 - User Functions)

Related commands: none.

These commands are used for customer specific extensions of TMCL. They will be implemented in C by Trinamic. Please contact the sales department of Trinamic Motion Control GmbH &amp; Co KG if you need a customized TMCL firmware.

Mnemonic:

UF0...UF7

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 64...71 | <user defined> | 0 <user defined> | 0 <user defined> |

Reply in Direct Mode Binary Representation

| Status | Value |
| - | - |
| 100 - OK | user defined |

<!-- image -->

## 3.6.26 TMCL Control Commands

The motor/bank parameter is not used by any of these functions and thus is not listed in the table. It should always be set to 0 with these commands.

There is a set of TMCL commands which are called TMCL control commands. These commands can only be used in direct mode and not in a standalone program. For this reason they only have opcodes, but no mnemonics. Most of these commands are only used by the TMCL-IDE (in order to implement e.g. the debugging functions in the TMCL creator). Some of them are also interesting for use in custom host applications, for example to start a TMCL routine on a module, when combining direct mode and standalone mode (please see also section 6.6. The following table lists all TMCL control commands.

TMCL Control Commands Instruction Description Type Especially the commands 128, 129, 131, 136 and 255 are interesting for use in custom host applications. The other control commands are mainly being used by the TMCL-IDE.

| Instruction | Description | Type | Value |
| - | - | - | - |
| 128 - stop application | stop a running TMCL application | 0 (don't care) | 0 (don't care) |
| 129 - run application | start or continue TMCL program execution | 0 - from current address 1 - from specific address | 0 (don't care) starting ad- dress |
| 130 - step application | execute only the next TMCL command | 0 (don't care) | 0 (don't care) |
| 131 - reset application | Stop a running TMCL program. Reset program counter and stack pointer to zero. Reset accumulator and X register to zero. Reset all flags. | 0 (don't care) | 0 (don't care) |
| 132 - enter download mode | All following commands (except control commands) are not executed but stored in the TMCL memory. | 0 (don't care) | start address for download |
| 133 - exit download mode | End the download mode. All following commands are executed normally again. | 0 (don't care) | 0 (don't care) |
| 134 - read program memory | Return contents of the specified program memory location (special reply format). | 0 (don't care) | address of memory loca- tion |

<!-- image -->

Table 10: TMCL Control Commands

| 135 - get application status | Return information about the current status, depending on the type field. | 0 - return mode, wait flag, memory pointer 1 - return mode, wait flag, program counter 2 - return accumulator 3 - return X register | 0 (don't care) |
| - | - | - | - |
| 136 - get firmware version | Return firmware version in string format (special reply) or binary format). | 0 - string format 1 - binary format | 0 (don't care) |
| 137 - restore factory settings | Reset all settings in the EEPROM to their factory defaults. This command does not send a reply. | 0 (don't care) | set to 1234 |
| 255 - software reset | Restart the CPU of the module (like a power cycle). The reply of this command might not always get through. | 0 (don't care) | set to 1234 |

<!-- image -->

Value

## 4 Axis Parameters

Most motor controller features of the TMC2300-MOTOR-EVAL module are controlled by axis parameters. Axis parameters can be modified or read using SAP, GAP and AAP commands. Some axis parameters can also be stored to or restored from the EEPROM using STAP and RSAP commands. This chapter describes all axis parameters that can be used on the TMC2300-MOTOR-EVAL module.

All Axis Parameters of the TMC2300-MOTOR-EVAL Module Number Axis Parameter Description Range [Units]

| Number | Axis Parameter | Description | Range [Units] | Access |
| - | - | - | - | - |
| 0 | Target position | The desired target position in position mode | -2147483648 ...2147483647 [ µ steps] | RW |
| 1 | Actual position | The actual position of the motor. Stop the mo- tor before overwriting it. Should normally only be overwritten for reference position setting. | -2147483648 ...2147483647 [ µ steps] | RW |
| 2 | Target speed | The desired speed in velocity mode. Not valid in position mode. | -32768 ...32767 [pps] | RW |
| 3 | Actual speed | The actual speed of the motor. | -32768 ...32767 [pps] | R |
| 4 | Maximum positioning speed | The maximum speed used for positioning ramps. | 0...32767 [pps] | RW |
| 5 | Maximum acceleration | Maximum acceleration in positioning ramps. Acceleration and deceleration value in velocity mode. | 0 ...2147483647 [pps 2 ] | RW |
| 6 | Maximum current | Motor current used whenmotoris running. The maximum value is 31 which means 100% of the maximum current of the module, and 0 means 3.125%. | 0...31 | RW |
| 7 | Standby current | Thecurrentusedwhenthemotorisnotrunning. The maximumvalue is 31 which means 100% of the maximumcurrent of the module. This value should be as low as possible so that the motor can cool down when it is not moving. | 0...31 | RW |
| 8 | Position reached flag | This flag is always set when target position and actual position are equal. | 0/1 | R |
| 29 | Measured speed | Speed measured by the motor driver. | 0...7999774 [pps] | R |
| 100 | Step Generator | If not 0, generates the specified steps per second by the internal step Generator of the TMC2300 | -2147483648 ...2147483647 | RW |

<!-- image -->

Access Number Axis Parameter Description Range [Units]

|  |  |  |  |  | full |  |  |
| - | - | - | - | - | - | - | - |
| 140 | Microstep resolution | Microstep 0 | resolutions fullstep | per | step: | 0..8 | RW |
|  |  | 1 | halfstep |  |  |  |  |
|  |  | 2 | 4 microsteps |  |  |  |  |
|  |  | 3 | 8 microsteps |  |  |  |  |
|  |  | 4 | 16 microsteps |  |  |  |  |
|  |  | 5 | 32 microsteps |  |  |  |  |
|  |  | 6 | 64 microsteps |  |  |  |  |
|  |  | 7 | 128 microsteps |  |  |  |  |
|  |  | 8 | 256 microsteps |  |  |  |  |
| 141 | Microstep interpolation enable | Interpolate from selected microstep resolution to 256 microsteps. With this option activated, each microstepstep will internally be executed as some 1/256 microsteps. This causes the mo- tor to run as smooth as with 256 microsteps res- olution. | Interpolate from selected microstep resolution to 256 microsteps. With this option activated, each microstepstep will internally be executed as some 1/256 microsteps. This causes the mo- tor to run as smooth as with 256 microsteps res- olution. | Interpolate from selected microstep resolution to 256 microsteps. With this option activated, each microstepstep will internally be executed as some 1/256 microsteps. This causes the mo- tor to run as smooth as with 256 microsteps res- olution. | Interpolate from selected microstep resolution to 256 microsteps. With this option activated, each microstepstep will internally be executed as some 1/256 microsteps. This causes the mo- tor to run as smooth as with 256 microsteps res- olution. | 0/1 | RW |
| 162 | Chopper blank time | 1 - step Selects the comparator blank time. This time needs to safely cover the switching event and the duration of the ringing on the sense resis- tor. Normally leave at the default value. | interpolation on | 1 - step Selects the comparator blank time. This time needs to safely cover the switching event and the duration of the ringing on the sense resis- tor. Normally leave at the default value. | 1 - step Selects the comparator blank time. This time needs to safely cover the switching event and the duration of the ringing on the sense resis- tor. Normally leave at the default value. | 0...3 | RW |
| 168 | SmartEnergy current minimum (SEIMIN) | Sets the lower motor current limit for CoolStep operation by scaling the maximum current (see axis parameter 6) value. Minimum motor current: 0 - 1 of CS 1 - of CS | Sets the lower motor current limit for CoolStep operation by scaling the maximum current (see axis parameter 6) value. Minimum motor current: 0 - 1 of CS 1 - of CS | Sets the lower motor current limit for CoolStep operation by scaling the maximum current (see axis parameter 6) value. Minimum motor current: 0 - 1 of CS 1 - of CS | Sets the lower motor current limit for CoolStep operation by scaling the maximum current (see axis parameter 6) value. Minimum motor current: 0 - 1 of CS 1 - of CS | 0/1 | RW |
| 169 | SmartEnergy current down step | 1 4 Sets the number of StallGuard2 readings above the upper threshold necessary for each current decrement of the motor current. Number of StallGuard2 measurements per decrement: Scaling: 0...3: 32, 8, 2, 1 0: slow decrement 3: fast decrement | 1 4 Sets the number of StallGuard2 readings above the upper threshold necessary for each current decrement of the motor current. Number of StallGuard2 measurements per decrement: Scaling: 0...3: 32, 8, 2, 1 0: slow decrement 3: fast decrement | 1 4 Sets the number of StallGuard2 readings above the upper threshold necessary for each current decrement of the motor current. Number of StallGuard2 measurements per decrement: Scaling: 0...3: 32, 8, 2, 1 0: slow decrement 3: fast decrement | 1 4 Sets the number of StallGuard2 readings above the upper threshold necessary for each current decrement of the motor current. Number of StallGuard2 measurements per decrement: Scaling: 0...3: 32, 8, 2, 1 0: slow decrement 3: fast decrement | 0...3 | RW |
| 170 | SmartEnergy hysteresis | Sets the distance between the lower and the up- per threshold for StallGuard2 reading. Above the upper threshold the motor current be- comes decreased. Hysteresis: ([ AP 172]+1) ∗ 32 Upper StallGuard threshold: ([ AP 172] + [ AP 170] +1) ∗ 32 | Sets the distance between the lower and the up- per threshold for StallGuard2 reading. Above the upper threshold the motor current be- comes decreased. Hysteresis: ([ AP 172]+1) ∗ 32 Upper StallGuard threshold: ([ AP 172] + [ AP 170] +1) ∗ 32 | Sets the distance between the lower and the up- per threshold for StallGuard2 reading. Above the upper threshold the motor current be- comes decreased. Hysteresis: ([ AP 172]+1) ∗ 32 Upper StallGuard threshold: ([ AP 172] + [ AP 170] +1) ∗ 32 | Sets the distance between the lower and the up- per threshold for StallGuard2 reading. Above the upper threshold the motor current be- comes decreased. Hysteresis: ([ AP 172]+1) ∗ 32 Upper StallGuard threshold: ([ AP 172] + [ AP 170] +1) ∗ 32 | 0...15 | RW |

<!-- image -->

Access Number Axis Parameter Description Range [Units]

| 171 | SmartEnergy current up step | Sets the current increment step. The current becomes incremented for each measured Stall- Guard2 value below the lower threshold see SmartEnergy hysteresis start). Current incre- ment step size: Scaling: 0...3: 1, 2, 4, 8 0: slow increment 3: fast increment / fast reaction to rising load | 0...3 | RW |
| - | - | - | - | - |
| 172 | SmartEnergy hysteresis start | The lower threshold for the StallGuard2 value (see SmartEnergy current up step). | 0..15 | RW |
| 174 | StallGuard2 threshold | This signed value controls StallGuard2 thresh- old level for stall output and sets the optimum measurement range for readout. A lower value gives a higher sensitivity. Zero is the starting value. A higher value makes StallGuard2 less sensitive and requires more torque to indicate a stall. | 0...255 | RW |
| 180 | SmartEnergy actual current | This status value provides the actual motor cur- rent setting as controlled by CoolStep. The value goes up to the CS value and down to the portion of CS as specified by SEIMIN. Actual motor current scaling factor: 0...31: 1/32, 2/32, ...32/32 | 0...31 | R |
| 181 | Stop on stall | Below this speed motor will not be stopped. Above this speed motor will stop in case Stall- Guard2 load value reaches zero. | 0...2147483647 [pps] | RW |
| 182 | SmartEnergy threshold speed | Above this speed CoolStep becomes enabled. | 0...1048574 [pps] | RW |
| 187 | PWMgradient | Velocity dependent gradient for PWM ampli- tude (StealthChop). Setting this value to 0 turns off StealthChop. | 0..15 | RW |
| 191 | PWM frequency | PWMfrequency selection for StealthChop. 0 - f PWM = 1/1024 · f clk 1 - f PWM = 1/683 · f clk 2 - f PWM = 1/512 · f clk 3 - f PWM = 1/410 · f clk | 0...3 | RW |
| 192 | PWMautoscale | PWM automatic amplitude scaling for Stealth- Chop. 0 - User defined PWM amplitude. The current settings do not have any influence. 1 - Enable automatic current control. | 0...1 | RW |

<!-- image -->

Table 11: All TMC2300-MOTOR-EVAL Axis Parameters

| 204 | Freewheeling mode | Stand still option when the standby current (pa- rameter 7) is set to zero and StealthChop is ac- tive. 0 normal operation 1 freewheeling 2 coil shorted using low side drivers 3 coil shorted using high side drivers | 0...3 | RW |
| - | - | - | - | - |
| 206 | Actual load value | Readout of the actual load value used for stall detection (StallGuard2). | 0...1023 | R |
| 220 | Supply voltage | Actual supply voltage. | 0...51 [1/10V] | RW |

Access

<!-- image -->

## 5 Global Parameters

- Bank 0: Global configuration of the module.

The following sections describe all global parameters that can be used with the SGP, GGP, AGP, STGP and RSGP commands. Global parameters are grouped into banks:

- Bank 2: TMCL user variables.

Parameters with numbers from 64 on configure all settings that affect the overall behaviour of a module. These are things like the serial address, the RS485 baud rate or the CAN bit rate (where appropriate). Changetheseparameterstomeetyourneeds. Thebestandeasiestwaytodothisistousetheappropriate functions of the TMCL-IDE. The parameters with numbers between 64 and 128 are automatically stored in the EEPROM.

## 5.1 Bank 0

## Note

- AnSGPcommandonsuchaparameterwillalwaysstoreit permanently and no extra STGP command is needed.
- Some configurations of the interface (for example baud rates that are not supported by the PC) may leed to the fact that the module cannot be reached any more. In such a case please see the TMC2300-MOTOR-EVAL Hardware Manual on how to reset all parameters to factory default settings.
- Take care when changing these parameters, and use the appropriate functions of the TMCL-IDE to do it in an interactive way.
- Some settings (especially interface bit rate settings) do not take effect immediately. For those settings, power cycle the module after changing them to make the changes take effect.

There are different parameter access types, like read only or read/write. Table 12 shows the different parameter access types used in the global parameter tables.

Meaning of the Letters in the Access Column

Table 12: Meaning of the Letters in the Access Column

| Access type | Command | Description |
| - | - | - |
| R | GGP | Parameter readable |
| W | SGP, AGP | Parameter writable |
| E | STGP, RSGP | Parameter can be stored in the EEPROM |
| A | SGP | Automatically stored in the EEPROM |

<!-- image -->

All Global Parameters of the TMC2300-MOTOR-EVAL Module in Bank 0

Table 13: All Global Parameters of the TMC2300-MOTOR-EVAL Module in Bank 0

| Number | Global Parameter | Description | Description | Range [Units] | Access |
| - | - | - | - | - | - |
| 65 | UART baud rate | 0 1 2 3 4 | 9600 14400 19200 28800 38400 | 0...7 | RWA |
| 77 | Auto start mode | 7 115200 0 - Do not start TMCL application after power up (default). 1 - Start TMCL application automatically af- ter power up. | 7 115200 0 - Do not start TMCL application after power up (default). 1 - Start TMCL application automatically af- ter power up. | 0/1 | RWA |
| 128 | TMCL application status | 0 - stop 1 - run 2 - step 3 - reset | 0 - stop 1 - run 2 - step 3 - reset | 0...3 | R |
| 130 | TMCL program counter | Contains the address of the currently exe- cuted TMCL command. | Contains the address of the currently exe- cuted TMCL command. |  | R |
| 132 | TMCL tick timer | A 32 bit counter that gets incremented by one every millisecond. It can also be reset to any start value. | A 32 bit counter that gets incremented by one every millisecond. It can also be reset to any start value. | 0...2147483647 | RW |

## 5.2 Bank 2

Bank 2 contains general purpose 32 bit variables for use in TMCL applications. They are located in RAM and the first 56 variables can also be stored permanently in the EEPROM. After booting, their values are automatically restored to the RAM. Up to 256 user variables are available. Please see table 12 for an explanation of the different parameter access types.

User Variables in Bank 2

| Number | Global Parameter | Description | Range [Units] | Access |
| - | - | - | - | - |
| 0...7 | user variables #0...#7 | TMCL user variables | -2147483648 . . . 2147483647 | RWE |

Table 14: User Variables in Bank 2

<!-- image -->

## 6 TMCL Programming Techniques and Structure

The first task in a TMCL program (like in other programs also) is to initialize all parameters where different values than the default values are necessary. For this purpose, SAP and SGP commands are used.

## 6.1 Initialization

## 6.2 Main Loop

There are exceptions to this, e.g. when TMCL routines are called from a host in direct mode.

Embedded systems normally use a main loop that runs infinitely. This is also the case in a TMCL application that is running stand alone. Normally the auto start mode of the module should be turned on. After power up, the module then starts the TMCL program, which first does all necessary initializations and then enters the main loop, which does all necessary tasks end never ends (only when the module is powered off or reset).

So most (but not all) stand alone TMCL programs look like this:

```
✶ ✴✴■♥✐/a116✐❛❧✐③❛/a116✐♦♥ ❙❆/a80 ✹✱ ✵✱ ✺✵✵✵✵ ✴✴❞❡❢✐♥❡ ♠❛①✐♠✉♠ ♣♦/a115 ✐ /a116 ✐ ♦ ♥ ✐ ♥ ❣ /a115 ♣ ❡ ❡ ❞ ✸ ❙❆/a80 ✺✱ ✵✱ ✶✵✵✵✵ ✴✴❞❡❢✐♥❡ ♠❛①✐♠✉♠ ❛❝❝❡❧❡/a114❛/a116✐♦♥ ✺ ▼❛✐♥▲♦♦♣✿ ✴✴❞♦ /a115 ♦ ♠ ❡ /a116 ❤ ✐ ♥ ❣ ✱ ✐♥ /a116 ❤ ✐ /a115 ❡①❛♠♣❧❡ ❥✉/a115 /a116 /a114 ✉ ♥ ♥ ✐ ♥ ❣ ❜❡/a116 ✇ ❡ ❡ ♥ /a116 ✇ ♦ ♣♦/a115 ✐ /a116 ✐ ♦ ♥ /a115 ✼ ▼❱/a80 ❆❇❙✱ ✵✱ ✺✵✵✵ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ✾ ▼❱/a80 ❆❇❙✱ ✵✱ ✵ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ❏❆ ▼❛✐♥▲♦♦♣ ✴✴❡♥❞ ♦❢ /a116 ❤ ❡ ♠❛✐♥ ❧♦♦♣ ❂❃ /a114 ✉ ♥ ✐♥❢✐♥✐/a116❡❧②
```

## 6.3 Using Symbolic Constants

✶✶

To make your program better readable and understandable, symbolic constants should be taken for all important numerical values that are used in the program. The TMCL-IDE provides an include file with symbolic names for all important axis parameters and global parameters. Please consider the following example:

```
✶ ✴✴❉❡❢✐♥❡ /a115 ♦ ♠ ❡ ❝♦♥/a115/a116 ❛ ♥ /a116 /a115 ★✐♥❝❧✉❞❡ ❚▼❈▲/a80❛/a114❛♠ ✳ /a116♠❝ ✸ ▼❛①❙♣❡❡❞ ❂ ✺✵✵✵✵ ▼❛①❆❝❝ ❂ ✶✵✵✵✵ ✺ /a80 ♦ /a115 ✐ /a116 ✐ ♦ ♥ ✵ ❂ ✵ /a80 ♦ /a115 ✐ /a116 ✐ ♦ ♥ ✶ ❂ ✺✵✵✵✵✵ ✼ ✴✴■♥✐/a116✐❛❧✐③❛/a116✐♦♥ ✾ ❙❆/a80 ❆/a80 ▼ ❛ ① /a80 ♦ /a115 ✐ /a116 ✐ ♦ ♥ ✐ ♥ ❣ ❙ ♣ ❡ ❡ ❞ ✱ ▼♦/a116♦/a114 ✵ ✱ ▼❛①❙♣❡❡❞ ❙❆/a80 ❆/a80 ▼ ❛ ① ❆ ❝ ❝❡❧❡/a114❛/a116 ✐ ♦ ♥ ✱ ▼♦/a116♦/a114 ✵ ✱ ▼❛①❆❝❝ ✶✶ ▼❛✐♥▲♦♦♣✿ ✶✸ ▼❱/a80 ❆❇❙✱ ▼♦/a116♦/a114 ✵ ✱ /a80 ♦ /a115 ✐ /a116 ✐ ♦ ♥ ✶ ❲❆■❚ /a80 ❖ ❙ ✱ ▼♦/a116♦/a114 ✵ ✱ ✵ ▼❱/a80 ❆❇❙✱ ▼♦/a116♦/a114 ✵ ✱ /a80 ♦ /a115 ✐ /a116 ✐ ♦ ♥ ✵
```

✶✺

<!-- image -->

✶✼

```
❲❆■❚ /a80 ❖ ❙ ✱ ▼♦/a116♦/a114 ✵ ✱ ✵ ❏❆ ▼❛✐♥▲♦♦♣
```

Using constants for other values makes it easier to change them when they are used more than once in a program. You can change the definition of the constant and do not have to change all occurrences of it in your program.

Have a look at the file TMCLParam.tmc provided with the TMCL-IDE. It contains symbolic constants that define all important parameter numbers.

## 6.4 Using Variables

- SGP is used to set a variable to a constant value (e.g. during initialization phase).

The user variables can be used if variables are needed in your program. They can store temporary values. The commands SGP, GGP and AGP as well as STGP and RSGP are used to work with user variables:

- GGP is used to read the contents of a user variable and to copy it to the accumulator register for further usage.
- The STGP command stores the contents of a user varaible in the EEPROM.
- AGP can be used to copy the contents of the accumulator register to a user variable, e.g. to store the result of a calculation.
- The RSGP command copies the value stored in the EEPROM back to the user variable.

Please see the following example:

- Global parameter 85 controls if user variables will be restored from the EEPROM automatically on startup (default setting) or not (user variables will then be initialized with 0 instead).

```
✶ ▼②❱❛/a114✐❛❜❧❡ ❂ ✹✷ ✴✴❯/a115❡ ❛ /a115 ② ♠ ❜ ♦ ❧ ✐ ❝ ♥❛♠❡ ❢♦/a114 /a116 ❤ ❡ ✉/a115 ❡ /a114 ✈❛/a114 ✐ ❛ ❜ ❧ ❡ ✸ ✴✴✭❚❤✐/a115 ♠❛❦❡/a115 /a116 ❤ ❡ ♣/a114 ♦ ❣ /a114 ❛ ♠ ❜❡/a116 /a116 ❡ /a114 /a114 ❡ ❛ ❞ ❛ ❜ ❧ ❡ ❛♥❞ ✉♥❞❡/a114/a115 /a116 ❛ ♥ ❞ ❛ ❜ ❧ ❡ ✳✮ ✺ ❙●/a80 ▼②❱❛/a114✐❛❜❧❡ ✱ ✷✱ ✶✷✸✹ ✴✴■♥✐/a116✐❛❧✐③❡ /a116 ❤ ❡ ✈❛/a114 ✐ ❛ ❜ ❧❡ ✇✐/a116 ❤ /a116 ❤ ❡ ✈❛❧✉❡ ✶✷✸✹ ✳✳✳ ✼ ✳✳✳ ●●/a80 ▼②❱❛/a114✐❛❜❧❡ ✱ ✷ ✴✴❈♦♣② ❝♦♥/a116❡♥/a116 /a115 ♦❢ ✈❛/a114 ✐ ❛ ❜ ❧ ❡ /a116 ♦ ❛❝❝✉♠✉❧❛/a116♦/a114 /a114 ❡ ❣ ✐ /a115 /a116 ❡ /a114 ✾ ❈❆▲❈ ▼❯▲✱ ✷ ✴✴▼✉❧/a116✐♣❧② ❛❝❝✉♠✉❧❛/a116♦/a114 /a114 ❡ ❣ ✐ /a115 /a116 ❡ /a114 ✇✐/a116 ❤ /a116 ✇ ♦ ❆●/a80 ▼②❱❛/a114✐❛❜❧❡ ✱ ✷ ✴✴❙/a116♦/a114 ❡ ❝♦♥/a116❡♥/a116 /a115 ♦❢ ❛❝❝✉♠✉❧❛/a116♦/a114 /a114 ❡ ❣ ✐ /a115 /a116 ❡ /a114 /a116 ♦ ✈❛/a114 ✐ ❛ ❜ ❧❡ ✶✶ ✳✳✳ ✳✳✳
```

The host can also poll a variable using GGP in direct mode and see if it has been changed by the TMCL program.

Furthermore, these variables can provide a powerful way of communication between a TMCL program running on a module and a host. The host can change a variable by issuing a direct mode SGP command (remember that while a TMCL program is running direct mode commands can still be executed, without interfering with the running program). If the TMCL program polls this variable regularly it can react on such changes of its contents.

<!-- image -->

## 6.5 Using Subroutines

This mechanism can also be nested. From a subroutine called by a CSUB command other subroutines can be called. In the current version of TMCL eight levels of nested subroutine calls are allowed.

TheCSUBandRSUBcommandsprovideamechanismforusingsubroutines. TheCSUBcommandbranches to the given label. When an RSUB command is executed the control goes back to the command that follows the CSUB command that called the subroutine.

## 6.6 Combining Direct Mode and Standalone Mode

Communication between a program running in standalone mode and a host can be done using the TMCL user variables. The host can then change the value of a user variable (using a direct mode SGP command) which is regularly polled by the TMCL program (e.g. in its main loop) and so the TMCL program can react on such changes. Vice versa, a TMCL program can change a user variable that is polled by the host (using a direct mode GGP command).

Direct mode and standalone mode can also be combined. When a TMCL program is being executed in standalone mode, direct mode commands are also processed (and they do not disturb the flow of the program running in standalone mode). So, it is also possible to query e.g. the actual position of the motor in direct mode while a TMCL program is running.

A TMCL program can be started by the host using the run command in direct mode. This way, also a set of TMCL routines can be defined that are called by a host. In this case it is recommended to place JA commands at the beginning of the TMCL program that jump to the specific routines. This assures that the entry addresses of the routines will not change even when the TMCL routines are changed (so when changing the TMCL routines the host program does not have to be changed).

## Example:

```
✴✴❏✉♠♣ ❝♦♠♠❛♥❞/a115 /a116 ♦ /a116 ❤ ❡ ❚▼❈▲ /a114 ♦ ✉ /a116 ✐ ♥ ❡ /a115 ✷ ❋✉♥❝✶✿ ❏❆ ❋✉♥❝✶❙/a116❛/a114/a116 ❋✉♥❝✷✿ ❏❆ ❋✉♥❝✷❙/a116❛/a114/a116 ✹ ❋✉♥❝✸✿ ❏❆ ❋✉♥❝✸❙/a116❛/a114/a116 ✻ ❋✉♥❝✶❙/a116❛/a114/a116 ✿ ▼❱/a80 ❆❇❙✱ ✵✱ ✶✵✵✵ ✽ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ▼❱/a80 ❆❇❙✱ ✵✱ ✵ ✶✵ ❲❆■❚ /a80 ❖ ❙ ✱ ✵✱ ✵ ❙❚❖/a80 ✶✷ ❋✉♥❝✷❙/a116❛/a114/a116 ✿ ✶✹ ❘❖▲ ✵✱ ✺✵✵ ❲❆■❚ ❚■❈❑❙ ✱ ✵✱ ✶✵✵ ✶✻ ▼❙❚ ✵ ❙❚❖/a80 ✶✽ ❋✉♥❝✸❙/a116❛/a114/a116 ✿ ✷✵ ❘❖❘ ✵✱ ✶✵✵✵ ❲❆■❚ ❚■❈❑❙ ✱ ✵✱ ✼✵✵ ✷✷ ▼❙❚ ✵ ❙❚❖/a80
```

<!-- image -->

This example provides three very simple TMCL routines. They can be called from a host by issuing a run command with address 0 to call the first function, or a run command with address 1 to call the second function, or a run command with address 2 to call the third function. You can see the addresses of the TMCL labels (that are needed for the run commands) by using the 'Generate symbol file function' of the TMCL-IDE.

For stand-alone operation the module has to start the TMCL program in its memory automatically after power-on. In order to achieve this, switch on the Autostart option of the module. This is controlled by global parameter #77. There are different ways to switch on the Autostart option:

## 6.7 Make the TMCL Program start automatically

- Execute the command SGP 77, 0, 1 in direct mode (using the Direct Mode tool in the TMCL-IDE).
- Use the Autostart entry in the TMCL menu of the TMCL Creator in the TMCL-IDE. Go to the Autostart entry in the TMCL menu and select "'On"'.
- Use the Global Parameters tool in the TMCL-IDE to set global parameter #77 to 1.

<!-- image -->

## 7 Figures Index

.

.

.

6

<!-- image -->

1

Firmware Version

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

5

2

Firmware Version

.

.

.

.

.

.

.

.

.

## 8 Tables Index

| 1 2 | Most important Axis Parameters . . TMCL Command Format . . . . . | 7 | 11 All | Axis Pa- 52 |
| - | - | - | - | - |
|  | . . . . . | 10 11 | 12 | TMC2300-MOTOR-EVAL rameters . . . . . . . . . . . . . . Meaning of |
| 3 4 | TMCL Reply Format . . . . . . . TMCL Status Codes | 11 |  | . . . Access . . 53 |
| 5 |  |  | 13 | the Letters in the Column . . . . . . . . . . . . . . . . All Global Parameters of the |
|  | . . . . . . . . . . Overview of all TMCL Commands . . Motion Commands . . . . . . . . . . | 14 14 |  | TMC2300-MOTOR-EVAL Module in |
| 6 7 | Parameter . . . . . . . . |  |  |  |
|  | Commands . . . . . . . . . | 14 15 |  | Bank 0 . . . . . . . . . . . . . . . . . . 54 User Variables in Bank 2 . . . . |
| 8 | Branch Commands |  | 14 15 | . . . . 54 . . . . . 63 |
| 9 | . Calculation Commands . . . . . . | 15 | Firmware | Revision . |
| 10 | . TMCL Control Commands . . . . . . | 48 | 16 Document | . . . . . . Revision . . . . . . . . . . |

63

<!-- image -->

## 9 Supplemental Directives

## 9.2 Copyright

## 9.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 9.3 Trademark Designations and Symbols

Redistributions of source or derived format (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete Datasheet User Manual documentation of this product including associated Application Notes; and a reference to other available productrelated documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 9.4 Target User

This TMCL ™ Firmware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 9.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 9.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 9.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 10 Revision History

## 10.1 Firmware Revision

Version Date Author

| 1.00 | 2020-APR-20 | SW | First release. |
| - | - | - | - |

## 10.2 Document Revision

Version Date Author Description Description

Table 15: Firmware Revision

| V1.00 | 2020-APR-20 | OK/SW | First release. |
| - | - | - | - |

Table 16: Document Revision

<!-- image -->