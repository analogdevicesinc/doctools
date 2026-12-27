<!-- lastmod 2023-09-20 -->
## TMC5272-EVAL Evaluation Board

Document Revision V1.00 · 2023-MAY-23

TheTMC5272-EVALallowsevaluationoftheTMC5272incombinationwiththeTRINAMICevaluation board system, or as stand-alone-board. It uses the standard schematic and offers several options in order to test different modes of operation. The TMC5272 is a Step/Dir Driver for Two-Phase Bipolar Stepper Motors up to 0.8 A (RMS) (1.12 A (PEAK)).

WARNING

DO NOT CONNECT / DISCONNECT MOTOR WHILE POWER IS CONNECTED.

<!-- image -->

## Applications

- Personal portable devices
- Wearables
- CCTV, Security
- Optical systems, lens control
- Liquid handling
- 2x 2-phase stepper motor up to 0.8 A (RMS) coil current (1.12 A (PEAK))

## Features

- Supply Voltage 2.1...20 V DC
- Encoder Interface with alt. functions
- SPI and Single Wire UART
- 1...256 microsteps
- StallGuard4 sensorless motor load detection
- StealthChop2 silent PWM mode
- TriCoder Sensorless Standstill Steploss Detection and Full Step Encoder
- Small printing devices · Lab and office automation
- Space constrained applications
- Insulin pumps

## Simplified Block Diagram

<!-- image -->

<!-- image -->

©2023 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

## Contents

| Order Codes | Order Codes | Order Codes | 2 |
| - | - | - | - |
| 2 Getting Started 2.1 First | 2 Getting Started 2.1 First | 2 Getting Started 2.1 First | 3 4 |
| Start-Up . . . | Start-Up . . . | . . . . . . . . . . . . |  |
| Hardware Information 3.1 | Hardware Information 3.1 | Hardware Information 3.1 | 5 |
| Power connector . . 3.1.1 | Power connector . . 3.1.1 | . . . . . . . . . . | 5 |
|  |  | Single supply . . . . . . . . . | 5 |
| 3.2 | 3.1.2 | Dual supply | 6 |
|  | . . . . . . . . . . . . . . . . . . Voltage selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . Voltage selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 6 |
| 3.3 | Onboard Connectors . . 3.3.1 | Onboard Connectors . . 3.3.1 | 6 |
|  |  | Landungsbruecke Connector Current scaling IREF-Pins . . | 7 |
|  | 3.3.2 |  | 8 |
| 4 Evaluation Features in the TMCL-IDE 4.1 . . . . . . . . . | 4 Evaluation Features in the TMCL-IDE 4.1 . . . . . . . . . | 4 Evaluation Features in the TMCL-IDE 4.1 . . . . . . . . . | 9 9 |
|  | Current Settings . . . . . | . . |  |
| 4.2 | Velocity Mode . | . . . . . . . . . . | 11 12 |
| 4.3 4.4 | Position Mode . . StallGuard4 | . . . . . . . . . . |  |
|  | . . Tuning . . . | . . . . . . . . . . | 13 14 |
| 4.5 4.6 | CoolStep Tuning . ADC Tool . . . . . . | . . . . . . . . . . |  |
| 4.7 |  | . . . . . . . . . . . | 16 17 |
|  | Sinus Tool . Synchroned | . . . . . . . . . . . | 18 |
| 4.8 4.9 | . . . . Drive . . . . | . . . . . . . . . . . |  |
|  | TriCoder Tool | . . . . . . . . . . . | 19 |
| 5 Revision History | 5 Revision History | 5 Revision History | 20 |

5.1

Document Revision . . .

## 1 Order Codes

Order Code

| TMC5272-EVAL-KIT | The kit includes: - TMC5272 evaluation board - Landungsbruecke (interface board to a PC) - Eselsbruecke (bridge connector board) | 140mm x 85mm |
| - | - | - |

.

.

Description

Table 1: TMC5272-EVAL Order Codes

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

Size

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

20

<!-- image -->

## 2 Getting Started

- TMC5272-EVAL

## You need

- Landungsbruecke with latest firmware
- Stepper motor (e.g. QMot line) · USB interface
- Eselsbruecke bridge board
- Power Supply (2x if VCC &lt; 8 V wished. See 3.1)
- Cables for interface, motors and power
- Latest TMCL-IDE V3.5 (or higher)
- Do not mix up connections or short-circuit pins.

## Precautions

- Avoid bundling I/O wires with motor wires.
- Do not connect or disconnect the motor while powered! · START WITH POWER SUPPLY OFF!
- Do not exceed the maximum rated supply voltage!

Figure 1: Getting started

<!-- image -->

<!-- image -->

## 2.1 First Start-Up

2. Open the TMCL-IDE and connect the Landungsbruecke via USB to the computer. For Windows 8 and higher no driver is needed, on Windows 7 machines the TMCL-IDE is installing the driver automatically.
1. Make sure that the latest version of the TMCL-IDE 3.X is installed. The TMCL-IDE can be downloaded from www.trinamic.com/support/software/tmcl-ide/.
3. Verify that the Landungsbruecke is using the latest firmware version. The firmware version is shown in the connected device tree. The newest firmware can be downloaded from www.trinamic.com/support/eval-kits/details/landungsbruecke/.
4. The TMCL-IDE 3.X needs room to show all important information and to provide a good overview. Therefore, arrange the main window related to your needs. We recommend using full screen. For evaluation boards it is essential to have access to the registers. Therefore open up the Register Browser (left side). For a better view click top right on the normal icon to get a maximized register browser window.
5. The TMCL-IDE includes a dialogue for diagnostic tasks. Further, the dialogue provides an overview of the connected motion controller and driver chips. A window pops up immediately after connecting the evaluation kit the first time. The window shows the actual status of the connections. The second tab of the dialogue offers the possibility to choose basic settings or to reset the module to factory defaults.

Figure 2: Firmware Version

<!-- image -->

<!-- image -->

<!-- image -->

Figure 3: Landungsbruecke Dialogue

<!-- image -->

ctor

NC

NC

NC

NC

NC

MM

NC

NC

NC

NC

NC

NC

ND

IO

R201

0R

0603

Not mounted

1

43

41

39

37

35

33

31

29

27

25

23

21

19

17

15

13

11

9

7

5

3

44

42

40

38

36

34

32

30

28

26

24

22

20

18

16

14

12

10

8

6

4

NC

NC

NC

NC

NC

NC

NC

NC

NC

NC

NC

NC

1

2

46-3492-44-3-00-10-PPTR

HLE-122-02-F-DV

GND

## +3.3V\_USB 3.1.1 Single supply

+VCC\_IO

- 0603 0R · +VM (J202) = 8...20 V

IC201

IN

5

- +VL (J203) = do not use

OUTPUT

SHDN

IC202

FB

3

4

POK

6

MAX8881EUT33

SOT23-6

GND

2

GND

## 3 Hardware Information

The files can be downloaded from the evaluation boards' website directly at our homepage: TRINAMIC Eval Kit homepage.

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. Typically, the ECAD files are in KiCAD format. Some (older) evaluation boards may only be available in Eagle, Altium, or PADS format. Please check schematics for Jumper settings and input/output connector description.

Note If files are missing on the website or something is wrong please send us a note.

## 3.1 Power connector

Connector J202 (right in figure 5) is the main connector to power the TMC5272-EVAL-KIT. If the TMC5272 should be evaluated at voltages below 8 V a second supply needs to be attached via J203 (left in figure 5). Please refer to chapter 3.1.2 in this case.

The TMC5272-EVAL has the option to use two power inputs. You need to use both if you want to use the TMC5272 at low voltages. This is necessary as the Landungsbruecke needs a minimum voltage of 8 V via the Eselsbruecke connector to operate correctly. B C D

Supply Connectors

Motor Connectors Figure 4: Schematic drawing for power connectors

<!-- image -->

J204

<!-- image -->

Q302

Q302

GND

C209

J207

R307

Q303 R305 R306 R308 C213 Q303 R305 R306 R308 Figure 5: Power connector placement and labeling. J203 (left) and J202 (right)

J205

R307

C220

D208

D208

C210

1nF/100V

0603

IC301

IC301

GND

C304

C304

C308

C308

PTH203

R208

C219

D207

D207

C212

C212

C211

C211

C211

1nF/100V

0603

C210

1

2

3

4

R202 PT113-T182-04 PT113-T182-04 C209 C309 C310 J205 C305 C306 C209 C309 C310 C305 C306 A single supply is archieved by using the connectors in the following voltage range:

R304

1nF/100V

R304

0603

C302

C302

R303

R302

R302

R303

C303

C303

C307

C307

PTH202

IC202

C210

GND

GND

C216

R208

C216

R205

D205

D205

R205

C215

C208

C208

C207

C207

C205

C205

C206

PTH204

C206

3.2 mm

PTH320\_635

R207

R204

C214

C215

R207

R204

D204

D204

C214

J207

OC2

OC1

OD2

OD1

C212

1nF/100V

0603

Not mounted

J205

GND

J204

Fiducials

FID201

1 mm

FID100

J204

R206

J206

R203

R206

R203

D203

D203

C217

C301

C218

D206

GND

D206

Feedback Inputs

f(max) = 16MHz/2 = 8 MHz

f(cutoff) = 10.6 MHz

J206

1

2

3

4

5

HEADER-1X5

HEADER-1X5\_V

J207

1

2

3

4

5

HEADER-1X5

HEADER-1X5\_V

J201

NC

+5V\_VM

DIAG0

IREF\_R3

SPI\_MOSI

SPI\_CS\_DRV

DIAG1/UART\_RX

USEL

SPI\_CS\_EEPROM

C202

4.7uF/6.3V

0603

+VCC\_IO

J201

J201

GND

Q301

Q301

R301

R301

Mounting Holes

PTH201

GND

C202

IC201

C202

ICT Test Points GND

R202

R202

GND

GND

C301

GND

C213

C217

GND

+5V\_VM

E

+VCC\_IO

R203

4k7/1%

0603

R206

1k/1%

0603

2022-11-18

C213

C214

1uF/16V

0603

GND

+5V\_VM

C217

1uF/16V

0603

GND

GND

<!-- image -->

15pF/50V

0603

+VCC\_IO

R209

4k7/1%

0603

R212

1k/1%

0603

C218

15pF/50V

0603

GN

Test Point

+VM

PT

1.

PTH

GN

## 3.1.2 Dual supply

- +VM (J202) = 2.1...20 V

By using two supplies, the full voltage range of TMC5272 can be used.

- +VL (J203) = 8...28 V

## 3.2 Voltage selection

In case the TMC5272 VIO should be used with +5 V instead of +3.3 V there is a solder selection near the EEPROM. This selection should be changed, if a external electronic with 5 V levels is connected. Using the TMC5272-EVAL with Landungsbruecke, the VCCIO must be set to +3.3 V (default).

NOTICE

Don't bridge both selections at the same time. This might disturb the onboard voltage regulator. Leave at +3.3 V (default) in combination with Landungsbruecke.

Figure 6: +VCC IO selection near the EEPROM

<!-- image -->

## 3.3 Onboard Connectors

The connector pinning and signal names can be derived from the board design and schematic files available here: TRINAMIC TMC5272-EVAL homepage

The TMC5272-EVAL has 7 onboard connectors. The following table contains information on the connector type and mating connectors.

#

Connects to...

Connector Type Description

| 1 | 2x Power Supply | METZ CONNECT 31330102 | Connects a battery or powersupply to the eval- uation board. Mating cable for example METZ CONNECT 31349102 |
| - | - | - | - |
| 2 | 2x Motor | METZ CONNECT 31182104 | Connects the motor to the TMC5272 output. Mating connector METZ CONNECT 31169104 |
| 3 | 2x ENCODER | Standard 5x 2.54mm header | Use to connect ABN encoder to board. |
| 4 | Landungsbruecke | 46-3492-44-3-00-10-PPTR from W+P Series 3492 | Main I/O and digital supply connector to con- nect to Trinamic's Landungsbruecke or Star- trampe controller boards via the Eselsbruecke connector or to connect to an own controller board. |

Table 3: TMC5272-EVAL connectors

<!-- image -->

5

4

3

2

1

A

## 3.3.1 Landungsbruecke Connector

## NOTICE

All signals are connected to the TMC5272 directly, without any additional protection. Please consult the TMC5272 datasheet for electrical ratings.

Interface Connector

VCC IO Figure 7: Pin assignment on Landungsbruecke connector

<!-- image -->

+5V\_USB

C201

1uF/16V

0603

EEPROM

SPI\_CS\_EEPROM

+VCC\_IO

IC201

IN

R201

0R

0603

Not mounted

1

5

CS

GND

2

GND

IC202

SCK

WP

HOLD

SI

OUTPUT

SHDN

FB

R202

0R

0603

3

4

POK

6

MAX8881EUT33

SOT23-6

6

5

SO

2

GND; 4

+VCC\_IO; 8

AT25128B-SSHL

SO8

SPI\_SCK

SPI\_MOSI

SPI\_MISO

+3.3V\_USB

NC

C202

4.7uF/6.3V

0603

GND

+VCC\_IO

C203

100nF/16V

0603

Supply Connectors

J202

1

2

PT115-T330-02

PT115-T330-02

GND

Motor Connectors

J204

1

2

3

4

PT113-T182-04

PT113-T182-04

J205

1

2

3

4

PT113-T182-04

PT113-T182-04

Mounting Holes

PTH201

3.2 mm

PTH320\_635

GND

ICT Test Points

TP201

1.5 mm

TP150

1

2

GND

C205

1nF/100V

0603

C209

1nF/100V

0603

GND

PTH202

3.2 mm

PTH320\_635

GND

TP202

1.5 mm

TP150

GND

TP203

1.5 mm

TP150

+VL

+5V\_USB

+3.3V\_USB

<!-- image -->

GND

+VCC\_IO

1

3

7

GND

B

GND

C

D201

TPSMB20A

SMB

GND

+V

1

2

GN

C206

1nF/10

0603

C210

1nF/10

0603

GND

PTH2

3.2 m

PTH320\_63

T

+VCC\_

06

0nF/35V

3

10

uF/35V

6

GND

## 3.3.2 Current scaling IREF-Pins

VDD1V8

The IREF pin of TMC5272 is connected to a resistance network as shown in figure 8. IREF of TMC5272 is connected to the upper rail. This feature is targeted for a quick change of the reference resistor via the TMCL-IDE. +VCC\_IO Current Scaling

C301

2.2uF/6.3V

0603

C302

100nF/16V

0603

Figure 8: Pin assignment and logic table for IREF (upper rail)

<!-- image -->

IREF\_R2

IREF\_R3

R\_REF [ Ω]

|  |  |  | current [ A] |
| - | - | - | - |
| LOW | LOW | 60 k | 0.13 |
| HIGH | LOW | 20 k | 0.40 |
| LOW | HIGH | OPEN 15 k | 0.53 |
| HIGH | HIGH | 10 k | 0.80 |

Designed by:

Approved by:

Max. TMC5272 FS

Schematic title:

TMC5272-EVAL SK MM Table 5: IREF selection and their resulting current setting

Release date:

F

Sheet title:

DRIVER

GND

E

2022-11-18

G

<!-- image -->

Revision:

Sheet:

3

1.0

/

3

3

2

1

## 4 Evaluation Features in the TMCL-IDE

This chapter gives some hints and tips on using the functionality of the TMCL-IDE, e.g., how to use the velocity mode or some feature-based tools.

Note In order to achieve good settings please refer to descriptions and flowcharts in the TMC5272 data sheet. The register browser of the TMCL-IDE provides helpful information about any currently selected parameter. Beyond that, the data sheet explains concepts and ideas which are essential for understanding how the registers are linked together and which setting will fit for which kind of application. For getting more familiar with the evaluation kit in the beginning of your examinations, drive the motor using velocity mode and/or positioning mode first. Beyond this, the direct mode function can be used. This way, TMCL commands can be sent to the evaluation board system.

## 4.1 Current Settings

To configure the current settings for the TMC5272-EVAL, open the TMC5272 Current Settings tool by clicking the appropriate entry in the tool tree. This tool usually includes settings to control the IC registers and selecting the reference resistor via Landungsbruecke. It is recommended to use this tool first. Newer generations of ICs provide a wide range of current settings. Therefore the tool might look different or support other functionalities.

<!-- image -->

Figure 9: Configuring current settings of a TMC5272 within Simple Mode (similar for other ICs).

<!-- image -->

<!-- image -->

Figure 10: Configuring current settings of a TMC5272 within Advanced Mode (similar for other ICs).

<!-- image -->

## 4.2 Velocity Mode

To move the motor in velocity mode, open the velocity mode tool by clicking the appropriate entry in the tool tree. In the velocity mode tool you can enter the desired velocity and acceleration and then move the motor using the arrow buttons. The motor can be stopped at any time by clicking the stop button. Open the velocity graph tool to get a graphical view of the actual velocity. You might have to change the desired run and hold currents in Current Settings tool before.

Note In order to get a more accurate graphical velocity view, close the register browser window when using the velocity graph.

<!-- image -->

Figure 11: Driving the motor in velocity mode (TMCL-IDE provides similar view for TMC5272-EVAL)

<!-- image -->

## 4.3 Position Mode

Open the position graph tool to get a graphical view of the actual position. You might have to change the desired run and hold currents in Current Settings tool before.

To move the motor in position mode, open the position mode tool by clicking the appropriate entry in the tool tree. In the position mode tool you can enter a target position and then start positioning by clicking the Absolute or Relative Move button. The speed and acceleration used for positioning can also be adjusted here.

Note In order to get a more accurate graphical position view, close the register browser window when using the position graph.

<!-- image -->

Figure 12: Driving the motor in position mode (TMCL-IDE provides similar view for TMC5272-EVAL)

<!-- image -->

## 4.4 StallGuard4 Tuning

To tune StallGuard4 properly you need to set the current for the motor first, e.g. 1A RMS. After that you specify the velocity to run the motor with. This could be 75 rpm as in this example. You can use the TMCL IDE to calculate the velocity with the "Parameter calculator" tool shown in the list on the left when connecting the board.

Figure 13: TMCL IDE v3.0.20.0 Parameter calculator

<!-- image -->

In the TMCL IDE you can use the CoolStep &amp; StallGuard4 graph where the StallGuard4 value is shown in blue. There are two parameters that need tuning for proper StallGuard4 use. StallGuard4 Threshold (SGT), will need to be tuned by raising or lowering the SGT value. The goal of SGT it so have it hit 0 before a stall occurs. If the SGT is too high, a step loss will occur and you need to lower it. In the picture you see two regions. In the first region the SGT value was too high. It was set to 10 and with loading the motor you can see the value does not reach 0. In the second region the SGT value was set to 4 which results in hitting the 0 axis just short before the motor stalls.

Figure 14: CoolStep &amp; StallGuard4 window

<!-- image -->

With optimal StallGuard4 settings you can optionally activate CoolStep.

<!-- image -->

## 4.5 CoolStep Tuning

With the TMCL IDE and the EVAL-KIT you have a powerful tool to find your CoolStep to run your motor most energy efficient and cool. To tune it, please open the CoolStep &amp; StallGuard2 or StallGuard4 window you'll find on the left of the IDE when you have connected the EVAL board. On the CoolStep tab you will see below picture by default.

Figure 15: CoolStep &amp; StallGuard2 (or StallGuard4 ) window

<!-- image -->

CoolStep will get activated as soon as you change the "Hysteresis start" value higher than 0 and enter a "Threshold speed" value higher than 0.

<!-- image -->

Figure 16: CoolStep &amp; StallGuard2 (or StallGuard4 ) window

<!-- image -->

The above values activate CoolStep but the values can be fine tuned to make CoolStep work reliable and in a way as you need it in your application. For that it is important to understand what each setting is doing.

- Current down step : Current down steps defines the speed of the current to drop down after load gets released from the motor shaft.
- Current minimum : The current minimum setting will be the lowest current when CoolStep is activated. With 1A RMS the current will either be reduced to a quarter or to the half of this current when no or less force is applied to the motor shaft.
- Current up step : This setting defines the step height when hitting the lower StallGuard2 or StallGuard4 threshold (Hysteresis start).
- Hysteresis start : This setting defines the switching point, related to the StallGuard2 or StallGuard4 value, to boost up the current by one step.
- Hysteresis width : This setting defines the area of the StallGuard2 or StallGuard4 threshold (Hysteresis end).

<!-- image -->

## 4.6 ADC Tool

The TMC5272 has integrated ADC registers. The values can be read out and displayed with the ADC Tool. Configurations for them are available as well.

<!-- image -->

Figure 17: Configuring and read out the ADC registers of a TMC2240 (similar for other ICs).

<!-- image -->

## 4.7 Sinus Tool

The TMC5272 has the ability to change the waveform of the motor current to match the motor characteristic. The necessary values can be read out and displayed with the Sinus Tool. Graphs show the resulting waveform. The Phase shift functionality can optimize the parameter for the connected motor automatically.

<!-- image -->

Figure 18: Configuring and read out the sinus and phase shift registers of a TMC5272 (similar for other ICs).

<!-- image -->

## 4.8 Synchroned Drive

The TMC5272 has the ability to drive both axis synchronized in hardware. Both desired positions can be set within this tool and the movement triggered. It is crucial to set up the position control for both axis beforehand within the Position Mode.

<!-- image -->

Figure 19: Configuring the synchroned drive of a TMC5272.

<!-- image -->

## 4.9 TriCoder Tool

The TMC5272 supports TriCoder functionality to detect motor movements within standstil. This tool provides the basic settings to setup and enable this function.

<!-- image -->

Figure 20: Setting up the TriCoder for TMC5272 (similar for other ICs).

<!-- image -->

## 5 Revision History

## 5.1 Document Revision

Version Date Author Description

| 1.00 | 2023-MAY-23 | FV | Initial release. |
| - | - | - | - |

Table 6: Document Revision

<!-- image -->