<!-- lastmod 2025-09-05 -->
## PD42-1070 Hardware Manual

PD42-1070 is an easy to use PANdrive™ smart stepper motor. The module is controlled via a step and direction interface. One configuration pin selects the current control mode between StealthChop™ for absolute silent motor control and SpreadCycle™ for high speed. A TTL UART interface allows for more advanced configuration, for example of the StallGuard2™ and CoolStep™ features, and permanent parameter storage via TMCL™-IDE.

Hardware Version V1.00 | Document Revision V1.24 · 2022-JAN-07

<!-- image -->

## Applications

- Manufacturing
- Lab-Automation

## Simplified Block Diagram

- Robotics
- Factory Automation
- Supply Voltage +9 to +24V DC

## Features

- Step and direction interface
- StealthChop™ silent PWM mode
- MicroPlyer™ to 256 µ -steps
- SpreadCycle™ smart mixed decay
- CoolStep™ autom. current scaling
- StallGuard2™ load detection
- UART configuration interface
- CNC
- Laboratory Automation

<!-- image -->

©2022 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

<!-- image -->

## Contents

|  | 3 |
| - | - |
| 1.1 General Features . . . . . . . . . . . . . . |  |
| . . . . . . 1.2 TRINAMIC's Unique Features . . . . . . . . . . . . . 1.2.1 . . . | 4 |
| stealthChop™ . . . . . . . . . . . . . . spreadCycle™ | 4 |
| 1.2.2 . . . . . . . . . . . . . . . . . . . . . . . | 4 |
| 1.3 stallGuard2 . . . . . . . . . . . . . . . . . . | 5 5 |
| 1.4 coolStep . . . . . . . . . . . . . . . . . . . . . . . . . |  |
| Order Codes | 6 |
|  | 7 7 |
| Mechanical and Electrical Interfacing 3.1 PD42-1070 Dimensions and Weight . . . . . . . . . |  |
| 3.2 PD42-1070 Motor Parameters . . . . . . . . . . . . . . | 8 |
| 3.3 PD42-1070 Torque Curves . . . . . . . . . . . . . | 9 |
|  | 11 11 |
| Connectors and LEDs 4.1 Motor Connector . . . . . . . . . . . . . . . . . . . . . |  |
| 4.2 I/O Connector . . . . . . . . . . . . . . . . . . . | 12 |
| . . 4.3 TTL UART Connection . . . . . . . . . . . . . . . . . . . . . | 13 |
| 4.4 . . . . . . . . . . . . . . . . . . . | 13 |
| Status LEDs Functional Description | 14 |
| 5.1 . | 14 |
| Typical Application Wiring . |  |
| . . . . . . . . . . . . . 5.2 Optically Isolated Inputs with Common Anode Input | 14 |
| 5.3 Optically Isolated Inputs with Common Cathode Input Input Logic . . . . . . . . . . . . . . . . . . . . . . . . | 16 |
| 5.4 Thermal | 17 17 |
| 5.5 Behavior . . . . . . . . . . . . . . . . . . . . |  |
|  | 18 18 |
| Operational Ratings and Characteristics 6.1 Absolute Maximum Ratings 6.2 | 18 |
| . . . . . . . . . . . . . . Electrical Characteristics (Ambient Temperature 25° 6.3 I/O Ratings (Ambient Temperature 25° C) . . . . . . . . . . . . . . . . . . . . . | 18 |
| 6.4 Functional Characteristics . . . | 19 |
| 6.5 Other Requirements . . . . . . . . . . . . . . . | 19 |
| Abbreviations used in this Manual | 20 |
| Figures Index | 21 |
| Tables Index | 22 |
| Supplemental Directives 10.1 Producer Information | 23 23 |
| . . . . . . . . . . . . . . . . . Copyright . . . . | 23 |
| 10.2 . . . . . . . . 10.3 | 23 |
| . . . . . . . . . . . . . Trademark Designations and Symbols . . . . . . . . Target User . . . . . . . . . . . . . . . | 23 |
| 10.4 . . . . . . . . 10.5 Disclaimer: Life |  |
| Support Systems . . . . . . . . . . . 10.6 . . . . | 23 23 |
| Disclaimer: Intended Use . . . . . . . . . . . |  |
| 10.7 Collateral Documents & Tools . . . . . . . . . . . . . | 24 |
| Revision History 11.1 . . . . . . . . . . . . . . . . . . . | 25 25 |
| Hardware Revision 11.2 Document Revision | 25 |
| . . . . . . . . . . . . . . . . . . . |  |

<!-- image -->

1

Features

3

## 1 Features

The PD42-1070 includes a stepper motor and driver electronics. It can be used in many decentralized applications and has been designed for 0.20...0.47 Nm max. holding torque and 24V DC nominal supply voltage. With StealthChop™, the PD42-1070 offers absolutely silent and smooth motor operation for lower and medium velocities. With SpreadCycle™, the PD42-1070 offers a high performance current controlled chopper mode for highest velocities with perfect zero crossing performance. With StallGuard2™, a sensorless load detection feature is provided, which is required for using the automatic current scaling feature CoolStep™. The PD42-1070 can be used with a simple step and direction interface and can be configured using a TTL UART interface. stallGuard2 and coolStep must be configured via TTL UART interface and are disabled by default.

The PANdrive™ PD42-1070 is a full mechatronic solution with state of the art feature set. It is highly integrated and offers a convenient handling.

## 1.1 General Features

- Supply Voltage +9V to +24V DC

## Main Characteristics

- 1.0A RMS phase current (ca. 1.4A peak phase current)
- MicroPlyer™ microstep interpolator for obtaining increased smoothness of microstepping over a low frequency STEP/DIR interface
- Highest micro step resolution, up to 256 micro steps per full step
- With housing and motor mounted
- Simple step &amp; direction mode
- Permanent onboard parameter storage
- Noiseless StealthChop™ chopper mode for slow to medium velocities
- High-precision sensorless load measurement with StallGuard2™
- High performance SpreadCycle™ chopper mode
- Automatic current scaling algorithm CoolStep™ to save energy and keep your drive cool

## Optically Isolated Inputs

- Enable input to power-on/-off driver H-bridges
- Step &amp; direction interface with up to 45kHz input frequency
- Mode select input to switch between the two chopper modes

## TTL UART Interface

- Interface speed 9600-115200 bps (default 9600 bps)
- TTL-level UART interface for parameter configuration
- TMCL-based protocol for online configuration and permanent parameter settings
- Bootloader for firmware updates

<!-- image -->

## 1.2 TRINAMIC's Unique Features

stealthChop is an extremely quiet mode of operation for low and medium velocities. It is based on a voltage mode PWM. During standstill and at low velocities, the motor is absolutely noiseless. Thus, stealthChop operated stepper motor applications are very suitable for indoor or home use. The motor operates absolutely free of vibration at low velocities. With stealthChop, the motor current is applied by driving a certain effective voltage into the coil, using a voltage mode PWM. There are no more configurations required except for the regulation of the PWM voltage to yield the motor target current.

Figure 1: Motor coil sine wave current using stealthChop (measured with current probe)

<!-- image -->

## 1.2.2 spreadCycle™

The spreadCycle chopper is a high-precision, hysteresis-based, and simple to use chopper mode, which automatically determines the optimum length for the fast-decay phase. Several parameters are available to optimize the chopper to the application. spreadCycle offers optimal zero crossing performance compared to other current controlled chopper algorithms and thereby allows for highest smoothness. The true target current is powered into the motor coils.

<!-- image -->

Figure 2: spreadCycle principle

<!-- image -->

## 1.2.1 stealthChop™

## 1.3 stallGuard2

stallGuard2 is a high-precision sensorless load measurement using the back EMF of the motor coils. It can be used for stall detection as well as other uses at loads below those which stall the motor. The stallGuard2 measurement value changes linearly over a wide range of load, velocity, and current settings. At maximum motor load, the value reaches zero or is near zero. This is the most energy-efficient point of operation for the motor.

Figure 3: stallGuard2 Load Measurement as a Function of Load

<!-- image -->

## 1.4 coolStep

coolStep is a load-adaptive automatic current scaling based on the load measurement via stallGuard2. coolStep adapts the required current to the load. Energy consumption can be reduced by as much as 75%. coolStep allows substantial energy savings, especially for motors which see varying loads or operate at a high duty cycle. Because a stepper motor application needs to work with a torque reserve of 30% to 50%, even a constant-load application allows significant energy savings because coolStep automatically enables torque reserve when required. Reducing power consumption keeps the system cooler, increases motor life, and allows for cost reduction.

<!-- image -->

Figure 4: Energy Efficiency Example with coolStep

<!-- image -->

## 2 Order Codes

Order Code Description

Order Code Description Size (LxWxH)

Table 1: Order codes modules

| PD42-1-1070 | PANdrive, 0.27Nm, 1.0A RMS, +24V DC, TTL UART interface, S/D interface, Enable, Mode Select | 42mm x 42mm x 45,5mm |
| - | - | - |
| PD42-2-1070 | PANdrive, 0.35Nm, 1.0A RMS, +24V DC, TTL UART interface, S/D interface, Enable, Mode Select | 42mm x 42mm x 50mm |
| PD42-3-1070 | PANdrive, 0.49Nm, 1.0A RMS, +24V DC, TTL UART interface, S/D interface, Enable, Mode Select | 42mm x 42mm x 59mm |
| TMCM-1070 | Controller/Driver Module without motor, +24V DC, TTL UART interface, S/D interface, Enable, Mode Select | 42mm x 42mm x 12mm |

Table 2: Order codes cable loom

| TMCM-1070-CABLE | Cable loom for TMCM-1070. Contains: • 1x cable loom for motor connector with 4-pin JST PH female connector • 1x cable loom for I/O connector with 9-in JST PH female connector |
| - | - |
| PD-1070-CABLE | Cable loom for PD42-x-1070. Contains: • 1x cable loom for I/O connector with 9-in JST PH female connector |
| TMCM-KAMINO-CLIP | Self-Adhesive top hat rail mounting clip for TMCM-1070 base module (not avail- able with PANdrive versions PD42-x-1070) |
| TMCM-KAMINO-AP23 | Aluminum adapter plate kit for mounting of TMCM-1070 base module to NEMA23 size motors (not available with PANdrive versions PD42-x-1070) |
| TMCM-KAMINO-AP24 | Aluminum adapter plate kit for mounting of TMCM-1070 base module to NEMA24 size motors (not available with PANdrive versions PD42-x-1070) |

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The PD42-1070 includes the TMCM-1070 stepper motor driver module and a NEMA17 bipolar stepper motor. Depending on the motor size the lengt varies.

## 3.1 PD42-1070 Dimensions and Weight

Figure 5: PD42-1070 mechanical dimensions with motor

<!-- image -->

L

in mm Weight in g

Table 3: PD42-x-1070 length and weight

| PD42-1-1070 | 45,5 ± 1 | ≈ 260 |
| - | - | - |
| PD42-2-1070 | 50 ± 1 | ≈ 320 |
| PD42-3-1070 | 59 ± 1 | ≈ 395 |

Order Code

<!-- image -->

## 3.2 PD42-1070 Motor Parameters

Specifications Parameter Unit PD-1-1070

Table 4: PD42-1070 Motor Parameters

| Step angle |  | ◦ | 1.8 | 1.8 | 1.8 |
| - | - | - | - | - | - |
| Step angle accuracy |  | % | ± 5 | ± 5 | ± 5 |
| Ambient temperature | T amb | ◦ C | -20...+50 | -20...+50 | -20...+50 |
| Max. motor temperature | T motor max | ◦ C | 80 | 80 | 80 |
| Shaft radial play (450g load) |  | mm | 0,02 | 0,02 | 0,02 |
| Shaft axial play (450g load) |  | mm | 0,08 | 0,08 | 0,08 |
| Max radial force (20mm from front flange) |  | N | 28 | 28 | 28 |
| Max axial force |  | N | 10 | 10 | 10 |
| Rated voltage | V rated | V | 5.3 | 4.5 | 5.0 |
| Rated phase current | I RMS rated | A | 1.0 | 1.0 | 1.0 |
| Phase resistance at 20 ◦ C | R coil | Ω | 5.3 | 4.5 | 5.0 |
| Phase inductance (typ.) | L coil | mH | 6.6 | 7.5 | 8.0 |
| Holding torque |  | Nm | 0.27 | 0.35 | 0.49 |
| Insulation class |  |  | B | B | B |
| Rotor inertia |  | g cm2 | 35 | 54 | 68 |
| Weight | M | kg | 0.22 | 0.28 | 0.35 |

PD-2-1070

PD-3-1070

<!-- image -->

## 3.3 PD42-1070 Torque Curves

1. V DD = +24V, I COILRMS = 1A, 1/16 microstep with interpolation to 1/256 microstep

The following diagrams show the torque vs. speed curves for the PD42-1-1070, the PD42-2-1070, and the PD42-3-1070 at three different typical conditions. All measurements have been done in spreadCycle chopper mode. The measurement conditions are:

2. V DD = +24V, I COILRMS = 1A, half stepping
3. V DD = +12V, I COILRMS = 1A, half stepping

<!-- image -->

Figure 6: PD42-1-1070 torque vs. speed

<!-- image -->

<!-- image -->

Figure 7: PD42-2-1070 torque vs. speed

<!-- image -->

Figure 8: PD42-3-1070 torque vs. speed

<!-- image -->

## 4 Connectors and LEDs

## Motor Connector

Figure 9: PD42-1070 connectors (pin 1 highlighted in red)

<!-- image -->

## 4.1 Motor Connector

Pin no.

Pin name

## NOTICE

Description

Table 5: Motor connector pinning

| 1 | A1 | Motor phase A pin 1 |
| - | - | - |
| 2 | A2 | Motor phase A pin 2 |
| 3 | B1 | Motor phase B pin 1 |
| 4 | B2 | Motor phase B pin 2 |

## Do not connect or disconnect motor during operation!

Motor cable and motor inductivity might lead to voltage spikes when the motor is (dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off or disconnect power supply before (dis)connecting the motor.

<!-- image -->

## 4.2 I/O Connector

Pin no.

Pin name

## NOTICE

## NOTICE

## NOTICE

Description

Table 6: I/O connector pinning

| 1 | GND | Supply ground connection, also used for USBserial converter ground connection |
| - | - | - |
| 2 | V+ | Supply voltage ( VDD ) +9V to +28V DC |
| 3 | DIR | Optically isolated direction input of S/D interface |
| 4 | STEP | Optically isolated step input of S/D interface |
| 5 | EN | Optically isolated enable input of motor driver H-bridges |
| 6 | CHOP | Optically isolated chopper mode selection input |
| 7 | COMM | Opto-coupler common anode or cathode, connect to ground or VCCIO (3.3V to 24V) |
| 8 | RXD | TTL-level UART receive line, use with USB serial converter TXD line to connect to PC |
| 9 | TXD | TTL-level UART transmit line, use with USB serial converter RXD line to connect to PC |

## Supply Voltage Buffering / Add External Power Supply Capacitors

Rule of thumb for size of electrolytic capacitor: C = 1000 µF A ∗ I SUPPLY

A sufficiently buffered power supply or an external electrolyte capacitor connected between V+ and GND is recommended for stable operation. It is recommended to connect an electrolytic capacitor of significant size to the power supply lines next to the PD42-1070.

The PD42-1070 comes with approximately 40 µ F of onboard ceramic capacitors.

The module will short any reversed supply voltage and board electronics will get damaged.

## There is no reverse polarity protection on the supply input!

## Power Up Sequence

The PD42-1070 must be powered up with disabled driver stage only. Depending on your configuration the EN input should be logically OFF (EN input either open or at the same voltage level as the COMM input).

<!-- image -->

## 4.3 TTL UART Connection

Communication with the host PC, for example when using TRINAMIC's TMCL-IDE, is done via the Virtual COM port installed by the converter driver. More information on the TMCL-IDE and the latest release can be found here: www.trinamic.com

To connect via the TTL UART interface to a host PC, we suggest using a USB serial converter from TTL-UART (5V) to USB interface.

The converter cable must be connected to pins 1, 8, and 9 (GND, RXD, TXD) of the I/O connector.

## Note

## Info

## NOTICE

## 4.4 Status LEDs

## Default Baud Rates

The default baud rate is 9600 bps. In bootloader mode, the baud rate is 115200 bps.

## USB to UART converter

For example, the TTL-232R-5V from FTDI is working with the module and has been tested. More information on this converter is available on the FTDI website: www.ftdichip.com

## 5V TTL UART Level

The TTL UART interface works with 5V level. Take special care when selecting a converter cable for USB connection.

The PD42-1070 has one green status LED. See figure 9 for its location.

State Description

| Blinking | Heartbeat, MCU active, normal operation |
| - | - |
| Permanent on | Bootloader mode |
| Off | Power Off |

Table 7: LED state description

<!-- image -->

## 5 Functional Description

Wire the PD42-1070 as shown in the following figures.

## 5.1 Typical Application Wiring

- Connect the the power supply to V+ and GND.
- At power up time, the EN input must be logically off (= driver stage disabled)!
- Connect the Step and Direction signals to your motion controller.
- Optional: Connect UART to a TTL UART interface with 5V logic levels. To configure your PD42-1070 connect start the TMCL-IDE and use the parameterization tools. For detailed instructions refer to the PD42-1070-firmware-manual.

Note The TTL UART interface is not optically isolated. It requires 5V level signals. Nevertheless, it provides basic ESD and rail-to-rail signal line protection for the PD42-1070.

Figure 10: Typical application scenario with 5V inputs

<!-- image -->

## 5.2 Optically Isolated Inputs with Common Anode Input

The control inputs of the PD42-1070 are optically isolated (not the TTL UART interface). All optocouplers share one common anode (COMM) input as shown in the figure above.

<!-- image -->

Figure 11: Inputs with common anode input with 3.3V to 5V

<!-- image -->

The typical voltage at COMM input is 5V. Nevertheless, 3.3V or voltages higher than 5V can also be used as long as the current is through the optocouplers' emitter is between 5mA to 20mA. For 3.3V operation the controller must be carefully selected with respect to its I/O ports, its actual output voltage, and the series resistor of the I/O ports. The user must make sure that the current through the optocouplers' emitter is between 5mA to 20mA.

Note

## Step pulse width

With a larger step pulse width, for example 50% duty cycle coming from a frequency generator, the maximum input frequency will be lower at ca. 9kHz. With the COMM input connected to +5V, longer step pulses are necessary.

With the COMM input connected to ground, the width of the step pulses should be between 2 µ s and 4 µ s, for maximum step frequency.

<!-- image -->

Figure 12: Inputs with common anode input with &gt;5V to 24V

<!-- image -->

The series resistors in the PD42-1070 are 270mOhms. For operation with voltages higher than 5V an additional external resistor R external is required per input to limit the current. See Table 8 as reference for additional external resistor values.

|  | R external Ω |
| - | - |
| 3.3 | - |
| 5 | - |
| 9 | 300 |
| 12 | 500 |
| 15 | 700 |
| 24 | 1K5 |

(

)

Table 8: Additional resistor reference values

R external Selection

COMMVoltage (V)

Note Take care when selecting an additional external resistor. The resistor type must have a fitting power rating. This depends on the voltage used at COMM input.

## 5.3 Optically Isolated Inputs with Common Cathode Input

The optocouplers inside PD42-1070 are bidirectional types (AC/DC). Thus, COMM can also be used as common cathode connection.

<!-- image -->

Value of

## 5.4 Input Logic

COMM=3.3...5V

The logic of the optically isolated inputs depends on the usage of common anode input or common cathode input. The following table shows the logic of the CHOP input and the logic of the EN input.

|  | (Common anode) | (Common cathode) |
| - | - | - |
| CHOP=GND | SpreadCycle | StealthChop |
| CHOP=3.3...5V | StealthChop | SpreadCycle |
| EN=GND | Motor enable | Motor disable |
| EN=3.3...5V | Motor disable | Motor enable |

## 5.5 Thermal Behavior

Typically, at this nominal current setting the stepper motor and the driver electronics will get hot. Continuous operation at maximum current is not guaranteed without cooling the motor since the stepper driver will switch off due to its internal over-temperature protection until temperature falls below the threshold.

COMM=GND

The default configuration parameters of the PD42-1070 are set to the specified maximum current of 1A rms / 1.4A peak, which is the maximum motor phase current specified for the stepper motor options given in Table 4.

Note

## Operation with Maximum Current Setting

For proper and continuous operation at maximum current, the motor flange must be mounted to the applications mechanical interface with good contact.

For table-top testing and application bring-up the current should be reduced or the coolStep feature should be configured to keep heating on a reasonable level. Especially, when there is no other cooling option for the motor.

<!-- image -->

## 6 Operational Ratings and Characteristics

## 6.1 Absolute Maximum Ratings

Parameter Min Max Unit

| Supply voltage | +9 | +28 | V |
| - | - | - | - |
| Working temperature | -30 | +40 | ° C |
| Motor coil current / sine wave peak |  | 1.4 | A |
| Continuous motor current ( RMS ) |  | 1.0 | A |

## Avoid exceeding the absolute maximum rating under all circumstances.

Keep the power supply voltage below the upper limit of +28V! Otherwise the board electronics will seriously be damaged! Especially, when the selected operating voltage is near the upper limit a regulated power supply is highly recommended.

Stresses above those listed under "'Absolute Maximum Ratings"' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

## 6.2 Electrical Characteristics (Ambient Temperature 25° C)

Parameter Symbol Min Symbol

Table 10: Electrical Characteristics

| Supply voltage | VDD | 9 | 24 | 26 | V |
| - | - | - | - | - | - |
| Motor coil current / sine wave peak (chopper regu- lated, adjustable via TTL UART interface) | I COILpeak | 0 |  | 1.4 | A |
| Continuous motor current ( RMS ) | I COILRMS | 0 |  | 1.0 | A |
| Power supply current | I DD |  | ≪ I COIL | 1.4 ∗ I COIL | A |

## 6.3 I/O Ratings (Ambient Temperature 25° C)

Parameter Max Unit Typ Max Unit Typ Min

| COMMinput voltage | V COMM | 3.3 | 5 | + VDD | V |
| - | - | - | - | - | - |
| Input frequency of optically isolated I/Os | f in |  |  | 45 | kHz |
| TTL UART input voltage | V TTL _ IN |  | 5 | 5.5 | V |
| TTL UART low level voltage | V TLL L | 0 |  | 1.75 | V |
| TTL UART high level voltage | V TTL H | 3.25 |  | 5 | V |

<!-- image -->

## NOTICE

TTL UART output voltage

| V TTL _ OUT |
| - |

5

Table 11: Operational ratings of optically isolated inputs and TTL UART interface

## 6.4 Functional Characteristics

Parameter Description / Value

Table 12: Functional Characteristics

| Control | 4-wire interface with Step, Direction, Enable, and Chopper Mode Switch |
| - | - |
| Step Pulse Width | The step pulse width should be between 2 µ s and 4 µ s for maximum frequency. With a larger step pulse width, for example 50% duty cycle coming from a fre- quency generator, the maximum input frequency will be lower at ca. 9kHz. |
| Communication | 2-wireTTL UARTinterface for configuration, 9600-115200bps(default57600bps) |
| Driving Mode | spreadCycle andstealthChop choppermodes(selectable with CHOPinput), adap- tive automatic current reduction using stallGuard2 and coolStep |
| Stepping Resolution | Full, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64, 1/128, 1/256 step, default is 1/16 with internal interpolation to 1/256 |

## 6.5 Other Requirements

Specifications Description or Value

Table 13: Other Requirements and Characteristics

| Cooling | Free air |
| - | - |
| Working environment | Avoid dust, water, oil mist and corrosive gases, no condensation, no frosting |
| Working temperature | -30° C to +40° C |

V

<!-- image -->

## 7 Abbreviations used in this Manual

Abbreviation Description

| COMM | Common Anode or common cathode |
| - | - |
| IDE | Integrated Development Environment |
| LED | Light Emmitting Diode |
| RMS | Root Mean Square value |
| TMCL | TRINAMIC Motion Control Language |
| TTL | Transistor Transistor Logic |
| UART | Universal Asynchronous Receiver Transmitter |
| USB | Universal Serial Bus |

Table 14: Abbreviations used in this Manual

<!-- image -->

## 8 Figures Index

|  | stealthChop (measured with current probe) . . . . . . . . . . . . . . . . . . . . . . . . . . . |  | 8 | PD42-3-1070 torque vs. speed high- |  |
| - | - | - | - | - | - |
|  | . |  |  | . PD42-1070 connectors (pin 1 | 10 |
|  |  | 4 | 9 | . red) . . . . . . . . . . . | 11 |
| 2 | spreadCycle principle . | 4 | 10 | lighted in |  |
| 3 | stallGuard2 Load Measurement as a Function of Load . . . . . . . . . . . . | 5 |  | . Typical application scenario with inputs . . . . . . . . . . . . . . . . . | 14 |
|  | Energy |  | 11 | Inputs input |  |
| 4 5 | Efficiency Example with coolStep PD42-1070 mechanical dimensions | 5 |  | with common anode 3.3V to 5V . . . . . . . . . . . . | 15 |
|  | motor . . . . . . . . . . . . . . . . |  |  | with input |  |
| 6 |  |  | 12 | Inputs with |  |
|  | with | 7 |  | common anode . . . . . . . |  |
|  | PD42-1-1070 torque vs. speed . . . . | 9 |  | with >5V to 24V . . . . | 16 |

PD42-2-1070 torque vs. speed

.

.

.

.

10

<!-- image -->

1

Motor coil sine wave current using

7

## 9 Tables Index

| 1 2 | Order codes modules . . . . . . . . | 6 6 | 11 | Operational ratings of optically iso- lated inputs and TTL UART interface . . . | 19 |
| - | - | - | - | - | - |
| 3 | . Order codes cable loom | 7 |  | . . . . |  |
| 4 | . . . . . . PD42-x-1070 length and weight . . . PD42-1070 Motor Parameters . . . |  | 12 | Functional Characteristics . | 19 |
| 5 | Motor connector pinning . . . . . . | 8 11 | 13 | Other Requirements and Characteris- tics . . . . . . . . . . . . . . . . . . . . . . | 19 |
| 6 7 | I/O connector pinning . . . . . . . . . | 12 |  | . | 20 |
|  | LED state description | 13 | 14 | Abbreviations used in this Manual Hardware Revision . . . . . . . . . | 25 |
| 8 | . . . . . . . . Additional resistor reference values . . . . . . | 16 | 15 | . . |  |
| 10 | Electrical Characteristics . | 18 | 16 | Document Revision . . . . . . . . . . . |  |

25

<!-- image -->

## 10 Supplemental Directives

## 10.2 Copyright

## 10.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2022 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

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

| 1.00 | 26.06.2016 | BS | Initial release. |
| - | - | - | - |
| 1.10 | 03.07.2018 | GE | Order code for PANdrive cable corrected: PD42-1070-CABLE -> PD- 1070-CABLE. |
| 1.20 | 24.01.2019 | GE | Motor parameter table 4 corrected + updated. |
| 1.21 | 2021-JUN-03 | OK | Notice about EN input corrected. |
| 1.22 | 2021-SEP-03 | OK | Notice about step pulse length extended. |
| 1.23 | 2021-SEP-24 | OK | New block diagram. |
| 1.24 | 2022-JAN-07 | OK | New section 5.4. |

Table 15: Hardware Revision

| 1.00 | 26.06.2016 | BS | Initial release. |
| - | - | - | - |

Table 16: Document Revision

<!-- image -->