<!-- lastmod 2025-09-05 -->
## TMCM-1240 Hardware Manual

Hardware Version V1.20 | 19-101359 C , Rev 2: 4, 2024

The TMCM-1240 is a single axis motor controller/driver board for 2-phase bipolar stepper motors with up-to 2A root mean square (RMS) motor current. It supports 6-point ramps in addition to linear ramps.

<!-- image -->

## Applications

- Manufacturing
- Laboratory Automation
- Semiconductor Handling
- Factory Automation
- Robotics
- Test and Measurement
- Single axis controller/driver for 2-phase bipolar stepper motor

## Features

- Linear and sixPoint™ ramps
- Up to 2A RMS motor current
- +10V...30V DC supply voltage
- RS485, CAN, and USB interface
- Step/direction interface
- Integrated sensOstep encoder and support for external encoder
- Multi-purpose inputs and outputs
- Life Science
- Liquid Handling
- Biotechnology

<!-- image -->

## Simplified Block Diagram

©2024 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at www.analog.com.

<!-- image -->

<!-- image -->

## Contents

| 1 Features | 1 Features | 3 |
| - | - | - |
| 2 Order Codes | 2 Order Codes | 5 |
| 3 Mechanical and Electrical Interfacing 3.1 . . . . . . . . . . | 3 Mechanical and Electrical Interfacing 3.1 . . . . . . . . . . | 6 |
|  | Size of Board . . . . . Board | 6 |
| 3.2 | Mounting Considerations . . . . | 7 |
| 4 Connectors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 4 Connectors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 8 9 |
| 4.1 | Power Supply Input Connector Motor Connector . . . . . . . . | 9 |
| 4.2 | . . . . . |  |
| 4.3 | RS485 + CAN Connector . . . . . . . . . . . . . . | 10 |
| 4.4 4.5 | USB Connector . . . . . . . . . I/O Connector . | 10 11 |
|  | . . . . . . . . . . . . . . |  |
| 5 On-Board LEDs | 5 On-Board LEDs | 12 |
| 6 Reset to Factory Defaults | 6 Reset to Factory Defaults | 12 |
| 7 Inputs/Outputs | 7 Inputs/Outputs | 14 |
| 7.1 Analog Input IN0 . . . . 7.2 | . . . . . . . . | 14 |
|  | . Digital Inputs IN1 and IN2 . . . . . . . | 14 15 |
| 7.3 | . HOME/STOP_L/STOP_R Switch |  |
| 7.4 7.5 | Inputs . External Incremental Encoder Input . . . . . . . . . . . . | 15 |
|  | Step/Direction Inputs | 16 |
| 8 Communication . . . . . . . . . . . . . . . . . . . . . . . | 8 Communication . . . . . . . . . . . . . . . . . . . . . . . | 17 17 |
| 8.1 | RS485 CAN . | 18 |
| 8.2 | . . . . . . . . . . . . . . . . . . . |  |
| 9 Motor | Driver Current | 19 |
| 10 Functional Description | 10 Functional Description | 21 |
| 11 Operational Ratings and Characteristics | 11 Operational Ratings and Characteristics | 22 |
| 12 Abbreviations Used in this Manual | 12 Abbreviations Used in this Manual | 24 |
| 13 Figures Index | 13 Figures Index | 25 |
| 14 Tables Index | 14 Tables Index | 26 |
| 15 Supplemental Directives 15.1 Producer Information | 15 Supplemental Directives 15.1 Producer Information | 27 27 |
|  | . . . . . . . . . . . . . . . |  |
| 15.2 | Copyright | 27 27 |
| 15.3 | . . . . . . . . . . . . Trademark Designations and Symbols Target User . . . . . . . . . . . . . . . . | 27 |
| 15.4 |  |  |
| 15.5 | Disclaimer: Life Support Systems . . . Disclaimer: Intended Use . . | 27 |
| 15.6 15.7 | . . . . . Collateral Documents & | 27 |
|  | . Tools . . . . . | 28 |
| 16 Revision | 16 Revision | 29 29 |
|  | History . . . . . . . . . . . . |  |
| 16.1 16.2 | Hardware Revision Document Revision . . . . . . . . . . . | 29 |

<!-- image -->

## 1 Features

The TMCM-1240 is a single axis motor controller/driver board for 2-phase bipolar stepper motors with up-to 2A RMS (2.8A peak) motor coil current. It supports linear ramps and unique sixPoint™ramps. It offers on-board sensOstep encoder and, in addition, support for connection of an external (incremental A/B) encoder. For driver-only applications, the TMCM-1240 offers optically isolated step/direction inputs. When using the on-board motion controller, the optically isolated inputs are used for connection of endswitches. The standard version of the TMCM-1240 offers one analog input (0V..10V range), two digital inputs, and one open-drain output (100mA load max.) For communication, in addition to USB (micro-USB connector), RS485 and CAN serial interfaces are available. USB is intended mainly for firmware updates and parameter settings - supporting USB-powered operation (just the digital part) for easy data transfer between the PC and TMCM-1240 module. With CANopen firmware, CANopen protocol is supported through the CAN interface.

## Motion Controller

- On the fly alteration of motor parameters (example position, velocity, acceleration)
- Motion profile calculation in real-time
- Linear and unique sixPoint™ramp in hardware
- Encoder interface and reference/stop switch inputs

## Driver

- Supply voltage: +24V DC (+10V... +30V DC)
- Motor current: up to 2A RMS (2.2A RMS max./3.1A peak, programmable in software)
- 256 microsteps per fullstep
- stealthChop™for quiet operation and smooth motion
- spreadCycle™highly dynamic current control chopper
- programmable step/direction interface for driver-only applications with microstep interpolation

## Encoder

- Support for external A/B incremental encoder in addition/as an alternative for the integrated encoder.
- Integrated sensOstep absolut position magnetic encoder (resolution: 1024 increments per rotation) for step-loss detection under all operating conditions and positioning supervision (accuracy: +/- 5 encoder steps).
- Programmable encoder scaling and support for motor stop on encoder deviation.

## Interfaces

- CAN interface (up-to 1Mb/s)
- RS485 interface (up-to 1Mb/s)
- USB 2.0 full speed (12Mb/s) device interface (micro-USB connector)
- Left and right STOP switch inputs (optically isolated, shared with step/direction inputs)
- Step/direction input (optically isolated)
- Two general purpose digital inputs

<!-- image -->

- Encoder input for incremental A/B encoder signals (shared with general purpose digital inputs)
- HOME switch input (shared with analog input)
- One analog input (0V..10V nom. input range)

## Mechanical Data

- Two mounting holes for M3 screws
- Board size: 37mm x 37mm, height 11mm max. without mating connectors

## Software

- CANopenfirmware with CANopen standard protocol stack for the CAN interface. Refer to the TMCM1240 CANopen firmware manual for more details.
- TMCL™remote(direct mode) and standalone operation (memory for up to 1024 TMCL™ commands), fully supported by TMCL-IDE (PC-based integrated development environment). Refer to the TMCM1240 TMCL firmware manual for more details.

<!-- image -->

## 2 Order Codes

On request, a version with three analog inputs (0V..10V) is available instead of one analog and two digital inputs on the I/O connector of the TMCM-1240. As this is an assembly version with different components concerning these inputs, only all mechanical data and all other electrical data are the same.

The standard version of the TMCM-1240 is preprogrammed with either TRINAMIC TMCL™ firmware or CANopen firmware.

Table 1: TMCM-1240 Order Code

| Order Code | Description | Size (LxWxH) |
| - | - | - |
| TMCM-1240-TMCL | 1-axis bipolar stepper motor controller/driver, up- to 2A RMS motor current, 24V nom. supply, in- tegrated sensOstep encoder, S/D input, ext. en- coder input, one analog input, four digital inputs, one OD output, CAN, RS485, and USB interfaces | 37mm x 37mm x 11mm |
| TMCM-1240-CANopen | 1-axis bipolar stepper motor controller/driver, up- to 2A RMS motor current, 24V nom. supply, in- tegrated sensOstep encoder, S/D input, ext. en- coder input, one analog input, four digital inputs, one OD output, CAN, RS485, and USB interfaces | 37mm x 37mm x 11mm |
| TMCM-1240-3A-TMCL | 1-axis bipolar stepper motor controller/driver, up- to 2A RMS motor current, 24V nom. supply, inte- grated sensOstep encoder, S/D input, three ana- log inputs, two digital inputs, one ODoutput, CAN, RS485, and USB interfaces | 37mm x 37mm x 11mm |

A cable loom set is available for this module:

Table 2: TMCM-1240 Cable Loom

| Order Code | Description |
| - | - |
| TMCM-1240-CABLE | Cable loom for TMCM-1240: • 1x cable loom for power supply connector (cable length 200mm, 4- pin JST PH connector at one end, open wires at the other end) • 1x cable loom for RS485 + CANconnector (cable length200mm, 5-pin JST PH connector at one end, open wires at the other end) • 1x cable loom for motor connector (cable length 200mm, 4-pin JST PH connector at one end, open wires at the other end) • 1x cable loom for I/O connector (cable length 200mm, 8-pin JST PH connector at one end, open wires at the other end) • 1x micro-USB cable |

The TMCM-1240 is also available as a motor mounted version together with NEMA17/42mm flange size stepper motor. Refer to the PD42-x-1240 PANdrive hardware manual for further details.

<!-- image -->

## 3 Mechanical and Electrical Interfacing

## 3.1 Size of Board

The board with the controller/driver electronics has an overall size of 37mm x 37mm x 11mm without mating connectors. Maximum component height (height above PCB level) without mating connectors is around 7mm above PCB level and 2.5 mm below PCB level. There are two mounting holes (3.2mm diameter) for M3 screws for mounting to a NEMA17 stepper motor. Hardware version V1.20 has a different motor connector position.

<!-- image -->

Figure 1: Board dimensions for hardware version up to V1.1, position of mounting holes, and position (pin 1) of connectors (all values in mm). Not to scale.

<!-- image -->

Figure 2: Board dimensions for hardware version V1.2, position of mounting holes, and position (pin 1) of connectors (all values in mm). The horizontal position of the motor connector is different. Not to scale.

<!-- image -->

## 3.2 Board Mounting Considerations

The TMCM-1240 offers two metal plated mounting holes. Both mounting holes are connected to system and signal ground (same as power supply ground). To minimize distortion of signals and radiation of HF signals (improves electromagnetic compatibility (EMC)), especially in sensitive/noisy environments, it is important to ensure a solid ground connection within the system. To support this, it is recommended to connect both mounting holes of the board in addition to the supply ground connection to the system powersupplyground. Nevertheless, this might not always be an option, example, in case the metal system chassis/TMCM-1240 mounting plate is already connected to earth and a direct connection between supply ground (secondary side) and mains supply earth (primary side) is not desired/not an option. In this case, plastic (example, made of nylon) spacers/distance bolts and screws should be used.

<!-- image -->

## 4 Connectors

The TMCM-1240 offers five connectors. There is one motor and one power supply connector - both with four pins - and two interface connectors - one with five pins for RS485 and CAN, and a dedicated micro-USB connector. All other inputs and outputs are concentrated on one 8-pin connector.

NOTICE

Start with power supply OFF and do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes whenthemotoris(dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off/disconnect power supply or at least disable driver stage before connecting/disconnecting the motor.

USB RS485 + CAN

<!-- image -->

Power

Figure 3: TMCM-1240 connectors

| Connector Types and Mating Connectors | Connector Types and Mating Connectors | Connector Types and Mating Connectors |
| - | - | - |
| Connector | Connector Type On-Board | Mating Connector Type |
| Power | JST B4B-PH-K-S (JST PH series, 4 pins, 2mmpitch) | Connector housing: JST PHR-4 Contacts: JST SPH-002T-P0.5S Wire: 0.22mm2, AWG 24 |
| Motor | JST B4B-PH-K-S (JST PH series, 4 pins, 2mmpitch) | Connector housing: JST PHR-4 Contacts: JST SPH-002T-P0.5S Wire: 0.22mm2, AWG 24 |
| RS485+CAN | JST B5B-PH-K-S (JST PH series, 5 pins, 2mmpitch) | Connector housing: JST PHR-5 Contacts: JST SPH-002T-P0.5S Wire: 0.22mm2, AWG 24 |
| USB | USB-micro B female connector | USB-micro B male connector |
| I/O | JST B8B-PH-K-S (JST PH series, 8 pins, 2mmpitch) | Connector housing: JST PHR-8 Contacts: JST SPH-002T-P0.5S Wire: 0.22mm2, AWG 24 |

Table 3: Connector Types and Mating Connectors of the TMCM-1240

<!-- image -->

## 4.1 Power Supply Input Connector

The power supply input connector offers a driver enable input. This input has to be connected to any voltage above 5.5V up-to max. supply voltage of 30V to enable the driver stage. Leaving this pin unconnected or connected to ground (voltage below 2.4V) disables the driver stage regardless of any settings in the software. This input can be connected to the main power supply input permanently in case an enable input in hardware is not required.

The TMCM-1240 offers one 4-pin JST PH series power supply input connector. In addition to main power supply input and related ground connection, this connector offers a separate logic supply input with the option to keep the on-board logic alive while the driver stage is switched off. It is not necessary to connect the logic supply input in case separate supplies are not required as the main power supply input will always supplies power to the driver stage and the logic part.

Table 4: Power Supply Connector Pin Assignment

| Power Supply Connector Pin Assigment | Power Supply Connector Pin Assigment | Power Supply Connector Pin Assigment | Power Supply Connector Pin Assigment |
| - | - | - | - |
| Pin | Label | Direction | Description |
| 1 | GND | Power (GND) | Common system supply and signal ground |
| 2 | V MAIN | Power (input) | Main power supply input for the driver and on-board logic 10V...30V |
| 3 | Enable | Digital input | Driver enable input. A voltage above 5.5V is required here to enable the on-board stepper motor driver. This input can be connected to mainthepowersupplyinput to enable the driver stage (+24V tolerant input). |
| 4 | V LOGIC | Power (input) | Optional separate power supply input for the on-board logic 10V...30V |

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off/disconnect power supply or at least disable driver stage before connecting/disconnecting the motor.

## NOTICE

| NOTICE | Take care of polarity. Wrong polarity can destroy the board! |
| - | - |
| NOTICE | Connect Enable pin to voltage >5.5V to enable motor movements! |

## 4.2 Motor Connector

A second 4-pin JST PH series connector is available for the connection of a 2-phase bipolar stepper motor.

| Motor Connector Pin Assignment | Motor Connector Pin Assignment | Motor Connector Pin Assignment | Motor Connector Pin Assignment |
| - | - | - | - |
| Pin | Label | Direction | Description |
| 1 | B1 | Out | Pin 1 of motor coil B |
| 2 | B2 | Out | Pin 2 of motor coil B |

<!-- image -->

Table 5: Motor Connector Pin Assignment

| Pin | Label | Direction | Description |
| - | - | - | - |
| 3 | A1 | Out | Pin 1 of motor coil A |
| 4 | A2 | Out | Pin 2 of motor coil A |

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off/disconnect power supply or at least disable driver stage before connecting/disconnecting the motor.

Do not mix power supply and motor connectors!

## NOTICE

NOTICE

## 4.3 RS485 + CAN Connector

For serial communication, the TMCM-1240 offers RS485, CAN, and USB interfaces. While the USB interface is available for configuration and service of the board, mainly (example parameter settings, firmware updates) a 5-pin JST PH series connector offers 2-wire RS485 and CAN interfaces for in-system communication.

## NOTICE

Due to hardware resource sharing USB, and CAN communication interfaces are not available at the same time. As soon as the USB is physically attached to a host or hub, the CAN interface is switched off.

Table 6: RS485 + CAN Connector Pin Assignment

| RS485 + CAN Connector Pin Assignment | RS485 + CAN Connector Pin Assignment | RS485 + CAN Connector Pin Assignment | RS485 + CAN Connector Pin Assignment |
| - | - | - | - |
| Pin | Label | Direction | Description |
| 1 | GND | Power (GND) | Common system supply and signal ground |
| 2 | RS485+ | Bidirectional | RS485 interface, diff. signal (non-inverting) |
| 3 | RS485- | Bidirectional | RS485 interface, diff. signal (inverting) |
| 4 | CAN_H | Bidirectional | CAN interface, diff. signal (non-inverting) |
| 5 | CAN_L | Bidirectional | CAN interface, diff. signal (inverting) |

For serial communication, the TMCM-1240 offers RS485, CAN, and USB interfaces. The USB interface through on-board micro-USB connector (type B) is available for configuration and service of the board, mainly (example parameter settings, firmware updates). The USB device interface supports full speed (12Mb/s) communication and supports bus powered and self-powered operation. During bus-powered operation, the low voltage logic part of the board is only powered. This includes the microcontroller and the non-volatile memory, and therefore allows parameter settings and firmware updates of the board

<!-- image -->

## 4.4 USB Connector

using a standard USB cable only. Of course, for any motor movement, main supply through the supply input connector is required.

## NOTICE

Due to hardware resource sharing, USB and CAN communication interfaces are not available at the same time. As soon as USB is physically attached to a host or hub, the CAN interface is switched off.

Table 7: USB Connector Pin Assignment

| USB Connector Pin Assignment | USB Connector Pin Assignment | USB Connector Pin Assignment | USB Connector Pin Assignment |
| - | - | - | - |
| Pin | Label | Direction | Description |
| 1 | VBUS | Power (+5V) | USB +5V nom. power supply input |
| 2 | D- | Bidirectional | USB interface, diff. signal (inverting) |
| 3 | D+ | Bidirectional | USB interface, diff. signal (inverting) |
| 4 | ID | Input | Connected to GND (through 100k resistor) |
| 5 | GND | Power (GND) | Common system supply and signal ground |

The TMCM-1240 offers several inputs (two of them optically isolated) and one digital (open-drain) output. The inputs include support for stop switches (left and right), home switch, step/direction, incremental A/B channel encoder, and analog (0V...+10V) input. All this functionality is available through one 8-pin JST PH series I/O connector.

## 4.5 I/O Connector

| I/O Connector Pin Assignment | I/O Connector Pin Assignment | I/O Connector Pin Assignment | I/O Connector Pin Assignment |
| - | - | - | - |
| Pin | Label | Direction | Description |
| 1 | GND | Power (GND) | Common system supply and signal ground |
| 2 | IN0/HOME | Input | Analog input (0V...+10V) HOME switch input +24V tolerant, programmable (separate) pull-up to +5V |
| 3 | IN1/ENC_A | Input | General purpose digital input Incremental encoder input channel A +24V tolerant, programmable pull-up (for IN1/IN2 together) to +5V |
| 4 | IN2/ENC_B | Input | General purpose digital input Incremental encoder input channel B +24V tolerant, programmable pull-up (for IN1/IN2 together) to +5V |
| 5 | STOP_L/STEP | Input | STOP left switch input STEP pulse input input optically isolated, +24V compatible |
| 6 | STOP_R/DIR | Input | STOP right switch input DIR input input optically isolated, +24V compatible |

<!-- image -->

Table 8: I/O Connector Pin Assignment

| Pin | Label | Direction | Description |
| - | - | - | - |
| 7 | ISO_COM | Power | Common positive (+24V_ISO) or negative (GND_ISO) isolated supply input for optically isolated inputs |
| 8 | OUT0 | Output (OD) | Open-drain output. Output is pulled low when activated. Voltages up to logic supply input level (or main supply input in case separate logic supply is not used) are supported here. Max. continuous pull-down current: 100mA |

All pins marked light green offer functional isolation towards main supply input. In case this is not required, ISO\_COMcanbeconnectedtothemaingroundorsupplyinput. Theopto-couplersusedareACtypes. This way, either high-side switches or low-side switches for both inputs are supported.

## 5 On-Board LEDs

The board offers two light-emitting diodes (LEDs) to indicate board status. The function of both LEDs is dependent on the firmware version. With standard TMCL firmware, the green LED should be flashing slowly during operation and the red LED should be off. When there is no valid firmware programmed into the board or during firmware update, the red and green LEDs are permanently switched on. During reset to factory default values, the green LED flashes fast. With CANopen firmware, both LEDs are switched on/off/flashing according to standard definition.

Figure 4: TMCM-1240 LEDs

<!-- image -->

## 6 Reset to Factory Defaults

For this procedure, two pads on the bottom side of the module have to be shorted (electrically connected with each other) during power-on. Perform the following steps:

It is possible to reset all settings in the TMCM-1240 firmware to factory defaults without establishing a working communication connection. This is helpful if communication parameters of the preferred interface are set to unknown values or are lost.

1. Switch power supply OFF (and disconnect USB cable, if applicable).
2. Short CLK and DIO pads of the programming pads at the bottom of the PCB (see figure 5).

<!-- image -->

3. Switch power supply ON again (or connect USB again, if applicable).
5. Switch power supply OFF again (and disconnect USB cable, if applicable).
4. Wait until the on-board red and green LEDs start flashing fast (this might take a while).
6. Remove short between pads.
7. After switching power supply ON again (and/or connecting USB cable), all permanent settings are restored to factory defaults.

<!-- image -->

Figure 5: Reset to factory default settings.

<!-- image -->

## 7 Inputs/Outputs

The I/O connector (8-pin JST PH series) offers one analog input, two non-isolated digital inputs with integrated pull-ups (programmable), and two optically isolated inputs. All inputs can be used for different purposes (explained in more detail in the following subsections).

## 7.1 Analog Input IN0

The TMCM-1240 offers one analog input. The analog input voltage range is approx. 0V..+10V. For voltages above +10V, saturation takes place but, up-to 30V, higher voltages are tolerated without destroying the input. For analog to digital conversion, the integrated ADC of the on-board microcontroller is used. Resolution of this converter is 12-bit (0..4095).

Figure 6: Analog input IN0

<!-- image -->

The analog input can be used as digital input also. There is an integrated pull-up to +5V, which can be switched on of off in the software. When using this input as analog input, the pull-up should be usually switched off.

## 7.2 Digital Inputs IN1 and IN2

The TMCM-1240 offers two digital inputs, IN1 and IN2, which accept signals between 0V and 30V with voltages above approx. 2.9V recognized as logical '1' and below 1V as logical '0'. Both inputs offer integrated pull-ups to +5V, which can be switched on or off in the software (always together). When using the inputs with low-side switches (connected to GND), pull-ups usually should be switched on (default). In case highside switches are used, the pull-ups must be switched off. For push-pull signals, the pull-ups can be either switched on or off.

<!-- image -->

Figure 7: Digital inputs IN1 and IN2

<!-- image -->

## 7.3 HOME/STOP\_L/STOP\_R Switch Inputs

The TMCM-1240 offers two optically isolated inputs, which can be used as left (STOP\_L) and right (STOP\_R) stop switch inputs. When enabled in the software, the STOP\_L switch input stops motor movement in negative direction (step counter decreasing) while activated. Likewise, the STOP\_R switch input stops motor movement in positive direction (step counter increasing) while activated.

Figure 8: Stop switch inputs

<!-- image -->

A separated/isolated supply can be used for the switches - as indicated in the drawing (+24V\_ISO and related GND\_ISO) - but, same supply can also be used for the TMCM-1240.

## 7.4 External Incremental Encoder Input

The TMCM-1240 offers an integrated hall-sensor based magnet encoder. In addition, an external incremental A/B encoder can be connected to the two digital inputs IN1 and IN2. Encoder with push-pull signals (example, +5V TTL) and open-drain output signals are supported (single-ended). For open-drain outputs, the internal pull-ups should be activated in the software (default mode).

<!-- image -->

Figure 9: External encoder input

<!-- image -->

The TMCM-1240 can be used as the driver with an external motion controller. In this case, the step/direction output signals of the external motion controller can be connected to the optically isolated step/direction inputs of the TMCM-1240. Note that these signals should be 24V signals. For lower voltage signals, a simple small signal transistor can be inserted as the level converter.

## 7.5 Step/Direction Inputs

Figure 10: Step/Direction input

<!-- image -->

Due to limitations of the opto-isolators, the maximum step frequency of these inputs is limited to around 20kHz. For higher motor speed, the step interpolator of the driver stage should be activated or the microstep resolution reduced (default 256 microsteps per fullstep).

<!-- image -->

## 8 Communication

## 8.1 RS485

## 1. BUS STRUCTURE:

For remote control and communication with a host system, the TMCM-1240 provides a two wire RS485 bus interface. For proper operation, consider the following items when setting up an RS485 network:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

Figure 11: RS485 bus structure with termination resistors

<!-- image -->

## 2. BUS TERMINATION:

## 3. NUMBER OF NODES:

For longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1240 does not integrate any termination resistor. Therefore, 120 Ω termination resistors at both ends of the bus must be added externally.

The RS485 electrical interface standard (EIA-485) allows up to 32 nodes to be connected to a single bus. The bus transceiver used on the TMCM-1240 units (SN65HVD1781D) offers a significantly reduced bus load compared to the standard and allows a maximum of 255 units to be connected to a single RS485 bus using standard TMCL firmware. Note: Usually, reliable communication cannot be expected at the same time with the maximum number of nodes connected to one bus and maximum supported communication speed. Instead, a compromise must be found between bus cable length, communication speed, and number of nodes.

The maximum RS485 communication speed supported by the TMCM-1240 hardware is 1Mb/s. Factory default is 9600 bit/s. Refer to the separate TMCM-1240 TMCL firmware manual for information regarding other possible communication speeds below the upper hardware limit.

## 4. COMMUNICATION SPEED:

## 5. NO FLOATING BUS LINES:

There are actually two options that can be recommended: Add resistor (bias) network on one side of the bus only (120R termination resistor still at both ends):

Avoid floating bus lines while neither the host/controller nor one of the peripherals along the bus line is transmitting data (all bus nodes switched to receive mode). Floating bus lines may lead to communication errors. To ensure valid signals on the bus, it is recommended to use a resistor network connecting both bus lines to well-defined logic levels.

<!-- image -->

Figure 12: RS485 bus lines with resistor (bias) network on one side only

<!-- image -->

Or, add resistor network at both ends of the bus (like Profibus™ termination):

Figure 13: RS485 bus lines with Profibus™recommended line termination

<!-- image -->

## 8.2 CAN

## 1. BUS STRUCTURE:

For remote control and communication with a host system, the TMCM-1240 provides a CAN bus interface. Note that the CAN interface is not available in case USB is connected. For proper operation, consider the following items when setting up a CAN network:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

<!-- image -->

Figure 14: CAN bus structure with termination resistors

<!-- image -->

## 2. BUS TERMINATION:

## 3. BUS TERMINATION:

For longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1240 does not integrate any termination resistor. Therefore, 120 Ω termination resistors at both ends of the bus must be added externally.

The bus transceiver used on the TMCM-1240 units (TJA1051T) supports at least 110 nodes under optimum conditions. Practically achievable number of nodes per CAN bus highly depend on bus length (longer bus -&gt; less nodes) and communication speed (higher speed -&gt; less nodes).

## 9 Motor Driver Current

The on-board stepper motor driver operates current controlled. The driver current can be programmed in the software with 32 effective scaling steps in the hardware. The explanation of the different columns in the table are as following:

These are the values for TMCL axis parameter 6 (motor run current) and 7 (motor standby current). They are used to set the run/standby current using the following TMCL commands:

Motor current set- ting in software (TMCL)

❙❆/a80 ✻✱ ✵✱ ❁✈❛❧✉❡❃ ✴✴ /a115❡/a116 /a114✉♥ ❝✉/a114/a114❡♥/a116

❙❆/a80 ✼✱ ✵✱ ❁✈❛❧✉❡❃ ✴✴ /a115❡/a116 /a115/a116❛♥❞❜② ❝✉/a114/a114❡♥/a116

(read-out value with GAP instead of SAP. Refer to the separate TMCM-1240 firmware manual for further information).

Motorcurrent IRMS [A]

Resulting motor current based on motor current setting.

| Motor Current Setting | Motor Current Setting | Motor Current Setting | Motor Current Setting |
| - | - | - | - |
| Motor Current Set- ting in Software (TMCL) | CurrentScalingStep (CS) | Motor Current I COIL [A] Peak | Motor Current I COIL [A] RMS |
| 0...7 | 0 | 0.102 | 0.072 |
| 8...15 | 1 | 0.203 | 0.144 |

<!-- image -->

Table 10: Available M otor C urrent S ettings

| Motor Current Set- ting in Software (TMCL) | CurrentScalingStep (CS) | Motor Current I COIL [A] Peak | Motor Current I COIL [A] RMS |
| - | - | - | - |
| 16...23 | 2 | 0.305 | 0.215 |
| 24...31 | 3 | 0.406 | 0.287 |
| 32...39 | 4 | 0.508 | 0.359 |
| 40...47 | 5 | 0.609 | 0.431 |
| 48...55 | 6 | 0.711 | 0.503 |
| 56...63 | 7 | 0.813 | 0.575 |
| 64...71 | 8 | 0.914 | 0.646 |
| 72...79 | 9 | 1.016 | 0.718 |
| 80...87 | 10 | 1.117 | 0.790 |
| 88...95 | 11 | 1.219 | 0.862 |
| 96...103 | 12 | 1.320 | 0.934 |
| 104...111 | 13 | 1.422 | 1.005 |
| 112...119 | 14 | 1.523 | 1.077 |
| 120...127 | 15 | 1.625 | 1.149 |
| 128...135 | 16 | 1.727 | 1.221 |
| 136...143 | 17 | 1.828 | 1.293 |
| 144...151 | 18 | 1.930 | 1.364 |
| 152...159 | 19 | 2.031 | 2.133 |
| 160...167 | 20 | 2.133 | 1.508 |
| 168...175 | 21 | 2.234 | 1.580 |
| 176...183 | 22 | 2.336 | 1.652 |
| 184...191 | 23 | 2.438 | 1.724 |
| 192...199 | 24 | 2.539 | 1.795 |
| 200...207 | 25 | 2.641 | 1.867 |
| 208...215 | 26 | 2.742 | 1.939 |
| 216...223 | 27 | 2.844 | 2.011 |
| 224...231 | 28 | 2.945 | 2.083 |
| 232...239 | 29 | 3.047 | 2.154 |
| 240...247 | 30 | 3.148 | 2.226 |
| 248...255 | 31 | 3.250 | 2.298 |

In addition to the settings in the table, the motor current can be switched off completely (free-wheeling) using axis parameter 204 (refer to the TMCM-1240 firmware manual).

<!-- image -->

## 10 Functional Description

The TMCM-1240 comes with the PC-based software development environment TMCL-IDE for the Trinamic Motion Control Language (TMCL™). Using predefined TMCL™ high level commands like move to position , a rapid and fast development of motion control applications is guaranteed. Whereas the bootloader is installed during production and testing at TRINAMIC and remains usually untouched throughout the whole lifetime, the firmware can be updated through any serial interface.

The TMCM-1240 is a highly integrated single axis controller/driver module for stepper motors with up-to 2A RMS/2.8A peak motor coil current. The TMCM-1240 can be controlled through RS485, CAN, or USB serial interfaces.

Communication traffic is kept low since all time critical operations, example, ramp calculation, are perfomrmed on-board. Full remote control of the device with feedback is possible. The firmware of the module can be updated through any of the serial interfaces.

## The TMCM-1240 module contains the following main components:

- Microcontroller (ARM Cortex-M3™), responsible for overall control and communication.
- Advanced stepper motor driver with stallGuard2™ and coolStep™ with MOSFET driver stage (8x power N-MOSFETs for bipolar stepper motor).
- Highly integrated advanced stepper motor controller supporting linear and unique 6-points ramps in hardware.
- RS485, CAN, and USB transceivers.
- On-board voltage regulators (+5V and +3V3) required for supply of all on-board digital circuits.

<!-- image -->

Figure 15: TMCM-1240 block diagram

<!-- image -->

## 11 Operational Ratings and Characteristics

## NOTICE

Never exceed the absolute maximum ratings! Keep the power supply voltage below the upper limit of +30V! Otherwise, the board electronics will seriously be damaged! When the selected operating voltage is near the upper limit, a regulated power supply is highly recommended.

| General Operational Ratings | General Operational Ratings | General Operational Ratings | General Operational Ratings | General Operational Ratings | General Operational Ratings |
| - | - | - | - | - | - |
| Symbol | Parameter | Min | Typ | Max | Unit |
| V Power | Power supply voltage | 10 | 12...24 | 30 | V |
| I Power | Power supply current |  | <<I COIL_RMS | 1.4 x I COIL_RMS | A |
| V USB | Power supply through USB connector |  | 5 |  | V |
| I USB | Current withdrawn from USB supply when USB bus is powered (no other supply connected) |  | 42 |  | mA |
| I COIL_PEAK | Motor coil current for sine wave peak (chopper regulated, adjustable through software) | 0 | 0...2.8 | 3.1 | A |
| I COIL_RMS | Continuous motor current ( RMS) | 0 | 0...2 | 2.2 1 | A |
| T ENV | Environmental temperature at rated current (no forced cooling required) | -30 |  | 60 | °C |

Table 11: General O perational R atings of the M odule

| Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os |
| - | - | - | - | - | - |
| Symbol | Parameter | Min | Typ | Max | Unit |
| V OUT0 | Voltage at open-drain output OUT0 (switched off) | 0 |  | +V Power | V |
| I OUT0 | Output sink current of open-drain output OUT0 (switched on) |  |  | 100 | mA |
| V IN0/1/2 | Input voltage for IN0...IN2 | 0 | 0...+24 | +30 | V |
| V IN0 | Measurement range for analog input IN0 | 0 |  | +10 2 | V |
| V IN1/2_L | Low level voltage for IN1 and IN2 (digital inputs) |  |  | 1 | V |
| V IN1/2_H | High level voltage for IN1 and IN2 (digital inputs) | 2.9 |  |  | V |
| V STOP_L/R_ON | Switch-on opto-isolated inputs (voltage between input and ISO_COM) |  | 20 to 24 | 30 | V |
| V STOP_L/R_OFF | Switch-off opto-isolated inputs (voltage between input and ISO_COM) | 0 | 0 to 16 |  | V |

<!-- image -->

| Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os | Operational Ratings of the I/Os |
| - | - | - | - | - | - |
| Symbol | Parameter | Min | Typ | Max | Unit |
| f STEP/DIR | Max. frequency for step/direction opto-isolated inputs |  | 20 |  | kHz |

Table 12: Operational R atings of I/Os

| Operational Ratings of the RS485 Interface | Operational Ratings of the RS485 Interface | Operational Ratings of the RS485 Interface | Operational Ratings of the RS485 Interface | Operational Ratings of the RS485 Interface | Operational Ratings of the RS485 Interface |
| - | - | - | - | - | - |
| Symbol | Parameter | Min | Typ | Max | Unit |
| N RS485 | Number of nodes connected to single RS485 network |  |  | 256 |  |
| f RS485 | Max. speed for RS485 network |  |  | 1Mbit/s |  |

Table 13: Operational R atings of the RS485 I nterface

| Operational Ratings of the CAN Interface | Operational Ratings of the CAN Interface | Operational Ratings of the CAN Interface | Operational Ratings of the CAN Interface | Operational Ratings of the CAN Interface | Operational Ratings of the CAN Interface |
| - | - | - | - | - | - |
| Symbol | Parameter | Min | Typ | Max | Unit |
| N CAN | Number of nodes connected to single CAN network |  |  | >110 |  |
| f CAN | Max. speed for CAN network |  |  | 1Mbit/s |  |

Table 14: Operational R atings of the CAN I nterface

<!-- image -->

## 12 Abbreviations Used in this Manual

| Abbreviation | Description |
| - | - |
| IDE | Integrated Development Environment |
| LED | Light Emitting Diode |
| RMS | Root Mean Square |
| TMCL | TRINAMIC Motion Control Language |

Table 15: Abbreviations used in this manual

<!-- image -->

## 13 Figures Index

|  | sion up to V1.1, position of mounting |  |  | . . . |  |
| - | - | - | - | - | - |
|  |  |  | 8 | Stop switch inputs . . . . . . . . | 15 |
|  | holes, and position (pin 1) of connec- tors (all values in mm). Not to scale. . |  | 9 | External encoder input . . . . . . . . . . | 16 |
|  |  | 6 | 10 | Step/Direction input | 16 |
| 2 | Board dimensions for hardware ver- sion V1.2, position of mounting holes, and position (pin 1) of connectors (all |  | 11 | . . . . . . . . . RS485 bus structure with termination resistors . . . . . . . . . . . . . . . . . (bias) | 17 |
|  | values in mm). The horizontal posi- tion of the motor connector is differ- ent. Not to scale. . . . . . . . . . . . . | 6 | 12 | RS485 bus lines with resistor network on one side only . . . . . . . RS485buslineswithProfibus™recommended | 18 |
| 3 4 | TMCM-1240 connectors . . . . . . . . . . . . | 8 | 13 | line termination | 18 |
|  | TMCM-1240 LEDs . . . | 12 | 14 | . . . . . . . . . . . . . CAN bus structure with termination resistors . . . . . . . . . . . . . . . . . . . . . . . |  |
| 5 6 | . . . . . Reset to factory default settings. . . . . . . . . . . . . | 13 14 |  | TMCM-1240 block diagram | 19 |
|  | Analog input IN0 . . . |  | 15 |  | 21 |

Digital inputs IN1 and IN2

.

.

.

.

.

.

.

15

<!-- image -->

1

Board dimensions for hardware ver-

7

23

| 14 | Tables Index |  |  |  |
| - | - | - | - | - |
| 1 2 | TMCM-1240 Order Code . . . . . . . . TMCM-1240 Cable Loom | 5 10 | Available M otor C urrent S ettings . . General | 20 |
|  |  | 5 | . O perational R atings of the odule . . . . . . . . . . . . . . . . . . |  |
| 3 | . . . . . . . . Connector Types and Mating Connec- tors of the TMCM-1240 . . . . . . . . . | 8 11 12 | M | 22 |
| 4 |  |  | Operational R atings of I/Os . . | 23 |
|  | Power Supply Connector Pin Assign- ment . . . . . . . . . . . . . . . . . . . . . | 9 13 | . . . . Operational R atingsoftheRS485 I nter- face . . . . . . . . . . . . . . . . . . . . | 23 |
| 5 |  |  |  |  |
|  | Motor Connector Pin Assignment RS485 + CANConnector Pin | 10 10 14 15 | Operational R atingsoftheCAN I nterface Abbreviations sed in this anual . . |  |
| 6 | Assignment USB Connector Pin Assignment . . . . | 11 | U M Hardware Revision . . . . . . . . . . . | 24 |
| 7 | . | 16 17 |  | 29 |
| 8 | I/O Connector Pin Assignment . . . | 12 | Document Revision . . . . . . . . . . . | 29 |

<!-- image -->

## 15 Supplemental Directives

## 15.1 Producer Information

## 15.2 Copyright

Redistribution of sources or derived formats (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete data sheet, user manual, and documentation of this product including associated application notes; and a reference to other available product-related documentation.

ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources.

## 15.3 Trademark Designations and Symbols

This Hardware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by ADI Trinamic or by other manufacturers, whose products are used or referred to in combination with ADI Trinamic's products and ADI Trinamic's product documentation.

## 15.4 Target User

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 15.5 Disclaimer: Life Support Systems

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

## 15.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without ADI Trinamic's/Trinamic Motion Control GmbH &amp; Co. KG specific written consent.

ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG conveys no patent, copyright, mask work right or other trade mark right to this product. ADI Trinamic/Trinamic Motion Control GmbH &amp; Co. KG assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

## 15.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.analog.com.

<!-- image -->

## 16 Revision History

## 16.1 Hardware Revision

Version Date Description

Table 16: Hardware Revision

| V1.0 | 10/2017 | Initial version |
| - | - | - |
| V1.1 | 11/2017 | Minor changes: S/D support added. |
| V1.2 | 12/2018 | Driver stage MOSFETs and magnetic encoder IC replaced. Motor connector position changed. |

## 16.2 Document Revision

Version Date Description

| 0 | 11/2017 | Initial version |
| - | - | - |
| 1 | 12/2023 | Clarified the changed motor connector position in HWV1.20. |
| 2 | 04/2024 | Description c hanges across the document. |

Table 17: Document Revision

<!-- image -->