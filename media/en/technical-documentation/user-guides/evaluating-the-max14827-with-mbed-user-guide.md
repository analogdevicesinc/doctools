<!-- lastmod 2025-09-05 -->
<!-- image -->

## Evaluating the MAX14827 with mbed User Guide

UG6248; Rev 0; 3/16

## Description

The  MAX14827  IO-Link  device  transceiver/industrial-sensor  output  driver  can  be  configured  and monitored either by setting logic-interface pins (pin-mode) or through an SPI interface (SPI mode). The MAX14827 EV kit is designed to operate as a stand-alone board (for pin-mode evaluation only) or in conjunction with an Arduino ® -based form-factor ARM ® mbed ® board (for either pin-mode or SPI-mode evaluation). Maxim used the STM32 Nucleo-F103R board for GUI development and testing.

## Installing the Software

Software for the MAX14827 EV kit can be downloaded from the MAX14827 EV kit Design Resources tab. This zip file contains 2 files: a .bin file, and an .exe file. Click on the .exe file to install the GUI on your PC.

To connect the PC to the mbed board, connect the USB cable from the mbed board to the PC, and copy and paste the .bin file to the mbed drive that appears. This programs the microcontroller on the mbed board.

Once the mbed board is connected and programmed, you can open the MAX14827 EV kit software installed on your PC.

## Quick Start

Required Equipment

- Windows ® 7 and later for PC with a USB Port
- MAX14827EVKIT
- STM32 Nucleo-F103R mbed board or other Arduino form-factor mbed platform
- 24V, 500mA Power Supply
- Oscilloscope

Note: Before connecting the mbed board to the PC, ensure that you have installed the appropriate mbed drivers.

- Download the driver for the mbed board from the mbed website.
- Follow the instructions on the mbed site for installing the drivers.
- Ensure that you have the latest firmware available by following the directions on this page.

## Procedure

1. Ensure that you have installed the mbed drivers on your PC.
2. Ensure that the jumpers on the MAX14827 EV kit are configured as shown in Table 1.

## Table 1. Jumper Settings for mbed Connection

| JUMPER/S WITCH | SHUNT POSITION/ SETTING | FUNCTION |
| - | - | - |
| J1 | Open | LED1IN is not pulled high. |
| J2 | Open | UARTSEL is not pulled high. |
| J3 | Open | LED2 is connected to IRQ/OC (not bypassed). |
| J4 | 2-3 | VL is connected to V33 (VL = 3.3V) |
| J5 | Open | SDI/RX/NPN jumper is low. |
| J6 | Open | CS/PP jumper is high. |
| J7 | Open | CLK/TXEN/200MA is low. |
| J8 | Open | TXEN is open. |
| SW1 | Position 1 (Far Left) | Internal 5V regulator is used. |
| SW2 | Off (Left) | SPI/ PIN is pulled low. |

3. Connect the MAX14827EVKIT to the mbed platform.
4. Connect the positive terminal of the V24 supply source to the V24 test point (TP1). Connect the negative terminal of the V24 supply source to the GND test point (TP18).
5. Connect the USB cable from the PC to the mbed board.
6. Connect the oscilloscope probes to the C/Q (TP8), DO (TP14), and RX (TP7) test points.
7. Turn on the V24 power supply.
8. Open the MAX14827 EV kit software installed on your computer. A splash screen appears briefly as the program is started, then disappears.
9. Ensure that the GUI shows that both the mbed board and MAX14827 EV Kit board are detected (Figure 1).

Figure 1. MAX14827 EV kit startup screen.

<!-- image -->

10. Click on the SPI/ PIN switch to move it to the left and put the device in pin-mode. Click on the Read All button in the MAX14827 IO Pins section to verify that the pin setting has been changed.

Note: In this mode the register block are greyed out and the inputs are controlled using the switches in the MAX14827 IO Pins section on the right.

11. Click on the LO switch and verify that DO switches are expected.
12. Click on the TXEN switch so that it moves to the right.
13. Click on the TX switch and verify that C/Q and RX move as expected.

## Operating in Pin-Mode

To operate the MAX14827 EV kit in pin-mode, set the mode selection switch (SW2) to the OFF, or left, position. When connected to the mbed board, SPI/ PIN switch in the MAX14827 IO Pins section must also be set to the left. In this position, the SPI/ PIN input is pulled low.

When operating in pin-mode, the C/Q and DO output modes are changed simultaneously by setting the CS/PP, SDI/TX/NPN or SDO/RX/200MA pins high or low. The DO output cannot be disabled in pin-mode, but C/Q can be configured as either a driver output or receiver input by setting the TXEN pin.

Each input is configured with a switch on the GUI in the MAX14827 I/O Pins section (Figure 2). The function for each pin is listed next to the switch. Click on the switch to change the setting. When a switch is set to the left, the corresponding pin is set low and the Read box is '0'. When a switch is set to the right, the corresponding pin is set high and the Read box next to it is '1.' Note that outputs do not have switches, but do have Read boxes for quick visual validation.

See Tables 1-3 in the MAX14827 IC data sheet for detailed information on configuring and setting the C/Q and DO drivers and LED output in pin-mode.

Figure 2. MAX14827 I/O pins section for Pin-Mode Control on the GUI.

<!-- image -->

## Operating in SPI Mode

To operate the MAX14827 EV kit in SPI mode, ensure that SW2 is in the OFF position and set the SPI/ PIN switch in the MAX14827 IO Pins section to the right. This pulls the SPI/ PIN input high and sets the device in SPI mode. Click on the Read All button in the MAX14827 I/O Pins section to ensure that the change is validated.

When operating the MAX14827 in SPI mode, the C/Q and DO outputs can be independently monitored and configured. See the MAX14827 data sheet for more detailed information about setting/reading the SPI registers and configuration bits.

After setting the device in SPI mode, it is a good idea to check the 'Include Interrupt Register' check box in the upper right side of the GUI, and to click on the Read All button near the top of the Register list. Both C/Q and DO should be disabled when SPI mode is entered (after power up) and the register list should look as shown in Figure 3.

Figure 3. SPI Mode default configuration after power-up.

<!-- image -->

To set a bit (or bits) in the registers:

1. Click on the Register in the register list box at the top.
2. Click on the bit to set and select the setting from the drop-down menu.
3. Click on the Write Modified button to set the registers as desired.

The following example shows this process. In this example, the C/Q output is enabled and set to pushpull mode.

1. Click on the C/Q Config Register in the register list (Figure 4).

Figure 4. Selecting the C/Q Register in the register list.

<!-- image -->

2. Click on the B[0] bit row to select the 0: Disable setting for the C/Q Driver Tristate bit (Figure 5). Setting this bit to 0 disables the tristate setting (enabling the driver output).
3. Click on the B[2] bit row to select the 1: Enable setting for the C/Q Push-Pull Mode bit (Figure 6). Setting this bit enables push-pull mode for the C/Q driver.

Figure 5. Setting the C/Q Driver Tristate Bit in the C/Q Config Register.

<!-- image -->

Figure 6. Setting the C/Q Push-Pull Mode Bit in the C/Q Config Register.

<!-- image -->

4. Click on the Write Modified button to write the register changes to the MAX14827 (Figure 7 and Figure 8).

Figure 7. Click on the Write Modified button to write the changes to the MAX14827.

<!-- image -->

Figure 8. C/Q Config Register has been changed and C/Q Driver Output is enabled.

<!-- image -->

## Driving the Inputs with an External Source

When the MAX14827 EV kit is connected to the mbed board and the MAX14827 GUI is on, the mbed board is set to drive the inputs high or low, as set with the switch. It is possible, however, to drive an input with an external source when needed.

When a switch is set, the GUI writes to the corresponding pin and then reads it to verify that the input is set correctly. When the input reads back a different value than written, however, the GUI interprets this as the pin being controlled by an external source, and a message box with that note appears (Figure 9). The DIRECTION note in that pin row is also modified to note that the pin is being driven with an external source (Figure 10).

Figure 9. Driving with an external signal message.

<!-- image -->

Figure 10. Driving signal with an external source indicator.

<!-- image -->

Ensure that the signal from the external source can source enough to drive the input with a 0V-3.3V signal when the mbed is attempting to set the pin. If the external source is not strong enough, the GUI may not detect that an external source is present on the pin.

## Trademarks

Arduino is a registered trademark of Arduino, LLC.

ARM is a registered trademark and registered service mark of ARM Limited.

mbed is a registered trademark of ARM Limited.

Windows is a registered trademark and registered service mark of Microsoft Corporation.

©2016  by  Maxim  Integrated  Products,  Inc.  All  rights  reserved.  Information  in  this  publication  concerning  the  devices, applications, or technology described is intended to suggest possible uses and may be superseded.  MAXIM INTEGRATED PRODUCTS,  INC.  DOES  NOT  ASSUME  LIABILITY  FOR  OR  PROVIDE  A  REPRESENTATION OF  ACCURACY  OF  THE INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED IN THIS DOCUMENT. MAXIM ALSO DOES NOT ASSUME LIABILITY FOR  INTELLECTUAL PROPERTY INFRINGEMENT RELATED IN ANY MANNER TO USE OF INFORMATION, DEVICES, OR TECHNOLOGY  DESCRIBED  HEREIN  OR OTHERWISE.  The  information  contained  within  this  document  has  been  verified according to the general principles of electrical and mechanical engineering or registered trademarks of Maxim Integrated Products, Inc. All other product or service names are the property of their respective owners.