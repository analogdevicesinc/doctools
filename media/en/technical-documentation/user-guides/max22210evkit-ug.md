<!-- lastmod 2025-05-20 -->
## MAX22210-EVAL Evaluation Board User Guide

319-101018, Rev 1: 4/25

The MAX22210-EVAL allows evaluation of the MAX22210 in combination with the TRINAMIC evaluation board system, or as a standalone board. It uses the standard schematic and offers several options to test different modes of operation. The MAX22210 is a Step/Dir Driver for Two-Phase Bipolar Stepper Motors up to 2ARMS (3.8A peak).

WARNING

## Applications

DO NOT CONNECT/DISCONNECT MOTOR WHILE POWER IS CONNECTED.

<!-- image -->

- Optical Systems, Lens Control
- CCTV, Security
- Liquid Handling
- Small Printing Devices

## Simplified Block Diagram

<!-- image -->

<!-- image -->

## Features

- Supply Voltage 4.5V to 36V DC
- 2-Phase Stepper Motor up to 2A RMS Coil Current (3.8A Peak)
- 1...128 Microsteps
- Integrated Current Control
- Step/Dir Interface
- Current-Sense Output (ISENA, ISENB) Current Monitor
- Protections: Overcurrent, Undervoltage, Thermal Shutdown

Ordering Information appears at end of data sheet.

- Lab and Office Automation

<!-- image -->

## Contents

| Getting Started |  | 4 |
| - | - | - |
| 1.1 1.2 | First Start-Up . . . . . . . . . . . . . Onboard | 5 |
| . . . Jumpers 1.2.1 . . | . . . . . . . . . . . . . | 6 |
|  | STEP/DIR . . . . . . . . . . | 6 |
| 1.2.2 | . . . Voltage Selection . . . . . . . . . . Connectors | 6 7 |
| 1.3 Onboard . | . . | 8 |
| 1.3.1 | . . . . . . . . Landungsbruecke Connector . . |  |
| 1.3.2 | . Programmable Current REF-Pin | 9 9 |
| 1.3.3 | . Programmable Off Time ROFF-Pin . . . . . |  |
| 1.3.4 | TRIG Open-Drain Outputs . . . . . . . | 10 11 |
| 1.4 Onboard Testing Pads | . . . . |  |
| TMCL-IDE V4.0 Evaluation Features 2.1 Velocity Mode . . . . . . . . . . | TMCL-IDE V4.0 Evaluation Features 2.1 Velocity Mode . . . . . . . . . . | 12 |
|  | . . . . . . | 12 13 |
| 2.2 | Position Mode . . . . . . . . . . . . . . . . . | 14 |
| 2.3 | Chip Click . . . . . . . . . . . . . . . . |  |

<!-- image -->

## MAX22210-EVKIT Contents

Item Description

| MAX22210-EVAL | MAX22210 Evaluation Board |
| - | - |
| Landungsbruecke | PC Interface Board |
| Eselsbruecke | Bridge Connection Boards |

<!-- image -->

## 1 Getting Started

- MAX22210-EVAL (included)

## Required Equipment

- Landungsbruecke board (included)
- A compatible motor, for example, a Qmot Stepper motor
- Eselsbruecke bridge board (included)
- Power Supply
- Latest TMCL-IDE
- Cables to interface the motor, encoders, and the power supply
- Latest firmware for TMC-EvalSystem

Figure 1: Getting Started

<!-- image -->

## Precautions

- Avoid bundling I/O wires with motor wires.
- Do not mix up connections or short-circuit pins.
- Do not exceed the maximum rated supply voltage!
- Do not connect or disconnect the motor while powered! · START WITH POWER SUPPLY OFF.

<!-- image -->

## 1.1 First Start-Up

2. Open TMCL-IDE and connect the Landungsbruecke with the attached MAX22210-EVAL by USB to the computer. For Windows® 8 and higher, no driver is needed. For Windows® 7, TMCL-IDE installs the driver automatically.
1. Make sure that the latest version of the TMCL-IDE is installed. TMCL-IDE can be downloaded from www.analog.com TMCL-IDE.
3. Verify that the Landungsbruecke is using the latest firmware version. The firmware version is shown in the connected device tree. The newest firmware can be downloaded from https://www.analog.com Landungsbruecke.
4. TMCL-IDE needs space to display all important information and to provide a good overview. Therefore, arrange the main window as needed. Using full-screen mode is recommended. For evaluation boards, it is essential to have access to the registers. Therefore, open the register browser from the device tree on the left side. For a better view, click the top right normal icon to get a maximized register browser window.
5. TMCL-IDE includes a dialog box for diagnostic tasks. The dialog box provides an overview of the connected motion controller and driver chips. A window pops up immediately after connecting the Landungsbruecke the first time. The Board Assignment tab shows the actual status of the connections. The Settings tab allows the user to choose basic settings or reset the module to the factory default settings.

Figure 2: Firmware Version

<!-- image -->

<!-- image -->

Figure 3: Landungsbruecke Dialog Box

<!-- image -->

## 1.2 Onboard Jumpers

## 1.2.1 STEP/DIR

The MAX22210-EVAL board has two jumpers (down-right) to select the Step/Direction source between Landungsbruecke connector and external pin header (down-right margin).

## 1.2.2 Voltage Selection

In case the MAX22210 V IO should be used with +5V instead of +3.3V, there is a solder selection near the EEPROM. This selection should be changed, if an external electronic with 5V levels is connected. Using the MAX22210-EVAL with Landungsbruecke, the V CC\_IO must be set to +3.3V (default).

NOTE

Do not bridge both selections simultaneously. This might disturb the onboard voltage regulator. Leave at +3.3V (default) in combination with Landungsbruecke.

<!-- image -->

Figure 4: +VCC\_IO Selection near the EEPROM

<!-- image -->

## 1.3 Onboard Connectors

The connector pinning and signal names can be derived from the board design and schematic files available on the Modular Evaluation System page of the ADI Trinamic website.

The MAX22210-EVAL has six onboard connectors. The following table contains information on the connector type and mating connectors.

Table 1: MAX22210-EVAL Connectors

Connector Type Description

| 1 | 1x Power Supply | MOLEX 395221002 | MOLEX 395221002 | Connects a battery or power supply to the evaluation board. Mating connector MOLEX 395200002 |
| - | - | - | - | - |
| 2 | 1x Motor | MOLEX 395021004 | MOLEX 395021004 | Connects the motor to the MAX22210 output. Mating connector MOLEX 395000004 |
| 3 | Landungsbruecke | 46-3492-44-3-00-10-PPTR from W+P Series 3492 | 46-3492-44-3-00-10-PPTR from W+P Series 3492 | Main I/O and digital supply connector to con- nect to ADI Trinamic's Landungsbruecke con- troller boards through the Eselsbruecke con- nector or connect to an own controller board. |
| 4 | STEP/DIR | Standard header | 2.54mm | Used to connect external STEP/DIR. |
| 5 | STEP | Standard header | 2.54mm | Used to select STEP as internal or external sig- nal through a jumper. |
| 6 | DIR | Standard header | 2.54mm | Usedtoselect DIR as internal or external signal through a jumper. |

<!-- image -->

No.

Connects to...

A

B

C

## 1.3.1 Landungsbruecke Connector 1

## NOTE

Interface Connector

2

Most signals are connected to the MAX22210 directly, without any additional protection. Consult the MAX22210 data sheet for electrical ratings.

<!-- image -->

GND

GND

Figure 5: Pin Assignment on Landungsbruecke Connector

Step/Dir

J204

1

2

3

HEADER-1X3

1X3/2.54mm GND

R204

4k7/1%

0603

R206

4k7/1%

0603

R203

1k/1%

0603

R205

1k/1%

0603

3

1

GND

3

1

2

SOT-23-3

+VCC\_IO

<!-- image -->

STEP

BAT54SL

2

SOT-23-3

STEP\_INT

D202

BAT54SL

SupplyCon

J2

39522

1x2/5mm

Motor Con

J2

39502

1x4/3.5m

DIR

DIR\_INT

A

B

C

D

ROFF

## ROFF\_CTRL =LOW:ROFF=60k (TOFF=40us) ROFF\_CTRL =HIGH:ROFF=30k (TOFF=20us) 1.3.3 Programmable Off Time ROFF-Pin

ROFF\_CTRL

R304

R310

11k/1%

0603

0R

0603

C307

4.7uF/6.3V

0603

D301

Red

0603

R301

1k/1%

0603

+VCC\_IO

The REF\_PWM pin is used to supply an external reference to the MAX22210. The reference is set by changing the PWM duty cycle through a voltage-divider and filter as shown in Figure 6. The rail is directly connected to a monitoring pin REF\_MON to check back the actual analog voltage. The MAX22210 is connected to the net at the right side (not shown). ~{FAULT} D301 Red

0603

<!-- image -->

REF\_PWM

Figure 6: Pin Assignment for REF R303 0603

6k2/1%

0603

R309 0603 30k/1% R308 0603 30k/1% The MAX22210 needs an external reference resistor for ROFF control. This MAX22210-EVAL enables to change the value through a switchable resistance network as shown in Figure 7. ROFF of the MAX22210 is connected to the net at the right side (not shown). GND R310 GND

<!-- image -->

GND

GND

GND

Figure 7: Pin Assignment and Logic Table for ROFF

<!-- image -->

0R

0603

1

FAULTLED

## 1.3.2 Programmable Current REF-Pin

GND

18k/1%

GND

2

Motor Driver R304

11k/1%

0603

VDD

GND

C30

2.2u

0603

GND

TP

1.5

VDD

TP30

1.5m

C

2

06

PGND

33

4

Designedby:

CV

Releasedate:

2024-07-26

KiCadE.D.A.8.0.4

TP303

1.5mm

## 1.3.4 TRIG Open-Drain Outputs GND

TRIGPull-up C310

2.2nF/16V

0603

The TRIGA and TRIGB pins of the MAX22210-EVAL are connected to a pull-up resistor as shown in Figure 8. The TRIGA and TRIGB pins of the MAX22210-EVAL are connected to the rail exiting left.

Figure 8: Open-Drain Pull-Up Resistors

<!-- image -->

OPENSOURCE

Approvedby:

MM

GND

R311

3k74/1%

GND

Schematic title:

MAX22210-EVAL

Sheettitle:

Driver

5

<!-- image -->

Revision:

1.0

Sheet:

3/3

Size: A4

VCP

15

VCP

+VM

+VM

OUT2A

OUT1A

OUT2B

OUT1B

ISENB

ISENA

TRIGB

TRIGA

PGND

C302

0603

## 1.4 Onboard Testing Pads C304 C303

The MAX22210-EVAL features some test pads for general use. The A1, A2, B1, B2 are connected directly to the motor coil lines, and REF to the REF pin of the MAX22210 ˙ The ISEA and ISEB pads are used for current measurement in the coils and are connected directly to the ISENA and ISENB pins of the MAX22210 on the left side (IC connection not shown). The current measurement configuration is shown in Figure 9. These pins are Current-Sense Output (CSO) - Current Monitor pins of the MAX22210 and find more information about the reading of these pins in the data sheet. 0603 1uF/50V 0603 1uF/50V GND 10uF/50V 1210 10uF/50V 1210 GND GND GND

A2

A1

B2

B1

C305

C306

<!-- image -->

GND

GND

Figure 9: ISENA and ISENB Shunt Resistor Measurement Configuration

TRIGPull-up

22

19

21

23

20

18

27

28

11

10

33

GND

Designedby:

+VCC\_IO

R305

4k7/1%

0603

OPENSOURCE

Approvedby:

+VM

+VCC\_IO

R306

4k7/1%

0603

Schematic title:

TRIGB

TRIGA

<!-- image -->

Revision:

## 2 TMCL-IDE V4.0 Evaluation Features

This section gives tips on using TMCL-IDE V4.0. For example, how to use the velocity mode or some feature-based tools.

## NOTE

To achieve optimal settings, refer to the descriptions and flowcharts in the MAX22210 data sheet. The register browser of the TMCL-IDE V4.0 provides helpful information about any currently selected parameter. Beyond that, the data sheet explains concepts and ideas which are essential for understanding how the registers are linked together, and which settings are suitable for the application. At first, to get more familiar with the evaluation board, drive the motor using velocity mode and/or positioning mode first.

## 2.1 Velocity Mode

To move the motor in velocity mode, open the velocity mode tool by clicking the appropriate entry in the tool tree. In the velocity mode tool, enter the desired velocity and acceleration, and then move the motor using the arrow buttons. Stop the motor at any time by clicking the stop button. Open the velocity graph tool to get a graphical view of the actual velocity. Check the desired run and hold currents in the Current settings tool before.

<!-- image -->

Figure 10: Driving the Motor in Velocity Mode

<!-- image -->

## 2.2 Position Mode

Open the position graph tool to get a graphical view of the actual position. Change the desired run and hold currents in Current settings tool beforehand.

To move the motor in position mode, open the position mode tool by clicking the appropriate entry in the tool tree. In the position mode tool, enter a target position and then start positioning by clicking the Absolute or Relative move button. The speed and acceleration used for positioning can also be adjusted here.

<!-- image -->

Figure 11: Driving the Motor in Position Mode

<!-- image -->

## 2.3 Chip Click

To configure the control pins for the MAX22210-EVAL, open the Chip Click tool by clicking the appropriate entry in the tool tree. By hovering the mouse over a pin in the graphical view, a description of the pin's possible configurations is shown. To change the pin state, click the small boxes next to the pin name. There are three states that tie to GND, V CC\_IO and OPEN (three-stated). Landungsbruecke then controls the pin directly through the Eselsbruecke interface. Signals captured by Landungsbruecke are read only and their status is displayed within the small boxes.

<!-- image -->

Figure 12: MAX22210 Graphical Pin Control Within the Chip Click Tool

<!-- image -->

## Ordering Information

Part Type

| MAX22210EVKIT# | Evaluation Kit |
| - | - |

<!-- image -->

## Revision History

## Document Revision

Version Date Description Pages Changed

| 0 | 8/23 | Initial release | - |
| - | - | - | - |
| 1 | 4/25 | Full document change | All |

<!-- image -->

## Notes

ALL INFORMATION CONTAINED HEREIN IS PROVIDED 'AS IS' WITHOUT REPRESENTATION OR WARRANTY. NO RESPONSIBILITY IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY RESULT FROM ITS USE. SPECIFICATIONS ARE SUBJECT TO CHANGE WITHOUT NOTICE. NO LICENSE, EITHER EXPRESSED OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.

<!-- image -->