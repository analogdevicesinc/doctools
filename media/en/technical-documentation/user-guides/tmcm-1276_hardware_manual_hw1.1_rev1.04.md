<!-- lastmod 2025-09-05 -->
## TMCM-1276 Hardware Manual

TMCM-1276 is an easy to use smart stepper motor driver module. The module is controlled via a CAN bus interface and comes with two firmware options - TMCL and CANopen. TMCM-1276 features StealthChop™ for absolute silent motor control, SpreadCycle™ for high speed stepper motor commutation, a fully integrated hardware motion controller with SixPoint™ motion ramps, as well as StallGuard2™ and CoolStep™.

Hardware Version V1.10 | Document Revision V1.04 · 2021-SEP-28

<!-- image -->

## Applications

- Manufacturing
- Lab-Automation

## Simplified Block Diagram

- Robotics
- Factory Automation

## Features

- TMCL or CANopen protocol
- Supply Voltag +10 to +30V DC · CAN bus interface
- Integrated SixPoint™ rampmotion controller
- SpreadCycle™ smart mixed decay · StallGuard2™ load detection
- StealthChop™ silent PWM mode
- CoolStep™ autom. current scaling
- Aluminumhousingwithstainlesssteel cover
- CNC

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| 1.1 General Features 1.2 TRINAMIC's | 1.1 General Features 1.2 TRINAMIC's | . . . . . | 3 |
| - | - | - | - |
|  |  | . . . . . . Unique Features . . . . . . . | 4 4 |
|  | 1.2.1 | stealthChop™ . . . . . spreadCycle™ | 4 |
|  | 1.2.2 | . . . . . . . . . | 4 |
|  | 1.2.3 | stallGuard2 . . . . . . . . . |  |
|  | 1.2.4 1.2.5 | coolStep | 5 |
|  |  | . . . . . . . . . . sixPoint Motion Controller | 5 |
| 2 | Order Codes | Order Codes | 7 |
| 3 Mechanical and Electrical Interfacing . . . . | 3 Mechanical and Electrical Interfacing . . . . | 3 Mechanical and Electrical Interfacing . . . . | 8 |
|  | 3.1 TMCM-1276 Dimensions . . | . | 8 |
| 4 Connectors and LEDs 4.1 Power | 4 Connectors and LEDs 4.1 Power | 4 Connectors and LEDs 4.1 Power | 9 9 |
|  |  | supply and I/O Connector . . Connection . . . . . . . . . . |  |
|  | 4.2 | CAN . . | 10 |
|  | 4.3 | Motor Connector . . . . . . . . . . . . . . . . . . | 11 12 |
|  | 4.4 | LEDs . . . . . . . . . . . . |  |
| 5 Functional Description 5.1 Typical Application | 5 Functional Description 5.1 Typical Application | 5 Functional Description 5.1 Typical Application | 13 13 |
|  |  | Wiring . . . . . . . . . . . . . . . . . . |  |
| 6 | 5.2 | Inputs . . . . . . | 13 |
| Operational Ratings and Characteristics Absolute . . . . . . . . | Operational Ratings and Characteristics Absolute . . . . . . . . | Operational Ratings and Characteristics Absolute . . . . . . . . | 14 14 |
|  | 6.1 | Maximum Ratings |  |
| . 6.2 Electrical Characteristics (Ambient Temperature I/O Ratings (Ambient Temperature 25° C) . | . 6.2 Electrical Characteristics (Ambient Temperature I/O Ratings (Ambient Temperature 25° C) . | . 6.2 Electrical Characteristics (Ambient Temperature I/O Ratings (Ambient Temperature 25° C) . | 14 14 |
|  | 6.3 | Characteristics . . |  |
|  | 6.4 | Functional . . . . . . . | 15 15 |
|  | 6.5 | Other Requirements . . . . . . |  |
| 7 | Abbreviations used in this Manual | Abbreviations used in this Manual | 15 |
| 8 | Figures Index | Figures Index | 16 |
| 9 Tables Index | 9 Tables Index | 9 Tables Index | 17 |
| 10 Supplemental Directives | 10 Supplemental Directives | 10 Supplemental Directives | 18 18 |
|  | 10.1 Producer Information 10.2 Copyright . . . . . . . . | . . . . . . . . | 18 |
|  | 10.3 | 10.3 | 18 |
|  | . . . . . . . . . . Trademark Designations and Symbols . . . . . . . . . . . . . | . . . . . . . . . . Trademark Designations and Symbols . . . . . . . . . . . . . | 18 |
|  | 10.4 Target User . . . . 10.5 | 10.4 Target User . . . . 10.5 | 18 |
|  | Disclaimer: Life Support Systems . . | . . |  |
| 10.6 Disclaimer: Intended Use . . Tools | 10.6 Disclaimer: Intended Use . . Tools | . . . . . . | 18 19 |
| 10.7 Collateral Documents & 11 Revision History . . | 10.7 Collateral Documents & 11 Revision History . . | 10.7 Collateral Documents & 11 Revision History . . | 20 |
| 11.1 Hardware Revision 11.2 Document Revision | 11.1 Hardware Revision 11.2 Document Revision | . . . . . . . . . . . . . . . . . . | 20 20 |

3

<!-- image -->

1

Features

## 1 Features

## 1.1 General Features

The TMCM-1276 is a complete stepper driver and controller solution with state of the art feature set. It is highly integrated and offers convenient handling via CAN interface. The TMCM-1276 includes driver electronics and a fully featured hardware motion controller. It can be used in many decentralized applications and has been designed for up to 3A RMS (4.2A peak) phase current and 24V DC nominal supply voltage. With StealthChop™, the TMCM-1276 offers absolutely silent and smooth motor operation for lower and medium velocities. SpreadCycle™ is a high performance current controlled chopper mode for highest velocities with perfect zero crossing performance. With StallGuard2™, a sensorless load detection feature is available for automatic end step detection and load monitoring. stallGuard2 is also used for the automatic current scaling feature CoolStep™. The TMCM-1276 comes with a CAN bus interface and four (4) digital inputs.

## Main Characteristics

- 3A RMS phase current (ca. 4.2A peak phase current)
- Supply Voltage +24V nom. (+10V to +30V DC)
- Highest micro step resolution, up to 256 micro steps per full step
- Permanent onboard parameter storage
- Available with enclosure
- Advanced SixPoint™ ramp hardware motion controller
- High performance SpreadCycle™ chopper mode
- Noiseless StealthChop™ chopper mode for slow to medium velocities
- High-precision sensorless load measurement with StallGuard2™
- Automatic current scaling algorithm CoolStep™ to save energy and keep your drive cool

## I/Os

- Enable input to power-on/-off driver H-bridges
- Home and reference switch inputs
- Optionally configurable analog input
- Optionally configurable incremental encoder inputs (quadrature channels A and B only, no N channel)

## CAN Bus Interface

- CAN bit rate of 20...1000kBit/s
- Standard CAN Bus Interface for control and configuration
- TMCL-based protocol with TMCL firmware option
- CANopen protocol with DS402 device profile with CANopen firmware option

<!-- image -->

## 1.2 TRINAMIC's Unique Features

stealthChop is an extremely quiet mode of operation for low and medium velocities. It is based on a voltage mode PWM. During standstill and at low velocities, the motor is absolutely noiseless. Thus, stealthChop operated stepper motor applications are very suitable for indoor or home use. The motor operates absolutely free of vibration at low velocities. With stealthChop, the motor current is applied by driving a certain effective voltage into the coil, using a voltage mode PWM. There are no more configurations required except for the regulation of the PWM voltage to yield the motor target current.

Figure 1: Motor coil sine wave current using stealthChop (measured with current probe)

<!-- image -->

## 1.2.2 spreadCycle™

The spreadCycle chopper is a high-precision, hysteresis-based, and simple to use chopper mode, which automatically determines the optimum length for the fast-decay phase. Several parameters are available to optimize the chopper to the application. spreadCycle offers optimal zero crossing performance compared to other current controlled chopper algorithms and thereby allows for highest smoothness. The true target current is powered into the motor coils.

Figure 2: spreadCycle principle

<!-- image -->

stallGuard2 is a high-precision sensorless load measurement using the back EMF of the motor coils. It can be used for stall detection as well as other uses at loads below those which stall the motor. The

<!-- image -->

## 1.2.1 stealthChop™

## 1.2.3 stallGuard2

stallGuard2 measurement value changes linearly over a wide range of load, velocity, and current settings. At maximum motor load, the value reaches zero or is near zero. This is the most energy-efficient point of operation for the motor.

Figure 3: stallGuard2 Load Measurement as a Function of Load

<!-- image -->

## 1.2.4 coolStep

coolStep is a load-adaptive automatic current scaling based on the load measurement via stallGuard2. coolStep adapts the required current to the load. Energy consumption can be reduced by as much as 75%. coolStep allows substantial energy savings, especially for motors which see varying loads or operate at a high duty cycle. Because a stepper motor application needs to work with a torque reserve of 30% to 50%, even a constant-load application allows significant energy savings because coolStep automatically enables torque reserve when required. Reducing power consumption keeps the system cooler, increases motor life, and allows for cost reduction.

Figure 4: Energy Efficiency Example with coolStep

<!-- image -->

## 1.2.5 sixPoint Motion Controller

TRINAMIC's sixPoint motion controller is a new type of ramp generator, which offers faster machine operation compared to the classical linear acceleration ramps. The sixPoint ramp generator allows adapting the acceleration ramps to the torque curves of a stepper motor and uses two different acceleration settings each for the acceleration phase and for the deceleration phase

<!-- image -->

<!-- image -->

Figure 5: Typical motion profile with TRINAMIC's sixPoint motion controller

<!-- image -->

## 2 Order Codes

Order Code

Order Code Description Description Size (LxWxH)

| TMCM-1276-TMCL | Controller/Driver Module without motor, +24V DC, CAN Bus interface, TMCL firmware, weight ca. 150g | 80mm x 60mm x 13mm |
| - | - | - |
| TMCM-1276-CANOpen | Controller/Driver Module without motor, +24V DC, CAN Bus interface, CANopen firmware, weight ca. 150g | 80mm x 60mm x 13mm |

Table 1: Order codes

| TMCM-1276- CABLE | Cable loom for TMCM-1276: • 1x cable loom for motor connector with 4-pin JST EHseries connector • 1x cable loom for Power supply and I/O connector with 10-pin JST EH series connector |
| - | - |

Table 2: Order codes cable loom

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The dimensions of the TMCM-1276 are approx. 80mm x 60mm x 13mm. There are four mounting holes for M3 screws for mounting the TMCM-1276. These mounting holes are located in the bottom / base plate and accessible after removing the top cover (see 6, right figure, mounting holes marked red). Two of them at opposite positions can be used for mounting the module to the backside of our NEMA23 stepper motors (screw/thread length depends on motor size). The other two can be used for mounting the module to the backside of our NEMA24 stepper motors (screw/thread length depends on motor size).

## 3.1 TMCM-1276 Dimensions

<!-- image -->

Figure 6: TMCM-1276 top view mechanical dimensions

<!-- image -->

Figure 7: TMCM-1276 housing base dimensions and screw hole positions

<!-- image -->

## 4 Connectors and LEDs

The TMCM-1276 offers two connectors - one 10-pin connector for power supply, communication (CAN) and four Inputs and one four pin connector for connecting the motor.

Figure 8: TMCM-1276 connectors

<!-- image -->

Overview of connector and mating connector types:

Label Connector type Mating connector type

Table 3: Connector and mating connectors

| Power and I/O connector | JST B10B-EH-A (JST PH series, 10pins, 2.5mm pitch) | Connector housing: JST EHR- 10 Contacts: JST SEH-001T-P0.6 Wire: 0.33mm 2 , AWG 22 |
| - | - | - |
| Motor connector | JST B4B-EH-A (JST EH series, 4pins, 2.5mm pitch) | Connector housing: JST EHR- 4 Contacts: JST SEH-001T-P0.6 Wire: 0.33mm 2 , AWG 22 |

## 4.1 Power supply and I/O Connector

Pin no.

Pin name Description Pin no.

| 1 | GND | Power supply and signal ground connection |
| - | - | - |
| 2 | +24V | Power supply voltage input (+10V to +30V DC) |
| 3 | CAN_H | Differential CAN bus signal (non-inverting) |
| 4 | CAN_L | Differential CAN bus signal (inverting) |
| 5 | GND | Signal ground connection |
| 6 | +5V | 5V output, 100mA maximum load, e.g. for end / home switch circuit or exter- nal encoder supply |

<!-- image -->

Pin name

## NOTICE

## NOTICE

Description

Table 4: TMCM-1276 Power and I/O connector pin assignment

| 7 | HOME (GPI0) | General purpose input 0, can be used as HOME switch input, also. Config- urable as analog input AIN0 via software (+5V compatible, internal 10k pull- up to +5V) |
| - | - | - |
| 8 | REFL (GPI1) | General purpose input 1, can be used as left reference / stop switch input REFL / STOP_L, also. Configurable as incremental encoder input channel A via software (+5V TTL compatible, internal 10k pull-up to +5V) |
| 9 | REFR (GPI2) | General purpose input 2, can be used as right reference / stop switch input REFR / STOP_R, also. Configurable as incremental encoder input channel B via software (+5V TTL compatible, internal 10k pull-up to +5V) |
| 10 | ENN (GPI3) | ENABLE NOTinput (active low) for driver stage, 0 = enabled, 1 = disabled (+5V TTL compatible, internal 10k pull-up to +5V) |

Always keep the power supply voltage below the upper limit of 30V! Otherwise the driver electronics will be seriously damaged. Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended.

Rule of thumb for size of electrolytic capacitor: C = 1000 µF A × I SUPPLY In addition to power stabilization (buffer) and filtering this added capacitor will also reduce any voltage spikes which might otherwise occur from a combination of high inductance power supply wires and the ceramic capacitors. In addition it will limit slew-rate of power supply voltage at the module. The low ESR of ceramiconly filter capacitors may cause stability problems with some switching power supplies.

Add external power supply capacitors! It is recommended to connect an electrolytic capacitor of significant size (e.g. 470 µ F/35V) to the power supply lines next to the TMCM-1276!

## NOTICE

Tie ENN to GND in order to enable driver stage! Please note that pin 10 of the Power supply and I/O connector is a driver stage enable input (active low) with an internal pull-up resistor. In order to enable motor driver stage and be able to move the motor using appropriate software commands it is necessary to tie this input to GND.

## 4.2 CAN Connection

For remote control and communication with a host system the TMCM-1276 provides a CAN bus interface. For proper operation the following items should be taken into account when setting up a CAN network:

Bus Structure The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

<!-- image -->

Figure 9: CAN bus strcuture

<!-- image -->

Bus Termination Especially for longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The TMCM-1276 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

Number of Nodes The bus transceiver used on the TMCM-1276 (TJA1051) supports at least 100 nodes under optimum conditions. Practically achievable number of nodes per CAN bus highly depend on bus length (longer bus → less nodes) and communication speed (higher speed → less nodes).

CAN Bus Adapters To quickly connect to the TMCM-1276 a PC based intergated development environmentTMCL-IDEisavailable. Latest release can be downloaded for free from our web site: www.trinamic.com A number of common CAN interface adapters from different manufactures is supported from within this software. Please make sure to check our web site from time to time for the latest version of the software!

## 4.3 Motor Connector

Pin no.

Pin name

NOTICE

Description

Table 5: Motor connector pinning

| 1 | B1 | Motor phase B pin 1 |
| - | - | - |
| 2 | B2 | Motor phase B pin 2 |
| 3 | A1 | Motor phase A pin 1 |
| 4 | A2 | Motor phase A pin 2 |

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is connected / disconnected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off or disconnect power supply before connecting or disconnecting the motor.

<!-- image -->

## 4.4 LEDs

State green LED

The TMCM-1276 includes two LEDs: one green status LED and one red error LED. See figure 10 for LED location.

Figure 10: TMCM-1276 LED colors and loacation

<!-- image -->

Depending on the firmware option (TMCL or CANopen), these LEDs have different functionality. Main states for TMCL:

| Flashing | off | Firmware running (normal operation mode) |
| - | - | - |
| Permanent on | Permanent on | Bootloader mode, firmware update supported |

Description TMCL Firmware

Table 6: LED functionality description

For CANopen firmware LED functionality has been implemented based on CANopen standard.

State red LED

<!-- image -->

## 5 Functional Description

The TMCM-1276 driver/controller's wiring is straightforward as shown in the following figure.

## 5.1 Typical Application Wiring

- Power supply must be connected to V+ and GND.
- ENN - connect ENN signal to GND in order to enable driver stage
- CAN - use appropriate CAN interface adapter

Figure 11: Typical application scenario for remote control of TMCM-1276

<!-- image -->

## 5.2 Inputs

The four inputs of the TMCM-1276 are +5V TTL compatible with internal pull-ups (10k) to +5V and not optically isolated.

<!-- image -->

## 6 Operational Ratings and Characteristics

## 6.1 Absolute Maximum Ratings

Parameter

| Supply voltage | +10 | +30 | V |
| - | - | - | - |
| Working temperature | -30 | +40 | ° C |
| Motor coil current / sine wave peak |  | 4.2 | A |
| Continuous motor current ( RMS ) |  | 3 | A |

## NOTICE

Min Max Unit

Stresses above those listed under "'Absolute Maximum Ratings"' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

## 6.2 Electrical Characteristics (Ambient Temperature 25° C)

Parameter Symbol Min

Table 8: Electrical Characteristics

| Supply voltage | VDD | 10 | 24 | 30 | V |
| - | - | - | - | - | - |
| Motor coil current / sine wave peak (chopper reg- ulated, adjustable in software) | I COILpeak | 0 |  | 4.2 | A |
| Continuous motor current ( RMS ) | I COILRMS | 0 |  | 3 | A |
| Power supply current | I DD |  | ≪ I COIL | 1.7 ∗ I COIL | A |

Please note: maximum motor current settings may require appropriate cooling of the unit

## 6.3 I/O Ratings (Ambient Temperature 25° C)

Parameter Typ Symbol Min Typ Max Max Unit Unit

Table 9: I/O ratings

| Input voltage | V IN |  | 5 | 5.5 | V |
| - | - | - | - | - | - |
| Low level voltage | V L | 0 |  | 1.5 | V |
| High level voltage | V H | 3.5 |  | 5 | V |

<!-- image -->

## 6.4 Functional Characteristics

Parameter Description / Value

Table 10: Functional Characteristics

| Control | CAN bus interface and four digital inputs for referencing, incremental en- coder, and NOT_ENABLE |
| - | - |
| Communication | CAN bus interface for control and configuration, 20...1000kBit/s |
| Driving Mode | spreadCycle, stealthChop, and constant T off chopper, adaptive current control via stallGuard2 and coolstep |
| Stepping Resolution | Full, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256 step |

## 6.5 Other Requirements

Specifications Description or Value

Table 11: Other Requirements and Characteristics

| Cooling | Free air |
| - | - |
| Working environment | Avoid dust, water, oil mist and corrosive gases, no condensation, no frost- ing |
| Working temperature | -30° C to +50° C |

## 7 Abbreviations used in this Manual

Abbreviation Description

| CAN | Controller Area Network |
| - | - |
| IDE | Integrated Development Environment |
| LED | Light Emmitting Diode |
| RMS | Root Mean Square value |
| TMCL | TRINAMIC Motion Control Language |
| TTL | Transistor Transistor Logic |
| UART | Universal Asynchronous Receiver Transmitter |
| USB | Universal Serial Bus |

Table 12: Abbreviations used in this Manual

<!-- image -->

## 8 Figures Index

|  | stealthChop (measured with current probe) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 4 |
| - | - | - |
| 2 | spreadCycle principle | 4 |
| 3 | stallGuard2 Load Measurement as a Function of Load . . . . . . . . . . . . | 5 |
| 4 | Energy Efficiency Example with coolStep | 5 |
| 5 | Typical motion profile with TRI- NAMIC's sixPoint motion controller . | 6 |

1

Motor coil sine wave current using

6

8

7

9

10

11

TMCM-1276 top view mechanical di-

sions and screw hole positions

mensions . .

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

TMCM-1276 connectors

TMCM-1276

housing

CAN bus strcuture

.

base

.

.

.

scenario

.

.

.

.

.

.

dimen-

.

mote control of TMCM-1276

.

.

.

8

.

.

.

8

TMCM-1276 LED colors and loacation

12

.

.

.

.

for

9

.

.

.

11

.

re-

.

.

13

<!-- image -->

.

Typical application

## 9 Tables Index

|  | Order codes . |  |  | . |  |
| - | - | - | - | - | - |
| 2 3 | cable loom . | 7 9 | 10 | Functional Characteristics | 15 |
| 4 | . . . . . . . Connector and mating connectors . TMCM-1276 Power and I/O connector . . . . . . . |  | 11 | . . . . . . Other Requirements and Characteris- tics . . . . . . . . . . . . . . . . . . . . . . | 15 |
| 5 6 | pin assignment . . . . . . Motor connector pinning . . . . . LED functionality | 10 11 | 12 13 | Abbreviations used in this Manual . . . . . . . . . . | 15 |
|  | . . description . . . . . Electrical Characteristics . . . | 12 |  | Hardware Revision . . | 20 |
| 8 | . . . . . | 14 | 14 | Document Revision . . . . . . . . . . . | 20 |

.

.

.

14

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

7

9

I/O ratings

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

## 10 Supplemental Directives

## 10.2 Copyright

## 10.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 10.3 Trademark Designations and Symbols

Redistribution of sources or derived formats (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete data sheet, user manual, and documentation of this product including associated application notes; and a reference to other available product-related documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 10.4 Target User

This Hardware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 10.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 10.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 10.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 11 Revision History

## 11.1 Hardware Revision

Version Date Author

## 11.2 Document Revision

Version Date Author Description Description

| 1.00 | 2018-JUN-25 | GE | First version. |
| - | - | - | - |
| 1.01 | 2019-AUG-01 | OK | Product picture updated. |
| 1.02 | 2020-APR-08 | SK | Housing information/dimensions corrected. |
| 1.03 | 2021-JAN-12 | OK | New product picture. |
| 1.04 | 2021-SEP-28 | OK | New block diagram. |

Table 13: Hardware Revision

| 1.00 | 2018-FEB-28 | TMC | First Prototypes. |
| - | - | - | - |
| 1.10 | 2018-APR-05 | TMC | Minor corrections. Resistor added to crystal oscillator and one test pad removed. |

Table 14: Document Revision

<!-- image -->