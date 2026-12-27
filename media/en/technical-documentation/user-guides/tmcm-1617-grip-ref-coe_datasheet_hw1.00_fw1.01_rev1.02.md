<!-- lastmod 2023-08-03 -->
## TMCM-1617-GRIP-REF HW &amp; CoE FW Manual

The TMCM-1617-GRIP-REF is an open source hardware reference design for the TMCM-1617 BLDC servo drive. To be used in robotic gripper applications, the board is designed in a standard gripper electronics form-factor. It is able to control a BLDC motor via EtherCAT®, IO-Link® or Trinamic's RS485 based TMCL protocol. In addition, the board features configurable analog output and input channels as well as configurable digital output and input channels using Maxim Integrated MAX22000 and MAX14906 industrial IO solutions.

Hardware Version V1.00 | Document Revision V1.02 · 2021-JUL-08

<!-- image -->

- Robotic Grippers

## Simplified Block Diagram

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com EtherCAT® is a registered trademark and patented technology, licensed by Beckhoff Automation GmbH, Germany.

<!-- image -->

<!-- image -->

## Features

- +24VNominalSupplyVoltage(+20V to +28 V)
- Single axis BLDC servo driver for up to 2.5 A RMS motor current
- Digital Hall sensor interface · ABN encoder interface
- 1Analogoutput( ± 12.5 V output voltage range, or ± 25mA or ± 2.5 mA output current range)
- 4 Digital +24 V I/O (highside switch, push-pull driver, or a Type 1 and 3, or Type 2 digital input)
- 1 Differential analog input ( ± 15V, ± 2.5 V, ± 500mV, ± 250mV,and ± 125mV input voltage ranges)

## Contents

| 2 Featured Parts | 2 Featured Parts | 7 |
| - | - | - |
| 3 Mechanical Information 3.1 | 3 Mechanical Information 3.1 | 8 |
|  | Module Size . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 8 |
| 3.2 | . . Mounting a Heat Sink . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 9 |
| Connectors and LEDs . . | Connectors and LEDs . . | 10 11 |
| 4.1 | EtherCAT® Connector and LEDs . . . . . . . IO-Link Connector . . . . . . . . . . . . . . . . | 11 |
| 4.2 | . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . |
| 4.3 | Supply and RS485 Connector and PWR LED . . . Motor Connector . . . . . . . . . . . . . . . . . . . | 12 |
| 4.4 |  | 12 12 |
| 4.5 | Brake Output Connector . . . . . . | 13 |
| 4.6 | . . . . . . . . Hall Sensor Connector . . . . . . . . . . . . . . . . . | . . . . . . . . Hall Sensor Connector . . . . . . . . . . . . . . . . . |
| 4.7 | Encoder Connector . . . . . . . . . . . . . . . . | 13 13 |
| 4.8 | Analog I/O Connector . . . . . . . . . . . . . . . . . . . . | Analog I/O Connector . . . . . . . . . . . . . . . . . . . . |
| 4.9 | Digital I/O Connector and LEDs . | 15 |
| . . . . . . . 4.10 Programming Connector . . . . . . . . . . . . . . . . . . 5 | . . . . . . . 4.10 Programming Connector . . . . . . . . . . . . . . . . . . 5 | 15 |
| Operational Ratings and Characteristics Absolute Maximum Ratings . . . . . . . . . . . | Operational Ratings and Characteristics Absolute Maximum Ratings . . . . . . . . . . . | 16 16 |
| 5.1 5.2 | Electrical Characteristics | 16 |
|  | . . . . . . . . . . . . (Ambient Temperature 25° C) . . . . . . . | . . . . . . . . . . . . (Ambient Temperature 25° C) . . . . . . . |
| 6 Preface General Features of this CoE Implementation . . . . . . . . . . . . . | 6 Preface General Features of this CoE Implementation . . . . . . . . . . . . . | 18 18 |
| 6.1 | . . . . . . | . . . . . . |
| 6.2 | Abbreviations used in this Manual . . . . | 19 20 |
| 6.3 | Firmware Update . . . . . . . . . . . . . . . . . | Firmware Update . . . . . . . . . . . . . . . . . |
| 7 Communication 7.1 . . . . . . . . . | 7 Communication 7.1 . . . . . . . . . | 21 21 |
|  | Reference Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Reference Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |
| 7.2 | NMT State Machine . . . . . . . | 23 |
| 7.3 7.4 | Device Model . . . . . . . . . . . . | 24 |
|  | . . . . . . . . . . . . . . . . . . . Object Dictionary . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 25 |
| 8 Communication Area | 8 Communication Area | 26 26 |
| 8.1 Detailed Object Specifications . . . . . . . . . Type . . . . . | 8.1 Detailed Object Specifications . . . . . . . . . Type . . . . . | 8.1 Detailed Object Specifications . . . . . . . . . Type . . . . . |
| 8.1.1 Object 1000 h : Device 8.1.2 Object 1001 : Error | 8.1.1 Object 1000 h : Device 8.1.2 Object 1001 : Error | 26 26 |
| h Register | h Register | h Register |
| . . . . . . 8.1.3 Object 1008 h : Manufacturer Device Name 8.1.4 Object 1009 : Manufacturer Hardware | . . . . . . 8.1.3 Object 1008 h : Manufacturer Device Name 8.1.4 Object 1009 : Manufacturer Hardware | 27 |
| h Version 8.1.5 Object 100A : Manufacturer Software | h Version 8.1.5 Object 100A : Manufacturer Software | 27 |
| h Version . 8.1.6 Object . . . . . . . . . . . | h Version . 8.1.6 Object . . . . . . . . . . . | 28 |
| Object 1018 h : Identity 8.1.7 Object 1600 h : Receive PDO | Object 1018 h : Identity 8.1.7 Object 1600 h : Receive PDO | 28 29 |
|  |  | 30 |
| Mapping Parameter 8.1.8 Objects 1A00 h : Transmit PDO Mapping Parameter Communication Type | Mapping Parameter 8.1.8 Objects 1A00 h : Transmit PDO Mapping Parameter Communication Type | Mapping Parameter 8.1.8 Objects 1A00 h : Transmit PDO Mapping Parameter Communication Type |
| 8.1.9 Objects 1C00 h : Sync Manager Manager 2 PDO | 8.1.9 Objects 1C00 h : Sync Manager Manager 2 PDO | 30 31 |
| 8.1.10 Objects 1C12 h : Sync 8.1.11 Objects 1C13 h : Sync | 8.1.10 Objects 1C12 h : Sync 8.1.11 Objects 1C13 h : Sync | 8.1.10 Objects 1C12 h : Sync 8.1.11 Objects 1C13 h : Sync |
| Manufacturer specific Area | Manufacturer specific Area | 33 |
|  |  | 33 |
| 9.1 Detailed Object Specifications . . . 9.1.1 Object 2000 : Device Info | 9.1 Detailed Object Specifications . . . 9.1.1 Object 2000 : Device Info | 33 |
| h 9.1.2 Object 2003 h : Maximum Current | h 9.1.2 Object 2003 h : Maximum Current | 33 |

6

<!-- image -->

1

Order Code

9.1.3

Object 2004

h

h

: Open Loop Current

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

34

|  |  | 34 |
| - | - | - |
| 9.1.4 | Object 2006 h : Brake Chopper . . . . . . . . |  |
| 9.1.5 | . . Object 2041 h : Torque Mode Settings . . . . . | 35 35 |
| 9.1.6 | Object 2042 h : Velocity Mode Settings . . . . . |  |
| 9.1.7 | Object 2043 h : Position Mode Settings . . . . . . . . . . | 36 |
| 9.1.8 | Object 2050 h : Motor Type . . . . . . . | 36 |
| 9.1.9 | Object 2055 h : Commutation Mode . . . . . . Object 2056 : Motor Pole Pairs . . . | 36 |
| 9.1.10 | h . . . . . Object 2057 : Motor Shaft | 37 |
| 9.1.11 9.1.12 | . h Direction . . . . . . Object 2058 : Position Scaler . . . . . | 38 |
|  | h . . . . . | 38 |
| 9.1.13 | Object 2060 h : ADC Configuration . . . . . . . | 38 39 |
| 9.1.14 | Object 2070 h : Hall Sensor Settings . . . . Object 2080 : ABN Encoder |  |
| 9.1.15 9.1.16 | . . . h Settings . . . . . Object 2101 : Motor Status Flags . . . | 40 40 |
|  | h |  |
| 9.1.17 | . . . . Object 2102 h : Open Loop Commutation Angle . | 41 |
| 9.1.18 | Object 2103 h : Encoder Commutation Angle . . . | 42 |
| 9.1.19 | Object 2104 h : Hall Commutation Angle . Object 270E : Analog Inputs . . . . . . | 42 43 |
| 9.1.20 | h . . . . . . . | 43 |
| 9.1.21 | Object 2720 h : Digital IO . . . . . . . . . . |  |
| 9.1.22 | Object 2721 h : DOIx Pin Mode . . . . . . | 44 |
| 9.1.23 | . . . . Object 2722 h : DOIx Output Mode . . . . . . . Object 2723 : DOIx Output Level . . | 44 |
| 9.1.24 | h . . . . . . . | 45 46 |
| 9.1.25 | Object 2724 h : DOIx Input Status . . . . . . . Object 2730 : AOI0 Mode . . . . |  |
| 9.1.26 9.1.27 | h . . . . . . . . Object 2731 : DAC value | 47 |
| 9.1.28 | h . . . . . . . . . | 47 |
| 9.1.29 | . . . Object 2732 h : DAC Calibration . . . . . . . . . Object 2740 : AI1/AI2 Mode . . . . . . . . . . | 48 48 |
| 9.1.30 | h Object 2741 h : ADC value . . . . . . | 49 |
| 9.1.31 | . . . . . . |  |
|  | . . . . . . Object 2742 h : ADC Ch1 Calibration Calibration . . . . . . | 49 50 |
| 9.1.32 Object 2743 h : ADC Ch2 Profile Specific Area Detailed Object Specifications | 9.1.32 Object 2743 h : ADC Ch2 Profile Specific Area Detailed Object Specifications | 51 51 |
| 10 10.1 . . . . . . . . . 10.1.1 Object 605A : Quick Stop Option | . . . . . |  |
|  | . h Code . . . . | 51 |
| 10.1.2 | Object 605B h : Shutdown Option Code | 52 |
| 10.1.3 10.1.4 | . . . . Object 605C h : Disable Operation Option Code Object 605D : Halt Option Code . . . . . . . . | 52 |
|  | h | 53 |
| 10.1.5 | Object 605E h : Fault Reaction Option Code . . Object 6060 : Modes of Operation . . . . . | 53 54 |
| 10.1.6 10.1.7 | h . | 55 |
|  | Object 6061 h : Modes of Operation Display . . Object 606A : Sensor Selection Code . . . . |  |
| 10.1.8 10.1.9 | h . Object 608F : Position Encoder Resolution . . | 56 56 |
| 10.1.10 | h . . . . . . . . . Modes |  |
|  | Object 60FD h : Digital Inputs . Supported Drive . . . . | 57 57 |
| 10.1.11 Object 6502 h : Profile Position Mode 11.1 | 10.1.11 Object 6502 h : Profile Position Mode 11.1 | 59 |
| Detailed Object Specifications . . . . | . . . . . . . . . . | 59 60 |
| 11.1.1 | . Object 6040 h : Control Word . . . . . . . . . . Object 6041 : Status Word | 61 |
| 11.1.2 11.1.3 | h . . Object 6062 : Position |  |
|  | . . . . . . . . . h Demand Value . . . | 62 |
| 11.1.4 | . Object 6063 h : Position Actual Internal Value . . . . . | 63 |
| 11.1.5 | Object 6064 h : Position Actual Value . . Window . . . . . | 63 64 |
| 11.1.6 11.1.7 | Object 6065 h : Following Error Object 6067 : Position Window . . . . . . . | 64 |

<!-- image -->

11.1.8

Object 6068

h

: Position Window Time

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

65

| 11.1.9 | Object 606C : Velocity Actual Value | 65 |
| - | - | - |
|  | h . . . . . . . . |  |
| 11.1.10 | Object 607A h : Target Position . . . . | 66 66 |
| 11.1.11 | . Object 607D h : Software Position Limit . . . Object 6081 : Profile Velocity . . . . . |  |
| 11.1.12 11.1.13 | h . . . . . | 67 67 |
|  | Object 6082 h : End Velocity . . . . . . |  |
| 11.1.14 | . . . Object 6083 h : Profile Acceleration . . . . . Object 6084 : Profile Deceleration | 68 |
| 11.1.15 | . h . . . . 6085 : Quick Stop | 68 |
| 11.1.16 | . . Object h Deceleration . . . Code | 68 |
| 11.1.17 How to | Object 60F2 h : Positioning Option . . . a Motor in pp Mode . . . . . | 69 |
| 11.2 move | . . . . . . | 70 |
| 12 Profile Velocity Mode 12.1 Detailed Object | 12 Profile Velocity Mode 12.1 Detailed Object | 71 71 |
| Specifications 12.1.1 Object 6040 : Control | . . . . . . . . . . . . |  |
|  | . . Word . . . . . . . . . | 71 |
| 12.1.2 | h Object 6041 h : Status Word . . . | 72 |
| 12.1.3 | . . . . . . . Object 6062 h : Position Demand Value | 74 74 |
| 12.1.4 | . . . Object 6063 h : Position Actual Internal Value 6064 : Position Actual Value . . . . . |  |
| 12.1.5 12.1.6 | Object h | 74 |
|  | Object 6065 h : Following Error Window . . . Object | 75 |
| 12.1.7 | 606C h : Velocity Actual Value . . . . . Object 607D : Software Position Limit . | 75 |
| 12.1.8 | h . . | 76 76 |
| 12.1.9 | Object 6083 h : Profile Acceleration . . . . . . Object 6085 : Quick Stop Deceleration . |  |
| 12.1.10 | h . . . . . | 77 |
| 12.1.11 How | Object 60FF h : Target Velocity . . . . . . | 77 |
| 12.2 to move a Motor in pv Mode . . . . . . | . . . . . | 78 |
| 13 Cyclic synchronous Position Mode . . . . . . . . | 13 Cyclic synchronous Position Mode . . . . . . . . | 79 79 |
| 13.1 Detailed Object Specifications . . Object 6040 : Control | . . . . |  |
| 13.1.1 | h Word . . . . . . . . | 79 |
| 13.1.2 | . Object 6041 h : Status Word . . . . | 80 82 |
| 13.1.3 13.1.4 | . . . . . . Object 6062 h : Position Demand Value . . |  |
|  | . Object 6063 h : Position Actual Internal Value . . . . | 82 |
| 13.1.5 13.1.6 | Object 6064 h : Position Actual Value . Object 606C : Velocity Actual Value | 82 |
|  | h . . . . . . . | 83 |
| 13.1.7 13.1.8 | Object 607A h : Target Position . . . . | 83 84 |
|  | . . Object 607D h : Software Position Limit . . . . . . . | 84 |
| 13.1.9 | Object 60B0 h : Position Offset . . . . . Time Period . . | 85 |
| 13.1.10 Object 60C2 h : Interpolation Cyclic synchronous Velocity Mode | 13.1.10 Object 60C2 h : Interpolation Cyclic synchronous Velocity Mode | 86 86 |
| 14 14.1 Detailed Object Specifications . . 14.1.1 Object 6040 : Control | . . . . . . . . . . . |  |
|  | . . . . . . . . . . | 86 |
|  | h Word . . . . . . . . . . | 87 |
| 14.1.2 | Object 6041 h : Status Word Object 606C : Velocity Actual . . . . . | 89 |
| 14.1.3 14.1.4 | h Value Object 60FF h : Target Velocity . . . . . . Object 607D : Software | 89 89 |
| 14.1.5 | . . h Position . . . |  |
| 14.1.6 | . Limit Object 60B1 : Velocity Offset . . . . | 90 |
|  | h . . |  |
| 14.1.7 | . . . Object 60C2 h : Interpolation Time Period . . | 90 |
| 15 Cyclic synchronous Torque Mode . | 15 Cyclic synchronous Torque Mode . |  |
|  |  | 92 |
| 15.1 Detailed | Object Specifications . . . . . . . . . . | 92 92 |
| 15.1.1 | . . . Object 6040 h : Control Word . . . . . . . . . . . . . . . . | 93 |
| 15.1.2 15.1.3 | . Object 6041 h : Status Word . . Object 6062 h : Position Demand Value . . . | 94 |

<!-- image -->

15.1.4

Object 6063

h

: Position Actual Internal Value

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

95

|  | Object . . . |  |
| - | - | - |
| 15.1.5 15.1.6 | 6064 h : Position Actual Value . 6071 : Target Torque . . . . . | . 95 96 |
|  | Object h . . . Object 6077 : Torque actual | . 96 |
| 15.1.7 15.1.8 | h Value . . . . . Object 607D : Software Position | . 96 |
| 15.1.9 | h Limit . . Object 60B2 : Torque Offset . . . | . 97 |
|  | h . . | . |
| 15.1.10 | . . . Object 60C2 h : Interpolation Time Period . | . 97 |
| 16 Emergency Messages (EMCY) | 16 Emergency Messages (EMCY) | 99 |
| 17 Figures Index | 17 Figures Index | 101 |
| 18 Tables Index | 18 Tables Index | 102 |
| 19 Supplemental Directives | 19 Supplemental Directives | 105 |
| 19.1 Producer Information . 19.2 Copyright . . . . . . . . . | . . . . . . . . . . . . . | .105 |
| . . . . . . 19.3 Trademark Designations and | . . . . . | .105 .105 |
| . . . . . . . . Symbols . . . . . . . . . . . . . . . . . . . . . | . . . . . |  |
| 19.4 Target User 19.5 Disclaimer: | . . . . . | .105 |
| Life Support Systems . . . 19.6 Disclaimer: Intended Use . . . . . . . | . . . . . . . . | .105 .105 |
|  | . . . . . . . . | .106 |
| 19.7 Collateral Documents & Tools . . | . . . . . . . . . . . |  |
| 20 Revision History 20.1 Hardware | 20 Revision History 20.1 Hardware | 107 |
| Revision | . . . . . . . . . . . . . . . . . | . 107 . |
| . . 20.2 Firmware Revision . . 20.3 Document Revision . . | . . . . . . . . . . . . . . . . . | 107 107 |
|  | . . . . . . . . . . . . . . . . . | . |

<!-- image -->

## 1 Order Code

Order Code Description

Table 1: Order Code

| TMCM-1617-GRIP-REF | Robotic Gripper Reference Design. |
| - | - |

<!-- image -->

## 2 Featured Parts

- MAX22000 - Industrial Software Configurable Analog I/O
- TMCM-1617 - Low weight, miniaturized single axis servo drive for 3-phase BLDC motors
- MAX14906 - Quad-Channel Industrial Digital Output, Digital Input
- MAX17552 - 60V, 100mA, Ultra-Small, High-Efficiency, Synchronous Step-Down DC-DC Converter
- MAX22515 - IO-Link Transceiver with Integrated Protection
- MAX22501 - 100Mbps Half-Duplex RS-485/RS-422 Transceivers

<!-- image -->

## 3 Mechanical Information

The TMCM-1617-GRIP-REF is designed in a standard gripper electronics form-factor. The module has 2 mounting holes for M3 screws.

Figure 1: TMCM-1617-GRIP-REF Dimensions

<!-- image -->

## 3.1 Module Size

<!-- image -->

## 3.2 Mounting a Heat Sink

The aluminum housing of TMCM-1617 has 2 mounting holes for M2.5 screws/bolts that allow mounting a heat sink. A thermal gap pad (electrically isolating) is recommended between the housing and the heat sink for proper heat transfer.

<!-- image -->

Figure 2: Heat Sink Mounting

<!-- image -->

## 4 Connectors and LEDs

- EtherCAT® (in)

The TMCM-1617-GRIP-REF comes with 3 connectors:

- IO-Link

The connectors for other interfaces are not mounted to allow the user to choose between mounting standard 2.54/3.81 mm headers or connecting wires directly to the board:

- Supply and RS485
- Motor
- Hall sensor
- Brake output
- Encoder
- Digital I/O
- Analog I/O
- Programming

<!-- image -->

Figure 3: TMCM-1617-GRIP-REF Connectors (bottom view)

<!-- image -->

## 4.1 EtherCAT® Connector and LEDs

Connector: 4-pin female M8 (Binder 86 6618 1121 00004).

<!-- image -->

Pin Signal Description

Figure 4: EtherCAT® Connector (J201)

| 1 | TP | Transmit line (non-inverting) |
| - | - | - |
| 2 | RP | Receive line (non-inverting) |
| 3 | RN | Receive line (inverting) |
| 4 | TN | Transmit line (inverting) |

The EtherCAT® interface includes 3 status LEDs.

| RUN | EtherCAT® status LED, green |
| - | - |
| ERR | EtherCAT® error LED, red |
| IN | EtherCAT® in LED, green |

Label Description

Table 2: EtherCAT® LEDs (D303-D305)

## 4.2 IO-Link Connector

Connector: 4-pin male M8 (Binder 86 6319 1121 00004).

<!-- image -->

Pin Signal Description

Figure 5: IO-Link Connector (J202)

| 1 | V24 | Supply input |
| - | - | - |
| 2 | DI | Not in use |
| 3 | GND | Supply and signal ground |
| 4 | C/Q | IO-Link transceiver input/output |

<!-- image -->

## 4.3 Supply and RS485 Connector and PWR LED

Connector: 6-pin male M8 (Binder 86 6319 1121 00006).

<!-- image -->

Pin Signal Description

Figure 6: Supply and RS485 Connector (J203)

| 1 | RS485 B | RS485 interface (inverting) |
| - | - | - |
| 2 | RS485 A | RS485 interface (non-inverting) |
| 3 | +24V | Supply input |
| 4 | +24V | Supply input |
| 5 | GND | Supply ground |
| 6 | GND | Supply ground |

There is a blue status LED on the board indicating that the board is powered.

Connector: 3-pin 3.81mm standard header.

Connector Signal Description

Table 3: Motor connector (PTH203-PTH205)

| 1 | U | Motor phase U |
| - | - | - |
| 2 | V | Motor phase V |
| 3 | W | Motor phaseW |

## 4.5 Brake Output Connector

Connector: 2-pin 3.81mm standard header.

Connector Signal Description

Table 4: Brake Output Connector (PTH206-PTH207)

| 1 | +24V | Supply output |
| - | - | - |
| 2 | Brake | PWMcontrolled low-side output |

## 4.4 Motor Connector

<!-- image -->

## 4.6 Hall Sensor Connector

Connector: 5-pin 2.54mm standard header.

Pin Signal

| 1 | +5V | Supply output for external sensor |
| - | - | - |
| 2 | GND | Signal and supply ground |
| 3 | U | Digital Hall sensor input, U channel, internal 4.7kΩ pull-up to +5V |
| 4 | V | Digital Hall sensor input, V channel, internal 4.7kΩ pull-up to +5V |
| 5 | W | Digital Hall sensor input, Wchannel, internal 4.7kΩ pull-up to +5V |

## 4.7 Encoder Connector

Description

Table 5: Hall Sensor Connector (J206)

Connector: 5-pin 2.54mm standard header.

Pin Signal Description

Table 6: ABN Encoder Connector (J205)

| 1 | +5V | Supply output for external sensor |
| - | - | - |
| 2 | GND | Signal and supply ground |
| 3 | A | Digital quadrature/incremental encoder, A channel, internal 4.7kΩ pull-up to +5V |
| 4 | B | Digital quadrature/incremental encoder, B channel, internal 4.7kΩ pull-up to +5V |
| 5 | N | Digital quadrature/incremental encoder, N channel, internal 4.7kΩ pull-up to +5V |

## 4.8 Analog I/O Connector

Connector: 4-pin 2.54mm standard header.

Pin Signal Description

Table 7: Analog I/O Connector (J204)

| 1 | AOI0 | Analog input/output |
| - | - | - |
| 2 | AGND | Analog ground |
| 3 | AI1 | Analog input |
| 4 | AI2 | Analog input |

The table below describes the different I/O modes and available connections.

<!-- image -->

Mode Connection

Table 8: Analog I/O Modes

| Analog Output Voltage Mode (AOVM) | AOI0 to AGND |
| - | - |
| Analog Output Current Mode (AOCM) | AOI0 to AGND |
| Analog Input Voltage Mode (AIVM) | AI1 or AI2 to GND for single-ended AI1 to AI2 for differential |
| Analog Input Current Mode (AICM) | AI1 to AI2 |

<!-- image -->

## 4.9 Digital I/O Connector and LEDs

Connector: 6-pin 2.54mm standard header.

Pin Signal Description

Table 9: Digital I/O Connector (J207)

| 1 | +24V | Supply output |
| - | - | - |
| 2 | GND | Signal and supply ground |
| 3 | DOI1 | Digital input/output |
| 4 | DOI2 | Digital input/output |
| 5 | DOI3 | Digital input/output |
| 6 | DOI4 | Digital input/output |

The digital I/O interface includes 8 status LEDs (1 green status LED and 1 red error LED per channel).

Connector: 4-pin 2.54mm standard header.

## 4.10 Programming Connector

Pin Signal Description

Table 10: Programming Connector (J301)

| 1 | +3.3V | Supply output |
| - | - | - |
| 2 | SWDIO | SWD data input/output |
| 3 | SWCLK | SWD clock input |
| 4 | GND | Signal and supply ground |

<!-- image -->

## 5 Operational Ratings and Characteristics

## 5.1 Absolute Maximum Ratings

Parameter

## NOTICE

Table 11: Absolute Maximum Ratings

| Supply voltage | +20 | +28 | V |
| - | - | - | - |
| Motor phase current RMS |  | 2.5 | A |
| Ambient temperature | -30 | +60 | ° C |
| Max load on +5V supply outputs |  | 100 | mA |
| Max load on +3.3V supply output |  | 50 | mA |

Never Exceed the absolute maximum ratings! Stresses above those listed under 'Absolute Maximum Ratings' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

## 5.2 Electrical Characteristics (Ambient Temperature 25° C)

The basic electrical characteristics of the IO-Link interface are given in the table below. For complete information refer to Maxim Integrated MAX22515 IO-Link transceiver datasheet.

Parameter Symbol

Table 12: IO-Link Electrical Characteristics

| Supply voltage | V 24 | 8 | 24 | 36 | V |
| - | - | - | - | - | - |
| C/Q and DI input voltage range | V IN | V V 24 - 36 |  | 36 | V |
| C/Q and DI input threshold high | V TH | 10.8 |  | 12.5 | V |
| C/Q and DI input threshold low | V TL | 8.8 |  | 10.5 | V |
| C/Q and DI input hysteresis | V HYS |  | 2 |  | V |
| C/Q driver current limit | I CL | 210 | 240 | 270 | mA |

The basic electrical characteristics of the RS485 interface are given in the table below. For complete information refer to Maxim Integrated MAX22501E RS485 transceiver datasheet.

Parameter Symbol Min Typ Max Unit Min Typ Max Unit Min Max Unit Driver differential output voltage Symbol Symbol The basic electrical characteristics of the analog I/O interface are given in the table below. For complete information refer to Maxim Integrated MAX22200 datasheet.

| Driver common-mode output voltage | V OC | 2.5 | 3 | V |
| - | - | - | - | - |

<!-- image -->

Table 13: RS485 Electrical Characteristics

|  | V OD |  |  |  |  |
| - | - | - | - | - | - |
| Receiver common-mode voltage range | V CM | -15 |  | 15 | V |
| Receiver differential input threshold high | V TH _ H | 50 |  | 200 | mV |
| Receiver differential input threshold low | V TH _ L | -200 |  | -50 | mV |
| Receiver differential input hysteresis | V HYS |  | 250 |  | mV |

Table 14: Hall Sensor Electrical Characteristics

| Input threshold high | V TH | 1.9 | V |
| - | - | - | - |
| Input threshold low | V TL | 1.1 | V |
| Input hysteresis | V HYS | 0.8 | V |
| Input bandwidth | f U | 34 | kHz |

Table 15: Encoder Electrical Characteristics

| Input threshold high | V TH | 1.9 | V |
| - | - | - | - |
| Input threshold low | V TL | 1.1 | V |
| Input hysteresis | V HYS | 0.8 | V |
| Input bandwidth | f U | 3.4 | MHz |

Parameter Symbol

Table 16: Analog I/O Electrical Characteristics

| Input voltage range | V IN |  | ± 12.5 |  | V |
| - | - | - | - | - | - |
| Input voltage linear range | V IN | -10.5 |  | 10.5 | V |
| Output current range | I OUT |  | ± 25 |  | mA |
| Output current linear range | I OUT | -21 |  | 21 | mA |

The basic electrical characteristics of the digital I/O interface are given in the table below. For complete information refer to Maxim Integrated MAX14906 datasheet.

<!-- image -->

Min Typ Max Unit

Parameter

Parameter

1.5

Min

Min Max Max

V

Unit

Unit

Typ

Typ Parameter

## 6 Preface

## 6.1 General Features of this CoE Implementation

Symbol

Table 17: Digital I/O Electrical Characteristics

| Input threshold high | V TH | 6.7 |  | 8.0 | V |
| - | - | - | - | - | - |
| Input hysteresis | V HYS |  | 1.2 |  | V |
| Output high-side on-resistance | R ON _ HS |  | 120 | 240 | mΩ |
| Output low-side on-resistance | R ON _ LS |  | 1 | 3 | Ω |

This document specifies objects and modes of operation of the Triamic TMCM-1617-GRIP-REF stepper motor control module with CANopen-over-EtherCAT (CoE) firmware. The CoE firmware is designed to fulfill the EtherCAT® version of the CANopen DS402 standards. The EtherCAT® conformance has also been tested. This manual assumes that the reader is already familiar with the basics of EtherCAT® and the CoE protocol (especially DS402).

## Main Characteristics

- Protocols: CoE, FoE
- Communication according to EtherCAT® standards

## SDO Communication

- Expedited transfer
- 1 server
- Segmented transfer
- No block transfer

## PDO Communication

- Consumer
- Producer
- RPDOs
- -Default mappings: manufacturer specific.
- -Dynamic mapping with max. 6 mapping entries.
- TPDOs
- -Default mappings: manufacturer specific.
- -Dynamic mapping with max. 9 mapping entries.

Min Typ Max Unit

<!-- image -->

## Sync managers

- Sync manager 1: send mailbox used for SDO communication
- Sync manager 0: receive mailbox used for SDO communication
- Sync manager 2: process data output (used for TPDO)
- Sync manager 3: process data input (used for RPDO)

## Further Characteristics

## 6.2 Abbreviations used in this Manual

- Emergency: producer

Abbreviations

| CAN | Controller area network |
| - | - |
| CoE | CANopen over EtherCAT |
| CHGND | chassis ground / earth ground |
| COB | Communication object |
| FoE | File transfer over EtherCAT |
| FSA | Finite state automaton |
| FSM | Finite state machine |
| NMT | Network management |
| ID | Identifier |
| LSB | Least significant bit |
| MSB | Most significant bit |
| PDO | Process data object |
| PDS | Power drive system |
| RPDO | Receive process data object |
| SDO | Service data object |
| TPDO | Transmit process data object |
| EMCY | Emergency object |
| rw | Read and write |
| ro | Read only |
| hm | Homing mode |
| pp | Profile position mode |
| pv | Profile velocity mode |
| vm | Velocity mode |

Table 18: Abbreviations used in this Manual

<!-- image -->

## 6.3 Firmware Update

The software running on the microprocessor consists of two parts, a boot loader and the CoE firmware itself. Whereas the boot loader is installed during production and testing at TRINAMIC and remains untouched throughout the whole lifetime, the CoE firmware can easily be updated by the user. The new firmware can either be loaded into the module via file transfer over EtherCAT (FoE) or via the firmware update function of the TMCL-IDE, using the RS-485 interface of the module.

<!-- image -->

## 7 Communication

The application layer comprises a concept to configure and communicate real-time-data as well as the mechanisms for synchronization between devices. The functionality which the application layer offers to an application is logically divided over different service data objects (SDO) in the application layer. A service object offers a specific functionality and all the related services.

## 7.1 Reference Model

Applications interact by invoking services of a service object in the application layer. To realize these services this object exchanges data via the EtherCAT with peer service object(s) using a protocol.

The application and the application layer interact with service primitives.

Service Primitives

Table 19: Service Primitives

| Primitive | Definition |
| - | - |
| Request | Issued by the application to the application layer to request a service. |
| Indication | Issued by the application layer to the application to report an internal event detected by the application layer or indicate that a service is requested. |
| Response | Issued by the application to the application layer to respond to a previous received indication. |
| Confirmation | Issued by the application layer to the application to report the result of a previously issued request. |

A service type defines the primitives that are exchanged between the application layer and the cooperating applications for a particular service of a service object. Unconfirmed and confirmed services are collectively called remote services.

<!-- image -->

Service Types

Table 20: Service Types

| Type | Definition |
| - | - |
| Local service | Involves only the local service object. The application issues a request to its local service object that executes the requested service withoutcommu- nicating with peer service object(s). |
| Unconfirmed service | Involves oneormorepeerservice objects. The application issues a request to its local service object. This request is transferred to the peer service object(s) that each passes it to their application as an indication. The result is not confirmed back. |
| Confirmed service | Can involve only one peer service object. The application issues a request to its local service object. This request is transferred to the peer service object that passes it to the other application as an indication. The other application issues a response that is transferred to the originating service object that passes it as a confirmation to the requesting application. |
| Provider initiated service | Involves only the local service object. The service object (being the service provider) detects an event not solicited by a requested service. This event is then indicated to the application. |

<!-- image -->

## 7.2 NMT State Machine

Starting and resetting the device is controlled via the state machine. The NMT state machine consists of the states shown in figure 7.

Thefinite state machine (FSM) or simply state machine is a model of behavior composed of a finite number of states, transitions between those states, and actions. It shows which way the logic runs when certain conditions are met.

Figure 7: NMT State Machine

<!-- image -->

After power-on or reset the device enters the Initialization (INIT) state.

In Safe-Operational (SAFE-OP) state, also PDO communication is possible. Inputs can be read, but outputs cannot be switched and the motor cannot be run.

The master can then switch the device to Pre-Operational (PRE-OP) state. In this state, only SDO communication is possible. PDO communication is not possible.

In Operational (OP) state, all features of the module can be used. PDO communication is possible, outputs can be switched and the motor can be used. During Operational state the device can use all supported communication objects.

When switching from Operational to Safe-Operational state the motor will be stopped if it has been running. When the EtherCAT connection is lost during Operational state the device will also automatically switch to Safe-Operational state.

<!-- image -->

The Bootstrap (BOOT) state is used for firmware updates via FoE. Before FoE can be used the device has to be switched to this state.

## 7.3 Device Model

- Communication: This function unit provides the communication objects and the appropriate functionality to transport data items via the underlying network structure.

A CoE device mainly consists of the following parts:

- Object dictionary: The object dictionary is a collection of all the data items which have an influence on the behavior of the application objects, the communication objects and the state machine used on this device.
- Application: The application comprises the functionality of the device with respect to the interaction with the process environment.

<!-- image -->

Figure 8: Device Model

<!-- image -->

## 7.4 Object Dictionary

Object Dictionary

The most important part of a device profile is the object dictionary description. The object dictionary is essentially a grouping of objects accessible via the network in an ordered pre-defined fashion. Each object within the dictionary is addressed using a 16-bit index. The overall layout of the standard object dictionary is shown in table 21:

Table 21: Object Dictionary

| Index | Object |
| - | - |
| 0000 h | Not used. |
| 0001 h - 001F h | Static data types. |
| 0020 h - 003F h | Complex data types. |
| 0040 h - 005F h | Manufacturer specific complex data types. |
| 0060 h - 007F h | Device profile specific static data types. |
| 0080 h - 009F h | Device profile specific complex data types. |
| 00A0 h - 0FFF h | Reserved for further use. |
| 1000 h - 1FFF h | Communication profile area. |
| 2000 h - 5FFF h | Manufacturer specific profile area. |
| 6000 h - 9FFF h | Standardized device profile area. |
| A000 h - BFFF h | Standardized interface profile area. |
| C000 h - FFFF h | Reserved for further use. |

The communication profile area at indices 1000 h through 1FFF h contains the communication specific parameters for the CAN network. These entries are common to all devices.

The standardized device profile area at indices 6000 h through 9FFF h contains all data objects common to a class of devices that can be read or written via the network. They describe the device parameters and the device functionality of the device profile.

The manufacturer segment at indices 2000 h through 5FFF h contains manufacturer specific objects. These objects control the special features of the Trinamic TMCM-1617-GRIP-REF motion control device.

<!-- image -->

## 8 Communication Area

## 8.1 Detailed Object Specifications

The communication area contains all objects that define the communication parameters of the CoE device according to the EtherCAT standard.

## 8.1.1 Object 1000 h : Device Type

This object contains information about the device type. The object 1000 h describes the type of device and its functionality. It is composed of a 16-bit field which describes the device profile that is used and a second 16-bit field which provides additional information about optional functionality of the device.

Object Description

Table 22: Object Description (1000 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1000 h | Device type | Variable | UNSIGNED32 |

Entry Description

Table 23: Entry Description (1000 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | UNSIGNED32 | FFFC0192 h |

## 8.1.2 Object 1001 h : Error Register

This object contains error information. The CANopen device maps internal errors into object 1001 h . It is part of an emergency object.

Object Description

Table 24: Object Description (1001 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1001 h | Error register | Variable | UNSIGNED8 |

Entry Description Error Register Bits

Table 25: Entry Description (1001 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | UNSIGNED8 | 0 |

<!-- image -->

Table 26: Error Register Bits

| Bit | Definition |
| - | - |
| 0 | Generic error |
| 1 | Current |
| 2 | Voltage |
| 3 | Temperature |
| 4 | Communication error |
| 5 | Device profile specific |
| 6 | Reserved (always 0) |
| 7 | Manufacturer specific |

## 8.1.3 Object 1008 h : Manufacturer Device Name

This object contains the name of the device as given by the manufacturer.

Object Description

Table 27: Object Description (1008 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1008 h | Manufacturer Device Name | Variable | Visible String |

Entry Description

Table 28: Entry Description (1008 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | - | TMCM-1617-GRIP-REF |

## 8.1.4 Object 1009 h : Manufacturer Hardware Version

This object contains the hardware version description.

Object Description Entry Description

Table 29: Object Description (1009 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1009 h | Manufacturer Hardware Version | Variable | Visible String |

<!-- image -->

Table 30: Entry Description (1009 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | - | Depends on device, e.g. 1.0. |

## 8.1.5 Object 100A h : Manufacturer Software Version

This object contains the software version description.

Object Description

Table 31: Object Description (100A h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 100A h | Manufacturer Software Version | Variable | Visible String |

Entry Description

Table 32: Entry Description (100A h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | - | Depends on device, e.g. 1.0. |

## 8.1.6 Object 1018 h : Identity Object

- The vendor ID (sub-index 01 h ) contains a unique value allocated to each manufacturer. The vendor ID of Trinamic is 286 h .

The object 1018 h contains general information about the device:

- The manufacturer specific product code (sub-index 2 h ) identifies a specific device version.
- The manufacturer specific revision number (sub-index 3 h ) consists of a major revision number and a minor revision number.

Object Description Entry Description

Table 33: Object Description (1018 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1018 h | Identity object | Record | Identity |

<!-- image -->

Table 34: Entry Description (1018 h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 00 h | Number of entries | ro | no | 0...3 | 3 |
| 01 h | Vendor ID | ro | no | UNSIGNED32 | 0286 h |
| 02 h | Product code | ro | no | UNSIGNED32 | 22 |
| 03 h | Revision number | ro | no | UNSIGNED32 | e.g. 20003 h for version 2.3 |

## 8.1.7 Object 1600 h : Receive PDO Mapping Parameter

This object contains the mapping parameters for the RPDO the device is able to receive. The sub-index 00 h contains the number of valid entries within the mapping record. This number of entries is also the numberoftheapplication variables which shall be received with the corresponding RPDO. The sub-indices from 01 h to the number of entries contain the information about the mapped application variables. These entries describe the PDO contents by their index, sub-index and length.

Object Description

Table 35: Object Description (1600 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1600 h | Receive PDO mapping parameter | RECORD | PDO Mapping |

Entry Description

Table 36: Entry Description (1600 h )

| Sub-index | Description | Access | Value Range | Default Value |
| - | - | - | - | - |
| 00 h | Number of mapped appli- cation objects in PDO | rw | 0...9 | Index 1600 h : 4 |
| 01 h | Mapping entry 1 | rw | UNSIGNED32 | 60400010 h |
| 02 h | Mapping entry 3 | rw | UNSIGNED32 | 607A0020 h |
| 03 h | Mapping entry 4 | rw | UNSIGNED32 | 60710010 h |
| 04 h | Mapping entry 5 | rw | UNSIGNED32 | 60FF0020 h |
| 05 h | Mapping entry 2 | rw | UNSIGNED32 | 0 h |
| 06 h | Mapping entry 6 | rw | UNSIGNED32 | 0 h |
| 07 h | Mapping entry 7 | rw | UNSIGNED32 | 0 h |
| 08 h | Mapping entry 8 | rw | UNSIGNED32 | 0 h |
| 09 h | Mapping entry 9 | rw | UNSIGNED32 | 0 h |

<!-- image -->

## 8.1.8 Objects 1A00 h : Transmit PDO Mapping Parameter

This object contains the mapping parameters for the TPDO the device is able to transmit. The sub-index 00 h contains the number of valid entries within the mapping record. This number of entries is also the number of the application variables which shall be transmitted with the corresponding TPDO. The subindices from 01 h to the number of entries contain the information about the mapped application variables. These entries describe the PDO contents by their index, sub-index and length.

Object Description

Table 37: Object Description (1A00 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1A00 h | Transmit PDO mapping parameter | RECORD | PDO Mapping |

Entry Description

Table 38: Entry Description (1A00 h )

| Sub-index | Description | Access | Value Range | Default Value |
| - | - | - | - | - |
| 00 h | Number of mapped aapli- cation objects in PDO | rw | 0...9 | 6 |
| 01 h | Mapping entry 1 | rw | UNSIGNED32 | 60410010 h |
| 02 h | Mapping entry 2 | rw | UNSIGNED32 | 60610008 h |
| 03 h | Mapping entry 3 | rw | UNSIGNED32 | 60640020 h |
| 04 h | Mapping entry 4 | rw | UNSIGNED32 | 60770010 h |
| 05 h | Mapping entry 5 | rw | UNSIGNED32 | 606C0020 h |
| 06 h | Mapping entry 6 | rw | UNSIGNED32 | 60FD0020 h |
| 07 h | Mapping entry 7 | rw | UNSIGNED32 | 0 h |
| 08 h | Mapping entry 8 | rw | UNSIGNED32 | 0 h |
| 09 h | Mapping entry 9 | rw | UNSIGNED32 | 0 h |

## 8.1.9 Objects 1C00 h : Sync Manager Communication Type

This object describes the communication types of the EtherCAT sync managers. The types of the first four synch managers are normally fixed and should not be changed. Sync managers can have the following for communication types:

<!-- image -->

Sync Manager Communication Types

Table 39: Sync Manager Communication Types

| Type | Description |
| - | - |
| 1 | Mailbox receive |
| 2 | Mailbox send |
| 3 | Process data input |
| 4 | Process data output |

Object Description

Table 40: Object Description (1C00 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1C00 h | Sync manager communication type | RECORD | UNSIGNED8 |

Entry Description

Table 41: Entry Description (1C00 h )

| Sub-index | Description | Access | Value Range | Default Value |
| - | - | - | - | - |
| 00 h | Number of entries | rw | 0...3 | 4 |
| 01 h | Communication type sync manager 1 | rw | UNSIGNED8 | 1 |
| 02 h | Communication type sync manager 2 | rw | UNSIGNED8 | 2 |
| 03 h | Communictaion type sync manager 3 | rw | UNSIGNED8 | 3 |
| 04 h | Communictaion type sync manager 4 | rw | UNSIGNED8 | 4 |

## 8.1.10 Objects 1C12 h : Sync Manager 2 PDO Assignment

This object contains the index of the PDO definiton object that is assigned to sync manager 2. Normally, the RPDO objects are assigned to sync manager 2. Under most cicumstances there is no need to change this setting.

Object Description Entry Description

Table 42: Object Description (1C12 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1C12 h | Sync manager 2 PDO assignment | RECORD | PDO assignment |

<!-- image -->

Table 43: Entry Description (1C12 h )

| Sub-index | Description | Access | Value Range | Default Value |
| - | - | - | - | - |
| 00 h | Number of assigned PDOs | rw | 0...1 | 1 |
| 01 h | PDO mapping index of assigned RPDO | rw | UNSIGNED16 | 1600 h |

## 8.1.11 Objects 1C13 h : Sync Manager 3 PDO Assignment

This object contains the index of the PDO definiton object that is assigned to sync manager 3. Normally, the TPDO objects are assigned to sync manager 3. Under most cicumstances there is no need to change this setting.

Object Description

Table 44: Object Description (1C13 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 1C13 h | Sync manager 3 PDO assignment | RECORD | PDO assignment |

Entry Description

Table 45: Entry Description (1C13 h )

| Sub-index | Description | Access | Value Range | Default Value |
| - | - | - | - | - |
| 00 h | Number of assigned PDOs | rw | 0...1 | 1 |
| 01 h | PDO mapping index of assigned TPDO | rw | UNSIGNED16 | 1A00 h |

<!-- image -->

## 9 Manufacturer specific Area

The manufacturer segment contains manufacturer specific objects. These objects control the special features of the Trinamic Motion Control device TMCM-1617-GRIP-REF.

## 9.1 Detailed Object Specifications

This object provides version information about the motor controller chip used on this module.

## 9.1.1 Object 2000 h : Device Info

Object Description

Table 46: Object Description (2000 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2000 h | Device Info | Variable | Record |

Entry Description

Table 47: Entry Description (2000 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | MC_Type | no | 0 | 4294967295 | 0 | - | ro |
| 2 | MC_Version | no | 0 | 4294967295 | 0 | - | ro |
| 3 | MC_Date | no | 0 | 4294967295 | 0 | - | ro |
| 4 | MC_Time | no | 0 | 4294967295 | 0 | - | ro |
| 5 | MC_Variant | no | 0 | 4294967295 | 0 | - | ro |

## 9.1.2 Object 2003 h : Maximum Current

This objects limits the maximum current that is used to drive the motor. The value is given in mA.

Object Description Entry Description

Table 48: Object Description (2003 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2003 h | Maximum Current | Variable | UNSIGNED32 |

<!-- image -->

Table 49: Entry Description (2003 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0...3000 | 0 |

## 9.1.3 Object 2004 h : Open Loop Current

This object controls the motor current used in open loop mode. The value is given in mA.

Object Description

Table 50: Object Description (2004 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2004 h | Open Loop Current | Variable | UNSIGNED32 |

Entry Description

Table 51: Entry Description (2004 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0...3000 | 0 |

## 9.1.4 Object 2006 h : Brake Chopper

With this object the behaviour of the brake chopper output can be set up.

Object Description

Table 52: Object Description (2006 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2006 h | Device Info | Variable | Record |

Entry Description

Table 53: Entry Description (2006 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | Enable | no | 0 | 1 | 0 | - | RW |
| 2 | Voltage | no | 0 | 65535 | 300 | 1/10 V | RW |
| 3 | Hysteresis | no | 0 | 255 | 5 | - | RW |

<!-- image -->

## 9.1.5 Object 2041 h : Torque Mode Settings

Object Description Entry Description

Table 54: Object Description (2041 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2041 h | Torque Mode Settings | Variable | Record |

Table 55: Entry Description (2041 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | Torque_P | no | 0 | 65535 | 0 |  | RW |
| 2 | Torque_I | no | 0 | 65535 | 0 |  | RW |
| 3 | PID_Torque_Error | no | -2147483648 | 2147483647 | 0 | [mA] | R |
| 4 | PID_Torque_Error_Sum | no | -2147483648 | 2147483647 | 0 |  | R |
| 5 | PID_Flux_Error | no | -2147483648 | 2147483647 | 0 | [mA] | R |
| 6 | PID_Flux_Error_Sum | no | -2147483648 | 2147483647 | 0 |  | R |
| 7 | PHI_E | no | -32678 | 32767 | 0 |  | R |

## 9.1.6 Object 2042 h : Velocity Mode Settings

Object Description Entry Description

Table 56: Object Description (2042 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2042 h | Velocity Mode Settings | Variable | Record |

Table 57: Entry Description (2042 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | P_Parameter | no | 0 | 65535 | 0 |  | RW |
| 2 | I_Parameter | no | 0 | 65535 | 0 |  | RW |
| 3 | PI_Velocity_Error | no | -2147483648 | 2147483647 | 0 |  | R |
| 4 | PI_Velocity_Error_Sum | no | -2147483648 | 2147483647 | 0 |  | R |

<!-- image -->

## 9.1.7 Object 2043 h : Position Mode Settings

Object Description Entry Description

Table 58: Object Description (2043 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2043 h | Position Mode Settings | Variable | Record |

Table 59: Entry Description (2043 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | P_Parameter | no | 0 | 65535 | 0 |  | RW |
| 2 | PID_Position_Error | no | -2147483648 | 2147483647 | 0 |  | R |

## 9.1.8 Object 2050 h : Motor Type

- Mode 0: no motor

With this object the motor type connected to the module can be set. The following settings are possible:

- Mode 1: single phase DC motor
- Mode 3: three phase BLDC motor

Object Description

Table 60: Object Description (2050 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2050 h | Limits | Variable | UNSIGNED8 |

Entry Description

Table 61: Entry Description (2050

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0...3 | 0 |

## 9.1.9 Object 2055 h : Commutation Mode

h )

Select a commutation mode that fits best to your motor's sensors.

<!-- image -->

Commutation Modes

Table 62: Commutation Modes

| 0 | FOC -disabled |
| - | - |
| 1 | FOC -open loop |
| 2 | FOC -digital hall |
| 3 | FOC -ABNencoder |

Object Description

Table 63: Object Description (2055 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2055 h | Commutation Mode | Variable | UNSIGNED8 |

Entry Description

Table 64: Entry Description (2055

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Commutation Mode | no | 0 | 1 | 3 |  | RW |

## 9.1.10 Object 2056 h : Motor Pole Pairs

h )

Set this object to the number of pole pairs your motor is equipped with.

Object Description

Table 65: Object Description (2056 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2056 h | Motor Pole Pairs | Variable | UNSIGNED8 |

Entry Description

Table 66: Entry Description (2056 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Motor Pole Pairs | no | 1 | 12 | 255 |  | RW |

<!-- image -->

## 9.1.11 Object 2057 h : Motor Shaft Direction

Using this object the motor shaft direction can be reversed. Set it to 0 (default value) for normal shaft direction or 1 for reversed shaft direction.

Object Description

Table 67: Object Description (2057 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2057 h | Motor Shaft Direction | Variable | UNSIGNED8 |

Entry Description

Table 68: Entry Description (2057 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Motor Shaft Direction | no | 0 | 1 | 0 |  | RW |

## 9.1.12 Object 2058 h : Position Scaler

Using this object all position values can be scaled. It defines the number of steps per mechanical rotation. With its default value of 65536, a move of 65536 steps leads to one mechanical rotation.

Object Description Entry Description

Table 69: Object Description (2058 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2058 h | Position Scaler | Variable | SIGNED32 |

Table 70: Entry Description (2058 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Position Scaler | no | -2147483648 | 2147483647 | 65536 |  | RW |

## 9.1.13 Object 2060 h : ADC Configuration

Using this object the ADC offsets for the coil current measurement can be configured. This is necessary for each new motor type.

<!-- image -->

Object Description

Table 71: Object Description (2060 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2060 h | ADC Configuration | Variable | Record |

Entry Description

Table 72: Entry Description (2060 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | ADC_I0_Raw | no | 0 | 65535 | 0 |  | RO |
| 2 | ADC_I1_Raw | no | 0 | 65535 | 0 |  | RO |
| 3 | ADC_I0_Offset | no | 0 | 65535 | 33500 |  | RW |
| 4 | ADC_I1_Offset | no | 0 | 65535 | 33500 |  | RW |
| 5 | ADC_I0 | no | -32768 | 32767 | 0 |  | RO |
| 6 | ADC_I1 | no | -32768 | 32767 | 0 |  | RO |
| 7 | ADC_I2 | no | -32768 | 32767 | 0 |  | RO |

## 9.1.14 Object 2070 h : Hall Sensor Settings

This object sets various parameters of the hall sensors. If the motor is equipped with hall sensors then set the necessary parameters here.

Object Description

Table 73: Object Description (2070 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2070 h | Hall Sensor Settings | Variable | Record |

Entry Description

Table 74: Entry Description (2070 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | Hall Polarity | no | 0 | 1 | 0 |  | RW |
| 2 | Hall Direction | no | 0 | 1 | 0 |  | RW |
| 3 | Hall Interpolation | no | 0 | 1 | 1 |  | RW |
| 4 | Hall PHI_E offset | no | -32768 | 32767 | 0 |  | RW |

<!-- image -->

## 9.1.15 Object 2080 h : ABN Encoder Settings

Using this object all necessary encoder parameters can be set. Check and set these parameters if your motor is equipped with an encoder. It is then also possible to choose between different encoder initialization modes.

Encoder Initialization Modes

Table 75: Encoder Initialization Modes

| 0 | Estimate offset |
| - | - |
| 1 | Use offset |
| 2 | Use hall |

Object Description

Table 76: Object Description (2080 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2080 h | ABN Encoder Settings | Variable | Record |

Entry Description

Table 77: Entry Description (2080 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | Encoder Direction | no | 0 | 1 | 0 |  | RW |
| 2 | Encoder Steps | no | 0 | 65535 | 8192 |  | RW |
| 3 | Encoder Init Mode | no | 0 | 2 | 0 |  | RW |

## 9.1.16 Object 2101 h : Motor Status Flags

This object provides motor status and error flags. This can be a combination of the bits described in table 78.

Motor Status Flags Bit Name Meaning Object Description Entry Description

| Bit | Name | Meaning |
| - | - | - |
| 0 | Overcurrent | Too high current detected. |
| 1 | Undervoltage | Supply voltage too low. |
| 2 | Overvoltage | Supply voltage too high. |
| 3 | Overtemperature | Maximum driver temperature exceeded. |
| 4 | Motor halted | Motor stopped. |

<!-- image -->

Table 78: Motor Status Flags (2101 h )

| 5 | Hall error | Hall sensor error. |
| - | - | - |
| 6 | Driver error | Motor driver error. |
| 7 | Init error | Motor initialization error. |
| 8 | Stop mode | Motor in stop mode. |
| 9 | Velocity mode | Motor operating in velocity mode. |
| 10 | Position mode | Motor operating in position mode. |
| 11 | Torque mode | Motor operating in torque mode. |
| 12 | Emergency stop | Emergency stop active. |
| 14 | Position end | Target position reached. |
| 15 | Module initialized | Module initialization complete. |
| 17 | IIT exceeded | IIT limit exceeded. |
| 18 | Brake active | Brake output active. |

Table 79: Object Description (2101 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2101 h | Device State | Variable | UNSIGNED32 |

Table 80: Entry Description (2101 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | 0...3FFFF h | 0 |

## 9.1.17 Object 2102 h : Open Loop Commutation Angle

This object shows the open loop commutation angle. It is mainly used by the Trinamic motor tuning tools.

Object Description Entry Description

Table 81: Object Description (2102 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2102 h | Open Loop Commutation Angle | Variable | SIGNED16 |

<!-- image -->

Table 82: Entry Description (2102 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Open Loop Commutation Angle | no | -32768 | 32767 | 0 |  | RO |

## 9.1.18 Object 2103 h : Encoder Commutation Angle

This object shows the encoder commutation angle. It is mainly used by the Trinamic motor tuning tools.

Object Description

Table 83: Object Description (2103 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2103 h | Encoder Commutation Angle | Variable | SIGNED16 |

Entry Description

Table 84: Entry Description (2103 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Encoder Commutation Angle | no | -32768 | 32767 | 0 |  | RO |

## 9.1.19 Object 2104 h : Hall Commutation Angle

This object shows the hall sensor commutation angle. It is mainly used by the Trinamic motor tuning tools.

Object Description

Table 85: Object Description (2104 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2104 h | Hall Commutation Angle | Variable | SIGNED16 |

Entry Description

Table 86: Entry Description (2104 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | Hall Commutation Angle | no | -32768 | 32767 | 0 |  | RO |

<!-- image -->

## 9.1.20 Object 270E h : Analog Inputs

Object Description

Table 87: Object Description (270E h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 270E h | Analog Inputs | Variable | Record |

Entry Description

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | ADC_IN_0 | no | 0 | 4095 | 0 |  | R |
| 2 | ADC_IN_1 | no | 0 | 4095 | 0 |  | R |
| 3 | ADC_phase_A | no | 0 | 4095 | 0 |  | R |
| 4 | ADC_phase_B | no | 0 | 4095 | 0 |  | R |
| 5 | ADC_phase_C | no | 0 | 4095 | 0 |  | R |
| 6 | ADC_VSupply | no | 0 | 4095 | 0 |  | R |
| 7 | ADC_Temp | no | 0 | 4095 | 0 |  | R |

## 9.1.21 Object 2720 h : Digital IO

Table 88: Entry Description (270E h )

General digital IO settings. Use subindex 1 to enable all digital outputs and subindex to change digital input mode for all pins that are configured to digital input.

DI Mode

| Type 1 ant Type 3 |
| - |
| Type 2 |

Object Description Entry Description

Table 89: Digital Input Modes

| Index | Name | Object Type |
| - | - | - |
| 2720 h | Digital IO | Record |

Table 90: Object Description (2720 h )

<!-- image -->

Table 91: Entry Description (2720 h )

| Sub- index | Name | Data Type | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - | - |
| 1 | Enable | BOOL | no | 0 | 1 | 0 | - | RW |
| 2 | DI Mode | UNSIGNED8 | no | 0 | 1 | 0 | - | RW |

## 9.1.22 Object 2721 h : DOIx Pin Mode

For each digital IO pin the mode of operation can be configured.

DOIx Pin Mode

Table 92: Digital IO Pin Modes

| 0 | Digital Output (DO) |
| - | - |
| 1 | Digital Input (DI) |
| 2 | Low-leakage, High-impedance |

Object Description

Table 93: Object Description (2721 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2721 h | DOIx Pin Mode | Array | UNSIGNED8 |

Entry Description

Table 94: Entry Description (2721 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | DOI1 | no | 0 | 2 | 0 | - | RW |
| 2 | DOI2 | no | 0 | 2 | 0 | - | RW |
| 3 | DOI3 | no | 0 | 2 | 0 | - | RW |
| 4 | DOI4 | no | 0 | 2 | 0 | - | RW |

## 9.1.23 Object 2722 h : DOIx Output Mode

For each digital IO pin that is configured as output the output mode can be configured.

<!-- image -->

DOIx Pin Mode

Table 95: Digital IO Pin Modes

| 0 | High-side |
| - | - |
| 1 | High-side with 2x inrush current for t_INRUSH time |
| 2 | Active clamp push-pull |
| 3 | Simple push-pull |

Object Description

Table 96: Object Description (2722 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2722 h | DOIx Output Mode | Array | UNSIGNED8 |

Entry Description

Table 97: Entry Description (2722 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 1 | DOI1 | no | 0 | 3 | 0 | - | RW |
| 2 | DOI2 | no | 0 | 3 | 0 | - | RW |
| 3 | DOI3 | no | 0 | 3 | 0 | - | RW |
| 4 | DOI4 | no | 0 | 3 | 0 | - | RW |

## 9.1.24 Object 2723 h : DOIx Output Level

For each digital IO pin that is configured as output the output level can be changed.

Bit Definitions Object Description Entry Description

| Bit | Description |
| - | - |
| 0 | DOI1 |
| 1 | DOI2 |
| 2 | DOI3 |
| 3 | DOI4 |

Table 98: Bit Definitions (2723 h ))

<!-- image -->

Table 99: Object Description (2723 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2723 h | DOIx Output Level | Var | UNSIGNED8 |

Table 100: Entry Description (2723 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | DOIx Output Level | yes | 0 | 15 | 0 | - | RW |

## 9.1.25 Object 2724 h : DOIx Input Status

For each digital IO pin the input status can be retrieved.

Bit Definitions Object Description Entry Description h ))

Table 101: Bit Definitions (2724

| Bit | Description |
| - | - |
| 0 | DOI1 |
| 1 | DOI2 |
| 2 | DOI3 |
| 3 | DOI4 |

Table 102: Object Description (2724 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2724 h | DOIx Input Status | Var | UNSIGNED8 |

Table 103: Entry Description (2724 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | DOIx Input Status | yes | 0 | 15 | 0 | - | R |

<!-- image -->

## 9.1.26 Object 2730 h : AOI0 Mode

Sets the mode for the DAC at pin AOI0.

AOI0 Mode

| 0 | High Impedance |
| - | - |
| 1 | Reserved, DO NOT USE! |
| 2 | Analog output voltage mode, ± 12.5V setting |
| 3 | Analog output current mode, ± 25mA setting |
| 4 | Analog output current mode, ± 2.5mA setting |

Object Description

Table 105: Object Description (2730 h )

Table 104: AOI0 Modes

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2730 h | AOI0 Mode | Var | UNSIGNED8 |

Entry Description

Table 106: Entry Description (2730

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | AOI0 Mode | no | 0 | 4 | 0 | - | RW |

## 9.1.27 Object 2731 h : DAC value

Sets value for the DAC at pin AOI0.

Object Description h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2731 h | DAC value | Var | SIGNED32 |

Table 107: Object Description (2731 h )

<!-- image -->

Entry Description

Table 108: Entry Description (2731 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | DAC value | yes | -131072 | 131071 | 0 | - | RW |

## 9.1.28 Object 2732 h : DAC Calibration

Gain and offset calibration of the DAC.

Object Description Entry Description

Table 109: Object Description (2732 h )

| Index | Name | Object Type |
| - | - | - |
| 2732 h | DAC Calibration | Record |

Table 110: Entry Description (2732 h )

| Sub- index | Name | Data Type | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - | - |
| 1 | Gain | UNSIGNED32 | no | 0 | 262143 | 256250 | - | RW |
| 2 | Offset | SIGNED32 | no | -131072 | 131071 | 0 | - | RW |

## 9.1.29 Object 2740 h : AI1/AI2 Mode

Sets the mode for the ADC at pins AI1/AI2.

AI1/AI2 Mode Object Description Entry Description

Table 111: AI1/AI2 Modes -* only ± 15V can be measured effectively

| 0 | Power Down |
| - | - |
| 1 | Analog input differential ± 25V * (Channel 1) |
| 2 | Analog input differential ± 2.5V (Channel 2) |
| 3 | Analog input differential ± 500mV (Channel 2) |
| 4 | Analog input differential ± 250mV (Channel 2) |
| 5 | Analog input differential ± 125mV (Channel 2) |

<!-- image -->

Table 112: Object Description (2740 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2740 h | AI1/AI2 Mode | Var | UNSIGNED8 |

Table 113: Entry Description (2740 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | AI1/AI2 Mode | no | 0 | 5 | 0 | - | RW |

## 9.1.30 Object 2741 h : ADC value

Retrieves the value of the ADC at pin AI1/AI2.

Object Description

Table 114: Object Description (2741 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 2741 h | ADC value | Var | SIGNED32 |

Entry Description

Table 115: Entry Description (2741 h )

| Sub- index | Name | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - |
| 0 | ADC value | yes | -8388608 | 8388607 | 0 | - | R |

## 9.1.31 Object 2742 h : ADC Ch1 Calibration

Gain and offset calibration of the first ADC channel.

Object Description Entry Description

Table 116: Object Description (2742 h )

| Index | Name | Object Type |
| - | - | - |
| 2742 h | ADC Ch1 Calibration | Record |

<!-- image -->

Table 117: Entry Description (2742 h )

| Sub- index | Name | Data Type | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - | - |
| 1 | Gain | UNSIGNED32 | no | 0 | 16777215 | 256250 | - | RW |
| 2 | Offset | SIGNED32 | no | -8388608 | 8388607 | 0 | - | RW |

## 9.1.32 Object 2743 h : ADC Ch2 Calibration

Gain and offset calibration of the second ADC channel.

Object Description Entry Description

Table 118: Object Description (2743 h )

| Index | Name | Object Type |
| - | - | - |
| 2743 h | ADC Ch2 Calibration | Record |

Table 119: Entry Description (2743 h )

| Sub- index | Name | Data Type | PDO Mapping | Min | Max | Default | Unit | Access |
| - | - | - | - | - | - | - | - | - |
| 1 | Gain | UNSIGNED32 | no | 0 | 16777215 | 256250 | - | RW |
| 2 | Offset | SIGNED32 | no | -8388608 | 8388607 | 0 | - | RW |

<!-- image -->

## 10 Profile Specific Area

The following operating modes (selectable via object 6060 h , please see 10.1.6) are implemented on the TMCM-1617-GRIP-REF:

The profile segment contains CiA-402 standard motion control objects. These objects control the motion control functions of the TMCM-1617-GRIP-REF. Since it is not possible to operate the modes in parallel, the user is able to activate the required function by selecting a mode of operation. The control device writes to the modes of operation object in order to select the operation mode. The drive device provides the modes of operation display object to indicate the actual activated operation mode. Controlword, statusword, and set-points are used mode-specific. This implies the responsibility of the control device to avoid inconsistencies and erroneous behavior.

- Profile position mode (pp)
- Cyclic position mode (csp)
- Profile velocity mode (pv)
- Cyclic velocity mode (csv)

## 10.1 Detailed Object Specifications

- Cyclic torque mode (cst)

## 10.1.1 Object 605A h : Quick Stop Option Code

This object indicates what action is performed when the quick stop function is executed. The slow down ramp is the deceleration value of the used mode of operation. The following quick stop option codes are supported in the current version of the CANopen firmware:

Value Definition

Table 120: Value Description (605A h )

| Value | Definition |
| - | - |
| 1 | Slow down on slow down ramp and transit into switch on disabled |
| 2 | Slow down on quick stop ramp and transit into switch on disabled |
| 5 | Slow down on slow down ramp and stay in quick stop active ) |
| 6 | Slow down on quick stop ramp and stay in quick stop active |

Object Description

Table 121: Object Description (605A h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 605A h | Quick stop option code | Variable | SIGNED16 |

<!-- image -->

Entry Description

Table 122: Entry Description (605A h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 1/2/5/6 | 2 |

## 10.1.2 Object 605B h : Shutdown Option Code

This object indicates what action is performed if there is a transition from operation enabled state to ready to switch on state . The shutdown option code always has the value 0 as only this is supported.

Value Definition

Table 123: Value Description (605B h )

| Value | Definition |
| - | - |
| 0 | Disable drive function (switch off the power stage) |

Object Description

Table 124: Object Description (605B h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 605B h | Shutdown option code | Variable | UNSIGNED16 |

Entry Description

Table 125: Entry Description (605B h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0 | 0 |

## 10.1.3 Object 605C h : Disable Operation Option Code

This object indicates what action is performed if there is a transition from operation enabled state to switched on state. The disable operation option code always has the value 1 as only this is supported. The slow down ramp is the deceleration value of the used mode of operation.

Value Definition Object Description Entry Description

| Value | Definition |
| - | - |
| 1 | Slow down on slow down ramp |

Table 126: Value Description (605C h )

<!-- image -->

Table 127: Object Description (605C h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 605C h | Disable operation option code | Variable | UNSIGNED16 |

Table 128: Entry Description (605C h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 1 | 1 |

## 10.1.4 Object 605D h : Halt Option Code

This object indicates what action is performed when the halt function is executed. The slow down ramp is the deceleration value of the used mode of operation.

Value Definition

Table 129: Value Description (605D h )

| Value | Definition |
| - | - |
| 1 | Slow down on slow down ramp and stay in operation enabled |

Object Description

Table 130: Object Description (605D h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 605D h | Halt option code | Variable | UNSIGNED16 |

Entry Description

Table 131: Entry Description (605D h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 1 | 1 |

## 10.1.5 Object 605E h : Fault Reaction Option Code

This object indicates what action is performed when fault is detected in the power drive system. The slow downrampisthedeceleration value of the used mode of operation. The fault reaction option code always has the value 2 as only this is supported.

<!-- image -->

Value Definition

Table 132: Value Description (605E h )

| Value | Definition |
| - | - |
| 2 | Slow down on quick stop ramp |

Object Description

Table 133: Object Description (605E h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 605E h | Fault reaction option code | Variable | UNSIGNED16 |

Entry Description

Table 134: Entry Description (605E h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 2 | 2 |

## 10.1.6 Object 6060 h : Modes of Operation

This object indicates the requested operation mode. Supported operating modes are:

Value Definition

Table 135: Value Description (6060 h )

| Value | Mode |
| - | - |
| 0 | No mode |
| 1 | Profile position mode (pp) |
| 3 | Profile velocity mode (pv) |
| 8 | Cyclic synchronous position mode (csp) |
| 9 | Cyclic synchronous velocity mode (csv) |
| 10 | Cyclic synchronous torque mode (cst) |

The motor will not run when the operating mode is set to 0. It will be stopped when the motor is running in one of the supported operating modes and the operating mode is then switched to 0.

<!-- image -->

Object Description

Table 136: Object Description (6060 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6060 h | Modes of operation | Variable | SIGNED8 |

Entry Description

Table 137: Entry Description (6060 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | refer to CiA-402 | see table 135 | 0 |

## 10.1.7 Object 6061 h : Modes of Operation Display

This object shows the operating mode that is currently set.

Value Definition

Table 138: Value Description (6061 h )

| Value | Mode |
| - | - |
| 0 | No mode |
| 1 | Profile position mode (pp) |
| 3 | Profile velocity mode (pv) |
| 8 | Cyclic synchronous position mode (csp) |
| 9 | Cyclic synchronous velocity mode (csv) |
| 10 | Cyclic synchronous torque mode (cst) |

The motor will not run when the operating mode is set to 0. It will be stopped when the motor is running in one of the supported operating modes and the operating mode is then switched to 0.

Object Description Entry Description

Table 139: Object Description (6061 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6061 h | Modes of operation display | Variable | SIGNED8 |

<!-- image -->

Table 140: Entry Description (6061 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | refer to CiA-402 | see table 138 | 0 |

## 10.1.8 Object 606A h : Sensor Selection Code

Value Definition

This object provides the source of the position sensor actual value. It selects whether an encoder is to be used or not.

Table 141: Value Description (606A h )

| Value | Mode |
| - | - |
| 0 | Encoder used |
| -1 | No encoder |

Object Description

Table 142: Object Description (606A h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 606A h | Sensor selection code | Variable | SIGNED16 |

Entry Description

Table 143: Entry Description (606A h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0/-1 | -1 |

## 10.1.9 Object 608F h : Position Encoder Resolution

This object defines the resolution of the encoder. The position encoder resolution is calculated by the following formula:

position encoder resolution = encoder increments motor revolutions

All values are dimensionless.

<!-- image -->

Object Description Entry Description

Table 144: Object Description (608F h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 608F h | Position Encoder Resolution | Array | UNSIGNED32 |

Table 145: Entry Description (608F h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 0 | Highest sub-index supported | ro | no | 2 | 2 |
| 1 | Encoder increments | rw | no | 0...2147483647 | 1 |
| 2 | Motor revolutions | ro | no | 1 | 1 |

## 10.1.10 Object 60FD h : Digital Inputs

Object Description

This object contains the states of the digital inputs of the module. Starting from bit 0, every bit reflects the state of one digital input. The number of valid bits depends on the number of digital inputs on the module used.

Table 146: Object Description (60FD h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60FD h | Digital inputs | Variable | UNSIGNED32 |

Entry Description

Table 147: Entry Description (60FD h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | mappable | UNSIGNED32 | 0 |

## 10.1.11 Object 6502 h : Supported Drive Modes

This object provides information on the supported drive modes. A bit that is set means that the mode is supported, a bit that is not set means that the mode is not supported by the drive.

<!-- image -->

Value Definition

Table 148: Value Definition (6502 h )

| Bit | Mode |
| - | - |
| 0 | Profile position mode (pp) |
| 1 | Velocity mode (vl) |
| 2 | Profile velocity mode (pv) |
| 3 | Torque mode (tq) |
| 4 | Reserved |
| 5 | Homing mode (hm) |
| 6 | Interpolated position mode (ip) |
| 7 | Cyclic synchronous position mode (csp) |
| 8 | Cyclic synchronous velocity mode (csv) |
| 9 | Cyclic synchronous torque mode (cst) |

Object Description

Table 149: Object Description (6502 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6502 h | Supported drive modes | Variable | UNSIGNED32 |

Entry Description

Table 150: Entry Description (6502 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | no | UNSIGNED32 | Depends on supported modes. |

<!-- image -->

## 11 Profile Position Mode

Please refer to object 6060 h (section 10.1.6) for information about how to choose an operation mode. Object 6061 h (section 10.1.7) shows the operation mode that is set.

A target position is applied to the trajectory generator. It is generating a position demand value for the position control loop described in the position control function.

## 11.1 Detailed Object Specifications

The following text offers detailed object specifications. For a better understanding, it is necessary to see how the state machine works.

Figure 9: DS402 Finite State Machine

<!-- image -->

- Commands directing a change in state are processed completely and the new state achieved before additional state change commands are processed.

## Notes on state transitions:

- Transitions 0 and 1 occur automatically at drive power-on or reset. Transition 14 occurs automatically, too. All other state changes must be directed by the host.
- Drive function enabled indicates that current is available for the motor and profile position and profile velocity reference values may be processed.
- Drive function disabled indicates that no current is being supplied to the motor.

<!-- image -->

## 11.1.1 Object 6040 h : Control Word

This object indicates the received command controlling the power drive system finite state automaton (PDS FSA). The CiA-402 state machine can be controlled using this object. Please refer to figure 9 for detailed information.

Structure of the Control Word

Legend: nu=not used; r=reserved; oms=operation mode specific; h=halt; fr=fault reset; eo=enable operation; qs=quick stop; ev=enable voltage; so=switch on.

Table 151: Structure of the Control Word in pp Mode

| 15 | 11 10 | 9 | 8 | 7 | 6 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - |
| nu | r | oms | h | fr | oms |  | eo | qs | ev | so |
| MSB |  |  |  |  |  |  |  |  |  | LSB |

Operation Mode specific Bits in pp Mode

Table 152: Operation Mode specific Bits in pp Mode

| Bit | Name | Definition |
| - | - | - |
| 4 | New set point | 0-to-1: the next positioning will be started. |
| 5 | Change immediately | Not supported. |
| 6 | Absolute / relative | 0: New position is absolute. 1: New position is relative. |
| 9 | Change set point | Not supported. |

Command Coding Object Description Entry Description

Table 153: Command Coding

| Command | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Transitions |
| - | - | - | - | - | - | - |
|  | Bit 7 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |  |
| Shutdown | 0 | x | 1 | 1 | 0 | 2,6,8 |
| Switch on | 0 | 0 | 1 | 1 | 1 | 3 |
| Switch on & enable operation | 0 | 1 | 1 | 1 | 1 | 3, 4 |
| Disable voltage | 0 | x | x | 0 | x | 7,9,10,12 |
| Quick stop | 0 | x | 0 | 1 | x | 7,10,11 |
| Disable operation | 0 | 0 | 1 | 1 | 1 | 5 |
| Enable operation | 0 | 1 | 1 | 1 | 1 | 4, 16 |
| Fault reset | 0-to-1 | x | x | x | x | 15 |

<!-- image -->

Table 154: Object Description (6040 h in pp Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6040 h | Controlword | Variable | UNSIGNED16 |

Table 155: Entry Description (6040 h in pp Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See command coding above. | See command coding above. |

## 11.1.2 Object 6041 h : Status Word

For more information about the coding please refer to the CANopen Drives and motion control device profile, part 2.

This object provides the status of the PDS FSA. It reflects the status of the CiA-402 state machine. Please refer to figure 9 for detailed information. The object is structured as defined below.

Structure of the Status Word

Legend: nu=not used; r=reserved; oms=operation mode specific; h=halt; fr=fault reset; oe=operation enable; qs=quick stop; ve=voltage enable; so=switch on.

Table 156: Structure of the Staus Word in pp Mode

| 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| dir | mot | oms |  | ila | tr | rm | ms | w | sod | qs | ve | f | oe | so | rtso |
| MSB |  |  |  |  |  |  |  |  |  |  |  |  |  |  | LSB |

Trinamic Specific Bits Operation Mode specific Bits in pp Mode State Coding Object Description

Table 157: Trinamic Specific Bits

| Bit | Name | Definition |
| - | - | - |
| 14 | Motor activity | 0: Motor stands still. 1: Motor rotates. |
| 15 | Direction of rotation | This bit shows the direction of rotation. |

<!-- image -->

Table 158: Operation Mode specific Bits in pp Mode

| Bit | Name | Definition |
| - | - | - |
| 10 | Target reached | Set when the motor is within the position window. |
| 12 | Set point acknowledged | 0: Set point processed. 1: Set point still in process. |
| 13 | Following error | Not supported. |

Table 160: Object Description (6041 h in pp Mode)

Table 159: State Coding

| Status word | FSA state |
| - | - |
| xxxx xxxx x0xx 0000 h | Not ready to switch on |
| xxxx xxxx x1xx 0000 h | Switch on disabled |
| xxxx xxxx x01x 0001 h | Ready to switch on |
| xxxx xxxx x01x 0011 h | Switched on |
| xxxx xxxx x01x 0111 h | Operation enabled |
| xxxx xxxx x00x 0111 h | Quick stop active |
| xxxx xxxx x0xx 1111 h | Fault reaction active |
| xxxx xxxx x0xx 1000 h | Fault |

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6041 h | Controlword | Variable | UNSIGNED16 |

Entry Description

Table 161: Entry Description (6041 h in pp Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See state coding above. | See state coding above. |

## 11.1.3 Object 6062 h : Position Demand Value

This object provides the demanded position value. The value is given in microsteps. Object 6062 h indicates the actual position that the motor should have. It is not to be confused with objects 6063 h and 6064 h .

<!-- image -->

Object Description

Table 162: Object Description (6062 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6062 h | Position Demand Value | Variable | SIGNED32 |

Entry Description

Table 163: Entry Description (6062 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 11.1.4 Object 6063 h : Position Actual Internal Value

This object provides the demanded position value. The value is given in microsteps. It is the same as object 6062 h .

Object Description

Table 164: Object Description (6063 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6063 h | Position Actual Internal Value | Variable | SIGNED32 |

Entry Description

Table 165: Entry Description (6063 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 11.1.5 Object 6064 h : Position Actual Value

This object provides the actual value of the position measurement device. It always contains the same value as object 6063 h .

Object Description Entry Description

Table 166: Object Description (6064 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6064 h | Position Actual Value | Variable | SIGNED32 |

<!-- image -->

Table 167: Entry Description (6064 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 11.1.6 Object 6065 h : Following Error Window

When the difference between motor position (object 6062 h ) and encoder position (object 6063 h or 6064 h ) is greater than the value set here, the motor will be stopped and an emergency message will be sent. Setting this object to zero will turn off this feature completely.

This object indicates the configured range of tolerated position values symmetrically to the position demand value. If the position actual value is out of the following error window, a following error occurs. A following error may occur when a drive is blocked, unreachable profile velocity occurs, or at wrong closedloop coefficients. The value shall be given in microsteps.

## Note

Setting this object to a too low value will lead to false alarms.

Object Description

Table 168: Object Description (6065 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6065 h | Following Error Window | Variable | UNSIGNED32 |

Entry Description

Table 169: Entry Description (6065 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0...2147483647 | 0 |

## 11.1.7 Object 6067 h : Position Window

This object indicates the configured symmetrical range of accepted positions relative to the target position. If the actual value of the position encoder is within the position window, this target position is regarded as having been reached. The value is given in increments. If the value of the position window is FFFFFFFF h , the position window control is switched off. If this object is set to zero, the target reached event will be signaled when the demand position (6062 h ) has reached the target position (6064 h ). When the position window is set to a value greater than zero, the target reached event will be signaled when the actual encoder position value (6064 h ) is within ( target \_ position -position \_ window ) and ( target \_ position + position \_ window ) .

<!-- image -->

Object Description

Table 170: Object Description (6067 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6067 h | Position Window | Variable | UNSIGNED32 |

Entry Description

Table 171: Entry Description (6067 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | FFFFFFFF h |

## 11.1.8 Object 6068 h : Position Window Time

This object indicates the configured time, during which the actual position within the position window is measured. The value is given in ms. If this object is set to a value greater than zero and also the position window (6067 h ) is set to a value greater than zero the target reached event will not be signaled until the actual position (6064 h ) is at least as many milliseconds within the position window as defined by this object.

Object Description

Table 172: Object Description (6068 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6068 h | Position Window Time | Variable | UNSIGNED16 |

Entry Description

Table 173: Entry Description (6068 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED16 | 0 |

## 11.1.9 Object 606C h : Velocity Actual Value

This object shows the actual velocity value of the motor. The value is given in units of pps.

Object Description Entry Description

Table 174: Object Description (606C h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 606C h | Velocity Actual Value | Variable | SIGNED32 |

<!-- image -->

Table 175: Entry Description (606C h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 11.1.10 Object 607A h : Target Position

The target position is the position that the drive should move to in profile position mode using the current settings of motion control parameters (such as velocity, acceleration, deceleration, motion profile type etc.). The value of this object is interpreted as absolute or relative depending on the abs/rel flag in the controlword. It is given in microsteps.

Object Description

Table 176: Object Description (607A h in pp Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607A h | Target Position | Variable | SIGNED32 |

Entry Description

Table 177: Entry Description (607A h in pp Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | Refer to CiA402-3 | SIGNED32 | 0 |

## 11.1.11 Object 607D h : Software Position Limit

This object indicates the configured maximal and minimal software position limits. These parameters define the absolute position limits for the position demand value and the position actual value. Every new target position is checked against these limits. The limit positions are always relative to the machine homeposition. Before being compared with the target position, they are corrected internally by the home offset as follows:

Corrected \_ min \_ position \_ limit = min \_ position \_ limit -home \_ offset Corrected \_ max \_ position \_ limit = max \_ position \_ limit -home \_ offset

Object Description Entry Description

Table 178: Object Description (607D h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607D h | Software Position Limit | Array | SIGNED32 |

<!-- image -->

Table 179: Entry Description (607D h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 1 | Mininmum Position Limit | rw | no | SIGNED32 | -2147483648 |
| 2 | Maximum Position Limit | rw | no | SIGNED32 | 2147483647 |

## 11.1.12 Object 6081 h : Profile Velocity

This object indicates the configured velocity normally attained at the end of the acceleration ramp during a profiled motion and is valid for both directions of motion. The profile velocity is the maximum velocity used when driving to a new position. It is given in units of pps 2 .

Object Description

Table 180: Object Description (6081 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6081 h | Profile Velocity | Variable | UNSIGNED32 |

Entry Description

Table 181: Entry Description (6081 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 0 |

## 11.1.13 Object 6082 h : End Velocity

This object indicates the configured velocity normally attained at the end of the deceleration ramp during a profiled motion and is valid for both directions of motion. The end velocity is the velocity used when reaching the new position. It is given in units of pps.

Object Description

Table 182: Object Description (6082 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6082 h | End Velocity | Variable | UNSIGNED32 |

Entry Description

Table 183: Entry Description (6082 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 0 |

<!-- image -->

## 11.1.14 Object 6083 h : Profile Acceleration

In profile velocity mode, this object also sets the deceleration to be used (the deceleration ramp is always the same as the acceleration ramp in pv mode).

This object indicates the configured acceleration. Object 6083 h sets the maximum acceleration to be used in profile position and profile velocity mode. This value is given using pps 2 units.

Object Description

Table 184: Object Description (6083 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6083 h | Profile Acceleration | Variable | UNSIGNED32 |

Entry Description

Table 185: Entry Description (6083 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 0 |

## 11.1.15 Object 6084 h : Profile Deceleration

This object indicates the configured deceleration. Object 6084 h sets the maximum deceleration to be used in profile positioning mode. This value is given in units of pps 2 .

Object Description

Table 186: Object Description (6084 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6084 h | Profile Deceleration | Variable | UNSIGNED32 |

Entry Description

Table 187: Entry Description (6084 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 0 |

## 11.1.16 Object 6085 h : Quick Stop Deceleration

This object indicates the configured deceleration used to stop the motor when the quick stop function is activated and the quick stop code object 605A h is set to 2 (or 6). The value is given in the same unit as profile acceleration object 6083 h .

<!-- image -->

Object Description

Table 188: Object Description (6085 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6085 h | Quick stop deceleration | Variable | UNSIGNED32 |

Entry Description

Table 189: Entry Description (6085 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 51200 |

## 11.1.17 Object 60F2 h : Positioning Option Code

This object indicates the positioning behaviour in profile position mode. Only bits 0 and 1 (relative option) are supported.

Bit Definitions

Table 190: Bit Definitions of Object 60F2 h

| Bit 1 | Bit 0 | Definition |
| - | - | - |
| 0 | 0 | Positioning moves shall be performed relative to the preceding (internal absolute) tar- get position. |
| 0 | 1 | Positioning moves shall be performed relative to the actual position demand value (ob- ject 6063 h ). |
| 1 | 0 | Positioning moves shall be performed relative to the position actual value (object 6064 h ). |
| 1 | 1 | reserved |

Object Description

Table 191: Object Description (60F2 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60F2 h | Positioning option code | Variable | UNSIGNED16 |

Entry Description

Table 192: Entry Description (60F2 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED16 | 0 |

<!-- image -->

## 11.2 How to move a Motor in pp Mode

Here is a little example that shows how to get a motor running in pp mode. In this little example we assume that the module has been reset (and then switched to pre-operational or operational) by NMT commands before. Please note that the values are decimal.

- If you do not have any limit switches connected, first disable the limit switch inputs by writing 3 to object 2005 h .
- Write 6 to object 6040 h to switch to READY\_TO\_SWITCH\_ON state.
- Select pp mode by writing 1 to object 6060 h .
- Write 7 to object 6040 h to switch to SWITCHED\_ON state.
- Write the desired target position (e.g. 500000) to object 607A h .
- Write 15 to object 6040 h to switch to OPERATION\_ENABLED state.
- Mark the new target position as active by writing 31 to object 6040 h . The motor starts moving now.
- Reset the activation by writing 15 to object 6040 h (this can be done while the motor is still moving).

<!-- image -->

## 12 Profile Velocity Mode

The profile velocity mode covers the following sub-functions:

The profile velocity mode is used to control the velocity of the drive without a special regard of the position. It contains limit functions and trajectory generation.

- Demand value input via trajectory generator.
- Monitoring of velocity actual value using a threshold.
- Monitoring of the profile velocity using a window-function.

The operation of the reference value generator and its input parameters include:

- Profile acceleration
- Profile velocity
- Profile deceleration
- Motion profile type
- Emergency stop

## 12.1 Detailed Object Specifications

This object indicates the received command controlling the power drive system finite state automaton (PDS FSA). The CiA-402 state machine can be controlled using this object. Please refer to figure 9 for detailed information.

## 12.1.1 Object 6040 h : Control Word

In pv mode the control word does not contain any operation mode specific bits.

Structure of the Control Word

Legend: nu=not used; r=reserved; h=halt; fr=fault reset; eo=enable operation; qs=quick stop; ev=enable voltage; so=switch on.

<!-- image -->

Table 193: Structure of the Control Word in pv Mode

<!-- image -->

| 15 | 11 | 10 | 9 | 8 | 7 | 6 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - | - |
| nu | nu | r | r | h | fr |  |  | eo | qs | ev | so |
| MSB | MSB |  |  |  |  |  |  |  |  |  | LSB |

Command Coding

Table 194: Command Coding

| Command | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Transitions |
| - | - | - | - | - | - | - |
|  | Bit 7 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |  |
| Shutdown | 0 | x | 1 | 1 | 0 | 2,6,8 |
| Switch on | 0 | 0 | 1 | 1 | 1 | 3 |
| Switch on & enable operation | 0 | 1 | 1 | 1 | 1 | 3, 4 |
| Disable voltage | 0 | x | x | 0 | x | 7,9,10,12 |
| Quick stop | 0 | x | 0 | 1 | x | 7,10,11 |
| Disable operation | 0 | 0 | 1 | 1 | 1 | 5 |
| Enable operation | 0 | 1 | 1 | 1 | 1 | 4, 16 |
| Fault reset | 0-to-1 | x | x | x | x | 15 |

Object Description

Table 195: Object Description (6040 h in pv Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6040 h | Controlword | Variable | UNSIGNED16 |

Entry Description

Table 196: Entry Description (6040 h in pv Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See command coding above. | See command coding above. |

## 12.1.2 Object 6041 h : Status Word

For more information about the coding please refer to the CANopen Drives and motion control device profile, part 2.

This object provides the status of the PDS FSA. It reflects the status of the CiA-402 state machine. Please refer to figure 9 for detailed information. The object is structured as defined below.

Structure of the Status Word

Legend: nu=not used; r=reserved; oms=operation mode specific; h=halt; fr=fault reset; oe=operation enable; qs=quick stop; ve=voltage enable; so=switch on.

<!-- image -->

Table 197: Structure of the Status Word in pv Mode

| 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| dir | mot | oms |  | ila | tr | rm | ms | w | sod | qs | ve | f | oe | so | rtso |
| MSB |  |  |  |  |  |  |  |  |  |  |  |  |  |  | LSB |

Trinamic Specific Bits

Table 198: Trinamic Specific Bits

| Bit | Name | Definition |
| - | - | - |
| 14 | Motor activity | 0: Motor stands still. 1: Motor rotates. |
| 15 | Direction of rotation | This bit shows the direction of rotation. |

Operation Mode specific Bits in pv Mode

Table 199: Operation Mode specific Bits in pv Mode

| Bit | Name | Definition |
| - | - | - |
| 10 | Target reached | Indicates that the target speed has been reached. |
| 12 | Speed | Not supported. |
| 13 | Max. slippage error | Not supported. |

State Coding

Object Description

Table 201: Object Description (6041 h in pv Mode)

| Status word | FSA state |
| - | - |
| xxxx xxxx x0xx 0000 h | Not ready to switch on |
| xxxx xxxx x1xx 0000 h | Switch on disabled |
| xxxx xxxx x01x 0001 h | Ready to switch on |
| xxxx xxxx x01x 0011 h | Switched on |
| xxxx xxxx x01x 0111 h | Operation enabled |
| xxxx xxxx x00x 0111 h | Quick stop active |
| xxxx xxxx x0xx 1111 h | Fault reaction active |
| xxxx xxxx x0xx 1000 h | Fault |

Table 200: State Coding Entry Description

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6041 h | Controlword | Variable | UNSIGNED16 |

<!-- image -->

Table 202: Entry Description (6041 h in pv Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See state coding above | See state coding above |

## 12.1.3 Object 6062 h : Position Demand Value

This object provides the demanded position value. The value is given in microsteps. Object 6062 h indicates the actual position that the motor should have. It is not to be confused with objects 6063 h and 6064 h .

Object Description

Table 203: Object Description (6062 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6062 h | Position Demand Value | Variable | SIGNED32 |

Entry Description

Table 204: Entry Description (6062 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 12.1.4 Object 6063 h : Position Actual Internal Value

This object provides the demanded position value. The value is given in microsteps. It is the same as object 6062 h .

Object Description

Table 205: Object Description (6063 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6063 h | Position Actual Internal Value | Variable | SIGNED32 |

Entry Description

Table 206: Entry Description (6063 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 12.1.5 Object 6064 h : Position Actual Value

This object provides the actual value of the position measurement device. It always contains the same value as object 6063 h .

<!-- image -->

Object Description

Table 207: Object Description (6064 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6064 h | Position Actual Value | Variable | SIGNED32 |

Entry Description

Table 208: Entry Description (6064 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 12.1.6 Object 6065 h : Following Error Window

When the difference between motor position (object 6062 h ) and encoder position (object 6063 h or 6064 h ) is greater than the value set here, the motor will be stopped and an emergency message will be sent. Setting this object to zero will turn off this feature completely.

This object indicates the configured range of tolerated position values symmetrically to the position demand value. If the position actual value is out of the following error window, a following error occurs. A following error may occur when a drive is blocked, unreachable profile velocity occurs, or at wrong closedloop coefficients. The value shall be given in microsteps.

## Note

Setting this object to a too low value will lead to false alarms.

Object Description

Table 209: Object Description (6065 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6065 h | Following Error Window | Variable | UNSIGNED32 |

Entry Description

Table 210: Entry Description (6065 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | 0...2147483647 | 0 |

## 12.1.7 Object 606C h : Velocity Actual Value

This object shows the actual velocity value of the motor. The value is given in units of pps.

<!-- image -->

Object Description

Table 211: Object Description (606C h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 606C h | Velocity Actual Value | Variable | SIGNED32 |

Entry Description

Table 212: Entry Description (606C h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 12.1.8 Object 607D h : Software Position Limit

This object indicates the configured maximal and minimal software position limits. These parameters define the absolute position limits for the position demand value and the position actual value. Every new target position is checked against these limits. The limit positions are always relative to the machine homeposition. Before being compared with the target position, they are corrected internally by the home offset as follows:

Corrected \_ min \_ position \_ limit = min \_ position \_ limit -home \_ offset Corrected \_ max \_ position \_ limit = max \_ position \_ limit -home \_ offset

Object Description Entry Description

Table 213: Object Description (607D h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607D h | Software Position Limit | Array | SIGNED32 |

Table 214: Entry Description (607D h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 1 | Mininmum Position Limit | rw | no | SIGNED32 | -2147483648 |
| 2 | Maximum Position Limit | rw | no | SIGNED32 | 2147483647 |

## 12.1.9 Object 6083 h : Profile Acceleration

This object indicates the configured acceleration. Object 6083 h sets the maximum acceleration to be used in profile position and profile velocity mode. This value is given using pps 2 units.

<!-- image -->

In profile velocity mode, this object also sets the deceleration to be used (the deceleration ramp is always the same as the acceleration ramp in pv mode).

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6083 h | Profile Acceleration | Variable | UNSIGNED32 |

Object Description

Table 215: Object Description (6083 h )

Entry Description

Table 216: Entry Description (6083 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 0 |

## 12.1.10 Object 6085 h : Quick Stop Deceleration

Object Description

This object indicates the configured deceleration used to stop the motor when the quick stop function is activated and the quick stop code object 605A h is set to 2 (or 6). The value is given in the same unit as profile acceleration object 6083 h .

Table 217: Object Description (6085 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6085 h | Quick stop deceleration | Variable | UNSIGNED32 |

Entry Description

Table 218: Entry Description (6085 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | no | UNSIGNED32 | 51200 |

## 12.1.11 Object 60FF h : Target Velocity

Object Description

This object indicates the configured target velocity and is used as input for the trajectory generator. Object 60FF h sets the target velocity when using profile velocity mode. The drive then accelerates or decelerates to that velocity using the acceleration and deceleration set by objects 6083 h and 6084 h . The values are given in pps units.

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60FF h | Target Velocity | Variable | SIGNED32 |

Table 219: Object Description (60FF h )

<!-- image -->

Entry Description

Table 220: Entry Description (60FF h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | SIGNED32 | 0 |

## 12.2 How to move a Motor in pv Mode

Here is a little example that shows how to get a motor running in pv mode. In this little example we assume that the module has been reset (and then switched to pre-operational or operational) by NMT commands before.

- If you do not have any limit switches connected, first disable the limit switch inputs by writing 3 to object 2005 h .
- Write 6 to object 6040 h to switch to READY\_TO\_SWITCH\_ON state.
- Select pv mode by writing 3 to object 6060 h .
- Write 7 to object 6040 h to switch to SWITCHED\_ON state.
- Write the desired target speed (e.g. 100000) to object 60FF h . The motor now accelerates to that speed.
- Write 15 to object 6040 h to switch to OPERATION\_ENABLED state.
- Stop the motor by writing 0 to object 60FF h .

<!-- image -->

## 13 Cyclic synchronous Position Mode

The main control parameters are the target position (object 607A h , see section 13.1.7) and the interpolation time period (object 60C2 h , see section 13.1.10). The drive automatically sets the velocity in such a manner that the next target position is reached within the interpolation time period. Acceleration and deceleration ramps are not used in this mode.

The cyclic synchronous position mode is used to directly control the position of the motor. It contains limit functions, but not a trajectory generator. The trajectory generator is located in the control device (the master), not in the drive device. In cyclic synchronous manner, the control device provides a target position to the drive device, which performs position control, velocity control and torque control.

The cyclic synchronous position mode covers the following sub-functions:

- Monitoring of the position.
- Position demand value input directly via an object.
- Limiting the position using the software limits or the hardware limit switches.

## 13.1.1 Object 6040 h : Control Word

## 13.1 Detailed Object Specifications

This object indicates the received command controlling the power drive system finite state automaton (PDS FSA). The CiA-402 state machine can be controlled using this object. Please refer to figure 9 for detailed information. The cyclic synchronous position mode does not use any mode specific bits of the control word.

Structure of the Control Word

Legend: nu=not used; h=halt; fr=fault reset; eo=enable operation; qs=quick stop; ev=enable voltage; so=switch on.

<!-- image -->

Table 221: Structure of the Control Word in csp Mode

| 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| - | - | - | - | - | - | - | - | - |
| 15 | 9 | 8 | 7 | 6 | 3 | 2 | 1 | 0 |
| nu | nu | h | fr | nu | eo | qs | ev | so |
| MSB | MSB |  |  |  |  |  |  | LSB |

Command Coding

Table 222: Command Coding

| Command | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Transitions |
| - | - | - | - | - | - | - |
|  | Bit 7 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |  |
| Shutdown | 0 | x | 1 | 1 | 0 | 2,6,8 |
| Switch on | 0 | 0 | 1 | 1 | 1 | 3 |
| Switch on & enable operation | 0 | 1 | 1 | 1 | 1 | 3, 4 |
| Disable voltage | 0 | x | x | 0 | x | 7,9,10,12 |
| Quick stop | 0 | x | 0 | 1 | x | 7,10,11 |
| Disable operation | 0 | 0 | 1 | 1 | 1 | 5 |
| Enable operation | 0 | 1 | 1 | 1 | 1 | 4, 16 |
| Fault reset | 0-to-1 | x | x | x | x | 15 |

Object Description

Table 223: Object Description (6040 h in csp Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6040 h | Controlword | Variable | UNSIGNED16 |

Entry Description

Table 224: Entry Description (6040 h in csp Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See command coding above. | See command coding above. |

## 13.1.2 Object 6041 h : Status Word

For more information about the coding please refer to the CANopen Drives and motion control device profile, part 2.

This object provides the status of the PDS FSA. It reflects the status of the CiA-402 state machine. Please refer to figure 9 for detailed information. The object is structured as defined below.

Structure of the Status Word

Legend: nu=not used; r=reserved; oms=operation mode specific; h=halt; fr=fault reset; oe=operation enable; qs=quick stop; ve=voltage enable; so=switch on.

<!-- image -->

Table 225: Structure of the Status Word in csp Mode

| 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| dir | mot | oms |  | ila | r | rm | ms | w | sod | qs | ve | f | oe | so | rtso |
| MSB |  |  |  |  |  |  |  |  |  |  |  |  |  |  | LSB |

Trinamic Specific Bits

Table 226: Trinamic Specific Bits

| Bit | Name | Definition |
| - | - | - |
| 14 | Motor activity | 0: Motor stands still. 1: Motor rotates. |
| 15 | Direction of rotation | This bit shows the direction of rotation. |

Operation Mode specific Bits in csp Mode

Table 227: Operation Mode specific Bits in csp Mode

| Bit | Name | Definition |
| - | - | - |
| 10 | Reserved | Not used. |
| 12 | Target position ignored | 0: Target position ignored. 1: Target position used as input to position controller. |
| 13 | Following error | 0: No following error. 1: Following error. |

State Coding

Object Description

Table 229: Object Description (6041 h in csp Mode)

| Status word | FSA state |
| - | - |
| xxxx xxxx x0xx 0000 h | Not ready to switch on |
| xxxx xxxx x1xx 0000 h | Switch on disabled |
| xxxx xxxx x01x 0001 h | Ready to switch on |
| xxxx xxxx x01x 0011 h | Switched on |
| xxxx xxxx x01x 0111 h | Operation enabled |
| xxxx xxxx x00x 0111 h | Quick stop active |
| xxxx xxxx x0xx 1111 h | Fault reaction active |
| xxxx xxxx x0xx 1000 h | Fault |

Table 228: State Coding

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6041 h | Controlword | Variable | UNSIGNED16 |

<!-- image -->

Entry Description

Table 230: Entry Description (6041 h in csp Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See state coding above | See state coding above |

## 13.1.3 Object 6062 h : Position Demand Value

This object provides the demanded position value. The value is given in microsteps. Object 6062 h indicates the actual position that the motor should have. It is not to be confused with objects 6063 h and 6064 h .

Object Description

Table 231: Object Description (6062 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6062 h | Position Demand Value | Variable | SIGNED32 |

Entry Description

Table 232: Entry Description (6062 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 13.1.4 Object 6063 h : Position Actual Internal Value

This object provides the demanded position value. The value is given in microsteps. It is the same as object 6062 h .

Object Description

Table 233: Object Description (6063 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6063 h | Position Actual Internal Value | Variable | SIGNED32 |

Entry Description

Table 234: Entry Description (6063 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 13.1.5 Object 6064 h : Position Actual Value

This object provides the actual value of the position measurement device. It always contains the same value as object 6063 h .

<!-- image -->

Object Description

Table 235: Object Description (6064 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6064 h | Position Actual Value | Variable | SIGNED32 |

Entry Description

Table 236: Entry Description (6064 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 13.1.6 Object 606C h : Velocity Actual Value

This object shows the actual velocity value of the motor. The value is given in units of pps.

Object Description

Table 237: Object Description (606C h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 606C h | Velocity Actual Value | Variable | SIGNED32 |

Entry Description

Table 238: Entry Description (606C h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 13.1.7 Object 607A h : Target Position

The target position is the position that the drive should move to in cyclic synchronous position mode using the current interpolation time period. In csp mode this value is always interpreted as an absolute value.

Object Description Entry Description

Table 239: Object Description (607A h in csp Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607A h | Target Position | Variable | SIGNED32 |

<!-- image -->

Table 240: Entry Description (607A h in csp Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | Refer to CiA402-3 | SIGNED32 | 0 |

## 13.1.8 Object 607D h : Software Position Limit

This object indicates the configured maximal and minimal software position limits. These parameters define the absolute position limits for the position demand value and the position actual value. Every new target position is checked against these limits. The limit positions are always relative to the machine homeposition. Before being compared with the target position, they are corrected internally by the home offset as follows:

Corrected \_ min \_ position \_ limit = min \_ position \_ limit -home \_ offset Corrected \_ max \_ position \_ limit = max \_ position \_ limit -home \_ offset

Object Description Entry Description

Table 241: Object Description (607D h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607D h | Software Position Limit | Array | SIGNED32 |

Table 242: Entry Description (607D h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 1 | Mininmum Position Limit | rw | no | SIGNED32 | -2147483648 |
| 2 | Maximum Position Limit | rw | no | SIGNED32 | 2147483647 |

## 13.1.9 Object 60B0 h : Position Offset

This object provides an offset to the target position (object 607A h , see section 13.1.7)). The value is given in microsteps and will be added to the target position.

Object Description Entry Description

Table 243: Object Description (60B0 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60B0 h | Offset Torque | Variable | SIGNED32 |

<!-- image -->

Table 244: Entry Description (60B0 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | yes | -2147483648...2147483647 | 0 |

## 13.1.10 Object 60C2 h : Interpolation Time Period

This object indicates the interpolation cycle time. The interpolation time period (sub-index 01 h ) is given in 10 interpolation \_ time \_ index s. The interpolation time index (sub-index 02 h ) is dimensionless.

Object Description

Table 245: Object Description (60C2 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60C2 h | Offset Torque | Vecord | Interpolation time period record (0080 h ) |

Entry Description

Table 246: Entry Description (60C2 h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 0 | Highest sub-index supported | ro | no | UNSIGNED8 | 2 |
| 1 | Interpolation time period value | rw | no | UNSIGNED8 | 1 |
| 2 | Interpolation time index | rw | no | -3...3 | -3 |

<!-- image -->

## 14 Cyclic synchronous Velocity Mode

The main control parameters are the target velocity (object 60FF h , see section 14.1.4) and the interpolation time period (object 60C2 h , see section 14.1.7). The drive automatically sets the acceleration in such a manner that the next target velocity is reached within the interpolation time period. Acceleration and deceleration ramps are not used in this mode.

The cyclic synchronous velocity mode is used to directly control the velocity of the motor. It contains limit functions, but not a trajectory generator. The trajectory generator is located in the control device (the master), not in the drive device. In cyclic synchronous manner, the control device provides a target velocity to the drive device, which performs position control, velocity control and torque control.

The cyclic synchronous velocity mode covers the following sub-functions:

- Monitoring of the position.
- Velocity demand value input directly via an object.
- Limiting the position using the software limits or the hardware limit switches.

## 14.1.1 Object 6040 h : Control Word

## 14.1 Detailed Object Specifications

This object indicates the received command controlling the power drive system finite state automaton (PDS FSA). The CiA-402 state machine can be controlled using this object. Please refer to figure 9 for detailed information. The cyclic synchronous velocity mode does not use any mode specific bits of the control word.

Structure of the Control Word

Legend: nu=not used; h=halt; fr=fault reset; eo=enable operation; qs=quick stop; ev=enable voltage; so=switch on.

<!-- image -->

Table 247: Structure of the Control Word in csv Mode

<!-- image -->

| 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| - | - | - | - | - | - | - | - | - |
| 15 | 9 | 8 | 7 | 6 | 3 | 2 | 1 | 0 |
| nu | nu | h | fr | nu | eo | qs | ev | so |
| MSB | MSB |  |  |  |  |  |  | LSB |

Command Coding

Table 248: Command Coding

| Command | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Transitions |
| - | - | - | - | - | - | - |
|  | Bit 7 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |  |
| Shutdown | 0 | x | 1 | 1 | 0 | 2,6,8 |
| Switch on | 0 | 0 | 1 | 1 | 1 | 3 |
| Switch on & enable operation | 0 | 1 | 1 | 1 | 1 | 3, 4 |
| Disable voltage | 0 | x | x | 0 | x | 7,9,10,12 |
| Quick stop | 0 | x | 0 | 1 | x | 7,10,11 |
| Disable operation | 0 | 0 | 1 | 1 | 1 | 5 |
| Enable operation | 0 | 1 | 1 | 1 | 1 | 4, 16 |
| Fault reset | 0-to-1 | x | x | x | x | 15 |

Object Description

Table 249: Object Description (6040 h in csv Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6040 h | Controlword | Variable | UNSIGNED16 |

Entry Description

Table 250: Entry Description (6040 h in csv Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See command coding above. | See command coding above. |

## 14.1.2 Object 6041 h : Status Word

For more information about the coding please refer to the CANopen Drives and motion control device profile, part 2.

This object provides the status of the PDS FSA. It reflects the status of the CiA-402 state machine. Please refer to figure 9 for detailed information. The object is structured as defined below.

Structure of the Status Word

Legend: nu=not used; r=reserved; oms=operation mode specific; h=halt; fr=fault reset; oe=operation enable; qs=quick stop; ve=voltage enable; so=switch on.

<!-- image -->

Table 251: Structure of the Status Word in csv Mode

| 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| dir | mot | oms |  | ila | r | rm | ms | w | sod | qs | ve | f | oe | so | rtso |
| MSB |  |  |  |  |  |  |  |  |  |  |  |  |  |  | LSB |

Trinamic Specific Bits

Table 252: Trinamic Specific Bits

| Bit | Name | Definition |
| - | - | - |
| 14 | Motor activity | 0: Motor stands still. 1: Motor rotates. |
| 15 | Direction of rotation | This bit shows the direction of rotation. |

Operation Mode specific Bits in csv Mode

Table 253: Operation Mode specific Bits in csv Mode

| Bit | Name | Definition |
| - | - | - |
| 10 | Reserved | Not used. |
| 12 | Target position ignored | 0: Target velocity ignored. 1: Target velocity used as input to velocity controller. |
| 13 | Reserved | Not used. |

State Coding

| Status word | FSA state |
| - | - |
| xxxx xxxx x0xx 0000 h | Not ready to switch on |
| xxxx xxxx x1xx 0000 h | Switch on disabled |
| xxxx xxxx x01x 0001 h | Ready to switch on |
| xxxx xxxx x01x 0011 h | Switched on |
| xxxx xxxx x01x 0111 h | Operation enabled |
| xxxx xxxx x00x 0111 h | Quick stop active |
| xxxx xxxx x0xx 1111 h | Fault reaction active |
| xxxx xxxx x0xx 1000 h | Fault |

Object Description Entry Description

Table 255: Object Description (6041 h in csv Mode)

Table 254: State Coding

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6041 h | Controlword | Variable | UNSIGNED16 |

<!-- image -->

Table 256: Entry Description (6041 h in csv Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See state coding above | See state coding above |

## 14.1.3 Object 606C h : Velocity Actual Value

This object shows the actual velocity value of the motor. The value is given in units of pps.

Object Description

Table 257: Object Description (606C h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 606C h | Velocity Actual Value | Variable | SIGNED32 |

Entry Description

Table 258: Entry Description (606C h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 14.1.4 Object 60FF h : Target Velocity

In csv mode the target velocity specifies the velocity that is to be reached within the interpolation time period. The values are given in pps units.

Object Description

Table 259: Object Description (60FF h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60FF h | Target Velocity | Variable | SIGNED32 |

Entry Description

Table 260: Entry Description (60FF h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | SIGNED32 | 0 |

## 14.1.5 Object 607D h : Software Position Limit

This object indicates the configured maximal and minimal software position limits. These parameters define the absolute position limits for the position demand value and the position actual value. Every new target position is checked against these limits. The limit positions are always relative to the machine homeposition. Before being compared with the target position, they are corrected internally by the home offset as follows:

<!-- image -->

Corrected \_ min \_ position \_ limit = min \_ position \_ limit -home \_ offset Corrected \_ max \_ position \_ limit = max \_ position \_ limit -home \_ offset

Object Description Entry Description

Table 261: Object Description (607D h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607D h | Software Position Limit | Array | SIGNED32 |

Table 262: Entry Description (607D h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 1 | Mininmum Position Limit | rw | no | SIGNED32 | -2147483648 |
| 2 | Maximum Position Limit | rw | no | SIGNED32 | 2147483647 |

## 14.1.6 Object 60B1 h : Velocity Offset

This object provides an offset to the target velocity (object 60FF h , see section 14.1.4)). The value will be added to the target velocity.

Object Description

Table 263: Object Description (60B1 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60B1 h | Velocity Offset | Variable | SIGNED32 |

Entry Description

Table 264: Entry Description (60B1 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | yes | -2147483648...2147483647 | 0 |

## 14.1.7 Object 60C2 h : Interpolation Time Period

This object indicates the interpolation cycle time. The interpolation time period (sub-index 01 h ) is given in 10 interpolation \_ time \_ index s. The interpolation time index (sub-index 02 h ) is dimensionless.

<!-- image -->

Object Description

Table 265: Object Description (60C2 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60C2 h | Offset Torque | Vecord | Interpolation time period record (0080 h ) |

Entry Description

Table 266: Entry Description (60C2 h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 0 | Highest sub-index supported | ro | no | UNSIGNED8 | 2 |
| 1 | Interpolation time period value | rw | no | UNSIGNED8 | 1 |
| 2 | Interpolation time index | rw | no | -3...3 | -3 |

<!-- image -->

## 15 Cyclic synchronous Torque Mode

- Demand value input directly via an object.

The cyclic synchronous torque mode is used to directly control the torque of the motor, without the need for position or velocity control. It contains limit functions, but not a trajectory generator. The cyclic synchronous torque mode covers the following sub-functions:

- Monitoring of the torque.

## 15.1 Detailed Object Specifications

- Limiting the position using the software limits or the hardware limit switches.

## 15.1.1 Object 6040 h : Control Word

This object indicates the received command controlling the power drive system finite state automaton (PDS FSA). The CiA-402 state machine can be controlled using this object. Please refer to figure 9 for detailed information. The cyclic synchronous torque mode does not use any mode specific bits of the control word.

Structure of the Control Word

Legend: nu=not used; h=halt; fr=fault reset; eo=enable operation; qs=quick stop; ev=enable voltage; so=switch on.

Table 267: Structure of the Control Word in cst Mode

| 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| - | - | - | - | - | - | - | - | - |
| 15 | 9 | 8 | 7 | 6 | 4 | 2 | 1 | 0 |
| nu | h | fr |  | nu | eo | qs | ev | so |
| MSB |  |  |  |  |  |  |  | LSB |

Command Coding Object Description Entry Description

Table 268: Command Coding

| Command | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Bits of Control Word | Transitions |
| - | - | - | - | - | - | - |
|  | Bit 7 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |  |
| Shutdown | 0 | x | 1 | 1 | 0 | 2,6,8 |
| Switch on | 0 | 0 | 1 | 1 | 1 | 3 |
| Switch on & enable operation | 0 | 1 | 1 | 1 | 1 | 3, 4 |
| Disable voltage | 0 | x | x | 0 | x | 7,9,10,12 |
| Quick stop | 0 | x | 0 | 1 | x | 7,10,11 |
| Disable operation | 0 | 0 | 1 | 1 | 1 | 5 |
| Enable operation | 0 | 1 | 1 | 1 | 1 | 4, 16 |
| Fault reset | 0-to-1 | x | x | x | x | 15 |

<!-- image -->

Table 269: Object Description (6040 h in cst Mode)

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6040 h | Controlword | Variable | UNSIGNED16 |

Table 270: Entry Description (6040 h in cst Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See command coding above. | See command coding above. |

## 15.1.2 Object 6041 h : Status Word

For more information about the coding please refer to the CANopen Drives and motion control device profile, part 2.

This object provides the status of the PDS FSA. It reflects the status of the CiA-402 state machine. Please refer to figure 9 for detailed information. The object is structured as defined below.

Structure of the Status Word

Legend: nu=not used; r=reserved; oms=operation mode specific; h=halt; fr=fault reset; oe=operation enable; qs=quick stop; ve=voltage enable; so=switch on.

Table 271: Structure of the Status Word in cst Mode

| 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| dir | mot | oms |  | ila | r | rm | ms | w | sod | qs | ve | f | oe | so | rtso |
| MSB |  |  |  |  |  |  |  |  |  |  |  |  |  |  | LSB |

Trinamic Specific Bits Operation Mode specific Bits in cst Mode State Coding Object Description

Table 272: Trinamic Specific Bits

| Bit | Name | Definition |
| - | - | - |
| 14 | Motor activity | 0: Motor stands still. 1: Motor rotates. |
| 15 | Direction of rotation | This bit shows the direction of rotation. |

<!-- image -->

Table 273: Operation Mode specific Bits in cst Mode

| Bit | Name | Definition |
| - | - | - |
| 10 | Reserved | Not used. |
| 12 | Target torque ignored | 0: Target torque ignored. 1: Target torque used as input to control loop. |
| 13 | Reserved | Not used. |

Table 275: Object Description (6041 h in cst Mode)

Table 274: State Coding

| Status word | FSA state |
| - | - |
| xxxx xxxx x0xx 0000 h | Not ready to switch on |
| xxxx xxxx x1xx 0000 h | Switch on disabled |
| xxxx xxxx x01x 0001 h | Ready to switch on |
| xxxx xxxx x01x 0011 h | Switched on |
| xxxx xxxx x01x 0111 h | Operation enabled |
| xxxx xxxx x00x 0111 h | Quick stop active |
| xxxx xxxx x0xx 1111 h | Fault reaction active |
| xxxx xxxx x0xx 1000 h | Fault |

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6041 h | Controlword | Variable | UNSIGNED16 |

Entry Description

Table 276: Entry Description (6041 h in cst Mode)

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | see CiA402-3 | See state coding above | See state coding above |

## 15.1.3 Object 6062 h : Position Demand Value

This object provides the demanded position value. The value is given in microsteps. Object 6062 h indicates the actual position that the motor should have. It is not to be confused with objects 6063 h and 6064 h .

<!-- image -->

Object Description

Table 277: Object Description (6062 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6062 h | Position Demand Value | Variable | SIGNED32 |

Entry Description

Table 278: Entry Description (6062 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 15.1.4 Object 6063 h : Position Actual Internal Value

This object provides the demanded position value. The value is given in microsteps. It is the same as object 6062 h .

Object Description

Table 279: Object Description (6063 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6063 h | Position Actual Internal Value | Variable | SIGNED32 |

Entry Description

Table 280: Entry Description (6063 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 15.1.5 Object 6064 h : Position Actual Value

This object provides the actual value of the position measurement device. It always contains the same value as object 6063 h .

Object Description Entry Description

Table 281: Object Description (6064 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6064 h | Position Actual Value | Variable | SIGNED32 |

<!-- image -->

Table 282: Entry Description (6064 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | Refer to CiA402-3 | SIGNED32 | no |

## 15.1.6 Object 6071 h : Target Torque

This object sets the desired torque value. The value is given in mA.

Object Description

Table 283: Object Description (6071 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6071 h | Target torque | Variable | INTEGER16 |

Entry Description

Table 284: Entry Description (6071 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | yes | -32768...32767 | 0 |

## 15.1.7 Object 6077 h : Torque actual Value

This object provides the actual torque value. The value is given in mA.

Object Description

Table 285: Object Description (6077 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 6077 h | Torque actual Value | Variable | INTEGER16 |

Entry Description

Table 286: Entry Description (6077 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | ro | yes | -32768...32767 | 0 |

## 15.1.8 Object 607D h : Software Position Limit

This object indicates the configured maximal and minimal software position limits. These parameters define the absolute position limits for the position demand value and the position actual value. Every new target position is checked against these limits. The limit positions are always relative to the machine homeposition. Before being compared with the target position, they are corrected internally by the home offset as follows:

<!-- image -->

Corrected \_ min \_ position \_ limit = min \_ position \_ limit -home \_ offset Corrected \_ max \_ position \_ limit = max \_ position \_ limit -home \_ offset

Object Description Entry Description

Table 287: Object Description (607D h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 607D h | Software Position Limit | Array | SIGNED32 |

Table 288: Entry Description (607D h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 1 | Mininmum Position Limit | rw | no | SIGNED32 | -2147483648 |
| 2 | Maximum Position Limit | rw | no | SIGNED32 | 2147483647 |

## 15.1.9 Object 60B2 h : Torque Offset

This object provides an offset to the torque value. It will be added to the target torque (object 6071 h , see section 15.1.6).

Object Description

Table 289: Object Description (60B2 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60B2 h | Offset Torque | Variable | SIGNED16 |

Entry Description

Table 290: Entry Description (60B2 h )

| Sub-index | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - |
| 0 | rw | yes | -32768...32767 | 0 |

## 15.1.10 Object 60C2 h : Interpolation Time Period

This object indicates the interpolation cycle time. The interpolation time period (sub-index 01 h ) is given in 10 interpolation \_ time \_ index s. The interpolation time index (sub-index 02 h ) is dimensionless.

<!-- image -->

Object Description

Table 291: Object Description (60C2 h )

| Index | Name | Object Type | Data Type |
| - | - | - | - |
| 60C2 h | Offset Torque | Vecord | Interpolation time period record (0080 h ) |

Entry Description

Table 292: Entry Description (60C2 h )

| Sub-index | Description | Access | PDO Mapping | Value Range | Default Value |
| - | - | - | - | - | - |
| 0 | Highest sub-index supported | ro | no | UNSIGNED8 | 2 |
| 1 | Interpolation time period value | rw | no | UNSIGNED8 | 1 |
| 2 | Interpolation time index | rw | no | -3...3 | -3 |

<!-- image -->

## 16 Emergency Messages (EMCY)

The module sends an emergency message if an error occurs. The message contains information about the error type. The module can map internal errors and object 1001 h (error register) is part of every emergency object.

Emergency Messages (EMCY) of the TMCM-1617-GRIP-REF

| Error code | Additional byte | Additional byte | Additional byte | Additional byte | Additional byte | Description |
| - | - | - | - | - | - | - |
| Error code | 1 | 2 | 3 | 4 | 5 | Description |
| 0000 h | 0 | 0 | 0 | 0 | 0 | Fault reset The fault reset command has been executed. |
| 1000 h | 1 | 0 | 0 | 0 | 0 | Generic error: open load bridge A The motor driver indicates open load on bridge A. It is possible that the motor cable is broken or that there is an error in the power amplifier itself. |
| 1000 h | 2 | 0 | 0 | 0 | 0 | Generic error: open load bridge B The motor driver indicates open load onbridge B. It is possible that the motor cable is broken or that there is an error in the power amplifier itself. |
| 2310 h | 0 | 0 | 0 | 0 | 0 | Overcurrent high side The motor driver indicates an overcurrent on the high side. This can be caused by a short circuit in the driver stage. |
| 2311 h | 0 | 0 | 0 | 0 | 0 | Overcurrent bridge B The motor driver indicates that there is overcurrent on bridge B. This can be caused by a short circuit in the motor itself or in the motor driver stage. |
| 2312 h | 0 | 0 | 0 | 0 | 0 | Overcurrent bridge A The motor driver indicates that there is overcurrent on bridge A. This can be caused by a short circuit in the motor itself or in the motor driver stage. |
| 3230 h | 0 | 0 | 0 | 0 | 0 | stallGuard2 error The actual load value exceeds the stallGuard2 limit. |
| 4310 h | 1 | 0 | 0 | 0 | 0 | Overtemperature pre-warning The temperature in the motor driver exceeds the pre-warning limit. |
| 4310 h | 2 | 0 | 0 | 0 | 0 | Overtemperature error The motor driver has been switched off because the tempera- ture limit has been exceeded. |
| 5441 h | 0 | 255 | 0 | 0 | 0 | Shutdown switch active The enable signal is missing (due to the shutdown switch) and the motor driver has been switched off. |
| 6320 h | 0 | 255 | 0 | 0 | 0 | Parameter error The data in the received PDO is either wrong or cannot be ac- cepted due to the internal state of the drive. |

<!-- image -->

Error code Additional byte Description

|  | 1 | 2 | 3 | 4 | 5 |  |
| - | - | - | - | - | - | - |
| 8611 h | 0 | 0 | 0 | 0 | 0 | Following error The deviation between motor position counter and encoder position counter has exceeded the following error window. |
| ff00 h | 0 | 0 | 0 | 0 | 0 | Undervoltage The supply voltage is too low to drive a motor. |
| ff01 h | 1 | 0 | 0 | 0 | 0 | Positive software limit The actual position is outside the range defined by object 607d h . |
| ff01 h | 2 | 0 | 0 | 0 | 0 | Negative software limit The actual position is outside the range defined by object 607d h . |
| ff01 h | 3 | 0 | 0 | 0 | 0 | Positive limit switch The positive limit switch has been touched outside of the hom- ing function. |
| ff01 h | 4 | 0 | 0 | 0 | 0 | Negative limit switch The negative limit switch has been touched outside of the homing function. |

Table 293: Emergency Messages (EMCY)

<!-- image -->

## 17 Figures Index

| 1 | TMCM-1617-GRIP-REF Dimensions . . . . . . . . . . . | 8 | IO-Link Connector (J202) . | 11 12 |
| - | - | - | - | - |
| 2 3 | Heat Sink Mounting . . | 9 | . . . . . Supply and RS485 Connector (J203) NMT State Machine . . . . . . . . . |  |
|  | TMCM-1617-GRIP-REF Connectors (bottom view) . . . . . . . . . . . . . . . . . . | 10 | Device Model . . . . . . . | 23 24 |
|  | . | 11 | DS402 Finite . . . . | 59 |
| 4 | EtherCAT® Connector (J201) |  | . . . . . State Machine |  |

<!-- image -->

## 18 Tables Index

| 2 | EtherCAT® LEDs (D303-D305) . . . | 11 | 53 | h Entry Description (2006 h ) . | 34 |
| - | - | - | - | - | - |
| 3 | . . Motor connector (PTH203-PTH205) . | 12 | 54 | Object Description (2041 h ) . | 35 |
| 4 | Brake Output Connector (PTH206- PTH207) . . . . . . . . . . . . . . . . . . . . . | 12 | 55 56 | Entry Description (2041 h ) . Object Description (2042 h ) . | 35 35 |
| 5 | Hall Sensor Connector (J206) . | 13 | 57 | Entry Description (2042 h ) . | 35 |
| 6 | ABN Encoder Connector (J205) . . . . | 13 | 58 | Object Description (2043 h ) . | 36 |
| 7 | Analog I/O Connector (J204) . . . . . . . . . . . | 13 | 59 60 | Entry Description (2043 h ) . | 36 |
| 8 9 | Analog I/O Modes . . . . . . . | 14 |  | Object Description (2050 h ) . | 36 36 |
|  | Digital I/O Connector (J207) . . . . . Programming | 15 | 61 62 | Entry Description (2050 h ) . . . |  |
| 10 11 | . Connector (J301) . . . . Absolute Maximum Ratings . | 15 |  | Commutation Modes . . Object Description | 37 |
| 12 | . . . . | 16 | 63 | (2055 h ) . Entry Description (2055 ) | 37 |
|  | . IO-Link Electrical Characteristics . . | 16 | 64 | h . Object Description (2056 | 37 37 |
| 13 | . RS485 Electrical Characteristics . . . | 17 | 65 | ) . Entry Description (2056 |  |
| 14 | . Hall Sensor Electrical Characteristics . Encoder | 17 | 66 | h h ) . | 37 |
| 15 | Electrical Characteristics . . . | 17 | 67 | Object Description (2057 h ) . Entry Description (2057 ) | 38 |
| 16 | Analog I/O Electrical Characteristics . Digital | 17 | 68 | h . ) | 38 |
| 17 | I/O Electrical Characteristics . . | 18 19 | 69 | Object Description (2058 h . | 38 |
| 18 | Abbreviations used in this Manual . Service Primitives . . . . . . . . . . |  | 70 71 | Entry Description (2058 h ) . Object Description (2060 ) | 38 39 |
| 19 | . . . . | 21 |  | h . |  |
| 20 | Service Types . . . . . . . . . . . . | 22 | 72 | Entry Description (2060 h ) . | 39 39 |
| 21 22 | Object Dictionary . . . . . . . . Object | 25 | 73 | Object Description (2070 h . Entry Description (2070 ) |  |
| 23 | . . . . Description (1000 h ) . . . . . . . Entry ) | 26 | 74 75 | ) h | 39 |
| 24 | Description (1000 h . . . . . . . Object | 26 26 |  | . Encoder Initialization Modes ) . | 40 |
| 25 | Description (1001 h ) . . . . . . . ) |  | 76 | Object Description (2080 h ) | 40 |
| 26 | Entry Description (1001 h . . . . . . . Bits . . . . | 26 | 77 | Entry Description (2080 h . | 40 |
|  | Error Register . . . . . . . Object | 27 | 78 | Motor Status Flags (2101 h ) . | 41 |
| 27 | . Description (1008 h . . . . . . . | 27 | 79 | Object Description (2101 h . | 41 |
| 28 | ) Entry Description (1008 h ) . . . . . . . Object | 27 | 80 | ) Entry Description (2101 h ) . ) | 41 41 |
| 29 | Description (1009 h ) . . . . . . . . . . . . . . | 27 28 | 81 82 | Object Description (2102 h . Entry Description (2102 ) . |  |
| 30 31 | Entry Description (1009 h ) Object Description (100A ) . . . . . . | 28 | 83 | h Object Description (2103 h ) . | 42 42 |
| 32 | h Entry Description (100A h ) . . . . . . . ) | 28 |  | Entry Description (2103 h ) . ) | 42 |
| 33 | Description (1018 h . . . . . . . |  | 84 85 | . | 42 |
| 34 | Object Entry Description (1018 h ) . . . . . . . ) | 28 29 | 86 | Object Description (2104 h Entry Description (2104 h ) . | 42 |
| 35 | Object Description (1600 h . . . . . . . | 29 | 87 | Object Description (270E h ) . | 43 |
| 36 | . . . . . . . | 29 | 88 89 | Entry Description (270E h ) . . | 43 43 |
| 37 | Entry Description (1600 h ) Object Description (1A00 h . . . . . | 30 |  | Digital Input Modes . . . . |  |
| 38 | ) . . . . . | 30 |  | ) . | 43 |
| 39 | . Entry Description (1A00 h ) . . Communication Types | 31 | 90 91 | Object Description (2720 h Entry Description (2720 h ) . . | 44 |
| 40 | Sync Manager Object Description (1C00 h ) . . . . . . | 31 | 92 | Digital IO Pin Modes . . | 44 |
|  | ) . . . . . . . | 31 31 |  | . Object Description (2721 h ) . | 44 |
| 41 42 | Entry Description (1C00 h Object Description (1C12 ) . . . . . . |  | 93 94 | Entry Description (2721 h ) . . | 44 |
| 43 | h Entry Description (1C12 h ) . . . . . . . | 32 | 95 | Digital IO Pin Modes . . . | 45 |
| 44 | Object Description (1C13 h . . . . . . | 32 | 96 | Object Description (2722 h ) . | 45 |
| 45 | ) Entry Description (1C13 h ) . . . . . . . ) | 32 | 97 | Entry Description (2722 h ) . | 45 |
| 46 | Object Description (2000 h . . . . . . . | 33 | 98 99 | Bit Definitions (2723 h )) . . Object Description | 45 46 |
| 47 | Entry Description (2000 h ) . . . . . . . ) | 33 |  | . (2723 h ) . ) |  |
| 48 | Object Description (2003 h . . . . . . . | 33 | 100 | Entry Description (2723 h . . | 46 |
| 49 | Entry Description (2003 h ) . . . . . . . | 34 | 101 | Bit Definitions (2724 h )) . . | 46 |
|  | Object Description (2004 h ) . . . . . . . |  | 102 | Object Description (2724 h ) . ) | 46 |
| 50 51 | Entry Description (2004 h ) . . . . . . . | 34 34 | 103 | Entry Description (2724 h . | 46 |

.

.

.

34

<!-- image -->

1

Order Code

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

6

52

Object Description (2006

) .

.

.

.

104

AOI0 Modes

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

47

155

Entry Description (6040

in pp Mode)

|  | Object | 47 |  | h Structure | 61 |
| - | - | - | - | - | - |
| 105 | Description (2730 ) . . . . . . . |  | 156 | of the Staus Word in pp Mode . |  |
| 106 | h Entry Description (2730 h ) . . . . . . . (2731 ) . . . . . . . | 47 | 157 | Trinamic Specific Bits . . . . . . . . . | 61 |
| 107 108 | Object Description Entry Description (2731 . . . . . . . | 47 | 158 | Operation Mode specific Bits in pp Mode . . . . . . . . . . . . . . . . . . . | 62 |
|  | h h ) | 48 |  | State Coding . . . . . . . . . . . |  |
| 109 | Object Description (2732 h ) . . . . . . . | 48 | 159 160 | . . . Object Description (6041 in pp | 62 |
| 110 | Entry Description (2732 h ) . . . . . . . * only 15V can be | 48 | 161 | . h Mode) Entry Description (6041 in pp Mode) | 62 62 |
| 111 | AI1/AI2 Modes - ± measured effectively . . . . . . . . Object Description | 48 49 | 162 | h Object Description (6062 h ) . . . . . . . Entry Description (6062 ) . . . | 63 63 |
| 112 | . . (2740 ) . . . . . . . |  | 163 | h . . . . . |  |
| 113 | h Entry Description (2740 h ) . . . . . . . (2741 h | 49 | 164 165 | Object Description (6063 h ) . . . . . . . | 63 63 |
| 114 115 | Object Description . . . . . . . Entry Description | 49 49 | 166 | Entry Description (6063 h ) . . . . . . | 63 |
|  | ) (2741 h ) . . . . . . . Object Description (2742 ) | 49 |  | Object Description (6064 h ) . . . . . . . Entry Description (6064 ) . | 64 |
| 116 | h . . . . . . . Description (2742 ) | 50 | 167 168 | h . . . . . . Object Description (6065 ) |  |
| 117 | Entry h . . . . . . . |  |  | h . . . . . . . | 64 |
| 118 119 | Object Description (2743 h . . . . . . . | 50 50 | 169 170 | Entry Description (6065 h ) . . . . . . . ) . | 64 |
| 120 | ) Entry Description (2743 h ) . . . . . . . | 51 |  | Object Description (6067 h . . . . . . | 65 |
| 121 | Value Description (605A h ) . . . . . . . Object |  | 171 | Entry Description (6067 h ) . . . . . . . ) | 65 |
| 122 | Description (605A h ) . . . . . . Description (605A ) | 51 | 172 173 | Object Description (6068 h . . . . . . . Entry Description (6068 ) | 65 65 |
|  | Entry h . . . . . . . Value Description (605B | 52 52 | 174 | h . . . . . . . |  |
| 123 124 | h ) . . . . . . . |  |  | Object Description (606C h ) . . . . . | 65 66 |
| 125 | Object Description (605B h ) . . . . . . Entry . . . . . . . | 52 52 | 175 176 | . Entry Description (606C h ) . . . . . Object |  |
| 126 | Description (605B h ) Value Description (605C . . . . . . . |  |  | . . Description (607A h in pp Mode) Description (607A in pp Mode) | 66 |
|  | h ) Object Description (605C | 52 | 177 178 | Entry h Object Description (607D ) . . | 66 66 |
| 127 128 | h ) . . . . . . Entry Description (605C ) | 53 53 |  | h . . . . |  |
|  | h . . . . . . . Value |  | 179 180 | Entry Description (607D h ) . . . . . . . | 67 |
| 129 130 | Description (605D h ) . . . . . . . Object Description (605D | 53 |  | Object Description (6081 h . . . . . . | 67 67 |
|  | h ) . . . . . . | 53 | 181 182 | ) . Entry Description (6081 h ) . . . . . . . |  |
| 131 | Entry Description (605D h ) . . . . . . . Value | 53 |  | Object Description (6082 h ) . . . . . . | 67 |
| 132 | Description (605E h ) . . . . . . . ) | 54 54 | 183 184 | . Entry Description (6082 h ) . . . . . . . . | 67 68 |
| 133 134 | Object Description (605E h . . . . . . . Entry Description (605E ) |  |  | Object Description (6083 h ) . . . . . . Entry Description (6083 ) | 68 |
| 135 | h . . . . . . . | 54 54 | 185 186 | h . . . . . . . Object Description (6084 ) . | 68 |
|  | Value Description (6060 h ) . . . . . . . |  | 187 | h . . . . . |  |
| 136 | Object Description (6060 h ) . . . . . . . Description (6060 ) | 55 55 | 188 | . Entry Description (6084 h ) . . . . . . . Object Description (6085 ) . . | 68 69 |
| 137 | Entry h . . . . . . . Value |  |  | h . . . . |  |
| 138 139 | Description (6061 h ) . . . . . . . Object Description (6061 | 55 55 | 189 190 | . Entry Description (6085 h ) . . . . . . . Bit Definitions of Object 60F2 | 69 69 |
|  | . . . . . . . |  |  | h . . . . . |  |
| 140 | h ) Entry Description (6061 h ) . . . . . . . | 56 | 191 | Object Description (60F2 h ) . . . . . | 69 |
| 141 | Value Description (606A h ) . . . . . . . | 56 |  | . Entry Description (60F2 h ) . . . . . . . in |  |
|  | ) . . . . . . | 56 | 192 193 | Structure of the Control Word pv | 69 |
| 142 143 | Object Description (606A h Entry Description (606A h ) . . . . . . . | 56 |  | Mode . . . . . . . . . . . . . . . . . . . | 71 |
| 144 | Object Description (608F h ) . . . . . . . Entry Description (608F ) | 57 57 | 194 195 | Command Coding . . . . . . . . . . . Object Description (6040 in pv | 72 |
| 145 | h . . . . . . . |  |  | . h Mode) | 72 |
| 146 | Object Description (60FD h ) . . . . . . ) | 57 | 196 | Entry Description (6040 h in pv Mode) Structure of the StatusWordinpvMode | 72 |
| 147 | Entry Description (60FD h . . . . . . . | 57 | 197 | . . . . . . . . | 72 73 |
| 148 | Value Definition (6502 h ) . . . . . . . . | 58 | 198 | Trinamic Specific Bits . . |  |
| 149 | Object Description (6502 . . | 58 | 199 | OperationModespecificBitsinpvMode | 73 73 |
| 150 | h ) . . . . . Entry Description (6502 h ) . . . . . . . | 58 | 200 201 | State Coding . . . . . . . . . . . . . . . Object Description (6041 in pv | 73 |
| 151 | Structure of the Control Word in pp |  | 202 | h Mode) in pv Mode) . . | 74 |
| 152 | Mode . . . . . . . . . . . . . . . . . . |  |  | ) . . |  |
|  | . Operation Mode specific Bits in pp Mode . . . . . . . . . . . . . . . . . . . | 60 | 203 204 | Entry Description (6041 h Object Description (6062 h . . . ) . . . . . . . | 74 74 |
| 153 154 | Command Coding . . . . . . . . . . . . Object Description (6040 in pp Mode) | 60 60 | 205 | Entry Description (6062 h Object Description (6063 h ) . . . . . . . Entry Description (6063 ) | 74 74 |
|  | h | 61 | 206 | h . . . . . . . |  |

61

<!-- image -->

207

Object Description (6064

) .

.

.

.

.

.

.

75

252

Trinamic Specific Bits .

.

.

.

.

.

.

.

|  | h Entry Description (6064 ) . | 75 | 253 | Operation Mode specific Bits |  |
| - | - | - | - | - | - |
| 208 | h . . . . . . | 75 |  | in csv Mode . . . . . . . . . . . . . . . . . |  |
| 209 210 | Object Description (6065 h ) . . . . . . . ) |  |  | . . . . . . . | 88 |
|  | Entry Description (6065 h . . . . . . . | 75 | 254 | State Coding | 88 |
| 211 | Object Description (606C h ) . . . . . . | 76 | 255 | . . . . . . . . Object Description (6041 h in csv Mode) Mode) | 88 |
| 212 | Entry Description (606C h ) . . . . . . . (607D h | 76 76 | 256 | Entry Description (6041 h in csv . . . | 89 |
| 213 214 | Object Description ) . . . . . . Entry Description (607D | 76 | 257 | Object Description (606C h ) . . | 89 |
| 215 | h ) . . . . . . . Object Description (6083 h |  | 258 | Entry Description (606C h ) . . . . . . ) . . | 89 |
|  | ) . . . . . . . . . . . . . . | 77 | 259 | Object Description (60FF h . . . . | 89 |
| 216 | Entry Description (6083 h ) (6085 h ) . . . . . . . | 77 | 260 | Entry Description (60FF h ) . . . . . . ) | 89 |
| 217 | Object Description . . . . . . . | 77 77 | 261 | Object Description (607D h . . . . . | 90 |
| 218 219 | Entry Description (6085 h ) Object Description (60FF | 77 | 262 | Entry Description (607D h ) . . . . . . | 90 |
| 220 | . . . . . . . Entry Description (60FF |  | 263 | Object Description (60B1 ) . . . . . | 90 |
| 221 | h ) h ) . . . . . . . Word in csp | 78 | 264 | h Entry Description (60B1 h ) . . . . . . | 90 |
|  | Structure of the Control Mode . . . . . . . . . . . . . . . . . . . Command Coding . . . . | 79 80 | 265 266 | Object Description (60C2 h ) . . . . . Entry Description (60C2 ) . . | 91 91 |
| 222 |  |  |  | h . . . . Structure of the Control Word |  |
| 223 224 | . . . . . . . . Object Description (6040 h in csp Mode) Entry Description (6040 in csp Mode) | 80 | 267 | in cst Mode . . . . . . . . . . . . . . . . . . . . . . . . | 92 |
| 225 | h Structure of the Status Word in csp | 80 | 268 | Command Coding . . . . . Object | 92 |
|  | Mode . . . . . . . . . . . . . . . . . . . Trinamic Specific Bits . . . . . . . . . . | 80 | 269 270 | Description (6040 h in cst Mode) Entry Description (6040 in cst | 93 93 |
| 226 |  | 81 | 271 | h Mode) StructureoftheStatusWordincstMode |  |
| 227 | Operation Mode specific Bits in csp Mode . . . . . . . . . . . . . . . . . . |  |  | Trinamic Specific Bits . . . . . . . . . | 93 93 |
|  | . | 81 | 272 273 |  |  |
| 228 229 | State Coding . Object | 81 |  | Operation Mode specific Bits in cst Mode . . . . . . . . . . . . . . |  |
|  | . . . . . . . . . . . . . . Description (6041 h in csp Mode) Entry Description (6041 in csp Mode) | 81 |  | . . . . | 94 |
| 230 | h Object Description (6062 ) . . . . | 82 82 | 274 | State Coding . . . . . . . . . Object Description (6041 | 94 94 |
| 231 232 | h . . . Entry Description (6062 ) | 82 | 275 | . . . . . h in cst Mode) Mode) | 94 |
|  | h . . . . . . . Object Description (6063 | 82 | 276 | Entry Description (6041 h in cst . . . . |  |
| 233 | h ) . . . . . . . | 82 | 277 | Object Description (6062 h ) . . | 95 |
| 234 | Entry Description (6063 h ) . . . . . . . h ) . . . . . . . | 83 | 278 | Entry Description (6062 h ) . . . . . . Object Description (6063 ) | 95 |
| 235 236 | Object Description (6064 Entry Description (6064 . . . . . . . |  | 279 | h . . . . . | 95 |
|  | h ) ) . . . . . . | 83 83 | 280 | . Entry Description (6063 h ) . . . . . . Object Description (6064 ) . | 95 |
| 237 238 | Object Description (606C h |  | 281 | h . . . . . | 95 |
|  | Entry Description (606C h ) . . . . . | 83 83 | 282 | Entry Description (6064 h ) . . . . . . ) . | 96 |
| 239 | . . Object Description (607A h in csp Mode) Entry Mode) . |  | 283 | Object Description (6071 h . . . . . | 96 |
| 240 | Description (607A h in csp Object Description (607D ) . . . . . . . . . . . | 84 84 | 284 | Entry Description (6071 h ) . . . . . . | 96 |
| 241 242 | h Entry Description (607D ) . ) | 84 | 285 286 | Object Description (6077 h ) . . . . . . | 96 |
| 243 | h . . . . . . |  |  | Entry Description (6077 h ) . . . . . | 96 |
|  | Object Description (60B0 h | 84 | 287 | . Object Description (607D ) . . . . | 97 |
| 244 | Entry Description (60B0 h ) . . . . . . . ) | 85 |  | h . Entry . . . . . . . | 97 |
| 245 | Object Description (60C2 h . . . . . . ) | 85 | 288 289 | Description (607D h ) Object Description (60B2 . . . . | 97 |
| 246 | Entry Description (60C2 h . . . . | 85 |  | h ) Entry . . . . . |  |
| 247 | . . . Structure of the Control Word in csv . . . . . . . . . . . . . . |  | 290 | Description (60B2 h ) . | 97 |
|  | Mode . . . | 86 | 291 | Object Description (60C2 h ) . . . . . . | 98 |
| 248 | . . Command Coding . . . . . . . . . | 87 | 292 | Entry Description (60C2 h ) . . . . . (EMCY) | 98 |
| 249 | . . . Object Description (6040 h in csv Mode) | 87 87 | 293 294 | Emergency Messages . . . . Hardware Revision . . . . . . . . . . | 100 107 |
| 250 251 | Entry Description (6040 h in csv Mode) Structure of the Status Word in csv . |  | 295 296 | Firmware Revision . . . . . . . . . . | 107 |
|  | Mode . . . . . . . . . . . . . . . . . . | 87 |  | Document Revision . . . . . . . . . . | 107 |

.

.

88

<!-- image -->

## 19 Supplemental Directives

## 19.2 Copyright

## 19.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 19.3 Trademark Designations and Symbols

Redistribution of sources or derived formats (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete data sheet, user manual, and documentation of this product including associated application notes; and a reference to other available product-related documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 19.4 Target User

This HW &amp; CoE FW Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 19.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 19.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 19.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 20 Revision History

## 20.1 Hardware Revision

Version Date Author

| 1.0 12.02.2021 MM |
| - |

## 20.2 Firmware Revision

Version Date Author Description Description

Table 294: Hardware Revision

| 1.01 | 06.05.2021 | BP | Launch release. |
| - | - | - | - |

## 20.3 Document Revision

Version Date Author Description

Table 295: Firmware Revision

| 1.01 | 07.05.2021 | MM/BP | Launch release. |
| - | - | - | - |
| 1.02 | 08.07.2021 | BP | Block diagram update. |

Table 296: Document Revision

<!-- image -->