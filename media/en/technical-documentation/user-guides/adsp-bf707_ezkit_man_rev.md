<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-BF707 EZ-KIT Lite ® Evaluation System Manual

Revision 1.0, May 2014 Part Number

82-000707-01

<!-- image -->

## Copyright Information

©2014 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EngineerZone, EZ-Board, and EZ-KIT Lite are registered trademarks of Analog Devices, Inc.

Blackfin+ is a trademark of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-BF707 EZ-KIT Lite is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADSP-BF707 EZ-KIT Lite is in the process of being certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the ' CE ' mark.

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview | ............................................................................ x |
| - | - |
| Purpose of This Manual | ................................................................ xiii |
| Intended Audience | ........................................................................ xiii |
| Manual Contents | ........................................................................... xiv |
| What's New in This Manual | ........................................................... xiv |
| Technical Support | ........................................................................... xv |
| Supported Processors | ....................................................................... xv |
| Supported Tools | ............................................................................. xvi |
| Product Information | ...................................................................... xvi |
| Analog Devices Web Site | .......................................................... xvi |
| EngineerZone | .......................................................................... xvii |
| Notation Conventions ................................................................... | xvii |

## Contents

## USING ADSP-BF707 EZ-KIT LITE

| Package Contents | ......................................................................... 1-2 |
| - | - |
| ADSP-BF707 EZ-Board | ............................................................... 1-3 |
| Default Configuration | .................................................................. 1-3 |
| EZ-KIT Lite Installation | ............................................................... 1-5 |
| EZ-KIT Lite Session Startup | ......................................................... 1-6 |
| Evaluation License | ........................................................................ 1-8 |
| DDR2 Memory ............................................................................ | 1-8 |
| SPI Flash ...................................................................................... | 1-9 |
| Housekeeping ADC .................................................................... | 1-10 |
| UART0 Interface ........................................................................ | 1-10 |
| CAN0 Interface .......................................................................... | 1-10 |
| CAN1 Interface .......................................................................... | 1-11 |
| USB Interface ............................................................................. | 1-11 |
| SD Interface ............................................................................... | 1-12 |
| Debug Interface .......................................................................... | 1-12 |
| Power-On-Self Test ..................................................................... | 1-12 |
| Expansion Interface .................................................................... | 1-13 |
| Power Architecture ..................................................................... | 1-13 |
| Power Measurements .................................................................. | 1-14 |
| Example Programs ...................................................................... | 1-14 |
| Reference Design Information | 1-15 |

## Contents

## ADSP-BF707 EZ-KIT LITE HARDWARE REFERENCE

| System Architecture ...................................................................... | 2-2 |
| - | - |
| Software-Controlled Switches (SoftConfig) | .................................... 2-3 |
| Overview of SoftConfig ........................................................... | 2-3 |
| SoftConfig on the ADSP-BF707 EZ-KIT LITE | ...................... 2-7 |
| Programming SoftConfig Switches | ........................................... 2-8 |
| Push Buttons and Switches .......................................................... | 2-16 |
| Boot Mode Select Switch (SW1) ............................................ | 2-17 |
| Reset Push Button (SW2) ...................................................... | 2-17 |
| GPIO Push Buttons (SW3-4) ................................................ | 2-17 |
| Jumpers ...................................................................................... | 2-18 |
| Power Jumpers (P8-12, P14-18) ............................................. | 2-18 |
| LEDs .......................................................................................... | 2-19 |
| GPIO LEDs (LED3-5) ......................................................... | 2-20 |
| Reset LED (LED6) ................................................................ | 2-20 |
| Power LED (LED2) ............................................................... | 2-20 |
| SYS_FAULT LED (LED1) ..................................................... | 2-20 |
| Connectors ................................................................................. | 2-21 |
| Expansion Interface III Connectors (P1A-C) .......................... | 2-22 |
| Power Connector (P13) ......................................................... | 2-22 |
| USB to UART Connector (P6) .............................................. | 2-22 |
| USB Connector (P5) ............................................................. | 2-23 |
| RF Wireless Connector (J3) ................................................... | 2-23 |
| HADC SMC Connectors (J7, J8, J9) ..................................... | 2-23 |

## Contents

| HADC Connector (JP1) ....................................................... | 2-24 |
| - | - |
| SD Connector (J6) ................................................................ | 2-24 |
| CAN0 Connector (J4) ........................................................... | 2-24 |
| CAN1 Connector (J5) ........................................................... | 2-25 |
| JTAG/SWD/SWO Connector (P3) ....................................... | 2-25 |
| TRACE and JTAG/SWD/SWO Connector (P2) .................... | 2-25 |
| ADSP-BF707 EZ-KIT LITE BILL OF MATERIALS |  |
| ADSP-BF707 EZ-KIT LITE SCHEMATIC |  |

INDEX

## PREFACE

Thank you for purchasing the ADSP-BF707 EZ-KIT Lite ® , Analog Devices, Inc. low-cost evaluation system for the ADSP-BF70x Blackfin® processors.

The ADSP-BF707 processor is a member of the Blackfin family of products. Blackfin processors combine a dual-MAC state-of-the-art signal processing engine, the advantages of a clean, orthogonal RISC-like microprocessor instruction set, and single-instruction, multiple-data (SIMD) multimedia capabilities into a single instruction-set architecture. New enhancements to the Blackfin+™ core add 32-bit MAC and 16-bit complex MAC support, cache enhancements, branch prediction and other instruction set improvements-all while maintaining instruction set compatibility to previous Blackfin products.

The EZ-KIT Lite is shipped with all of the necessary hardware-you can start the evaluation immediately. The package contains the standalone evaluation board, CE-approved power supply, and USB cable. The EZ-KIT Lite version ships with an ICE-1000 emulator, while the EZ-Board® version is supported by the ICE-1000 or ICE-2000 emulator.

Expansion Interface III is provided for connecting a camera or audio extender board.

Traditional mechanical switches for changing the board's factory setup have been removed in favor of I 2 C controlled software switches. The only remaining mechanical switches are the boot mode switch and push buttons.

## Product Overview

The evaluation board is designed to be used in conjunction with the CrossCore® Embedded Studio (CCES) development tools to test capabilities of the ADSP-BF707 Blackfin processors. The CCES development environment aids advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers

## Product Overview

The board features:

- Analog Devices ADSP-BF707 processor
- 184-ball BGA package
- 25 MHz CLKIN core oscillator
- DDR2 memory (DMC0) chip
- 128M x 16-bit (2G bit)
- Micron MT47H128M16
- Quad SPI Flash (SPI2)
- 32M bit serial flash memory
- Winbond W25Q32

- RF Wireless
- 4 x 2 connector
- 0.05' socket
- Universal Asynchronous Receiver/Transmitter (UART0)
- FTDI FT232RQ USB to UART converter
- USB Mini B connector
- Controller Area Network (CAN) interfaces
- CAN0-NXP TJA1041 transceiver and RJ11 connector
- CAN1-NXP TJA1041 transceiver and RJ11 connector
- USB0 interface
- Micro AB connector
- HADC
- VIN0 RTC battery through jumper
- VIN1 timer through RC
- VIN2 0.1' header
- VIN3 0.1' header
- RTC
- 16MM coin connector
- 3V 125 mAh Li-ion
- CR1632

## Product Overview

- RESET controller
- Analog Devices ADM6315 microprocessor supervisory circuits
- Debug (JTAG/SWD/TRACE) interface
- JTAG/SWD/SWO 10-pin 0.05' header for use with ADI emulators
- TRACE/JTAG/SWD 38-pin Mictor header
- Power measurement
- INA3221 to measure 3V, VDD\_INT and VDD\_EXT
- INA230 to measure VDD\_DMC0
- LEDs
- Six LEDs: one power (green), one board reset (red), one SYS\_FAULT (red), and three general-purpose (amber)
- Push buttons
- Three push buttons: one reset and two IRQ/Flag
- Expansion Interface III connectors (EI3)
- SMC0
- PPI
- SPORT
- SPI
- UART
- TWI
- TMR

- GPIOs
- PWR\_IN
- GND/3.3V output
- External power supply
- CE compliant
- 5V @ 3.6 Amps
- Other features
- SD/MMC memory connector
- Boot mode switch
- 0.05-ohm resistors for processor current measurement

For information about the hardware components of the EZ-KIT Lite, refer to ADSP-BF707 EZ-KIT Lite Bill Of Materials.

## Purpose of This Manual

The ADSP-BF707 EZ-KIT Lite Evaluation System Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the ADSP-BF707 EZ-KIT Lite. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts (such as the ADSP-BF70x Blackfin+ Processor Hardware Reference and the ADSP-BF70x Blackfin+ Processor Programming Reference ) that describe your target architecture.

Programmers who are unfamiliar with CrossCore Embedded Studio should refer to the CCES online help.

## Manual Contents

The manual consists of:

- Chapter 1, Using ADSP-BF707 EZ-KIT Lite Describes EZ-KIT Lite functionality from a programmer's perspective and provides a simplified memory map of the processor.
- Chapter 2, ADSP-BF707 EZ-KIT Lite Hardware Reference Provides information about the EZ-KIT Lite hardware components.
- Appendix A, ADSP-BF707 EZ-KIT Lite Bill Of Materials Provides a list of hardware components used to manufacture the EZ-KIT Lite board.
- Appendix B, ADSP-BF707 EZ-KIT Lite Schematic Lists the resources for board-level debugging.

## What's New in This Manual

This is the first revision (Revision 1.0) of the ADSP-BF707 EZ-KIT Lite Evaluation System Manual .

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
- Contact your Analog Devices sales office or authorized distributor. Locate one at: www.analog.com/adi-sales
- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Processors

This evaluation system supports Analog Devices ADSP-BF707 Blackfin processors.

## Supported Tools

Information on supported tools for the ADSP-BF707 EZ-KIT Lite and the ADSP-BF70x family of Blackfin processors is available at:

http://www.analog.com/BF707EZKit

## Product Information

Product information can be obtained from the Analog Devices Web site and the online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog.com (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Notation Conventions

Text conventions used in this manual are identified and described as follows.

| Example | Description |
| - | - |
| File > Close | Titles in reference sections indicate the location of an item within the CCES environment's menu system (for example, the Close command appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delim- ited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |

## Notation Conventions

<!-- image -->

<!-- image -->

<!-- image -->

| Example | Description |
| - | - |
| . SECTION | Commands, directives, keywords, and feature names are in text with letter gothic font. |
| filename | Non-keyword placeholders appear in text with italic style format. |
|  | Note: For correct operation, ... A Note provides supplementary information on a related topic. In the online version of this book, the word Note appears instead of this symbol. |
|  | Caution: Incorrect device operation may result if ... Caution: Device damage may result if ... A Caution identifies conditions or inappropriate usage of the product that could lead to undesirable results or product damage. In the online version of this book, the word Caution appears instead of this symbol. |
|  | Warning: Injury to device users may result if ... A Warning identifies conditions or inappropriate usage of the product that could lead to conditions that are potentially hazardous for the devices users. In the online version of this book, the word Warning appears instead of this symbol. |

## 1 USING ADSP-BF707 EZ-KIT LITE

This chapter provides information to assist you with development of programs for the ADSP-BF707 EZ-KIT Lite evaluation system.

The following topics are covered.

- Package Contents
- ADSP-BF707 EZ-Board
- Default Configuration
- EZ-KIT Lite Installation
- EZ-KIT Lite Session Startup
- Evaluation License
- DDR2 Memory
- SPI Flash
- Housekeeping ADC
- UART0 Interface
- CAN0 Interface
- CAN1 Interface
- USB Interface
- SD Interface

## Package Contents

- Debug Interface
- Power-On-Self Test
- Expansion Interface
- Power Architecture
- Power Measurements
- Example Programs
- Reference Design Information

## Package Contents

Your ADSP-BF707 EZ-KIT Lite package contains the following items.

- ADSP-BF707 EZ-Board
- Universal 5V DC power
- USB A to micro B cable
- USB micro A to A receptacle cable
- ICE-1000 (only in the EZ-LIT Lite version)
- Standoffs and screws in a bag
- Release note
- 2GB SD card

Contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc. if any item is missing.

## ADSP-BF707 EZ-Board

The ADSP-BF707 EZ-KIT Lite is shipped with an ICE-1000 emulator. When the product is not shipped with the emulator, it is referred to as the ADSP-BF707 EZ-Board.

<!-- image -->



The EZ-Board requires an ICE-1000 or ICE-2000 emulator.

## Default Configuration

The ADSP-BF707 EZ-KIT Lite board is designed to run as a standalone unit.

When removing the EZ-KIT Lite board from the package, handle the board carefully to avoid the discharge of static electricity, which can damage some components.

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

## Default Configuration

Figure 1-1 shows the default jumper settings and boot mode switch used in installation. Confirm that your board is in the default configuration before using the board.

Figure 1-1. Default EZ-KIT Lite Hardware Setup

<!-- image -->

## EZ-KIT Lite Installation

It is assumed that the CrossCore Embedded Studio software is installed and running on your PC.

Follow these instructions to ensure correct operation of the product software and hardware.

Step 1: Connecting an emulator to the EZ-KIT Lite.

1. Plug one side of the included USB cable into the USB connector of the emulator. Plug the other side into a USB port of the PC.
2. The status LED (labeled STATUS ) should light up green if the connection with the PC is working and the appropriate Windows driver is installed. Please refer to the appropriate emulator manual if the status LED does not turn on.
3. Attach the emulator header ( J2 on the bottom of the ICE-1000 to the P3 connector on the EZ-KIT Lite.

Step 2: Attach the provided cord and appropriate plug to the 5V power adaptor.

1. Plug the jack-end of the assembled power adaptor into the power connector P13 (labeled 5V ) on the EZ-KIT Lite.
2. Plug the other side of the power adaptor into a power outlet. The power LED (labeled PWR ) lights green when power is applied to the board.

## EZ-KIT Lite Session Startup

It is assumed that the CrossCore Embedded Studio software is installed and running on your PC.

<!-- image -->



Note: If you connect the board or emulator first (before installing CCES) to the PC, the Windows driver wizard may not find the board drivers.

1. Navigate to the CCES environment via the Start menu.

Note that CCES is not connected to the target board.

2. Use the Debug Configurations wizard to connect to the EZ-KIT Lite board.

If a debug configuration exists already, select the appropriate configuration and click Debug . Go to step 8.

To create a debug configuration, do one of the following:

- Click the down arrow next to the bug icon , select Debug Configurations
- Choose Run &gt; Debug Configurations .

The Debug Configuration dialog box appears.

3. Select CrossCore Embedded Studio Application and click (New launch configuration) .

<!-- image -->

The Select Processor page of the Session Wizard appears.

4. Ensure Blackfin is selected in Processor family . In Processor type , select ADSP-BF707 . Click Next .

The Select Connection Type page of the Session Wizard appears.

5. Select Emulator and click Next .

The Select Platform page of the Session Wizard appears.

6. Choose the type of emulator that is connected to the EZ-KIT Lite.
7. Click Finish to close the wizard.

The new debug configuration is created and added to the Debug Configurations list.

8. In the Name edit box, users can select an appropriate name to describe the configuration, otherwise a default name is provided.
9. In the Program(s) to load section, choose the program to load (if the appropriate program is not already populated) when connecting to the board. If not loading any program upon connection to the target, do not make any changes.
3.  While connected to the target, there is no way to choose a program to download. To load a program once connected, terminate the session and then load the new program.
4.  To delete a configuration, go to the Debug Configurations dialog box and select the configuration to delete. Click and choose Yes when asked if you wish to delete the selected launch configuration. Then Close the dialog box.
5.  To disconnect from the target board, click the terminate button or choose Run &gt; Terminate .

<!-- image -->

<!-- image -->

To delete a session, choose Target &gt; Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

<!-- image -->

-  The default configurations that show up in the CCES Debug Configurations wizard are for JTAG mode debugging only. To use SWD mode, a new platform will need to be created using the Target Configurator.

## Evaluation License

When starting CCES for the first time, you will be prompted to install either a 90-day evaluation license or a permanent, full license. To automatically install an unrestricted 90-day evaluation license, select 'I do not have a serial number and would like to evaluate the product'. If the evaluation license is installed but not activated, it allows 10 days of unrestricted use and then becomes disabled. The license can be re-enabled by activation. Once activated, the evaluation license offers 90 days of unrestricted use and then becomes permanently disabled.

An evaluation license can be upgraded to a full license. Licenses can be purchased from:

- Analog Devices directly. Call (800) 262-5645 or 781-937-2384 or
- go to:

http://www.analog.com/buyonline .

- Analog Devices, Inc. local sales office or authorized distributor. To locate one, go to:

www.analog.com/adi-sales .

The EZ-KIT Lite hardware must be connected and powered up to use CCES with a valid evaluation or full license.

<!-- image -->

## DDR2 Memory

The ADSP-BF707 processor connects to a 2Gb Micron MT47H128M16 chip through the Double Data Rate Synchronous Dynamic Random-Access Memory (DDR2 SDRAM) controller. The DDR2 memory controller on the processor and the DDR2 memory chip are powered by the on-board 1.8V regulator. Data is transferred between the processor and DDR2 on both the rising and falling edges of the DDR2 clock. The DDR2 controller on the processor can operate at a maximum clock frequency of 200 MHz.

With a CCES session running and connected to the EZ-KIT Lite via an emulator, the DDR2 registers are configured automatically each time the processor is reset through a soft reset using CCES. The values are used whenever DDR2 is accessed through the debugger (for example, when viewing memory or loading a program).

To disable the automatic setting of the DDR2 registers, select Target Options from the Session menu in CCES and uncheck Use XML reset values .

An example program is included in the EZ-KIT Lite installation directory to demonstrate how to set up and access the DDR2 interface. For more information on how to initialize the registers after a reset, refer to the hardware reference manual.

## SPI Flash

The ADSP-BF707 processor has three SPI interfaces: SPI0, SPI1, and SPI2. SPI2 is connected to a Winbond W25Q32BC 32 Mb serial flash memory with dual and quad SPI support. This flash is used for booting and scratchpad space.

Quad mode is enabled by default. The processor flag signals, PB\_15 (SPI2\_SEL1) , PB\_13 (SPI2\_D2) , and PB\_14 (SPI2\_D3) are connected by default and can be disconnected by using SoftConfig. Refer to Software-Controlled Switches (SoftConfig) for more information.

For more information, refer to the SPI flash example in the POST, which is included in the ADSP-BF707 Board Support Package.

## Housekeeping ADC

The ADSP-BF707 processor provides four housekeeping ADC inputs: HADC0\_VIN0 through HADC\_VIN3 . The EZ-KIT Lite connects HADC0\_VIN0 to pin 2 of a four position 0.1' header ( JP1 ). JP1 has VDD\_RTC voltage domain on pin 1, allowing a jumper to connect the voltage back to the processor. Pin 4 of JP1 connects through an RC timer to HADC0\_VIN1 .

HADC\_VIN2 and HADC\_VIN3 are connected to SMC connectors ( J7 and J8 ). Refer to ADSP-BF707 EZ-KIT Lite Schematic for more information.

## UART0 Interface

The ADSP-BF707 processor has two built-in universal asynchronous transmitters (UARTs). UART0 is connected to an FTDI, FT232RQ, USB to UART converter IC ( U45 ).

The UART functionality is connected by default through SoftConfig. Refer to Software-Controlled Switches (SoftConfig) for more information.

For more information, refer to the UART0 example in the POST, which is included in the ADSP-BF707 Board Support Package.

## CAN0 Interface

The Controller Area Network 0 ( CAN0 ) interface of the EZ-KIT Lite is connected to the NXP TJA1041 CAN transceiver ( U46 ). The transceiver is attached to the CAN0 port of the ADSP-BF707processor via an RJ-11 connector ( J4 ). See CAN0 Connector (J4).

The CAN0 transmit, receive, and error signals are connected through the SoftConfig switches and disabled by default. CAN0\_EN is enabled by default and CAN0\_STB is disabled. See Software-Controlled Switches (SoftConfig).

For more information, refer to the CAN0 example in the POST, which is included in the ADSP-BF707 Board Support Package.

## CAN1 Interface

The Controller Area Network 1 ( CAN1 ) interface of the EZ-KIT Lite is connected to the NXP TJA1041 CAN transceiver ( U47 ). The transceiver is attached to the CAN1 port of the ADSP-BF707 processor via an RJ-11 connector ( J5 ). See CAN1 Connector (J5).

The CAN1 transmit and receive signals are connected through the SoftConfig switches and enabled by default. CAN1\_EN is enabled by default. CAN1\_ERR\_EN (error) and CAN1\_STB are disabled. See Software-Controlled Switches (SoftConfig).

For more information, refer to the CAN1 example in the POST, which is included in the ADSP-BF707 Board Support Package.

## USB Interface

The ADSP-BF707 processor has an integrated USB PHY; the EZ-KIT Lite provides a micro AB connector. The board supports USB high speed mode.

The board supplies a maximum of 5V at 500 mA to a peripheral device by enabling the FET switch ( U40 ). The USB controller controls the FET switch through the USB0\_VBC signal.

To learn about the processor's device and host modes, refer to the USB example in the POST, which is included in the ADSP-BF707 Board Support Package. For more information, refer to the hardware reference manual.

## SD Interface

The ADSP-BF707 processor has a secure digital (SD) interface that consists of a clock pin, command pin, card detect pin, and an 8-bit data bus. SoftConfig controls the connection of the card detect pin ( PA\_08 ) and a GPIO pin used for write protect ( PB\_07 ). Refer to Software-Controlled Switches (SoftConfig) and SD Connector (J6) for more details.

An example program is included in the ADSP-BF707 Board Support Package.

## Debug Interface

The EZ-KIT Lite provides a JTAG/SWD/SWO connection via connector ( P3 ), which is a 0.05' pitch header. An 8-bit trace connection also is available via connector ( P2 ), although this is not supported at this time. See JTAG/SWD/SWO Connector (P3) and TRACE and JTAG/SWD/SWO Connector (P2) for more information.

## Power-On-Self Test

The Power-On-Self-Test Program (POST) tests all EZ-KIT Lite peripherals and validates functionality as well as connectivity to the processor. Once assembled, each EZ-KIT Lite is fully tested for an extended period of time with POST. All EZ-KIT Lite boards are shipped with POST preloaded into flash memory. The POST is executed by resetting the board and pressing the proper push button(s). The POST also can be used as a reference for a custom software design or hardware troubleshooting.

Note that the source code for the POST program is included in the ADSP-BF707 Board Support Package along with the readme.txt file that describes how the board is configured to run POST.

## Expansion Interface

The expansion interface allows a custom-design daughter board to be tested across various hardware platforms that have the same expansion interface.

The Expansion Interface III (EI3) implemented on the ADSP-BF707 EZ-KIT Lite consists of three connectors: P1A, P1B, and P1C. The connectors contain a majority of the processor's signals. For pinout information, go to ADSP-BF707 EZ-KIT Lite Schematic.

Limits to current and interface speed must be taken into consideration when using the expansion interface. Current for extenders connected to the EI3 connectors can be sourced from the EZ-KIT Lite; therefore, the current should be limited to 250 mA for 5V, and 300 mA from the 3.3V planes. If more current is required, a separate power connector and a regulator must be designed on the daughter card. Additional circuitry implemented on extender cards can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## Power Architecture

The ADSP-BF707 EZ-KIT Lite has three primary voltage domains: 3.3V, 1.1V, and 1.8V. The power input is a 5V wall adaptor.

The Analog Devices ADP5024 controller provides all three voltage levels, 3.3V for the VDD\_EXT signal and the 3.3V power requirements of the board, the VDD\_INT signal (1.1V), as well as the VDD\_DMC0 signal (1.8V).

The voltage levels can be measured using INA3221 IC ( U48 ) for 3.3V, VDD\_INT , and VDD\_EXT . Current consumption of the power rail could be measured with this same device when the corresponding jumper is removed. See Power Measurements for more information. The voltage level of VDD\_DMC0 can be measured by using the INA230 IC ( U31 ) and the current consumption of the domain, if the jumper is removed. See Power Measurements section for more information A FET switch ( U40 ) controls the 5V to the USB devices over the USB0\_VBUS signal.

## Power Measurements

Locations are provided for measuring the current draw from various power planes. Precision 0.05 ohm shunt resistors are available on the VDD\_EXT , VDD\_INT , USB0\_VBUS , and 3.3V and voltage domains. For current draw, the jumper is removed, voltage across the resistor can be measured using an oscilloscope, and the value of the resistor can be measured using a precision multi-meter. Once voltage and resistance are measured, the current can be calculated by dividing the voltage by the resistance. For the highest accuracy, a differential probe should be used for measuring the voltage across the resistor.

There are also ICs ( U48 and U31 ) that can be used to measure the current consumption of each power rail in software when the jumper is removed. For more information, refer to Power Jumpers (P8-12, P14-18).

## Example Programs

Example programs are provided with the ADSP-BF707 Board Support Package to demonstrate various capabilities of the product. The programs can be found in the ADSP-BF707\_EZ-Board-Rel1.0.0\examples folder. The number after the 'Rel' could be higher for newer versions. Refer to a readme file provided with each example for more information.

## Reference Design Information

A reference design info package is available for download on the Analog Devices Web site. The package provides information on the design, layout, fabrication, and assembly of the EZ-KIT Lite.

The information can be found at:

http://www.analog.com/BF707EZKit

## 2 ADSP-BF707 EZ-KIT LITE HARDWARE REFERENCE

This chapter describes the hardware design of the ADSP-BF707 EZ-KIT Lite board.

The following topics are covered.

Describes the board's configuration and explains how the board

- System Architecture components interface with the processor.
- Software-Controlled Switches (SoftConfig) Lists and describes the processor signals routed through the software-controlled switches.
- Push Buttons and Switches Shows the locations and describes the push buttons and switches.
- Jumpers Shows the locations and describes the configuration jumpers.
- LEDs

Shows the locations and describes the LEDs.

- Connectors

Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Lite board (Figure 2-1).

Figure 2-1. EZ-KIT Lite Block Diagram

<!-- image -->

This EZ-KIT Lite is designed to demonstrate the ADSP-BF707 processor's capabilities. The ADSP-BF707 EZ-KIT Lite has a 25 MHz input clock and runs at 400 MHz internally.

USB circuitry and a micro USB AB connector are provided for connecting to the EZ-KIT Lite as a host or a device. The frequency for the USB circuit is generated by an external 24 MHz oscillator.

User I/O to the processor is provided in the form of two user push buttons and three LEDs. The software-controlled switches (SoftConfig) facilitate the switch multi-functionality by disconnecting the push buttons from their associated processor pins and reusing the pins elsewhere on the board. See ADSP-BF707 EZ-KIT Lite Schematic for more information.

## Software-Controlled Switches (SoftConfig)

On the ADSP-BF707 EZ-KIT Lite, most of the traditional mechanical switches have been replaced by I 2 C software-controlled switches. The remaining mechanical switches are provided for the boot mode and push buttons. Reference any SoftConfig*.c file found in the installation directory for an example of how to set up the SoftConfig feature of the ADSP-BF707 EZ-KIT Lite through software.

The SoftConfig section of this manual serves as a reference to any user that intends to modify an existing software example. If software provided from ADI is used, there should be little need to reference this section.

<!-- image -->

Care should be taken when changing SoftConfig settings not to create a conflict with interfaces. This is especially true when connecting extender cards.

## Overview of SoftConfig

In order to further clarify the use of electronic single FET switches and multi-channel bus switches, an example of each is illustrated and compared to a traditional mechanical switching solution. This is a generic example that uses the same FET and bus switch components that are on the EZ-KIT Lite.

After this generic discussion there is a detailed explanation of the SoftConfig interface specific to the ADSP-BF707 EZ-KIT Lite.

Figure 2-2 shows two individual FET switches (Pericom PI3A125CEX) with reference designators UA and UB. Net names ENABLE\_A and ENABLE\_B control UA and UB. The default FET switch enable settings in this example are controlled by resistors RA and RB which pull the enable pin 1 of UA and UB to ground (low). In a real example, these enable signals are controlled by the Microchip IO expander. The default pull-down resistors connects the signals EXAMPLE\_SIGNAL\_A and EXAMPLE\_SIGNAL\_B and also connects signals EXAMPLE\_SIGNAL\_C and EXAMPLE\_SIGNAL\_D . To disconnect EXAMPLE\_SIGNAL\_A from EXAMPLE\_SIGNAL\_B , the Microchip IO expander is used to change ENABLE\_A to a logic 1 through software that interfaces with the Microchip. The same procedure for ENABLE\_B would disconnect EXAM-PLE\_SIGNAL\_C from EXAMPLE\_SIGNAL\_D .

Figure 2-2. Example of Individual FET Switches

<!-- image -->

Figure 2-3 shows the equivalent circuit to Figure 2-2 but utilizes mechanical switches that are in the same package. Notice the default is shown by black boxes located closer to the ON label of the switches. In order to disconnect these switches, physically move the switch to the OFF position.

Figure 2-3. Example of Mechanical Switch Equivalent to Figure 2-2

<!-- image -->

Figure 2-4 shows a bus switch example, reference designator UC (Pericom PI3LVD512ZHE), selecting between lettered functionality and numbered functionality. The signals on the left side are multiplexed signals with naming convention letter\_number . The right side of the circuit shows the signals separated into letter and number, with the number on the lower group (eg. 0B1 ) and the letter on the upper group (eg. 0B2 ). The default setting is controlled by the signal CONTROL\_LETTER\_NUMBER which is pulled low. This selects the number signals on the right to be connected to the multiplexed signals on the left by default. In this example, the Microchip IO expander is not shown but controls the signal CONTROL\_LETTER\_NUMBER and allows the user to change the selection through software.

Figure 2-5 shows the equivalent circuit to Figure 2-4 but utilizes mechanical switches. Notice the default for reference designators SWC and SWD is illustrated by black boxes located closer to the ON label of the switches to enable the number signals by default. Also notice the default setting for reference designators SWE and SWF is OFF . In order to connect the letters instead of the numbers, the user physically changes all switches on SWC and SWD to the OFF position and all switches on SWE and SEF to the ON position.

Figure 2-4. Example of Bus Switch

<!-- image -->

Figure 2-5. Example of Mechanical Switch Equivalent to Figure 2-4

<!-- image -->

## SoftConfig on the ADSP-BF707 EZ-KIT LITE

Two Microchip MCP23017 GPIO expanders provide control for individual electronic switches. The TWI0 interface of the processor communicates with the Microchip devices.There are individual switches with default settings that enable basic board functionality.

Table 2-1 lists the ADSP-BF707 processor and EZ-KIT Lite interfaces that are available by default. Note that only interfaces affected by software switches are listed in Table 2-1.

## Software-Controlled Switches (SoftConfig)

Table 2-1. Default ADSP-BF707 Processor Interface Availability

| Interface | Availability by Default |
| - | - |
| UART0 | USB to UART conversion through U45 (FTDI FT232RQ) with flow control |
| CAN0 | Transmit/receive disabled |
| CAN1 | Enabled |
| Push buttons | Enabled |
| LEDs | Enabled |

## Programming SoftConfig Switches

On the ADSP-BF707 EZ-KIT Lite, two Microchip MCP23017 devices exist. Each of these devices have the following programming characteristics:

- Each switch has two programmable GPIO registers.
- Each GPIO register controls eight signals (software switches).
- By default, the Microchip MCP23017 GPIO signals function as input signals.

| GPIO Register | Register Address |
| - | - |
| GPIOA | 0x12 |
| GPIOB | 0x13 |

The signals must be programmed as output signals to override their default values. The following tables (Table 2-2 and Table 2-3) show the Microchip register addresses and the values that must be written to them to program the signals as output signals.

Table 2-2. IODIR for Hardware Address 0x41

| IODIR Register | IODIR Register Address | Value to be Written to Program Signals as Outputs |
| - | - | - |
| IODIRA | 0x00 | 0x40 |
| IODIRB | 0x01 | 0x03 |

Table 2-3. IODIR for Hardware Address 0x42

| IODIR Register | IODIR Register Address | Value to be Written to Program Signals as Outputs |
| - | - | - |
| IODIRA | 0x00 | 0x80 |
| IODIRB | 0x01 | 0x83 |

Each of the examples in the ADSP-BF707 Board Support Package include source files that program the soft switches, even if the default settings are being used. The README for each example identifies only the signals that are being changed from their default values. The code that programs the soft switches is located in the SoftConfig\_BF707.c file, with a version number suffix, in each example.

The following tables (Table 2-4 and Table 2-5) outline the default values for each of the two Microchip MCP23017 devices.

Table 2-4. I 2 C Hardware Address 0x41

| GPIO | MCP23017 Register Address | Default Value |
| - | - | - |
| GPIOA | 0x12 | 0xF8 |
| GPIOB | 0x13 | 0xFF |

## Software-Controlled Switches (SoftConfig)

Table 2-5. I 2 C Hardware Address 0x42

| GPIO | MCP23017 Register Address | Default Value |
| - | - | - |
| GPIOA | 0x12 | 0x85 |
| GPIOB | 0x13 | 0x83 |

The ADSP-BF707 EZ-KIT Lite Schematic shows how the two Microchip GPIO expanders are connected to the board's ICs.

Table 2-6 and Table 2-7 show the output signals of the Microchip GPIO expander ( U39 ), with a TWI address of 0100 001X, where X represents the read or write bit. The signals that control an individual FET have an entry under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled. The Microchip ( U39 ) is controlling the enable signal of a FET switch. Also note that if a particular functionality of the processor signal is being used, it will be in bold font under the Processor Signal column.

Table 2-6. Output Signals of Microchip GPIO Expander (U39 Port A)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | SPIFLASH_CS_EN | SPI flash CS | U3 | PB_15/ SPI2_SEL1 / TRACE0_D00/ SMC0_D15/SPI2_SS | U33 | Low |
| 1 | SPIFLASH_D2_EN | SPI flash D2 | U4 | PB_13/ SPI2_D2 / UART1_RTS/ TRACE0_D02/ SMC0_D13 | U33 | Low |
| 2 | SPIFLASH_D3_EN | SPI flash D3 | U5 | PB_14/ SPI2_D3 / UART1_CTS/ TRACE0_D01/ SMC0_D14 | U33 | Low |
| 3 | RF_SPI2_SEL1_EN | RF wireless SPI chip select | U28 | PB_15/ SPI2_SEL1 / TRACE0_D00/ SMC0_D15/SPI2_SS | J3 | High |

## ADSP-BF707 EZ-KIT Lite Hardware Reference

Table 2-6. Output Signals of Microchip GPIO Expander (U39 Port A) (Cont'd)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 4 | SD_CD_EN | MSIO card detect | U26 | PA_08/EPPI0_D11/ MSI0_CD /SPT1_ACLK/ SMC0_A01 | J6 | High |
| 5 | SD_WP_EN | GPIO SD card write protect | U27 | PB_07 /EPPI0_D00/ SPT0_BD1/SPI0_D3/ SMC0_D00/SYS_WAKE0 | J6 | High |
| 6 | Not Used |  |  |  |  |  |
| 7 | RF_SPI2_SEL2_EN | RF wireless SPI chip select | U29 | PB_08/UART0_TX/ EP-PI0_D16/ SPI2_SEL2 / SMC0_D08/SYS_WAKE1 | J3 | High |

Table 2-7. Output Signals of Microchip GPIO Expander (U39 Port B)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | Not Used |  |  |  |  |  |
| 1 | Not Used |  |  |  |  |  |
| 2 | CAN0_EN | Enables CAN0 |  |  | U46 | High |
| 3 | CAN0_STB | Puts CAN IC in standby |  |  | U46 | High |
| 4 | CAN1_EN | Enables CAN1 |  |  | U47 | High |
| 5 | CAN1_STB | Puts CAN IC in standby |  |  | U47 | High |

## Software-Controlled Switches (SoftConfig)

Table 2-7. Output Signals of Microchip GPIO Expander (U39 Port B) (Cont'd)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 6 | CAN0_ERR_EN | Connects CAN error sig- nal to processor | U6 | PB_02 / EPPI0_D05/ SPT1_BD0/ SPI0_MOSI/ SMC0_D05 | U46 | High |
| 7 | CAN1_ERR_EN | Connects CAN error sig- nal to processor | U9 | PB_03 / EPPI0_D04/ SPT1_BD1/ SPI0_D2/ SMC0_D04 | U47 | High |

Table 2-8 and Table 2-9 show the output signals of the Microchip GPIO expander ( U38 ), with a TWI address of 0100 010X, where X represents the read or write bit. The signals that control an individual FET have an entry under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled. Note that some of the Microchip ( U38 ) output signals are connected directly to components on the board. However, in most cases, the Microchip ( U38 ) is controlling the enable signal of a FET switch. Also note that if a particular functionality of the processor signal is being used, it will be in bold font under the Processor Signal column.

## ADSP-BF707 EZ-KIT Lite Hardware Reference

Table 2-8. Output Signals of Microchip GPIO Expander (U38 Port A)

| Bit | Signal Name | Description | FET/ SWITCH | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | CAN0_TX_EN | Enables CAN0 TX | U10 | PC_03/UART0_CTS/ CAN0_TX / EPPI0_D12/ SMC0_A11/TM0_ACI0 | U46 | High |
| 1 | CAN1_TX_EN | Enables CAN1 TX | U7 | PA_13/EPPI0_FS2/ CAN1_TX /SMC0_ARE/ CNT0_ZM | U47 | Low |
| 2 | CAN0_RX_EN | Enables CAN0 RX | U11 | PC_02/UART0_RTS/ CAN0_RX / EPPI0_D13/ SMC0_A10/ TM0_ACI5/ SYS_WAKE3 | U46 | High |
| 3 | CAN1_RX_EN | Enables CAN1 RX | U8 | PA_12/EPPI0_FS1/ CAN1_RX /SMC0_AOE/ TM0_ACI6/ SYS_WAKE4 | U47 | Low |
| 4 | UART0_EN | Enables UART0 | U12/U13 | PB_09/ UART0_RX / EPPI0_D17/ SPI2_SEL3/ SMC0_D09/ TM0_ACI3 and PB_08/ UART0_TX / EPPI0_D16/ SPI2_SEL2/ SMC0_D08/ SYS_WAKE1 | U45 | Low |
| 5 | UART0RTS_EN | Enables UART0 RTS | U51 | PC_02/ UART0_RTS / CAN0_RX/ EPPI0_D13/ SMC0_A10/ TM0_ACI5/ SYS_WAKE3 | U45 | Low |

## Software-Controlled Switches (SoftConfig)

Table 2-8. Output Signals of Microchip GPIO Expander (U38 Port A) (Cont'd)

| Bit | Signal Name | Description | FET/ SWITCH | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 6 | UART0CTS_EN | Enables UART0 CTS | U50 | PC_03/ UART0_CTS / CAN0_TX/ EPPI0_D12/ SMC0_A11/TM0_ACI0 | U45 | Low |
| 7 | Not Used |  |  |  |  |  |

Table 2-9. Output Signals of Microchip GPIO Expander (U38 Port B)

| Bit | Signal Name | Description | FET/ SWITCH | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | Not Used |  |  |  |  |  |
| 1 | Not Used |  |  |  |  |  |
| 2 | LED1_GPIO1_EN | Enables LED1 | U23 | PA_00 /SPI1_CLK/ TRACE0_D07/ SMC0_ABE0 | U2 | Low |
| 3 | LED2_GPIO2_EN | Enables LED2 | U24 | PA_01 / SPI1_MISO/ TRACE0_D06/ SMC0_ABE1 | U2 | Low |
| 4 | LED3_GPIO3_EN | Enables LED3 | U25 | PB_01 / EPPI0_D06/ SPT1_BFS/ SPI0_MI-SO/ SMC0_D06/ TM0_ACI1 | U2 | Low |
| 5 | PUSHBUTTON1_EN | Enables push button 1 | U21 | PA_02 / SPI1_MOSI/ TRACE0_D05/ SMC0_AMS1 | SW4 | Low |

Table 2-9. Output Signals of Microchip GPIO Expander (U38 Port B) (Cont'd)

| Bit | Signal Name | Description | FET/ SWITCH | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 6 | PUSHBUTTON2_EN | Enables push button 2 | U22 | PB_07 / EPPI0_D00/ SPT0_BD1/ SPI0_D3/ SMC0_D00/ SYS_WAKE0 | SW3 | Low |
| 7 | Not Used |  |  |  |  |  |

## Push Buttons and Switches

This section describes operation of the push buttons and switches. The push button and switch locations are shown in Figure 2-6.

Figure 2-6. Push Button and Boot Mode Switch Locations

<!-- image -->

## Boot Mode Select Switch (SW1)

The rotary switch ( SW1 ) determines the boot mode of the processor. Table 2-10 shows the available boot mode settings. By default, the ADSP-BF707 processor boots from the internal SPI flash memory.

Table 2-10. Boot Mode Select Switch (SW1)

| SW1 Position | Processor Boot Mode |
| - | - |
| 0 | No Boot - Idle |
| 1 | SPI master boot (SP12). Default boot mode. |
| 2 | SPI slave boot (SPI2) |
| 3 | UART boot (UART0) |

## Reset Push Button (SW2)

The reset push button ( SW2 ) resets the following ICs: processor ( U1 ), GPIO extender ( U39 ), and GPIO extender ( U38 ). The reset also is connected to the expansion interface via the SYS\_HWRST signal.

## GPIO Push Buttons (SW3-4)

The GPIO push buttons ( SW3 and SW4 ) are connected to the processor's signals PA\_02/SPI1\_MOSI/TRACE0\_D05/SMC0\_AMS1 and PB\_07/EPPI0\_D00/ SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0 , respectively. The signals are connected by default. A monostable pulse generator (one-shot, U49 ) on push button 2 shortens the wake pulse, allowing the processor to return to low power mode sooner.

## Jumpers

This section describes functionality of the configuration jumpers. Figure 2-7 shows the jumper locations.

Figure 2-7. Jumper Locations

<!-- image -->

## Power Jumpers (P8-12, P14-18)

Remove jumpers listed in Table 2-11 to measure the respective voltage across the adjacent sense resistor.

Table 2-11. Power Jumpers

| Power Jumper | Resistor |
| - | - |
| P8 | VDD_INT |
| P9 | 3.3V |
| P10 | VDD_EXT |
| P11 | USB0_VBUS |

Table 2-11. Power Jumpers (Cont'd)

| Power Jumper | Resistor |
| - | - |
| P12 | VDD_DMC0 |
| P14 | VDD_HADC |
| P15 | VDD_OTP |
| P16 | VDD_USB |
| P17 | VDD_RTC |
| P18 | HADC_VREFP (no sense resistor, remove to supply HADC_VREFP through J9 ) |

## LEDs

This section describes the on-board LEDs. Figure 2-8 shows the LED locations.

Figure 2-8. LED Locations

<!-- image -->

## GPIO LEDs (LED3-5)

Three LEDs are connected to the general-purpose I/O pins of the processor (see Table 2-12). The LEDs are active high and are ON (amber) by writing a 1 to the correct processor signal.

Table 2-12. GPIO LEDs

| LED Reference Designator | Processor Programmable Flag Pin |
| - | - |
| LED3 | PA_00 |
| LED4 | PA_01 |
| LED5 | PB_01 |

## Reset LED (LED6)

When LED6 is ON (red), it indicates that the master reset of all the major ICs is active. The reset LED is controlled by the Analog Devices ADM6315 supervisory reset circuit. TARGET\_RESET is a signal driven from an emulator. EI3 extender cards can also drive a reset as an input to this reset circuit. A master reset is asserted by pressing SW2 which activates LED6 . For more information, see Reset Push Button (SW2).

## Power LED (LED2)

When LED2 is ON (green), it indicates that power is being supplied to the board properly. For more information, see Power Architecture.

## SYS\_FAULT LED (LED1)

When SYS\_FAULT LED ( LED1 ) (red) is ON , it indicates a system fault. For more information, refer to the hardware reference manual.

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-9.

<!-- image -->

Figure 2-9. Connector Locations

<!-- image -->



Connectors on the back of the board are noted with dotted lines.

## Expansion Interface III Connectors (P1A-C)

Three board-to-board connectors ( P1A , P1B , P1C ) provide signals from the SPI, TWI, UART, SPORT, and GPIO interfaces of the processor. The connectors are located on the bottom side of the board.

For more information, see Expansion Interface.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | Hirose | FX8-120P-SV1(91) |
| Mating Cable | Mating Cable | Mating Cable |
| 120-pin, 0.6 mm | Hirose | FX8-120S-SV(21) |

## Power Connector (P13)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 0.65 mm power jack | CUI | 045-0883R |
| Mating Cable | Mating Cable | Mating Cable |
| 5.0VDC@3.6A power supply | GLOBETEK | GS-1750(R) |

## USB to UART Connector (P6)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| USB Mini-B | Hirose | UX60SC-MB-5S8 |
| Mating Cable | Mating Cable | Mating Cable |
| USB Mini-B to Standard-A cable | Any |  |

## USB Connector (P5)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| USB Micro-AB | Hirose | ZX62D-AB-5P8 |
| Mating Cable | Mating Cable | Mating Cable |
| USB Micro-B to Standard-A or Micro-A to Standard-A receptacle cable | Any |  |

## RF Wireless Connector (J3)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 4x2 0.05' pitch socket | SAMTEC | SFMC-104-T2-S-D |
|  | Mating Connector |  |
| 4x2 0.05' pitch header | SAMTEC | FTSH-104-04-F-D |

## HADC SMC Connectors (J7, J8, J9)

J7 allows an input to the HADC\_VIN2 signal of the processor. J8 allows an input to the HADC\_VIN3 signal of the processor. J9 allows the HADC\_VREFP signal to be injected if the P18 jumper is removed.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| SMC threaded | Amphenol | 152119 |
| Mating Cable | Mating Cable | Mating Cable |
| SMC cable | Various |  |

## Connectors

## HADC Connector (JP1)

JP1 allows the VDD\_RTC signal to be connected to HADC0\_VIN0 with the installation of a jumper across pins 1 and 2. Pin 3 is not connected. Pin 4 allows the user to probe HADC0\_VIN1 which is connected to an RC timer driven by TM0\_TMR3 on PC\_05 .

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2x2 0.1' header | SAMTEC | TSM-102-01-T-DV |
| Mating Devices | Mating Devices | Mating Devices |
| Jumper for pins 1 and 2, probe for pin 4 |  |  |

## SD Connector (J6)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| SD 8-bit, 2 GB | SANDISK | MHC-W21-601 |
| Mating Card | Mating Card | Mating Card |
| 2 GB | SANDISK | SDSDB-2048-A11 |

## CAN0 Connector (J4)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| RJ11 vertical | DIGIKEY | A31431-ND |
| Mating Cable | Mating Cable | Mating Cable |
| RJ11 cable | RJ11 cable | RJ11 cable |

## CAN1 Connector (J5)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| RJ11 vertical | DIGIKEY | A31431-ND |
| Mating Cable | Mating Cable | Mating Cable |
| RJ11 cable | RJ11 cable | RJ11 cable |

## JTAG/SWD/SWO Connector (P3)

The JTAG/SWD/SWO header ( P3 ) provides debug connectivity for the processor. This is a 0.05' shrouded through-hole connector from SAMTEC (SHF-105-01-L-D-TH). This mates with ICE-1000, ICE-2000, and any newer ADI emulators. For more information, see Debug Interface.

## TRACE and JTAG/SWD/SWO Connector (P2)

The TRACE and JTAG/SWD/SWO Connector ( P2 ) provides connectivity to the microprocessor's trace interface. This is a MICTOR connector from TYCO (2-5767004-2). There are no trace pods available at this time. If one does become available, R162 , R191 , R192 , and R193 need to be installed to connect P2 .

## Connectors

## A ADSP-BF707 EZ-KIT LITE BILL OF MATERIALS

## The bill of materials corresponds to ADSP-BF707 EZ-KIT Lite Schematic.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 3 | SMC THREADED AMPHE- NOL_152119 | J7-J9 | AMPHENOL CONN | 152119 |
| 2 | 1 | ADP5024 QFN50P400X400-25 N | VR1 | ADI | ADP5024ACPZ-R2 |
| 3 | 1 | ADM6315 SOT143 | U37 | ADI | ADM6315-29D2ARTZR7 |
| 4 | 1 | ADSP-BF707 BGA184C80P14X14_ 1200X1200_SCKT | U1 | ADI | ADSP-BF707BBCZ-ENG |
| 5 | 1 | 10UF 6.3V 10% 0805 X5R | C124 | AVX | 08056D106KAT2A |
| 6 | 43 | 0.1UF 10V 10% 0402 X5R | C1,C2,C5,C20-C22,C 25,C26,C28-C32,C38, C40-C42,C47,C49,C5 0,C54,C66-C68,C74- C76,C78-C81,C95,C9 6,C125-C128,C142-C 144,C146,C148,C152 | AVX | 0402ZD104KAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 7 | 56 | 0.01UF 16V 10% 0402 X7R | C3,C6-C19,C23,C33- C37,C43-C46,C51-C5 3,C56-C58,C60,C61,C 65,C69,C73,C77,C97- C99,C102-C104,C106 -C111,C123,C129,C13 9-C141,C147,C150 | AVX | 0402YC103KAT2A |
| 8 | 3 | 4.7UF 25V 20% 0805 X5R | C24,C121,C122 | AVX | 0805ZD475KAT2A |
| 9 | 1 | 4.7UF 6.3V 20% 0603 | C145 | AVX | 06036D475MAT2A |
| 10 | 4 | 100PF 50V 5% 0603 NPO | C62,C63,C70,C71 | AVX | 06035A101JAT2A |
| 11 | 1 | 27PF 50V 5% 0402 NPO | C134 | AVX | 04025A270JAT2A |
| 12 | 1 | 10UF 16V 10% 1210 X5R | C113 | AVX | 1210YD106KAT2A |
| 13 | 2 | 1000PF 50V 5% 1206 | C112,C114 | AVX | 12065A102JAT2A |
| 14 | 1 | ROTARY SWT027 | SW1 | COPAL | S-8110 |
| 15 | 2 | 1UF 16V 10% 0603 X5R | C82,C120 | DIGI-KEY | 399-5090-2-ND |
| 16 | 2 | MCP23017 QFN65P600X600-29 N | U38,U39 | DIGI-KEY | MCP23017-E/ML-ND |
| 17 | 1 | USB 5PIN CON069 | P6 | DIGI-KEY | H11589CT-ND |
| 18 | 2 | 1UF 16V 10% 0805 X7R | C115,C116 | DIGI-KEY | 399-1284-2-ND |
| 19 | 1 | GREEN LED_0603 | LED2 | DIGI-KEY | 475-1409-2-ND |
| 20 | 2 | 4700PF 2A FIL_N- FE61PT | FER7,FER8 | DIGI-KEY | 490-2554-2-ND |
| 21 | 1 | 25MHZ OSC- CC200X250 | U36 | DIGI-KEY | 478-4780-1-ND |

## ADSP-BF707 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 22 | 1 | FT232RQ QFN50P500X500-33 NA | U45 | DIGI-KEY | 768-1008-1-ND |
| 23 | 1 | 24MHZ OSC- CC200X250 | U35 | DIGI-KEY | 478-4778-1-ND |
| 24 | 1 | USB-MICRO 5PIN HIROSE_ZX- 62D-AB-5P8 | P5 | DIGI-KEY | H11494CT-ND |
| 25 | 1 | 30A GSOT05 SOT23-3 | D2 | DIGI-KEY | GSOT05-E3-08TR-ND |
| 26 | 2 | RED LED_0603 | LED1,LED6 | DIGI-KEY | 475-2512-2-ND |
| 27 | 3 | YELLOW LED_0603 | LED3-LED5 | DIGI-KEY | 475-2558-1-ND |
| 28 | 2 | 15KV ESDA5V3SC6 SOT95P280-6N | D3,D4 | DIGI-KEY | 497-6633-1-ND |
| 29 | 1 | MIC2025-1 SOIC8 | U40 | DIGI-KEY | 576-1057-ND |
| 30 | 1 | 32.768KHZ OSC_ABS07L | Y3 | DIGI-KEY | 535-9542-2-ND |
| 31 | 1 | INA3221 QFN65P400X400-17 N | U48 | DIGI-KEY | 296-30459-1-ND |
| 32 | 1 | INA230 QFN50P300X300-17 N | U31 | DIGI-KEY | 296-30346-2-ND |
| 33 | 5 | IDC 2PIN_- JUMPER_SHORT | SJ1-SJ5 | DIGI-KEY | S9001-ND |
| 34 | 1 | PWR .65MM CON045 | P13 | DIGI-KEY | CP1-023-ND |
| 35 | 1 | 150UF 10V 10% D TANT-LOW-ESR | CT1 | DIGI-KEY | 478-3321-2-ND |
| 36 | 2 | 4700PF 16V 10% 0603 X7R | C64,C72 | DIGI-KEY | 311-1083-2-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 37 | 1 | 750.0K 1/10W 1% 0603 | R179 | DIGI-KEY | 311-750KHRTR-ND |
| 38 | 2 | 100 1/16W 5% 0402 | R73,R74 | DIGI-KEY | 311-100JRTR-ND |
| 39 | 1 | 12.0K 1/16W 1% 0402 | R116 | DIGI-KEY | 311-12.0KLRCT-ND |
| 40 | 6 | 330.0 1/16W 1% 0402 | R4,R62,R80-R83 | DIGI-KEY | 541-330LCT-ND |
| 41 | 2 | 10.0K 1/16W 1% 0402 | R113,R118 | DIGI-KEY | 541-10.0KLCT-ND |
| 42 | 8 | 100K 1/16W 5% 0402 | R180-R187 | DIGI-KEY | 541-100KJTR-ND |
| 43 | 2 | 15PF 50V 5% 0402 NPO | C132,C133 | DIGI-KEY | 399-1014-2-ND |
| 44 | 1 | 100.0 1/16W 1% 0402 | R21 | DIGI-KEY | 541-100LCT-ND |
| 45 | 1 | 15.0K 1/16W 1% 0402 ZZZ | R119 | DIGI-KEY | 311-15.0KLRTR-ND |
| 46 | 1 | 56.0K 1/16W 1% 0402 | R101 | DIGI-KEY | 311-56.0KLRTR-ND |
| 47 | 1 | 1UH 30% IND_LQH32P | L1 | DIGI-KEY | 490-5334-1-ND |
| 48 | 1 | 1UH 30% INDC2016 | L2 | DIGI-KEY | 490-7784-2-ND |
| 49 | 1 | 20MA MA3X717E DIO005 | D1 | DIODES INC | BAS70-05-7-F |
| 50 | 10 | IDC 2X1 IDC2X1 | P8-P12,P14-P18 | FCI | 90726-402HLF |
| 51 | 3 | 0.6MM 120PIN HIROSE_FX8-120P-S V1(91) | P1A,P1B,P1C | HIROSE | FX8-120P-SV1(91) |
| 52 | 1 | IDT74FCT3244APY SSOP20 | U2 | IDT | IDT74FCT3244APYG |
| 53 | 1 | TEST LOOP LOOP_2838 | GP1 | KEYSTONE | 5016 |

## ADSP-BF707 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 54 | 1 | LTC6993-1 SOT95P280-6N | U49 | LINEAR TECHNOLOGY | LTC6993CS6-1#TRMPBF |
| 55 | 1 | VARISTORV5.5MLA 30A 0603 | R1 | LITTLEFUSE | V5.5MLA0603 |
| 56 | 1 | PTC 0.5A 1206 | R161 | LITTLEFUSE | 1206L050-C |
| 57 | 1 | BATT_HOLDER 16MM BATT_- COIN16MM | J1 | MEMORY PROTECTION DEVICES | BH600 |
| 58 | 1 | MT47H128M16 FBGA84 | U32 | MICRON | MT47H128M16RT-25E XIT:C |
| 59 | 1 | SD_CONN 8-BIT CON067 | J6 | MORETHANALL | MHC-W21-601-LF |
| 60 | 10 | 10UF 6.3V 20% 0603 X5R | C4,C27,C39,C48,C55, C59,C117-C119,C149 | MULTICOMP | MCCA000517 |
| 61 | 1 | 190 5A FER002 | FER6 | MURATA | DLW5BSN191SQ2 |
| 62 | 2 | 1UF 6.3V 20% 0402 X5R | C100,C101 | MURATA | GRM155R60J105ME19D |
| 63 | 2 | TJA1041 SOIC14 | U46,U47 | NXP | TJA1041T/CM,118 |
| 64 | 1 | 5A MBRS540T3G SMC | D7 | ON SEMI | MBRS540T3G |
| 65 | 2 | 15KV ESD7004 DFN50P250X100-10 N | D5,D6 | ON SEMI | ESD7004MUTAG |
| 66 | 3 | MOMENTARY SWT024 | SW2-SW4 | PANASONIC | EVQ-Q2K03W |
| 67 | 13 | 0 1/10W 5% 0402 | R24,R102,R104,R115, R135,R136,R145,R146 ,R162,R176,R191-R19 3 | PANASONIC | ERJ-2GE0R00X |
| 68 | 16 | 0 1/10W 5% 0402 | R2,R3,R10,R13,R15,R 25,R61,R111,R114,R1 31,R132,R140,R175,R 177,R188,R189 | PANASONIC | ERJ-2GE0R00X |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 69 | 4 | 0.1 1/10W 1% 0603 | R169-R172 | PANASONIC | ERJ-3RSFR10V |
| 70 | 2 | 1.0K 1/16W 1% 0402 | R19,R20 | PANASONIC | ERJ-2RKF1001X |
| 71 | 1 | 33 1/16W 5% RNS003 | RN1 | PANASONIC | EXB-2HV330JV |
| 72 | 2 | 2.2K 1/10W 5% 0402 | R8,R9 | PANASONIC | ERJ-2GEJ222X |
| 73 | 4 | 60.4 1/10W 1% 0603 | R26,R32,R34,R40 | PANASONIC | ERJ-3EKF60R4V |
| 74 | 1 | 39.0K 1/10W 1% 0402 ZZZ | R117 | PANASONIC | ERJ-2RKF3902X |
| 75 | 1 | 0.0 1/10W 1% 0603 | R190 | PHYCOMP | 232270296001L |
| 76 | 1 | IDC 2x2 IDC2X2_SMT | JP1 | SAMTEC | TSM-102-01-T-DV |
| 77 | 1 | IDC 4x2 SAMTEC_S- FMC-104-T2-S-D | J3 | SAMTEC | SFMC-104-T2-S-D |
| 78 | 1 | 0.05 10PIN SAM- TEC_SHF-105-01-L- D-TH | P3 | SAMTEC | SHF-105-01-L-D-TH-TR |
| 79 | 5 | 0.051 1/2W 1% 1206 | R92,R105,R106,R112, R120 | SEI | CSF 1/2 0.05 1%R |
| 80 | 5 | 600 500MA 1206 | FER1-FER5 | STEWARD | HZ1206B601R-10 |
| 81 | 1 | 74LVC14A SOIC14 | U30 | TI | 74LVC14AD |
| 82 | 2 | SN74LVC1G08 SOT23-5 | U42,U44 | TI | SN74LVC1G08DBVE |
| 83 | 22 | PI3A125 SC70_5 | U3-U13,U21-U29,U50 ,U51 | TI | SN74CBTLV1G125DCKR |
| 84 | 1 | MICTOR 38PIN CON015 | P2 | TYCO | 2-5767004-2 |
| 85 | 2 | RJ11 4PIN CON039 | J4,J5 | TYCO | 5558872-1 |
| 86 | 1 | 3A RESETABLE FUS004 | F1 | TYCO | SMD300F-2 |
| 87 | 1 | 0 1/8W 5% 0805 | R22 | VISHAY | CRCW08050000Z0EA |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 88 | 18 | 10K 1/16W 5% 0402 | R12,R28,R36,R44,R93 ,R94,R97,R107-R109, R151,R153,R154,R156 ,R158,R159,R168,R17 8 | VISHAY | CRCW040210K0FKED |
| 89 | 80 | 10K 1/16W 5% 0402 | R5-R7,R11,R14,R16-R 18,R29,R31,R33,R37, R39,R41-R43,R45-R52 ,R63-R65,R67,R70-R7 2,R77-R79,R84-R91,R 95,R96,R98-R100,R10 3,R110,R122-R129,R1 34,R137-R139,R142-R 144,R148-R150,R152, R155,R157,R160,R163 -R167,R173,R174,R19 6,R197 | VISHAY | CRCW040210K0FKED |
| 90 | 6 | 33 1/16W 5% 0402 | R68,R75,R121,R130,R 133,R147 | VISHAY | CRCW040233R0JNEA |
| 91 | 1 | 10M 1/10W 5% 0603 | R195 | VISHAY | CRCW060310M0FNEA |
| 92 | 2 | 1M 1/10W 5% 0603 | R23,R194 | VISHAY | CRCW06031M00FNEA |
| 93 | 4 | 10 1/10W 5% 0603 | R27,R30,R35,R38 | VISHAY | CRCW060310R0JNEA |
| 94 | 1 | W25Q32 SO8W | U33 | WINBOND | W25Q32FVSSIG |

1

2

3

4

A

A

B

C

## ADSP-BF707 EZ-Board SCHEMATIC

<!-- image -->

D

B

C

D

1

2

3

4

1

2

3

4

A

A

PA\_00/SPI1\_CLK/TRACE0\_D07/SMC0\_ABE0

PA\_01/SPI1\_MISO/TRACE0\_D06/SMC0\_ABE1

PA\_02/SPI1\_MOSI/TRACE0\_D05/SMC0\_AMS1

PA\_03/SPI1\_SEL2/SPI1\_RDY/SMC0\_ARDY

PA\_04/SPI1\_SEL1/TM0\_TMR7/SPI2\_RDY/SMC0\_A08/SPI1\_SS

PA\_05/TM0\_TMR0/SPI0\_SEL1/SMC0\_A07/SPI0\_SS

PA\_06/TM0\_TMR1/SPI0\_SEL2/SPI0\_RDY/SMC0\_A06

PA\_07/TM0\_TMR2/SPT1\_BTDV/SPT1\_ATDV/SMC0\_A05/CNT0\_DG

PA\_08/EPPI0\_D11/MSI0\_CD/SPT1\_ACLK/SMC0\_A01

PA\_09/EPPI0\_D10/TM0\_TMR4/SPT1\_AFS/SMC0\_A02

PA\_10/EPPI0\_D09/TM0\_TMR5/SPT1\_AD0/SMC0\_A03

PA\_11/EPPI0\_D08/TM0\_TMR6/SPT1\_AD1/SMC0\_A04

PA\_12/EPPI0\_FS1/CAN1\_RX/SMC0\_AOE/TM0\_ACI6/SYS\_WAKE4

PA\_13/EPPI0\_FS2/CAN1\_TX/SMC0\_ARE/CNT0\_ZM

PA\_14/EPPI0\_CLK/SPI1\_SEL4/SMC0\_AWE/TM0\_ACLK5

PA\_15/EPPI0\_FS3/SPT0\_ATDV/SPT0\_BTDV/SMC0\_AMS0/CNT0\_UD

PB\_00/EPPI0\_D07/SPT1\_BCLK/SPI0\_CLK/SMC0\_D07/TM0\_ACLK3

PB\_01/EPPI0\_D06/SPT1\_BFS/SPI0\_MISO/SMC0\_D06/TM0\_ACI1

PB\_02/EPPI0\_D05/SPT1\_BD0/SPI0\_MOSI/SMC0\_D05

PB\_03/EPPI0\_D04/SPT1\_BD1/SPI0\_D2/SMC0\_D04

PB\_04/EPPI0\_D03/SPT0\_BCLK/SPI0\_SEL4/SMC0\_D03/TM0\_ACLK6

PB\_05/EPPI0\_D02/SPT0\_BD0/SPI0\_SEL5/SMC0\_D02

PB\_06/EPPI0\_D01/SPT0\_BFS/SPI0\_SEL6/SMC0\_D01/TM0\_CLK

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

PB\_09/UART0\_RX/EPPI0\_D17/SPI2\_SEL3/SMC0\_D09/TM0\_ACI3

PB\_10/SPI2\_CLK/TRACE0\_CLK/SMC0\_D10/TM0\_ACLK4

R2

0402

PB\_11/SPI2\_MISO/TRACE0\_D04/SMC0\_D11

PB\_12/SPI2\_MOSI/TRACE0\_D03/SMC0\_D12/SYS\_WAKE2

PB\_13/SPI2\_D2/UART1\_RTS/TRACE0\_D02/SMC0\_D13

PB\_14/SPI2\_D3/UART1\_CTS/TRACE0\_D01/SMC0\_D14

PB\_15/SPI2\_SEL1/TRACE0\_D00/SMC0\_D15/SPI2\_SS

SYS\_XTAL

SYS\_CLKIN

RTC0\_CLKIN

RTC0\_XTAL

SYS\_EXTWAKE

SYS\_FAULT

SYS\_HWRST

USB0\_CLKIN

USB0\_XTAL

USB0\_VBUS

USB0\_DM

USB0\_DP

USB0\_ID

USB0\_VBC

JTG\_TCK/SWCLK

JTG\_TMS/SWDIO

JTG\_TDI

R3

0402

JTG\_TDO/SWO

0

JTG\_TRST

G2

C4

C6

A9

C9

C10

C11

C12

D12

G12

H12

H13

K12

J12

P13

N13

N10

M11

L12

M12

M10

M9

N9

P8

N8

M8

P3

N3

M4

P2

N2

M3

U1

PA\_00/SPI1\_CLK/TRACE0\_D07/SMC0\_ABE0

PA\_01/SPI1\_MISO/TRACE0\_D06/SMC0\_ABE1

PA\_02/SPI1\_MOSI/TRACE0\_D05/SMC0\_AMS1

PA\_03/SPI1\_SEL2/SPI1\_RDY/SMC0\_ARDY

PA\_04/SPI1\_SEL1/TM0\_TMR7/SPI2\_RDY/SMC0\_A08/SPI1\_SS

PA\_05/TM0\_TMR0/SPI0\_SEL1/SMC0\_A07/SPI0\_SS

PA\_06/TM0\_TMR1/SPI0\_SEL2/SPI0\_RDY/SMC0\_A06

PA\_07/TM0\_TMR2/SPT1\_BTDV/SPT1\_ATDV/SMC0\_A05/CNT0\_DG

PA\_08/EPPI0\_D11/MSI0\_CD/SPT1\_ACLK/SMC0\_A01

PA\_09/EPPI0\_D10/TM0\_TMR4/SPT1\_AFS/SMC0\_A02

PA\_10/EPPI0\_D09/TM0\_TMR5/SPT1\_AD0/SMC0\_A03

PA\_11/EPPI0\_D08/TM0\_TMR6/SPT1\_AD1/SMC0\_A04

PA\_12/EPPI0\_FS1/CAN1\_RX/SMC0\_AOE/TM0\_ACI6/SYS\_WAKE4

PA\_13/EPPI0\_FS2/CAN1\_TX/SMC0\_ARE/CNT0\_ZM

PA\_14/EPPI0\_CLK/SPI1\_SEL4/SMC0\_AWE/TM0\_ACLK5

PA\_15/EPPI0\_FS3/SPT0\_ATDV/SPT0\_BTDV/SMC0\_AMS0/CNT0\_UD

PB\_00/EPPI0\_D07/SPT1\_BCLK/SPI0\_CLK/SMC0\_D07/TM0\_ACLK3

PB\_01/EPPI0\_D06/SPT1\_BFS/SPI0\_MISO/SMC0\_D06/TM0\_ACI1

PB\_02/EPPI0\_D05/SPT1\_BD0/SPI0\_MOSI/SMC0\_D05

PB\_03/EPPI0\_D04/SPT1\_BD1/SPI0\_D2/SMC0\_D04

PB\_04/EPPI0\_D03/SPT0\_BCLK/SPI0\_SEL4/SMC0\_D03/TM0\_ACLK6

PB\_05/EPPI0\_D02/SPT0\_BD0/SPI0\_SEL5/SMC0\_D02

PB\_06/EPPI0\_D01/SPT0\_BFS/SPI0\_SEL6/SMC0\_D01/TM0\_CLK

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

PB\_09/UART0\_RX/EPPI0\_D17/SPI2\_SEL3/SMC0\_D09/TM0\_ACI3

PB\_10/SPI2\_CLK/TRACE0\_CLK/SMC0\_D10/TM0\_ACLK4

PB\_11/SPI2\_MISO/TRACE0\_D04/SMC0\_D11

PB\_12/SPI2\_MOSI/TRACE0\_D03/SMC0\_D12/SYS\_WAKE2

PB\_13/SPI2\_D2/UART1\_RTS/TRACE0\_D02/SMC0\_D13

PB\_14/SPI2\_D3/UART1\_CTS/TRACE0\_D01/SMC0\_D14

PB\_15/SPI2\_SEL1/TRACE0\_D00/SMC0\_D15/SPI2\_SS

ADSP-BF707

U1

N14

SYS\_XTAL

M14

SYS\_CLKIN

M2

RTC0\_CLKIN

N1

C5

F12

C13

P6

RTC0\_XTAL

SYS\_EXTWAKE

SYS\_FAULT

SYS\_HWRST

USB0\_CLKIN

P5

USB0\_XTAL

M6

USB0\_VBUS

P7

N7

USB0\_DM

USB0\_DP

N6

USB0\_ID

M7

USB0\_VBC

C3

C2

E3

C1

D3

JTG\_TCK/SWCLK

JTG\_TMS/SWDIO

JTG\_TDI

JTG\_TDO/SWO

JTG\_TRST

ADSP-BF707

0

B

B

L3

TWI0\_SCL

L2

TWI0\_SDA

HADC0\_VIN0

P12

HADC0\_VIN1

HADC0\_VIN2

HADC0\_VIN3

N12

N11

P11

SYS\_CLKOUT

H3

C7

SYS\_NMI

SYS\_RESOUT

J3

SYS\_BMODE0

SYS\_BMODE1

E12

C14

3.3V

R8

2.2K

0402

R9

2.2K

0402

R10

0402

HADC0\_VIN0

HADC0\_VIN1

HADC0\_VIN2

HADC0\_VIN3

R13

0402

SYS\_NMI

SYS\_RESOUT

SYS\_BMODE0

SYS\_BMODE1

PC\_00/UART1\_TX/SPT0\_AD1/EPPI0\_D15

PC\_01/UART1\_RX/SPT0\_BD1/EPPI0\_D14/SMC0\_A09/TM0\_ACI4

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

M1

K2

K3

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

L1

K1

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

J1

PC\_05/SPT0\_AFS/TM0\_TMR3/MSI0\_CMD

J2

PC\_06/SPT0\_BD0/SPI0\_MISO/MSI0\_D3

H1

PC\_07/SPT0\_BFS/SPI0\_MOSI/MSI0\_D2/TM0\_ACI2

G3

PC\_08/SPT0\_AD0/SPI0\_D2/MSI0\_D0

F3

PC\_09/SPT0\_ACLK/SPI0\_D3/MSI0\_CLK/TM0\_ACLK2

H2

PC\_10/SPT1\_BCLK/MSI0\_D4/SPI1\_SEL3/TM0\_ACLK1

PC\_11/SPT1\_BFS/MSI0\_D5/SPI0\_SEL3

N5

PC\_12/SPT1\_BD0/MSI0\_D6

PC\_13/SPT1\_BD1/MSI0\_D7

M5

P4

PC\_14/SPT1\_BTDV/MSI0\_INT

N4

JTG\_TRST

0

0

R11

10K

0402

R12

10K

0402

DNP

TWI0\_SCL

TWI0\_SDA

SYS\_CLKOUT

TARGET\_RESET

JTG\_TDO/SWO\_P2

JTG\_TCK/SWCLK\_P2

JTG\_TMS/SWDIO\_P2

JTG\_TDI\_P2

JTG\_TRST

C

PC\_00/UART1\_TX/SPT0\_AD1/EPPI0\_D15

PC\_01/UART1\_RX/SPT0\_BD1/EPPI0\_D14/SMC0\_A09/TM0\_ACI4

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

PC\_05/SPT0\_AFS/TM0\_TMR3/MSI0\_CMD

PC\_06/SPT0\_BD0/SPI0\_MISO/MSI0\_D3

PC\_07/SPT0\_BFS/SPI0\_MOSI/MSI0\_D2/TM0\_ACI2

PC\_08/SPT0\_AD0/SPI0\_D2/MSI0\_D0

PC\_09/SPT0\_ACLK/SPI0\_D3/MSI0\_CLK/TM0\_ACLK2

PC\_10/SPT1\_BCLK/MSI0\_D4/SPI1\_SEL3/TM0\_ACLK1

PC\_11/SPT1\_BFS/MSI0\_D5/SPI0\_SEL3

PC\_12/SPT1\_BD0/MSI0\_D6

PC\_13/SPT1\_BD1/MSI0\_D7

PC\_14/SPT1\_BTDV/MSI0\_INT

SYS\_CLKOUT

3.3V

JTAG/SWD/SWO

P3

1

3

5

7

9

2

4

6

8

10

JTG\_TMS/SWDIO

JTG\_TCK/SWCLK

JTG\_TDO/SWO

JTG\_TDI

TARGET\_RESET

3.3V

2

4

6

8

10

12

14

16

18

20

22

24

26

28

30

32

34

36

38

CON015

TRACE

C

R163

10K

0402

P2

1

3

5

7

9

11

13

15

17

19

21

23

25

27

29

31

33

35

37

TP4

TP9

Title

Size

C

Date

"FAULT"

Board No.

3.3V

04/04/2014

LED1

RED

LED\_0603

R4

330.0

0402

SYS\_FAULT

SYS\_RESOUT

SYS\_NMI

JTG\_TMS/SWDIO

JTG\_TCK/SWCLK

JTG\_TDO/SWO

JTG\_TDI

PB\_10/SPI2\_CLK/TRACE0\_CLK/SMC0\_D10/TM0\_ACLK4

PA\_00/SPI1\_CLK/TRACE0\_D07/SMC0\_ABE0

PA\_01/SPI1\_MISO/TRACE0\_D06/SMC0\_ABE1

PA\_02/SPI1\_MOSI/TRACE0\_D05/SMC0\_AMS1

PB\_11/SPI2\_MISO/TRACE0\_D04/SMC0\_D11

PB\_12/SPI2\_MOSI/TRACE0\_D03/SMC0\_D12/SYS\_WAKE2

PB\_13/SPI2\_D2/UART1\_RTS/TRACE0\_D02/SMC0\_D13

PB\_14/SPI2\_D3/UART1\_CTS/TRACE0\_D01/SMC0\_D14

PB\_15/SPI2\_SEL1/TRACE0\_D00/SMC0\_D15/SPI2\_SS

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

Proc Ports, JTAG, Trace

A0450-2013

Sheet

2

TP1

R162

0402

R191

0402

R192

0402

R193

0402

D

3.3V

R5

10K

0402

D

TP2

0

DNP

0

DNP

0

DNP

0

DNP

3.3V

R6

10K

3.3V

R7

10K

0402

0402

JTG\_TMS/SWDIO\_P2

JTG\_TCK/SWCLK\_P2

JTG\_TDO/SWO\_P2

JTG\_TDI\_P2

TP3

of Rev

1.0

13

1

2

3

4

1

2

3

4

A

<!-- image -->

OPTIONAL PROC CRYSTAL

<!-- image -->

<!-- image -->

A

B

B

C

<!-- image -->

OPTIONAL USB CRYSTAL

<!-- image -->

<!-- image -->

## BOOT MODE SWITCH (SW1)

| BOOT MODE (1:0) |  |
| - | - |
| 00 | No Boot |
| 01 | SPI Master Boot (SPI2) DEFAULT |
| 10 | SPI Slave Boot (SPI2) |
| 11 | UART Boot (UART0) |

| Title | ADSP-BF707 EZ-BOARD Clocks, Boot Mode | ADSP-BF707 EZ-BOARD Clocks, Boot Mode |
| - | - | - |
| C Size | Board No. | Rev 1.0 |
| Date | 04/04/2014 | of 13 3 |

<!-- image -->

C

D

D

1

2

3

4

1

2

3

4

A

SPIFLASH\_CS\_EN

PB\_15/SPI2\_SEL1/TRACE0\_D00/SMC0\_D15/SPI2\_SS

SPIFLASH\_D2\_EN

PB\_13/SPI2\_D2/UART1\_RTS/TRACE0\_D02/SMC0\_D13

SPIFLASH\_D3\_EN

PB\_14/SPI2\_D3/UART1\_CTS/TRACE0\_D01/SMC0\_D14

A

DMC0\_CS0

PB\_12/SPI2\_MOSI/TRACE0\_D03/SMC0\_D12/SYS\_WAKE2

PB\_10/SPI2\_CLK/TRACE0\_CLK/SMC0\_D10/TM0\_ACLK4

SPIFLASH\_CS

SPIFLASH\_D2

SPIFLASH\_D3

R165

R167

R166

10K

0402

10K

0402

10K

0402

VDD\_DMC0

R168

10K

0402

DNP

U3

OE

A

PI3A125

SC70\_5

U4

OE

A

PI3A125

SC70\_5

U5

OE

A

PI3A125

SC70\_5

1

2

1

2

1

2

3.3V

R16

10K

0402

B

B

B

4

4

4

R14

10K

0402

R17

10K

0402

R164

10K

0402

SPIFLASH\_CS

SPIFLASH\_D2

SPIFLASH\_D3

5

6

1

3

7

SI

SCK

CS

WP

HOLD

W25Q32

SO8W

DMC0\_A00

DMC0\_A01

DMC0\_A02

DMC0\_A03

DMC0\_A04

DMC0\_A05

DMC0\_A06

DMC0\_A07

DMC0\_A08

DMC0\_A09

DMC0\_A10

DMC0\_A11

DMC0\_A12

DMC0\_A13

DMC0\_CS0

DMC0\_BA0

DMC0\_BA1

DMC0\_BA2

SPI Flash

32Mb

U33

8

VCC

GND

4

2

SO

3.3V

C142

0.1UF

0402

B

R18

10K

0402

R15

0402

C143

0.1UF

0402

B

U1

D1

DMC0\_A00

F1

DMC0\_A01

F2

DMC0\_A02

G1

DMC0\_A03

D2

DMC0\_A04

E2

DMC0\_A05

E1

DMC0\_A06

B1

DMC0\_A07

B2

DMC0\_A08

A2

DMC0\_A09

B4

DMC0\_A10

B3

DMC0\_A11

B5

DMC0\_A12

A8

DMC0\_A13

B7

DMC0\_CS0

A3

DMC0\_BA0

A4

DMC0\_BA1

A5

DMC0\_BA2

ADSP-BF707

3.3V

C1

0.1UF

0402

C144

0.1UF

0402

0

B10

DMC0\_DQ00

B12

DMC0\_DQ01

B11

DMC0\_DQ02

B14

DMC0\_DQ03

B13

DMC0\_DQ04

D14

DMC0\_DQ05

D13

DMC0\_DQ06

E14

DMC0\_DQ07

E13

DMC0\_DQ08

F14

DMC0\_DQ09

F13

DMC0\_DQ10

G13

DMC0\_DQ11

G14

DMC0\_DQ12

J13

DMC0\_DQ13

K14

DMC0\_DQ14

K13

DMC0\_DQ15

A12

DMC0\_LDQS

A13

DMC0\_LDQS

J14

DMC0\_UDQS

H14

DMC0\_UDQS

M13

DMC0\_LDM

L13

DMC0\_UDM

A10

DMC0\_CK

A11

DMC0\_CK

B9

DMC0\_CKE

A6

DMC0\_CAS

A7

DMC0\_RAS

DMC0\_WE

B6

B8

DMC0\_ODT

DMC0\_VREF

E10

DMC0\_DQ00

DMC0\_DQ01

DMC0\_DQ02

DMC0\_DQ03

DMC0\_DQ04

DMC0\_DQ05

DMC0\_DQ06

DMC0\_DQ07

DMC0\_DQ08

DMC0\_DQ09

DMC0\_DQ10

DMC0\_DQ11

DMC0\_DQ12

DMC0\_DQ13

DMC0\_DQ14

DMC0\_DQ15

DMC0\_LDQS

DMC0\_LDQS

DMC0\_UDQS

DMC0\_UDQS

DMC0\_LDM

DMC0\_UDM

DMC0\_CK

DMC0\_CK

DMC0\_CKE

DMC0\_CAS

DMC0\_RAS

DMC0\_WE

DMC0\_ODT

VREF\_DMC

C20

0.1UF

0402

PB\_11/SPI2\_MISO/TRACE0\_D04/SMC0\_D11

DMC0\_A00

DMC0\_A01

DMC0\_A02

DMC0\_A03

DMC0\_A04

DMC0\_A05

DMC0\_A06

DMC0\_A07

DMC0\_A08

DMC0\_A09

DMC0\_A10

DMC0\_A11

DMC0\_A12

DMC0\_A13

DMC0\_BA0

DMC0\_BA1

DMC0\_BA2

DMC0\_LDM

DMC0\_UDM

DMC0\_ODT

DMC0\_CKE

DMC0\_CS0

DMC0\_RAS

DMC0\_CAS

DMC0\_WE

C

C

U32

M8

A0

M3

M7

N2

N8

N3

N7

P2

P8

P3

M2

P7

R2

R8

R3

R7

L2

L3

L1

F3

B3

K9

K2

L8

K7

L7

K3

VDD\_DMC0

C4

10UF

0603

VDD\_DMC0

C16

0.01UF

0402

A1

A2

A3

A4

A5

A6

A7

A8

A9

A10/AP

A11

A12

RFU/A13

RFU/A14

RFU/A15

BA0

BA1

BA2

LDM

UDM

ODT

CKE

CS

RAS

CAS

WE

MT47H128M16

FBGA84

C2

0.1UF

0402

C17

0.01UF

0402

DDR2 - 2Gb

16M x 16 x 8 banks

VDD\_DMC0

A9

C1

VDDQ1

C3

VDDQ2

C7

VDDQ3

C9

VDDQ4

E9

VDDQ5

G1

VDDQ6

GNDQ1

A7

G3

VDDQ7

GNDQ2

J9

E1

A1

G7

G9

VDDQ8

GNDQ3

B2

VDDQ9

GNDQ4

D2

VDDQ10

GNDQ5

D8

B8

C5

0.1UF

0402

C18

0.01UF

0402

GNDQ6

E7

VDD1

GNDQ7

F2

VDD2

GNDQ8

M9

VDD3

GNDQ9

F8

H2

R1

VDD4

GNDQ10

H8

C6

0.01UF

0402

C15

0.01UF

0402

Title

Size

C

Date VDD5

GND1

A3

J1

VDDL

GND2

E3

GND3

GND4

J3

N1

GND5

P9

C7

0.01UF

0402

C11

0.01UF

0402

DMC0\_DQ00

DMC0\_DQ01

DMC0\_DQ02

DMC0\_DQ03

DMC0\_DQ04

DMC0\_DQ05

DMC0\_DQ06

DMC0\_DQ07

DMC0\_DQ08

DMC0\_DQ09

DMC0\_DQ10

DMC0\_DQ11

DMC0\_DQ12

DMC0\_DQ13

DMC0\_DQ14

DMC0\_DQ15

DMC0\_LDQS

DMC0\_LDQS

DMC0\_UDQS

DMC0\_UDQS

DMC0\_CK

R21

100.0

0402

DMC0\_CK

CLK termination at the memory

C8

C9

C3

0.01UF

0402

C12

0.01UF

0.01UF

0402

C13

0.01UF

0402

0402

ANALOG

D

VDD\_DMC0

R20

1.0K

0402

R19

1.0K

0402

C19

0.01UF

0402

C10

0.01UF

0.01UF

0402

C14

0.01UF

0402

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

Memory-DDR2, SPI Flash

A0450-2013

04/04/2014

Sheet

DQ0

G8

G2

DQ1

H7

DQ2

H3

DQ3

H1

DQ4

H9

DQ5

F1

DQ6

F9

DQ7

C8

DQ8

C2

DQ9

D7

DQ10

D3

DQ11

D1

DQ12

D9

DQ13

B1

DQ14

B9

DQ15

F7

LDQS

E8

LDQS

B7

UDQS

A8

UDQS

A2

NC1

E2

NC2

J2

VREF

J8

CK

K8

CK

GNDL

J7

Board No.

D

C22

0.1UF

0402

C21

0.1UF

0402

VREF\_DMC

4

of Rev

1.0

13

1

2

3

4

1

2

3

4

3.3V

3.3V

3.3V

A

2

1

P18

2

1

IDC2X1

R171

0.1

0603

P16

IDC2X1

R169

0.1

0603

P14

IDC2X1

1

1

A

J1

1

BATT\_COIN16MM

BATTHOLDER

FER8

IN

NFE61PT472

FIL\_NFE61PT

VDD\_USB

C57

0.01UF

0402

VDD\_EXT

VDD\_INT

HADC\_VREFP

VDD\_HADC

VDD\_OTP

VDD\_USB

VDD\_RTC

3.3V

2

2

VDD\_DMC0

D6

D7

D8

D9

E6

E7

E8

E9

F10

U1

VDD\_DMC1

VDD\_DMC2

VDD\_DMC3

VDD\_DMC4

VDD\_DMC5

VDD\_DMC6

VDD\_DMC7

VDD\_DMC8

F11

VDD\_DMC9

VDD\_DMC10

G11

H11

K5

K6

K7

K8

K9

L7

L8

L9

E5

F4

VDD\_DMC11

VDD\_DMC12

VDD\_EXT1

VDD\_EXT2

VDD\_EXT3

VDD\_EXT4

VDD\_EXT5

VDD\_EXT6

VDD\_EXT7

VDD\_EXT8

VDD\_INT1

F5

VDD\_INT2

VDD\_INT3

G4

H4

J4

P10

K10

J11

L6

J5

VDD\_INT4

VDD\_INT5

VDD\_INT6

HADC\_VREFP

VDD\_HADC

VDD\_OTP

VDD\_USB

VDD\_RTC

ADSP-BF707

D1

MA3X717E

DIO005

OUT

GND

3

2

C25

0.1UF

0402

AGND

AGND

3.3V

1

1

IDC2X1

FER7

IN

NFE61PT472

FIL\_NFE61PT

R170

0.1

0603

P15

1

C58

0.01UF

0402

2

A1

A14

GND1

GND2

GND3

F6

F7

F8

GND4

GND5

GND6

F9

G5

G6

GND7

GND8

GND9

G7

GND10

GND11

GND12

GND13

GND14

GND15

GND16

GND17

GND18

GND19

GND20

GND21

GND22

GND23

GND24

GND25

GND26

GND\_HADC

HADC\_VREFN

R172

0.1

0603

P17

G8

G9

G10

H5

H6

H7

H8

H9

H10

J6

J7

J8

J9

L14

P1

P14

C8

J10

P9

2

IDC2X1

C59

10UF

0603

VDD\_OTP

C56

0.01UF

0402

3

2

OUT

GND

AGND

VDD\_RTC

HADC\_VREFP

3.3V

R24

0

0402

DNP

NOTE: CONNECT PIN C8 DIRECTLY TO GROUND

FOR CUSTOMER DESIGNS

R25

0

0402

J9

SMC

AMPHENOL\_152119

HADC\_VREFP

AGND

C55

10UF

0603

C54

0.1UF

0402

B

AGND

VDD\_HADC

B

R190

0.0

0603

VDD\_DMC0

C27

10UF

0603

VDD\_EXT

C39

10UF

0603

VDD\_INT

C48

10UF

0603

C26

0.1UF

0402

C38

0.1UF

0402

C47

0.1UF

0402

C28

0.1UF

0402

C40

0.1UF

0402

C49

0.1UF

0402

C29

0.1UF

0402

C41

0.1UF

0402

C50

0.1UF

0402

C

C

"USB0"

P5

VBUS

1

D-

2

3

D+

ID

4

5

GND

SHELL

6

HIROSE\_ZX62D-AB-5P8

C30

C31

0.1UF

0402

C42

0.1UF

0402

C51

0.01UF

0402

0.1UF

0402

C43

0.01UF

0402

C52

0.01UF

0402

D3

1

IN0

3

IN1

4

IN2

6

IN3

ESDA5V3SC6

USB0\_DM

USB0\_DP

USB0\_ID

R23

1M

0603

C32

0.1UF

0402

C44

0.01UF

0402

C53

0.01UF

0402

GND0

GND1

C23

0.01UF

0402

C60

0.01UF

0402

C45

0.01UF

0402

Title

Size

C

Date

2

5

FER1

600

1206

C33

0.01UF

0402

C46

0.01UF

0402

ANALOG

R22

0

0805

D5

IN0

IN1

IN2

IN3

NC0

NC1

3

8

GND1

9

NC2

10

NC3

ESD7004

DFN50P250X100-10N

C36

C37

0.01UF

0.01UF

0402

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

Proc Decoupling, USB0

A0450-2013

04/04/2014

Sheet

Board No.

C34

0.01UF

0402

R161

THERM

1206

R1

VARISTOR

0603

C35

0.01UF

0402

C24

4.7UF

0805

1

2

4

5

6

7

D

D

GND0

USB0\_VBUS

5

of Rev

1.0

13

1

2

3

4

1

2

3

4

A

PB\_10/SPI2\_CLK/TRACE0\_CLK/SMC0\_D10/TM0\_ACLK4

PB\_11/SPI2\_MISO/TRACE0\_D04/SMC0\_D11

RF\_SPI2\_SEL1\_EN

PB\_15/SPI2\_SEL1/TRACE0\_D00/SMC0\_D15/SPI2\_SS

RF\_SPI2\_SEL2\_EN

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

A

RF Wireless

3.3V

J3

2

4

6

8

3.3V

R126

10K

0402

C125

0.1UF

0402

3.3V

1

3

5

7

R127

10K

0402

U28

1

2

1

2

OE

A

PI3A125

SC70\_5

U29

OE

A

PI3A125

SC70\_5

C126

0.1UF

0402

RF\_SPI2\_CS

PB\_12/SPI2\_MOSI/TRACE0\_D03/SMC0\_D12/SYS\_WAKE2

PC\_14/SPT1\_BTDV/MSI0\_INT

3.3V

C149

10UF

0603

B

4

B

4

C148

0.1UF

0402

3.3V

R128

10K

0402

RF\_SPI2\_CS

B

B

PC\_08/SPT0\_AD0/SPI0\_D2/MSI0\_D0

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

PC\_07/SPT0\_BFS/SPI0\_MOSI/MSI0\_D2/TM0\_ACI2

PC\_06/SPT0\_BD0/SPI0\_MISO/MSI0\_D3

PC\_10/SPT1\_BCLK/MSI0\_D4/SPI1\_SEL3/TM0\_ACLK1

PC\_11/SPT1\_BFS/MSI0\_D5/SPI0\_SEL3

PC\_12/SPT1\_BD0/MSI0\_D6

PC\_13/SPT1\_BD1/MSI0\_D7

1

2

3

4

5

6

7

8

SD\_CD\_EN

PA\_08/EPPI0\_D11/MSI0\_CD/SPT1\_ACLK/SMC0\_A01

SD\_WP\_EN

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

RN1

R1A

R2A

R3A

R4A

R5A

R6A

R7A

R8A

33

RNS003

PC\_09/SPT0\_ACLK/SPI0\_D3/MSI0\_CLK/TM0\_ACLK2

PC\_05/SPT0\_AFS/TM0\_TMR3/MSI0\_CMD

3.3V

R129

10K

0402

R125

10K

0402

R1B

R2B

R3B

R4B

R5B

R6B

R7B

R8B

16

15

14

13

12

11

10

9

U26

1

OE

2

A

PI3A125

SC70\_5

U27

1

OE

2

A

PI3A125

SC70\_5

C

3.3V

R180

100K

R181

100K

0402

0402

R121

0402

R130

0402

B

4

B

4

R182

100K

0402

C

R183

100K

0402

33

33

SD\_CD

SD\_WP

SD\_CD

SD\_WP

3.3V

R124

10K

0402

R122

10K

0402

3.3V

Title

Size

C

Date R123

10K

0402

C127

0.1UF

0402

3.3V

R187

100K

0402

C128

0.1UF

0402

ANALOG

J6

DAT0

DAT1

DAT2

DAT3

DAT4

DAT5

DAT6

DAT7

CLK

CMD

MINI\_SD\_DAT0

MINI\_SD\_DAT1

MINI\_SD\_DAT2

MINI\_SD\_DAT3

MINI\_SD\_CLK

MINI\_SD\_CMD

CD

WP

GND1

GND2

GND3

GND4

CON067

GND5

GND6

27

21

18

6

3

"SD CARD"

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

RF Wireless, SD Conn

A0450-2013

04/04/2014

Sheet

6

28

Board No.

R184

100K

0402

R185

100K

0402

R186

100K

0402

7

8

9

1

10

11

12

13

5

2

22

23

24

16

20

17

15

14

D

SD CARD

3.3V

4

19

VDD1

VDD2

D

C123

0.01UF

0402

of C124

10UF

0805

Rev

1.0

13

1

2

3

4

1

2

3

4

A

A

CAN0\_ERR\_EN

PB\_02/EPPI0\_D05/SPT1\_BD0/SPI0\_MOSI/SMC0\_D05

CAN0\_TX\_EN

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

CAN0\_RX\_EN

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

3.3V

C76

0.1UF

C75

0.1UF

0402

0402

CAN1\_ERR\_EN

PB\_03/EPPI0\_D04/SPT1\_BD1/SPI0\_D2/SMC0\_D04

CAN1\_TX\_EN

PA\_13/EPPI0\_FS2/CAN1\_TX/SMC0\_ARE/CNT0\_ZM

CAN1\_RX\_EN

PA\_12/EPPI0\_FS1/CAN1\_RX/SMC0\_AOE/TM0\_ACI6/SYS\_WAKE4

3.3V

C68

0.1UF

0402

C67

0.1UF

0402

3.3V

R173

10K

0402

R44

10K

0402

DNP

C66

0.1UF

0402

3.3V

R41

10K

0402

R42

10K

0402

C74

0.1UF

0402

R43

10K

0402

R45

10K

0402

R33

10K

0402

U6

1 OE

2 A

PI3A125

SC70\_5

U10

1 OE

2 A

PI3A125

SC70\_5

U11

1 OE

2 A

PI3A125

SC70\_5

U9

1 OE

2 A

PI3A125

SC70\_5

U7

1 OE

2 A

PI3A125

SC70\_5

U8

1 OE

2 A

PI3A125

SC70\_5

B

B

B 4

B 4

B 4

B 4

B 4

B 4

CAN0\_EN

CAN0\_STB

CAN0\_ERR

CAN0\_TX

CAN0\_RX

3.3V

C65

0.01UF

0402

CAN1\_EN

CAN1\_STB

CAN1\_ERR

CAN1\_TX

CAN1\_RX

3.3V

C73

0.01UF

0402

3.3V

R29

10K

0402

5V

3.3V

R37

10K

0402

5V

R31

10K

0402

C61

0.01UF

0402

R39

10K

0402

C69

0.01UF

0402

U46

6

EN

14

STB

8

ERR

1

TXD

4

RXD

TJA1041

INH

WAKE

C

7

9

CANH

13

11

SPLIT

CANL

12

GND

2

SOIC14

CAN0

5V

5

VIO

3

VDD

10

VBAT

U47

6

EN

14

STB

8

ERR

1

TXD

4

RXD

TJA1041

INH

WAKE

7

9

CANH

13

11

SPLIT

CANL

12

GND

2

SOIC14

CAN1

5

VIO

3

VDD

5V

10

VBAT

C

C63

100PF

0603

C64

4700PF

0603

C62

100PF

0603

C71

100PF

0603

C72

4700PF

0603

C70

100PF

0603

R26

60.4

0603

R32

60.4

0603

R34

60.4

0603

R40

60.4

0603

R27

10

0603

R30

10

0603

R35

10

0603

R38

10

0603

Title

Size

C

Date

3.3V

R28

10K

0402

DNP

J4

1

2

3

4

CON039

RJ11

"CAN1"

3.3V

R36

10K

0402

DNP

J5

1

2

3

4

CON039

RJ11

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

CAN0, CAN1

A0450-2013

Sheet

Board No.

"CAN0"

04/04/2014

D

7

of Rev

1.0

13

1

2

3

4

1

2

3

4

A

A

"USB to UART"

P6

VCC

D-

D+

GND

SHGND1

SHGND2

CON069

1

2

3

5

6

7

C95

0.1UF

0402

1

3

4

6

D4

IN0

IN1

IN2

GND0

GND1

IN3

ESDA5V3SC6

FER3

600

1206

USB\_UART\_DM

USB\_UART\_DP

R194

C150

1M

0603

0.01UF

0402

2

5

FER2

600

1206

C145

4.7UF

0603

C146

0.1UF

0402

1

2

4

5

6

7

D6

IN0

IN1

IN2

IN3

NC0

NC1

GND0

GND1

NC2

NC3

3

8

9

10

ESD7004

DFN50P250X100-10N

R61

0402

FT232\_3P3V

B

B

C96

0.1UF

0402

0

C77

0.01UF

0402

U45

1

VCCIO

19

VCC

15

USBM

14

USBP

18

RESET

27

28

OSCI

OSCO

16

3V3OUT

24

AGND

4

17

DGND1

DGND2

DGND3

20

26

33

TEST

EPAD

FT232RQ

QFN50P500X500-33NA

TXD

RXD

RTS

CTS

DTR

DSR

DCD

RI

CBUS0

CBUS1

CBUS2

CBUS3

CBUS4

30

2

32

8

31

6

7

3

22

21

10

11

9

C

3.3V

R49

10K

0402

3.3V

C78

0.1UF

0402

C

R50

10K

0402

C79

0.1UF

0402

4

B

4

B

4

B

4

B

C80

0.1UF

0402

U12

OE

1

2

A

PI3A125

SC70\_5

U13

OE

1

2

A

PI3A125

SC70\_5

U50

OE

1

2

A

PI3A125

SC70\_5

U51

OE

1

2

A

PI3A125

SC70\_5

C81

0.1UF

0402

R51

10K

0402

R174

10K

0402

R52

10K

0402

D

UART0\_TX is pulled up on the EI3 page with WAKE pullups

UART0\_EN

PB\_09/UART0\_RX/EPPI0\_D17/SPI2\_SEL3/SMC0\_D09/TM0\_ACI3

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

UART0CTS\_EN

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

UART0RTS\_EN

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

ANALOG

DEVICES

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | ADSP-BF707 EZ-BOARD UART0, USB to UART | ADSP-BF707 EZ-BOARD UART0, USB to UART |
| - | - | - |
| C Size | Board No. | Rev 1.0 |
| Date | 04/04/2014 | of 13 |

D

1

2

3

4

1

2

3

4

A

A

B

<!-- image -->

B

C

<!-- image -->

<!-- image -->

D

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | ADSP-BF707 EZ-BOARD SoftConfig | ADSP-BF707 EZ-BOARD SoftConfig |
| - | - | - |
| C Size | Board No. | Rev 1.0 |
| Date | 04/04/2014 | of 13 9 |

D

C

1

2

3

4

1

2

3

4

A

A

PA\_14/EPPI0\_CLK/SPI1\_SEL4/SMC0\_AWE/TM0\_ACLK5

PA\_13/EPPI0\_FS2/CAN1\_TX/SMC0\_ARE/CNT0\_ZM

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

PB\_05/EPPI0\_D02/SPT0\_BD0/SPI0\_SEL5/SMC0\_D02

PB\_03/EPPI0\_D04/SPT1\_BD1/SPI0\_D2/SMC0\_D04

PB\_01/EPPI0\_D06/SPT1\_BFS/SPI0\_MISO/SMC0\_D06/TM0\_ACI1

PA\_11/EPPI0\_D08/TM0\_TMR6/SPT1\_AD1/SMC0\_A04

PA\_09/EPPI0\_D10/TM0\_TMR4/SPT1\_AFS/SMC0\_A02

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

PC\_01/UART1\_RX/SPT0\_BD1/EPPI0\_D14/SMC0\_A09/TM0\_ACI4

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

PC\_12/SPT1\_BD0/MSI0\_D6

PC\_09/SPT0\_ACLK/SPI0\_D3/MSI0\_CLK/TM0\_ACLK2

PC\_05/SPT0\_AFS/TM0\_TMR3/MSI0\_CMD

PA\_15/EPPI0\_FS3/SPT0\_ATDV/SPT0\_BTDV/SMC0\_AMS0/CNT0\_UD

PC\_08/SPT0\_AD0/SPI0\_D2/MSI0\_D0

PC\_00/UART1\_TX/SPT0\_AD1/EPPI0\_D15

PC\_13/SPT1\_BD1/MSI0\_D7

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

PC\_06/SPT0\_BD0/SPI0\_MISO/MSI0\_D3

PC\_08/SPT0\_AD0/SPI0\_D2/MSI0\_D0

PA\_05/TM0\_TMR0/SPI0\_SEL1/SMC0\_A07/SPI0\_SS

PC\_11/SPT1\_BFS/MSI0\_D5/SPI0\_SEL3

R90

10K

0402

TWI0\_SCL

TWI0\_SDA

PA\_00/SPI1\_CLK/TRACE0\_D07/SMC0\_ABE0

PA\_01/SPI1\_MISO/TRACE0\_D06/SMC0\_ABE1

PA\_02/SPI1\_MOSI/TRACE0\_D05/SMC0\_AMS1

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

PA\_04/SPI1\_SEL1/TM0\_TMR7/SPI2\_RDY/SMC0\_A08/SPI1\_SS

PA\_07/TM0\_TMR2/SPT1\_BTDV/SPT1\_ATDV/SMC0\_A05/CNT0\_DG

PB\_09/UART0\_RX/EPPI0\_D17/SPI2\_SEL3/SMC0\_D09/TM0\_ACI3

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

EI3\_RESET\_IN

5V

SYS\_CLKOUT

94

95

101

102

103

105

106

107

108

12

111

112

113

114

99

87

89

29

88

32

35

82

83

33

39

37

61

56

79

80

43

44

45

47

48

49

59

65

60

71

1

120

3

6

17

28

40

52

63

75

86

98

109

117

2

22

25

53

55

67

70

97

119

P1A

PPI0\_CLK

PPI0\_FS2

PPI0\_D0

PPI0\_D2

PPI0\_D4

PPI0\_D6

PPI0\_D8

PPI0\_D10

PPI0\_D12

PPI0\_D14

PPI0\_D16

PPI0\_D18

PPI0\_D20

PPI0\_D22

PPI0\_INT

SPORT0\_CLK

SPORT0\_FS

SPORT0\_TDV

SPORT0\_D0

SPORT0\_D1

SPORT\_INT

SPI0\_CLK

SPI0\_MISO

SPI0\_D2

SPI0\_SEL1/SPI0\_SS*

SPI0\_SEL\_B

EXT\_BOOT

TWI0\_A0*

SCL0*

SDA0*

GPIO0

GPIO2

GPIO4

GPIO6

TMR\_A

TMR\_C

UART0\_RX

WAKE*

RESET\_IN*

CLKOUT

VIN

PS\_IN

GND1

GND3

GND5

GND7

GND9

GND11

GND13

GND15

GND17

GND19

GND21

GND23

RSVD1

RSVD3

RSVD5

RSVD7

RSVD9

RSVD11

RSVD13

RSVD15

RSVD17

HIROSE\_FX8-120P-SV1(91)

B

27

PPI0\_FS1

26

PPI0\_FS3

20

PPI0\_D1

19

PPI0\_D3

18

PPI0\_D5

16

PPI0\_D7

15

PPI0\_D9

14

PPI0\_D11

13

PPI0\_D13

110

PPI0\_D15

10

PPI0\_D17

9

PPI0\_D19

8

PPI0\_D21

7

PPI0\_D23

92

SPORT1\_CLK

90

SPORT1\_FS

30

SPORT1\_TDV

SPORT1\_D0

91

31

SPORT1\_D1

SPI0\_RDY

50

84

SPI0\_MOSI

34

SPI0\_D3

85

SPI0\_SEL\_A

38

SPI0\_SEL\_C

SCL1*

42

SDA1*

41

78

GPIO1

77

GPIO3

76

GPIO5

74

GPIO7*

TMR\_B

73

TMR\_D*

72

62

UART0\_TX

SLEEP*

RESET\_OUT*

64

57

USB\_VCC

5

116

VIO

GND2

GND4

GND6

4

11

23

GND8

36

46

GND10

58

GND12

69

GND14

GND16

81

93

GND18

104

GND20

115

GND22

118

GND24

RSVD2

RSVD4

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

21

24

51

54

66

68

96

100

B

PA\_12/EPPI0\_FS1/CAN1\_RX/SMC0\_AOE/TM0\_ACI6/SYS\_WAKE4

PA\_15/EPPI0\_FS3/SPT0\_ATDV/SPT0\_BTDV/SMC0\_AMS0/CNT0\_UD

PB\_06/EPPI0\_D01/SPT0\_BFS/SPI0\_SEL6/SMC0\_D01/TM0\_CLK

PB\_04/EPPI0\_D03/SPT0\_BCLK/SPI0\_SEL4/SMC0\_D03/TM0\_ACLK6

PB\_02/EPPI0\_D05/SPT1\_BD0/SPI0\_MOSI/SMC0\_D05

PB\_00/EPPI0\_D07/SPT1\_BCLK/SPI0\_CLK/SMC0\_D07/TM0\_ACLK3

PA\_10/EPPI0\_D09/TM0\_TMR5/SPT1\_AD0/SMC0\_A03

PA\_08/EPPI0\_D11/MSI0\_CD/SPT1\_ACLK/SMC0\_A01

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

PC\_00/UART1\_TX/SPT0\_AD1/EPPI0\_D15

PB\_09/UART0\_RX/EPPI0\_D17/SPI2\_SEL3/SMC0\_D09/TM0\_ACI3

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

PC\_07/SPT0\_BFS/SPI0\_MOSI/MSI0\_D2/TM0\_ACI2

PA\_15/EPPI0\_FS3/SPT0\_ATDV/SPT0\_BTDV/SMC0\_AMS0/CNT0\_UD

PC\_06/SPT0\_BD0/SPI0\_MISO/MSI0\_D3

PC\_01/UART1\_RX/SPT0\_BD1/EPPI0\_D14/SMC0\_A09/TM0\_ACI4

PA\_06/TM0\_TMR1/SPI0\_SEL2/SPI0\_RDY/SMC0\_A06

PC\_07/SPT0\_BFS/SPI0\_MOSI/MSI0\_D2/TM0\_ACI2

PC\_09/SPT0\_ACLK/SPI0\_D3/MSI0\_CLK/TM0\_ACLK2

PA\_06/TM0\_TMR1/SPI0\_SEL2/SPI0\_RDY/SMC0\_A06

PB\_05/EPPI0\_D02/SPT0\_BD0/SPI0\_SEL5/SMC0\_D02

TWI0\_SCL

TWI0\_SDA

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

PC\_12/SPT1\_BD0/MSI0\_D6

PC\_13/SPT1\_BD1/MSI0\_D7

PC\_14/SPT1\_BTDV/MSI0\_INT

PA\_05/TM0\_TMR0/SPI0\_SEL1/SMC0\_A07/SPI0\_SS

PC\_05/SPT0\_AFS/TM0\_TMR3/MSI0\_CMD

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

SYS\_EXTWAKE

SYS\_HWRST

3.3V

C

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

PB\_08/UART0\_TX/EPPI0\_D16/SPI2\_SEL2/SMC0\_D08/SYS\_WAKE1

PB\_12/SPI2\_MOSI/TRACE0\_D03/SMC0\_D12/SYS\_WAKE2

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

PA\_12/EPPI0\_FS1/CAN1\_RX/SMC0\_AOE/TM0\_ACI6/SYS\_WAKE4

Title

Size

C

Date

C

3.3V

R142

10K

R143

10K

R144

10K

R196

10K

0402

0402

0402

0402

ANALOG

R197

10K

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

EI3 1A Conn

A0450-2013

D

Board No.

04/04/2014

D

Sheet

10

of Rev

1.0

13

1

2

3

4

1

2

3

4

A

B

<!-- image -->

A

B

C

PA\_15/EPPI0\_FS3/SPT0\_ATDV/SPT0\_BTDV/SMC0\_AMS0/CNT0\_UD

PA\_03/SPI1\_SEL2/SPI1\_RDY/SMC0\_ARDY

PA\_11/EPPI0\_D08/TM0\_TMR6/SPT1\_AD1/SMC0\_A04

PA\_06/TM0\_TMR1/SPI0\_SEL2/SPI0\_RDY/SMC0\_A06

PA\_04/SPI1\_SEL1/TM0\_TMR7/SPI2\_RDY/SMC0\_A08/SPI1\_SS

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

PA\_01/SPI1\_MISO/TRACE0\_D06/SMC0\_ABE1

5V

C

P1C

8

ASYNC\_AMS0

10

ASYNC\_AMS3

21

ASYNC\_ARDY

22

ASYNC\_BR

26

ASYNC\_A4

29

ASYNC\_A6

31

ASYNC\_A8

33

ASYNC\_A10

35

ASYNC\_A12

38

ASYNC\_A14

41

ASYNC\_A16

43

ASYNC\_A18

45

ASYNC\_A20

95

ASYNC\_A22

97

ASYNC\_A24

101

ASYNC\_D16

102

ASYNC\_D18

103

ASYNC\_D20

105

ASYNC\_D22

106

ASYNC\_D24

107

ASYNC\_D26

108

ASYNC\_D28

110

ASYNC\_D31

112

ASYNC\_ABE1

47

PWM0\_AH

49

PWM0\_BH

51

PWM0\_CH

54

PWM0\_DH

57

PWM0\_TRIP0

56

PWM0\_SYNC

73

ACM0\_CLK

64

ACM0\_A0

66

ACM0\_A2

68

ACM0\_A4

72

ACM0\_T1

1

VIN

120

PS\_IN

3

GND1

6

GND3

17

GND5

28

GND7

40

GND9

52

GND11

63

GND13

75

GND15

86

GND17

98

GND19

109

GND21

117

GND23

2

RSVD1

61

RSVD3

74

RSVD5

77

RSVD7

79

RSVD9

82

RSVD11

84

RSVD13

87

RSVD15

89

RSVD17

91

RSVD19

100

RSVD21

114

RSVD25

HIROSE\_FX8-120P-SV1(91)

Title

Size

C

Date Board No.

9

ASYNC\_AMS2

7

ASYNC\_AOE

25

ASYNC\_BGH

24

ASYNC\_BG

27

ASYNC\_A5

30

ASYNC\_A7

32

ASYNC\_A9

34

ASYNC\_A11

37

ASYNC\_A13

39

ASYNC\_A15

42

ASYNC\_A17

44

ASYNC\_A19

94

ASYNC\_A21

96

ASYNC\_A23

99

ASYNC\_A25

20

ASYNC\_D17

19

ASYNC\_D19

18

ASYNC\_D21

16

ASYNC\_D23

15

ASYNC\_D25

14

ASYNC\_D27

13

ASYNC\_D29

12

ASYNC\_D30

111

ASYNCH\_ABE0

48

PWM0\_AL

50

PWM0\_BL

53

PWM0\_CL

55

PWM0\_DL

59

PWM0\_TRIP1

ACM0\_FS

70

ACM0\_A1

65

ACM0\_A3

67

71

ACM0\_T0

USB\_VCC

5

VIO

GND2

GND4

GND6

116

4

11

23

GND8

36

46

GND10

58

GND12

69

GND14

GND16

81

93

GND18

104

GND20

115

GND22

118

GND24

60

RSVD2

62

RSVD4

76

RSVD6

78

RSVD8

80

RSVD10

83

RSVD12

85

RSVD14

88

RSVD16

90

RSVD18

92

RSVD20

113

RSVD24

119

RSVD26

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

EI3 1B, 1C Conn

A0450-2013

Sheet

04/04/2014

D

PA\_12/EPPI0\_FS1/CAN1\_RX/SMC0\_AOE/TM0\_ACI6/SYS\_WAKE4

PA\_07/TM0\_TMR2/SPT1\_BTDV/SPT1\_ATDV/SMC0\_A05/CNT0\_DG

PA\_05/TM0\_TMR0/SPI0\_SEL1/SMC0\_A07/SPI0\_SS

PC\_01/UART1\_RX/SPT0\_BD1/EPPI0\_D14/SMC0\_A09/TM0\_ACI4

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

PA\_00/SPI1\_CLK/TRACE0\_D07/SMC0\_ABE0

3.3V

D

11

of Rev

1.0

13

1

2

3

4

1

2

3

4

LABEL "PB1"

SW4

MOMENTARY

SWT024

LABEL "PB2"

SW3

MOMENTARY

SWT024

3.3V

R46

10K

0402

U30

1

74LVC14A

SOIC14

2

A

R74

100

0402

R73

100

0402

A

R67

10K

0402

U30

3

74LVC14A

SOIC14

4

3.3V

R71

10K

0402

9

C100

1UF

0402

R70

10K

0402

C101

1UF

0402

U30

8

74LVC14A

SOIC14

3.3V

R178

10K

0402

DNP

R177

0

0402

5

U30

74LVC14A

SOIC14

R47

10K

0402

U30

11

74LVC14A

SOIC14

10

6

R68

33

0402

5

1

4

2

R75

33

0402

U49

V+

TRIG

DIV

GND

LTC6993-1

SOT95P280-6N

R48

10K

0402

U30

13

74LVC14A

SOIC14

R176

0

0402

DNP

OUT

SET

4

U21

B

6

3

12

OE

A

PI3A125

SC70\_5

U22

4

B

R175

0

0402

R179

750.0K

0603

3.3V

1

2

R72

10K

0402

OE

1

A

2

PI3A125

SC70\_5

3.3V

C102

0.01UF

0402

B

TP5

PUSHBUTTON2\_EN

PB\_07/EPPI0\_D00/SPT0\_BD1/SPI0\_D3/SMC0\_D00/SYS\_WAKE0

3.3V

C104

0.01UF

0402

C103

0.01UF

0402

R77

10K

0402

C147

0.01UF

0402

B

LED1\_GPIO1\_EN

PA\_00/SPI1\_CLK/TRACE0\_D07/SMC0\_ABE0

LED2\_GPIO2\_EN

PA\_01/SPI1\_MISO/TRACE0\_D06/SMC0\_ABE1

LED3\_GPIO3\_EN

PB\_01/EPPI0\_D06/SPT1\_BFS/SPI0\_MISO/SMC0\_D06/TM0\_ACI1

PUSHBUTTON1\_EN

PA\_02/SPI1\_MOSI/TRACE0\_D05/SMC0\_AMS1

R87

10K

0402

R85

10K

0402

R88

10K

0402

3.3V

U23

1 OE

2 A

PI3A125

SC70\_5

U24

1 OE

2 A

PI3A125

SC70\_5

U25

1 OE

2 A

PI3A125

SC70\_5

C108

0.01UF

0402

B 4

B 4

B 4

C106

0.01UF

0402

TARGET\_RESET

EI3\_RESET\_IN

C

C

R86

10K

0402

C107

0.01UF

0402

3.3V

R78

10K

0402

R84

10K

0402

R79

10K

0402

1

2

R89

10K

0402

U42

4

SN74LVC1G08

SOT23-5

SW2

MOMENTARY

SWT024

"RESET"

U2

2

1A1

4

1A2

6

1A3

8

1A4

11

13

15

2A1

2A2

2A3

17

2A4

1

OE1

19

OE2

IDT74FCT3244APY

SSOP20

3.3V

R65

10K

0402

1

2

Title

Size

C

Date Board No.

U44

4

SN74LVC1G08

SOT23-5

18

1Y1

16

1Y2

14

1Y3

12

1Y4

9

2Y1

7

2Y2

5

2Y3

3

2Y4

C109

0.01UF

0402

R63

10K

0402

3.3V

4

3

U37

VCC

LED5

YELLOW

LED\_0603

R80

330.0

0402

"RESET"

RESET

2

MR

GND

ADM6315

SOT143

C98

C97

0.01UF

0.01UF

0402

0402

ANALOG

C99

0.01UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

Push Buttons, LEDs and Reset

A0450-2013

04/04/2014

Sheet

12

of

1

D

LED4

YELLOW

LED\_0603

R81

330.0

0402

3.3V

LED6

RED

LED\_0603

R62

330.0

0402

D

LED3

YELLOW

LED\_0603

R82

330.0

0402

3.3V

POWER

LED2

GREEN

LED\_0603

R83

330.0

0402

SYS\_HWRST

R64

10K

0402

Rev

1.0

13

1

2

3

4

1

2

3

4

P13

1

POWER

CON045

"5V"

SHGND

SYS\_EXTWAKE

2

3

C112

1000PF

1206

11

12

14

15

1

2

3

17

A

U48

IN-1

IN+1

IN-2

IN+2

IN-3

IN+3

GND

EPAD

VPU

VS

SCL

SDA

WARNING

CRITICAL

PV

TC

A0

INA3221

QFN65P400X400-17N

A

F1

3A

FUS004

C114

1000PF

1206

SHGND

5V

D7

MBRS540T3G

SMC

FER5

600

1206

FER4

600

1206

R114

0402

C122

4.7UF

0805

C121

4.7UF

0805

0

C120

1UF

0603

TWI address 1000 000x

where x is the R/W bit. Read - 1, Write - 0

3.3V

3.3V

3V\_SOURCE

VDD\_INT

VDD\_INT\_SOURCE

VDD\_EXT

3V\_SOURCE

16

4

6

7

8

9

10

13

5

R93

10K

0402

DNP

R103

10K

0402

FER6

190

FER002

4

1

R98

10K

0402

3

2

R109

10K

0402

DNP

R110

10K

0402

TP6

R99

10K

0402

3.3V

R115

0

0402

DNP

R102

0402

C82

1UF

C113

10UF

1210

VR1

17

16

12

14

13

3

7

5

21

22

6

0603

TWI0\_SCL

TWI0\_SDA

AVIN

VIN1

EN1

PGND1

MODE

VIN2

EN2

PGND2

VIN3

EN3

NC

ADP5024

QFN50P400X400-25N

0

DNP

PB\_02/EPPI0\_D05/SPT1\_BD0/SPI0\_MOSI/SMC0\_D05

3.3V

5V

C110

0.01UF

0402

D2

GSOT05

SOT23-3

BUCK1

BUCK2

LDO

AGND1

1

AGND2

2

B

AGND3

18

AGND4

23

AGND5

24

B

VOUT1

SW1

FB1

VOUT2

SW2

FB2

VOUT3

FB3

EPAD

25

USB0\_VBC

5V

10

15

11

9

4

8

20

19

L2

1UH

INDC2016

R116

0402

R118

10.0K

0402

L1

1UH

IND\_LQH32P

R101

0402

R113

10.0K

0402

R111

0

0402

CT1

150UF

D

USB0\_VBUS\_EN

U40

7

1

IN1

EN

12.0K

C115

1UF

0805

SJ2

SHORTING

JUMPER

DEFAULT=INSTALLED

VDD\_INT\_SOURCE

R117

0402

R119

15.0K

0402

VDD\_DMC0

VDD\_DMC0\_SOURCE

C118

10UF

0603

56.0K

3.3V

6

OUT1

8

OUT2

2

GND

FLG

3

MIC2025-1

SOIC8

1.1V

"VDD\_INT"

P8

1

IDC2X1

R92

0.05

1206

C119

10UF

0603

39.0K

U31

9

VS

12

13

11

10

17

IN-

IN+

BUS

GND

EPAD

SCL

SDA

ALERT

A0

A1

INA230

QFN50P300X300-17N

2

C116

1UF

0805

"3.3V"

VDD\_INT

TP10

3V\_SOURCE

1.8V

"VDD\_DMC0"

P12

VDD\_DMC0\_SOURCE

C117

C152

10UF

IDC2X1

R120

0.05

1206

0.1UF

0603

0402

TWI address 1000 001x

where x is the R/W bit. Read - 1, Write - 0

3.3V

R100

R94

10K

0402

C

10K

0402

DNP

R96

10K

0402

R95

10K

0402

R104

0402

R97

10K

0402

DNP

1

5

4

3

2

1

P11

1

IDC2X1

R112

0.05

1206

C

Remove P11 when measuring USB\_VBUS

SJ5

SHORTING

JUMPER

DEFAULT=INSTALLED

2

USB0\_VBUS

USB0\_VBUS\_EN

P9

1

2

TP18

"USB0\_VBUS"

IDC2X1

R105

0.05

1206

"VDD\_EXT"

P10

1

2

IDC2X1

R106

0.05

1206

VDD\_DMC0

2

TWI0\_SCL

TWI0\_SDA

3.3V

0

DNP

C111

0.01UF

0402

3.3V

R108

10K

0402

DNP

R107

10K

0402

DNP

Remove jumpers when measuring power

3.3V

SJ1

SHORTING

JUMPER

DEFAULT=INSTALLED

SJ4

SHORTING

JUMPER

DEFAULT=INSTALLED

SJ3

SHORTING

JUMPER

DEFAULT=INSTALLED

VDD\_EXT

TP12

TP11

PB\_03/EPPI0\_D04/SPT1\_BD1/SPI0\_D2/SMC0\_D04

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF707 EZ-BOARD

Power

A0450-2013

D

Title

Size

C

Date Board No.

04/04/2014

D

GND Test Points are scattered on PCB for Test Measurement Purposes.

LABEL "GND" ON ALL TPs

TP17

TP16

TP15

TP14

TP13

GP1

LOOP\_2838

Sheet

13

of Rev

1.0

13

1

2

3

4

## I INDEX

| A ADSP-BF707 processor, x architecture, of this EZ-KIT Lite, 2-2 | connectors (continued) P5 (USB), 2-23 P6 (USB to UART), 2-22 contents, of this EZ-KIT Lite package, 1-2 |
| - | - |
| B bill |  |
| of materials, A-1 board schematic (ADSP-BF707), B-1 boot mode select switch (SW1), 2-17 bus switch, 2-5 example, 2-6 C CAN0 connector (J4), 2-24 CAN0 interface, 1-10 CAN1 connector (J5), 2-25 CAN1 interface, 1-11 configuration, of this EZ-KIT Lite, 1-3 connectors, 2-21 diagram of locations, 2-21 J3 (RF wireless), 2-23 J4 (CAN0), 2-24 J5 (CAN1), 2-25 J6 (SD), 2-24 J7, J8, J9 (HADC SMC), 2-23 JP1 (HADC), 2-24 P13 (power), 2-22 P1A-C (expansion interface III), 2-22 P2 (TRACE and JTAG/SWD/SWO), | D DDR2 memory, 1-8 debug interface, 1-12 default configuration, of this EZ-KIT Lite, 1-3 default jumper and switch settings, 1-4 default processor interface availability, 2-7 design reference information, 1-15 E EngineerZone, xvii evaluation license, 1-8 example programs, 1-14 expansion interface, 1-13 expansion interface III connectors (P1A-C), 2-22 F FET switches, 2-4 example, 2-4 G general-purpose I/O pins (GPIO), 2-20 |

## Index

| H | P |
| - | - |
| HADC, 1-10 HADC connector (JP1), 2-24 HADC SMC connectors (J7, J8, J9), housekeeping ADC, 1-10 | package contents, 1-2 power architecture, 1-13 |
| 2-23 | LED (LED2), 2-20 |
| I | measurements, 1-14 power connector (P13), 2-22 |
| installation, of this EZ-KIT Lite, 1-4, interface CAN0, 1-10 CAN1, 1-11 debug, 1-12 SD, 1-12 UART0, 1-10 | power jumpers, listing, 2-18 power jumpers (P8-12, P14-18), 2-18 power-on-self test (POST), 1-12 product overview, x programming SoftConfig switches, 2-8 push buttons and switches, 2-16 |
| 1-5 USB, 1-11 J |  |
| JTAG/SWD/SWO connector (P3), 2-25 jumpers diagram of locations, 2-18 L LEDs, 2-19 diagram of locations, 2-19 LED1 (SYS_FAULT), 2-20 LED2 (power), 2-20 LED3-5 (GPIO), 2-20 LED6 (reset), 2-20 license restrictions, 1-8 | R reset LED (LED6), 2-20 reset push button switch (SW2), 2-17 RF wireless connector (J3), 2-23 B-1 |
|  | S schematic, of ADSP-BF707 EZ-KIT Lite, SD connector (J6), 2-24 SD interface, 1-12 SoftConfig on the EZ-KIT Lite, 2-7, 2-10 overview, 2-3 programming switches, 2-8 SPI flash, 1-9 startup, of this EZ-KIT Lite, 1-6 supported tools, xvi |
| M | 2-8 SW1 (boot mode select), 2-17 SW2 (reset push button), 2-17 |
|  | SW3-4 (GPIO push buttons), |
| mechanical switch, 2-5, 2-7 | 2-17 diagram of locations, 2-16 |
|  | LED (LED1), 2-20 |
| N |  |
|  | switches programming SoftConfig, |
|  | switches, SYS_FAULT |
| notation conventions, xvii |  |
|  | 2-2 |
|  | Lite, |
|  | system architecture, of this EZ-KIT |

```
T technical support, xv TRACE and JTAG/SWD/SWO connector (P2), 2-25 U UART0 interface, 1-10 USB connector (P5), 2-23 USB interface, 1-11
```

USB to UART connector (P6), 2-22

## Index