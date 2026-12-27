<!-- lastmod 2025-09-05 -->
## TMCM-1231 Hardware Manual

The TMCM-1231 is a single axis controller/driver module for 2-phase bipolar stepper motors. The module can either be used with TMCL firmware supporting standalone operation as well as direct mode control using TMCL™ commands or with CANopen firmware supporting control using the CANopen®protocol. Both firmware versions make extensive use of the Trinamic TMC4361 motion controller and TMC5160 motor driver. Dynamic current control, and quiet, smooth and efficient operation are combined with StealthChop™, DcStep™, StallGuard2™ and CoolStep™ features.

Hardware Version V1.1 | Document Revision V1.02 · 2021-AUG-18

<!-- image -->

- Single axis controller/driver for 2-phase bipolar stepper motor

## Features

- Trapezoid, SixPoint™ and S-shaped ramps
- Up to 6.5A RMS motor current · RS485 and CAN interface
- +10...48V DC motor supply voltage
- Single-ended ABN encoder interface
- Stopswitch and homeswitchinputs
- Step/direction inputs
- Generalpurposeinputsandoutputs
- Life Science
- Liquid Handling

## Applications

- Manufacturing
- Laboratory Automation
- Semiconductor Handling
- Factory Automation
- Robotics
- Test &amp; Measurement
- Biotechnology

<!-- image -->

## Simplified Block Diagram

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| 2 | Order Codes | 5 |
| - | - | - |
| 3 | Mechanical and Electrical Interfacing 3.1 . . . . . . . . . . | 6 6 |
|  | Size of the board . . |  |
| 4 | Connectors | 7 |
| 5 | Reset to Factory Defaults | 10 |
| 6 | I/Os 6.1 | 12 12 |
|  | Analog input AIN0 . . . . . . . Digital inputs GPI0 |  |
|  | . . . . . 6.2 and GPI1 . . . . . . 6.3 . . . | 12 |
|  | Digital output GPO0 . | 12 |
|  | . . . . . . HOME/STOP_L/STOP_R switch inputs input | 12 |
|  | 6.4 6.5 External incremental encoder . 6.6 inputs . . . . . . . . | 12 |
|  | Step/Direction . . pins . . . . | 12 |
|  | 6.7 Address . . . . . . . . . . . | 12 |
| 7 | Communication 7.1 RS485 . . . . | 14 14 |
|  | . . . . . . . . . . . . . . . 7.2 CAN |  |
|  | . . . . . . . . . . . . . . . . . . . . | 15 |
| 8 | Functional Description | 17 |
| 9 | Operational Ratings and Characteristics | 18 |
| 10 | Abbreviations used in this Manual | 20 |
| 11 | Figures Index | 21 |
| 12 | Tables Index | 22 |
| 13 | Supplemental Directives 13.1 | 23 23 |
|  | Producer Information . . . . . . . . . Copyright . . . . . . . |  |
|  | 13.2 . . 13.3 | 23 |
|  | . . . . . . . . Trademark Designations and Symbols 13.4 Target User . . . . . . . . . . . . . . . | 23 23 |
|  | 13.5 Disclaimer: Life Support Systems . . . . . . . | 23 |
|  | 13.6 Disclaimer: Intended Use . . . |  |
|  |  | 23 |
| 14 | 13.7 Collateral Documents & Tools . . . . . | 24 |
|  | Revision History |  |
|  | 14.1 . . . . . . . . . . . 14.2 | 25 |
|  | Hardware Revision Document Revision . . . . . . . . . . . | 25 25 |

3

<!-- image -->

1

Features

## 1 Features

## Motion Controller

The TMCM-1231 is a single axis motor controller/driver board for 2-phase bipolar stepper motors with up to 5A RMS (7A peak) motor coil current. It supports linear ramps, SixPoint™ ramps and S-shaped ramps. Incremental ABN encoders are also supported. For driver-only applications, the TMCM-1231 offers Step/Direction inputs. The TMCM-1231 is also equipped with two analog inputs (0...5V range), two digital inputs and two digital (TTL level) outputs. For communication, RS485 and CAN bus interfaces are available. With CANopen firmware CANopen protocol is supported via the CAN interface.

- Motion profile calculation in real-time.
- Linear, SixPoint™and S-shaped ramps in hardware.
- On the fly alteration of motor parameters (e.g. position, velocity, acceleration).
- Encoder interface.

## Driver

- Home switch and stop switch inputs.
- Motor current: up to 6.5A RMS (9.2A peak, programmable in software).
- Logic supply voltage: +5V DC.
- Motor supply voltage: +24V or +48V DC (+10... +52V DC).
- 256 microsteps per fullstep.
- stealthChop™for quiet operation and smooth motion.
- spreadCycle™highly dynamic current control chopper.
- programmable Step/Dir interface for driver-only applications with microstep interpolation .
- Input for ABN incremental encoder.

## Encoder

- Programmable encoder scaling and support for motor stop on encoder deviation.
- RS485 interface (up to 1Mbit/s).

## Interfaces

- CAN interface (up to 1Mbit/s).
- Left and Right stop switch inputs.
- Step/Dir input.
- Two general purpose digital inputs.
- Two analog inputs (0...5V input range).
- Encoder input for incremental ABN encoder signals.
- Home switch input.
- Board size: 80mm x 40/45mm, height 7mm max.

## Mechanical data

<!-- image -->

- 98-pin slot type connector
- TMCL™remote(direct mode) and standalone operation (memory for up to 2047 TMCL™ commands), fully supported by TMCL-IDE (PC based integrated development environment). Please see TMCM1231 TMCL firmware manual for more details.

## Software

- CANopen firmware with CANopen standard protocol stack for the CAN interface. Please see TMCM1231 CANopen firmware manual for more details.

<!-- image -->

## 2 Order Codes

The standard version of the TMCM-1231 is pre-programmed with either TRINAMIC TMCL™ firmware or CANopen firmware.

Order Code Description Size

| TMCM-1231-TMCL | 1-axis bipolar stepper motor controller/driver, up- to 5A RMS motor current, 24V nom. supply, ABN encoder input, S/D input, stop/home switch in- puts, 2 analog inputs , 2 digital inputs, 2 digital outputs, CAN and RS485 interfaces | 80mm x 40mm (connector: 45mm) |
| - | - | - |
| TMCM-1231-CANopen | 1-axis bipolar stepper motor controller/driver, up- to 5A RMS motor current, 24V nom. supply, ABN encoder input, S/D input,stop/home switch in- puts, 2 analog inputs , 2 digital inputs, 2 digital outputs, CAN and RS485 interfaces | 80mm x 40mm (connector: 45mm) |

Table 1: TMCM-1231 Order Codes

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The board has an overall size of 80mm x 40mm without the connector. Together with the slot type connector the board size is 80mm x 45mm. The thickness of the board with components is max. 7mm. There is one 5mm diameter mounting hole.

## 3.1 Size of the board

<!-- image -->

Figure 1: Board dimensions, position of mounting holes and position (pin 1) of connectors (all values in mm)

<!-- image -->

## 4 Connectors

For trying out the TMCM-1231 for the first time we recommend using a Trinamic base board. But a base board can also be designed by the user.

The TMCM-1231 is equipped with an 98-pin slot type connector. As a mating connector on base boards an 98-pin PCIe slot can be used (but please do not try to plug the module into the PCIe slot of a PC main board). All signals of the module are routed via the slot type connector. These are the supply voltages, the CAN and RS485 interface, motor coils, encoder inputs and all other signals needed by the module. The pins located on the top side of the module PCB are labelled B1...B48 and the pins located on the bottom side of the PCB are labelled A1...A48.

## NOTICE

Start with power supply OFF and do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes whenthemotoris(dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

Slot Type Connector Pin Assigment (PCB Top Side)

| Pin | Label | Direction | Description |
| - | - | - | - |
| B1 | +48V | input | Motor supply voltage |
| B2 | +48V | input | Motor supply voltage |
| B3 | +48V | input | Motor supply voltage |
| B4 | +48V | input | Motor supply voltage |
| B5 | GND | - | Power and signal ground |
| B6 | GND | - | Power and signal ground |
| B7 | GND | - | Power and signal ground |
| B8 | GND | - | Power and signal ground |
| B9 | NC | - | not connected |
| B10 | NC | - | not connected |
| B11 | NC | - | not connected |
| B12 | OA2 | output | Motor coil A pin 2 |
| B13 | OA2 | output | Motor coil A pin 2 |
| B14 | OA2 | output | Motor coil A pin 2 |
| B15 | OA2 | output | Motor coil A pin 2 |
| B16 | OA1 | output | Motor coil A pin 1 |
| B17 | OA1 | output | Motor coil A pin 1 |
| B18 | OA1 | output | Motor coil A pin 1 |
| B19 | OA1 | output | Motor coil A pin 1 |
| B20 | OB2 | output | Motor coil B pin 2 |

<!-- image -->

Pin Label Direction Description Slot Type Connector Pin Assigment (PCB Bottom Side)

| B21 | OB2 | output | Motor coil B pin 2 |
| - | - | - | - |
| B22 | OB2 | output | Motor coil B pin 2 |
| B23 | OB2 | output | Motor coil B pin 2 |
| B24 | OB1 | output | Motor coil B pin 1 |
| B25 | OB1 | output | Motor coil B pin 1 |
| B26 | OB1 | output | Motor coil B pin 1 |
| B27 | OB1 | output | Motor coil B pin 1 |
| B28 | NC |  | not connected |
| B29 | GND | - | Power and signal ground |
| B30 | NC | - | not connected |
| B31 | NC | - | not connected |
| B32 | NC | - | not connected |
| B33 | GND | - | Power and signal ground |
| B34 | SYNC | input | Synchronization signal input |
| B35 | IRQ | output | Interrupt output |
| B36 | ENABLE | input | Motor coil enable input |
| B37 | GND | - | Power and signal ground |
| B38 | GPI1 | input | General purpose digital input #1 |
| B39 | GPI0 | input | General puspose digital input #0 |
| B40 | GND | - | Power and signal ground |
| B41 | NC | - | not connected #1 |
| B42 | GPO0 | output | General purpose digital output #0 |
| B43 | GND | - | Power and signal ground |
| B44 | RS485_A | in/out | RS485+ (non-inverted) signal |
| B45 | RS485_B | in/out | RS485- (inverted) signal |
| B46 | CAN_L | in/out | CAN bus low |
| B47 | CAN_H | in/out | CAN bus high |
| B48 | GND | - | Power and signal ground |
| B49 | +5V | input | Logic supply voltage |

Table 2: Top Side Slot Connector Pin Assignment

<!-- image -->

| Pin | Label | Direction | Description |
| - | - | - | - |
| A1 | +48V | input | Motor supply voltage |
| A2 | +48V | input | Motor supply voltage |
| A3 | +48V | input | Motor supply voltage |
| A4 | +48V | input | Motor supply voltage |
| A5 | GND | - | Power and signal ground |
| A6 | GND | - | Power and signal ground |
| A7 | GND | - | Power and signal ground |
| A8 | GND | - | Power and signal ground |
| A9 | NC | - | Not connected |
| A10 | NC | - | Not connected |
| A11 | NC | - | Not connected |
| A12 | OA2 | output | Motor coil A pin 2 |
| A13 | OA2 | output | Motor coil A pin 2 |
| A14 | OA2 | output | Motor coil A pin 2 |
| A15 | OA2 | output | Motor coil A pin 2 |
| A16 | OA1 | output | Motor coil A pin 1 |
| A17 | OA1 | output | Motor coil A pin 1 |
| A18 | OA1 | output | Motor coil A pin 1 |
| A19 | OA1 | output | Motor coil A pin 1 |
| A20 | OB2 | output | Motor coil B pin 2 |
| A21 | OB2 | output | Motor coil B pin 2 |
| A22 | OB2 | output | Motor coil B pin 2 |
| A23 | OB2 | output | Motor coil B pin 2 |
| A24 | OB1 | output | Motor coil B pin 1 |
| A25 | OB1 | output | Motor coil B pin 1 |
| A26 | OB1 | output | Motor coil B pin 1 |
| A27 | OB1 | output | Motor coil B pin 1 |
| A28 | NC |  | not connected |
| A29 | GND | - | Power and signal ground |
| A30 | ENC_A | input | Encoder signal A (A channel) |
| A31 | ENC_B | input | Encoder signal B (B channel) |
| A32 | ENC_N | input | Encoder signal N (null channel) |
| A33 | GND | - | Power and signal ground |

<!-- image -->

Pin Label Direction Description

| A34 | STOP_L | input | Left stop switch |
| - | - | - | - |
| A35 | STOP_R | input | Right stop switch |
| A36 | HOME | input | Home switch |
| A37 | GND | - | Power and signal ground |
| A38 | DIR | input | direction signal input |
| A39 | STEP | input | step signal input |
| A40 | GND | - | Power and signal ground |
| A41 | NC | - | not connected |
| A42 | AIN0 | input | General purpose analog/digital input |
| A43 | GND | - | Power and signal ground |
| A44 | ADDR3 | input | Module address bit 3 |
| A45 | ADDR2 | input | Module address bit 2 |
| A46 | ADDR1 | input | Module address bit 1 |
| A47 | ADDR0 | input | Module address bit 0 |
| A48 | GND | - | Power and signal ground |
| A49 | +5V | input | Logic supply voltage |

Table 3: Bottom Side Slot Connector Pin Assignment

| NOTICE | motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor. |
| - | - |

NOTICE

Do not remove or plug in the module while the base board is powered!

## 5 Reset to Factory Defaults

For this procedure two pads on the top side of the module have to be shorted (electrically connected with each other) during power-on. Please perform the following steps:

It is possible to reset all settings in firmware for the TMCM-1231 to factory defaults without establishing a working communication connection. This might be helpful in case communication parameters of the preferred interface have been set to unknown values or got lost.

1. Switch power supply OFF.
3. Switch power supply ON again.
2. Short CLK and DIO pads of programming pads on bottom of pcb (see figure 2).

<!-- image -->

4. Wait a few seconds.
6. Remove the short between the two pads.
5. Switch power supply OFF again.
7. After switching power supply ON again all permanent settings have been restored to factory defaults.

<!-- image -->

Figure 2: Reset to factory default settings

<!-- image -->

## 6 I/Os

## 6.1 Analog input AIN0

The slot connector offers two analog inputs, two digital inputs and digital ouputs. All inputs can be used for different purposes explained in more detail in the following subsections.

The TMCM-1231 is equipped with one analog input. The analog input voltage range is approx. 0...+5V. For voltages above +5V saturation takes place, but up-to 30V higher voltages are tolerated without destroying the input. For analog to digital conversion the integrated ADC of the on-board microcontroller is used. Resolution of this converter is 12bit (0..4095). The analog input can also be used as a digital input.

The TMCM-1231 offers two digital inputs GPI0 and GPI1. Their input voltage range is 0...+5V. Higher voltages (up to 30V) are also tolerated without destroying the input. Voltages bove 1V are recognized as logical '1' and below 1V as logical '0'.

## 6.2 Digital inputs GPI0 and GPI1

## 6.3 Digital output GPO0

## 6.4 HOME/STOP\_L/STOP\_R switch inputs

The TMCM-1231 is equipped with one digital output GPO0. It is a 5V level TTL output.

The TMCM-1231 offers two inputs which can be used as left (STOP\_L) and right (STOP\_R) stop switch inputs. When enabled in software the STOP\_L switch input will stop motor movement in negative direction (step counter decreasing) while activated. Likewise the STOP\_R switch input will stop motor movement in positive direction (step counter increasing) while activated.

An external incremental A/B/N encoder may be connected to the encoder interface ENC\_A, ENC\_B and ENC\_N. Encoder with push-pull signals (e.g. +5V TTL) and open-drain output signals are supported (singleended). Add external pull-up resistors (to +5V) when using encoders with open-drain outputs.

## 6.5 External incremental encoder input

## 6.6 Step/Direction inputs

## 6.7 Address pins

The TMCM-1231 may be used as driver with an external motion controller. In this case the Step/Direction output signals of the external motion controller may be connected to the Step/Dir inputs of the TMCM1231. Please note that these signals have to be TTL level signals.

The address pins ADDR0, ADDR1, ADDR2 and ADDR3 can be used to set the TMCL module address or CANopen node ID of the TMCM-1231. This is useful when a base board with more than one slot is being used. In this case, every slot can be assigned to one specific TMCL module address or CANopen node ID by hardware.

When all address pins are pulled low, the address pins are not used. The TMCL module address or CANopen node ID stored in the EEPROM of the module will be used then. So in this case address / ID

<!-- image -->

settings will be set in software.

When at least one of the address pins is pulled high the address or ID set by the address pins will be used. With TMCL, the module address will be determined by the address pins (1...15), and the reply address will always be 255. This is true for CAN and for RS485 communication. With CANopen, the node ID will be determined by the address pins (1...15).

<!-- image -->

## 7 Communication

For remote control and communication with a host system the TMCM-1231 provides a two wire RS485 bus interface. For proper operation the following items should be taken into account when setting up an RS485 network:

## 7.1 RS485

## 1. BUS STRUCTURE:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

Figure 3: RS485 bus structure with termination resistors

<!-- image -->

## 2. BUS TERMINATION:

## 3. NUMBER OF NODES:

Especially for longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1231 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

TheRS485electrical interface stadard (EIA-485) allows up to 32 nodes to be connected to a single bus. The bus transceiver used on the TMCM-1231 units (SN65HVD1781D) offers a significantly reduced bus load compared to the standard and allows a maximum of 255 units to be connected to a single RS485 bus using standard TMCL firmware. Please note: usually it cannot be expected to get reliable communication with the maximum number of nodes connected to one bus and maximum supported communication speed at the same time. Instead, a compromise has to be found between bus cable length, communication speed and number of nodes.

The maximum RS485 communication speed supported by the TMCM-1231 hardware is 1Mbit/s. Factory default is 9600 bit/s. Please see separate TMCM-1231 TMCL firmware manual for information regarding other possible communication speeds below the upper hardware limit.

## 4. COMMUNICATION SPEED:

## 5. NO FLOATING BUS LINES:

There are actually two options which can be recommended: Add resistor (bias) network on one side of the bus, only (120R termination resistor still at both ends):

Avoid floating bus lines while neither the host/master nor one of the slaves along the bus line is transmitting data (all bus nodes switched to receive mode). Floating bus lines may lead to communication errors. In order to ensure valid signals on the bus it is recommended to use a resistor network connecting both bus lines to well defined logic levels.

<!-- image -->

Figure 4: RS485 bus lines with resistor (bias) network on one side, only

<!-- image -->

Or add resistor network at both ends of the bus (like Profibus™ termination):

Figure 5: RS485 bus lines with Profibus™recommended line termination

<!-- image -->

## 7.2 CAN

## 1. BUS STRUCTURE:

For remote control and communication with a host system the TMCM-1231 provides a CAN bus interface. Please note that the CAN interface is not available in case USB is connected. For proper operation the following items should be taken into account when setting up a CAN network:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

<!-- image -->

Figure 6: CAN bus structure with termination resistors

<!-- image -->

Especially for longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1231 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

## 2. BUS TERMINATION:

## 3. BUS TERMINATION:

The bus transceiver used on the TMCM-1231 units (TJA1051T) supports at least 110 nodes under optimum conditions. Practically achievable number of nodes per CAN bus highly depend on bus length (longer bus -&gt; less nodes) and communication speed (higher speed -&gt; less nodes).

<!-- image -->

## 8 Functional Description

The TMCM-1231 comes with the PC based software development environment TMCL-IDE for the Trinamic Motion Control Language (TMCL™). Using predefined TMCL™ high level commands like move to position a rapid and fast development of motion control applications is guaranteed. Whereas the boot loader is installed during production and testing at TRINAMIC and remains usually untouched throughout the whole lifetime, the firmware can be updated by the user via any serial interface.

The TMCM-1231 is a highly integrated single axis controller/driver module for stepper motors with up-to 7A RMS / 10A peak motor coil current. The TMCM-1231 can be controlled via RS485 or CAN interface.

Communication traffic is kept low since all time critical operations, e.g. ramp calculation, are perfomrmed on-board. Full remote control of the device with feedback is possible. The firmware of the module can be updated via any of the serial interfaces.

## The TMCM-1231 module contains the following main components:

- Microcontroller (ARM Cortex-M0+™), responsible for overall control and communication
- Advanced stepper motor driver with stallGuard2™ and coolStep™ with MOSFET driver stage (8x power N-MOSFETs for bipolar stepper motor).
- Highly integrated advanced stepper motor controller supporting linear, SixPoint™ and S-shaped ramps in hardware.
- RS485 and CAN transceivers.

<!-- image -->

Figure 7: TMCM-1231 block diagram

<!-- image -->

## 9 Operational Ratings and Characteristics

| NOTICE | below the upper limit of +30V! Otherwise the board electronics will seriously be damaged! Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended. |
| - | - |

General Operational Ratings

Table 4: General operational ratings of the module

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V Motor | Motor power supply voltage | 10 | 24...48 | 52 | V |
| I Motor | Motor power supply current |  | <<I COIL_RMS | 1.4 x I COIL_RMS | A |
| V Logic | Logic power supply voltage |  | 5 |  | V |
| I Logic | Logic power supply current |  | tbd |  | mA |
| I COIL_PEAK | Motor coil current for sine wave peak (chopper regulated, adjustable via software) | 0 | 0...9.2 | 9.2 | A |
| I COIL_RMS | Continuous motor current ( RMS) | 0 | 0...6.5 | 6.5 | A |
| T ENV | Environmental temperature at rated current (no forced cooling reaquired) | -30 |  | 60 | °C |

Operational Ratings of the I/Os Operational Ratings of the RS485 Interface Operational Ratings of the CAN Interface

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V OUT | Voltage at digital outputs OUT0 and OUT1 | 0 |  | 5 | V |
| I OUT | Current through OUT0 and OUT1 |  |  | 20 | mA |
| V input | Input voltage for digital and analog inputs | 0 | 0...5 | 5 | V |
| V AIN | Measurement range for analog input | 0 |  | 5 | V |
| V GPI_L | Low level voltage for GPI (digital inputs) |  |  | 1 | V |
| V GPI_H | High level voltage for GPI (digital inputs) | 2.9 |  |  | V |
| V STOP_L/R_L | Lowlevel voltage for stop and homeswitch inputs |  | 1 |  | V |
| V STOP_L/R_H | High level voltage for stop and home switch in- puts | 0 | 2.9 |  | V |
| f STEP/DIR | Max. frequency for step/direction inputs |  | 250 |  | kHz |

Table 5: Operational ratings of I/Os

<!-- image -->

Table 6: Operational ratings of the RS485 interface

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| N RS485 | Number of nodes connected to single RS485 network |  |  | 256 |  |
| f RS485 | Max. speed for RS485 network |  |  | 1Mbit/s |  |

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| N CAN | Number of nodes connected to single CAN network |  |  | >110 |  |
| f CAN | Max. speed for CAN network |  |  | 1Mbit/s |  |

Table 7: Operational ratings of the CAN interface

<!-- image -->

## 10 Abbreviations used in this Manual

Abbreviation Description

| IDE | Integrated Development Environment |
| - | - |
| LED | Light Emmitting Diode |
| RMS | Root Mean Square value |
| TMCL | TRINAMIC Motion Control Language |

Table 8: Abbreviations used in this Manual

<!-- image -->

## 11 Figures Index

|  | ing holes and position (pin 1) of con- nectors (all values in mm) . . . . . . . . . . | 6 | 5 | network on one side, only . . . . . . . 15 RS485buslineswithProfibus™recommended . |  |
| - | - | - | - | - | - |
| 2 | Reset to factory default settings | 11 | 6 | line termination . . . . . . . . . . . . CAN bus structure with termination . . . . . . . . . . . . . | 15 |
| 3 | RS485 bus structure with termination resistors . . . . . . . . . . . . . . . . . | 14 | 7 | resistors . . . . | 16 |
|  |  |  |  | TMCM-1231 block diagram . . . . . . | 17 |

(bias)

<!-- image -->

1

Board dimensions, position of mount-

4

RS485 bus lines with resistor

## 12 Tables Index

| 1 2 | TMCM-1231 Order Codes . . . . . . . Top Side Slot Connector Pin | 5 8 | 6 Operational ratings of the RS485inter- face . . . . . . . . . . . . . . . . . . . . | 19 |
| - | - | - | - | - |
| 3 | Assignment Bottom Side Slot Connector Pin As- signment . . . . . . . . . . . . . . . . . | 10 | 7 Operational ratings of the CANinterface 8 Abbreviations used in this Manual . . | 19 20 |
| 4 | General operational ratings of the module . . . . . . . . . . . . . . . . . . . . . . . . | 18 | 9 Hardware Revision . . . . . . . . . | 25 |
| 5 | Operational ratings of I/Os | 18 | . . 10 Document Revision . . . . . . . . . . . | 25 |

<!-- image -->

## 13 Supplemental Directives

## 13.2 Copyright

## 13.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 13.3 Trademark Designations and Symbols

Redistribution of sources or derived formats (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete data sheet, user manual, and documentation of this product including associated application notes; and a reference to other available product-related documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 13.4 Target User

This Hardware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 13.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 13.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 13.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 14 Revision History

## 14.1 Hardware Revision

Version Date Author

| V1.0 | 2020-MAY-05 | HH | Initial version. |
| - | - | - | - |
| V1.1 | 2020-AUG-13 | HH | IN1 and OUT1 removed. (A41 and B41 not connected any more.) |

## 14.2 Document Revision

Version Date Author Description Description

Table 9: Hardware Revision

| 1.00 | 2020-MAY-25 | OK | Initial version. |
| - | - | - | - |
| 1.01 | 2020-NOV-03 | OK | Covers hardware V1.1. |
| 1.02 | 2021-AUG-18 | OK | New block diagram. |

Table 10: Document Revision

<!-- image -->