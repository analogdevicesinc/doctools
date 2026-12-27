<!-- lastmod 2023-08-03 -->
## TMCM-1617-GRIP-REF HW &amp; IOLINK FW Manual

The TMCM-1617-GRIP-REF is an open source hardware reference design for the TMCM-1617 BLDC servo drive. To be used in robotic gripper applications, the board is designed in a standard gripper electronics form-factor. It is able to control a BLDC motor via EtherCAT®, IO-Link® or Trinamic's RS485 based TMCL protocol. In addition, the board features configurable analog output and input channels as well as configurable digital output and input channels using Maxim Integrated MAX22000 and MAX14906 industrial IO solutions.

Hardware Version V1.00 | Document Revision V1.03 · 2021-JUL-08

<!-- image -->

- Robotic Grippers

## Simplified Block Diagram

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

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

| 2 Featured Parts | 2 Featured Parts | 2 Featured Parts | 6 |
| - | - | - | - |
| 3 Mechanical Information 3.1 . . | 3 Mechanical Information 3.1 . . | 3 Mechanical Information 3.1 . . | 7 |
|  | Module Size . . . | Module Size . . . | 7 |
| 3.2 | . . . Mounting a Heat Sink . . . | . . . Mounting a Heat Sink . . . | 8 |
| Connectors and LEDs 4.1 | Connectors and LEDs 4.1 | Connectors and LEDs 4.1 | 9 |
|  | EtherCAT® Connector and LEDs IO-Link Connector . . . . . . . . | EtherCAT® Connector and LEDs IO-Link Connector . . . . . . . . | 10 |
| 4.2 |  |  | 10 |
| 4.3 | . . . . . . Supply and RS485 Connector and PWR LED . . . . . . . . . . . . . . | . . . . . . Supply and RS485 Connector and PWR LED . . . . . . . . . . . . . . | 11 |
| 4.4 | Motor Connector | Motor Connector | 11 |
| 4.5 | Brake Output Connector . . . | Brake Output Connector . . . | 11 12 |
| 4.6 | Hall Sensor Connector . . . . . | Hall Sensor Connector . . . . . |  |
| 4.7 | Encoder Connector . | Encoder Connector . | 12 |
| 4.8 | Analog I/O Connector . . | Analog I/O Connector . . | 12 |
| 4.9 | . . Digital I/O Connector and LEDs | . . Digital I/O Connector and LEDs | 14 |
| 4.10 Programming Connector . . | 4.10 Programming Connector . . | 4.10 Programming Connector . . | 14 |
| 5 Operational Ratings and Characteristics 5.1 Absolute Maximum Ratings . . . . . . . . | 5 Operational Ratings and Characteristics 5.1 Absolute Maximum Ratings . . . . . . . . | 5 Operational Ratings and Characteristics 5.1 Absolute Maximum Ratings . . . . . . . . | 15 15 |
| . . . . . . . 5.2 Electrical Characteristics (Ambient Temperature 25° C) | . . . . . . . 5.2 Electrical Characteristics (Ambient Temperature 25° C) | . . . . . . . 5.2 Electrical Characteristics (Ambient Temperature 25° C) | 15 |
| 6 Introduction 7 | 6 Introduction 7 | 6 Introduction 7 | 18 |
| Process Data 7.1 Output Process | Process Data 7.1 Output Process | Process Data 7.1 Output Process | 19 19 |
| Data . . 7.1.1 | Data . . 7.1.1 | Data . . 7.1.1 | 19 |
|  | 7.1.2 | . |  |
|  |  | Frame Structure Field Description | 19 |
| . . . . 7.2 Input Process Data . . . . . . . . . . . . | . . . . 7.2 Input Process Data . . . . . . . . . . . . | . . . . 7.2 Input Process Data . . . . . . . . . . . . | 20 |
| 7.2.1 Frame Structure | 7.2.1 Frame Structure | 7.2.1 Frame Structure | 20 20 |
| 7.2.2 Field Description ISDU Parameter | 7.2.2 Field Description ISDU Parameter | 7.2.2 Field Description ISDU Parameter | 22 |
| 8.1 Parameter List . . . . 8.2 Parameter Details . . | 8.1 Parameter List . . . . 8.2 Parameter Details . . | . . . . . . | 22 24 |
| 8.2.1 Enable Drive 8.2.2 Motor Type | 8.2.1 Enable Drive 8.2.2 Motor Type | . . . | 24 |
|  |  | . | 25 |
| . . 8.2.3 Motor Pole Pairs 8.2.4 Motor Direction | . . 8.2.3 Motor Pole Pairs 8.2.4 Motor Direction | . . 8.2.3 Motor Pole Pairs 8.2.4 Motor Direction | 25 |
| 8.2.5 Motor Commutation | 8.2.5 Motor Commutation | 8.2.5 Motor Commutation | 25 25 |
| Mode 8.2.6 Motor PWMFrequency | Mode 8.2.6 Motor PWMFrequency | Mode 8.2.6 Motor PWMFrequency | 26 |
|  |  | . . . . . . | 26 26 |
| 8.2.7 Max Current | 8.2.7 Max Current | . . . |  |
| 8.2.8 Max Velocity 8.2.9 Acceleration | 8.2.8 Max Velocity 8.2.9 Acceleration | 8.2.8 Max Velocity 8.2.9 Acceleration | 26 |
|  |  |  | 27 |
| 8.2.10 Enable Velocity | 8.2.10 Enable Velocity | 8.2.10 Enable Velocity | 27 |
| Ramp . . . . 8.2.11 Custom Process Data Select 8.2.12 Open Loop Current . . . . . . | Ramp . . . . 8.2.11 Custom Process Data Select 8.2.12 Open Loop Current . . . . . . | Ramp . . . . 8.2.11 Custom Process Data Select 8.2.12 Open Loop Current . . . . . . | 27 |
| 8.2.13 Open Loop Commutation | 8.2.13 Open Loop Commutation | 8.2.13 Open Loop Commutation |  |
| . Angle 8.2.14 Digital Hall Commutation angle | . Angle 8.2.14 Digital Hall Commutation angle | . Angle 8.2.14 Digital Hall Commutation angle | 28 |
|  |  |  | 28 28 |
| 8.2.15 Digital Hall Polarity . 8.2.16 Digital Hall Direction | 8.2.15 Digital Hall Polarity . 8.2.16 Digital Hall Direction | 8.2.15 Digital Hall Polarity . 8.2.16 Digital Hall Direction | 28 |

5

<!-- image -->

1

Order Code

8.2.17

Digital Hall Interpolation .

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

29

41

| 8.2.18 | Digital Hall phi_e Offset | 29 |
| - | - | - |
| 8.2.19 |  |  |
| 8.2.20 | . . Encoder Commutation Angle Steps . . . . . . . . | 29 29 |
|  | Encoder |  |
| 8.2.21 | Encoder Direction . . . . . | 29 |
| 8.2.22 | Encoder Init Mode . . . . . State . | 30 |
| 8.2.23 8.2.24 | Encoder Init . . . . . Encoder Init | 30 30 |
| 8.2.25 | Delay . . . . . Encoder Init | 31 |
|  | Velocity . . . . . . |  |
| 8.2.26 | Encoder Offset . . . . . Null . | 31 31 |
| 8.2.27 | Clear on . . . . . . . once . |  |
| 8.2.28 8.2.29 | Clear . . . . . . . . . Actual | 31 32 |
|  | Flux . . . . . . . . . Ramp | 32 |
| 8.2.30 | . Velocity . . . . . . . . |  |
| 8.2.31 | Ramp Position . Position | 32 |
| 8.2.32 8.2.33 | . . . . . . . reached Distance . Velocity | 32 |
|  | Position reached . . . . . . | 32 |
| 8.2.34 8.2.35 | Position Scaler . . | 33 |
| 8.2.36 | Set Actual Position . . . . . P . . . . . | 33 |
|  | Torque . . . . . . | 33 |
| 8.2.37 | Torque I . . . . . . . . . . . P | 33 33 |
| 8.2.38 8.2.39 | Velocity . . . . . . . . . . | 34 |
|  | Velocity I . . . . . . . . . . . |  |
| 8.2.40 8.2.41 | Position P . . . . . . . . | 34 |
|  | . . adc_I0_offset . . . . . . . . | 34 34 |
| 8.2.42 | adc_I1_offset . . . . . . . . . . . . | 34 |
| 8.2.43 8.2.44 | adc_I0_raw . . . . . . . . adc_I1_raw | 35 |
|  | . . . . . . . . adc_I0 . |  |
| 8.2.45 8.2.46 | . . . . . . . . . . . adc_I1 | 35 35 |
|  | . . . . . . . . . |  |
| 8.2.47 | . . . adc_I2 . . . . . . . . Enable | 35 |
| 8.2.48 | . . . . Brake Chopper Brake Chopper | 35 |
| 8.2.49 | . . . Voltage Limit Hysteresis . | 36 36 |
| 8.2.50 8.2.51 | Brake Chopper Supply Voltage . . . . . . . | 36 |
| 8.2.52 | Driver . . . . |  |
|  | Temperature . . . . . | 36 |
| 8.2.53 | AOI0 Mode . . . . . DAC . . . . | 36 37 |
| 8.2.54 8.2.55 | Calibration Gain Offset . . . | 37 |
| 8.2.56 | DAC Calibration . . . |  |
| 8.2.57 | AI1/AI2 Mode . . . Ch1 | 37 |
|  | . . ADC Calibration Gain . ADC | 38 |
| 8.2.58 | Ch1 Calibration Offset Gain | 38 |
| 8.2.59 | ADC Ch2 Calibration . Calibration Offset | 38 |
| 8.2.60 | ADC Ch2 . . | 38 38 |
| 8.2.61 | DI Mode . . . . . . . . . |  |
| 8.2.62 | Pin Mode DOI1 . . . . . . . | 39 |
| 8.2.63 8.2.64 | Pin Mode DOI2 . . . . . . . Pin Mode DOI3 . . . . . . . | 39 39 |
|  | Pin Mode DOI4 . . . . . . . DO Mode DOI1 | 40 |
| 8.2.65 8.2.66 | . . . . . . . | 40 |
| 8.2.67 | DO Mode DOI2 . . . . . . . | 40 |
| 8.2.68 | DO Mode DOI3 . . . . . . . | 41 |
| 8.2.69 | DO Mode DOI4 . . . . . . . |  |

<!-- image -->

9

Getting Started

42

| 9.1 Upload | 9.1 Upload |  |
| - | - | - |
|  | the IO-Link Firmware . | 42 |
| 9.2 | . . Motor, Hall and Encoder settings . Moving a motor in position | 44 45 |
| 9.3 | mode | 45 |
| 9.4 | Rotating a motor in velocity mode Firmware Update . . . . . . . . . . |  |
| 9.5 9.6 | Example Setup . | 45 |
| 9.7 | . . . . . | 45 |
| 9.8 | . . . . . Using the Analog Output . . . . . . . | 46 |
|  | Using the Analog Input . . . . . . | 46 |
| 10 References | 10 References | 48 |
| 11 Figures Index | 11 Figures Index | 49 |
| 12 Tables Index | 12 Tables Index | 50 |
| 13 Supplemental Directives | 13 Supplemental Directives | 51 51 |
| 13.1 Producer Information . . . . . . . . | . . . . . . . |  |
| 13.2 Copyright 13.3 Trademark | 13.2 Copyright 13.3 Trademark | 51 |
| . . . . . . . . . Designations and Symbols . . . . . . . . . . . . . . . | . . . . . . . . . Designations and Symbols . . . . . . . . . . . . . . . | 51 |
| 13.4 Target User | 13.4 Target User | 51 51 |
| 13.5 Disclaimer: Life Support Systems 13.6 Disclaimer: Intended Use . . . . | . |  |
|  | . | 51 52 |
| 13.7 Collateral Documents & Tools . | . . |  |
| 14 Revision History 14.1 Hardware | 14 Revision History 14.1 Hardware | 53 |
|  | . . . . . . . . . . . . . . . . . . | 53 53 |
| Revision 14.2 Firmware Revision | Revision 14.2 Firmware Revision |  |
| 14.3 Document Revision | . . . . . . . . . | 53 |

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

Typ Parameter Symbol Min Typ Max Unit

Table 17: Digital I/O Electrical Characteristics

| Input threshold high | V TH | 6.7 |  | 8.0 | V |
| - | - | - | - | - | - |
| Input hysteresis | V HYS |  | 1.2 |  | V |
| Output high-side on-resistance | R ON _ HS |  | 120 | 240 | mΩ |
| Output low-side on-resistance | R ON _ LS |  | 1 | 3 | Ω |

<!-- image -->

## 6 Introduction

The TMCM-1617-GRIP-REF operates at an IO-Link COM3 bitrate (230.4 kbit/s), and with a minimum cycle time of 4 ms. The IODD-file which is standardized by the IO-Link community, contains all required information to interface with the TMCM-1617-GRIP-REF in a machine readable format. It can be downloaded from the Trinamic website [2].

IO-Link® is a 3-wire industrial communication standard designed for linking sensors and actuators into control networks.

For further information on IO-Link in general, please have a look at Maxim's IO-Link Handbook [1].

<!-- image -->

## 7 Process Data

Theoutputprocess data is used to control the motor and to set the value for the analog and digital outputs. Note: in the following tables, data types are given according to international standard IEC 61131.

## 7.1 Output Process Data

## 7.1.1 Frame Structure

Figure 7: TMCM-1617-GRIP-REF Output Process Data Bit Sizes and Bit Positions

<!-- image -->

## 7.1.2 Field Description

Target (DINT)

Control Word (DWORD)

Analog Output (DINT)

Digital Output (BYTE)

Depending on the mode of operation configured in the Control Word, the value written into this field sets the target torque, velocity, or position.

Value Operation

Set the mode of operation.

| 0 | No Control |
| - | - |
| 1 | Torque Control |
| 2 | Velocity Control |
| 3 | Position Control |

Set the logic level for DOI pin 1-4.

Set the DAC value for the analog output.

Bit

| 0 | DOI1 level |
| - | - |
| 1 | DOI2 level |
| 2 | DOI3 level |
| 3 | DOI4 level |
| 4-6 | reserved |
| 7 | output enable |

<!-- image -->

## 7.2 Input Process Data

The input process data can be used to get feedback from the servo drive and to read the analog and digital inputs.

## 7.2.1 Frame Structure

Figure 8: TMCM-1617-GRIP-REF Input Process Data Bit Sizes and Bit Positions

<!-- image -->

## 7.2.2 Field Description

Actual Torque (DINT)

Actual Position (DINT)

Actual Velocity (DINT)

Analog Input (DINT)

Digital Input (BYTE)

Custom (DINT)

Reflects the torque of the motor.

Reflects the position of the motor.

Reflects the velocity of the motor.

Reflects the ADC value of the analog input.

Bit pos

Reflects the digital input states of DOI pin 1-4.

| 0 | DOI1 state |
| - | - |
| 1 | DOI2 state |
| 2 | DOI3 state |
| 3 | DOI4 state |

IO

Value of one of the monitoring parameters selected by parameter Custom Process Data Select

<!-- image -->

## Status Word (DWORD)

A bit field used to check for positioning status, actual control mode and errors.

| 3 | Over Temperature | Signals a driver over-temperature error. |
| - | - | - |
| 8 | Stop Mode | Signals that the motor is not controlled in any way. |
| 9 | Velocity Control | Signals that the 'Velocity Control' mode is active. |
| 10 | Position Control | Signals that the 'Position Control' mode is active. |
| 11 | Torque Control | Signals that the 'Torque Control' mode is active. |
| 14 | Position Reached | In Position control mode this bit signals, that the target position is reached. The bit is cleared if a new target position is given. |
| 15 | Module Initialized | Signals that the configured motor is initial- ized. |

<!-- image -->

Bit pos Flag Description

## 8 ISDU Parameter

## 8.1 Parameter List

| Index | Parameter Name |
| - | - |
|  | General Configuration |
| 0x40 | Enable Drive |
| 0x41 | Motor Type |
| 0x42 | Motor Pole Pairs |
| 0x43 | Motor Direction |
| 0x44 | Motor Commutation Mode |
| 0x45 | Motor PWMFrequency |
| 0x46 | Max Current |
| 0x47 | Max Velocity |
| 0x48 | Acceleration |
| 0x49 | Enable Velocity Ramp |
| 0x4A | Custom Process Data Select |
|  | Open Loop |
| 0x50 | Open Loop Current |
| 0x51 | Open Loop Commutation Angle |
|  | Digital Hall |
| 0x60 | Digital Hall Commutation angle |
| 0x61 | Digital Hall Polarity |
| 0x62 | Digital Hall Direction |
| 0x63 | Digital Hall Interpolation |
| 0x64 | Digital Hall phi_e Offset |
|  | Encoder |
| 0x70 | Encoder Commutation Angle |
| 0x71 | Encoder Steps |
| 0x72 | Encoder Direction |
| 0x73 | Encoder Init Mode |
| 0x74 | Encoder Init State |
| 0x75 | Encoder Init Delay |
| 0x76 | Encoder Init Velocity |
| 0x77 | Encoder Offset Null |
| 0x78 | Clear on |

<!-- image -->

## Index

## Parameter Name

| 0x79 | Clear once Torque Mode |
| - | - |
| 0x81 | Actual Flux Velocity Mode |
| 0x84 | Ramp Velocity Position Mode |
| 0x88 | Ramp Position |
| 0x89 | Position reached Distance |
| 0x8A | Position reached Velocity |
| 0x8B | Position Scaler |
| 0x8C | Set Actual Position |
|  | PI Controller Settings |
| 0x90 | Torque P |
| 0x91 | Torque I |
| 0x96 | Velocity P |
| 0x97 | Velocity I |
| 0x9A | Position P |
|  | Feedback ADC |
| 0xA0 | adc_I0_offset |
| 0xA1 | adc_I1_offset |
| 0xA2 | adc_I0_raw |
| 0xA3 | adc_I1_raw |
| 0xA4 | adc_I0 |
| 0xA5 | adc_I1 |
| 0xA6 | adc_I2 |
|  | Brake Chopper |
| 0xAA | Enable Brake Chopper |
| 0xAB | Brake Chopper Voltage Limit |
| 0xAC | Brake Chopper Hysteresis |
|  | Monitoring |
| 0xB0 | Supply Voltage |
| 0xB1 | Driver Temperature |
|  | Analog IO |
| 0xD0 | AOI0 Mode |

<!-- image -->

## Index Parameter Name

| 0xD1 | DAC Calibration Gain |
| - | - |
| 0xD2 | DAC Calibration Offset |
| 0xD8 | AI1/AI2 Mode |
| 0xD9 | ADC Ch1 Calibration Gain |
| 0xDA | ADC Ch1 Calibration Offset |
| 0xDB | ADC Ch2 Calibration Gain |
| 0xDC | ADC Ch2 Calibration Offset |
|  | Digital IO |
| 0xE0 | DI Mode |
| 0xE1 | Pin Mode DOI1 |
| 0xE2 | Pin Mode DOI2 |
| 0xE3 | Pin Mode DOI3 |
| 0xE4 | Pin Mode DOI4 |
| 0xE5 | DO Mode DOI1 |
| 0xE6 | DO Mode DOI2 |
| 0xE7 | DO Mode DOI3 |
| 0xE8 | DO Mode DOI4 |

## 8.2 Parameter Details

Table 19: Parameter List

Note: in the following tables, data types are given according to international standard IEC 61131. The columnwiththeheadingNVtellsiftheparameterisstoredinnon-volatile memoryimmediatelyonchange. And the column with the heading DS tells if the parameter is included in the IO-Link data storage.

## 8.2.1 Enable Drive

Index Data Type Access

| 0x40 | BOOL | rw | 0 | 1 | 1 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

## Enables the motor driver.

Value Explanation Min Max Default Value Unit NV

| 0 | driver disabled |
| - | - |
| 1 | driver enabled (default) |

DS

<!-- image -->

## 8.2.2 Motor Type

Index Data Type Access Min Max Default Value Unit NV

DS

| 0x41 | USINT | rw | 0 | 3 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Sets the type of the motor that is connected to the TMCM-1617-GRIP-REF.

Value Explanation

| 0 | No motor |
| - | - |
| 1 | Single phase DC motor |
| 3 | Three phase BLDC motor |

## 8.2.3 Motor Pole Pairs

Index Data Type Access Min Max Default Value Unit NV

DS

| 0x42 | INT | rw | 255 | 4 | - | yes | yes |
| - | - | - | - | - | - | - | - |

Sets the number of pole pairs of the motor that is connected to the TMCM-1617-GRIP-REF.

## 8.2.4 Motor Direction

Index Data Type Access Min Max Default Value Unit NV

DS

| 0x43 | BOOL | rw | 0 | 1 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Also known as shaft bit, this parameter can be used to invert the motor direction. On change, the actual position value is inverted accordingly.

| Value | Explanation |
| - | - |
| 0 | Motor direction not inverted |
| 1 | Motor direction inverted |

## 8.2.5 Motor Commutation Mode

Index Data Type Access

| 0x44 | USINT | rw | 0 | 3 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Sets the commutation mode.

Min Max Default Value Unit NV

DS

<!-- image -->

Value Explanation

| 0 | Disabled |
| - | - |
| 1 | Open loop |
| 2 | Digital hall |
| 3 | Encoder |

## 8.2.6 Motor PWM Frequency

Index Data Type Access Min Max Default Value

| 0x45 | DINT | rw | 25000 | 100000 | 25000 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Sets the frequency of the servo controllers PWM engine.

## 8.2.7 Max Current

Index Data Type Access Min Max Default Value Unit Unit NV

NV

DS

| 0x46 | INT | rw | 0 | 3000 | 2500 | mA | yes | yes |
| - | - | - | - | - | - | - | - | - |

Maximum allowed absolute motor current. (This value can be temporarily exceeded marginal due to the operation of the current regulator.)

## 8.2.8 Max Velocity

Index Data Type Access Min Max Default Value Unit

| 0x47 | DINT | rw | 0 | 200000 | 4000 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Maximum absolute velocity in velocity and positioning control mode.

## 8.2.9 Acceleration

Index Data Type Access Min Max Default Value

| 0x48 | DINT | rw | 0 | 100000 | 2000 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Acceleration in velocity and positioning control mode.

Unit NV

NV

DS

DS

DS

<!-- image -->

## 8.2.10 Enable Velocity Ramp

Index Data Type Access Min Max Default Value Unit NV DS 0x49 BOOL rw 0 1 1 -yes yes

An activated ramp allows a defined acceleration for velocity and position mode.

Value Explanation

- 1 Activate velocity ramp generator. (default)
- 0 Deactivate velocity ramp generator.

## 8.2.11 Custom Process Data Select

Index Data Type Access Min Max Default Value Unit NV

DS

0x4A

USINT

rw

0

7

0

-

yes yes

Maps one of the monitoring parameters to the custom input process data field.

Value Parameter that is mapped to the custom process data field

- 1 Ramp Velocity
- 0 Actual Flux
- 2 Ramp Position
- 4 Digital Hall Commutation angle
- 3 Open Loop Commutation Angle
- 5 Encoder Commutation Angle
- 7 Driver Temperature
- 6 Supply Voltage
- 8 adc\_I0
- 10 adc\_I2
- 9 adc\_I1

## 8.2.12 Open Loop Current

Index Data Type Access Min Max Default Value

| 0x50 | INT | rw | 0 | 3000 | 800 | mA | yes | yes |
| - | - | - | - | - | - | - | - | - |

Motor current used in open loop commutation mode.

Unit NV

DS

<!-- image -->

## 8.2.13 Open Loop Commutation Angle

Index Data Type Access Min Max Default Value Unit NV

| 0x51 | INT | r | -32768 | 32767 | - |  | - | no | no |
| - | - | - | - | - | - | - | - | - | - |
| Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. | Actual open loop angle value. |
| 8.2.14 | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle | Digital Hall Commutation angle |
| Index | Data Type | Access | Min Max | Min Max | Default - | Value | Unit | NV | DS |
| 0x60 | INT | r | -32768 32767 | -32768 32767 |  |  | - | no | no |
| Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. | Actual digital hall angle value. |
| 8.2.15 | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity | Digital Hall Polarity |
| Index | Data Type | Access | Min | Max | Default Value | Unit | NV | DS |  |
| 0x61 | BOOL | rw | 0 | 1 | 0 | - | yes | yes |  |
| Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. | Hall sensor polarity. |
| Value 0 1 | Explanation Standard Inverted |  |  |  |  |  |  |  |  |
| 8.2.16 | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction | Digital Hall Direction |
| Index | Data Type | Access | Min | Max | Default Value | Unit | NV | DS |  |
| 0x62 | BOOL | rw | 0 | 1 | 0 | - | yes | yes |  |
| Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. | Hall sensor direction. |
| Value | Explanation |  |  |  |  |  |  |  |  |
| 0 1 | Standard Inverted |  |  |  |  |  |  |  |  |

DS

<!-- image -->

## 8.2.17 Digital Hall Interpolation

Index Data Type Access Min Max Default Value Unit NV

| 0x63 | BOOL | rw | 0 | 1 | 0 |  | - | yes | yes |  |
| - | - | - | - | - | - | - | - | - | - | - |
| Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. | Hall sensor interpolation. |
| Value | Explanation |  |  |  |  |  |  |  |  |  |
| 0 | Off |  |  |  |  |  |  |  |  |  |
| 1 | On |  |  |  |  |  |  |  |  |  |
| 8.2.18 | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset | Digital Hall phi_e Offset |
| Index | Data Type | Access | Min | Min | Max | Default Value | Default Value | Unit | NV | DS |
| 0x64 | INT | rw | -32768 | -32768 | 32767 | 0 | 0 | - | yes | yes |
| Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. | Offset for electrical angle hall_phi_e of hall sensor. |
| 8.2.19 | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle | Encoder Commutation Angle |
| Index | Data Type | Access | Min | Min | Max | Default Value | Default Value | Unit | NV | DS |
| 0x70 | INT | r | -32768 | -32768 | 32767 | - | - | - | no | no |
| Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. | Actual encoder angle value. |
| 8.2.20 | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps | Encoder Steps |
| Index | Data Type | Access | Min | Max | Max | Default Value | Default Value | Unit | NV | DS |
| 0x71 | DINT | rw | 0 | 16777215 | 16777215 | 4096 | 4096 | - | yes | yes |
| Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. | Encoder steps per full motor rotation. |
| 8.2.21 | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction | Encoder Direction |
| Index | Data Type | Access | Min | Max | Default Value | Default Value | Unit | NV | DS |  |
| 0x72 | BOOL | rw | 0 | 1 | 0 | 0 | - | yes | yes |  |

DS

<!-- image -->

Use this parameter to invert the encoder direction in cases where the encoder direction is physically inverted.

Value Explanation

| 0 | Standard |
| - | - |
| 1 | Inverted |

## 8.2.22 Encoder Init Mode

Index Data Type Access Min Max Default Value Unit NV

DS

| 0x73 | USINT | rw | 0 | 2 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Select an encoder initialization mode that fits best to your motor's sensors.

Value Explanation

| 0 | Estimate offset |
| - | - |
| 2 | Use hall |

## 8.2.23 Encoder Init State

Index Data Type Access Min

| 0x74 | USINT | r | 0 | 3 | 0 | - | no | no |
| - | - | - | - | - | - | - | - | - |

Actual state of encoder initialization.

Value Explanation

| 0 | nothing to do |
| - | - |
| 1 | start init |
| 2 | wait init time |
| 3 | estimate offset |

## 8.2.24 Encoder Init Delay

Index Data Type Access Min Max Max Default Value Default Value Unit Unit NV

NV

DS

DS

| 0x75 | INT | rw | 0 | 10000 | 1000 | ms | yes | yes |
| - | - | - | - | - | - | - | - | - |

Duration for encoder initialization sequence. This parameter should be set in a way, that the motor has stopped mechanical oscillations after the specified time.

<!-- image -->

## 8.2.25 Encoder Init Velocity

Index Data Type Access rw

0x76

DINT

100

yes

yes

Velocity for encoder initialization with encoder N-channel.

## 8.2.26 Encoder Offset

Index

Data Type

Access rw

- Min 0

Max 65535

Default Value

Unit

NV

DS

0x77

DINT

0

-

yes

yes

This value represents the internal commutation offset (0...max. encoder steps per rotation).

## 8.2.27 Clear on Null

Index

Data Type

- Access rw

- Min 0

Max

Default Value

Unit

NV

DS

0x78

BOOL

1

0

-

no

no

Clear the position counter on encoder N-channel.

Value

Explanation

- 0 do not clear position counter on the next N-channel event

- 1 set position counter to zero at next N-channel event

## 8.2.28 Clear once

Index

Data Type

Access rw

Min 0

- Max 1

Default Value

Unit

NV

DS

0x79

BOOL

0

-

no

no

Set this parameter to 1 if you like the 'Clear on Null' to clear the position counter only on the very next occurrence of a N-channel event.

Value

Explanation

- 0 The position counter is always cleared at every N-channel event.

- 1 The position counter is set to zero only at the next N-channel event.

<!-- image -->

Min -200000

Max 200000

Default Value Unit rpm NV

DS

## 8.2.29 Actual Flux

Index Data Type Access

| 0x81 | DINT | r | -2147483640 | 2147483647 | - | mA | no | no |
| - | - | - | - | - | - | - | - | - |

The actual motor flux.

## 8.2.30 Ramp Velocity

Index Data Type Access Min Min -200000

Max Default Value Default Value Unit NV

Unit

DS

| 0x84 | DINT | r | -200000 | 200000 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

The actual velocity of the velocity ramp used for positioning and velocity mode.

## 8.2.31 Ramp Position

Index Data Type Access Min Max Default Value

| 0x88 | DINT | r | -2147483640 | 2147483647 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

The actual position of the position ramp used for positioning mode.

## 8.2.32 Position reached Distance

Index Data Type Access rw Min Max 100000

Default Value

| 0x89 | DINT | rw | 0 | 100000 | 5 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Maximum distance at which the position end flag is set.

## 8.2.33 Position reached Velocity

Index Data Type DINT

Access rw Min 0

Max 200000

Default Value Unit Unit NV

NV

Unit

DS

DS

| 0x8A | DINT | rw | 0 | 200000 | 500 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Maximum velocity at which position reached flag can be set. Prevents issuing of position reached flag (in the status word) when the target is passed at high velocity.

<!-- image -->

Max NV

NV

DS

DS

## 8.2.34 Position Scaler

Index Data Type Access Min Max Default Value Unit NV

DS

| 0x8B | DINT | rw | 6 | 2147483647 | 65536 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Scale the external position (external\_position = (internal\_position * scaler) / 65536.

## 8.2.35 Set Actual Position

Index Data Type Access Min Max Default Value Unit NV

DS

| 0x8C | DINT | w | -2147483648 | 2147483647 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

With this parameter the actual position can be set to zero or any other value. This is helpful in the context of homing. Please make sure not to set a new position during an ongoing position move.

## 8.2.36 Torque P

Index Data Type Access Min Max

| 0x90 | UINT | rw | 0 | 32767 | 300 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

P parameter for current PID regulator.

## 8.2.37 Torque I

Index Data Type Access Min

| 0x91 | UINT | rw | 0 | 32767 | 300 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

I parameter for current PID regulator.

## 8.2.38 Velocity P

Index Data Type Access Min Max Max

| 0x96 | UINT | rw | 0 | 32767 | 300 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

P parameter for velocity PID regulator.

Default Value

Default Value

Default Value Unit Unit Unit NV

NV

NV

DS

DS

DS

<!-- image -->

## 8.2.39 Velocity I

Index Data Type Access Min Max 32767

Raw adc measurement of the phase\_A shunt.

| 0x97 | UINT | rw | 0 | 32767 | 100 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |
| I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. | I parameter for velocity PID regulator. |
| 8.2.40 | Position P |  |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Max | Default Value | Unit | NV | DS |
| 0x9A | UINT | rw | 0 | 32767 | 200 | - | yes | yes |
| P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. | P parameter for position PID regulator. |
| 8.2.41 | adc_I0_offset |  |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Max | Default Value | Unit | NV | DS |
| 0xA0 | UINT | rw | 0 | 65535 | 33500 | - | yes | no |
| Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. | Manually set/get the dual-shunt phase_A offset. |
| 8.2.42 | adc_I1_offset |  |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Max | Default Value | Unit | NV | DS |
| 0xA1 | UINT | rw | 0 | 65535 | 33500 | - | yes | no |
| Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. | Manually set/get the dual-shunt phase_B offset. |
| 8.2.43 | adc_I0_raw |  |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Max | Default Value | Unit | NV | DS |
| 0xA2 | UINT | r | 0 | 65535 | - | - | no | no |

Default Value Unit NV

DS

<!-- image -->

## 8.2.44 adc\_I1\_raw

Index Data Type Access Min Max

| 0xA3 | UINT | r | 0 | 65535 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

Raw adc measurement of the phase\_B shunt.

## 8.2.45 adc\_I0

Index Data Type Access Min Max Default Value Unit Default Value NV

Unit

| 0xA4 | INT | r | -32768 | 32767 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

Calculated current measurement for phase\_A shunt and used offset.

## 8.2.46 adc\_I1

Index Data Type Access Min Max Default Value Unit

| 0xA5 | INT | r | -32768 | 32767 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

Calculated current measurement for phase\_B shunt and used offset.

## 8.2.47 adc\_I2

Index Data Type Access Min Max Default Value Unit DS

NV

NV

NV

DS

DS

DS

| 0xA6 | INT | r | -32768 | 32767 | - | - | no | no |
| - | - | - | - | - | - | - | - | - |

Calculated current of phase\_C from the phase\_A and phase\_B measurements.

## 8.2.48 Enable Brake Chopper

Index Data Type Access Min

| 0xAA | USINT | rw | 0 | 1 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Enable brake chopper functionality.

Max Default Value Unit NV

DS

<!-- image -->

## 8.2.49 Brake Chopper Voltage Limit

Index Data Type Access Min Max Default Value Unit NV

DS

| 0xAB | UINT | rw | 60 | 300 | 300 | 0.1V | yes | yes |
| - | - | - | - | - | - | - | - | - |

If the brake chopper is enabled and supply voltage exceeds this value, the brake chopper output will be activated.

## 8.2.50 Brake Chopper Hysteresis

Index Data Type Access Min Max Default Value Unit NV

DS

| 0xAC | USINT | rw | 0 | 50 | 5 | 0.1V | yes | yes |
| - | - | - | - | - | - | - | - | - |

An activated brake chopper will be disabled if the actual supply voltage falls below Brake Chopper Voltage Limit minus this hysteresis value.

## 8.2.51 Supply Voltage

Index Data Type Access

0xB0

INT

r

0

1000

-

0.1 V

no

no

The actual supply voltage.

## 8.2.52 Driver Temperature

Index

Data Type

Access

Min

Max

Default Value

Unit

NV

DS

0xB1

INT

r

-20

150

-

1.0°C

no

no

The actual temperature of the motor driver.

## 8.2.53 AOI0 Mode

Index

Data Type

Access

Min

Max

Default Value

Unit

NV

DS

0xD0

USINT

rw

0

7

0

-

yes

yes

Analog output mode.

Min Max Default Value Unit NV

DS

<!-- image -->

Value Explanation

| 0 | High Impedance |
| - | - |
| 1 | Do not use! |
| 2 | Analog output voltage mode, ± 12.5V setting |
| 3 | Analog output current mode, ± 25mA setting |
| 4 | Analog output current mode, ± 2.5mA setting |

## 8.2.54 DAC Calibration Gain

Index Data Type Access Min Max Default Value

| 0xD1 | DINT | rw | 0 | 262143 | 256250 | - | yes | no |
| - | - | - | - | - | - | - | - | - |

Use this parameter to adjust the analog output gain.

## 8.2.55 DAC Calibration Offset

Index Data Type Access Min Max Default Value

| 0xD2 | DINT | rw | -131072 | 131071 | 0 | - | yes | no |
| - | - | - | - | - | - | - | - | - |

Use this parameter to adjust the analog output offset.

## 8.2.56 AI1/AI2 Mode

Index Data Type Access Min Max

| 0xD8 | USINT | rw | 0 | 7 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Sets the mode for the ADC at pins AI1/AI2.

Value Explanation Default Value Unit NV

| 0 | Power Down |
| - | - |
| 1 | Analog input differential ± 25V * (Channel 1) |
| 2 | Analog input differential ± 2.5V (Channel 2) |
| 3 | Analog input differential ± 500mV (Channel 2) |
| 4 | Analog input differential ± 250mV (Channel 2) |
| 5 | Analog input differential ± 125mV (Channel 2) |

Unit

NV

DS

NV

DS

Unit DS

<!-- image -->

## 8.2.57 ADC Ch1 Calibration Gain

Index Data Type Access Min Max Default Value Unit NV

| 0xD9 | DINT | rw | 0 | 16777215 | 16777215 | 0 | 0 | 0 | - | - | yes | yes | no | no |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| calibration of the ADC channel 1. | calibration of the ADC channel 1. | calibration of the ADC channel 1. | calibration of the ADC channel 1. | calibration of the ADC channel 1. | calibration of the ADC channel 1. | Gain | Gain | Gain |  |  |  |  |  |  |
|  | ADC Ch1 Calibration Offset | ADC Ch1 Calibration Offset | ADC Ch1 Calibration Offset | ADC Ch1 Calibration Offset | ADC Ch1 Calibration Offset | 8.2.58 | 8.2.58 | 8.2.58 |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Min | Max |  | Default Value | Default Value |  | Unit | Unit | NV | NV | DS |
| 0xDA | DINT | rw | -8388608 | -8388608 | 8388607 | 8388607 | 12582912 | 12582912 |  | - | - | yes | yes | no |
| Offset calibration of the ADC channel 1. | Offset calibration of the ADC channel 1. | Offset calibration of the ADC channel 1. | Offset calibration of the ADC channel 1. | Offset calibration of the ADC channel 1. | Offset calibration of the ADC channel 1. |  |  |  |  |  |  |  |  |  |
| 8.2.59 | ADC Ch2 Calibration Gain | ADC Ch2 Calibration Gain | ADC Ch2 Calibration Gain | ADC Ch2 Calibration Gain | ADC Ch2 Calibration Gain |  |  |  |  |  |  |  |  |  |
| Index | Data Type | Access | Min Max | Min Max |  |  | Default | Value Unit | Value Unit | NV | NV | DS | DS |  |
| 0xDB | DINT | rw | 0 | 0 | 16777215 |  | 12582912 | - |  | yes | yes | no | no |  |
| Gain calibration of the ADC channel 2. | Gain calibration of the ADC channel 2. | Gain calibration of the ADC channel 2. | Gain calibration of the ADC channel 2. | Gain calibration of the ADC channel 2. | Gain calibration of the ADC channel 2. |  |  |  |  |  |  |  |  |  |
|  | ADC Ch2 Calibration Offset | ADC Ch2 Calibration Offset | ADC Ch2 Calibration Offset | ADC Ch2 Calibration Offset | ADC Ch2 Calibration Offset | 8.2.60 | 8.2.60 | 8.2.60 |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Min | Max |  | Default Value | Default Value | Unit | Unit | NV | NV |  | DS |
| 0xDC | DINT | rw | -8388608 | -8388608 | 8388607 |  | 0 |  |  | - |  |  | yes | no |
| Offset calibration of the ADC channel 2. | Offset calibration of the ADC channel 2. | Offset calibration of the ADC channel 2. | Offset calibration of the ADC channel 2. | Offset calibration of the ADC channel 2. | Offset calibration of the ADC channel 2. |  |  |  |  |  |  |  |  |  |
| 8.2.61 | DI Mode |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Index | Data Type | Access | Min | Max | Default Value | Default Value | Default Value | Unit | NV | NV | DS | DS |  |  |
| 0xE0 | USINT | rw | 0 | 1 | 0 | 0 | 0 | - | yes | yes | yes | yes |  |  |
| Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. | Digital input mode for all DIOs configured as digital input. |  |  |  |  |  |  |
| Value | Explanation |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 0 | Type 1 and 3 Type 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

DS

<!-- image -->

## 8.2.62 Pin Mode DOI1

Index Data Type Access Min

| 0xE1 | USINT | rw | 0 | 2 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Pin mode for digital IO pin DOI1

Value Explanation

| 0 | Digital Output (DO) |
| - | - |
| 1 | Digital Input (DI) |
| 2 | Low-leakage, High-impedance |

## 8.2.63 Pin Mode DOI2

Index Data Type Access Min

| 0xE2 | USINT | rw | 0 | 2 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Pin mode for digital IO pin DOI2

Value Explanation

| 0 | Digital Output (DO) |
| - | - |
| 1 | Digital Input (DI) |
| 2 | Low-leakage, High-impedance |

## 8.2.64 Pin Mode DOI3

Index Data Type Access Min

| 0xE3 | USINT | rw | 0 | 2 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Pin mode for digital IO pin DOI3

Value Explanation Max Max Max Default Value Default Value Default Value Unit Unit Unit NV

| 0 | Digital Output (DO) |
| - | - |
| 1 | Digital Input (DI) |
| 2 | Low-leakage, High-impedance |

NV

NV

DS

DS

DS

<!-- image -->

## 8.2.65 Pin Mode DOI4

Index Data Type Access Min

| 0xE4 | USINT | rw | 0 | 2 | 0 | - | yes | yes |
| - | - | - | - | - | - | - | - | - |

Pin mode for digital IO pin DOI4

## Value

Explanation

- 0

Digital Output (DO)

- 1 Digital Input (DI)

- 2 Low-leakage, High-impedance

## 8.2.66 DO Mode DOI1

Index Data Type Access Min Max Default Value Default Value Unit Unit NV

NV

0xE5

USINT

rw

0

3

0

-

yes

If pin DOI1 is configured as output the output mode can be configured.

## Value

Explanation

- 1 High-side with 2x inrush current for t\_INRUSH time
- 0 High-side
- 2 Active clamp push-pull
- 3 Simple push-pull

## 8.2.67 DO Mode DOI2

Index Data Type Access Min Max Default Value Unit NV

0xE6

USINT

rw

0

3

0

-

yes

If pin DOI2 is configured as output the output mode can be configured.

## Value

Explanation

- 1 High-side with 2x inrush current for t\_INRUSH time
- 0 High-side
- 2 Active clamp push-pull
- 3 Simple push-pull

Max DS

DS

yes

DS

yes

<!-- image -->

## 8.2.68 DO Mode DOI3

Index Data Type Access Min Max Default Value Unit NV DS 0xE7 USINT rw 0 3 0 -yes yes

If pin DOI3 is configured as output the output mode can be configured.

Value Explanation

- 0 High-side

- 1 High-side with 2x inrush current for t\_INRUSH time

- 2 Active clamp push-pull

- 3 Simple push-pull

## 8.2.69 DO Mode DOI4

Index Data Type Access Min Max Default Value Unit NV DS 0xE8 USINT rw 0 3 0 - yes yes

If pin DOI4 is configured as output the output mode can be configured.

Value

Explanation

- 0 High-side

- 1 High-side with 2x inrush current for t\_INRUSH time

- 2 Active clamp push-pull

- 3 Simple push-pull

<!-- image -->

## 9 Getting Started

The TMCL firmware that is pre-programmed into the TMCM-1617-GRIP-REF is not able to communicate via IO-Link, so the IO-Link firmware needs to be uploaded via RS485 first. This is done using the TMCL-IDE [3] and an USB-to-RS485 converter.

## 9.1 Upload the IO-Link Firmware

## NOTICE

Bewarethat it is best to use the TMCL-IDE prior to uploading the IO-Link firmware to find suitable setting for your system.

The following procedure describe how to upload the IO-Link firmware onto the TMCM-1617-GRIP-REF.

- Connect the RS485 lines that are available alongside the power lines to the USB-to-RS485 converter.
- Download and install the TMCL-IDE [3].
- After you have the TMCL-IDE running, connect to the TMCM-1617-GRIP-REF:
- Download and unpack the IO-Link firmware zip file from the TMCM-1617-GRIP-REF's product site [2]. (Make sure you download the latest version.)

Connect to 24V power supply!

<!-- image -->

<!-- image -->

<!-- image -->

- The connected module should now show up in the device tree and the firmware update dialog can now be started.
- In the firmware update dialog browse to the firmware hex file that was inside the downloaded zip file, and then click the 'Update' button.
- The firmware will now be uploaded, what will take several minutes.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

- Once the download finished the TMCL-IDE tries to reconnect with the TMCM-1617-GRIP-REF, but the IO-Link firmware that is now running does not support RS485 TMCL protocol. You can now close the firmware upload dialog and the TMCL-IDE and connect to the TMCM-1617-GRIP-REF using IO-Link.

## NOTICE

Notice that the parameter of the TMCL firmware and the IO-Link firmware are not stored in the same non-volatile memory region, both firmware variants store the settings in individual memory locations. That means that settings you found and stored using the TMCL-IDE, you need to apply again once you uploaded the IO-Link firmware.

## 9.2 Motor, Hall and Encoder settings

- Motor Type,

To be able to initially spin a motor, there are some important parameters that most likely need to be changed:

- Motor Pole Pairs and

In case you use a digital hall sensor also:

- Motor Commutation Mode.
- Digital Hall Direction and

In case you use an encoder also:

- Digital Hall phi\_e Offset.
- Encoder Direction and

In addition for small motors the ADC offset values adc\_I0\_offset, and adc\_I1\_offset are crucial for the motor phase current measurement, and thus for the current regulation.

<!-- image -->

- Encoder Steps.

## 9.3 Moving a motor in position mode

- setting the Control Word to 'Position Control' and

If the parameters for your system are set correctly, moving a motor in position mode is as easy as:

- writing the desired target position into the Target field.

Rotating a motor is done very much the same way

## 9.4 Rotating a motor in velocity mode

- set the Control Word to 'Velocity Control' and

With negative target values the motor will rotate in the opposite direction.

- write the desired target velocity into the Target field.

## 9.5 Firmware Update

- Connect to the board via IO-Link.

Even though the IO-Link firmware was uploaded, the TMCL/RS485 based bootloader is kept in the TMCM1617-GRIP-REF MCUs flash memory. To upload a newer IO-Link firmware version, or to upload the TMCM1617-GRIP-REF's TMCL or CoE firmware variant, follow these instructions:

- Write the keyword J2emjH5QLrkSUF33 into the 'Application-specific Tag' standard ISDU parameter.

## 9.6 Example Setup

- The IO-Link connection will be interrupted immediately. As long as you don't powercycle the TMCM1617-GRIP-REF you can now connect via RS485 and use the TMCL-IDE to upload any other firmware like described in section 9.1.

Here we show how to use the TMCM-1617-GRIP-REF in combination with Trinamics QBL4208-61-04-0131k [4] Qmot BLDC motor with a 1024 lines (4096 counts) optical incremental encoder.

<!-- image -->

Figure 9: TMCM-1617-GRIP-REF attached to a QBL4208-61-04-013-1k

<!-- image -->

To use this motor/encoder combination you need to:

- invert the Encoder Direction,
- reset all parameters to there default values with the 'Restore Factory Settings' system command,
- set the Motor Type to 'Threee phase BLDC motor' and

Now you are able to move the motor in position or velocity mode (checkout section 9.3/9.4). Note that the Encoder Steps and Motor Pole Pairs can be kept as they are, because the default values are already suitable.

- set the Motor Commutation Mode to 'Encoder'.

## 9.7 Using the Analog Output

The 18-bit analog output can ether be used in voltage- or current output mode. Select the desired mode and range, with the parameter AOI0 Mode. Once selected the Analog Output process data is used to update output voltage- or current.

| Analog Output Value | Output Voltage ± 12.5V mode | Output Current ± 25mA mode | Output Current ± 2.5mA mode |
| - | - | - | - |
| -131072 | -12.5V | -25mA | -2.5mA |
| 0 | 0V | 0mA | 0mA |
| 131071 | 12.4999V | 24.9998mA | 2.49998mA |

## NOTICE

Table 20: AOI0 Mode

The analog output dose not come factory-calibrated. You can use DAC Calibration Gain and DAC Calibration Offset for a 2-point calibration. The gain and offset correction is done by the MAX22000 in hardware.

## 9.8 Using the Analog Input

The analog input has a 24-bit resolution. Select the desired range, with the parameter AI1/AI2 Mode. Once selected the Analog Input process data is used to get the converted voltage.

| Analog Input Value | Input Voltage ± 25V mode * | Input Voltage ± 2.5V mode | Input Voltage ± 500mV mode | Input Voltage ± 250mV mode | Input Voltage ± 125mV mode |
| - | - | - | - | - | - |
| -8388608 | -25V | -2.5V | -500mV | -250mV | -125mV |
| 0 | 0V | 0V | 0mV | 0mV | 0mV |
| 8388607 | 25V | 2.5V | 500mV | 250mV | 125mV |

Table 21: AI1/AI2 Mode

<!-- image -->

NOTICE

The analog input dose not come factory-calibrated. You can use ADC Ch1 Calibration Gain and ADC Ch1 Calibration Offset for a 2-point calibration of the ± 25V mode, or ADC Ch2 Calibration Gain and ADC Ch2 Calibration Offset for 2-point calibration of the other modes. The gain and offset correction is done by the MAX22000 in hardware.

<!-- image -->

## 10 References

- [2] Trinamic. Product website - TMCM-1617-GRIP-REF. https://www.trinamic.com/support/eval-kits/ details/tmcm-1617-grip-ref
- [1] Maxim Integrated. IO-Link Handbook. https://www.maximintegrated.com/an6454
- [3] Trinamic. TMCL-IDE. https://www.trinamic.com/support/software/tmcl-ide
- [4] Trinamic. QBL4208-x-1k. https://www.trinamic.com/products/drives/bldc-motors-details/ qbl4208-x-1k/

<!-- image -->

## 11 Figures Index

| 2 | Heat Sink Mounting . . . . . . . . . . . 8 |
| - | - |
| 3 | TMCM-1617-GRIP-REF Connectors (bottom view) . . . . . . . . . . . . . . |
| 4 | 9 EtherCAT® Connector (J201) . . . . . 10 IO-Link Connector (J202) . . . . . . . . |
| 5 | 10 |
| 6 | Supply and RS485 Connector (J203) . 11 |

1

TMCM-1617-GRIP-REF Dimensions . .

7

7

9

8

TMCM-1617-GRIP-REF

Output

Data Bit Sizes and Bit Positions Pro-

.

.

.

20

cess Data Bit Sizes and Bit Positions

.

19

TMCM-1617-GRIP-REF attached to a

TMCM-1617-GRIP-REF Input Process

QBL4208-61-04-013-1k . . .

.

.

.

.

.

.

45

<!-- image -->

.

## 12 Tables Index

| 2 | EtherCAT® . . |  | 13 | RS485 Electrical Characteristics . |  |
| - | - | - | - | - | - |
|  | LEDs (D303-D305) | 10 |  |  | 16 |
| 3 4 | . . . Motor connector (PTH203-PTH205) | 11 | 14 | . . Hall Sensor Electrical Characteristics . | 16 |
|  | . Brake Output Connector (PTH206- PTH207) . . . . . . . . . . . . . . . . . . . . . . | 11 | 15 16 | Encoder Electrical Characteristics . Analog I/O Electrical Characteristics | 16 16 |
| 5 | Hall Sensor Connector (J206) . . . . | 12 | 17 | Digital I/O Electrical Characteristics Parameter List . . . . . . . . . . . . . | 17 24 |
| 6 7 | ABN Encoder Connector (J205) Analog I/O Connector (J204) . . . . . . | 12 12 | 19 20 | AOI0 Mode . . . . . . . . . . . . . . . |  |
| 8 | Analog I/O Modes . . . . . . . . . . . . |  | 21 | AI1/AI2 . . . . . . . . . . | 46 46 |
| 9 |  | 13 |  | Mode |  |
|  | Digital I/O Connector (J207) . . . . . Programming Connector | 14 14 | 22 | . . . Hardware Revision . . . . . . . . . . Firmware Revision | 53 53 |
| 10 | . (J301) . . . . Ratings . |  | 23 | . . . . . . . . . . |  |
| 11 | Absolute Maximum . . . . . | 15 | 24 | Document Revision . . . . . . . . . . | 53 |

.

.

.

15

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

5

12

IO-Link Electrical Characteristics

## 13 Supplemental Directives

## 13.2 Copyright

## 13.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 13.3 Trademark Designations and Symbols

Redistribution of sources or derived formats (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete data sheet, user manual, and documentation of this product including associated application notes; and a reference to other available product-related documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 13.4 Target User

This HW &amp; IOLINK FW Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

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

| 1.0 12.02.2021 MM |
| - |

## 14.2 Firmware Revision

Version Date Author Description Description

Table 22: Hardware Revision

| 1.01 | 21.05.2021 | BP | Launch release. |
| - | - | - | - |
| 1.02 | 03.06.2021 | BP | Ability to restart the TMCL bootloader. |
| 1.03 | 08.07.2021 | BP | IO-Link compliance update. |

## 14.3 Document Revision

Version Date Author Description

Table 23: Firmware Revision

| 1.01 | 07.05.2021 | MM/BP | Launch release. |
| - | - | - | - |
| 1.02 | 04.06.2021 | BP/ED | Adds section 9. |
| 1.03 | 08.07.2021 | BP | Firmware revision update - no change in content. |

Table 24: Document Revision

<!-- image -->