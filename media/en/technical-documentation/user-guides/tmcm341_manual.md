<!-- lastmod 2025-09-05 -->
## TMCM-341

## 3 - Axis Controller Module for use with SPI drivers

<!-- image -->

## Manual

Version: 1.01 December 9 th , 2008

<!-- image -->

Trinamic Motion Control GmbH &amp; Co. KG Sternstraße 67 D - 20357 Hamburg, Germany http://www.trinamic.com

## Table of Contents

| 1 | Features........................................................................................................................................................................................4 | Features........................................................................................................................................................................................4 | Features........................................................................................................................................................................................4 |
| - | - | - | - |
| 2 | Life support policy....................................................................................................................................................................5 | Life support policy....................................................................................................................................................................5 | Life support policy....................................................................................................................................................................5 |
| 3 Electrical and Mechanical Interfacing..................................................................................................................................6 | 3 Electrical and Mechanical Interfacing..................................................................................................................................6 | 3 Electrical and Mechanical Interfacing..................................................................................................................................6 | 3 Electrical and Mechanical Interfacing..................................................................................................................................6 |
| 3.1 Dimensions ........................................................................................................................................................................6 | 3.1 Dimensions ........................................................................................................................................................................6 | 3.1 Dimensions ........................................................................................................................................................................6 |  |
| 3.2 Connecting the Module ..................................................................................................................................................7 | 3.2 Connecting the Module ..................................................................................................................................................7 | 3.2 Connecting the Module ..................................................................................................................................................7 |  |
| 4 Operational Ratings..................................................................................................................................................................8 | 4 Operational Ratings..................................................................................................................................................................8 | 4 Operational Ratings..................................................................................................................................................................8 |  |
| 5 Functional Description.............................................................................................................................................................8 | 5 Functional Description.............................................................................................................................................................8 | 5 Functional Description.............................................................................................................................................................8 |  |
| 5.1 System Architecture.........................................................................................................................................................9 | 5.1 System Architecture.........................................................................................................................................................9 | 5.1 System Architecture.........................................................................................................................................................9 |  |
| 5.1.1 Microcontroller ............................................................................................................................................................9 | 5.1.1 Microcontroller ............................................................................................................................................................9 | 5.1.1 Microcontroller ............................................................................................................................................................9 |  |
| 5.1.2 TMCL EEPROM ..............................................................................................................................................................9 | 5.1.2 TMCL EEPROM ..............................................................................................................................................................9 | 5.1.2 TMCL EEPROM ..............................................................................................................................................................9 |  |
| 5.1.3 TMC428 Motion Controller .......................................................................................................................................9 | 5.1.3 TMC428 Motion Controller .......................................................................................................................................9 | 5.1.3 TMC428 Motion Controller .......................................................................................................................................9 |  |
| 5.1.4 Interface to the external drivers............................................................................................................................9 | 5.1.4 Interface to the external drivers............................................................................................................................9 | 5.1.4 Interface to the external drivers............................................................................................................................9 |  |
| 5.2 Power Supply ....................................................................................................................................................................9 | 5.2 Power Supply ....................................................................................................................................................................9 | 5.2 Power Supply ....................................................................................................................................................................9 |  |
|  |  | Communication.......................................................................................................................................................9 |  |
|  |  | CAN 2.0b......................................................................................................................................................................10 |  |
| 5.3.2 RS-232 ..........................................................................................................................................................................10 | 5.3.2 RS-232 ..........................................................................................................................................................................10 | 5.3.2 RS-232 ..........................................................................................................................................................................10 |  |
| 5.3.3 RS-485 ..........................................................................................................................................................................11 5.4 Connecting the drivers .................................................................................................................................................11 | 5.3.3 RS-485 ..........................................................................................................................................................................11 5.4 Connecting the drivers .................................................................................................................................................11 | 5.3.3 RS-485 ..........................................................................................................................................................................11 5.4 Connecting the drivers .................................................................................................................................................11 |  |
| 5.5 Power supply requirements with drivers................................................................................................................14 | 5.5 Power supply requirements with drivers................................................................................................................14 | 5.5 Power supply requirements with drivers................................................................................................................14 |  |
| 5.6 Analog current control..................................................................................................................................................16 | 5.6 Analog current control..................................................................................................................................................16 | 5.6 Analog current control..................................................................................................................................................16 |  |
| 5.7 Ramp Profiles ..................................................................................................................................................................17 | 5.7 Ramp Profiles ..................................................................................................................................................................17 | 5.7 Ramp Profiles ..................................................................................................................................................................17 |  |
| 5.8 Reference switches ........................................................................................................................................................18 | 5.8 Reference switches ........................................................................................................................................................18 | 5.8 Reference switches ........................................................................................................................................................18 |  |
| 5.8.1 Left and right limit switches ................................................................................................................................18 | 5.8.1 Left and right limit switches ................................................................................................................................18 | 5.8.1 Left and right limit switches ................................................................................................................................18 |  |
| 5.8.2 Triple Switch Configuration ..................................................................................................................................18 | 5.8.2 Triple Switch Configuration ..................................................................................................................................18 | 5.8.2 Triple Switch Configuration ..................................................................................................................................18 |  |
| 5.8.3 One Limit Switch for circular systems...............................................................................................................19 | 5.8.3 One Limit Switch for circular systems...............................................................................................................19 | 5.8.3 One Limit Switch for circular systems...............................................................................................................19 |  |
| 5.9 Serial Peripheral Interface (SPI) for additional devices......................................................................................19 | 5.9 Serial Peripheral Interface (SPI) for additional devices......................................................................................19 | 5.9 Serial Peripheral Interface (SPI) for additional devices......................................................................................19 |  |
| 5.10 Additional inputs and outputs ...................................................................................................................................20 | 5.10 Additional inputs and outputs ...................................................................................................................................20 | 5.10 Additional inputs and outputs ...................................................................................................................................20 |  |
| 6 Putting the TMCM-341 into Operation...............................................................................................................................21 | 6 Putting the TMCM-341 into Operation...............................................................................................................................21 | 6 Putting the TMCM-341 into Operation...............................................................................................................................21 |  |
| 7 | Migration from the TMCM-301 module to the TMCM-341 module............................................................................22 | Migration from the TMCM-301 module to the TMCM-341 module............................................................................22 | Migration from the TMCM-301 module to the TMCM-341 module............................................................................22 |
| 8 TMCM-341 Operational Description ....................................................................................................................................23 | 8 TMCM-341 Operational Description ....................................................................................................................................23 | 8 TMCM-341 Operational Description ....................................................................................................................................23 |  |
| 8.1 Calculation: Velocity and Acceleration vs. Microstep- and Fullstep-Frequency............................................23 | 8.1 Calculation: Velocity and Acceleration vs. Microstep- and Fullstep-Frequency............................................23 | 8.1 Calculation: Velocity and Acceleration vs. Microstep- and Fullstep-Frequency............................................23 |  |
| 9 TMCL and further Documentation......................................................................................................................................24 | 9 TMCL and further Documentation......................................................................................................................................24 | 9 TMCL and further Documentation......................................................................................................................................24 |  |
| 10 CANopen....................................................................................................................................................................................24 | 10 CANopen....................................................................................................................................................................................24 | 10 CANopen....................................................................................................................................................................................24 |  |
| 11 Revision History.......................................................................................................................................................................25 | 11 Revision History.......................................................................................................................................................................25 | 11 Revision History.......................................................................................................................................................................25 |  |
| 11.1 Documentation Revision ..............................................................................................................................................25 | 11.1 Documentation Revision ..............................................................................................................................................25 | 11.1 Documentation Revision ..............................................................................................................................................25 |  |
| 11.2 Hardware Revision .........................................................................................................................................................25 | 11.2 Hardware Revision .........................................................................................................................................................25 | 11.2 Hardware Revision .........................................................................................................................................................25 |  |
| 11.3 Firmware Revision .........................................................................................................................................................25 | 11.3 Firmware Revision .........................................................................................................................................................25 | 11.3 Firmware Revision .........................................................................................................................................................25 |  |
| 12 References .................................................................................................................................................................................25 | 12 References .................................................................................................................................................................................25 | 12 References .................................................................................................................................................................................25 |  |

## List of Figures

| Figure 3.1: Dimensions.....................................................................................................................................................................6 |  |
| - | - |
| Figure 3.2: Pin order of the connector........................................................................................................................................7 |  |
| Figure 5.1: Main parts of the TMCM-341......................................................................................................................................8 |  |
| Figure 5.2: Connecting CAN | ..........................................................................................................................................................10 |
| Figure 5.3: Connecting RS-232......................................................................................................................................................10 |  |
| Figure 5.4: Connecting the RS-485 interface ............................................................................................................................11 |  |
| Figure 5.5: Application Environment using the SPI-Interface.............................................................................................12 |  |
| Figure 5.6: Application with one SPI-stepper motor driver................................................................................................12 |  |
| Figure 5.7: Application with three SPI-stepper motor drivers | ...........................................................................................13 |
| Figure 5.8: Power supply requirements for TMCM-341 with TMCM-035...........................................................................14 |  |
| Figure 5.9: Power supply requirements for TMCM-Modules in a bus system................................................................15 |  |
| Figure 5.10: Application example for a TMCM-341 with analog current control...........................................................16 |  |
| Figure 5.11: Waves for example with analog current control............................................................................................16 |  |
| Figure 5.12: Velocity profile in ramp mode | .............................................................................................................................17 |
| Figure 5.13: Velocity profile in velocity mode.........................................................................................................................17 |  |
| Figure 5.14: Left and right limit switches.................................................................................................................................18 |  |
| Figure 5.15: Limit switch and reference switch......................................................................................................................18 |  |
| Figure 5.16: One reference switch | ..............................................................................................................................................19 |
| List of Tables |  |
| Table 1.1: Order codes......................................................................................................................................................................4 |  |
| Table 3.1: Pinout 68-Pin Connector...............................................................................................................................................7 |  |
| Table 4.1: Operational Ratings .......................................................................................................................................................8 |  |
| Table 5.1: Pinning of Power supply .............................................................................................................................................9 |  |
| Table 5.2: Pinout for CAN Connection .......................................................................................................................................10 |  |
| Table 5.3: Pinout for RS-232 Connection...................................................................................................................................10 |  |
| Table 5.4: Pinout for RS-485 Connection...................................................................................................................................11 |  |
| Table 5.5: Pinout for the connections using the SPI-Interface ..........................................................................................11 |  |
| Table 5.6: Connecting a TMCM-035 to the TMCM-341............................................................................................................13 |  |
| Table 5.7: Pinout reference switches .........................................................................................................................................18 |  |
| Table 5.8: Pinout Serial Peripheral Interface ...........................................................................................................................19 |  |
| Table 5.9: Additional I/O pins ......................................................................................................................................................20 |  |
| Table 5.10: Miscellaneous Connections .....................................................................................................................................20 |  |
| Table 7.1: TMC428 Velocity parameters .....................................................................................................................................23 |  |
| Table 9.1: Documentation Revisions ..........................................................................................................................................25 |  |
| Table 9.2: Hardware Revisions .....................................................................................................................................................25 |  |
| Table 9.3: Firmware Revisions......................................................................................................................................................25 |  |

## 1 Features

The TMCM-341 is a triple axis stepper  motor controller  module for external power drivers with  SPI interface (e.g. Trinamic TMCM-035). With its very small size it is dedicated to embedded applications, where a compact solution is required. The board can be connected to  a baseboard or customized electronics  with  a  pin  connector.  The  TMCM-341  comes  with  the  PC  based  software  development environment  TMCL-IDE.  Using  predefined  TMCL  (Trinamic  Motion  Control  Language)  high  level commands  like  'move  to  position'  or  'constant  rotation'  rapid  and  fast  development  of  motion control applications is guaranteed. The TMCM-341 can be controlled via the serial UART interface (e.g. using a RS-232 or RS-485 level shifter) or via CAN. A user TMCL program can be stored in the on board EEPROM  for  stand-alone  applications.  Communication  traffic  is  kept  very  low  since  all  time  critical operations, e.g. ramp calculation, are performed on board. The TMCL operations can be stored in the onboard  EEPROM  for  stand-  alone  operation.  The  firmware  of  the  module  can  be  updated  via  the serial interface as well as via the CAN interface.

## Applications

- Controller board for control of up to 3 two-phase bipolar motors using SPI drivers (e.g. TMCM-035 or TMC249)
- Versatile possibilities of applications in stand alone or host controlled mode

## Electrical Data

- 5V DC logic power supply

## Interface

- RS-232, RS-485 (max. 115200bps) or CAN 2.0b (max. 1MBit/s) host interface
- Inputs for reference and stop switches, general purpose analog and digital I/Os

## Highlights

- Up to 64 times microstepping
- Automatic ramp generation in Hardware
- On the fly alteration of motion parameters (e.g. position, velocity, acceleration)
- High dynamics: full step frequencies up to 90kHz, microstep frequency up to 460kHz
- Supports StallGuard TM option for sensorless motor stall detection
- Can be adapted to any SPI driver type

## Software

- Stand-alone operation using TMCL or remote controlled operation
- TMCL program storage: 16 KByte EEPROM (2048 TMCL commands)
- PC-based application development software TMCL-IDE included
- Special CANopen firmware available for CANopen protocol support

## Other

- 68 pin connector carries all signals (2*34 pins, 2mm pitch)
- RoHS compliant
- Size: 80x50mm²

Table 1.1: Order codes

| Order code | Description |
| - | - |
| TMCM-341 (-option) | 3-axis controller module with SPI out |
| Related products | BB-301, TMCM-EVAL, BB-301S |
| Option |  |
| -H | horizontal pin connector (standard) |
| -V | vertical pin connector (on request) |

## 2 Life support policy

TRINAMIC  Motion  Control  GmbH  &amp;  Co.  KG  does  not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Life support systems  are equipment  intended  to support or sustain life, and whose failure to perform, when  properly  used  in  accordance  with  instructions provided,  can  be  reasonably  expected  to  result  in personal injury or death.

## © TRINAMIC Motion Control GmbH &amp; Co. KG 2008

Information given in this data sheet is believed to be accurate  and  reliable.  However  no  responsibility  is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties, which may result from its use.

Specifications are subject to change without notice.

## 3 Electrical and Mechanical Interfacing

## 3.1 Dimensions

Figure 3.1: Dimensions

<!-- image -->

The size of the module (80x50mm) is the same as of many other Trinamic motion control modules. It also uses the same connector.

The 68 pin connector has a 2.0mm pitch.

## 3.2 Connecting the Module

The 68-pin connector provides communication to a host, configuration of the EEPROM and connection of SPI drivers as well as connection of reference switches. Pin 1 of this connector is located in the lower left corner on the top site, while the connector is pointing towards the user.

Table 3.1: Pinout 68-Pin Connector

| Pin | Direction | Description | Pin | Direction | Description |
| - | - | - | - | - | - |
| 1 | In | +5VDC (+/- 5%) I max =50mA | 35 | Out | PWM output motor 2 |
| 2 |  | GND | 36 | - | Reserved |
| 3 | In | +5VDC (+/- 5%) | 37 | - | Reserved |
| 4 |  | GND | 38 | - | Reserved |
| 5 |  | Internally not connected | 39 | - | Reserved |
| 6 |  | GND | 40 | - | Reserved |
| 7 |  | Internally not connected | 41 | - | Reserved |
| 8 |  | GND | 42 | - | Reserved |
| 9 |  | Internally not connected | 43 | - | Reserved |
| 10 |  | GND | 44 | - | Reserved |
| 11 | Out | SPI Select 0 | 45 | In | General Purpose input 0 |
| 12 | Out | SPI Clock | 46 | Out | General Purpose output 0 |
| 13 | Out | SPI Select 1 | 47 | In | General Purpose input 1 |
| 14 | In | SPI MISO | 48 | Out | General Purpose output 1 |
| 15 | Out | SPI Select 2 | 49 | In | General Purpose input 2 |
| 16 | Out | SPI MOSI | 50 | Out | General Purpose output 2 |
| 17 | In | Reset, active low | 51 | In | General Purpose input 3 |
| 18 | Out | Alarm | 52 | Out | General Purpose output 3 |
| 19 | In | Reference Switch Motor 0 right | 53 | In | General Purpose input 4 |
| 20 | Out | nSCS0 | 54 | Out | General Purpose output 5 |
| 21 | In | Reference Switch Motor 0 left | 55 | In | General Purpose input 5 |
| 22 | Out | nSCS1 | 56 | Out | General Purpose output 6 |
| 23 | In | Reference Switch Motor 1 right | 57 | In | General Purpose input 6 |
| 24 | Out | nSCS2 | 58 | Out | General Purpose output 7 |
| 25 | In | Reference Switch Motor 1 left | 59 | In | General Purpose input 7 |
| 26 | Out | SDO_S | 60 | Out | General Purpose |
| 27 | In | Reference Switch Motor 2 right | 61 |  | GND |
| 28 | In | SDI_S | 62 |  | GND |
| 29 | In | Reference Switch Motor 2 left | 63 | - | Reserved |
| 30 | Out | SCK_S | 64 | Out | RS-485 Direction |
| 31 | Out | PWM output motor 0 | 65 | InOut | CAN - |
| 32 | Out | Shutdown | 66 | In | RS-232 RxD |
| 33 | Out | PWM output motor 1 | 67 | InOut | CAN + |
| 34 | - | Reserved | 68 | Out | RS-232 TxD |

Figure 3.2: Pin order of the connector

<!-- image -->

## 4 Operational Ratings

The operational  ratings show the  intended / the  characteristic  range for the  values  and should  be used as design values. In no case shall the maximum values be exceeded.

Table 4.1: Operational Ratings

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V +5V | +5V DC input (max. 300mA) | 4.75 | 5.0 | 5.25 | V |
| f STEP | Maximum fullstep frequency |  |  | 90 | kHz |
| f MICROSTEP | Maximum microstep frequency |  |  | 460 | kHz |
| V INPROT | Input voltage for StopL, StopR, GPI0 (internal protection diodes) | -0.5 | 0 … 5 | V +5V +0.5 | V |
| V ANA | INx analog measurement range |  | 0 ... 5 |  | V |
| V INLO | INx, StopL, StopR low level input |  | 0 | 0.9 | V |
| V INHI | INx, StopL, StopR high level input (integrated 10k pullup to +5V for Stop) | 2 | 5 |  | V |
| I OUTI | OUTx max +/- output current (CMOS output) (sum for all outputs max. 50mA) |  |  | +/-20 | mA |
| T ENV | Environment temperature at rated current (no cooling) | -40 |  | +70 | °C |

## 5 Functional Description

In Figure 5.1 the main parts of the TMCM-341 module are shown. The module mainly consists of a TMC428 motion controller, the TMCL program memory (EEPROM) and the host interfaces (RS-232, RS485 and CAN).

Figure 5.1: Main parts of the TMCM-341

<!-- image -->

## 5.1 System Architecture

The  TMCM-341  integrates  a  microcontroller  with  the  TMCL  (Trinamic  Motion  Control  Language) operating system. The motion control real-time tasks are realized by the TMC428.

## 5.1.1 Microcontroller

On this module, the Atmel AT91SAM7X256 is used to communicate with the host and the EEPROM and to control the TMC428. The CPU has 256KB flash memory and 64KB RAM. The microcontroller runs the TMCL (Trinamic Motion Control Language) operating system which makes it possible to execute TMCL commands that are sent to the module from the host via the RS232, RS-485 and CAN interface. These commands are interpreted by the microcontroller and then converted into SPI-datagrams which are then sent to the TMC428.

The flash ROM of the microcontroller holds the TMCL operating system. The TMCL operating system can be updated via the RS232 interface or via the CAN interface. Use the TMCL IDE to do this.

## 5.1.2 TMCL EEPROM

To store TMCL programs for stand-alone operation and for storing configuration data the TMCM-341 module is equipped with a 16kByte EEPROM attached to the microcontroller. The EEPROM can store TMCL programs consisting of up to 2048 TMCL commands.

## 5.1.3 TMC428 Motion Controller

The  TMC428  is  a  high-performance  stepper  motor  control  IC  and  can  control  up  to  three  2-phasestepper-motors. Motion parameters like speed or acceleration are sent to the TMC428 via SPI by the microcontroller. Calculation of ramps and speed profiles are done internally by hardware based on the target motion parameters.

## 5.1.4 Interface to the external drivers

Drivers  are  not  included  on  the  module.  To  drive  stepper  motors  with  this  module,  stepper  motor drivers have to be added externally. The drivers are attached via an SPI interface.

## 5.2 Power Supply

The power supply for the TMCM-341 is +5VDC for module functionality. Please use all listed pins for the  power  supply  inputs  and  ground  in  parallel.  Refer  to  chapter  6  and  chapter  5.5  for  additional power supply requirements with drivers and in bus systems.

Table 5.1: Pinning of Power supply

| Pin | Function |
| - | - |
| 1, 3 | +5V DC (+/- 5%), I max =50mA power supply (plus current required for outputs) |
| 2, 4, 6, 8, 10 | Ground |

## 5.3 Host Communication

Communication to a host takes place via one or more of the onboard interfaces. The module provides a wide range of different interfaces, like CAN, RS-232 and RS-485. The following chapters explain how the interfaces are connected with the 68-pin connector.

## 5.3.1 CAN 2.0b

Table 5.2: Pinout for CAN Connection

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 65 | InOut | CAN - | -8…+18V | CAN Input / Output |
| 67 | InOut | CAN + | -8…+18V | CAN Input / Output |

Figure 5.2: Connecting CAN

<!-- image -->

## 5.3.2 RS-232

Table 5.3: Pinout for RS-232 Connection

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 66 | In | RxD | TTL | RS-232 Receive Data |
| 68 | Out | TxD | TTL | RS-232 Transmit Data |
| 2, 4, 6, 8, 10 | In | GND | 0V | Connect to ground |

For using  RS-232 a suitable level shifter (like  MAX202) has to be added by the user, as this is not included on the module.

Figure 5.3: Connecting RS-232

<!-- image -->

## 5.3.3 RS-485

Table 5.4: Pinout for RS-485 Connection

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 64 | Out | RS485_DIR | TTL | Driver / Receiver enable for RS-485 Transceiver. 0: Receiver enable 1: Driver enable |
| 66 | In | RxD | TTL | RS-485 Receive Data |
| 68 | Out | TxD | TTL | RS-485 Transmit Data |
| 2, 4, 6, 8, 10 | In | GND | 0V | Connect to ground |

Note:  The  TMCM-341  Module  does  not  contain  any  RS-485  transceivers!  For  using  RS485  a  suitable RS485 transceiver has to be added by the user (e.g. MAX485).

Figure 5.4: Connecting the RS-485 interface

<!-- image -->

Via RS-485 Interface it is possible to build up systems with of 31 (with repeater 254) modules which can be addressed by one host.

## 5.4 Connecting the drivers

Because there are no stepper motor drivers included on the TMCM-341, an add-on-board with drivers has to be developed to drive the stepper motors. An example with one of Trinamic´s driver IC TMC249 and driver module TMCM-035 is added below. Please refer to www.trinamic.com for more information (compare TMCM-342 with step / direction interface).

By  factory  default  the  TMCM-341  module  is  configured  for  use  with  the  motor  drivers  Trinamic TMC236,  TMC246,  TMC239  or  TMC249  (or  TMCM-035  modules).  For  other  drivers  and  for  advanced settings use the 'Configure Module' function of the TMCL IDE to configure the module.

The pins connecting the TMCM-341 with the add-on-board using the SPI-Interface are listed in Table

5.5.

Table 5.5: Pinout for the connections using the SPI-Interface

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 20 | Out | nSCS0 | TTL | Chip Select for Driver 0 |
| 22 | Out | nSCS1 | TTL | Chip Select for Driver 1 |
| 24 | Out | nSCS2 | TTL | Chip Select for Driver 2 |
| 26 | Out | SDO_S | TTL | Data output for SPI (tristate) |
| 28 | In | SDI_S | TTL | Data input for SPI |
| 30 | Out | SCK_S | TTL | Clock input for SPI |

Figure 5.5: Application Environment using the SPI-Interface

<!-- image -->

With different chip selects for each driver the SPI data lines SDI\_S and SDO\_S have to be connected in parallel to the TMCM-341.

Example : Using the TMC249 stepper motor driver with an SPI-interface. Please see Trinamic´s driver module TMCM-035 on www.trinamic.com. The baseboard BB-301 provides an easy way to combine one TMCM-341 with up to three TMCM-035 driver modules.

Figure 5.6: Application with one SPI-stepper motor driver

<!-- image -->

Table  5.6  shows  how  to  connect  a  TMCM-035  to  the  TMCM-341.  The  SPI  pins  of  the  TMCM-035  are directly connected to the onboard driver chip TMC239 or TMC249 (refer to Figure 5.6).

Table 5.6: Connecting a TMCM-035 to the TMCM-341

| TMCM-035 pin number | TMCM-341 pin number | Signal name (TMCM-035) |
| - | - | - |
| 1, 3 | 1, 3 | +5V |
| 2, 4, 6, 8, 10 | 2, 4, 6, 8, 10 | GND |
| 11 | -- | Enable, connect to GND |
| 12 | 30 | CLK |
| 13 | 20 | CSN |
| 14 | 28 | SDO |
| 16 | 26 | SDI |

Using  three  drivers  with  a  64x  microstep  resolution  the  status  bits  for  the  last  module  are  not readable. 3*20 bits are sent back but only 48 bits can be read out. This leads to the fact that with tree TMCM-035 modules in 64x microstep mode, StallGuard is only usable on axis 1 and 2.

The bit named cs\_Comm\_Ind (in TMCL-IDE menu 'Setup - Configure module' and tab 'Drivers(TMCM301/341)') defines either if a single chip select signal nSCS\_S is used in common for all stepper motor driver chips or three chip select signals  nSCS0, nSCS1, nSCS2 are used to select the stepper motor driver  chips  individually.  The  one  common  chip  select  signal  nSCS\_S  is  used  if  the  bit  named cs\_Comm\_Ind = '0'.

Refer  to  [TMCM-035]  and  [TMC236/239/246/249  FAQ]  for  information  how  to  use  64x  microstepping with the TMCM-035.

Example : Using three TMC249 stepper motor drivers in a row with an SPI-interface the TMC drivers have to be controlled with only one chip select for all drivers. If a TMC driver is unselected its SDO line will become tri-stated. This is the same for three TMCM-035 modules, too.

Figure 5.7: Application with three SPI-stepper motor drivers

<!-- image -->

## 5.5 Power supply requirements with drivers

The TMCM-341 is supplied with +5VDC, the drivers need an additional power supply of e.g. +14..50VDC for TMCM-035 for the motor supply. Please connect all listed pins for the power supply inputs and ground in parallel. It is recommended to use capacitors of some 1000µF and a choke close to the drivers.  This  ensures  a  stable  power  supply  and  minimizes  noise  injected  into  the  power  supply cables.  The  choke  especially  becomes  necessary  with  larger  distributed  systems  using  a  common power supply.

Figure 5.8: Power supply requirements for TMCM-341 with TMCM-035

<!-- image -->

Especially with bus controlled systems (e.g. CAN or RS485) it is important to ensure a stable ground potential of all modules. The stepper driver modules draw peak currents of some Ampere from the power  supply.  It  has  to  be  made  sure,  that  this  current  does  not  cause  a  substantial  voltage difference  on  the  interface  lines  between  the  module  and  the  master,  as  disturbed  transmissions could result.

The following hints help avoiding transmission problems in larger systems. Not all hints have to be followed:

Use power supply filter capacitors of some 1000µF on the base board for each module in order to take over current spikes. A choke in the positive power supply line will prevent current spikes from changing the GND potential of the base board, especially when a central power supply is used.

Optionally use an isolated power supply for the TMCM-Modules (no earth connection on the power supply, in case the CAN master is not optically decoupled)

Do not supply modules with the same power supply which are mounted in a distance of more than a few meters.

For modules working with the same power supply (especially the same power supply as the master) use a straight and thick low-resistive GND connection.

Use a local +5V regulator on each base-board.

Figure 5.9: Power supply requirements for TMCM-Modules in a bus system

<!-- image -->

For large systems, an optically decoupled CAN bus for each number of nodes, e.g. for each base board with  a  number  of  TMCM-30X  modules  with  drivers  may  make  sense,  especially  when  a  centralized power supply is to be used. Be aware that different ground potentials of the CAN sender (e.g. a PC) and the power supply may damage the modules. Please make sure that the GND lines of the CAN sender and the module(s) and power supplies are connected by a cable.

## 5.6 Analog current control

The TMCM-341 outputs PWM signals for current control of the motors. By attaching an external R/C filter to each PWM output (see Figure 5.10) an analog output can be achieved. The three PWMs on the pins 31, 33 and 35 represent the motors 0, 1 and 2.

At  Trinamic´s  drivers  TMC236,  TMC246  and  TMC239,  TMC249  and  driver  modules  like  TMCM-035  the analog input is named IN A and IN B and has 0V to 3V levels. Connect the analog signal to both the INA /INB inputs and use the commands SAP 6 and SAP 7 for current scaling. To enable this feature pull pin ANN of the driver to ground.

Please  be  careful  with  values  of  INA/INB  &gt;  2V  since  the  maximum  current  of  the  module  can  be exceeded (150% at 3V).

In 64 microstep mode the current adjustment via the analog inputs is limited. The voltage on INA and INB should not exceed the range from 1.5 to 2.5 V in your application.

Following exemplary R/C filter gives an analog voltage range of about 0 to 2.1V.

TMCM-341

Figure 5.10: Application example for a TMCM-341 with analog current control

<!-- image -->

Figure 5.11: Waves for example with analog current control

<!-- image -->

## 5.7 Ramp Profiles

The speed  profile  is  automatically  worked  out  by  the  TMCM-341  from  the  values  for  the  minimum speed,  maximum  speed  and  acceleration  specified    by  the  user  with  the  TMCL.  Two  modes  of operation for the course of velocity are available for selection.

- In the Ramp-Mode the maximum acceleration (a\_max), maximum (v\_max) and minimum (v\_min) speed and the target position (x\_target) are specified to calculate the actual velocity. By giving the target position, the TMCM-341 calculates the speed profile of each stepper motor from the current position and the specified parameters and immediately converts it into a motion sequence. In Figure 5.12, an example of the motion sequence is shown. Here the  motor accelerates from t 0 onwards with a\_max till it reaches v\_max in t 1 , then it moves itself with v\_max up to t 2 , it then slows down with a\_max till it reaches v\_min in t 3 and then it travels with v\_min till it reaches its target (x\_target) in t 4 .

On the right side of the Figure it can be seen that v\_max cannot be reached if a\_max is too small or the target (x\_target) is too close.

<!-- image -->

## Figure 5.12: Velocity profile in ramp mode

- In Velocity-Mode the acceleration and the maximum speed is specified in the TMCM-341. Then the motor accelerates immediately with the specified value to the maximum speed and continues to run at constant speed till new values are sent to the TMCM-341.
- In  Figure  5.13  the  motion  sequence  for  the  velocity  mode  is  shown  as  an  example.  Here  the motor accelerates with a\_max till it reaches the maximum velocity and then continues to run at constant speed with v\_max till new a\_max and v\_max is specified. On the right side and at t 5 the v\_max is not distinctly reached if a new parameter is prematurely given.

Figure 5.13: Velocity profile in velocity mode

<!-- image -->

A detailed explanation of the parameters and its calculation is given in the software description.

## 5.8 Reference switches

With reference switches, an interval for the movement of the motor or the zero point can be defined. Also a step loss of the system can be detected, e.g. due to  overloading or  manual interaction,  by using a travel-switch.

Table 5.7: Pinout reference switches

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 19 | In | STOP0R | TTL | Right reference switch input for Motor #0 |
| 21 | In | STOP0L | TTL | Left reference switch input for Motor #0 |
| 23 | In | STOP1R | TTL | Right reference switch input for Motor #1 |
| 25 | In | STOP1L | TTL | Left reference switch input for Motor #1 |
| 27 | In | STOP2R | TTL | Right reference switch input for Motor #2 |
| 29 | In | STOP2L | TTL | Left reference switch input for Motor #2 |

## 5.8.1 Left and right limit switches

The TMCM-341 can be configured so that a motor has a left and a right limit switch (Figure 5.14). The motor stops when the traveler has reached one of the limit switches.

Figure 5.14: Left and right limit switches

<!-- image -->

## 5.8.2 Triple Switch Configuration

It is possible to program a tolerance range around the reference switch position. This is useful for a triple switch configuration, as outlined in Figure 5.15. In that configuration two switches are used as automatic stop switches, and one additional switch is used as the reference switch between the left stop  switch  and  the  right  stop  switch.  The  left  stop  switch  and  the  reference  switch  are  wired together. The center switch (travel switch) allows for a monitoring of the axis in order to detect a step loss.

Figure 5.15: Limit switch and reference switch

<!-- image -->

## 5.8.3 One Limit Switch for circular systems

If a circular system is used (Figure 5.16), only one reference switch is necessary, because there are no end-points in such a system.

Figure 5.16: One reference switch

<!-- image -->

The RFS command of TMCL can handle all these reference switch configurations.

## 5.9 Serial Peripheral Interface (SPI) for additional devices

On-board communication is performed via the Serial Peripheral Interface (SPI), where the microcontroller  acts  as  master.  For  adaptation  to  user  requirements,  the  user  has  access  to  this interface via the 68-pin connector. Furthermore three chip select lines can be used for addressing of external devices.

Table 5.8: Pinout Serial Peripheral Interface

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 11 | Out | SPI_SEL0 | TTL | Chip Select Bit0 |
| 13 | Out | SPI_SEL1 | TTL | Chip Select Bit1 |
| 15 | Out | SPI_SEL2 | TTL | Chip Select Bit2 |
| 12 | Out | SPI_CLK | TTL | SPI Clock |
| 14 | In | SPI_MISO | TTL | SPI Serial Data In |
| 16 | Out | SPI_MOSI | TTL | SPI Serial Data Out |

## 5.10 Additional inputs and outputs

The module is equipped with eight TTL input pins and eight TTL output pins, which are accessible via the 68-pin connector. The input pins can also be used as analog inputs.

Table 5.9: Additional I/O pins

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 45 | In | INP_0 | TTL | digital and analog input pin 0 |
| 47 | In | INP_1 | TTL | digital and analog input pin 1 |
| 49 | In | INP_2 | TTL | digital and analog input pin 2 |
| 51 | In | INP_3 | TTL | digital and analog input pin 3 |
| 53 | In | INP_4 | TTL | digital and analog input pin 4 |
| 55 | In | INP_5 | TTL | digital and analog input pin 5 |
| 57 | In | INP_6 | TTL | digital and analog input pin 6 |
| 59 | In | INP_7 | TTL | digital and analog input pin 7 |
| 46 | Out | Out_0 | TTL | digital output pin 0 |
| 48 | Out | Out_1 | TTL | digital output pin 1 |
| 50 | Out | Out_2 | TTL | digital output pin 2 |
| 52 | Out | Out_3 | TTL | digital output pin 3 |
| 54 | Out | Out_4 | TTL | digital output pin 4 |
| 56 | Out | Out_5 | TTL | digital output pin 5 |
| 58 | Out | Out_6 | TTL | digital output pin 6 |
| 60 | Out | Out_7 | TTL | digital output pin 7 |

## 5.11 Miscellaneous Connections

Table 5.10: Miscellaneous Connections

| Pin Number | Direction | Name | Limits | Description |
| - | - | - | - | - |
| 17 | In | Reset | TTL | Reset, active low |
| 18 | Out | Alarm | TTL | Alarm, active high |
| 32 | In | Shutdown | TTL | Emergency stop |

The functionality of the shutdown pin is configurable using in TMCL with global parameter 80 (please see the TMCL reference manual for information on this).

## 6 Putting the TMCM-341 into Operation

On the basis of a small example it is shown step by step how the TMCM-341 is set into operation. Experienced users could skip this chapter and proceed to chapter 6:

Example:  The  following  application  is  to  implement  with  the  TMCL-IDE  Software  development environment in the TMCM-341 module. For data transfer between the host PC and the module the RS232 interface is employed.

A formula how 'speed' is converted into a physical unit like rotations per seconds can be found in chapter 8.1.

- Turn Motor 0 left with speed 500
- Turn Motor 1 right with speed 500
- Turn Motor 2 with speed 500, acceleration 5 and move between position +10000 and -10000.

Step 1: Connect the RS-232 Interface as specified in 5.3.2.

Step 2: Connect the motor drivers as specified in 5.4

```
Step 3: Connect the power supply. +5 VDC to pins 1 or 3 Ground to pins 2, 4, 6, 8 or 10
```

Step 4:

Connect the motor supply voltage to your driver module

Step 5: Switch on the power supply and the motor supply. An on-board LED should starting to flash. This indicates the correct configuration of the microcontroller.

- Step 6: Start  the  TMCL-IDE  Software  development  environment.  Open  file  test2.tmc.  The following source code appears on the screen:

A description for the TMCL commands can be found in Appendix A.

```
//A simple example for using TMCL and TMCL-IDE ROL 0, 500 //Rotate motor 0 with speed 500 WAIT TICKS, 0, 500 MST 0 ROR 1, 250 //Rotate motor 1 with 250 WAIT TICKS, 0, 500 MST 1 SAP 4, 2, 500 //Set max. Velocity SAP 5, 2, 50 //Set max. Acceleration Loop:   MVP ABS, 2, 10000 //Move to Position 10000 WAIT POS, 2, 0 //Wait until position reached MVP ABS, 2, -10000 //Move to Position -10000 WAIT POS, 2, 0 //Wait until position reached JA Loop //Infinite Loop
```

Click on Icon ' Assemble ' to convert the TMCL into machine code.

Then download the program to the TMCM-341 module via the Icon 'Download'.

Press Icon 'Run'. The desired program will be executed.

Step 7:

Step 8:

A  documentation  about  the  TMCL  operations  can  be  found  in  'TMCL  Reference  and  Programming Manual'.  The  next  chapter  discusses  additional  operations  to  turn  the  TMCM-341  into  a  high performance motion control system.

## 7 Migration  from  the  TMCM-301  module to the TMCM-341 module

Migrating TMCM-301 applications to the TMCM-341 is easy, as the TMCM-341 can replace a TMCM-301 without problems. The connector of the TMCM-341 is identical to the connector of the TMCM-301, so that a TMCM-341 can just be plugged into a slot that was originally designed for a for a TMCM-301 (it can also use the same base boards as the TMCM-301). Also the TMCL firmware of the TMCM-341 is highly  compatible  with  the  TMCM-301.  However  there  are  some  slight  differences  that  have  to  be observed (due to the fact that the TMCM-341 has some enhancements compared to the TMCM-301):

- Speed of TMCL program execution: TMCL programs run up twenty times faster than on the TMCM-301  module.  In  general, the developer  of  a  TMCL  program  should  not  make assumptions about command execution times.
- Axis parameters 194 and 195: The reference search speeds are now specified directly (1..2047) and  no  longer  as  fractions  of  the  maximum  positioning  speed.  These  settings  have  to  be adapted.
- MVP COORD: The parameter of the MVP COORD command is different (to make it compatible with the six axis modules). Please see [TMCL] for details. The usage of this command also has to be adapted.
- Default CAN bit rate: the default CAN bit rate of the TMCM-341 module (e.g. after resetting it to factory default settings) is 1000kBit/s (in contrast to 250kBit/s on the TMCM-301.
- In  contrast  to  the  old  TMCM-301  module,  with  the  TMCM-341  the  automatic  mixed  decay, freewheeling and fullstep switching functions can also be used with TMCM-035 modules in 64 microstep mode when the proper driver chain table is loaded (provided on the TechLib CD and on the Trinamic website). This does not require any parameter changes.

All other TMCL commands and parameters are the same as with the TMCM-301.

## 8 TMCM-341 Operational Description

## 8.1 Calculation: Velocity and Acceleration vs. Microstep- and Fullstep-Frequency

The values of the parameters, sent to the TMC428 do not have typical motor values, like rotations per second as velocity. But these values can be calculated from the TMC428-parameters, as shown in this document. The parameters for the TMC428 are:

Table 8.1: TMC428 Velocity parameters

| Signal | Description | Range |
| - | - | - |
| f CLK | clock-frequency | 0..16 MHz |
| velocity | - | 0..2047 |
| a_max | maximum acceleration | 0..2047 |
| pulse_div | divider for the velocity. The higher the value is, the less is the maximum velocity default value = 0 | 0..13 |
| ramp_div | divider for the acceleration. The higher the value is, the less is the maximum acceleration default value = 0 | 0..13 |
| Usrs | microstep-resolution (microsteps per fullstep = 2 usrs ) | 0..7 (a value of 7 is internally mapped to 6 by the TMC428) |

The microstep-frequency of the stepper motor is calculated with

<!-- formula-not-decoded -->

To  calculate  the fullstep-frequency from  the  microstep-frequency,  the  microstep-frequency  must  be multiplied with the number of microsteps per fullstep.

<!-- formula-not-decoded -->

The change in the pulse rate per time unit (pulse frequency change per second - the acceleration a is given by

<!-- formula-not-decoded -->

This results in an acceleration in fullsteps of:

<!-- formula-not-decoded -->

## Example:

f\_CLK = 16 MHz

velocity = 1000

a\_max = 1000

pulse\_div = 1

ramp\_div = 1

usrs = 6

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

If the stepper motor has e.g. 72 fullsteps per rotation, the number of rotations of the motor is:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## 9 TMCL and further Documentation

TMCL, the  TRINAMIC Motion Control Language, is described in a separate documentation, the TMCL Reference and Programming Manual. This manual is provided on the TMC TechLib CD and on the web site of TRINAMIC: www.trinamic.com.

Please refer to these sources for updated data sheets and application notes.

The TMC TechLib CD-ROM including data sheets, application notes, schematics of evaluation boards, software of evaluation boards, source code examples, parameter calculation spreadsheets, tools, and more is available from TRINAMIC on request.

## 10 CANopen

The  TMCM-341  module  can  also  be  used  with  the  CANopen  protocol.  For  this  purpose,  a  special CANopen  firmware  has  to  be  installed.  To  do  this,  download  the  latest  version  of  the  TMCM-341 CANopen firmware from the Trinamic website or  use the version provided on the TechLib CD  and install it using the firmware update function of the TMCL-IDE (Setup/Install OS). The TMCM-341 module is then ready to be used with CANopen. Please see the CANopen manual provided on the Trinamic website and on the TechLibCD on how to use the TMCM-341 module with the CANopen protocol.

## 11 Revision History

## 11.1 Documentation Revision

Table 11.1: Documentation Revisions

| Version | Date | Author | Description |
| - | - | - | - |
| 1.00 | 14-May-08 | OK | Initial version |
| 1.01 | 9-Dec-08 | OK | Migration and CANopen chapters added |

## 11.2 Hardware Revision

Table 11.2: Hardware Revisions

| Version | Comment | Description |
| - | - | - |
| 1.0 | Initial Release | First version of new generation TMCM-341/2/3 |
| 1.1 | Actual version |  |

## 11.3 Firmware Revision

Table 11.3: Firmware Revisions

| Version | Comment | Description |
| - | - | - |
| 4.07 | Initial Release | Please refer to TMCL documentation |
| 4.15 | Actual version |  |

## 12 References

[TMCL]

TMCL manual (see http://www.trinamic.com)

[TMCM-035]

TMCM-035 manual (see http://www.trinamic.com)

[TMC236/239/246/249 FAQ]

TMC239/249 FAQ (see http://www.trinamic.com)

[CANopen]

CANopen manual (see http://www.trinamic.com)