<!-- lastmod 2023-09-13 -->
## TMCM-611

## 6-Axis Controller / Driver for 19' rack 1.5A / 34V with encoder feedback

<!-- image -->

Trinamic Motion Control GmbH &amp; Co KG Sternstraße 67 D - 20357 Hamburg, Germany http://www.trinamic.com

## Contents

| 1 Introduction................................................................................................................................................................... 4 2 | 1 Introduction................................................................................................................................................................... 4 2 | 1 Introduction................................................................................................................................................................... 4 2 |
| - | - | - |
| Life support policy....................................................................................................................................................... 5 Electrical and Mechanical Interfacing..................................................................................................................... 6 | Life support policy....................................................................................................................................................... 5 Electrical and Mechanical Interfacing..................................................................................................................... 6 | Life support policy....................................................................................................................................................... 5 Electrical and Mechanical Interfacing..................................................................................................................... 6 |
| 3.1 | Dimensions........................................................................................................................................................... 6 | Dimensions........................................................................................................................................................... 6 |
| 3.2 | Connectors............................................................................................................................................................ 7 | Connectors............................................................................................................................................................ 7 |
| 3.3 | Connecting the TMCM-610 module................................................................................................................ 7 | Connecting the TMCM-610 module................................................................................................................ 7 |
| 3.3.1 Power supply, communication and address setting ..................................................................... 7 | 3.3.1 Power supply, communication and address setting ..................................................................... 7 | 3.3.1 Power supply, communication and address setting ..................................................................... 7 |
| 3.3.2 Motor connector ....................................................................................................................................... 8 3.3.3 Power supply............................................................................................................................................. 8 3.3.4 Seven Segment Display.......................................................................................................................... 8 | 3.3.2 Motor connector ....................................................................................................................................... 8 3.3.3 Power supply............................................................................................................................................. 8 3.3.4 Seven Segment Display.......................................................................................................................... 8 | 3.3.2 Motor connector ....................................................................................................................................... 8 3.3.3 Power supply............................................................................................................................................. 8 3.3.4 Seven Segment Display.......................................................................................................................... 8 |
| 3.3.6 Motor connectors ..................................................................................................................................... 8 | 3.3.6 Motor connectors ..................................................................................................................................... 8 | 3.3.6 Motor connectors ..................................................................................................................................... 8 |
| 3.3.7 Stop switches / Reference switches ................................................................................................... 9 | 3.3.7 Stop switches / Reference switches ................................................................................................... 9 | 3.3.7 Stop switches / Reference switches ................................................................................................... 9 |
| 3.3.8 Encoder........................................................................................................................................................ 9 | 3.3.8 Encoder........................................................................................................................................................ 9 | 3.3.8 Encoder........................................................................................................................................................ 9 |
| 3.3.9 CAN / RS-485 interface ............................................................................................................................ 9 | 3.3.9 CAN / RS-485 interface ............................................................................................................................ 9 | 3.3.9 CAN / RS-485 interface ............................................................................................................................ 9 |
| 3.3.10 Optional RS-232 interface....................................................................................................................... 9 3.3.11 Address setting .......................................................................................................................................10 3.3.12 ISP connector - reset to factory default .........................................................................................10 Operational Ratings...................................................................................................................................................11 | 3.3.10 Optional RS-232 interface....................................................................................................................... 9 3.3.11 Address setting .......................................................................................................................................10 3.3.12 ISP connector - reset to factory default .........................................................................................10 Operational Ratings...................................................................................................................................................11 | 3.3.10 Optional RS-232 interface....................................................................................................................... 9 3.3.11 Address setting .......................................................................................................................................10 3.3.12 ISP connector - reset to factory default .........................................................................................10 Operational Ratings...................................................................................................................................................11 |
| Functional Description..............................................................................................................................................12 | Functional Description..............................................................................................................................................12 | Functional Description..............................................................................................................................................12 |
| 5.1 System Architecture .........................................................................................................................................12 | 5.1 System Architecture .........................................................................................................................................12 | 5.1 System Architecture .........................................................................................................................................12 |
| 5.1.1 Microcontroller ........................................................................................................................................12 5.1.2 TMCL EEPROM...........................................................................................................................................12 5.1.3 TMC428 Motion Controller ...................................................................................................................12 5.1.4 Encoder Interface ...................................................................................................................................13 | 5.1.1 Microcontroller ........................................................................................................................................12 5.1.2 TMCL EEPROM...........................................................................................................................................12 5.1.3 TMC428 Motion Controller ...................................................................................................................12 5.1.4 Encoder Interface ...................................................................................................................................13 | 5.1.1 Microcontroller ........................................................................................................................................12 5.1.2 TMCL EEPROM...........................................................................................................................................12 5.1.3 TMC428 Motion Controller ...................................................................................................................12 5.1.4 Encoder Interface ...................................................................................................................................13 |
| 5.1.5 Stepper Motor Drivers...........................................................................................................................13 5.2 Interface address setting................................................................................................................................13 5.3 StallGuard™ - Sensorless Motor Stall Detection .....................................................................................13 | 5.1.5 Stepper Motor Drivers...........................................................................................................................13 5.2 Interface address setting................................................................................................................................13 5.3 StallGuard™ - Sensorless Motor Stall Detection .....................................................................................13 | 5.1.5 Stepper Motor Drivers...........................................................................................................................13 5.2 Interface address setting................................................................................................................................13 5.3 StallGuard™ - Sensorless Motor Stall Detection .....................................................................................13 |
| 5.3.1 | StallGuard adjusting tool.....................................................................................................................14 |  |
| 5.3.2 5.4 | StallGuard profiler ..................................................................................................................................14 |  |
| 5.4.1 5.4.2 | One Limit Switch for circular systems |  |
| Reference switches...........................................................................................................................................15 | Reference switches...........................................................................................................................................15 | Reference switches...........................................................................................................................................15 |
| Left and right limit switches ..............................................................................................................15 Triple Switch Configuration.................................................................................................................16 5.4.3 .............................................................................................16 5.5 Microstep Resolution .......................................................................................................................................16 5.6 Incremental Encoder Interface......................................................................................................................17 | Left and right limit switches ..............................................................................................................15 Triple Switch Configuration.................................................................................................................16 5.4.3 .............................................................................................16 5.5 Microstep Resolution .......................................................................................................................................16 5.6 Incremental Encoder Interface......................................................................................................................17 | Left and right limit switches ..............................................................................................................15 Triple Switch Configuration.................................................................................................................16 5.4.3 .............................................................................................16 5.5 Microstep Resolution .......................................................................................................................................16 5.6 Incremental Encoder Interface......................................................................................................................17 |
| 5.6.1 | Reading or changing an encoder counter......................................................................................17 |  |
| 5.6.2 | Setting a pre-scaler for an encoder..................................................................................................17 |  |
|  | Stopping a motor on deviation (encoder vs. set position).......................................................18 |  |
| 5.6.3 5.6.4 | Recovering from a deviation error....................................................................................................18 |  |
| 5.6.5 | Error message caused by deviation error or StallGuard ............................................................19 |  |
| 6 | Grouping |  |
| 7 | motors....................................................................................................................................19 |  |
|  | 5.6.6 Setting up the System..............................................................................................................................................20 Putting the TMCM-611 into Operation..................................................................................................................21 |  |
| 8 | TMCL...............................................................................................................................................................................24 Differences |  |
| 9 | 9.1.1 9.1.2 WAIT RFS..................................................................................................................................................24 |  |
|  | Revision History..........................................................................................................................................................25 Revision.................................................................................................................................25 |  |
|  | Revision............................................................................................................................................25 |  |
| 10.2 | Firmware |  |
| 10.1 |  |  |
|  | Documentation |  |
| 10 |  |  |
|  | MVP |  |
|  | COORD..............................................................................................................................................24 |  |
| 9.1 | in TMCL |  |
|  | commands....................................................................................................................24 |  |
|  | 8.1 |  |
|  | Calculation: Velocity |  |
|  | and Acceleration vs. Microstep- and |  |
|  | Operational Description |  |
|  | .......................................................................................................................22 Fullstep-Frequency...............................22 | .......................................................................................................................22 Fullstep-Frequency...............................22 |
|  | TMCM-611 |  |

## Figures

| Figure 3.1: Dimensions of circuit board with front plate......................................................................................... 6 |
| - |
| Figure 3.2: Dimensions of circuit board with front plate (side view)................................................................... 6 |
| Figure 3.3: Motor connection ............................................................................................................................................ 8 |
| Figure 3.4: Limit switch connection ................................................................................................................................ 9 |
| Figure 3.5: Encoder connection ........................................................................................................................................ 9 |
| Figure 3.6: Resetting all parameters to factory default...........................................................................................10 |
| Figure 5.1: Main blocks of the TMCM-611 ....................................................................................................................12 |
| Figure 5.2: StallGuard adjusting tool ............................................................................................................................14 |
| Figure 5.3: The StallGuard Profiler .................................................................................................................................14 |
| Figure 5.4: Left and right limit switches......................................................................................................................15 |
| Figure 5.5: Limit switch and reference switch ...........................................................................................................16 |
| Figure 5.6: One reference switch....................................................................................................................................16 |
| Tables |
| Table 3.1: Connection of power supply, communication and address................................................................. 7 Table 3.2: Connection of motors...................................................................................................................................... 8 |
| Table 3.3: CAN / RS-485 interface ..................................................................................................................................... 9 |
| 3.4: Optional RS-232 interface................................................................................................................................ 9 |
| Table |
| Table 3.5: Address settings ..............................................................................................................................................10 |
| Table 4.1: Operational Ratings ........................................................................................................................................11 |
| Table 5.1: StallGuard parameter SAP 205.....................................................................................................................14 |
| Table 5.2: Pinout reference switches ............................................................................................................................15 |
| Table 5.3: Microstep resolution setting ........................................................................................................................16 |
| Table 5.4: TMCL - Pre-scaler values ...............................................................................................................................17 |
| Table 5.5: TMCL - Special function.................................................................................................................................18 |
| Table 5.6: Deviation or StallGuard error message ....................................................................................................19 |
| Table 8.1: TMC428 Velocity parameters ........................................................................................................................22 |
| Table 10.1: Documentation Revisions...........................................................................................................................25 Table 10.2: Firmware Revisions ......................................................................................................................................25 |

## 1 Introduction

The TMCM-611 is a six axis 2-phase stepper motor controller and driver module for mounting in a 19 inch rack. It provides optional encoder feedback for every motor. The module allows a very high density multi axis  control  solution  at  aggressive  pricing.  The  motors  and  encoders  are  connected  directly  via  the  front panel using 15 pin Mini DSUB connectors. Power supply and bus system is connected via the backplane.

An integrated seven segment status display and two status outputs on the back plane connector allow for quick diagnostics. The TMCM-611 comes with the PC based software development environment TMCL-IDE. It can  be  controlled  via  its  CAN  or  RS-485  interface  and  optionally  with  RS-232.  Using  predefined  TMCL (Trinamic  Motion  Control  Language)  high  level  commands  like  'move  to  position'  or  'constant  rotation' rapid and fast development of motion control applications is guaranteed. Communication traffic is kept very low since all time critical operations are performed on board. A user TMCL program can be stored in the onboard EEPROM for stand-alone operation. The firmware of the module can be updated via the CAN and as an option via the RS-232 interface. With the StallGuard feature it is possible to detect overload and stall of each motor.

## Electrical data (stepper driver part)

- up to 1.1A coil current RMS (1.5A peak)
- 7V to 34V supply voltage

## Supported motors

- two-phase bipolar motors with 0.3A to 1.1A RMS (1.5A peak) coil current (plus optional encoder)

## Interface

- CAN or RS-485 and optionally RS-232 interface
- 8 address bits set via user defined backplane
- inputs for reference and stop switches
- incremental encoder (2 or 3 channel) single ended / altered inputs

## Features

- Multiple TMCM-611 can be used through backplane address setting (using one bus connector board)
- Complete protection and diagnostics: Integrated display shows error / user status information
- up to 16 times microstepping
- memory for 2048 TMCL commands
- automatic ramp generation in hardware
- on the fly alteration of motion parameters
- StallGuard TM sensorless stall detection dynamic current control
- Low EMV design makes CE-conformity easy!

## Software

- stand-alone operation using TMCL or remote controlled operation
- PC-based application development software TMCL-IDE included

## Other

- Mini DSUB 15 connectors for both motor and encoder, 64 pin connector for backplane
- RoHS compliant
- Size: 233 x 100 mm (circuit board)

Table 1.1: Order codes

| Order code | Description |
| - | - |
| TMCM-611/SG (-option) | 6-axis controller/driver module for 19' rack, CAN (standard) |
| TMCM-611/SG-485 (-option) | 6-axis controller/driver module for 19' rack, RS-485 |
| Option |  |
| -232 | Additional RS-232 interface |

## 2 Life support policy

TRINAMIC Motion Control GmbH  &amp;  Co. KG does not authorize  or  warrant  any  of  its  products  for  use  in  life support  systems,  without  the  specific  written  consent  of TRINAMIC Motion Control GmbH &amp; Co. KG.

Life support systems are equipment intended to support or sustain  life,  and  whose  failure  to  perform,  when  properly used  in accordance  with  instructions provided,  can  be reasonably expected to result in personal injury or death.

## © TRINAMIC Motion Control GmbH &amp; Co. KG 2008

Information  given  in  this  data  sheet  is  believed  to  be accurate and reliable. However no responsibility is assumed for the consequences of its use or for any infringement of patents  or  other  rights  of  third  parties,  which  may  result from its use.

Specifications are subject to change without notice.

## 3 Electrical and Mechanical Interfacing

## 3.1 Dimensions

Figure 3.1: Dimensions of circuit board with front plate

<!-- image -->

Figure 3.2: Dimensions of circuit board with front plate (side view)

<!-- image -->

## 3.2 Connectors

Motor connectors: 15 pin Sub-D female 2 x 5 RM2.54, DIN 41651 standard connector 64 pin male DIN 41612 type C connector (C64-M-ac)

## 3.3 Connecting the TMCM-610 module

## 3.3.1 Power supply, communication and address setting

Table 3.1: Connection of power supply, communication and address

| Pins Row A | Function | Pins Row C | Function |
| - | - | - | - |
| 1 | CAN High or RS-485 + | 1 | CAN High or RS-485 + |
| 2 | CAN Low or RS-485 - | 2 | CAN Low or RS-485 - |
| 3 | LED red | 3 | LED red |
| 4 | LED green | 4 | LED green |
| 5 | Crate_Addr 0 | 5 | Crate_Addr 0 |
| 6 | Crate_Addr 1 | 6 | Crate_Addr 1 |
| 7 | Crate_Addr 2 | 7 | Crate_Addr 2 |
| 8 | Crate_Addr 3 | 8 | Crate_Addr 3 |
| 9 | Slot_Addr 0 | 9 | Slot_Addr 0 |
| 10 | Slot_Addr 1 | 10 | Slot_Addr 1 |
| 11 | Slot_Addr 2 | 11 | Slot_Addr 2 |
| 12 | Slot_Addr 3 | 12 | Slot_Addr 3 |
| 13 | GND | 13 | GND |
| 14 | GND | 14 | GND |
| 15 | +5V power supply | 15 | +5V power supply |
| 16 | +5V power supply | 16 | +5V power supply |
| 17 | GND | 17 | GND |
| 18 | GND | 18 | GND |
| 19 | GND | 19 | GND |
| 20 | GND | 20 | GND |
| 21 | GND | 21 | GND |
| 22 | GND | 22 | GND |
| 23 | GND | 23 | GND |
| 24 | GND | 24 | GND |
| 25 | Power supply | 25 | Power supply |
| 26 | Power supply | 26 | Power supply |
| 27 | Power supply | 27 | Power supply |
| 28 | Power supply | 28 | Power supply |
| 29 | Power supply | 29 | Power supply |
| 30 | Power supply | 30 | Power supply |
| 31 | Power supply | 31 | Power supply |
| 32 | Power supply | 32 | Power supply |

## 3.3.2 Motor connector

Table 3.2: Connection of motors

| Pin | Signal name | Pin | Signal name |
| - | - | - | - |
| 1 | GND | 9 | GND |
| 2 | Motor A0 | 10 | GND |
| 3 | Motor A1 | 11 | Right limit switch |
| 4 | Motor B0 | 12 | Left limit switch |
| 5 | Motor B1 | 13 | Encoder N |
| 6 | +5VOUT output (fused, for encoder supply) | 14 | Encoder A |
| 7 | GND | 15 | Encoder B |
| 8 | GND |  |  |

## 3.3.3 Power supply

Connect a power supply of max. 28V DC (the minimum operating voltage is 7V) to the pins 25 to 32 from row A and row C. For the logic a power supply of 5V has to be connected to pins 15 and 16 of row A and C. Ground connection is at pins 13, 14 and 17 to 24 of both rows. Always use all provided pins for power supply and ground connections. The device is not protected against wrong polarity

## 3.3.4 Seven Segment Display

This display shows status information. When the TMCM-611 is working normally, the decimal point of the display flashes.

After  power-on,  the  display  does  not  show  any  number.  When  a  motor  has  stalled  (detected  either  by encoder  or  by  StallGuard),  the  display  shows  the  number  of  this  motor.  (If  more  motors  have  stalled  it shows the number of the last motor that has stalled.)

The user can also write anything onto the display using the UF2 command.

When the software is being upgraded via the CAN interface, the display shows 'b' (for 'booting').

## 3.3.5 LEDs

The 'LED green' output is high when motor power is on and module is ready. The 'LED red' output is high when a system failure occurs.

(…)

## 3.3.6 Motor connectors

Connect one coil of the motor to the pins 'A0' and 'A1' and the other coil to the pins 'B0' and 'B1'. See Figure 3.3.

Warning: Never connect or disconnect a motor while the unit is powered! This  can  damage  the  motor  drivers  and  maybe  also  other  parts  of  the unit!

Figure 3.3: Motor connection

<!-- image -->

## 3.3.7 Stop switches / Reference switches

The stop switches can be connected to the pins 11 (right limit switch), 12 (left limit  switch)  and  10  (GND).  The  switches  are  'normally  closed'.  The  left  stop switch is also used as the reference switch.

The  5V  output  can  also  be  used  for  reference  switches,  e.g.  to  supply  photo couplers or digital hall sensors.

## Figure 3.4: Limit switch connection

## 3.3.8 Encoder

Single  ended  encoder  can  be  connected  to  the  pins  13  (N),  14  (A)  and  15  (B). Power supply for the encoder is provided by a 5V output at pin 6.

The  encoder  supply  outputs  are  protected  against  short  circuit  and  overvoltage (thyristor clamping circuit, triggers at 7V)

Figure 3.5: Encoder connection

## 3.3.9 CAN / RS-485 interface

The TMCM-611 provides as order option a CAN or RS-485 interface. All TMCL commands can be sent to the unit via this interface. CAN default: 1Mbit/s, RS-485default: 9600bit/s; address determined by pin setting of Crate\_Addr and Slot\_Addr, refer to 6.

Table 3.3: CAN / RS-485 interface

| number | Signal name | Signal name |
| - | - | - |
| number | CAN | RS-485 (optionally) |
| 1 | CAN High | RS-485 + |
| 2 | CAN Low | RS-485 - |

## 3.3.10 Optional RS-232 interface

If  your  TMCM-611 is equipped with the optional RS-232 interface it can be connected via the 2 x 5 RM2.5 connector tray. RS-485 and RS-232 can not be used simultaneously. The pinning is as follows:

| Pin | Signal | Pin | Signal |
| - | - | - | - |
| 1 | n.c. | 2 | n.c. |
| 3 | RxD | 4 | GND |
| 5 | TxD | 6 | n.c. |
| 7 | n.c. | 8 | n.c. |
| 9 | n.c. | 10 | n.c. |

Table 3.4: Optional RS-232 interface

<!-- image -->

<!-- image -->

## 3.3.11 Address setting

The Crate\_Addr is the block address of a possible combination of multiple TMCM-611 on one backplane with multiple  slots.  The  Slot\_Addr  is  the  address  of  each  TMCM-611  module  inside  this  block.  This  makes  it possible  to  address  multiple  blocks  with  some  TMCM-611  modules  each.  For  addressing  the  TMCM-611 modules refer to 5.2. The pins shall be tied to GND or to +5V.

Do not leave these pins floating (undefined address)!

Table 3.5: Address settings

| Pin A | Signal | Pin C | Signal |
| - | - | - | - |
| 5 | Crate_Addr 0 | 5 | Crate_Addr 0 |
| 6 | Crate_Addr 1 | 6 | Crate_Addr 1 |
| 7 | Crate_Addr 2 | 7 | Crate_Addr 2 |
| 8 | Crate_Addr 3 | 8 | Crate_Addr 3 |
| 9 | Slot_Addr 0 | 9 | Slot_Addr 0 |
| 10 | Slot_Addr 1 | 10 | Slot_Addr 1 |
| 11 | Slot_Addr 2 | 11 | Slot_Addr 2 |
| 12 | Slot_Addr 3 | 12 | Slot_Addr 3 |

## 3.3.12 ISP connector - reset to factory default

Resetting all parameters to their factory default values : Nearly all parameters can be stored in the EEPROM of the CPU. If some parameters have been set wrongly this can lead to a case of miss-configuration where the module can not be reached by a PC any more. In such circumstances, all parameters can be reset to their factory default values by doing the following:

1. Turn off the power.
2. Link the pins 1 and 3 of the ISP connector with a jumper (as shown in Figure 3.6).
3. Turn on the power and wait a few seconds.
4. Turn off the power.
5. Remove the link between the pins 1 and 3 of the ISP connector.
6. Turn on the power and wait (this can take some seconds).

Now, all parameters are reset their factory default values, and the unit should work normally again.

Figure 3.6: Resetting all parameters to factory default

<!-- image -->

## 4 Operational Ratings

Table 4.1: Operational Ratings

| Symbol | Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| V S | DC Power supply voltage for operation | 7 | 12 … 34 | 34 | V |
| I S | Power supply current (per motor) |  | << I COIL | 1.4 * I COIL | A |
| I COIL | Continuous motor current ( peak) (chopper regulated, software adjustable) | 0 | 0.3 … 1.5 | 1.5 | A |
| I MOTOR | RMS motor current (software adjustable) | 0 | 0.3 … 1.1 |  | A |
| f CHOP | Motor chopper frequency |  | 36.8 |  | kHz |
| V +5V | +5V DC input | 4.8 | 5.0 | 5.2 | V |
| I +5V | Current consumption on 5V input (without encoders) |  |  | 0.2 | A |
| I 5VOUT | +5V supply output current for encoders devices (sum of all pins) |  |  | 800 | mA |
| I 5VCLAMP | +5V supply output overvoltage protection circuit maximum clamping current |  | 1A | 10A for 10ms |  |
| U 5VCLAMP | +5V supply output overvoltage protection trigger voltage | 5.6 | 6 | 7 | V |
| F ENC | Encoder signal frequency (1/4 of maximum counting rate, limited by internal signal filtering) |  |  | 45 | kHz |
| V INPROT | Input voltage for right and left limit switch | -0.5 | 0 … 5 | V +5V +0.5 | V |
| V enc,low | Low input level for single ended encoders | -1 | 0 | 1.5 | V |
| V enc,high | High input level for single ended encoders (integrated 10k pullup to 5VOUT terminal) | 3.5 | 5 | 6 | V |
| V INLO | Limit switch low level input | -1 | 0 | 1.5 | V |
| V INHI | Limit switch high level input (integrated 10k pullup to +5V) | 3.5 | 5 | 6 | V |
| T ENV | Environment temperature at rated current (no cooling) | -40 |  | +70 | °C |

## 5 Functional Description

Figure  5.1  depicts  the  main  blocks  of  the  TMCM-611.  It  uses  two  TMC428  motion  controllers,  six  TMC246 stepper motor drivers, the TMCL processor and program memory (EEPROM), the CAN or RS-485 host interface and an encoder interface for up to 6 encoders.

Figure 5.1: Main blocks of the TMCM-611

<!-- image -->

## 5.1 System Architecture

The  TMCM-611  integrates  a  microcontroller  with  the  TMCL  (Trinamic  Motion  Control  Language)  operating system. The motion control real-time tasks are realized by the two TMC428.

## 5.1.1 Microcontroller

On  this  module,  the  Atmel  AT90CAN128  is  used  to  run  the  TMCL  operating  system  and  to  control  the TMC428.  The  CPU  has  128Kbyte  flash  memory  and  a  4Kbyte  EEPROM.  The  microcontroller  runs  the  TMCL (Trinamic Motion Control Language) operating system which makes it possible to execute TMCL commands that are sent to the module from the host via the CAN interface. The microcontroller interprets the TMCL commands and controls the TMC428 who execute the motion commands.

The  flash  ROM  of  the  microcontroller  holds  the  TMCL  operating  system  and  the  EEPROM  memory  of  the microcontroller is used to permanently store configuration data.

The TMCL operating system can be updated via the CAN interface. Use the TMCL IDE to do this.

## 5.1.2 TMCL EEPROM

To  store  TMCL  programs  for  stand  alone  operation  the  TMCM-611  module  is  equipped  with  a  16kByte EEPROM attached to the  microcontroller.  The  EEPROM  can  store  TMCL  programs  consisting  of  up  to  2048 TMCL commands.

## 5.1.3 TMC428 Motion Controller

The TMC428 is a high-performance stepper motor control IC and can control up to three 2-phase-steppermotors. Motion parameters like speed or acceleration are sent to the TMC428 via SPI by the microcontroller. Calculation  of  ramps  and  speed  profiles  are  done  internally  by  hardware  based  on  the  target  motion parameters. The TMCM-611 has two TMC428 for 6 axis.

## 5.1.4 Encoder Interface

The TMCM-611 has two TMC423 triple incremental encoder input chips. Combined with the TMC428 a motion control  system  with  encoder  feedback  for  three  axis  is  provided.  The  encoder  power  supply  is  protected against short circuit and overvoltage, in order to protect the encoders and the system against wiring faults.

## 5.1.5 Stepper Motor Drivers

On  TMCM-611  modules  the  TMCM246A  driver  chips  are  used.  These  chips  have  the  additional  StallGuard feature. These drivers are very easy to use. They can control the currents for the two phases of the stepper motors. 16x microstepping and maximum output current of 1500mA are supported by these driver ICs.

As  the  power  dissipation  of  the  TMC246  chips  is  very  low  no  heat  sink  or  cooling  fan  is  needed.  The temperature increase of the chips is very low, so reliable operation at maximum current is guaranteed. The coils  will  be  switched  off  automatically  should  the  temperature  or  the  current  exceeds  the  limits  and automatically switched on again when the values are within the limits again.

## 5.2 Interface address setting

The TMCM-611 provides an extended address setting to address different crates with multiple TMCM-611. The address of each TMCM-611 module is given by (16*Crate\_Addr+Slot\_Addr+1).

The crate and slot address can be defined by the user by pulling the Crate\_Addr and Slot\_Addr pins to +5V or GND. All pulled to ground represents address 0.

Example: If all Crate\_Addr and Slot\_Addr pins of the TMCM-611 are pulled to GND, it will have the address 0x001. A board that is put into Slot 12 (Slot\_Adrr 0xC) will have the address 0x00D. When all Crate\_Addr pins are pulled to high, a TMCM-611 that is put into slot 7 (Slot\_Addr 7) will have the address 0x0F8.

Example: TMCM-611 address with crate address 0x2 and slot address 0xC:

| Bit index | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - |
| Function | Crate_Addr (0x2) | Crate_Addr (0x2) | Crate_Addr (0x2) | Crate_Addr (0x2) | Slot_Addr (0xC) +1 | Slot_Addr (0xC) +1 | Slot_Addr (0xC) +1 | Slot_Addr (0xC) +1 |
| Function | 3 | 2 | 1 | 0 | 3 | 2 | 1 | 0 |
| Value | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| Value | 0x2 | 0x2 | 0x2 | 0x2 | 0xD | 0xD | 0xD | 0xD |
| Value | 0x2D | 0x2D | 0x2D | 0x2D | 0x2D | 0x2D | 0x2D | 0x2D |

## 5.3 StallGuard™ - Sensorless Motor Stall Detection

The TMCM-611/SG modules are equipped with the StallGuard option. The StallGuard option makes it possible to detect if the mechanical load on a stepper motor is too high or if the traveler has been obstructed. The load value can be read using a TMCL command or the module can be programmed so that the motor will be stopped automatically when it has been obstructed or the load has been to high.

StallGuard can also be used for finding the reference position without the need for a reference switch: Just activate StallGuard and then let the traveler run against a mechanical obstacle that is placed at the end of the way. When the motor has stopped it is definitely at the end of its way, and this point can be used as the reference position.

To use StallGuard in an actual application, some manual tests should be done first, because the StallGuard level  depends  upon  the  motor  velocities  and  on  the  occurrence  of  resonances.  When  switching  on StallGuard, the motor operation mode is changed and microstep resolution may be worse. Thus, StallGuard should be switched off when not in use.

Mixed decay should be switched off when StallGuard operational in order to get usable results.

Table 5.1: StallGuard parameter SAP 205

| Value | Description |
| - | - |
| -7..-1 | Motor stops when StallGuard value is reached and position is set zero (useful for reference run). |
| 0 | StallGuard function is deactivated (default) |
| 1..7 | Motor stops when StallGuard value is reached and position is not set zero. |

To activate the StallGuard feature use the TMCL-command SAP 205 and set the StallGuard threshold value according to Table 5.1. The actual load value is given by GAP 206. The TMCL IDE has some tools which let you try out and adjust the StallGuard function in an easy way. They can be found at 'StallGuard' in the 'Setup'-menu and are described in the following chapters.

## 5.3.1 StallGuard adjusting tool

<!-- image -->

The StallGuard adjusting tool helps to find the necessary motor parameters when StallGuard  is  to  be  used.  This  function  can  only  be  used  when  a  module  is connected that features StallGuard. This is checked when the StallGuard adjusting tool is selected in the 'Setup' menu. After this has been successfully checked the StallGuard adjusting tool is displayed.

First, select the axis that is to be used in the 'Motor' area.

Now you can enter a velocity and an acceleration value in the 'Drive' area and then click 'Rotate Left' or 'Rotate Right'. Clicking one of these button will send the necessary commands to the module so that the motor starts running. The red bar in the 'StallGuard' area on the right side of the windows displays the actual load value. Use the slider to set the StallGuard threshold value. If the load value reaches this value the motor stops. Clicking the 'Stop' button also stops the motor.

All commands necessary to set the values entered in this dialogue are displayed in  the  'Commands'  area  at  the  bottom  of  the  window.  There,  they  can  be selected, copied and pasted into the TMCL editor. Close

Figure 5.2: StallGuard adjusting tool

## 5.3.2 StallGuard profiler

The StallGuard profiler is a utility that helps you find the best parameters for using stall detection. It scans through given velocities and shows which velocities are the best ones. Similar to the StallGuard adjusting tool it can only be used together with a module that supports StallGuard. This is checked right after the StallGuard  profiler  has  been  selected  in  the  'Setup'  menu.  After  this  has  been  successfully  checked  the StallGuard profiler window will be shown.

<!-- image -->

First,  select  the  axis  that  is  to  be  used.  Then,  enter  the  'Start velocity'  and  the  'End  velocity'.    The  start  velocity  is  used  at  the beginning of the profile recording. The recording ends when the end velocity has been reached. Start velocity and end velocity must not be equal. After you have entered these parameters, click the 'Start' button  to  start  the  StallGuard  profile  recording.  Depending  on  the range between start and end velocity this can take several minutes, as the load value for every velocity value is measured ten times. The 'Actual  velocity'  value  shows  the  velocity  that  is  currently  being tested and so tells you the progress of the profile recording. You can also abort a profile recording by clicking the 'Abort' button. The result can also be exported to Excel or to a text file by using the

'Export' button.

Figure 5.3: The StallGuard Profiler

## 5.3.2.1 The result of the StallGuard profiler

The result is shown as a graphic in the StallGuard profiler window. After the profile recording has finished you can scroll through the profile graphic using the scroll bar below it. The scale on the vertical axis shows the load value: a higher value means a higher load. The scale on the horizontal axis is the velocity scale. The colour of each line shows the standard deviation of the ten load values that have been measured for the velocity at that point. This is an indicator for the vibration of the motor at the given velocity. There are three colours used:

- Green: The standard deviation is very low or zero. This means that there is effectively no vibration at this velocity.
- Yellow: This colour means that there might be some low vibration at this velocity.
- Red: The red colour means that there is high vibration at that velocity.

## 5.3.2.2 Interpreting the result

In order to make effective use of the StallGuard feature you should choose a velocity where the load value is as low as possible and where the colour is green. The very best velocity values are those where the load value is zero (areas that do not show any green, yellow or red line). Velocities shown in yellow can also be used, but with care as they might cause problems (maybe the motor stops even if it is not stalled).

Velocities shown in red should not be chosen. Because of vibration the load value is often unpredictable and so not usable to produce good results when using stall detection.

As  it  is  very  seldom  that  exactly  the  same  result  is  produced  when  recording  a  profile  with  the  same parameters  a  second  time,  always  two  or  more  profiles  should  be  recorded  and  compared  against  each other.

## 5.4 Reference switches

With reference switches, an interval for the movement of the motor or the zero point can be defined. Also a step loss of the system can be detected, e.g. due to overloading or manual interaction, by using a travelswitch. The TMCM-611 has one left and right reference switch input for each motor.

Table 5.2: Pinout reference switches

| Motor X | Pin | Direction | Name | Limits | Description |
| - | - | - | - | - | - |
| 0, 1, 2, 3, 4, 5 | 11 | In | R | 5V CMOS | Right reference switch input for Motor #X |
| 0, 1, 2, 3, 4, 5 | 12 | In | L | 5V CMOS | Left reference switch input for Motor #X |

Note: 10k pullup resistors for reference switches are included on the module.

## 5.4.1 Left and right limit switches

The TMCM-611 can be configured so that a motor has a left and a right limit switch (Figure 5.4). The motor then stops when the traveler has reached one of the limit switches.

Figure 5.4: Left and right limit switches

<!-- image -->

## 5.4.2 Triple Switch Configuration

It is possible to program a tolerance range around the reference switch position. This is useful for a triple switch configuration, as outlined in  Figure 5.5. In that configuration two switches are used as automatic stop switches, and one additional switch is used as the reference switch between the left stop switch and the right stop switch. The left stop switch and the reference switch are wired together. The center switch (travel switch) allows for a monitoring of the axis in order to detect a step loss.

Figure 5.5: Limit switch and reference switch

<!-- image -->

## 5.4.3 One Limit Switch for circular systems

If a circular system is used (Figure 5.6), only one reference switch is necessary, because there are no endpoints in such a system.

Figure 5.6: One reference switch

<!-- image -->

## 5.5 Microstep Resolution

The microstep resolution can be set using TMCL software. The default setting is 64 microsteps which is the highest resolution.

To set the microstep resolution with TMCL use instruction 5: SAP, type 140: microstep resolution. You can find the appropriate value in Table 5.3.

Table 5.3: Microstep resolution setting

| Value | microsteps |
| - | - |
| 0 | Do not use: for fullstep please see 'fullstep threshold' |
| 1 | Halfstep (not recommended) |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 5 | 32 |
| 6 | 64 |

Despite the possibility to set up to 64 microsteps, the motor physically will be positioned to a maximum of about 24 Microsteps, when operated in 32 or 64 microstep setting.

## 5.6 Incremental Encoder Interface

To use the incremental encoder interface, some additional axis parameters have been introduced. These are the same as on a TMCM-303 module with a TMCM-323 module.

## 5.6.1 Reading or changing an encoder counter

To read out or to change the position value of an encoder, axis parameter #209 is used. So, to read out the position of encoder 0 use GAP 209, 0. To read out the position of encoder 1 use GAP 209, 1 and to read out the position of encoder 2 use GAP 209, 2.

The position values can also be changed using SAP commands. SAP 209, 0, &lt;n&gt; will change the value of encoder 0 to &lt;n&gt;. The same can be done with encoder 1 and 2.

## 5.6.2 Setting a pre-scaler for an encoder

To change the pre-scaler value of an encoder, axis parameter #210 is used. Please note that the pre-scaler values can only be set and not read back or stored to EEPROM (it has to be initialized after every power down). To change the pre-scaler of encoder 0 use SAP 210, 0, &lt;p&gt;. To change the pre-scaler of encoder 1 use SAP 210, 1, &lt;p&gt; and to change the pre-scaler of encoder 2 use SAP 210, 2, &lt;p&gt;.

To select a pre-scaler, the following values can be used for &lt;p&gt;:

Table 5.4: TMCL - Pre-scaler values

| Value for <p> | Resulting pre- scaler | SAP command for motor 0 SAP 210, M0, <p> | Resulting steps per rotation for a 400 line (1600 quadrate count) encoder |
| - | - | - | - |
| 64 | 0.125 | SAP 210, M0, 64 | 200 |
| 128 | 0.25 | SAP 210, M0, 128 | 400 |
| 256 | 0.5 | SAP 210, M0, 256 | 800 |
| 512 | 1 | SAP 210, M0, 512 | 1600 |
| 800 | 1.5625 | SAP 210, M0, 800 | 2500 |
| 66144 | 1.6 | SAP 210, M0, 66144 | 2560 |
| 1024 | 2 | SAP 210, M0, 1024 | 3200 |
| 1600 | 3.125 | SAP 210, M0, 1600 | 5000 |
| 67104 | 3.2 | SAP 210, M0, 67104 | 5120 |
| 2048 | 4 | SAP 210, M0, 2048 | 6400 |
| 3200 | 6.25 | SAP 210, M0, 3200 | 10000 |
| 68672 | 6.4 | SAP 210, M0, 68672 | 10240 |
| 4096 | 8 | SAP 210, M0, 4096 | 12800 |
| 6400 | 12.5 | SAP 210, M0, 6400 | 20000 |
| 71808 | 12.8 | SAP 210, M0, 71808 | 20480 |
| 8192 | 16 | SAP 210, M0, 8192 | 25600 |
| 78432 | 25.6 | SAP 210, M0, 78432 | 40960 |
| 16384 | 32 | SAP 210, M0, 16384 | 51200 |
| 32768 | 64 | SAP 210, M0, 32768 | 102400 |

Formula for resulting steps per rotation:

StepsPerRotation = LinesOfEncoder * 4 * PreScaler There are some special functions that can also be configured using these values. To select these functions just add the following values to &lt;p&gt;:

Table 5.5: TMCL - Special function

| Add to <p> | Special function |
| - | - |
| 16 | Null channel is active high (default: null channel is active low) |
| 8 | Hold encoder value only when null channel is triggered (default: always hold encoder value) |
| 4 | Clear encoder value when null channel is triggered (default: do not clear on null channel) |
| 2 | Trigger null channel at every N signal (default: only at next N signal) |
| 1 | Add when rotating CCW, subtract when rotating CW (default: add on CW, subtract on CCW) |

Example: For a pre-scaler value of 4 with an active high null channel use a p-value of 2048+16 =2064

## 5.6.3 Stopping a motor on deviation (encoder vs. set position)

A  motor can be stopped automatically when the tolerance between encoder position register and motor position register gets too high. This happens for example when the motor is obstructed. To use this feature, the  maximum  tolerance  must  be  set.  For  this  purpose,  the  axis  parameter  #212  is  used.  Setting  the maximum tolerance to zero turns off this feature because such a low tolerance can not be used. So to set the maximum tolerance for axis #3 to 20, use the command SAP 212, 3, 20. To turn off this feature for axis #2 use SAP 212, 2, 0. When the maximum tolerance value is set to a positive value, the motor will be hard stopped if the maximum tolerance is exceeded. The maximum tolerance can also be set to a negative value. The motor will then be decelerated using the maximum acceleration value when the absolute value of this maximum tolerance is exceeded.

The maximum tolerance that can be used depends on the maximum velocity that is used. If the maximum speed is high the maximum tolerance must also be higher. If the motor is stopped even if it has not stalled the maximum tolerance value is set too low.

Before you can use this feature, first make sure that motor and encoder have the same resolution and are running  in  the  same  direction.  You  can  adapt  the  resolutions  by  changing  the  encoder  pre-scaler  or  by changing the microstep resolution.

## 5.6.4 Recovering from a deviation error

After the motor has been stopped because the maximum tolerance has been exceeded, the motor will be stopped and the display displays the number of this motor. To recover from such a situation, you first have to set the value of the motor position register and the value of the encoder position register to the same value again.

- Query the encoder value using GAP 209
- Set the motor position to this value using SAP 1

Alternatively, you can do it the other way round:

- Query the motor position register using GAP 1
- Set the encoder position register to this value using SAP 209

Another alternative would be to set both registers to some other (but the same) value.

After the motor and encoder register are set to the same value again, you can move the motor again using the normal motion commands.

## 5.6.5 Error message caused by deviation error or StallGuard

If a motor is stopped because of a deviation error or by StallGuard, the TMCM-611 module initiates an error message on the CAN bus. This error message has the ID 0x100 (like all other CAN messages sent back by the module) and consists of the following seven bytes:

Table 5.6: Deviation or StallGuard error message

| Byte | Meaning |
| - | - |
| 0 | Module address |
| 1 | Reason for the error 129: StallGuard 139: Encoder deviation |
| 2 | Always 0 |
| 3 | Always 0 |
| 4 | Always 0 |
| 5 | Always 0 |
| 6 | Number of the motor that caused the error (0..5) |

Since version 6.10 of the firmware, this error message can be switched on or off. This is controlled by bit 7 of the 'system error mask' that can be set using SGP 72, 0, &lt;n&gt;. SGP 72, 0, 128 turns on the error message and SGP 72, 0, 0 turns it off.

## 5.6.6 Grouping motors

For grouping motors, a 'group index' can be set for every motor using SAP 213. The following rules apply for the group index:

- A motor that has a group index of 0 does not belong to any group at all
- Motors that have the same group index belong to the same group
- All motors that belong to one group must be controlled by the same TMCM-611 module.

This method allows a great flexibility for grouping motors together. For example, it is possible to form two groups  of  three  motors,  or  three  groups  of  two  motors,  or  one  group  of  four  motors  or  any  other combinations.

For example, to form one group of motors 1, 3 and 5 and one group of motors 0 and 2 and motor 4 not belonging to any group, set the group indices of motor 1, 3, and 5 to 1, the group indices of motor 0 and 2 to 2 and the group index of motor 4 to 0 by issuing the following commands:

SAP 213, 1, 1

SAP 213, 3, 1

SAP 213, 5, 1

SAP 213, 0, 2

SAP 213, 2, 2

SAP 213, 4, 0

The groups are applied to the commands ROL, ROR, MST, MVP ABS and MVP REL. If one of these commands is issued for one motor that belongs to a group, all the other motors belonging to that group will also get the same command. In the current TMCL version (6.08), grouping does not apply to all the other commands. So, acceleration, velocity and other parameters have to be set separately for every motor. This might change in future versions.

The group settings also apply for deviation errors or motor stall: When a motor that belongs to a group is stopped  because  of  a  stall  or  a  deviation  error,  all  other  motors  belonging  to  this  group  will  also  be stopped.

To remove a motor from a group just set its group index to zero.

## 6 Setting up the System

To set up the system for the first time, connect one TMCM-611 module with your hardware. Install the USB2X device on your PC.

Connect the CAN (RS-485 optionally) socket of the USB2X (male Sub-D socket) to CAN of the TMCM-611.

Start  the  TMCL-IDE  that  is  supplied  on  the  CD  and  set  up  the  connection:  In  the  'Setup'  menu,  choose 'Options'. In the options dialogue, choose the 'Connection' page and do the following setups:

- Type: 'CAN (USB2X device)' or 'RS-485 (USB2X device)'
- Device: The ID of the USB2X device. There will only be one ID in the list. Select that one.
- Bitrate: 1000kBit/s (CAN), 9.6kBit/s (RS-485)
- Send ID: When the crate address is 0x0 and the slot address is 0x0, the send ID must be 1 (0x00+1).
- Receive ID: This is not used and can be set to any value.

<!-- image -->

Now you can call the 'Direct Mode' function from the 'TMCL' menu and try to move the motors using the TMCL commands in direct mode.

## 7 Putting the TMCM-611 into Operation

On  the  basis  of  a  small  example  it  is  shown  step  by  step  how  the  TMCM-611  is  set  into  operation. Experienced users could skip this chapter and proceed to chapter 8:

Example: The following application is to implement with the TMCL-IDE Software development environment in the TMCM-611 module.

A  formula  how  'speed'  is  converted  into  a  physical  unit  like  rotations  per  seconds  can  be  found  in  8.1 Calculation: Velocity and Acceleration vs. Microstep- and Fullstep-Frequency

- Turn Motor 0 left with speed 500
- Turn Motor 1 right with speed 500
- Turn Motor 2 with speed 500, acceleration 5 and move between position +10000 and -10000.

Step 1:

Connect the CAN or RS-485 Interface as specified in 3.3.9.

Step 2: Connect the motors as specified in 3.3.6.

Step 3: Connect the power supply.

Step 4: Switch on the power supply. An on-board LED should starting to flash. This indicates the correct configuration of the microcontroller.

Step 5:

Start  the  TMCL-IDE  Software  development  environment.  Type  in  the  following  TMCL programme:

A description for the TMCL commands can be found in Appendix A.

```
//A simple example for using TMCL and TMCL-IDE ROL 0, 500 //Rotate motor 0 with speed 500 WAIT TICKS, 0, 500 MST 0 ROR 1, 250 //Rotate motor 1 with 250 WAIT TICKS, 0, 500 MST 1 SAP 4, 2, 500 //Set max. Velocity SAP 5, 2, 50 //Set max. Acceleration Loop:   MVP ABS, 2, 10000 //Move to Position 10000 WAIT POS, 2, 0 //Wait until position reached MVP ABS, 2, -10000 //Move to Position -10000 WAIT POS, 2, 0 //Wait until position reached JA Loop //Infinite Loop
```

Step 6: Click on Icon ' Assemble ' to convert the TMCL into machine code. Then download the program to the TMCM-611 module via the Icon 'Download'.

Step 7:

Press Icon 'Run'. The desired program will be executed.

The  program  is  stored  to  the  EEPROM  of  the  microcontroller.  If  the  TMCL  autostart  option  in  'Configure Module' tab 'Other' is activated the program will be executed at each power on.

A documentation about the TMCL operations can be found in the TMCL reference manual. The next chapter discusses additional operations to turn the TMCM-611 into a high performance motion control system.

## 8 TMCM-611 Operational Description

## 8.1 Calculation:  Velocity  and  Acceleration  vs.  Microstep-  and Fullstep-Frequency

The  values  of  the  parameters,  sent  to  the  TMC428  do  not  have  typical  motor  values,  like  rotations  per second  as  velocity.  But  these  values  can  be  calculated  from  the  TMC428-parameters,  as  shown  in  this document. The parameters for the TMC428 are:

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

To calculate the fullstep-frequency from the microstep-frequency, the microstep-frequency must be divided by the number of microsteps per fullstep.

<!-- formula-not-decoded -->

The change in the pulse rate per time unit (pulse frequency  change per second  - the acceleration a )  is given by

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

## 9 TMCL

Like  most  of  the  other  Trinamic  motion  control  modules,  the  TMCM-611  is  also  equipped  with  TMCL,  the Trinamic Motion Control Language. The TMCL language in this unit has been extended so that six motors can be controlled with the normal TMCL commands. With a few exceptions, all commands work as described in the  'TMCL  Reference  and  Programming  Manual'.  The  main  difference  is  that  the  range  of  the  'Motor' parameter has been extended to six motors: its range is now 0..5 so that all commands that need a motor number can address all six motors. All axis parameters can be set independently for each motor.

TMCL, the TRINAMIC Motion Control Language, is described in a separate documentation, the TMCL Reference and  Programming  Manual.  This  manual  is  provided  on  the  TMC  TechLib  CD  and  on  the  web  site  of TRINAMIC: www.trinamic.com. Please refer to these sources for updated data sheets and application notes.

The TMC TechLib CD-ROM including data sheets, application notes, schematics of evaluation boards, software of evaluation boards, source code examples, parameter calculation spreadsheets, tools, and more is available from TRINAMIC by request and comes with each module.

## 9.1 Differences in TMCL commands

There are only two commands that are slightly different on the TMCM-611 module. They are as follows:

## 9.1.1 MVP COORD

The MVP ABS and the MVP REL commands are the same as with the other modules. With the MVP COORD command the meaning of the 'Motor' parameter is different:

- Moving only one motor: set the 'Motor' parameter to the motor number (0..5).
- Moving multiple motors without interpolation: Set bit 7 of the 'Motor' parameter. Now the bits 0..5 of the 'Motor' parameter define which motors are to be started. Each of these bits stands for one motor.
- Moving multiple motors using interpolation: Set bit 6 of the 'Motor' parameter. Now the bits 0..5 of the 'Motor' parameter define which motors are to be started. Each of these bits stands for  one  motor.  It  is  not  possible  to  use  more  than  three  motors  in  one  interpolated  move. However  it  is  possible  to  start  one  group  of  max.  three  motors  right  after  starting  an interpolation on a different group of max. three motors.

So, to start a motion of a group of motors with only one commands, the following things must be done:

- Program the target positions using SCO commands
- If necessary, set the velocity and acceleration for the motors
- Issue a MVP COORD command to start the motion

Example: Move axis 0, 1 and 2 to some positions using interpolation:

SCO 0, 0, 10000

SCO 0, 1, 20000

SCO 0, 2, 15000

MVP COORD, $47, 0

Warning: Interpolation  is  not  available  in  firmware  versions  prior  to  6.31.  If  necessary,  get  the  latest firmware file from the Trinamic website and upgrade your module.

## 9.1.2 WAIT RFS

Waiting  for  the  reference  search  of  multiple  motors  with  the  WAIT  RFS  command  is  not  supported.  The range of the 'motor' parameter is 0..5 (for the six motors). To wait for multiple reference searches, just use one WAIT RFS command for each motor.

## 10 Revision History

## 10.1 Documentation Revision

Table 10.1: Documentation Revisions

| Version | Date | Author | Description |
| - | - | - | - |
| 1.00 | 17-Aug-2005 | OK | Initial version |
| 1.01 | 19-Aug-2005 | OK | Grouping features added |
| 1.02 | 21-Sep-2005 | OK | Error corrections (encoder, stop switches) |
| 1.03 | 22-Sep-2005 | OK | Encoder pre-scaler values corrected |
| 1.04 | 4-Oct-2005 | OK | Firmware changes (V6.10) added |
| 1.10 | 29-Nov-2006 | HC | Major Revision |
| 1.11 | 6-Dec-2006 | HC | Corrected motor connector graphics |
| 1.12 | 20-Jun-2007 | HC | Added chapter 5.5 Microstep Resolution |
| 1.13 | 16-May-08 | OK | Interpolation function added |

## 10.2 Firmware Revision

Table 10.2: Firmware Revisions

| Version | Comment | Description |
| - | - | - |
| 6.22 | Initial Release | Please refer to TMCL documentation |
| 6.31 |  | Also provides the interpolation functions |