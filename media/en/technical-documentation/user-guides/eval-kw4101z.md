<!-- lastmod 2025-04-30 -->
<!-- image -->

## Precision Integrating Transimpedance Amplifier KWIK Demo Board

## General Description

The  EVAL-KW4101Z  is  a  know-how  with  integrated knowledge  (KWIK)  demonstration  board  designed  for evaluating current through a precision integrating transimpedance  amplifier  (TIA).  It  can  measure  femto ampere (fA) level of dark current of a TIA as well as pico ampere (pA) level of signal current with the included lightemitting diode (LED).

The EVAL-KW4101Z is mainly an integrator circuit with a 24pF  external  film  capacitor.  Connected  to  the  TIA's noninverting input pin is a voltage divider circuit, with R1 and R2 being 1.27k Ω and 1k Ω , respectively. This thereby sets the common-mode input voltage (CMV) to 2.2V. The main  circuit  involves  a  sensitive  photodiode  and  is  thus confined within a black box enclosure to reduce the effects of  ambient  lighting  conditions.  See Figure  1 for the schematic  diagram  of  the  ADA4351-2  configured  as  an integrator with an external capacitor, resistor divider at the input, and a single supply of 5V.

Figure 1. Integrator Circuit with an External Film Capacitor

<!-- image -->

The  EVAL-KW4101Z  input  current  can  be  determined through  the  linear  change  of  voltage  across  the  24pF capacitor  and  time.  The  input  current  can  be  calculated using the following equation.

<!-- formula-not-decoded -->

## where:

- IC: Input current
- C: Capacitance
- ∆ VC: Change in voltage across the capacitor
- ∆ t: Change in time

The  EVAL-KW4101Z  employs  the  ADA4351-2  for  the integrator circuit. The ADA4351-2 is a compact, monolithic,  dual-channel,  precision  programmable  gain transimpedance amplifier (PGTIA), which offers a groundbreaking  solution  for  accurately  measuring  small currents across a wide dynamic range.

The ADA4351-2 can be operated using a supply voltage from 2.7V to 5.5V. It can be conveniently powered by the ADALM2000  with  a  single  5V  supply,  enhancing  its usability in different setups. It is also configured to receive a signal from the ADALM2000 signal generator.

The full specifications of the ADA4351-2 are available on the Analog Devices Inc. ( www.analog.com ) website.

## Features and Benefits

- Enables quick measurement of input current from the photodiode using ADA4351-2.
- The included LED allows to measure pA in light setting configuration and fA in dark setting configuration.
- The circuit is enclosed by a black box to reduce the sensitivity to ambient lighting conditions.
- Plug and play in ADALM2000 learning module

## Evaluation Kit Contents

- EVAL-KW4101Z Evaluation Board
- Black Box Enclosure

## Equipment Needed

- ADALM2000 Active Learning Module
- USB-A to Micro-USB Cable
- Computer

## Software Needed

- Scopy Software

## Documents Needed

- ADA4351-2 Data Sheet
- Precision Integrating TIA KWIK Lecture and Lab Training Module
- ADALM2000 User Guide

## EV Kit Photo

Figure 2. EVAL-KW4101Z Top View

<!-- image -->

Figure 3. EVAL-KW4101Z Bottom View

<!-- image -->

<!-- image -->

| TABLE OF CONTENTS |
| - |
| General Description ............................................................................................................................................................1 |
| Features and Benefits.........................................................................................................................................................1 |
| Evaluation Kit Contents.......................................................................................................................................................1 |
| Equipment Needed .............................................................................................................................................................1 |
| Software Needed ................................................................................................................................................................1 |
| Documents Needed ............................................................................................................................................................1 |
| EV Kit Photo........................................................................................................................................................................2 |
| Getting Started....................................................................................................................................................................4 |
| Software Installation ........................................................................................................................................................4 |
| Quick Setup ........................................................................................................................................................................6 |
| Power Supply ..................................................................................................................................................................6 |
| Dark Setting Configuration ..............................................................................................................................................6 |
| Light Setting Configuration............................................................................................................................................10 |
| Ordering Information .........................................................................................................................................................12 |
| EVAL-KW4101Z Bill of Materials ......................................................................................................................................12 |
| EVAl-KW4101Z Schematic...............................................................................................................................................13 |
| EVAL-KW4101Z EV Kit PCB Layout ...............................................................................................................................14 |
| Revision History ................................................................................................................................................................15 |

## Getting Started

## Software Installation

The ADALM2000 driver and Scopy software are necessary to use the ADALM2000 device and control it through the computer. The quick start procedure for starting the ADALM2000 can be found on Wiki Tools. It also includes the common troubleshooting tips.

## Hardware Integration

1. Plug in a micro-USB cable to the connectivity port, as illustrated in Figure 4 , connecting the laptop/computer to the ADALM2000.
2. Open the Scopy software to establish a connection between the laptop/computer and the ADALM2000.
3. Per Figure 5 , click 'Preferences' and 'Reset Scopy' to its default configuration.

Figure 4. ADALM2000 Connection to Computer

<!-- image -->

<!-- image -->

Figure 5. Resetting Scopy to Factory Default Settings

<!-- image -->

<!-- image -->

4. As illustrated in Figure 6 , click the ADALM2000 icon, and then click 'Connect' to begin the calibration and enable connection. The device connection status appears in Scopy if 'Not Connected' or 'Connected'. Also, the device is successfully connected when the connect button is repl aced with the 'Disconnect' button.
5. Connect the EVAL-KW4101Z to the ADALM2000, aligning their pinouts, as shown in Figure 7 .

Figure 6. ADALM2000 Connection Icon

<!-- image -->

Figure 7. EVAL-KW4101Z with ADALM2000

<!-- image -->

006

## Quick Setup

## Power Supply

In Scopy, go to the Power Supply tab, and change the units for the 'Positive output' and 'Negative Output' from 'mVolts' to 'Volts'. Set the 'Positive output' and 'Negative Output' to +5V and 0V, respectively. Click 'Enable' to turn on the power supply. See Figure 8 for the power supply configuration.

Figure 8. Power Supply Configuration

<!-- image -->

## Dark Setting Configuration

1. Place the EVAL-KW4101Z in a dark place or use a light absorbing black-out material as a paper shield to block the light.
2. Go to the Oscilloscope tab and configure each channel. Select Channel 1 (CH1) and Channel 2 (CH2) by clicking the configuration settings icon beside the channel names in the lower left corner. Set the Horizontal scale for both channels to a Time Base of 500 ms and Position of 0 ms. For CH1 , adjust the Vertical scale to Volts/Div : 100 mV and Position : -2.5 V. For CH2 , set the Vertical scale to Volts/Div : 5 V and Position : 5 V. See Figure 9 for the oscilloscope channel configuration and Figure 10 for the oscilloscope UI.

<!-- image -->

009

Figure 9. Oscilloscope Channel Configuration

<!-- image -->

Figure 10. Oscilloscope User Interface

<!-- image -->

010

<!-- image -->

3. Go  to  the Signal  Generator tab  and  set Channel  1 to  generate  a  square  waveform  with  the  following specifications: Amplitude : 5Vpp, Frequency : 500mHz, Offset : 2.5V, Phase : 0°, and Duty Cycle : 50%. Disable Channel 2 by clicking its disable button. See Figure 11 for the signal generator configuration for the dark setting configuration.

011

Figure 11. Signal Generator (Dark Setting Configuration)

<!-- image -->

4. Run the oscilloscope and the signal generator to start the sweep. Keep running the scope until it settles and check the output. Figure 12 shows the expected output.

Figure 12. EVAL-KW4101Z Dark Setting Expected Output

<!-- image -->

<!-- image -->

5. Measure the change in voltage at the output by adjusting the horizontal cursor and the change in time using the vertical cursor. The change in time, integration time, is set to 1s in the configuration setting, which matches when the vertical cursor is adjusted. Choose any of the signals and adjust the horizontal cursor to get the whole slope. See Figure 13 for the output measurement.
6. Calculate the input current from the photodiode using the following equation.

Figure 13. Dark Setting Measurement

<!-- image -->

<!-- formula-not-decoded -->

7. Based on Figure 13 , the 𝛥𝑉𝐶 is 23.723mV. Using this value, the input current can be calculated as follows.

<!-- formula-not-decoded -->

8. Click Stop in the oscilloscope and signal generator tab to stop the sweep. Click 'Disable' of the power supply .

## Light Setting Configuration

1. Remove the EVAL-KW4101Z from the paper shield or expose the EVAL-KW4101Z with a hint of light.
2. Go to the 'Signal Generator' tab, keep the CH1 configuration, and enable CH2 to generate a constant voltage of 1.375V.  This  activates  the  LED  on  the  board. Figure  14 shows  the  signal  generator  for  the  light  setting configuration.
3. Go to the 'Oscilloscope' tab and modify the vertical scale of CH1. Set the Volts/Div to 500mV.
4. Enable the 'Power Supply' and run the oscilloscope and the signal generator to start the sweep. Figure 15 shows the expected output for the light setting configuration.

Figure 14. Signal Generator (Light Setting Configuration)

<!-- image -->

Figure 15. EVAL-KW4101Z Light Setting Expected Output

<!-- image -->

014

<!-- image -->

<!-- image -->

5. Measure the change in voltage at the output by adjusting the horizontal cursor and the change in time using the vertical cursor. The change in time, integration time, is set to 1s in the configuration setting, which matches when the vertical cursor is adjusted. Choose any of the signals and adjust the horizontal cursor to get the whole slope. See Figure 16 for the measurements of the light setting configuration.
6. Calculate the input current from the photodiode using the following equation.

Figure 16. Light Setting Measurement

<!-- image -->

<!-- formula-not-decoded -->

7. Based on Figure 13 , the 𝛥𝑉𝐶 is 79.802mV. Using this value, the input current can be calculated as follows.

<!-- formula-not-decoded -->

8. Click Stop in the oscilloscope and signal generator tab to stop the sweep. Click 'Disable' of the power supply .

## Ordering Information

| PART | TYPE |
| - | - |
| EVAL-KW4101Z | EV Kit |

#Denotes RoHS-compliant.

## EVAL-KW4101Z Bill of Materials

| Quantity | Reference Designator | Description | Manufacturer | Manufacturer Part Number |
| - | - | - | - | - |
| 1 |  | PCB | Analog Devices Inc. | 08_082334b |
| 5 | +5V, Reset, V LED , V OUT +, V OUT - | Connector -PCB test point, yellow | Keystone Electronics | 5009 |
| 1 | C1 | Capacitor ceramic 1µF 50V 10% X7R 1206 | AVX | 12065C105KAT2A |
| 3 | C2, C4, C5 | Capacitor ceramic 0.1µF 50V 10% X7R 1206 | Yageo | CC1206KRX7R9BB104 |
| 1 | C3 | Capacitor ceramic silicon 24PF 50V 1% 0805, RF, microwave | Kyocera | 08055J240FBTTR |
| 1 | D1 | Photodiode silicon pin 940NM | Vishay | VBPW34S |
| 1 | DS1 | Diode LED red 639NM 2LD 0603 | Lite-On Technology | LTST-C190KRKT |
| 3 | GND_A, GND_B, GND_C | Connector-PCB test point black | Keystone Electronics | 5011 |
| 1 | P1 | Connector-PCB 30POS socket strip f 2.54mm solder RA thru-hole | Sullins | PPPC152LJBN-RC |
| 1 | P2 | Connector-PCB 2POS header vertical 2.54mm pitch | Wurth Elektronik | 61300211121 |
| 1 | P3 | Connector-PCB socket double row ST two-way | Multicomp Company | 2212S-02SG-85 |
| 4 | R1, R2, R3, R5 | Resistor surface-mount device (SMD) 1.27KΩ 1% 1/4W 1206 AEC - Q200 | Panasonic | ERJ-8ENF1271V |
| 1 | R4 | Resistor surface-mount device (SMD) 10K Ω 1% 1/4W 1206 | IRC\TT Electronics | WCR1206-10KFI |
| 1 | U1 | IC-ADI compact dual-channel precision programmable-gain transimpedance amplifier | Analog Devices Inc. | ADA4351-2ACPZ |

## EVAl-KW4101Z Schematic

<!-- image -->

## EVAL-KW4101Z EV Kit PCB Layout

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 04/25 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.