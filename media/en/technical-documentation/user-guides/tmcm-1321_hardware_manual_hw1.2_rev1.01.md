<!-- lastmod 2023-09-26 -->
## TMCM-1321 Hardware Manual

The TMCM-1321 is an easy to use, single axis controller/driver for 2-phase bipolar stepper motors with separate home and stop switch inputs. The built-in magnetic encoder can be used when a suitable magnet is attached to the motor axis, enabling also closed-loop operation. As an alternative, an optical encoder can be connected via digital ABN inputs. Different ramp shapes can be selected. Dynamic current control, and quiet, smooth and efficient operation are combined with StallGuard™ and CoolStep™ features.

Hardware Version V1.2 | Document Revision V1.01 · 2021-MAR-04

<!-- image -->

- Laboratory Automation

## Applications

- Manufacturing

## Simplified Block Diagram

- Semiconductor Handling
- Factory Automation
- Robotics
- Test &amp; Measurement
- Single axis stepper motor control

## Features

- Supply voltage 24V DC
- Hardwaremotioncontollerwithdifferent types of ramps
- Upto0.7ARMS(1Apeak)motorcurrent
- Closed-loop operation possible · RS485 interface
- ABN encoder input
- Generalpurposeinputsandoutputs
- Built-in magnetic encoder chip
- Life Science
- Liquid Handling
- Biotechnology

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

|  | 1.1 General Features | . . . . . . . . . . . . . . . . . . . . . | 3 |
| - | - | - | - |
| 2 | Order Codes | Order Codes | 4 |
| 3 | Mechanical and Electrical Interfacing 3.1 . . . . . . . . . . . . . . . | Mechanical and Electrical Interfacing 3.1 . . . . . . . . . . . . . . . | 5 5 |
|  | TMCM-1321 Dimensions Mounting Considerations | . . | 5 |
|  | 3.2 | . . . . . . . . . . . . . . . . |  |
| 4 | Connectors and LEDs | Connectors and LEDs | 6 6 |
|  | Connector . . . . . | . . . . . . . . . . . . |  |
|  | 4.1 4.2 | Power supply and I/O Motor Connector . . . . . . . . . . . . . . . . . . . | 7 |
|  | 4.3 | Encoder Connector . . . . . . . . . . . . . . . . . | 7 |
|  | 4.4 | RS485 Connection . . . . . . . . . . . . . . . . . . . | 8 |
|  |  | . RS485 Bus Adapters . . . . . . . . . . . . . . . . . . . . | 9 |
|  | 4.5 | . . . . . . . . . . . . . . . . . . . . . |  |
|  | 4.6 | Status LED . . . | 9 |
| 5 | Operational Ratings and Characteristics . . . . . . . | Operational Ratings and Characteristics . . . . . . . | 11 11 |
|  | 5.1 5.2 | Absolute Maximum Ratings . . | 11 |
|  | 5.3 | . . . . . . Electrical Characteristics (Ambient Temperature 25° C) . . . |  |
|  | 5.4 | I/O Ratings (Ambient Temperature 25° C) . . . . Functional Characteristics . . . . . . . . . . . . . . . . | 11 12 |
|  |  | . . . |  |
|  | 5.5 | Other Requirements . . . . . . . . . . . . . . . . | 12 |
| 6 | Figures Index | Figures Index | 13 |
| 7 | Tables Index | Tables Index | 14 15 |
| 8 | Supplemental Directives 8.1 | . . . . . . . . . . . . . . . . . . | 15 15 |
|  |  | Producer Information . . . . . . . . . . . . . . . |  |
|  | 8.2 | Copyright |  |
|  | 8.3 | . . . . . . . . . . . Trademark Designations and Symbols . . . . . . . . . Target User . . . . . . . . . . . . . . . . | 15 |
|  | 8.4 8.5 | . . . . . . . . Disclaimer: | 15 15 |
|  |  | Life Support Systems . . . . . . . . . . . . Disclaimer: Intended Use . . . |  |
|  | 8.6 8.7 | . . . . . . . . . . . . . | 15 |
|  |  | Collateral Documents & Tools . . . . . . . . . . . . . . | 16 |
| 9 | Revision History | Revision History | 17 |
|  | 9.1 | . . . . . . . . . . . . . . . . . . . . | 17 |
|  | Hardware Revision 9.2 Document Revision | Hardware Revision 9.2 Document Revision | 17 |
|  |  | . . . . . . . . . . . . . . . . . . . . |  |

3

<!-- image -->

1

Features

## 1 Features

## 1.1 General Features

The TMCM-1321 is a highly integrated stepper motor driver and controller and includes a fully featured hardware motion controller and magnetic encoder chip. It drives up to 0.7A RMS motor phase current at 24V nominal. Configuration and control is possible via its RS485 bus interface. The module can directly be mounted on the back bell of standard NEMA11 stepper motors which are equipped with a diametrical 2-pole magnet in their rear shaft. As an alternative, an optical encoder (mounted directly on the motor shaft) can be used instead of the magnet.

## Main Characteristics

- Motor driver stage with 0.7A RMS phase current
- Supply Voltage +24V nom. (+9V to +28V DC)
- Highest micro step resolution, up to 256 micro steps per full step
- ABN encoder interface
- Magnet encoder chip (AS5047) with 14 bit resolution (16384cpr) for position feedback
- EEPROM for permanent onboard parameter storage
- Home and stop switch inputs, also usable as general purpose inputs
- Advanced s-shape ramps hardware motion controller (TMC4361A-LA)
- One general purpose output
- High-precision sensorless load measurement using StallGuard2™
- High performance SpreadCycle™ chopper mode
- Automatic current scaling algorithm CoolStep™ to save energy and keep your drive cool

## RS485 Bus Interface

- Bit rates of up to 115200bps
- Standard RS485 Bus Interface for control and configuration
- TMCL protocol
- Firmware update via RS485

<!-- image -->

## 2 Order Codes

Order Code Description

Order Code Description Size (LxW)

Table 1: Order codes

| TMCM-1321 | Module, 0.7A RMS, +24V DC, RS485 Bus interface, TMCL firmware | 28mm x 28mm |
| - | - | - |

Table 2: Order codes cable loom

| TMCM-1321-CABLE | Cable loom for TMCM-1321: • 1x cable loom for motor connector with 4-pin JST PH series connector • 1x cable loom for encoder connector with 5-pin JST PH series connector • 1x cable loom for power, interface and I/O connector with 8-pin JST PH se- ries connector |
| - | - |

<!-- image -->

## 3 Mechanical and Electrical Interfacing

TMCM-1321 has a size of 28mm x 28mm with round-shaped corners. It has two M2.5 mounting holes that allow for easy assembly to the back bell of a standard NEMA11 stepper motor. Motor, Power and I/O connectors are placed on opposite edges of the board.

## 3.1 TMCM-1321 Dimensions

Figure 1: TMCM-1321 dimensions

<!-- image -->

## 3.2 Mounting Considerations

The module can directly be mounted on the back bell of standard NEMA11 stepper motors. If the built-in magnetic encoder is to be used a diametrical two pole magnet has to be mounted onto the rear shaft of the motor. If an optical encoder is to be used the optical encoder has to be mounted to the motor shaft (without any gearing in between). The TMCM-1321 module has two metal plated mounting holes. Both mounting holes are connected to board supply ground. Please keep this in mind when mounting the board to the rear side of a motor.

<!-- image -->

Figure 2: TMCM-1321 example motor assembly

<!-- image -->

## 4 Connectors and LEDs

The TMCM-1321 is equipped with three connectors - one 8-pin connector for power supply, communication (RS485) and I/O, one 5-pin connector for external ABN encoders and one 4-pin connector for connecting the stepper motor.

Figure 3: TMCM-1321 connectors

<!-- image -->

Overview of connector and mating connector types:

Label Connector type Mating connector type

Table 3: Connector and mating connectors

| Power supply and I/O connector | JST PH series, 8 pins, 0.1" pitch | Connector housing: JST PHR-8 Contacts, Wire: AWG 24 |
| - | - | - |
| Encoder connector | JST PH series, 5 pins, 0.1" pitch | Connector housing: JST PHR-5 Contacts, Wire: AWG 24 |
| Motor connector | JST PH series, 4 pins, 0.1" pitch | Connector housing: JST PHR-4 Contacts, Wire: AWG 24 |

## 4.1 Power supply and I/O Connector

Pin no.

Pin name Description

| 1 | GND | Supply and signal ground connection |
| - | - | - |
| 2 | +24V | Supply voltage input (+6V to +28V DC) |
| 3 | RS485+ | RS485 bus interface (non-inverting) |
| 4 | RS485- | RS485 bus interface (inverting) |
| 5 | OUT0 | General purpose output, open drain |
| 6 | HOME / IN0 | Home switch input, also usable as general purpose input (+24V compatible) |
| 7 | STOPL / IN1 | Left stop switch input, also usable as general purpose input (+24V compatible) |
| 8 | STOPR / IN2 | Right stop switch input, also usable as general purpose input (+24V compati- ble) |

Table 4: TMCM-1321 Power supply and I/O connector pin assignment

<!-- image -->

## NOTICE

## NOTICE

Always keep the power supply voltage below the upper limit of 28V! Otherwise the driver electronics will be seriously damaged. Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended.

Rule of thumb for size of electrolytic capacitor: C = 1000 µF A × I SUPPLY

Add external power supply capacitors! It is recommended to connect an electrolytic capacitor of significant size (e.g. 470 µ F/35V) to the power supply lines next to the TMCM-1321!

In addition to power stabilization (buffer) and filtering this added capacitor will also reduce any voltage spikes which might otherwise occur from a combination of high inductance power supply wires and the ceramic capacitors. In addition it will limit slew-rate of power supply voltage at the module. The low ESR of ceramiconly filter capacitors may cause stability problems with some switching power supplies.

## 4.2 Motor Connector

Pin no.

Pin name Description

## NOTICE

Table 5: Motor connector pinning

| 1 | A1 | Motor phase A pin 1 |
| - | - | - |
| 2 | A2 | Motor phase A pin 2 |
| 3 | B1 | Motor phase B pin 1 |
| 4 | B2 | Motor phase B pin 2 |

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is connected / disconnected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off or disconnect power supply before connecting or disconnecting the motor.

## 4.3 Encoder Connector

Pin no.

Pin name Description

| 1 | GND | Supply and signal ground |
| - | - | - |
| 2 | +5V | +5V encoder supply output |
| 3 | A | Encoder A channel |
| 4 | B | Encoder B channel |
| 5 | N | Encoder null channel |

Table 6: Motor connector pinning

<!-- image -->

## 4.4 RS485 Connection

For remote control and communication with a host system the TMCM-1321 provides a RS485 bus interface. For proper operation the following items should be taken into account:

## 1. BUS STRUCTURE:

The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

Figure 4: RS485 bus structure with termination resistors

<!-- image -->

## 2. BUS TERMINATION:

## 3. NUMBER OF NODES:

Especially for longer buses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1321 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

The RS485 electrical interface standard (EIA-485) allows up to 32 nodes to be connected to a single bus. The bus transceiver used on the TMCM-1321 units (SN65HVD1781D) offers a significantly reduced bus load compared to the standard and allows a maximum of 255 units to be connected to a single RS485 bus using standard TMCL firmware. Please note: usually it cannot be expected to get reliable communication with the maximum number of nodes connected to one bus and maximum supported communication speed at the same time. Instead, a compromise has to be found between bus cable length, communication speed and number of nodes.

The maximum RS485 communication speed supported by the TMCM-1321 hardware is 1Mbit/s. Factory default is 9600 bit/s. Please see separate TMCM-1321 TMCL firmware manual for information regarding other possible communication speeds below the upper hardware limit.

## 4. COMMUNICATION SPEED:

## 5. NO FLOATING BUS LINES:

There are actually two options which can be recommended: Add resistor (bias) network on one side of the bus, only (120R termination resistor still at both ends):

Avoid floating bus lines while neither the host/master nor one of the slaves along the bus line is transmitting data (all bus nodes switched to receive mode). Floating bus lines may lead to communication errors. In order to ensure valid signals on the bus it is recommended to use a resistor network connecting both bus lines to well defined logic levels.

<!-- image -->

Figure 5: RS485 bus lines with resistor (bias) network on one side, only

<!-- image -->

Or add resistor network at both ends of the bus (like Profibus™ termination):

Figure 6: RS485 bus lines with Profibus™recommended line termination

<!-- image -->

## 4.5 RS485 Bus Adapters

To quickly connect to the TMCM-1321 a PC based integrated development environment called TMCL-IDE is available. The latest release can be downloaded for free from our web site: www.trinamic.com A number of common CAN interface adapters from different manufactures is supported from within this software. Please make sure to check our web site from time to time for the latest version of the software!

## 4.6 Status LED

The TMCM-1321 module is equipped with a green status LED. When in TMCL mode the LED is blinking. When in boot loader mode the LED is constantly on.

<!-- image -->

<!-- image -->

Figure 7: TMCM-1321 LED

<!-- image -->

## 5 Operational Ratings and Characteristics

## 5.1 Absolute Maximum Ratings

Parameter

| Supply voltage | +9 | +28 | V |
| - | - | - | - |
| Working temperature | -30 | +40 | ° C |
| Motor coil current / sine wave peak |  | 1.0 | A |
| Continuous motor current ( RMS ) |  | 0.7 | A |

## NOTICE

Min Max Unit

Stresses above those listed under "'Absolute Maximum Ratings"' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

## 5.2 Electrical Characteristics (Ambient Temperature 25° C)

Parameter Symbol

| Supply voltage | VDD | 9 | 24 | 28 | V |
| - | - | - | - | - | - |
| Motor coil current / sine wave peak (chopper regulated, ad- justable via RS485 interface) | I COILpeak | 0 |  | 1.0 | A |
| Continuous motor current ( RMS ) | I COILRMS | 0 |  | 0.7 | A |

Table 8: Electrical Characteristics

## 5.3 I/O Ratings (Ambient Temperature 25° C)

Parameter Symbol Min Min Typ Typ Max Unit Max Unit

Table 9: I/O ratings

| Input voltage | V IN |  | 5 | 5.5 | V |
| - | - | - | - | - | - |
| Low level voltage | V L | 0 |  | 1.75 | V |
| High level voltage | V H | 3.25 |  | 5 | V |

<!-- image -->

## 5.4 Functional Characteristics

Parameter Description / Value

Table 10: Functional Characteristics

| Control | RS485 bus interface, four digital inputs, one configurable output |
| - | - |
| Communication | RS485 bus interface for control and configuration using TMCL protocol, up to 115200bps (default 9600bps) |
| Driving Mode | spreadCycle, constant T off chopper, adaptive current control via stallGuard2 and coolstep |
| Stepping Resolution | Full, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256 step |

## 5.5 Other Requirements

Specifications Description or Value

| Cooling | Free air |
| - | - |
| Working environment | Avoid dust, water, oil mist and corrosive gases, no condensation, no frosting |
| Working temperature | -30° C to +40° C |

Table 11: Other Requirements and Characteristics

<!-- image -->

## 6 Figures Index

|  | TMCM-1321 |  |
| - | - | - |
| 2 | example motor assembly 5 TMCM-1321 connectors . . . . . . . . 6 network on one side, only . . | 9 |
| 3 4 | . . . . . 6 RS485buslineswithProfibus™recommended line termination . . . . . . . . . . . . . | 9 |
|  | . . . . . . . . . . . . . . . . . 7 TMCM-1321 LED . . . . . . |  |
| RS485 bus resistors | structure with termination 8 . . . . . . . | 10 |

(bias)

<!-- image -->

1

TMCM-1321 dimensions . . . . . .

.

.

5

5

RS485 bus lines with resistor

## 7 Tables Index

|  | . . | 4 9 | I/O ratings . . . . . . . . . . . . . . . |  |
| - | - | - | - | - |
| 2 3 | Order codes cable loom Connector |  |  | 11 |
|  | . . . . . . and mating connectors . | 6 10 11 | . Functional Characteristics | 12 |
| 4 | . TMCM-1321 Power supply and I/O connector pin assignment . . . . . . . Motor connector pinning . . . . . . . . . . . . | 6 7 | . . . . . . . Other Requirements and Characteris- tics . . . . . . . . . . . . . . . . . . . . . Hardware Revision . . . . . . . . . . . . . . . . . . . . . . | 12 17 |
| 5 | . | 12 13 |  | 17 |
| 6 | Motor connector pinning . | 7 | Document Revision |  |

.

.

.

11

<!-- image -->

1

Order codes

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

4

8

Electrical Characteristics

.

.

.

.

.

## 8 Supplemental Directives

## 8.2 Copyright

## 8.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 8.3 Trademark Designations and Symbols

Redistributions of source or derived format (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete Datasheet User Manual documentation of this product including associated Application Notes; and a reference to other available productrelated documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 8.4 Target User

This Hardware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 8.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 8.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 8.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 9 Revision History

## 9.1 Hardware Revision

Version Date Author

| 1.2 | 2021-01-22 | TMC | First release. |
| - | - | - | - |

## 9.2 Document Revision

Version Date Author Description Description

Table 12: Hardware Revision

| 1.00 | 2021-01-22 | TMC | First release. |
| - | - | - | - |
| 1.01 | 2021-03-04 | TMC | Updated application list. |

Table 13: Document Revision

<!-- image -->