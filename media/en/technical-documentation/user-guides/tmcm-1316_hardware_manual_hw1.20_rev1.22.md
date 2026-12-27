<!-- lastmod 2025-09-05 -->
## TMCM-1316 StepRocker Hardware Manual

The TMCM-1316 StepRocker is a single axis motor controller/driver board for 2-phase bipolar stepper motors. It features the TRINAMIC controller/driver chain consisting of TMC4361 and TMC5160 in combination with an ARM Cortex-M4™ (MK20DX128VLK7) processor. The module is intended to be a fully functional development platform.

Hardware Version V1.20 | Document Revision V1.22 · 2021-MAR-26

<!-- image -->

- Laboratory Automation

## Applications

- Manufacturing · Robotics

## Simplified Block Diagram

- Factory Automation · Test &amp; Measurement
- Technology evaluation

## Features

- S-shapedramps+SixPoint™ramps + linear ramps
- Single axis controller/driver for 2-phase bipolar stepper motor
- Closed-loop operation with external encoder
- Up to 5.7A RMS motor current · RS485 &amp; USB interface
- +10...30V DC supply voltage
- Multi-purpose inputs and outputs
- First experiences with stepper motors
- Hobby applications

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| 2 Order Codes | 2 Order Codes | 2 Order Codes | 4 |
| - | - | - | - |
| 3 Mechanical and Electrical Interfacing | 3 Mechanical and Electrical Interfacing | 3 Mechanical and Electrical Interfacing | 5 |
| 3.1 Size of board . . . . . . . . . . . . . . . | 3.1 Size of board . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . | 5 |
| 4 Connectors 4.1 Power | 4 Connectors 4.1 Power | 4 Connectors 4.1 Power | 6 |
| Connector 4.2 | Connector 4.2 | . . . . . . . . . . . . . . . . . . . . | 8 |
| . . . . . . (Microcontroller) . . . . . | . . . . . . (Microcontroller) . . . . . | . . . . . . . . . . . . . . . . . . | 8 |
|  |  | I/O Connector . |  |
| 4.3 | 4.3 | Motor Connector | 9 |
| 4.4 | 4.4 | . . . . . . . . . . . . . . . . . . . . STOP_L, STOP_R, HOME and START connector pin assignment Step/Dir Input Connector Pin Assignment . . . . . . . . . . . . | 9 |
| 4.5 4.6 | 4.5 4.6 | Assignment | 10 |
|  |  | Step/Dir Output Connector Pin . . . . . . . . . . RS485 and CAN Connector . . . . . . | 10 |
| 4.7 | 4.7 | . . . . . . . . . . . . . . | 10 |
|  |  | 4.7.1 Upgrade the TMCM-1316 StepRocker for CAN communication . . . . . . | 11 |
| 4.8 | 4.8 | USB Connector . . . . . . . . . . . . . . | 11 |
| 4.9 | 4.9 | . . . . . . . Microcontroller Programming Interface . . . . . . . . . . . . . | 12 |
| 5 | Reset to Factory Default | Reset to Factory Default | 12 |
| 6 | Jumper Settings | Jumper Settings | 13 |
| 7 | LEDs | LEDs | 14 |
| 8 | Communication RS485 . . . . . . . | Communication RS485 . . . . . . . | 15 |
| 8.1 | 8.1 | . . . . . . . . . . . . . . . . . . . . . . . . | 15 16 |
|  |  | . . . . . . . . . . . . . . . . . . . . . . . . |  |
| . . 8.2 USB . . . . . . . . . . 8.3 CAN (Retro-fit Option) | . . 8.2 USB . . . . . . . . . . 8.3 CAN (Retro-fit Option) | . . . . . . . . . . . . . . . . . . . . . . . | 16 |
| 9 Functional Description | 9 Functional Description | 9 Functional Description | 18 |
| 10 Operational Ratings and Characteristics | 10 Operational Ratings and Characteristics | 10 Operational Ratings and Characteristics | 19 |
| 11 Abbreviations used in this Manual | 11 Abbreviations used in this Manual | 11 Abbreviations used in this Manual | 20 |
| 12 Figures Index | 12 Figures Index | 12 Figures Index | 21 |
| 13 Tables Index | 13 Tables Index | 13 Tables Index | 22 |
| 14 Supplemental Directives | 14 Supplemental Directives | 14 Supplemental Directives | 23 |
| 14.1 Producer Information | 14.1 Producer Information | . . . . . . . . . . . . . . . . . . . . . . . | 23 |
| 14.2 Copyright . . . | 14.2 Copyright . . . | . . . . . . . . . . . . . . . . . . . . . . . | 23 |
| . . . . . 14.3 Trademark Designations | . . . . . 14.3 Trademark Designations | and Symbols . . . . . . . . . . . . . . | 23 |
| 14.4 Target User . . 14.5 Disclaimer: Life | 14.4 Target User . . 14.5 Disclaimer: Life | . . . . . . . . . . . . . . . . . . . . . | 23 |
| . . . . . . Support | . . . . . . Support | . . . . . . . . . . . . . . . . . | 23 |
| Systems 14.6 Disclaimer: Intended Use . . Tools | Systems 14.6 Disclaimer: Intended Use . . Tools | . . . . . . . . . . . . . . . . . . . | 23 |
| & | & | . . . . . . . . . . . . . . . . . . . | 24 |
| 14.7 Collateral Documents 15 Revision History . . | 14.7 Collateral Documents 15 Revision History . . | 14.7 Collateral Documents 15 Revision History . . | 25 |
| 15.1 Hardware Revision 15.2 Document Revision . | 15.1 Hardware Revision 15.2 Document Revision . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 25 25 |

3

<!-- image -->

1

Features

## 1 Features

## Applications

The TMCM-1316 StepRocker is a single axis motor controller/driver board for 2-phase bipolar stepper motors. It supports S-shaped ramps in addition to linear ramps and closed-loop operation together with an external encoder. The TMCM-1316 StepRocker features the TRINAMIC controller/driver chain consisting of TMC4361 and TMC5160 in combination with an ARM Cortex-M4™ (MK20DX128VLK7) processor. The module is intended to be a fully functional development platform.

- Highly compact single axis stepper motor controller/driver board for 2-phase bipolar stepper motors
- Supply voltage: +24V DC (+10... +30V DC)

## Electrical data

- Motor current: up to 1.1A RMS, 3.4A RMS or 5.7A RMS (can be selected with jumpers)
- Board size: 85mm x 55mm, height 15mm max. without mating connectors

## Mechanical data

- 4 mounting holes for M3 screws
- RS485 host interface

## Interfaces

- USB 2.0 host interface (USB micro-B connector)
- Step/Dir output (+5V TTL level) for synchronisation (master-slave axes)
- Step/Dir input (TTL level)
- 3 multi-purpose inputs (can be used for ABN-encoder)
- START input for synchronized motion with several axes
- STOP\_L, STOP\_R and HOME inputs
- 6 multi-purpose I/Os
- 1 analog input (0. . . 10V)
- 2 open-drain outputs
- MCU programming interface SWD (single wire debug / pads on PCB)

## Features

- Retro-fit option: CAN 2.0B communication interface
- TMC4361 stepper motor controller IC for on-the-fly alteration of many motion specific parameters, linear, SixPoint™, and S-shaped ramp and closed-loop support
- Up to 256 microsteps per fullstep trough MicroPlyer™ technology
- TMC5160 advanced stepper motor driver IC with StallGuard2™ and CoolStep™ features. Using the SpreadCycle™ chopper the microstep current sine wave is well formed with smooth zero crossing. StealthChop2™ can be selected for quiet operation and smooth movements.
- EEPROM
- TMCL™remote(direct mode) and standalone operation (memory for up to 1024 TMCL™ commands)

<!-- image -->

## Software

- Fully supported by TMCL-IDE (PC based integrated development environment)

## 2 Order Codes

The module is pre-programmed with TRINAMICs TMCL™ firmware with all available features.

The standard version of the TMCM-1316 StepRocker has RS485 and USB interfaces (CAN transceiver not assembled).

TMCM-1316 StepRocker Order Code

| Order Code | Description | Size (LxWxH) |
| - | - | - |
| TMCM-1316 StepRocker | 1-axis bipolar stepper motor controller/- driver module with RS485 and USB, 5.7A RMS, +24V | 85mm x 55mm x 15mm |

Table 1: TMCM-1316 StepRocker Order Code

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The board with the controller/driver electronics has an overall size of 85mm x 55mm x 15mm without mating connectors. It offers four mounting holes for M3 screws (3.2mm diameter). All four mounting holes are connected to the ground plane (signal and supply ground) of the module.

## 3.1 Size of board

<!-- image -->

Figure 1: Board Dimensions and Positions of Mounting Holes (all Values in mm)

<!-- image -->

## 4 Connectors

The TMCM-1316 StepRocker has nine connectors altogehter. There are two screw connectors for power andmotorandtwointerfaceconnectors(micro-USBandRS485). Furthermore, theTMCM-1316StepRocker has one connector for reference and home switches and synchronisation signal (START), one step/direction input connector (TTL level) and one output connector and the GPIO connector, which can be used e.g. for connecting an ABN-encoder.

## NOTICE

Start with power supply OFF and do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes whenthemotoris(dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

Figure 2: TMCM-1316 StepRocker Connectors

<!-- image -->

Connector Types and Mating Connectors Connector Connector type on-board Mating connector type

| Connector | Connector type on-board | Mating connector type |
| - | - | - |
| Power | RIA 220-02, 2 pin, 5.08mm pitch, shrouded header | RIA 249-02, screw type terminal block, pluggable, centerline 5.08mm pitch |
| Motor | RIA 183-04, 4 pin, 3.5mm pitch, schrouded header | RIA 169-04, screw type terminal block, pluggable, centerline 3.5mm pitch |
| USB | USB-micro-B female connector | USB-micro male connector |

<!-- image -->

| RS485/CAN | Low profile box header without lock- ing bar, type 8380, 10 pin, DIN 41651, 2.54mm pitch | Low profile IDC socket connector, 10 pin, DIN 41651, 2.54mm pitch |
| - | - | - |
| GPIO | Header, double row, 14 pin, 2.54mm pitch | Female connector with 2.54mmpitch |
| STOP_L, STOP_R, HOME, START | Header, 5 pin, 2.54mm pitch | Female connector with 2.54mmpitch |
| Step/Dir In | Header, 3 pin, 2.54mm pitch | Female connector with 2.54mmpitch |
| Step/Dir Out | Header, 3 pin, 2.54mm pitch | Female connector with 2.54mmpitch |
| +5V output | Header, 2 pin, 2.54mm pitch | Female connector with 2.54mmpitch |

Table 2: Connector Types and Mating Connectors of the TMCM-1316 StepRocker

<!-- image -->

## 4.1 Power Connector

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | GND | Power (GND) | Common system supply and signal ground |
| 2 | 12...30V | Power (input) | Power supply voltage |

Power Supply Connector Pin Assigment

Table 3: Power Supply Connector Pin Assignment

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

Take care of polarity, wrong polarity can destroy the board!

## NOTICE

NOTICE

## 4.2 I/O Connector (Microcontroller)

The TMCM-1316 StepRocker offers an on-board ARM Cortex-M4™ microcontroller with +3V3 powered IOs and +5V tolerant inputs. In order to be compatible with previous generations of the module, +5V output level-shifters/buffers have been integrated on-board. This way, all general purpose IO pins configured as outputs will deliver +5V TTL signals.

GPIO Connector Pin Assignment Pin Label

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | GND | Power (GND) | Supply and signal ground |
| 2 | GND | Power (GND) | Supply and signal ground |
| 3 | PWMD_0 | in/out | General purposeI/O(+5Vcompatible, default: input) |
| 4 | PWMU_0 | in/out | General purposeI/O(+5Vcompatible, default: output) |
| 5 | PWMD_1 | in/out | General purposeI/O(+5Vcompatible, default: input) |
| 6 | PWMU_1 | in/out | General purposeI/O(+5Vcompatible, default: output) |
| 7 | PWMD_2 | in/out | General purposeI/O(+5Vcompatible, default: input) |
| 8 | PWMU_2 | in/out | General purposeI/O(+5Vcompatible, default: output) |
| 9 | AIN_0 | in | Analog input Input voltage range: 0...+10V Resolution: 12bit (0...4095) |

<!-- image -->

## 4.3 Motor Connector

Direction Description

Table 4: I/O Connector Pin Assignment

| 10 | PHASE_A | in | Encoder input channel A (+5V com- patible, internal pull-up to +5V) |
| - | - | - | - |
| 11 | OpenDrain_1 | out | Open-drain output (max. 100mA) |
| 12 | PHASE_B | in | Encoder input channel B (+5V com- patible, internal pull-up to +5V) |
| 13 | OpenDrain_2 | out | Open-drain output (max. 100mA) |
| 14 | PHASE_Z | in | Encoder input zero channel (+5V compatible, internal pull-up to +5V) |

The motor has to be connected to the motor connector, one phase (phase A) between A1 and A2 and the second phase (phase B) between B1 and B2.

Motor Connector Pin Assignment

Table 5: Motor Connector Pin Assignment

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | B1 | out | Pin 1 of motor coil B |
| 2 | B2 | out | Pin 2 of motor coil B |
| 3 | A1 | out | Pin 1 of motor coil A |
| 4 | A2 | out | Pin 2 of motor coil A |

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

## NOTICE

## 4.4 STOP\_L, STOP\_R, HOME and START connector pin assignment

STOP\_L, STOP\_R, HOME and START connector pin assignment Pin Label Direction Description

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | GND | Power (GND) | Signal and system ground |
| 2 | STOP_L | in | Input for left stop/limit switch |
| 3 | STOP_R | in | Input for right stop/limit switch |
| 4 | HOME | in | Input for home/reference switch |

<!-- image -->

Table 6: STOP\_L, STOP\_R, HOME and START Connector Pin Assignment

| 5 | START | in | Input for start signal (master / slave synchronisa- tion) |
| - | - | - | - |

## 4.5 Step/Dir Input Connector Pin Assignment

Step/Dir Input connector pin assignment

Table 7: Step/Dir Input Connector Pin Assignment

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | GND | Power (GND) | Signal and system ground |
| 2 | STEP_IN | in | Input for step pulse signal |
| 3 | DIR_IN | in | Input for direction signal |

## 4.6 Step/Dir Output Connector Pin Assignment

Step/Dir Output connector pin assignment

Table 8: Step/Dir Output Connector Pin Assignment

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | GND | Power (GND) | Signal and system ground |
| 2 | STEP_OUT | in | Output for step pulse signal |
| 3 | DIR_OUT | in | Output for direction signal |

The standard TMCM-1316 StepRocker offers the RS485 interface only.

## 4.7 RS485 and CAN Connector

RS485/CAN Connector Pin Assignment Pin Label Direction Description

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 | CAN_L | bi-directional | differential CANbussignal(inverting) - retro-fit op- tion |
| 4 | CAN_H | bi-directional | differential CAN bus signal (non-inverting) - retro- fit option |
| 5 | GND | Power (GND) | Signal and system ground |
| 6 | RS485+ | bi-directional | differential RS485 bus signal (non-inverting) |
| 7 | RS485- | bi-directional | differential RS485 bus signal (inverting) |

<!-- image -->

Table 9: RS485/CAN Connector Pin Assignment

| 8 |
| - |
| 9 |
| 10 |

## 4.7.1 Upgrade the TMCM-1316 StepRocker for CAN communication

<!-- image -->

## 4.8 USB Connector

Because of the pin assignment CAN and RS485 can be used at the same time.

The table above shows the pin configuration for CAN, too. Before starting with CAN it is necessary to solder a TJA1050T CAN transceiver with housing SOIC8 and a 0.1 µ capacitor with housing 0603 on the TMCM-1316 StepRocker. Afterwards, the TMCM-1316 StepRocker is ready for using the CAN interface.

Please note: it is not necessary to remove the RS485 transceiver.

AUSBinterfaceisavailable via a micro-USB connector. This module supports USB 2.0 Full-Speed (12Mbit/s) connections.

| Pin | Label | Direction | Description |
| - | - | - | - |
| 1 | VBUS | Power (+5V input) | +5V supply from the host |
| 2 | D- | bi-directional | USB Data- |
| 3 | D+ | bi-directional | USB Data+ |
| 4 | ID |  | Connected to signal and system ground |
| 5 | GND | Power (GND) | Signal and system ground |

USB Connector Pin Assignment

Table 10: USB Connector Pin Assignment

<!-- image -->

## 4.9 Microcontroller Programming Interface

The programming pads for the microcontroller are located on the bottom side of the module. They are connected directly to the related processor pins - resp. GND or on-board generated +3V3 supply. These pins are used for programming of the bootloader and firmware during production + testing of the module.

Programming Pads

Table 11: Programming Pads on Bottom of the PCB

| Pin | Label | Description |
| - | - | - |
| 1 | GND | Module and signal ground |
| 2 | +3V3 | +3V3 DC supply - generated on-board |
| 3 | nRST | Hardware reset input |
| 4 | SWDIO | Serial wire data I/O |
| 5 | SWDCLK | Serial wire clock |

Figure 3: TMCM-1316 StepRocker Programming Pads

<!-- image -->

## 5 Reset to Factory Default

1. Switch the supply power off and also disconnect the USB cable if connected.

It is possible to reset all settings of the TMCM-1316 StepRocker to factory default without establishing a working communication connection. This might be helpful in case communication parameters of the preferred interface have been set to unknown values or got lost. To do this the following steps have to be performed:

2. Short the SWDIO pad with the SWDCLK pad (on the bottom side of the PCB, see figure 3).
4. LED1 and LED2 are now flashing fast.
3. Switch the supply power on again.
5. Switch the supply power off.
7. Switch the supply power on and wait until LED1 flashes normally again. The TMCM-1316 StepRocker now runs with factory default settings.
6. Remove the short between the two pads.

<!-- image -->

## 6 Jumper Settings

The TMCM-1316 StepRocker offers a number of jumpers for selection of different settings in hardware.

Figure 4: Jumper Settings of the TMCM-1316 StepRocker

<!-- image -->

Jumpers of the TMCM-1316 StepRocker

| Jumper | Label | Description |
| - | - | - |
| Select motor current | Jumper removed | Jumper removed: motor current up to 1.1A RMS |
| Select motor current | Jumper pin 1-2 | 1 Jumper populated (pin 1-2): motor current up to 3.4A RMS |
| Select motor current | Jumper pin 1-2 and 3-4 | 2 Jumper populated (pin 1-2 and pin 3-4): motor current up to 5.7A RMS |

Table 12: Jumpers of the TMCM-1316 StepRocker

<!-- image -->

## 7 LEDs

| Status | Label | Description |
| - | - | - |
| Power on | +5V | This orange LED lights up upon the power supply is available |
| LED1 without pre-defined functionality | LED1 | This yellow LED can be used customer spe- cific. This LED is connected to PTA5 (pin 31) of the MK20DX128VLK7 microcontroller. |
| LED2 without pre-defined functionality | LED2 | This yellow LED can be used customer spe- cific. This LED is connected to PTE5 (pin 6) of the MK20DX128VLK7 microcontroller. |
| TMC5160 diagnosis output 0 | DIAG_0 | ThisgreenLEDlightsupiftheDIAG0output of the TMC5160 is pulled low. |
| TMC5160 diagnosis output 1 | DIAG_1 | ThisgreenLEDlightsupiftheDIAG1output of the TMC5160 is pulled low. |

LED Description

Table 13: LED Description

<!-- image -->

Figure 5: TMCM-1316 StepRocker LEDs

<!-- image -->

## 8 Communication

For remote control and communication with a host system the TMCM-1316 StepRocker provides a two wire RS485 bus interface. For proper operation the following items should be taken into account when setting up an RS485 network:

## 8.1 RS485

## 1. BUS STRUCTURE:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

Figure 6: RS485 Bus Structure with Termination Resistors

<!-- image -->

## 2. BUS TERMINATION:

## 3. NUMBER OF NODES:

Especially for longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1316 StepRocker does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

The RS485 electrical interface stadard (EIA-485) allows up to 32 nodes to be connected to a single bus. The bus transceiver used on the TMCM-1316 StepRocker units (SN65HVD3082ED) has just 1/8th of the standard bus load and allows a maximum of 256 units to be connected to a single RS485 bus.

Avoid floating bus lines while neither the host/master nor one of the slaves along the bus line is transmitting data (all bus nodes switched to receive mode). Floating bus lines may lead to communication errors. In order to ensure valid signals on the bus it is recommended to use a resistor network connecting both bus lines to GND resp. +5V. In contrast to the termination resistors this network is normally required just once per bus. Certain RS485 interface converters available for PCs already include these additional resistors (e.g. USB-2-485).

<!-- image -->

## 4. NO FLOATING BUS LINES:

## 8.2 USB

## 8.3 CAN (Retro-fit Option)

Figure 7: RS485 Bus Lines with Resistor Network

<!-- image -->

For remote control and communication with a host system the TMCM-1316 StepRocker provides a USB 2.0 full-speed (12Mbit/s) interface (mini-USB connector). As soon as a USB-Host is connected the module will accept commands via USB. The TMCM-1316 StepRocker supports USB self powered operation (External power supplied via the power supply connector) and USB bus powered operation, also (no external power is supplied via the power supply connector). During USB bus powered operation, only the core digital circuit parts will be operational. That is, the microcontroller itself and also the EEPROM. Of course, any motor movement will not be possible in this mode. This mode has been implemented in order to enable configuration / parameter setting / read-out, firmware updates etc. by just connecting a USB cable between the module and a host PC. No other connection / additional power supply is required.

For remote control and communciation with a host system the TMCM-1316 StepRocker can be equipped with a CAN bus interface. Please note, that it is necessary to add CAN transceiver and filter capacitor first for the standard TMCM-1316 StepRocker version (see 4.7.1). For proper operation the following items should be taken into account when setting up a CAN network:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

## 1. BUS STRUCTURE:

<!-- image -->

Figure 8: CAN Bus Structure with Termination Resistors

<!-- image -->

## 2. BUS TERMINATION:

Especially for longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1316 StepRocker does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

<!-- image -->

## 9 Functional Description

Communication traffic is kept low since all time critical operations, e.g. ramp calculation, are performed on-board. Full remote control of the device with feedback is possible. The firmware of the module can be updated via any of the serial interfaces.

The TMCM-1316 StepRocker is a highly integrated single axis controller/driver module for stepper motors. It can be controlled via RS485 or USB serial interfaces (CAN retro-fit option) and comes with the PC based software development environment TMCL-IDE for the Trinamic Motion Control Language (TMCL™). Using predefined TMCL™ high level commands like move to position a rapid and fast development of motion control applications is guaranteed. Whereas the boot loader is installed during production and testing at TRINAMIC and remains usually untouched throughout the whole lifetime, the firmware ca be updated by the user.

## The TMCM-1316 StepRocker module contains the following main components:

- Microcontroller (ARM Cortex-M4™, MK20DX128VLK7), responsible for overall control and communication
- TMC5160 advanced stepper motor driver IC with StallGuard2™ and CoolStep™ with MOSFET driver stage (8x NMOSFETs for bipolar stepper motor)
- TMC4361highlyintegrated advanced stepper motor controller. Supports linear and S-shaped ramps. Together with an external encoder closed-loop operation is supported.
- RS485 and USB transceivers
- On-board voltage regulators (+5V and +3V3) required for supply of all on-board digital circuits

<!-- image -->

Figure 9: TMCM-1316 StepRocker Block Diagram

<!-- image -->

## 10 Operational Ratings and Characteristics

| NOTICE | below the upper limit of +30V! Otherwise the board electronics will seriously be damaged! Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended. |
| - | - |

General Operational Ratings

Table 14: General Operational Ratings of the Module

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V Power | Power supply voltage | 10 | 24 | 30 | V |
| V USB | Power supply via USB connector |  | 5 |  | V |
| I USB | Current withdrawn from USB supply when USB bus powered (no other supply connected) |  | 80 |  | mA |
| I COIL | Motor coil current for sine wave peak (chopper regulated, adjustable via software) | 0 |  | 1.6 or 4.8 or 8.1 | A |
| I MC | Continuous motor current ( RMS) | 0 |  | 1.1 or 3.4 or 5.7 | A |
| T ENV | Environmental temperature at rated current (no forced cooling reaquired) | -25 |  | 50 | °C |

Operational Ratings of the RS485 Interface

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| N RS485 | Number of nodes connected to single RS485 network |  |  | 256 |  |

Table 15: Operational Ratings of the RS485 Interface

<!-- image -->

## 11 Abbreviations used in this Manual

Abbreviation Description

| IDE | Integrated Development Environment |
| - | - |
| LED | Light Emmitting Diode |
| RMS | Root Mean Square value |
| TMCL | TRINAMIC Motion Control Language |

Table 16: Abbreviations used in this Manual

<!-- image -->

## 12 Figures Index

|  |  |  |  | . . |
| - | - | - | - | - |
| 1 | Board Dimensions and Positions of Mounting Holes (all Values in mm) . . | 5 | 5 TMCM-1316 StepRocker LEDs . . . 6 RS485 Bus Structure with Termina- | 14 |
| 2 | TMCM-1316 StepRocker Connectors . | 6 | tion Resistors . . . . . . . . | 15 |
| 3 | TMCM-1316 StepRocker Program- ming Pads . . . . . . . . . . . . . . . . Jumper | 12 | . . . . . . 7 RS485 Bus Lines with Resistor Network 8 CAN Bus Structure with Termination . . . | 16 |
| 4 | Settings of the TMCM-1316 . . . . . . . . . . . . . . . . |  | Resistors . . . . . . . . . . . . . . TMCM-1316 StepRocker Block | 16 |
|  | StepRocker | 13 | 9 Diagram | 18 |

<!-- image -->

## 13 Tables Index

|  |  |  |  | . |  |
| - | - | - | - | - | - |
| 2 | Connector Types and Mating Connec- tors of the TMCM-1316 StepRocker | 7 | 10 11 | USB Connector Pin Assignment . . . Programming Pads on Bottom of the PCB . . . . . . . . . . . . . . . . . . . | 11 |
| 3 | . Power Supply Connector Pin Assign- ment . . . . . . . . . . . . . . . . . . . . . . . | 8 | 12 | . Jumpers of the TMCM-1316 StepRocker LED Description . . . . . . . . . . . . . | 12 13 |
| 4 | I/O Connector Pin Assignment . | 9 9 | 13 |  | 14 |
| 5 6 | Motor Connector Pin Assignment . STOP_L, STOP_R, HOME and START . |  | 14 | General Operational Ratings of the Module . . . . . . . . . . . . . . . . . . In- | 19 |
| 7 | Connector Pin Assignment . . . . . Step/Dir Input Connector Pin Assign- . | 10 | 15 | Operational Ratings of the RS485 terface . . . . . . . . . . . . . . . . . . Abbreviations used in this Manual . . | 19 20 |
|  | ment . . . . . . . . . . . . . . . . . . Step/Dir Output Connector Pin As- | 10 | 16 | Hardware Revision . . . . . . . . . . . . . . . . |  |
| 8 | signment . . . . . . . . . . . . . . . . . | 10 | 17 18 | Document Revision . . . . . . | 25 25 |

RS485/CAN Connector Pin Assignment

11

<!-- image -->

1

TMCM-1316 StepRocker Order Code .

4

9

## 14 Supplemental Directives

## 14.2 Copyright

## 14.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 14.3 Trademark Designations and Symbols

Redistributions of source or derived format (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete Datasheet User Manual documentation of this product including associated Application Notes; and a reference to other available productrelated documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 14.4 Target User

This Hardware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 14.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 14.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 14.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 15 Revision History

## 15.1 Hardware Revision

Version Date Author

## 15.2 Document Revision

Version Date Author Description Description

| 1.00 | 2018-OCT-08 | GE | First version. |
| - | - | - | - |
| 1.10 | 2018-NOV-06 | GE | Several corrections (incl. order code etc.). |
| 1.20 | 2018-NOV-29 | SK | Added SixPoint™ ramp information. |
| 1.21 | 2019-MAR-21 | OK | New hardware revision number (V1.2). |
| 1.22 | 2021-MAR-26 | OK | Added reset to factory default. |

Table 17: Hardware Revision

| V1.0 | 2018-JUN-21 | MM | First version. Prototypes only. |
| - | - | - | - |
| V1.1 | 2018-JUL-17 | MM | Several corrections. |
| V1.2 | 2019-MAR-21 | MM | Corrections for using StealthChop™ and StallGuard2™/ CoolStep™. |

Table 18: Document Revision

<!-- image -->