<!-- lastmod 2025-09-05 -->
## TMCM-1637 Hardware Manual

The TMCM-1637 is a single axis controller/driver module for single phase DC motors, two phase bipolar stepper motors and three phase BLDC motors. The TMCM-1637 can either be used with TMCL firmware supporting standalone operation as well as direct mode control using the TMCL™ protocol or with CANopen firmware supporting control using the CANopen® protocol.

Hardware Version V1.2 | Document Revision V1.02 · 2021-JAN-08

<!-- image -->

## Features

- +10...30V DC motor supply voltage
- Single axis controller/driver with field oriented control
- Up to 5A RMS motor current
- Single-ended ABN encoder interface
- RS485 and CAN interface
- Hall sensor inputs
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
| 3 | Mechanical and Electrical Interfacing 3.1 Size of the board . . . . . . . . . . | 6 6 |
|  | . . . . . |  |
| 4 | Connectors | 7 |
| 5 | Reset to Factory Defaults | 12 |
| 6 | I/Os 6.1 | 13 13 |
|  | Analog input AIN0 . . . . . . . . . . . 6.2 Digital Inputs |  |
|  | . . . . IN0 and IN1 . . . . . . . . . . OUT0 . . | 13 |
|  | Digital Output . . . . | 13 |
|  | 6.3 . . . . . . . 6.4 HOME/STOP_L/STOP_R switch inputs . . . 6.5 Incremental encoder input . . . . . | 13 |
|  | . . . . input . . . . . | 13 |
|  | 6.6 Hall sensor . . . . . . . . . . | 13 |
|  | Step/Direction inputs . . . . . . . . . . . . . pins . . . . . | 13 |
|  | 6.7 6.8 Address | 14 |
|  | . . . . . . . . . . . . . 6.9 Direct RS485 interface to the TMC4671 chip | 14 |
| 7 | Communication 7.1 RS485 . . . . . | 15 15 |
|  | . . . . . . . . . . . . . . . . . CAN |  |
|  | 7.2 . . . . . . . . . . . . . . . . . . . . . . . | 16 |
| 8 | Functional Description | 18 |
| 9 | Operational Ratings and Characteristics | 19 |
| 10 | Abbreviations used in this Manual | 21 |
| 11 | Figures Index | 22 |
| 12 | Tables Index | 23 |
| 13 | Supplemental Directives 13.1 | 24 24 |
|  | Producer Information . . . . . . . . . . . . 13.2 Copyright . . . . . . . . . . . . . . . . . . . | 24 |
|  | and Symbols . . . | 24 |
|  | . 13.3 Trademark Designations Target User . . . . . . . . . . . | 24 24 |
|  | 13.4 13.5 Disclaimer: |  |
|  | . . . . . . . Life Support Systems . . . . . . 13.6 Disclaimer: Intended Use . . . . | 24 |
|  | . . . . . . & Tools |  |
| 14 | 13.7 Collateral Documents . . . . . . . . | 25 26 |
|  | Revision History 14.1 . . . . . . . . . . . . . . | 26 |
|  | Hardware Revision 14.2 Document Revision . . . . . . . . . . . . . . | 26 |

3

<!-- image -->

1

Features

## 1 Features

## Motion Controller

The TMCM-1637 is a single axis field oriented motor controller/driver board. It supports single phase DC motors, two phase bipolar stepper motors and three phase BLDC motors with up to 5A RMS (7A peak) motor coil current. For motor commutation and position feedback, hall sensors or incremental ABN encoders can be used. For driver-only applications, the TMCM-1637 offers Step/Direction inputs. The TMCM-1637 is also equipped with two analog inputs (0...5V range), two digital inputs and two digital (TTL level) outputs. For communication, RS485 and CAN bus interfaces are available.

- Motion profile calculation in real-time.
- Linear ramps controlled by firmware.
- On the fly alteration of motor parameters (e.g. position, velocity, acceleration).
- Encoder interface.
- Home switch and stop switch inputs.
- Hall sensor interface.

## Driver

- Motor supply voltage: +24V DC (+10... +30V DC).
- Motor current: up to 5A RMS (7A peak, programmable in software).
- Logic supply voltage: +5V DC.

## Encoder

- Step/Dir interface for driver-only applications.
- Input for ABN incremental encoder.

## Interfaces

- Programmable encoder scaling and support for motor stop on encoder deviation.
- RS485 interface (up to 1Mbit/s).
- Step/Dir input.
- CAN interface (up to 1Mbit/s).
- Left and Right stop switch inputs.
- Encoder input for incremental ABN encoder signals.
- Two general purpose digital inputs.
- Hall sensor interface.
- Home switch input.
- Two analog inputs (0...5V input range).

## Mechanical data

- 98-pin slot type connector
- Board size: 80mm x 40/45mm, height 7mm max.

<!-- image -->

## Software

- CANopen firmware with CANopen standard protocol stack for the CAN interface. Please see TMCM1637 CANopen firmware manual for more details.
- TMCL™remote(direct mode) and standalone operation (memory for up to 2047 TMCL™ commands), fully supported by TMCL-IDE (PC based integrated development environment). Please see TMCM1637 TMCL firmware manual for more details.

<!-- image -->

## 2 Order Codes

Order Code

The standard version of the TMCM-1637 is pre-programmed with either TMCL™ firmware or CANopen® firmware.

Table 1: TMCM-1637 Order Codes

| TMCM-1637-TMCL | 1-axis field oriented motor controller/driver, up- to 5A RMS motor current, 24V nom. supply, ABN encoder input, hall sensor input, S/D input, stop/home switch inputs, 1 analog input, 2 digital inputs, 1 digital output, CANandRS485 interfaces | 80mm x 40mm (connector: 45mm) |
| - | - | - |
| TMCM-1637-CANopen | 1-axis field oriented motor controller/driver, up- to 5A RMS motor current, 24V nom. supply, ABN encoder input, hall sensor input, S/D in- put,stop/home switch inputs, 1 analog input, 2 digital inputs, 1 digital output, CAN and RS485 in- terfaces | 80mm x 40mm (connector: 45mm) |

Description Size

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The board has an overall size of 80mm x 40mm without the connector. Together with the slot type connector the board size is 80mm x 45mm. The thickness of the board with components is max. 7mm. There is one 5mm diameter mounting hole.

## 3.1 Size of the board

<!-- image -->

Figure 1: Board dimensions, position of mounting holes and position (pin 1) of connectors (all values in mm)

<!-- image -->

## 4 Connectors

For trying out the TMCM-1637 for the first time we recommend using a Trinamic base board. But a base board can also be designed by the user.

The TMCM-1637 is equipped with an 98-pin slot type connector. As a mating connector on base boards an 98-pin PCIe slot can be used (but please do not try to plug the module into the PCIe slot of a PC main board). All signals of the module are routed via the slot type connector. These are the supply voltages, the CAN and RS485 interface, motor coils, encoder inputs and all other signals needed by the module. The pins located on the top side of the module PCB are labeled B1...B48 and the pins located on the bottom side of the PCB are labeled A1...A48.

## NOTICE

Start with power supply OFF and do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes whenthemotoris(dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

Slot Type Connector Pin Assignment (PCB Top Side)

| Pin | Label | Direction | Description |
| - | - | - | - |
| B1 | NC | - | not connected |
| B2 | NC | - | not connected |
| B3 | NC | - | not connected |
| B4 | NC | - | not connected |
| B5 | GND | - | Power and signal ground |
| B6 | GND | - | Power and signal ground |
| B7 | GND | - | Power and signal ground |
| B8 | GND | - | Power and signal ground |
| B9 | +24V | input | Motor supply voltage |
| B10 | +24V | input | Motor supply voltage |
| B11 | +24V | input | Motor supply voltage |
| B12 | OA2 | output | Stepper motor: coil A pin 2 |
| B13 | OA2 | output | Stepper motor: coil A pin 2 |
| B14 | OA2 | output | Stepper motor: coil A pin 2 |
| B15 | OA2 | output | Stepper motor: coil A pin 2 |
| B16 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| B17 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| B18 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |

<!-- image -->

Pin Label Direction Description Pin Label Direction Description Slot Type Connector Pin Assignment (PCB Bottom Side)

| B19 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| - | - | - | - |
| B20 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| B21 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| B22 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| B23 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| B24 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| B25 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| B26 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| B27 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| B28 | NC |  | not connected |
| B29 | GND | - | Power and signal ground |
| B30 | HALL_U | input | Hall sensor U |
| B31 | HALL_V | input | Hall sensor V |
| B32 | HALL_W | input | Hall sensorW |
| B33 | GND | - | Power and signal ground |
| B34 | SYNC | input | Synchronization signal input |
| B35 | IRQ | output | Interrupt output |
| B36 | ENABLE | input | Motor coil enable input |
| B37 | GND | - | Power and signal ground |
| B38 | IN1 | input | General purpose digital input #3 |
| B39 | IN0 | input | General purpose digital input #2 |
| B40 | GND | - | Power and signal ground |
| B41 | RS485B_4671 | input | Direct RS485 interface to the TMC4671 chip |
| B42 | OUT0 | output | General purpose digital output #0 |
| B43 | GND | - | Power and signal ground |
| B44 | RS485_A | in/out | RS485+ (non-inverted) signal |
| B45 | RS485_B | in/out | RS485- (inverted) signal |
| B46 | CAN_L | in/out | CAN bus low |

<!-- image -->

| B47 | CAN_H | in/out | CAN bus high |
| - | - | - | - |
| B48 | GND | - | Power and signal ground |
| B49 | +5V | input | Logic supply voltage |

Table 2: Top Side Slot Connector Pin Assignment

<!-- image -->

| Pin | Label | Direction | Description |
| - | - | - | - |
| A1 | NC | - | not connected |
| A2 | NC | - | not connected |
| A3 | NC | - | not connected |
| A4 | NC | - | not connected |
| A5 | GND | - | Power and signal ground |
| A6 | GND | - | Power and signal ground |
| A7 | GND | - | Power and signal ground |
| A8 | GND | - | Power and signal ground |
| A9 | +24V | input | Motor supply voltage |
| A10 | +24V | input | Motor supply voltage |
| A11 | +24V | input | Motor supply voltage |
| A12 | OA2 | output | Stepper motor: coil A pin 2 |
| A13 | OA2 | output | Stepper motor: coil A pin 2 |
| A14 | OA2 | output | Stepper motor: coil A pin 2 |
| A15 | OA2 | output | Stepper motor: coil A pin 2 |
| A16 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| A17 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| A18 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| A19 | OA1/W | output | Stepper motor: coil A pin 1 BLDC motor: phaseW |
| A20 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| A21 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| A22 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| A23 | OB2/V | output | Stepper motor: coil B pin 2 BLDC motor: phase V |
| A24 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| A25 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| A26 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |

<!-- image -->

Pin

NOTICE

NOTICE

Label Direction Description

Table 3: Bottom Side Slot Connector Pin Assignment

| A27 | OB1/U | output | Stepper motor: coil B pin 1 BLDC motor: phase U |
| - | - | - | - |
| A28 | NC |  | not connected |
| A29 | GND | - | Power and signal ground |
| A30 | ENC_A | input | Encoder signal A (A channel) |
| A31 | ENC_B | input | Encoder signal B (B channel) |
| A32 | ENC_N | input | Encoder signal N (null channel) |
| A33 | GND | - | Power and signal ground |
| A34 | STOP_L | input | Left stop switch |
| A35 | STOP_R | input | Right stop switch |
| A36 | HOME | input | Home switch |
| A37 | GND | - | Power and signal ground |
| A38 | DIR | input | direction signal input |
| A39 | STEP | input | step signal input |
| A40 | GND | - | Power and signal ground |
| A41 | RS485A_4671 | input | Direct RS485 interface to the TMC4671 chip |
| A42 | AIN0 | input | General purpose analog/digital input #0 |
| A43 | GND | - | Power and signal ground |
| A44 | ADDR3 | input | Module address bit 3 |
| A45 | ADDR2 | input | Module address bit 2 |
| A46 | ADDR1 | input | Module address bit 1 |
| A47 | ADDR0 | input | Module address bit 0 |
| A48 | GND | - | Power and signal ground |
| A49 | +5V | input | Logic supply voltage |

Do not connect or disconnect a motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

Do not remove or plug in the module while the base board is powered!

<!-- image -->

## 5 Reset to Factory Defaults

For this procedure two pads on the top side of the module have to be shorted (electrically connected with each other) during power-on. Please perform the following steps:

It is possible to reset all settings in firmware for the TMCM-1637 to factory defaults without establishing a working communication connection. This might be helpful in case communication parameters of the preferred interface have been set to unknown values or got lost.

1. Switch power supply OFF.
3. Switch power supply ON again.
2. Short CLK and DIO pads of programming pads on bottom of PCB (see figure 2).
4. Wait a few seconds.
6. Remove the short between the two pads.
5. Switch power supply OFF again.
7. After switching power supply ON again all permanent settings have been restored to factory defaults.

<!-- image -->

Figure 2: Reset to factory default settings

<!-- image -->

## 6 I/Os

## 6.1 Analog input AIN0

The slot connector offers two analog inputs, two digital inputs and digital outputs. All inputs can be used for different purposes explained in more detail in the following subsections.

The TMCM-1637 is equipped with one analog inputs. The analog input voltage range is approx. 0...+5V. For voltages above +5V saturation takes place but, up-to 30V higher voltages are tolerated without destroying the input. For analog to digital conversion the integrated ADC of the on-board microcontroller is used. Resolution of this converter is 12bit (0..4095). The analog inputs can also be used as a digital inputs.

The TMCM-1637 offers two digital inputs IN0 and IN1. Their input voltage range is 0...+5V. Higher voltages (up to 30V) are also tolerated without destroying the input. Voltages above 1V are recognized as logical '1' and below 1V as logical '0'.

## 6.2 Digital Inputs IN0 and IN1

## 6.3 Digital Output OUT0

## 6.4 HOME/STOP\_L/STOP\_R switch inputs

The TMCM-1637 is equipped with one general purpose digital output, using TTL level (0...+5V).

The TMCM-1637 offers two inputs which can be used as left (STOP\_L) and right (STOP\_R) stop switch inputs. When enabled in software the STOP\_L switch input will stop motor movement in negative direction (step counter decreasing) while activated. Likewise the STOP\_R switch input will stop motor movement in positive direction (step counter increasing) while activated.

An incremental A/B/N encoder can be connected to the encoder interface ENC\_A, ENC\_B and ENC\_N. Encoder with push-pull signals (e.g. +5V TTL) and open-drain output signals are supported (single-ended). The module is equipped with 4k7 pull-up resistors to +5V.

## 6.5 Incremental encoder input

## 6.6 Hall sensor input

## 6.7 Step/Direction inputs

Hall sensor may be connected to the inputs HALL\_U, HALL\_V, HALL\_W. The module is equipped with 4k7 pull-up resistors to +5V.

The TMCM-1637 may be used as driver with an external motion controller. In this case the Step/Direction output signals of the external motion controller may be connected to the Step/Dir inputs of the TMCM1637. Please note that these signals have to be TTL level signals.

<!-- image -->

## 6.8 Address pins

When all address pins are pulled low, the address pins are not used. The TMCL module address or CANopen node ID stored in the EEPROM of the module will be used then. So in this case address / ID settings will be set in software.

The address pins ADDR0, ADDR1, ADDR2 and ADDR3 can be used to set the TMCL module address or CANopen node ID of the TMCM-1637. This is useful when a base board with more than one slot is being used. In this case, every slot can be assigned to one specific TMCL module address or CANopen node ID by hardware.

When at least one of the address pins is pulled high the address or ID set by the address pins will be used. With TMCL, the module address will be determined by the address pins (1...15), and the reply address will always be 255. This is true for CAN and for RS485 communication. With CANopen, the node ID will be determined by the address pins (1...15).

## 6.9 Direct RS485 interface to the TMC4671 chip

The pins RS485A\_4671 (A41) and RS485B\_4671 (B41) are connected to the serial interface of the TMC4671 chip via an RS485 transceiver. This way, the TMC4671 chip can also be controlled directly, bypassing the CPU of the TMCM-1637 module. This RS485 interface only works as an input. So it is only possible to write to the TMC4671 registers and not possible to read from the TMC4671 via this interface. This interface is only needed for special cases. In most cases these two pins can be left unconnected.

<!-- image -->

## 7 Communication

For remote control and communication with a host system the TMCM-1637 provides a two wire RS485 bus interface. For proper operation the following items should be taken into account when setting up an RS485 network:

## 7.1 RS485

## 1. BUS STRUCTURE:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

Figure 3: RS485 bus structure with termination resistors

<!-- image -->

## 2. BUS TERMINATION:

## 3. NUMBER OF NODES:

Especially for longer buses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1637 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

The RS485 electrical interface standard (EIA-485) allows up to 32 nodes to be connected to a single bus. The bus transceiver used on the TMCM-1637 units (MAX22501E) offers a significantly reduced bus load compared to the standard and allows a maximum of 255 units to be connected to a single RS485 bus using standard TMCL firmware. Please note: usually it cannot be expected to get reliable communication with the maximum number of nodes connected to one bus and maximum supported communication speed at the same time. Instead, a compromise has to be found between bus cable length, communication speed and number of nodes.

The maximum RS485 communication speed supported by the TMCM-1637 hardware is 1Mbit/s. Factory default is 9600 bit/s. Please see separate TMCM-1637 TMCL firmware manual for information regarding other possible communication speeds below the upper hardware limit.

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

For remote control and communication with a host system the TMCM-1637 provides a CAN bus interface. Please note that the CAN interface is not available in case USB is connected. For proper operation the following items should be taken into account when setting up a CAN network:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

<!-- image -->

Figure 6: CAN bus structure with termination resistors

<!-- image -->

Especially for longer buses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1637 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

## 2. BUS TERMINATION:

## 3. BUS TERMINATION:

The bus transceiver used on the TMCM-1637 units (TJA1051TK/3) supports at least 110 nodes under optimum conditions. Practically achievable number of nodes per CAN bus highly depend on bus length (longer bus -&gt; less nodes) and communication speed (higher speed -&gt; less nodes).

<!-- image -->

## 8 Functional Description

The TMCM-1637 comes with the PC based software development environment TMCL-IDE for the Trinamic Motion Control Language (TMCL™). Using predefined TMCL™ high level commands like move to position a rapid and fast development of motion control applications is guaranteed. Whereas the boot loader is installed during production and testing at TRINAMIC and remains usually untouched throughout the whole lifetime, the firmware can be updated by the user via any serial interface.

The TMCM-1637 is a highly integrated single axis, field oriented controller/driver module for single phase DC motors, two phase stepper motors and three phase BLDC motors with up-to 5A RMS / 7A peak motor coil current. The TMCM-1637 can be controlled via RS485 or CAN interface.

Communication traffic is kept low since all time critical operations, e.g. ramp calculation, are perfomrmed on-board. Full remote control of the device with feedback is possible. The firmware of the module can be updated via the CAN or the RS485 interface.

## The TMCM-1637 module contains the following main components:

- Microcontroller (ARM Cortex-M0+™), responsible for overall control and communication
- MOSFET driver stage.
- Highly integrated advanced field oriented motor controller supporting field oriented control in hardware.
- RS485 and CAN transceivers.

<!-- image -->

Figure 7: TMCM-1637 block diagram

<!-- image -->

## 9 Operational Ratings and Characteristics

| NOTICE | below the upper limit of +30V! Otherwise the board electronics will seriously be damaged! Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended. |
| - | - |

General Operational Ratings

Table 4: General operational ratings of the module

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V Motor | Motor power supply voltage | 10 | 12...24 | 30 | V |
| I Motor | Motor power supply current |  | <<I COIL_RMS | 1.4 x I COIL_RMS | A |
| V Logic | Logic power supply voltage |  | 5 |  | V |
| I Logic | Logic power supply current |  | tbd |  | mA |
| I COIL_PEAK | Motor coil current for sine wave peak (chopper regulated, adjustable via software) | 0 | 0...7 | 7 | A |
| I COIL_RMS | Continuous motor current ( RMS) | 0 | 0...5 | 5 | A |
| T ENV | Environmental temperature at rated current (no forced cooling reaquired) | -30 |  | 60 | °C |

Operational Ratings of the I/Os Operational Ratings of the RS485 Interface Operational Ratings of the CAN Interface

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V OUT | Voltage at digital output OUT0 | 0 |  | 5 | V |
| V OUT | Current through OUT0 |  |  | 20 | mA |
| V IN0/1 | Input voltage for inputs IN0...IN1 | 0 | 0...5 | 5 | V |
| V AIN0 | Measurement range for analog input AIN0 | 0 |  | 5 | V |
| V IN0/1_L | Low level voltage for IN0...IN1 (digital inputs) |  |  | 1 | V |
| V IN0/1_H | High level voltage for IN0...IN1 (digital inputs) | 2.9 |  |  | V |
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

| FOC | Field Oriented Control |
| - | - |
| IDE | Integrated Development Environment |
| LED | Light Emmitting Diode |
| RMS | Root Mean Square value |
| TMCL | TRINAMIC Motion Control Language |

Table 8: Abbreviations used in this Manual

<!-- image -->

## 11 Figures Index

|  | ing holes and position (pin 1) of con- nectors (all values in mm) . . . . . . . . . . | 6 | 5 | network on one side, only . . . . . . . 16 RS485buslineswithProfibus™recommended . |  |
| - | - | - | - | - | - |
| 2 | Reset to factory default settings | 12 | 6 | line termination . . . . . . . . . . . . CAN bus structure with termination | 16 |
| 3 | RS485 bus structure with termination resistors . . . . . . . . . . . . . . . . . |  |  | resistors . . . . . . . . . . . . . . . . . TMCM-1637 block diagram . . . . . . | 17 18 |
|  |  | 15 | 7 |  |  |

(bias)

<!-- image -->

1

Board dimensions, position of mount-

4

RS485 bus lines with resistor

## 12 Tables Index

| 1 2 | TMCM-1637 Order Codes . . . . . . . Top Side Slot Connector Pin | 5 9 | 6 Operational ratings of the RS485inter- face . . . . . . . . . . . . . . . . . . . . | 20 |
| - | - | - | - | - |
| 3 | Assignment Bottom Side Slot Connector Pin As- signment . . . . . . . . . . . . . . . . . | 11 | 7 Operational ratings of the CANinterface 8 Abbreviations used Manual . . | 20 21 |
| 4 | General operational ratings of the module . . . . . . . . . . . . . . . . . . . . . . . . | 19 | in this 9 Hardware Revision . . . . . . . . . . . Document Revision . . . . | 26 |
|  | Operational ratings of I/Os |  | 10 . . . . . . . | 26 |
| 5 |  | 19 |  |  |

<!-- image -->

## 13 Supplemental Directives

## 13.2 Copyright

## 13.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 13.3 Trademark Designations and Symbols

Redistributions of source or derived format (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete Datasheet User Manual documentation of this product including associated Application Notes; and a reference to other available productrelated documentation.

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
| V1.1 | 2020-JUN-05 | HH | Corrected version. |
| V1.2 | 2020-OCT-13 | HH | Direct interface to TMC4671 added. |

## 14.2 Document Revision

Version Date Author Description Description

Table 9: Hardware Revision

| 1.00 | 2020-JUN-09 | OK | Initial version. |
| - | - | - | - |
| 1.01 | 2021-JAN-05 | OK | Adapted to hardware revision 1.2. |
| 1.02 | 2021-JAN-08 | SK | Final product picture. |

Table 10: Document Revision

<!-- image -->