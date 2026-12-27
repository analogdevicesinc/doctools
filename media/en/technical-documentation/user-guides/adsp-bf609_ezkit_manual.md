<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-BF609 EZ-KIT Lite ® Evaluation System Manual

Revision 1.1, May 2014

Part Number 82-000269-01

<!-- image -->

## Copyright Information

©2014 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EngineerZone, EZ-Board, EZ-Extender, EZ-KIT Lite, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-BF609 EZ-KIT Lite is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADSP-BF609 EZ-KIT Lite has been certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the ' CE ' mark.

The ADSP-BF609 EZ-KIT Lite has been appended to Analog Devices, Inc EMC Technical File (EMC TF) referenced DSPTOOLS1 , issue 2 dated June 4, 2008 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA2.043 dated August 24, 2012.

Issued by: Technology International (Europe) Limited 56 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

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
| Supported Processors | ...................................................................... xvi |
| Product Information | ...................................................................... xvi |
| Analog Devices Web Site | .......................................................... xvi |
| EngineerZone | .......................................................................... xvii |
| Related Documents | ...................................................................... xviii |
| Notation Conventions | .................................................................. xviii |

## Contents

## USING ADSP-BF609 EZ-KIT LITE

| Package Contents | ......................................................................... 1-2 |
| - | - |
| ADSP-BF609 EZ-Board | ............................................................... 1-3 |
| Default Configuration | .................................................................. 1-3 |
| Supported Operating Systems | ...................................................... 1-5 |
| System Requirements | .................................................................... 1-5 |
| EZ-KIT Lite Installation | ............................................................... 1-6 |
| EZ-KIT Lite Session Startup | ......................................................... 1-7 |
| Evaluation License ...................................................................... | 1-10 |
| Memory Map ............................................................................. | 1-10 |
| DDR2 SDRAM .......................................................................... | 1-12 |
| SPI Interface .............................................................................. | 1-13 |
| SMC Interface ............................................................................ | 1-13 |
| Ethernet Interface ....................................................................... | 1-13 |
| USB OTG HS Interface .............................................................. | 1-14 |
| CAN Interface ............................................................................ | 1-15 |
| UART Interface .......................................................................... | 1-15 |
| SD Interface ............................................................................... | 1-16 |
| Rotary Encoder Interface ............................................................ | 1-16 |
| Temperature Sensor Interface | 1-17 |
| Link Ports Interface .................................................................... | 1-18 |
| General-Purpose I/O (GPIO) | 1-18 |
| JTAG Interface ........................................................................... | 1-19 |
| Power-On-Self Test ..................................................................... | 1-20 |

## Contents

| Expansion Interface III ................................................................ | 1-20 |
| - | - |
| Power Architecture | ...................................................................... 1-21 |
| Power Measurements | ................................................................... 1-21 |
| Example Programs | ...................................................................... 1-22 |
| Reference Design Information | ..................................................... 1-22 |
| ADSP-BF609 EZ-KIT LITE HARDWARE REFERENCE |  |
| System Architecture | ...................................................................... 2-2 |
| Software-Controlled Switches (SoftConfig) | .................................... 2-3 |
| Overview of SoftConfig | ........................................................... 2-3 |
| SoftConfig on the ADSP-BF609 EZ-KIT LITE | ...................... 2-7 |
| Programming SoftConfig Switches | ........................................... 2-8 |
| Push Buttons and Switches | .......................................................... 2-18 |
| JTAG Interface Switches (SW1, SW3-5) | ................................ 2-18 |
| Boot Mode Select Switch (SW2) | ............................................ 2-20 |
| IRQ/Flag Enable Switches (SW6-7) | ....................................... 2-21 |
| Reset Switch (SW8) | ............................................................... 2-21 |
| Rotary Encoder With Momentary Switch (SW9) | .................... 2-21 |
| Wake Push Switch (SW10) | .................................................... 2-22 |
| Power Jumpers | ............................................................................ 2-22 |

## Contents

| LEDs ......................................................................................... | 2-23 |
| - | - |
| GPIO LEDs (LED1-4) ......................................................... | 2-24 |
| Thermal Limit LED (LED5) ................................................. | 2-24 |
| Power LED (LED6) .............................................................. | 2-24 |
| Reset LED (LED7) ............................................................... | 2-25 |
| SPD LED (LED6) ................................................................ | 2-25 |
| Connectors ................................................................................. | 2-25 |
| DCE UART Connector (J2) .................................................. | 2-26 |
| Link Port /JTAG Connectors (J3 and P8) .............................. | 2-26 |
| JTAG Connector (P1) ........................................................... | 2-26 |
| JTAG Connector (ZP1) ......................................................... | 2-27 |
| Expansion Interface III Connectors (P1A-C, P2A, P3A) ........ | 2-27 |
| USB Connector (P7) ............................................................. | 2-27 |
| Power Connector (P18) ......................................................... | 2-27 |
| CAN Connector (J4) ............................................................ | 2-28 |
| SD Connector (J5) ................................................................ | 2-28 |
| Ethernet Connector (J1) ....................................................... | 2-28 |
| Ethernet Connectors (P16-17) ............................................... | 2-28 |
| ADSP-BF609 EZ-KIT LITE BILL OF MATERIALS |  |
| ADSP-BF609 EZ-KIT LITE SCHEMATIC |  |

INDEX

## PREFACE

Thank you for purchasing the ADSP-BF609 EZ-KIT Lite ® , Analog Devices, Inc. low-cost evaluation system for the ADSP-BF60x Blackfin ® processors.

The ADSP-BF609 processor is a member of the Blackfin family of products, incorporating the Analog Devices/Intel Micro Signal Architecture (MSA). Blackfin processors combine a dual-MAC state-of-the-art signal processing engine, the advantages of a clean, orthogonal RISC-like microprocessor instruction set, and single-instruction, multiple-data (SIMD) multimedia capabilities into a single instruction-set architecture.

ADSP-BF60x Blackfin processors embody a new type of embedded processor designed specifically to meet the computational demands and power constraints of today's automotive systems, embedded industrial, instrumentation, and power/motor control applications.

The evaluation board is designed to be used in conjunction with the CrossCore ® Embedded Studio (CCES) development tools to test capabilities of the ADSP-BF60x Blackfin processors. The CCES development environment aids advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory

- Read and write core and peripheral registers
- Plot memory

Access to the processor from a personal computer (PC) is achieved through a USB port (when a debug agent is mounted on the EZ-KIT Lite board) or an external JTAG emulator. The USB interface provides unrestricted access to the ADSP-BF609 processor and evaluation board peripherals. Analog Devices JTAG emulators offer faster communication between the host PC and target hardware. Analog Devices carries a wide range of in-circuit emulation products. To learn more about Analog Devices emulators and processor development tools, go to: http://www.analog.com/processors/tools/ .

The ADSP-BF609 EZ-KIT Lite provides example programs to demonstrate the product capabilities.

<!-- image -->



The ADSP-BF609 EZ-KIT Lite software is part of the EZ-Board ® BSP (Board Support Package) for the Blackfin ADSP-BF60x family which needs to be installed after CrossCore Embedded Studio. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for 90 days after activation. For more information, refer to Evaluation License in this manual and the Installation Quick Reference Card .

## Product Overview

The board features:

- Analog Devices ADSP-BF609 Blackfin processor
- 349-pin LFBGA package
- 25 MHz CLKIN oscillator
- 48 MHz USB CLKIN

## Preface

- Double Data Rate Synchronous Dynamic Random-Access Memory (DDR2 SDRAM)
- Micron MT47H64M16HR-3
- 64M x 16 bit (1 Gb)
- Burst flash memory
- Micron PC28F128P33T85B
- 16M x 16-bit (32 MB) flash memory
- Quad Serial Peripheral Interface (SPI)
- Winbond W25Q32
- 32 Mb serial flash memory
- Ethernet PHY
- National Semiconductor
- DP83848C 10/100 PHY
- Two LEDs integrated into the RJ-45 connector: link/activity
- Universal Asynchronous Receiver/Transmitter (UART)
- ADM3315 RS-232 line driver/receiver
- DB9 female connector
- Temp sensor
- On Semiconductor
- ADM1032 two-wire sensor

## Product Overview

- Controller Area Network (CAN)
- NXP TJA1041
- RJ-11 connector
- Debug interface
- JTAG header for use with ADI emulators
- Standalone debug agent
- LEDs
- Eight LEDs: one power (green), one board reset (red), one temperature limit (amber), Ethernet speed (green), and four general-purpose (amber)
- Push buttons
- Four push buttons: one reset, one wake, and two IRQ/flag
- Expansion Interface 3 (EI3)
- Next generation of the expansion interface design, provides access to most of the processor signals
- Power supply
- CE approved
- 5V @ 3.6 Amps
- Other features
- Link port connectors
- SD/MMC memory connector
- Rotary encoder
- MP JTAG in and out connectors
- 0.05-ohm resistors for processor current measurement

- JTAG ICE 14-pin header
- USB cable

Traditional mechanical switches for changing the board's factory setup have been removed in favor of I 2 C controlled software switches. The only remaining mechanical switches are the JTAG switches, boot mode switch, and push buttons. The JTAG switches are provided for setting up single-processor JTAG communications or multiple-processor configurations.

For information about the hardware components of the EZ-KIT Lite, refer to ADSP-BF609 EZ-KIT Lite Bill Of Materials.

## Purpose of This Manual

The ADSP-BF609 EZ-KIT Lite Evaluation System Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the ADSP-BF609 EZ-KIT Lite. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts (such as the ADSP-BF60x Blackfin Processor Hardware Reference and Blackfin Processor Programming Reference ) that describe your target architecture.

Programmers who are unfamiliar with CrossCore Embedded Studio should refer to the CCES online help.

## Manual Contents

The manual consists of:

- Chapter 1, Using ADSP-BF609 EZ-KIT Lite. Describes EZ-KIT Lite functionality from a programmer's perspective and provides a simplified memory map of the processor.
- Chapter 2, ADSP-BF609 EZ-KIT Lite Hardware Reference. Provides information about the EZ-KIT Lite hardware components.
- Appendix A, ADSP-BF609 EZ-KIT Lite Bill Of Materials. Provides a list of hardware components used to manufacture the EZ-KIT Lite board.
- Appendix B, ADSP-BF609 EZ-KIT Lite Schematic. Lists the resources for board-level debugging.

## What's New in This Manual

This is Revision 1.1 of the ADSP-BF609 EZ-KIT Lite Evaluation System Manual . Changes to this manual from the previous revision (Revision 1.0) include compliance certification and a revised Figure 1-2, Processor Memory Map.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ ® :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications
- to: or
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

```
processor.support@analog.com processor.china@analog.com (Greater China support)
```

www.analog.com/adi-sales

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Processors

This evaluation system supports Analog Devices ADSP-BF609 Blackfin embedded processors.

## Product Information

Product information can be obtained from the Analog Devices Web site and the CCES online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog.com (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| ADSP-BF606/ADSP-BF607/ADSP-BF608/ ADSP-BF609 Blackfin Dual Core Embedded Processor Data Sheet | General functional description, pinout, and timing of the processor |
| ADSP-BF60x Blackfin Processor Hardware Reference | Description of the internal processor archi- tecture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |

## Notation Conventions

Text conventions used in this manual are identified and described as follows.

| Example | Description |
| - | - |
| File > Close | Titles in reference sections indicate the location of an item within the CCES environment's menu system (for example, the Close command appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delim- ited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |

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

## 1 USING ADSP-BF609 EZ-KIT LITE

This chapter provides information to assist you with development of programs for the ADSP-BF609 EZ-KIT Lite evaluation system.

The following topics are covered.

- Package Contents
- ADSP-BF609 EZ-Board
- Default Configuration
- Supported Operating Systems
- System Requirements
- EZ-KIT Lite Installation
- EZ-KIT Lite Session Startup
- Evaluation License
- Memory Map
- DDR2 SDRAM
- SMC Interface
- Ethernet Interface
- USB OTG HS Interface
- CAN Interface

- UART Interface
- Rotary Encoder Interface
- Temperature Sensor Interface
- Link Ports Interface
- General-Purpose I/O (GPIO)
- JTAG Interface
- Power-On-Self Test
- Expansion Interface III
- Power Architecture
- Power Measurements
- Example Programs
- Reference Design Information

For information about the CCES graphical user interface (GUI), including the boot loading, target options, and other facilities of the EZ-KIT Lite system, refer to the online help.

For detailed information about the ADSP-BF609 Blackfin processor, see documents referred to as Related Documents.

## Package Contents

Your ADSP-BF609 EZ-KIT Lite package contains the following items.

- ADSP-BF609 EZ-KIT Lite board
- Standalone debug agent (SADA2)

- USB cable
- 5 in 1 USB cable kit
- CE approved power supply
- Ethernet cable
- 2 GB memory card
- 4 nylon standoffs
- 4 nylon hex nuts

<!-- image -->

With the standalone debug agent removed, the board can connect to an Analog Devices emulator: USB, HP-USB, or ICE-100B.

Contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc. if any item is missing.

## ADSP-BF609 EZ-Board

The product ADSP-BF609 EZ-KIT Lite with the Stand Alone Debug Agent removed is referred to as the ADSP-BF609 EZ-Board.

The EZ-Board requires an Analog Devices USB-based emulator (USB, HP-USB, or ICE-100B).

## Default Configuration

The ADSP-BF609 EZ-KIT Lite board is designed to run as a standalone unit.

When removing the EZ-KIT Lite board from the package, handle the board carefully to avoid the discharge of static electricity, which can damage some components.

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

Figure 1-1 shows the default jumper and switch settings and LED used in installation. There are four nylon standoffs in a bag included in the box. They can be installed in the four corner mounting holes ( MH1 , MH7 , MH8 , MH9 ) if desired. Place the nylon standoff in the hole and tighten a hex nut on each. Confirm that your board is in the default configuration before using the board.

Figure 1-1. EZ-KIT Lite Hardware Setup

<!-- image -->

## Supported Operating Systems

CCES 1.0.0 is supported on the following operating systems:

- Windows ®  XP Professional SP3 (32-bit only)
- Windows Vista ™  Business, Enterprise, or Ultimate SP2 (32-bit only)
- Windows 7 Professional, Enterprise, or Ultimate (32- and 64-bit)

<!-- image -->

-  Windows Vista and Windows 7 users may experience User Access Control (UAC) related errors if the software is installed into a pro- tected location, such as Program Files or Program Files (x86) . We recommend installing the software in a non-UAC-protected location.

## System Requirements

Verify that your PC has these minimum requirements for the CCSE 1.0.0 installation:

- 2 GHz single-core processor
- 1 GB RAM
- 8 GB available disk space
- One open USB port

<!-- image -->



A faster disk drive decreases the build time, especially for a large amount of source files .

## EZ-KIT Lite Installation

Follow these instructions to ensure correct operation of the product software and hardware.

Step 1: Attach the provided USB plugs (labeled Mini and Male ) to the provided USB cable.

Step 2: Connect the EZ-KIT Lite board to a personal computer (PC) running CCES.

There are two connection options: using an Analog Devices emulator or using the standalone debug agent.

## Using an Emulator:

1. Plug one side of the assembled USB cable into the USB connector of the emulator. Plug the other side into a USB port of the PC running CCES.
2. Attach the emulator to the header connector P1 (labeled JTAG ) on the EZ-KIT Lite board.

## Using the Debug Agent:

1. Attach the standalone debug agent to connectors P1 and ZP1 of the EZ-KIT Lite board.
2. Plug one side of the provided USB cable into the USB connector of the debug agent ZP1 (labeled USB ). Plug the other side of the cable into a USB port of the PC running CCES.

Step 3: Attach the provided cord and appropriate plug to the 5V power adaptor.

1. Plug the jack-end of the assembled power adaptor into the power connector P18 (labeled 5V ) on the EZ-KIT Lite board.
2. Plug the other side of the power adaptor into a power outlet. The power LED (labeled LED6 ) lights green when power is applied to the board.
3. Power the emulator. Plug the jack-end of the assembled power adaptor into the emulator and plug the other side of the power adaptor into a power outlet. The ENABLE/POWER indicator lights green.

Step 4 (if connected through the debug agent): Verify that the yellow USB monitor LED and the green power LED on the debug agent are both on. This signifies that the board is communicating properly with the host PC and ready to run CCES.

## EZ-KIT Lite Session Startup

It is assumed that the CrossCore Embedded Studio software is installed and running on your PC.

<!-- image -->



Note: If you connect the board or emulator first (before installing CCES) to the PC, the Windows driver wizard may not find the board drivers.

1. Navigate to the CCES environment via the Start menu.

Note that CCES is not connected to the target board.

## EZ-KIT Lite Session Startup

2. Use the system configuration utility to connect to the EZ-KIT Lite board.

If a debug configuration exists already, select the appropriate configuration and click Apply and Debug or Debug . Go to step 8.

To create a debug configuration, do one of the following:

- Click the down arrow next to the little bug icon, select Debug Configurations
- Choose Run &gt; Debug Configurations .

The Debug Configuration dialog box appears.

3. Select CrossCore Embedded Studio Application and click (New launch configuration) .

<!-- image -->

The Select Processor page of the Session Wizard appears.

4. Ensure Blackfin is selected in Processor family . In Processor type , select ADSP-BF609 . Click Next .

The Select Connection Type page of the Session Wizard appears.

5. Select one of the following:
- For standalone debug agent connections, EZ-KIT Lite and click Next .
- For emulator connections, Emulator and click Next .

The Select Platform page of the Session Wizard appears.

6. Do one of the following:
- For standalone debug agent connections, ensure that the selected platform is ADSP-BF609 EZ-KIT Lite via Debug Agent .
- For emulator connections, choose the type of emulator that is connected to the board.
7. Click Finish to close the wizard.

The new debug configuration is created and added to the program(s) to load list.

8. In the Program(s) to load section, choose the program to load when connecting to the board. If not loading any program upon connection to the target, do not make any changes.

Note that while connected to the target, there is no way to choose a program to download. To load a program once connected, terminate the session.

<!-- image -->



To delete a configuration, go to the Debug Configurations dialog box and select the configuration to delete. Click and choose Yes when asked if you wish to delete the selected launch configuration. Then Close the dialog box.

<!-- image -->

-  To disconnect from the target board, click the terminate button

(red box) or choose Run &gt; Terminate .

To delete a session, choose Target &gt; Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

## Evaluation License

The ADSP-BF609 EZ-KIT Lite software is part of the Board Support Package (BSP) for the Blackfin ADSP-BF60x family. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for 90 days after activation. Once the evaluation period ends, the evaluation license becomes permanently disabled. If the evaluation license is installed but not activated, it allows 10 days of unrestricted use and then becomes disabled. The license can be re-enabled by activation.

An evaluation license can be upgraded to a full license. Licenses can be purchased from:

- Analog Devices directly. Call (800) 262-5645 or 781-937-2384 or
- go to: http://www.analog.com/buyonline .
- Analog Devices, Inc. local sales office or authorized distributor. To locate one, go to: http://www.analog.com/salesdir/continent.asp .

<!-- image -->

 The EZ-KIT Lite hardware must be connected and powered up to use CCES with a valid evaluation or full license.

## Memory Map

The ADSP-BF609 processor has a single unified 4G memory space for instructions and data storage. See Figure 1-2. The processor's memory details can be found in the ADSP-BF60x Blackfin Processor Hardware Reference .

Figure 1-2. ADSP-BF609 Processor Memory Map

<!-- image -->

The board has a 16M x 16-bit burst flash memory connected to the processor's Static Memory Controller (SMC). The processor also is connected to a 32 Mb quad serial flash memory via the Serial Peripheral Interface (SPI). Both flash memories can be used for non-volatile data storage and processor boot.

## DDR2 SDRAM

The ADSP-BF609 processor connects to a 128 MB Micron MT47H64M16HR-3 chip through the Double Data Rate Synchronous Dynamic Random-Access Memory (DDR2 SDRAM) controller. The DDR2 memory controller on the processor and DDR2 memory chip are powered by the on-board 1.8V regulator. Data is transferred between the processor and DDR2 on both the rising and falling edges of the DDR2 clock. The DDR2 controller on the processor can operate at a maximum clock frequency of 250 MHz.

With a CCES session running and connected to the EZ-KIT Lite via the USB standalone debug agent, the DDR2 registers are configured automatically each time the processor is reset. The values are used whenever DDR2 is accessed through the debugger (for example, when viewing memory or loading a program).

To disable the automatic setting of the DDR2 registers, select Target &gt; Settings &gt; Target Options in CCES and disable Use XML reset values .

An example program is included in the EZ-KIT Lite installation directory to demonstrate how to setup and access the DDR2 interface. For more information on how to initialize the registers after a reset, refer to the hardware reference manual.

## SPI Interface

The ADSP-BF609 processor has two SPI interfaces, SPI0 and SPI1 . SPI0 is connected to a Winbond W25Q32BV 32 Mb serial flash memory with dual and quad SPI support.

Quad mode is enabled by default. The processor flag signals, PD00 and PD01 ( SPI0 D2 and D3 ), can be disconnected by using SoftConfig. Refer to Software-Controlled Switches (SoftConfig) for more information. By default, the SPI0 chip select 1 is connected to the memory device. This can also be disconnected by using SoftConfig.

## SMC Interface

The Static Memory Controller (SMC) interface of the ADSP-BF609 EZ-KIT Lite contains a 32 MB (16M x 16) Numonyx PC28F128P33B parallel flash chip. Flash memory is connected to the 16-bit data bus and address lines 1 -23. Chip enable is decoded by using SMC0\_AMS0 .

The flash memory is bottom boot and provides One-Time-Programmable (OTP) memory.

Flash memory is preloaded with boot code for the POST program. For more information, refer to Power-On-Self Test.

## Ethernet Interface

The ADSP-BF609 processor has two Reduced Media Independent Interfaces (RMIIs), one of which connects to an external Ethernet PHY device. The EZ-KIT Lite provides a National DP83848C, Auto-MDIX, fully compliant PHY with IEEE 802.2/802.2u standards. The PHY supports 10BASE-T and 100BASE-TX operations.

The PHY and processor support IEEE 1588 time stamping, available on the EZ-KIT Lite via a standard RJ-45 connector. For more information, see Ethernet Connector (J1).

The MAC address is stored in parallel flash (U44) at address 0x0106 0000, and can be found on a sticker on the bottom side of the board.

<!-- image -->

If a program is written over this area of the flash, the MAC address will be lost.

Example programs are included in the EZ-KIT Lite installation directory to demonstrate how to use the Ethernet interface.

## USB OTG HS Interface

The ADSP-BF609 processor has an integrated USB PHY, and the EZ-KIT Lite provides a mini AB connector. A 48 MHz oscillator provides the clocking for the high-speed USB 2.0 On-the-Go (OTG) interface.

The board allows 5V at 500 mA to a peripheral by enabling the FET switch U50 . The USB controller has native support for controlling the FET through the USB\_VBC signal.

A test point also is provided for the USB clock input of the processor. A user can remove the series resistor and feed an external clock from a function generator.

Use the example programs in the EZ-KIT Lite installation directory to learn about the processor's device and host modes. For more information, refer to the ADSP-BF60x Blackfin Processor Hardware Reference .

## CAN Interface

The Controller Area Network (CAN) interface of the EZ-KIT Lite is connected to the NXP TJA1041 high-speed CAN transceiver. The transceiver is attached to the CAN0 port of the ADSP-BF609 processor via an RJ-11 connector. See CAN Connector (J4).

The PE02 programmable flag connects to the error and power on indication output of the CAN transceiver, CAN0 . The transmit and receive pins of the transceiver are connected to the dedicated CAN0 transmit and receive pins of the processor.

To disconnect the CAN IC signals CAN0RX and CAN0\_ERR , change the appropriate settings via SoftConfig. See Software-Controlled Switches (SoftConfig).

Example programs are included in the EZ-KIT Lite installation directory to demonstrate CAN circuit operation.

## UART Interface

The ADSP-BF609 processor has two built-in universal asynchronous transmitters (UARTs), with only UART0 connected to a UART line transmitter. UART0 has full RS-232 functionality via the Analog Devices ADM3315 line driver and receiver ( U39 ).

Pin PD07/UART0\_TX/TM0\_ACI3 of the processor is connected to the ADM3315 device directly. Pin PD08/UART0\_RX/TM0\_ACI0 is connected as well by the default setting of SoftConfig. (This can be changed by the SoftConfig switch).

By default, UART0 RTS and CTS signals are not connected (but can be through SoftConfig). The SoftConfig switches also allow the loopback of CTS and RTS . UART CTS can be added as an input to the reset circuit through SoftConfig. Pins 1, 4 and 6 of the UART connector ( J2 ) can be enabled as an input to the on-board reset circuit through SoftConfig.

Refer to Software-Controlled Switches (SoftConfig) for more information.

An example program demonstrating UART0 in POST is included in the EZ-KIT Lite installation directory. Note that the loopback of TX and RX data is done through an external connector.

## SD Interface

The ADSP-BF609 processor has a secure digital (SD) interface. The SD interface consists of a clock pin, command pin, card detect pin, write protect pin, and an 8-bit data bus. SoftConfig controls the connection of processor pins PG10 and PG13 to the card detect and write protect features of the SD interface. Refer to Software-Controlled Switches (SoftConfig) and SD Connector (J5)for more details.

An example program is included in the EZ-KIT Lite installation directory to demonstrate how to set up and access the SD interface.

## Rotary Encoder Interface

The ADSP-BF609 processor has a built-in, up-down counter with support for a rotary encoder. The three-wire rotary encoder interface connects to the rotary switch ( SW9 ). The rotary encoder can be turned clockwise for the up function, counter clockwise for the down function, or can be pushed towards the center of the board to clear the counter.

The rotary switch is a two-bit quadrature (gray code) counter with detent, meaning that both the down signal ( CNT0\_DG ) and up signal ( CNT0\_UD ) toggle when the count register increases on a rotation to the right.

Upon rotating to the left, CNT0\_DG and CNT0\_UD toggle, and the overall count decreases.

If the processor pins are needed on the expansion interface III, disconnect the rotary encoder switch via SoftConfig. See Software-Controlled Switches (SoftConfig) for details.

An example program is included in the EZ-KIT Lite installation directory to demonstrate how to set up and access the rotary encoder.

## Temperature Sensor Interface

Two external pins ( SYS\_TDA and SYS\_TDK ) of the processor are connected to an internal thermal diode. The EZ-KIT Lite uses ON Semiconductor ADM1032 digital thermometer and under/over temperature alarm to monitor the processor's temperature as well as the thermal diodes inside the ADM1032 device. The thermometer uses the I 2 C bus and flag pins of the processor. The following software-controlled signals are used for temperature monitoring.

- TEMP\_IRQ\_EN (programmable flag pin PG9 )
- TEMP\_THERM\_EN (programmable flag pin PB15 )

The thermal limit flag is connected to an LED ( LED5 ) for a visual alarm if the temp exceeds the limit. The thermal limit flag and ADM1032 IRQ connect to flag pins of the processor, but are nonessential for temperature monitoring. Consequently, the software-controlled switches have these signals disconnected from the ADSP-BF609 processor by default.

See Thermal Limit LED (LED5) and Software-Controlled Switches (SoftConfig) for more information.

Example programs are included in the EZ-KIT Lite installation directory to demonstrate temperature sensor operations.

## Link Ports Interface

The ADSP-BF609 processor has four dedicated link ports. Each link port has a clock pin, an acknowledgment pin, and eight data pins. The ports can operate at up to 83 MHz and act as either a receiver or a transmitter. The ports are used to interface gluelessly to other ADSP-BF609 processors which also have the link ports pins brought out.

The EZ-KIT Lite enables access to link ports 0 and 1 (referred to as LP0 and LP1 in schematics) via connectors P8 and J3 , respectively. Two ADSP-BF609 EZ-KIT Lites can mate gluelessly via the link port connectors. The processors communicate via the link ports, all while performing independent tasks on each of the EZ-KIT Lite. To loopback the link port connectors on one EZ-KIT Lite or connect three or more EZ-KIT Lites, obtain a standard, off the shelf connector from Samtec. For more information, see Link Port /JTAG Connectors (J3 and P8).

By default, the EZ-KIT Lite boots from the parallel flash memory. Link port 0 can be selected as the boot source by setting the boot mode select switch ( SW2 ) to position 6. See Boot Mode Select Switch (SW2).

## General-Purpose I/O (GPIO)

Four LEDs are available via programmable pins PG14 , PG15 , PE14 , and PB11 . The connections are on by default and can be shut off through SoftConfig.

Two push buttons are available on programmable flags PB10 and PE01 . The push buttons are connected to the processor by default. Use SoftConfig to disconnect the push buttons. Refer to Software-Controlled Switches (SoftConfig) for more information.

## JTAG Interface

The EZ-KIT Lite design enables a multi-processor JTAG session using connectors P8 and J3 . By default, the board is set up in single-processor mode. In single-processor mode, create a CCES session based on a standalone debug agent or an external emulator. To use the EZ-KIT Lite in multi-processor mode, install an external emulator. Only one external emulator is required for the main EZ-KIT Lite; other EZ-KIT Lites in the JTAG chain do not require an emulator. In this mode, create a CCES platform based on the number of JTAG devices in the JTAG chain using the CCES Target Configurator. Then create a session for the EZ-KIT Lite based on the newly created platform.

For a dual ADSP-BF609 EZ-KIT Lite session, connect two EZ-KIT Lites via connectors J3 and P8 . Flip one of the two EZ-KIT Lites by 180 degrees to allow the boards to mate. To switch between single- and multi-processor modes, use DIP switches SW1 and SW3-5 . The switch settings can be found in JTAG Interface Switches (SW1, SW3-5).

For three or more ADSP-BF609 EZ-KIT Lite sessions, connect each of the boards with JTAG cables. The cables connect JTAG pins of each board and put the EZ-KIT Lites in a JTAG serial chain. For three EZ-KIT Lites, three JTAG cables are required. Similarly, for four EZ-KIT Lites, four JTAG cables are required. Note that each respective EZ-KIT Lite board also requires its own power supply.

The standalone debug agent can be replaced by an external emulator, such as the Analog Devices high-performance USB-based emulator. Be careful not to damage the connectors when removing the debug agent. The emulator is connected to P1 on the top side of the board. See EZ-KIT Lite Installation for more information.

Part numbers for Samtec standard, off the shelf link port cables can be found in Link Port /JTAG Connectors (J3 and P8).

For more information about emulators, contact Analog Devices or go to: http://www.analog.com/processors/tools .

## Power-On-Self Test

The Power-On-Self-Test Program (POST) tests all EZ-KIT Lite peripherals and validates functionality as well as connectivity to the processor. Once assembled, each EZ-KIT Lite if fully tested for an extended period of time with POST. All EZ-KIT Lite boards are shipped with POST preloaded into one of their on-board flash memories. The POST is executed by resetting the board and pressing the proper push button(s). The POST also can be used as a reference for a custom software design or hardware troubleshooting. Note that the source code for the POST program is included in the EZ-KIT Lite installation directory along with the readme.txt file, which describes how the board is configured to run POST.

## Expansion Interface III

The Expansion Interface III (EI3) allows an Analog Devices EZ-Extender ®  or a custom-design daughter board to be tested across various hardware platforms that have the same expansion interface.

The EI3 implemented on the ADSP-BF609 EZ-KIT Lite consists of five connectors, P1A , P1B , P1C , P2A , and P3A . The connectors contain a majority of the processor's signals. For pinout information, go to ADSP-BF609 EZ-KIT Lite Schematic. The mechanical dimensions of the expansion connectors can be obtained by contacting Technical Support.

For more information about daughter boards, visit the Analog Devices Web site at: http://www.analog.com/processors/tools .

Limits to current and interface speed must be taken into consideration when using the EI3. Current for the EI3 can be sourced from the EZ-KIT Lite; therefore, the current should be limited to 200 mA for 5V and 300 mA for the 3.3V planes. If more current is required, then a separate power connector and a regulator must be designed on the daughter card. Additional circuitry can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## Power Architecture

The ADSP-BF609 EZ-KIT Lite has three primary voltage domains: 3.3V, 1.25V and 1.8V.

The Analog Devices ADP1864 controller provides 3.3V for the VDD\_USB , VDD\_EXT , and the 3.3V power requirements of the board. The Analog Devices ADP1715 regulator provides 1.8V for VDD\_DMC . The processor's VDD\_INT is regulated to 1.25V by the ADP2119 controller.

## Power Measurements

Locations are provided for measuring the current draw from various power planes. Precision 0.05 ohm shunt resistors are available on the VDD\_EXT , VDD\_INT , VDD\_DDR2 , VDD\_USB , 3.3V , and USB\_VBUS voltage domains. For current draw, the jumper is removed, voltage across the resistor can be measured using an oscilloscope, and the value of the resistor can be measured using a precision multi-meter. Once voltage and resistance are measured, the current can be calculated by dividing the voltage by the resistance. For the highest accuracy, a differential probe should be used for measuring the voltage across the resistor. For more information, refer to Power Jumpers.

## Example Programs

Example programs are provided with the ADSP-BF609 EZ-KIT Lite to demonstrate various capabilities of the product. The programs are installed with CCES and can be found in the CrossCore Embedded Studio directory. Refer to a readme file provided with each example for more information.

## Reference Design Information

A reference design info package is available for download on the Analog Devices Web site. The package provides information on the design, layout, fabrication, and assembly of the EZ-KIT Lite.

The information can be found at: http://www.analog.com/board-design-database .

## 2 ADSP-BF609 EZ-KIT LITE HARDWARE REFERENCE

This chapter describes the hardware design of the ADSP-BF609 EZ-KIT Lite board.

The following topics are covered.

Describes the board's configuration and explains how the board

- System Architecture components interface with the processor.
- Software-Controlled Switches (SoftConfig) Lists and describes the processor signals routed through the software-controlled switches.
- Push Buttons and Switches Shows the locations and describes the push buttons and switches.
- Power Jumpers Shows the locations and describes the configuration jumpers.
- LEDs Shows the locations and describes the LEDs.
- Connectors

Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Lite board (Figure 2-1).

Figure 2-1. EZ-KIT Lite Block Diagram

<!-- image -->

The EZ-KIT Lite is designed to demonstrate the ADSP-BF609 Blackfin processor's capabilities.

The clock rate can be set up on the fly by the processor. The input clock is 25 MHz. The core clock runs at a maximum of 500 MHz. The default boot mode for the processor is parallel flash boot.

See Boot Mode Select Switch (SW2) for information on how to change the default boot mode.

## Software-Controlled Switches (SoftConfig)

On the ADSP-BF609 EZ-KIT Lite, most of the traditional mechanical switches have been replaced by I 2 C software-controlled switches. The remaining mechanical switches are provided for setting up a single- or multiprocessor JTAG session, changing the boot mode, and push buttons. Reference any SoftConfig*.c file found in the installation directory of CCES for an example of how to set up the SoftConfig feature of the ADSP-BF609 EZ-KIT Lite through software.

The SoftConfig section of this manual serves as a reference to any user that intends to modify an existing software example. If software provided from ADI is used there should be little need to reference this section.

<!-- image -->

Care should be taken when changing SoftConfig settings not to create a conflict with interfaces. This is especially true when connecting extender cards. There is one possible conflict on the EZ-KIT Lite when using SoftConfig-the wake push button must be disconnected when using the SD card interface. The wake push button is disabled by default, but if making changes, the signal ~WAKE\_PUSHBUTTON\_EN must be set to high if the SD card function is desired.

## Overview of SoftConfig

In order to further clarify the use of electronic single FET switches and multi-channel bus switches, an example of each is illustrated and compared to a traditional mechanical switching solution. This is a generic example that uses the same FET and bus switch components that are on the EZ-KIT Lite. After this generic discussion there is a detailed explanation of the SoftConfig interface specific to the ADSP-BF609 EZ-KIT Lite.

Figure 2-2 shows two individual FET switches (Pericom PI3A125CEX) with reference designators UA and UB. Net names ENABLE\_A and ENABLE\_ B control UA and UB. The default FET switch enable settings in this example are controlled by resistors RA and RB which pull the enable pin 1 of UA and UB to ground (low). In a real example, these enable signals are controlled by the Microchip IO expander. The default pull-down resistors connects the signals EXAMPLE\_SIGNAL\_A and EXAMPLE\_SIGNAL\_B and also connects signals EXAMPLE\_SIGNAL\_C and EXAMPLE\_SIGNAL\_D . To disconnect EXAMPLE\_SIGNAL\_A from EXAMPLE\_SIGNAL\_B , the Microchip IO expander is used to change ENABLE\_A to a logic 1 through software that interfaces with the Microchip. The same procedure for ENABLE\_B would disconnect EXAM-PLE\_SIGNAL\_C from EXAMPLE\_SIGNAL\_D .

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

## SoftConfig on the ADSP-BF609 EZ-KIT LITE

The Microchip MCP23017 GPIO expander provides control for individual and 10-bit electronic switches. The TWI0 interface of the processor communicates with the Microchip device. Two 10-bit switches, U40-41 are connected to the link port 1 and 0 interfaces, respectively. There are an additional 27 individual switches with default settings that enable basic board functionality.

Table 2-1 lists the ADSP-BF609 processor and EZ-KIT Lite interfaces that are available by default. Note that only interfaces affected by software switches are listed in Table 2-1.

## Software-Controlled Switches (SoftConfig)

Table 2-1. Default ADSP-BF609 Processor Interface Availability

| Interface | Availability by Default |
| - | - |
| EMAC0 | Fully connected, need SoftConfig to enable RMII clock |
| Rotary encoder | Enabled |
| Link port 0 | Enabled with selection of the boot mode 6 setting, or by configuring SoftConfig |
| CAN | Enabled, the CAN0_ERR connection to the processor is disabled |
| UART | TX , RX and RTS are enabled by default, use SoftConfig to enable other fea- tures listed in the UART0 section and Table 2-5 |
| SMC (parallel flash) | Enabled with selection of boot mode 1, can be changed with SoftConfig |
| SPI Flash | Fully connected for quad mode by default |
| Temperature sensor | Enabled, requires SoftConfig to connect interrupts |
| Push buttons | Enabled (except for wake push button) |
| LEDs | Enabled |

## Programming SoftConfig Switches

On the ADSP-BF609 EZ-KIT Lite, three Microchip MCP23017 devices exist. Each of these devices have the following programming characteristics:

- Each switch has two programmable GPIO registers.
- Each GPIO register controls eight signals (software switches).

| GPIO Register | Register Address |
| - | - |
| GPIOA | 0x12 |
| GPIOB | 0x13 |

- By default, the Microchip MCP23017 GPIO signals function as input signals.

The signals must be programmed as output signals to override their default values. The following table shows the Microchip register addresses and the values that must be written to them to program the signals as output signals.

| IODIR Register | IODIR Register Address | Value to be Written to Program Signals as Outputs |
| - | - | - |
| IODIRA | 0x00 | 0 |
| IODIRB | 0x01 | 0 |

Each of the examples in Cross Core Embedded Studio include source files that program the soft switches, even if the default settings are being used. The README for each example identifies only the signals that are being changed from their default values. The code that programs the soft switches is located in the SoftConfig\_BF609.c file in each example.

The following tables (Table 2-2, Table 2-3, and Table 2-4) outline the default values for each of the three Microchip MCP23017 devices.

Table 2-2. I 2 C Hardware Address 0x21

| GPIO | MCP23017 Register Address | Default Value |
| - | - | - |
| GPIOA | 0x12 | 0x07 |
| GPIOB | 0x13 | 0xFC |

Table 2-3. I 2 C Hardware Address 0x22

| GPIO | MCP23017 Register Address | Default Value |
| - | - | - |
| GPIOA | 0x12 | 0x0A |
| GPIOB | 0x13 | 0x00 |

Table 2-4. I 2 C Hardware Address 0x23

| GPIO | MCP23017 Register Address | Default Value |
| - | - | - |
| GPIOA | 0x12 | 0x00 |
| GPIOB | 0x13 | 0x00 |

Page 12 of the ADSP-BF609 EZ-KIT Lite Schematic shows how the three Microchip GPIO expanders are connected to the board's ICs.

U41 , a 10-bit bus switch, connects the link port 0 processor interface to J3 (link port connector) when the select input signal (pin 12) is high. By default, the U41 select input is controlled by the boot mode switch ( SW2 ). When the boot mode switch is set to 1 (parallel flash boot), the select line is high, enabling the system memory controller (SMC) signals, connected through pins PA0-7 and PB0-1 of the processor. Setting the boot mode switch to 6 (link port boot) drives the select line low and enables the link port 0 connection to the J3 connector.

The U41 output selection, which is based on the boot mode selection, can be overridden by the Microchip ( U46 ) signal GPA0 . This override is useful in a case where the application needs to boot from parallel flash but then use the link port 0 afterwards. After setting the signal high (to disable U29 ), use GPA3 to control the output of U41 .

The processor signals connected to U41 can be disconnected from the link port to support other features. The selection line must be low in order to disconnect the signals from the link port connector J3 . This allows the signals to connect to the on-board parallel flash memory and EI3 connectors. See ADSP-BF609 EZ-KIT Lite Schematic for details.

U40 , a 10-bit bus switch, controls the link port 1 connection to P8 (link port connector), EI3 (expansion interface), and SMC address signals. The default setting is high, which connects the SMC address bus to the parallel flash memory and connects the link port pins PA8-15 and PB2-3 to the expansion interface. The link port 1 can be selected by setting U46 signal GPA1 low.

Table 2-5 and Table 2-6 show the output signals of the Microchip GPIO expander ( U45 ), with a TWI address of 0100 001X, where X represents the read or write bit. The signals that control an individual FET have an entry under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled. Note that some of the Microchip ( U45 ) output signals are connected directly to components on the board. However, in most cases, the Microchip ( U45 ) is controlling the enable signal of a FET switch. Also note that if a particular functionality of the processor signal is being used, it will be in bold font under the Processor Signal column.

Table 2-5. Output Signals of Microchip GPIO Expander (U45 Port A)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | CAN_EN | Enable CAN IC, enabled by default |  |  | U55 | High |
| 1 | CAN_STB | CAN standby control input |  |  | U55 | High |
| 2 | CAN0_ERR_EN | GPIO PE02 for CAN0 error | U33 | PE02 /SPI1_ RDY/PPI0_ D22/SPT1_ACLK | U55 | High |
| 3 | CAN0RX_EN | CAN0RX connected to CAN IC U55 | U34 | PG04/SPT2_ ACLK/TM0_ TMR1/ CAN0_ RX /TM0_ACI2 | U55 | Low |
| 4 | CNT0UD_EN | Rotary counter 0 count up connected to rotary connec- tor | U30 | PG11/SPT2_ BD1/TM0_ TMR6/ CNT0_UD | SW9 | Low |

## Software-Controlled Switches (SoftConfig)

Table 2-5. Output Signals of Microchip GPIO Expander (U45 Port A) (Cont'd)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 5 | CNT0DG_EN | Rotary counter 0 count down connected to rotary connector | U31 | PG12/SPT2_ BD0/TM0_ TMR7/ CNT0_DG | SW9 | Low |
| 6 | CNT0ZM_EN | Rotary counter 0 count zero connected to rotary connec- tor | U32 | PG07/SPT2_ BFS/TM0_ TMR5/ CNT0_ZM | SW9 | Low |
| 7 | RMII_CLK_EN | RMII clock for EMAC0 dis- abled |  |  | U43 | Low |

Table 2-6. Output Signals of Microchip GPIO Expander (U45 Port B)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | UART0RTS_EN | UART0 RTS connected to UART transceiver U39 | U21 | PD09/SPI0_ SEL5/ UART0_ RTS /SPI1_SEL4 | U39 | Low |
| 1 | UART0RX_EN | UART0 RX connected to UART transceiver U39 | U20 | PD08/ UART0_ RX /TM0_ACI0 | U39 | Low |
| 2 | UART0CTS_EN | UART0 CTS disconnected from UART transceiver U39 by default | U19 | PD10/SPI0_ RDY/ UART0_ CTS /SPI1_SEL3 | U39 | High |
| 3 | UART0CTS_RTS_LPBK | UART0 CTS and RTS not connected. Change to low for looping back UART0 CTS and RTS signals | U18 |  |  | High |
| 4 | UART0CTS_RST_EN | UART0 CTS signal not con- nected to input of reset IC (U48) | U17 |  |  | High |

Table 2-6. Output Signals of Microchip GPIO Expander (U45 Port B) (Cont'd)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 5 | UART0CTS_146_EN | Allows pins 1, 4 and 6 of UART connector (J2) to be connected together and used as input to reset IC (U48). This is disabled by default. | U16 |  |  | High |
| 6 | TEMP_IRQ_EN | PG09 can be used as TEMP interrupt, disconnected by default | U9 | PG09 /SPT2_ AD0/TM0_TMR4 | U54 | High |
| 7 | TEMP_THERM_EN | PB15 can be used as TEMP thermal limit, disconnected by default | U10 | PB15 /ETH0_ PTPPPS/PPI1_FS3 | U54 | High |

Table 2-7 and Table 2-8 show the output signals of the Microchip GPIO expander ( U46 ), with a TWI address of 0100 010X, where X represents the read or write bit. The signals that control an individual FET have an entry under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled. Note that some of the Microchip ( U46 ) output signals are connected directly to components on the board. However, in most cases, the Microchip ( U46 ) is controlling the enable signal of a FET switch. Also note that if a particular functionality of the processor signal is being used, it will be in bold font under the Processor Signal column.

## Software-Controlled Switches (SoftConfig)

Table 2-7. Output Signals of Microchip GPIO Expander (U46 Port A)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | OVERRIDE_SMC0_LP0_BOOT | Overrides U41 select | U29 |  |  | Low |
| 1 | SMC0_EPPI2_LP1_SWITCH | Controls U40 select line | U28 |  |  | High |
| 3 | SMC0_LP0_EN | Controls U41 select if Override High | U28 |  |  | High |
| 4 | LED1_GPIO_EN | PG14 is used as GPIO output for LED1, enabled by default | U27 | PG14 /UART1_ RX/SYS_ IDLE1/TM0_ACI1 | LED1 | Low |
| 5 | LED2_GPIO_EN | PG15 is used as GPIO output for LED2, enabled by default | U26 | PG15 /UART1_ TX/SYS_ IDLE0/SYS_ SLEEP/TM0_ACI4 | LED2 | Low |
| 6 | LED3_GPIO_EN | PE14 is used as GPIO output for LED3, enabled by default | U25 | PE14 /ETH1_ RXERR/SPT2_ ATDV/TM0_TMR0 | LED3 | Low |
| 7 | LED4_GPIO_EN | PB11 is used as GPIO output for LED4, enabled by default | U24 | PB11 /SMC0_ A25/SPT0_ BD0/TM0_ACLK3 | LED4 | Low |

Table 2-8. Output Signals of Microchip GPIO Expander (U46 Port B)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | PUSHBUTTON1_EN | PB10 is used as GPIO input for push button 1, enabled by default | U23 | PB10 /SMC0_ A24/SPT0_ BD1/TM0_ACLK0 | SW6 | Low |
| 1 | PUSHBUTTON2_EN | PE01 is used as GPIO input for push button 2, enabled by default | U22 | PE01 /SPI1_ D2/PPI0_ D19/SPT1_BD0 | SW7 | Low |
| 2 | SD_CD_EN | SD memory card detect connected to GPIO PG10, enabled by default | U15 | PG10 /UART1_ RTS/SPT2_BCLK | J5 | Low |
| 3 | SD_WP_EN | SD memory write pro- tect connected to GPIO PG10, enabled by default | U14 | PG13 /UART1_ CTS/TM0_CLK | J5 | Low |
| 4 | SPIFLASH_CS_EN | SPI flash chip select SPI0SEL1 connection to U38 SPI flash, connected by default | U13 | PD11/ SPI0_ SEL1 /SPI0_SS | U38 | Low |
| 5 | SPI0D2_EN | SPI flash data 2 connec- tion to U38 SPI flash, connected by default. This is needed for quad access mode. | U12 | PD00/ SPI0_ D2 /PPI1_ D16/SPI0_SEL3 | U38 | Low |
| 6 | SPI0D3_EN | SPI flash data 3 connec- tion to U38 SPI flash, connected by default. This is needed for quad access mode. | U16 | PD01/ SPI0_ D3 /PPI1_ D17/SPI0_SEL2 | U38 | Low |

## Software-Controlled Switches (SoftConfig)

Table 2-9 and Table 2-10 show the output signals of the Microchip GPIO expander ( U47 ), with a TWI address of 0100 011X, where X represents the read or write bit. The signals that control an individual FET have an entry under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled.Note that some of the Microchip ( U47 ) output signals are connected directly to components on the board. However, in most cases, the Microchip ( U47 ) is controlling the enable signal of a FET switch. Also note that if a particular functionality of the processor signal is being used, it will be in bold font under the Processor Signal column.

Table 2-9. Output Signals of Microchip GPIO Expander (U47 Port A)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | PHYINT_EN 1 | Connects Ethernet 0 interrupt signal to Ethernet PHY, con- nected by default | U35 | PD06 / ETH0_PHY- INT /PPI1_ FS2/TM0_ACI5 | U49 | Low |
| 1 | PHY_PWR_DWN_INT 2 | Controls power down of the Ethernet PHY if PHYINT_EN high |  |  | U49 | High-Z |
| 2 | PHYAD0 3 | Allows the PHY to be placed in isolate mode |  |  | U49 | High-Z |
| 3 | ETHERNET_EN | Disconnects EMAC0 signals from U49 |  |  | U4/U5 | Low |
| 4 | WAKE_PUSHBUTTON_EN | Enables push button input to processor | U7 | PE12 /ETH1_PHY- INT/PWM1_ CL/RSI0_D5 | U1 | High |
| 5 | PD0_SPI0D2_ EPPI1D16_SPI0SEL3_ EI3_EN | Connects processor sig- nal to EI3 connectors, disabled by default | U36 | PD00/SPI0_ D2/PPI1_ D16/SPI0_SEL3 | EI3 | High |

Table 2-9. Output Signals of Microchip GPIO Expander (U47 Port A) (Cont'd)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 6 | PD1_SPI0D3_ EPPI1D17_SPI0SEL2_ EI3_EN | Connects processor sig- nal to EI3 connectors, disabled by default | U51 | PD01/SPI0_ D3/PPI1_ D17/SPI0_SEL2 | EI3 | High |
| 7 | PD2_SPI0MISO_EI3_EN | Connects processor sig- nal to EI3 connectors, disabled by default | U57 | PD02/SPI0_MISO | EI3 | High |

- 1   This is an active low signal but the signal name does not show this.
- 2 This signal defaults to an input setting, putting the signal in High-Z. Must be used in concert with PHY-INT\_EN. Set PHYINT\_EN high first and then control PHY\_PWR\_DWN\_INT.
- 3   This signal defaults to an input setting, putting the signal in High-Z. There is a 2.21k resistor pull-up, which sets the PHY address appropriately. If isolate mode is desired, the signal needs to be set as an output and driven appropriately.

Table 2-10. Output Signals of Microchip GPIO Expander (U47 Port B)

| Bit | Signal Name | Description | FET | Processor Signal (if applicable) | Component Connected | Default |
| - | - | - | - | - | - | - |
| 0 | PD3_SPI0MOSI_EI3_EN | Connects processor sig- nal to EI3 connectors, disabled by default | U56 | PD03/SPI0_MOSI | EI3 | High |
| 1 | PD4_SPI0CK_EI3_EN | Connects processor sig- nal to EI3 connectors, disabled by default | U58 | PD04/SPI0_CLK | EI3 | High |

## Push Buttons and Switches

This section describes operation of the push buttons and switches. The push button and switch locations are shown in Figure 2-6.

Figure 2-6. Push Button and Switch Locations

<!-- image -->

## JTAG Interface Switches (SW1, SW3-5)

The JTAG switches ( SW1 , SW3 , SW4 , and SW5 ) select between a single-processor (one board) and multi-processor (more than one board) configurations. By default, the four DIP switches are set up for a single EZ-KIT Lite configuration. See Table 2-11.

The default configuration applies to either a debug agent or an external emulator, such as the Analog Devices high-performance USB-based emulator (HP-USB) or ICE-100B emulator.

To use an external emulator and multiple EZ-KIT Lites simultaneously in one CrossCore Embedded Studio (CCES) multi-processor session, set up

## ADSP-BF609 EZ-KIT Lite Hardware Reference

the boards as shown in Table 2-12. Attach the boards to each other via connectors J3 and P8 . For two EZ-KIT Lites, no external cables are required. For three or more EZ-KIT Lites, obtain Samtec JTAG cables described in Link Port /JTAG Connectors (J3 and P8).

Table 2-11. Single-Processor Configuration

| Switch Position | Single EZ-KIT Lite Use (Default) |
| - | - |
| SW1.1 | ON |
| SW1.2 | OFF |
| SW1.3 | ON |
| SW1.4 | OFF |
| SW1.5 | ON |
| SW1.6 | OFF |
| SW1.7 | ON |
| SW1.8 | OFF |
| SW3.1 | ON |
| SW3.2 | OFF |
| SW4.1 | ON |
| SW4.2 | OFF |
| SW5.1 | OFF |
| SW5.2 | OFF |

Table 2-12. Multiple-Processor Configuration

| Switch Position | Main EZ-KIT Lite Attached to Emulator | EZ-KIT Lite Not Attached to Emulator |
| - | - | - |
| SW1.1 | ON | OFF |
| SW1.2 | ON | ON |
| SW1.3 | ON | OFF |
| SW1.4 | ON | ON |

Table 2-12. Multiple-Processor Configuration (Cont'd)

| Switch Position | Main EZ-KIT Lite Attached to Emulator | EZ-KIT Lite Not Attached to Emulator |
| - | - | - |
| SW1.5 | ON | OFF |
| SW1.6 | ON | ON |
| SW1.7 | ON | OFF |
| SW1.8 | ON | ON |
| SW3.1 | ON | OFF |
| SW3.2 | OFF | OFF |
| SW4.1 | OFF | OFF |
| SW4.2 | ON | ON |
| SW5.1 | OFF | ON |
| SW5.2 | ON | OFF |

## Boot Mode Select Switch (SW2)

The rotary boot mode select switch ( SW2 ) determines the boot mode of the processor. Table 2-13 shows the available boot mode settings. By default, the ADSP-BF609 processor boots from 8-bit flash memory (parallel flash boot).

Table 2-13. Boot Mode Select Switch (SW2)

| SW2 Position | Processor Boot Mode |
| - | - |
| 0 | Idle-no boot |
| 1 | Parallel flash boot (default) |
| 2 | RSI master boot |
| 3 | SPI0 master boot |
| 4 | SPI0 slave boot |
| 5 | Reserved |

Table 2-13. Boot Mode Select Switch (SW2) (Cont'd)

| SW2 Position | Processor Boot Mode |
| - | - |
| 6 | Link port 0 slave boot |
| 7 | UART0 slave boot |

## IRQ/Flag Enable Switches (SW6-7)

The IRQ/flag enable switches ( SW6-7 ) are push buttons which provide a momentary low signal on processor signals PB10\_A24\_SP1D1 and PE1\_ SPI1D2\_EPPI0D19\_SP3D0 when enabled through the software-controlled switch.

## Reset Switch (SW8)

The reset switch ( SW8 ) is a push button which provides a reset pulse to the ADSP-BF609 processor ( U1 ), Ethernet PHY ( U49 ), GPIO extenders ( U45-47 ), and the expansion interface ( EI3 ) connectors.

## Rotary Encoder With Momentary Switch (SW9)

The rotary encoder ( SW9 ) can be turned clockwise for an up count or counter-clockwise for a down count. The encoder also features a momentary switch, activated by pushing the switch towards the center of the board, that can be used to set the counter to zero. The rotary encoder is a two-bit quadrature (Gray code) encoder.

The rotary encoder can be disconnected from the processor by setting SoftConfig, see Software-Controlled Switches (SoftConfig) for more information.

## Wake Push Switch (SW10)

One of the wake input signals ( PE12/~ETH1\_PHYINT/PWM1\_CL/RSI0\_D5 ) is connected to a push button switch ( SW10 ). This feature is disabled by default and can be enabled through SoftConfig. Refer to Software-Controlled Switches (SoftConfig) for more details.

## Power Jumpers

This section describes functionality of the power jumpers ( P10-15 ). Figure 2-7 shows the jumper locations.

Figure 2-7. Configuration Jumper Locations

<!-- image -->

## ADSP-BF609 EZ-KIT Lite Hardware Reference

Remove jumpers listed in Table 2-14 to measure the respective voltage domain.

Table 2-14. Power Jumpers (P10-15)

| Jumper | Power Domain |
| - | - |
| P15 | VDD_DMC |
| P14 | VDD_INT |
| P13 | 3.3V |
| P12 | VDD_EXT |
| P11 | VDD_USB |
| P10 | USB_VBUS |

## LEDs

This section describes the on-board LEDs. Figure 2-8 shows the LED locations.

Figure 2-8. LED Locations

<!-- image -->

## GPIO LEDs (LED1-4)

Four LEDs ( LED1 , LED2 , LED3 , and LED4 ) are connected to four general-purpose I/O pins of the processor (see Table 2-15). The LEDs are active high and lit (amber) by writing a ' 1 ' to the corresponding programmable flag signal.

Table 2-15. GPIO LEDs

| LED Reference Designator | Processor Programmable Flag Pin |
| - | - |
| LED1 | PG14 |
| LED2 | PG15 |
| LED3 | PE14 |
| LED4 | PB11 |

## Thermal Limit LED (LED5)

The thermal limit LED ( LED5 ) reports the status of the thermal sensor, ADM1032 (U54). The thermal sensor monitors the processor's temperature. When the high temperature limit set by the IC is violated, LED5 is turned on (amber) as a visual indicator. The ADM1032 device has built-in hysteresis, which causes the LED to deactivate only when the temperature is significantly within the limit. For more information, see Temperature Sensor Interface.

## Power LED (LED6)

When LED6 is lit solid (green), it indicates that power is being supplied to the board properly.

## Reset LED (LED7)

When LED4 is lit (red), it indicates that the master reset of the processor is active. The reset signal is controlled by the Analog Devices ADM13305 supervisory reset circuit.

## SPD LED (LED6)

SPD LED indicates the speed of the Ethernet port. When LED6 is lit (green), the speed is 100 Mb/s and when not lit, the speed is 10 Mb/s.

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-9. Components with dotted outlines are on the board's back side.

Figure 2-9. Connector Locations

<!-- image -->

## DCE UART Connector (J2)

The pinout of the J2 connector can be found in ADSP-BF609 EZ-KIT Lite Schematic.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC header | FCI | 68737-410HLF |
| Mating Connector | Mating Connector | Mating Connector |
| IDC socket | DIGI-KEY | S4205-ND |

## Link Port /JTAG Connectors (J3 and P8)

The J3 and P8 connectors provide access to the Link Port and JTAG signals of the ADSP-BF609 processor. J3 supports link port 0 and the P8 connector is for link port 1.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| ERF8 10X2, RA female (J3) | SAMTEC | ERF8-010-01-S-D-RA-L |
| ERm8 10x2, RA male (P8) | SAMTEC | ERM8-010-01-S-D-RA-TR |
| Mating Cable | Mating Cable | Mating Cable |
| 6" cable ERF8 to ERM8 10X2 | SAMTEC | ERCD-010-06.00-TBL-SBR-1 |

## JTAG Connector (P1)

The JTAG interface of the ADSP-BF609 processor is connected to the 14-pin 0.1' header, P1 . Pin 3 is missing to provide keying. Pin 3 in the mating connector must have a plug. For more information, see JTAG Interface.

Remove the standalone debug agent when an emulator is used with the board. Follow the installation instructions provided in EZ-KIT Lite Installation, using P1 as the JTAG connection point.

## JTAG Connector (ZP1)

ZP1 is the connecting point for the SADA2 debug interface and is a 14-pin 0.1' header.

## Expansion Interface III Connectors (P1A-C, P2A, P3A)

Five board-to-board connectors ( P1A , P1B , P1C , P2A , and P3A ) provide signals from the SPI, TWI, UART, SPORT, and GPIO interfaces of the processor. The connectors are located on the bottom side of the board. For more information, see Expansion Interface III.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | HIROSE | FX8-120P-SV1(91) |
|  | Mating Connector |  |
| 120-pin, 0.6 mm | HIROSE | FX8-120S-SV(21) |

## USB Connector (P7)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| USB mini-Ab | MOLEX | 56579-0576 |

## Power Connector (P18)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 0.65 mm power jack | CUI | 045-0883R |
|  | Mating Connector |  |
| 5.0VDC@3.6A power supply | GLOBETEK | GS-1750(R) |

## CAN Connector (J4)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| RJ-11 4-pin modular jack | TYCO | 5558872-1 |
| Mating Cable | Mating Cable | Mating Cable |
| 4-conductor modular jack cable | L-COM | TSP3044 |

## SD Connector (J5)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| SD 8-bit, 2 GB | SANDISK | MHC-W21-601 |
| Memory Card | Memory Card | Memory Card |
| 2 GB | SANDISK | SDSDB-2048-A11 |

## Ethernet Connector (J1)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| RJ-45 Ethernet jack | Pulse Engineer | PN J0011D21BNL |
| Mating Cable | Mating Cable | Mating Cable |
| Standard Ethernet cable | Standard Ethernet cable | Standard Ethernet cable |

## Ethernet Connectors (P16-17)

P16 and P17 allow connection to the Ethernet port IEEE 1588 signals. They are 6-pin 0.1' headers. The pinout of the P16 and P17 connectors can be found in ADSP-BF609 EZ-KIT Lite Schematic.

## A ADSP-BF609 EZ-KIT LITE BILL OF MATERIALS

The bill of materials corresponds to ADSP-BF609 EZ-KIT Lite Schematic.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | ADM708SARZ SOIC8 | U48 | ANALOG DEVICES | ADM708SARZ |
| 2 | 1 | ADM3315 TSSOP24 | U39 | ANALOG DEVICES | ADM3315EARUZ |
| 3 | 1 | ADSP-BF609 BGA349C80P22X2 2_1900X1900 | U1 | ANALOG DEVICES | ADSP-BF609-ENG |
| 4 | 1 | ADP1864AUJZ SOT23-6 | VR1 | ANALOG DEVICES | ADP1864AUJZ-R7 |
| 5 | 1 | ADP1715 MSOP8 | VR3 | ANALOG DEVICES | ADP1715ARMZ-1.8-R7 |
| 6 | 1 | 74LVC14A SOIC14 | U3 | TI | 74LVC14AD |
| 7 | 1 | IDT74FCT3244AP Y SSOP20 | U8 | IDT | IDT74FCT3244APYG |
| 8 | 2 | SN74LVC1G08 SOT23-5 | U52-U53 | TI | SN74LVC1G08DBVR |
| 9 | 1 | TJA1041 SOIC14 | U55 | NXP | TJA1041T/VM,512 |
| 10 | 1 | SN74LVC1G04 SOT23-5 | U59 | TI | SN74LVC1G04DBVT |
| 11 | 2 | SN74CB3Q3245 TSSOP20 | U4-U5 | DIGI-KEY | 296-19130-1-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 12 | 1 | MIC2025-1 SOIC8 | U50 | DIGI-KEY | 576-1057-ND |
| 13 | 1 | MT47H64M16 FBGA84 | U37 | MICRON | MT47H64M16HR-3 L |
| 14 | 1 | ADM1032 SOIC_N8 | U54 | ON SEMI | ADM1032ARZ |
| 15 | 1 | DP83848 LQFP48 | U49 | NATIONAL SEMI | DP83848CVV/NOPB |
| 16 | 1 | 50MHZ OSC012 | U43 | DIGI-KEY | 300-8264-2-ND |
| 17 | 33 | PI3A125 SC70_5 | U7,U9-U36,U51, U56-U58 | PERICOM | PI3A125CEX |
| 18 | 3 | MCP23017 QFN65P600X600-2 9N | U45-U47 | DIGI-KEY | MCP23017-E/ML-ND |
| 19 | 2 | PI3LVD512 QFN50P350X900-4 3N | U40-U41 | PERICOM | PI3LVD512ZHE |
| 20 | 1 | BF609 PC28F128P33B U44 | U44 | MICRON | PC28F128P33BF60D |
| 21 | 1 | BF609 W25Q32 U38 | U38 | WINBOND | W25Q32BVSSIG |
| 22 | 1 | SI7403BDN ICS010 | U6 | VISHAY | SI7403BDN |
| 23 | 1 | 25MHZ OSC003 | U42 | DIGI-KEY | SG-8002CA-SCB-ND |
| 24 | 1 | 48MHZ OSC003 | U2 | DIGI-KEY | SG-8002CA-SCB-ND(48.00M) |
| 25 | 1 | ADP2119ACPZ-R7 DFN50P300X300-1 1N | VR2 | ANA00 | ADP2119ACPZ-R7 |
| 26 | 1 | DIP8 SWT016 | SW1 | C&K | TDA08H0SB1 |
| 27 | 2 | IDC 3X2 IDC3X2_SMT | P16-P17 | SAMTEC | TSM-103-01-T-DV |

## ADSP-BF609 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 28 | 1 | DB9 9PIN CON038 | J2 | NORCOMP | 191-009-213-L-571 |
| 29 | 1 | RJ11 4PIN CON039 | J4 | TYCO | 5558872-1 |
| 30 | 3 | DIP2 SWT020 | SW3-SW5 | C&K | CKN9064-ND |
| 31 | 6 | IDC 2X1 IDC2X1 | P10-P15 | FCI | 90726-402HLF |
| 32 | 1 | 3A RESETABLE FUS004 | F1 | TYCO | SMD300F-2 |
| 33 | 6 | IDC 2PIN_- JUMPER_SHORT | SJ1-SJ6 | DIGI-KEY | S9001-ND |
| 34 | 1 | PWR .65MM CON045 | P18 | DIG | CP1-023-ND |
| 35 | 1 | USB_MINI-AB 5PIN CON052 | P7 | MOLEX | 56579-0576 |
| 36 | 4 | MOMENTARY SWT024 | SW6-SW8,SW10 | PANASO- NIC | EVQ-Q2K03W |
| 37 | 1 | ROTA- RY_ENC_EDGE SWT025 | SW9 | PANASO- NIC | EVQ-WKA001 |
| 38 | 2 | IDC 7x2 IDC7x2_SMTA | P1,ZP1 | SAMTEC | TSM-107-01-T-DV-A |
| 39 | 1 | ROTARY SWT027 | SW2 | COPAL | S-8110 |
| 40 | 1 | ERM8 10X2 ERM8_10X2_SMT | P8 | SAMTEC | ERM8-010-01-S-D-RA-TR |
| 41 | 1 | ERF8 10X2 ERF8_10X2_SMT | J3 | SAMTEC | ERF8-010-01-S-D-RA-L-TR |
| 42 | 1 | RJ45 W/LEDS CON065 | J1 | PULSE ENG. | J0011D21BNL |
| 43 | 1 | SD_CONN 8-BIT CON067 | J5 | MORETHA- NALL | MHC-W21-601-LF |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 44 | 5 | .6MM 120PIN HIROSE_FX8-120P -SV1(91) | P1A,P1B,P1C,P2A, P3A | HIROSE | FX8-120P-SV1(91) |
| 45 | 1 | TEST LOOP LOOP_2838 | GP1 | KEYSTONE | 5016 |
| 46 | 5 | YELLOW LED001 | LED1-LED5 | DIGI-KEY | P512TR-ND |
| 47 | 3 | 600 100MHZ 500MA 1206 | FER1-FER3 | STEWARD | HZ1206B601R-10 |
| 48 | 2 | 1UF 16V 10% 0805 | C87-C88 | DIGI-KEY | 399-1284-2-ND |
| 49 | 2 | 0 1/8W 5% 0805 | R200,R211 | VISHAY | CRCW08050000Z0EA |
| 50 | 1 | 190 100MHZ 5A FER002 | FER4 | MURATA | DLW5BSN191SQ2 |
| 51 | 7 | 10UF 6.3V 10% 0805 | C39,C117-C118, C163-C164, C177-C178 | AVX | 08056D106KAT2A |
| 52 | 1 | 4.7UF 6.3V 10% 0805 | C90 | AVX | 08056D475KAT2A |
| 53 | 40 | 0.1UF 10V 10% 0402 | C17-C18, C41-C45,C84, C95,C100, C115-C116, C135-C142, C153-C162, C173-C176,C186, C188-C191,C200 | AVX | 0402ZD104KAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 54 | 124 | 0.01UF 16V 10% 0402 | C1-C15,C19, C22-C24, C26-C38,C40, C46-C61, C64-C83,C94, C96-C98, C104-C107, C111-C113, C119-C134, C143-C152, C165-C172, C179-C185,C192, C198-C199 | AVX | 0402YC103KAT2A |
| 55 | 102 | 10K 1/16W 5% 0402 | R9-R12,R17-R18, R20-R33,R39-R48, R50-R52,R56-R63, R65-R67,R69-R72, R80-R84,R89-R96, R100-R101,R104- R105,R107-R111, R113,R118-R119, R133-R135,R142, R146,R148-R149, R158-R160,R167, R169-R170,R174, R188,R205-R206, R210,R218-R221, R230-R235,R239 | VISHAY | CRCW040210K0FKED |
| 56 | 1 | 4.7K 1/16W 5% 0402 | R64 | VISHAY | CRCW04024K70JNED |
| 57 | 13 | 0 1/16W 5% 0402 | R5-R6,R53,R120, R136,R161-R162, R165,R168,R228- R229,R238,R240 | PANASO- NIC | ERJ-2GE0R00X |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 58 | 17 | 33 1/16W 5% 0402 | R8,R13,R34,R37- R38,R54-R55,R85- R86,R137-R138, R140,R172-R173, R227,R244-R245 | VISHAY | CRCW040233R0JNEA |
| 59 | 1 | 1.5UH 20% IND003 | L2 | COIL CRAFT | DO1608C-152MLC |
| 60 | 1 | 150UF 10V 10% D | CT1 | DIGI-KEY | 478-3321-2-ND |
| 61 | 2 | 2.2UF 10V 10% 0805 | C99,C101 | AVX | 0805ZD225KAT2A |
| 62 | 1 | 1A SK12 DO-214AA | D8 | DIODES INC | B120B-13-F |
| 63 | 2 | 107.0 1/10W 1% 0805 | R190,R192 | DIGI-KEY | 311-107CRTR-ND |
| 64 | 1 | 4.7UF 25V 20% 0805 | C25 | AVX | 0805ZD475KAT2A |
| 65 | 1 | 68PF 50V 5% 0603 | C91 | AVX | 06035A680JAT2A |
| 66 | 1 | 470PF 50V 5% 0603 | C92 | AVX | 06033A471JAT2A |
| 67 | 1 | 220UF 6.3V 20% D2E | CT3 | SANYO | 10TPE220ML |
| 68 | 1 | 1M 1/10W 5% 0603 | R19 | VISHAY | CRCW06031M00FNEA |
| 69 | 5 | 0.0 1/10W 1% 0603 | R129,R214-R217 | PHYCOMP | 232270296001L |
| 70 | 3 | 10 1/10W 5% 0603 | R151-R152,R237 | VISHAY | CRCW060310R0JNEA |
| 71 | 1 | 4700PF 16V 10% 0603 | C110 | DIGI-KEY | 311-1083-2-ND |
| 72 | 2 | 100PF 50V 5% 0603 | C108-C109 | AVX | 06035A101JAT2A |
| 73 | 10 | 2.21K 1/10W 1% 0603 | R186-R187,R191, R199,R201-R204, R207-R208 | DIGI-KEY | 311-2.21KHRTR-ND |

## ADSP-BF609 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 74 | 2 | 62.0 1/10W 1% 0603 | R153-R154 | DIGI-KEY | 311-62.0HRTR-ND |
| 75 | 3 | 1UF 6.3V 20% 0402 | C62-C63,C93 | PANASO- NIC | ECJ-0EB0J105M |
| 76 | 3 | 100 1/16W 5% 0402 | R87-R88,R141 | DIGI-KEY | 311-100JRTR-ND |
| 77 | 1 | 24.9K 1/10W 1% 0603 | R132 | DIGI-KEY | 311-24.9KHTR-ND |
| 78 | 3 | 10UF 10V 10% 0805 | C16,C114,C187 | PANASO- NIC | ECJ-2FB1A106K |
| 79 | 6 | 0.05 1/2W 1% 1206 | R121,R124-R126, R144-R145 | SEI | CSF 1/2 0.05 1%R |
| 80 | 2 | 10UF 16V 10% 1210 | C86,C103 | AVX | 1210YD106KAT2A |
| 81 | 2 | GREEN LED001 | LED6,LED8 | PANASO- NIC | LN1361CTR |
| 82 | 1 | RED LED001 | LED7 | PANASO- NIC | LN1261CTR |
| 83 | 2 | 1000PF 50V 5% 1206 | C85,C89 | AVX | 12065A102JAT2A |
| 84 | 1 | 255.0K 1/10W 1% 0603 | R130 | VISHAY | CRCW06032553FK |
| 85 | 1 | 80.6K 1/10W 1% 0603 | R131 | VISHAY | CRCW060380K6FKEA |
| 86 | 3 | 5A MBRS540T3G SMC | D5-D7 | ON SEMI | MBRS540T3G |
| 87 | 1 | VARISTOR V5.5MLA 30A 0603 | R1 | LITTLE- FUSE | V5.5MLA0603 |
| 88 | 1 | THERM 0.5A 0.4 1206 | R209 | LITTLE- FUSE | 1206L050-C |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 89 | 1 | 2.5UH 30% IND013 | L1 | COIL- CRAFT | MSS1038-252NL_ |
| 90 | 7 | 330.0 1/16W 1% 0402 | R73-R79 | DIGI-KEY | 541-330LCT-ND |
| 91 | 5 | 1.0K 1/16W 1% 0402 | R2-R3,R155-R157 | PANASO- NIC | ERJ-2RKF1001X |
| 92 | 3 | 1.50K 1/16W 1% 0402 | R15-R16,R175 | PANASO- NIC | ERJ-2RKF1501X |
| 93 | 13 | 0 1/16W 5% RNS005 | RN1-RN13 | PANASO- NIC | EXB-28VR000X |
| 94 | 3 | 22UF 16V 10% 1210 | C201-C203 | YAIYO YUDEN | EMK325BJ226KM-T |
| 95 | 1 | 33 1/16W 5% RNS003 | RN14 | PANASO- NIC | EXB-2HV330JV |
| 96 | 1 | 100.0 1/16W 1% 0402 | R4 | DIGI-KEY | 541-100LCT-ND |
| 97 | 2 | 0.036 1/2W 1% 1206 | R127-R128 | SUSUMU | RL1632S-R036-F |
| 98 | 1 | 30A GSOT05 SOT23-3 | D2 | VISHAY | GSOT05-GS08 |
| 99 | 2 | 30A GSOT03 SOT23-3 | D3-D4 | VISHAY | GSOT03-GS08 |
| 100 | 1 | 40A ESD5Z2.5T1 SOD-523 | D1 | ON SEMI | ESD5Z2.5T1G |
| 101 | 2 | 165.0 1/10W 1% 0603 | R197-R198 | DIGI-KEY | P165HTR-ND |
| 102 | 1 | 220.0 1/10W 1% 0603 | R185 | DIGI-KEY | P220HTR-ND |
| 103 | 1 | 4.87K 1/10W 1% 0402 | R189 | DIGI-KEY | 541-4.87KHCT-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 104 | 13 | 49.9 1/16W 1% 0402 | R176-R184,R193- R196 | STACK- POLE | RMCF0402FT49R9 |
| 105 | 1 | 15KV ESD7004 DFN50P250X100-1 0N | D10 | ON SEMI | ESD7004MUTAG |
| 106 | 1 | 15KV ESDA6V1SC SOT95P280-6N | D9 | DIGI-KEY | 497-6637-1-ND |
| 107 | 1 | 30K 1/10W 1% 0402 | R242 | PANASO- NIC | ERJ-2RKF3002X |
| 108 | 1 | 32.4K 1/10W 1% 0402 | R243 | PANASO- NIC | ERJ-2RKF3242X |

1

2

3

4

A

A

B

C

## ADSP-BF609 EZ-Board SCHEMATIC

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

DMC0\_A00\_Z

DMC0\_A01\_Z

DMC0\_A02\_Z

DMC0\_A03\_Z

DMC0\_A04\_Z

DMC0\_A05\_Z

DMC0\_A06\_Z

DMC0\_A07\_Z

DMC0\_A08\_Z

DMC0\_A09\_Z

DMC0\_A10\_Z

DMC0\_A11\_Z

DMC0\_A12\_Z

DMC0\_A13\_Z

DMC0\_CS0\_Z

DMC0\_BA0\_Z

DMC0\_BA1\_Z

DMC0\_BA2\_Z

DMC0\_A10\_Z

DMC0\_A12\_Z

DMC0\_A07\_Z

DMC0\_A01\_Z

DMC0\_A05\_Z

DMC0\_A11\_Z

DMC0\_A13\_Z

DMC0\_A08\_Z

DMC0\_A06\_Z

DMC0\_A02\_Z

DMC0\_A00\_Z

DMC0\_A03

DMC0\_A09

DMC0\_A04

DMC0\_BA1\_Z

DMC0\_BA0\_Z

DMC0\_BA2\_Z

A

A

Y21

U22

Y22

T20

W20

U21

W21

T21

W22

U20

R22

V22

U1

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

T22

DMC0\_A12

V21 DMC0\_A13

F20

DMC0\_CS0

R21

V20

R20

DMC0\_BA0

DMC0\_BA1

DMC0\_BA2

ADSP-BF609

BGA349C80P22X22\_1900X1900

RN1

R1A

R2A

R3A

R4A

0

RNS005

RN2

R1A

R2A

R3A

R4A

0

RNS005

RN3

R1A

R2A

R3A

R4A

0

RNS005

RN4

R1A

R2A

R3A

R4A

0

RNS005

RN5

R1A

R2A

R3A

R4A

0

RNS005

R1B

R2B

8

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

DMC0\_A10

DMC0\_A12

DMC0\_A07

DMC0\_A01

DMC0\_A05

DMC0\_A11

DMC0\_A13

DMC0\_A08

DMC0\_A06

DMC0\_A02

DMC0\_A00

DMC0\_A03\_Z

DMC0\_A09\_Z

DMC0\_A04\_Z

DMC0\_BA1

DMC0\_BA0

DMC0\_BA2

1

2

3

4

1

2

3

4

1

2

3

4

1

2

3

4

1

2

3

4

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

M21

M22

P21

N22

N21

P22

L21

L22

F22

H21

E21

J22

J21

E22

H22

F21

K22

K21

G21

G22

K20

G20

M20

L20

P20

E20

H20

N20

J20

L19

DMC0\_DQ00\_Z

DMC0\_DQ01\_Z

DMC0\_DQ02\_Z

DMC0\_DQ03\_Z

DMC0\_DQ04\_Z

DMC0\_DQ05\_Z

DMC0\_DQ06\_Z

DMC0\_DQ07\_Z

DMC0\_DQ08\_Z

DMC0\_DQ09\_Z

DMC0\_DQ10\_Z

DMC0\_DQ11\_Z

DMC0\_DQ12\_Z

DMC0\_DQ13\_Z

DMC0\_DQ14\_Z

DMC0\_DQ15\_Z

DMC0\_LDQS\_Z

DMC0\_LDQS\_Z

DMC0\_UDQS\_Z

DMC0\_UDQS\_Z

DMC0\_LDM\_Z

DMC0\_UDM\_Z

DMC0\_CK

DMC0\_CK

DMC0\_CKE\_Z

DMC0\_CAS\_Z

DMC0\_RAS\_Z

DMC0\_WE\_Z

DMC0\_ODT\_Z

VREF\_DMC

C84

0.1UF

0402

DMC0\_DQ03\_Z

DMC0\_DQ04\_Z

DMC0\_DQ05\_Z

DMC0\_DQ02\_Z

DMC0\_DQ07\_Z

DMC0\_DQ06\_Z

DMC0\_DQ01\_Z

DMC0\_DQ00\_Z

DMC0\_DQ09\_Z

DMC0\_DQ14\_Z

DMC0\_DQ12\_Z

DMC0\_DQ11\_Z

DMC0\_DQ10\_Z

DMC0\_DQ13\_Z

DMC0\_DQ15\_Z

DMC0\_DQ08\_Z

DMC0\_LDM\_Z

DMC0\_UDM\_Z

1

2

3

4

1

2

3

4

1

2

3

4

1

2

3

4

RN9

R1A

R2A

R3A

R4A

0

RNS005

RN8

R1A

R2A

R3A

R4A

0

RNS005

RN7

R1A

R2A

R3A

R4A

0

RNS005

RN6

R1A

R2A

R3A

R4A

0

RNS005

R6

0

0402

R5

0

0402

B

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

R1B

R2B

8

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

B

U37

M8 A0

M3

A1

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

R7

RFU/A15

L2

BA0

L3

BA1

L1

BA2

F3

LDM

B3

UDM

K9

ODT

K2

CKE

L8

CS

K7

RAS

L7

CAS

K3

WE

MT47H64M16

FBGA84

DMC0\_DQ03

DMC0\_DQ04

DMC0\_DQ05

DMC0\_DQ02

DMC0\_DQ07

DMC0\_DQ06

DMC0\_DQ01

DMC0\_DQ00

DMC0\_DQ09

DMC0\_DQ14

DMC0\_DQ12

DMC0\_DQ11

DMC0\_DQ10

DMC0\_DQ13

DMC0\_DQ15

DMC0\_DQ08

DMC0\_LDM

DMC0\_UDM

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

B2

VDD\_DMC

G7

VDDQ8

GNDQ3

B8

J9

E1

A1

G9

VDDQ9

GNDQ4

D2

VDDQ10

GNDQ5

D8

GNDQ6

E7

VDD1

GNDQ7

VDD2

GNDQ8

M9

VDD3

GNDQ9

R1

VDD4

GNDQ10

VDD5

GND1

J1

VDDL

GND2

GND3

F2

H2

H8

E3

A3

F8

J3

GND4

N1

DMC0\_LDQS\_Z

DMC0\_LDQS\_Z

DMC0\_UDQS\_Z

DMC0\_UDQS\_Z

DMC0\_CKE\_Z

DMC0\_WE\_Z

DMC0\_ODT\_Z

DMC0\_RAS\_Z

DMC0\_CS0\_Z

DMC0\_CAS\_Z

GND5

P9

G8

DQ0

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

UDQS

B7

UDQS

NC1

NC2

VREF

CK

CK

A8

A2

E2

J2

J8

K8

GNDL

J7

C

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

R4

100.0

0402

DMC0\_CK

CLK termination at the memory

RN10

1

2

3

4

1

2

3

4

1

2

3

4

1

2

3

4

R1A

R2A

R3A

R4A

0

RNS005

RN11

R1A

R2A

R3A

R4A

0

RNS005

RN12

R1A

R2A

R3A

R4A

0

RNS005

RN13

R1A

R2A

R3A

R4A

0

RNS005

R1B

R2B

8

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

R1B

8

R2B

7

R3B

6

R4B 5

C

DMC0\_LDQS

DMC0\_LDQS

DMC0\_UDQS

DMC0\_UDQS

DMC0\_CKE

DMC0\_WE

DMC0\_ODT

DMC0\_RAS

DMC0\_CS0

DMC0\_CAS

C17

0.1UF

0402

C18

0.1UF

0402

VREF\_DMC

Title

Size

C

Date C1

0.01UF

0402

C16

10UF

0805

C2

0.01UF

0402

C15

0.01UF

C3

0.01UF

0402

C14

0.01UF

VDD\_DMC

C4

0.01UF

0402

VDD\_DMC

C13

0.01UF

0402

0402

0402

ANALOG

C5

0.01UF

0402

C12

0.01UF

C6

0.01UF

0402

C11

0.01UF

0402

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

DSP DDR2 Interface

A0269-2011

Sheet

Board No.

1/5/12

D

DDR2 end of line terminators and VTT tracking circuit have been

omitted since overall trace length is less than 2.5" for each net.

For a custom design, please adhere to any EE-note from ADI

and any recommendations by the memory manufacturer.

VDD\_DMC

R2

1.0K

0402

R3

1.0K

0402

D

C7

0.01UF

0402

C10

0.01UF

0402

2

C8

0.01UF

0402

C9

0.01UF

0402

of Rev

1.0

16

1

2

3

4

1

2

3

4

A

PA00/SMC0\_A03/PPI2\_D00/LP0\_D0

PA01/SMC0\_A04/PPI2\_D01/LP0\_D1

PA02/SMC0\_A05/PPI2\_D02/LP0\_D2

PA03/SMC0\_A06/PPI2\_D03/LP0\_D3

PA04/SMC0\_A07/PPI2\_D04/LP0\_D4

PA05/SMC0\_A08/PPI2\_D05/LP0\_D5

PA06/SMC0\_A09/PPI2\_D06/LP0\_D6

PA07/SMC0\_A10/PPI2\_D07/LP0\_D7

PA08/SMC0\_A11/PPI2\_D08/LP1\_D0

PA09/SMC0\_A12/PPI2\_D09/LP1\_D1

PA10/SMC0\_A14/PPI2\_D10/LP1\_D2

PA11/SMC0\_A15/PPI2\_D11/LP1\_D3

PA12/SMC0\_A17/PPI2\_D12/LP1\_D4

PA13/SMC0\_A18/PPI2\_D13/LP1\_D5

PA14/SMC0\_A19/PPI2\_D14/LP1\_D6

PA15/SMC0\_A20/PPI2\_D15/LP1\_D7

PB00/SMC0\_NORCLK/PPI2\_CLK/LP0\_CLK

R228

0402

PB01/SMC0\_AMS1/PPI2\_FS1/LP0\_ACK

PB02/SMC0\_A13/PPI2\_FS2/LP1\_ACK

PB03/SMC0\_A16/PPI2\_FS3/LP1\_CLK

R229

0402

PB04/SMC0\_AMS2/SMC0\_ABE0/SPT0\_AFS

PB05/SMC0\_AMS3/SMC0\_ABE1/SPT0\_ACLK

PB06/SMC0\_A21/SPT0\_ATDV/TM0\_ACLK4

PB07/SMC0\_A22/PPI2\_D16/SPT0\_BFS

PB08/SMC0\_A23/PPI2\_D17/SPT0\_BCLK

PB09/SMC0\_BGH/SPT0\_AD0/TM0\_ACLK2

PB10/SMC0\_A24/SPT0\_BD1/TM0\_ACLK0

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PB12/SMC0\_BG/SPT0\_BTDV/SPT0\_AD1/TM0\_ACLK1

PB13/ETH0\_TXEN/PPI1\_FS1/TM0\_ACI6

PB14/ETH0\_REFCLK/PPI1\_CLK

PB15/ETH0\_PTPPPS/PPI1\_FS3

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PE05/PPI0\_D23/SPT1\_AFS

PE06/SPT1\_ATDV/PPI0\_FS3/LP3\_CLK

PE07/SPT1\_BTDV/PPI0\_FS2/LP3\_ACK

PE08/PWM0\_SYNC/PPI0\_FS1/LP2\_ACK/ACM0\_T0

PE09/PPI0\_CLK/LP2\_CLK/PWM0\_TRIP0

PE10/ETH1\_MDC/PWM1\_DL/RSI0\_D6

PE11/ETH1\_MDIO/PWM1\_DH/RSI0\_D7

PE12/ETH1\_PHYINT/PWM1\_CL/RSI0\_D5

PE13/ETH1\_CRS/PWM1\_CH/RSI0\_D4

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PE15/ETH1\_RXD1/PWM1\_BL/RSI0\_D3

PF00/PWM0\_AL/PPI0\_D00/LP2\_D0

PF01/PWM0\_AH/PPI0\_D01/LP2\_D1

PF02/PWM0\_BL/PPI0\_D02/LP2\_D2

PF03/PWM0\_BH/PPI0\_D03/LP2\_D3

PF04/PWM0\_CL/PPI0\_D04/LP2\_D4

PF05/PWM0\_CH/PPI0\_D05/LP2\_D5

PF06/PWM0\_DL/PPI0\_D06/LP2\_D6

PF07/PWM0\_DH/PPI0\_D07/LP2\_D7

PF08/SPI1\_SEL5/PPI0\_D08/LP3\_D0

PF09/SPI1\_SEL6/PPI0\_D09/LP3\_D1

PF10/ACM0\_A4/PPI0\_D10/LP3\_D2

PF11/PPI0\_D11/LP3\_D3/PWM0\_TRIP1

PF12/ACM0\_A2/PPI0\_D12/LP3\_D4

PF13/ACM0\_A3/PPI0\_D13/LP3\_D5

PF14/ACM0\_A0/PPI0\_D14/LP3\_D6

PF15/ACM0\_A1/PPI0\_D15/LP3\_D7

SMC0\_ARDY/SMC0\_NORWT

SMC0\_A1

SMC0\_A2

SMC0\_BR

A

0

0

A13

B13

A12

B12

A11

B11

A10

B10

A9

B9

A8

B8

U1

PA00/SMC0\_A03/PPI2\_D00/LP0\_D0

PA01/SMC0\_A04/PPI2\_D01/LP0\_D1

PA02/SMC0\_A05/PPI2\_D02/LP0\_D2

PA03/SMC0\_A06/PPI2\_D03/LP0\_D3

PA04/SMC0\_A07/PPI2\_D04/LP0\_D4

PA05/SMC0\_A08/PPI2\_D05/LP0\_D5

PA06/SMC0\_A09/PPI2\_D06/LP0\_D6

PA07/SMC0\_A10/PPI2\_D07/LP0\_D7

PA08/SMC0\_A11/PPI2\_D08/LP1\_D0

PA09/SMC0\_A12/PPI2\_D09/LP1\_D1

PA10/SMC0\_A14/PPI2\_D10/LP1\_D2

PA11/SMC0\_A15/PPI2\_D11/LP1\_D3

A7

PA12/SMC0\_A17/PPI2\_D12/LP1\_D4

B7 PA13/SMC0\_A18/PPI2\_D13/LP1\_D5

A6

PA14/SMC0\_A19/PPI2\_D14/LP1\_D6

B6

C12

C11

C10

C9

C8

C7

C6

A5

B5

C5

A4

B4

C4

K3

L3

M3

PA15/SMC0\_A20/PPI2\_D15/LP1\_D7

PB00/SMC0\_NORCLK/PPI2\_CLK/LP0\_CLK

PB01/SMC0\_AMS1/PPI2\_FS1/LP0\_ACK

PB02/SMC0\_A13/PPI2\_FS2/LP1\_ACK

PB03/SMC0\_A16/PPI2\_FS3/LP1\_CLK

PB04/SMC0\_AMS2/SMC0\_ABE0/SPT0\_AFS

PB05/SMC0\_AMS3/SMC0\_ABE1/SPT0\_ACLK

PB06/SMC0\_A21/SPT0\_ATDV/TM0\_ACLK4

PB07/SMC0\_A22/PPI2\_D16/SPT0\_BFS

PB08/SMC0\_A23/PPI2\_D17/SPT0\_BCLK

PB09/SMC0\_BGH/SPT0\_AD0/TM0\_ACLK2

PB10/SMC0\_A24/SPT0\_BD1/TM0\_ACLK0

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PB12/SMC0\_BG/SPT0\_BTDV/SPT0\_AD1/TM0\_ACLK1

PB13/ETH0\_TXEN/PPI1\_FS1/TM0\_ACI6

PB14/ETH0\_REFCLK/PPI1\_CLK

PB15/ETH0\_PTPPPS/PPI1\_FS3

ADSP-BF609

BGA349C80P22X22\_1900X1900

U1

AA4

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

AB4

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

Y5

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

AA5

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

AB5

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

Y6

PE05/PPI0\_D23/SPT1\_AFS

Y7

PE06/SPT1\_ATDV/PPI0\_FS3/LP3\_CLK

Y8

PE07/SPT1\_BTDV/PPI0\_FS2/LP3\_ACK

Y9

PE08/PWM0\_SYNC/PPI0\_FS1/LP2\_ACK/ACM0\_T0

Y10

PE09/PPI0\_CLK/LP2\_CLK/PWM0\_TRIP0

Y14

PE10/ETH1\_MDC/PWM1\_DL/RSI0\_D6

Y15

PE11/ETH1\_MDIO/PWM1\_DH/RSI0\_D7

Y13

PE12/ETH1\_PHYINT/PWM1\_CL/RSI0\_D5

AB14 PE13/ETH1\_CRS/PWM1\_CH/RSI0\_D4

AA16

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

AA15

PE15/ETH1\_RXD1/PWM1\_BL/RSI0\_D3

AA13

PF00/PWM0\_AL/PPI0\_D00/LP2\_D0

AB13

PF01/PWM0\_AH/PPI0\_D01/LP2\_D1

AA12

PF02/PWM0\_BL/PPI0\_D02/LP2\_D2

AB12

PF03/PWM0\_BH/PPI0\_D03/LP2\_D3

AA11

PF04/PWM0\_CL/PPI0\_D04/LP2\_D4

AB11

PF05/PWM0\_CH/PPI0\_D05/LP2\_D5

AA10

PF06/PWM0\_DL/PPI0\_D06/LP2\_D6

AB10

PF07/PWM0\_DH/PPI0\_D07/LP2\_D7

AA9

PF08/SPI1\_SEL5/PPI0\_D08/LP3\_D0

AB9

PF09/SPI1\_SEL6/PPI0\_D09/LP3\_D1

AA8

PF10/ACM0\_A4/PPI0\_D10/LP3\_D2

AB8

PF11/PPI0\_D11/LP3\_D3/PWM0\_TRIP1

AA7

PF12/ACM0\_A2/PPI0\_D12/LP3\_D4

AB7

PF13/ACM0\_A3/PPI0\_D13/LP3\_D5

AA6

PF14/ACM0\_A0/PPI0\_D14/LP3\_D6

AB6

PF15/ACM0\_A1/PPI0\_D15/LP3\_D7

D20

SMC0\_ARDY/SMC0\_NORWT

A14

SMC0\_A1

B14

SMC0\_A2

C13

SMC0\_BR

ADSP-BF609

BGA349C80P22X22\_1900X1900

B

B

K1

PC00/ETH0\_RXD0/PPI1\_D00

L2

PC01/ETH0\_RXD1/PPI1\_D01

L1

PC02/ETH0\_TXD0/PPI1\_D02

M2

PC03/ETH0\_TXD1/PPI1\_D03

M1

PC04/ETH0\_RXERR/PPI1\_D04

N2

PC05/ETH0\_CRS/PPI1\_D05

N1

PC06/ETH0\_MDC/PPI1\_D06

P2

PC07/ETH0\_MDIO/PPI1\_D07

P1

PC08/PPI1\_D08

R2

PC09/ETH1\_PTPPPS/PPI1\_D09

R1

PC10/PPI1\_D10

T2

PC11/PPI1\_D11/ETH\_PTPAUXIN

PC12/SPI0\_SEL7/PPI1\_D12

T1

PC13/SPI0\_SEL6/PPI1\_D13/ETH\_PTPCLKIN

PC14/SPI1\_SEL7/PPI1\_D14

PC15/SPI0\_SEL4/PPI1\_D15

PD00/SPI0\_D2/PPI1\_D16/SPI0\_SEL3

U2

U1

V2

V1

PD01/SPI0\_D3/PPI1\_D17/SPI0\_SEL2

W2

Y2

PD02/SPI0\_MISO

Y1

PD03/SPI0\_MOSI

W1

PD04/SPI0\_CLK

AB2

PD05/SPI1\_CLK/TM0\_ACLK7

PD06/ETH0\_PHYINT/PPI1\_FS2/TM0\_ACI5

P3

PD07/UART0\_TX/TM0\_ACI3

PD08/UART0\_RX/TM0\_ACI0

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

PD11/SPI0\_SEL1/SPI0\_SS

R3

T3

U3

V3

AA1

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

W3

AA3

PD13/SPI1\_MOSI/TM0\_ACLK5

AB3

PD14/SPI1\_MISO/TM0\_ACLK6

PD15/SPI1\_SEL2/PPI0\_D21/SPT1\_AD0

Y4

PG00/ETH1\_RXD0/PWM1\_BH/RSI0\_D2

AA14

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG05/ETH1\_TXEN/RSI0\_CMD/PWM1\_SYNC/ACM0\_T1

PG06/ETH1\_REFCLK/RSI0\_CLK/SPT2\_BTDV/PWM1\_TRIP0

PG07/SPT2\_BFS/TM0\_TMR5/CNT0\_ZM

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PG09/SPT2\_AD0/TM0\_TMR4

PG10/UART1\_RTS/SPT2\_BCLK

PG11/SPT2\_BD1/TM0\_TMR6/CNT0\_UD

PG12/SPT2\_BD0/TM0\_TMR7/CNT0\_DG

PG13/UART1\_CTS/TM0\_CLK

PG14/UART1\_RX/SYS\_IDLE1/TM0\_ACI1

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

SMC0\_D0

SMC0\_D1

SMC0\_D2

SMC0\_D3

SMC0\_D4

SMC0\_D5

SMC0\_D6

SMC0\_D7

SMC0\_D8

SMC0\_D9

SMC0\_D10

SMC0\_D11

SMC0\_D12

SMC0\_D13

SMC0\_D14

SMC0\_D15

SMC0\_AMS0

SMC0\_AOE/SMC0\_NORDV

SMC0\_AWE

SMC0\_ARE

Y17

AB17

AB15

Y18

AA17

AB16

AA19

AA18

Y16

AB21

Y19

AB18

AA20

AB19

AB20

A15

B15

B18

A17

A18

B20

C14

A19

C17

B17

A20

C18

C15

B19

C19

B16

A16

B22

A21

C16

R227

0402

SMC0\_D0

SMC0\_D1

SMC0\_D2

SMC0\_D3

SMC0\_D4

SMC0\_D5

SMC0\_D6

SMC0\_D7

SMC0\_D8

SMC0\_D9

SMC0\_D10

SMC0\_D11

SMC0\_D12

SMC0\_D13

SMC0\_D14

SMC0\_D15

PC00/ETH0\_RXD0/PPI1\_D00

PC01/ETH0\_RXD1/PPI1\_D01

PC02/ETH0\_TXD0/PPI1\_D02

PC03/ETH0\_TXD1/PPI1\_D03

PC04/ETH0\_RXERR/PPI1\_D04

PC05/ETH0\_CRS/PPI1\_D05

PC06/ETH0\_MDC/PPI1\_D06

PC07/ETH0\_MDIO/PPI1\_D07

PC08/PPI1\_D08

PC09/ETH1\_PTPPPS/PPI1\_D09

PC10/PPI1\_D10

PC11/PPI1\_D11/ETH\_PTPAUXIN

PC12/SPI0\_SEL7/PPI1\_D12

PC13/SPI0\_SEL6/PPI1\_D13/ETH\_PTPCLKIN

PC14/SPI1\_SEL7/PPI1\_D14

PC15/SPI0\_SEL4/PPI1\_D15

PD00/SPI0\_D2/PPI1\_D16/SPI0\_SEL3

PD01/SPI0\_D3/PPI1\_D17/SPI0\_SEL2

PD02/SPI0\_MISO

PD03/SPI0\_MOSI

33

PD04/SPI0\_CLK

PD05/SPI1\_CLK/TM0\_ACLK7

PD06/ETH0\_PHYINT/PPI1\_FS2/TM0\_ACI5

PD07/UART0\_TX/TM0\_ACI3

PD08/UART0\_RX/TM0\_ACI0

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

PD11/SPI0\_SEL1/SPI0\_SS

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

PD13/SPI1\_MOSI/TM0\_ACLK5

PD14/SPI1\_MISO/TM0\_ACLK6

PD15/SPI1\_SEL2/PPI0\_D21/SPT1\_AD0

PG00/ETH1\_RXD0/PWM1\_BH/RSI0\_D2

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG05/ETH1\_TXEN/RSI0\_CMD/PWM1\_SYNC/ACM0\_T1

PG06/ETH1\_REFCLK/RSI0\_CLK/SPT2\_BTDV/PWM1\_TRIP0

PG07/SPT2\_BFS/TM0\_TMR5/CNT0\_ZM

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PG09/SPT2\_AD0/TM0\_TMR4

PG10/UART1\_RTS/SPT2\_BCLK

PG11/SPT2\_BD1/TM0\_TMR6/CNT0\_UD

PG12/SPT2\_BD0/TM0\_TMR7/CNT0\_DG

PG13/UART1\_CTS/TM0\_CLK

PG14/UART1\_RX/SYS\_IDLE1/TM0\_ACI1

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

SMC0\_D[0:15]

SMC0\_AMS0

SMC0\_AOE/SMC0\_NORDV

SMC0\_AWE

SMC0\_ARE

C

SYS\_CLKOUT

C

R161

0

0402

SYS\_MODE0

SYS\_MODE1

SYS\_MODE2

USB0\_CLKIN

USB0\_DP

USB0\_DM

USB0\_VBUS

USB0\_ID

USB0\_VBC

SYS\_CLKIN

SYS\_XTAL

SYS\_HWRST

SYS\_NMI/SYS\_RESETOUT

SYS\_PWRGD

SYS\_EXTWAKE

Title

Size

C

Date J3

H3

G3

C1

A3

A2

B1

B3

C2

H1

N3

H2

G2

F3

J2

K2

U1

SYS\_BMODE0

SYS\_BMODE1

SYS\_BMODE2

USB0\_CLKIN

USB0\_DP

USB0\_DM

USB0\_VBUS

USB0\_ID

USB0\_VBC

SYS\_CLKIN

SYS\_CLKOUT

SYS\_XTAL

SYS\_HWRST

SYS\_NMI/SYS\_RESETOUT

SYS\_PWRGD

SYS\_EXTWAKE

TWI0\_SCL

C22

D22

TWI0\_SDA

C21

TWI1\_SCL

D21

TWI1\_SDA

SYS\_TDA Y12

Y11

SYS\_TDK

E2

JTG\_EMU

D3

JTG\_TCK

JTG\_TMS

E3

JTG\_TDI

D1

JTG\_TDO

D2

E1

JTG\_TRST

F2

SYS\_FAULT

F1

SYS\_FAULT

ADSP-BF609

BGA349C80P22X22\_1900X1900

<!-- image -->

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

DSP Signals

A0269-2011

D

Board No.

1/5/12

D

TWI0\_SCL

TWI0\_SDA

TWI1\_SCL

TWI1\_SDA

SYS\_TDA

SYS\_TDK

R245

0402

JTG\_TCK

JTG\_TMS

JTG\_TDI

R244

0402

JTG\_TRST

SYS\_FAULT

SYS\_FAULT

Sheet

3

33

33

JTG\_EMU

JTG\_TDO

Rev

1.0

16

of

1

2

3

4

1

2

3

4

VDD\_USB

VDD\_EXT

C114

10UF

0805

R165

0

0402

C115

0.1UF

0402

C144

0.01UF

0402

C160

0.1UF

0402

A

VDD\_EXT

U1

D11 VDD\_EXT1

F6

VDD\_EXT2

F11

F12

G6

G7

G10

G11

G12

G13

H6

H7

J6

K6

L4

VDD\_EXT3

VDD\_EXT4

VDD\_EXT5

VDD\_EXT6

VDD\_EXT7

VDD\_EXT8

VDD\_EXT9

VDD\_EXT10

VDD\_EXT11

VDD\_EXT12

VDD\_EXT13

VDD\_EXT14

VDD\_EXT15

L6

VDD\_EXT16

M6

VDD\_EXT17

N6

VDD\_EXT18

P6

VDD\_EXT19

R6

VDD\_EXT20

R7

VDD\_EXT21

T6

VDD\_EXT22

T7

T10

T11

T12

VDD\_EXT23

VDD\_EXT24

VDD\_EXT25

VDD\_EXT26

T13

VDD\_EXT27

U6

VDD\_EXT28

U11

VDD\_EXT29

U12

VDD\_EXT30

W12

VDD\_TD

E5

VDD\_USB

C116

0.1UF

0402

VDD\_TD

ADSP-BF609

BGA349C80P22X22\_1900X1900

VDD\_EXT

C143

0.01UF

0402

C159

0.1UF

0402

A

C145

C146

0.01UF

0402

0.01UF

0402

VDD\_EXT

C157

C158

0.1UF

0402

0.1UF

0402

C147

0.01UF

0402

C155

0.1UF

0402

C148

0.01UF

0402

C156

0.1UF

0402

C149

0.01UF

0402

C153

0.1UF

0402

VDD\_INT1

VDD\_INT2

VDD\_INT3

VDD\_INT4

VDD\_INT5

VDD\_INT6

VDD\_INT7

VDD\_INT8

VDD\_INT9

VDD\_INT10

VDD\_INT11

VDD\_INT12

VDD\_INT13

VDD\_INT14

VDD\_INT15

VDD\_INT16

VDD\_INT17

VDD\_INT18

VDD\_INT19

VDD\_INT20

VDD\_INT21

VDD\_INT22

VDD\_INT23

VDD\_INT24

VDD\_DMC1

VDD\_DMC2

VDD\_DMC3

VDD\_DMC4

VDD\_DMC5

VDD\_DMC6

VDD\_DMC7

VDD\_DMC8

VDD\_DMC9

VDD\_DMC10

VDD\_DMC11

VDD\_DMC12

VDD\_DMC13

VDD\_DMC14

VDD\_DMC15

VDD\_DMC16

F7

F8

F9

F10

F13

F14

F15

F16

G8

G9

G14

G15

T8

T9

T14

T15

U7

U8

U9

U10

U13

U14

U15

U16

F17

G16

G17

H16

H17

J17

K17

L17

M17

N17

P17

R16

R17

T16

T17

U17

C150

C152

0.01UF

0402

C154

0.1UF

0402

0.01UF

0402

C162

0.1UF

0402

VDD\_INT

VDD\_DMC

C151

0.01UF

0402

C161

0.1UF

0402

B

B

U1

A1 GND1

A22

GND2

B21

GND3

C20

GND4

D12

GND5

G1

GND6

J1

GND7

J9

GND8

J10

GND9

J11

GND10

J12

GND11

J13

GND12

J14

GND13

K8

GND14

K9

GND15

K10

GND16

K11

GND17

K12

GND18

K13

GND19

K14

GND20

K15

GND21

L8

GND22

L9

GND23

L10

GND24

L11

GND25

L12

GND26

L13

GND27

L14

GND28

L15

GND29

M8

GND30

M9

GND31

M10

GND32

ADSP-BF609

BGA349C80P22X22\_1900X1900

VDD\_EXT

C163

10UF

0805

C164

10UF

0805

C171

0.01UF

0402

C172

0.01UF

0402

M11

GND33

M12

GND34

M13

GND35

M14

GND36

M15

GND37

M19

GND38

N8

GND39

N9

GND40

N10

GND41

N11

GND42

N12

GND43

N13

GND44

N14

GND45

N15

GND46

P9

GND47

P10

GND48

P11

GND49

P12

GND50

P13

GND51

P14

GND52

W11

GND53

Y3

GND54

Y20

GND55

AA2

GND56

AA21

GND57

AA22

GND58

AB1

GND59

AB22

GND60

M4

GND61

B2

GND62

C3

GND63

VDD\_DMC

C170

C169

0.01UF

0402

0.01UF

0402

C

C

R168

0

0402

C168

0.01UF

0402

C167

0.01UF

0402

C119

0.01UF

0402

C133

0.01UF

0402

C135

0.1UF

0402

C166

0.01UF

0402

C120

0.01UF

0402

C134

0.01UF

0402

C136

0.1UF

0402

3.3V

R166

10K

0402

DNP

R167

10K

0402

C165

0.01UF

0402

Title

Size

C

Date VDD\_INT

C121

C122

0.01UF

0402

0.01UF

0402

VDD\_INT

C132

C131

0.01UF

0402

0.01UF

0402

VDD\_INT

C138

C137

0.1UF

0402

TP3

C176

0.1UF

0.1UF

0402

C175

0.1UF

C123

0.01UF

0402

C130

0.01UF

0402

C140

0.1UF

0402

C173

0.1UF

0402

0402

0402

ANALOG

C124

0.01UF

0402

C129

0.01UF

0402

C139

0.1UF

0402

C174

0.1UF

D

C125

0.01UF

0402

C128

0.01UF

0402

C142

0.1UF

C126

0.01UF

0402

C127

0.01UF

0402

C141

0.1UF

0402

0402

VDD\_DMC

C177

10UF

0402

0805

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

DSP Power and Ground

A0269-2011

1/5/12

Sheet

Board No.

D

C178

10UF

0805

4

VDD\_INT

C117

10UF

0805

of C118

10UF

0805

Rev

1.0

16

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

C

<!-- image -->

PB15/ETH0\_PTPPPS/PPI1\_FS3

PC11/PPI1\_D11/ETH\_PTPAUXIN

TWI0\_SCL

TWI0\_SDA

SYS\_TDA

SYS\_TDK

TEMP\_IRQ\_EN

PG09/SPT2\_AD0/TM0\_TMR4

TEMP\_THERM\_EN

PB15/ETH0\_PTPPPS/PPI1\_FS3

3.3V

C33

0.01UF

C32

0.01UF

2

4

6

IDC3X2\_SMT

IDC

3.3V

R15

1.50K

R16

1.50K

0402

0402

U54

8

7

SCK

SI

2

D\_PLUS

3 D\_MINUS

ADM1032

ADM1032

SOIC\_N8

3.3V

R20

10K

0402

C31

0.01UF

0402

0402

0402

ANALOG

U9

1 OE

2

A

PI3A125

SC70\_5

U10

1 OE

2

A

PI3A125

SC70\_5

C29

0.01UF

ALERT

6

4

THERM

R21

10K

0402

C30

0.01UF

0402

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Title

Temp. Sensor, Boot Switch, DSP Clock, USB Conn

Size

C

A0269-2011

Date

1/5/12

Sheet

5

of Rev

1.0

16

Board No.

1

3

5

P17

D

PC09/ETH1\_PTPPPS/PPI1\_D09

PC13/SPI0\_SEL6/PPI1\_D13/ETH\_PTPCLKIN

3.3V

3.3V

1

VCC

GND

5

R18

10K

0402

D

R17

10K

0402

TEMP\_IRQ

TEMP\_THERM

C23

0.01UF

0402

B

4

4

B

C28

0.01UF

0402

3.3V

TEMP\_IRQ

TEMP\_THERM

C26

C27

0.01UF

0402

0.01UF

0402

1

2

3

4

1

2

3

4

SMC0\_AMS0

SYS\_NMI/SYS\_RESETOUT

PB00/SMC0\_NORCLK/PPI2\_CLK

PD03/SPI0\_MOSI

PD04/SPI0\_CLK

SPIFLASH\_CS

SPIFLASH\_SPI0D2

SPIFLASH\_SPI0D3

A

A

3.3V

R222

10K

0402

DNP

R28

10K

0402

R42

10K

0402

32 MB BURST FLASH

(16M x 16)

SMC0\_A1

SMC0\_A2

PA00/SMC0\_A03/PPI2\_D00

PA01/SMC0\_A04/PPI2\_D01

PA02/SMC0\_A05/PPI2\_D02

PA03/SMC0\_A06/PPI2\_D03

PA04/SMC0\_A07/PPI2\_D04

PA05/SMC0\_A08/PPI2\_D05

PA06/SMC0\_A09/PPI2\_D06

PA07/SMC0\_A10/PPI2\_D07

PA08/SMC0\_A11/PPI2\_D08

PA09/SMC0\_A12/PPI2\_D09

PB02/SMC0\_A13/PPI2\_FS2

PA10/SMC0\_A14/PPI2\_D10

PA11/SMC0\_A15/PPI2\_D11

PB03/SMC0\_A16/PPI2\_FS3

PA12/SMC0\_A17/PPI2\_D12

PA13/SMC0\_A18/PPI2\_D13

PA14/SMC0\_A19/PPI2\_D14

PA15/SMC0\_A20/PPI2\_D15

PB06/SMC0\_A21/SPT0\_ATDV/TM0\_ACLK4

PB07/SMC0\_A22/PPI2\_D16/SPT0\_BFS

PB08/SMC0\_A23/PPI2\_D17/SPT0\_BCLK

PB10/SMC0\_A24/SPT0\_BD1/TM0\_ACLK0

SMC0\_ARE

SMC0\_AWE

R223

10K

0402

DNP

U38

SI

SCK

CS

WP

HOLD

W25Q32

SO8W

R29

10K

0402

SMC0\_AOE/SMC0\_NORDV

3.3V

R30

10K

0402

R31

10K

0402

R32

10K

0402

5

6

1

3

7

8

VCC

GND

4

A1

B1

C1

D1

D2

A2

C2

A3

B3

C3

D3

C4

A5

B5

C5

D7

D8

A7

B7

C7

C8

A8

G1

H8

B4

F8

G8

D4

C6

F6

A4

U44

A1

A2

A3

A4

A5

A6

A7

A8

A9

A10

A11

A12

A13

A14

A15

A16

A17

A18

A19

A20

A21

A22

A23

NC7

CE

OE

WE

RST

WP

ADV

VPEN

E6

CLK

PC28F128P33B

EBGA64

D5

D6

VCCQ1

GND1

G4

VCCQ2

GND2

D0

D1

D2

D3

D4

D5

D6

D7

D8

D9

D10

D11

D12

D13

D14

D15

WAIT

NC1

NC2

NC3

NC4

NC5

NC6

GNDQ1

GNDQ2

B2

H6

H2

H4

32Mb QUAD SPI FLASH

R33

10K

0402

R34

33

0402

3.3V

VCCQ3

3.3V

A6

H3

VCC1

VCC2

SO

2

F2

E2

G3

E4

E5

G5

G6

H7

E1

E3

F3

F4

F5

H5

G7

E7

F7

E8

B8

F1

G2

H1

B6

C34

0.01UF

0402

B

SMC0\_D0

SMC0\_D1

SMC0\_D2

SMC0\_D3

SMC0\_D4

SMC0\_D5

SMC0\_D6

SMC0\_D7

SMC0\_D8

SMC0\_D9

SMC0\_D10

SMC0\_D11

SMC0\_D12

SMC0\_D13

SMC0\_D14

SMC0\_D15

B

SMC0\_D[0:15]

3.3V

R35

10K

0402

DNP

R36

10K

0402

DNP

PD02/SPI0\_MISO

R138

33

0402

3.3V

R139

0

0402

DNP

U59

SN74LVC1G04

SOT23-5

C35

0.01UF

0402

C36

0.01UF

0402

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PE15/ETH1\_RXD1/PWM1\_BL/RSI0\_D3

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PG00/ETH1\_RXD0/PWM1\_BH/RSI0\_D2

PE13/ETH1\_CRS/PWM1\_CH/RSI0\_D4

PE12/ETH1\_PHYINT/PWM1\_CL/RSI0\_D5

PE10/ETH1\_MDC/PWM1\_DL/RSI0\_D6

PE11/ETH1\_MDIO/PWM1\_DH/RSI0\_D7

C37

0.01UF

0402

RN14

1 R1A

2

R2A

3

4

5

6

7

8

R3A

R4A

R5A

R6A

R7A

R8A

33

RNS003

PG06/ETH1\_REFCLK/RSI0\_CLK/SPT2\_BTDV/PWM1\_TRIP0

PG05/ETH1\_TXEN/RSI0\_CMD/PWM1\_SYNC/ACM0\_T1

R137

33

0402

C38

0.01UF

0402

C

16

R1B

15

R2B

14

R3B

13

R4B

12

R5B

11

R6B

10

R7B

9

R8B

SMC0\_ARDY/SMC0\_NORWT

C

MMC\_D1

MMC\_D3

MMC\_D0

MMC\_D2

MMC\_D4

MMC\_D5

MMC\_D6

MMC\_D7

R38

0402

R37

0402

MMC\_D0

MMC\_D1

MMC\_D2

MMC\_D3

MMC\_D4

MMC\_D5

MMC\_D6

MMC\_D7

SD\_CD

SD\_WP

SD\_CD\_EN

PG10/UART1\_RTS/SPT2\_BCLK

SD\_WP\_EN

PG13/UART1\_CTS/TM0\_CLK

SPIFLASH\_CS\_EN

PD11/SPI0\_SEL1/SPI0\_SS

SPI0D2\_EN

PD00/SPI0\_D2/PPI1\_D16/SPI0\_SEL3

SPI0D3\_EN

PD01/SPI0\_D3/PPI1\_D17/SPI0\_SEL2

33

33

3.3V

R39

10K

0402

R22

10K

0402

Title

Size

C

Date R40

10K

0402

R23

10K

R41

10K

0402

R24

10K

R25

10K

0402

0402

0402

ANALOG

R26

10K

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Memory

A0269-2011

D

Board No.

1/5/12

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

J5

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

CON067

3

GND2

6

GND3

18

GND4

21

GND5

GND6

27

SD\_CONN

"SD CARD"

U15

1 OE

2

A

B

4

PI3A125

SC70\_5

U14

1 OE

2

A

PI3A125

SC70\_5

U13

1 OE

2

A

PI3A125

SC70\_5

U12

1 OE

2

A

PI3A125

SC70\_5

U11

1 OE

2

A

PI3A125

SC70\_5

28

SD\_CD

SD\_WP

SPIFLASH\_CS

SPIFLASH\_SPI0D2

SPIFLASH\_SPI0D3

D

SD CARD

3.3V

4

19

VDD1

VDD2

B

B

B

B

4

4

4

4

Sheet

6

C40

0.01UF

0402

of C39

10UF

0805

Rev

1.0

16

1

2

3

4

1

2

3

4

A

UART0RTS\_EN

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

UART0RX\_EN

PD08/UART0\_RX/TM0\_ACI0

UART0CTS\_EN

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

UART0CTS\_RTS\_LPBK

UART0CTS\_RST\_EN

CTS

A

3.3V

R44

10K

0402

R47

10K

0402

R45

10K

0402

3.3V

C47

0.01UF

0402

3.3V

R49

10K

0402

DNP

R48

10K

0402

R46

10K

0402

C48

0.01UF

0402

U21

1 OE

2

A

PI3A125

SC70\_5

U20

1 OE

2

A

PI3A125

SC70\_5

U19

1 OE

2

A

PI3A125

SC70\_5

U18

1 OE

2

A

PI3A125

SC70\_5

U17

1 OE

2

A

PI3A125

SC70\_5

C49

0.01UF

0402

B

B

4

4

B

B

B

4

4

4

C50

0.01UF

0402

R50

10K

0402

C51

0.01UF

0402

R51

10K

0402

C52

0.01UF

0402

B

B

PD07/UART0\_TX/TM0\_ACI3

R53

0402

R54

0402

R55

0402

UART0CTS\_146\_EN

UART0\_DTR\_DCD\_DSR

3.3V

R52

10K

0402

0

33

33

3.3V

R43

10K

0402

U16

1 OE

2

A

PI3A125

SC70\_5

C41

0.1UF

0402

C42

0.1UF

0402

R56

10K

0402

B

4

UART 0

U39

6 C1+

20

C1-

2

4

5

19

7

8

9

10

11

C2+

C2-

EN

SD

T1IN

T2IN

T3IN

R1OUT

R2OUT

12

R3OUT

ADM3315

TSSOP24

R57

10K

0402

1

V+

21

V-

24

C3+

22

C3-

18

T1OUT

17

T2OUT

16

T3OUT

15

R1IN

14

R2IN

13

R3IN

C

C

3.3V

C45

0.1UF

0402

C43

0.1UF

0402

C44

0.1UF

0402

Title

Size

C

Date

"DCE"

ANALOG

6

7

8

9

CON038

DB9

3.3V

C46

0.01UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

UART0

A0269-2011

D

Board No.

1/5/12

J2

1

2

3

4

5

D

Sheet

7

of Rev

1.0

16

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

C

<!-- image -->

## ROTARY ENCODER

<!-- image -->

B

A

C

Title

Size

C

Date ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

CAN and Rotary Encoder

A0269-2011

1/5/12

Sheet

Board No.

D

8

of Rev

1.0

16

1

2

3

4

1

2

3

4

PC07/ETH0\_MDIO/PPI1\_D07

PC06/ETH0\_MDC/PPI1\_D06

PC05/ETH0\_CRS/PPI1\_D05

PC00/ETH0\_RXD0/PPI1\_D00

PC01/ETH0\_RXD1/PPI1\_D01

PC04/ETH0\_RXERR/PPI1\_D04

ETHERNET\_EN

PC02/ETH0\_TXD0/PPI1\_D02

PC03/ETH0\_TXD1/PPI1\_D03

PB13/ETH0\_TXEN/PPI1\_FS1/TM0\_ACI6

PD06/ETH0\_PHYINT/PPI1\_FS2/TM0\_ACI5

ETHERNET\_EN

3.3V

R171

10K

0402

DNP

U43

1

OE

GND

50MHZ

2

OSC012

R206

10K

0402

A

RMII\_CLK\_EN

A

R169

10K

0402

R170

10K

0402

3.3V

4

VDD

U4

2 A1

3

A2

4

A3

5

A4

6

A5

7

A6

8

A7

9

A8

19

OE

SN74CB3Q3245

TSSOP20

U5

2 A1

3

A2

4

A3

5

A4

6

A5

7

A6

8

A7

9

A8

19

OE

SN74CB3Q3245

10

TSSOP20

OUT

3

3.3V

20

VCC

GND

10

3.3V

20

VCC

GND

B1

B2

B3

B4

B5

B6

B7

B8

B1

B2

B3

B4

B5

B6

B7

B8

18

17

16

15

14

13

12

11

18

17

16

15

14

13

12

11

PHY OSC

R172

33

0402

R173

33

0402

R176

0402

R177

0402

R178

0402

R179

0402

R180

0402

R181

0402

R182

0402

R183

0402

R184

0402

TP4

3.3V

C179

0.01UF

0402

PHY\_CLKIN

PB14/ETH0\_REFCLK/PPI1\_CLK

49.9

49.9

49.9

49.9

49.9

49.9

49.9

49.9

49.9

C180

0.01UF

0402

ET0MDIO\_Z

ET0MDC\_Z

ET0CRS\_Z

ET0RXD0\_Z

ET0RXD1\_Z

ET0RXERR\_Z

ET0TXD0\_Z

ET0TXD1\_Z

ET0TXEN\_Z

PD06/ETH0\_PHYINT\_Z

3.3V

C181

0.01UF

0402

OSC

TP28

B

ET0MDIO\_Z

ET0MDC\_Z

PHYAD4

PHYAD3

ET0RXD1\_Z

ET0RXD0\_Z

PHYAD0

MII\_MODE

ET0RXERR\_Z

ET0TXEN\_Z

ET0TXD0\_Z

ET0TXD1\_Z

SNI\_MODE

ET0CRS\_Z

SYS\_HWRST

PHY\_PWR\_DWN\_INT

PHY\_CLKIN

PHYINT\_EN

PD06/ETH0\_PHYINT\_Z

B

R203

2.21K

0603

30

31

46

45

44

43

42

39

38

41

1

2

3

4

5

6

40

29

7

34

33

25

U49

MDIO

MDC

RXD3/PHYAD4

RXD2/PHYAD3

RXD1/PHTAD2

RXD0/PHYAD1

COL/PHYAD0

RX\_DV/MII\_MODE

RX\_CLK

RX\_ER/MDIX\_EN

TX\_CLK

TX\_EN

TXD0

TXD1

TXD2

TXD3/SNI\_MODE

CRS/CRS\_DV/LED\_CFG

RESET

PWR\_DOWN/INT

X1

X2

25MHZ\_OUT

DP83848

LQFP48

U35

1 OE

2

A

PI3A125

SC70\_5

R188

10K

0402

ET0MDIO\_Z

PD06/ETH0\_PHYINT\_Z

MII\_MODE

SNI\_MODE

3.3V

32

IOVDD1

48

IOGND1

35

IOGND2

47

B

4

IOVDD2

DGND

36

22

AVDD

AGND1

15

AGND2

19

3.3V

R205

10K

0402

PHY\_PWR\_DWN\_INT

3.3V

R175

1.50K

0402

R174

R202

10K

0402

R201

2.21K

0603

2.21K

0603

TXP

TXN

RXP

RXN

LED\_LINK/AN0

LED\_SPEED/AN1

LED\_ACT/AN\_EN

TCK

TDO

TMS

TRST

TDI

RESERVED1

RESERVED2

RBIAS

PFBOUT

PFBIN1

PFBIN2

17

16

14

13

28

27

26

8

9

10

11

12

20

21

24

23

18

37

3.3V

LED8

GREEN

LED001

R185

220.0

0603

R189

4.87K

0402

3.3V

C185

0.01UF

0402

C

"SPEED"

R186

R187

2.21K

0603

2.21K

0603

C188

0.1UF

0402

3.3V

C182

0.01UF

0402

C

C189

0.1UF

0402

C183

0.01UF

0402

SHGND2

R200

0

0805

R193

49.9

0402

C186

0.1UF

0402

C184

0.01UF

0402

3.3V

C190

0.1UF

0402

C187

10UF

0805

R194

49.9

0402

R192

107.0

0805

R190

107.0

0805

Title

Size

C

Date R195

49.9

0402

C191

0.1UF

0402

Board No.

R196

49.9

0402

1/5/12

R197

165.0

0603

PHYAD4

PHYAD3

ET0RXD1\_Z

ET0RXD0\_Z

PHYAD0

R198

165.0

0603

D

SHGND2

3.3V

R208

2.21K

0603

R191

2.21K

0603

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Ethernet

A0269-2011

D

J1

1

2

3

4

5

6

7

8

9

10

11

12

13

14

LED1

LED2

SHIELD1

SHIELD2

CON065

RJ45

PHY Address is 00001

R199

R204

R207

2.21K

0603

2.21K

0603

9

2.21K

0603

Rev

1.0

16

Sheet of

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

<!-- image -->

B

<!-- image -->

JTAG SWITCHES

<!-- image -->

<!-- image -->

<!-- image -->

USING TWO OR MORE EZ-BOARDS (LINK PORT CABLES REQUIRED FOR MORE THAN TWO BOARDS) MULTI PROCESSOR JTAG SETTINGS VIA HP-USB EMUALTOR

| SWITCH | TO EMULATOR BOARD ATTACHED | TO EMULATOR BOARD(S) NOT ATTACHED |
| - | - | - |
| SW1.1 | ON | OFF |
| SW1.2 | ON | ON |
| SW1.3 | ON | OFF |
| SW1.4 | ON | ON |
| SW1.5 | ON | OFF |
| SW1.6 | ON | ON |
| SW1.7 | ON | OFF |
| SW1.8 | ON | ON |
| SW3.1 | ON | OFF |
| SW3.2 | OFF | OFF |
| SW4.1 | OFF | OFF |
| SW4.2 | ON | ON |
| SW5.1 | OFF | ON |
| SW5.2 | ON | OFF |

B

| SWITCH | TO EMULATOR BOARD ATTACHED |
| - | - |
| SW1.1 | ON |
| SW1.2 | OFF |
| SW1.3 | ON |
| SW1.4 | OFF |
| SW1.5 | ON |
| SW1.6 | OFF |
| SW1.7 | ON |
| SW1.8 | OFF |
| SW3.1 | ON |
| SW3.2 | OFF |
| SW4.1 | ON |
| SW4.2 | OFF |
| SW5.1 | OFF |
| SW5.2 | OFF |

SINGLE PROCESSOR JTAG SETTINGS EMUALTOR OR DEBUG AGENT (DEFAULT)

<!-- image -->

C

C

<!-- image -->

D

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| JTAG, Linkport 0 and 1 ADSP-BF609 EZ-Board Title | JTAG, Linkport 0 and 1 ADSP-BF609 EZ-Board Title | JTAG, Linkport 0 and 1 ADSP-BF609 EZ-Board Title | JTAG, Linkport 0 and 1 ADSP-BF609 EZ-Board Title |
| - | - | - | - |
| C Size | Board No. | A0269-2011 | 1.0 Rev |
| Date | 1/5/12 | 10 Sheet | 16 of |

1

2

3

4

1

2

3

4

LABEL "PB1"

SW6

MOMENTARY

SWT024

LABEL "PB2"

SW7

MOMENTARY

SWT024

R87

100

0402

R88

100

0402

SW10

MOMENTARY

SWT024

3.3V

R93

10K

0402

U3

5

74LVC14A

SOIC14

A

A

3.3V

R141

100

0402

6

R89

10K

0402

C62

1UF

0402

R90

10K

0402

C63

1UF

0402

R94

10K

0402

U3

9

8

74LVC14A

SOIC14

1

3

U3

74LVC14A

SOIC14

U3

74LVC14A

SOIC14

3.3V

R95

10K

0402

C93

1UF

0402

2

4

11

R85

33

0402

R86

33

0402

U3

10

74LVC14A

SOIC14

3.3V

C64

0.01UF

0402

4

B

4

B

R140

33

0402

U23

OE 1

A

2

PI3A125

SC70\_5

U22

OE 1

A

2

PI3A125

SC70\_5

4

B

R91

10K

0402

PUSHBUTTON2\_EN

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

R92

10K

0402

U7

OE 1

A

2

PI3A125

SC70\_5

3.3V

R142

10K

0402

B

LED1\_GPIO1\_EN

PG14/UART1\_RX/SYS\_IDLE1/TM0\_ACI1

LED2\_GPIO2\_EN

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

LED3\_GPIO3\_EN

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

LED4\_GPIO4\_EN

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PUSHBUTTON1\_EN

PB10/SMC0\_A24/SPT0\_BD1/TM0\_ACLK0

3.3V

C192

0.01UF

0402

WAKE\_PUSHBUTTON\_EN

PE12/ETH1\_PHYINT/PWM1\_CL/RSI0\_D5

B

C58

0.01UF

0402

R69

10K

0402

C94

0.01UF

0402

R70

10K

0402

R71

10K

R72

10K

0402

0402

UART0\_DTR\_DCD\_DSR

CTS

U27

1 OE

2

A

PI3A125

SC70\_5

U26

1 OE

2

A

PI3A125

SC70\_5

U25

1 OE

2

A

PI3A125

SC70\_5

U24

1 OE

2

A

PI3A125

SC70\_5

B

B

B

B

4

4

4

4

R84

10K

0402

R218

10K

0402

R83

10K

0402

1

2

C

R219

10K

0402

U52

4

SN74LVC1G08

SOT23-5

SW8

MOMENTARY

SWT024

"RESET"

C

R220

10K

0402

R221

10K

0402

3.3V

C53

0.01UF

0402

3.3V

C54

0.01UF

0402

R82

10K

0402

1

2

U8

2 1A1

4

1A2

6

8

11

13

15

17

1

19

1A3

1A4

2A1

2A2

2A3

2A4

OE1

OE2

IDT74FCT3244APY

SSOP20

C55

0.01UF

0402

C56

0.01UF

0402

R81

10K

0402

3.3V

U53

4

SN74LVC1G08

SOT23-5

3.3V

C59

0.01UF

0402

C60

0.01UF

0402

Title

Size

C

Date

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

3.3V

Board No.

LED4

YELLOW

LED001

R74

330.0

0402

C57

0.01UF

0402

"RESET"

U48

1

MR

4 PFI

8

RESET

7

RESET

5

PFO

ADM708SARZ

SOIC8

C61

0.01UF

0402

ANALOG

D

LED2

YELLOW

LED001

R76

330.0

0402

TEMP\_THERM

LED7

RED

LED001

R79

330.0

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Push Buttons, Reset, LEDs

A0269-2011

1/5/12

Sheet

LED3

YELLOW

LED001

R75

330.0

0402

3.3V

D

LED1

YELLOW

LED001

R77

330.0

0402

R80

10K

0402

3.3V

11

POWER

LED6

GREEN

LED001

R78

330.0

0402

R73

330.0

0402

SYS\_HWRST

3.3V

of LED5

YELLOW

LED001

Rev

1.0

16

1

2

3

4

1

2

3

4

TWI0\_SCL

TWI0\_SDA

SYS\_HWRST

R96

10K

0402

R97

10K

0402

DNP

| BOOT[0] | OVERRIDE_SMC0_ LP0_BOOT | SMC0_LP0_EN | U41 output |
| - | - | - | - |
| 0 | 0 | X | LP0 |
| 0 | 1 | 0 | LP0 |
| 1 | 0 | X | SMC0_EPPI2 |
| 1 | 1 | 1 | SMC0_EPPI2 |

U41 output selection table

U3

OVERRIDE\_SMC0\_LP0\_BOOT

3.3V

3.3V

C81

0.01UF

0402

C82

0.01UF

0402

13

12

R98

A

3.3V

R99

10K

0402

DNP

R100

10K

0402

10K

0402

DNP

R101

10K

0402

A

5

8

9

14

16

15

11

I2C address 0100 001

U45

VDD

SCL

SDA

RESET

INTA

INTB

A0

12

A1

13 A2

MCP23017

QFN65P600X600-29N

17

GPA0

18

GPA1

19

GPA2

20

GPA3

21

GPA4

22

GPA5

23

GPA6

24

GPA7

25

GPB0

26

GPB1

27

GPB2

28

GPB3

1

GPB4

2

GPB5

3

GPB6

4

GPB7

74LVC14A

SOIC14

OVERRIDE\_SMC0\_LP0\_BOOT

SYS\_MODE0

OVERRIDE\_EBIU\_LP0\_BOOT

SMC0\_LP0\_EN

OVERRIDE\_EBIU\_LP0\_BOOT

3.3V

R108

10K

0402

R109

10K

0402

CAN\_EN

CAN\_STB

CAN0\_ERR\_EN

CAN0RX\_EN

CNT0UD\_EN

CNT0DG\_EN

CNT0ZM\_EN

RMII\_CLK\_EN

UART0RTS\_EN

UART0RX\_EN

UART0CTS\_EN

UART0CTS\_RTS\_LPBK

UART0CTS\_RST\_EN

UART0CTS\_146\_EN

TEMP\_IRQ\_EN

TEMP\_THERM\_EN

U29

1 OE

2

A

PI3A125

SC70\_5

U28

1 OE

2

A

PI3A125

SC70\_5

3.3V

C67

0.01UF

0402

B

B

4

4

C68

0.01UF

0402

3.3V

C65

0.01UF

0402

U41\_SEL

C69

0.01UF

0402

B

C70

0.01UF

0402

B

TWI0\_SCL

TWI0\_SDA

SYS\_HWRST

R106

10K

0402

DNP

R105

10K

0402

3.3V

R104

R103

10K

0402

R102

10K

0402

10K

0402

DNP

R107

10K

0402

DNP

PA00/SMC0\_A03/PPI2\_D00/LP0\_D0

PA01/SMC0\_A04/PPI2\_D01/LP0\_D1

PA02/SMC0\_A05/PPI2\_D02/LP0\_D2

PA03/SMC0\_A06/PPI2\_D03/LP0\_D3

PA04/SMC0\_A07/PPI2\_D04/LP0\_D4

PA05/SMC0\_A08/PPI2\_D05/LP0\_D5

PA06/SMC0\_A09/PPI2\_D06/LP0\_D6

PA07/SMC0\_A10/PPI2\_D07/LP0\_D7

PB00/SMC0\_NORCLK/PPI2\_CLK/LP0\_CLK

PB01/SMC0\_AMS1/PPI2\_FS1/LP0\_ACK

3.3V

R116

10K

0402

DNP

R117

10K

0402

DNP

C71

0.01UF

0402

C72

0.01UF

0402

5

8

9

14

16

15

11

I2C address 0100 010

U46

VDD

SCL

SDA

RESET

INTA

INTB

A0

12

A1

13 A2

MCP23017

QFN65P600X600-29N

3.3V

U41

2

A0

3

A1

5

A2

6

A3

8

A4

9

A5

10

A6

11

A7

14 A8

15

A9

17

NC0

19

NC1

41

NC2

42

NC3

12

SEL

PI3LVD512

QFN50P350X900-43N

3.3V

C73

0.01UF

0402

C74

0.01UF

0402

1

VDD0

4

VDD1

17

GPA0

OVERRIDE\_SMC0\_LP0\_BOOT

18

GPA1

19

GPA2

20

GPA3

21

GPA4

22

GPA5

23

GPA6

24

GPA7

25

GPB0

26

GPB1

27

GPB2

28

GPB3

1

GPB4

2

GPB5

3

GPB6

4

GPB7

22

31

VDD4

VDD5

GND

43

C75

0.01UF

0402

SMC0\_EPPI2\_LP1\_SWITCH

SMC0\_LP0\_EN

LED1\_GPIO1\_EN

LED2\_GPIO2\_EN

LED3\_GPIO3\_EN

LED4\_GPIO4\_EN

PUSHBUTTON1\_EN

PUSHBUTTON2\_EN

SD\_CD\_EN

SD\_WP\_EN

SPIFLASH\_CS\_EN

SPI0D2\_EN

SPI0D3\_EN

39

C66

0.01UF

0402

LP0\_D0

37

38

36

35

33

34

32

30

28

29

27

26

24

25

23

16

20

18

0B1

0B2

1B1

1B2

2B1

2B2

3B1

3B2

4B1

4B2

5B1

5B2

6B1

6B2

7B1

7B2

8B1

8B2

9B1

9B2

21

C76

0.01UF

0402

PA00/SMC0\_A03/PPI2\_D00

LP0\_D1

PA01/SMC0\_A04/PPI2\_D01

LP0\_D2

PA02/SMC0\_A05/PPI2\_D02

LP0\_D3

PA03/SMC0\_A06/PPI2\_D03

LP0\_D4

PA04/SMC0\_A07/PPI2\_D04

LP0\_D5

PA05/SMC0\_A08/PPI2\_D05

LP0\_D6

PA06/SMC0\_A09/PPI2\_D06

LP0\_D7

PA07/SMC0\_A10/PPI2\_D07

LP0CK

PB00/SMC0\_NORCLK/PPI2\_CLK

LP0ACK

PB01/SMC0\_AMS1/PPI2\_FS1

C77

C78

0.01UF

0402

0.01UF

0402

7

VDD2

13

VDD3

40

VDD6

C

3.3V

C

TWI0\_SCL

TWI0\_SDA

SYS\_HWRST

R111

10K

0402

R115

10K

0402

3.3V

R113

R114

10K

0402

R112

10K

0402

10K

0402

DNP

R110

10K

0402

DNP

DNP

U40

PA08/SMC0\_A11/PPI2\_D08/LP1\_D0

PA09/SMC0\_A12/PPI2\_D09/LP1\_D1

PA10/SMC0\_A14/PPI2\_D10/LP1\_D2

PA11/SMC0\_A15/PPI2\_D11/LP1\_D3

PA12/SMC0\_A17/PPI2\_D12/LP1\_D4

PA13/SMC0\_A18/PPI2\_D13/LP1\_D5

PA14/SMC0\_A19/PPI2\_D14/LP1\_D6

PA15/SMC0\_A20/PPI2\_D15/LP1\_D7

PB02/SMC0\_A13/PPI2\_FS2/LP1\_ACK

PB03/SMC0\_A16/PPI2\_FS3/LP1\_CLK

3.3V

R230

10K

0402

R143

10K

0402

DNP

ANALOG

31

VDD5

GND

I2C address 0100 011

GPA0

PHYINT\_EN

17

GPA1

GPA2

GPA3

GPA4

GPA5

GPA6

GPA7

GPB0

GPB1

GPB2

GPB3

GPB4

GPB5

GPB6

GPB7

7

18

19

20

21

22

23

24

25

26

27

28

1

2

3

4

13

VDD2

VDD3

PHY\_PWR\_DWN\_INT

PHYAD0

ISOLATE MODE FOR PHY (SET TO OUTPUT LOW)

ETHERNET\_EN

WAKE\_PUSHBUTTON\_EN

PD0\_SPI0D2\_EPPI1D16\_SPI0SEL3\_EI3\_EN

PD1\_SPI0D3\_EPPI1D17\_SPI0SEL2\_EI3\_EN

PD2\_SPI0MISO\_EI3\_EN

PD3\_SPI0MOSI\_EI3\_EN

PD4\_SPI0CK\_EI3\_EN

3.3V

C83

0.01UF

0402

39

0B1

37

0B2

38

1B1

36

1B2

35

2B1

33

2B2

34

3B1

32

3B2

30

4B1

28

4B2

29

5B1

27

5B2

26

6B1

24

6B2

25

7B1

23

7B2

16

8B1

20

8B2

18

9B1

21

9B2

43

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

SoftConfig Switches, IO Extender ICs

Board No.

A0269-2011

1/5/12

Sheet

12

2

3

5

6

8

9

10

A0

A1

A2

A3

A4

A5

A6

11

A7

14 A8

15

A9

17

19

41

42

12

NC0

NC1

NC2

NC3

SEL

PI3LVD512

QFN50P350X900-43N

SMC0\_EPPI2\_LP1\_SWITCH

C79

C80

0.01UF

0402

0.01UF

0402

Title

Size

C

Date U47

5

VDD

8

SCL

9

SDA

14

RESET

16

INTA

15

INTB

11

A0

12

A1

13 A2

MCP23017

QFN65P600X600-29N

3.3V

1

VDD0

4

VDD1

22

VDD4

40

VDD6

D

D

LP1\_D0

PA08/SMC0\_A11/PPI2\_D08

LP1\_D1

PA09/SMC0\_A12/PPI2\_D09

LP1\_D2

PA10/SMC0\_A14/PPI2\_D10

LP1\_D3

PA11/SMC0\_A15/PPI2\_D11

LP1\_D4

PA12/SMC0\_A17/PPI2\_D12

LP1\_D5

PA13/SMC0\_A18/PPI2\_D13

LP1\_D6

PA14/SMC0\_A19/PPI2\_D14

LP1\_D7

PA15/SMC0\_A20/PPI2\_D15

LP1ACK

PB02/SMC0\_A13/PPI2\_FS2

LP1CK

PB03/SMC0\_A16/PPI2\_FS3

of Rev

1.0

16

1

2

3

4

1

2

3

4

A

PE09/PPI0\_CLK/LP2\_CLK/PWM0\_TRIP0

PE07/SPT1\_BTDV/PPI0\_FS2/LP3\_ACK

PF00/PWM0\_AL/PPI0\_D00/LP2\_D0

PF02/PWM0\_BL/PPI0\_D02/LP2\_D2

PF04/PWM0\_CL/PPI0\_D04/LP2\_D4

PF06/PWM0\_DL/PPI0\_D06/LP2\_D6

PF08/SPI1\_SEL5/PPI0\_D08/LP3\_D0

PF10/ACM0\_A4/PPI0\_D10/LP3\_D2

PF12/ACM0\_A2/PPI0\_D12/LP3\_D4

PF14/ACM0\_A0/PPI0\_D14/LP3\_D6

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PB05/SMC0\_AMS3/SMC0\_ABE1/SPT0\_ACLK

PB04/SMC0\_AMS2/SMC0\_ABE0/SPT0\_AFS

PB06/SMC0\_A21/SPT0\_ATDV/TM0\_ACLK4

PB09/SMC0\_BGH/SPT0\_AD0/TM0\_ACLK2

PB12/SMC0\_BG/SPT0\_BTDV/SPT0\_AD1/TM0\_ACLK1

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PD4\_SPI0CK\_EI3

PD2\_SPI0MISO\_EI3

PD0\_SPI0D2\_EPPI1D16\_SPI0SEL3\_EI3

PD11/SPI0\_SEL1/SPI0\_SS

PC12/SPI0\_SEL7/PPI1\_D12

R118

0402

5V

A

TWI0\_SCL

TWI0\_SDA

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PG14/UART1\_RX/SYS\_IDLE1/TM0\_ACI1

SYS\_EXTWAKE

SYS\_HWRST

SYS\_CLKOUT

10K

P1A

94

PPI0\_CLK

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

119

RSVD17

HIROSE\_FX8-120P-SV1(91)

1A

PPI\_FS1

PPI0\_FS3

PPI0\_D1

PPI0\_D3

PPI0\_D5

PPI0\_D7

PPI0\_D9

PPI0\_D11

PPI0\_D13

PPI0\_D15

PPI0\_D17

PPI0\_D19

PPI0\_D21

PPI0\_D23

SPORT1\_CLK

SPORT1\_FS

SPORT1\_TDV

SPORT1\_D0

SPORT1\_D1

27

26

20

19

18

16

15

14

13

110

10

9

8

7

92

90

30

91

31

SPI0\_RDY

50

84

SPI0\_MOSI

SPI0\_D3

34

SPI0\_SEL\_A

85

SPI0\_SEL\_C 38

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

UART0\_TX

SLEEP*

RESET\_OUT*

72

62

64

57

USB\_VCC

5

116

VIO

GND2

4

GND4

GND6

GND8

GND10

GND12

GND14

GND16

GND18

GND20

GND22

GND24

RSVD2

RSVD4

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

11

23

36

46

58

69

81

93

104

115

118

21

24

51

54

66

68

96

100

B

PE08/PWM0\_SYNC/PPI0\_FS1/LP2\_ACK/ACM0\_T0

PE06/SPT1\_ATDV/PPI0\_FS3/LP3\_CLK

PF01/PWM0\_AH/PPI0\_D01/LP2\_D1

PF03/PWM0\_BH/PPI0\_D03/LP2\_D3

PF05/PWM0\_CH/PPI0\_D05/LP2\_D5

PF07/PWM0\_DH/PPI0\_D07/LP2\_D7

PF09/SPI1\_SEL6/PPI0\_D09/LP3\_D1

PF11/PPI0\_D11/LP3\_D3/PWM0\_TRIP1

PF13/ACM0\_A3/PPI0\_D13/LP3\_D5

PF15/ACM0\_A1/PPI0\_D15/LP3\_D7

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PD15/SPI1\_SEL2/PPI0\_D21/SPT1\_AD0

PE05/PPI0\_D23/SPT1\_AFS

PB08/SMC0\_A23/PPI2\_D17/SPT0\_BCLK

PB07/SMC0\_A22/PPI2\_D16/SPT0\_BFS

PB12/SMC0\_BG/SPT0\_BTDV/SPT0\_AD1/TM0\_ACLK1

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PB10/SMC0\_A24/SPT0\_BD1/TM0\_ACLK0

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

PD3\_SPI0MOSI\_EI3

PD1\_SPI0D3\_EPPI1D17\_SPI0SEL2\_EI3

PC15/SPI0\_SEL4/PPI1\_D15

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

TWI1\_SCL

TWI1\_SDA

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PG13/UART1\_CTS/TM0\_CLK

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

SYS\_NMI/SYS\_RESETOUT

3.3V

B

PD0\_SPI0D2\_EPPI1D16\_SPI0SEL3\_EI3\_EN

PD00/SPI0\_D2/PPI1\_D16/SPI0\_SEL3

PD1\_SPI0D3\_EPPI1D17\_SPI0SEL2\_EI3\_EN

PD01/SPI0\_D3/PPI1\_D17/SPI0\_SEL2

PD2\_SPI0MISO\_EI3\_EN

PD02/SPI0\_MISO

PD3\_SPI0MOSI\_EI3\_EN

PD03/SPI0\_MOSI

PD4\_SPI0CK\_EI3\_EN

PD04/SPI0\_CLK

C

C

3.3V

R231

10K

0402

R232

10K

0402

3.3V

R233

10K

0402

C96

0.01UF

0402

R234

10K

0402

C97

0.01UF

0402

R235

10K

0402

C98

0.01UF

0402

Title

Size

C

Date U36

1 OE

2

A

PI3A125

SC70\_5

U51

1 OE

2

A

PI3A125

SC70\_5

U57

1 OE

2

A

PI3A125

SC70\_5

U56

1 OE

2

A

PI3A125

SC70\_5

U58

1 OE

2

A

PI3A125

SC70\_5

C198

0.01UF

0402

4

4

4

4

4

C199

0.01UF

0402

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Expansion Interface, Page 1

A0269-2011

1/5/12

Sheet

B

B

B

B

B

Board No.

D

PD0\_SPI0D2\_EPPI1D16\_SPI0SEL3\_EI3

PD1\_SPI0D3\_EPPI1D17\_SPI0SEL2\_EI3

PD2\_SPI0MISO\_EI3

PD3\_SPI0MOSI\_EI3

PD4\_SPI0CK\_EI3

D

13

of Rev

1.0

16

1

2

3

4

1

2

3

4

3.3V

5V

A

SMC0\_ARE

PB01/SMC0\_AMS1/PPI2\_FS1

SMC0\_A2

SMC0\_D0

SMC0\_D2

SMC0\_D4

SMC0\_D6

SMC0\_D8

SMC0\_D10

SMC0\_D12

SMC0\_D15

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

PE05/PPI0\_D23/SPT1\_AFS

PE06/SPT1\_ATDV/PPI0\_FS3/LP3\_CLK

PD15/SPI1\_SEL2/PPI0\_D21/SPT1\_AD0

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PD05/SPI1\_CLK/TM0\_ACLK7

PD14/SPI1\_MISO/TM0\_ACLK6

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

R119

10K

0402

A

TWI0\_SCL

TWI0\_SDA

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PG14/UART1\_RX/SYS\_IDLE1/TM0\_ACI1

SYS\_EXTWAKE

SYS\_HWRST

SYS\_CLKOUT

P1B

21

ASYNC\_RD

22

ASYNC\_AMS1

96

ASYNC\_A0

97

ASYNC\_A2

101

ASYNC\_D0

102

ASYNC\_D2

103

ASYNC\_D4

105

ASYNC\_D6

106

ASYNC\_D8

107

ASYNC\_D10

108

ASYNC\_D12

110

ASYNC\_D15

87

SPORT2\_CLK

89

SPORT2\_FS

29

SPORT2\_TDV

88

SPORT2\_D0

32

SPORT2\_D1

35

SPORT\_INT

82

SPI1\_CLK

83

SPI1\_MISO

33

SPI1\_D2

39

SPI1\_SEL1/SPI1\_SS*

37

SPI1\_SEL\_B

56

TWI0\_A0*

79

SCL0*

80

SDA0*

43

GPIO0

44

GPIO2

45

GPIO4

47

GPIO6

48

TMR\_A

49

TMR\_C

59

UART1\_RX

65

WAKE*

60

RESET\_IN*

71

CLKOUT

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

8

RSVD3

10

RSVD5

27

RSVD7

53

RSVD9

55

RSVD11

66

RSVD13

68

RSVD15

94

RSVD17

111

RSVD19

113

RSVD21

119

RSVD23

HIROSE\_FX8-120P-SV1(91)

1B

ASYNC\_WR

ASYNC\_INT

ASYNC\_A1

ASYNC\_A3

ASYNC\_D1

ASYNC\_D3

ASYNC\_D5

ASYNC\_D7

ASYNC\_D9

ASYNC\_D11

ASYNC\_D13

ASYNC\_D14

SPORT3\_CLK

SPORT3\_FS

SPORT3\_TDV

SPORT3\_D0

SPORT3\_D1

100

99

25

24

20

19

18

16

15

14

13

12

92

90

30

91

31

SPI1\_RDY

50

84

SPI1\_MOSI

SPI1\_D3

34

SPI1\_SEL\_A

85

SPI1\_SEL\_C 38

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

UART1\_TX

SLEEP*

RESET\_OUT*

72

62

64

57

USB\_VCC

5

116

VIO

4

GND2

GND4

11

23

GND6

GND8

36

46

GND10

58

GND12

GND14

69

GND16

GND18

GND20

GND22

81

93

104

115

GND24

118

RSVD2

RSVD4

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

RSVD18

RSVD20

RSVD22

7

9

26

51

54

61

67

70

95

112

114

SMC0\_AWE

SMC0\_A1

PA00/SMC0\_A03/PPI2\_D00

SMC0\_D1

SMC0\_D3

SMC0\_D5

SMC0\_D7

SMC0\_D9

SMC0\_D11

SMC0\_D13

SMC0\_D14

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE07/SPT1\_BTDV/PPI0\_FS2/LP3\_ACK

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

PD13/SPI1\_MOSI/TM0\_ACLK5

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

PC14/SPI1\_SEL7/PPI1\_D14

TWI1\_SCL

TWI1\_SDA

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PG13/UART1\_CTS/TM0\_CLK

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

SYS\_NMI/SYS\_RESETOUT

3.3V

B

B

PF01/PWM0\_AH/PPI0\_D01/LP2\_D1

PF03/PWM0\_BH/PPI0\_D03/LP2\_D3

PF05/PWM0\_CH/PPI0\_D05/LP2\_D5

PF07/PWM0\_DH/PPI0\_D07/LP2\_D7

R214

0603

R215

0603

R216

0603

R217

0603

C195

4.7UF

0603

DNP

C196

4.7UF

0603

DNP

C

SMC0\_AMS0

PB05/SMC0\_AMS3/SMC0\_ABE1/SPT0\_ACLK

SMC0\_ARDY/SMC0\_NORWT

SMC0\_BR

PA01/SMC0\_A04/PPI2\_D01

PA03/SMC0\_A06/PPI2\_D03

PA05/SMC0\_A08/PPI2\_D05

PA07/SMC0\_A10/PPI2\_D07

PA09/SMC0\_A12/PPI2\_D09

PA10/SMC0\_A14/PPI2\_D10

PB03/SMC0\_A16/PPI2\_FS3

PA13/SMC0\_A18/PPI2\_D13

PA15/SMC0\_A20/PPI2\_D15

PB07/SMC0\_A22/PPI2\_D16/SPT0\_BFS

PB10/SMC0\_A24/SPT0\_BD1/TM0\_ACLK0

PWM0AH

PWM0BH

PWM0CH

PWM0DH

PE09/PPI0\_CLK/LP2\_CLK/PWM0\_TRIP0

PE08/PWM0\_SYNC/PPI0\_FS1/LP2\_ACK/ACM0\_T0

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PF14/ACM0\_A0/PPI0\_D14/LP3\_D6

PF12/ACM0\_A2/PPI0\_D12/LP3\_D4

PF10/ACM0\_A4/PPI0\_D10/LP3\_D2

PG05/ETH1\_TXEN/RSI0\_CMD/PWM1\_SYNC/ACM0\_T1

5V

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

0

PWM0AH

0

0

0

PWM0BH

PWM0CH

PWM0DH

C194

4.7UF

0603

DNP

C197

4.7UF

0603

DNP

C

8

10

21

22

26

29

31

33

P1C

ASYNC\_AMS0

ASYNC\_AMS3

ASYNC\_ARDY

ASYNC\_BR

ASYNC\_A4

ASYNC\_A6

ASYNC\_A8

ASYNC\_A10

35

ASYNC\_A12

38 ASYNC\_A14

41

ASYNC\_A16

43

45

95

97

101

102

103

105

106

107

108

110

47

49

51

54

57

56

73

64

66

68

72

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

61

74

77

79

82

84

87

89

91

100

112

114

ASYNC\_A18

ASYNC\_A20

ASYNC\_A22

ASYNC\_A24

ASYNC\_D16

ASYNC\_D18

ASYNC\_D20

ASYNC\_D22

ASYNC\_D24

ASYNC\_D26

ASYNC\_D28

ASYNC\_D31

PWM0\_AH

PWM0\_BH

PWM0\_CH

PWM0\_DH

PWM0\_TRIP0

PWM0\_SYNC

ACM0\_CLK

ACM0\_A0

ACM0\_A2

ACM0\_A4

ACM0\_T1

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

RSVD19

RSVD21

RSVD23

RSVD25

HIROSE\_FX8-120P-SV1(91)

1C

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

ASYNC\_A21

94

ASYNC\_A23

96

ASYNC\_A25

99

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

ACM0\_A3

65

67

ACM0\_T0

71

5

USB\_VCC

VIO

116

4

GND2

GND4

11

23

GND6

GND8

36

46

GND10

58

GND12

GND14

69

GND16

GND18

GND20

GND22

81

93

104

115

GND24

118

60

RSVD2

RSVD4

62

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

RSVD18

RSVD20

RSVD22

RSVD24

RSVD26

76

78

80

83

85

88

90

92

111

113

119

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Expansion Interface, Page 2

A0269-2011

1/5/12

Sheet

Title

Size

C

Date Board No.

D

PB04/SMC0\_AMS2/SMC0\_ABE0/SPT0\_AFS

SMC0\_AOE/SMC0\_NORDV

PB09/SMC0\_BGH/SPT0\_AD0/TM0\_ACLK2

PB12/SMC0\_BG/SPT0\_BTDV/SPT0\_AD1/TM0\_ACLK1

PA02/SMC0\_A05/PPI2\_D02

PA04/SMC0\_A07/PPI2\_D04

PA06/SMC0\_A09/PPI2\_D06

PA08/SMC0\_A11/PPI2\_D08

PB02/SMC0\_A13/PPI2\_FS2

PA11/SMC0\_A15/PPI2\_D11

PA12/SMC0\_A17/PPI2\_D12

PA14/SMC0\_A19/PPI2\_D14

PB06/SMC0\_A21/SPT0\_ATDV/TM0\_ACLK4

PB08/SMC0\_A23/PPI2\_D17/SPT0\_BCLK

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PF00/PWM0\_AL/PPI0\_D00/LP2\_D0

PF02/PWM0\_BL/PPI0\_D02/LP2\_D2

PF04/PWM0\_CL/PPI0\_D04/LP2\_D4

PF06/PWM0\_DL/PPI0\_D06/LP2\_D6

PF11/PPI0\_D11/LP3\_D3/PWM0\_TRIP1

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PF15/ACM0\_A1/PPI0\_D15/LP3\_D7

PF13/ACM0\_A3/PPI0\_D13/LP3\_D5

PE08/PWM0\_SYNC/PPI0\_FS1/LP2\_ACK/ACM0\_T0

3.3V

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

D

14

of Rev

1.0

16

1

2

3

4

1

2

3

4

5V

A

PB14/ETH0\_REFCLK/PPI1\_CLK

PD06/ETH0\_PHYINT/PPI1\_FS2/TM0\_ACI5

PC00/ETH0\_RXD0/PPI1\_D00

PC02/ETH0\_TXD0/PPI1\_D02

PC04/ETH0\_RXERR/PPI1\_D04

PC06/ETH0\_MDC/PPI1\_D06

PC08/PPI1\_D08

PC10/PPI1\_D10

PC12/SPI0\_SEL7/PPI1\_D12

PC14/SPI1\_SEL7/PPI1\_D14

PD0\_SPI0D2\_EPPI1D16\_SPI0SEL3\_EI3

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

PE05/PPI0\_D23/SPT1\_AFS

PE06/SPT1\_ATDV/PPI0\_FS3/LP3\_CLK

PD15/SPI1\_SEL2/PPI0\_D21/SPT1\_AD0

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PD05/SPI1\_CLK/TM0\_ACLK7

PD14/SPI1\_MISO/TM0\_ACLK6

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PD12/SPI1\_SEL1/PPI0\_D20/SPT1\_AD1/SPI1\_SS

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

TWI0\_SCL

TWI0\_SDA

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PG14/UART1\_RX/SYS\_IDLE1/TM0\_ACI1

SYS\_EXTWAKE

SYS\_HWRST

SYS\_CLKOUT

A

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

61

55

67

70

97

119

P2A

PPI1\_CLK

PPI1\_FS2

PPI1\_D0

PPI1\_D2

PPI1\_D4

PPI1\_D6

PPI1\_D8

PPI1\_D10

PPI1\_D12

PPI1\_D14

PPI1\_D16

PPI1\_D18

PPI1\_D20

PPI1\_D22

PPI1\_INT

SPORT2\_CLK

SPORT2\_FS

SPORT2\_TDV

SPORT2\_D0

SPORT2\_D1

SPORT\_INT

SPI2\_CLK

SPI2\_MISO

SPI2\_D2

SPI2\_SEL1/SPI2\_SS*

SPI2\_SEL\_B

SCL0*

SDA0*

GPIO0

GPIO2

GPIO4

GPIO6

TMR\_A

TMR\_C

UART2\_RX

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

RSVD19

HIROSE\_FX8-120P-SV1(91)

2A

PPI\_FS1

PPI1\_FS3

PPI1\_D1

PPI1\_D3

PPI1\_D5

PPI1\_D7

PPI1\_D9

PPI1\_D11

PPI1\_D13

PPI1\_D15

PPI1\_D17

PPI1\_D19

PPI1\_D21

PPI1\_D23

SPORT3\_CLK

SPORT3\_FS

SPORT3\_TDV

SPORT3\_D0

SPORT3\_D1

SPI2\_RDY

SPI2\_MOSI

SPI2\_D3

SPI2\_SEL\_A

SPI2\_SEL\_C

SCL1*

27

26

20

19

18

16

15

14

13

110

10

9

8

7

92

90

30

91

31

50

84

34

85

38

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

UART2\_TX

SLEEP*

RESET\_OUT*

USB\_VCC

VIO

GND2

GND4

GND6

GND8

GND10

GND12

GND14

GND16

GND18

GND20

GND22

GND24

RSVD2

RSVD4

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

RSVD18

72

62

64

57

5

116

4

11

23

36

46

58

69

81

93

104

115

118

21

24

51

56

54

66

68

96

100

B

PB13/ETH0\_TXEN/PPI1\_FS1/TM0\_ACI6

PB15/ETH0\_PTPPPS/PPI1\_FS3

PC01/ETH0\_RXD1/PPI1\_D01

PC03/ETH0\_TXD1/PPI1\_D03

PC05/ETH0\_CRS/PPI1\_D05

PC07/ETH0\_MDIO/PPI1\_D07

PC09/ETH1\_PTPPPS/PPI1\_D09

PC11/PPI1\_D11/ETH\_PTPAUXIN

PC13/SPI0\_SEL6/PPI1\_D13/ETH\_PTPCLKIN

PC15/SPI0\_SEL4/PPI1\_D15

PD1\_SPI0D3\_EPPI1D17\_SPI0SEL2\_EI3

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE07/SPT1\_BTDV/PPI0\_FS2/LP3\_ACK

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE02/SPI1\_RDY/PPI0\_D22/SPT1\_ACLK

PD13/SPI1\_MOSI/TM0\_ACLK5

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

PC14/SPI1\_SEL7/PPI1\_D14

TWI1\_SCL

TWI1\_SDA

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PG13/UART1\_CTS/TM0\_CLK

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

SYS\_NMI/SYS\_RESETOUT

3.3V

B

PB00/SMC0\_NORCLK/PPI2\_CLK

PB02/SMC0\_A13/PPI2\_FS2

PA00/SMC0\_A03/PPI2\_D00

PA02/SMC0\_A05/PPI2\_D02

PA04/SMC0\_A07/PPI2\_D04

PA06/SMC0\_A09/PPI2\_D06

PA08/SMC0\_A11/PPI2\_D08

PA10/SMC0\_A14/PPI2\_D10

PA12/SMC0\_A17/PPI2\_D12

PA14/SMC0\_A19/PPI2\_D14

PB07/SMC0\_A22/PPI2\_D16/SPT0\_BFS

PB11/SMC0\_A25/SPT0\_BD0/TM0\_ACLK3

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG09/SPT2\_AD0/TM0\_TMR4

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PD4\_SPI0CK\_EI3

PD2\_SPI0MISO\_EI3

PD0\_SPI0D2\_EPPI1D16\_SPI0SEL3\_EI3

PD11/SPI0\_SEL1/SPI0\_SS

PC12/SPI0\_SEL7/PPI1\_D12

TWI0\_SCL

TWI0\_SDA

PE00/SPI1\_D3/PPI0\_D18/SPT1\_BD1

PE03/PPI0\_D16/ACM0\_FS/SPT1\_BFS

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG03/ETH1\_TXD0/PWM1\_AH/RSI0\_D0

PE14/ETH1\_RXERR/SPT2\_ATDV/TM0\_TMR0

PG01/SPT2\_AFS/TM0\_TMR2/CAN0\_TX

PD08/UART0\_RX/TM0\_ACI0

SYS\_EXTWAKE

SYS\_HWRST

SYS\_CLKOUT

5V

P3A

94

PPI2\_CLK

95

PPI2\_FS2

101

PPI2\_D0

102

PPI2\_D2

103

PPI2\_D4

105

PPI2\_D6

106

PPI2\_D8

107

PPI2\_D10

108

PPI2\_D12

12

PPI2\_D14

111

PPI2\_D16

112

PPI2\_D18

113

PPI2\_D20

114

PPI2\_D22

99

PPI2\_INT

87

SPORT4\_CLK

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

SPORT4\_FS

SPORT4\_TDV

SPORT4\_D0

SPORT4\_D1

SPORT\_INT

SPI3\_CLK

SPI3\_MISO

SPI3\_D2

SPI3\_SEL1/SPI3\_SS*

SPI3\_SEL\_B

SCL0*

SDA0*

GPIO0

GPIO2

GPIO4

GPIO6

TMR\_A

TMR\_C

UART3\_RX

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

98

GND19

109

GND21

117

GND23

2

22

25

53

RSVD1

RSVD3

RSVD5

RSVD7

61

RSVD9

55

RSVD11

67

RSVD13

70

RSVD15

97

RSVD17

119

RSVD19

HIROSE\_FX8-120P-SV1(91)

3A

C

C

27

PPI\_FS1

26

PPI2\_FS3

20

PPI2\_D1

19

PPI2\_D3

18

PPI2\_D5

16

PPI2\_D7

15

PPI2\_D9

14

PPI2\_D11

13

PPI2\_D13

110

PPI2\_D15

10

PPI2\_D17

9

PPI2\_D19

8

PPI2\_D21

7

PPI2\_D23

92

SPORT5\_CLK

90

SPORT5\_FS

30

SPORT5\_TDV

SPORT5\_D0

91

31

SPORT5\_D1

50

SPI3\_RDY

84

SPI3\_MOSI

34

SPI3\_D3

85

SPI3\_SEL\_A

SPI3\_SEL\_C 38

42

SCL1*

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

72

TMR\_D*

62

UART3\_TX

SLEEP*

64

57

RESET\_OUT*

USB\_VCC

5

116

VIO

4

GND2

11

GND4

23

GND6

36

GND8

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

21

RSVD4

RSVD6

24

51

RSVD8

56

54

RSVD10

66

RSVD12

68

RSVD14

96

RSVD16

100

RSVD18

PB01/SMC0\_AMS1/PPI2\_FS1

PB03/SMC0\_A16/PPI2\_FS3

PA01/SMC0\_A04/PPI2\_D01

PA03/SMC0\_A06/PPI2\_D03

PA05/SMC0\_A08/PPI2\_D05

PA07/SMC0\_A10/PPI2\_D07

PA09/SMC0\_A12/PPI2\_D09

PA11/SMC0\_A15/PPI2\_D11

PA13/SMC0\_A18/PPI2\_D13

PA15/SMC0\_A20/PPI2\_D15

PB08/SMC0\_A23/PPI2\_D17/SPT0\_BCLK

PG10/UART1\_RTS/SPT2\_BCLK

PG07/SPT2\_BFS/TM0\_TMR5/CNT0\_ZM

PG06/ETH1\_REFCLK/RSI0\_CLK/SPT2\_BTDV/PWM1\_TRIP0

PG12/SPT2\_BD0/TM0\_TMR7/CNT0\_DG

PG11/SPT2\_BD1/TM0\_TMR6/CNT0\_UD

PD10/SPI0\_RDY/UART0\_CTS/SPI1\_SEL3

PD3\_SPI0MOSI\_EI3

PD1\_SPI0D3\_EPPI1D17\_SPI0SEL2\_EI3

PC15/SPI0\_SEL4/PPI1\_D15

PD09/SPI0\_SEL5/UART0\_RTS/SPI1\_SEL4

TWI1\_SCL

TWI1\_SDA

PE01/SPI1\_D2/PPI0\_D19/SPT1\_BD0

PE04/PPI0\_D17/ACM0\_CLK/SPT1\_BCLK

PG02/ETH1\_TXD1/PWM1\_AL/RSI0\_D1

PG13/UART1\_CTS/TM0\_CLK

PG04/SPT2\_ACLK/TM0\_TMR1/CAN0\_RX/TM0\_ACI2

PG08/SPT2\_AD1/TM0\_TMR3/PWM1\_TRIP1

PD07/UART0\_TX/TM0\_ACI3

PG15/UART1\_TX/SYS\_IDLE0/SYS\_SLEEP/TM0\_ACI4

SYS\_NMI/SYS\_RESETOUT

3.3V

Title

Size

C

Date ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Expansion Interface, Page 3

A0269-2011

1/5/12

Sheet

Board No.

D

15

of Rev

1.0

16

1

2

3

4

1

2

3

4

5V

P18

1

POWER

CON045

PWR

"5V"

5V

C202

22UF

1210

SYS\_EXTWAKE

2

3

C89

1000PF

1206

SHGND

MH1

MH2

0.144

MH4

0.144

MH7

0.144

C95

0.1UF

0402

0.144

MH5

0.144

MH8

0.144

MH3

0.144

MH6

0.144

MH9

0.144

R237

10

0603

R238

0

0402

F1

3A

FUS004

C85

1000PF

1206

A

A

SHGND

R236

0

0402

DNP

D5

MBRS540T3G

SMC

FER2

600

1206

FER3

600

1206

C200

0.1UF

0402

FER4

190

FER002

4

1

PGND

VR2

1 VIN

2

PVIN

7

10

TRK

EN

3

2

R132

24.9K

0603

C92

470PF

0603

GND

ADP2119ACPZ-R7

5

DFN50P300X300-11N

PGND

4

5V

C86

10UF

1210

C91

68PF

0603

R131

80.6K

0603

1.25V @ 1.5A

3

SW

9

SYNC/MODE

8

PGOOD

6

FB

EPAD

11

D2

GSOT05

SOT23-3

C103

10UF

1210

VR1

1

COMP

3

FB

R130

255.0K

0603

R241

0

0402

DNP

5V

PGND

R240

0

0402

R239

10K

0402

R242

30K

0402

C102

10UF

0805

DNP

GND

2

PGND

B

IN 5

CS

4

PGATE

6

ADP1864AUJZ

SOT23-6

L2

1.5UH

IND003

R243

32.4K

0402

B

5V

USB0\_VBC

R120

0

0402

CT1

150UF

D

R128

0.036

1206

R129

0

0603

TP8

USB\_VBUS\_EN

U50

7

1

IN1

EN

R127

0.036

1206

C87

1UF

0805

U6

SI7403BDN

ICS010

D7

MBRS540T3G

SMC

C203

22UF

1210

C201

22UF

1210

6

OUT1

8

OUT2

GND

FLG 2

3

MIC2025-1

SOIC8

TP26

TP5

C88

1UF

0805

3.3V @ 2A

L1

2.5UH

IND013

D6

MBRS540T3G

SMC

"VDD\_USB"

"VDD\_EXT"

"3.3V"

CT2

2.2UF

B

DNP

PGND

Remove P17 when measuring VDD\_INT

"VDD\_INT"

P14

1

2

C90

4.7UF

0805

IDC2X1

R144

0.05

1206

D4

GSOT03

SOT23-3

1

IDC2X1

R121

0.05

1206

"USB\_VBUS"

P10

CT3

220UF

D2E

TP6

VDD\_INT

SJ1

SHORTING

JUMPER

DEFAULT=INSTALLLED

C

C

Remove P10 when measuring USB\_VBUS

SJ6

SHORTING

JUMPER

DEFAULT=INSTALLED

2

USB\_VBUS

USB\_VBUS\_EN

TP27

3.3V

3.3V

R122

10K

0402

DNP

R123

10K

0402

DNP

P11

IDC2X1

R124

0.05

1206

P12

IDC2X1

R125

0.05

1206

P13

IDC2X1

R126

0.05

1206

D3

GSOT03

SOT23-3

PGND

C99

2.2UF

0805

1

1

1

2

2

2

C100

0.1UF

0402

VDD\_USB

VDD\_EXT

3.3V

W2

COPPER

4A

1.8V @ 500mA

VR3

1

EN

2

4

IN

SS

ADP1715

MSOP8

Title

Size

C

Date

3

OUT

GND3

GND2

GND1

5

6

7

C101

2.2UF

0805

8 GND4

ANALOG

D8

SK12

DO-214AA

IDC2X1

R145

0.05

1206

D1

ESD5Z2.5T1

SOD-523

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF609 EZ-Board

Power

A0269-2011

D

TP22

TP23

TP24

Board No.

TP7

1/5/12

D

GND Test Points are scattered on PCB for Test Measurement Purposes.

LABEL "GND" ON ALL TPs

TP12

TP13

TP14

TP15

TP16

TP17

TP18

TP19

TP20

TP21

Remove P11 when measuring VDD\_USB

SJ5

SHORTING

JUMPER

DEFAULT=INSTALLED

Remove P12 when measuring VDD\_EXT

SJ4

SHORTING

JUMPER

DEFAULT=INSTALLED

Remove P13 when measuring 3.3V

SJ3

SHORTING

JUMPER

DEFAULT=INSTALLED

SJ2

GP1

LOOP\_2838

SHORTING

JUMPER

DEFAULT=INSTALLED

Remove P15 when measuring VDD\_DMC

"VDD\_DMC"

P15

1

2

Sheet

16

VDD\_DMC

TP25

of Rev

1.0

16

1

2

3

4

I

## A

```
ADSP-BF609 Blackfin processor, x ADSP-BF609 processor memory map, 1-11 architecture, of this EZ-KIT Lite, 2-2 B configuration, of this EZ-KIT Lite, 1-3
```

```
bill of materials, A-1 board schematic (ADSP-BF609), B-1 boot modes, 2-20 mode select switch (SW2), 2-20 bus switch, 2-5 example, 2-6 C CAN connector (J4), 2-28 CAN interface, 1-15 connectors, 2-25 diagram of locations, 2-25 J1 (ethernet), 2-28 J2 (DCE UART), 2-26 J3 and P8 (Link Port / JTAG), 2-26 J4 (CAN), 2-28 J5 (SD), 2-28 P16-17 (ethernet), 2-28 P18 (power), 2-27 P1A-C (expansion), 2-27
```

## INDEX

```
connectors (continued) P1 (JTAG), 2-26 P2A (expansion), 2-27 P3A (expansion), 2-27 P7 (USB), 2-27 ZP1 (JTAG), 2-27 contents, of this EZ-KIT Lite package, 1-2 D DCE UART connector (J2), 2-26 DDR2 SDRAM controller, 1-12 default configuration, of this EZ-KIT Lite, 1-3 default jumper and switch settings, 1-4 default processor interface availability, 2-7 design reference info, 1-22 E EngineerZone, xvii ethernet connector (J1), 2-28 connectors (P16-17), 2-28 ethernet interface, 1-13 example programs, 1-22 expansion interface, 1-20, 2-27 F FET switches, 2-4 example, 2-4
```

## Index

| G | O |
| - | - |
| general-purpose I/O (GPIO), 1-18 general-purpose I/O pins (GPIO), 2-24 | operating systems, supported, 1-5 |
| I installation, of this EZ-KIT Lite, 1-4, 1-6 IRQ / Flag enable switches (SW6-7), 2-21 J JTAG connector (P1), 2-26 | P package contents, 1-2 power architecture, 1-21 LED (LED6), 2-24 measurements, 1-21 power connector (P18), |
| license restrictions, x, 1-10 Link Port / JTAG connectors (J3 and P8), | rotary encoder switch (SW9), 2-21 S schematic, of ADSP-BF609 EZ-KIT Lite, B-1 |
| 2-26 link ports interface, 1-18 | SD connector (J5), 2-28 |
| M | SD interface, 1-16 SMC interface, 1-13 |
| L LEDs, 2-23 diagram of locations, 2-23 LED1-4 (GPIO), 2-24 mechanical switch, 2-5, 2-7 | 2-27 jumpers, 2-22 R Reduced Instruction Set Computing (RISC), ix related documents, xviii reset |
| memory map, of this EZ-KIT Lite, 1-10 | power |
| JTAG connector (ZP1), 2-27 JTAG interface, 1-19 | power-on-self test (POST), 1-20 product overview, x |
|  | buttons and switches, |
| JTAG interface switches (SW1, SW3-5), 2-18 jumpers | programming SoftConfig |
|  | switches, 2-8 |
| diagram of locations, 2-22 | push 2-18 |
| LED7 (reset), 2-25 | reset switch (SW8), 2-21 rotary encoder interface, 1-16 |
|  | LEDs (LED7), 2-25 |
| LED5 (thermal limit), 2-24 LED6 (power), 2-24 |  |
| LED6 (SPD), 2-25 |  |
|  | SoftConfig on the EZ-KIT Lite, |
| Micro Signal Architecture (MSA), ix | 2-7, 2-11 overview, 2-3 |
|  | programming switches, 2-8 |
| N | SPD LEDs (LED6), |
| notation conventions, xviii |  |
|  | 2-25 |

```
SRAM memory, 1-12 See also memory map startup, of this EZ-KIT Lite, 1-7 supported operating systems, 1-5 SW1, SW3-5 (JTAG) interface switches, 2-18 SW10 (wake push) switch, 2-22 SW2 (boot mode select) switch, 2-20 SW6-7 (IRQ / Flag enable) switches, 2-21 SW8 (reset) switch, 2-21 SW9 (rotary encoder) switch, 2-21 switches programming SoftConfig, 2-8 SW1, SW3-5 (JTAG interface), 2-18 SW10 (wake push), 2-22 SW2 (boot mode select), 2-20 SW6-7 (IRQ / Flag enable), 2-21 SW8 (reset), 2-21 SW (rotary encoder), 2-21 switches, diagram of locations, 2-18 system architecture, of this EZ-KIT Lite, 2-2 system requirements, 1-5 T technical support, xv temperature sensor interface, 1-17 thermal limit LED (LED5), 2-24 U UART interface, 1-15 USB connector (P7), 2-27 USB OTG HS interface, 1-14 W wake push switch (SW10), 2-22
```

## Index