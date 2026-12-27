<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-TS201S EZ-KIT Lite ® Evaluation System Manual

Revision 3. 1 , April 2007 Part Number 82-000770-01

<!-- image -->

## Copyright Information

©2007 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Limited Warranty

The EZ-KIT Lite evaluation system is warranted against defects in materials and workmanship for a period of one year from the date of purchase from Analog Devices or from an authorized dealer.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices icon bar and logo, TigerSHARC, TigerSHARC logo, VisualDSP++, the CROSSCORE logo, and EZ-KIT Lite are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-TS201S EZ-KIT Lite evaluation system has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the ' CE ' mark.

The ADSP-TS201S EZ-KIT Lite evaluation system had been appended to Analog Devices Development Tools Technical Construction File referenced 'DSPTOOLS1' dated December 21, 1997 and was awarded CE Certification by an appointed European Competent Body and is on file.

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Purpose of This Manual | ................................................................. xii |
| - | - |
| Intended Audience | ......................................................................... xii |
| Manual Contents | ........................................................................... xii |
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
| Processor Manuals ................................................................. | xx |

## CONTENTS

| Data Sheets .......................................................................... | xx |
| - | - |
| Notation Conventions ................................................................... | xxi |
| USING ADSP-TS201S EZ-KIT LITE |  |
| Package Contents ......................................................................... | 1-2 |
| Default Configuration .................................................................. | 1-3 |
| Installation and Session Startup ..................................................... | 1-5 |
| Evaluation License Restrictions ..................................................... | 1-7 |
| Memory Map ............................................................................... | 1-7 |
| SDRAM Interface ......................................................................... | 1-8 |
| Flash Memory .............................................................................. | 1-9 |
| Programmable FLAG Pins .......................................................... | 1-10 |
| Interrupt Pins ............................................................................. | 1-11 |
| Audio Interface ........................................................................... | 1-12 |
| Processor Link Ports ................................................................... | 1-12 |
| Example Programs ...................................................................... | 1-13 |
| Flash Programmer Utility ............................................................ | 1-14 |
| ADSP-TS201S EZ-KIT LITE HARDWARE REFERENCE | ADSP-TS201S EZ-KIT LITE HARDWARE REFERENCE |
| System Architecture ...................................................................... | 2-2 |
| External Port ........................................................................... | 2-3 |
| Expansion Interface ................................................................. | 2-3 |
| JTAG Emulation Port ............................................................. | 2-4 |
| Switch Settings ............................................................................. | 2-5 |
| Audio Amplification Selection (SW1) | ...................................... 2-5 |

## CONTENTS

| Processor Mode Selections (SW2) | ............................................ 2-6 |
| - | - |
| Processor Boot Strap Settings | .............................................. 2-7 |
| SYSCON/SDRCON Mode Settings | .................................... 2-7 |
| Interrupt Enable Settings .................................................... | 2-8 |
| Link Port Width Settings .................................................... | 2-8 |
| FLAGs and IRQs Switch Settings (SW10) | ................................ 2-9 |
| Configuration Resistors ............................................................... | 2-10 |
| Processor ID Settings ............................................................. | 2-10 |
| Clock Mode Settings ............................................................. | 2-12 |
| Control Impedance Selection ................................................. | 2-14 |
| Drive Strength Selection ........................................................ | 2-15 |
| LEDs and Push Buttons .............................................................. | 2-16 |
| Power LED (LED1) ............................................................... | 2-16 |
| Reset LED (LED8) ................................................................ | 2-16 |
| FLAG LEDs (LED3-6) ......................................................... | 2-17 |
| USB Monitor LED (ZLED3) ................................................. | 2-18 |
| Programmable FLAG Push Buttons (SW6-9) ......................... | 2-18 |
| Interrupt Push Buttons (SW4 and SW5) ................................ | 2-19 |
| Reset Push Button (SW3) ...................................................... | 2-19 |
| Connectors ................................................................................. | 2-20 |
| Audio (J9 and J10) ................................................................ | 2-21 |
| Power (J8) ............................................................................. | 2-21 |
| JTAG (ZP4) .......................................................................... | 2-21 |
| USB (ZJ1) ............................................................................. | 2-22 |

## CONTENTS

| Expansion Interface (J1-3) .................................................... | 2-22 |
| - | - |
| Link Ports (J4-7) .................................................................. | 2-23 |
| Power Supply Specifications ........................................................ | 2-23 |
| ADSP-TS201 EZ-KIT LITE BILL OF MATERIALS |  |
| ADSP-TS201S EZ-KIT LITE SCHEMATIC |  |
| Title Page ..................................................................................... | B-1 |
| Processor A ................................................................................... | B-2 |
| Processor B ................................................................................... | B-3 |
| Processor Link Ports ..................................................................... | B-4 |
| Processor Power ............................................................................ | B-5 |
| Configuration ............................................................................... | B-6 |
| Memory ....................................................................................... | B-7 |
| Audio In ....................................................................................... | B-8 |
| Audio Out .................................................................................... | B-9 |
| Reset/PB/LED ............................................................................ | B-10 |
| Expansion Interface .................................................................... | B-11 |
| JTAG/CPLD For Audio .............................................................. | B-12 |
| Power Page 1 .............................................................................. | B-13 |
| Power Page 2 .............................................................................. | B-14 |
| Processor Bypass Caps ................................................................. | B-15 |

INDEX

## PREFACE

Thank you for purchasing the ADSP-TS201S EZ-KIT Lite ® , Analog Devices (ADI) evaluation system for TigerSHARC ®  floating-point embedded processors.

The TigerSHARC processor is a static super scalar (SSS) architecture targeted at software-defined radio applications. In these wireless infrastructure applications, the TigerSHARC processor is replacing field-programmable gate arrays (FPGAs) in the chip rate processing applications for third generation cellular. The performance, flexibility, multiprocessing and IO capabilities of the TigerSHARC processor makes it superior to FPGA implementations.

The evaluation board is designed to be used in conjunction with the VisualDSP++ ®  development environment to test the capabilities of the ADSP-TS201S TigerSHARC processor. The VisualDSP++ development environment gives you the ability to perform advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and ADSP-TS201S assembly
- Load, run, step-in, step-out, step-over, halt, and set breakpoints in application program
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

Access to the ADSP-TS201S processor from a personal computer (PC) is achieved through a USB port or an optional JTAG emulator. The USB interface gives unrestricted access to the ADSP-TS201S processor and the evaluation board peripherals. Analog Devices JTAG emulators offer faster communication between the host PC and target hardware. Analog Devices carries a wide range of in-circuit emulation products. To learn more about Analog Devices emulators and processor development tools, go to http://www.analog.com/dsp/tools/ .

The ADSP-TS201S EZ-KIT Lite provides example programs to demonstrate the capabilities of the evaluation board.

<!-- image -->

L

The ADSP-TS201S EZ-KIT Lite installation is part of the VisualDSP++ installation. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for the first 90 days. For details about evaluation license restrictions after the 90 days, refer to 'Evaluation License Restrictions' on page 1-7.

Refer to the VisualDSP++ Installation Quick Reference Card for details.

The board features:

- Two Analog Devices ADSP-TS201S processors
- D 500 MHz core clock speed
- D Configurable core clock mode
- Analog Devices AD1871 96 kHz analog-to-digital converter
- D Line-in 3.5 mm stereo jack
- Analog Devices AD1854 96 kHz digital-to-analog converter
- D Line-out 3.5 mm stereo jack
- SDRAM memory
- D 32 MB (4 MB x 64)

- Flash memory
- D 512K main flash memory
- USB debugging interface
- Interface connectors
- D 14-pin emulator connector for JTAG interface
- D Low Voltage Differential Signaling (LVDS) link ports via RJ-45 connectors
- D Expansion interface connectors
- General-purpose IO
- D 4 push button flags (two for each processor)
- D 2 push button interrupts (one for each processor)
- D 4 LED FLAG outputs (two for each processor)
- Analog Devices ADP3331, ADP3336, ADP1864, ADP1821, and ADP1823 voltage regulators

The EZ-KIT Lite board contains two external memories: flash memory and SDRAM. The flash memory can be used to store user-specific boot code. By configuring the boot mode switch ( SW2 ) and programming the flash memory, the board can run as a stand-alone unit. The SDRAM is shared by both processors and can be used to store data external to the processors. For more information, see 'Memory Map' on page 1-7.

The EZ-KIT Lite board contains an audio interface, facilitating creation of audio signal processing applications.

Additionally, the EZ-KIT Lite board provides expansion connectors, allowing you to connect to the processor's external port (EP).

## Purpose of This Manual

The ADSP-TS201S EZ-KIT Lite Evaluation System Manual provides instructions for installing the product hardware (board). The text describes the operation and configuration of the board components and provides guidelines for running your own code on the ADSP-TS201S EZ-KIT Lite. Finally, a schematic and a bill of materials are provided as a reference for future designs.

The product software installation is detailed in the VisualDSP++ Installation Quick Reference Card .

## Intended Audience

The primary audience of this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture and instruction set. Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts (such as the ADSP-TS201 TigerSHARC Processor Hardware Reference and the ADSP-TS201 TigerSHARC Processor Programming Reference ) that describe your target architecture.

Programmers who are unfamiliar with VisualDSP++ should refer to the VisualDSP++ online Help and user's or getting started guides. For the locations of these documents, see 'Related Documents'.

## Manual Contents

The manual consists of:

- Chapter 1, 'Using ADSP-TS201S EZ-KIT Lite' on page 1-1 Provides information on the EZ-KIT Lite from a programmer's perspective and outlines the board's memory map.
- Chapter 2, 'ADSP-TS201S EZ-KIT Lite Hardware Reference' on page 2-1 Provides information on the hardware aspects of the EZ-KIT Lite.
- Appendix A, 'ADSP-TS201 EZ-KIT Lite Bill Of Materials' on page A-1 Provides a list of components used to manufacture the EZ-KIT Lite board.
- Appendix B, 'ADSP-TS201S EZ-KIT Lite Schematic' on page B-1 Provides the resources to allow EZ-KIT Lite board-level debugging or to use as a reference design.
- L folder on the installation

<!-- image -->

Appendix B now is part of the online Help. The PDF version of the ADSP-TS201S EZ-KIT Lite Evaluation System Manual is located in the Docs\EZ-KIT Lite Manuals CD. Alternatively, the schematic can be found on the Analog Devices Web site: www.analog.com/processors .

## What's New in This Manual

This edition of the ADSP-TS201S EZ-KIT Lite Evaluation System Manual documents ADSP-TS201S EZ-KIT Lite compliance with the RoHS and WEEE directives.

## Technical or Customer Support

You can reach Analog Devices, Inc. Customer Support in the following ways:

- Visit the Embedded Processing and DSP products Web site at http://www.analog.com/processors/technicalSupport
- E-mail tools questions to processor.tools.support@analog.com
- E-mail processor questions to processor.support@analog.com (World wide support) processor.europe@analog.com (Europe support) processor.china@analog.com (China support)
- Phone questions to 1-800-ANALOGD
- Contact your Analog Devices, Inc. local sales office or authorized distributor
- Send questions by mail to:

```
Analog Devices, Inc. One Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA
```

## Supported Processors

The ADSP-TS201S EZ-KIT Lite evaluation system supports the Analog Devices ADSP-TS201S TigerSHARC embedded processors.

## Product Information

You can obtain product information from the Analog Devices website, from the product CD-ROM, or from the printed publications (manuals).

Analog Devices is online at www.analog.com . Our Web site provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and embedded processors.

## MyAnalog.com

MyAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information on products you are interested in. You can also choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests. MyAnalog.com provides access to books, application notes, data sheets, code examples, and more.

## Registration:

Visit www.myanalog.com to sign up. Click Register to use MyAnalog.com. Registration takes about five minutes and serves as means for you to select the information you want to receive.

If you are already a registered user, just log on. Your user name is your e-mail address.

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
| ADSP-TS201S Embedded Processor Data Sheet | General functional description, pinout, and timing |
| ADSP-TS201 TigerSHARC Processor Hardware Reference | Description of internal processor architecture and all register functions |
| ADSP-TS201 TigerSHARC Processor Pro- gramming Reference | Description of all allowed processor assembly instructions |

Table 2. Related VisualDSP++ Publications

| Title | Description |
| - | - |
| VisualDSP++ User's Guide | Description of VisualDSP++ features and usage |
| VisualDSP++ Assembler and Preprocessor Manual | Description of the assembler function and com- mands |
| VisualDSP++ C/C++ Complier and Library Manual for TigerSHARC Processors | Description of the complier function and com- mands for TigerSHARC processors |

Table 2. Related VisualDSP++ Publications (Cont'd)

| Title | Description |
| - | - |
| VisualDSP++ Linker and Utilities Manual | Description of the linker function and commands |
| VisualDSP++ Loader and Utilities Manual | Description of the loader/splitter function and com- mands |

All documentation is available online. Most documentation is available in printed form.

<!-- image -->

If you plan to use the EZ-KIT Lite board in conjunction with a JTAG emulator, also refer to the documentation that accompanies the emulator.

Visit the Technical Library Web site to access all processor and tools manuals and data sheets:

http://www.analog.com/processors/technicalSupport/technicalLibrary/ .

## Online Technical Documentation

Online documentation comprises the VisualDSP++ Help system, software tools manuals, hardware tools manuals, processor manuals, the Dinkum Abridged C++ library, and Flexible License Manager (FlexLM) network license manager software documentation. You can easily search across the entire VisualDSP++ documentation set for any topic of interest. For easy printing, supplementary .pdf files of most manuals are provided in the Docs folder on the VisualDSP++ installation CD.

Each documentation file type is described as follows.

If documentation is not installed on your system as part of the software installation, you can add it from the VisualDSP++ CD at any time by running the Tools installation. Access the online documentation from the VisualDSP++ environment, Windows ®  Explorer, or the Analog Devices Web site.

| File | Description |
| - | - |
| .chm | Help system files and manuals in Help format |
| .htm or .html | Dinkum Abridged C++ library and FlexLM network license manager software doc- umentation. Viewing and printing the .html files requires a browser, such as Internet Explorer 5.01 (or higher). |
| .pdf | VisualDSP++ and processor manuals in Portable Documentation Format (PDF). Viewing and printing the .pdf files requires a PDF reader, such as Adobe Acrobat Reader (4.0 or higher). |

## Accessing Documentation From VisualDSP++

To view VisualDSP++ Help, click on the Help menu item or go to the Windows task bar and navigate to the VisualDSP++ documentation via the Start menu.

To view ADSP-TS201S EZ-KIT Lite Help, which is part of the VisualDSP++ Help system, use the Contents or Search tab of the Help window.

## Accessing Documentation From Windows

In addition to any shortcuts you may have constructed, there are many ways to open VisualDSP++ online Help or the supplementary documentation from Windows.

Help system files ( .chm ) are located in the Help folder, and .pdf files are located in the Docs folder of your VisualDSP++ installation CD-ROM. The Docs folder also contains the Dinkum Abridged C++ library and the FlexLM network license manager software documentation.

Your software installation kit includes online Help as part of the Windows ®  interface. These help files provide information about VisualDSP++ and the ADSP-TS201S EZ-KIT Lite evaluation system.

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

## 1 USING ADSP-TS201S EZ-KIT LITE

This chapter provides specific information to assist you with development of programs for the ADSP-TS201S EZ-KIT Lite evaluation system.

The information appears in the following sections.

- 'Package Contents' on page 1-2 Lists the items contained in your ADSP-TS201S EZ-KIT Lite package.
- 'Default Configuration' on page 1-3 Shows the default configuration of the ADSP-TS201S EZ-KIT Lite.
- 'Installation and Session Startup' on page 1-5 Instructs how to start a new or open an existing ADSP-TS201SEZ-KIT Lite session using VisualDSP++.
- 'Evaluation License Restrictions' on page 1-7 Describes the restrictions of the VisualDSP++ demo license shipped with the EZ-KIT Lite.
- 'Memory Map' on page 1-7 Describes the ADSP-TS201S EZ-KIT Lite board's memory map.
- 'SDRAM Interface' on page 1-8 Defines the register values needed to configure the external memory for SDRAM access.
- 'Flash Memory' on page 1-9 Describes how to program and use the flash memory.

- 'Programmable FLAG Pins' on page 1-10 Describes the function and use of the programmable flag pins on the EZ-KIT Lite evaluation system.
- 'Interrupt Pins' on page 1-11 Describes the function and use of the interrupt pins on the EZ-KIT Lite evaluation system.
- 'Audio Interface' on page 1-12 Describes how to use and configure the audio interface.
- 'Processor Link Ports' on page 1-13 Describes how to use and configure the link ports.

·

'Example Programs' on page 1-13

Provides information about the example programs included in the

ADSP-TS201S EZ-KIT Lite evaluation system.

- 'Flash Programmer Utility' on page 1-14 Provides information on the Flash Programmer utility included with VisualDSP++.

For information on the graphical user interface, including the boot loading, target options, and other facilities of the EZ-KIT Lite system, refer to the online Help.

For detailed information about programming the ADSP-TS201S TigerSHARC processor, see the documents referred to as 'Related Documents'.

## Package Contents

Your ADSP-TS201S EZ-KIT Lite package contains the following items.

- ADSP-TS201S EZ-KIT Lite board
- VisualDSP++ Installation Quick Reference Card

- ADSP-TS201S EZ-KIT Lite Evaluation System Manual (this document)
- CD containing:
- D VisualDSP++ software
- D ADSP-TS201 EZ-KIT Lite debug software
- D USB driver files
- D Example programs
- Universal 7.5V DC power supply
- USB 2.0 cable
- Registration card (please fill out and return)

If any item is missing, contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc.

## Default Configuration

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

The ADSP-TS201S EZ-KIT Lite board is designed to run outside your personal computer as a stand-alone unit. You do not have to open your computer case.

When removing the EZ-KIT Lite board from the package, handle the board carefully to avoid the discharge of static electricity, which may damage some components. Figure 1-1 shows the default DIP switches, connector locations, and LEDs used in installation. Confirm that your board is set up in the default configuration before using the board.

Figure 1-1. EZ-KIT Lite Hardware Setup

<!-- image -->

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
- From the Session menu, Connect to Target . Then click New Session from the Session List dialog box.
4. The Select Processor page of the wizard appears on the screen. Ensure TigerSHARC is selected in Processor family . In Choose a target processor , select ADSP-TS201 . Click Next .

5. The Select Connection Type page of the wizard appears on the screen. Select EZ-KIT Lite and click Next .
6. The Select Platform page of the wizard appears on the screen. In the Select your platform list, select ADSP-TS201S EZ-KIT Lite via Debug Agent . In Session name , highlight or specify the session name.

The session name can be a string of any length; although, the box displays approximately 32 characters. The session name can include space characters. If you do not specify a session name, VisualDSP++ creates a session name by combining the name of the selected platform with the selected processor. The only way to change a session name later is to delete the session and to open a new session.

## Click Next .

7. The Finish page of the wizard appears on the screen. The page displays your selections. If you are satisfied, click Finish . If not, click Back to make changes.

<!-- image -->

L

To disconnect from a session, click the disconnect button or select Session -&gt; Disconnect from Target .

<!-- image -->

To delete a session, select Session -&gt; Session List . Select the session name from the list and click Delete . Click OK .

## Evaluation License Restrictions

The ADSP-TS201S EZ-KIT Lite installation is part of the VisualDSP++ installation. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for the first 90 days. Once the initial unrestricted 90-day evaluation license expires:

- VisualDSP++ allows a connection to the ADSP-TS201S EZ-KIT Lite via the USB debug agent interface only. Connections to simulators and emulation products are no longer allowed.
- The linker restricts a user program to 128K words of internal memory for code space with no restrictions for data space.

Refer to the VisualDSP++ Installation Quick Reference Card for details.

## Memory Map

The ADSP-TS201S processor has 24 Mbits of internal memory that can be used for program storage or data storage. The configuration of internal memory is detailed in the ADSP-TS201 TigerSHARC Processor Hardware Reference .

The ADSP-TS201S EZ-KIT Lite board contains 512K x 8-bit of external flash memory. The memory is divided into eight uniform 64 Kb sections. This memory connects to the processor's ~BMS and ~MSO pins. The flash memory can be accessed in boot memory space as well as the external memory bank zero space.

The board also contains 4M x 64-bit of external SDRAM memory. The SDRAM memory connects to the processor's SDRAM interface.

Table 1-1. EZ-KIT Lite Evaluation Board Memory Map

| Start Address | Start Address | Start Address | End Address | Content |
| - | - | - | - | - |
| Internal Memory | 0x0000 | 0000 | 0x 0001 FFFF | Internal memory 0 |
| Internal Memory | 0x0004 | 0000 | 0x0005 FFFF | Internal memory 2 |
| Internal Memory | 0x0008 | 0000 | 0x0009 FFFF | Internal memory 4 |
| Internal Memory | 0x000C | 0000 | 0x000D FFFF | Internal memory 6 |
| Internal Memory | 0x0010 | 0000 | 0x0011 FFFF | Internal memory 8 |
| Internal Memory | 0x0014 | 0000 | 0x0015 FFFF | Internal memory 10 |
| Internal Memory | 0x001E | 0000 | 0x001E 03FF | Internal registers |
| Internal Memory | 0x001F | 0000 | 0x001F 03FF | SOC registers |
| Internal Memory | 0x0C00 | 0000 | 0x0FFF FFFF | Broadcast |
| Internal Memory | 0x1000 | 0000 | 0x13FF FFFF | Processor ID 0 |
| Internal Memory | 0x1400 | 0000 | 0x17FF FFFF | Processor ID 1 |
| External Memory | 0x3000 | 0000 | 0x37FF FFFF | External memory space bank 0 ( ~MS0 ); ~MS0 includes flash memory which ends at 0x3007 FFFF . |
| External Memory | 0x3800 | 0000 | 0x39FF FFFF | External memory space bank 1 |
| External Memory | 0x4000 | 0000 | 0x43FF FFFF | External memory space ( MSSD0 ); MSSD0 includes SDRAM which ends at 0x407F FFFF. |
| External Memory | 0x8000 | 0000 | 0xFFFF FFFF | Host |

## SDRAM Interface

The SDRAM on the EZ-KIT Lite evaluation board is 32 MB. To access SDRAM, the SYSCON and SDRCON registers must be configured properly. The SDRAM default values are:

- SYSCON = 0x00189067
- SDRCON = 0x00005983

For the supplied memory, the SDRCON register should be configured as follows:

- SDRAM enable, CAS latency of two cycles
- Pipe depth of zero, page boundary of 256 words
- Refresh rate of every 3700 cycles, precharge to RAS of two cycles
- RAS to precharge of five cycles
- Init sequence is MRS cycle follows refresh

<!-- image -->

[ The SYSCON and SDRCON registers define bus control configuration. They can be written only once after reset and cannot be changed during system operation.

<!-- image -->

L

In emulation space, the SYSCON and the SDRCON registers can be written to as many times as needed. The USB debug monitor operates in emulation space and allows 'always writable' mode for these registers.

## Flash Memory

The AT49BV040 chip provides a total of 512K x 8-bits of external flash memory, arranged into eight uniform 64 Kb memory blocks. The block addresses are shown in Table 1-2.

Table 1-2. Flash Memory Map

| Start Address | End Address | Content |
| - | - | - |
| 0x3000 0000 | 0x3000 FFFF | Uniform block 0 |
| 0x3001 0000 | 0x3001 FFFF | Uniform block 1 |
| 0x3002 0000 | 0x3002 FFFF | Uniform block 2 |
| 0x3003 0000 | 0x3003 FFFF | Uniform block 3 |

Table 1-2. Flash Memory Map (Cont'd)

| Start Address | End Address | Content |
| - | - | - |
| 0x3004 0000 | 0x3004 FFFF | Uniform block 4 |
| 0x3005 0000 | 0x3005 FFFF | Uniform block 5 |
| 0x3006 0000 | 0x3006 FFFF | Uniform block 6 |
| 0x3007 0000 | 0x3007 FFFF | Uniform block 7 |

To program the flash memory with your boot code, first create a loader file from your processor code. You set up the loader in VisualDSP++ depending on how you plan to boot the flash. For information on creating a loader file, refer to VisualDSP++ online help and the VisualDSP++ Loader and Utilities Manual .

Next, the loader file must be programmed into the flash memory. This can be done using the VisualDSP++ Flash Programmer utility (see online Help).

## Programmable FLAG Pins

Each ADSP-TS201S processor has four programmable flag pins. Two flag pins from each processor ( FLAG0 and FLAG1 ) allow interaction with the running program through the use of a switch ( SW6-9 ). The FLAG2 and FLAG3 pins from each processor are connected to LEDs ( LED3-6 ).

After the processor is reset, the programmable flags are configured as inputs. The direction of each programmable FLAG is configured in the FLAGREG register. If the flag is configured for output, the value of the flag pin is set in the FLAGREG register. If the flag is configured for input, the value on the flag pin is read from the SQSTAT register. Programmable flags are summarized in Table 1-3. For more information on how to configure the programmable flag pins, see the ADSP-TS201S TigerSHARC Processor Hardware Reference .

Table 1-3. Programmable FLAG Pin Summary

| FLAG | Connection | Description |
| - | - | - |
| FLAG0_A | SW9 | The FLAG0 and FLAG1 pins connect to the push buttons to supply feedback for program execution. For instance, you can write user input to trigger a routine when the push button is pressed. |
| FLAG1_A | SW8 | The FLAG0 and FLAG1 pins connect to the push buttons to supply feedback for program execution. For instance, you can write user input to trigger a routine when the push button is pressed. |
| FLAG0_B | SW6 | The FLAG0 and FLAG1 pins connect to the push buttons to supply feedback for program execution. For instance, you can write user input to trigger a routine when the push button is pressed. |
| FLAG1_B | SW7 | The FLAG0 and FLAG1 pins connect to the push buttons to supply feedback for program execution. For instance, you can write user input to trigger a routine when the push button is pressed. |
| FLAG2_A | LED4 | The FLAG2 and FLAG3 pins connect to the LEDs to sup- ply feedback during program execution. |
| FLAG3_A | LED6 | The FLAG2 and FLAG3 pins connect to the LEDs to sup- ply feedback during program execution. |
| FLAG2_B | LED5 | The FLAG2 and FLAG3 pins connect to the LEDs to sup- ply feedback during program execution. |
| FLAG3_B | LED3 | The FLAG2 and FLAG3 pins connect to the LEDs to sup- ply feedback during program execution. |

## Interrupt Pins

The ADSP-TS201S processor includes four interrupt pins ( IRQ3-0 ) for interaction with the running program. One external interrupt from each processor is directly accessible through push buttons SW4 and SW5 on the EZ-KIT Lite board. Interrupts are summarized in Table 1-4. For more information on configuring the interrupt pins, see the ADSP-TS201S TigerSHARC Processor Hardware Reference .

Table 1-4. Interrupt Pin Summary

| Interrupt | Connection | Description |
| - | - | - |
| IRQ0_A | SW4 | The IRQ0 interrupt connects to push buttons to supply feed- back for program execution. For instance, you can write your code to perform a different function when an interrupt is detected. |
| IRQ0_B | SW5 | The IRQ0 interrupt connects to push buttons to supply feed- back for program execution. For instance, you can write your code to perform a different function when an interrupt is detected. |

## Audio Interface

The audio interface of the EZ-KIT Lite board allows you to interface with the board's analog-to-digital converter (ADC) and digital-to-analog converter (DAC). The audio interface consists of two main ICs: AD1871 and AD1854.

The AD1871 is a stereo audio ADC intended for digital audio applications requiring high-performance analog-to-digital conversion. The AD1871 provides 97 dB THD+N and 107 dB dynamic range.

The AD1854 is a high-performance, single-chip stereo, audio DAC delivering 113 dB dynamic range and 112 dB SNR at a 48 kHz sample rate.

Because the ADSP-TS201S processor does not have any SPORTs, a Xilinx complex programmable logic device (CPLD) generates the audio interface control signals between the processor and the audio circuit. Setting the FLAG3 signal of processor A high enables the audio interface inside of the CPLD. Once the audio interface has been enabled, the audio data can be transferred to and from the processor by generating a DMAR0 cycle. The audio data interfaces with the processor via the lowest 24 bits of the data bus ( D23-0 ).

A CPLD IO connector ( P6 ) has been added to allow a user to connect to the CPLD and the external port of the  ADSP-TS201S (DSP A) processor. Refer to the schematic for information on how the connector is wired to the CPLD. Refer to the audio example program included in the EZ-KIT Lite's installation directory for more information on how to use the audio interface. Refer to 'Audio (J9 and J10)' on page 2-21 for information about the audio connectors.

## Processor Link Ports

The link ports on the ADSP-TS201S processor uses Low Voltage Differential Signaling (LVDS) to communicate with each other. Each processor has a TX (transmit) port and RX (receive) port for each of its link ports. The RJ-45 connectors, J4-5 , are the TX and RX ports for processor A. Similarly, J6-7 are TX and RX for processor B. The TX and RX of one processor's link ports should be respectively connected to RX and TX of another processor's link ports. In this manner, the TX of one processor connects to the RX of the other processor.

Connect the link ports with a standard CAT 5E networking cable. The length of the cable may affect the maximum frequency at which the data can be transferred. Refer to the ADSP-TS201S embedded processor data sheet at http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

There are four link ports on each of the processors on the EZ-KIT Lite. For each processor, the Link Port 0 transmit signals are connected to the receive of the same Link Port 0 signals. Link ports 2 and 3 connect the transmit of one processor to the receive of the other processor.

## Example Programs

Example programs are provided with the ADSP-TS201S EZ-KIT Lite to demonstrate various capabilities of the evaluation board. These programs are installed with the EZ-KIT Lite software and can be found in the …\TS\Examples\ADSP-TS201 EZ-KIT Lite subdirectory of the VisualDSP++ installation directory. Please refer to the readme file provided with each example program for more information.

<!-- image -->

When running the examples, do not change the BGEN or NMOD (8 or 9) bits in the SQCTL register. The change can disable communications with the host.

## Flash Programmer Utility

The ADSP-TS201S EZ-KIT Lite evaluation system includes a Flash Programmer utility. The utility allows you to program the flash memory on the EZ-KIT Lite. The Flash Programmer is installed with VisualDSP++. Once the utility is installed, it is accessible from the Tools pull-down menu.

For more information on the Flash Programmer utility, refer to the online Help.

## 2 ADSP-TS201S EZ-KIT LITE HARDWARE REFERENCE

This chapter describes the hardware design of the ADSP-TS201S EZ-KIT Lite board. The following topics are covered.

- 'System Architecture' on page 2-2 Describes the configuration of the ADSP-TS201S processor and explains how the board components interface with the EZ-KIT Lite.
- 'Switch Settings' on page 2-5 Shows the location and describes the function of each configuration DIP switch.
- 'Configuration Resistors' on page 2-10 Shows the location and describes the function of each configuration resistor.

Shows the location and describes the function of the LEDs and

- 'LEDs and Push Buttons' on page 2-16 push buttons.
- 'Connectors' on page 2-20 Shows the location of and gives the part number for all of the connectors on the board. In addition, provides the manufacturer and part number information for the mating parts.
- 'Power Supply Specifications' on page 2-23 Describes the power connector.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Lite board.

Figure 2-1. System Architecture

<!-- image -->

This EZ-KIT Lite has been designed to demonstrate the capabilities of the ADSP-TS201S TigerSHARC processor. The processor is powered by three separate regulators for the core, internal DRAM, and IO. The pro- cessor core voltage is set to 1.05V. The internal DRAM is powered by an external 1.5V regulator. Finally, the external interface (IO) operates at 2.5V but can accept up to 3.3V levels.

A 20 MHz SMT oscillator, in conjunction with a clock generator set to 5x, supply the input clock to the processors. The speed at which the core operates is determined by pull-up and pull-down resistors on both the clock generator ( U1 ) and the SCLKRAT2-0 bit of each of the processors. For more information, see 'Clock Mode Settings' on page 2-12. By default, the processor core runs at 500 MHz (20 MHz x 5 ( U1 ) x 5 ( SCLKRAT ) =500 MHz).

## External Port

The external port (EP) connects to a 512K x 8-bit flash memory. The flash memory connects to the boot memory select ( ~BMS ) and memory bank 0 ( ~MS0 ) pins. The flash can be used to boot the processor as well as to store information during normal operation. Refer to 'Flash Memory' on page 1-9 for more information.

The EP also connects to a 4MB x 64-bit SDRAM. Refer to 'SDRAM Interface' on page 1-8 for more information.

## Expansion Interface

The expansion interface consists of three connectors. The following table shows the interfaces each connector provides. For the exact pinout of the connectors, refer to 'Expansion Interface' on page B-11.

Table 2-1. Expansion Interface Connectors

| Connector | Interfaces |
| - | - |
| J1 | 5V, GND , address, data |

Table 2-1. Expansion Interface Connectors (Cont'd)

| Connector | Interfaces |
| - | - |
| J2 | 2.5V, GND , SDRAM control signals, flags, IRQs, timers, data |
| J3 | GND , reset, DMA, memory control, CLKOUT , Link Ports signals |

When you use the expansion interface, limits to the current and to the interface speed must be taken into consideration. The maximum current limit depends on the regulator capabilities. Additional circuitry can also add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

L

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## JTAG Emulation Port

The JTAG emulation port allows an emulator to access the processor's internal and external memory, as well as the special function registers through a 14-pin header. See 'JTAG (ZP4)' on page 2-21 for more information about the JTAG connector. To learn more about available emulators, contact Analog Devices as described in 'Product Information'.

For more information about the JTAG interface and JTAG custom board design, refer to EE-68 found at the Analog Devices Web site.

## Switch Settings

This section describes the function of the DIP switches SW1 , SW2 , and SW10 . The locations and default settings of the switches are shown in Figure 2-2.

Figure 2-2. Switch Locations

<!-- image -->

## Audio Amplification Selection (SW1)

The SW1 switch determines the amplification of right and left signals connected to the LINE IN connector J9 . A non-powered electret microphone can be used by simply varying the switch setting to the values shown in Table 2-2. An amplification gain of a factor of 10 can be achieved by setting the switch into electret microphone use.

## Switch Settings

Table 2-2. Audio Amplification Selection (SW1)

| Position 1 | Position 2 | Position 3 | Position 4 | Audio Amplification Mode |
| - | - | - | - | - |
| OFF | OFF | ON | ON | No amplification (default) |
| ON | ON | OFF | OFF | For electret microphone use |

## Processor Mode Selections (SW2)

The SW2 switch configures several processor strap pins, which in turn, set the processor's operating modes after power up or hard reset:

- 'Processor Boot Strap Settings'
- 'SYSCON/SDRCON Mode Settings'
- 'Interrupt Enable Settings'
- 'Link Port Width Settings'

Do not change the switch settings while power is being applied to the board. Many of the strap pin settings can be re-configured in software after the processor is powered up. Refer to the ADSP-TS201S processor data sheet at http://www.analog.com/Uploaded-

Files/Data\_Sheets/ADSP\_TS201S.pdf for more information.

## Processor Boot Strap Settings

Position 1 of the SW2 switch determines how the processor boots. Table 2-3 shows the available boot mode settings. Refer to the ADSP-TS201S processor data sheet at http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

Table 2-3. Processor Boot Strap Settings (SW2 Position 1)

| SW2 Position 1 | Boot Mode |
| - | - |
| OFF | EPROM boot (default) |
| ON | External boot or link port boot |

## SYSCON/SDRCON Mode Settings

Position 2 of the SW2 switch determines how the processor handles writes to the SYSCON and SDRCON registers. Table 2-4 shows the available settings for each write type. Refer to the ADSP-TS201S processor data sheet at http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

Table 2-4. SYSCON/SRDCON Mode Settings (SW2 Position 2)

| Position 2 | SYSCON/SDRCON Mode |
| - | - |
| OFF | SYSCON/SDRCON one-time writable (default) |
| ON | SYSCON/SDRCON always writable |

<!-- image -->

L

In emulation space, the SYSCON and SDRCON registers can be written to as many times as needed. The USB debug monitor operates in emulation space and allows 'always writable' mode for these registers.

## Switch Settings

## Interrupt Enable Settings

Positions 3 and 5 of the SW2 switch determine how each of the processors handles interrupts. Table 2-5 and Table 2-6 show the available interrupt settings. Refer to the ADSP-TS201S processor data sheet at http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

Table 2-5. Interrupt Enable Settings (SW2 Position 3)

| SW2 Position 3 | Interrupt Enable Mode for Processor A (U11) |
| - | - |
| OFF | Disable interrupts, level-sensitive mode (default) |
| ON | Enable interrupts, edge-sensitive mode |

Table 2-6. Interrupt Enable Settings (SW2 Position 5)

| SW2 Position 5 | Interrupt Enable Mode for Processor B (U12) |
| - | - |
| OFF | Disable interrupts, level-sensitive mode (default) |
| ON | Enable interrupts, edge-sensitive mode |

## Link Port Width Settings

Positions 4 and 6 of the SW2 switch determine the link port data width. Table 2-7 and Table 2-8 show the available settings for the two types of link port data widths. Refer to the ADSP-TS201S processor data sheet at http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

Table 2-7. Link Port Width Settings (SW2 Position 4)

| SW2 Position 4 | Link Port Data Width for Processor A (U11) |
| - | - |
| OFF | 1-bit link port data width (default) |
| ON | 4-bit link port data width |

Table 2-8. Link Port Width Settings (SW2 Position 6)

| SW2 Position 6 | Link Port Data Width for Processor B (U12) |
| - | - |
| OFF | 1-bit link port data width (default) |
| ON | 4-bit link port data width |

## FLAGs and IRQs Switch Settings (SW10)

The SW10 switch determines the source of the flag and IRQ signals connected to each of the prospective processors. The source can be modified to drive the nets by either a push button switch or an external source via the expansion header. Refer to 'Programmable FLAG Push Buttons (SW6-9)' and 'Interrupt Push Buttons (SW4 and SW5)' on page 2-19 for information on the flags, IRQs, and associated push buttons. Table 2-9 shows the available flag and interrupt source settings.

Table 2-9. FLAGs and IRQs Switch Settings (SW10)

| DSP A | DSP A | DSP B | DSP B | DSP A | DSP B | Use With |
| - | - | - | - | - | - | - |
| Position 1 (FLAG0) | Position 2 (FLAG1) | Position 3 (FLAG0) | Position 4 (FLAG1) | Position 5 (IRQ0) | Position 6 (IRQ0) | Use With |
| OFF | OFF | OFF | OFF | OFF | OFF | External source |
| ON 1 | ON | ON | ON | ON | ON | On-board push button switch |

1 Default settings

## Configuration Resistors

This section describes the configuration resistors of the two TigerSHARC processors. The locations of the configuration resistors and their respective default settings are shown in Figure 2-3.

Figure 2-3. Resistor Locations (Bottom View of the Board)

<!-- image -->

## Processor ID Settings

The two ADSP-TS201S processors on the EZ-KIT Lite are factory-configured to set the processor A to an ID value of zero and processor B to an ID value of one. This means that in the cluster, processor A is the master.

Although it is not recommended, the ID value of each processor can be varied by placing 500 Ohm resistors in the appropriate position. Table 2-10 and Table 2-11 show the available ID settings.

<!-- image -->

L

The EZ-KIT Lite must have a processor with the processor ID set to zero ( 0 ) on the board. ID0 must be present in order to allow initialization of SDRAM external memory. Internal pull-up or pull-downs on certain pins, such as memory interface and bus arbitration, are enabled only when the ID=(000) . Refer to the ADSP-TS201S TigerSHARC Processor Hardware Reference for more information.

Table 2-10. Processor A ID Pins Configuration

| R115 (Net: ID2_A) | R117 (Net: ID1_A) | R120 (Net: ID0_A) | ID[2:0] Value |
| - | - | - | - |
| Not populated 1 | Not populated | Not populated | 0 |
| Not populated | Not populated | Populated | 1 |
| Not populated | Populated | Not populated | 2 |
| Not populated | Populated | Populated | 3 |
| Populated | Not populated | Not populated | 4 |
| Populated | Not populated | Populated | 5 |
| Populated | Populated | Not populated | 6 |
| Populated | Populated | Populated | 7 |

Table 2-11. Processor B ID Pins Configuration

| R122 (Net: ID2_B) | R123 (Net: ID1_B) | R124 (Net: ID0_B) | ID[2:0] Value |
| - | - | - | - |
| Not populated | Not populated | Not populated | 0 |
| Not populated 1 | Not populated | Populated | 1 |
| Not populated | Populated | Not populated | 2 |

Table 2-11. Processor B ID Pins Configuration (Cont'd)

| R122 (Net: ID2_B) | R123 (Net: ID1_B) | R124 (Net: ID0_B) | ID[2:0] Value |
| - | - | - | - |
| Not populated | Populated | Populated | 3 |
| Populated | Not populated | Not populated | 4 |
| Populated | Not populated | Populated | 5 |
| Populated | Populated | Not populated | 6 |
| Populated | Populated | Populated | 7 |

1 Default settings

## Clock Mode Settings

The resistors on the clock generator ( U1 ) and the resistors on the SCLKRAT2-0 pins of each of the processors determine the frequency at which the two processors operate. The frequency supplied to CLKIN of the processor also can be changed by replacing the 20 MHz oscillator ( U18 ) shipped with the board with a different oscillator. Ensure that the selected clock mode and frequency do not exceed the minimum and maximum specifications of the ADSP-TS201S processor as noted in the product data sheet.

The final frequency at which the processors operate is determined by the following equation:

```
(Freq of U18)*(Mult Factor of U1)*(Mult Factor of SCLKRAT pins) = Final Oper Freq
```

The default frequency factory setting is 20 MHz*5*5 = 500 MHz .

## ADSP-TS201S EZ-KIT Lite Hardware Reference

Table 2-12 through Table 2-14 show the resistor settings for the clock generator and the SCLKRAT pins. For more information on the clock modes, see the ADSP-TS201S processor data sheet at

http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf .

Table 2-12. Clock Generator (U1) Settings

| R215 | R224 | R3 | R223 | Multiplication Factor |
| - | - | - | - | - |
| Not populated | Populated | Not populated | Populated | 2 |
| Not populated | Populated | Populated | Populated | 3 |
| Not populated | Populated | Populated | Not populated | 4 |
| Populated | Populated | Not populated | Populated | 4.25 |
| Populated 1 | Populated | Populated | Populated | 5 |
| Populated | Populated | Populated | Not populated | 6 |
| Populated | Not populated | Not populated | Populated | 6.25 |
| Populated | Not populated | Populated | Populated | 8 |
| Populated | Not populated | Populated | Not populated | Reserved (test mode) |

Table 2-13. SCLK Ratio Settings for Processor A

| R128 (SCLKRAT2) | R127 (SCLKRAT1) | R133 (SCLKRAT0) | Multiplication Factor |
| - | - | - | - |
| Not populated | Not populated | Not populated | 4 |
| Not populated 1 | Not populated | Populated | 5 |
| Not populated | Populated | Not populated | 6 |
| Not populated | Populated | Populated | 7 |
| Populated | Not populated | Not populated | 8 |
| Populated | Not populated | Populated | 10 |

## Configuration Resistors

Table 2-13. SCLK Ratio Settings for Processor A

| R128 (SCLKRAT2) | R127 (SCLKRAT1) | R133 (SCLKRAT0) | Multiplication Factor |
| - | - | - | - |
| Populated | Populated | Not populated | 12 |
| Populated | Populated | Populated | Reserved |

Table 2-14. SCLK Ratio Settings for Processor B

| R126 (SCLKRAT2) | R125 (SCLKRAT1) | R45 (SCLKRAT0) | Multiplication Factor |
| - | - | - | - |
| Not populated | Not populated | Not populated | 4 |
| Not populated 1 | Not populated | Populated | 5 |
| Not populated | Populated | Not populated | 6 |
| Not populated | Populated | Populated | 7 |
| Populated | Not populated | Not populated | 8 |
| Populated | Not populated | Populated | 10 |
| Populated | Populated | Not populated | 12 |
| Populated | Populated | Populated | Reserved |

<!-- image -->

L

The processor A and processor B SCLK ratios must be of the same value.

## Control Impedance Selection

The CONTROLIMP1 and CONTROLIMP0 resistors set the impedance and driver mode of the processors, as described in Table 2-15. The resistors are used together with the drive strength pins to determine the actual impedance and drive strength. Refer to the ADSP-TS201S processor data sheet at http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

Table 2-15. Control Impedance Selection

| R143 (CONTROLIMP1) | R131 (CONTROLIMP0) | Driver Mode |
| - | - | - |
| Populated 1 | Not populated | Normal |
| Populated | Populated | Pulse mode |
| Not populated | Not populated | A/D mode |
| Not populated | Populated | Pulse mode, A/D mode |

## Drive Strength Selection

The DS2-0 pins of each processor determine the digital drive strength as described in Table 2-16 and Table 2-17. Refer to the ADSP-TS201S processor data sheet at

http://www.analog.com/UploadedFiles/Data\_Sheets/ADSP\_TS201S.pdf for more information.

Table 2-16. Drive Strength Setting for Processor A

| R136 (DS2) | R132 (DS1) | R135 (DS0) | Drive Strength | Output Impedance |
| - | - | - | - | - |
| Populated | Not populated | Populated | 11.1% | 26 Ohm |
| Populated | Not populated | Not populated | 23.8% | 32 Ohm |
| Populated | Populated | Populated | 36.5% | 40 Ohm |
| Populated | Populated | Not populated | 49.2% | 50 Ohm |
| Not populated | Not populated | Populated | 61.9% | 62 Ohm |
| Not populated 1 | Not populated | Not populated | 74.6% | 70 Ohm |
| Not populated | Populated | Populated | 87.3% | 96 Ohm |
| Not populated | Populated | Not populated | 100% | 120 Ohm |

Table 2-17. Drive Strength Setting for Processor B

| R138 (DS2) | R139 (DS1) | R137 (DS0) | Drive Strength | Output Impedance |
| - | - | - | - | - |
| Populated | Not populated | Populated | 11.1% | 26 Ohm |
| Populated | Not populated | Not populated | 23.8% | 32 Ohm |
| Populated | Populated | Populated | 36.5% | 40 Ohm |
| Populated | Populated | Not populated | 49.2% | 52 Ohm |
| Not populated | Not populated | Populated | 61.9% | 62 Ohm |
| Not populated 1 | Not populated | Not populated | 74.6% | 70 Ohm |
| Not populated | Populated | Populated | 87.3% | 96 Ohm |
| Not populated | Populated | Not populated | 100% | 120 Ohm |

## LEDs and Push Buttons

This section describes the function of the LEDs and push buttons. Figure 2-4 shows the locations of the LEDs and push buttons.

## Power LED (LED1)

The green LED, LED1 , indicates that power is being supplied properly to the board.

## Reset LED (LED8)

When LED8 is lit, it indicates that the master reset of all the major ICs is active.

Figure 2-4. LED and Push Button Locations

<!-- image -->

## FLAG LEDs (LED3-6)

The flag LEDs connect to the processor's programmable FLAG pins ( FLAG2 and FLAG3 ). The LEDs are active high and are lit by an output of ' 1 ' from the processor. Refer to 'Programmable FLAG Pins' on page 1-10 for information on how to utilize the flags when programming the processor. Table 2-18 shows the FLAG signals and corresponding LEDs.

Table 2-18. FLAG LEDs

| FLAG Pin | LED Reference Designator | FLAG Pin | LED Reference Designator |
| - | - | - | - |
| FLAG2_A | LED4 | FLAG2_B | LED5 |
| FLAG3_A | LED6 | FLAG3_B | LED3 |

## USB Monitor LED (ZLED3)

The USB monitor LED indicates that USB communication has been initialized successfully, allowing you to connect to the processor using VisualDSP++. If ZLED3 is not lit, try resetting the board and/or reinstalling the USB driver.

<!-- image -->

L

When VisualDSP++ is communicating with the EZ-KIT Lite target board, the LED can flicker, indicating communications handshake.

## Programmable FLAG Push Buttons (SW6-9)

Four push buttons are provided for general-purpose user input. The SW6-9 push buttons connect to the processor's programmable FLAG pins. The push buttons are active high and when pressed, send a high ( 1 ) to the processor. Refer to 'Programmable FLAG Pins' on page 1-10 for more information on how to use the flags. Table 2-19 shows the FLAG signals and corresponding switches.

Table 2-19. FLAG Push Buttons

| FLAG Pin | Push Button Reference Designator |
| - | - |
| FLAG0_A | SW9 |
| FLAG1_A | SW8 |
| FLAG0_B | SW6 |
| FLAG1_B | SW7 |

## Interrupt Push Buttons (SW4 and SW5)

Two push buttons, SW4 and SW5 , are provided for user interrupts. The push buttons connect to the processor's interrupt pins. The push buttons are active low and, when pressed, send a low ( 0 ) to the processor. Refer to 'Interrupt Pins' on page 1-11 for more information on how to use the interrupts. Table 2-20 shows the interrupt signals and corresponding switches.

Table 2-20. Interrupt Push Buttons

| Interrupt Pin | Push Button Reference Designator |
| - | - |
| IRQ0_A | SW4 |
| IRQ0_B | SW5 |

## Reset Push Button (SW3)

The RESET push button, SW3 , resets all ICs on the board, except the USB interface after it has been configured.

## Connectors

This section describes the connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-5.

Figure 2-5. Connector Locations

<!-- image -->

## Audio (J9 and J10)

There are two 3.5 mm stereo audio jacks.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 3.5 mm stereo jack | A/D ELECTRONICS | ST-323-5 |
| Mating Connector | Mating Connector | Mating Connector |
| 3.5 mm stereo plug to 3.5 mm stereo cable | RADIO SHACK | L12-2397A |

## Power (J8)

The power connector provides all the power necessary to operate the EZ-KIT Lite board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2.5 mm power jack | SWITCHCRAFT | RAPC712X |
|  | DIGI-KEY | RAPC712X-ND |
| Mating Power Supply (shipped with the EZ-KIT Lite) | Mating Power Supply (shipped with the EZ-KIT Lite) | Mating Power Supply (shipped with the EZ-KIT Lite) |
| 7.5V power supply | CUI | DTS075400UDC-P6P-DB |

## JTAG (ZP4)

The JTAG header is the connecting point for a JTAG in-circuit emulator pod. For more information about a JTAG custom board design or interface, please refer to EE-68 found at Analog Devices Web site.

<!-- image -->

L

Pin 3 is missing to provide keying. Pin 3 in the mating connector should have a plug. When an emulator is connected to the JTAG header, the USB debug interface is disabled.

<!-- image -->

[

When using an emulator with the EZ-KIT Lite board, follow the connection instructions provided with the emulator.

## USB (ZJ1)

The USB connector is a standard type B USB receptacle.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Type B USB receptacle | MILL-MAX | 897-43-004-90-000000 |
| Type B USB receptacle | DIGI-KEY | ED90064-ND |
| Mating Connector | Mating Connector | Mating Connector |
| USB cable (provided with the kit) | ASSMAN | AK672/2-3 |
| USB cable (provided with the kit) | RANDOM | USB-AB-1004A |

## Expansion Interface (J1-3)

Three board-to-board connectors provide signals for most of the processor's peripheral interfaces. The connectors are located at the bottom of the board. For more information about the expansion interface, see 'Expansion Interface' on page 2-3.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 90-position 0.05' spacing | SAMTEC | SFC-145-T2-F-D-A |
| Mating Connectors | Mating Connectors | Mating Connectors |
| 90-position 0.05' spacing (through hole) | SAMTEC | TFM-145-x1 series |
| 90-position 0.05' spacing (surface mount) | SAMTEC | TFM-145-x2 series |
| 90-position 0.05' spacing (low cost) | SAMTEC | TFC-145 series |

## Link Ports (J4-7)

There are four RJ-45 connectors on the EZ-KIT Lite. Two connectors are used for link port 3 of processor A, and two connectors are used for link port 3 of processor B.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 8-pin RJ-45 connector | TYCO | 1-16609214-1 |
| Mating Cables | Mating Cables | Mating Cables |
| BLK CAT 5E cable (1 foot) | E-FILLIATE | 119-5136 |
| Gray CAT 5E cable (1 meter) | DIGI-KEY | AE1233-ND |

## Power Supply Specifications

The power connector supplies DC power to the EZ-KIT Lite board. Table 2-21 shows the power connector pinout.

Table 2-21. Power Connector

| Terminal | Connection |
| - | - |
| Center pin | +7.5 VDC@4 amps |
| Outer ring | GND |

## A ADSP-TS201 EZ-KIT LITE BILL OF MATERIALS

The bill of materials corresponds to 'ADSP-TS201S EZ-KIT Lite Schematic' on page B-1. Please check the latest schematic on the Analog Devices Web site:

http://www.analog.com/processors/tigersharc/technicalLibrary/manuals/index.html#Evaluation%20Kit%20Manuals .

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 2 | 74LVC14ASOIC14 | U14,U30 | TI | 74LVC14AD |
| 2 | 1 | IDT74FCT3244- APY SSOP20 | U13 | IDT | IDT74FCT3244APYG |
| 3 | 2 | SN74AHC1G00 SOT23-5 | U31,U38 | TI | SN74AHC1G00DBVR |
| 4 | 1 | 12.288MHZ OSC003 | U2 | DIGI-KEY | SG-8002CA-PCC-ND (12.288M) |
| 5 | 1 | MMBT3904SOT23 | Q1 | MOUSER | 512-MMBT3904 |
| 6 | 2 | MT48LC4M32B2 TSOP86 | U24-25 | DIGI-KEY | 557-1196-1-ND |
| 7 | 1 | IDT5V928PGI TSSOP24 | U1 | IDT | IDT5V928PGGI |
| 8 | 1 | TS201S AT49BV040"U10" | U10 | ATMEL | AT49BV040B-70JU |
| 9 | 4 | LMV722MSOIC8 | U6-8,U26 | NATIONAL SEMI | LMV722MNOPB |
| 10 | 1 | TS201S XC2C384 'U4' | U4 | XILINX | XC2C384-10TQG144C |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 11 | 1 | FDC658PSOT23-6 | U15 | FAIRCHILD | FDC658P |
| 12 | 2 | FDS9926ASOIC8 | U16-17 | MOUSER | 512-FDS9926A |
| 13 | 2 | IRF7832SOIC8 | U20-21 | INTERNAT. RECT | IRF7832PBF |
| 14 | 1 | IRF7821SOIC8 | U19 | INTERNAT. RECT. | IRF7821PBF |
| 15 | 1 | 20MHzOSC003 | U18 | DIGI-KEY | SG-8002CA-PCC-ND (20.000M) |
| 16 | 1 | ADM708SARZ SOIC8 | U5 | ANALOG DEVICES | ADM708SARZ |
| 17 | 1 | ADP3331ARTZ SOT23-6 | VR4 | ANALOG DEVICES | ADP3331ARTZ-REEL7 |
| 18 | 1 | AD1854JRSZ SSOP28 | U3 | ANALOG DEVICES | AD1854JRSZ |
| 19 | 1 | AD1871YRSZ SSOP28 | U9 | ANALOG DEVICES | AD1871YRSZ |
| 20 | 1 | ADP3336ARMZ MSOP8 | VR6 | ANALOG DEVICES | ADP3336ARMZ-REEL |
| 21 | 2 | ADSP-TS201SA BP576 | U11-12 | ANALOG DEVICES | AD91032Z |
| 22 | 1 | ADP1864SOT23-6 | VR1 | ANALOG DEVICES | ADP1864AUJZ-R7 |
| 23 | 1 | ADP1823LFCSP32 | VR3 | ANALOG DEVICES | ADP1823ACPZ-R7 |
| 24 | 1 | ADP1821QSOP16 | VR2 | ANALOG DEVICES | ADP1821ARQZ-R7 |
| 25 | 5 | RUBBERFOOT | M1-5 | MOUSER | 517-SJ-5018BK |
| 26 | 1 | PWR 2.5MM_JACK CON005 | J8 | SWITCH- CRAFT | RAPC712X |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 27 | 7 | MOMENTARY SWT013 | SW3-9 | PANASONIC | EVQ-PAD04M |
| 28 | 3 | .0545X2CON019 | J1-3 | SAMTEC | SFC-145-T2-F-D-A |
| 29 | 2 | DIP6SWT017 | SW2,SW10 | CTS | 218-6LPST |
| 30 | 4 | RJ45 8PIN CON_RJ45 | J4-7 | TYCO | 1-16609214-1 |
| 31 | 1 | DIP4SWT018 | SW1 | ITT | TDA04HOSB1 |
| 32 | 1 | IDC6X1IDC6X1 | P5 | FCI | 90726-406HLF |
| 33 | 1 | IDC7X2IDC7X2 | ZP4 | FCI | 68737-414HLF |
| 34 | 2 | 3.5MM STEREO_JACK CON001 | J9-10 | A/D ELEC- TRONICS | ST-323-5 |
| 35 | 1 | IDC13x2IDC13x2 | P6 | BERG | 54102-T08-13LF |
| 36 | 1 | 5A RESETABLE FUS005 | F1 | MOUSER | 650-RGEF500 |
| 37 | 15 | 01/4W5%1206 | R76,R91,R104, R107,R109-110, R113,R118, R161-164, R178-179,R202 | KOA | 0.0ECTRk7372BTTED |
| 38 | 4 | YELLOWLED001 | LED3-6 | PANASONIC | LN1461C |
| 39 | 1 | 22PF50V5%0805 | C63 | AVX | 08055A220JAT |
| 40 | 2 | 330PF 50V 5% 0805 | C25,C30 | AVX | 08055A331JAT |
| 41 | 4 | 0.01UF 100V 10% 0805 | C1-2,C7-8 | AVX | 08051C103KAT2A |
| 42 | 10 | 0.1UF 50V 10% 0805 | C4,C142-143, C145-149, C153,C249 | AVX | 08055C104KAT |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 43 | 4 | 1000PF 50V 5% 0805 | C10-11,C13-14 | AVX | 08055A102JAT2A |
| 44 | 27 | 10K 1/10W 5% 0805 | R3,R26,R39-42, R77,R86-87, R89,R94,R100, R102,R108, R112,R116, R153,R158-160, R203,R215, R223-224, R235-236,R238 | VISHAY | CRCW080510K0JNEA |
| 45 | 3 | 4.7K 1/10W 5% 0805 | R5,R93,R188 | VISHAY | CRCW08054K70JNEA |
| 46 | 2 | 2.0K 1/8W 1% 1206 | R156-157 | VISHAY | CRCW12062K00FKEA |
| 47 | 2 | 49.9K 1/8W 1% 1206 | R60,R63 | VISHAY | CRCW120649K9FKEA |
| 48 | 10 | 100PF 100V 5% 1206 | C3,C6,C9,C12, C15,C20-21, C23,C27,C31 | AVX | 12061A101JAT2A |
| 49 | 1 | 2.2UF35V10%B | CT15 | AVX | TAJB225K035R |
| 50 | 3 | 10UF16V10%B | CT1-3 | AVX | TAJB106K016R |
| 51 | 6 | 100 1/10W 5% 0805 | R78,R85,R95, R99,R101,R103 | VISHAY | CRCW0805100RJNEA |
| 52 | 2 | 220PF 50V 10% 1206 | C28,C32 | AVX | 12061A221JAT2A |
| 53 | 5 | 600 100MHZ 500MA 1206 | FER1-3,FER6-7 | STEWARD | HZ1206B601R-10 |
| 54 | 4 | 237.0 1/8W 1% 1206 | R46,R48,R50, R52 | VISHAY | CRCW1206237RFKEA |
| 55 | 2 | 750.0K 1/8W 1% 1206 | R47,R49 | VISHAY | CRCW1206750KFKEA |

## ADSP-TS201 EZ-KIT Lite Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 56 | 8 | 5.76K 1/8W 1% 1206 | R44,R53-57, R150,R152 | VISHAY | CRCW12065K76FKEA |
| 57 | 2 | 11.0K 1/8W 1% 1206 | R61-62 | VISHAY | CRCW120611K0FKEA |
| 58 | 4 | 120PF 50V 5% 1206 | C16-19 | AVX | 12065A121JAT2A |
| 60 | 3 | 1UF16V10%0805 | C54,C71-72 | PANASONIC | ECJ2FB1E105K |
| 61 | 1 | 47PF 100V 10% 1206 | C96 | KOA | NPO1206HTTD470J |
| 62 | 1 | 340.0K 1/8W 1% 0805 | R192 | VISHAY | CRCW0805-3403FRT1E3 |
| 63 | 1 | 698.0K 1/8W 1% 0805 | R201 | VISHAY | CRCW0805698KFKEA |
| 64 | 2 | 680PF 50V 1% 0805 | C26,C29 | AVX | 08055A681FAT2A |
| 65 | 2 | 2.74K 1/8W 1% 1206 | R68,R73 | VISHAY | CRCW12062K74FKEA |
| 66 | 4 | 5.49K 1/8W 1% 1206 | R64-65,R69-70 | VISHAY | CRCW12065K49FKEA |
| 67 | 2 | 3.32K 1/8W 1% 1206 | R66,R71 | VISHAY | CRCW12063K32FKEA |
| 68 | 2 | 1.65K 1/8W 1% 1206 | R67,R72 | VISHAY | CRCW12061K65FKEA |
| 69 | 2 | 10UF 16V 20% CAP002 | CT4-5 | PANASONIC | EEE1CA100SR |
| 70 | 2 | 68UF 25V 20% CAP003 | CT6-7 | PANASONIC | EEE-FC1E680P |
| 71 | 1 | 332.0K 1/10W 1% 0805 | R234 | VISHAY | CRCW0805332KFKEA |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 72 | 9 | 01/10W5%0805 | R1,R7,R9-10, R130,R155, R166,R208-209 | VISHAY | CRCW08050000Z0EA |
| 73 | 1 | 190 100MHZ 5A FER002 | FER5 | MURATA | DLW5BSN191SQ2 |
| 74 | 2 | 10UH10%1008 | L1-2 | PANASONIC | ELJ-FC100KF |
| 75 | 12 | 221/10W5%0805 | R4,R6,R11,R24, R32,R34-35, R129,R205-207, R219 | VISHAY | CRCW080522R0JNEA |
| 76 | 1 | 0.47UF 16V 10% 0805 | C73 | AVX | 0805YC474KAT2A |
| 77 | 7 | 10UF 6.3V 10% 0805 | C33,C57-58, C90-92,C99 | AVX | 080560106KAT2A |
| 78 | 6 | 1000PF 10V 20% 0805 | C38-40,C42-43, C45 | DIGI-KEY | 311-1136-1-ND |
| 79 | 2 | 4.7UF 6.3V 10% 0805 | C70,C74 | AVX | 08056D475KAT2A |
| 80 | 37 | 0.1UF 10V 10% 0402 | C66,C69,C75, C108,C111- 115,C118,C120, C141,C144, C165-166, C182,C184- 185,C187, C197-201, C221-225, C228-231, C237-239,C241 | AVX | 0402ZD104KAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 81 | 43 | 0.01UF 16V 10% 0402 | C49-50,C68, C77-85,C103- 104,C107,C109, C129-140, C167,C181, C183,C202- 205,C216, C218-220, C227,C232, C240,C242 | AVX | 0402YC103KAT2A |
| 82 | 3 | 10K 1/16W 5% 0402 | R184,R189, R197 | VISHAY | CRCW040210K0FKED |
| 83 | 6 | 01/16W5%0402 | R170-173, R199-200 | PANASONIC | ERJ-2GE0R00X |
| 84 | 1 | 1.2K 1/16W 5% 0402 | R196 | PANASONIC | ERJ-2GEJ122X |
| 85 | 2 | 4.7K 31MW 5% RNET8 | RN3-4 | CTS | 746X101472JP |
| 86 | 1 4 | 499.0 1/10W 1% 0805 | R23,R25,R45, R111, R124, R124, R133, R140-146, R154 | VISHAY | CRCW0805499RFKEA |
| 87 | 2 | 100UF10V10%C | CT20-21 | AVX | TPSC107K010R0075 |
| 88 | 44 | 1000PF 50V 5% 0402 | C67,C168-180, C186,C188- 196,C206-215, C217,C226, C233-236, C243-246 | AVX | 04025C102JAT2A |
| 89 | 1 | 64.9K 1/10W 1% 0805 | R191 | VISHAY | CRCW080564K9FKEA |
| 90 | 2 | 57.6K 1/4W 1% 1206 | R147-148 | VISHAY | CRCW120657K6FKEA |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 91 | 1 | 210.0K 1/4W 1% 0805 | R190 | VISHAY | CRCW0805210KFKEA |
| 92 | 14 | 1UF16V10%0603 | C37,C41,C44, C46,C60-62, C86,C93-95, C101,C105-106 | PANASONIC | ECJ-1VB1C105K |
| 93 | 1 | 68PF50V5%0603 | C53 | AVX | 06035A680JAT2A |
| 94 | 1 | 470PF 50V 5% 0603 | C52 | AVX | 06033A471JAT2A |
| 95 | 2 | 100K 1/10W 5% 0603 | R169,R183 | VISHAY | CRCW0603100KJNEA |
| 96 | 1 | 01/10W5%0603 | R105 | PHYCOMP | 232270296001L |
| 97 | 1 | 101/10W5%0603 | R198 | VISHAY | CRCW060310R0JNEA |
| 98 | 2 | 4700PF 16V 10% 0603 | C88,C97 | DIGI-KEY | 311-1083-2-ND |
| 99 | 1 | 10.0K 1/10W 1% 0603 | R211 | DIGI-KEY | 311-10.0KHRTR-ND |
| 100 | 1 | 680PF 50V 5% 0603 | C65 | PANASONIC | ECJ-1VC1H681J |
| 101 | 1 | 2200PF 50V 5% 0603 | C98 | PANASONIC | ECJ-1VB1H222K |
| 102 | 4 | 470UF2V20%E | CT16,CT19, CT22-23 | PANASONIC | EEF-SE0D471R |
| 103 | 2 | 15.0K 1/16W 1% 0603 | R193,R195 | DIGI-KEY | 311-15.0KHRTR-ND |
| 104 | 1 | 24.9K 1/10W 1% 0603 | R92 | DIGI-KEY | 311-24.9KHTR-ND |
| 105 | 1 | 47UF6.3V10%B | CT14 | NIC COMPO- NENTS | NTC-T476K6.3TRBF |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 106 | 9 | 2.0K 1/16W 1% 0603 | R37-38,R88, R121,R212, R214,R216-218 | PANASONIC | ERJ-3EKF2001V |
| 107 | 1 | 0.051/2W1%1206 | R165 | SUSUMA | RL16326-R050-F-N |
| 108 | 3 | 10UF 16V 10% 1210 | C36,C55,C110 | AVX | 1210YD106KAT2A |
| 109 | 1 | GREENLED001 | LED1 | PANASONIC | LN1361CTR |
| 110 | 1 | REDLED001 | LED8 | PANASONIC | LN1261CTR |
| 111 | 2 | 1000PF 50V 5% 1206 | C47-48 | AVX | 12065A102JAT2A |
| 112 | 2 | 2200PF 50V 5% 1206 | C22,C24 | AVX | 12065A222JAT050 |
| 113 | 1 | 0.1UF 50V 20% 1206 | C5 | AVX | 12065E104MAT2A |
| 114 | 2 | 100K 1/8W 5% 1206 | R58-59 | VISHAY | CRCW1206100KFKEA |
| 115 | 6 | 2701/8W5%1206 | R79-82,R90, R151 | VISHAY | CRCW1206270RJNEA |
| 116 | 2 | 604.0 1/8W 1% 1206 | R74-75 | PANASONIC | ERJ-8ENF6040V |
| 117 | 6 | 1UF20V20%A | CT8-13 | AVX | TAJA105K020R |
| 118 | 1 | 255.0K 1/10W 1% 0603 | R168 | VISHAY | CRCW06032553FK |
| 119 | 1 | 80.6K 1/10W 1% 0603 | R167 | DIGI-KEY | 311-80.6KHRCT-ND |
| 120 | 1 | 6.8UH 25% IND009 | L3 | DIGI-KEY | 308-1328-1-ND |
| 121 | 1 | 4A SSB43L DO-214AA | D7 | VISHAY | SSB43L |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 122 | 1 | 250MA BZX84C5V6 SOT23D | D8 | MOUSER | 512-BZX84C5V6 |
| 123 | 1 | 200MA BAT54A SOT23D | D6 | MOUSER | 512-BAT54A |
| 124 | 3 | 200MA BAT54 SOT23D | D3-5 | MOUSER | 512-BAT54 |
| 125 | 1 | 8.2UH 20% IND012 | L5 | COILCRAFT | MSS6132-822ML |
| 126 | 1 | 10UH 20% IND012 | L4 | COILCRAFT | MSS6132-103ML |
| 127 | 1 | 0.7UH 20% IND010 | L6 | COILCRAFT | MLC1265-701ML |
| 128 | 2 | 1.1K 1/16W 1% 0402 | R174-175 | PANASONIC | ERJ-2RKF1101X |
| 129 | 1 | 18K 1/16W 5% 0402 | R176 | DIGIKEY | 311-18KJRCT-ND |
| 130 | 1 | 12.1K 1/16W 1% 0402 | R177 | DIGIKEY | 311-12.1KLRCT-ND |
| 131 | 1 | 38.3K 1/10W 1% 0603 | R181 | DIGIKEY | 311-38.3KHRCT-ND |
| 132 | 1 | 820 1/16W 5% 0402 | R182 | DIGIKEY | 311-820JRCT-ND |
| 133 | 1 | 430 1/16W 1% 0402 | R194 | DIGIKEY | 311-430LRCT-ND |
| 134 | 1 | 2.2PF 50V 10% 0402 | C100 | DIGIKEY | 490-1267-1-ND |
| 135 | 1 | 1200PF 50V 10% 0402 | C89 | DIGIKEY | 490-1304-1-ND |
| 136 | 2 | 330UF10V20%D | CT17-18 | SANYO | 10TPB330M |
| 137 | 1 | 82PF50V5%0402 | C87 | DIGIKEY | 490-1290-1-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 138 | 3 | 22000PF 25V 10% 0402 | C59,C76,C102 | DIGIKEY | 490-3252-1-ND |
| 139 | 1 | 1500PF 50V 10% 0402 | C64 | DIGIKEY | 490-3245-1-ND |
| 140 | 1 | 1UH20%IND011 | L7 | DIGIKEY | 495-1985-1-ND |
| 141 | 2 | 5A MBRS540T3G SMC | D1-2 | ON SEMI | MBRS540T3G |
| 142 | 1 | 8.20K 1/10W 1% 0603 | R210 | DIGIKEY | 541-8.20KHCT-ND |
| 143 | 1 | 10.0K 1/16W 1% 0402 | R185 | DIGIKEY | P10.0KLCT-ND |
| 144 | 1 | 1.50K 1/16W 1% 0402 | R204 | DIGIKEY | P1.50KLCT-ND |

1

2

3

4

A

A

B

D

C

## ADSP-TS201S EZ-KIT Lite

<!-- image -->

Title

Size

C

Date ADSP-TS201S EZ-KIT LITE

TITLE

Board No.

4-9-2007\_15:02

A0178-2002

D

B

C

Sheet

1

of Rev

2.1C

15

1

2

3

4

1

2

3

4

A[0:31]

A

EMU

TCK

TDI

TDO\_A

TMS

PLACE CLOSE TO DSP PINS

SCLK\_DSP\_A

R7

0

0805

C34

10PF

0805

DNP

DSP\_RESET

A

TRST

R1

0

0805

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

H24

H23

H22

H21

G24

G23

G22

G21

F24

F23

E24

E23

F22

F21

E22

E21

D24

D23

B24

D22

C21

A23

A21

B21

C20

D20

C19

D19

A20

B20

A19

B19

AA15

AB4

R21

R2

R3

Y1

Y2

W3

W4

AC4

AD4

P1

T1

U2

V3

U11

ADDR0

ADDR1

ADDR2

ADDR3

ADDR4

ADDR5

ADDR6

ADDR7

ADDR8

ADDR9

ADDR10

ADDR11

ADDR12

ADDR13

ADDR14

ADDR15

ADDR16

ADDR17

ADDR18

ADDR19

ADDR20

ADDR21

ADDR22

ADDR23

ADDR24

ADDR25

ADDR26

ADDR27

ADDR28

ADDR29

ADDR30

ADDR31

NC1

NC2

NC3

NC4

NC5

EMU

TCK

TDI

TDO

TMS

TRST

SCLK1

RST\_IN

RST\_OUT

POR\_IN

ADSP-TS201SA

BP576

DATA0

DATA1

DATA2

DATA3

DATA4

DATA5

DATA6

DATA7

DATA8

DATA9

DATA10

DATA11

DATA12

DATA13

DATA14

DATA15

DATA16

DATA17

DATA18

DATA19

DATA20

DATA21

DATA22

DATA23

DATA24

DATA25

DATA26

DATA27

DATA28

DATA29

DATA30

DATA31

DATA32

DATA33

DATA34

DATA35

DATA36

DATA37

DATA38

DATA39

DATA40

DATA41

DATA42

DATA43

DATA44

DATA45

DATA46

DATA47

DATA48

DATA49

DATA50

DATA51

DATA52

DATA53

DATA54

DATA55

DATA56

DATA57

DATA58

DATA59

DATA60

DATA61

DATA62

DATA63

D17

A17

B17

C16

D16

A16

B16

C15

D15

A15

B15

A14

B14

C14

D14

A13

B13

C12

D12

A12

B12

C11

D11

A11

B11

A10

B10

C10

D10

A9

B9

C9

D9

A8

B8

C8

D8

A7

B7

C7

D7

A6

B6

A5

B5

C6

D6

C5

D5

A4

B4

A2

C4

B1

D3

D1

D2

E3

E4

F3

F4

E1

E2

F1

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

MSSD[0:3]

B

D[0:63]

BR[0:7]

RD

WRL

WRH

ACK

BRST

MS0

MS1

MSH

BMS

BM\_A

BOFF

BUSLOCK

HBR

HBG

RAS

CAS

LDQM

HDQM

SDA10

SDCKE

SDWE

B

DSP A

U11

C18

A18

B18

C17

D18

G3

F2

H2

RD

WRL

WRH

ACK

BRST

MS0

MS1

MSH

G4

BMS

L2

BR0

L3

BR1

L4

BR2

M1

BR3

T3

M3

M4

R4

P4

AC8

AD8

AA8

AB8

J1

J2

K3

K4

K1

BR4

BR5

BR6

BR7

BM

BOFF

BUSLOCK

HBR

HBG

RAS

CAS

LDQM

HDQM

SDA10

K2

SDCKE

L1

SDWE

U1

MSSD0

G1

V1

H3

MSSD1

MSSD2

MSSD3

ADSP-TS201SA

BP576

BR0

BR1

BR2

BR3

BR4

BR5

BR6

BR7

MSSD0

MSSD1

MSSD2

MSSD3

LABEL "DSP A" near this DSP

CPA

AC7

DPA

DMAR0

DMAR1

DMAR2

DMAR3

IOWR

AD7

AA7

AB7

AC6

AD6

AC5

IORD

AD5

AA6

IOEN

N1

ID0

AD2

ID1

U3

ID2

H4

SCLKRAT0

M2

SCLKRAT1

T2

SCLKRAT2

W1

CONTROLIMP0

V4

CONTROLIMP1

T4

DS0

U4

DS1

V2

DS2

W2

ENEDREG

Y3

TMR0E

AC1

FLAG0

AA2

FLAG1

AA1

FLAG2

Y4

FLAG3

AA5

IRQ0

AB6

IRQ1

AB5

IRQ2

AA3

IRQ3

FLAG0\_A

FLAG1\_A

FLAG2\_A

FLAG3\_A

IRQ0\_A

IRQ1\_A

IRQ2\_A

IRQ3\_A

CPA

DPA

DMAR0

DMAR1\_A

DMAR2\_A

DMAR3\_A

IOWR

IORD

IOEN

ID0\_A

ID1\_A

ID2\_A

SCLKRAT0\_A

SCLKRAT1\_A

SCLKRAT2\_A

CONTROLIMP0

CONTROLIMP1

DS0\_A

DS1\_A

DS2\_A

ENEDREG\_A

TMR0E\_A

FLAG[3:0]\_A

IRQ[3:0]\_A

C

3.3V

C

R26

10K

0805

U18

1

OE

20MHZ

OSC003

OUT

3

R215

10K

0805

R224

10K

0805

R3

10K

0805

R223

10K

0805

R11

22

0805

Title

Size

C

Date

3.3V

U1

4

VDD

5

VDDQ1

12

VDDQ2

13

VDDQ3

20

VDDQ4

2

X1\_I

3

X2\_O

22

OE

24

S0

23

S1

1

REF

IDT5V928PGI

TSSOP24

PLACE TEST POINTS NEXT TO EACH OTHER

PLACE CLOSE TO EACH OTHER

3.3V

C107

0.01UF

0402

C108

0.1UF

0402

C103

0.01UF

0402

IDT5V928PGI

20 Cotton Road

Nashua, NH 03063

ANALOG

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

DSP A

Board No.

1-10-2007\_10:57

A0178-2002

D

3.3V

Q0

Q1

Q2

Q3

Q4

Q5

Q6

6

7

10

11

14

15

18

Q7

19

8

GND1

9

GND2

16

GND3

17

GND4

21

GND5

D

KEEP THESE NETS THE SAME LENGTH

PLACE CLOSE TO IDT5v929 PINS

R4

22

0805

R6

22

0805

R24

22

0805

R32

22

0805

R34

22

0805

R35

22

0805

TP6

TP1

C104

0.01UF

0402

Sheet SCLK\_DSP\_A

SCLK\_DSP\_B

SDRAM\_CLK0

SDRAM\_CLK1

CLKOUT\_EXP

C141

0.1UF

0402

20MHz

2

of Rev

2.1C

15

1

2

3

4

1

2

3

4

A[0:31]

A

EMU

TCK

TDI\_B

TDO\_B

TMS

PLACE CLOSE TO DSP PINS

SCLK\_DSP\_B

R9

0

0805

C35

10PF

0805

DNP

DSP\_RESET

A

TRST

R10

0

0805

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

H24

H23

H22

H21

G24

G23

G22

G21

F24

F23

E24

E23

F22

F21

E22

E21

D24

D23

B24

D22

C21

A23

A21

B21

C20

D20

C19

D19

A20

B20

A19

B19

AA15

AB4

R21

R2

R3

Y1

Y2

W3

W4

AC4

AD4

P1

T1

U2

V3

U12

ADDR0

ADDR1

ADDR2

ADDR3

ADDR4

ADDR5

ADDR6

ADDR7

ADDR8

ADDR9

ADDR10

ADDR11

ADDR12

ADDR13

ADDR14

ADDR15

ADDR16

ADDR17

ADDR18

ADDR19

ADDR20

ADDR21

ADDR22

ADDR23

ADDR24

ADDR25

ADDR26

ADDR27

ADDR28

ADDR29

ADDR30

ADDR31

NC1

NC2

NC3

NC4

NC5

EMU

TCK

TDI

TDO

TMS

TRST

SCLK1

RST\_IN

RST\_OUT

POR\_IN

ADSP-TS201SA

BP576

DATA0

DATA1

DATA2

DATA3

DATA4

DATA5

DATA6

DATA7

DATA8

DATA9

DATA10

DATA11

DATA12

DATA13

DATA14

DATA15

DATA16

DATA17

DATA18

DATA19

DATA20

DATA21

DATA22

DATA23

DATA24

DATA25

DATA26

DATA27

DATA28

DATA29

DATA30

DATA31

DATA32

DATA33

DATA34

DATA35

DATA36

DATA37

DATA38

DATA39

DATA40

DATA41

DATA42

DATA43

DATA44

DATA45

DATA46

DATA47

DATA48

DATA49

DATA50

DATA51

DATA52

DATA53

DATA54

DATA55

DATA56

DATA57

DATA58

DATA59

DATA60

DATA61

DATA62

DATA63

D17

A17

B17

C16

D16

A16

B16

C15

D15

A15

B15

A14

B14

C14

D14

A13

B13

C12

D12

A12

B12

C11

D11

A11

B11

A10

B10

C10

D10

A9

B9

C9

D9

A8

B8

C8

D8

A7

B7

C7

D7

A6

B6

A5

B5

C6

D6

C5

D5

A4

B4

A2

C4

B1

D3

D1

D2

E3

E4

F3

F4

E1

E2

F1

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

D[0:63]

B

B

DSP B

LABEL "DSP B" near this DSP

U12

RD

WRL

WRH

ACK

BRST

MS0

MS1

MSH

BMS

BM\_B

BOFF

BUSLOCK

HBR

HBG

RAS

CAS

LDQM

HDQM

SDA10

SDCKE

SDWE

C18

RD

A18

WRL

B18

WRH

C17

ACK

D18

BRST

G3

MS0

F2

MS1

H2

MSH

G4

BMS

L2

BR0

L3

BR1

L4

BR2

M1

BR3

T3

BR4

M3

BR5

M4

BR6

R4

BR7

P4

BM

AC8

BOFF

AD8

AA8

BUSLOCK

HBR

AB8

HBG

J1

RAS

J2

CAS

K3

LDQM

K4

HDQM

K1

SDA10

K2

SDCKE

L1

SDWE

U1

MSSD0

G1

MSSD1

V1

MSSD2

H3

MSSD3

ADSP-TS201SA

BP576

BR[0:7]

MSSD[0:3]

BR0

BR1

BR2

BR3

BR4

BR5

BR6

BR7

MSSD0

MSSD1

MSSD2

MSSD3

CPA

DPA

DMAR0

DMAR1

DMAR2

DMAR3

IOWR

IORD

IOEN

ID0

ID1

ID2

SCLKRAT0

SCLKRAT1

AC7

AD7

AA7

AB7

AC6

AD6

AC5

AD5

AA6

N1

AD2

U3

H4

M2

SCLKRAT2

T2

W1

CONTROLIMP0

V4

CONTROLIMP1

DS0

T4

DS1

DS2

ENEDREG

TMR0E

FLAG0

FLAG1

FLAG2

FLAG3

IRQ0

IRQ1

IRQ2

IRQ3

U4

V2

W2

Y3

AC1

AA2

AA1

Y4

AA5

AB6

AB5

AA3

C

FLAG0\_B

FLAG1\_B

FLAG2\_B

FLAG3\_B

IRQ0\_B

IRQ1\_B

IRQ2\_B

IRQ3\_B

C

CPA

DPA

DMAR0

DMAR1\_B

DMAR2\_B

DMAR3\_B

IOWR

IORD

IOEN

ID0\_B

ID1\_B

ID2\_B

SCLKRAT0\_B

SCLKRAT1\_B

SCLKRAT2\_B

CONTROLIMP0

CONTROLIMP1

DS0\_B

DS1\_B

DS2\_B

ENEDREG\_B

TMR0E\_B

FLAG[3:0]\_B

IRQ[3:0]\_B

Title

Size

C

Date BR3

BR2

BR1

SDCKE

DMAR2\_A

DMAR3\_A

BOFF

DMAR1\_B

DMAR0

DMAR1\_A

DMAR3\_B

DMAR2\_B

BR5

BR6

BR7

BR4

ANALOG

RN4

1

R1

2

R2

3

R3

4

R4

6

R5

7

R6

8

R7

9

R8

4.7K

RNET8

RN3

1

R1

2

R2

3

R3

4

R4

6

R5

7

R6

8

R7

9

R8

4.7K

RNET8

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

DSP B

Board No.

1-10-2007\_10:57

A0178-2002

D

BR0

HBR

D

R5

4.7K

0805

R93

4.7K

0805

COM1

COM2

COM1

COM2

5

10

5

10

2.5V

2.5V

Sheet

2.5V

3

of Rev

2.1C

15

1

2

3

4

1

2

3

4

L0DATI0\_P\_A

L0CLKIN\_P\_A

L1DATI0\_P\_A

L1CLKIN\_P\_A

L2DATI0\_P\_A

L2DATI1\_P\_A

L2DATI2\_P\_A

L2DATI3\_P\_A

L2CLKIN\_P\_A

L3DATI0\_P\_A

L3CLKIN\_P\_A

A

ALL NETS ON THIS PAGE EXCEPT L?ACK?\_? and L?BCMP?\_? ARE DIFFERETIAL PAIRS

THESE SIGNAL SHOULD BE ROUTING ACCORDING THE GUIDELINES SET IN EE-179

2\_5V\_DSP\_A

J24

J23

K22

K21

L24

L23

L22

L21

K24

K23

J21

J22

T22

T21

U24

U23

V24

V23

V22

V21

U22

U21

T23

T24

AD21

AC21

AB20

AA20

AD20

AC20

AD19

AC19

AB19

AA19

AB21

AD23

AD14

AC14

AB14

AA14

AB13

AA13

AD12

AC12

AD13

AC13

AC15

AD15

PLACE CLOSE TO DSP A PINS (CRITICAL)

R27

100.0

0805

DNP

R12

100.0

0805

DNP

R13

100.0

0805

DNP

R14

100.0

0805

DNP

R15

100.0

0805

DNP

R16

100.0

0805

DNP

R17

100.0

0805

DNP

R18

100.0

0805

DNP

R19

100.0

0805

DNP

R20

100.0

0805

DNP

R21

100.0

0805

DNP

L0DATI0\_N\_A

L0CLKIN\_N\_A

L1DATI0\_N\_A

L1CLKIN\_N\_A

L2DATI0\_N\_A

L2DATI1\_N\_A

L2DATI2\_N\_A

L2DATI3\_N\_A

L2CLKIN\_N\_A

L3DATI0\_N\_A

L3CLKIN\_N\_A

L0BCMPI\_A

L1BCMPI\_A

L2BCMPI\_A

L3BCMPI\_A

A

L0DATI0\_P\_A

L0DATI0\_N\_A

L0DATI1\_P\_A

L0DATI1\_N\_A

L0DATI2\_P\_A

L0DATI2\_N\_A

L0DATI3\_P\_A

L0DATI3\_N\_A

L0CLKIN\_P\_A

L0CLKIN\_N\_A

L0ACKO\_A

L0BCMPI\_A

L1DATI0\_P\_A

L1DATI0\_N\_A

L1DATI1\_P\_A

L1DATI1\_N\_A

L1DATI2\_P\_A

L1DATI2\_N\_A

L1DATI3\_P\_A

L1DATI3\_N\_A

L1CLKIN\_P\_A

L1CLKIN\_N\_A

L1ACKO\_A

L1BCMPI\_A

L2DATI0\_P\_A

L2DATI0\_N\_A

L2DATI1\_P\_A

L2DATI1\_N\_A

L2DATI2\_P\_A

L2DATI2\_N\_A

L2DATI3\_P\_A

L2DATI3\_N\_A

L2CLKIN\_P\_A

L2CLKIN\_N\_A

L2ACKO\_A

L2BCMPI\_A

L3DATI0\_P\_A

L3DATI0\_N\_A

L3CLKIN\_P\_A

L3CLKIN\_N\_A

L3ACKO\_A

L3BCMPI\_A

R108

10K

0805

2\_5V\_DSP\_A

R116

R119

10K

0805

10K

0805

DNP

DSP A

U11

L0DATI0\_P

L0DATO0\_P

L0DATI0\_N

L0DATI1\_P

L0DATI1\_N

L0DATI2\_P

L0DATI2\_N

L0DATI3\_P

L0DATI3\_N

L0CLKIN\_P

L0CLKIN\_N

L0ACKO

L0BCMPI

L1DATI0\_P

L1DATI0\_N

L1DATI1\_P

L1DATI1\_N

L1DATI2\_P

L1DATI2\_N

L1DATI3\_P

L1DATI3\_N

L1CLKIN\_P

L1CLKIN\_N

L1ACKO

L1BCMPI

L2DATI0\_P

L2DATI0\_N

L2DATI1\_P

L2DATI1\_N

L2DATI2\_P

L2DATI2\_N

L2DATI3\_P

L2DATI3\_N

L2CLKIN\_P

L2CLKIN\_N

L2ACKO

L2BCMPI

L3DATI0\_P

L3DATI0\_N

L3DATI1\_P

L3DATI1\_N

L3DATI2\_P

L3DATI2\_N

L3DATI3\_P

L3DATI3\_N

L3CLKIN\_P

L3CLKIN\_N

L3ACKO

L3BCMPI

ADSP-TS201SA

BP576

R153

10K

0805

P24

P23

L0DATO0\_N

P22

L0DATO1\_P

P21

L0DATO1\_N

N22

L0DATO2\_P

N21

L0DATO2\_N

M24

L0DATO3\_P

M23

L0DATO3\_N

N24

L0CLKO\_P

N23

L0CLKO\_N

R24

L0ACKI

R23

L0BCMPO

AA24

L1DATO0\_P

AA23

L1DATO0\_N

Y22

L1DATO1\_P

Y21

L1DATO1\_N

Y24

L1DATO2\_P

Y23

L1DATO2\_N

W24

L1DATO3\_P

W23

L1DATO3\_N

W22

L1CLKO\_P

W21

L1CLKO\_N

AC24

L1ACKI

AA22

L1BCMPO

AB16

L2DATO0\_P

AA16

L2DATO0\_N

AD17

L2DATO1\_P

AC17

L2DATO1\_N

AD18

L2DATO2\_P

AC18

L2DATO2\_N

AB18

L2DATO3\_P

AA18

L2DATO3\_N

AB17

L2CLKO\_P

AA17

L2CLKO\_N

AD16

L2ACKI

AC16

L2BCMPO

AD9

L3DATO0\_P

AC9

L3DATO0\_N

AB10

L3DATO1\_P

AA10

L3DATO1\_N

AD11

L3DATO2\_P

AC11

L3DATO2\_N

AB11

L3DATO3\_P

AA11

L3DATO3\_N

AD10

L3CLKO\_P

AC10

L3CLKO\_N

AB9

L3ACKI

AA9

L3BCMPO

B

B

L0DATI0\_P\_A

L0DATI0\_N\_A

L0DATI1\_P\_A

L0DATI1\_N\_A

L0DATI2\_P\_A

L0DATI2\_N\_A

L0DATI3\_P\_A

L0DATI3\_N\_A

L0CLKIN\_P\_A

L0CLKIN\_N\_A

L0ACKO\_A

L0BCMPI\_A

L1DATO0\_P\_A

L1DATO0\_N\_A

L1DATO1\_P\_A

L1DATO1\_N\_A

L1DATO2\_P\_A

L1DATO2\_N\_A

L1DATO3\_P\_A

L1DATO3\_N\_A

L1CLKOUT\_P\_A

L1CLKOUT\_N\_A

L1ACKI\_A

L1BCMPO\_A

L2DATO0\_P\_A

L2DATO0\_N\_A

L2DATO1\_P\_A

L2DATO1\_N\_A

L2DATO2\_P\_A

L2DATO2\_N\_A

L2DATO3\_P\_A

L2DATO3\_N\_A

L2CLKOUT\_P\_A

L2CLKOUT\_N\_A

L2ACKI\_A

L2BCMPO\_A

L3DATO0\_P\_A

L3DATO0\_N\_A

L3CLKOUT\_P\_A

L3CLKOUT\_N\_A

L3ACKI\_A

L3BCMPO\_A

L0BCMPI\_B

L1BCMPO\_A

L2BCMPO\_A

L3BCMPI\_B

Link Port 0

Link Port 1

Link Port 2

Link Port 3

R235

10K

0805

DSP A

DSP A

DSP B

DSP B

RJ45

DSP B

DSP B

DSP A

DSP A

RJ45

PLACE CLOSE TO DSP B PINS (CRITICAL)

R22

100.0

0805

DNP

R28

100.0

0805

DNP

R29

100.0

0805

DNP

R30

100.0

0805

DNP

R36

100.0

0805

DNP

R43

100.0

0805

DNP

R83

100.0

0805

DNP

R96

100.0

0805

DNP

R98

100.0

0805

DNP

R31

100.0

0805

DNP

R33

100.0

0805

DNP

L0DATI0\_P\_B

L0CLKIN\_P\_B

L1DATO0\_P\_A

L1CLKOUT\_P\_A

L2DATO0\_P\_A

L2DATO1\_P\_A

L2DATO2\_P\_A

L2DATO3\_P\_A

L2CLKOUT\_P\_A

L3DATI0\_P\_B

L3CLKIN\_P\_B

2\_5V\_DSP\_B

R236

R237

10K

0805

10K

0805

DNP

R238

10K

0805

C

C

L0DATI0\_N\_B

L0CLKIN\_N\_B

L1DATO0\_N\_A

L1CLKOUT\_N\_A

L2DATO0\_N\_A

L2DATO1\_N\_A

L2DATO2\_N\_A

L2DATO3\_N\_A

L2CLKOUT\_N\_A

L3DATI0\_N\_B

L3CLKIN\_N\_B

L0DATI0\_P\_B

L0DATI0\_N\_B

L0DATI1\_P\_B

L0DATI1\_N\_B

L0DATI2\_P\_B

L0DATI2\_N\_B

L0DATI3\_P\_B

L0DATI3\_N\_B

L0CLKIN\_P\_B

L0CLKIN\_N\_B

L0ACKO\_B

L0BCMPI\_B

L1DATO0\_P\_A

L1DATO0\_N\_A

L1DATO1\_P\_A

L1DATO1\_N\_A

L1DATO2\_P\_A

L1DATO2\_N\_A

L1DATO3\_P\_A

L1DATO3\_N\_A

L1CLKOUT\_P\_A

L1CLKOUT\_N\_A

L1ACKI\_A

L1BCMPO\_A

L2DATO0\_P\_A

L2DATO0\_N\_A

L2DATO1\_P\_A

L2DATO1\_N\_A

L2DATO2\_P\_A

L2DATO2\_N\_A

L2DATO3\_P\_A

L2DATO3\_N\_A

L2CLKOUT\_P\_A

L2CLKOUT\_N\_A

L2ACKI\_A

L2BCMPO\_A

L3DATI0\_P\_B

L3DATI0\_N\_B

L3CLKIN\_P\_B

L3CLKIN\_N\_B

L3ACKO\_B

L3BCMPI\_B

Title

Size

C

Date

2\_5V\_DSP\_B

J24

DSP B

U12

L0DATI0\_P

J23

L0DATO0\_P

L0DATI0\_N

K22

L0DATI1\_P

K21

L0DATI1\_N

L24

L0DATI2\_P

L23

L0DATI2\_N

L22

L0DATI3\_P

L21

L0DATI3\_N

K24

L0CLKIN\_P

K23

L0CLKIN\_N

J21

L0ACKO

J22

L0BCMPI

T22

L1DATI0\_P

T21

L1DATI0\_N

U24

L1DATI1\_P

U23

L1DATI1\_N

V24

L1DATI2\_P

V23

L1DATI2\_N

V22

L1DATI3\_P

V21

L1DATI3\_N

U22

L1CLKIN\_P

U21

L1CLKIN\_N

T23

L1ACKO

T24

L1BCMPI

AD21

L2DATI0\_P

AC21

L2DATI0\_N

AB20

L2DATI1\_P

AA20

L2DATI1\_N

AD20

L2DATI2\_P

AC20

L2DATI2\_N

AD19

L2DATI3\_P

AC19

L2DATI3\_N

AB19

L2CLKIN\_P

AA19

L2CLKIN\_N

AB21

L2ACKO

AD23

L2BCMPI

AD14

L3DATI0\_P

AC14

L3DATI0\_N

AB14

L3DATI1\_P

AA14

L3DATI1\_N

AB13

L3DATI2\_P

AA13

L3DATI2\_N

AD12

L3DATI3\_P

AC12

L3DATI3\_N

AD13

L3CLKIN\_P

AC13

L3CLKIN\_N

AC15

L3ACKO

AD15

L3BCMPI

ADSP-TS201SA

BP576

ANALOG

P24

P23

L0DATO0\_N

P22

L0DATO1\_P

P21

L0DATO1\_N

N22

L0DATO2\_P

N21

L0DATO2\_N

M24

L0DATO3\_P

M23

L0DATO3\_N

N24

L0CLKO\_P

N23

L0CLKO\_N

R24

L0ACKI

L0BCMPO

R23

AA24

L1DATO0\_P

AA23

L1DATO0\_N

Y22

L1DATO1\_P

Y21

L1DATO1\_N

Y24

L1DATO2\_P

Y23

L1DATO2\_N

W24

L1DATO3\_P

W23

L1DATO3\_N

W22

L1CLKO\_P

W21

L1CLKO\_N

AC24

L1ACKI

L1BCMPO

AA22

AB16

L2DATO0\_P

AA16

L2DATO0\_N

AD17

L2DATO1\_P

AC17

L2DATO1\_N

AD18

L2DATO2\_P

AC18

L2DATO2\_N

AB18

L2DATO3\_P

AA18

L2DATO3\_N

AB17

L2CLKO\_P

AA17

L2CLKO\_N

AD16

L2ACKI

L2BCMPO

AC16

AD9

L3DATO0\_P

AC9

L3DATO0\_N

AB10

L3DATO1\_P

AA10

L3DATO1\_N

AD11

L3DATO2\_P

AC11

L3DATO2\_N

AB11

L3DATO3\_P

AA11

L3DATO3\_N

AD10

L3CLKO\_P

AC10

L3CLKO\_N

AB9

L3ACKI

L3BCMPO

AA9

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

DSP LINK PORTS

Board No.

1-10-2007\_10:57

A0178-2002

Sheet

D

D

L0DATI0\_P\_B

L0DATI0\_N\_B

L0DATI1\_P\_B

L0DATI1\_N\_B

L0DATI2\_P\_B

L0DATI2\_N\_B

L0DATI3\_P\_B

L0DATI3\_N\_B

L0CLKIN\_P\_B

L0CLKIN\_N\_B

L0ACKO\_B

L0BCMPI\_B

L1DATI0\_P\_A

L1DATI0\_N\_A

L1DATI1\_P\_A

L1DATI1\_N\_A

L1DATI2\_P\_A

L1DATI2\_N\_A

L1DATI3\_P\_A

L1DATI3\_N\_A

L1CLKIN\_P\_A

L1CLKIN\_N\_A

L1ACKO\_A

L1BCMPI\_A

L2DATI0\_P\_A

L2DATI0\_N\_A

L2DATI1\_P\_A

L2DATI1\_N\_A

L2DATI2\_P\_A

L2DATI2\_N\_A

L2DATI3\_P\_A

L2DATI3\_N\_A

L2CLKIN\_P\_A

L2CLKIN\_N\_A

L2ACKO\_A

L2BCMPI\_A

L3DATO0\_P\_B

L3DATO0\_N\_B

L3CLKOUT\_P\_B

L3CLKOUT\_N\_B

L3ACKI\_B

L3BCMPO\_B

4

of Rev

2.1C

15

1

2

3

4

1

2

3

4

3.3V

1.0V

1

A1V\_DSP\_A

DSPA\_SCLK\_VREF

R121

2.0K

0603

R37

2.0K

C41

1UF

0603

0603

PLACE CLOSE TOGETHER

USE at least 3 vias per connection

1V\_DSP\_A

R76

0

1206

R91

0

1206

P8

IDC2X1

DNP

R161

0

1206

R162

0

1206

2

C40

1000PF

0805

A

DSPA\_SCLK\_VREF

F10

F13

F14

F17

F18

F19

F6

F7

F8

F9

G10

G13

G14

G17

G18

G19

G6

G7

G8

G9

H18

H19

H6

H7

J18

J19

J6

J7

K6

K7

L6

L7

M18

M19

M6

M7

N18

N19

N6

N7

P6

P7

R6

R7

T18

T19

T6

T7

U10

U18

U19

U6

U7

V10

V13

V14

V17

V18

V19

V6

V7

V8

V9

W10

W13

W14

W17

W18

W19

W6

W7

W8

W9

N3

N4

P2

U11

VDD1

VDD2

VDD3

VDD4

VDD5

VDD6

VDD7

VDD8

VDD9

VDD10

VDD11

VDD12

VDD13

VDD14

VDD15

VDD16

VDD17

VDD18

VDD19

VDD20

VDD21

VDD22

VDD23

VDD24

VDD25

VDD26

VDD27

VDD28

VDD29

VDD30

VDD31

VDD32

VDD33

VDD34

VDD35

VDD36

VDD37

VDD38

VDD39

VDD40

VDD41

VDD42

VDD43

VDD44

VDD45

VDD46

VDD47

VDD48

VDD49

VDD50

VDD51

VDD52

VDD53

VDD54

VDD55

VDD56

VDD57

VDD58

VDD59

VDD60

VDD61

VDD62

VDD63

VDD64

VDD65

VDD66

VDD67

VDD68

VDD69

VDD70

VDD71

VDD72

VDD73

VDD\_A1

VDD\_A2

SCLK\_VREF1

ADSP-TS201SA

BP576

C42

1000PF

0805

A

3.3V

R218

2.0K

0603

R214

2.0K

0603

C106

1UF

0603

VDD\_DRAM1

F11

VDD\_DRAM2

VDD\_DRAM3

VDD\_DRAM4

VDD\_DRAM5

VDD\_DRAM6

VDD\_DRAM7

VDD\_DRAM8

VDD\_DRAM9

VDD\_DRAM10

VDD\_DRAM11

VDD\_DRAM12

VDD\_DRAM13

VDD\_DRAM14

VDD\_DRAM15

VDD\_DRAM16

VDD\_DRAM17

VDD\_DRAM18

VDD\_DRAM19

VDD\_DRAM20

VDD\_DRAM21

VDD\_DRAM22

VDD\_DRAM23

VDD\_DRAM24

VDD\_DRAM25

VDD\_IO1

VDD\_IO2

VDD\_IO3

VDD\_IO4

VDD\_IO5

VDD\_IO6

VDD\_IO7

VDD\_IO8

VDD\_IO9

VDD\_IO10

VDD\_IO11

VDD\_IO12

VDD\_IO13

VDD\_IO14

VDD\_IO15

VDD\_IO16

VDD\_IO17

VDD\_IO18

VDD\_IO19

VDD\_IO20

VDD\_IO21

VDD\_IO22

VDD\_IO23

VDD\_IO24

VDD\_IO25

VDD\_IO26

VDD\_IO27

VDD\_IO28

VDD\_IO29

VDD\_IO30

VDD\_IO31

VDD\_IO32

VDD\_IO33

VDD\_IO34

VDD\_IO35

VDD\_IO36

VDD\_IO37

VDD\_IO38

VDD\_IO39

VDD\_IO40

VDD\_IO41

VDD\_IO42

VDD\_IO43

VDD\_IO44

VDD\_IO45

VDD\_IO46

VDD\_IO47

VDD\_IO48

VDD\_IO49

VDD\_IO50

VREF

F12

F15

F16

G11

G12

G15

G16

K18

K19

L18

L19

P18

P19

R18

R19

U11

V11

V12

V15

V16

W11

W12

W15

W16

AB23

AB24

AC22

AC3

AD22

AD3

C23

C24

E10

E11

E12

E13

E14

E15

E17

E19

E6

E8

F20

F5

G20

H20

H5

K20

K5

L20

L5

M20

M5

N20

N5

P20

P5

R20

R5

U20

U5

V20

W20

W5

Y10

Y11

Y12

Y13

Y14

Y15

Y17

Y19

Y6

Y8

J4

DSPB\_SCLK\_VREF

1\_5V\_DSP\_A

R104

0

1206

P10

IDC2X1

DNP

2\_5V\_DSP\_A

R107

0

1206

P11

IDC2X1

DNP

DSPA\_VREF

C38

1000PF

0805

PLACE CLOSE TO DSP A PINS

1

1

2

2

2.5V

R38

2.0K

0603

R88

2.0K

C37

1UF

0603

0603

DSP A

A1

A22

A24

A3

AA12

AA21

AA4

AB1

AB12

AB15

AB2

AB22

AB3

AC2

AC23

AD1

AD24

B2

B22

B23

B3

C1

C13

C2

C22

C3

D13

D21

D4

E16

E18

E20

E5

E7

E9

G2

G5

H1

H10

H11

H12

H13

H14

H15

H16

H17

H8

U11

VSS1

VSS2

VSS3

VSS4

VSS5

VSS6

VSS7

VSS8

VSS9

VSS10

VSS11

VSS12

VSS13

VSS14

VSS15

VSS16

VSS17

VSS18

VSS19

VSS20

VSS21

VSS22

VSS23

VSS24

VSS25

VSS26

VSS27

VSS28

VSS29

VSS30

VSS31

VSS32

VSS33

VSS34

VSS35

VSS36

VSS37

VSS38

VSS39

VSS40

VSS41

VSS42

VSS43

VSS44

VSS45

VSS46

H9

VSS47

VSS48

VSS49

J10

J11

J12

VSS50

VSS51

VSS52

J13

J14

J15

VSS53

VSS54

VSS55

J16

J17

J20

VSS56

J3

J5

J8

J9

K10

K11

K12

K13

K14

K15

K16

K17

K8

VSS57

VSS58

VSS59

VSS60

VSS61

VSS62

VSS63

VSS64

VSS65

VSS66

VSS67

VSS68

VSS69

K9

VSS70

VSS71

VSS72

L10

L11

L12

VSS73

VSS74

VSS75

L13

L14

L15

VSS76

VSS77

ADSP-TS201SA

BP576

B

1.5V

2.5V

DSPA\_VREF

B

2.5V

R216

2.0K

0603

R217

2.0K

0603

C105

1UF

0603

L16

L17

VSS78

VSS79

VSS80

L8

L9

M10

VSS81

VSS82

VSS83

M11

M12

M13

VSS84

VSS85

VSS86

M14

M15

M16

VSS87

VSS88

VSS89

M17

M21

M22

VSS90

VSS91

VSS92

M8

M9

N10

VSS93

VSS94

VSS95

N11

N12

N13

VSS96

VSS97

VSS98

N14

N15

N16

VSS99

VSS100

VSS101

N17

N2

N8

VSS102

VSS103

VSS104

N9

P10

P11

VSS105

VSS106

VSS107

P12

P13

P14

VSS108

VSS109

VSS110

P15

P16

P17

VSS111

VSS112

VSS113

P3

P8

P9

VSS114

VSS115

VSS116

R1

R10

R11

VSS117

VSS118

VSS119

R12

R13

R14

VSS120

VSS121

VSS122

R15

R16

R17

VSS123

VSS124

VSS125

R22

R8

R9

VSS126

VSS127

VSS128

T10

T11

T12

VSS129

VSS130

VSS131

T13

T14

T15

VSS132

VSS133

VSS134

T16

T17

T20

VSS135

VSS136

VSS137

T5

T8

T9

VSS138

VSS139

VSS140

U12

U13

U14

VSS141

VSS142

VSS143

U15

U16

U17

VSS144

VSS145

VSS146

U8

U9

V5

VSS147

VSS148

VSS149

Y16

Y18

Y20

VSS150

VSS151

VSS152

Y5

Y7

Y9

VSS153

VSS154

DSPB\_VREF

1V\_DSP\_A

L1

10UH

1008

C44

1UF

0603

1.0V

A1V\_DSP\_B

DSPB\_SCLK\_VREF

A1V\_DSP\_A

1

2

C45

1000PF

0805

PLACE CLOSE TO DSP B PINS

1V\_DSP\_B

L2

10UH

1008

C46

1UF

0603

PLACE CLOSE TOGETHER

USE at least 3 vias per connection

1V\_DSP\_B

R110

0

1206

R109

0

1206

P9

IDC2X1

DNP

R163

0

1206

R164

0

1206

U12

F10

F13

VDD1

VDD2

VDD3

F14

F17

F18

VDD4

VDD5

VDD6

F19

F6

F7

VDD7

VDD8

VDD9

F8

F9

G10

VDD10

VDD11

VDD12

G13

G14

G17

VDD13

VDD14

VDD15

G18

G19

G6

G7

G8

G9

H18

H19

H6

VDD16

VDD17

VDD18

VDD19

VDD20

VDD21

VDD22

H7

VDD23

VDD24

VDD25

J18

J19

J6

VDD26

J7

VDD27

VDD28

VDD29

K6

K7

L6

VDD30

VDD31

VDD32

L7

M18

M19

VDD33

M6

VDD34

M7

VDD35

N18

N19

N6

VDD36

VDD37

VDD38

N7

VDD39

VDD40

VDD41

P6

P7

R6

VDD42

R7

VDD43

VDD44

VDD45

T18

T19

T6

VDD46

VDD47

T7

U10

VDD48

U18

VDD49

U19

U6

VDD50

VDD51

U7

VDD52

VDD53

VDD54

V10

V13

V14

VDD55

VDD56

VDD57

V17

V18

V19

VDD58

VDD59

VDD60

V6

V7

V8

VDD61

VDD62

V9

W10

VDD63

W13

VDD64

W14

W17

W18

W19

W6

W7

W8

W9

N3

N4

VDD65

VDD66

VDD67

VDD68

VDD69

VDD70

VDD71

VDD72

VDD73

VDD\_A1

VDD\_A2

P2

SCLK\_VREF1

ADSP-TS201SA

BP576

C39

1000PF

0805

C

C

A1V\_DSP\_B

F11

F12

VDD\_DRAM1

VDD\_DRAM2

VDD\_DRAM3

F15

F16

G11

VDD\_DRAM4

VDD\_DRAM5

VDD\_DRAM6

G12

G15

G16

VDD\_DRAM7

VDD\_DRAM8

VDD\_DRAM9

K18

K19

L18

VDD\_DRAM10

VDD\_DRAM11

VDD\_DRAM12

L19

P18

P19

VDD\_DRAM13

VDD\_DRAM14

VDD\_DRAM15

R18

R19

U11

VDD\_DRAM16

VDD\_DRAM17

VDD\_DRAM18

V11

V12

V15

VDD\_DRAM19

VDD\_DRAM20

VDD\_DRAM21

V16

W11

W12

VDD\_DRAM22

VDD\_DRAM23

VDD\_DRAM24

W15

W16

VDD\_DRAM25

VDD\_IO1

AB23

VDD\_IO2

VDD\_IO3

VDD\_IO4

VDD\_IO5

VDD\_IO6

VDD\_IO7

VDD\_IO8

AB24

AC22

AC3

AD22

AD3

C23

C24

VDD\_IO9

E10

E11

E12

VDD\_IO10

VDD\_IO11

VDD\_IO12

E13

E14

E15

VDD\_IO13

VDD\_IO14

VDD\_IO15

E17

E19

E6

VDD\_IO16

VDD\_IO17

VDD\_IO18

E8

F20

F5

VDD\_IO19

VDD\_IO20

VDD\_IO21

G20

H20

H5

VDD\_IO22

VDD\_IO23

VDD\_IO24

K20

K5

L20

VDD\_IO25

VDD\_IO26

VDD\_IO27

L5

M20

M5

VDD\_IO28

VDD\_IO29

VDD\_IO30

N20

N5

P20

VDD\_IO31

VDD\_IO32

VDD\_IO33

P5

R20

R5

VDD\_IO34

VDD\_IO35

VDD\_IO36

U20

U5

V20

VDD\_IO37

VDD\_IO38

VDD\_IO39

W20

W5

Y10

VDD\_IO40

VDD\_IO41

VDD\_IO42

Y11

Y12

Y13

VDD\_IO43

VDD\_IO44

VDD\_IO45

Y14

Y15

Y17

VDD\_IO46

VDD\_IO47

VDD\_IO48

Y19

Y6

Y8

VDD\_IO49

VDD\_IO50

J4

VREF

C43

1000PF

0805

1\_5V\_DSP\_B

Title

Size

C

Date

1

1

R113

0

1206

P12

IDC2X1

DNP

2\_5V\_DSP\_B

R118

0

1206

P13

IDC2X1

DNP

DSPB\_VREF

ANALOG

A1

A22

A24

U12

VSS1

VSS2

A3

VSS3

VSS4

VSS5

AA12

AA21

AA4

VSS6

VSS7

VSS8

AB1

AB12

AB15

VSS9

VSS10

VSS11

AB2

AB22

AB3

VSS12

VSS13

VSS14

AC2

AC23

AD1

VSS15

VSS16

AD24

B2

B22

B23

B3

C1

C13

C2

C22

C3

D13

D21

D4

E16

E18

E20

E5

E7

E9

G2

G5

H1

H10

H11

H12

H13

H14

H15

H16

H17

H8

H9

J10

J11

J12

J13

J14

J15

J16

J17

J20

J3

J5

J8

J9

K10

K11

K12

K13

K14

K15

K16

K17

K8

K9

L10

L11

L12

L13

L14

L15

VSS17

VSS18

VSS19

VSS20

VSS21

VSS22

VSS23

VSS24

VSS25

VSS26

VSS27

VSS28

VSS29

VSS30

VSS31

VSS32

VSS33

VSS34

VSS35

VSS36

VSS37

VSS38

VSS39

VSS40

VSS41

VSS42

VSS43

VSS44

VSS45

VSS46

VSS47

VSS48

VSS49

VSS50

VSS51

VSS52

VSS53

VSS54

VSS55

VSS56

VSS57

VSS58

VSS59

VSS60

VSS61

VSS62

VSS63

VSS64

VSS65

VSS66

VSS67

VSS68

VSS69

VSS70

VSS71

VSS72

VSS73

VSS74

VSS75

VSS76

VSS77

ADSP-TS201SA

BP576

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

DSP POWER

Board No.

1-10-2007\_10:57

A0178-2002

D

2

2

DSP B

1.5V

2.5V

D

Sheet L16

L17

VSS78

VSS79

VSS80

L8

L9

M10

VSS81

VSS82

VSS83

M11

M12

M13

VSS84

VSS85

VSS86

M14

M15

M16

VSS87

VSS88

VSS89

M17

M21

M22

VSS90

VSS91

VSS92

M8

M9

N10

VSS93

VSS94

VSS95

N11

N12

N13

VSS96

VSS97

VSS98

N14

N15

N16

VSS99

VSS100

VSS101

N17

N2

N8

VSS102

VSS103

VSS104

N9

P10

P11

VSS105

VSS106

VSS107

P12

P13

P14

VSS108

VSS109

VSS110

P15

P16

P17

VSS111

VSS112

VSS113

P3

P8

P9

VSS114

VSS115

VSS116

R1

R10

R11

VSS117

VSS118

VSS119

R12

R13

R14

VSS120

VSS121

VSS122

R15

R16

R17

VSS123

VSS124

VSS125

R22

R8

R9

VSS126

VSS127

VSS128

T10

T11

T12

VSS129

VSS130

VSS131

T13

T14

T15

VSS132

VSS133

VSS134

T16

T17

T20

VSS135

VSS136

VSS137

T5

T8

T9

VSS138

VSS139

VSS140

U12

U13

U14

VSS141

VSS142

VSS143

U15

U16

U17

VSS144

VSS145

VSS146

U8

U9

V5

VSS147

VSS148

VSS149

Y16

Y18

Y20

VSS150

VSS151

VSS152

Y5

Y7

Y9

VSS153

VSS154

5

of Rev

2.1C

15

1

2

3

4

1

2

3

4

SCLKRAT2\_A

SCLKRAT1\_A

SCLKRAT0\_A

DS2\_A

DS1\_A

DS0\_A

A

ID2\_A

ID1\_A

ID0\_A

A

R115

499.0

0805

R117

499.0

0805

DNP

DNP

DSP A

Default ID = 0

2.5V

R128

499.0

0805

R127

499.0

0805

DNP

DNP

DSP A

Default PLL Ratio = 5X

CCLK = 500MHz

2.5V

R132

499.0

0805

DNP

R135

499.0

0805

DNP

R133

499.0

0805

2.5V

R136

499.0

0805

DNP

R120

499.0

0805

DNP

SCLKRAT2\_B

SCLKRAT1\_B

SCLKRAT0\_B

ID2\_B

ID1\_B

ID0\_B

2.5V

R122

499.0

0805

DNP

R123

499.0

0805

DNP

DSP B

Default ID = 1

2.5V

R126

499.0

0805

DNP

R125

499.0

0805

DNP

DSP B

Default PLL Ratio = 5X

CCLK = 500MHz

2.5V

CONTROLIMP0

CONTROLIMP1

DS2\_B

DS1\_B

DS0\_B

R45

499.0

0805

R139

499.0

0805

DNP

R137

499.0

0805

DNP

2.5V

R131

499.0

0805

DNP

R143

499.0

0805

R138

499.0

0805

DNP

R124

499.0

0805

B

B

ID[2-0] have internal 5Kohm pull-down resistors

ID(2-0)

Proc ID

000

001

010

011

100

101

110

111

0

1

2

3

4

5

6

7

THESE RESISTORS DO NOT NEED TO BE VERY CLOSE TO THE DSP

IF POSSIBLE I WOULD LIKE THEM ALL ON THE BOTTOM OF THE BOARD

ORGANIZED IN GROUPS SIMILAR TO SHOW HERE

DEPENDING ON HOW MUCH ROOM YOU CAN LEAVE NEAR THEM

I WOULD LIKE TO LABEL SOME OF THEM

SCLKRAT[2-0]  have internal 5Kohm pull-down resistors

SCLKRAT(2-0)

PLL Ratio

000

001

010

011

100

101

110

4

5

6

7

8

10

12

111

RESERVED

DEFAULT = NORMAL

CONTROLIMP0 has an internal 5Kohm pull-down resistor

CONTROLIMP1 has an internal 5Kohm pull-up resistor

CONTROLIMP(1:0)

Driver Mode

00

01

10

Normal

Pulse Mode

A/D Mode

11

Pulse Mode, A/D Mode

DS1 has internal 5Kohm pull-down resistor

DS2 and DS0 have internal 5Kohm pull-up resistors

DS(2-0)

Drive Strength OUTPUT IMP

000

001

010

011

100

101

110

111

11.1%

23.8%

36.5%

49.2%

61.9%

74.6%

87.3%

100%

26

32

40

50

62

70

96

120

DEFAULT

C

PLACE A LABEL "HIGH" NEAR SW2.12

PLACE A LABEL FOR THE SIGNAL NAME NEXT TO SW2 PINS 1-6

SW2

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

BMS

BUSLOCK

BM\_A

TMR0E\_A

BM\_B

TMR0E\_B

SWT017

All strap pins have internal 5Kohm pull-down resistors during DSP reset

Switch OFF (Signal Pulled Low)

BMS

BM

TMR0E

*

*

*

EPROM Boot

Disable interupts, level sensitive

1-bit Link Port Data Width

BUSLOCK

SYSCON/SDRCON one-time writable

*

* indicates DEFAULT

KEEP STUB TO THE SIGNAL AS SMALL AS POSSIBLE

L1BCMPO\_A

L2BCMPO\_A

L3BCMPO\_A

C

REALLY (L1BCMP0\_B)

REALLY (L2BCMP0\_B)

Switch ON (Signal Pulled High)

External or link port boot

Enable interupts, edge sensitive

4-bit Link Port Data Width

SYSCON/SDRCON always writable

L1BCMPI\_A

L2BCMPI\_A

L3BCMPO\_B

R134

499.0

0805

DNP

ENEDREG\_A

R23

499.0

0805

R51

499.0

0805

DNP

R25

499.0

0805

Title

Size

C

Date ON

12

11

10

9

8

7

R140

499.0

0805

R141

499.0

0805

2.5V

R142

499.0

0805

D

R144

499.0

0805

R106

499.0

0805

DNP

ENEDREG\_B

ANALOG

R111

499.0

0805

R154

499.0

0805

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

CONFIGURATION

Board No.

4-9-2007\_14:58

A0178-2002

Sheet

D

R145

499.0

0805

R146

499.0

0805

R114

499.0

0805

DNP

6

of Rev

2.1C

15

1

2

3

4

1

2

3

4

D[0:63]

A[0:18]

SDA10

SDRAM\_CS

SDCKE

SDRAM\_CLK0

SDWE

CAS

RAS

LDQM

3.3V

A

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

A12

A13

A14

25

26

27

60

61

62

63

64

65

66

24

21

22

23

20

67

68

17

18

19

16

71

28

59

14

30

57

69

70

73

1

15

29

43

3

9

35

41

49

55

75

81

C129

0.01UF

0402

A

LABEL "SDRAM(LOW)"

U24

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

BA0

BA1

CS

CKE

CLK

WE

CAS

RAS

DQM0

DQM1

DQM2

DQM3

NC1

NC2

NC3

NC4

NC5

NC6

VDD1

VDD2

VDD3

VDD4

VDDQ1

VDDQ2

VDDQ3

VDDQ4

VDDQ5

VDDQ6

VDDQ7

VDDQ8

MT48LC4M32B2

TSOP86

C130

0.01UF

0402

3.3V

C132

0.01UF

0402

DQ0

DQ1

DQ2

DQ3

DQ4

DQ5

DQ6

DQ7

DQ8

DQ9

DQ10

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

VSS1

VSS2

VSS3

VSS4

VSSQ1

VSSQ2

VSSQ3

VSSQ4

VSSQ5

VSSQ6

VSSQ7

2

4

5

7

8

10

11

13

74

76

77

79

80

82

83

85

31

33

34

36

37

39

40

42

45

47

48

50

51

53

54

56

44

58

72

86

6

12

32

38

46

52

78

VSSQ8

84

C131

0.01UF

0402

SDRAM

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

C136

0.01UF

0402

SDRAM 256Mb

(32MB - 4M x 64bits)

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

A12

A13

A14

C135

0.01UF

0402

SDA10

SDRAM\_CS

SDCKE

SDRAM\_CLK1

SDWE

CAS

RAS

HDQM

3.3V

B

LABEL "SDRAM(HIGH)"

U25

25

A0

26

A1

27

A2

60

A3

61

A4

62

A5

63

A6

64

A7

65

A8

66

A9

24

A10

21

A11

22

BA0

23

BA1

20

CS

67

CKE

68

CLK

17

WE

18

CAS

19

RAS

16

DQM0

71

DQM1

28

DQM2

59

DQM3

14

NC1

30

NC2

57

NC3

69

NC4

70

NC5

73

NC6

1

VDD1

15

VDD2

29

VDD3

43

VDD4

3

VDDQ1

9

VDDQ2

35

VDDQ3

41

VDDQ4

49

VDDQ5

55

VDDQ6

75

VDDQ7

81

VDDQ8

MT48LC4M32B2

TSOP86

C133

0.01UF

0402

B

C134

0.01UF

0402

2

DQ0

4

DQ1

5

DQ2

7

DQ3

8

DQ4

10

DQ5

11

DQ6

13

DQ7

74

DQ8

76

DQ9

77

DQ10

79

DQ11

80

DQ12

82

DQ13

83

DQ14

85

DQ15

31

DQ16

33

DQ17

34

DQ18

36

DQ19

37

DQ20

39

DQ21

40

DQ22

42

DQ23

45

DQ24

47

DQ25

48

DQ26

50

DQ27

51

DQ28

53

DQ29

54

DQ30

56

DQ31

44

VSS1

58

VSS2

72

VSS3

86

VSS4

6

VSSQ1

12

VSSQ2

32

VSSQ3

38

VSSQ4

46

VSSQ5

52

VSSQ6

78

VSSQ7

84

VSSQ8

3.3V

C140

0.01UF

0402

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

C139

0.01UF

0402

SDRAM

C137

0.01UF

0402

C138

0.01UF

0402

MS0

BMS

MSSD[0:1]

C

1

2

U31

4

SN74AHC1G00

SOT23-5

R155

0

0805

R149

0

0805

DNP

MSSD1

PLACE CLOSE TO DSP (not so critical)

C

MSSD0

1

2

U38

4

SN74AHC1G00

SOT23-5

RD

WRL

SDRAM\_CS

Title

Size

C

Date FLASH (512Kbx8)

U10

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

AT49BV040

PLCC32

13

D0

14

D1

15

D2

17

D3

18

D4

19

D5

20

D6

21

D7

C113

0.1UF

0402

D

C112

0.1UF

0402

SN74AHC1G00

SN74AHC1G00

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

MEMORY

Board No.

1-10-2007\_10:57

A0178-2002

D

D0

D1

D2

D3

D4

D5

D6

D7

3.3V

3.3V

3.3V

Sheet C109

0.01UF

0402

AT49BV040

7

of Rev

2.1C

15

1

2

3

4

1

2

3

4

LABEL "LINE IN"

J9

1

5

4

3

2

CON001

AGND

VREF\_AUDIO

2

3

6

5

A

PLACE NEAR CONNECTOR

FER2

600

1206

AUDIO\_IN\_LEFT

AGND

U26

LMV722M

LMV722M

SOIC8

U26

LMV722M

LMV722M

SOIC8

INR-\_AMPIN

INL-\_AMPIN

A

1

7

R58

100K

1206

LOOPBACK\_LEFT

LOOPBACK\_RIGHT

AUDIO\_IN\_RIGHT

AGND

R59

100K

1206

CT5

10UF

CAP002

VREF\_AUDIO

C15

100PF

1206

AGND

PLACE NEAR CONNECTOR

C20

100PF

1206

FER1

600

1206

R44

5.76K

1206

AGND

CT4

10UF

CAP002

R55

5.76K

1206

R49

750.0K

1206

R53

5.76K

1206

R57

5.76K

1206

R47

750.0K

1206

AGND

R157

2.0K

1206

R156

2.0K

1206

R150

5.76K

1206

R152

5.76K

1206

WHEN USING AN ELECTRET MICROPHONE

PLACE SW1.1 AND SW1.2 IN ON POSITION

PLACE SW1.3 AND SW1.4 IN OFF POSITION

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

AUDIO\_IN\_RIGHT

AUDIO\_IN\_LEFT

INR-\_AMPOUT

INL-\_AMPOUT

B

INL-\_AMPIN

2

3

6

5

INR-\_AMPIN

2

3

6

5

B

R148

57.6K

1206

C16

120PF

1206

U6

LMV722M

LMV722M

SOIC8

R54

5.76K

1206

C17

120PF

1206

U6

LMV722M

LMV722M

SOIC8

R147

57.6K

1206

C18

120PF

1206

U7

LMV722M

LMV722M

SOIC8

R56

5.76K

1206

C19

120PF

1206

U7

7

LMV722M

LMV722M

SOIC8

A5V

C147

0.1UF

0805

AGND

NEAR U6

INL-\_AMPOUT

INR-\_AMPOUT

A5V

A5V

C146

0.1UF

0805

AGND

NEAR U7

C

KEEP ALL OF THESE COMPONENTS OVER THE AGND PLANE

TRY TO KEEP ALL TRACES AS SHORT AS POSSIBLE

R52

237.0

1206

AGND

R50

237.0

1206

R48

237.0

1206

R46

237.0

1206

C145

0.1UF

0805

AGND

NEAR U26

C148

0.1UF

0805

AGND

AD1871

1

7

1

AGND

A5V

C14

1000PF

0805

C11

1000PF

0805

C13

1000PF

0805

C10

1000PF

0805

3.3V

C249

0.1UF

0805

AD1871

C149

0.1UF

0805

AD1871

INL-

C12

100PF

1206

INL+

INR-

C9

100PF

1206

INR+

5V

ADC LEFT

ADC RIGHT

C

MCLK

RESET

C3

100PF

1206

C8

0.01UF

0805

C7

0.01UF

0805

Title

Size

C

Date

13

12

11

10

18

19

16

17

1

24

C6

100PF

1206

C2

0.01UF

0805

U9

CAPLN

CAPLP

VINLP

VINLN

VINRP

VINRN

CAPRN

CAPRP

MCLK

RESET

AD1871YRSZ

SSOP28

C1

0.01UF

0805

KEEP THESE CLOSE TO AD1871

AGND

THE GND AND AGND PLANES SHOULD GO FROM PIN 8 to PIN 21 of U9

R179

0

1206

AGND

PLACE RESISTOR BETWEEN AD1871 and AD1854

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

AUDIO IN

Board No.

1-10-2007\_10:57

A0178-2002

D

ADC

21

CASC

8

XCTRL

2

CCLK/{256~/512}

COUT/{DF0}

3

CIN/{DF1}

4

CLATCH/{M~/S}

5

28

LRCLK

BCLK

27

DOUT

26

DIN

25

14

VREF

3.3V

D

R42

10K

0805

R39

10K

0805

LRCLK

BCLK

DR

C4

0.1UF

0805

AGND

SLAVE MODE

MCLK IS 256 x Fs

48 kHZ SAMPLE RATE

I S I/F MODE

VREF\_AUDIO

CT2

10UF

B

Sheet

8

of Rev

2.1C

15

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

B

C

KEEP ALL OF THESE COMPONENTS OVER THE AGND PLANE

<!-- image -->

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

AUDIO OUT

Board No.

1-10-2007\_10:57

A0178-2002

D

C

Title

Size

C

Date

D

Sheet

9

of Rev

2.1C

15

1

2

3

4

1

2

3

4

LABEL "FLAG0\_A"

SW9

SWT013

MOMENTARY

LABEL "FLAG1\_A"

SW8

SWT013

MOMENTARY

LABEL "FLAG0\_B"

SW6

SWT013

MOMENTARY

LABEL "FLAG1\_B"

SW7

SWT013

MOMENTARY

R95

100

0805

R78

100

0805

R103

100

0805

R101

100

0805

A

A

3.3V

3.3V

3.3V

3.3V

R94

10K

0805

CT8

1UF

A

R77

10K

0805

CT13

1UF

A

R87

10K

0805

CT12

1UF

A

R102

10K

0805

CT11

1UF

A

11

13

5

9

U14

74LVC14A

74LVC14A

SOIC14

U14

74LVC14A

SOIC14

U14

74LVC14A

74LVC14A

SOIC14

U14

74LVC14A

SOIC14

10

12

6

8

IRQ0\_A\_S

IRQ0\_B\_S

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

LABEL "IRQ\_A"

SW4

SWT013

MOMENTARY

LABEL "IRQ\_B"

SW5

SWT013

MOMENTARY

FLAG0\_A

FLAG1\_A

FLAG0\_B

FLAG1\_B

IRQ0\_A

IRQ0\_B

SWT017

Switch ON = Pushbutton will drive DSP net.

Switch OFF = DSP net can come from an external source

DEFAULT = All Switches ON

B

ON

12

11

10

9

8

7

R99

100

0805

R85

100

0805

B

3.3V

3.3V

R89

10K

0805

CT9

1UF

A

R100

10K

0805

CT10

1UF

A

R112

10K

0805

3

U14

1

74LVC14A

74LVC14A

SOIC14

U14

74LVC14A

SOIC14

3.3V

R160

10K

0805

3.3V

4

2

R158

10K

0805

C114

0.1UF

U30

5

74LVC14A

SOIC14

U30

9

74LVC14A

74LVC14A

SOIC14

U30

11

74LVC14A

SOIC14

U30

13

74LVC14A

74LVC14A

SOIC14

3.3V

C118

0.1UF

0402

0402

SN74AHC1G00 74LVC14

C111

0.1UF

0402

3.3V

C120

0.1UF

0402

74LVC14

IDT74FCT3244APY

U30

1

74LVC14A

SOIC14

U30

3

2

74LVC14A

74LVC14A

SOIC14

R159

10K

0805

3.3V

4

6

8

10

12

IRQ0\_A\_S

IRQ0\_B\_S

3.3V

C144

0.1UF

0402

ADM708

C

LABEL "RESET"

SW3

SWT013

MOMENTARY

DA\_SOFT\_RESET

RESET

FLAG2\_A

FLAG2\_B

FLAG3\_A

FLAG3\_B

C

3.3V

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

R86

10K

0805

U13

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

U5

1

MR

4

PFI

RESET

8

7

RESET

5

PFO

ADM708SARZ

SOIC8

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

Title

Size

C

Date FLAG3\_B

LED3

YELLOW

LED001

R79

270

1206

FLAG2\_B

D

RESET

DSP\_RESET

LABEL "RESET"

FLAG2\_A

LED5

YELLOW

LED001

R81

270

1206

RESET

LED8

RED

LED001

R90

270

1206

FLAG3\_A/AUDIO

LED6

YELLOW

LED001

R80

270

1206

LABEL "FLAG3\_B"

LABEL "FLAG2\_B"

LABEL "FLAG3\_A/AUDIO"

LED4

YELLOW

LED001

R82

270

1206

POWER

LED1

GREEN

LED001

R151

270

1206

LABEL "POWER"

LABEL "FLAG2\_A"

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

RESET/PB/LED

Board No.

1-10-2007\_10:57

A0178-2002

D

R130

0

0805

3.3V

Sheet

3.3V

10

of Rev

2.1C

15

1

2

3

4

1

2

3

4

D[0:63]

A[0:31]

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

A

5V

A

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

J1

CON019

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

CLKOUT\_EXP

CAS

SDCKE

HDQM

FLAG1\_A

FLAG3\_A

FLAG1\_B

FLAG3\_B

IRQ1\_A

IRQ3\_A

IRQ1\_B

IRQ3\_B

D49

D51

D53

D55

D57

D59

D61

D63

J2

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

B

B

Expansion Interface (TYPE A)

PLACE LABEL "EXPANSION INTERFACE (TYPE A)" NEAR MIDDLE CONNECTOR

2.5V

D48

D50

D52

D54

D56

D58

D60

D62

FLAG0\_A

FLAG2\_A

FLAG0\_B

FLAG2\_B

TMR0E\_A

IRQ0\_A

IRQ2\_A

IRQ0\_B

IRQ2\_B

SDWE

SDA10

RAS

LDQM

MSSD0

DPA

DMAR3\_B

IOWR

MSSD1

MSSD3

RESET

IOEN

BUSLOCK

HBG

BMS

MS0

MS1

ACK

BM\_A

2.5V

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

CON019

J3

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

5V

C

C

3.3V

DMAR0

DMAR1\_A

DMAR2\_B

MSH

IORD

MSSD2

BM\_B

BOFF

HBR

CPA

RD

WRL

WRH

BRST

Title

Size

C

Date

D

WARNING: WHEN CONNECTING TO ANOTHER BOARD

MAKE SURE TX CONNECTOR GOES TO A RX CONNECTOR

DO NOT USE CROSSOVER CABLE

J4

L3CLKOUT\_P\_A

L3CLKOUT\_N\_A

L3DATO0\_P\_A

L3ACKI\_A

L3DATO0\_N\_A

L3BCMPO\_A

L3CLKIN\_P\_A

L3CLKIN\_N\_A

L3DATI0\_P\_A

L3ACKO\_A

L3DATI0\_N\_A

L3BCMPI\_A

L3CLKOUT\_P\_B

L3CLKOUT\_N\_B

L3DATO0\_P\_B

L3ACKI\_B

L3DATO0\_N\_B

L3BCMPO\_B

L3CLKIN\_P\_B

L3CLKIN\_N\_B

L3DATI0\_P\_B

L3ACKO\_B

L3DATI0\_N\_B

L3BCMPI\_B

ANALOG

1

2

3

4

5

6

7

8

CON\_RJ45

J5

1

2

3

4

5

6

7

8

CON\_RJ45

J6

1

2

3

4

5

6

7

8

CON\_RJ45

J7

1

2

3

4

5

6

7

8

CON\_RJ45

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

EXPANSION INTERFACE

Board No.

A0178-2002

1-10-2007\_10:57

Sheet

D

LABEL "DSP A TX"

DSP A TX

LABEL "DSP A RX"

DSP A RX

LABEL "DSP B TX"

DSP B TX

LABEL "DSP B RX"

DSP B RX

11

of Rev

2.1C

15

1

2

3

4

1

2

3

4

MCLK

BCLK

LRCLK

1.8V

3.3V

27

55

141

73

93

109

127

8

1

37

84

U4

VDD\_BK1\_IO1

VDD\_BK1\_IO2

VDD\_BK2\_IO1

VDD\_BK3\_IO1

VDD\_BK3\_IO2

VDD\_BK4\_IO1

VDD\_BK4\_IO2

VDD\_AUX

VDD\_INT1

VDD\_INT2

VDD\_INT3

XC2C384

TQFP144

CPLD\_TCK

CPLD\_TDO

CPLD\_TDI

CPLD\_TMS

A

A

3.3V

XILINX

CoolRunner II

CPLD

3.3V

P5

1

2

3

4

5

6

IDC6X1

C115

0.1UF

0402

12.288MHz

PLACE CLOSE TO CPLD

R205

22

0805

R206

22

0805

R207

22

0805

MCLK\_S

BCLK\_S

LRCLK\_S

DT

DR

DSP\_RESET

RESET

TCK

67

TDI

TDO

TMS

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

63

122

65

29

36

47

62

72

89

90

99

108

123

144

3.3V

R41

10K

0805

U2

1

OE

OUT

12.288MHZ

OSC003

CPLD\_MISC14

CPLD\_MISC16

CPLD\_MISC18

CPLD\_MISC20

CPLD\_MISC22

CPLD\_MISC24

AUDIOCLK

CPLD\_MISC26

BCLK\_S

LRCLK\_S

MCLK\_S

3

R219

22

0805

R97

0

0805

DNP

CPLD\_TCK

CPLD\_TDI

CPLD\_TDO

CPLD\_TMS

PLACE CLOSE TO OSC

R129

22

0805

35

34

33

32

31

30

38

39

40

41

42

43

28

26

25

44

45

46

48

49

50

24

23

22

21

20

19

51

52

53

54

74

75

76

77

78

79

71

70

69

68

66

64

80

81

82

83

61

60

59

85

86

87

88

91

92

58

57

56

AUDIOCLK

U4

BK1\_FB7\_MC1\_CDRST

BK1\_FB7\_MC4

BK1\_FB7\_MC5

BK1\_FB7\_MC12\_GCK1

BK1\_FB7\_MC14

BK1\_FB7\_MC15\_GCK0

BK1\_FB8\_MC2\_GCK2

BK1\_FB8\_MC5\_DGE

BK1\_FB8\_MC13

BK1\_FB8\_MC14

BK1\_FB8\_MC15

BK1\_FB8\_MC16

BK1\_FB9\_MC2

BK1\_FB9\_MC15

BK1\_FB9\_MC16

BK1\_FB10\_MC1

BK1\_FB10\_MC2

BK1\_FB10\_MC4

BK1\_FB10\_MC14

BK1\_FB10\_MC15

BK1\_FB10\_MC16

BK1\_FB11\_MC1

BK1\_FB11\_MC2

BK1\_FB11\_MC3

BK1\_FB11\_MC4

BK1\_FB11\_MC5

BK1\_FB11\_MC12

BK1\_FB12\_MC1

BK1\_FB12\_MC2

BK1\_FB12\_MC3

BK1\_FB12\_MC5

XC2C384

TQFP144

U4

BK3\_FB19\_MC3

BK3\_FB19\_MC4

BK3\_FB19\_MC5

BK3\_FB19\_MC12

BK3\_FB19\_MC13

BK3\_FB19\_MC14

BK3\_FB20\_MC1

BK3\_FB20\_MC2

BK3\_FB20\_MC3

BK3\_FB20\_MC4

BK3\_FB20\_MC5

BK3\_FB20\_MC13

BK3\_FB21\_MC1

BK3\_FB21\_MC3

BK3\_FB21\_MC12

BK3\_FB21\_MC15

BK3\_FB22\_MC2

BK3\_FB22\_MC12

BK3\_FB22\_MC14

BK3\_FB23\_MC3

BK3\_FB23\_MC4

BK3\_FB23\_MC5

BK3\_FB23\_MC12

BK3\_FB23\_MC13

BK3\_FB23\_MC14

BK3\_FB24\_MC2

BK3\_FB24\_MC12

BK3\_FB24\_MC14

XC2C384

TQFP144

B

143

BK2\_FB1\_MC3\_GSR

142

BK2\_FB1\_MC4

140

BK2\_FB1\_MC12

139

BK2\_FB1\_MC13

2

BK2\_FB2\_MC1\_GTS2

3

BK2\_FB2\_MC3\_GTS3

4

BK2\_FB2\_MC4

5

BK2\_FB2\_MC5\_GTS0

6

BK2\_FB2\_MC15\_GTS1

7

BK2\_FB2\_MC16

XILINX

CoolRunner II

CPLD

XILINX

CoolRunner II

CPLD

138

BK2\_FB3\_MC3

137

BK2\_FB3\_MC4

136

BK2\_FB3\_MC5

135

BK2\_FB3\_MC12

134

BK2\_FB3\_MC16

9

BK2\_FB4\_MC1

10

BK2\_FB4\_MC2

11

BK2\_FB4\_MC3

12

BK2\_FB4\_MC4

133

BK2\_FB5\_MC2

132

BK2\_FB5\_MC3

131

BK2\_FB5\_MC13

130

BK2\_FB5\_MC15

129

BK2\_FB5\_MC16

13

BK2\_FB6\_MC2

14

BK2\_FB6\_MC3

15

BK2\_FB6\_MC4

16

BK2\_FB6\_MC13

17

BK2\_FB6\_MC14

18

BK2\_FB6\_MC16

112

BK4\_FB13\_MC3

113

BK4\_FB13\_MC4

114

BK4\_FB13\_MC12

115

BK4\_FB13\_MC13

111

BK4\_FB14\_MC1

110

BK4\_FB14\_MC2

107

BK4\_FB14\_MC3

106

BK4\_FB14\_MC4

105

BK4\_FB14\_MC5

104

BK4\_FB14\_MC13

116

BK4\_FB15\_MC2

117

BK4\_FB15\_MC5

118

BK4\_FB15\_MC13

119

BK4\_FB15\_MC15

120

BK4\_FB15\_MC16

103

BK4\_FB16\_MC1

102

BK4\_FB16\_MC3

101

BK4\_FB16\_MC14

100

BK4\_FB16\_MC16

121

BK4\_FB17\_MC2

124

BK4\_FB17\_MC12

125

BK4\_FB17\_MC13

126

BK4\_FB17\_MC14

128

BK4\_FB17\_MC16

98

BK4\_FB18\_MC3

97

BK4\_FB18\_MC4

96

BK4\_FB18\_MC5

95

BK4\_FB18\_MC12

94

BK4\_FB18\_MC13

B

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

CPLD\_MISC1

CPLD\_MISC3

CPLD\_MISC5

CPLD\_MISC7

CPLD\_MISC9

CPLD\_MISC11

CPLD\_MISC13

CPLD\_MISC15

CPLD\_MISC17

CPLD\_MISC19

CPLD\_MISC21

CPLD\_MISC23

CPLD\_MISC25

CPLD\_MISC2

CPLD\_MISC4

CPLD\_MISC6

CPLD\_MISC8

CPLD\_MISC10

CPLD\_MISC12

D[0:23]

RD

WRL

FLAG3\_A

DMAR0

MS1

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

IDC13X2

C85

0.01UF

0402

C77

0.01UF

0402

P6

1.8V

CPLD\_MISC2

CPLD\_MISC4

CPLD\_MISC6

CPLD\_MISC8

CPLD\_MISC10

CPLD\_MISC12

CPLD\_MISC14

CPLD\_MISC16

CPLD\_MISC18

CPLD\_MISC20

CPLD\_MISC22

CPLD\_MISC24

CPLD\_MISC26

C84

C83

0.01UF

0402

CPLD

C78

0.01UF

0402

0.01UF

0402

3.3V

C80

0.01UF

0402

C79

0.01UF

0402

CPLD

C

3.3V

R203

10K

0805

C50

0.01UF

0402

C

1

3

5

7

9

11

13

IDC7X2

C49

0.01UF

0402

2

4

6

8

10

12

14

C81

0.01UF

0402

TDO\_A

TDO

DSP JTAG HEADER

DA\_EMULATOR\_SELECT

ZP4

R180

0

0805

DNP

DA\_EMULATOR\_EMU

DA\_EMULATOR\_TMS

DA\_EMULATOR\_TCK

DA\_EMULATOR\_TRST

DA\_EMULATOR\_TDI

DA\_EMULATOR\_TDO

RESET

R188

4.7K

0805

DA\_SOFT\_RESET

C82

0.01UF

0402

Title

Size

C

Date R208

0

0805

R209

0

0805

GND

TDI\_B

TDO\_B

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

All USB interface is considered proprietary and has

been omitted from this schematic.

When designing your JTAG interface please refer to the

Engineer to Engineer Note EE-68 which can be found at

http://www.analog.com

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

JTAG/CPLD FOR AUDIO

Board No.

A0178-2002

1-10-2007\_10:57

Sheet

SHGND

D

D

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

TMS

TCK

TRST

TDI

TDO

EMU

CPLD\_TCK

CPLD\_TDO

CPLD\_TDI

CPLD\_TMS

12

of Rev

2.1C

15

1

2

3

4

1

2

3

4

J8

A

1

2

3

7\_5V\_POWER

CON005

C47

1000PF

1206

SHGND

3.3V

VR4

2

6

C73

0.47UF

0805

INPUT

SD

F1

5A

FUS005

C48

1000PF

1206

SHGND

ERR

3

OUTPUT

FB

GND

4

ADP3331ARTZ

SOT23-6

1

5

D1

MBRS540T3G

5A

SMC

FER7

600

1206

FER6

600

1206

R234

332.0K

0805

R202

0

1206

FER5

190

FER002

4

1

C74

4.7UF

0805

3

2

1.8V

D2

MBRS540T3G

5A

SMC

R192

340.0K

0805

R201

698.0K

0805

<!-- image -->

A

B

UNREG\_IN

B

C

D

<!-- image -->

TP2

TP3

TP4

TP5

TP9

TP10

TP11

TP8

M1

RUBBER FOOT

MSC009

C

MH1

M3

M2

RUBBER FOOT

MH3

SHGND

M4

RUBBER FOOT

MSC009

RUBBER FOOT

MSC009

MSC009

Title

Size

C

Date M5

RUBBER FOOT

MSC009

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

POWER PAGE1

Board No.

1-10-2007\_10:57

A0178-2002

D

MH2

MH4

MH5

Sheet

13

of Rev

2.1C

15

1

2

3

4

1

2

3

4

2.5V

R182

820

0402

C65

680PF

0603

R181

38.3K

0603

R177

12.1K

0402

DGND2

A

UNREG\_IN

R176

18K

0402

C64

1500PF

0402

A

EN2

SW1

VREG

DH1

DL1

L7

1UH

IND011

CT17

330UF

D

C63

22PF

0805

D6

BAT54A

SOT23D

R196

1.2K

0402

CT18

330UF

D

D3

BAT54

SOT23D

3

Q1

MMBT3904

SOT23

2

C94

1UF

0603

C62

1UF

0603

R171

0

0402

R170

0

0402

VREG

UNREG\_IN

POK\_1V

C66

0.1UF

0402

1

D8

BZX84C5V6

SOT23D

BGND

C93

1UF

0603

R198

10

0603

C95

1UF

0603

DGND3

POK\_1V

R175

1.1K

0402

R183

100K

0603

R2

0

0402

DNP

C59

22000PF

0402

DGND2

20

23

21

22

18

1

32

24

31

25

27

28

30

4

33

2

VR3

CSL1

BST1

SW1

DH1

DL1

FB1

COMP1

POK1

TRK1

EN1

LDOSD

IN

SS1

GND

NC

SYNC

ADP1823

LFCSP32

R197

10K

0402

C102

22000PF

0402

DGND3

14

CSL2

11

BST2

SW2

13

DH2

12

16

DL2

7

COMP2

6

FB2

5

UV2

10

POK2

26

EN2

8

TRK2

3

FREQ

VREG

29

PV

17

9

SS2

19

PGND1

15

PGND2

B

VR2

16

PVCC

12

VCC

5

FREQ

6

SHND

7

PWGD

9

SS

4

SYNC

8

GND

ADP1821

QSOP16

AGND2

B

D5

BAT54

SOT23D

EN2

C60

1UF

0603

R174

1.1K

0402

R169

100K

0603

R184

10K

0402

BST

1

2

DH

3

SW

15

DL

CSL

13

COMP

11

PGND

14

10

BGND

VREG

C76

22000PF

0402

DGND2

FB

C101

1UF

0603

R204

1.50K

0402

C100

2.2PF

0402

C61

1UF

0603

R173

0

0402

R172

0

0402

C86

1UF

0603

AGND2

DGND2

R200

0

0402

R195

15.0K

0603

C96

47PF

1206

D4

BAT54

SOT23D

R189

10K

0402

C87

82PF

0402

W3

COPPER

3A

W4

COPPER

1A

R199

0

0402

C88

4700PF

0603

C97

4700PF

0603

SW2

VREG

DH2

DL2

1.5V

R193

15.0K

0603

R185

10.0K

0402

DGND2

R210

8.20K

0603

R211

10.0K

0603

DGND3

R194

430

0402

R212

2.0K

0603

C98

2200PF

0603

BGND

UNREG\_IN

UNREG\_IN

C89

1200PF

0402

C

U19

4

3

2

1

4

3

2

1

4

3

2

1

C36

10UF

1210

C110

10UF

1210

GATE

S3

S2

S1

IRF7821

SOIC8

U21

GATE

S3

S2

S1

IRF7832

SOIC8

U20

GATE

S3

S2

S1

IRF7832

SOIC8

C

DH1

DL1

DH2

DL2

5

D4

6

D3

7

D2

8

D1

5

D4

6

D3

7

D2

8

D1

5

D4

6

D3

7

D2

8

D1

4

2

U16

G1

G2

FDS9926A

SOIC8

U17

4

2

G1

G2

FDS9926A

SOIC8

L6

0.7UH

IND010

5

D1A

6

D1B

S1

3

7

D2A

8

D2B

S2

1

AGND2

5

D1A

6

D1B

S1

3

7

D2A

8

D2B

S2

1

Title

Size

C

Date CT19

470UF

E

BGND

AGND2

BGND

DGND3

SW1

L4

10UH

IND012

L5

8.2UH

IND012

SW2

CT16

470UF

E

W1

COPPER

15A

W5

COPPER

1A

C99

10UF

0805

C90

10UF

0805

C58

10UF

0805

ANALOG

CT21

100UF

C92

10UF

0805

2.5V

C91

10UF

0805

1.5V

C57

10UF

0805

C

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-TS201S EZ-KIT LITE

POWER PAGE2

Board No.

1-10-2007\_10:57

A0178-2002

D

1.0V

D

CT22

470UF

E

C33

10UF

0805

CT23

470UF

E

CT20

100UF

C

Sheet

14

of Rev

2.1C

15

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

ALL BYPASS CAPS SHOULD BE PLACED AS CLOSE AS POSSIBLE TO THE CORISPONDING IC

TRACES FROM COMPONENT TO CAPACITOR AND FROM THE CAPACITOR TO GND SHOULD BE AS SHORT AS POSSIBLE

THE PRIORITY FOR THE PLACEMENT:

1V\_DSP\_X

1\_5V\_DSP\_X

2\_5V\_DSP\_X

D

C

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

A

B

<!-- image -->

<!-- image -->

20 Cotton Road

Nashua, NH 03063

ANALOG

DEVICES

PH: 1-800-ANALOGD

| Title | ADSP-TS201S EZ-KIT LITE DSP BYPASS CAPS | ADSP-TS201S EZ-KIT LITE DSP BYPASS CAPS | ADSP-TS201S EZ-KIT LITE DSP BYPASS CAPS | ADSP-TS201S EZ-KIT LITE DSP BYPASS CAPS | ADSP-TS201S EZ-KIT LITE DSP BYPASS CAPS |
| - | - | - | - | - | - |
| C Size | Board No. | A0178-2002 | A0178-2002 | A0178-2002 | Rev 2.1C |
| Date | 1-10-2007_10:57 | Sheet | 15 | of | 15 |

D

C

1

2

3

4

## I INDEX

## A

| AD1854 digital-to-analog converters (DACs), | diagram of locations, 1-4, 2-20 |
| - | - |
| 1-12 | J10 (audio out), 2-21 |
| AD1871 analog-to-digital converters (ADCs), | J1 (expansion), 2-3, 2-22 |
| 1-12 | J2 (expansion), 2-3, 2-22 |
| amplification gains, 2-5 | J3 (expansion), 2-3, 2-22 |
| audio | J4-7 (link ports), 2-23 |
| amplification 2-5 | J8 (power), 2-21 |
| selection (SW1), connectors (J9-10), 2-21 | J9 (audio in), 2-5, 2-21 |
| interface, 1-12 | ZJ1 (USB), 2-22 ZP4 (JTAG), 2-4, 2-21 |
| B | contents, of this EZ-KIT Lite package, 1-2 CONTROLIMP1-0 resistors, 2-14 |
| bill of materials, A-1 | control impedance selection (R131, R143), |
| ~BMS boot memory select pins, 1-7, 2-3 | 2-14 |
| board schematic, B-1 | core |
| boot mode switch (SW2), 2-7 | power regulators, 2-2 |
| bus control configuration, 1-9 | speed, 2-3 |
| C | customer support, xiv |
| CLKIN pins, 2-12 | D |
| CLKOUT pins, 2-4 | D23-0 pins, 1-12 default configuration, of this EZ-KIT Lite, |
| clock | 1-3 |
| frequency, 2-12 | DIP switches diagram of locations, |
| generator (U1), 2-3, 2-12 | 2-5 |
| ratio settings, 2-13 | SW10, 2-5, 2-9 |
| codecs, See AD1871, AD1854 | SW1 (audio amplification) switch, 2-5 |
| complex programmable logic device (CPLD), | SW2, 2-5, 2-7, 2-8 |
| 1-12 | driver mode resistors (CONTROLIMP1-0), |
| configuration, of this EZ-KIT Lite, 1-3 | 2-14 |
|  | drive strength selection (R132, R135-136), |
| configuration resistors, 2-10 | 2-15 |

## INDEX

```
field-programmable gate arrays (FPGAs), ix IRQ0_A (SW4) interrupt pins, 1-11, 2-19 LVDS signaling, 1-12
```

```
DS2-0 pins, 2-15 E EPROM boot mode, 2-7 example programs, 1-13 expansion interface, 2-3, 2-9, 2-22 external interrupts, 1-11 memory, xi, 1-7, 2-4 memory space (MSSD0), 1-8 ports, 2-3 voltage regulator, 2-3 EZ-KIT Lite board architecture, 2-2 F features, of this EZ-KIT Lite, x FLAG LEDs (LED3-6), 2-17 push buttons (SW6-9), 2-18 source switch (SW10), 2-9 FLAG0_A (SW9) pins, 1-11, 2-18 FLAG0_B (SW6) pins, 1-11, 2-18 FLAG1_A (SW8) pins, 1-11, 2-18 FLAG1_B (SW7) pins, 1-11, 2-18 FLAG2_A (LED4) pins, 1-11, 2-18 FLAG2_B (LED5) pins, 1-11, 2-18 FLAG3_A (LED6) pins, 1-11, 1-12, 2-18 FLAG3_B (LED3) pins, 1-11, 1-12, 2-18 FLAGREG registers, 1-10 flash memory boot memory select pins, 2-3 map of, 1-9 frequency, 1-13, 2-12 G general-purpose IO pins, -xi, 2-18 GND pins, 2-23
```

```
I impedance selection, 2-14 input clock, 2-3 installation, of this EZ-KIT Lite, 1-5 interface connectors, xi internal DRAM power regulator, 2-2 memory, 1-7, 1-8, 2-4 interrupt enable settings (SW2), 2-8 pins (IRQ3-0), 1-11 push buttons (SW4-5), 2-19 source switch (SW10), 2-9 IRQ0_B (SW5) interrupt pins, 1-11, 2-19 J JTAG connector (ZP4), 2-4, 2-21 emulation port, 2-4 L LEDs diagram of locations, 1-4, 2-16 LED1 (power), 2-16 LED3 (FLAG3_B), 1-11, 2-18 LED4 (FLAG2_A), 1-11, 2-18 LED5 (FLAG2_B), 1-11, 2-18 LED6 (FLAG3_A), 1-11, 2-18 LED8 (master reset), 2-16 ZLED3 (USB monitor), 1-5, 2-18 license restrictions, 1-7 link ports connections, 1-12 width settings (SW2), 2-8
```

| M | resistors |
| - | - |
| master processors, 2-10 memory map, of this EZ-KIT Lite, 1-7 select pins, See ~BMS, ~MS0, 1-7 microphones, 2-5 ~MS0 memory bank 0 select pins, 1-7, 1-8, 2-3 | diagram of locations, 2-10 clock mode settings, 2-12 control impedance selection, 2-14 drive strength selection, 2-15 processor ID settings, 2-11 restrictions, of the license, 1-7 connectors, 1-12, 2-23 |
|  | S schematic, of this EZ-KIT Lite, B-1 SCLK pins, 2-14 SCLKRAT2-0 pins, 2-3, 2-12, 2-13 |
|  | RJ-45 |
| MSSD0 external memory space, 1-8 |  |
|  | RX port, 1-12 |
| N notation conventions, xxi |  |
| O oscillators (U18), 2-3, 2-12 | SDRAM |
|  | interface, 1-8 |
| P package contents, 1-2 power | start/end addresses, 1-8 SDRCON registers, 1-8, 2-7 |
| connector (J8), 2-21 LED (LED1), 2-16 regulators, 2-2 supply specifications, 2-23 processor IDs, 1-8, 1-12, 2-10, 2-15 programmable flag pins, See flags by (FLAGs) push buttons See also push buttons by name diagram of locations, 2-16 | setup, of this EZ-KIT Lite, 1-4 SOC registers, 1-8 specifications, of the power supply, 2-23 SQSTAT registers, 1-10 startup, of this EZ-KIT Lite, 1-5 |
|  | SW10 (FLAG/IRQ) DIP switch, |
|  | 2-9 SW1 (audio amplification) switch, 2-5 |
| name | SW2 DIP switch, 2-7, 2-8 SW3 (reset) push button, 2-19 |
| (SWx) | SW4 (IRQ0_A) push button, 1-11, SW5 (IRQ0_B) push button, 1-11, |
|  | 2-19 2-19 SW6 (FLAG0_B) push button, 1-11, 2-18 |
|  | SW7 (FLAG1_B) push button, 1-11, 2-18 |
| R registration, of this product, | SW8 (FLAG1_A) push button, 1-11, 2-18 SW9 (FLAG0_A) push button, 1-11, 2-18 |
| 1-3 reset | SYSCON registers, 1-8, 2-7 |
| master (LED8), 2-16 | system architecture, of this EZ-KIT |
| processor, 2-6 |  |
| push button (SW3), | T |
|  | Lite, 2-2 |
| 2-19 |  |

## INDEX

| U | V |
| - | - |
| USB cable, 1-3 connector (ZJ1), 2-22 interface, 1-9, 2-7, 2-21 monitor LED (ZLED3), 2-18 | VisualDSP++ documentation, xix environment, 1-5 online Help, xviii voltage regulators, xi, 2-2 |