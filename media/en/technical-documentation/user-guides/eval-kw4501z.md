<!-- lastmod 2024-12-19 -->
<!-- image -->

## General Description

The EVAL-KW4501Z demonstration board evaluates and differentiates the integrated noise of a 2-channel  operational  amplifier.  Both  channels  have  a default gain of G = -1000, and each channel has a different combination of resistor values.

See Figure 1 for the circuit configuration of each channel; the resistor values are set as follows: (1) RF = 1M Ω and RG = 1k Ω for Channel A; and (2) RF = 10k Ω and RG = 10 Ω for Channel B.

The EVAL-KW4501Z  is  a  companion  board to the Integrated Noise KWIK Lecture and Lab Training Module. It  is  part  of  the  KWIK  Demo  Board  family,  a  series  of instructional and demonstrative evaluation boards that can be directly plugged into the ADALM2000, Analog Devices Inc.'s  portable,  USB -powered, software-defined  test  and measurement instrument.

The ADA4510-2, the EVAL-KW4501Z 's  featured IC, is a dual-channel, high-precision, low-offset voltage, lownoise,  rail-to-rail  input,  and  output  operational  amplifier. This part has a wide 6V to 40V supply voltage operation range.  It  can  be  powered  up  by  the  ADALM2000 's  on -board ±5V voltage supplies.

The  EVAL-KW4501Z  uses  the  8-pin  SOIC  version  of ADA4510-2 and accommodates other ICs with the same footprint and pin configurations. Full specifications for the ADA4510-2 are available on www.analog.com.

## EVAL-KW4501Z

## Integrated Noise KWIK Demo Board

## Features

- Allows for Quick Measurement of Operational Amplifier's Integrated Noise
- Accommodate  Other 8-Lead SOIC, Dual-Channel Operational Amplifiers with Similar Pin Configurations as DUT
- Plug-and-Play Feature Facilitates Attachment onto the ADALM2000 to Run Quick Tests and Measurements in Scopy (Companion Software of ADALM2000)

## Evaluation Kit Contents

- EVAL-KW4501Z Evaluation Board

## Equipment Needed

- ADALM2000 Active-Learning Module
- USB-A to Micro-USB Cable
- Computer

## Documents Needed

- ADA4510-2 Data Sheet
- Integrated  Noise  KWIK  Lecture  and  Lab  Training Module
- ADALM2000 User Guide

Figure 1. Circuit Configuration of Each Channel

<!-- image -->

Figure 2. EVAL-KW4501Z Top View

<!-- image -->

Figure 3. EVAL-KW4501Z Bottom View

<!-- image -->

<!-- image -->

| TABLE OF CONTENTS |
| - |
| General Description ............................................................................................................................................................1 |
| Features..............................................................................................................................................................................1 |
| Evaluation Kit Contents.......................................................................................................................................................1 |
| Equipment Needed .............................................................................................................................................................1 |
| Documents Needed ............................................................................................................................................................1 |
| Getting Started....................................................................................................................................................................4 |
| Software Installation ........................................................................................................................................................4 |
| Hardware Integration.......................................................................................................................................................4 |
| Quick Evaluation.................................................................................................................................................................6 |
| Evaluation Board Schematic...............................................................................................................................................8 |
| Ordering Information ...........................................................................................................................................................8 |
| Revision History ..................................................................................................................................................................9 |

## Getting Started

## Software Installation

The  ADALM2000  driver  and  Scopy  software  are  necessary  to  use  and  control  the  ADALM2000  device  through  a computer.

The quick start procedure to get the ADALM2000 running can be found on the ADALM2000 Quick Start wiki page . Follow the links in each step for more details and troubleshooting tips.

For a more detailed walkthrough of the device, refer to the ADALM2000 User Guide for End User .

## Hardware Integration

1.  Align the pinouts to connect the EVAL-KW4501Z board to the ADALM2000 as shown in Figure 4 .
2. Plug  in  a  micro-USB  cable  to  the  connectivity  port  as  shown  in Figure  5 and  connect  the  ADALM2000  into  the computer.
3.  Open Scopy. Then click the Preferences icon on the lower-left panel, and select Reset Scopy . See Figure 6 .
4.  On the Scopy landing page, select the detected ADALM2000 device (also known as M2K), then click Connect . The program runs a calibration routine and notifies via text in the status console that the device is ready to operate. See Figure 7 .

Figure 4. Connecting EVAL-KW4501Z to ADALM2000

<!-- image -->

Figure 5. Connecting the ADALM2000 to the Computer

<!-- image -->

Figure 6. Configuring Scopy

<!-- image -->

Figure 7. Detecting the ADALM2000 in Scopy

<!-- image -->

## Quick Evaluation

The  ADALM2000  is  a  portable  data  acquisition  instrument  that  provides  users  with  varied  high-performance instrumentation options. For this demonstration board, the power supply and oscilloscope must be selected and enabled to verify that the board is functioning as intended.

1. Go to the Power Supply tab. In the Tracking ratio control field, select Tracking and set the positive supply to +5V (the negative supply automatically inversely mirrors this). Click Enable to  turn on the power supplies. See Figure 8 .
2.  Go to the Oscilloscope tab. Figure 9 shows the UI and its functions.
3.  Configure each channel by clicking the settings button beside the channel names. Set the vertical scale of both channel to Volts/Div = 50 and Position = 0 . In the Horizontal pane, set the Time Base = 2 and Position = 0 (horizontal scale is uniform for both channel). See Figure 10 .
4.  Configure the trigger by clicking the Settings button beside it. Turn off the trigger. See Figure 10 .

Figure 8. Setting the Power Supply

<!-- image -->

Figure 9. Oscilloscope UI of Scopy

<!-- image -->

- Enable Scopy's Measure feature by clicking the appropriate box.  See Figure 11 .
- Click Single . The result is similar to what is shown in Figure 12 .

<!-- image -->

Figure 10. Channel and Trigger Settings

Figure 11. Enabling the Measurement Feature in Scopy

<!-- image -->

Figure 12. Expected Output

<!-- image -->

(CH1: 100mVpp &lt; CH1 Peak-peak &lt; 220mVpp | CH2: 5mVpp &lt; CH2 Peak-peak &lt; 20mVpp)

## Evaluation Board Schematic

<!-- image -->

## Ordering Information

## Bill of Materials

| QTY | REFERENCE DESIGNATOR | DESCRIPTION | PACKAGE |
| - | - | - | - |
| 1 | ADA4510-2 (A1) | ADI precision, rail-to-rail input and output op amplifier with Digitrim | 8-pin SOIC |
| 2 | C3, C4 | 0.1µF capacitor | X7R 0805 |
| 1 | P1 | 30-pin socket strip | 30-pos 2.54mm right-angle through hole female socket strip |
| 1 | R1 | 1k Ω resistor | 0805 AEC-Q200 |
| 2 | R2, R3 | 1M Ω resistor | 0805 AEC-Q200 |
| 1 | R4 | 10 Ω resistor | 0805 |
| 2 | R5, R6 | 10k Ω resistor | 0805 AEC-Q200 |
| 1 | None | EVAL-KW4501Z Printed circuit board |  |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 12/24 | Initial release | - |

## Notes

ALL INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.