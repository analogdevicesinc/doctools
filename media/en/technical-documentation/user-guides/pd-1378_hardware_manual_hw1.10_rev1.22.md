<!-- lastmod 2025-09-05 -->
## PD57/60/86-1378 Hardware Manual

The PD57/60/86-1378 is an easy to use PANdrive™ smart stepper drive. The drive is controlled via a CAN bus interface and comes with two firmware options - TMCL™ and CANopen®. With its builtin high resolution encoder, the PD57/60/86-1378 is mainly designed for closed-loop operation, but also features StealthChop™ for absolute silent motor control, SpreadCycle™ for high speed stepper motor commutation as well as StallGuard2™ and CoolStep™. The fully integrated hardware motion controller supports trapezoidal ramps, SixPoint™ ramps and s-shaped ramps.

Hardware Version V1.10 | Document Revision V1.22 · 2021-DEC-07

## Features

- Supply Voltage +12 to +52V DC · CAN bus interface
- PANdrive™ smart motor
- TMCL™ or CANopen® protocol
- StealthChop™ silent PWM mode
- Integrated ramp motion controller with different ramp types
- SpreadCycle™ smart mixed decay
- CoolStep™ automatic current scaling
- StallGuard2™ load detection
- CNC
- Lab-Automation

<!-- image -->

## Applications

- Manufacturing

## Simplified Block Diagram

- Robotics
- Factory Automation

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

## Contents

| . . . . . . . . . | . . . . . . . . . | . . . . . . . . . |  |
| - | - | - | - |
| 1.1 General Features 1.2 TRINAMIC's Unique | 1.1 General Features 1.2 TRINAMIC's Unique | 1.1 General Features 1.2 TRINAMIC's Unique | 3 |
|  | Features . . . . | Features . . . . | 4 |
|  | 1.2.1 1.2.2 | stealthChop™ spreadCycle™ | 4 4 |
|  |  | stallGuard2 |  |
|  | 1.2.3 | . coolStep . . | 4 |
|  | 1.2.4 | . | 5 |
| 2 Order Codes | 2 Order Codes | 2 Order Codes | 6 |
| Mechanical and Electrical Interfacing 3.1 PD57/60/86-1378 Dimensions . . | Mechanical and Electrical Interfacing 3.1 PD57/60/86-1378 Dimensions . . | Mechanical and Electrical Interfacing 3.1 PD57/60/86-1378 Dimensions . . | 7 7 |
| 3 | PD57/60/86-1378 Dimensions | PD57/60/86-1378 Dimensions |  |
| 3.2 3.3 | and PD57/60/86-1378 Motor | and PD57/60/86-1378 Motor | 7 8 |
| 3.4 | Weight Parameters | Weight Parameters |  |
|  | . PD57/60/86-1378 Torque Curves . . . . | . PD57/60/86-1378 Torque Curves . . . . | 10 |
| 4 Connectors and LEDs 4.1 . . . . . . . . . . . . . . . . . . . | 4 Connectors and LEDs 4.1 . . . . . . . . . . . . . . . . . . . | 4 Connectors and LEDs 4.1 . . . . . . . . . . . . . . . . . . . | 13 |
|  |  |  | 13 |
|  | Power Supply Connector I/O Connector . . . . . . | Power Supply Connector I/O Connector . . . . . . |  |
| 4.2 4.3 |  |  | 14 |
| 4.4 | . . . . . . . . . . . . . . . . . . . CAN Connection . . . . . . . . . . . . . . . . . . . . . . . . Motor Connector . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . CAN Connection . . . . . . . . . . . . . . . . . . . . . . . . Motor Connector . . . . . . . . . . . . . . . . . . . . . . . | 14 |
| 4.5 |  |  | 15 |
|  | LEDs . . . . . . . . . . . . . . . . . . . . . . . . . . . . | LEDs . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 16 |
| 5 Functional Description 5.1 . . . . . . | 5 Functional Description 5.1 . . . . . . | 5 Functional Description 5.1 . . . . . . | 17 17 |
| 5.2 | Typical Application Wiring Inputs . . . . . . . . . . . . | Typical Application Wiring Inputs . . . . . . . . . . . . | 17 |
|  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| 6 Operational Ratings and Characteristics Absolute Maximum Ratings . . . . . . . . . . . . . . . . | 6 Operational Ratings and Characteristics Absolute Maximum Ratings . . . . . . . . . . . . . . . . | 6 Operational Ratings and Characteristics Absolute Maximum Ratings . . . . . . . . . . . . . . . . | 18 18 |
| 6.1 6.2 |  |  | 18 |
| 6.3 | . . . . Electrical Characteristics (Ambient Temperature 25° C) . . . . . . . | . . . . Electrical Characteristics (Ambient Temperature 25° C) . . . . . . . |  |
|  | I/O Ratings (Ambient Temperature 25° C) . . . . . . . . . Functional Characteristics . . . . . . . . . . . . . . . . . . . | I/O Ratings (Ambient Temperature 25° C) . . . . . . . . . Functional Characteristics . . . . . . . . . . . . . . . . . . . | 18 |
| 6.4 6.5 |  |  | 19 |
|  | Other Requirements . . . . . . . . . . . | Other Requirements . . . . . . . . . . . | 19 |
| 7 Abbreviations used in this Manual | 7 Abbreviations used in this Manual | 7 Abbreviations used in this Manual | 19 |
| 8 Figures Index | 8 Figures Index | 8 Figures Index | 20 |
| 9 Tables Index | 9 Tables Index | 9 Tables Index | 21 |
| 10 Supplemental Directives | 10 Supplemental Directives | 10 Supplemental Directives | 22 22 |
| 10.1 Producer Information . . . . . . . . 10.2 Copyright . . . . . . . . . . . . . . . . | 10.1 Producer Information . . . . . . . . 10.2 Copyright . . . . . . . . . . . . . . . . | 10.1 Producer Information . . . . . . . . 10.2 Copyright . . . . . . . . . . . . . . . . | 22 |
| . . 10.3 Trademark Designations and Symbols | . . 10.3 Trademark Designations and Symbols | . . 10.3 Trademark Designations and Symbols | 22 |
| . . . . . . . . Target User . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . Target User . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . Target User . . . . . . . . . . . . . . . . . . . . . . . . | 22 |
| 10.4 10.5 Disclaimer: Life | 10.4 10.5 Disclaimer: Life | 10.4 10.5 Disclaimer: Life |  |
| Support Systems . . . . . . | Support Systems . . . . . . | Support Systems . . . . . . | 22 |
| 10.6 Disclaimer: Intended Use . . | 10.6 Disclaimer: Intended Use . . | 10.6 Disclaimer: Intended Use . . | 22 |
| . . . . . 10.7 Collateral Documents & Tools . . . . . . . . . | . . . . . 10.7 Collateral Documents & Tools . . . . . . . . . | . . . . . 10.7 Collateral Documents & Tools . . . . . . . . . | 23 |
| 11 Revision History 11.1 Hardware Revision . . . . . . . . . . . . | 11 Revision History 11.1 Hardware Revision . . . . . . . . . . . . | 11 Revision History 11.1 Hardware Revision . . . . . . . . . . . . | 24 24 |
| 11.2 | Document | Revision . . | 24 |

3

<!-- image -->

1

Features

## 1 Features

## 1.1 General Features

The PANdrives™ PD57/60/86-1378 are full mechatronic solutions with state of the art feature set. They are highly integrated and offer convenient handling via CAN interface. Each PD57/60/86-1378 includes a stepper motor, driver electronics, and a fully featured hardware motion controller. It can be used in many decentralized applications and has been designed for 0.55...7 Nm maximum holding torque and 24V DC or 48V DC nominal supply voltage. With the built-in high resolution magnetic encoder and the advanced ramp geneator chip it is mainly designed for closed-loop operation. With StealthChop™ the PD57/60/86-1378 offers absolutely silent and smooth motor operation for lower and medium velocities. With SpreadCycle™, the PD57/60/86-1378 offers a high performance current controlled chopper mode for highest velocities with perfect zero crossing performance. With StallGuard2™, a sensorless load detection feature is provided for automatic end step detection and load monitoring. StallGuard2™ is also used for the automatic current scaling feature CoolStep™. The PD57/60/86-1378 is equipped with a CAN bus interface and three digital inputs.

## Main Characteristics

- up to 9A RMS phase current (depending on the motor).
- Supply Voltage +24V or +48V nominal (+10V...+52V DC).
- Highest micro step resolution, up to 256 micro steps per full step.
- Permanent onboard TMCL program and parameter storage.
- Available with enclosure and mounted to NEMA23 / 57mm or NEMA24 / 60mm flange size motor.
- Different kinds of ramps: trapezoidal ramps, six-point ramps and S-shaped ramps.
- Noiseless StealthChop™ chopper mode for slow to medium velocities.
- Closed loop operation possible.
- High performance SpreadCycle™ chopper mode.
- High-precision sensorless load measurement with StallGuard2™.

## I/Os

- Enable input to power-on/-off driver H-bridges.
- Home and reference switch inputs.
- One general purpose output.

## CAN Bus Interface

- CAN bit rate of 20...1000kBit/s
- Standard CAN Bus Interface for control and configuration
- TMCL™ based protocol with TMCL firmware option
- CANopen® protocol with DS402 device profile with CANopen firmware option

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

<!-- image -->

Figure 4: Energy Efficiency Example with coolStep

<!-- image -->

## 2 Order Codes

Order Code Description Size (LxWxH)

Table 1: Order codes modules (electronics + enclosure) and PANdrives™

| PD57-1-1378-TMCL | PANdrive, 0.55Nm, 3A RMS, +48V DC, CAN in- terface, TMCL firmware | 60mm x 60mm x 65mm |
| - | - | - |
| PD57-2-1378-TMCL | PANdrive, 1.01Nm, 3A RMS, +48V DC, CAN in- terface, TMCL firmware | 60mm x 60mm x 75mm |
| PD60-3-1378-TMCL | PANdrive, 2.1Nm, 3A RMS, +48V DC, CAN inter- face, TMCL firmware | 60mm x 60mm x 89mm |
| PD60-4-1378-TMCL | PANdrive, 3.1Nm, 3A RMS, +48V DC, CAN inter- face, TMCL firmware | 60mm x 60mm x 110mm |
| PD60-4H-1378-TMCL | PANdrive, 3Nm, 9A RMS, +48V DC, CAN inter- face, TMCL firmware | 60mm x 60mm x 110mm |
| PD86-3-1378-TMCL | PANdrive, 7Nm, 5.5A RMS, +48V DC, CAN inter- face, TMCL firmware | 86mm x 86mm x 120mm |
| PD57-1-1378-CANopen | PANdrive, 0.55Nm, 3A RMS, +48V DC, CAN in- terface, CANopen firmware | 60mm x 60mm x 65mm |
| PD57-2-1378-CANopen | PANdrive, 1.01Nm, 3A RMS, +48V DC, CAN in- terface, CANopen firmware | 60mm x 60mm x 75mm |
| PD60-3-1378-CANopen | PANdrive, 2.1Nm, 3A RMS, +48V DC, CAN inter- face, CANopen firmware | 60mm x 60mm x 89mm |
| PD60-4-1378-CANopen | PANdrive, 3.1Nm, 3A RMS, +48V DC, CAN inter- face, CANopen firmware | 60mm x 60mm x 110mm |
| PD60-4H-1378-CANopen | PANdrive, 3Nm, 9A RMS, +48V DC, CAN inter- face, CANopen firmware | 60mm x 60mm x 110mm |
| PD86-3-1378-CANopen | PANdrive, 7Nm, 5.5A RMS, +48V DC, CAN inter- face, CANopen firmware | 86mm x 86mm x 120mm |

Description

Table 2: Order codes cable loom

| PD-1378-CABLE | Cable loom for PDxx-1378: • 1x cable loom for power connector with 2-pin JST VH series connector • 1x cable loom for I/O connector with 8-pin JST EH series connector |
| - | - |

Order Code

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The PD57/60/86-1378 includes the TMCM-1378 stepper motor controller/driver module (electronics + encapsulating enclosure) and a NEMA23 / 57mm flange size, NEMA24 / 60mm flange size or NEMA34 / 86mm flange size bipolar stepper motor. Currently, there is a choice between two NEMA23 / 57mm flange size, three NEMA24 / 60mm flange size and one NEMA34 / 86mm flange size stepper motors with different lengths and different holding torques. The stepper motors are rated for coil currents between 2.8A RMS and 9A RMS - perfectly fitting to the TMCM-1378 electronics.

## 3.1 PD57/60/86-1378 Dimensions

The dimensions of the controller/driver unit are approx. 60mm x 60mm x 24.5mm (TMCM-1378 electronics + encapsulating enclosure). There are four mounting holes for M3 screws for mounting the PD57/60/861378. These mounting holes are located in the bottom / base plate and accessible after removing the top cover (see 5, right figure, mounting holes marked red). Two of them at opposite positions can be used for mounting the module to the backside of our NEMA23 stepper motors (screw/thread length depends on motor size). The other two can be used for mounting the module to the backside of our NEMA24 stepper motors (screw/thread length depends on motor size).

Figure 5: PD57/60/86-1378 all dimensions in mm

<!-- image -->

## 3.2 PD57/60/86-1378 Dimensions and Weight

When mounted to the stepper motor the overall size of the PANdrive is the housing height plus motor body size.

Order Code in mm Length Weight in g

Table 3: Length and weight

| PD57-1-1378 | 65 | ≈ 520 |
| - | - | - |
| PD57-2-1378 | 75 | ≈ 720 |
| PD60-3-1378 | 89 | ≈ 1270 |
| PD60-4-1378 | 110 | ≈ 1470 |
| PD60-4H-1378 | 110 | ≈ 1470 |
| PD86-3-1378 | 120 | ≈ 1470 |

<!-- image -->

## 3.3 PD57/60/86-1378 Motor Parameters

Specifications Unit PD57-1-1378

PD57-2-1378

PD60-3-1378

Table 4: NEMA23 / 57mm and NEMA24 / 60mm stepper motor technical data

| Step angle | ° | 1.8 | 1.8 | 1.8 | 1.8 |
| - | - | - | - | - | - |
| Step angle accuracy | % | +/-5 | +/-5 | +/-5 | +/-5 |
| Ambient temperature | °C | -20...+50 | -20...+50 | -20...+50 | -20...+50 |
| Max. motor temperature | °C | 80 | 80 | 80 | 80 |
| Shaft radial play (450g load) | mm | 0.02 | 0.02 | 0.02 | 0.02 |
| Shaft axial play (450g load) | mm | 0.08 | 0.08 | 0.08 | 0.08 |
| Max radial force (20mm from front flange) | N | 57 | 57 | 57 | 57 |
| Max axial force | N | 15 | 15 | 15 | 15 |
| Rated voltage | V | 2.0 | 2.3 | 3.36 | 4.17 |
| Rated phase current | A | 2.8 | 2.8 | 2.8 | 2.8 |
| Phase resistance at 20°C | Ω | 0.7 | 0.83 | 1.2 | 1.5 |
| Phase inductance (typ.) | mH | 1.4 | 2.2 | 4.6 | 6.8 |
| Holding torque | Nm | 0.55 | 1.01 | 2.1 | 3.1 |
| Insulation class |  | B | B | B | B |
| Rotor inertia | g cm 2 | 120 | 275 | 570 | 840 |
| Weight | kg | 0.45 | 0.65 | 1.2 | 1.4 |

Specifications Unit PD60-4H-1378

PD86-3-1378

| Step angle | ° | 1.8 | 1.8 |
| - | - | - | - |
| Step angle accuracy | +/-5 | +/-5 | +/-5 |
| Ambient temperature | °C | -20...+50 | -20...+50 |
| Max. motor temperature | °C | 80 | 80 |
| Shaft radial play (450g load) | mm | 0.02 | 0.02 |
| Shaft axial play (450g load) | mm | 0.08 | 0.08 |
| Max radial force (20mm from front flange) | N | 57 | 220 |
| Max axial force | N | 15 | 60 |
| Rated voltage | V | 2.1 | 2.56 |
| Rated phase current | A | 9 | 5.5 |
| Phase resistance at 20°C | Ω | 0.15 | 0.45 |
| Phase inductance (typ.) | mH | 0.6 | 4.5 |

PD60-4-1378

<!-- image -->

Specifications Unit PD60-4H-1378

PD86-3-1378

| Holding torque | Nm | 3.0 | 7.0 |
| - | - | - | - |
| Insulation class |  | B | B |
| Rotor inertia | g cm 2 | 840 | 2700 |
| Weight | kg | 1.4 | 2.87 |

Table 5: NEMA24 / 60mm and NEMA34 / 86mm stepper motor technical data

<!-- image -->

## 3.4 PD57/60/86-1378 Torque Curves

The following diagrams show the torque vs. speed curves for the PD57-1-1378, the PD57-2-1378, the PD60-3-1378 and the PD60-4-1378 with SpreadCycle™ chopper mode selected, 48V supply voltage and rated motor current.

<!-- image -->

Figure 6: PD57-1-1378 torque vs. velocity 48V / 2.8A, 256 µ steps

<!-- image -->

Figure 7: PD57-2-1378 torque vs. velocity 48V / 2.8A, 256 µ steps

<!-- image -->

<!-- image -->

Figure 8: PD60-3-1378 torque vs. velocity 48V / 2.8A, 256 µ steps

<!-- image -->

Figure 9: PD60-4-1378 torque vs. velocity 48V / 2.8A, 256 µ steps

<!-- image -->

Figure 10: PD60-4H-1378 torque vs. velocity 48V / 9A, 256 µ steps

<!-- image -->

Full step

<!-- image -->

Figure 11: PD86-3-1378 torque vs. velocity 48V / 5.5A, 256 µ steps

<!-- image -->

## 4 Connectors and LEDs

The PD57/60/86-1378 is equipped with three connectors - one eight-pin connector for communication (CAN) and additional I/O (home switch and stop switches as well as one general purpose output), onefour pin connector for connecting the motor and one two-pin connector for connecting to the power supply.

Figure 12: PD57/60/86-1378 connectors

<!-- image -->

Overview of connector and mating connector types:

Label Connector type Mating connector type

Table 6: Connector and mating connectors

| Power connector | JST B2P-VH (JST VH series, 2pins, 3.96mm pitch) | Connector housing: JST VHR-2N Contacts: JST SVH-41T-P1.1 Wire: 1.25mm 2 , AWG 16 |
| - | - | - |
| CAN and I/O connector | JST B8B-EH-A (JST EH series, 8pins, 2.5mm pitch) | Connector housing: JST EHR- 8 Contacts: JST SEH-001T-P0.6 Wire: 0.33mm 2 , AWG 22 |
| Motor connector | JST B4P-VH (JST VH series, 4pins, 3.96mm pitch) | Connector housing: JST VHR-4N Contacts: JST SVH-41T-P1.1 Wire: 1.25mm 2 , AWG 16 |

## 4.1 Power Supply Connector

Pin nu.

Pin name Description

| 1 | GND | Ground connection |
| - | - | - |
| 2 | +48V | Supply power connection |

Table 7: PD57/60/86-1378 Power supply connector pin assigment

<!-- image -->

## 4.2 I/O Connector

Pin no.

Pin name

## NOTICE

## NOTICE

| 1 | CAN_H | Differential CAN bus signal (non-inverting) |
| - | - | - |
| 2 | CAN_L | Differential CAN bus signal (inverting) |
| 3 | GND | Signal ground connection |
| 4 | GPO | General purpose output (open drain, max. 30V, max. 100mA drain current) |
| 5 | HOME (GPI0) | General purpose input 0 and HOME switch input (+5V TTL compatible 10k pull-up to +5V). |
| 6 | REFL | Stop switch input REFL / STOP_L. |
| 7 | REFR | Stop switch input REFR / STOP_R. |
| 8 | ENN (GPI1) | ENABLE NOTinput (active low) for driver stage, 0 = enabled, 1 = disabled (+5V TTL compatible, internal 10k pull-up to +5V) |

Description

Table 8: PD57/60/86-1378 I/O connector pin assignment

Always keep the power supply voltage below the upper limit of 52V! Otherwise the driver electronics will be seriously damaged. Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended.

Rule of thumb for size of electrolytic capacitor: C = 1000 µF A × I SUPPLY

Add external power supply capacitors! It is recommended to connect an electrolytic capacitor of significant size (e.g. 4700 µ F/63V) to the power supply lines next to the PD57/60/86-1378!

In addition to power stabilization (buffer) and filtering this added capacitor will also reduce any voltage spikes which might otherwise occur from a combination of high inductance power supply wires and the ceramic capacitors. In addition it will limit slew-rate of power supply voltage at the module. The low ESR of ceramiconly filter capacitors may cause stability problems with some switching power supplies.

## NOTICE

Tie ENN to GND in order to enable driver stage! Please note that pin 8 of the I/O connector is a driver stage enable input (active low) with an internal pull-up resistor. In order to enable motor driver stage and be able to move the motor using appropriate software commands it is necessary to tie this input to GND.

## 4.3 CAN Connection

For remote control and communication with a host system the PD57/60/86-1378 provides a CAN bus interface. For proper operation the following items should be taken into account when setting up a CAN network:

Bus Structure The network topology should follow a bus structure as closely as possible. That is, the connection between each node and the bus itself should be as short as possible. Basically, it should be short compared to the length of the bus.

<!-- image -->

Figure 13: CAN bus strcuture

<!-- image -->

Bus Termination Especially for longer busses and/or multiple nodes connected to the bus and/or high communication speeds, the bus should be properly terminated at both ends. The PD57/60/86-1378 does not integrate any termination resistor. Therefore, 120 Ohm termination resistors at both ends of the bus have to be added externally.

Number of Nodes The bus transceiver used on the PD57/60/86-1378 (TJA1051) supports at least 100 nodes under optimum conditions. Practically achievable number of nodes per CAN bus highly depend on bus length (longer bus → less nodes) and communication speed (higher speed → less nodes).

CANBusAdapters To quickly connect to the PD57/60/86-1378 a PC based intergated development environmentTMCL-IDEisavailable. Latest release can be downloaded for free from our web site: www.trinamic.com A number of common CAN interface adapters from different manufactures is supported from within this software. Please make sure to check our web site from time to time for the latest version of the software!

## 4.4 Motor Connector

Pin no.

Pin name

NOTICE

Description

Table 9: Motor connector pinning

| 1 | B1 | Motor phase B pin 1 |
| - | - | - |
| 2 | B2 | Motor phase B pin 2 |
| 3 | A1 | Motor phase A pin 1 |
| 4 | A2 | Motor phase A pin 2 |

Do not connect or disconnect motor during operation! Motor cable and motor inductivity might lead to voltage spikes when the motor is connected / disconnected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off or disconnect power supply before connecting or disconnecting the motor.

<!-- image -->

## 4.5 LEDs

State green LED

The PD57/60/86-1378 includes two LEDs: one green status LED and one red error LED. See figure 14 for LED location.

<!-- image -->

Motor + Power

Figure 14: PD57/60/86-1378 LED colors and location

Depending on the firmware option (TMCL or CANopen), these LEDs have different functionality. Main states for TMCL:

| Flashing | off | Firmware running (normal operation mode) |
| - | - | - |
| Permanent on | Permanent on | Bootloader mode, firmware update supported |

State red LED

Description TMCL Firmware

Table 10: LED functionality description

For CANopen firmware LED functionality has been implemented according to the CANopen® standard.

<!-- image -->

## 5 Functional Description

The PD57/60/86-1378 driver/controller's wiring is straightforward as shown in the following figure.

## 5.1 Typical Application Wiring

- Power supply must be connected to V+ and GND.
- ENN - connect ENN signal to GND in order to enable driver stage
- CAN - use appropriate CAN interface adapter

Figure 15: Typical application scenario for remote control of PD57/60/86-1378

<!-- image -->

## 5.2 Inputs

The four inputs of the PD57/60/86-1378 are +5V TTL compatible with internal pull-ups (10k) to +5V and not optically isolated.

<!-- image -->

## 6 Operational Ratings and Characteristics

## 6.1 Absolute Maximum Ratings

Parameter

| Supply voltage | +10 | +52 | V |
| - | - | - | - |
| Working temperature | -20 | +50 | ° C |
| Motor coil current / sine wave peak |  | 12.7 | A |
| Continuous motor current ( RMS ) |  | 9.0 | A |

## NOTICE

Min Max Unit

Stresses above those listed under "'Absolute Maximum Ratings"' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

## 6.2 Electrical Characteristics (Ambient Temperature 25° C)

Parameter Symbol

Table 12: Electrical Characteristics

| Supply voltage | VDD | 10 | 24 or 48 | 52 | V |
| - | - | - | - | - | - |
| Motor coil current / sine wave peak (chopper regu- lated, adjustable via TTL UART interface) | I COILpeak | 0 |  | 12.7 | A |
| Continuous motor current ( RMS ) | I COILRMS | 0 |  | 9.0 | A |
| Power supply current | I DD |  | ≪ I COIL | 1.4 ∗ I COIL | A |

## 6.3 I/O Ratings (Ambient Temperature 25° C)

Parameter Min Typ Symbol Min Max Typ Unit Max Unit

Table 13: I/O ratings

| Input voltage | V IN |  | 5 | 5.5 | V |
| - | - | - | - | - | - |
| Low level voltage | V L | 0 |  | 1.5 | V |
| High level voltage | V H | 3.5 |  | 5 | V |
| Voltage at open drain output GPO (switched off) | V OUT 0 | 0 |  | +30 | V |
| Output sink current of open drain output GPO (switched on) | I OUT 0 | 0 |  | 100 | mA |

<!-- image -->

## 6.4 Functional Characteristics

Parameter Description / Value

Table 14: Functional Characteristics

| Control | CAN bus interface and four digital inputs for referencing, incremental encoder, and NOT_ENABLE |
| - | - |
| Communication | CAN bus interface for control and configuration, 20...1000kBit/s |
| Driving Mode | SpreadCycle™, StealthChop™, and constant T off chopper, adaptive current con- trol via StallGuard2™ and coolstep |
| Stepping Resolution | Full, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256 step |

## 6.5 Other Requirements

Specifications Description or Value

Table 15: Other Requirements and Characteristics

| Cooling | Free air |
| - | - |
| Working environment | Avoid dust, water, oil mist and corrosive gases, no condensation, no frosting |
| Working temperature | -20° C to +50° C |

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

Table 16: Abbreviations used in this Manual

<!-- image -->

## 8 Figures Index

|  | stealthChop (measured with current probe) . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 4 |  | 2.8A, 256 µ steps . . . . . . . . . . . . . PD60-4H-1378 torque vs. velocity 48V . . . . . . . . . | 11 |
| - | - | - | - | - | - |
| 2 3 | spreadCycle principle . | 4 | 10 | / 9A, 256 µ steps . . . . | 12 |
|  | stallGuard2 Load Measurement as a Function of Load . . . . . . . . . . . . | 5 5 | 11 | PD86-3-1378 torque vs. velocity 48V / 5.5A, 256 µ steps . . . . . . . . . . . . . PD57/60/86-1378 connectors . . . . . | 12 |
| 4 | Energy Efficiency Example with coolStep PD57/60/86-1378 all dimensions inmm | 7 | 12 13 | CAN bus strcuture . . . . . . . . | 13 15 |
| 5 6 |  |  | 14 |  |  |
|  | PD57-1-1378 torque vs. velocity 48V / 2.8A, 256 µ steps . . . . . . . . . . . . . | 10 |  | . . . PD57/60/86-1378 LEDcolors andloca- tion . . . . . . . . . . . . . . . . . . . . re- | 16 |
| 7 | PD57-2-1378 torque vs. velocity 48V / 2.8A, 256 µ steps . . . . . . . . . . . . . PD60-3-1378 torque vs. velocity 48V / | 10 | 15 | Typical application scenario for mote control of PD57/60/86-1378 . . | 17 |
| 8 | 2.8A, 256 µ steps . . . . . . . . . . . . . | 11 |  |  |  |

PD60-4-1378 torque vs. velocity 48V /

<!-- image -->

1

Motor coil sine wave current using

9

## 9 Tables Index

|  | enclosure) and PANdrives™ . . . . . . . . . . . . . | 6 |  | assignment . . . . . . . . . . . . . . . . . . . . . . . | 14 |
| - | - | - | - | - | - |
| 2 | Order codes cable loom . . . . . | 6 | 9 | Motor connector pinning LED functionality . . . . . | 15 16 |
| 3 4 | Length and weight | 7 | 10 | description . . . . . . . . . |  |
|  | . . . . . . . NEMA23 / 57mm and NEMA24 / 60mm stepper motor technical data . | 8 | 12 13 | Electrical Characteristics . I/O ratings . . . . . . . . . . . | 18 18 19 |
| 5 | NEMA24 / 60mm and NEMA34 / 86mm stepper motor technical data . . | 9 | 14 15 | . . . Functional Characteristics . . . . . . . Other Requirements and Characteris- tics . . . . . . . . . . . . . . . . . . . |  |
| 6 | Connector and mating connectors | 13 | 16 17 | . . Abbreviations used in this Manual . . Hardware Revision . . . . . . . . . | 19 19 |
| 7 | . PD57/60/86-1378 Power supply con- . |  |  | . . . | 24 |
|  | nector pin assigment . . . . . . . . . | 13 | 18 | Document Revision . . . . . . . . . . | 24 |

pin

<!-- image -->

1

Order codes modules (electronics +

8

PD57/60/86-1378 I/O

connector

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

| 1.00 | 2019-FEB-28 | TMC | First prototypes. |
| - | - | - | - |
| 1.10 | 2019-APR-05 | TMC | Release version. |

## 11.2 Document Revision

Version Date Author Description Description

Table 17: Hardware Revision

| 1.00 | 2019-DEC-05 | OK | First release. |
| - | - | - | - |
| 1.10 | 2019-DEC-16 | GE | Updates and corrections. |
| 1.20 | 2020-JAN-29 | GE | Motor characteristics updated. |
| 1.21 | 2020-APR-24 | OK | New block diagram. |
| 1.22 | 2021-DEC-07 | OK | I/O pin assignments corrected. |

Table 18: Document Revision

<!-- image -->