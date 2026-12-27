<!-- lastmod 2024-08-09 -->
<!-- image -->

## Evaluating the ADE9178 Energy Management DSP with PEN Fault Detection

## HAZARDOUS HIGH VOLTAGE

This equipment is connected to hazardous line voltages. Exercise proper caution when connecting the sensors and voltage leads. Ensure that the system is enclosed in a protective casing.

## FEATURES

- Fully featured evaluation kit (EV kit) board for the ADE9178 and ADE9113 chipset
- Up to 32 A current measurement with on-board shunts
- Up to 240 V RMS nominal line neutral voltage measurement
- CLI to read/write registers
- GUI to read/write registers

## EVALUATION KIT CONTENTS

- ADE9178EVKIT# EV kit board

## EQUIPMENT NEEDED

- Micro USB cable
- Precision voltage and current signal source
- PC with a USB port

## DOCUMENTS NEEDED

- ADE9178 data sheet
- ADE91xx data sheet
- ADE9178 software user guide

## GENERAL DESCRIPTION

The ADE9178EVKIT# EV kit board allows the performance of the ADE9178 alongside the ADE9113 analog-to-digital converters (ADCs) to be evaluated. With the inclusion of the resistor ladder network and shunts, this ADE9178EVKIT# EV kit board allows for easy setup procedure due to the fact that no external components are needed.

The ADE9178EVKIT# EV kit board comes preprogrammed with software including a command line interface (CLI) tool to communicate with the EV kit over serial and a graphical user interface (GUI). The CLI and GUI tools provide access to the part registers for board calibration and calibration frequency (CF) pulse generation. For more details on how to use the CLI/GUI and access the detailed software guide, see the Evaluation Board Software section.

Full specifications on the ADE9178 and ADE91xx are available in the ADE9178 and ADE91xx data sheet, respectively, available from Analog Devices, Inc., and must be consulted with this user guide when using the ADE9178EVKIT# EV kit board.

## User Guide | EVAL-ADE9178EVKIT#

UG-2189

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Evaluation Kit Contents......................................... | 1 |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| General Description...............................................1 |  |
| Hazardous High Voltage........................................1 |  |
| Evaluation Board Photograph................................3 |  |
| Evaluation Board Hardware...................................4 |  |
| Overview............................................................ | 4 |
| Powering The Evaluation Board.........................4 |  |
| Analog Inputs..................................................... | 4 |
| Setting Up the Evaluation Board as an Energy Meter....................................................5 |  |

## REVISION HISTORY

8 /2024-Revision 0: Initial Version

| Using the Evaluation Board with a Different Host MCU.........................................................5 |
| - |
| Evaluation Board Software....................................6 |
| Overview............................................................ 6 |
| Establishing Connection with the ADE9178EVKIT#..............................................6 |
| Command Line Interface (CLI)...........................6 |
| Accessing Full Software User Guide..................6 |
| Graphical User Interface (GUI) Tool...................7 |
| Bill of Materials (BOM), Schematic, and Layout....8 |

## EVALUATION BOARD PHOTOGRAPH

<!-- image -->

00

Figure 1. ADE9178EVK# EV Kit Board

## EVALUATION BOARD HARDWARE

## OVERVIEW

The ADE9178EVKIT# EV kit board is an all in one evaluation platform that contains four ADE9113 (3-channel sigma delta ADC) devices, one ADE9178 digital signal processor (DSP), and one MAX32670, which is used as the host microcontroller unit (MCU).

## POWERING THE EVALUATION BOARD

The ADE9178EVKIT# EV kit board can be powered in the following three different ways:

- Micro USB port
- Ensure VDD\_USB is connected on jumper P7
- Barrel jack (5 V to 12 V)
- Ensure VDD\_BARREL is connected on jumper P7
- External power supply (5 V to 12 V) to VDD\_EXT test point

VDD\_LED turns on if the board is powered correctly.

Figure 2. Power Jumper P7, Barrel Jack, and Micro USB Port

<!-- image -->

## ANALOG INPUTS

The current and voltage signals are connected to the screw terminal blocks on the ADE9178EVKIT# EV kit board. Figure 3 shows the example for phase A. All analog input signals are filtered using the on-board anti-aliasing filters before the signals are connected to the ADE9113 isolated ADCs. The components used on the board are the recommended values to be used with the ADE9178/ ADE9113.

Figure 3. Example Connection Diagram

<!-- image -->

## Current Channel

The current signal (max 32 A) is connected to the screw terminals on the ADE9178EVKIT# EV kit board (I1P and I1M). The ADE9113 ADC measures the voltage across the on-board 500 µΩ shunt at its I1P and I1M pins. Figure 4 shows the structure of the current channel on phase A. Phase B, C, and N are identical.

E4A, E5A, and E6A are 1.8 kΩ ferrite beads that block high frequency signals. R2A/C2A and R3A/C3A RC networks are the anti-aliasing filters.

Figure 4. Current Channel Circuit

<!-- image -->

## V1 Voltage Channel

Figure 5 shows the phase A, V1 voltage channel signal path on the ADE9178EVKIT# EV kit board. The same signal path is also replicated on the phase B and C channels, therefore, the description in this section applies to the phase B and C channels. There are three 330 kΩ resistors connected in series (R4A, R6A, and R8A), which form an attenuation network with a 1 kΩ resistor, R10A. This setup provides an attenuation ratio of 990:1. If a different attenuation ratio is preferred, then replace the R7A, R8A, and R9A resistors with alternate resistors. The resistors must be chosen such that the maximum signal at the V1P pin is ±0.5 V peak with respect to the AGND pin. Note that ADE91xx has two different full-scale voltages, ±1 V peak-to-peak for fully differential and ±0.5 V peak-to-peak for pseudo differential. The circuit is configured in pseudo differential mode. For more details, refer to the ADE9178 data sheet.

## EVALUATION BOARD HARDWARE

Figure 5. V1 Voltage Channel Circuit

<!-- image -->

## V2 Voltage Channel

This voltage channel is mapped to an auxiliary data-processing path. Test point TP7x (where, x = A, B, C, or D) can be used to apply a voltage signal to the voltage channel. The same signal path is also replicated on the phase B and C channels.

Figure 6. V2 Voltage Channel Circuit

<!-- image -->

## SETTING UP THE EVALUATION BOARD AS AN ENERGY METER

Figure 7 shows a typical setup for the ADE9178/ADE9113 evaluation board. In this example, an energy meter for a 3-phase, 4-wire, wye distribution system is shown. The phase signals are connected to the board through the screw terminals. The on-board shunts measure the current and the line voltages are measured using the attenuation network.

Figure 7. 3-Phase, 4-Wire, Wye Connection Diagram

<!-- image -->

## USING THE EVALUATION BOARD WITH A DIFFERENT HOST MCU

It is possible to manage the ADE9178EVKIT# EV kit board with a different microcontroller mounted on another board. The other microcontroller can be connected through the EMP\_COM header. Simply remove the MAX32670 from the board and connect the new micro to ADE9178 using the EMP\_COM header. Figure 8 shows the pin names.

Figure 8. EMP\_COM Header Pin Names

<!-- image -->

## EVALUATION BOARD SOFTWARE

## OVERVIEW

The ADE9178EVKIT# EV kit board has an on-board MAX32670 microcontroller that is preprogrammed with a CLI tool, which allows access to read/write part registers. A GUI tool provides another way to interact with the board if preferred.

## ESTABLISHING CONNECTION WITH THE ADE9178EVKIT#

There are three ways to establish a UART communications connection with the MAX32670 host MCU on the ADE9178EVKIT# board follows:

1. Connect through the Micro-USB port (VDD\_USB) with an on-board USB UART IC (note that the temperature range of CP2102 is -40°C to +85°C), and do the following steps:
- a. Populate the P3 and P4 jumpers.
- b. A USB-UART driver is required, download the CP210x USB to UART Bridge VCP Drivers and follow the installation instructions. For more details, refer to the Silicon Labs website.
- c. Connect the other end of the Micro-USB cable to the PC.
2. Connect the MAX32625PICO to the SWD header, and do the following steps:
- a. Remove the P3 and P4 jumpers, which disconnects the USB to UART IC from the host MCU.
- b. Connect the MAX32625PICO ribbon cable to the SWD
8. header.
- c. Connect the USB side of the MAX32625PICO to the PC.
3. Connect an external USB to UART dongle to the SER header, and do the following steps:
- a. Remove the P3 and P4 jumpers, which then disconnects the USB to UART IC from the host MCU.
- b. Connect the TX, RX, and GND lines of USB to UART dongle to the relevant pins on the SER header.
- c. Connect the USB side to the PC.

Figure 2 shows the location of the P3 and P4 jumpers. The default recommended way to connect is by using the Micro-USB port.

## COMMAND LINE INTERFACE (CLI)

Once necessary physical connections are established on the board, do the following steps:

1. Open a serial communications program, such as Putty or Tera Term (for more details, refer to the Putty and Tera Term website). The rest of this guide assumes the use of Putty as an example.
2. In the Connection type area, select Serial .
3. In the Serial line box, type or select the COM port name that corresponds to the board. To find the serial line COM port, go to Device Manager on Windows.
4. In the Speed box, enter 115200.
5. Click Open to establish the connection.

Figure 9. Putty Configuration Window

<!-- image -->

Once connection is established, a blank terminal screen appears. If required, hardware reset the board using the EMP\_RESET and HOST\_RESET buttons or press the Enter key to get the CLI prompt to show. Type Help and press the Enter key to bring up a list of all available CLI commands.

Figure 10. CLI Display

<!-- image -->

## ACCESSING FULL SOFTWARE USER GUIDE

For more details on the available CLI commands and how to use them, the software user guide must be consulted. This is available within the CMSIS-PACK file hosted on the ADE9178EVKIT# EV kit product webpage.

Downloading this pack also gives users the ability to reprogram the MAX32670 microcontroller, which is further explained in the software user guide. Do the following steps:

1. Download and install the Keil MDK. For more details, refer to the Arm Developer website. Follow the instructions in the Keil MDK for ARM product installation procedure.
2. Download the CMSIS.pack from the ADE9178EVKIT# EV kit product webpage.
3. Double-click on the Pack . A Keil dialog box appears, which shows the steps to unzip the pack as shown in Figure 11.

## EVALUATION BOARD SOFTWARE

Figure 11. Unzipping CMSIS Pack with Keil Toolchain

<!-- image -->

On Windows operating systems, by default the example pack unzips to the file path location shown in Figure 12.

Figure 12. Default File Path for Unzipped CMSIS Pack Using Keil Toolchain

<!-- image -->

For more details on how to load the ADE9178EVKIT# EV kit Keil and VSCode projects and how to reprogram the host MCU, refer to the software user guide located in the documentation folder.

## GRAPHICAL USER INTERFACE (GUI) TOOL

For the users, who prefer a GUI tool over the CLI, there is one available. Firstly, download the GUI tool from the ADE9178EVKIT# EV kit product webpage. Do the following steps:

1. Install the LabVIEW Runtime 2019 SP1 f3 (64-bit) and NI-VISA Runtime 23.5. For more details, refer to the National Instruments (NI) 1 website.
2. From the downloaded folder with the GUI tool, run the ADE9178EVKIT# SW installer executable (.exe) file.
3. Follow the on-screen instructions to complete the installation.
4. Open the software by navigating to C:\Program Files\ADE9178EVKIT and launch the program ADE9178 EVK . Note that this is the default installation directory.

Figure 13. GUI Installation Window

<!-- image -->

1 NI is now part of Emerson's new Test and Measurement business group.

5. The connection dashboard appears. Select the COM port that corresponds to the board. To find the serial line COM port, go to Device Manager on Windows.
6. Click Connect button to establish connection with the ADE9178EVKIT#. If connection is successful, the LED indicator on the dashboard turns green.

Figure 14. GUI Connection Dashboard

<!-- image -->

For more details on how to use the GUI including how to read/write registers and monitor results, the full GUI user guide must be consulted, which is located within the folder downloaded from the ADE9178EVKIT# EV kit product webpage.

## BILL OF MATERIALS (BOM), SCHEMATIC, AND LAYOUT

To download the BOM, schematic, and layout, refer to the ADE9178EVKIT# EV kit product webpage.

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but  not  limited  to  soldering  or  any  other  activity  that  affects  the  material  content  of  the  Evaluation  Board.  Modifications  to  the  Evaluation  Board  must  comply  with  applicable  law,  including  but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

<!-- image -->