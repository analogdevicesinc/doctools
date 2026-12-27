<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-21160 EZ-KIT Lite ® Evaluation System Manual

Revision 5.0, July 2007 Part Number 82-000513-01

<!-- image -->

## Copyright Information

©2007 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Limited Warranty

The EZ-KIT Lite evaluation system is warranted against defects in materials and workmanship for a period of one year from the date of purchase from Analog Devices or from an authorized dealer.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices icon bar and logo, VisualDSP++, the VisualDSP++ logo, SHARC, SHARC logo, CROSSCORE, the CROSSCORE logo, and EZ-KIT Lite are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-21160 EZ-KIT Lite is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADSP-21160 EZ-KIT Lite has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC amended by 93/68/EEC and therefore carries the ' CE ' mark.

The ADSP-21160 EZ-KIT Lite has been appended to Analog Devices, Inc. Technical Construction File (TCF) referenced ' DSPTOOLS1 ' dated December 21, 1997 and was awarded CE Certification by an appointed European Competent Body as listed below.

Technical Certificate No: Z600ANA1.004

Issued by: Technology International (Europe) Limited 60 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Purpose of This Manual | ................................................................. xii |
| - | - |
| Intended Audience | ......................................................................... xii |
| Manual Contents | .......................................................................... xiii |
| What's New in This Manual | .......................................................... xiii |
| Technical or Customer Support | ...................................................... xiv |
| Supported Processors | ...................................................................... xiv |
| Product Information | ....................................................................... xv |
| MyAnalog.com | .......................................................................... xv |
| Processor Product Information | ................................................... xv |
| Related Documents | .................................................................. xvi |
| Online Technical Documentation | ............................................ xvii |
| Accessing Documentation From VisualDSP++ | .................... xviii |
| Accessing Documentation From Windows .......................... | xviii |
| Accessing Documentation From Web | ................................... xix |
| Printed Manuals | ....................................................................... xix |
| VisualDSP++ Documentation Set | ......................................... xix |
| Hardware Tools Manuals | ...................................................... xix |

Processor Manuals ................................................................. xx

## CONTENTS

| Data Sheets .......................................................................... | xx |
| - | - |
| Notation Conventions ................................................................... | xxi |
| USING ADSP-21160 EZ-KIT LITE |  |
| Package Contents ......................................................................... | 1-2 |
| Default Configuration .................................................................. | 1-3 |
| Installation and Session Startup ..................................................... | 1-5 |
| Evaluation License Restrictions ..................................................... | 1-7 |
| Memory Map ............................................................................... | 1-7 |
| Flag Pins ...................................................................................... | 1-9 |
| Interrupt Pins ............................................................................... | 1-9 |
| Example Programs ...................................................................... | 1-10 |
| Flash Programmer Utility ............................................................ | 1-10 |
| ADSP-21160 EZ-KIT LITE HARDWARE |  |
| System Architecture ...................................................................... | 2-2 |
| External Port ........................................................................... | 2-3 |
| SPORT0 Audio Interface ........................................................ | 2-4 |
| Expansion Interface ................................................................. | 2-4 |
| JTAG Emulation Port ............................................................. | 2-5 |
| Jumper and Switches ..................................................................... | 2-6 |
| Audio Input Selection Jumper (JP1) | ........................................ 2-6 |
| Boot Mode Select Switch (SW1) | .............................................. 2-7 |
| LEDs and Push Buttons ................................................................ | 2-8 |
| Reset LED (LED7) ................................................................. | 2-8 |

## CONTENTS

| Flag LEDs (LED2-4) .............................................................. | 2-9 |
| - | - |
| USB Monitor LED (ZLED3) ................................................... | 2-9 |
| Power LED (LED6) ................................................................. | 2-9 |
| Board Reset Push Button (SW2) ............................................ | 2-10 |
| Interrupt Push Buttons (SW3-5) ........................................... | 2-10 |
| Connectors ................................................................................. | 2-11 |
| Expansion Connectors (P1-3) ................................................ | 2-12 |
| Power Connector (P4) ........................................................... | 2-12 |
| Link Port Connectors (P5 and P6) ......................................... | 2-13 |
| USB Connector (ZJ1) ............................................................ | 2-13 |
| JTAG Connector (ZP4) ......................................................... | 2-14 |
| Audio Connectors (J4 and J5) ................................................ | 2-14 |
| SPORT0 Connector (P11) ..................................................... | 2-15 |
| Specifications .............................................................................. | 2-16 |
| Power Supply ........................................................................ | 2-16 |
| Board Current Measurements ................................................ | 2-16 |
| ADSP-21160 EZ-KIT LITE BILL OF MATERIALS |  |
| ADSP-21160 EZ-KIT LITE SCHEMATIC |  |
| Title Page .................................................................................... | B-1 |
| ADSP-21160 Processor ................................................................ | B-2 |
| Memory ....................................................................................... | B-3 |
| Audio Codec ................................................................................ | B-4 |
| Push Buttons and LEDs ............................................................... | B-5 |

## CONTENTS

| Connectors ................................................................................... | B-6 |
| - | - |
| Power ........................................................................................... | B-7 |
| Bypass Caps .................................................................................. | B-8 |

INDEX

## PREFACE

Thank you for purchasing the ADSP-21160 EZ-KIT Lite ® , Analog Devices, Inc. evaluation system for SHARC ®  digital signal processors (DSPs).

SHARC processors are based on a 32-bit super Harvard architecture that includes a unique memory architecture comprised of two large on-chip, dual-ported SRAM blocks coupled with a sophisticated IO processor, which gives a SHARC processor the bandwidth for sustained high-speed computations. SHARC processors represent today's de facto standard for floating-point processor targeted for premium audio applications.

The evaluation system is designed to be used in conjunction with the VisualDSP++ ®  development environment to test the capabilities of ADSP-21160 SHARC processors. The VisualDSP++ development environment gives you the ability to perform advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and ADSP-21160 assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

Access to the ADSP-21160 processor from a personal computer (PC) is achieved through a USB port or an optional JTAG emulator. The USB interface provides unrestricted access to the ADSP-21160 processor and the evaluation board peripherals. Analog Devices JTAG emulators offer faster communication between the host PC and target hardware. Analog Devices carries a wide range of in-circuit emulation products. To learn more about Analog Devices emulators and processor development tools, go to http://www.analog.com/dsp/tools/ .

The ADSP-21160 EZ-KIT Lite provides example programs to demonstrate the capabilities of the evaluation board.

<!-- image -->

L

The ADSP-21160 EZ-KIT Lite installation is part of the VisualDSP++ installation. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for the first 90 days. For details about evaluation license restrictions after the 90 days, refer to 'Evaluation License Restrictions' on page 1-7.

ADSP-21160 EZ-KIT Lite provides example programs to demonstrate the capabilities of the evaluation board.

The board features:

- Analog Devices ADSP-21160 processor
- ADSP-21160M processor:
- D 2.5V core voltage
- D 80 MHz core clock speed
- Switch-configurable boot mode
- Analog Devices AD1881A 48 kHz AC'97 SoundMAX ®  codec
- D Jumper selectable line-in or mic-in 3.5 mm stereo jack
- D Line-out 3.5 mm stereo jack
- USB debugging interface

- SBSRAM
- D 512 Kb (64K x 32-bits x 2-chips)
- Flash memory
- D 512 Kb (512K x 8-bits)
- Interface connectors
- D 14-pin emulator connector for JTAG interface
- D SPORT0 connectors
- D Two link port connectors
- D Expansion interface connectors (not populated)
- General-purpose IO
- D 3 push buttons connected to processor IRQs
- D 3 LEDs connected to processor flags

The EZ-KIT Lite board has two types of external memory: flash memory and SBSRAM. The flash memory can store user-specified boot code. By configuring the boot mode switch ( SW1 ) and programming the flash memory, the board can run as a stand-alone unit. For information about the external memory, see 'Memory Map' on page 1-7.

SPORT0 is interfaced to an audio codec, facilitating development of audio signal processing applications. SPORT0 also connects to an off-board connector for communication with other serial devices. For information about SPORT0 , see 'SPORT0 Audio Interface' on page 2-4.

Additionally, the EZ-KIT Lite board provides access to most of the processor's peripheral ports on populated expansion interface connectors. For information about the expansion interface, see 'External Port' on page 2-3.

## Purpose of This Manual

The ADSP-21160 EZ-KIT Lite Evaluation System Manual provides instructions for installing the product hardware (board) and describes the operation and configuration of the board components. The product software installation is detailed in the VisualDSP++ Installation Quick Reference Card . The manual provides guidelines for running your own code on the ADSP-21160 EZ-KIT Lite. Finally, a schematic and a bill of materials are provided as a reference for future designs.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture and instruction set. Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts (such as the ADSP-21160 SHARC Processor Hardware Reference and ADSP-21160 SHARC Processor Instruction Set Reference ) that describe your target architecture.

Programmers who are unfamiliar with VisualDSP++ should refer to the VisualDSP++ online Help and user's or getting started guides. For the locations of these documents, see 'Related Documents' on page -xvi.

## Manual Contents

The manual consists of:

- Chapter 1, 'Using ADSP-21160 EZ-KIT Lite' on page 1-1 Provides information on the EZ-KIT Lite from a programmer's perspective and provides a simplified memory map.
- Chapter 2, 'ADSP-21160 EZ-KIT Lite Hardware' on page 2-1 Provides information on the hardware aspects of the evaluation system.
- Appendix A, 'ADSP-21160 EZ-KIT Lite Bill Of Materials' on page A-1 Provides a list of components used to manufacture the EZ-KIT Lite board.
- Appendix B, 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1 Provides the resources to allow EZ-KIT Lite board-level debugging or to use as a reference design.

<!-- image -->

Appendix B now is part of the online Help. The PDF version of the ADSP-21160 EZ-KIT Lite Evaluation System Manual is located in the Docs\EZ-KIT Lite Manuals folder on the installation CD. Alternatively, the book can be found at the Analog Devices Web site, www.analog.com/processors .

## What's New in This Manual

This edition of the ADSP-21160 EZ-KIT Lite Evaluation System Manual documents ADSP-21160 EZ-KIT Lite compliance with the RoHS and WEEE directives.

## Technical or Customer Support

You can reach Analog Devices, Inc. Customer Support in the following ways:

- Visit the Embedded Processing and DSP products Web site at http://www.analog.com/processors/technicalSupport
- [E-mail tools questions to processor.tools.support@analog.com](mailto:processor.china@analog.com)
- E-mail processor questions to processor.support@analog.com (World wide support) processor.europe@analog.com (Europe support) processor.china@analog.com (China support)
- Phone questions to 1-800-ANALOGD
- Contact your Analog Devices, Inc. local sales office or authorized distributor
- Send questions by mail to:

```
Analog Devices, Inc. One Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA
```

## Supported Processors

This EZ-KIT Lite evaluation system supports Analog Devices ADSP-21160 SHARC processors.

## Product Information

You can obtain product information from the Analog Devices Web site, from the product CD-ROM, or from printed publications (manuals).

Analog Devices is online at www.analog.com . Our Web site provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

## MyAnalog.com

MyAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information on products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. You can also choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests. MyAnalog.com provides access to books, application notes, data sheets, code examples, and more.

## Registration:

Visit www.analog.com to sign up. Click Register to use MyAnalog.com. Registration takes about five minutes and serves as means for you to select the information you want to receive.

If you are already a registered user, just log on. Your user name is your email address.

## Processor Product Information

For information on embedded processors and DSPs, visit our Web site at www.analog.com/processors , which provides access to technical publications, data sheets, application notes, product overviews, and product announcements.

## Product Information

You may also obtain additional information about Analog Devices and its products in any of the following ways.

- E-mail questions or requests for information to processor.support@analog.com (World wide support) processor.europe@analog.com (Europe support) processor.china@analog.com (China support)
- Fax questions or requests for information to 1-781-461-3010 (North America) +49-89-76903-157 (Europe)

## Related Documents

For information on product related development software, see the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| ADSP-21160M SHARC DSP Data Sheet ADSP-21160N DSP Microcomputer Data Sheet | General functional description, pinout, and timing |
| ADSP-21160 SHARC Processor Hardware Refer- ence | Description of internal processor architecture, registers, and all peripheral functions |
| ADSP-21160 SHARC Processor Instruction Set Reference | Description of all allowed processor assembly instructions |

Table 2. Related VisualDSP++ Publications

| Title | Description |
| - | - |
| VisualDSP++ User's Guide | Description of VisualDSP++ features and usage |
| VisualDSP++ Assembler and Preprocessor Man- ual | Description of the assembler function and commands |
| VisualDSP++ C/C++ Complier Manual for SHARC Processors | Description of the complier function and com- mands for SHARC processors |

Table 2. Related VisualDSP++ Publications (Cont'd)

| Title | Description |
| - | - |
| VisualDSP++ Run-Time Library Manual for SHARC Processors | Description of the run-time library functions for SHARC processors |
| VisualDSP++ Linker and Utilities Manual | Description of the linker function and com- mands |
| VisualDSP++ Loader and Utilities Manual | Description of the loader function and com- mands |

<!-- image -->

L

If you plan to use the EZ-KIT Lite board in conjunction with a JTAG emulator, also refer to the documentation that accompanies the emulator.

All documentation is available online. Most documentation is available in printed form.

Visit the Technical Library Web site to access all processor and tools manuals and data sheets:

http://www.analog.com/processors/technicalSupport/technicalLibrary/ .

## Online Technical Documentation

Online documentation comprises the VisualDSP++ Help system, software tools manuals, hardware tools manuals, processor manuals, the Dinkum Abridged C++ library, and Flexible License Manager (FlexLM) network license manager software documentation. You can easily search across the entire VisualDSP++ documentation set for any topic of interest. For easy printing, supplementary .pdf files of most manuals are provided in the Docs folder on the VisualDSP++ installation CD.

Each documentation file type is described as follows.

| File | Description |
| - | - |
| .chm | Help system files and manuals in Help format |
| .htm or .html | Dinkum Abridged C++ library and FlexLM network license manager software doc- umentation. Viewing and printing the .html files requires a browser, such as Internet Explorer 6.0 (or higher). |
| .pdf | VisualDSP++ and processor manuals in Portable Documentation Format (PDF). Viewing and printing the .pdf files requires a PDF reader, such as Adobe Acrobat Reader (4.0 or higher). |

If documentation is not installed on your system as part of the software installation, you can add it from the VisualDSP++ CD at any time by running the Tools installation. Access the online documentation from the VisualDSP++ environment, Windows ®  Explorer, or the Analog Devices Web site.

## Accessing Documentation From VisualDSP++

To view VisualDSP++ Help, click on the Help menu item or go to the Windows task bar and navigate to the VisualDSP++ documentation via the Start menu.

To view ADSP-21160 EZ-KIT Lite Help, which is part of the VisualDSP++ Help system, use the Contents or Search tab of the Help window.

## Accessing Documentation From Windows

In addition to any shortcuts you may have constructed, there are many ways to open VisualDSP++ online Help or the supplementary documentation from Windows.

Help system files ( .chm ) are located in the Help folder, and .pdf files are located in the Docs folder of your VisualDSP++ installation CD-ROM. The Docs folder also contains the Dinkum Abridged C++ library and the FlexLM network license manager software documentation.

Your software installation kit includes online Help as part of the Windows ®  interface. These help files provide information about VisualDSP++ and the ADSP-21160 EZ-KIT Lite evaluation system.

## Accessing Documentation From Web

Download manuals at the following Web site:

http://www.analog.com/processors/technicalSupport/technicalLibrary/ .

Select a processor family and book title. Download archive ( .zip ) files, one for each manual. Use any archive management software, such as WinZip, to decompress downloaded files.

## Printed Manuals

For general questions regarding literature ordering, call the Literature Center at 1-800-ANALOGD ( 1-800-262-5643 ) and follow the prompts.

## VisualDSP++ Documentation Set

To purchase VisualDSP++ manuals, call 1-603-883-2430 . The manuals may be purchased only as a kit.

If you do not have an account with Analog Devices, you are referred to Analog Devices distributors. For information on our distributors, log onto http://www.analog.com/salesdir/continent.asp .

## Hardware Tools Manuals

To purchase EZ-KIT Lite and in-circuit emulator (ICE) manuals, call 1-603-883-2430 . The manuals may be ordered by title or by product number located on the back cover of each manual.

## Processor Manuals

Hardware reference and instruction set reference manuals may be ordered through the Literature Center at 1-800-ANALOGD ( 1-800-262-5643 ), or downloaded from the Analog Devices Web site. Manuals may be ordered by title or by product number located on the back cover of each manual.

## Data Sheets

All data sheets (preliminary and production) may be downloaded from the Analog Devices Web site. Only production (final) data sheets (Rev. 0, A, B, C, and so on) can be obtained from the Literature Center at 1-800-ANALOGD ( 1-800-262-5643 ); they also can be downloaded from the Web site.

To have a data sheet faxed to you, call the Analog Devices Faxback System at 1-800-446-6212 . Follow the prompts and a list of data sheet code numbers will be faxed to you. If the data sheet you want is not listed, check for it on the Web site.

## Notation Conventions

Text conventions used in this manual are identified and described as follows.

<!-- image -->

<!-- image -->

<!-- image -->

| Example | Description |
| - | - |
| Close command ( File menu) | Titles in reference sections indicate the location of an item within the VisualDSP++ environment's menu system (for example, the Close command appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delimited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |
| . SECTION | Commands, directives, keywords, and feature names are in text with letter gothic font. |
| filename | Non-keyword placeholders appear in text with italic style format. |
| L | Note: For correct operation, ... A Note provides supplementary information on a related topic. In the online version of this book, the word Note appears instead of this symbol. |
| a | Caution: Incorrect device operation may result if ... Caution: Device damage may result if ... A Caution identifies conditions or inappropriate usage of the product that could lead to undesirable results or product damage. In the online version of this book, the word Caution appears instead of this symbol. |
| [ | Warning: Injury to device users may result if ... A Warning identifies conditions or inappropriate usage of the product that could lead to conditions that are potentially hazardous for the devices users. In the online version of this book, the word Warning appears instead of this symbol. |

## Notation Conventions

<!-- image -->

L

Additional conventions, which apply only to specific chapters, may appear throughout this document.

## 1 USING ADSP-21160 EZ-KIT LITE

This chapter provides specific information to assist you with development of programs for the ADSP-21160 EZ-KIT Lite evaluation system.

The information appears in the following sections.

- 'Package Contents' on page 1-2 Lists the items contained in the EZ-KIT Lite package.
- 'Default Configuration' on page 1-3 Shows the default configuration of the ADSP-21160 EZ-KIT Lite.
- 'Installation and Session Startup' on page 1-5 Instructs how to start a new or open an existing EZ-KIT Lite session using VisualDSP++.
- 'Evaluation License Restrictions' on page 1-7 Describes the restrictions of the VisualDSP++ license shipped with the EZ-KIT Lite.
- 'Memory Map' on page 1-7 Defines the memory map of the EZ-KIT Lite board.
- 'Flag Pins' on page 1-9 Describes the flag pins of the EZ-KIT Lite board.
- 'Interrupt Pins' on page 1-9 Describes the interrupt pins of the EZ-KIT Lite board.

## Package Contents

- 'Example Programs' on page 1-10 Provides information about example programs included in the ADSP-21160 EZ-KIT Lite.
- 'Flash Programmer Utility' on page 1-10 Provides information on the Flash Programmer utility included with the EZ-KIT Lite software.

For information on the graphical user interface, including the boot loading, target options, and other facilities of the EZ-KIT Lite system, refer to the online Help.

For detailed information on how to program the ADSP-21160 SHARC processor, refer to the documents referenced in 'Related Documents' on page xvi.

## Package Contents

Your ADSP-21160 EZ-KIT Lite evaluation system package contains the following items.

- ADSP-21160M EZ-KIT Lite board
- VisualDSP++ Installation Quick Reference Card
- CD containing:
- D VisualDSP++ software
- D ADSP-21160 EZ-KIT Lite debug software
- D USB driver files
- D Example programs
- D ADSP-21160 EZ-KIT Lite Evaluation System Manual (this document)

- Universal 7V DC power supply
- USB 2.0 cable

If any item is missing, contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc.

## Default Configuration

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

The ADSP-21160 EZ-KIT Lite board is designed to run outside your personal computer as a stand-alone unit. You do not have to open your computer case.

To connect the EZ-KIT Lite board:

1. Remove the EZ-KIT Lite board from the package. Be careful when handling the board to avoid the discharge of static electricity, which may damage some components.
2. Figure 1-1 shows the default jumper and switches settings, connector locations, and LEDs used in installation. Confirm that your board is set up in the default configuration before moving to the next step.

Figure 1-1. EZ-KIT Lite Hardware Setup

<!-- image -->

3. Plug the provided power supply into P4 on the EZ-KIT Lite board. Visually verify that the green power LED ( LED6 ) is on. Also verify that the red reset LED ( LED7 ) goes on for a moment and then goes off, and, finally, LED2 through LED4 are sequentially blinking.
4. Connect one end of the USB cable to an available full speed USB port on your PC and the other end to ZJ1 on the ADSP-21160 EZ-KIT Lite board.

## Installation and Session Startup

<!-- image -->

L

For correct operation, install the software and hardware in the order presented in the VisualDSP++ Installation Quick Reference Card .

1. Verify that the yellow USB monitor LED ( ZLED3 , located near the USB connector) is lit. This signifies that the board is communicating properly with the host PC and is ready to run VisualDSP++.
2. If you are running VisualDSP++ for the first time, navigate to the VisualDSP++ environment via the Start -&gt; Programs menu. The main window appears. Note that VisualDSP++ does not connect to any session. Skip the rest of this step to step 3.

If you have run VisualDSP++ previously, the last opened session appears on the screen. You can override the default behavior and force VisualDSP++ to start a new session by pressing and holding down the Ctrl key while starting VisualDSP++. Do not release the Ctrl key until the Session Wizard appears on the screen. Go to step 4.

3. To connect to a new EZ-KIT Lite session, start Session Wizard by selecting one of the following.
- From the Session menu, New Session .
- From the Session menu, Session List . Then click New Session from the Session List dialog box.
- From the Session menu, Connect to Target .
4. The Select Processor page of the wizard appears on the screen. Ensure SHARC is selected in Processor family . In Choose a target processor , select ADSP-21160 . Click Next .
5. The Select Connection Type page of the wizard appears on the screen. Select EZ-KIT Lite and click Next .

6. The Select Platform page of the wizard appears on the screen. Ensure that the selected platform is ADSP-21160 EZ-KIT Lite via Debug Agent . Specify your own Session name for your session or accept the default name.

The session name can be a string of any length; although, the box displays approximately 32 characters. The session name can include space characters. If you do not specify a session name, VisualDSP++ creates a session name by combining the name of the selected platform with the selected processor. The only way to change a session name later is to delete the session and to open a new session.

Click Next .

7. The Finish page of the wizard appears on the screen. The page displays your selections. Check the selections. If you are not satisfied, click Back to make changes; otherwise, click Finish . VisualDSP++ creates the new session and connects to the EZ-KIT Lite. Once connected, the main window's title is changed to include the session name set in step 6.

<!-- image -->

L

To disconnect from a session, click the disconnect button or select Session -&gt; Disconnect from Target .

<!-- image -->

To delete a session, select Session -&gt; Session List . Select the session name from the list and click Delete . Click OK .

## Evaluation License Restrictions

The ADSP-21160 EZ-KIT Lite installation is part of the VisualDSP++ installation. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for the first 90 days. Once the initial unrestricted 90-day evaluation license expires:

- VisualDSP++ allows a connection to the ADSP-21160 EZ-KIT Lite via the USB Debug Agent interface only. Connections to simulators and emulation products are no longer allowed.
- The linker restricts a user's program to 21K words of internal memory for code space with no restrictions for data space.

<!-- image -->

The EZ-KIT Lite hardware must be connected and powered up to use VisualDSP++ with a valid temporary or permanent license.

Refer to the VisualDSP++ Installation Quick Reference Card for details.

## Memory Map

The ADSP-21160 processors includes internal SRAM for instruction storage or data storage. The configuration of internal SRAM is detailed in the ADSP-21160 SHARC Processor Hardware Reference .

The external port (EP) of the ADSP-21160 processor connects to the flash memory and SBSRAM. ADSP-21160 EZ-KIT Lite board contains 512 Kb x 8-bits of external flash memory. The flash memory connects to the processors's ~MS0 and ~BMS memory select pins.

SBSRAM is 512 Kb (64K x 32-bit x 2-chips). The SBSRAM memory connects to the ~MS1 memory select pin. This memory is flow-through SBSRAM, capable of burst reads and writes. For information on how to set up burst moves, refer to the ADSP-21160 SHARC Processor Hardware Reference .

## Memory Map

The memory map in Table 1-1 is dependant on the value of the MSIZE bits in the SYSCON register. The memory maps shows MSIZE set to 1100b .

Table 1-1. EZ-KIT Lite Evaluation Board Memory Map

|  | Start Address | End Address | Content |
| - | - | - | - |
| Internal memory | 0x0000 0000 | 0x0000 FFFF | IOP registers |
| Internal memory | 0x0002 0000 | 0x0003 FFFF | Long word addressing |
| Internal memory | 0x0004 0000 | 0x0007 FFFF | Normal word addressing |
| Internal memory | 0x0008 0000 | 0x000F FFFF | Short word addressing |
|  | 0x0010 0000 | 0x001F FFFF | ID = 001 (internal memory) |
|  | 0x0020 0000 | 0x002F FFFF | ID = 010 (internal memory) |
|  | 0x0030 0000 | 0x003F FFFF | ID = 011 (internal memory) |
|  | 0x0040 0000 | 0x004F FFFF | ID = 100 (internal memory) |
|  | 0x0050 0000 | 0x005F FFFF | ID = 101 (internal memory) |
|  | 0x0060 0000 | 0x006F FFFF | ID = 110 (internal memory) |
|  | 0x0070 0000 | 0x007F FFFF | ID = 111 (internal memory) |
|  | 0x0080 0000 | 0x0087 FFFF | ~MSO and ~BMS (flash memory 1 ) |
|  | 0x0280 0000 | 0x0281 FFFF | ~MS1 (SBRAM) |
|  | All other locations | All other locations | Not used |

## Flag Pins

The ADSP-21160 processor holds four general-purpose programmable flag pins. The flag pins can be used as inputs or output depending on how they are configured in the MODE2 system register. The state of a flag can be written to and read from the FLAGS system registers. When the flag pins are input, their current state can be found by reading the FLAGS system register. Flag pins set as outputs are driven to the value written to the FLAGS system register.

The locations of the signals can be found in 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1. The flag pins are summarized in Table 1-2. For more information on flags, refer to the ADSP-21160 SHARC Processor Hardware Reference

Table 1-2. Flag Pin Summary

| Flag 1 Pin | Connects To | Description |
| - | - | - |
| FLAG0 | LED3 | FLAG2-0 connect to the LEDs. These can be used, for example, to light a LED when a rou- tine completes. |
| FLAG1 | LED2 | FLAG2-0 connect to the LEDs. These can be used, for example, to light a LED when a rou- tine completes. |
| FLAG2 | LED1 | FLAG2-0 connect to the LEDs. These can be used, for example, to light a LED when a rou- tine completes. |
| FLAG3 | AD1881A RESET | FLAG3 connects directly to the reset pin of the AD1881A audio codec. To reset the AD1881A, drive this signal low. |

1 FLAG3-0 are available on connector P2 .

## Interrupt Pins

The ADSP-21160 processor holds three interrupt request ( ~IRQ ) pins that let you interact with the running program. The ~IRQ pins can be used only as inputs. To use the pins, enable the specific IRQ, as well as enable the global interrupts. You also need to write a special interrupt service routine to handle the interrupts when they occur.

The signal locations can be found in 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1. The interrupt pins are summarized in Table 1-3. For more information on configuring the ~IRQ pins, see the ADSP-21160 SHARC Processor Hardware Reference .

Table 1-3. Interrupt Pin Summary

| Interrupt 1 | Connects To | Description |
| - | - | - |
| IRQ0 | SW3 | IRQ2-0 connect to the push buttons and supply feedback for program execution. For instance, you can write your code to trigger a flag when a rou- tine is complete. |
| IRQ1 | SW4 | IRQ2-0 connect to the push buttons and supply feedback for program execution. For instance, you can write your code to trigger a flag when a rou- tine is complete. |
| IRQ2 | SW5 | IRQ2-0 connect to the push buttons and supply feedback for program execution. For instance, you can write your code to trigger a flag when a rou- tine is complete. |

1 IRQ2-0 are available on connector P2 .

## Example Programs

Example programs are provided with the ADSP-21160 EZ-KIT Lite to demonstrate various capabilities of the evaluation board. These programs are installed with the EZ-KIT Lite software and can be found in the …\211xx\Examples\ADSP-21160 EZ-KIT Lite subdirectory of the VisualDSP++ installation directory. Please refer to the readme file provided with each example for more information.

## Flash Programmer Utility

The ADSP-21160 EZ-KIT Lite evaluation system includes a Flash Programmer utility. The utility allows you to program the flash memory on the EZ-KIT Lite. The Flash Programmer is installed with VisualDSP++. Once the utility is installed, it is accessible from the Tools pull-down menu.

For more information on the Flash Programmer utility, go to online Help.

## 2 ADSP-21160 EZ-KIT LITE HARDWARE

This chapter describes the hardware design of the ADSP-21160 EZ-KIT Lite board. The following topics are covered.

- 'System Architecture' on page 2-2 Describes the configuration of the ADSP-21160 EZ-KIT Lite board and explains how the board components interface with the processor.
- 'Jumper and Switches' on page 2-6 Shows the location and describes the function of the on-board jumper and DIP switch.
- 'LEDs and Push Buttons' on page 2-8 Shows the location and describes the function of the LEDs and push buttons.
- 'Connectors' on page 2-11 Shows the location and gives the part number for the on-board connectors. Also, the manufacturer and part number information is given for the mating parts.
- 'Specifications' on page 2-16 Provides the board's measurements and power supply specifications.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Lite board.

Figure 2-1. System Architecture Block Diagram

<!-- image -->

The ADSP-21160M processor's core voltage is 2.5V. The voltage of the processors' peripheral interface is 3.3V.

The core frequency of the processor is configured by multiplying the external oscillator by 2x. The EZ-KIT Lite board ships with a 40 MHz external oscillator.

The EZ-KIT Lite board can be configured to boot in all possible ADSP-21160 processor boot modes. The default boot mode is from the external 8-bit flash memory. For information about configuring the boot, see 'Boot Mode Select Switch (SW1)' on page 2-7.

## External Port

The external port (EP) of the processor connects to a 512 Kb (64K x 32-bits x 2-chips) SBSRAM. The SBSRAM connects to the memory select pin ( ~MS1 ), providing a 64-bit memory interface.

The EP also connects to a 512 Kb (512K x 8-bits) flash memory. The flash memory connects to both the ~BMS and ~MS0 memory select pins. The connection allows the processor to boot from the flash memory using ~BMS and program it using ~MS0 .

All of the address, data, and control signals are available externally via the expansion connectors ( P1-3 ). The pinout of these connectors can be found in 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1.

## SPORT0 Audio Interface

SPORT0 connects to the AD1881A SoundMAX codec ( U13 ). Two 3.5 mm stereo jacks ( J4 and J5 ) allow audio to be input and output. You can supply an audio input to the codec microphone input channel ( MIC1 ) or to the stereo input channel ( LINE\_IN ). The jumper settings of JP1 determine the codec channel driven by the input jack ( J4 ). For information about configuring JP1 , see 'Audio Input Selection Jumper (JP1)' on page 2-6.

SPORT0 is also routed to an off-board connector ( P11 ). When using the off-board connector, the codec must be held in reset not to drive any of the SPORT0 signals. The codec can be held in reset by driving FLAG3 low ( 0 ). The processor must drive FLAG3 high ( 1 ) to start the codec.

<!-- image -->

The TCLK0 and RCLK0 pins are shorted together using R19 and R20 .

## Expansion Interface

The expansion interface consists of three unpopulated connectors. Table 2-1 shows the interfaces each connector provides. For the exact pinout of these connectors, refer to 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1. Analog Devices does not populate these connectors or provide any additional support for the interface. The mechanical dimensions of the connectors can be found in 'Board Current Measurements' on page 2-16.

Table 2-1. Expansion Interface Connectors

| Connector | Interfaces |
| - | - |
| P1 | 5V, GND , ADDRESS31-0 , DATA47-0 |
| P2 | 3.3V, GND , FLAG3-0 , SPORT1 , ~IRQ2-0 , TIMEXP |
| P3 | GND , RESET , LINKPORT2 , memory control signals, D63-8 |

Limits to the current and to the interface speed must be taken into consideration when using the expansion interface. The maximum current limit is dependent on the capabilities of the regulator. Additional circuitry can also add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

[

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## JTAG Emulation Port

The JTAG emulation port allows an emulator to access the processor's internal and external memory, as well as the special function registers, through a 14-pin interface. When an emulator connects to the board at ZP4 , the USB debugging interface is disabled.

For a detailed description of the interface's connectors, see EE-68 published on the Analog Devices Web site (go to http://www.analog.com and search for EE-68). For more information, see 'JTAG Connector (ZP4)' on page 2-14. For more information about available emulators, contact Analog Devices as described in 'Product Information'.

## Jumper and Switches

This section describes the jumper and DIP switch functions. Figure 2-2 shows the jumper and switch locations.

Figure 2-2. Jumper and Switch Locations

<!-- image -->

## Audio Input Selection Jumper (JP1)

The audio input jack ( J4 ) can connect to the MIC1 or LINE\_IN input channel of the AD1881A codec ( U13 ). When the JP1 jumper connects pins 1 and 3 and pins 2 and 4, J4 connects to the mono MIC1 channel. When the jumper connects pins 3 and 5 and pins 4 and 6, J4 connects to the stereo LINE\_IN channel of the AD1881A codec. The jumper settings are illustrated in Table 2-2. (The labels MIC and LINE appear on the board as a reference.)

Table 2-2. Audio Input Jumper Settings (JP1)

<!-- image -->

## Boot Mode Select Switch (SW1)

The boot mode select switch ( SW1 ) determines how the ADSP-21160 processor boots. Table 2-3 shows the switch settings for the available boot modes.

Table 2-3. Boot Mode Select Switch (SW1) Settings

| ~BMS Pin 1 | LBOOT Pins 2 | EBOOT Pins 3 | Pin 4 not connected | Processor Boot Mode |
| - | - | - | - | - |
| OFF (output ) | ON | OFF | OFF | Boot from 8-bit flash memory (default) |
| OFF (input) | ON | ON | X | Boot from host |
| OFF (input) | OFF | ON | X | Booting from link port |
| ON (input) | ON | ON | X | No boot (execute from external memory) |
| ON (input) | OFF | ON | X | Reserved |
| X (input) | OFF | OFF | X | Reserved |

## LEDs and Push Buttons

This section describes the functionality of the LEDs and push buttons. Figure 2-3 shows the locations of the LEDs and push buttons.

Figure 2-3. LED and Push Button Locations

<!-- image -->

## Reset LED (LED7)

When LED7 is lit, the master reset of all the major ICs is active.

Reset LED does not necessarily indicate that the USB interface has been reset. The USB interface resets on power-up or when USB communication has not been initialized.

## Flag LEDs (LED2-4)

The flag LEDs connect to the processor's flag pins ( FLAG2-0 ). The LEDs are active high and are lit by an output of ' 1 ' from the processor. Refer to 'LEDs and Push Buttons' on page 2-8 for more information on how to program the processor using flags. Table 2-4 shows the flag signals and the corresponding LEDs.

Table 2-4. Flag LEDs

| Flag Pin | LED Reference Designator |
| - | - |
| FLAG0 | LED2 |
| FLAG1 | LED3 |
| FLAG2 | LED4 |

## USB Monitor LED (ZLED3)

The USB monitor LED ( ZLED3 ) indicates that USB communication has been initialized successfully, and you can connect to the processor using a VisualDSP++ EZ-KIT Lite session. If the LED does not light in approximately 15 second after the USB cable connects the board, try cycling power on the board and/or reinstalling the USB driver (see the VisualDSP++ Installation Quick Reference Card ).

When VisualDSP++ is actively communicating with the EZ-KIT Lite target board, the LED can flicker, indicating communications handshake.

## Power LED (LED6)

When LED6 is lit (green), it indicates that power is being properly supplied to the board.

## Board Reset Push Button (SW2)

The RESET push button ( SW2 ) resets all of the ICs on the board. The only exception is the USB interface chips. These chips are not being reset when the push button is pressed after the USB cable has been plugged in and communication correctly initialized with the PC. After USB communication has been initialized, the only way to reset the USB is by powering down the board.

## Interrupt Push Buttons (SW3-5)

Three push buttons connect to the three processor ~IRQ pins. The pins are always input and, when asserted ( 0 ) and when interrupts are enabled, the processor goes to the corresponding interrupt vector. Refer to 'Interrupt Pins' on page 1-9 for more information about the use of the IRQs when programming the processor. The push button reference designators and corresponding interrupt signals are summarized in Table 2-5.

Table 2-5. Interrupt Push Buttons

| Interrupt Signal | Push Button Reference Designator |
| - | - |
| IRQ0 | SW3 |
| IRQ1 | SW4 |
| IRQ2 | SW5 |

## Connectors

This section describes the connector functionality and provides information about mating connectors. Figure 2-4 shows the connector locations.

Figure 2-4. Connector Locations

<!-- image -->

## Expansion Connectors (P1-3)

Three board-to-board connectors provide signals for most of the processor's peripheral interfaces. Analog Devices does not populate the expansion connectors or provide any additional support for the interface. See 'Expansion Interface' on page 2-4 for more information on the expansion interface. Contact Samtec for the availability and pricing of the connectors. For the exact pinout of the connectors, refer to 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 90-position 0.05' spacing ( P1 , P2 , P3 ) | SAMTEC | SFM-145-01-S-D |
| Mating Connectors | Mating Connectors | Mating Connectors |
| 90-position 0.05' spacing (through hole) | SAMTEC | TFM-145-x1 series |
| 90-position 0.05' spacing (surface mount) | SAMTEC | TFM-145-x2 series |
| 90-position 0.05' spacing (low cost) | SAMTEC | TFC-145 series |

## Power Connector (P4)

The power connector ( P4 ) provides all of the power necessary to operate the EZ-KIT Lite board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2.5 mm power jack ( P4 ) | SWITCHCRAFT | RAPC712X |
|  | DIGI-KEY | RAPC712X-ND |
| Mating Power Supply (shipped with EZ-KIT Lite) | Mating Power Supply (shipped with EZ-KIT Lite) | Mating Power Supply (shipped with EZ-KIT Lite) |
| 7.0V power supply | GLOBTEK | TR9CC2000LCP-Y |

## Link Port Connectors (P5 and P6)

Each link port links to a 26-pin connector. Refer to EE-106 found on the Analog Devices Web site at http://www.analog.com for more information about the link port connectors.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 26-position connector ( P5 , P6 ) | HONDA | RMCA-EA26LMY-0M03-A+ |
| Mating Connectors | Mating Connectors | Mating Connectors |
| Cable assembly (30 cm) | ANALOG DEVICES | ADDS-LPCAB-30 |
| Cable connector | HONDA | RMCA-E26F1S-A |
| Shroud | HONDA | RMCA-E26L1A |
| Coaxial cable | GORE | DXN2132 |

## USB Connector (ZJ1)

The USB connector ( ZJ1 ) is a standard Type B USB receptacle. The USB connector is used to debug the processor. The connectors does not link to the processor's USB interface.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Type B USB receptacle | MILL-MAX | 897-30-004-90-000000 |
|  | DIGI-KEY | ED90064-ND |
| Mating Connector (provided with the EZ-KIT Lite) | Mating Connector (provided with the EZ-KIT Lite) | Mating Connector (provided with the EZ-KIT Lite) |
| USB cable | ASSMANN | AK672-5 |
|  | DIGI-KEY | AK672-5ND |

## JTAG Connector (ZP4)

The JTAG header ( ZP4 ) is the connecting point for a JTAG in-circuit emulator pod. When an emulator is connected to the JTAG header, the USB debug interface is disabled.

Pin 3 is missing to provide keying. Pin 3 in the mating connector should have a plug.

<!-- image -->

L

When using an emulator with the EZ-KIT Lite board, follow the connection instructions provided with the emulator.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 14-pin IDC header ( P8 ) | FCI | 68737-414HLF |

## Audio Connectors (J4 and J5)

There are two 3.5 mm stereo audio jacks: one input and one output.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 3.5 mm stereo jack ( J4 and J5 ) | A/D ELECTRONICS | ST-323-5 |
| Mating Connector | Mating Connector | Mating Connector |
| 3.5 mm stereo plug to 3.5 mm stereo cable | RADIO SHACK | 42-2387A |

## SPORT0 Connector (P11)

SPORT0 links to a 20-pin connector. The connector pinout can be found in 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 20-position AMPMODU system 50 receptacle ( P11 ) | TYCO | 5-104069-1 |
| Mating Connectors | Mating Connectors | Mating Connectors |
| 20-position AMPMODU system 20 connector | AMP | 2-487937-0 |
| 20-position AMPMODU system 20 connector (w/o lock) | AMP | 2-487938-0 |
| Flexible film contacts (20 per con- nector) | AMP | 487547-1 |
| Mating Assembly | Mating Assembly | Mating Assembly |
| Straight-through assembly with lock- ing connector on each end | GOPHER ELECTRONICS | DRFFC10X7RHU-RHU5 |

## Specifications

The following board specifications are covered in this section.

- 'Power Supply' on page 2-16
- 'Board Current Measurements' on page 2-16

## Power Supply

The power connector supplies DC power to the EZ-KIT Lite board. Table 2-6 shows the power supply specifications.

Table 2-6. Power Supply Specifications

| Terminal | Connection |
| - | - |
| Center pin | +7.0V@2 amps |
| Outer ring | GND |

## Board Current Measurements

The ADSP-21160M EZ-KIT Lite board provides two zero-ohm resistors that can be removed to measure current draw. Table 2-7 shows the resistor number and the voltage plane measurable at that location.

Table 2-7. Current Measurements

| Resistor | Voltage Plane | Description |
| - | - | - |
| R7 | VDD_EXT | Core voltage of the processor |
| R6 | VDD_INT | IO voltage of the processor |

## A ADSP-21160 EZ-KIT LITE BILL OF MATERIALS

The bill of materials corresponds to 'ADSP-21160 EZ-KIT Lite Schematic' on page B-1. Please check the latest schematic on the Analog Devices Web site:

http://www.analog.com/processors/sharc/technicalLibrary/manuals/index.html#Evaluation%20Kit%20Manuals .

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 74LVC14A SOIC14 | U7 | TI | 74LVC14AD |
| 2 | 1 | IDT74FCT32 44APY SSOP20 | U6 | IDT | IDT74FCT3244APYG |
| 3 | 1 | 24.576MHZ OSC005 | Y1 | EPSON | MA-505 24.5760M-C3:ROHS |
| 4 | 1 | 74LVC00AD SOIC14 | U5 | PHILIPS | 74LVC00AD |
| 5 | 2 | MT58L64L32 TQFP100_B | U8-9 | CYPRESS | CY7C199D-12VXI |
| 6 | 1 | LT1765 SOIC8 | VR3 | LINEAR TECH | LT1765ES8#PBF |
| 7 | 1 | 40MHZ OSC003 | U2 | DIGI-KEY | SG-8002CA-PCC-ND (40.000M) |
| 8 | 1 | FDC658P SOT23-6 | U11 | FAIRCHILD | FDC658P |
| 9 | 1 | AD1881AJST Z LQFP48 | U13 | ANALOG DEVICES | AD1881AJSTZ |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 10 | 1 | ADM708SAR Z SOIC8 | U4 | ANALOG DEVICES | ADM708SARZ |
| 11 | 1 | ADP3339AKC Z-5 SOT-223 | VR5 | ANALOG DEVICES | ADP3339AKCZ-5-R7 |
| 12 | 1 | AD8532ARZ SOIC8 | U10 | ANALOG DEVICES | AD8532ARZ |
| 13 | 1 | ADSP-21160 MKBZ-80 PBGA400 | U1 | ANALOG DEVICES | ADSP-21160MKBZ-80 |
| 14 | 1 | ADP1864 SOT23-6 | VR1 | ANALOG DEVICES | ADP1864AUJZ-R7 |
| 15 | 5 | RUBBER FOOT | M1-5 | MOUSER | 517-SJ-5018BK |
| 16 | 1 | PWR 2.5MM_JACK CON005 | P4 | SWITCHCRAFT | RAPC712X |
| 17 | 2 | LNKPRT 12X2 CON010 | P5-6 | HONDA(TSUSHI NK) | RMCA-EA26LMY-0M03-A+ |
| 18 | 1 | .05 10X2 CON014 | P11 | TYCO | 5-104069-1 |
| 19 | 4 | MOMEN- TARY SWT013 | SW2-5 | PANASONIC | EVQ-PAD04M |
| 20 | 1 | DIP4 SWT018 | SW1 | ITT | TDA04HOSB1 |
| 21 | 1 | IDC 7X2 IDC7X2 | ZP4 | FCI | 68737-414HLF |
| 22 | 1 | 2.5A RESETABLE FUS001 | F1 | RAYCHEM | SMD250F-2 |

## ADSP-21160 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 23 | 2 | IDC 2PIN_JUMPE R_SHORT | SJ1-2 | DIGI-KEY | S9001-ND |
| 24 | 2 | 3.5MM STEREO_JAC K CON001 | J4-5 | A/D ELECTRON- ICS | ST-323-5 |
| 25 | 1 | IDC 3X2 IDC3X2 | JP1 | SULLINS | GEC03DAAN |
| 26 | 9 | 0 1/4W 5% 1206 | R6-7,R18-20, R28,R68-70 | KOA | 0.0ECTRk7372BTTED |
| 27 | 2 | 220UF 10V 20% E | CT2-3 | AVX | TAJE227K010R |
| 28 | 3 | YELLOW LED001 | LED2-4 | PANASONIC | LN1461C |
| 29 | 2 | 22PF 50V 5% 0805 | C5-6 | AVX | 08055A220JAT |
| 30 | 21 | 0.01UF 100V 10% 0805 | C25,C44,C53-5 4,C62,C64-65, C70,C74-75, C77-78,C82-87, C89,C91,C100 | AVX | 08051C103KAT2A |
| 31 | 1 | 0.22UF 25V 10% 0805 | C3 | AVX | 08053C224FAT |
| 32 | 25 | 0.1UF 50V 10% 0805 | C24,C26,C34, C45,C51-52, C55-57,C59-60, C63,C66-69, C71-73,C88, C90,C92-93, C95,C98 | AVX | 08055C104KAT |
| 33 | 2 | 10UF 16V 10% C | CT7-8 | AVX | TAJC106K016R |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 34 | 10 | 10K 1/10W 5% 0805 | R1,R5,R57,R65- 67,R72,R74, R76,R84 | VISHAY | CRCW080510K0JNEA |
| 35 | 2 | 33 1/10W 5% 0805 | R2-3 | VISHAY | CRCW080533R0JNEA |
| 36 | 1 | 10.5K 1/8W 1% 1206 | R81 | VISHAY | CRCW120610K5FKEA |
| 37 | 1 | 2.21K 1/8W 1% 1206 | R29 | KOA | RK73H2BTTDD2211F |
| 38 | 3 | 10UF 16V 10% B | CT1,CT9-10 | AVX | TAJB106K016R |
| 39 | 1 | 2A SS26-TR DO-214AA | D7 | VISHAY | SS26-E3/1 |
| 40 | 8 | 22K 1/10W 5% 0805 | R16,R24,R27, R85-87,R90-91 | VISHAY | CRCW080522K0JNEA |
| 41 | 3 | 100 1/10W 5% 0805 | R64,R71,R75 | VISHAY | CRCW0805100RJNEA |
| 42 | 4 | 2A S2A DO-214AA | D1-2,D4-5 | MICRO COMM | S2A-TP |
| 43 | 7 | 600 100MHZ 500MA1206 | FER1-4,FER6-8 | STEWARD | HZ1206B601R-10 |
| 44 | 1 | 0.047UF 16V 10% 1206 | C11 | AVX | 12065C473JATME |
| 45 | 2 | 270PF 50V 10% 1206 | C12,C19 | AVX | 12061A271JAT2A |
| 46 | 8 | 1UF 16V 10% 0805 | C1-2,C4,C7, C27,C37,C41, C43 | PANASONIC | ECJ2FB1E105K |
| 47 | 4 | 470PF 100V 10% 1206 | C13-16 | AVX | 12061A471JAT2A |
| 48 | 1 | 10 1/10W 5% 0805 | R83 | VISHAY | CRCW080510R0FKEA |

## ADSP-21160 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 49 | 5 | 10UF 25V +80-20% 1210 | C22,C46-49 | PANASONIC | ECJ4YF1E106Z |
| 50 | 1 | 10UH 20% IND001 | L2 | TDK | 445-2014-1-ND |
| 51 | 1 | 10K 31MW 5%RNET8 | RN1 | CTS | 746X101103JP |
| 52 | 8 | 0 1/10W 5% 0805 | R4,R8-12,R17, R89 | VISHAY | CRCW08050000Z0EA |
| 53 | 1 | 11.3K 1/10W 1% 0805 | R82 | DIGI-KEY | 311-11.3KCRTR-ND |
| 54 | 1 | 190 100MHZ 5A FER002 | FER9 | MURATA | DLW5BSN191SQ2 |
| 55 | 4 | 40A VC0805 0805 | D3,D8-10 | AVX | VC080505A150DPLC |
| 56 | 1 | 68PF 50V 5% 0603 | C20 | AVX | 06035A680JAT2A |
| 57 | 1 | 470PF 50V 5% 0603 | C18 | AVX | 06033A471JAT2A |
| 58 | 1 | 0 1/10W 5% 0603 | R36 | PHYCOMP | 232270296001L |
| 59 | 1 | 24.9K 1/10W 1% 0603 | R35 | DIGI-KEY | 311-24.9KHTR-ND |
| 60 | 1 | 47UF 6.3V 10% B | CT12 | NIC COMPO- NENTS | NTC-T476K6.3TRBF |
| 61 | 1 | 0.051/2W1% 1206 | R37 | SUSUMA | RL16326-R050-F-N |
| 62 | 1 | 10UF 16V 10% 1210 | C28 | AVX | 1210YD106KAT2A |
| 63 | 1 | 680 1/8W 5% 1206 | R33 | VISHAY | CRCW1206680RFNEA |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 64 | 1 | GREEN LED001 | LED6 | PANASONIC | LN1361CTR |
| 65 | 1 | REDLED001 | LED7 | PANASONIC | LN1261CTR |
| 66 | 2 | 1000PF 50V 5% 1206 | C40,C42 | AVX | 12065A102JAT2A |
| 67 | 1 | 2200PF 50V 5% 1206 | C23 | AVX | 12065A222JAT050 |
| 68 | 1 | 100K 1/8W 5% 1206 | R88 | VISHAY | CRCW1206100KFKEA |
| 69 | 4 | 270 1/8W 5% 1206 | R30-32,R34 | VISHAY | CRCW1206270RJNEA |
| 70 | 4 | 1UF 20V 20% A | CT4-6,CT11 | AVX | TAJA105K020R |
| 71 | 2 | 0.1UF 50V 10% 1206 | C9-10 | AVX | 12065C104KAT1A |
| 72 | 4 | 10K 1/8W 5% 1206 | R13-15,R21 | VISHAY | CRCW120610K0JNEA |
| 73 | 4 | 4.7K 1/8W 5% 1206 | R22-23,R25-26 | VISHAY | CRCW12064K70JNEA |
| 74 | 1 | 255.0K 1/10W 1% 0603 | R39 | VISHAY | CRCW06032553FK |
| 75 | 1 | 80.6K 1/10W 1% 0603 | R38 | DIGI-KEY | 311-80.6KHRCT-ND |
| 76 | 1 | 6.8UH 25% IND009 | L1 | DIGI-KEY | 308-1328-1-ND |
| 77 | 1 | 4A SSB43L DO-214AA | D6 | VISHAY | SSB43L |

1

2

3

4

A

A

B

D

C

## ADSP-21160 EZ-KIT Lite

<!-- image -->

Title

Size

C

Date ADSP-21160 EZ-KIT LITE

TITLE

Board No.

8-24-2006\_9:22

A0164-2001

D

B

C

Sheet

1

of Rev

2.0

8

1

2

3

4

1

2

3

4

TCLK0

DT0

TFS0

RCLK0

DR0

RFS0

TCLK1

DT1

TFS1

RCLK1

DR1

RFS1

FLAG[0:3]

IRQ[0:2]

TIMEXP

TCK

TDI

TRST

EMU

TMS

TDO

BR[1:6]

RPBA

CLK\_CFG\_[0:3]

CLKIN

CLKOUT

EBOOT

LBOOT

BMS

ID[0:2]

RESET

AVDD\_CORE

A

FLAG0

FLAG1

FLAG2

FLAG3

IRQ0

IRQ1

IRQ2

BR1

BR2

BR3

BR4

BR5

BR6

CLK\_CFG\_0

CLK\_CFG\_1

CLK\_CFG\_2

CLK\_CFG\_3

R3

33

0805

A

ID0

ID1

ID2

L3

M1

B18

A19

D15

A18

C16

B17

C14

B15

A16

B16

C15

A17

B12

A12

C11

B11

A11

C10

B10

A13

B8

A7

A8

B9

C8

C9

L18

L17

K20

K19

K18

K17

A10

K1

L2

L4

M2

L1

M3

Y19

W17

W12

V10

W10

Y11

A9

U1

AGND

AVDD

TCLK0

DT0

TFSO

RCLK0

DR0

RFS0

TCLK1

DT1

TFS1

RCLK1

DR1

RFS1

FLAG0

FLAG1

FLAG2

FLAG3

IRQ0

IRQ1

IRQ2

TIMEXP

TCK

TDI

TRST

EMU

TMS

TDO

BR1

BR2

BR3

BR4

BR5

BR6

RPBA

CLK\_CFG\_0

CLK\_CFG\_1

CLK\_CFG\_2

CLK\_CFG\_3

CLKIN

CLKOUT

EBOOT

LBOOT

BMS

ID0

ID1

ID2

RESET

ADSP-21160N

ADSP-21160MKBZ-80

PBGA400

L0DAT0

L0DAT1

L0DAT2

L0DAT3

L0DAT4

L0DAT5

L0DAT6

L0DAT7

L0ACK

L0CLK

L1DAT0

L1DAT1

L1DAT2

L1DAT3

L1DAT4

L1DAT5

L1DAT6

L1DAT7

L1ACK

L1CLK

L2DAT0

L2DAT1

L2DAT2

L2DAT3

L2DAT4

L2DAT5

L2DAT6

L2DAT7

L2ACK

L2CLK

L3DAT0

L3DAT1

L3DAT2

L3DAT3

L3DAT4

L3DAT5

L3DAT6

L3DAT7

L3ACK

L3CLK

L4DAT0

L4DAT1

L4DAT2

L4DAT3

L4DAT4

L4DAT5

L4DAT6

L4DAT7

L4ACK

L4CLK

L5DAT0

L5DAT1

L5DAT2

L5DAT3

L5DAT4

L5DAT5

L5DAT6

L5DAT7

L5ACK

L5CLK

C20

D19

B20

D18

A20

B19

C18

C17

C19

D17

F19

E20

G17

F18

F17

E18

E17

D16

E19

D20

J18

H20

J17

H19

G19

H17

G18

F20

H18

G20

R20

P18

P17

P19

N19

N17

N18

M20

P20

N20

U18

U19

U20

T17

T20

R17

R18

R19

T18

T19

V16

W18

V17

W19

V19

W20

V20

U17

V18

Y20

L0DAT0

L0DAT1

L0DAT2

L0DAT3

L0DAT4

L0DAT5

L0DAT6

L0DAT7

L2DAT0

L2DAT1

L2DAT2

L2DAT3

L2DAT4

L2DAT5

L2DAT6

L2DAT7

L4DAT0

L4DAT1

L4DAT2

L4DAT3

L4DAT4

L4DAT5

L4DAT6

L4DAT7

L0DAT[0:7]

L0ACK

L0CLK

L2DAT[0:7]

L2ACK

L2CLK

L4DAT[0:7]

L4ACK

L4CLK

B

A[0:31]

HBG

HBR

REDY

CS

RDH

RDL

WRH

WRL

PA

CIF

SBTS

ACK

PAGE

BRST

DMAG1

DMAR1

DMAG2

DMAR2

MS[0:3]

B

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

A22

A23

A24

A25

A26

A27

A28

A29

A30

A31

MS0

MS1

MS2

MS3

U1

W11

A0

V11

A1

U4

A2

U3

A3

V1

A4

W1

A5

V2

A6

V3

A7

Y1

A8

W2

A9

V4

A10

Y2

A11

W3

A12

Y3

A13

V5

A14

W4

A15

Y4

A16

W5

A17

V6

A18

Y5

A19

W6

A20

Y6

A21

V7

A22

W7

A23

Y7

A24

V8

A25

W8

A26

Y8

A27

V9

A28

W9

A29

Y9

A30

Y10

A31

J19

HBG

J20

HBR

L20

REDY

V13

CS

W15

RDH

V14

RDL

Y15

WRH

Y16

WRL

M19

PA

W14

CIF

M18

SBTS

L19

ACK

M17

PAGE

Y12

BRST

Y17

DMAG1

Y18

DMAR1

W16

DMAG2

V15

DMAR2

Y13

MS0

V12

MS1

W13

MS2

Y14

MS3

ADSP-21160N

ADSP-21160MKBZ-80

PBGA400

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

D32

D33

D34

D35

D36

D37

D38

D39

D40

D41

D42

D43

D44

D45

D46

D47

D48

D49

D50

D51

D52

D53

D54

D55

D56

D57

D58

D59

D60

D61

D62

D63

B7

C7

A6

B6

A5

C6

B5

C5

A4

B4

A3

C4

D5

A2

A1

B3

B2

C3

C2

D4

D3

E4

B1

E3

C1

D2

F4

F3

D1

E2

E1

G4

G3

F2

F1

G2

H4

H3

G1

H2

H1

J4

J3

J2

J1

K3

K2

K4

N3

P1

P2

N4

P3

R1

R2

P4

T1

R3

T2

T3

R4

U1

U2

T4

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

D32

D33

D34

D35

D36

D37

D38

D39

D40

D41

D42

D43

D44

D45

D46

D47

D48

D49

D50

D51

D52

D53

D54

D55

D56

D57

D58

D59

D60

D61

D62

D63

C

D[0:63]

ID[0:2]

BMS

LBOOT

EBOOT

C

3.3V

R1

10K

0805

1

ID0

ID1

ID2

3.3V

2.5V

U2

OE

40MHZ

OSC003

R4

0

0805

R7

0

1206

R6

0

1206

OUT

3

R8

0

R2

33

0805

R9

0

0805

0805

ID = 0 (single processor)

SW1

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

Title

Size

C

Date VDD\_EXT

D1

S2A

2A

DO-214AA

*

VDD\_INT

CLKIN

DMAR2

CLK\_CFG\_[0:3]

EBOOT

LBOOT

BMS

DMAR1

HBR

CS

SBTS

RPBA

SW1 SETTINGS: BOOT MODE SELECTION

EBOOT

LBOOT

~BMS

OFF

ON

ON

ON

ON

OFF

ON

ON

OFF

ON

OFF

OFF

* = DEFAULT

ANALOG

OFF (OUTPUT)

OFF (INPUT)

OFF (INPUT)

ON (INPUT)

ON (INPUT)

R11

0

R10

0

R12

0

0805

0805

0805

Core Clock = 2x Input Clock

BOOT MODE

FLASH (BMS OUTPUT TO FLASH CE)

HOST PROCESSOR

LINK PORT

NO BOOT

RESERVED

X (INPUT)

RESERVED

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21160 EZ-KIT LITE

DSP

Board No.

8-16-2006\_15:00

A0164-2001

D

D

1

2

3

4

6

7

8

9

RN1

R1

R2

R3

R4

R5

R6

R7

R8

10K

RNET8

R84

10K

0805

CLK\_CFG\_0

CLK\_CFG\_1

CLK\_CFG\_2

CLK\_CFG\_3

COM1

COM2

Sheet

5

10

3.3V

R5

10K

0805

2

3.3V

of Rev

2.0

8

1

2

3

4

1

2

3

4

BMS

MS0

1

2

3.3V

A

U5

3

74LVC00AD

SOIC14

R76

10K

0805

A

9

10

U5

8

74LVC00AD

SOIC14

4

5

A[18:0]

U5

6

74LVC00AD

SOIC14

RDH

WRH

R67

10K

0805

12

13

3.3V

U5

11

74LVC00AD

SOIC14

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

12

11

10

9

8

7

6

5

27

26

23

25

4

28

29

3

2

30

1

22

24

31

FLASH

512K X 8-BIT

U3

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

CE

OE

WE

M29W040

M29W040

PLCC32RS

D0

D1

D2

D3

D4

D5

D6

D7

13

14

15

17

18

19

20

21

D32

D33

D34

D35

D36

D37

D38

D39

B

B

D[32:39]

D[0:63]

A[1:16]

BRST

MS1

CLKIN

WRL

RDL

3.3V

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

U9

37

A0

36

A1

35

A2

34

A3

33

A4

32

A5

100

A6

99

A7

82

A8

81

A9

44

A10

45

A11

46

A12

47

A13

48

A14

49

A15

85

ADSC

84

ADSP

83

ADV

31

MODE

64

ZZ

93

BW1

94

BW2

95

BW3

96

BW4

87

BWE

88

GW

86

OE

98

CE

97

CE2

92

CE2

89

CLK

MT58L64L32

TQFP100\_B

C

DQ1

DQ2

DQ3

DQ4

DQ5

DQ6

DQ7

DQ8

52

53

56

57

58

59

62

63

DQ9

68

69

DQ10

72

DQ11

73

DQ12

74

DQ13

75

DQ14

78

DQ15

79

DQ16

2

DQ17

3

DQ18

6

DQ19

7

DQ20

8

DQ21

9

DQ22

12

DQ23

13

DQ24

18

DQ25

19

DQ26

22

DQ27

23

DQ28

24

DQ29

25

DQ30

28

DQ31

29

DQ32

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

SBSRAM

4Mb (64K x 32-BIT x 2-CHIPS)

Title

Size

C

Date WRH

RDH

ANALOG

U8

A0

A1

A2

A3

A4

37

36

35

34

33

32

A5

100

A6

99

82

81

44

45

46

47

48

49

85

84

83

31

64

93

94

95

96

87

88

86

98

97

92

89

A7

A8

A9

A10

A11

A12

A13

A14

A15

ADSC

ADSP

ADV

MODE

ZZ

BW1

BW2

BW3

BW4

BWE

GW

OE

CE

CE2

CE2

CLK

MT58L64L32

TQFP100\_B

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21160 EZ-KIT LITE

MEMORY

Board No.

8-24-2006\_9:42

A0164-2001

D

3.3V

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

D

52

DQ1

53

DQ2

56

DQ3

57

DQ4

58

DQ5

59

DQ6

62

DQ7

63

DQ8

68

DQ9

DQ10

69

DQ11

DQ12

DQ13

DQ14

DQ15

DQ16

DQ17

DQ18

DQ19

DQ20

DQ21

DQ22

DQ23

DQ24

DQ25

DQ26

DQ27

DQ28

DQ29

DQ30

DQ31

DQ32

72

73

74

75

78

79

2

3

6

7

8

9

12

13

18

19

22

23

24

25

28

29

Sheet D32

D33

D34

D35

D36

D37

D38

D39

D40

D41

D42

D43

D44

D45

D46

D47

D48

D49

D50

D51

D52

D53

D54

D55

D56

D57

D58

D59

D60

D61

D62

D63

3

of Rev

2.0

8

1

2

3

4

1

2

3

4

CON001

LINE OUT

CON001

LINE IN/MIC

J4

2

3

4

5

1

J5

AGND

2

3

4

5

1

*

AGND

A

SJ2

SJ1

SHORTING

JUMPER

DEFAULT=4&amp;6

SHORTING

JUMPER

DEFAULT=3&amp;5

JP1 SETTINGS

SJ1

SJ2

1 &amp; 3

INPUT SOURCE

2 &amp; 4

MIC IN

3 &amp; 5

LINE IN

4 &amp; 6

* Denotes Default Setting

D10

FER3

600

1206

FER4

600

1206

D9

VC0805

VC0805

40A

0805

SHGND

D3

D8

VC0805

VC0805

40A

0805

SHGND

A

VC0805

VC0805

40A

0805

VC0805

VC0805

40A

0805

AGND

AGND

AGND

AGND

C16

470PF

1206

C13

470PF

1206

FER6

600

1206

C15

470PF

1206

C14

470PF

1206

FER2

600

1206

1

2

3

4

5

6

CT3

220UF

E

IDC3X2

JP1

CT2

220UF

E

POPULATE TO COMPLY WITH PC99

R28

0

1206

ALT\_VAL=1K

R26

4.7K

1206

R25

4.7K

1206

R91

22K

0805

U10

7

AD8532ARZ

SOIC8

U10

1

AD8532ARZ

SOIC8

R16

22K

0805

C8

0.01UF

1206

DNP

AGND

R23

4.7K

1206

AGND

R22

4.7K

1206

AGND

R29

2.21K

1206

6

5

3

2

B

C3

0.22UF

0805

C2

1UF

0805

C4

1UF

0805

R90

22K

0805

R87

22K

0805

R86

22K

0805

R85

22K

0805

B

C37

1UF

0805

C41

1UF

0805

TP3

AGND

CT1

10UF

B

C9

0.1UF

1206

C12

270PF

1206

C19

270PF

1206

C1

1UF

0805

C7

1UF

0805

C11

0.047UF

1206

TP1

TP2

A5V

R24

22K

0805

R27

22K

0805

AGND

C43

1UF

0805

C10

0.1UF

1206

A5V

C

AUDIO CODEC

AD1881A

U13

Analog Signals

25

Digital Signals

AVDD1

38

AVDD2

26

AVSS1

42

AVSS2

27

VREF

28

VREFOUT

30

AFILT2

29

AFILT1

32

FILT\_L

31

FILT\_R

33

RX3D

34

CX3D

22

MIC2

21

MIC1

24

LINE\_IN\_R

23

LINE\_IN\_L

36

LINE\_OUT\_R

35

LINE\_OUT\_L

37

MONO\_OUT

41

LNLVL\_OUT\_R

39

LNLVL\_OUT\_L

AD1881AJSTZ

LQFP48

C

1

VDD1

9

VDD2

VSS1

VSS2

4

7

XTAL\_IN

2

3

XTL\_OUT

8

SDATA\_IN

5

SDATA\_OUT

BIT\_CLK

6

10

SYNC

11

RESET

46

CS1

45

CS0

MODE

48

47

EAPD/CHAIN\_IN

12

PC\_BEEP

PHONE\_IN

13

14

AUX\_L

15

AUX\_R

VIDEO\_L

16

17

VIDEO\_R

18

CD\_L

20

CD\_R

19

CD\_GND\_REF

3.3V

R14

10K

1206

Title

Size

C

Date R13

10K

DR0

DT0

RFS0

R21

10K

R18

0

1206

R15

10K

1206

1206

1206

ANALOG

TCLK0

RCLK0

FLAG3

FER1

600

1206

W1

COPPER

1A

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21160 EZ-KIT LITE

AUDIO CODEC

Board No.

10-4-2006\_17:45

A0164-2001

D

R20

0

1206

R19

0

1206

5V

D

A5V

AGND

Sheet Y1

24.576MHZ

OSC005

C6

22PF

0805

4

of C5

22PF

0805

Rev

2.0

8

1

2

3

4

1

2

3

4

IRQ0

SW3

SWT013

MOMENTARY

IRQ1

SW5

SWT013

MOMENTARY

IRQ2

SW4

SWT013

MOMENTARY

A

R71

100

0805

R64

100

0805

R75

100

0805

A

3.3V

3.3V

R72

10K

0805

CT4

1UF

A

R74

10K

0805

CT5

1UF

A

3.3V

R66

10K

0805

CT6

1UF

A

3

1

5

U7

74LVC14A

SOIC14

U7

74LVC14A

SOIC14

U7

74LVC14A

SOIC14

4

2

6

13

11

9

U7

74LVC14A

SOIC14

U7

8

74LVC14A

SOIC14

U7

74LVC14A

SOIC14

12

10

R69

0

1206

R68

0

1206

R70

0

1206

IRQ0

IRQ1

IRQ2

B

B

SW2

SWT013

MOMENTARY

DA\_SOFT\_RESET

3.3V

R65

10K

0805

U4

1

MR

4

PFI

RESET

RESET

PFO

ADM708SAR

ADM708SARZ

SOIC8

8

7

5

RESET

C

FLAG[0:2]

C

FLAG0

FLAG1

FLAG2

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

U6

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

USB RESET

3.3V

RESET

LED7

RED

LED001

R34

270

1206

FLAG2

LED4

YELLOW

LED001

R30

270

1206

ANALOG

FLAG1

LED3

YELLOW

LED001

R31

270

1206

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21160 EZ-KIT LITE

PB/LED

Board No.

8-16-2006\_15:00

A0164-2001

D

D

FLAG0

LED2

YELLOW

LED001

R32

270

1206

Sheet

5V

5

POWER

LED6

GREEN

LED001

R33

680

1206

of Rev

2.0

8

1

2

3

4

1

2

3

4

SHGND

SHGND

DT0

TFS0

TCLK0

14

15

16

17

18

19

20

21

22

23

26

28

A

LINK PORT CONNECTORS

P5

14

15

16

17

18

19

20

21

22

23

26

28

CLKSH

ACKSH

D0SH

D1SH

D2SH

D3SH

D4SH

D5SH

D6SH

D7SH

UD2

CH1

LINKPORT

CON010

P6

CLKSH

ACKSH

D0SH

D1SH

D2SH

D3SH

D4SH

D5SH

D6SH

D7SH

UD2

CH1

LINKPORT

CON010

SPORT0

P11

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

L0DAT0

L0DAT1

L0DAT2

L0DAT3

L0DAT4

L0DAT5

L0DAT6

L0DAT7

SHGND

L4DAT0

L4DAT1

L4DAT2

L4DAT3

L4DAT4

L4DAT5

L4DAT6

L4DAT7

SHGND

RCLK0

RFS0

DR0

CON014

All USB interface circuitry is considered proprietary and has

been omitted from this schematic.

When designing your JTAG interface please refer to the

Engineer to Engineer Note EE-68 which can be found at

http://www.analog.com

A

UD1

1

CLK

2

3

ACK

D0

4

D1

D2

D3

D4

D5

D6

D7

CH2

UD1

1

CLK

ACK

D0

D1

D2

D3

D4

D5

D6

D7

CH2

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

27

5

6

7

8

9

10

11

27

3.3V

L0CLK

L0ACK

L0DAT[0:7]

L4CLK

L4ACK

L4DAT[0:7]

R57

0805

10K

1

3

5

7

9

11

13

ZP4

IDC7X2

D[0:63]

A[0:31]

DSP JTAG HEADER

3V

2

4

6

8

10

12

14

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

B

RESET

DA\_SOFT\_RESET

B

A1

A3

A5

A7

A9

A11

A13

A15

A17

A19

A21

A23

A25

A27

A29

A31

D1

D3

D5

D7

D9

D11

D13

D15

D17

D19

D21

D23

D25

D27

D29

D31

D33

D35

D37

D39

D41

D43

D45

D47

GND

3.3V

SHGND

SHGND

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

DNP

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

CON017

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

P1

5V

A0

A2

A4

A6

A8

A10

A12

A14

A16

A18

A20

A22

A24

A26

A28

A30

D0

D2

D4

D6

D8

D10

D12

D14

D16

D18

D20

D22

D24

D26

D28

D30

D32

D34

D36

D38

D40

D42

D44

D46

TMS

TCK

TRST

TDI

TDO

EMU

FLAG1

FLAG3

RCLK1

RFS1

DR1

TIMEXP

IRQ1

C

P2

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

CON017

C

DNP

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

3.3V

FLAG0

FLAG2

TCLK1

TFS1

DT1

IRQ0

IRQ2

Title

Size

C

Date DMAG1

DMAR2

RESET

L2DAT1

L2DAT3

L2DAT5

L2DAT7

L2CLK

BRST

BR2

BR4

BR6

REDY

HBG

BMS

MS[0:3]

ACK

PAGE

ANALOG

P3

DNP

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

CON017

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21160 EZ-KIT LITE

CONNECTORS

Board No.

8-16-2006\_15:00

A0164-2001

D

D49

D51

D53

D55

D57

D59

D61

D63

MS0

MS1

MS2

MS3

D

D48

D50

D52

D54

D56

D58

D60

D62

Sheet

6

DMAR1

DMAG2

CIF

CLKOUT

L2DAT0

L2DAT2

L2DAT4

L2DAT6

L2ACK

SBTS

BR1

BR3

BR5

HBR

CS

PA

RDL

RDH

WRL

WRH

of Rev

2.0

8

1

2

3

4

1

2

3

4

PGND

R35

24.9K

0603

C18

470PF

0603

UNREG\_IN

C20

68PF

0603

R38

80.6K

0603

A

A

P4

1

3

7.0V\_POWER

CON005

SHGND

2

C40

1000PF

1206

C28

10UF

1210

VR1

1

3

COMP

FB

R39

255.0K

0603

C42

1000PF

1206

C17

10UF

0805

DNP

GND

2

PGND

PGND

F1

2.5A

FUS001

IN

5

CS

4

PGATE

6

ADP1864

SOT23-6

R17

0

0805

D5

S2A

2A

DO-214AA

R36

0

0603

R37

0.05

1206

FER9

190

FER002

4

1

4

3

3

2

U11

FDC658P

SOT23-6

D4

S2A

2A

DO-214AA

1

2

5

6

B

R88

100K

1206

L1

6.8UH

IND009

D6

SSB43L

4A

DO-214AA

B

UNREG\_IN

CT7

10UF

C

CT12

47UF

B

C51

0.1UF

0805

3.3V

VR5

3

INPUT

TP4

CT13

2.2UF

B

DNP

GND

1

C29

1UF

0805

DNP

OUTPUT

2

ADP3339AKCZ-5

SOT-223

UNREG\_IN

C27

1UF

0805

CT8

10UF

C

VR3

VIN

SHDN

SYNC

GND

LT1765

SOIC8

2

5

8

4

R89

0

0805

D2

S2A

2A

DO-214AA

BOOST

SW

FB

VC

5V

C

C52

0.1UF

0805

1

3

6

7

C

DNP

C21

470PF

1206

R80

20.0K

1206

DNP

C24

0.1UF

0805

C23

2200PF

1206

FER7

600

1206

FER8

600

1206

SHGND

L2

10UH

IND001

D7

SS26-TR

1A

DO-214AA

Title

Size

C

Date M1

RUBBER FOOT

MSC009

MH2

MH3

SHGND

M2

RUBBER FOOT

MSC009

M4

RUBBER FOOT

MSC009

R82

11.3K

0805

R81

10.5K

1206

ANALOG

AVDD\_CORE

C26

C25

0.01UF

0805

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21160 EZ-KIT LITE

POWER

Board No.

10-6-2006\_14:30

A0164-2001

D

0.1UF

0805

M3

RUBBER FOOT

MSC009

M5

RUBBER FOOT

MSC009

R83

10

0805

2.5V

MH1

C22

10UF

1210

D

MH4

MH5

Sheet

7

of Rev

2.0

8

1

2

3

4

1

2

3

4

C46

10UF

1210

C47

10UF

1210

C55

0.1UF

0805

A

C56

0.1UF

0805

A5V

CT11

1UF

A

C57

0.1UF

0805

C44

0.01UF

0805

AGND

AD1885JST ANALOG (U10)

A

VDD\_EXT

C59

C66

0.1UF

0.1UF

0805

0805

ADSP-21160N (U1)

3.3V

C45

0.1UF

0805

OSC (U2)

C60

0.1UF

0805

C63

0.1UF

0805

C69

0.1UF

0805

C62

0.01UF

0805

3.3V

C67

0.1UF

0805

MT58L64L32 (U8)

C65

0.01UF

0805

C68

0.1UF

0805

C54

0.01UF

0805

C70

0.01UF

0805

B

B

C48

10UF

1210

C73

0.1UF

0805

C49

10UF

1210

3.3V

C71

0.1UF

0805

MT58L64L32 (U9)

C98

0.1UF

0805

C72

0.1UF

0805

C34

0.1UF

0805

C74

0.01UF

0805

C95

0.1UF

0805

VDD\_INT

C93

C88

0.1UF

0.1UF

0805

0805

ADSP-21160N (U1)

3.3V

C83

0.01UF

0805

IDT74FCT3244APY (U6)

C92

0.1UF

0805

C84

0.01UF

0805

C90

0.1UF

0805

C

3.3V

C91

0.01UF

0805

C85

0.01UF

0805

74LVC00AD (U5)

C

C89

0.01UF

0805

C100

0.01UF

0805

3.3V

C78

0.01UF

0805

ADM708SAR (U4)

CT9

10UF

B

C86

0.01UF

0805

AD1885JST DIGITAL (U10)

3.3V

C75

0.01UF

0805

CT10

10UF

B

C77

0.01UF

0805

74LVC14A (U7)

AT49BV040 (U7)

ANALOG

DEVICES

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | ADSP-21160 EZ-KIT LITE BYPASS CAPS | ADSP-21160 EZ-KIT LITE BYPASS CAPS | ADSP-21160 EZ-KIT LITE BYPASS CAPS |
| - | - | - | - |
| C Size | Board No. | A0164-2001 | Rev 2.0 |
| Date | 8-24-2006_9:42 | Sheet 8 | 8 |

D

3.3V

C87

0.01UF

0805

3.3V

D

A5V

C53

0.01UF

0805

C82

0.01UF

0805

AGND

AD1885JST ANALOG (U10)

C64

0.01UF

0805

1

2

3

4

## I INDEX

## A

```
AD1881A CAD and DAC audio input channels, 2-4, 2-6 reset pin (FLAG3), 1-9, 2-4 ADDRESS31-0 pins, 2-4 architecture, of this EZ-KIT Lite, 2-2 audio connectors (J4-5), 2-4, 2-6, 2-14 input select jumper (JP1), 2-6 interface, x, 2-4 B bill of materials, A-1 ~BMS memory select pins, 1-7, 1-8, 2-3, 2-7 board schematic (ADSP-21160), B-1 boot mode select switch (SW1), 2-7 C configuration, of this EZ-KIT Lite, 1-3 connectors diagram of locations, 1-3, 2-11 J4-5 (audio), 2-4, 2-6, 2-14 P11 (SPORT0), 2-4, 2-15 P1 (expansion), 2-3, 2-4, 2-12 P2 (expansion), 1-9, 1-10, 2-3, 2-4, 2-12 P3 (expansion), 2-3, 2-4, 2-12 P4 (power), 1-4, 2-12 P5-6 (link port), 2-13 ZJ1 (USB), 1-4, 2-13 ZP4 (JTAG), 2-5, 2-14
```

```
contents, of this EZ-KIT Lite package, 1-2 core frequency, 2-3 voltage, 2-2, 2-16 current limits, 2-5 current measurements, 2-16 customer support, xiv D default configuration, of this EZ-KIT Lite, 1-3 E EBOOT pins, 2-7 example programs, 1-10 expansion interface, 2-3, 2-4, 2-12 external memory, 1-8 memory boot mode (no-boot), 2-7 oscillators, 2-3 ports, 1-7, 2-3 F features, of this EZ-KIT Lite, x FLAG3-0 pins, 1-9, 2-4, 2-9 FLAG system registers, 1-9 flash memory, xi, 1-7, 1-8, 2-3 memory boot mode, 2-7
```

```
frequency, 2-3
```

## INDEX

| G | memory map, of this EZ-KIT Lite, 1-7 select pins, See ~BMS, ~MS1-0 MIC1 mono input channel, 2-4, 2-6 MODE2 register, 1-9 |
| - | - |
| general-purpose IO pins, xi, 1-9, 2-9 global interrupts, 1-9 |  |
| H | ~MS1-0 memory select pins, 1-7, 1-8, 2-3 |
| host processor boot mode, 2-7 | MSIZE bits, 1-8 multiprocessor memory space, 1-8 |
| I installation, of this EZ-KIT Lite, 1-5 | N no-boot mode, 2-7 notation |
| internal memory (SRAM), 1-8 interrupts push buttons (SW3-5), xi, 1-10, 2-10 request pins (IRQ0-2), 1-9, 1-10, 2-4 J JP1 (audio input select) jumper, 1-3, 2-4, JTAG | conventions, xxi O oscillators, 2-3 P |
| connector (ZP4), 2-5, 2-14 emulation port, 2-5 | package contents, 1-2 peripheral interface, 2-2 power connector (P4), 1-4, |
| L | LED (LED6), 1-4, 2-9 |
| LBOOT pins, 2-7 LEDs diagram of locations, 1-3, 2-8 LED2-4 (FLAG0-2), 1-9, 2-9 LED6 (power), 1-4, 2-9 LED7 (reset), 1-4, 2-8 | 2-12 supply, 2-12, 2-16 push buttons diagram of locations, 2-8 |
| ZLED3 (USB monitor), 1-5, 2-9 | SW2 (reset), 2-10 SW3-5 (interrupts), 1-10, 2-10 |
| license restrictions, 1-7 LINE IN stereo input channel, 2-4, | R6-7 (current measurements) resistors, RCLK0 pins, 2-4 reset LED (LED7), 2-8 |
| 2-6 link port boot mode, 2-7 | 2-16 |
|  | push button |
| connectors, 2-13 | (SW2), |
|  | restrictions, of the license, |
|  | 2-10 1-7 |
| M |  |
|  | R |

```
measurements, of this EZ-KIT Lite, 2-16
```

| S SBSRAM memory, 1-7, 2-3 | T |
| - | - |
| schematic, of ADSP-21160 EZ-KIT Lite, B-1 specifications, of this EZ-KIT Lite, 2-16 | TCLK0 pins, 2-4 TIMEXP pins, 2-4 |
| SPORT0 audio interface, 2-4 connector (P11), 2-4, 2-15 SRAM memory, 1-7 startup, of this EZ-KIT Lite, 1-5 stereo connectors (J4-5), 2-4, 2-6, 2-14 input channel (LINE IN), 2-4, 2-6 SW1 (boot mode select) switch, 2-7 SW2 (reset) push button, 2-10 SW3-5 (interrupt) push buttons, 1-10, 2-10 SYSCON register, 1-8 system architecture, 2-2 | U USB cable, 1-3 connector (ZJ1), 2-13 interface, 2-5, 2-14 monitor LED (ZLED3), 2-9 V VDD_EXT voltage plane, 2-16 VDD_INT voltage plane, 2-16 VisualDSP++ documentation, xix online Help, xix |

## INDEX