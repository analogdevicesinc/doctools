<!-- lastmod 2025-09-05 -->
## MONOPACK Manual

Version: 2.29 October 1 st , 2004

<!-- image -->

Sternstraße 67 D - 20357 Hamburg, Germany Phone +49-40-51 48 06 - 0 FAX: +49-40-51 48 06 - 60 http://www.trinamic.com

## Version

| Version | Date | Author | Remarks |
| - | - | - | - |
| 2.25 | 2002-07-19 | OK | New features of firmware V2.09 added |
| 2.26 | 2002-07-23 | OK | Additional hints added |
| 2.28 | 2003-08-11 | OK | Application note added |
| 2.29 | 1-Oct-04 | OK | Font changed |

## Table of Contents

Introduction ........................................................................................................................................................... 4

| 1 Introduction ...........................................................................................................................................................4 | 1 Introduction ...........................................................................................................................................................4 | 1 Introduction ...........................................................................................................................................................4 |
| - | - | - |
| 1.1 | Brief Description.............................................................................................................................................4 |  |
| 1.2 | Technical Data...............................................................................................................................................4 |  |
| 2 Connecting the Monopack ....................................................................................................................................5 | 2 Connecting the Monopack ....................................................................................................................................5 | 2 Connecting the Monopack ....................................................................................................................................5 |
| 2.1 | Pin Assignments ............................................................................................................................................5 |  |
| 2.2 | Connecting the Motor ....................................................................................................................................5 |  |
| 2.3 | Stop Switches and Reference Switches........................................................................................................6 |  |
| 2.3.1 Linear vs. Circular Drives...........................................................................................................................6 | 2.3.1 Linear vs. Circular Drives...........................................................................................................................6 |  |
| 2.4 | Incremental Encoder......................................................................................................................................6 |  |
| 2.5 | Power Supply.................................................................................................................................................6 |  |
| 2.6 | The 25 pin Sub-D Socket and the DIP Switch...............................................................................................6 |  |
| 2.6.1 CAN and RS485 Interface..........................................................................................................................7 | 2.6.1 CAN and RS485 Interface..........................................................................................................................7 |  |
| 2.6.2 The Step/Direction Interface ......................................................................................................................7 | 2.6.2 The Step/Direction Interface ......................................................................................................................7 |  |
| 2.6.3 The Alarm Input..........................................................................................................................................7 | 2.6.3 The Alarm Input..........................................................................................................................................7 |  |
| 2.6.4 The Alarm Output.......................................................................................................................................7 | 2.6.4 The Alarm Output.......................................................................................................................................7 |  |
| 2.6.5 The Incremental Encoder Output...............................................................................................................7 | 2.6.5 The Incremental Encoder Output...............................................................................................................7 |  |
| 2.6.6 The Stop Switch Outputs ...........................................................................................................................7 | 2.6.6 The Stop Switch Outputs ...........................................................................................................................7 |  |
| 2.7 The hexadecimal Switch................................................................................................................................7 | 2.7 The hexadecimal Switch................................................................................................................................7 |  |
| 3 | Controlling the Monopack .....................................................................................................................................8 | Controlling the Monopack .....................................................................................................................................8 |
| 3.1 | Step/Direction Mode | ......................................................................................................................................8 |
| 3.2 | Command Mode | ............................................................................................................................................8 |
| 3.2.1 Format of the Data Telegrams...................................................................................................................8 | 3.2.1 Format of the Data Telegrams...................................................................................................................8 |  |
| 3.2.2 Unit Addresses...........................................................................................................................................8 | 3.2.2 Unit Addresses...........................................................................................................................................8 |  |
| 3.2.3 | Parameter Storage.....................................................................................................................................8 |  |
| 4 Command Reference............................................................................................................................................9 | 4 Command Reference............................................................................................................................................9 |  |
| 4.1 | Parameter Storage Control............................................................................................................................9 |  |
| 4.2 | Motor Parameters ..........................................................................................................................................9 |  |
| 4.2.1 Current Control ($11) .................................................................................................................................9 | 4.2.1 Current Control ($11) .................................................................................................................................9 |  |
| 4.2.2 Get Current Control Settings ($53) ............................................................................................................9 | 4.2.2 Get Current Control Settings ($53) ............................................................................................................9 |  |
| 4.2.3 Frequency Range ($12) ...........................................................................................................................10 | 4.2.3 Frequency Range ($12) ...........................................................................................................................10 |  |
| 4.2.4 Microstep Resolution and Waveform ($17)..............................................................................................10 | 4.2.4 Microstep Resolution and Waveform ($17)..............................................................................................10 |  |
| 4.3 Driving..........................................................................................................................................................10 | 4.3 Driving..........................................................................................................................................................10 |  |
| 4.3.1 About the Parameters ..............................................................................................................................10 | 4.3.1 About the Parameters ..............................................................................................................................10 |  |
| 4.3.2 Velocity and Maximum Acceleration ($14)...............................................................................................11 | 4.3.2 Velocity and Maximum Acceleration ($14)...............................................................................................11 |  |
| 4.3.3 Bow Value ($63).......................................................................................................................................11 | 4.3.3 Bow Value ($63).......................................................................................................................................11 |  |
| 4.3.4 Get Acceleration and Velocity Settings ($52) ..........................................................................................11 | 4.3.4 Get Acceleration and Velocity Settings ($52) ..........................................................................................11 |  |
| 4.3.5 Get actual Position ($20)..........................................................................................................................11 | 4.3.5 Get actual Position ($20)..........................................................................................................................11 |  |
| 4.3.6 Get actual Acceleration and Velocity ($21)..............................................................................................12 | 4.3.6 Get actual Acceleration and Velocity ($21)..............................................................................................12 |  |
| 4.3.7 Drive a Ramp ($23)..................................................................................................................................12 | 4.3.7 Drive a Ramp ($23)..................................................................................................................................12 |  |
| 4.3.8 Constant Rotation ($25)...........................................................................................................................12 | 4.3.8 Constant Rotation ($25)...........................................................................................................................12 |  |
| 4.3.9 Reset Position ($27).................................................................................................................................12 | 4.3.9 Reset Position ($27).................................................................................................................................12 |  |
| 4.3.10 Soft Stop ($2A) .....................................................................................................................................12 | 4.3.10 Soft Stop ($2A) .....................................................................................................................................12 |  |

5

6

7

| 4.3.11 | 4.3.11 | Emergency Stop ($2B)......................................................................................................................... 13 |
| - | - | - |
| 4.4 Stop and Reference Switches ..................................................................................................................... | 4.4 Stop and Reference Switches ..................................................................................................................... | 13 |
| 4.4.1 Switch Mode ($54)................................................................................................................................... | 4.4.1 Switch Mode ($54)................................................................................................................................... | 13 |
| 4.4.2 Deceleration at Stop Switches ($57) ....................................................................................................... | 4.4.2 Deceleration at Stop Switches ($57) ....................................................................................................... | 13 |
| 4.4.3 Reference Search ($22)........................................................................................................................... | 4.4.3 Reference Search ($22)........................................................................................................................... | 13 |
| 4.4.4 Reference Search Velocity ($16)............................................................................................................. | 4.4.4 Reference Search Velocity ($16)............................................................................................................. | 14 |
| 4.4.5 Travel Check Tolerance ($59) ................................................................................................................. | 4.4.5 Travel Check Tolerance ($59) ................................................................................................................. | 14 |
| 4.4.6 Number of Microsteps per Revolution ($15)............................................................................................ | 4.4.6 Number of Microsteps per Revolution ($15)............................................................................................ | 14 |
| 4.4.7 Get the State of the Stop Switches ($30) ................................................................................................ | 4.4.7 Get the State of the Stop Switches ($30) ................................................................................................ | 14 |
| 4.5 Incremental Encoder ................................................................................................................................... | 4.5 Incremental Encoder ................................................................................................................................... | 15 |
|  |  | 15 |
| 4.5.1 About Incremental Encoders ................................................................................................................... | 4.5.1 About Incremental Encoders ................................................................................................................... |  |
| 4.5.2 Encoder Configuration ($70).................................................................................................................... 4.5.3 Encoder Counter ($71) | 4.5.2 Encoder Configuration ($70).................................................................................................................... 4.5.3 Encoder Counter ($71) | 15 ............................................................................................................................ 16 |
| 4.5.4 Encoder Holding Register ($72) .............................................................................................................. | 4.5.4 Encoder Holding Register ($72) .............................................................................................................. | 16 |
|  |  | .............................................................................................................................. 16 |
| 4.5.5 Deviation Alarm ($73) 4.5.6 Configure Automatic Position Correction ($58) ....................................................................................... | 4.5.5 Deviation Alarm ($73) 4.5.6 Configure Automatic Position Correction ($58) ....................................................................................... | 16 |
| 4.5.7 PID Controller Configuration ($6A, $6B, $6C, $6D, $6F)........................................................................ | 4.5.7 PID Controller Configuration ($6A, $6B, $6C, $6D, $6F)........................................................................ | 17 |
| 4.6 Alarms and Errors........................................................................................................................................ | 4.6 Alarms and Errors........................................................................................................................................ | 17 |
| 4.6.1 Alarm Mode ($51) .................................................................................................................................... | 4.6.1 Alarm Mode ($51) .................................................................................................................................... | 17 |
| 4.6.2 Reset Alarm Output ($74)........................................................................................................................ | 4.6.2 Reset Alarm Output ($74)........................................................................................................................ | 17 |
| 4.7 Other Settings.............................................................................................................................................. | 4.7 Other Settings.............................................................................................................................................. | 18 |
| 4.7.1 Enter Step/Direction Mode ($50) ............................................................................................................. | 4.7.1 Enter Step/Direction Mode ($50) ............................................................................................................. | 18 |
| 4.7.2 Set CAN receive ID and RS485 ID ($55)................................................................................................. | 4.7.2 Set CAN receive ID and RS485 ID ($55)................................................................................................. | 18 |
| 4.7.3 Set CAN send ID ($56) ............................................................................................................................ | 4.7.3 Set CAN send ID ($56) ............................................................................................................................ | 18 |
| 4.7.4 Set CAN Baud Rate ($C0)....................................................................................................................... | 4.7.4 Set CAN Baud Rate ($C0)....................................................................................................................... | 18 |
| 4.7.5 Get Version Number ($43)....................................................................................................................... | 4.7.5 Get Version Number ($43)....................................................................................................................... | 19 |
| 4.7.6 Hardware Reset ($CC) ............................................................................................................................ | 4.7.6 Hardware Reset ($CC) ............................................................................................................................ | 19 |
| 4.8 | Factory Default Settings ($DD).................................................................................................................... | 19 |
| The | Monopack PC Software............................................................................................................................... | 20 |
| Using the Program.................................................................................................................................................. |  | 20 Notes................................................................................................................................................ 21 |
| Application 6.1 Making a simple RS232 to RS485 | Setting the Maximum Current...................................................................................................................... | Converter.............................................................................................. 21 21 |
| 6.2 6.3 | Using the 'ic485-lp-1F' RS232 to RS485 Converter................................................................................... | 22 |
| 6.4 | Choosing Plugs for the Monopack .............................................................................................................. | 22 |
|  | Certificate of Conformity ..................................................................................................................................... | 23 |

Trinamic Motion Control GmbH &amp; Co KG, Germany 2001 - 2004

All rights reserved. No part of the contents of this book may be reproduced or transmitted in any form or by any means  without  the  written  permission  of  the  publisher.  Information  given  in  this  data-sheet  is  believed  to  be accurate  and  reliable.  However  no  responsibility  is  assumed  for  the  consequences  of  its  use  nor  for  any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

<!-- image -->

## 1 Introduction

## 1.1  Brief Description

The Monopack is an intelligent easy-to-use stepper motor driver for two-phase bipolar stepper motors with up to 2.5  A  coil  current.  It  can  be  controlled  via  CAN  bus,  an  RS485  interface  or  a  Step/Direction  interface.  The Monopack can do up to 406 microsteps and needs a power supply of 16-40 Volts.

A Windows 95/98/ME/NT/2000 based PC software is supplied to explore the possibilities of the Monopack. To use this  software,  an  RS485  adapter  is  needed  where  the  data  direction  is  controlled  by  the  RTS  line  of  the  PC's RS232 interface.

## 1.2  Technical Data

/G20

/G20

/G20

/G20

/G20

/G20

/G20

/G20

/G20

- Ramp profile:

S-curve, controlled by a TMC 453

- Step type:

Microstepping resolution from 1 to 64 or 100.8,  202.125 or 406.5

- Interfaces:

- RS485:

19200 baud, 8 data bits, 1 stop bit, no parity bit, optional 100 Ohms termination

- CAN:

CAN 2.0B, 125, 250, 500 kBit/s or 1Mbit/s, optional 100 Ohms termination

- Step/Direction:

Differential interface

- Power supply:

7V - 40 V DC

- Motor current:

Maximum 2500 mA peak coil current

- Motor type:

Bipolar 2-phase stepper motor

- Encoder type:

Two channel incremental encoder with optional zero channel and 5V outputs

- Inputs:

Two stop switches (left and right), one reference switch, one differential alarm input

- Outputs: Null)

One  differential  alarm  output,  one  differential  encoder  output  (channel  A,  B  and

/G20

- Temperature range:

/G20

- Dimensions:

/G20

- Electrical data of the differential inputs:

/G20

- ·

/G20

- Common-mode input voltage: -7V to +12V

±6V

- Electrical data of the differential outputs:
- Differential input voltage:

/G20

- Differential output voltage: 1.7V

0-70°C

162mm x 131mm x 44 mm

/G20

/G20

/G20

/G20

## 2 Connecting the Monopack

## 2.1  Pin Assignments

The connectors of the Monopack and their pin assignments are shown in Figure 2.1.

Figure 2.1: Connectors and pin assignments

<!-- image -->

## 2.2  Connecting the Motor

Connect one phase coil to the 'A1' and 'A2' connectors and the other phase coil to the 'B1' and 'B2' connectors. Attention: Do not connect or disconnect the motor while the Monopack is powered on as this could damage the power drivers!

When using the stop switches, the motor must be connected so that the traveller moves towards the stop switch connected to the 'Stop Switch R' input when the velocity is positive and towards the stop switch connected to the 'Stop Switch L' input when the velocity is negative. Change the polarity of one of the coils if this should not be the case. Otherwise, some functions of the Monopack can not operate correctly (especially the stop switches and the reference search algorithm).

<!-- image -->

## 2.3  Stop Switches and Reference Switches

For stop and reference switches, only openers can be used. The stop and reference switch inputs can be used in different ways:

/G20

- Two stop switches and a separate reference switch: Connect the left stop switch to the 'Stop Switch L' input and the right stop switch to the 'Stop Switch R' input. Connect the reference switch to the 'Ref IN' input.

/G20

- One stop switch and a separate reference switch: Connect the stop switch to the desired stop switch input and the other stop switch input permanently to ground.

/G20

- Combining  the reference switch with one stop switch: Connect one switch to the reference switch input and to  the  desired  stop  switch  input,  as  shown  in  Figure  2.1.  If  only  one  stop  switch  is  to  be  used connect the other stop switch input to ground.

## 2.3.1 Linear vs. Circular Drives

In a linear drive (Figure 2.2), the traveller moves between two end points. It is not necessarily driven by a linear stepper motor. In most cases, stop switches are used at the end points, and also a reference switch is used for finding the reference point. The reference switch can also be combined with one of the end switches (as shown in Figure 2.1).

Figure 2.2: A linear drive

<!-- image -->

In a circular drive (Figure 2.3), the traveller moves around. There are no end points, and for that reason there are also no stop switches. So the stop switch inputs are disabled in circular mode. A reference switch can be used for finding the reference point.

Figure 2.3: A circular drive

<!-- image -->

## 2.4  Incremental Encoder

Connect the two channels of the incremental encoder to the inputs 'A' and 'B'. An optional null channel can be connected to the 'N' input. The incremental encoder connector also provides a 5V power supply.

## 2.5  Power Supply

The voltage should be between 16 and 40 Volts to operate and must not exceed 45V. When using a regulated power supply, set the current limit higher than the maximum motor current.

## 2.6  The 25 pin Sub-D Socket and the DIP Switch

This socket contains the RS485 interface, the CAN interface, the STEP/DIRECTION interface and the alarm input and output. The signals of the incremental encoder input and the stop switch inputs are output here as differential signals. The following subsections describe those interfaces.

## 2.6.1 CAN and RS485 Interface

For  the  CAN  and  the  RS485  interface,  the  same  pins  are  used.  So  the  interface  which  shall  be  used  must  be selected via the DIP switches:

/G20

- To use the CAN interface, set switch 1 and 2 to ON and switch 3 and 4 to OFF position.

/G20

The termination of both interfaces (120 Ohms) can be switched on and off with switch 6. Switch 5 is not used. Attention :  Changing  between  RS485  and  CAN  interface  requires  a  hardware  reset  (by  powering  off  for  a  short time).

- To use the RS485 interface, set switch 1 and 2 to OFF and switch 3 and 4 to ON position.

## 2.6.2 The Step/Direction Interface

The Step/Direction interface uses differential signals. After powering on, the Monopack is in Step/Direction mode so that the Step/Direction interface is usable. After getting the first RS485 or CAN command the Monopack leaves the Step/Direction mode and enters the command mode where the Step/Direction interface can not be used. It is possible to switch back to Step/Direction mode by a command.

The motor current control inputs MC0 and MC1 also belong to the Step/Direction interface. Using these inputs, the motor current can be controlled by hardware in three steps (please see also section 4.2.1 and section 6.2):

| MC0 | MC1 | Motor current |
| - | - | - |
| 0 | 0 | 1/3 of configured maximum current |
| 1 | 0 | 2/3 of configured maximum current |
| 0 | 1 | 2/3 of configured maximum current |
| 1 | 1 | Configured maximum current |

## 2.6.3 The Alarm Input

The alarm input is a differential input which can be used to stop the motor in case of emergency. To connect a key to this input, simply connect it between AlarmIN+ and +5V (from the incremental encoder connector) and connect the AlarmIN- input to ground.

## 2.6.4 The Alarm Output

This differential output is set high in case of an alarm or error condition. Alarm and error conditions can be cleared by command $74 (s. 4.6.2).

## 2.6.5 The Incremental Encoder Output

The incremental encoder outputs (EnchA+/-, EnchB+/-, EnchN+/-) provide the encoder signals from the encoder input (s. 2.4) converted to differential signals.

## 2.6.6 The Stop Switch Outputs

The stop switch outputs (StopL+/- and StopR+/-) provide the signals from the stop switch inputs (s. 2.3) converted to differential signals.

## 2.7  The hexadecimal Switch

This switch is used to set the LSN of the CAN receive identifier and the RS485 address. If the switch is set to zero, the CAN receive identifier and the RS485 address will be reset to 1 and the CAN send identifier will be reset to 2 (please  see  also  section  3.2.2,  4.7.2  and  4.7.3).  The  position  of  the  hexadecimal  switch  is  only  read  after  a hardware reset. So it is required to power off the unit when changing the hexadecimal switch setting.

<!-- image -->

## 3 Controlling the Monopack

## 3.1  Step/Direction Mode

Right after powering on, the device works as a step/direction power module. After getting the first command via the RS485 or the CAN interface, it switches from step/direction mode to command mode. It is possible to switch back to step/direction mode using command $50.

## 3.2  Command Mode

In  the  command  mode  the  Monopack  expects  data  telegram  via  the  RS485  or  the  CAN  interface.  With  those interfaces the following parameters can be used:

| RS485 interface | 19200 baud 8 data bits, no parity bit, 1 stop bit |
| - | - |
| CAN interface | 125, 250, 500 or 1000 kbit/s Default: 250 kbit/s |

## 3.2.1 Format of the Data Telegrams

Every data telegram consists of one command byte and seven parameter bytes. Unused parameter bytes must be set to zero. It is not allowed to leave out unused parameter bytes. In RS485 mode, every data telegram is preceded by an address byte which contains the RS485 address of the unit. In CAN mode the identifier field of the CAN telegram is used to address the unit. So the format of every Monopack data telegram is as follows:

| Address (in RS485 mode only) | Command | P0 | P1 | P2 | P3 | P4 | P5 | P6 |
| - | - | - | - | - | - | - | - | - |

Some commands also send back a data telegram of the same format as answer.

## 3.2.2 Unit Addresses

In  RS485  mode,  the  LSN  of  the  address  can  be  set  by  the  hexadecimal  switch.  The  MSN  can  be  set  using command $55 (s. 4.7.2).

In CAN mode, the LSN of the CAN receive ID is set by the hexadecimal switch. The rest of the CAN receive ID can be set using command $55. The CAN send ID is set using command $56 (s. 4.7.3).

The CAN baud rate can be set using command $C0 (s. 4.7.4).

If the hexadecimal switch is set to zero the RS485 address and the CAN receive ID will be reset to 1. The CAN send ID will be reset to 2.

## 3.2.3 Parameter Storage

Most of the parameters which can be set by the commands can be stored in an EEPROM. This makes it possible that the Monopack is configured only once and can then be used without having to reconfigure it every time it is powered  on  again.  In  firmware  versions  prior  to  2.05,  the  EEPROM  values  are  always  changed  whenever  a parameter changing command is given. From version 2.05 on, this can be controlled, so that parameters can also be changed temporarily without affecting the values stored in the EEPROM and the parameters can also be read back. These features are controlled by the P0 byte of the command. Please see section 4.1 for further explanation.

## 4 Command Reference

In  the  description  of  the  commands,  hexadecimal  values  are  marked  with  a  leading  '$'  sign.  Numbers  which occupy more than one byte are stored with least significant byte first and are marked with a '#' sign.

## 4.1  Parameter Storage Control

As described in section 3.2.3 it can be controlled whether parameters are to be stored in the EERPOM or not, and parameters can also be read back. This is done using the P0 parameter. The meaning of this parameter is as follows:

| P0 byte | Function |
| - | - |
| 0 | Set value and store the new value in the EEPROM |
| 1 | Set value, but do not alter the EEPROM |
| 2 | Read the value from the EEPROM |
| 3 | Read the actual value |

Whenever a parameter is read, a data telegram of the same format as the command is sent back.

## 4.2  Motor Parameters

## 4.2.1 Current Control ($11)

Set up the motor current control. The current is separately controlled for the standby phase (v=0), the acceleration phase and the constant velocity phase.

For step/direction mode, set all values to the desired maximum current and use the current control inputs to control the current by hardware. With MC0 and MC1 inputs high, a 0 results in 0 mA and 255 in 2550 mA motor current.

The current is 2/3 of this value when one of the current control inputs is low and 1/3 when both are low

To set the inputs, you can tie the negative MCx- inputs to GND and use the encoder supply or - via two diodes AlarmOut+ and AlarmOut-, to give a positive voltage for the MCx+ inputs, if you do not have external 5V voltage available. You can also use the +5V incremental encoder supply output. Please see also section 6.2.

| CMD | $11 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Standby current (motor standing still) (0..255) |
| P2 | Active current (motor rotating with constant velocity) (0..255) |
| P3 | Acceleration phase current (0..255) |

## 4.2.2 Get Current Control Settings ($53)

Get the current control settings from the internal EEPROM (as set up using command $11).

| CMD | $53 |
| - | - |
| P0 | 0 |

| Answer | Answer |
| - | - |
| CMD | $53 |
| P0 | 0 |
| P1 | Standby current |
| P2 | Active current |
| P3 | Acceleration current |

<!-- image -->

## 4.2.3 Frequency Range ($12)

Set the frequency range for all ramp operations. The following formula defines the microstep frequency. Fclk is the clock frequency of the device, which is 16MHz.

<!-- formula-not-decoded -->

| CMD | $12 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | pre-divider value (f) (0..15) |

## 4.2.4 Microstep Resolution and Waveform ($17)

This command allows setting the microstep resolution and the waveform which is used to generate the microsteps.

The number of microsteps can either be set between 1 and 64 or to 65, 66 or 67. Setting it to 65, 66 or 67 results in the following numbers of microsteps:

| Parameter | Resolution |
| - | - |
| 65 | 100.8 |
| 66 | 202.125 |
| 67 | 406.5 |

The second parameter controls the waveform. It is a sine wave when set to zero, a triangular wave when set to 1.0 and a trapezoid wave when set to +1.0. Please note that the waveform can only be set when the microstep resolution is set to a value between 1 and 64. If other microstep resolutions are used, the waveform parameter will be ignored and a sine wave will be used.

| CMD | $17 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Microstep resolution (1..64 or 65, 66, 67) |
| P1 | Waveform (-1..+1)*127 (signed byte) (-127 (0x81) means -1.0, +127 (0x7F) means +1.0) |

## 4.3  Driving

## 4.3.1 About the Parameters

Driving is controlled by the bow, acceleration, velocity and pre-divider parameters. See section 4.2.3 for calculating the step frequency for a given velocity. When driving linear ramps by using command $25 (s. 4.3.8), the microstep acceleration rate can be calculated as follows:

<!-- formula-not-decoded -->

```
clk f clk is 16MHz f is the pre-divider setting (s. 4.2.3) a max is the acceleration setting (to be set up using command $14)
```

Command $23 (s. 4.3.7) uses S-shaped ramps. With these ramps, the bow parameter is used: a high bow value increases the positioning speed, while a low bow value smoothens the acceleration ramp. The duration of the bow phase can be calculated as follows (compare to the acceleration and velocity formula):

<!-- formula-not-decoded -->

The following limitations apply: Do not set the bow higher than about 20 times the acceleration, and do not set the acceleration higher than about 20 times the minimum required velocity value.

## 4.3.2 Velocity and Maximum Acceleration ($14)

Set the  acceleration and the maximum velocity.

| CMD | $14 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1,P2 | Maximum Acceleration (1..8191) # |
| P3,P4 | Maximum Velocity (1..8191) # |

## 4.3.3 Bow Value ($63)

Set the bow value for the ramp generation. This value must not be set to zero.

| CMD | $63 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1,P2 | Bow (1..8191)# |

## 4.3.4 Get Acceleration and Velocity Settings ($52)

Get the acceleration and velocity settings from the internal EEPROM.

| CMD | $52 |
| - | - |
| P0 | 0 |

| Answer | Answer |
| - | - |
| CMD | $52 |
| P0 | 0 |
| P1,P2 | Maximum Acceleration # |
| P3,P4 | Reference Search Velocity # |
| P5,P6 | Maximum Velocity # |

## 4.3.5 Get actual Position ($20)

Get the actual position of the motor.

| CMD | $20 |
| - | - |
| P0 | 0 |

| Answer |  |
| - | - |
| CMD | $20 |
| P0 | 0 |
| P1 - P4 | Actual position (signed 24 bit)# |

<!-- image -->

## 4.3.6 Get actual Acceleration and Velocity ($21)

Get the actual acceleration and velocity of the motor and if a reference search is just being executed. Please note that during a reference search or an automatic position correction, the returned acceleration and velocity values are invalid.

| CMD | $21 |
| - | - |
| P0 | 0 |

| Answer | Answer |
| - | - |
| CMD | $21 |
| P0 | 0 |
| P1,P2 | Velocity (signed 12 bit)# |
| P3,P4 | Acceleration (signed 12 bit)# |
| P5 | 0 - reference search not active 1 - reference search active (acc./vel. values are invalid!) |
| P6 | 0 - automatic correction not active 1 - automatic correction active (acc./vel. values are invalid!) |

## 4.3.7 Drive a Ramp ($23)

Drive an S-shaped ramp to the given position. The maximum acceleration, maximum velocity and bow settings (s. 4.3.1, 4.3.3) are used. If this command is given while a ramp is active, it will be queued and executed after the currently active ramp has terminated.

| CMD | $23 |
| - | - |
| P0 | 0 |
| P1 - P4 | Position (32 bit signed long) # (-8388608..+16777215) |

## 4.3.8 Constant Rotation ($25)

Constant rotation  of  the  motor  using  the  given  velocity.  The  maximum  acceleration  setting  (s.  4.3.1)  is  used  to accelerate or to decelerate the motor.

| CMD | $25 |
| - | - |
| P0 |  |
| P1,P2 | Velocity (-8191..8191)# |

## 4.3.9 Reset Position ($27)

Set the position counter and the encoder counter to zero. If the PID controller is switched on you will have to turn it off before using this command (s. 4.5.7, command $6F).

| CMD | $27 |
| - | - |
| P0 | 0 |

## 4.3.10  Soft Stop ($2A)

Terminate a ramp and stop the motor softly. The maximum acceleration (s. 4.3.1) parameter is used to decelerate the motor.

| CMD | $2A |
| - | - |
| P0 | 0 |

## 4.3.11  Emergency Stop ($2B)

Stop the motor immediately. This command has the same functionality as setting the external alarm input high.

| CMD | $2B |
| - | - |
| P0 | 0 |

## 4.4  Stop and Reference Switches

## 4.4.1 Switch Mode ($54)

P2  defines  if  the  reference  switch  is  also  used  as  an  end  switch.  The  switch  must  be  connected  to  both  the reference input and to one stop switch input then (P3 defines if the left or the right stop switch input is used for this purpose). If the reference switch is not used as a stop switch connect it to the reference input only.

P3  defines  the  direction  of  the  calibration.  Either  the  left  or  the  right  stop  switch  will  be  used  for  calibration purposes.

P4 defines the movement mode. In circular mode, only the reference switch (connected to the reference input) is used and the stop switch inputs are disabled. Also, P2 is ignored in circular mode. In linear mode, the end switch inputs are enabled and P2 is used (please see also section 2.3.1).

P6 enables the travel check function together with command $59 (travel check tolerance, 4.4.5). In this function the reference switch is also used as a travel check switch. If the travel check switch is found at a position out of the travel check tolerance, the alarm output will be set high.

| CMD | $54 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P2 | 0/1 0: separate reference and stop switches 1: stop switch also used as reference switch |
| P3 | 0/1 0: use left stop switch for calibration 1: use right stop switch for calibration |
| P4 | 0/1 0: circular movement 1: linear movement |
| P5 | 0 Reserved; always set to zero |
| P6 | 0/1 0:travel check disabled 1: use the reference switch also as a travel check switch (see also 4.4.5) |

## 4.4.2 Deceleration at Stop Switches ($57)

Set the deceleration which is used to decelerate the velocity to zero when a stop switch is reached. If this value is set to zero, a hard stop will be used (the motor stops abruptly when a stop switch is reached). If set to a value other than zero, a soft stop will be used.

| CMD | $57 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1,P2 | Deceleration (0..8191)# |

## 4.4.3 Reference Search ($22)

This command starts a reference search. During the reference search also other commands can be given and they are processed. Especially use the command $21 to see if the reference search has already finished. Any driving command will abort the reference search.

Attention: The motor has to be connected correctly to make this command work correctly (s. 2.2)!

The behaviour of the reference search depends on the switch mode setting (command $54, s. 4.4.1) and is as follows:

<!-- image -->

/G20

- Circular mode: The reference switch (connected to the reference switch input) is searched at first from one and then form the other side. The zero position is then set to the middle of the reference switch.

/G20

- Linear mode:

/G20

- Reference switch is also end switch: A move into the reference switch and then out of the reference switch is executed. The zero position is then set to the beginning of the switch.

/G20

- Separate  reference  switch  and  end  switch:  First,  the  left  or  the  right  stop  switch  (as  configured)  is searched. After that, the reference switch is searched at first from one, then from the other side. The zero position is then set to the middle of the reference switch.

| CMD | $22 |
| - | - |
| P0 | 0 |

## 4.4.4 Reference Search Velocity ($16)

Set the velocity which is used for reference searches.

| CMD | $16 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1,P2 | Velocity (1..8191) # |

## 4.4.5 Travel Check Tolerance ($59)

Set the tolerance of the travel check (see also command $54, section 4.4.1). The travel checking can be enabled or disabled using command $54. If the travel check (reference switch) is found out of the travel check tolerance the alarm output will be set high.

| CMD | $59 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Tolerance |

## 4.4.6 Number of Microsteps per Revolution ($15)

Set the number of microsteps per revolution. This is needed for travel checking in the circular movement mode. The number of microsteps per revolution can be calculated from the number of full steps per revolution multiplied by the number of microsteps set using command $17 (s. 4.2.4).

| CMD | $15 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1,P2,P3,P 4 | Microsteps per revolution (max. 16777215)# |

## 4.4.7 Get the State of the Stop Switches ($30)

This command reads out the actual state of the stop and reference switch inputs of the Monopack.

| CMD | $30 |
| - | - |
| P0 | 0 |

| Answer | Answer |
| - | - |
| CMD | $30 |
| P0 | 0 |
| P1 | State of left stop switch input (0 or 1) |
| P2 | State of right stop switch input (0 or 1) |
| P3 | State of reference switch input (0 or 1) |

## 4.5  Incremental Encoder

## 4.5.1 About Incremental Encoders

Using  an  incremental  encoder  allows  exact  position  control,  as  it  feeds  back  the  steps  of  the  motor  into  the Monopack. The Monopack can then detect deviations and can also try to correct such deviations automatically (see sections 4.5.5 and 4.5.6). If this does not solve the problems, a PID controller can also be used for highly exact positioning,  but  the  deviation  detection  and  the  automatic  position  correction  after  a  deviation  has  occurred  are much easier to use than the PID controller.

The resolution of the encoder (pulses per revolution) must match the resolution of the motor to make deviation detection and automatic position correction function correctly. If the resolutions do not match, they can be adapted by changing one or more of the following parameters:

/G20

- Microstep  resolution:  This  parameter  changes  the  resolution  of  the  motor  and  can  be  set  using command $17 (see section 4.2.4).

/G20

- Encoder pre-divider: This can be used if the resolution of the encoder is higher than the resolution of the motor. When for example the pre-divider is set to 4, only every 4 th pulse of the encoder will be used to increment or decrement the encoder counter register.

/G20

- Encoder multiplier: This can be used if the resolution of the encoder is lower than the resolution of the motor. When for example the multiplier is set to 5, every encoder pulse will increment or decrement the encoder counter register by 5.

The  encoder  pre-divider  and  multiplier  are  set  up  using  command  $70.  To  find  the  right  combination  of  the parameters you can just let the motor run for example 10000 steps (using command $23 (s. 4.3.7), with deviation detection  and  automatic  position  correction  switched  off)  and  then  watch  the  encoder  counter  register  (using command $71). Before doing that, use command $27 (s. 4.3.9) to set all position registers to zero.

## 4.5.2 Encoder Configuration ($70)

Configure the behaviour of the incremental encoder input.

| CMD | $70 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Encoder configuration. See the table below for an explanation of the configuration bits. |
| P2 | Encoder pre-divider (0..255) |
| P3,P4 | Maximum deviation between ramp position and encoder position counter (11 Bit unsigned #) |
| P5 | Encoder multiplier (0..255). (Available since firmware version 2.09.) |

## Explanation of the encoder configuration bits:

| Bit | Description |
| - | - |
| 0 | Polarity of the encoder N input (1=positive, 0=negative) |
| 1 | The next N signal clears the encoder counter register when set |
| 2 | Reserved. Always set to zero. |
| 3 | Reserved. Always set to zero. |
| 4 | Set this bit to copy the actual ramp position to the encoder counter register. The bit will be reset automatically. |
| 5 | Reserved. Always set to zero. |
| 6 | Direction of the encoder signals. 1: A->B, 0: B->A |

<!-- image -->

## 4.5.3 Encoder Counter ($71)

Get the value of the incremental encoder counter register.

| CMD | $71 |
| - | - |
| Answer | Answer |
| CMD | $71 |
| P1 | 0 |
| P2,P3,P4 | Encoder counter value (signed 24 bit #) |

## 4.5.4 Encoder Holding Register ($72)

This command has been removed in version 2.09 of the Monopack firmware.

## 4.5.5 Deviation Alarm ($73)

Enables or disables the deviation alarm. This alarm occurs when the maximum deviation is exceeded. The alarm output  will  then  be  set  high.  Set  the  maximum  deviation  using  command  $70.  The  motor  can  also  be  stopped immediately  or  softly  when  the  alarm  occurs.  Furthermore,  the  automatic  position  correction  (see  4.5.6)  can  be started n/200 sec (n=1..65535) after a deviation has been detected. In this case, the alarm output will only be set when  the  maximum  number  of  retries  for  automatic  position  correction  has  been  exceeded.  The  maximum deviation has to be set up using command $70 (s. 4.5.1) first. The automatic position correction has to be set up using command $58 (s. 4.5.6).

| CMD | $73 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | 0: disable deviation alarm 1: enable deviation alarm |
| P2 | 0: do not stop when deviation alarm occurs 1: soft stop when deviation alarm occurs 2: hard stop when deviation alarm occurs |
| P3,P4 | 0: no automatic position correction after deviation 1-65535: start automatic position correction n/200 sec after a deviation has been detected (available since firmware V2.09) |

## 4.5.6 Configure Automatic Position Correction ($58)

Configure if an automatic position correction shall be done at the end of each ramp or when a deviation has been detected. Automatic position correction can only be used in conjunction with an incremental encoder which has to be configured correctly first.

When this function is turned on, the Monopack checks if the position counter of the incremental encoder matches the desired end position at the end of every ramp (since firmware V2.09, the tolerance value defines a tolerance window around the end position). If this is not the case, the Monopack will try to correct the position of the motor using the reference search velocity. The maximum number of retries after each ramp can also be configured. The alarm output will be set high and the position correction will be aborted if this number is exceeded. This function is an easy to use alternative to the PID controller.

| CMD | $58 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | 0: automatic correction turned off 1-255: maximum number of retries for position correction after each ramp. |
| P3,P4 | end position tolerance (16 bit unsigned #) (available since firmware V2.09) |

## 4.5.7 PID Controller Configuration ($6A, $6B, $6C, $6D, $6F)

The following commands ($6A, $6B, $6C, $6D, $6F) are to be used for setting up the PID controller configuration registers of the TMC453. Please see the TMC453 manual for further explanation of the PID controller registers.

| CMD | $6A |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1,P2 | Pid_control register |
| P3,P4 | Pid_vcalc_factor register |

| CMD | $6B |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Pid_pcof register |
| P2 | Pid_p_range register |
| P3 | Pid_icof register |
| P4 | Pid_i_range register |
| P5 | Pid_dcof register |
| P6 | Pid_d_range register |

| CMD | $6C |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Pid_clip_p register |
| P2 | Pid_clip_i register |
| P3 | Pid_clip_d register |

| CMD | $6D |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | Pid_clip_int_sum register |
| P2 | Pid_clip_int_input register |
| P3,P4 | Pid_clip_sum register |

| CMD | $6F |
| - | - |
| P0 | 0 |
| P1 | 0:turn off the PID controller 1:turn on the PID controller |

## 4.6  Alarms and Errors

## 4.6.1 Alarm Mode ($51)

Set  up  the  alarm mode.  The  alarm mode determines if the motor is to be powered  off when  an  external alarm (alarm input set high) or a driver error occurs. The motor can be powered on again by resetting the alarm using command $74 (s. 4.6.2).

| CMD | $51 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 | 0: only stop motor in case of external alarm 1: stop and power off in case of external alarm |
| P2 | 0: do not stop motor in case of driver error 1: stop and power off in case of driver error |

## 4.6.2 Reset Alarm Output ($74)

Reset the alarm output and return the alarm reason as answer.

<!-- image -->

| CMD | $74 |
| - | - |
| P0 | 0 |

| Answer | Answer |
| - | - |
| CMD | $74 |
| P0 | 0 |
| P1 | Driver error (0=no/1=yes) (short circuit, overload, etc.) |
| P2 | Deviation error (0=no/1=yes) (s. 4.5.5) |
| P3 | External alarm input (0=no/1=yes) |
| P4 | Travel check tolerance error (0=no/1=yes) (s. 4.4.5) |
| P5 | Position correction error (0=no/1=yes) (s. 4.5.6) |

## 4.7  Other Settings

## 4.7.1 Enter Step/Direction Mode ($50)

This command can be used to switch the Monopack back to step-/direction mode (e.g. after changing parameters or resetting an alarm).

| CMD | $50 |
| - | - |
| P0 | 0 |
| P1 | 0: step/direction mode 1: command mode (any other command will also switch to command mode) |

## 4.7.2 Set CAN receive ID and RS485 ID ($55)

Set the CAN identifier which will be used for receiving data from the CAN bus and the RS485 address. Please note that the LSN of the CAN receive ID and the LSN of the RS485 address are set by the hexadecimal switch and not by command. Please see also section 3.2.2 and 2.7.

| CMD | $55 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1 - P4 | 32 bit unsigned long ID # (only 11 bits are used) |

## 4.7.3 Set CAN send ID ($56)

Set the CAN identifier which will be used for sending data on the CAN bus. Please see also section 3.2.2 and 2.7.

| CMD | $56 |
| - | - |
| P0 | Parameter storage control (s. 4.1) |
| P1-P4 | 32 bit unsigned long ID # (only 11 bits are used) |

## 4.7.4 Set CAN Baud Rate ($C0)

Change the baud rate of the CAN interface. After executing this command, a hardware reset is required to make the change take effect.

| CMD | $C0 |
| - | - |
| P0 | 0 |
| P1 | 1: 125 kBit/s 2: 250 kBit/s 3: 500 kBit/s 4: 1 Mbit/s |

## 4.7.5 Get Version Number ($43)

Get the  firmware  version  number  and  the  reset  flag.  The  reset  flag  is  1  if  a  reset  occurred  before  the  last  $43 command was given.

| CMD | $43 |
| - | - |
| P0 | 0 |

| Answer | Answer |
| - | - |
| CMD | $43 |
| P0 | Firmware revision (decimal 203 means V2.03) |
| P1 | Reset Flag: 1 after a reset |
| P2 | Not used |
| P3, P4 | Serial number (16 bit #) |

## 4.7.6 Hardware Reset ($CC)

Reset the microcontroller of the MONOPACK so that all parameters are re-read from the EEPROM. This command can be used to make parameter changes which need a hardware reset take effect.

| CMD | $CC |
| - | - |
| P0 | 0 |

## 4.8  Factory Default Settings ($DD)

Set all parameters which are stored in the EEPROM (including the CAN and RS485 addresses and the CAN baud rate) to their factory default settings. After executing this command, a hardware reset has to be issued to make all the changes take effect.

| CMD | $DD |
| - | - |
| P0 | 0 |
| P1 | Must be $31 |
| P2 | Must be $41 |

<!-- image -->

## 5 The Monopack PC Software

The Monopack PC software is provided to explore and configure the Monopack using its RS485 interface. To use this  software,  an  RS485 adapter is needed to connect the Monopack to a RS232 (COM) port of a PC. The PC software uses the RTS line of the PC's RS232 port to control the data direction of the RS485 adapter. The software needs at least Windows 95 or a later version to run. To install the software, just copy the file 'MonoControl.exe' from the Monopack software disk to the hard disk of your PC. Simply double click the 'MonoControl.exe' file to run the program.

## 5.1  Using the Program

<!-- image -->

After  starting  the  program,  its  main  window (Figure 5.1) is displayed. First, select the interface  the  Monopack  is  connected  to  in  the 'Interface' section and enter its RS485 address in  the  'Unit  Address'  section.  Then  click  the 'Open' button to open the connection.

All Monopack  commands  described in this manual can be found on the 'Parameters (1)', 'Parameters (2)', 'PID', 'Get' and 'Other' pages.  To  use  a  command,  first  click  on  the appropriate radio button  in  the  'Command' section.  With  Parameter  and  PID  commands, select if the values are to be changed or to be read  out  in  the  'Modifier'  section.  Then,  fill  in the  necessary  parameters  in  the  'Parameter' section and after that, click the 'Send Command'  button  in  the  'Command  Bytes' section. The command will then be sent to the Monopack.  The  command  and  its  parameter bytes  are  also  displayed  in  the  'Command Bytes' section of the main window.

For commands which send back an answer, the answer is displayed in the corresponding 'Parameter' or 'Last Answer' section.

Figure 5.1: The Monopack PC Software

## 6 Application Notes

## 6.1  Making a simple RS232 to RS485 Converter

The  following  drawing  shows  how  to  make  a  simple  passive  RS232  to  RS485  converter.  Please  note  that  this simple converter is not intended for use with long cables or more than one Monopack connected to it. It is only provided for testing purposes. It might not work with some notebook computers.

Abbildung 6.1: A simple passive RS232 to RS485 converter

<!-- image -->

The RS485 data direction of this simple converter is controlled by the RTS signal of the PC's RS232 interface. The pin numbers on the RS232 side are for use with a 9 pin Sub-D plug. The pin numbers on the RS485 side are the appropriate pin numbers of the Monopack 25 pin Sub-D socket.

## 6.2  Setting the Maximum Current

As already mentioned in section 2.6.2 and in section 4.2.1, the maximum coil current can be set by the MC0 and the MC1 inputs of the 25-pin Sub-D socket. To set these inputs permanently to 1, the following circuit can be used:

Figure 6.2: Setting the MC0/1 inputs to 1

<!-- image -->

This circuit will set both MC inputs to 1. The pin numbers given in the drawing are the pin numbers of the 25-pin Sub-D socket. Leave out the connections to MC1+ and MC1- if only MC0 is to be set to 1.

<!-- image -->

## 6.3  Using the 'ic485-lp-1F' RS232 to RS485 Converter

The 'ic485-lp-1f' RS232 to RS485 converter is an easy to use RS485 converter which can be powered either by the RS232 interface of the PC or by an external power supply. The data direction can be controlled by the RTS line of  the  PC's  RS232  interface.  To  use  this  converter,  connect  it  and  set  up  its  switches  as  shown  in  Figure  6.3. Connect it to the PC using a standard RS232 cable ( not a null modem cable) and a 9-to-25-pin adapter.

Figure 6.3: Connecting the RS485 converter

<!-- image -->

The converter can be ordered at Conrad Elektronik, Order No. 981290-80.

## 6.4  Choosing Plugs for the Monopack

Normally, the Monopack is shipped with all plugs needed. These plugs are manufactured by Weidmüller, Phoenix, Ria and Wieland. The plugs can for example be ordered at RS Components (www.rs-components.com) with the following order numbers:

| Plug | RS Components Order Number |
| - | - |
| 2-way (Weidmüller) | 403-875 |
| 4-way (Weidmüller) | 403-897 |
| 5-way (Weidmüller) | 209-7040 |

## 7 Certificate of Conformity

| EMV Services GmbH | Test report | Reference | Date | Page |
| - | - | - | - | - |
| Emission Immunity | No. 00/9091-8 | EMV-00/9091-8 | Nov. 30, 00 | 2/23 |

Customer:

## Trinamic

Electronic System Design GmbH SilemstraBe 76a D-20257 Hamburg

Equipment under test: Monopack, S/N: Prototype

Date of test:

November 29, 2000

Test site:

EMV Services GmbH Harburger SchloBstr. 6-12 D-21079 Hamburg

Test personnel:

Tel.

Fax

E-mail

Dipl.-Ing. U. Groth

040/76629-1262 040/76629-506 emv@emv-services.de

Applied standards:

EN 50 081-2 (1993):

Generic emission standard; Part 2: Industrial

environment,

## FCC (1997):

Limit for digital devices, Class A,

EN 61000-6-2 (2000):

Generic immunity standard, Industrial environment:

- EN 61000-4-2 (1995):

Electrostatic discharge immunity test,

- EN 61000-4-3 (1996):

Radiated, radio-frequency electromagnetic

field - immunity test,

- EN 61000-4-4 (1995):

Electrical fast transient/burst immunity test,

- EN 61000-4-6 (1996):

Immunity to conducted disturbances, induced by radio frequency fields.

## Test results:

## Emission:

The device complies with the limits for conducted emission.

The device complies with the limits for radiated emission.

## Immunity:

## The requirements of Immunity:

- ·To electrostatic discharge are fulfilled,
- To radiated, radio-frequency electromagnetic field are fulfilled,
- To electrical fast transient/burst are fulfilled,
- ·To conducted disturbances, induced by radio frequency fields are fulfilled.

<!-- image -->

<!-- image -->

Dr. E. Sauer Lab manager

p.p. Dipi.-ing. U. Groth

EMVServicesGmbH EinUnternehmenderTUvNordGruppe HarburgerSchloBstraBe6-12 D-21079 Hamburg

<!-- image -->