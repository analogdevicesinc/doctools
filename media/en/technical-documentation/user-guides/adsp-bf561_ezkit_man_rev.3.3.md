<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-BF561 EZ-KIT Lite ® Evaluation System Manual

Revision 3.3, July 2012 Part Number

82-000811-01

<!-- image -->

## Copyright Information

© 2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EngineerZone, EZ-Extender, EZ-KIT Lite, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-BF561 EZ-KIT Lite is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADSP-BF561 EZ-KIT Lite has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC amended by 93/68/EEC and therefore carries the 'CE' mark.

The ADSP-BF561 EZ-KIT Lite has been appended to Analog Devices, Inc. Technical File (TCF) referenced 'DSPTOOLS1' dated December 21, 1997 and was awarded CE Certification by an appointed European Competent Body as listed below.

Technical Certificate No: Z600ANA1.016

<!-- image -->

Issued by: Technology International (Europe) Limited 60 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview | ........................................................................... xi |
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
| USING THE ADSP-BF561 EZ-KIT LITE |  |
| Package Contents | .......................................................................... 1-2 |
| Default Configuration | ................................................................... 1-3 |
| CCES Install and Session Startup | .................................................. 1-4 |
| Session Startup | ........................................................................ 1-6 |

## Contents

| VisualDSP++ Install and Session Startup | ....................................... 1-8 |
| - | - |
| CCES Evaluation License ........................................................... | 1-10 |
| VisualDSP++ Evaluation License ................................................. | 1-11 |
| Memory Map ............................................................................. | 1-11 |
| LEDs and Push Buttons .............................................................. | 1-14 |
| Audio Interface ........................................................................... | 1-15 |
| Video Interface ........................................................................... | 1-16 |
| Board Design Database ............................................................... | 1-17 |
| Example Programs ...................................................................... | 1-18 |
| Flash Programming Utility .......................................................... | 1-18 |
| ADSP-BF561 EZ-KIT LITE HARDWARE REFERENCE | ADSP-BF561 EZ-KIT LITE HARDWARE REFERENCE |
| System Architecture ...................................................................... | 2-2 |
| External Bus Interface Unit ..................................................... | 2-3 |
| SPORT Audio Interface .......................................................... | 2-3 |
| SPI Interface ........................................................................... | 2-3 |
| Programmable Flags ................................................................ | 2-4 |
| PPI Interfaces ......................................................................... | 2-5 |
| Video Output (PPI1) .......................................................... | 2-7 |
| Video Input (PPI0) ............................................................. | 2-7 |
| UART Port ............................................................................. | 2-8 |
| Expansion Interface ................................................................. | 2-8 |
| JTAG Emulation Port ............................................................. | 2-9 |

## Contents

| Jumper and DIP Switch Settings .................................................. | 2-10 |
| - | - |
| Video Configuration Switch (SW2) ....................................... | 2-10 |
| Boot Mode Switch (SW3) ...................................................... | 2-11 |
| Push Button Enable Switch (SW4) ......................................... | 2-12 |
| PPI Clock Select Switch (SW5) .............................................. | 2-13 |
| Test DIP Switches (SW10 and SW11) .................................... | 2-13 |
| Audio Enable Switch (SW12) ................................................ | 2-13 |
| SPIS1/SPISS Select (SW13) ................................................... | 2-14 |
| Video Encoder Clock Select Jumper (JP1) .............................. | 2-14 |
| VDDINT Select Jumpers (JP2 and JP3) ................................. | 2-14 |
| UART Loop Jumper (P1) ....................................................... | 2-15 |
| LEDs and Push Buttons .............................................................. | 2-15 |
| Reset Push Button (SW1) ...................................................... | 2-16 |
| Programmable Flag Push Buttons (SW6-9) ............................ | 2-16 |
| Power LED (LED1) ............................................................... | 2-16 |
| Reset LED (LED2) ................................................................ | 2-17 |
| USB Monitor LED (ZLED3) ................................................. | 2-17 |
| User LEDs (LED5-12, LED13-20) ....................................... | 2-17 |
| Connectors ................................................................................. | 2-18 |
| Expansion Interface (J1-3) .................................................... | 2-19 |
| Audio (J4 and J5) .................................................................. | 2-19 |
| Video (J6) ............................................................................. | 2-20 |
| Power (J7) ............................................................................. | 2-20 |
| RS-232 (P2) .......................................................................... | 2-20 |

## Contents

| SPORT1 (P3) ....................................................................... | 2-21 |
| - | - |
| SPI (P5) ................................................................................ | 2-21 |
| USB Debug Agent Connector (ZJ1) ...................................... | 2-21 |
| JTAG (ZP4) .......................................................................... | 2-22 |
| ADSP-BF561 EZ-KIT LITE BILL OF MATERIALS |  |
| ADSP-BF561 EZ-KIT LITE SCHEMATIC |  |

INDEX

## PREFACE

Thank you for purchasing the ADSP-BF561 EZ-KIT Lite ® , Analog Devices, Inc. evaluation system for Blackfin ®  processors.

Blackfin processors embody a type of embedded processor designed specifically to meet the computational demands and power constraints of today's embedded audio, video, and communications applications. They deliver breakthrough signal-processing performance and power efficiency within a reduced instruction set computing (RISC) programming model.

Blackfin processors support a media instruction set computing (MISC) architecture. This architecture is the natural merging of RISC, media functions, and digital signal processing (DSP) characteristics. Blackfin processors deliver signal-processing performance in a microprocessor-like environment.

Based on the Micro Signal Architecture (MSA), Blackfin processors combine a 32-bit RISC instruction set, dual 16-bit multiply accumulate (MAC) DSP functionality, and eight-bit video processing performance that had previously been the exclusive domain of very-long instruction word (VLIW) media processors.

The evaluation board is designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) and VisualDSP++ ®  development environments to test the capabilities of the ADSP-BF561 Blackfin processors. The VisualDSP++ development environment gives you the ability to perform advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and ADSP-BF561 assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

Access to the ADSP-BF561 processor from a personal computer (PC) is achieved through a USB port or an optional JTAG emulator. The USB interface gives unrestricted access to the ADSP-BF561 processor and the evaluation board peripherals. Analog Devices JTAG emulators offer faster communication between the host PC and target hardware. Analog Devices carries a wide range of in-circuit emulation products. To learn more about Analog Devices emulators and processor development tools, go to http://www.analog.com/dsp/tools .

The ADSP-BF561 EZ-KIT Lite provides example programs to demonstrate the capabilities of the evaluation board.

## Product Overview

## The board features:

- Analog Devices ADSP-BF561 Blackfin processor
- 256-pin mini-BGA package
- 30 MHz CLKIN oscillator
- Synchronous dynamic random access memory (SDRAM)
- 64  MB (16M x 16 bits x 2 chips)
- Flash memory
- 8 MB (4M x 16 bits)
- Analog audio interface
- AD1836 A - Analog Devices 96 kHz audio codec
- 4 input RCA phono jacks (2 stereo channels)
- 6 output RCA phono jacks (3 stereo channels)
- Analog video interface
- ADV7183A video decoder w/ 3 input RCA phono jacks
- ADV7179 video encoder w/ 3 output RCA phono jacks
- Universal asynchronous receiver/transmitter (UART)
- ADM3202 RS-232 line driver/receiver
- DB9 male connector

- LEDs
- 20 LEDs: 1 power (green), 1 board reset (red), 1 USB (red), 16 general-purpose (amber), and 1 USB monitor (amber)
- Push buttons
- 5 push buttons with debounce logic: 1 reset, 4 programmable flags
- Expansion interface
- PPI0 , PPI1 , SPI, EBIU, Timers11-0 , UART, programmable flags, SPORT0 , SPORT1
- Other features
- JTAG ICE 14-pin header

The EZ-KIT Lite board holds 8 MB of flash memory, which can be used to store user-specific boot code, allowing the board to run as a stand-alone unit. The board also holds 512-Mb SDRAM, which can be used at runtime. For more information see 'Memory Map' on page 1-11.

SPORT0 interfaces with the AD1836A audio codec, facilitating creation of audio signal processing applications. SPORT0 also attaches to an off-board connector to allow communication with other serial devices. For information about SPORT0 , see 'SPORT Audio Interface' on page 2-3.

The parallel peripheral interfaces (PPIs) of the processor connect to both a video encoder and video decoder, facilitating creation of video signal processing applications. For information on how the board utilizes the processor's PPIs, see 'PPI Interfaces' on page 2-5.

The UART of the processor connects to an RS-232 line driver and a DB9 male connector, allowing you to interface with a PC or other serial device. For information about the UART, see 'UART Port' on page 2-8.

Additionally, the EZ-KIT Lite board provides access to most of the processor's peripheral ports. Access is provided in the form of a three-connector expansion interface. For information about the expansion interface, see 'Expansion Interface' on page 2-8.

## Purpose of This Manual

The ADSP-BF561 EZ-KIT Lite Evaluation System Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the ADSP-BF561 EZ-KIT Lite. Finally, a schematic and a bill of materials are provided as a reference for future designs.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture and instruction set.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'Using the ADSP-BF561 EZ-KIT Lite' on page 1-1 Describes the EZ-KIT Lite functionality from a programmer's perspective and provides an easy-to-access memory map
- Chapter 2, 'ADSP-BF561 EZ-KIT Lite Hardware Reference' on page 2-1 Provides information on the EZ-KIT Lite hardware components.
- Appendix A, 'ADSP-BF561 EZ-KIT Lite Bill Of Materials' on page A-1 Provides a list of components used to manufacture the EZ-KIT Lite board.
- Appendix B, 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1 Provides the resources to allow EZ-KIT Lite board-level debugging or to use as a reference design. Appendix B is part of the online help.

## What's New in This Manual

This is revision 3.3 of the ADSP-BF561 EZ-KIT Lite Evaluation System Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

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

This evaluation system supports Analog Devices ADSP-BF561 Blackfin embedded processors.

## Product Information

Product information can be obtained from the Analog Devices Web site and the online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| ADSP-BF561 Blackfin Embedded Symmetric Multiprocessor Data Sheet | General functional description, pinout, and timing of the processor |
| ADSP-BF561 Blackfin Processor Hardware Reference | Description of the internal processor archi- tecture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |

## Notation Conventions

Text conventions used in this manual are identified and described as follows.

| Example | Description |
| - | - |
| Close command ( File menu) | Titles in reference sections indicate the location of an item within the development environment's menu system (for example, the Close com- mand appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delim- ited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |
| . SECTION | Commands, directives, keywords, and feature names are in text with letter gothic font. |

<!-- image -->

<!-- image -->

<!-- image -->

| Example | Description |
| - | - |
| filename | Non-keyword placeholders appear in text with italic style format. |
|  | Note: For correct operation, ... A Note provides supplementary information on a related topic. In the online version of this book, the word Note appears instead of this symbol. |
|  | Caution: Incorrect device operation may result if ... Caution: Device damage may result if ... A Caution identifies conditions or inappropriate usage of the product that could lead to undesirable results or product damage. In the online version of this book, the word Caution appears instead of this symbol.  |
|  | Warning: Injury to device users may result if ... A Warning identifies conditions or inappropriate usage of the product that could lead to conditions that are potentially hazardous for the devices users. In the online version of this book, the word Warning appears instead of this symbol. |

## 1 USING THE ADSP-BF561 EZ-KIT LITE

This chapter provides specific information to assist you with development of programs for the ADSP-BF561 EZ-KIT Lite evaluation system.

The information appears in the following sections.

- 'Package Contents' on page 1-2 Lists the items contained in your ADSP-BF561 EZ-KIT Lite package.
- 'Default Configuration' on page 1-3 Shows the default configuration of the ADSP-BF561 EZ-KIT Lite.
- 'CCES Install and Session Startup' on page 1-4 Instructs how to start a new or open an existing ADSP-BF561EZ-KIT Lite session using CCES.
- 'VisualDSP++ Install and Session Startup' on page 1-8 Instructs how to start a new or open an existing ADSP-BF561EZ-KIT Lite session using VisualDSP++.
- 'CCES Evaluation License' on page 1-10 Describes the CCES demo license shipped with the EZ-KIT Lite.
- 'VisualDSP++ Evaluation License' on page 1-11 Describes the VisualDSP++ demo license shipped with the EZ-KIT Lite.
- 'Memory Map' on page 1-11 Defines the ADSP-BF561 EZ-KIT Lite's external memory map.

- 'LEDs and Push Buttons' on page 1-14· Describes the board's LEDs and push buttons.
- 'Audio Interface' on page 1-15 Describes the board's audio interface.
- 'Video Interface' on page 1-16 Describes the board's video interface.
- 'Board Design Database' on page 1-17 Describes the board design.
- 'Example Programs' on page 1-18 Provides information about the example programs included in the ADSP-BF561 EZ-KIT Lite evaluation system.
- 'Flash Programming Utility' on page 1-18 Highlights the advantages of the Flash Programmer utility.

For information on the graphical user interface, including the boot loading, target options, and other facilities of the EZ-KIT Lite system, refer to the online help.

For more detailed information about the ADSP-BF561 Blackfin processor, see the documents referred to at 'Related Documents'.

## Package Contents

Your ADSP-BF561 EZ-KIT Lite evaluation system package contains the following items.

- ADSP-BF561 EZ-KIT Lite board
- Universal 7V DC power supply
- USB 2.0 cable

If any item is missing, contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc.

## Default Configuration

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

The ADSP-BF561 EZ-KIT Lite board is designed to run outside your personal computer as a standalone unit. You do not have to open your computer case.

When removing the EZ-KIT Lite board from the package, handle the board carefully to avoid the discharge of static electricity, which may damage some components. Figure 1-1 shows the default jumper settings, DIP switch, connector locations, and LEDs used in installation. Confirm that your board is set up in the default configuration before using the board.

Figure 1-1. EZ-KIT Lite Hardware Setup

<!-- image -->

## CCES Install and Session Startup

For information about CCES and to download the software, go to www.analog.com/CCES . A link for the ADSP-BF561 EZ-KIT Lite Board Support Package (BSP) for CCES can be found at http://www.analog.com/Blackfin/EZKits .

Follow these instructions to ensure correct operation of the product software and hardware.

Step 1: Connect the EZ-KIT Lite board to a personal computer (PC) running CCES using one of two options: an Analog Devices emulator or via the debug agent.

## Using an Emulator:

1. Plug one side of the USB cable into the USB connector of the emulator. Plug the other side into a USB port of the PC running CCES.
2. Attach the emulator to the header connector ZP4 (labeled JTAG ) on the EZ-KIT Lite board.

## Using the on-board Debug Agent:

1. Plug one side of the USB cable into the USB connector of the debug agent ZJ1 (labeled USB ).
2. Plug the other side of the cable into a USB port of the PC running CCES.

## Step 2: Attach the provided cord and appropriate plug to the power adaptor.

1. Plug the jack-end of the power adaptor into the power connector J7 (labeled Power ) on the EZ-KIT Lite board.
2. Plug the other side of the power adaptor into a power outlet. The power LED (labeled LED1 ) is lit green when power is applied to the board.
3. Power the emulator (if used). Plug the jack-end of the assembled power adaptor into the emulator and plug the other side of the power adaptor into a power outlet. The enable/power is lit green when power is applied.

Step 3 (if connected through the debug agent): Verify that the yellow USB monitor LED (labeled ZLED3 ) on the debug agent is on. This signifies that the board is communicating properly with the host PC and ready to run CCES.

## Session Startup

It is assumed that the CrossCore Embedded Studio software is installed and running on your PC.

<!-- image -->



Note: If you connect the board or emulator first (before installing CCES) to the PC, the Windows driver wizard may not find the board drivers.

1. Navigate to the CCES environment via the Start menu.

Note that CCES is not connected to the target board.

2. Use the system configuration utility to connect to the EZ-KIT Lite board.

If a debug configuration exists already, select the appropriate configuration and click Apply and Debug or Debug . Go to step 8.

To create a debug configuration, do one of the following:

- Click the down arrow next to the little bug icon, select Debug Configurations
- Choose Run &gt; Debug Configurations .

The Debug Configuration dialog box appears.

<!-- image -->

3. Select CrossCore Embedded Studio Application and click (New launch configuration) .

The Select Processor page of the Session Wizard appears.

4. Ensure Blackfin is selected in Processor family . In Processor type , select ADSP-BF561 . Click Next .

The Select Connection Type page of the Session Wizard appears.

5. Select one of the following:
- For standalone debug agent connections, EZ-KIT Lite and click Next .
- For emulator connections, Emulator and click Next .

The Select Platform page of the Session Wizard appears.

6. Do one of the following:
- For standalone debug agent connections, ensure that the selected platform is ADSP-BF561 EZ-KIT Lite via Debug Agent.
- For emulator connections, choose the type of emulator that is connected to the board.
7. Click Finish to close the wizard.

The new debug configuration is created and added to the program(s) to load list.

8. In the Program(s) to load section, choose the program to load when connecting to the board. If not loading any program upon connection to the target, do not make any changes.

Note that while connected to the target, there is no way to choose a program to download. To load a program once connected, terminate the session.

<!-- image -->

-  To delete a configuration, go to the Debug Configurations dialog box and select the configuration to delete. Click and choose Yes when asked if you wish to delete the selected launch configuration. Then Close the dialog box.
-  (red box) or choose Run &gt; Terminate .

<!-- image -->

To disconnect from the target board, click the terminate button

To delete a session, choose Target &gt; Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

## VisualDSP++ Install and Session Startup

For information about VisualDSP++ and to download the software, go to www.analog.com/VisualDSP .

1. Verify that the yellow USB monitor LED ( ZLED3 , located near the USB connector) is lit. This signifies that the board is communicating properly with the host PC and is ready to run VisualDSP++.
2. If you are running VisualDSP++ for the first time, navigate to the VisualDSP++ environment via the Start &gt; Programs menu. The main window appears. Note that VisualDSP++ does not connect to any session. Skip the rest of this step to step 3.

If you have run VisualDSP++ previously, the last opened session appears on the screen. You can override the default behavior and force VisualDSP++ to start a new session by pressing and holding down the Ctrl key while starting VisualDSP++. Do not release the Ctrl key until the Session Wizard appears on the screen. Go to step 4.

3. To connect to a new EZ-KIT Lite session, start Session Wizard by selecting one of the following.
- From the Session menu, New Session .
- From the Session menu, Session List . Then click New Session from the Session List dialog box.
- From the Session menu, Connect to Target .
4. The Select Processor page of the wizard appears on the screen. Ensure Blackfin is selected in Processor family . In Choose a target processor , select ADSP-BF561 . Click Next .
5. The Select Connection Type page of the wizard appears on the screen. Select EZ-KIT Lite and click Next .
6. The Select Platform page of the wizard appears on the screen. In the Select your platform list, select ADSP-BF561 EZ-KIT Lite via Debug Agent . In Session name , highlight or specify the session name.

The session name can be a string of any length; although, the box displays approximately 32 characters. The session name can include space characters. If you do not specify a session name, VisualDSP++ creates a session name by combining the name of the selected platform with the selected processor. The only way to change a session name later is to delete the session and to open a new session.

Click Next .

7. The Finish page of the wizard appears on the screen. The page displays your selections. If you are satisfied, click Finish . If not, click Back to make changes.

<!-- image -->

To disconnect from a session, click the disconnect button or select Session &gt; Disconnect from Target .

<!-- image -->

To delete a session, select Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

## CCES Evaluation License

The ADSP-BF561 EZ-KIT Lite software is part of the Board Support Package (BSP) for the Blackfin ADSP-BF56x family. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for 90 days after activation. Once the evaluation period ends, the evaluation license becomes permanently disabled. If the evaluation license is installed but not activated, it allows 10 days of unrestricted use and then becomes disabled. The license can be re-enabled by activation.

An evaluation license can be upgraded to a full license. Licenses can be purchased from:

- Analog Devices directly. Call (800) 262-5645 or 781-937-2384 or go to: http://www.analog.com/buyonline .
- Analog Devices, Inc. local sales office or authorized distributor. To
- locate one, go to: http://www.analog.com/salesdir/continent.asp .

<!-- image -->

The EZ-KIT Lite hardware must be connected and powered up to

-  use CCES with a valid evaluation or full license.

## VisualDSP++ Evaluation License

The ADSP-BF561 EZ-KIT Lite installation is part of the VisualDSP++ installation. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for the first 90 days. Once the initial unrestricted 90-day evaluation license expires:

- VisualDSP++ allows a connection to the ADSP-BF561 EZ-KIT Lite via the USB Debug Agent interface only. Connections to simulators and emulation products are no longer allowed.
- The linker restricts a user's program to 41 KB of memory for code space with no restrictions for data space.

<!-- image -->



To avoid errors when opening VisualDSP++, the EZ-KIT Lite hardware must be connected and powered up. This is true for using VisualDSP++ with a valid evaluation or full license.

## Memory Map

The EZ-KIT Lite board includes two types of external memory, 64-MB SDRAM and 8-MB flash. See the external memory map in Table 1-1. The complete configuration of the ADSP-BF561 processor internal SRAM is detailed in Figure 1-2.

Table 1-1. EZ-KIT Lite External Memory Map

| Start Address | End Address | Description |
| - | - | - |
| 0x00000000 | 0x3FFFFFF | SDRAM bank 0; see 'Memory Map' on page 1-11 |
| 0x20000000 | 0x207FFFFF | ASYNC memory bank 0; see 'Memory Map' on page 1-11. |
| All other locations | All other locations | Not used |

Figure 1-2. ADSP-BF561 Processor Internal Memory Map

<!-- image -->

The 8 MB of flash memory is organized as 4M x 16 bit and mapped into a ADSP-BF561 processor's ASYNC memory bank 0. The AMS0 memory select signal connects to the output enable pin of flash memory.

The 64 MB of SDRAM is organized as 16M x 32 bits wide. The processor's memory select pin SMS0 is configured for SDRAM. Three SDRAM control registers must be initialized in order to access the SDRAM memory.

When in a CCES or VisualDSP++ session, you can configure the SDRAM registers automatically:

- CCES users, choose Target &gt; Settings &gt; Target Options &gt; Use XML reset values
- VisualDSP++ users, choose Settings &gt; Target Options &gt; Use XML reset values

The EBIU\_SDGCTL , EBIU\_SDBCTL , and EBIU\_SDRRC register values have been set in the ADSP-BF561-proc.xml file found in your System\ArchDef folder. These values can be changed to be more optimal depending on the SCLK frequency.

The values in Table 1-2 are set by default whenever bank 0 is accessed through the debugger (for example, when viewing memory windows or loading a program). The numbers are derived for maximum flexibility and work for a system clock frequency between 60 MHz and 133 MHz.

Table 1-2. EZ-KIT Lite Session SDRAM Default Settings

| Register | Value | Function |
| - | - | - |
| EBIU_SDGCTL | 0x0091998D | Calculated with SCLK = 133 MHz |
| EBIU_SDBCTL | 0x00000013 |  |
| EBIU_SDRRC | 0x000001CF | Calculated with SCLK = 120 MHz |

The EBIU\_SDGCTL register can be written once after the processor comes out of reset. Therefore, the user code should not re-initialize the register. Clearing the Use XML reset values check box allows manual configuration of the EBIU registers. For more information, see online help.

Automatic configuration of SDRAM is not optimized for a specific SCLK frequency. Table 1-3 shows the optimized configuration of the SDRAM registers using a 120 MHz SCLK . The frequency of 120 MHz is the maximum SCLK frequency when using a 600 MHz core frequency, the maximum frequency for the EZ-KIT Lite. Only the EBIU\_SDRRC register needs to be modified in the user code to achieve maximum performance.

Table 1-3. SDRAM Optimum Settings 1

| Register | Value |
| - | - |
| EBIU_SDGCTL | 0x0091998D |
| EBIU_SDBCTL | 0x00000013 |
| EBIU_SDRRC | 0x000003A0 |

1 Calculated with SCLK = 120 MHz

For more information, see 'External Bus Interface Unit' on page 2-3.

<!-- image -->



An example program is included in the EZ-KIT installation directory to demonstrate the SDRAM interface setup.

## LEDs and Push Buttons

The EZ-KIT Lite provides four push buttons and sixteen LEDs for general-purpose IO.

Sixteen LEDs, labeled LED5 through LED20 , are controlled by the processor's programmable flags PF32 through PF47 (equivalent to PPI0 \_ D15-8 and PPI1 \_ D15-8 ). These LEDs are accessed through the FLAG 2 registers. First, the direction must be configured to output by setting the bits of the FIO2\_DIR register to 1 . Then the value of the LEDs are modified using one of the FIO2\_FLAG\_D , FIO2\_FLAG\_C , FIO2\_FLAG\_S , or FIO2\_FLAG\_T registers.

The four general-purpose push buttons are labeled SW6 through SW9 . The buttons connect to the programmable flags PF8-5 . A status of each individual button can be read through the FIO0\_FLAG\_D register. A switch is being pressed-on when the corresponding bit of the register reads 1 . When the switch is released, the bit reads 0 . A connection between the push button and PF input is established through the SW4 DIP switch.

For information on how to disconnect the switch from the programmable flag and use it for another objective, see 'Push Button Enable Switch (SW4)'.

<!-- image -->

An example program is included in the EZ-KIT Lite installation directory to demonstrate functionality of the LEDs and push buttons.

## Audio Interface

The AD1836A audio codec provides three channels of stereo audio output and two channels of multichannel 96 kHz input. The SPORT0 interface of the processor links with the stereo audio data input and output pins of the AD1836A codec. The processor is capable of transferring data to the audio codec in time-division multiplexed (TDM) or 2-wire serial interface (TWI) mode.

In TWI mode, the codec can operate at a 96 kHz sample rate but restricts the output to two channels. In TDM mode, the codec can operate at a maximum of 48 kHz sample rate but allows simultaneous use of all input and output channels. When using TWI mode, the TSCLK0 and RSCLK0 pins (as well as the TFS0 and RFS0 pins of the processor) must be tied together externally to the processor. This is accomplished with the SW4 DIP switch. See 'Push Button Enable Switch (SW4)' on page 2-12 for more information.

The AD1836A audio codec's internal configuration registers are configured using the processor's PF4 programmable flag pin, used as the select for the audio device. For more information on how to configure the multichannel codec, go to www.analog.com/AD1836A .

The AD1836A codec reset is controlled by the processor's programmable flag PF15 . When PF15 is 0 , the reset is asserted. When PF15 is 1 , the reset is de-asserted. Note that when PF15 is not driven (configured as input), the AD1836A reset is asserted due to the pull-down resistor. See 'Programmable Flags' on page 2-4 for more information.

<!-- image -->



Example programs are included in the EZ-KIT Lite installation directory to demonstrate the AD1836A codec operation.

## Video Interface

The board supports video input and output applications. The ADV7179 video encoder provides up to three output channels of analog video, while the ADV7183A video decoder provides up to three input channels of analog video. The video encoder connects to the parallel peripheral interface 1 ( PPI1 ), while the video decoder connects to the parallel peripheral interface 0, ( PPI0 ). Each PPI interface has an individual clock that is configured by the SW5 switch settings. See 'PPI Clock Select Switch (SW5)' on page 2-13 for more information.

Both the encoder and the decoder connect to the parallel peripheral interfaces (PPI input clock) of the processor. For additional information on the video interface hardware, refer to 'PPI Interfaces' on page 2-5.

For the video interface to be operational, the following basic steps must be performed.

1. Configure the SW2 DIP switch as required by the application. Refer to 'Video Configuration Switch (SW2)' on page 2-10 for details.
2. De-assert the video device's reset by setting high a corresponding programmable flag. PF14 controls the ADV7179 encoder's reset, while PF13 controls the ADV7183A decoder's reset.

## 3. If using the ADV7183A decoder:

- Enable device by driving programmable flag output PF2 to 0 .
- Select PPI0 clock; for details, refer to 'PPI Clock Select Switch (SW5)' on page 2-13.
4. Program internal registers of the video device in use. Both video encoder and decoder use a 2-wire serial interface to access internal registers. The PF0 programmable flag functions as a serial clock ( SCL ), and PF1 functions as a serial data ( SDAT ).
5. Program the ADSP-BF561 processor's PPI interfaces (configuration registers, DMA, and so on).
- 

<!-- image -->

Example programs are included in the EZ-KIT Lite installation directory to demonstrate the capabilities of the video interface.

## Board Design Database

A .zip file containing all of the electronic information required for the design, layout, fabrication and assembly of the product is available for download from the Analog Devices board design database at: http://www.analog.com/board-design-database .

## Example Programs

Example programs are provided with the ADSP-BF561 EZ-KIT Lite to demonstrate various capabilities of the product. The programs are included in the product installation kit and can be found in the Examples folder of the installation. Refer to a readme file provided with each example for more information.

CCES users are encouraged to use the example browser to find examples included with the EZ-KIT Lite Board Support Package.

## Flash Programming Utility

The ADSP-BF561 EZ-KIT Lite evaluation system includes a flash programming utility. The utility allows you to program flash memory on the EZ-KIT Lite. The utility installed with VisualDSP++ is called Flash Programmer. The utility installed with CCES is called Device Programmer.

The flash programming driver is core-specific (core A) and must be loaded to core A in order to operate correctly. The flash programming utility relies on the user to set the correct core focus. To set the correct core, select core A in the multiprocessor window before opening the utility interface.

For more information on the flash programming utility, refer to the online help.

## 2 ADSP-BF561 EZ-KIT LITE HARDWARE REFERENCE

This chapter describes the hardware design of the ADSP-BF561 EZ-KIT Lite board. The following topics are covered.

- 'System Architecture' on page 2-2 Describes the ADSP-BF561 EZ-KIT Lite configuration and explains how the board components interface with the processor.
- 'Jumper and DIP Switch Settings' on page 2-10 Shows the locations and describes the configuration jumpers and switches.
- 'LEDs and Push Buttons' on page 2-15 Shows the locations and describes the LEDs and push buttons.
- 'Connectors' on page 2-18 Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Lite board.

Figure 2-1. System Architecture

<!-- image -->

This EZ-KIT Lite has been designed to demonstrate the capabilities of the ADSP-BF561 Blackfin processor. The processor has an IO voltage of 3.3V. The core voltage and the core clock rate can be set on the fly by the processor. The input clock is 30 MHz.

## External Bus Interface Unit

The external bus interface unit (EBIU) connects external memory to the ADSP-BF561 processor. It includes a 32-bit wide data bus, an address bus ( A25-2 ), and a control bus. All of the 8-bit, 16-bit, and 32-bit accesses are supported. On the EZ-KIT Lite board, the EBI unit connects to SDRAM and flash memory. For more information on using the external memory see 'Memory Map' on page 1-11.

All of the address, data, and control signals are available externally via the expansion interface connectors ( J1-3 ). The pinout of these connectors can be found in 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1.

## SPORT Audio Interface

The SPORT0 interface connects to the AD1836A audio codec and the expansion interface. The AD1836A codec uses both the primary and secondary data transmit and receive pins to input and output data from the audio input and outputs.

The SPORT1 interface connects to the SPORT connector ( P3 ).

The pinout of the SPORT and expansion interface connectors can be found in 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1.

## SPI Interface

The processor's serial peripheral interface (SPI) connects to the AD1836A audio codec and the expansion interface. The SPI connection to the AD1836A codec is used to access the control registers of the device. The PF4 flag of the processor acts as the device select for the SPI port.

The SPI signals are available on the expansion interface and on the SPI connector ( P5 ). The pinout for the interface can be found in 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1.

## Programmable Flags

The processor has 48 programmable flag pins (PFs). Many of the flags are multi-functional and depend on the processor's setup. Table 2-1 shows how the programmable flag pins are used on the EZ-KIT Lite.

Table 2-1. Programmable Flag Connections

| Processor PF Pin | Processor Function | EZ-KIT Lite Function |
| - | - | - |
| PF0 | SPI select S, timer 0 | Serial clock for programming ADV7179 video encoder and ADV7183A video decoder. |
| PF1 | SPI select 1, timer 1 | Serial data for programming ADV7179 video encoder and ADV7183A video decoder. |
| PF2 | SPI select 2, timer 2 | ADV7183A video decoder's OE . |
| PF3 | SPI select 3, timer 3 | ADV7183A FIELD pin. See 'Video Configuration Switch (SW2)' on page 2-10. |
| PF4 | SPI select 4, timer 4 | AD1836A audio codec's SPI select. |
| PF5 | SPI select 5, timer 5 | Push button ( SW6 ). See 'LEDs and Push Buttons' on page 1-14 and 'Push Button Enable Switch (SW4)' on page 2-12 for information on how to disable the push button. |
| PF6 | SPI select 6, timer 6 | Push button ( SW7 ). See 'LEDs and Push Buttons' on page 1-14 and 'Push Button Enable Switch (SW4)' on page 2-12 for information on how to disable the push button. |
| PF7 | SPI select 7, timer 7 | Push button ( SW8 ). See 'LEDs and Push Buttons' on page 1-14 and 'Push Button Enable Switch (SW4)' on page 2-12 for information on how to disable the push button. |
| PF8 |  | Push button (SW9). See 'LEDs and Push Buttons' on page 1-14 and 'Push Button Enable Switch (SW4)' on page 2-12 for information on how to dis- able the push button. |
| PF9-12 |  | Not used |
| PF13 |  | ADV7183A video decoder's reset |

Table 2-1. Programmable Flag Connections (Cont'd)

| Processor PF Pin | Processor Function | EZ-KIT Lite Function |
| - | - | - |
| PF14 |  | ADV7179 video encoder's reset |
| PF15 |  | AD1836 codec's reset |
| PF16 |  | SPORT0 transmit frame sync pin |
| PF17 |  | SPORT0 transmit data secondary pin |
| PF18 |  | SPORT0 transmit data primary pin |
| PF19 |  | SPORT0 receive frame sync pin |
| PF20 |  | SPORT0 receive data secondary pin |
| PF21 |  | SPORT1 transmit frame pin |
| PF22 |  | SPORT1 transmit data secondary pin |
| PF23 |  | SPORT1 transmit data primary pin |
| PF24 |  | SPORT1 receive frame sync pin |
| PF25 |  | SPORT1 receive data secondary pin |
| PF26 |  | UART transmit pin |
| PF27 |  | UART receive pin |
| PF28 |  | SPORT0 receive serial clock pin |
| PF29 |  | SPORT0 transmit serial clock pin |
| PF30 |  | SPORT1 receive serial clock pin |
| PF31 |  | SPORT1 transmit serial clock pin |
| PF39-32 | PPI1 data 15-8 | LED13-20 |
| PF47-40 | PPI0 data 15-8 | LED5-12 |

## PPI Interfaces

The ADSP-BF561 processor employs two independent parallel peripheral interfaces (PPIs), PPI0 and PPI1 . Each PPI interface is a half-duplex, bi-directional bus consisting of 16 bits of data, a dedicated input clock, and synchronization signals. The ADSP-BF561 EZ-KIT Lite board utilizes the PPI interfaces for video input and video output.

The PPI0 interface is configured to input video data from the ADV7183A video decoder device: bits 7-0 connect to the video decoder's data outputs. The PPI1 interface is configured to output video data to the ADV7179 video encoder device: bits 7-0 connect to the video encoder's data inputs.

Each PPI interface has a dedicated clock input configured independently by the SW5 switch. The clock source can be one of the following: 27 MHz crystal oscillator, ADV7183A video decoder's clock output, or external clock from the expansion interface. See 'PPI Clock Select Switch (SW5)' on page 2-13 for more information about the switch.

The SW2 switch provides a flexible connection between dedicated synchronization IOs ( SYNC1 and SYNC2 of each PPI interface) and the encoder's and decoder's horizontal and vertical synchronization pins. See 'Video Configuration Switch (SW2)' on page 2-10 for more information about the switch. For a detailed description of the ADSP-BF561 processor's PPI interfaces, refer to the ADSP-BF561 Blackfin Processor Hardware Reference .

Table 2-2 describes the PPI pins of the EZ-KIT Lite board.

Table 2-2. PPI Connections

| Processor PPI Pin | Other Processor Function | EZ-KIT Lite Function |
| - | - | - |
| PPI0 bits 7-0 |  | ADV7183A data outputs P15-8 |
| PPI1 bits 7-0 |  | ADV7179 data inputs P7-0 |
| PPI0 SYNC1 | Timer 8 | ADV7179 HSYNC . For more information, see 'Video Configuration Switch (SW2)' on page 2-10. |
| PPI0 SYNC2 | Timer 9 | ADV7179 VSYNC . For more information, see 'Video Configuration Switch (SW2)' on page 2-10. |
| PPI0 clock |  | A choice of ADV7183A output clock, a local 27 MHz oscillator, or an external clock from ADSP-BF533/BF561 Blackfin EZ-Extender ® . |

Table 2-2. PPI Connections (Cont'd)

| Processor PPI Pin | Other Processor Function | EZ-KIT Lite Function |
| - | - | - |
| PPI1 SYNC1 | Timer 10 | ADV7183A HSYNC . For more information, see 'Video Configuration Switch (SW2)' on page 2-10. |
| PPI1 SYNC2 | Timer 11 | ADV7183A VSYNC . For more information, see 'Video Configuration Switch (SW2)' on page 2-10. |
| PPI1 clock |  | A choice of ADV7183A output clock, a local 27 MHzoscillator,oranexternalclockfrom ADSP-BF53x/BF561 Blackfin EZ-Extender. |

## Video Output (PPI1)

The PPI1 interface is configured as output and connects to the on-board video encoder device, ADV7179. The ADV7179 encoder generates three analog video channels on DAC A , DAC B , and DAC C . The PPI1 bits 7-0 connect to P7-0 of the encoder's pixel inputs. The encoder's input clock is fixed and comes from an on-board 27 MHz oscillator.

The encoder's synchronization signals, HSYNC and VSYNC , can be configured as inputs or outputs. Video blanking control signal is at level 1 . The HSYNC and VSYNC signals can connect to SYNC1 and SYNC2 of the processor's PPI1 interface via the SW2 switch, as described in 'Video Configuration Switch (SW2)' on page 2-10.

## Video Input (PPI0)

The PPI0 interface is configured as input and connects to the on-board video decoder device, ADV7183A. The ADV7183A decoder receives three analog video channels on AIN1 , AIN4 , and AIN5 input . The decoder's pixel data outputs P15-8 drive the PPI0 inputs 8-0 . The decoder's 27 MHz pixel clock output can be selected to drive any of the PPI clocks as shown in Table 2-7 on page 2-13.

Synchronization outputs of the decoder, HS/HACTIVE , VS/VACTIVE , and FIELD can connect to the processor's PPI0 \_ SYNC1 , PPI0\_SYNC2 , and PF3 flag via the SW2 DIP switch, as described in 'Video Configuration Switch (SW2)' on page 2-10.

## UART Port

The processor's universal asynchronous receiver/transmitter (UART) port connects to the ADM3202 RS-232 line driver as well as to the expansion interface. The RS-232 line driver is attached to the DB9 male connector, providing an interface to a personal computer and other serial devices.

## Expansion Interface

The expansion interface consists of the three 90-pin connectors, J1-3 . Table 2-3 shows the interfaces each connector provides. For the exact pinout of the connectors, refer to 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1. The mechanical dimensions of the connectors can be obtained from Technical Support.

Table 2-3. Connector Interfaces

| Connector | Interfaces |
| - | - |
| J1 | 5V, GND , address, data, PPI0 3-0 , PF15-6 , PF4 |
| J2 | 3.3V, GND , SPI, NMI, PPI0 SYNC3-1 , SPORT0 , SPORT1 , PF15-0 , EBUI control sig- nals |
| J3 | 5V, 3.3V, GND , UART, PPI1 15-0 , reset, video control signals |

Limits to the current and to the interface speed must be taken into consideration when using the expansion interface. The maximum current limit is dependent on the capabilities of the used regulator. Additional circuitry also can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## JTAG Emulation Port

The JTAG emulation port allows an emulator to access internal and external memories of the processor through a 6-pin interface. The JTAG emulation port of the processor also connects to the USB debugging interface. When an emulator connects to the board at ZP4 , the USB debugging interface is disabled. See 'JTAG (ZP4)' on page 2-22 for more information about the JTAG connector.

To learn more about available emulators, go to http://www.analog.com/processors/tools/blackfin .

## Jumper and DIP Switch Settings

This section describes functionality of the jumpers and DIP switches. The jumper and DIP switch locations are shown in Figure 2-2.

Figure 2-2. DIP Switch Locations

<!-- image -->

## Video Configuration Switch (SW2)

The video configuration switch ( SW2 ) determines how some video signals from the ADV7183A video decoder and ADV7179 video encoder are routed to the processor's PPIs. The switch also determines if the PF2 pin controls the OE signal of the ADV7183A video decoder outputs. See Table 2-4.

Table 2-4. Video Configuration Switch (SW2)

| Switch Position (Default) | Processor Signal | Video Signal |
| - | - | - |
| 1 ( OFF ) | PPI1 SYNC1 | ADV7179 |
| 2 ( OFF ) | PPI0 SYNC1 | ADV7183A |
| 3 ( OFF ) | PPI1 SYNC2 | ADV7183A |
| 4 ( OFF ) | PPI1 SYNC2 | ADV7179 |
| 5 ( OFF ) | PF3 ( FIELD ) | ADV7183A |
| 6 ( ON ) | PF2 | ADV7183A |

Positions 1 thorough 5 of SW2 determine how and if the SYNC1 , SYNC2 , and FIELD control signals of the PPI0 and PPI1 interfaces are routed to the processor's PPIs. In standard configuration of the encoder and decoder, this is not necessary because the processor is capable of reading the control information embedded in the data stream.

Position 6 of SW2 determines whether PF2 connects to the OE signal of the ADV7183A device. When the switch is OFF , PF2 can be used for other operations, and the decoder output enable is held high with a pull-up resistor.

## Boot Mode Switch (SW3)

Positions 1 and 2 of the SW3 switch set the boot mode of the processor, as described in Table 2-5. Position 3 sets the processor's PLL on bootwhen the position is ON , the PLL is in bypass.

Table 2-5. Boot Mode Select Switch (SW3)

| Position 1 BMODE0 | Position 2 BMODE1 | Boot Mode |
| - | - | - |
| ON | ON | Execute from 16-bit external memory (Bypass Boot ROM) |
| OFF | ON | Boot from 8-bit/16-bit flash (default) |
| ON | OFF | Boot from SPI host slave mode |
| OFF | OFF | Boot from SPI serial EEPROM (16-, 24-bit address range) |

## Push Button Enable Switch (SW4)

Positions 1 through 4 of the push button enable switch ( SW4 ) allow to disconnect the drivers associated with the push buttons from the PF pins of the processor. Positions 5 and 6 connect the transmit and receive frame syncs and clocks of SPORT0 . This is important when the AD1836A audio codec and the processor are communicating in 2-wire interface (TWI) mode. Table 2-6 shows which PF is driven when the switch is ON .

Table 2-6. Push Button Enable Switch (SW4)

| Switch Position | Default Setting | Pin # | Signal (Side 1) | Pin # | Signal (Side 2) |
| - | - | - | - | - | - |
| 1 | ON | 1 | SW6 | 12 | PF5 |
| 2 | ON | 2 | SW7 | 11 | PF6 |
| 3 | ON | 3 | SW8 | 10 | PF7 |
| 4 | ON | 4 | SW9 | 9 | PF8 |
| 5 | OFF | 5 | TFS0 | 8 | RFS0 |
| 6 | OFF | 6 | RSCLK0 | 7 | TSCLK0 |

## PPI Clock Select Switch (SW5)

The SW5 switch controls a clock selection of the PPI interfaces as described in Table 2-7 and Table 2-8.

Table 2-7. PPICLK1 Clock Source Setup

| SW5 Position 1 PPI0_CKSEL0 | SW5 Position 2 PPI0_CKSEL1 | PPIxCLK1 Source |
| - | - | - |
| ON | ON | 27 MHz oscillator (default) |
| OFF | ON | ADV7183 clock out |
| X | OFF | Expansion interface |

Table 2-8. PPICLK2 Clock Source Setup

| SW5 Position 3 PPI1_CKSEL0 | SW5 Position 4 PPI1_CKSEL1 | PPICLK2 Source |
| - | - | - |
| ON | ON | 27 MHz oscillator (default) |
| OFF | ON | ADV7183 clock out |
| X | OFF | Expansion interface |

## Test DIP Switches (SW10 and SW11)

Two DIP switches ( SW10 and SW11 ) are located on the bottom of the board. The switches are used only for testing and should remain in the OFF position.

## Audio Enable Switch (SW12)

The audio enable switch ( SW12 ) disconnects the audio signals from the processor. The default is all positions ON .

## SPIS1/SPISS Select (SW13)

The SPIS1 / SPISS select switch ( SW13 ) disconnects the SPIS1 and SPISS signals from the board, making them available on the SPI connector ( P5 ). The default is the ON position.

## Video Encoder Clock Select Jumper (JP1)

The video encoder clock select jumper ( JP1 ) determines the source of the ADV7179 video encoder's clock. The jumper setting is shown in Table 2-9.

Table 2-9. Video Encoder Clock Select Jumper (JP1)

| JP1 Position | Mode |
| - | - |
| 1 and 2 | Input clock for encoder is generated from 27 MHz oscillator (default) |
| 2 and 3 | Input clock for encoder is generated from output clock of decoder. This is used when synchronizing the encoder and decoder clock is required. |

## VDDINT Select Jumpers (JP2 and JP3)

The processor internal voltage ( VDDINT ) select jumpers ( JP2-3 ) determine the source of the processor's internal voltage. For the core clock set at 533 MHz and higher, select the on-board external regulator for VDDINT . The jumper settings are shown in Table 2-10.

Table 2-10. Processor Internal Voltage Select Jumpers (JP2 and JP3)

| JP2 | JP3 | VDDINT Source |
| - | - | - |
| Not populated | 1 and 2 ON | Provided by the on-board external regulator |
| Populated | 2 and 3 ON | Provided by the processor through the VROUT pins (internal regulator) |

## UART Loop Jumper (P1)

The UART loop jumper ( P1 ) is for looping the transmit and receive signals. The default is the OFF position.

## LEDs and Push Buttons

This section describes functionality of the LEDs and push buttons. Figure 2-3 shows the locations of the LEDs and push buttons.

Figure 2-3. LED and Push Button Locations

<!-- image -->

## Reset Push Button (SW1)

The RESET push button resets all of the ICs on the board. One exception is the USB interface chip ( U34 ). The chip is not being reset when the push button is pressed after the USB cable has been plugged in and communication with the PC has been initialized correctly. Once communication is initialized, the only way to reset the USB is by powering down the board.

## Programmable Flag Push Buttons (SW6-9)

Four push buttons, SW6-9 , are provided for general-purpose user input. The buttons connect to the programmable flag pins of the processor ( PF58 ). The push buttons are active high and, when pressed, send a high ( 1 ) to the processor. Refer to 'LEDs and Push Buttons' on page 1-14 for more information on how to use PFs when programming the processor. The push button enable switch ( SW4 ) is capable of disconnecting the push buttons from its associated PF (refer to 'Push Button Enable Switch (SW4)' on page 2-12). The programmable flag pins and corresponding switches are shown in Table 2-11.

Table 2-11. Programmable Flag Switches

| Processor Programmable Flag Pin | Push Button Reference Designator |
| - | - |
| PF5 | SW6 |
| PF6 | SW7 |
| PF7 | SW8 |
| PF8 | SW9 |

## Power LED (LED1)

When LED1 is lit (green), it indicates that power is being supplied to the board properly.

## Reset LED (LED2)

When LED2 is lit, it indicates that the master reset of all major ICs is active.

## USB Monitor LED (ZLED3)

The USB monitor LED ( ZLED3 ) indicates that USB communication has been initialized successfully and you can connect to the processor using an EZ-KIT Lite session. This takes approximately 15 seconds. If the LED does not light, try cycling power on the board and/or reinstalling the USB driver.

<!-- image -->



When the development software is actively communicating with the EZ-KIT Lite target board, the LED can flicker, indicating communications handshake.

## User LEDs (LED5-12, LED13-20)

Sixteen LEDs connect to the processor's programmable flags. Eight LEDs labeled LED5 through LED12 are controlled by programmable flags PF40 through PF47 (equivalent to PPI0 \_ D15-8 ). Eight LEDs labeled LED13 through LED20 are controlled by programmable flags PF32 through PF39 (equivalent to PPI1 \_ D15-8 ). To learn how to use the LEDs, refer to 'LEDs and Push Buttons' on page 1-14.

Table 2-12. User LEDs

| LED Reference Designator | Flag Port Name | LED Reference Designator | Flag Port Name |
| - | - | - | - |
| LED5 | PB40 | LED13 | PB32 |
| LED6 | PB41 | LED14 | PB33 |
| LED7 | PB42 | LED15 | PB34 |
| LED8 | PB43 | LED16 | PB35 |
| LED9 | PB44 | LED17 | PB36 |

Table 2-12. User LEDs (Cont'd)

| LED Reference Designator | Flag Port Name | LED Reference Designator | Flag Port Name |
| - | - | - | - |
| LED10 | PB45 | LED18 | PB37 |
| LED11 | PB46 | LED19 | PB38 |
| LED12 | PB47 | LED20 | PB39 |

## Connectors

This section describes the connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-4.

Figure 2-4. Connector Locations

<!-- image -->

## Expansion Interface (J1-3)

Three board-to-board connector footprints provide signals for most of the processor's peripheral interfaces. The connectors are located at the bottom of the board. For more information about the interface, see 'Expansion Interface' on page 2-8. For the availability and pricing of the J1 , J2 , and J3 connectors, contact Samtec.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 90-position 0.05" spacing, SMT ( J1 , J2 , J3 ) | SAMTEC | SFC-145-T2-F-D-A |
| Mating Connector | Mating Connector | Mating Connector |
| 90-position 0.05' spacing (through hole) | SAMTEC | TFM-145-x1 series |
| 90-position 0.05' spacing (surface mount) | SAMTEC | TFM-145-x2 series |
| 90-position 0.05' spacing (low cost) | SAMTEC | TFC-145 series |

## Audio (J4 and J5)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2x2 RCA jacks ( J4 ) | SWITCHCRAFT | PJRAS2X2S01X |
| 3x2 RCA jacks ( J5 ) | SWITCHCRAFT | PJRAS3X2S01X |
| Mating Connector | Mating Connector | Mating Connector |
| Two channel RCA interconnect cable | MONSTER CABLE | BI100-1M |

## Connectors

## Video (J6)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 3x2 RCA jacks ( J6 ) | SWITCHCRAFT | PJRAS3X2S01X |

## Power (J7)

The power connector provides all of the power necessary to operate the EZ-KIT Lite board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2.5 mm power jack ( J7 ) | SWITCHCRAFT | RAPC712X |
| Mating Power Supply (shipped with EZ-KIT Lite) | Mating Power Supply (shipped with EZ-KIT Lite) | Mating Power Supply (shipped with EZ-KIT Lite) |
| 7V power supply | CUI INC. | DMS070214-P6P-SZ |

The power connector supplies DC power to the EZ-KIT Lite board.

## RS-232 (P2)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| DB9, male, right angle ( P2 ) | TYCO | 5747250-4 |
|  | Mating Assembly |  |
| 2m female-to-female cable | DIGI-KEY | AE1016-ND |

## SPORT1 (P3)

The SPORT1 connector is linked to a 20-pin connector. The connector's pinout can be found in 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC header | FCI | 68737-420HLF |
| Mating Connectors | Mating Connectors | Mating Connectors |
| IDC socket | DIGI-KEY | S4210-ND |

## SPI (P5)

The SPI connector is linked to a 12-pin connector. The connector's pinout can be found in 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC header | SULLINS | GEC06DAAN |
| Mating Assembly | Mating Assembly | Mating Assembly |
| IDC socket | DIGI-KEY | S4207-ND |

## USB Debug Agent Connector (ZJ1)

The USB debug agent connector is the connecting point for the JTAG USB debug agent interface. The JTAG header ( ZP4 ) should not be used whenever ZJ1 and its mating cable are used to communicate to the processor via CCES or VisualDSP++.

## JTAG (ZP4)

The JTAG header is the connecting point for a JTAG in-circuit emulator pod. When an emulator connects to the JTAG header, the USB debug interface is disabled.

<!-- image -->

Pin 3 is missing to provide keying. Pin 3 in the mating connector should have a plug.

<!-- image -->

- 

When using an emulator with the EZ-KIT Lite board, follow the connection instructions provided with the emulator.

## A ADSP-BF561 EZ-KIT LITE BILL OF MATERIALS

The bill of materials corresponds to 'ADSP-BF561 EZ-KIT Lite Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 74LVC14A SOIC14 | U47 | TI | 74LVC14AD |
| 2 | 2 | IDT74FCT3244 APY SSOP20 | U13,U30 | IDT | IDT74FCT3244APYG |
| 3 | 1 | 12.288MHZ OSC003 | U16 | EPSON | SG-8002CA MP |
| 4 | 1 | NDS8434A SO-8 | U29 | FAIRCHILD | NDS8434A |
| 5 | 2 | MT48LC16M16 A2TG-75 TSOP54 | U32-33 | MICRON | MT48LC16M16A2P-75 |
| 6 | 1 | 27MHZ OSC003 | U17 | EPSON | SG-8002CA MP |
| 7 | 2 | IDT2305-1DC SOIC8 | U19-20 | INTE- GRATED SYS | ICS9112AM-16LFT |
| 8 | 1 | SN74LVC1G32 SOT23-5 | U10 | TI | SN74LVC1G32DBVR |
| 9 | 1 | 30MHZ OSC003 | U14 | EPSON | SG-8002CA MP |
| 10 | 1 | BF561 M29W640D "U27" | U27 | ST MICRO | M29W640DT 90N6E |
| 11 | 2 | FDC658P SOT23-6 | U28,U49 | FAIRCHILD | FDC658P |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 12 | 1 | ADM708SARZ SOIC8 | U46 | ANALOG DEVICES | ADM708SARZ |
| 13 | 1 | ADP3338AKCZ- 33 SOT-223 | VR3 | ANALOG DEVICES | ADP3338AKCZ-3.3-RL |
| 14 | 1 | ADP3339AKCZ- 5 SOT-223 | VR1 | ANALOG DEVICES | ADP3339AKCZ-5-R7 |
| 15 | 1 | ADP3336ARMZ MSOP8 | VR2 | ANALOG DEVICES | ADP3336ARMZ-REEL7 |
| 16 | 1 | 10MA AD1580BRTZ SOT23D | D1 | ANALOG DEVICES | AD1580BRTZ-REEL7 |
| 17 | 4 | ADG752BRTZ SOT23-6 | U22-23,U25-26 | ANALOG DEVICES | ADG752BRTZ-REEL |
| 18 | 3 | AD8061ARTZ SOT23-5 | U1-3 | ANALOG DEVICES | AD8061ARTZ-R2 |
| 19 | 1 | ADM3202ARNZ SOIC16 | U21 | ANALOG DEVICES | ADM3202ARNZ |
| 20 | 8 | AD8606ARZ SOIC8 | U5-7,U9,U11-12, U18,U24 | ANALOG DEVICES | AD8606ARZ |
| 21 | 1 | AD1836AASZ MQFP52 | U15 | ANALOG DEVICES | AD1836AASZ |
| 22 | 1 | ADSP-BF561SK BCZ MBGA256 | U48 | ANALOG DEVICES | ADSP-BF561SKBCZ-6V |
| 23 | 1 | ADV7179KCPZ LFCSP40 | U8 | ANALOG DEVICES | ADV7179KCPZ |
| 24 | 1 | ADV7183BKSTZ LQFP80 | U4 | ANALOG DEVICES | ADV7183BKSTZ |
| 25 | 2 | ADP1864AUJZ SOT23-6 | VR5-6 | ANALOG DEVICES | ADP1864AUJZ-R7 |
| 26 | 5 | RUBBER FOOT | M1-5 | MOUSER | 517-SJ-5018BK |

## ADSP-BF561 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 27 | 1 | PWR 2.5MM_JACK CON005 | J7 | SWITCH- CRAFT | RAPC712X |
| 28 | 1 | RCA 2X2 CON013 | J4 | SWITCH- CRAFT | PJRAS2X2S01X |
| 29 | 5 | MOMENTARY SWT013 | SW1,SW6-9 | PANASONIC | EVQ-PAD04M |
| 30 | 3 | .05 45X2 CON019 | J1-3 | SAMTEC | SFC-145-T2-F-D-A |
| 31 | 3 | DIP6 SWT017 | SW2,SW4,SW10 | CTS | 218-6LPST |
| 32 | 2 | RCA 3X2 CON024 | J5-6 | SWITCH- CRAFT | PJRAS3X2S01X |
| 33 | 4 | DIP4 SWT018 | SW3,SW5,SW11-12 | ITT | TDA04HOSB1 |
| 34 | 1 | DIP2 SWT020 | SW13 | C&K | CKN9064-ND |
| 35 | 1 | IDC 2X1 IDC2X1 | P1 | FCI | 90726-402HLF |
| 36 | 1 | IDC 2X1 IDC2X1 | JP2 | FCI | 90726-402HLF |
| 37 | 2 | IDC 3X1 IDC3X1 | JP1,JP3 | FCI | 90726-403HLF |
| 38 | 1 | IDC 10X2 IDC10X2 | P3 | BURG-FCI | 54102-T08-10LF |
| 39 | 4 | IDC 2PIN_JUMPER_ SHORT | SJ1-4 | DIGI-KEY | S9001-ND |
| 40 | 1 | DB9 9PIN DB9M | P2 | TYCO | 5747250-4 |
| 41 | 1 | IDC 6X2 IDC6X2 | P5 | FCI | 68737-412HLF |
| 42 | 1 | 5A RESETABLE FUS005 | F1 | MOUSER | 650-RGEF500 |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 43 | 14 | 0 1/4W 5% 1206 | R43-44,R55,R71, R73,R83,R133, R159,R163,R223- 225,R247,R257 | KOA | 0.0ECTRk7372 BTTED |
| 44 | 16 | YELLOW LED001 | LED5-20 | PANASONIC | LN1461C |
| 45 | 12 | 330PF 50V 5% 0805 | C82,C84,C86, C92-100 | AVX | 08055A331JAT |
| 46 | 48 | 0.01UF 100V 10% 0805 | C3,C5,C28,C41, C49,C69-70,C74-75, C101,C112-114, C127,C134,C136- 138,C140-141,C146, C149-150,C154, C156-157,C165-166, C168,C173-174, C176,C181-182, C185-188,C190, C192-194,C200-203, C249,C256 | AVX | 08051C103KAT2A |
| 47 | 8 | 0.22UF 25V 10% 0805 | C104,C106-108, C125,C129,C143, C162 | AVX | 08053C224KAT2A |

## ADSP-BF561 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 48 | 69 | 0.1UF 50V 10% 0805 | C1-2,C4,C12,C19- 20,C22,C27,C29-30, C35,C37,C48,C51- 52,C54-60,C65-66, C71,C73,C83,C85, C87-91,C102,C109- 111,C115,C122-124, C126,C131-132, C135,C139,C145, C147-148,C151-152, C155,C158-159, C164,C167,C171- 172,C175,C177-179, C183-184,C189, C191,C196, C198-199 | AVX | 08055C104KAT |
| 49 | 10 | 1000PF 50V 5% 0805 | C23,C25,C33,C36, C38-40,C67-68, C133 | AVX | 08055A102JAT2A |
| 50 | 3 | 10UF 16V 10% C | CT17,CT23-24 | SPRAGUE | 293D106X9016C2TE3 |
| 51 | 43 | 10K 1/10W 5% 0805 | R2,R7,R11-12,R14, R24,R42,R45-47, R52,R57,R85,R87- 88,R98,R131,R143, R158,R160-162, R167-170,R174-177, R181-183,R189-190, R196,R229,R239, R246,R248-251 | VISHAY | CRCW080510K0 JNEA |
| 52 | 9 | 33 1/10W 5% 0805 | R39,R41,R59-61, R165-166,R171-172 | VISHAY | CRCW080533R0 JNEA |
| 53 | 2 | 4.7K 1/10W 5% 0805 | R86,R90 | VISHAY | CRCW08054K70 JNEA |
| 54 | 1 | 1.5K 1/10W 5% 0805 | R1 | VISHAY | CRCW08051K50 FKEA |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 55 | 1 | 1.2K 1/8W 5% 1206 | R23 | VISHAY | CRCW12061K20 JNEA |
| 56 | 6 | 49.9K 1/8W 1% 1206 | R108-113 | VISHAY | CRCW120649K9 FKEA |
| 57 | 12 | 100PF 100V 5% 1206 | C6-11,C26,C34, C61-63,C72 | AVX | 12061A101JAT2A |
| 58 | 6 | 10UF 16V 10% B | CT1-4,CT15-16 | AVX | TAJB106K016R |
| 59 | 4 | 100 1/10W 5% 0805 | R242-245 | VISHAY | CRCW0805100 RJNEA |
| 60 | 6 | 220PF 50V 10% 1206 | C13-18 | AVX | 12061A221JAT2A |
| 61 | 4 | 600 100MHZ 200MA 0603 | FER18-21 | DIGI-KEY | 490-1014-2-ND |
| 62 | 1 | 2A S2A DO-214AA | D7 | VISHAY | S2A-E3 |
| 63 | 12 | 600 100MHZ 500MA 1206 | FER2-4,FER6,FER8- 12,FER14-16 | STEWARD | HZ1206B601R-10 |
| 64 | 4 | 237.0 1/8W 1% 1206 | R25-26,R53-54 | VISHAY | CRCW1206237 RFKEA |
| 65 | 4 | 750.0K 1/8W 1% 1206 | R132,R156,R164, R173 | VISHAY | CRCW1206750 KFKEA |
| 66 | 16 | 5.76K 1/8W 1% 1206 | R8,R15-16,R40,R49- 50,R58,R62-64,R69- 70,R121-124 | VISHAY | CRCW12065K76 FKEA |
| 67 | 6 | 11.0K 1/8W 1% 1206 | R144-149 | VISHAY | CRCW120611K0 FKEA |
| 68 | 8 | 120PF 50V 5% 1206 | C103,C105,C128, C130,C142,C144, C161,C163 | AVX | 12065A121JAT2A |
| 69 | 12 | 75 1/8W 5% 1206 | R4-6,R100-102, R104-105,R107, R114,R134-135 | VISHAY | CRCW120675R0 JNEA |

## ADSP-BF561 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 70 | 1 | 68UF 6.3V 20% D | CT22 | AVX | TAJD686K016R |
| 71 | 6 | 680PF 50V 1% 0805 | C116-121 | AVX | 08055A681FAT2A |
| 72 | 5 | 10UF 25V +80-20% 1210 | C31,C47,C50,C195, C197 | DIGI-KEY | 587-1393-2-ND |
| 73 | 6 | 2.74K 1/8W 1% 1206 | R150-155 | VISHAY | CRCW12062K74 FKEA |
| 74 | 12 | 5.49K 1/8W 1% 1206 | R17-22,R27,R30-31, R34-35,R38 | VISHAY | CRCW12065K49 FKEA |
| 75 | 6 | 3.32K 1/8W 1% 1206 | R137-142 | VISHAY | CRCW12063K32 FKEA |
| 76 | 6 | 1.65K 1/8W 1% 1206 | R28-29,R32-33,R36- 37 | VISHAY | CRCW12061K65 FKEA |
| 77 | 10 | 10UF 16V 20% CAP002 | CT5-14 | PANASONIC | EEE1CA100SR |
| 78 | 1 | 10UH 20% IND001 | L11 | TDK | 445-2014-1-ND |
| 79 | 6 | 0 1/10W 5% 0805 | R66,R99,R103, R106,R178,R192 | VISHAY | CRCW08050000 Z0EA |
| 80 | 1 | 190 100MHZ 5A FER002 | FER22 | MURATA | DLW5BSN191SQ2 |
| 81 | 4 | 22 1/10W 5% 0805 | R67-68,R187-188 | VISHAY | 541-22ATR-ND |
| 82 | 6 | 0.68UH 10% 0805 | L1-4,L6,L8 | MURATA | LQM21NNR68K10D |
| 83 | 1 | .082UF 50V 5% 0805 | C64 | AVX | 08055C823JAT2A |
| 84 | 1 | 1A ZHCS1000 SOT23-312 | D5 | ZETEX | ZHCS1000TA pb-free |
| 85 | 3 | 2.2UH 10% 0805 | L5,L7,L9 | DIGI-KEY | 490-1119-2-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 86 | 3 | 1UF 10V 10% 0805 | C21,C24,C32 | AVX | 0805ZC105KAT2A |
| 87 | 1 | 76.8K 1/10W 1% 1206 | R48 | VISHAY | CRCW120676K8 FKEA |
| 88 | 1 | 147.0K 1/10W 1% 1206 | R56 | VISHAY | CRCW1206147 KFKEA |
| 89 | 10 | 10 62.5MW 5% RNS006 | RN1,RN4-12 | PANASONIC | EXB-38V100JV |
| 90 | 2 | 68PF 50V 5% 0603 | C160,C257 | AVX | 06035A680JAT2A |
| 91 | 2 | 470PF 50V 5% 0603 | C153,C258 | AVX | 06033A471JAT2A |
| 92 | 2 | 0 1/10W 5% 0603 | R74,R254 | PHYCOMP | 232270296001L |
| 93 | 2 | 24.9K 1/10W 1% 0603 | R72,R256 | DIGI-KEY | 311-24.9KHTR-ND |
| 94 | 2 | 10UF 16V 10% 1210 | C169,C260 | AVX | 1210YD106KAT2A |
| 95 | 1 | 680 1/8W 5% 1206 | R119 | VISHAY | CRCW1206680RFNEA |
| 96 | 1 | 150.0 1/8W 1% 1206 | R3 | VISHAY | CRCW1206150RFKEA |
| 97 | 1 | GREEN LED001 | LED1 | PANASONIC | LN1361CTR |
| 98 | 1 | RED LED001 | LED2 | PANASONIC | LN1261CTR |
| 99 | 2 | 1000PF 50V 5% 1206 | C43,C46 | AVX | 12065A102JAT2A |
| 100 | 6 | 2200PF 50V 5% 1206 | C76-81 | AVX | 12065A222JAT050 |
| 101 | 6 | 1K 1/8W 5% 1206 | R10,R115-118,R136 | VISHAY | CRCW12061K00 FKEA |

## ADSP-BF561 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 102 | 2 | 100K 1/8W 5% 1206 | R9,R13 | VISHAY | CRCW1206100K FKEA |
| 103 | 17 | 270 1/8W 5% 1206 | R120,R213-220, R230-237 | VISHAY | CRCW1206270 RJNEA |
| 104 | 6 | 604.0 1/8W 1% 1206 | R125-130 | VISHAY | CRCW1206604R FKEA |
| 105 | 4 | 1UF 20V 20% A | CT25-28 | AVX | TAJA105K020R |
| 106 | 1 | 255.0K 1/10W 1% 0603 | R89 | VISHAY | CRCW06032553FK |
| 107 | 2 | 80.6K 1/10W 1% 0603 | R80,R255 | DIGI-KEY | 311-80.6KHRCT-ND |
| 108 | 2 | 6.8UH 25% IND009 | L10,L12 | DIGI-KEY | 308-1328-1-ND |
| 109 | 2 | 4A SSB43L DO-214AA | D4,D8 | VISHAY | SSB43L |
| 110 | 2 | 5A MBRS540T3G SMC | D2-3 | ON SEMI | MBRS540T3G |
| 111 | 1 | 0.027 1/2W 1% 1206 | R79 | SUSUMU | RL1632T-R027-F-N |
| 112 | 1 | 54.9K 1/10W 1% 0603 | R252 | VISHAY | CRCW060354K9 FKEA |
| 113 | 1 | 0.047 1/2W 1% 1206 | R253 | SUSUMU | RL1632S-R047-F |
| 114 | 2 | 100UF 6.3V 20%C | CT19,CT29 | SANYO | 6TPB100MC |

1

2

3

4

A

A

B

D

C

## ADSP-BF561 EZ-KIT Lite Schematic

<!-- image -->

Title

Size

C

Date ADSP-BF561 EZ-KIT LITE

TITLE

Board No.

11-7-2007\_15:11

A0185-2003

D

B

C

Sheet

1

of Rev

2.3

14

1

2

3

4

1

2

3

4

A

3.3V

SW3: BOOT MODE/BYPASS Select

(Default = OFF, ON, ON, OFF)

1

2

BMODE0

BOOT MODE

ON

OFF

ON

OFF

BMODE1

ON

ON

OFF

OFF

RESERVED

8-BIT FLASH

SPI SROM 8-BIT

SPI SROM 16-BIT

A

R42

10K

0805

1

U14

OE

30MHZ

OSC003

EXT\_DSP\_CLK

BR

ARDY

RESET

NMI0

DEFAULT

SW3

1

1

2

2

3

3

4

4

DIP4

SWT018

ON

OUT

3

8

7

6

5

OSC\_30MHZ

3.3V

D[31:0]

R60

33

0805

R51

DNP

0805

3.3V

R160

10K

0805

R168

10K

0805

R167

10K

0805

R196

10K

0805

R170

10K

0805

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

D16

D17

D18

D19

D20

D21

D22

D23

D24

D25

D26

D27

D28

D29

D30

D31

DSPCK\_30MHZ

C42

0.1UF

0805

DNP

DSP\_BYPASS

BMODE0

BMODE1

NMI1

R169

10K

0805

R176

10K

0805

B16

C15

E12

C16

E14

D15

D16

E15

F13

F15

F12

F16

F14

G15

G13

G12

H12

H15

H13

H16

H14

J15

J13

J16

K14

K15

K13

L15

K12

L16

J12

M15

B12

D9

F3

F1

G1

G4

M10

N10

P11

R9

U48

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

D16

D17

D18

D19

D20

D21

D22

D23

D24

D25

D26

D27

D28

D29

D30

D31

BR

ARDY

RESET

CLKIN

XTAL

BYPASS

BMODE0

BMODE1

NMI0

NMI1

ADSP-BF561SKBCZ

MBGA256

B

B

SDQM0/

SDQM1/

SDQM2/

SDQM3/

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

A24

A25

ABE0

ABE1

ABE2

ABE3

BG

BGH

AOE

ARE

AWE

AMS0

AMS1

AMS2

AMS3

SRAS

SCAS

SWE

SA10

SMS0

SMS1

SMS2

SMS3

SCKE

SCLK0

SCLK1

D13

G11

B15

G10

B14

C14

F11

D7

A6

C6

B5

E6

A5

E5

B4

F6

B3

C4

A3

F5

B2

D4

A2

C3

E11

B13

A14

A15

A13

C12

C7

B8

A8

C8

B7

E7

A7

C10

D10

E10

D11

E9

B9

C9

A10

B10

A11

A12

A2\_S

A3\_S

A4\_S

A5\_S

A6\_S

A7\_S

A8\_S

A9\_S

A10\_S

A11\_S

A12\_S

A13\_S

A14\_S

A15\_S

A16\_S

A17\_S

A18\_S

A19\_S

A20\_S

A21\_S

A22\_S

A23\_S

A24\_S

A25\_S

SCLK0\_S

SCLK1\_S

R188

22

0805

A[25:2]\_S

BG

BGH

AOE

ARE

AWE

AMS0

AMS1

AMS2

AMS3

SCKE

ABE0\_S

ABE1\_S

ABE2\_S

ABE3\_S

SRAS\_S

SCAS\_S

SWE\_S

SA10\_S

SMS0\_S

SMS1\_S

SMS2\_S

SMS3\_S

3.3V

A2\_S

A3\_S

A4\_S

A5\_S

A6\_S

A7\_S

A8\_S

A9\_S

A10\_S

A11\_S

A12\_S

A13\_S

U20

1

REF

6

VDD

4

GND

IDT2305-1DC

SOIC8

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

1

2

3

4

RN4

R1A

R2A

R3A

R4A

10

RNS006

RN5

R1A

R2A

R3A

R4A

10

RNS006

RN7

R1A

R2A

R3A

R4A

10

RNS006

RN11

R1A

R2A

R3A

R4A

10

RNS006

RN10

R1A

R2A

R3A

R4A

10

RNS006

RN9

R1A

R2A

R3A

R4A

10

RNS006

CLKOUT

CLK1

CLK2

CLK3

CLK4

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

8

3

2

5

7

8

7

6

5

8

7

6

5

8

7

6

5

8

7

6

5

8

7

6

5

8

7

6

5

C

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

R187

22

0805

C

R68

22

0805

R67

22

0805

R65

22

0805

DNP

A14\_S

A15\_S

A16\_S

A17\_S

A18\_S

A19\_S

A20\_S

A21\_S

A22\_S

A23\_S

A24\_S

A25\_S

ABE0

ABE1

ABE2

ABE3

SRAS

SCAS

SWE

SA10

SMS0

SMS1

SMS2

SMS3

SCLK0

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

RN12

R1A

R2A

R3A

R4A

10

RNS006

RN6

R1A

R2A

R3A

R4A

10

RNS006

RN8

R1A

R2A

R3A

R4A

10

RNS006

CLK\_OUT\_EXP1

CLK\_OUT\_EXP2

Title

Size

C

Date

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

R1B

R2B

R3B

R4B

8

7

6

5

8

7

6

5

8

7

6

5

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

A24

A25

ANALOG

D

A[25:2]

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

DSP - EXT MEM INTERFACE

Board No.

A0185-2003

11-7-2007\_15:11

Sheet

D

2

of Rev

2.3

14

1

2

3

4

1

2

3

4

3.3V

R239

10K

0805

1

3

5

7

9

11

13

ZP4

2

4

6

8

10

12

14

EMULATOR\_EMU

EMULATOR\_TMS

EMULATOR\_TCK

EMULATOR\_TRST

EMULATOR\_TDI

EMULATOR\_TDO

RESET

DA\_SOFT\_RESET

DSP JTAG HEADER

A

IDC7X2

A

When designing your JTAG interface please refer to the

Engineer to Engineer Note EE-68 which can be found at

http://www.analog.com

All USB interface circuitry is considered proprietary and has

been omitted from this schematic.

GND

3.3V

3V

DA\_EMULATOR\_SELECT

DA\_EMULATOR\_EMU

DA\_EMULATOR\_TMS

DA\_EMULATOR\_TCK

DA\_EMULATOR\_TRST

DA\_EMULATOR\_TDI

DA\_EMULATOR\_TDO

RESET

DA\_SOFT\_RESET

DEBUG\_AGENT

SHGND

SHGND

RSCLK0

RFS0

DR0PRI

DR0SEC

TSCLK0

TFS0

DT0PRI

DT0SEC

RSCLK1

RFS1

DR1PRI

DR1SEC

TSCLK1

TFS1

DT1PRI

DT1SEC

RX

TX

MOSI

MISO

SCK

TMS

TCK

TRST

TDI

TDO

EMU

DA\_GP0

DA\_GP1

DA\_GP2

DA\_GP3

TDO

EMU

R86

4.7K

0805

U48

RSCLK0/PF28

RFS0/PF19

DR0PRI

DR0SEC/PF20

TSCLK0/PF29

TFS0/PF16

DT0PRI/PF18

DT0SEC/PF17

RSCLK1/PF30

RFS1/PF24

DR1PRI

DR1SEC/PF25

TSCLK1/PF31

TFS1/PF21

DTIPRI/PF23

DT1SEC/PF22

RX/PF27

TX/PF26

MOSI

MISO

SCK

TDI

TMS

TCK

TRST

ADSP-BF561SKBCZ

MBGA256

DSP\_VDD\_EXT

U48

VDDEXT1

VDDEXT2

VDDEXT3

VDDEXT4

VDDEXT5

VDDEXT6

VDDEXT7

VDDEXT8

VDDEXT9

VDDEXT10

VDDEXT11

VDDEXT12

VDDEXT13

VDDEXT14

VDDEXT15

VDDEXT16

VDDEXT17

VDDEXT18

VDDEXT19

VDDEXT20

VDDEXT21

VDDEXT22

VDDEXT23

GND1

GND2

GND3

GND4

GND5

GND6

GND7

GND8

GND9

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

ADSP-BF561SKBCZ

MBGA256

P15

R16

L12

P16

N16

L13

M16

N15

P13

N13

M12

T14

R14

P14

R15

T15

T13

R13

N11

R12

M11

R10

T10

T9

P10

B

B

A1

A16

A4

A9

B11

B6

D12

E16

F2

G16

G3

J6

K16

K6

L10

L5

M14

T1

T12

T16

T3

T6

T8

C11

C13

C5

D14

D5

D6

D8

E1

E13

F10

F8

G14

G2

G6

G7

G8

H1

H10

H2

H8

H9

PF15/TMRXCLK

PF14

PF13

PF12

PF11

PF10

PF9

PF8

PF7/SPIS7/TMR7

PF6/SPIS6/TMR6

PF5/SPIS5/TMR5

PF4/SPIS4/TMR4

PF3/SPIS3/TMR3

PF2/SPIS2/TMR2

PF1/SPIS1/TMR1

PF0/SPISS/TMR0

SLEEP

TDO

P8

R8

N8

T7

P7

R7

N6

R6

M7

T5

P6

R5

M6

T4

N5

P4

T11

N9

EMU

R11

DSP\_VDD\_INT

E8

F7

F9

G9

H11

H6

H7

J10

J8

J9

K11

K8

L8

M8

J1

J2

M5

M13

P9

P5

P2

P12

N7

N14

N12

M9

M4

L9

L7

L3

L14

L11

K9

K7

K10

J7

J14

J11

VDDINT1

VDDINT2

VDDINT3

VDDINT4

VDDINT5

VDDINT6

VDDINT7

VDDINT8

VDDINT9

VDDINT10

VDDINT11

VDDINT12

VDDINT13

VDDINT14

VROUT1

VROUT2

NC0

NC1

GND41

GND40

GND39

GND38

GND37

GND36

GND35

GND34

GND33

GND32

GND31

GND30

GND29

GND28

GND27

GND26

GND25

GND24

GND23

GND22

PF15

PF14

PF13

PF12

PF11

PF10

PF9

PF8

PF7

PF6

PF5

PF4

PF3

PF2

SPIS1

SPISS

R90

4.7K

0805

3.3V

SW13

1

1

2

2

DIP2

SWT020

SW13: SPIS1/SPISS Select

TDO

EMU

VROUT

PF15

PF14

PF13

ON

4

3

1

2

3

4

RN1

R1A

R2A

R3A

R4A

10

RNS006

PF1

PF0

R1B

R2B

R3B

R4B

8

7

6

5

C

MOSI

SPISS

SCK

SPIS1

MISO

C

PF[15:0]

AD1836\_RESET

VENC\_RESET

VDEC\_RESET

1

3

5

7

9

11

P5

2

4

6

8

10

12

IDC6X2

SPI

<!-- image -->

D

PROGR. FLAG

PF15

PF14

PF13

PF12

PF11

PF10

PF9

PF8

PF7

PF6

PF5

PF4

PF3

PF2

PF1

PF0

D

FUNCTION

AD1836 CODEC RESET

ADV7179 VIDEO ENCODER RESET

ADV7183A VIDEO DECODER RESET

GENERAL PURPOSE

GENERAL PURPOSE

GENERAL PURPOSE

GENERAL PURPOSE

GENERAL PURPOSE / PUSH BUTTON STATUS INPUT

GENERAL PURPOSE / PUSH BUTTON STATUS INPUT

GENERAL PURPOSE / PUSH BUTTON STATUS INPUT/ UART SIGNAL

GENERAL PURPOSE / PUSH BUTTON STATUS INPUT/ UART SIGNAL

GENERAL PURPOSE / AD1836 LATCH SIGNAL

GENERAL PURPOSE / VIDEO DECODER FIELD

GENERAL PURPOSE / VIDEO DECODER OUTPUT ENABLE

GENERAL PURPOSE / I2C SERIAL DATA/SPISEL1

GENERAL PURPOSE / I2C SERIAL CLOCK/SPISS

1

2

3

4

1

2

3

4

3.3V

PPI0\_D[15:0]

PPI0\_CLK

PPI0\_SYNC1

PPI0\_SYNC2

PPI0\_SYNC3

R162

10K

0805

1

U17

OE

27MHZ

OSC003

OUT

3

A

OSC\_27M

PPI0\_D15

PPI0\_D14

PPI0\_D13

PPI0\_D12

PPI0\_D11

PPI0\_D10

PPI0\_D9

PPI0\_D8

PPI0\_D7

PPI0\_D6

PPI0\_D5

PPI0\_D4

PPI0\_D3

PPI0\_D2

PPI0\_D1

PPI0\_D0

PPI0\_D8

PPI0\_D9

PPI0\_D10

PPI0\_D11

PPI0\_D12

PPI0\_D13

PPI0\_D14

PPI0\_D15

A

R59

33

0805

D2

G5

D1

E3

E2

F4

H3

K3

H4

K1

H5

K2

J4

J3

J5

L1

C2

E4

C1

D3

2

4

6

8

11

13

15

17

1

19

OSC27M

U48

PPI0\_D15/PF47

PPI0\_D14/PF46

PPI0\_D13/PF45

PPI0\_D12/PF44

PPI0\_D11/PF43

PPI0\_D10/PF42

PPI0\_D9/PF41

PPI0\_D8/PF40

PPI0\_D7

PPI0\_D6

PPI0\_D5

PPI0\_D4

PPI0\_D3

PPI0\_D2

PPI0\_D1

PPI0\_D0

PPI0\_CLK

PPI0\_SYN1/TMR8

PPI0\_SYN2/TMR9

PPI0\_SYN3

ADSP-BF561SKBCZ

MBGA256

U30

1A1

1A2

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

3.3V

1Y1

1Y2

1Y3

1Y4

2Y1

2Y2

2Y3

2Y4

18

16

14

12

9

7

5

3

1

6

4

U19

REF

VDD

GND

IDT2305-1DC

SOIC8

PPI1\_D15/PF39

PPI1\_D14/PF38

PPI1\_D13/PF37

PPI1\_D12/PF36

PPI1\_D11/PF35

PPI1\_D10/PF34

PPI1\_D9/PF33

PPI1\_D8/PF32

PPI1\_D7

PPI1\_D6

PPI1\_D5

PPI1\_D4

PPI1\_D3

PPI1\_D2

PPI1\_D1

PPI1\_D0

PPI1\_CLK

PPI1\_SYN1/TMR10

PPI1\_SYN2/TMR11

PPI1\_SYN3

LED12

YELLOW

LED001

R220

270

1206

CLKOUT

CLK1

CLK2

CLK3

8

3

2

5

CLK4

7

M1

K5

M2

N1

L6

N2

M3

P1

R1

R2

P3

T2

N3

R3

N4

R4

B1

K4

L2

L4

PPI1\_D15

PPI1\_D14

PPI1\_D13

PPI1\_D12

PPI1\_D11

PPI1\_D10

PPI1\_D9

PPI1\_D8

PPI1\_D7

PPI1\_D6

PPI1\_D5

PPI1\_D4

PPI1\_D3

PPI1\_D2

PPI1\_D1

PPI1\_D0

LED11

YELLOW

LED001

R219

270

1206

LED10

YELLOW

LED001

R218

270

1206

R166

33

0805

R165

33

0805

R171

33

0805

R172

33

0805

PPI1\_CLK

PPI1\_SYNC1

PPI1\_SYNC2

PPI1\_SYNC3

LED9

YELLOW

LED001

R217

270

1206

B

B

SW5

1

1

2

2

3

3

4

4

DIP4

SWT018

ON

8

7

6

5

LED8

YELLOW

LED001

R216

270

1206

SW5: PPI CLK Routing Select

(Default: 1 = OFF, 2 = ON, 3 = ON, 4 = ON)

1 or 3

2 or 4

PPIxCLK\_SEL0

ON

OFF

X

VDEC\_27MHZ\_CLK

VENC\_27MHZ\_CLK

EXT\_27MHZ\_CLK

PPI0CLK\_SEL0

PPI0CLK\_SEL1

PPI1CLK\_SEL0

PPI1CLK\_SEL1

PPI1\_D8

PPI1\_D9

PPI1\_D10

PPI1\_D11

PPI1\_D12

PPI1\_D13

PPI1\_D14

PPI1\_D15

LED7

YELLOW

LED001

R215

270

1206

PPIxCLK\_SEL1

ON

ON

OFF

EXP\_PPI0\_CLK

PPI\_27MHZ\_CLK

VDEC\_CLKOUT

EXP\_PPI1\_CLK

U13

2

4

6

1A1

1A2

1A3

8

1A4

11

2A1

13

2A2

15

2A3

17

2A4

1

OE1

19

OE2

IDT74FCT3244APY

SSOP20

LED6

YELLOW

LED001

R214

270

1206

1Y1

1Y2

1Y3

1Y4

2Y1

2Y2

2Y3

2Y4

PPIxCLK

PPI\_27MHZ\_CLK

VDEC\_CLKOUT

EXPANSION\_CLK

18

16

14

12

9

7

5

3

LED5

YELLOW

LED001

R213

270

1206

LED20

YELLOW

LED001

R237

270

1206

R174

10K

0805

R175

10K

0805

LED19

YELLOW

LED001

R236

270

1206

C

3.3V

R182

10K

0805

C

R181

10K

0805

LED18

YELLOW

LED001

R235

270

1206

3

6

4

3

6

4

U22

ADG752BRTZ

SOT23-6

U26

ADG752BRTZ

SOT23-6

PPI1\_D[15:0]

LED17

LED16

YELLOW

LED001

R234

270

1206

YELLOW

LED001

R233

270

1206

Title

Size

C

Date

1

1

LED15

YELLOW

LED001

R232

270

1206

U23

ADG752BRTZ

SOT23-6

U25

ADG752BRTZ

SOT23-6

LED14

YELLOW

LED001

R231

270

1206

ANALOG

1

1

LED13

YELLOW

LED001

R230

270

1206

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

DSP - PPI0 AND PPI1

Board No.

A0185-2003

11-7-2007\_15:11

Sheet

3

6

4

3

6

4

D

R66

0

0805

R178

0

0805

D

4

PPI0\_CLK

PPI1\_CLK

Rev

2.3

14

of

1

2

3

4

1

2

3

4

D[31:0]

A[25:2]

ABE3

AMS0

AOE

AWE

Memory Map

START

0x0000 0000

0x2000 0000

A

3.3V

R189

10K

0805

END

0x03FF FFFF

0x207F FFFF

A

R190

10K

0805

R177

10K

0805

A22

FLASH\_WP

FLASH\_RP

BANK

SDRAM Bank 0

ASYNC Memory Bank 0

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

25

24

23

22

21

20

19

18

8

7

6

5

4

3

2

1

48

17

16

9

10

13

26

28

11

47

14

12

FLASH A (8MB)

4M x 16

U27

A0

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

CE

OE

WE

BYTE

WP/VPP

RP

M29W640D

TSOP48

DEVICE

64MB SDRAM

8MB FLASH

VCC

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

RDY

VSS2

VSS1

37

29

31

33

35

38

40

42

44

30

32

34

36

39

41

43

45

15

46

27

3.3V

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

FLASH\_RDY

B

3.3V

B

R183

10K

0805

SA10

SWE

SCAS

SRAS

ABE0

ABE1

ABE2

ABE3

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

A13

A14

A18

A19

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

A13

A14

A18

A19

U32

23

A0

24

A1

25

A2

26

A3

29

A4

30

A5

31

A6

32

A7

33

A8

34

A9

22

A10

35

A11

36

A12\_NC

20

BA0

21

BA1

16

WE

17

CAS

18

RAS

15

DQML

39

DQMH

MT48LC16M16A2TG-75

TSOP54

U33

23

A0

24

A1

25

A2

26

A3

29

A4

30

A5

31

A6

32

A7

33

A8

34

A9

22

A10

35

A11

36

A12\_NC

20

BA0

21

BA1

16

WE

17

CAS

18

RAS

15

DQML

39

DQMH

MT48LC16M16A2TG-75

TSOP54

C

SDRAM 64MB

(256Mb x 2 Chips)

DQ0

DQ1

DQ2

DQ3

DQ4

DQ5

DQ6

DQ7

DQ8

2

4

5

7

8

10

11

13

42

DQ9

44

45

DQ10

47

DQ11

48

DQ12

50

DQ13

51

DQ14

53

DQ15

19

CS

37

CKE

38

CLK

DQ0

DQ1

DQ2

DQ3

DQ4

DQ5

DQ6

DQ7

DQ8

2

4

5

7

8

10

11

13

42

DQ9

44

45

DQ10

47

DQ11

48

DQ12

50

DQ13

51

DQ14

53

DQ15

19

CS

37

CKE

38

CLK

C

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

D16

D17

D18

D19

D20

D21

D22

D23

D24

D25

D26

D27

D28

D29

D30

D31

Title

Size

C

Date SMS0

SCKE

SCLK0

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

MEMORY - FLASH &amp; SDRAM

Board No.

A0185-2003

11-7-2007\_15:11

Sheet

D

5

of Rev

2.3

14

1

2

3

4

1

2

3

4

SCK

MOSI

MISO

R46

10K

3.3V

R45

10K

R47

10K

0805

0805

0805

ADC2 LEFT

ADC2 RIGHT

A

U16

OE

OUT

12.288MHZ

OSC003

DR0PRI

DR0SEC

RFS0

RSCLK0

AD1836\_CLK

PF4

ADC1 LEFT

ADC1 RIGHT

IN2L1

IN2L2

IN2R2

IN2R1

AD1836\_RESET

R158

10K

0805

A

R161

10K

0805

1

AGND

3

C40

1000PF

0805

SW12

1

1

2

2

3

3

4

4

DIP4

SWT018

R61

33

0805

ON

8

7

6

5

C38

1000PF

0805

IN1L+

IN1L-

IN1R+

IN1R- C39

1000PF

0805

ADC1\_LEFT

ADC1\_RIGHT

ADC2\_LEFT

ADC2\_RIGHT

3.3V

R57

10K

0805

47

48

44

43

45

50

51

2

49

16

17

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

3

AD1836\_CLK

AUDIO CODEC

U15

ASDATA1

OUT1L+

ASDATA2

ALRCLK

ABCLK

MCLK

CLATCH

CCLK

CDATA

COUT

IN1L+

IN1L-

IN1R+

IN1R-

IN2L+/CL2/CL2

IN2L-/CL1/CL1

NC/IN2L1/IN2L+

NC/IN2L2/IN2L-

NC/IN2R2/IN2R-

NC/IN2R1/IN2R+

IN2R-/CR1/CR1

IN2R+/CR2/CR2

PD/RST

AD1836AASZ

MQFP52

C133

1000PF

0805

8

9

OUT1L-

OUT1R+

31

OUT1R-

30

6

OUT2L+

7

OUT2L-

OUT2R+

33

OUT2R-

32

4

OUT3L+

5

OUT3L-

OUT3R+

OUT3R-

DSDATA1

DSDATA2

DSDATA3

DLRCLK

35

34

38

41

42

36

DBCLK

37

13

FILTR

12

FILTD

SW10: Audio Loopback

For Test Purposes

Default = All Off

SW10

1

1

2

2

3

3

4

4

5

5

6

6

DIP6

SWT017

ON

12

11

10

9

8

7

B

CT16

10UF

B

AGND

DAC1\_LEFT

DAC1\_RIGHT

DAC2\_LEFT

DAC2\_RIGHT

DAC3\_LEFT

DAC3\_RIGHT

B

DAC3

DAC1

DAC2

OUT (J4)

C124

0.1UF

0805

LEFT (WHITE)

RIGHT (RED)

IN (J5)

OUT1L+

OUT1L- DAC1 LEFT

OUT1R+

OUT1R-

OUT2L+

OUT2L-

OUT2R+

OUT2R-

OUT3L+

OUT3L-

OUT3R+

OUT3R-

DT0PRI

DT0SEC

TFS0

TSCLK0

CT15

DAC1 RIGHT

DAC2 LEFT

DAC2 RIGHT

DAC3 LEFT

DAC3 RIGHT

R159

0

1206

C123

10UF

B

0.1UF

0805

R71

0

1206

ADC1

ADC2

AGND

3

2

AD8606ARZ

U12

1

SOIC8

R43

0

1206

C

OUT1R-

DAC1 RIGHT

OUT1R+

OUT1L-

DAC1 LEFT

OUT1L+

R55

0

1206

C

5

6

R145

11.0K

1206

R30

5.49K

1206

R151

2.74K

1206

R144

11.0K

1206

R27

5.49K

1206

R150

2.74K

1206

AD1836\_VREF

SOIC8

AD8606ARZ

7

U12

R44

0

1206

C96

330PF

0805

C117

680PF

0805

C95

330PF

0805

C116

680PF

0805

Title

Size

C

Date

R18

5.49K

1206

R17

5.49K

1206

R138

3.32K

1206

R29

1.65K

1206

R137

3.32K

1206

R28

1.65K

1206

C7

100PF

1206

6

5

C14

220PF

1206

C6

100PF

1206

2

3

C13

220PF

1206

AGND

ANALOG

R126

604.0

1206

C77

2200PF

1206

R125

604.0

1206

C76

2200PF

1206

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

AUDIO CODEC

Board No.

11-7-2007\_15:11

A0185-2003

D

U5

7

AD8606ARZ

SOIC8

AGND

U5

1

AD8606ARZ

SOIC8

D

CT8

10UF

CAP002

CT7

10UF

CAP002

DAC1\_RIGHT

7

R109

49.9K

1206

DAC1\_LEFT

R108

49.9K

1206

Sheet

6

8

J5

CON024

9

J5

CON024

9

Rev

2.3

14

of

1

2

3

4

1

2

3

4

DAC2 RIGHT

OUT2R+

AD1836\_VREF

OUT2L-

DAC2 LEFT

OUT2L+

OUT2R-

A

A

R146

11.0K

1206

R31

5.49K

1206

R152

2.74K

1206

R147

11.0K

1206

R34

5.49K

1206

R153

2.74K

1206

C97

330PF

0805

C118

680PF

0805

C98

330PF

0805

C119

680PF

0805

R19

5.49K

1206

R20

5.49K

1206

R139

3.32K

1206

R32

1.65K

1206

R140

3.32K

1206

R33

1.65K

1206

C8

100PF

1206

2

3

C15

220PF

1206

C9

100PF

1206

6

5

C16

220PF

1206

U6

1

AD8606ARZ

SOIC8

AGND

U6

7

AD8606ARZ

SOIC8

AGND

R128

604.0

1206

C79

2200PF

1206

R127

604.0

1206

C78

2200PF

1206

B

CT10

10UF

CAP002

CT9

10UF

CAP002

B

DAC2\_RIGHT

R111

49.9K

1206

DAC2\_LEFT

R110

49.9K

1206

5

4

J5

CON024

6

J5

CON024

6

OUT3R-

DAC3 RIGHT

OUT3R+

OUT3L-

DAC3 LEFT

OUT3L+

C

C

R149

11.0K

1206

R38

5.49K

1206

R155

2.74K

1206

R148

11.0K

1206

R35

5.49K

1206

R154

2.74K

1206

C100

330PF

0805

C121

680PF

0805

C99

330PF

0805

C120

680PF

0805

R22

5.49K

1206

R21

5.49K

1206

R142

3.32K

1206

R37

1.65K

1206

R141

3.32K

1206

R36

1.65K

1206

Title

Size

C

Date C17

220PF

1206

C11

100PF

1206

6

5

C18

220PF

1206

C10

100PF

1206

2

3

U7

7

AD8606ARZ

SOIC8

AGND

U7

1

AD8606ARZ

SOIC8

AGND

ANALOG

DAC3\_RIGHT

1

R113

49.9K

1206

DAC3\_LEFT

R112

49.9K

1206

R130

604.0

1206

C81

2200PF

1206

R129

604.0

1206

C80

2200PF

1206

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

AUDIO OUT

Board No.

11-7-2007\_15:11

A0185-2003

D

CT12

10UF

CAP002

CT11

10UF

CAP002

D

Sheet J5

CON024

3

J5

CON024

3

7

of

2

Rev

2.3

14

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

<!-- image -->

A

B

AD1836\_VREF

J4

CON013

6

AGND

J4

CON013

6

AGND

5

4

ADC2\_LEFT

ADC2\_RIGHT

C

FER12

600

1206

FER9

600

1206

C

AGND

CT13

10UF

CAP002

C72

100PF

1206

AGND

AGND

CT14

10UF

CAP002

C61

100PF

1206

AGND

R123

5.76K

1206

R58

5.76K

1206

R164

750.0K

1206

R124

5.76K

1206

R64

5.76K

1206

R173

750.0K

1206

Title

Size

C

Date

2

3

6

5

2

3

6

5

R62

5.76K

1206

C142

120PF

1206

U18

1

AD8606ARZ

SOIC8

R63

5.76K

1206

C144

120PF

1206

U18

7

AD8606ARZ

SOIC8

R69

5.76K

1206

C161

120PF

1206

U24

1

AD8606ARZ

SOIC8

R70

5.76K

1206

C163

120PF

1206

U24

7

AD8606ARZ

SOIC8

ANALOG

D

IN2L2

ADC2 LEFT

IN2L1

IN2R2

ADC2 RIGHT

IN2R1

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

AUDIO IN

Board No.

11-7-2007\_15:11

A0185-2003

D

Sheet

8

of Rev

2.3

14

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

SW11: Video Loopback

For Test Purposes

Default = All Off

VENC\_27MHZ\_CLK

VDEC\_CLKOUT

A

PPI1\_D[15:0]

SJ1

SHORTING

JUMPER

DEFAULT=1&amp;2

JP1

1

2

3

IDC3X1

VENC\_RESET

PF[15:0]

3V\_B

R13

100K

1206

R143

10K

0805

PPI1\_D7

PPI1\_D6

PPI1\_D5

PPI1\_D4

PPI1\_D3

PPI1\_D2

PPI1\_D1

PPI1\_D0

PF1

PF0

R9

100K

1206

5

4

3

39

38

37

36

35

1

20

16

22

21

32

34

33

P7

P6

P5

P4

P3

P2

P1

P0

CLOCK

RESET

ALSB

SDATA

SCLOCK

SCRESET/RTC

TTX

TTXREQ

ADV7179KCPZ

LFCSP40

B

VIDEO ENCODER

U8

VAA1

VAA2

VAA3

VAA4

VAA5

DAC\_A

DAC\_B

DAC\_C

COMP

VREF

RSET

HSYNC

FIELD/VSYNC

BLANK

GND1

GND2

GND3

GND4

GND5

GND6

GND7

GND8

GND9

GND10

B

2

10

18

25

27

29

28

24

23

30

31

13

14

15

6

7

8

9

11

12

17

19

26

40

3V\_B

R133

0

1206

R14

10K

0805

AGND2

R3

150.0

1206

C115

0.1UF

0805

1

2

C12

0.1UF

0805

D1

AD1580BRTZ

SOT23D

R23

1.2K

1206

VENC\_HS

VENC\_VS

L1

0.68UH

0805

R114

75

1206

L8

0.68UH

0805

R135

75

1206

L6

0.68UH

0805

R134

75

1206

C

L5

2.2UH

0805

C92

330PF

0805

AGND2

L9

2.2UH

0805

C94

330PF

0805

AGND2

L7

2.2UH

0805

C93

330PF

0805

AGND2

C

L4

0.68UH

0805

C86

330PF

0805

L2

0.68UH

0805

C82

330PF

0805

L3

0.68UH

0805

C84

330PF

0805

R6

75

1206

R4

75

1206

R5

75

1206

R10

1K

1206

4

3

R115

1K

1206

4

3

R117

1K

1206

Title

Size

C

Date

4

3

U3

U1

U2

R136

1K

1206

A3V

5

2

R116

1K

1206

A3V

5

2

R118

1K

1206

A3V

5

2

1

AD8061ARTZ

SOT23-5

1

AD8061ARTZ

SOT23-5

1

AD8061ARTZ

SOT23-5

ANALOG

8

2

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

VIDEO ENCODER (VIDEO OUT)

Board No.

A0185-2003

11-7-2007\_16:46

Sheet

Composite Video

Component Video

Differential Component Video

S Video

R104

75

1206

R107

75

1206

R105

75

1206

D

D

5

DAC A

CVSB

G

Y

Y

J6

CON024

9

J6

CON024

DAC B

6

VIDEO\_DAC\_C

DAC C

J6

CON024

3

DAC B

CVSB

B

U

DAC C

C

R

V

C

VIDEO\_DAC\_A

DAC A

VIDEO\_DAC\_B

9

of Rev

2.3

14

1

2

3

4

1

2

3

4

(WHITE) OUT

(RED) IN

AVIN1

AVIN4

AVIN5

A

DAC\_C

DAC\_D

DAC\_B

AVIN5

AVIN1

AVIN4

Composite Video

Differential Component Video

S Video

J6

CON024

9

J6

CON024

6

J6

CON024

3

AGND2

A

7

4

1

VIDEO\_AVIN1

VIDEO\_AVIN4

VIDEO\_AVIN5

AVIN1

CVBS

Y

Y

AVIN4

CVBS

V

C

AVIN5

CVBS

U

R99

0

0805

R103

0

0805

R106

0

0805

A3V

A1.8V

R100

75

1206

AGND2

A5V

VDEC\_27MHZ\_CLK

PF[15:0]

VDEC\_RESET

R101

75

1206

C56

0.1UF

0805

AGND2

FER13

600

1206

DNP

FER14

600

1206

FER1

600

1206

DNP

FER2

600

1206

R102

75

1206

CT4

10UF

B

C4

0.1UF

0805

AGND2

C60

0.1UF

0805

C66

0.1UF

0805

C65

0.1UF

0805

CT3

10UF

B

B

C59

0.1UF

0805

C54

0.1UF

0805

AGND2

PVDD\_ADV7183

B

C58

0.1UF

0805

C68

1000PF

0805

CT2

10UF

B

C1

0.1UF

0805

AGND2

C55

0.1UF

0805

R7

10K

0805

CT1

10UF

B

PF1

PF0

R12

10K

0805

C2

0.1UF

0805

C57

0.1UF

0805

C3

0.01UF

0805

R11

10K

0805

TP1

TP2

TP3

C67

1000PF

0805

C73

0.1UF

0805

R131

10K

0805

C74

0.01UF

0805

AGND2

3.3V

R2

10K

0805

29

28

66

67

68

64

36

65

42

41

44

43

46

45

58

57

60

59

62

61

51

52

48

49

54

55

50

38

39

40

47

53

56

63

P15

73

PPI0\_D7

P14

P13

P12

P11

P10

P9

P8

P7

P6

P5

P4

P3

P2

P1

P0

LLC1

LLC2

NC[LLCREF]

ELPF

HS

VS

FIELD

NC[VREF]

NC[HREF]

NC[CLKIN]

NC[AFF]

SFL[HFF]

NC[AEF]

NC[DV]

NC[RD]

OE

NC[GPO3]

NC[GPO2]

NC[GPO1]

NC[GPO0]

DVDD1

DVDD2

DVDD3

DVDDIO1

DVDDIO2

DGND1

DGND2

DGND3

DGND4

DGND5

74

75

76

5

6

7

8

19

20

21

22

23

24

32

33

27

26

25

37

2

1

80

69

70

16

11

12

13

78

77

79

17

18

34

35

30

10

72

4

15

3

9

14

31

71

C

PPI0\_D6

PPI0\_D5

PPI0\_D4

PPI0\_D3

PPI0\_D2

PPI0\_D1

PPI0\_D0

C

VIDEO DECODER

Note: Signal Names in brackets refer to ADV7183KST

U4

XTAL

XTAL1

ALSB

SDA

SCLK

RESET

PWRDN

NC[ISO]

AIN1

AIN7

AIN2

AIN8

AIN3

AIN9

AIN4

AIN10

AIN5

AIN11

AIN6

AIN12

REFOUT

CML

CAPY1

CAPY2

CAPC1

CAPC2

AVDD

PVDD

AGND1

AGND2

AGND3

AGND4

AGND5

NC[AGND6]

ADV7183BKSTZ

LQFP80

PVDD\_ADV7183

C5

0.01UF

0805

3.3V

R24

10K

0805

DVDD\_ADV7183

R39

33

0805

R1

1.5K

0805

FER15

600

1206

FER17

600

1206

DNP

VENC\_HS

VENC\_VS

1.8V

Title

Size

C

Date

1

2

U10

4

SN74LVC1G32

SOT23-5

C64

.082UF

0805

3.3V

PPI0\_D[15:0]

SW2

12

ON

11

10

9

8

7

DIP6

SWT017

SW2: Video Sync Signals and Encoder Enable Select

Defalut = OFF, OFF, OFF, OFF, OFF, ON

Position Function

1-5

6

Connect video sync signals to DSP

ON = PF2 Used to enable or disable

the encoder digital interface

OFF = Encoder digital interface always disabled

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

VIDEO DECODER (VIDEO IN)

Board No.

A0185-2003

11-7-2007\_15:11

Sheet

R41

33

0805

1

1

2

3

4

5

6

2

3

4

5

6

PF3

PF2

D

D

VDEC\_CLKOUT

VDEC\_HS

VDEC\_VS

VDEC\_FIELD

VDEC\_VREF

VDEC\_HREF

PPI1\_SYNC1

PPI0\_SYNC1

PPI0\_SYNC2

PPI1\_SYNC2

PF[15:0]

10

of Rev

2.3

14

1

2

3

4

1

2

3

4

PF5

SW6

SWT013

MOMENTARY

PF6

SW7

SWT013

MOMENTARY

PF7

SW8

SWT013

MOMENTARY

PF8

SW9

SWT013

MOMENTARY

A

A

3.3V

R242

100

0805

R243

100

0805

R244

100

0805

R245

100

0805

3.3V

3.3V

3.3V

R248

10K

0805

CT25

1UF

A

R249

10K

0805

11

CT26

1UF

A

R250

10K

0805

CT27

1UF

A

R251

10K

0805

CT28

1UF

A

3

9

5

U47

74LVC14A

SOIC14

U47

74LVC14A

SOIC14

U47

74LVC14A

SOIC14

U47

74LVC14A

SOIC14

4

10

8

6

R247

0

1206

R223

0

1206

R224

0

1206

R225

0

1206

TFS0

RSCLK0

SW4 PB Enable Switch

Default = ON, ON, ON, ON, OFF, OFF

Position Function

1-4

5,6

Connects the push buttons to the Programmable Flags of the DSP

Useful if using the PFs for another purpose.

OFF, OFF = AD1836A -&gt; TDM Mode

ON, ON = AD1836A -&gt; I2S Mode

B

B

PF[15:0]

SW4

1

1

2

2

3

3

4

4

5

5

6

6

DIP6

SWT017

3.3V

ON

R98

10K

0805

U47

1

74LVC14A

SOIC14

12

PF5

11

10

9

8

7

PF6

PF7

PF8

2

3.3V

R246

10K

0805

U47

13

74LVC14A

SOIC14

RFS0

TSCLK0

12

PF5

PF6

NOTE: Remove R192 when populating R191 and R184

C

R184

0

0805

DNP

R191

0

0805

DNP

RESET

SW1

SWT013

MOMENTARY

DA\_SOFT\_RESET

C159

0.1UF

0805

TX

RX

R192

0

0805

C

3.3V

R229

10K

0805

C158

0.1UF

0805

1

4

5V

U46

MR

PFI

POWER

LED1

GREEN

LED001

R119

680

1206

8

RESET

7

RESET

PFO

5

ADM708SARZ

SOIC8

U21

1

C1+

3

C1-

4

C2+

5

C2-

11

10

T1IN

T2IN

12

R1OUT

V+

2

V-

6

14

T1OUT

7

T2OUT

13

R1IN

9

R2IN

R2OUT

8

ADM3202ARNZ

SOIC16

3.3V

RESET

LED2

RED

LED001

R120

270

1206

3.3V

C147

0.1UF

0805

C148

0.1UF

0805

Title P1

1

2

IDC2X1

6

7

8

9

DB9M

20 Cotton Road

Nashua, NH 03063

RESET

FER21

600

0603

FER19

600

0603

FER20

600

0603

FER18

600

0603

ANALOG

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

RESET, PUSH-BUTTON SWITCHES, UART

Board No.

A0185-2003

11-7-2007\_16:46

Sheet

11

of

Size

C

Date

D

P2

1

2

3

4

5

D

SJ2

SHORTING

JUMPER

DEFAULT=NOT INSTALLED

UART

Rev

2.3

14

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

## EXPANSION INTERFACE (TYPE B)

<!-- image -->

A

B

C

C

PPI1\_D[15:0]

TX

RESET

VDEC\_HS

VDEC\_FIELD

VDEC\_HREF

DSP\_VDD\_EXT

PPI1\_SYNC2

EXT\_27MHZ\_CLK

Title

Size

C

Date PPI1\_D0

PPI1\_D2

PPI1\_D4

PPI1\_D6

PPI1\_D8

PPI1\_D10

PPI1\_D12

PPI1\_D14

5V

J3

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

40

42

44

46

48

50

52

54

56

58

60

62

64

66

68

70

72

74

76

78

80

82

84

86

88

90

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

39

41

43

45

47

49

51

53

55

57

59

61

63

65

67

69

71

73

75

77

79

81

83

85

87

89

CON019

ANALOG

PPI1\_D1

PPI1\_D3

PPI1\_D5

PPI1\_D7

PPI1\_D9

PPI1\_D11

PPI1\_D13

PPI1\_D15

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

EXTENDER CARD CONNECTORS

Board No.

A0185-2003

11-7-2007\_15:11

Sheet

12

3.3V

D

D

RX

EXP\_PPI1\_CLK

CLK\_OUT\_EXP1

EXT\_DSP\_CLK

VDEC\_VS

VDEC\_VREF

PPI1\_SYNC3

PPI1\_SYNC1

BR

BG

BGH

of Rev

2.3

14

1

2

3

4

1

2

3

4

J7

1

2

3

7\_0V\_POWER

CON005

SHGND

3.3V

R52

10K

0805

C43

1000PF

1206

3.3V

C21

1UF

0805

UNREG\_IN

VR3

3

INPUT

C32

1UF

0805

F1

5A

FUS005

C46

1000PF

1206

VR2

7

8

6

IN1

IN2

SD

A

GND

D2

MBRS540T3G

5A

SMC

OUT1

OUT2

OUT3

1

2

3

FB

4

ADP3336ARMZ

MSOP8

UNREG\_IN

CT23

10UF

C

5

GND

1

A

3

FER22

190

FER002

4

1

VR1

INPUT

C122

0.1UF

0805

OUTPUT1

2

OUTPUT2

4

ADP3338AKCZ-33

SOT-223

R48

76.8K

1206

R56

147.0K

1206

GND

1

ADP3339AKCZ-5

SOT-223

3

2

R73

0

1206

CT17

10UF

C

D3

MBRS540T3G

5A

SMC

Current 500mA

1.8V

A1.8V

FER4

600

1206

C24

1UF

0805

OUTPUT1

OUTPUT2

3V\_B

FER16

600

1206

C35

0.1UF

0805

2

4

UNREG\_IN

C180

470PF

1206

DNP

R163

0

1206

CT24

10UF

C

Current 1A

A3V

5V

FER6

600

1206

C29

0.1UF

0805

Current 1.5A

A5V

MH2

B

MH1

MH6

B

MH3

MH5

MH4

SHGND

MH7

MH8

VROUT

TP8

TP5

1

SJ3

JP2

IDC2X1

TP11

R72

24.9K

0603

C153

470PF

0603

R256

24.9K

0603

C258

470PF

0603

R80

80.6K

0603

R255

80.6K

0603

SHORTING

JUMPER

DEFAULT=INSTALLED

2

TP10

TP6

UNREG\_IN

C160

68PF

0603

UNREG\_IN

C257

68PF

0603

3.3V

3

FB

R252

54.9K

0603

C48

0.1UF

0805

TP4

3

PGND

VR5

1

COMP

FB

R89

255.0K

0603

1

2

3

4

PGND

VR6

1

COMP

C169

10UF

1210

GND

2

C260

10UF

1210

GND

2

R83

0

1206

U29

NDS8434A

SO-8

TP9

C

IN

CS

5

4

PGATE

6

ADP1864AUJZ

SOT23-6

IN

5

CS

4

PGATE

6

ADP1864AUJZ

SOT23-6

5

6

7

8

C

FER3

600

1206

FER8

600

1206

R74

0

0603

R253

0.047

1206

R254

0

0603

DSP\_VDD\_EXT

L11

10UH

IND001

D5

ZHCS1000

SOT23-312

1A

SHGND

SHGND

R79

0.027

1206

4

3

U28

4

3

FDC658P

SOT23-6

U49

FDC658P

SOT23-6

CT22

68UF

D

Title

Size

C

Date

1

2

5

6

1

2

5

6

PGND

PGND

1

L10

6.8UH

IND009

D4

SSB43L

DO-214AA

L12

6.8UH

IND009

D8

SSB43L

DO-214AA

JP3

2

3

IDC3X1

SJ4

R257

0

1206

SHORTING

JUMPER

DEFAULT=1&amp;2

M1

M2

RUBBER FOOT

CT29

100UF

C

PGND

DSP\_VDD\_INT

M3

RUBBER FOOT

D

Current 2A

TP12

3.3V

C170

1UF

0603

DNP

PGND

Current 1.5A

TP13

C259

1UF

0603

DNP

M4

RUBBER FOOT

MSC009

MSC009

M5

RUBBER FOOT

MSC009

ANALOG

RUBBER FOOT

MSC009

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

POWER

Board No.

11-7-2007\_16:46

A0185-2003

D

MSC009

CT19

100UF

C

PGND

W1

COPPER

3A

W2

COPPER

2A

DSP\_VDD\_EXT

D7

2A

DO-214AA

DSP\_VDD\_INT

Rev

2.3

14

PGND

Sheet

13

of

1

2

3

4

1

2

3

4

C137

0.01UF

0805

3.3V

C126

0.1UF

0805

27MHZ OSC

U17

3.3V

C134

0.01UF

0805

U15

C101

0.01UF

0805

C189

0.1UF

0805

C140

0.01UF

0805

5V

C19

0.1UF

0805

AD1836

U15

3V\_B

C91

0.1UF

0805

ADV7179

U8

C191

0.1UF

0805

C114

0.01UF

0805

A

C49

0.01UF

0805

C135

0.1UF

0805

IDT2305

U19

C37

0.1UF

0805

A

C174

0.01UF

0805

3.3V

C136

0.01UF

0805

A5V

C131

0.1UF

0805

AGND

U15

C89

0.1UF

0805

3.3V

C202

0.01UF

0805

DSP\_VDD\_INT

C30

0.1UF

0805

C102

0.1UF

0805

C203

0.01UF

0805

SDRAM

U33

C22

0.1UF

0805

C151

0.1UF

0805

C168

0.01UF

0805

C155

0.1UF

0805

C157

0.01UF

0805

M29W640D

U27

A5V

C90

0.1UF

0805

C190

0.01UF

0805

C179

0.1UF

0805

3.3V

C187

0.01UF

0805

C108

0.22UF

0805

AGND

AD8606

U7

C109

0.1UF

0805

C188

0.01UF

0805

C175

0.1UF

0805

C156

0.01UF

0805

A5V

C51

0.1UF

0805

C107

0.22UF

0805

AGND

AD8606

U6

3.3V

C110

0.1UF

0805

C113

0.01UF

0805

C183

0.1UF

0805

C31

10UF

1210

5V

B

C50

10UF

1210

C195

10UF

1210

Expansion Interface

A5V

C162

0.22UF

0805

AGND

AD8606

U24

C192

0.01UF

0805

C184

0.1UF

0805

C47

10UF

1210

C196

0.1UF

0805

A5V

C143

0.22UF

0805

AGND

AD8606

U18

C112

0.01UF

0805

ADV7183

U4

C185

0.01UF

0805

B

3.3V

C173

0.01UF

0805

C197

10UF

1210

A5V

C154

0.01UF

0805

3.3V

C129

0.22UF

0805

AGND

AD8606

U11

DVDD\_ADV7183

C193

C194

0.01UF

0805

C186

0.01UF

0805

SDRAM

U32

0.01UF

0805

C201

0.01UF

0805

C198

0.1UF

0805

C87

0.1UF

0805

C200

0.01UF

0805

C145

0.1UF

0805

A5V

C199

0.1UF

0805

DSP\_VDD\_EXT

C172

C178

0.1UF

0.1UF

0805

0805

ADSP-DM203

U48

C27

0.1UF

0805

Expansion Interface

3.3V

C104

0.22UF

0805

AGND

AD8606

U9

C111

0.1UF

0805

C182

0.01UF

0805

C20

0.1UF

0805

SN74AHC1G08

U10

C88

0.1UF

0805

C152

0.1UF

0805

C28

0.01UF

0805

C176

0.01UF

0805

3.3V

C249

0.01UF

0805

ADM708SAR

U46

C

C138

0.01UF

0805

A3V

C71

0.1UF

0805

AGND2

AD8061

U3

C

C52

0.1UF

0805

C75

0.01UF

0805

3.3V

C141

0.01UF

0805

ADM3202

U21

C164

0.1UF

0805

C139

0.1UF

0805

A3V

C85

0.1UF

0805

AGND2

AD8061

U2

3.3V

C181

0.01UF

0805

IDT74FCT3244APY

U30

C171

0.1UF

0805

C70

0.01UF

0805

Title

Size

C

Date C177

0.1UF

0805

3.3V

C127

0.01UF

0805

IDT74FCT3244APY

U13

C41

0.01UF

0805

C125

0.22UF

0805

AGND

AD8606

U12

C69

0.01UF

0805

C165

0.01UF

0805

ADG752

U25

ANALOG

C166

0.01UF

0805

ADG752

U26

C132

0.1UF

0805

30MHZ OSC

U14

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF561 EZ-KIT LITE

DECOUPLING CAPS

Board No.

A0185-2003

11-7-2007\_15:11

Sheet

3.3V

C167

0.1UF

0805

C256

0.01UF

0805

74LVC14A

U47

A3V

C83

0.1UF

0805

AGND2

AD8061

U1

3.3V

C146

0.01UF

0805

A5V

3.3V

D

A5V

C106

0.22UF

0805

AGND

AD8606

U5

C149

0.01UF

0805

ADG752

U22

3.3V

D

3.3V

C150

0.01UF

0805

ADG752

U23

3.3V

14

of Rev

2.3

14

1

2

3

4

## I INDEX

| Numerics |  |
| - | - |
| 2-wire interface (TWI) mode, 1-15, 1-17, 2-12 | codecs, See AD1836A connectors (J4-5), 2-19 enable switch (SW12), 2-13 interface, See SPORT |
| A A25-2 address bus pins, 2-3 AD1836A audio codecs, 1-15, 2-3, 2-4, 2-12 ADV7179 video encoders video interface, 1-16 clock select jumper (JP1), 2-14 configuration switch (SW2), 2-10 PPI1 interface, 2-6, 2-7 programmable flags, 2-4 reset, 1-16 ADV7183A video decoders video interface, 1-16 clock select switch (SW5), 2-13 configuration switch (SW2), 2-10 PPI0 interface, 2-6, 2-7 programmable flags, 2-4 reset, 1-16 AIN1/4/5 analog video channels, 2-7 | B bill of materials, A-1 BMODE1-0 (boot mode select) pins, 2-12 board design database, 1-17 board schematic (ADSP-BF561), B-1 boot mode select switch (SW3), 2-11 C clock select switch, of PPIs (SW5), 2-13 codecs, See AD1836A configuration, of this EZ-KIT Lite, 1-3 connectors diagram of locations, 2-18 DB9 (UART), xii, 2-8 J1-3 (expansion), 2-8, 2-19 J4-5 (audio), 2-19 |

## Index

| core clock rate, 2-2, 2-14 frequency, 1-14 voltage, 2-2 D DAC A/B/C analog audio channels, 2-7 DB9 (UART) connector, xii, 2-8, 2-20 default configuration, of this EZ-KIT 1-3 DIP switches diagram of locations, 1-3, 2-10 SW10-11 (test), 2-13 SW2 (video config), 1-16, 2-8 SW4 (push button enable), 1-15, 2-12, 2-16 E EBIU address bus (A25-2) pins, 2-3 control signals, 2-3, 2-8 | F features, of this EZ-KIT Lite, xi FIELD (ADV7183A) control signal, 2-4, 2-8, 2-11 FIO0_FLAG_D registers, 1-15 FIO2_DIR register, 1-14 FIO2_FLAG_C/D/S/T registers, 1-14 flag pins, See programmable flags (PFs) flash memory, 2-3 ports (PB47-32), 2-17 frequency, 1-13, 1-14 G general-purpose IO pins, 1-14, 2-4, 2-12, 2-16 GNDsignals, 2-8 H HSYNC signals, 2-6, 2-7 I input clocks, 1-16, 2-2, 2-5, 2-7 installation, of this EZ-KIT Lite, 1-8 CCES, 1-4 interfaces, See video, SPORT0, SPI, expansion internal memory See also SRAM map of the processor, 1-12 internal voltage (VDDINT), 2-14 |
| - | - |
| Lite, |  |
| EBIU_SDBCTL register, 1-13, 1-14 EBIU_SDGCTL register, 1-13, 1-14 |  |
| EBIU_SDRRC register, 1-13, 1-14 evaluation license CCES, 1-10 example programs, 1-18 |  |
| expansion interface, 2-3, |  |
| 2-8, 2-19 |  |
| external bus interface unit, See EBIU external memory |  |
| See also flash memory, SDRAM memory map, 1-11 |  |
| via JTAG, 2-9 |  |
|  | IO |
|  | voltage, |
|  | 2-2 |

| J JTAG connector (ZP4), 2-9, 2-22 emulation port, 2-9 jumpers JP1 (ADV7179 clock select), 2-14 JP2-3 (VDDINT source select), 2-14 P1 (UART loop), 2-15 L LEDs | parallel peripheral interfaces (PPIs), 1-17, 2-5, 2-10, 2-19 See also PPI0, PPI1 PB47-32 flash ports, 2-17 power connector (J7), 2-20 LED (LED1), 2-16 PPI0_D15-8 bits, 1-14, 2-5 PPI0 interface to ADV7183A decoder, 1-16, 2-7 clock select pin, 2-6, 2-7 D15-8 bits, 2-17 |
| - | - |

```
programmable flags (PFs) (continued) PF16-20 (SPORT0), 2-5 PF21-25 (SPORT1), 2-5 PF26-27 (UART), 2-5 PF28-29 (SPORT0 serial clock), 2-5 PF30-31 (SPORT1 serial clock), 2-5 PF39-32 (LED13-20), 2-5 PF47-40 (LED5-12), 1-14, 2-5 PF5-8 (general-purpose IO), 1-14, 2-4, 2-12, 2-16 pull-down resistors, 1-16 pull-up resistors, 2-11 push buttons See also switches by name (SWx), 1-14 diagram of locations, 2-15 enable switch (SW4), 2-12 R RCA jacks, xi, 2-19 Reduced Instruction Set Computing (RISC), ix related documents, xviii reset audio codec, 1-16 LED (LED2), 2-17 processor, 1-13 push buttons switch (SW1), 2-16 USB interface, 2-16 video encoder/decoder, 1-16, 2-4 RFS0 signal, 1-15, 2-12 RS-232 connector (P2), xi, 2-8 RSCLK0 signal, 1-15, 2-12 S schematic, of ADSP-BF561 EZ-KIT Lite, B-1 SDRAM memory connections, 2-3 control registers, 1-12
```

```
SDRAM memory (continued) core MMRs, 1-12 data bank B SRAM, 1-12 data banks A, B SRAM, 1-12 default settings, 1-13 instruction SRAM, 1-12 instruction SRAM/CACHE, 1-12 optimum settings, 1-14 reserved, 1-12 scratch pad SRAM, 1-12 system MMRs, 1-12 serial clock pin (SCL), 1-17, 2-4 data pin (SDAT), 1-17 video data, 2-4 serial peripheral interface (SPI), 2-3, 2-4, 2-14 setup, of this EZ-KIT Lite, 1-4 SMS0 memory select pins, 1-12 SPIS1/SPISS signals, 2-14 SPORT audio interface, 2-3 SPORT0 audio interface, xii, 1-15 connector (P3), 2-21 receive data secondary pin (PF20), 2-5 receive frame sync pin (PF19), 2-5 receive serial clock pin (PF28), 2-5 transmit data primary pin (PF18), 2-5 transmit data secondary pin (PF17), 2-5 transmit frame sync pin (PF16), 2-5 transmit serial clock pin (PF29), 2-5 SPORT1 receive data secondary pin (PF25), 2-5 receive frame sync pin (PF24), 2-5 receive serial clock pin (PF29), 2-5 transmit data primary pin (PF23), 2-5 transmit data secondary pin (PF22), 2-5 transmit frame pin (PF21), 2-5 transmit serial clock pin (PF31), 2-5
```

## Index

| SRAM data bank A, 1-12 startup, of this EZ-KIT Lite, 1-8 CCES, 1-4 SW10-11 (test) DIP switches, 2-13 SW12 (audio enable) switch, 2-13 SW13 (SPIS1/SPISS select) switch, 2-14 SW1 (reset) push button, 2-16 SW2 (video config) DIP switch, 1-16, 2-6, 2-7, 2-8, 2-11 SW3 (boot mode) switch, 2-11 SW4 (push button enable) DIP switch, 1-15, 2-12, 2-16 SW5 (PPI clock select) switch, 1-16, 2-6, 2-13 SW6-9 (general input) push buttons, 1-14, 2-4, 2-12, 2-16 synchronous dynamic random access memory, See SDRAM system architecture, of EZ-KIT Lite, 2-2 clock (SCLK), 1-13 T technical support, xv test DIP switches (SW10-11), 2-13 TFS0 signal, 1-15, 2-12 time-division multiplexed (TDM) mode, 1-15 timers11-8, 2-6 timers7-0, 2-4 TSCLK0 signal, 1-15, 2-12 | USB cable, 1-2 connector (ZJ1, 1-5 debug agent connector (ZJ1), 2-21 interface, 2-9, 2-16, 2-22 monitor LED (ZLED3), 2-17 user LEDs (LED5-12, LED13-20), 2-17 V VDDINT signal, 2-14 very-long instruction word (VLIW), ix video channels, 2-7 configuration switch (SW2), 2-10 connector (J6), 2-20 control signals, 2-7, 2-8 decoders, See ADV7183A encoders, See ADV7179 input (PPI0), 2-7 interface, 1-16 output (PPI1), 2-7 VisualDSP++ environment, 1-8 VROUT pins, 2-14 VSYNC signals, 2-6, 2-7 |
| - | - |
| U |  |
| UART loop jumper (P1), 2-15 port, xii, 2-8 transmit/receive pins (PF26-27), 2-5 universal asynchronous receiver/transmitter, See UART port |  |

## Index