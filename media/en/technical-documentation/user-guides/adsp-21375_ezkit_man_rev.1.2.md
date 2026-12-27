<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-21375 EZ-KIT Lite ® Evaluation System Manual

Revision 1.2, August 2012

Part Number 82-000940-02

<!-- image -->

## Copyright Information

© 2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, CrossCore, EngineerZone, EZ-KIT Lite, SHARC, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-21375 EZ-KIT Lite is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADSP-21375 EZ-KIT Lite has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC amended by 93/68/EEC and therefore carries the 'CE' mark.

The ADSP-21375 EZ-KIT Lite has been appended to Analog Devices, Inc. EMC Technical File (EMC TF) referenced 'DSPTOOLS1' dated December 21, 1997 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA1.027

<!-- image -->

Issued by: Technology International (Europe) Limited 60 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview .......................................................................... | x |
| - | - |
| Purpose of This Manual .............................................................. | xiii |
| Intended Audience ...................................................................... | xiii |
| Manual Contents ......................................................................... | xiv |
| What's New in This Manual ......................................................... | xiv |
| Technical Support ......................................................................... | xv |
| Supported Processors .................................................................... | xvi |
| Product Information .................................................................... | xvi |
| Analog Devices Web Site ........................................................ | xvi |
| EngineerZone ........................................................................ | xvii |
| Related Documents .................................................................... | xviii |
| Notation Conventions ................................................................ | xviii |
| USING THE ADSP-21375 EZ-KIT LITE |  |
| Package Contents .......................................................................... | 1-2 |
| Default Configuration ................................................................... | 1-3 |
| CCES Install and Session Startup | .................................................. 1-4 |
| Session Startup ........................................................................ | 1-6 |

## Contents

| VisualDSP++ Install and Session | ................................................... 1-8 |
| - | - |
| Session Startup ........................................................................ | 1-9 |
| CCES Evaluation License ........................................................... | 1-10 |
| VisualDSP++ Evaluation License ................................................. | 1-11 |
| External Memory ........................................................................ | 1-12 |
| ELVIS Interface .......................................................................... | 1-13 |
| Analog Audio ............................................................................. | 1-14 |
| LEDs and Push Buttons .............................................................. | 1-15 |
| Example Programs ...................................................................... | 1-17 |
| Board Design Database ............................................................... | 1-17 |
| ADSP-21375 EZ-KIT LITE HARDWARE REFERENCE | ADSP-21375 EZ-KIT LITE HARDWARE REFERENCE |
| System Architecture ...................................................................... | 2-2 |
| External Port ........................................................................... | 2-3 |
| DAI Interface .......................................................................... | 2-4 |
| DPI Interface .......................................................................... | 2-5 |
| FLAG Pins .............................................................................. | 2-6 |
| External PLL ........................................................................... | 2-7 |
| Expansion Interface ................................................................. | 2-7 |
| JTAG Emulation Port ............................................................. | 2-8 |
| Switches ....................................................................................... | 2-9 |
| Boot Mode and Clock Ratio Select Switch (SW2) | 2-10 |
| Codec Setup Switch (SW3) ................................................... | 2-11 |
| Electret Microphone Select Switch (SW4) .............................. | 2-12 |
| UART Enable Switch (SW5) ................................................. | 2-12 |

## Contents

| Loopback Test Switches (SW6 and SW14) ............................. | 2-12 |
| - | - |
| Push Button Enable Switch (SW7) ......................................... | 2-13 |
| ELVIS Oscilloscope Configuration Switch (SW1) ................... | 2-13 |
| ELVIS Function Generator Configuration Switch (SW13) ...... | 2-14 |
| AD1835A and Flash Disconnect Switch (SW15) .................... | 2-15 |
| LEDs and Push Buttons .............................................................. | 2-15 |
| General Purpose LEDs (LED1-8) .......................................... | 2-16 |
| Power LED (LED9) ............................................................... | 2-16 |
| Reset LED (LED10) .............................................................. | 2-16 |
| USB Monitor LED (ZLED3) ................................................. | 2-16 |
| Push Buttons (SW8-11) ........................................................ | 2-17 |
| Board Reset Push Button (SW12) .......................................... | 2-17 |
| Jumpers ...................................................................................... | 2-18 |
| VCO Select Jumper (JP1) ...................................................... | 2-19 |
| ELVIS Select Jumper (JP2) .................................................... | 2-19 |
| ELVIS Voltage Selection Jumper (JP3) ................................... | 2-20 |
| ELVIS Programmable Flag Jumper (JP4) ................................ | 2-20 |
| Connectors ................................................................................. | 2-21 |
| Expansion Interface Connectors (J1-3) .................................. | 2-22 |
| Audio In RCA Connector (J10) ............................................. | 2-22 |
| Audio Out RCA Connector (J5) ............................................ | 2-23 |
| Headphone Out Jack (J9) ...................................................... | 2-23 |
| Power Jack (J4) ...................................................................... | 2-23 |
| S/PDIF Coax Connectors (J7 and J8) .................................... | 2-24 |

## Contents

| DPI Header (P3) ................................................................... | 2-24 |
| - | - |
| DAI Header (P4) .................................................................. | 2-25 |
| JTAG Header (ZP4) .............................................................. | 2-25 |
| ADSP-21375 EZ-KIT LITE BILL OF MATERIALS |  |
| ADSP-21375 EZ-KIT LITE SCHEMATIC |  |

INDEX

## PREFACE

Thank you for purchasing the ADSP-21375 EZ-KIT Lite ® , Analog Devices, Inc. evaluation system for SHARC ®  processors.

SHARC processors are based on a 32-bit super Harvard architecture that includes a unique memory architecture comprised of two large on-chip, dual-ported SRAM blocks coupled with a sophisticated I/O processor, which gives a SHARC processor the bandwidth for sustained high-speed computations. SHARC processors represents today's de facto standard for floating-point processing, targeted toward premium audio applications.

The evaluation system is designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) and VisualDSP++ ®  development environments to test capabilities of the ADSP-21375 SHARC processors. The development environment aids advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and ADSP-21375 assembly
- Load, run, step, halt, and set breakpoints in application program
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

Access to the ADSP-21375 processor from a personal computer (PC) is achieved through a USB port or an external JTAG emulator. The USB interface provides unrestricted access to the ADSP-21375 processor and evaluation board peripherals. Analog Devices JTAG emulators offer faster communication between the host PC and target hardware. Analog Devices carries a wide range of in-circuit emulation products. To learn more about Analog Devices emulators and processor development tools, go to http://www.analog.com/dsp/tools .

The ADSP-21375 EZ-KIT Lite provides example programs to demonstrate the capabilities of the evaluation board.

## Product Overview

The board features:

- Analog Devices ADSP-21375 processor
- 208-pin MQFP package
- 266 MHz core clock speed
- Synchronous dynamic random access memory (SDRAM)
- 2M x 16-bit x 4 banks
- Flash memory
- 1M x 8-bit
- Serial peripheral interface (SPI) flash memory
- 2M bit

- Analog audio interface
- Analog Devices AD1835A audio codec
- 4 x 2 RCA phono jack for four channels of stereo output
- 2 x 1 RCA phono jack for one channel of stereo input
- 3.5 mm headphone jack for one channel stereo output
- Universal asynchronous receiver/transmitter (UART)
- ADM3202 RS-232 driver/receiver
- DB9 female connector
- National Instruments Educational Laboratory Virtual Instrumentation Suite (ELVIS) Interface
- LabVIEW™-based virtual instruments
- Multifunction data acquisition device
- Bench-top workstation and prototype board
- LEDs
- Eleven LEDs: one power (green), one board reset (red), one USB monitor (amber), and eight general-purpose (amber)
- Push buttons
- Five push buttons: one reset, two connected to DAI and two connected to the FLAG pins of the processor

- Expansion interface (type A)
- Parallel port, FLAG pins, DPI, DAI
- Other features
- JTAG ICE 14-pin header
- Test points for processor current measurement
- DPI header
- DAI header

The EZ-KIT Lite board has a total of 1 MB of parallel flash memory and 2M bit of SPI flash memory. Flash memories can store user-specific boot code and allow the board to run as a standalone unit. For more information, see 'External Memory' on page 1-12 and 'Boot Mode and Clock Ratio Select Switch (SW2)' on page 2-10. The board has 16 MB of SDRAM, which can be used at runtime or from which code can be executed.

The DAI port of the processor is connected to the AD1835A audio codec and an external phase lock loop (PLL). The DAI interface facilitates development of digital and analog audio signal-processing applications. See 'Analog Audio' on page 1-14 for more information.

The DPI port of the processor is connected to the UART and SPI interfaces. The UART interface can connect to a standard RS-232, while the SPI connects to the 2M bit of serial flash memory.

Additionally, the EZ-KIT Lite board provides access to all of the processor's peripheral ports. Access is provided in the form of a three-connector expansion interface. See 'Expansion Interface' on page 2-7 for details.

## Purpose of This Manual

The ADSP-21375 EZ-KIT Lite Evaluation System Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the ADSP-21375 EZ-KIT Lite. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture and instruction set.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and the user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'Using the ADSP-21375 EZ-KIT Lite' on page 1-1 Provides information on the EZ-KIT Lite from a programmer's perspective and provides an easy-to-access memory map.
- Chapter 2, 'ADSP-21375 EZ-KIT Lite Hardware Reference' on page 2-1 Provides information on the hardware aspects of the evaluation system.
- Appendix A, 'ADSP-21375 EZ-KIT Lite Bill of Materials' on page A-1 Provides a list of components used to manufacture the EZ-KIT Lite board.
- Appendix B, 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1 Provides the resources to allow board-level debugging or to use as a reference guide. Appendix B is part of the online help.

## What's New in This Manual

This is revision 1.2 of the ADSP-21375 EZ-KIT Lite Evaluation System Manual . The manual has been updated to include CCES information. Additional changes include the following.

- Modifications and corrections based on errata reports against the previous manual revision have been made.
- Added note in the 'System Architecture' section:

<!-- image -->

There is no S/PDIF interface on the ADSP-21375 processor.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

www.analog.com/adi-sales

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Processors

The ADSP-21375 EZ-KIT Lite evaluation system supports Analog Devices ADSP-21375 SHARC processors.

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
| ADSP-21371/ADSP-21375 SHARC Processor Data Sheet | General functional description, pinout, and timing of the processor |
| ADSP-2137x SHARC Processor Hardware Reference | Description of the internal processor architec- ture, registers, and all peripheral functions |
| SHARC Processor Programming Reference | Description of all allowed processor assembly instructions |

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

## Notation Conventions

## 1 USING THE ADSP-21375 EZ-KIT LITE

This chapter provides specific information to assist you with development of programs for the ADSP-21375 EZ-KIT Lite evaluation system.

The information appears in the following sections.

- 'Package Contents' on page 1-2 Lists items contained in your EZ-KIT Lite package.
- 'Default Configuration' on page 1-3 Shows the default configuration of the EZ-KIT Lite board.
- 'CCES Install and Session Startup' on page 1-4 Instructs how to start a new or open an existing EZ-KIT Lite session using CCES.
- 'VisualDSP++ Install and Session' on page 1-8 Instructs how to start a new or open an existing EZ-KIT Lite session using VisualDSP++.
- 'CCES Evaluation License' on page 1-10 Describes the CCES demo license shipped with the EZ-KIT Lite.
- 'VisualDSP++ Evaluation License' on page 1-11 Describes the VisualDSP++ demo license shipped with the EZ-KIT Lite.
- 'External Memory' on page 1-12 Defines the memory map of the EZ-KIT Lite; describes how to access external memory.

- 'ELVIS Interface' on page 1-13 Describes the on-board National Instruments Educational Laboratory Virtual Instrumentation Suite (NI ELVIS) interface.
- 'Analog Audio' on page 1-14· Describes how to set up and communicate with the on-board audio codec.
- 'LEDs and Push Buttons' on page 1-15 Describes the board's general-purpose I/O pins and buttons.
- 'Example Programs' on page 1-17 Provides information about example programs included in the evaluation system.
- 'Board Design Database' on page 1-17 Highlights the available technical resources for the design, layout, fabrication, and assembly of the EZ-KIT Lite.

For information on the graphical user interface, including the boot loading, target options, and other facilities of the EZ-KIT Lite system, refer to the online help.

For detailed information on how to program the ADSP-21375 SHARC processor, refer to the documents referenced in 'Related Documents'.

## Package Contents

Your ADSP-21375 EZ-KIT Lite evaluation system package contains the following items.

- ADSP-21375 EZ-KIT Lite board
- Universal 7V DC power supply
- USB 2.0 cable

- 3.5 mm stereo headphones
- 6-foot RCA audio cable
- 6-foot 3.5 mm/RCA x 2 Y-cable

If any item is missing, contact the vendor where you purchased your EZ-KIT Lite or contact Analog Devices, Inc.

## Default Configuration

The EZ-KIT Lite evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Lite boards in the protective shipping package.

<!-- image -->

The ADSP-21375 EZ-KIT Lite board is designed to run outside your personal computer as a standalone unit. You do not have to open your computer case.

When removing the EZ-KIT Lite board from the package, handle the board carefully to avoid the discharge of static electricity, which may damage some components. Figure 1-1 shows the default jumper settings, DIP switch, connector locations, and LEDs used in installation. Confirm that your board is set up in the default configuration before continuing.

Figure 1-1. EZ-KIT Lite Hardware Setup

<!-- image -->

## CCES Install and Session Startup

For information about CCES and to download the software, go to www.analog.com/CCES . A link for the ADSP-21375 EZ-KIT Lite Board Support Package (BSP) for CCES can be found at

http://www.analog.com/SHARC/EZKits .

Follow these instructions to ensure correct operation of the product software and hardware.

Step 1: Connect the EZ-KIT Lite board to a personal computer (PC) running CCES using one of two options: an Analog Devices emulator or via the debug agent.

## Using an Emulator:

1. Plug one side of the USB cable into the USB connector of the emulator. Plug the other side into a USB port of the PC running CCES.
2. Attach the emulator to the header connector ZP4 (labeled JTAG ) on the EZ-KIT Lite board.

## Using the on-board Debug Agent:

1. Plug one side of the USB cable into the USB connector of the debug agent ZJ1 (labeled USB ).
2. Plug the other side of the cable into a USB port of the PC running CCES.

Step 2: Attach the provided cord and appropriate plug to the 7V power adaptor.

1. Plug the jack-end of the power adaptor into the power connector J4 on the EZ-KIT Lite board.
2. Plug the other side of the power adaptor into a power outlet. The power LED (labeled LED9 ) is lit green when power is applied to the board.
3. Power the emulator (if used). Plug the jack-end of the assembled power adaptor into the emulator and plug the other side of the power adaptor into a power outlet. The enable/power indicator is lit green when power is applied.

Step 3 (if connected through the debug agent): Verify that the yellow USB monitor LED (labeled ZLED3 )and the green power LED (labeled ZLED9 ) on the debug agent are both on. This signifies that the board is communicating properly with the host PC and ready to run CCES.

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

4. Ensure Blackfin is selected in Processor family . In Processor type , select ADSP-21375 . Click Next .

The Select Connection Type page of the Session Wizard appears.

5. Select one of the following:
- For standalone debug agent connections, EZ-KIT Lite and click Next .
- For emulator connections, Emulator and click Next .

The Select Platform page of the Session Wizard appears.

6. Do one of the following:
- For standalone debug agent connections, ensure that the selected platform is ADSP-21375 EZ-KIT Lite via Debug Agent.
- For emulator connections, choose the type of emulator that is connected to the board.
7. Click Finish to close the wizard.

The new debug configuration is created and added to the program(s) to load list.

8. In the Program(s) to load section, choose the program to load when connecting to the board. If not loading any program upon connection to the target, do not make any changes.

Note that while connected to the target, there is no way to choose a program to download. To load a program once connected, terminate the session.

<!-- image -->



To delete a configuration, go to the Debug Configurations dialog box and select the configuration to delete. Click and choose Yes when asked if you wish to delete the selected launch configuration. Then Close the dialog box.

<!-- image -->



To disconnect from the target board, click the terminate button (red box) or choose Run &gt; Terminate .

To delete a session, choose Target &gt; Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

## VisualDSP++ Install and Session

For information about VisualDSP++ and to download the software, go to www.analog.com/VisualDSP .

1. Plug the provided power supply into J4 on the EZ-KIT Lite board. Visually verify that the green power LED ( LED9 ) is on.
2. Verify that the red reset LED ( LED10 ) goes on for a moment and then goes off, and, finally, LED1 through LED8 are sequentially blinking.
3. Connect one end of the USB cable to an available full speed USB port on your PC and the other end to ZJ1 on the ADSP-21375 EZ-KIT Lite board.
4. Verify that the yellow USB monitor LED ( ZLED3 , located near the USB connector) is lit. This signifies that the board is communicating properly with the host PC and is ready to run VisualDSP++.

## Session Startup

1. If you are running VisualDSP++ for the first time, navigate to the VisualDSP++ environment via the Start &gt; Programs menu. The main window appears. Note that VisualDSP++ does not connect to any session. Skip the rest of this step to step 2.

If you have run VisualDSP++ previously, the last opened session appears on the screen. You can override the default behavior and force VisualDSP++ to start a new session by pressing and holding down the Ctrl key while starting VisualDSP++. Do not release the Ctrl key until the Session Wizard appears on the screen. Go to step 3.

2. To connect to a new EZ-KIT Lite session, start Session Wizard by selecting one of the following.
- From the Session menu, New Session .
- From the Session menu, Session List . Then click New Session from the Session List dialog box.
- From the Session menu, Connect to Target .
3. The Select Processor page of the wizard appears on the screen. Ensure SHARC is selected in Processor family . In Choose a target processor , select ADSP-21375 . Click Next .
4. The Select Connection Type page of the wizard appears on the screen. Select EZ-KIT Lite and click Next .

5. The Select Platform page of the wizard appears on the screen. Ensure that the selected platform is ADSP-21375 EZ-KIT Lite via Debug Agent . Specify your own Session name for your session or accept the default name.

The session name can be a string of any length; although, the box displays approximately 32 characters. The session name can include space characters. If you do not specify a session name, VisualDSP++ creates a session name by combining the name of the selected platform with the selected processor. The only way to change a session name later is to delete the session and open a new session. Click Next .

6. The Finish page of the wizard appears on the screen. The page displays your selections. Check the selections. If you are not satisfied, click Back to make changes; otherwise, click Finish . VisualDSP++ creates the new session and connects to the EZ-KIT Lite. Once connected, the main window's title is changed to include the session name set in step 5.

<!-- image -->

To disconnect from a session, click the disconnect button

<!-- image -->

or select Session &gt; Disconnect from Target .

To delete a session, select Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

## CCES Evaluation License

The ADSP-21375 EZ-KIT Lite software is part of the Board Support Package (BSP) for the SHARC ADSP-2137x family. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for 90 days after activation. Once the evaluation period ends, the evaluation license becomes permanently disabled. If the evaluation license is installed but not activated, it allows 10 days of unrestricted use and then becomes disabled. The license can be re-enabled by activation.

An evaluation license can be upgraded to a full license. Licenses can be purchased from:

- Analog Devices directly. Call (800) 262-5645 or 781-937-2384 or go to:

http://www.analog.com/buyonline .

- Analog Devices, Inc. local sales office or authorized distributor. To locate one, go to:

http://www.analog.com/salesdir/continent.asp .

- The EZ-KIT Lite hardware must be connected and powered up to

use CCES with a valid evaluation or full license.

<!-- image -->

## VisualDSP++ Evaluation License

The ADSP-21375 EZ-KIT Lite installation is part of the VisualDSP++ installation. The EZ-KIT Lite is a licensed product that offers an unrestricted evaluation license for the first 90 days. Once the initial unrestricted 90-day evaluation license expires:

1. VisualDSP++ allows a connection to the ADSP-21375 EZ-KIT Lite via the USB Debug Agent interface only. Connections to simulators and emulation products are no longer allowed.
2. The linker restricts a user's program to 4092 words of memory for code space with no restrictions for data space.

<!-- image -->

To avoid errors when opening VisualDSP++, the EZ-KIT Lite hardware must be connected and powered up. This is true for using

-  VisualDSP++ with a valid evaluation or full license.

## External Memory

The EZ-KIT Lite contains three types of memory: parallel flash (1 MB), SPI flash (2M bit), and SDRAM (128M bit). Flash memories can store user-specific boot code and allow the board to run as a standalone unit. For information on how to select a boot device for the processor, see 'Boot Mode and Clock Ratio Select Switch (SW2)' on page 2-10.

Table 1-1 provides start and end addresses of the on-board external memories.

Table 1-1. EZ-KIT Lite Evaluation Board External Memory

| Start Address | End Address | Content |
| - | - | - |
| 0x200000 | 0x9FFFFF | SDRAM memory ( MS0 ) |
| 0x04000000 | 0x040FFFFF | Flash memory ( MS1 ) |
| 0x08000000 0x08000000 | 0x08FFFFFF 0x0BFFFFFF | Unused chip select ( MS2 ) for non-SDRAM addresses Unused chip select ( MS2 ) for SDRAM address |
| 0x0C000000 0x0C000000 | 0x0CFFFFFF 0x0FFFFFFF | Unused chip select ( MS3 ) for non-SDRAM addresses Unused chip select ( MS3 ) for SDRAM addresses |

Parallel flash memory and SDRAM are connected to the external memory of the processor.

SDRAM memory is connected to the SDRAM controller of the processor. A set of programmable timing parameters is available to configure the SDRAM banks to support slower memory accesses. Care must be taken when configuring the SDRAM control registers. For more information regarding the SDRAM controller setup, refer to the ADSP-2137x SHARC Processor Hardware Reference .

An example program is included in the EZ-KIT Lite installation directory to demonstrate the controller setup.

SPI flash memory is connected to the SPI port of the processor; SPI flash designates:

- DPI pin 5 ( DPI5 ) as a chip select
- DPI pin 3 ( DPI3 ) as the SPI clock
- DPI pin 1 ( DPI1 ) as the MOSI
- DPI pin 2 ( DPI2 ) as the MISO

By default, the DPI is set up for SPI flash, and any required changes to SPI flash can be made by modifying the DPI interface of the processor. An example program is included in the EZ-KIT Lite installation directory to demonstrate SPI flash memory reads and writes.

Parallel flash memory connects to the asynchronous memory controller of the processor. Each of their respective memory banks can be independently programmed with different timing parameters. For more information on changing wait states to speed up or slow down the asynchronous controller and other setup information, refer to the ADSP-2137x SHARC Processor Hardware Reference .

Example programs are included in the EZ-KIT Lite installation directory to demonstrate flash memory reads and writes.

## ELVIS Interface

The ADSP-21375 EZ-KIT Lite board contains the National Instruments Educational Laboratory Virtual Instrumentation Suite interface. The interface features the DC voltage and current measurement modules, oscilloscope and bode analyzer modules, function generator, arbitrary waveform generator, and digital I/O.

The ELVIS interface is a LabVIEW-based design and prototype environment for university science and engineering laboratories. The ELVIS

interface consists of LabVIEW-based virtual instruments, a multifunction data acquisition (DAQ) device, and a custom-designed bench-top workstation and prototype board. This combination provides a ready-to-use suite of instruments found in most educational laboratories. Because the interface is based on LabVIEW and provides complete data acquisition and prototyping capabilities, the system is ideal for academic coursework that range from lower-division classes to advanced project-based curriculums.

For more information on ELVIS and example demonstration programs, visit National Instruments Web site at www.ni.com .

## Analog Audio

The AD1835A device is a high-performance, single-chip codec featuring four stereo digital-to-analog converters (DACs) for audio output and one stereo analog-to-digital converters (ADCs) for audio input. The codec can input and output data with a sample rate of up to 96 kHz on all channels. A 192 kHz sample rate can be used with one of the DAC channels.

The processor is interfaced with the AD1835A codec via the DAI port. The DAI pins can be configured to transfer serial data from the codec in either time-division multiplexed (TDM) or 2-wire interface mode (TWI). For more information about the codec's connection to the DAI, see 'DAI Interface' on page 2-4.

The master input clock ( MCLK ) for the AD1835A codec can be generated by the on-board 12.288 MHz oscillator or supplied by one of the DAI pins of the processor. Using a DAI pin to generate the MCLK , as opposed to the on-board oscillator, allows synchronization of multiple devices in the system. It is possible to disable the on-board audio oscillator from driving the audio codec and the processor's input pin. For instructions on how to configure the clock, refer to 'Codec Setup Switch (SW3)' on page 2-11.

The AD1835A codec can be configured as a master or as a slave, depending on the DIP switch settings. In master mode, the codec drives the serial port clock and frame sync signals to the processor. In slave mode, the processor must generate and drive all of the serial port clock and frame sync signals. For more information, refer to 'Codec Setup Switch (SW3)' on page 2-11.

The internal configuration registers of the codec are configured using the SPI port of the processor. The DPI pin 4 ( DPI4 register) is used as the select for the device. For information on how to configure the multichannel codec, refer to the product data sheet at AD1835A .

The RCA connector ( J10 ) is used to input analog audio. When using an electret microphone on this connector, configure switch SW4 according to the instructions in 'Electret Microphone Select Switch (SW4)' on page 2-12. The four output channels are connected to the RCA connector ( J5 ). Channel 4 of the codec connects to the headphone jack ( J9 ). For more information, see 'Connectors' on page 2-21.

Example programs are included in the EZ-KIT Lite installation directory to demonstrate how to configure and use the on-board analog audio interface.

## LEDs and Push Buttons

The EZ-KIT Lite has eight general-purpose user LEDs and four general-purpose push buttons.

Two general-purpose push buttons are attached to the FLAG pins of the processor, while the other two are attached to the DAI pins. All of the push buttons are connected to the processor through a DIP switch ( SW7 ). The DIP switch can disconnect the processor pins connected to the push buttons. See 'Push Button Enable Switch (SW7)' on page 2-13 for instructions on how to disable a push button from driving its associated processor pin.

The state of the push buttons connected to the FLAG pins can be determined by reading the FLAG register. The push buttons connected to the DAI pins must be configured as interrupts. It is necessary to set up an interrupt routine to determine each pin's state. Table 1-2 shows the push button and processor connections. Refer to the related example program shipped with the EZ-KIT Lite for more information.

Table 1-2. Push Button Connections

| Push Button Label | Push Button Reference Designator | Processor Pin |
| - | - | - |
| PB1 | SW8 | FLAG1/IRQ1 |
| PB2 | SW11 | FLAG0/IRQ0 |
| PB3 | SW10 | DAI19 |
| PB4 | SW9 | DAI20 |

Table 1-3 summarizes the LED connections to the processor. To use the LEDs connected to the DAI or DPI pins, configure the respective processor's registers. For more information, refer to the ADSP-2137x SHARC Processor Hardware Reference .

Table 1-3. LED Connections

| LED Reference Designator | Processor Pin |
| - | - |
| LED1 | DPI6 |
| LED2 | DPI7 |
| LED3 | DPI8 |
| LED4 | DPI13 |
| LED5 | DPI14 |
| LED6 | DAI15 |

Table 1-3. LED Connections (Cont'd)

| LED Reference Designator | Processor Pin |
| - | - |
| LED7 | DAI16 |
| LED8 | FLAG3/MS3/IRQ3 |

An example program is included in the EZ-KIT Lite installation directory to demonstrate functionality of the LEDs and push buttons.

## Example Programs

Example programs are provided with the ADSP-21375 EZ-KIT Lite to demonstrate various capabilities of the product. The programs are included in the product installation kit and can be found in the Examples folder of the installation. Refer to a readme file provided with each example for more information.

CCES users are encouraged to use the example browser to find examples included with the EZ-KIT Lite Board Support Package.

## Board Design Database

A .zip file containing all of the electronic information required for the design, layout, fabrication and assembly of the product is available for download from the Analog Devices board design database at: http://www.analog.com/sharc-board-design-database .

## 2 ADSP-21375 EZ-KIT LITE HARDWARE REFERENCE

This chapter describes the hardware design of the ADSP-21375 EZ-KIT Lite board.

The following topics are covered.

Describes the ADSP-21375 board configuration and explains how

- 'System Architecture' on page 2-2 the board components interface with the processor.
- 'Switches' on page 2-9 Shows the locations and describes the on-board switches.

Shows the locations and describes the on-board LEDs and push

- 'LEDs and Push Buttons' on page 2-15 buttons.

Shows the locations and describes the on-board configuration

- 'Jumpers' on page 2-18 jumpers.
- 'Connectors' on page 2-21 Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Lite board (Figure 2-1).

Figure 2-1. System Architecture Block Diagram

<!-- image -->

The EZ-KIT Lite is designed to demonstrate the ADSP-21375 processor capabilities. The processor core is powered at 1.2V, and the I/O is powered at 3.3V.

The CLKIN pin of the processor connects to a 16.384 MHz oscillator. The core frequency of the processor is derived by multiplying the frequency at the CLKIN pin by a value determined by the state of processor pins CLKCFG1 and CLKCFG0 . The value at these pins is determined by the state of the SW2 switch (see 'Boot Mode and Clock Ratio Select Switch (SW2)' on page 2-10). By default, the EZ-KIT Lite provides a core frequency of 262.144 MHz. It is possible to change the speed of the processor by changing the value of the PMCTL register.

The SW2 switch also configures the boot mode of the processor. The EZ-KIT Lite is capable of EPROM/flash boot and SPI boot. By default, the EZ-KIT Lite boots from flash memory. For details, see 'Boot Mode and Clock Ratio Select Switch (SW2)' on page 2-10.

<!-- image -->

There is no S/PDIF interface on the ADSP-21375 processor. The schematics show unpopulated S/PDIF components which were used when populating with the ADSP-21371 processor.

## External Port

The external port of the ADSP-21375 processor consists of a 24-bit address bus, 16-bit data memory bus, and control lines. The control lines are used to select, read, and write to external memory devices.

The external port connects to an 8-bit parallel flash memory and a 16-bit SDRAM memory. See 'External Memory' on page 1-12 for more information about accessing flash and SDRAM memories.

All of the external port signals are available externally via the expansion interface connectors ( J1-3 ). The pinout of the connectors can be found in 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1.

## DAI Interface

The digital application interface (DAI) pins are connected to the signal routing unit (SRU) of the processor. The SRU is a flexible routing system, providing a large system of signal flows within the processor. In general, the SRU can route the DAI pins to different internal peripherals in various combinations.

The DAI pins are connected to the AD1835A audio codec, a 26-pin header, two RCA connectors, audio oscillator output, an external phase lock loop (PLL) circuit, two LEDs, and two push buttons. Figure 2-2 illustrates the EZ-KIT Lite's connections to the DAI interface.

Figure 2-2. DAI Connections Block Diagram

<!-- image -->

To use the DAI for a different purpose, disable any signal driving a DAI pin with a switch (see 'Codec Setup Switch (SW3)' on page 2-11). In addition, SW3 enables flexible routing of the 12.288 MHz audio oscillator's output signal. By default, the signal is used as the master clock ( MCLK ) for the AD1835A codec.

All of the DAI signals are available externally via the expansion interface connectors ( J1-3 ) and 0.1' spaced header ( P4 ). The pinout of the connectors can be found in 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1.

## DPI Interface

The digital peripheral interface (DPI) pins are connected to a second signal routing unit of the processor ( SRU2 ). The SRU2 unit, similar to the SRU , is a flexible routing system, providing a large system of signal flows within the processor. In general, the SRU2 can route the DPI pins to different internal peripherals in various combinations.

The DPI pins are connected to the SPI flash memory, SPI of the AD1835A codec, a UART, a 20-pin header, and five LEDs. Figure 2-3 illustrates the EZ-KIT Lite's connections to the DPI interface.

To use the DPI for a different purpose, disable any signal driving a DPI pin with a switch (see 'UART Enable Switch (SW5)' on page 2-12). Any DPI pin connected to a LED can be used without having to disconnect the pin. You can, however, see the respective LED turn ON and OFF when the signal is used elsewhere on the board.

All of the DPI signals are available externally via the expansion interface connectors ( J1-3 ) and 0.1' spaced header ( P3 ). The pinout of the connectors can be found in 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1.

Figure 2-3. DPI Connections Block Diagram

<!-- image -->

## FLAG Pins

The processor has four general-purpose I/O flag pins. Table 2-1 describes the flag pin connections.

Table 2-1. I/O FLAG Pins

| Processor FLAG Pin | EZ-KIT Lite Function |
| - | - |
| FLAG0 | Push button ( SW2 ) input |
| FLAG1 | Push button ( SW2 ) input |
| FLAG2 | SDRAM chip select |
| FLAG3 | LED8 |

For information on how to disable a push button from driving its associated flag pin, see 'Push Button Enable Switch (SW7)' on page 2-13.

The FLAG signals are available externally via the expansion interface connectors ( J1-3 ). The pinout of these connectors can be found in 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1.

## External PLL

The ADSP-21375 EZ-KIT Lite contains an external phase lock loop to help generate a faster and more stable master input clock, MCLK . The PLL uses DAI pin 3 as an input clock from the ADSP-21375 processor. The new clock generated by PLL connects to the processor via DAI pin 2.

Example programs are included in the EZ-KIT Lite installation directory to demonstrate how to configure and use the board's external PLL.

## Expansion Interface

The expansion interface consists of three 90-pin connectors. Table 2-2 shows the interfaces each connector provides. For the exact pinout of the connectors, refer to 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1. The mechanical dimensions of the connectors can be obtained from Technical Support.

Table 2-2. Expansion Interface Connectors

| Connector | Interfaces |
| - | - |
| J1 | 5V, ADDR23-0 , DATA31-0 |
| J2 | 3.3V, FLAG3-0 , DAIP20-1 , DPI14-1 , SDRAM control signals |
| J3 | 5V, 3.3V, reset, parallel port control signals |

Limits to current and interface speed must be taken into consideration when using the expansion interface. The maximum current limit is dependent on the capabilities of the used regulator. Additional circuitry also can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->



Analog Devices does not support and is not responsible for the effects of additional circuitry.

## JTAG Emulation Port

The JTAG emulation port allows an emulator to access the internal and external memory of the processor through a 6-pin interface. The JTAG emulation port of the processor also connects to the USB debugging interface. When an emulator connects to the board at ZP4 , the USB debugging interface is disabled. This is not a standard connection of the JTAG interface.

For information about the standard connection of the interface, see EE-68 published on the Analog Devices Web site. For more information about the JTAG connector, see 'JTAG Header (ZP4)' on page 2-25. To learn more about SHARC processor emulators, go to http://www.analog.com/processors/tools/sharc .

## Switches

This section describes operation of the on-board switches. The switch locations and default settings are shown in Figure 2-4.

Figure 2-4. Switch Locations and Default Settings

<!-- image -->

## Boot Mode and Clock Ratio Select Switch (SW2)

The SW2 switch sets the boot mode and lock multiplier ratio of the processor. Table 2-3 shows how to set up the boot mode using SW2 positions 1 and 2. By default, the EZ-KIT Lite boots in external port mode from flash memory.

Table 2-3. Boot Mode Configuration

| BOOTCFG0 Pin (Position 1) | BOOTCFG1 Pin (Position 2) | Boot Mode |
| - | - | - |
| ON | ON | SPI slave boot |
| ON | OFF | Parallel flash boot (default) |
| OFF | ON | SPI master boot |
| OFF | OFF | Reserved |

Table 2-4 shows how to set up the clock multiply ratio using SW2 positions 3 and 4. By default, the processor increases the clock multiply ratio by sixteen, setting the core clock to 262.144 MHz.

Table 2-4. Core Clock Rate Configuration

| CLKCFG0 (Position 3) | CLKCFG1 (Position 4) | Core to CLKIN Ratio |
| - | - | - |
| ON | ON | 6:1 |
| ON | OFF | 16:1 (default) |
| OFF | ON | 32:1 |
| OFF | OFF | Reserved |

The core clock frequency can be increased or decreased via software by writing to the PMCTL register. For more information on changing the core clock frequency and other setup information, refer to the ADSP-2137x SHARC Processor Hardware Reference .

## Codec Setup Switch (SW3)

The codec setup switch ( SW3 ) can be used to change the routing of some signals going to the AD1835A codec and set up the communication protocol of the codec.

SW3 positions 1 and 2 determine the clock routing for the audio oscillator to the codec and processor. Figure 2-5 illustrates how the switch positions 1 and 2 connect on the board. In the default position, route the DAI\_P17 pin to DAI\_P6 (in software) to clock the codec.

Figure 2-5. Audio Clock Routing

<!-- image -->

SW3 position 3 determines if the AD1835A device is a master or a slave. If the AD1835A is a master, the device's serial interface generates the frame sync and clock signals necessary to transfer data. When the device is a slave, the processor must generate the frame sync and clock signals. By default, position 3 is ON , and the AD1835A codec generates the control signals.

SW3 position 4 disconnects the AD1835A's ADC\_DATA pin from the DAI interface. This is useful when the DAI is connected to another device.

## Electret Microphone Select Switch (SW4)

To connect an electret microphone to audio input, place all positions of SW4 . The default switch position is all OFF . When SW4 is all ON , a DC offset of 2.5V is added to the signal, and gain of the input amplifiers is changed from 1x to 10x.

## UART Enable Switch (SW5)

The UART enable switch ( SW5 ) disconnects the UART signals from the DPI pins of the processor. When SW5 is OFF , its associated DPI signal (see Table 2-5) can be used on the expansion interface.

Table 2-5. UART Enable Switch (SW5)

| Switch Position | EZ-KIT Lite Signal | Processor Signal |
| - | - | - |
| 1 ( OFF 1 ) | CTS | DPI12 |
| 2 ( ON ) | RX | DPI10 |
| 3 ( OFF ) | RTS | DPI11 |
| 4 ( ON ) | T2IN tied to R2OUT | N/A |

## Loopback Test Switches (SW6 and SW14)

The loopback test switch ( SW6 ) is located at the top left side of the board. The second loopback test switch ( SW14 ) is located at the top right side of the board. These switches are used for testing only; all switch positions should remain OFF .

## Push Button Enable Switch (SW7)

The push button enable switch ( SW7 ) disconnects the push buttons from their respecitve processor pins. This allows the signals to be used elsewhere on the board. Table 2-6 shows switch SW7 connections. By default, all positions of SW7 are ON , and the push buttons function as designed.

Table 2-6. Push Button Enable Switch (SW7)

| Switch Position | Push Button Label | Push Button Reference Designator | Processor Pin |
| - | - | - | - |
| 1 | PB1 | SW8 | FLAG1/IRQ |
| 2 | PB2 | SW11 | FLAG0/IRQ0 |
| 3 | PB3 | SW10 | DAI19 |
| 4 | PB4 | SW9 | DAI20 |

## ELVIS Oscilloscope Configuration Switch (SW1)

The oscilloscope configuration switch ( SW1 ) determines which audio circuit signals connect to channels A and B of the oscilloscope. The switch is used only when the board is connected to the Educational Laboratory Virtual Instrumentation Suite (ELVIS) station; see 'ELVIS Interface' on page 1-13. Each channel must have only one signal selected at a time, as described in Table 2-7.

Table 2-7. Oscilloscope Configuration Switch (SW1)

| Channel | Switch Position | Audio Circuit Signal |
| - | - | - |
| A | 1 ( OFF 1 ) | AMP_LEFT_IN |
| A | 2 ( OFF ) | AMP_RIGHT_IN |
| A | 3 ( OFF ) | LEFT_OUT |
| A | 4 ( OFF ) | RIGHT_OUT |
| B | 5 ( OFF ) | AMP_LEFT_IN |
| B | 6 ( OFF ) | AMP_RIGHT_IN |

Table 2-7. Oscilloscope Configuration Switch (SW1) (Cont'd)

| Channel | Switch Position | Audio Circuit Signal |
| - | - | - |
| B | 7 ( OFF ) | LEFT_OUT |
| B | 8 ( OFF ) | RIGHT_OUT |

## ELVIS Function Generator Configuration Switch (SW13)

The function generator configuration switch ( SW13 ) controls which signals connect to the left and right input signals of the audio interface. The SW13 switch is used only when the board is connected to the ELVIS station; see 'ELVIS Interface' on page 1-13. Each channel must have only one signal selected at a time, as described in Table 2-8.

Table 2-8. ELVIS Function Generator Configuration Switch (SW13)

| Channel | Switch Position | Audio Signal |
| - | - | - |
| AMP_LEFT_IN | 1 ( ON 1 ) | LEFT_IN |
| AMP_RIGHT_IN | 2 ( ON ) | RIGHT_IN |
| AMP_LEFT_IN | 3 ( OFF ) | DAC0 |
| AMP_RIGHT_IN | 4 ( OFF ) | DAC1 |
| AMP_LEFT_IN | 5 ( OFF ) | FUNCT_OUT |
| AMP_RIGHT_IN | 6 ( OFF ) | FUNCT_OUT |

## AD1835A and Flash Disconnect Switch (SW15)

The AD1835A and flash disconnect switch ( SW15 ) disconnects the following signals: DPI4\_SPI\_AD1835\_CS , DAIP8\_ADC\_LRCLK , and DPI5\_SPI\_FLASH\_CS . The switch is used only on the expansion interface. By default, SW15 positions 1-3 are ON and position 4 is OFF .

## LEDs and Push Buttons

This section describes the on-board LEDs and push buttons. The LED and push button locations are shown in Figure 2-6.

Figure 2-6. LED and Push Button Locations

<!-- image -->

## General Purpose LEDs (LED1-8)

There are eight general-purpose LEDs on the board. Five LEDs are connected to the DPI interface, two LEDs are connected to the DAI interface, and one LED is connected to FLAG3 of the processor. 'LEDs and Push Buttons' on page 1-15 summarizes the LED connections. To use a LED connected to the DAI or DPI interface, program its respective register of the processor. For more information on how to program the registers, refer to the ADSP-2137x SHARC Processor Hardware Reference .

## Power LED (LED9)

When LED9 is lit (green), it indicates that power is supplied to the board.

## Reset LED (LED10)

When LED10 is lit (red), a master reset of all the major ICs is active.

## USB Monitor LED (ZLED3)

The USB monitor LED ( ZLED3 ) indicates that USB communication has been initialized successfully, and you can connect to the processor using an EZ-KIT Lite session. Once the USB cable is plugged into the board, it takes approximately 15 seconds for the USB monitor LED to light. If the LED does not light, try cycling power on the board and/or reinstalling the USB driver.

<!-- image -->



When the development software is actively communicating with the EZ-KIT Lite target board, the LED can flicker, indicating communications handshake.

## Push Buttons (SW8-11)

Four push buttons ( SW8-11 ) are provided for general-purpose user input. Two push buttons are connected to the FLAG pins of the processor, while the other two are connected to the DAI of the processor. The push buttons are active high and, when pressed, send a high ( 1 ) to the processor. Refer to 'LEDs and Push Buttons' on page 1-15 for more information. The push button enable switch ( SW7 ) is capable of disconnecting the push buttons from corresponding processor pins. Refer to 'Push Button Enable Switch (SW7)' on page 2-13 for more information.

The push buttons and corresponding processor signals are summarized in Table 2-9.

Table 2-9. Push Button Connections

| Push Button Label | Push Button Reference Designator | Processor Pin |
| - | - | - |
| PB1 | SW8 | FLAG1/IRQ1 |
| PB2 | SW11 | FLAG0/IRQ0 |
| PB3 | SW10 | DAI19 |
| PB4 | SW9 | DAI20 |

## Board Reset Push Button (SW12)

The RESET push button ( SW12 ) resets all of the ICs on the board. The only exception is the USB interface chips. The chips are not reset when the push button is pressed after the USB cable has been plugged in and communication initialized correctly with the PC. After USB communication has been initialized, the only way to reset the USB is by powering down the board.

## Jumpers

This section describes functionality of the configuration jumpers. The jumper locations are shown in Figure 2-7.

Figure 2-7. Jumper Locations

<!-- image -->

## VCO Select Jumper (JP1)

The voltage-controlled oscillator (VCO) select jumper ( JP1 ) configures the frequency selection of the on-board external PLL ( U39 ). When JP1 is installed, the VCO output frequency is multiplied by a factor of 1.0. Conversely, when uninstalled, the VCO output frequency is multiplied by a factor of 0.5 or divided in half. The jumper settings are shown in Table 2-10.

Table 2-10. VCO Select Jumper (JP1)

| JP1 Setting | Mode |
| - | - |
| OFF | VCO output frequency x ½ (default) |
| ON | VCO output frequency x 1.0 |

## ELVIS Select Jumper (JP2)

The ELVIS select jumper ( JP2 ) configures the EZ-KIT Lite's connection to an ELVIS station (see 'ELVIS Interface' on page 1-13). When JP2 is installed, connections to the push buttons and LED are re-directed to the ELVIS station instead of the processor. The jumper settings are shown in Table 2-11.

Table 2-11. ELVIS Select Jumper (JP2)

| JP2 Setting | Mode |
| - | - |
| OFF | Not connected to an ELVIS station (default) |
| ON | Connected to an ELVIS station |

## ELVIS Voltage Selection Jumper (JP3)

The ELVIS voltage selection jumper ( JP3 ) is used to select the power source for the EZ-KIT Lite. In a standard mode of operation, the board receives its power from an external power supply. When JP3 is installed, the board is powered from an ELVIS station, and no external power supply is required. The jumper settings are shown in Table 2-12.

Table 2-12. ELVIS Voltage Selection Jumper (JP3)

| JP3 Setting | Mode |
| - | - |
| OFF | Powered from an external power supply (default) |
| ON | Powered from an ELVIS station |

<!-- image -->



The external power supply must be disconnected from the board when JP3 is installed to avoid potential damage to the EZ-KIT Lite board and ELVIS unit.

## ELVIS Programmable Flag Jumper (JP4)

The ELVIS programmable flag jumper ( JP4 ) connects the ADSP-21375 processor's DAI4 pin to the ELVIS trigger pin. When JP4 is installed, the pin is connected to the ELVIS TRIG1\_2 pin directly. Conversely, when JP4 is uninstalled, the pin is disconnected and can be used for another non-ELVIS operation. The jumper settings are shown in Table 2-13.

Table 2-13. ELVIS Select Jumper (JP4)

| JP4 Setting | Mode |
| - | - |
| OFF | DAI4 disconnected from the ELVIS TRIG pin (default) |
| ON | DAI4 connected to the ELVIS TRIG pin |

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-8.

Figure 2-8. Connector Locations

<!-- image -->

## Expansion Interface Connectors (J1-3)

Three board-to-board connectors ( J1-3 ) provide signals for most peripheral interfaces of the processor. The connectors are located at the bottom of the board. For more information about the expansion interface, see 'Expansion Interface' on page 2-7. For the connector availability and pricing, contact Samtec.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 90-position 0.05' spacing, SMT | SAMTEC | SFC-145-T2-F-D-A |
| Mating Connectors | Mating Connectors | Mating Connectors |
| 90-position 0.05' spacing (through hole) | SAMTEC | TFM-145-x1 series |
| 90-position 0.05' spacing (surface mount) | SAMTEC | TFM-145-x2 series |
| 90-position 0.05' spacing (low cost) | SAMTEC | TFC-145 series |

## Audio In RCA Connector (J10)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Two-channel right angle RCA jack | SWITCHCRAFT | PJRAS1X2S02 |
| Mating Cable | Mating Cable | Mating Cable |
| Two-channel RCA interconnect cable | MONSTER CABLE | BI100-1M |

## Audio Out RCA Connector (J5)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Four-channel right angle RCA jack | SWITCHCRAFT | PJRAS4X2U01 |
| Mating Cable | Mating Cable | Mating Cable |
| Two-channel RCA interconnect cable | MONSTER CABLE | BI100-1M |

## Headphone Out Jack (J9)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 3.5 mm stereo jack | A/D ELECTRONICS | ST-323-5 |

## Power Jack (J4)

The power connector ( J4 ) provides all of the power necessary to operate the EZ-KIT Lite board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2.5 mm power jack | SWITCHCRAFT DIGI-KEY | RAPC712X-ND |
| Mating Power Supply (shipped with EZ-KIT Lite) | Mating Power Supply (shipped with EZ-KIT Lite) | Mating Power Supply (shipped with EZ-KIT Lite) |
| 7V power supply | CUI INC. | DMS070214-P6P-SZ |

The power connector supplies DC power to the EZ-KIT Lite board. The power supply specifications are shown in Table 2-14.

Table 2-14. Power Supply Specifications

| Terminal | Connection |
| - | - |
| Center pin | +7 VDC@2.14A |
| Outer ring | GND |

## S/PDIF Coax Connectors (J7 and J8)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Coaxial | SWITCHCRAFT | PJRAN1X1U01 |
| Mating Cable | Mating Cable | Mating Cable |
| Two-channel RCA intercon- nect cable | MONSTER CABLE | BI100-1M |

## DPI Header (P3)

The DPI connector ( P3 ) provides access to all of the DPI signals in the from of a .1' spacing header. When using the header to access the DPI pins of the processor, ensure that signals, which normally drive the DPI pins, are disabled. For more information, see 'DPI Interface' on page 2-5.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 20-pin IDC header | FCI | 68737-420HLF |

## DAI Header (P4)

The DAI connector ( P4 ) provides access to all of the DAI signals in the from of a .1' spacing header. When using the header to access the DAI pins of the processor, ensure that signals, which normally drive the DAI pins, are disabled. Refer to 'Codec Setup Switch (SW3)' on page 2-11 for more information on how to disable signals already being driven from elsewhere on the EZ-KIT Lite.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 26-pin IDC header | BERG | 4102-T08-13LF |

## JTAG Header (ZP4)

The JTAG header ( ZP4 ) is the connecting point for a JTAG in-circuit emulator pod. When an emulator connects to the JTAG header, the USB debug interface is disabled.

<!-- image -->



Pin 3 is missing to provide keying. Pin 3 in the mating connector should have a plug.

<!-- image -->



When using an emulator with the EZ-KIT Lite board, follow the connection instructions provided with the emulator.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 14-pin IDC header | FCI | 68737-414HLF |

## Connectors

## A ADSP-21375 EZ-KIT LITE BILL OF MATERIALS

The bill of materials corresponds to 'ADSP-21375 EZ-KIT Lite Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 74LVC14A SOIC14 | U40 | TI | 74LVC14AD |
| 2 | 1 | IDT74FCT3244 APY SSOP20 | U37 | IDT | IDT74FCT3244APYG |
| 3 | 1 | 12.288MHZ OSC003 | U1 | DIGI-KEY | SG-8002CA-PCC-ND (12.288M) |
| 4 | 1 | LT1765SOIC8 | VR1 | LINEARTECH | LT1765ES8#PBF |
| 5 | 1 | GTL2002 TSSOP8 | U39 | PHILIPS | GTL2002DP-T |
| 6 | 1 | LTC1877 MSOP8 | VR2 | LINEARTECH | LTC1877EMS8#PBF |
| 7 | 3 | SN74LVC1G08 SOT23-5 | U16-18 | TI | SN74LVC1G08DBVR |
| 8 | 1 | TLC2932 TSSOP14 | U38 | TI | TLC2932IPWG4 |
| 9 | 1 | 16.384MHZ OSC003 | U28 | EPSON | SG-8002CA-MPT |
| 10 | 1 | MT48LC8M16A 2P-6A TSOP54 | U7 | MICRON | MT48LC8M16A2P-6A |
| 11 | 1 | 21375 M25P20 'U29' | U29 | ST MICRO | M25P20-VMN6TP |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 12 | 1 | 21375 AM29LV081B 'U35' | U35 | AMD | AM29LV081-120ED |
| 13 | 1 | FDC658P SOT23-6 | U3 | FAIRCHILD | FDC658P |
| 14 | 1 | ADM708SARZ SOIC8 | U23 | ANALOG DEVICES | ADM708SARZ |
| 15 | 1 | AD8532ARZ SOIC8 | U19 | ANALOG DEVICES | AD8532ARZ |
| 16 | 2 | ADP3336ARMZ MSOP8 | VR3-4 | ANALOG DEVICES | ADP3336ARMZ- REEL |
| 17 | 1 | ADM3202ARNZ SOIC16 | U32 | ANALOG DEVICES | ADM3202ARNZ |
| 18 | 8 | AD8606ARZ SOIC8 | U8-15 | ANALOG DEVICES | AD8606ARZ |
| 19 | 1 | AD1835AASZ MQFP52 | U31 | ANALOG DEVICES | AD1835AASZ |
| 20 | 2 | AD623ARMZ USOIC8 | U5-6 | ANALOG DEVICES | AD623ARMZ |
| 21 | 2 | AD820ARZ SOIC8 | U33-34 | ANALOG DEVICES | AD820ARZ |
| 22 | 1 | ADSP-21375KSZ MQFP208 | U44 | ANALOG DEVICES | ADSP-21375KSZ- ENG |
| 23 | 2 | ADG774ABRQZ QSOP16 | U24-25 | ANALOG DEVICES | ADG774ABRQZ |
| 24 | 1 | ADP1864 SOT23-6 | VR5 | ANALOG DEVICES | ADP1864AUJZ-R7 |
| 25 | 5 | RUBBERFOOT | M1-5 | MOUSER | 517-SJ-5018BK |
| 26 | 1 | PWR 2.5MM_JACK CON005 | J4 | SWITCHCRAFT | RAPC712X |

## ADSP-21375 EZ-KIT Lite Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 27 | 1 | RCA 4X2 CON011 | J5 | SWITCHCRAFT | PJRAS4X2U01X |
| 28 | 5 | MOMENTARY SWT013 | SW8-12 | PANASONIC | EVQ-PAD04M |
| 29 | 3 | .05 45X2 CON019 | J1-3 | SAMTEC | SFC-145-T2-F-D-A |
| 30 | 2 | DIP8SWT016 | SW1,SW14 | C&K | TDA08H0SB1 |
| 31 | 1 | DIP6SWT017 | SW13 | CTS | 218-6LPST |
| 32 | 7 | DIP4SWT018 | SW2-7,SW15 | ITT | TDA04HOSB1 |
| 33 | 1 | DB99PINDB9F | J6 | AMP/TYCO | 5745781-4 |
| 34 | 1 | RCA RCA_1X2 CON031 | J10 | SWITCHCRAFT | PJRAS1X2S02X |
| 35 | 4 | IDC 2X1 IDC2X1 | JP1-4 | FCI | 90726-402HLF |
| 36 | 1 | IDC 7X2 IDC7X2 | ZP4 | FCI | 68737-414HLF |
| 37 | 1 | IDC 10X2 IDC10X2 | P3 | FCI | 68737-420HLF |
| 38 | 1 | 2.5A RESETABLE FUS001 | F1 | RAYCHEM | SMD250F-2 |
| 39 | 1 | IDC 2X2 IDC2X2 | P11 | FCI | 68737-404HLF |
| 40 | 1 | 3.5MM STEREO_JACK CON001 | J9 | A/D ELEC- TRONICS | ST-323-5 |
| 41 | 1 | IDC 13x2 IDC13x2 | P4 | BERG | 54102-T08-13LF |
| 42 | 8 | YELLOW LED001 | LED1-8 | PANASONIC | LN1461C |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 43 | 10 | 0.22UF 25V 10% 0805 | C77,C91-92, C118-119, C152-154, C185-186 | AVX | 08053C224FAT |
| 44 | 2 | 0.1UF 50V 10% 0805 | C172,C216 | AVX | 08055C104KAT |
| 45 | 1 | 220PF 50V 10% 1206 | C224 | AVX | 12061A221JAT2A |
| 46 | 4 | 600 100MHZ 200MA 0603 | FER2-5 | DIGI-KEY | 490-1014-2-ND |
| 47 | 2 | 2A S2A DO-214AA | D3-4 | MICROCOMM | S2A-TP |
| 48 | 1 | 4A SSB43L DO-214AA | D5 | VISHAY | SSB43L |
| 49 | 4 | 1UF 16V 10% 0805 | C204,C207-209 | PANASONIC | ECJ2FB1E105K |
| 50 | 1 | 249.0K 1/10W 1% 0805 | R189 | VISHAY | CRCW0805249KFKEA |
| 51 | 1 | 124.0K 1/10W 1% 0805 | R188 | VISHAY | CRCW0805- 124KFKEA |
| 52 | 2 | 10UF 25V +80-20% 1210 | C215,C221 | PANASONIC | ECJ4YF1E106Z |
| 53 | 2 | 68UF 25V 20% CAP003 | CT1-2 | PANASONIC | EEE-FC1E680P |
| 54 | 1 | 2A SL22 DO-214AA | D1 | DIGI-KEY | SL22-E3/1GI-ND |
| 55 | 1 | 10UH 20% IND001 | L1 | TDK | 445-2014-1-ND |
| 56 | 2 | 0 1/10W 5% 0805 | R195-196 | VISHAY | CRCW08050000Z0EA |
| 57 | 1 | 190 100MHZ 5A FER002 | FER7 | MURATA | DLW5BSN191SQ2 |

## ADSP-21375 EZ-KIT Lite Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 58 | 21 | 10UF 6.3V 10% 0805 | C23-24,C57-58, C84-85,C111-114, C144-147,C151, C162-163,C176, C205-206,C223 | AVX | 080560106KAT2A |
| 59 | 3 | 6.04K 1/10W 1% 0805 | R28-30 | DIGI-KEY | 311-6.04KCRCT-ND |
| 60 | 6 | 0.1UF 10V 10% 0402 | C75-76,C168-171 | AVX | 0402ZD104KAT2A |
| 61 | 93 | 0.01UF 16V 10% 0402 | C1,C4,C6-22, C25-56,C59-65, C68-74,C78-83, C86-87,C90,C93, C100,C173-175, C177-178, C183-184,C188, C190-196, C201-202 | AVX | 0402YC103KAT2A |
| 62 | 25 | 10K 1/16W 5% 0402 | R5,R9-10,R19-26, R32-34,R132, R152-156, R161-162, R173-175 | VISHAY | CRCW040210K0FKED |
| 63 | 2 | 4.7K 1/16W 5% 0402 | R1,R180 | VISHAY | CRCW04024K70JNED |
| 64 | 13 | 0 1/16W 5% 0402 | R2-4,R7-8, R11-15,R107, R121,R138 | PANASONIC | ERJ-2GE0R00X |
| 65 | 2 | 22 1/16W 5% 0402 | R124,R133 | PANASONIC | ERJ-2GEJ220X |
| 66 | 2 | 33 1/16W 5% 0402 | R6,R27 | VISHAY | CRCW040233R0JNEA |
| 67 | 1 | 1.5UH 20% IND003 | L2 | COIL CRAFT | DO1608C-152MLC |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 68 | 1 | 100MA CMDSH-3 SOD-323 | D2 | CENTRALSEMI | CMDSH-3-E3 |
| 69 | 1 | 47UF 16V 10% D | CT4 | DIGI-KEY | 478-1788-2-ND |
| 70 | 1 | 0.18UF 25V 10% 0805 | C218 | AVX | 08053C184KAT2A |
| 71 | 1 | 100UF 10V 10% C | CT3 | KOA | TMC1ACTTE107K |
| 72 | 2 | 1000PF 50V 5% 0402 | C213-214 | AVX | 04025C102JAT2A |
| 73 | 2 | 64.9K 1/10W 1% 0805 | R190,R194 | VISHAY | CRCW080564K9FKEA |
| 74 | 2 | 210.0K 1/4W 1% 0805 | R191,R193 | VISHAY | CRCW0805210KFKEA |
| 75 | 2 | 0.1UF 16V 10% 0603 | C187,C189 | AVX | 0603YC104KAT2A |
| 76 | 1 | 1UF 16V 10% 0603 | C179 | PANASONIC | ECJ-1VB1C105K |
| 77 | 2 | 4.7UF 25V 20% 0805 | C217,C220 | AVX | 0805ZD475KAT2A |
| 78 | 1 | 68PF 50V 5% 0603 | C2 | AVX | 06035A680JAT2A |
| 79 | 8 | 330PF 50V 5% 0603 | C95,C101,C107, C116,C123,C129, C134,C142 | AVX | 06035A331JAT2A |
| 80 | 1 | 470PF 50V 5% 0603 | C5 | AVX | 06033A471JAT2A |
| 81 | 11 | 330 1/10W 5% 0603 | R139,R163-164, R168-172, R176-178 | VISHAY | CRCW0603330RJNEA |

## ADSP-21375 EZ-KIT Lite Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 82 | 8 | 0 1/10W 5% 0603 | R18,R31,R126, R184-187,R192 | PHYCOMP | 232270296001L |
| 83 | 4 | 10 1/10W 5% 0603 | R157-160 | VISHAY | CRCW060310R0JNEA |
| 84 | 3 | 10.0K 1/16W 1% 0603 | R125,R142,R148 | DALE | CRCW060310K0FKEA |
| 85 | 1 | 75.0K 1/16W 1% 0603 | R131 | VISHAY | CRCW060375K0FKEA |
| 86 | 1 | 200.0K 1/16W 1% 0603 | R134 | VISHAY | CRCW0603200KFKEA |
| 87 | 1 | 25.5K 1/16W 1% 0603 | R150 | DIGI-KEY | 311-25.5KHRTR-ND |
| 88 | 4 | 237.0 1/10W 1% 0603 | R108-109, R122-123 | DIGI-KEY | 311-237HRTR-ND |
| 89 | 2 | 750.0K 1/10W 1% 0603 | R110,R116 | DIGI-KEY | 311-750KHRTR-ND |
| 90 | 11 | 11.0K 1/10W 1% 0603 | R39-40,R50,R58, R73,R81,R86,R97, R102,R115,R144 | DIGI-KEY | 311-11.0KHRTR-ND |
| 91 | 20 | 5.49K 1/10W 1% 0603 | R37,R41-42,R48, R51,R56,R59,R67, R72,R75,R80, R83-84,R87,R96, R99,R103-104, R113-114 | DIGI-KEY | 311-5.49KHRTR-ND |
| 92 | 9 | 3.32K 1/10W 1% 0603 | R36,R43,R49,R57, R74,R82,R85,R94, R130 | DIGI-KEY | 311-3.32KHRTR-ND |
| 93 | 8 | 1.65K 1/10W 1% 0603 | R44,R52,R60,R64, R71,R79,R88,R95 | DIGI-KEY | 311-1.65KHRTR-ND |
| 94 | 10 | 49.9K 1/10W 1% 0603 | R46,R55,R63,R66, R68,R76,R91-92, R119-120 | DIGI-KEY | 311-49.9KHRTR-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 95 | 8 | 604.0 1/10W 1% 0603 | R45,R54,R62,R65, R69,R77,R90,R93 | DIGI-KEY | 311-604HRTR-ND |
| 96 | 2 | 90.9K 1/10W 1% 0603 | R146,R151 | DIGI-KEY | 311-90.9KHRTR-ND |
| 97 | 2 | 0.1 1/10W 1% 0603 | R143,R149 | PANASONIC | ERJ-3RSFR10V |
| 98 | 3 | 10.0K 1/10W 1% 0603 | R145,R147,R182 | DIGI-KEY | 311-10.0KHRTR-ND |
| 99 | 4 | 5.76K 1/10W 1% 0603 | R111-112, R117-118 | DIGI-KEY | 311-5.76KHRTR-ND |
| 100 | 12 | 100PF 50V 5% 0603 | C94,C99,C105, C117,C125, C131-132,C140, C155,C161, C166-167 | AVX | 06035A101JAT2A |
| 101 | 4 | 1000PF 50V 5% 0603 | C156-157, C164-165 | PANASONIC | ECJ-1VC1H102J |
| 102 | 1 | 33PF 50V 5% 0603 | C225 | AVX | 06035A330JAT2A |
| 103 | 1 | 47.5K 1/10W 1% 0603 | R183 | DIGI-KEY | 311-47.5KHRTR-ND |
| 104 | 8 | 220PF 50V 5% 0603 | C89,C97,C103, C109,C121,C127, C136,C139 | PANASONIC | ECJ-1VC1H221J |
| 105 | 12 | 680PF 50V 5% 0603 | C96,C102,C108, C115,C122,C128, C135,C141,C148- 149,C158,C160 | PANASONIC | ECJ-1VC1H681J |
| 106 | 9 | 2200PF 50V 5% 0603 | C88,C98,C104, C110,C120,C126, C137-138,C219 | PANASONIC | ECJ-1VB1H222K |
| 107 | 8 | 2.74K 1/10W 1% 0603 | R38,R47,R53,R61, R70,R78,R89,R98 | DIGI-KEY | 311-2.74KHRTR-ND |

## ADSP-21375 EZ-KIT Lite Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 108 | 4 | 1UF 6.3V 20% 0402 | C197-200 | PANASONIC | ECJ-0EB0J105M |
| 109 | 6 | 100 1/16W 5% 0402 | R136-137, R165-167,R179 | DIGI-KEY | 311-100JRTR-ND |
| 110 | 1 | 0.027UF 25V 5% 0603 | C181 | AVX | 06033C273JAT2A |
| 111 | 2 | 0.27UF 16V 20% 0603 | C180,C182 | AVX | 0603YG274ZAT2A |
| 112 | 2 | 2.05K 1/16W 1% 0402 | R100-101 | VISHAY | CRCW04022K05FKED |
| 113 | 1 | 232.0 1/16W 1% 0603 | R129 | DIGI-KEY | 311-232HRTR-ND |
| 114 | 2 | 301.0 1/16W 1% 0603 | R105-106 | DIGI-KEY | 311-301HRTR-ND |
| 115 | 1 | 24.9K 1/10W 1% 0603 | R17 | DIGI-KEY | 311-24.9KHTR-ND |
| 116 | 1 | 47UF 6.3V 10% B | CT5 | PANASONIC | EEE0JA470WR |
| 117 | 1 | 511.0 1/16W 1% 0402 | R135 | DIGI-KEY | 311-511LCT-ND |
| 118 | 1 | 0.05 1/2W 1% 1206 | R16 | SUSUMA | RL16326-R050-F-N |
| 119 | 1 | 10UF 16V 10% 1210 | C3 | AVX | 1210YD106KAT2A |
| 120 | 1 | GREENLED001 | LED9 | PANASONIC | LN1361CTR |
| 121 | 1 | REDLED001 | LED10 | PANASONIC | LN1261CTR |
| 122 | 1 | 255.0K 1/10W 1% 0603 | R35 | VISHAY | CRCW06032553FK |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 123 | 1 | 80.6K 1/10W 1% 0603 | R181 | DIGI-KEY | 311-80.6KHRCT-ND |
| 124 | 1 | 6.8UH 25% IND009 | L3 | DIGI-KEY | 308-1328-1-ND |

1

2

3

4

A

A

B

D

C

## Schematic ADSP-21375 EZ-KIT Lite

<!-- image -->

Title

Size

C

Date ADSP-21375 EZ-KIT Lite TITLE

Board No.

6-15-2007\_13:43

A0202-2006

D

B

C

Sheet

1

of Rev

1.0A

13

1

2

3

4

1

2

3

4

SDCLK0

ADDR[0:23]

SDCKE

SDCAS

SDRAS

SDWE

SDA10

MS0

MS1

MS2\_FLAG2\_IRQ2

MS3\_FLAG3\_IRQ3\_LED8

FLAG1\_~IRQ1\_SW1

FLAG0\_~IRQ0\_SW2

RESET

RD

WE

ACK

DSP\_CLKIN

CLKOUT

XTAL PIN TEST POINT

DO NOT POPULATE C1

56

58

57

60

59

61

66

67

68

69

70

75

76

77

88

91

92

93

94

97

98

99

101

100

116

110

108

109

111

113

103

102

122

121

123

124

202

119

112

120

84

83

201

C1

0.01UF

0402

DNP

<!-- image -->

A

R2

0

0402

A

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

U44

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

SDCLK0

SDCKE

SDCAS

SDRAS

SDWE

SDA10

MS0

MS1

MS2\_FLAG2\_IRQ2

MS3\_FLAG3\_TIMEXP

FLAG1\_~IRQ1

FLAG0\_~IRQ0

RESET

RD

WR

ACK

XTAL

CLKIN

CLKOUT

ADSP-21375KSZ

MQFP208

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

TCK

TDI

TDO

TMS

TRST

EMU

BOOT\_CFG0

BOOT\_CFG1

CLK\_CFG0

CLK\_CFG1

48

49

46

47

44

45

40

39

38

37

36

35

30

29

28

27

26

21

18

17

14

13

12

9

8

7

6

3

2

207

205

206

165

163

174

168

164

172

170

173

169

171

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

DATA[0:31]

BOOT\_CFG0

BOOT\_CFG1

CLK\_CFG0

CLK\_CFG1

R1

4.7K

0402

B

DPI1\_MOSI

DPI3\_SPICLK

DATA[16:31] only used for 21371 not 21375

TCK

TDI

TDO

TMS

TRST

EMU

B

R11

0

0402

DPI2\_MISO

DPI4\_SPI\_AD1835\_CS

DPI5\_SPI\_FLASH\_CS

DPI6\_LED1

DPI7\_LED2

DPI8\_LED3

DPI9\_UART0\_TX

DPI10\_UART0\_RX

DPI11\_UART0\_RTS

DPI12\_UART0\_CTS

DPI13\_LED4

DPI14\_LED5

When designing your JTAG interface

please refer to the Engineer to Engineer

Note EE-68 which can be found at

http://www.analog.com

R12

0

0402

U44

199

DPI1

200

DPI2

198

DPI3

197

DPI4

196

DPI5

195

DPI6

190

DPI7

189

DPI8

188

DPI9

187

DPI10

186

DPI11

185

DPI12

184

DPI13

183

DPI14

80

NC0

81

NC1

ADSP-21375KSZ

MQFP208

C

<!-- image -->

Title

Size

C

Date

C

DAI1

DAI2

DAI3

DAI4

DAI5

DAI6

DAI7

DAI8

DAI9

DAI10

DAI11

DAI12

DAI13

DAI14

DAI15

DAI16

DAI17

DAI18

DAI19

DAI20

178

176

177

175

149

147

148

145

146

144

143

137

136

135

134

133

132

131

130

125

DAIP1\_SPDIF\_OUT

DAIP2\_PLLMCLK\_OUT

DAIP3\_PLLMCLK\_IN

DAIP4\_ELVIS\_TRIG

DAIP5\_ADC\_DATA

DAIP6\_AD1835\_MCLK

DAIP7\_ADC\_BCLK

DAIP8\_ADC\_LRCLK

DAIP9\_DAC\_D4

DAIP10\_DAC\_D3

DAIP11\_DAC\_D2

DAIP12\_DAC\_D1

DAIP13\_DAC\_BCLK

DAIP14\_DAC\_LRCLK

DAIP15\_LED6

DAIP16\_LED7

DAIP17\_AUDIO\_OSC

DAIP18\_SPDIF\_IN

DAIP19\_SW3

DAIP20\_SW4

SW2: BOOT/CLOCK RATIO SELECT

(Default: 1=ON, 2=OFF, 3=ON, 4=OFF)

1

2

BOOTCFG0 BOOTCFG1

ON

ON

ON

OFF

OFF

3

CLKCFG0

ON

ON

OFF

OFF

OFF

ON

OFF

4

CLKCFG1

ON

OFF

ON

BOOTMODE

SPI SLAVE BOOT

EPROM/FLASH BOOT

SPI MASTER BOOT

RESERVED

CLOCK RATIO

CORE:CLKIN

6:1

16:1

32:1

OFF

RESERVED

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

DSP

Board No.

6-15-2007\_13:43

A0202-2006

D

D

DEFAULT

DEFAULT

Sheet

2

of Rev

1.0A

13

1

2

3

4

1

2

3

4

VDDINT

C38

0.01UF

0402

DNP

VDDEXT

C21

0.01UF

0402

DNP

VDDEXT

R8

0

0402

DNP

A

VDDEXT

VDDINT

R7

0

0402

DNP

VDDINT

1

11

22

24

33

43

53

63

72

79

87

105

118

127

138

141

157

158

160

161

162

167

181

193

52

104

152

154

156

208

19

5

31

41

55

65

74

85

90

96

107

115

129

139

179

191

50

150

203

15

U44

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

VDDINT15

VDDINT16

VDDINT17

VDDINT18

VDDINT19

VDDINT20

VDDINT21

VDDINT22

VDDINT23

VDDINT24

VDDINT25

VDDINT26

VDDINT27

VDDINT28

VDDINT29

VDDINT30

VDDINT31

VDDIO1

VDDIO2

VDDIO3

VDDIO4

VDDIO5

VDDIO6

VDDIO7

VDDIO8

VDDIO9

VDDIO10

VDDIO11

VDDIO12

VDDIO13

VDDIO14

VDDIO15

VDDIO16

VDDIO17

VDDIO18

VDDIO19

ADSP-21375KSZ

MQFP208

R3,R4,R7,R8,C21,C38 ONLY NEEDED FOR 21371

Pins are Not Connected on 21375

A

4

GND1

10

GND2

23

GND3

25

GND4

32

GND5

34

GND6

42

GND7

54

GND8

62

GND9

64

GND10

71

GND11

73

GND12

78

GND13

82

GND14

86

GND15

89

GND16

95

GND17

106

GND18

114

GND19

117

GND20

126

GND21

128

GND22

140

GND23

142

GND24

159

GND25

166

GND26

180

GND27

182

GND28

192

GND29

194

GND30

51

GND31

151

GND32

153

GND33

155

GND34

204

GND35

16

GND36

20

GND37

R3

0

0402

DNP

R4

0

0402

DNP

DA\_EMULATOR\_SELECT

3.3V

R180

4.7K

0402

B

B

IDC7X2

C63

0.01UF

0402

C47

0.01UF

0402

C61

0.01UF

0402

JTAG

HEADER

ZP4

1

3

5

7

9

11

13

2

4

6

8

10

12

14

C56

0.01UF

0402

C46

0.01UF

0402

C37

0.01UF

0402

C55

0.01UF

0402

C45

0.01UF

0402

VDDINT

C54

C53

0.01UF

0402

0.01UF

0402

VDDINT

C44

C43

0.01UF

0402

VDDINT

C36

C35

0.01UF

0402

VDDINT

C58

10UF

0.01UF

0402

C57

10UF

0805

0805

DA\_EMULATOR\_SELECT

RESET

DA\_SOFT\_RESET

0.01UF

0402

C34

0.01UF

0402

C52

0.01UF

0402

C42

0.01UF

0402

C33

0.01UF

0402

C51

0.01UF

0402

C41

0.01UF

0402

C32

0.01UF

0402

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

GND

C50

0.01UF

0402

C40

0.01UF

0402

C48

0.01UF

0402

SHGND

SHGND

C

C49

0.01UF

0402

C39

0.01UF

0402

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

C

C59

0.01UF

0402

C60

0.01UF

0402

TMS

TCK

TRST

TDI

TDO

EMU

Title

Size

C

Date C11

0.01UF

0402

C17

0.01UF

0402

C10

0.01UF

0402

C16

0.01UF

0402

VDDEXT

C24

10UF

VDDEXT

C9

C8

0.01UF

0402

VDDEXT

C15

C14

0.01UF

0402

C23

10UF

0805

0805

All USB interface circuitry is considered proprietary and has

been omitted from this schematic.

When designing your JTAG interface please refer to the

Engineer to Engineer Note EE-68 which can be found at

http://www.analog.com

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

DSP 2

Board No.

6-15-2007\_13:43

A0202-2006

D

0.01UF

0402

0.01UF

0402

D

C7

0.01UF

0402

C13

0.01UF

0402

C28

0.01UF

0402

C27

0.01UF

0402

Sheet C6

0.01UF

0402

C12

0.01UF

0402

C22

0.01UF

0402

C25

0.01UF

0402

3

of Rev

1.0A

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

R9

10K

0402

DNP

R10

10K

0402

DQM signals are either tied to GND or

driven by processor's FLAG pin. This

is SDRAM device specific and the

requirement is specified in SDRAM

datasheets C31

0.01UF

0402

C73

0.01UF

0402

A

ADDR[0:18]

SDA10

MS0

SDCKE

SDCLK0

SDWE

SDCAS

SDRAS

DQM\_21375

A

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

ADDR11

ADDR17

ADDR18

3.3V

3.3V

C74

0.01UF

0402

21375 EZ-Kit SDRAM

128Mb (2M x 16-bit x 4 Banks)

U7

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

20

BA0

21

BA1

19

CS

37

CKE

38

CLK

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

36

NC1

40

NC2

1

VDD1

14

VDD2

27

VDD3

3

VDDQ1

9

VDDQ2

43

VDDQ3

49

VDDQ5

MT48LC8M16A2P-6A

TSOP54

C65

0.01UF

0402

21375 SDRAM

C64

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

VSS1

VSS2

VSS3

VSSQ1

VSSQ2

VSSQ5

VSSQ6

2

4

5

7

8

10

11

13

42

44

45

47

48

50

51

53

28

41

54

6

12

46

52

C71

0.01UF

0402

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

C72

0.01UF

0402

DATA[0:31]

B

3.3V

R24

10K

0402

DNP

R25

10K

0402

DNP

DQM signals are either tied to GND or

driven by processor's FLAG pin. This

is SDRAM device specific and the

requirement is specified in SDRAM

datasheets

C18

C19

0.01UF

0402

DNP

0.01UF

0402

DNP

C20

0.01UF

0402

DNP

C26

0.01UF

0402

DNP

B

ADDR[1:18]

SDA10

MS0

SDCKE

SDCLK0

SDWE

SDCAS

SDRAS

DQM\_21371

C29

0.01UF

0402

DNP

21371 EZ-Kit SDRAM

128Mb (1M x 32-bit x 4 Banks)

U36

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

ADDR12

ADDR17

ADDR18

3.3V

3.3V

C30

0.01UF

0402

DNP

21371 SDRAM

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

DNP

C62

0.01UF

0402

DNP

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

VSSQ8

C87

0.01UF

0402

DNP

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

84

C86

0.01UF

0402

DNP

C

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

C90

0.01UF

0402

DNP

C93

0.01UF

0402

DNP

C

DATA[0:31]

ADDR[0:20]

DPI3\_SPICLK

DPI1\_MOSI

FLASH\_CS

RESET

C100

0.01UF

0402

DNP

MS1

RD

WE

3.3V

3.3V

C68

0.01UF

0402

AM29LV081

Title

Size

C

Date R26

10K

0402

C69

0.01UF

0402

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

3.3V

R23

10K

0402

3.3V

21

20

19

18

17

16

15

14

8

7

36

6

5

4

3

2

1

40

13

37

38

22

24

9

7

6

5

1

3

U35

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

NC/A20

CE

OE

WE

AM29LV081B

TSOP40

SPI Flash

2Mb

U29

HOLD

SCK

SI

CS

WP

M25P20

SOIC8

C70

0.01UF

0402

AT25F512N

ANALOG

D

25

D0

26

D1

27

D2

28

D3

32

D4

33

D5

34

D6

35

D7

11

NC1

29

NC2

12

RY/BY

10

RESET

31

VCC1

30

VCC2

39

VSS1

23

VSS2

8

VCC

2

SO

4

GND

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

MEMORY

Board No.

9-7-2007\_14:44

A0202-2006

D

Flash

8Mb (1M x 8-bit)

3.3V

DATA0

DATA1

DATA2

DATA3

DATA4

DATA5

DATA6

DATA7

R13

0

0402

RESET

Sheet

4

DATA[0:7]

3.3V

DPI2\_MISO

Rev

1.0A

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

3.3V

OSC

AD1835\_CS

5V

C78

0.01UF

0402

3.3V

3.3V

A

DAIP7\_ADC\_BCLK

R32

10K

0402

3.3V

C79

0.01UF

0402

AD1835

A

LEFT (WHITE)

RIGHT (RED)

R14

0

0402

R15

0

0402

ADC\_LRCLK

ADC\_DATA

DAIP13\_DAC\_BCLK

DAIP14\_DAC\_LRCLK

DAIP12\_DAC\_D1

DAIP11\_DAC\_D2

DAIP10\_DAC\_D3

DAIP9\_DAC\_D4

DAIP6\_AD1835\_MCLK

DPI1\_MOSI

DPI2\_MISO

DPI3\_SPICLK

MASTER\_SLAVE

RESET

5V

C80

0.01UF

0402

AD1835

5V\_B

C81

0.01UF

0402

45

46

49

38

37

41

42

43

44

47

3

50

51

2

36

4

48

1

39

40

52

FER2

600

0603

R31

0

0603

ADC

DAC1

DAC2

DAC3

DAC4

IN (J10)

OUT (J5)

AD1835 AUDIO

CODEC

U31

ABCLK

ALRCLK

ASDATA

DBCLK

DLRCLK

DSDATA1

DSDATA2

DSDATA3

DSDATA4

MCLK

CIN

COUT

CCLK

CLATCH

~M/S

PD/RST

ODVDD

DVDD1

DVDD2

DGND1

DGND2

AD1835AASZ

MQFP52

A5V

AGND

20

ADCLN

21

ADCLP

ADCRN

22

ADCRP

23

9

OUTRP1

8

OUTRN1

7

OUTLP1

6

OUTLN1

15

OUTRP2

14

OUTRN2

13

OUTLP2

12

OUTLN2

28

OUTRP3

27

OUTRN3

26

OUTLP3

25

OUTLN3

34

OUTRP4

33

OUTRN4

32

OUTLP4

31

OUTLN4

17

FILTD

18

FILTR

11

AVDD1

19

AVDD2

29

AVDD3

5

AGND1

10

AGND2

16

AGND3

24

AGND4

30

AGND5

35

AGND6

A5V

C82

0.01UF

0402

AGND

AD1835

A5V

AGND

A5V

C83

0.01UF

0402

DAC4

OUT (J9)

ADCLN

ADCLP

ADCRN

ADCRP

OUTRP1

OUTRN1

OUTLP1

OUTLN1

OUTRP2

OUTRN2

OUTLP2

OUTLN2

OUTRP3

OUTRN3

OUTLP3

OUTLN3

OUTRP4

OUTRN4

OUTLP4

OUTLN4

C84

10UF

0805

B

AGND

C77

0.22UF

0805

AGND

AD8606

B

ADC

DAC1

DAC2

DAC3

DAC4

C75

0.1UF

0402

C85

10UF

0805

C76

0.1UF

0402

R28

6.04K

0805

AIN\_AMP\_LEFT

AIN\_AMP\_RIGHT

6

5

2

3

R29

6.04K

0805

U8

7

AD8606ARZ

SOIC8

R30

6.04K

0805

U8

1

AD8606ARZ

SOIC8

Loopback Test Switch

(Default= All OFF)

For Test Purposes Only

SW14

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

7

7

8

8

DIP8

SWT016

ON

16

15

14

13

12

11

10

9

C

C

3.3V

R33

10K

0402

AUDIO OSC

U1

R27

33

0402

1

OUT

OE

3

12.288MHZ

OSC003

AUDIO\_VREF\_ADC

AUDIO\_VREF\_DAC

AOUT3\_LEFT

AOUT3\_RIGHT

AOUT4\_LEFT

AOUT4\_RIGHT

AOUT1\_LEFT

AOUT1\_RIGHT

AOUT2\_LEFT

AOUT2\_RIGHT

DAIP5\_ADC\_DATA

SW3: CODEC SETUP SWITCH

(Default: 1=OFF, 2=ON, 3=ON, 4=ON)

Connects or disconnects the audio oscillator

1-2

3

4

depending on how the system is setup.

See users manual for more information.

OFF = AD1835 is SLAVE

ON = AD1835 is MASTER

Disconnects ADC\_DATA signal from

driving the corresponding DAI signal.

Useful if using this DAI pin for another purpose.

DISCONNECTS SPI FROM FLASH AND AD1835

SW15

DPI4\_SPI\_AD1835\_CS

DAIP8\_ADC\_LRCLK

DPI5\_SPI\_FLASH\_CS

ANALOG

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

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

ANALOG AUDIO

Board No.

6-15-2007\_13:43

A0202-2006

D

ON

8

7

6

5

AD1835\_CS

ADC\_LRCLK

FLASH\_CS

Title

Size

C

Date SW3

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

D

3.3V

R34

10K

0402

DAIP6\_AD1835\_MCLK

DAIP17\_AUDIO\_OSC

MASTER\_SLAVE

ADC\_DATA

Sheet

5

of Rev

1.0A

13

1

2

3

4

1

2

3

4

A5V

C91

0.22UF

0805

AGND

AD8606

OUTRN1

DAC1 RIGHT

OUTRP1

AUDIO\_VREF\_DAC

A5V

C92

0.22UF

0805

AGND

AD8606

A

B

<!-- image -->

R42

5.49K

0603

A

R40

11.0K

0603

R41

5.49K

0603

R47

2.74K

0603

R43

3.32K

0603

C95

330PF

0603

C96

680PF

0603

R44

1.65K

0603

C94

100PF

0603

6

5

C97

220PF

0603

U9

7

AD8606ARZ

SOIC8

AGND

R45

604.0

0603

C112

10UF

0805

B

C98

2200PF

0603

AOUT1\_RIGHT

R46

49.9K

0603

1

J5

CON011

3

OUTLN2

DAC2 LEFT

OUTLP2

AUDIO\_VREF\_DAC

C

R50

11.0K

0603

R51

5.49K

0603

R53

2.74K

0603

C

R48

5.49K

0603

R49

3.32K

0603

C101

330PF

0603

C102

680PF

0603

R52

1.65K

0603

C99

100PF

0603

2

3

C103

220PF

0603

Title

Size

C

Date U10

1

AD8606ARZ

SOIC8

AGND

<!-- image -->

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

AUDIO OUT 1

Board No.

6-15-2007\_13:43

A0202-2006

D

R54

604.0

0603

C113

10UF

0805

C104

2200PF

0603

D

AOUT2\_LEFT

R55

49.9K

0603

Sheet

5

J5

CON011

6

6

of Rev

1.0A

13

1

2

3

4

1

2

3

4

A5V

C118

0.22UF

0805

AGND

AD8606

OUTLN3

DAC3 LEFT

OUTLP3

AUDIO\_VREF\_DAC

OUTRN3

DAC3 RIGHT

OUTRP3

AUDIO\_VREF\_DAC

A5V

C119

0.22UF

0805

AGND

AD8606

A

A

R73

11.0K

0603

R72

5.49K

0603

R70

2.74K

0603

R81

11.0K

0603

R80

5.49K

0603

R78

2.74K

0603

R75

5.49K

0603

R82

3.32K

0603

C129

330PF

0603

C128

680PF

0603

R74

3.32K

0603

C123

330PF

0603

C122

680PF

0603

R83

5.49K

0603

R79

1.65K

0603

R71

1.65K

0603

C125

100PF

0603

2

3

C121

220PF

0603

C131

100PF

0603

6

5

C127

220PF

0603

U11

7

AD8606ARZ

SOIC8

AGND

U11

1

AD8606ARZ

SOIC8

AGND

R69

604.0

0603

R77

604.0

0603

B

C144

10UF

0805

C145

10UF

0805

B

C120

2200PF

0603

C126

2200PF

0603

AOUT3\_LEFT

R68

49.9K

0603

AOUT3\_RIGHT

R76

49.9K

0603

7

8

J5

CON011

9

J5

CON011

9

OUTLN4

DAC4 LEFT

OUTLP4

AUDIO\_VREF\_DAC

OUTRN4

DAC4 RIGHT

OUTRP4

AUDIO\_VREF\_DAC

C

R86

11.0K

0603

R87

5.49K

0603

R89

2.74K

0603

R97

11.0K

0603

R99

5.49K

0603

R98

2.74K

0603

C

R84

5.49K

0603

R94

3.32K

0603

C142

330PF

0603

C141

680PF

0603

R85

3.32K

0603

C134

330PF

0603

C135

680PF

0603

R96

5.49K

0603

R95

1.65K

0603

R88

1.65K

0603

C132

100PF

0603

2

3

C136

220PF

0603

C140

100PF

0603

6

5

C139

220PF

0603

Title

Size

C

Date U12

7

AD8606ARZ

SOIC8

U12

1

AD8606ARZ

SOIC8

AGND

R90

604.0

0603

AOUT4\_LEFT\_HP

R93

604.0

0603

AOUT4\_RIGHT\_HP

AGND

ANALOG

C137

2200PF

0603

C138

2200PF

AOUT4\_LEFT

R91

49.9K

0603

AOUT4\_RIGHT

R92

49.9K

0603

0603

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

AUDIO OUT 2

Board No.

6-15-2007\_13:43

A0202-2006

D

C146

10UF

0805

C147

10UF

0805

D

10

Sheet

11

J5

CON011

12

J5

CON011

12

7

of Rev

1.0A

13

1

2

3

4

1

2

3

4

J10

CON031

3

AGND

J10

CON031

3

AGND

2

1

C154

0.22UF

0805

AGND

AD8532

A

AIN\_AMP\_LEFT

AIN\_LEFT

AIN\_AMP\_RIGHT

AIN\_RIGHT

A5V

A5V

C153

0.22UF

0805

AGND

AD8606

A

FER4

600

0603

FER3

600

0603

A5V

C152

0.22UF

0805

AGND

AD8606

AGND

AGND

C162

10UF

0805

C166

100PF

0603

AUDIO\_VREF\_ADC

R117

5.76K

0603

R116

750.0K

0603

AUDIO\_VREF\_ADC

AGND

VREF\_MIC\_R

C163

10UF

0805

C161

100PF

0603

VREF\_MIC\_L

R102

11.0K

0603

R115

11.0K

0603

AUDIO\_VREF\_ADC

R112

5.76K

0603

R110

750.0K

0603

AUDIO\_VREF\_ADC

AGND

2

3

6

5

2

3

6

5

R105

301.0

0603

R103

5.49K

0603

C148

680PF

0603

U13

1

AD8606ARZ

SOIC8

R118

5.76K

0603

DNP

C150

120PF

0603

U13

7

AD8606ARZ

SOIC8

R106

301.0

0603

R114

5.49K

0603

C160

680PF

0603

U15

1

AD8606ARZ

SOIC8

R111

5.76K

0603

DNP

C159

120PF

0603

U15

7

AD8606ARZ

SOIC8

R104

5.49K

0603

C149

680PF

0603

R113

5.49K

0603

C158

680PF

0603

B

R108

237.0

0603

B

R122

237.0

0603

AGND

R123

237.0

0603

R109

237.0

0603

AGND

C165

1000PF

0603

C164

1000PF

0603

C157

1000PF

0603

C156

1000PF

0603

C155

100PF

0603

C167

100PF

0603

ADCLN

ADC LEFT

ADCLP

ADCRN

ADC RIGHT

ADCRP

AGND

6

R107

0

0402

5

C

DAC4

HEADPHONE OUT

AUDIO\_VREF\_ADC

R121

0

0402

U14

7

AD8606ARZ

SOIC8

C

AOUT4\_RIGHT\_HP

AOUT4\_LEFT\_HP

2

3

U14

1

AD8606ARZ

SOIC8

Title

Size

C

Date

2

3

6

5

U19

1

AD8532ARZ

SOIC8

U19

7

AD8532ARZ

SOIC8

R100

2.05K

0402

R101

2.05K

0402

AUDIO\_VREF\_ADC

CT2

68UF

CAP003

CT1

68UF

CAP003

R119

49.9K

0603

D

D

R120

49.9K

0603

2

3

4

5

1

AIN\_RIGHT

AIN\_LEFT

VREF\_MIC\_L

VREF\_MIC\_R

J9

CON001

A5V

AGND

ELECTRET MICROPHONE ENABLE SWITCH

(Default = All OFF)

SW4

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

WHEN USING AN ELECTRET MICROPHONE

PLACE ALL SWITCHES IN ON POSITION

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

AUDIO IN &amp; HEADPHONE OUT

Board No.

A0202-2006

6-15-2007\_13:43

Sheet

ON

8

7

6

5

C151

10UF

0805

AGND

AD8606

8

of Rev

1.0A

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

SPDIF

COAX

INPUT

C175

0.01UF

0402

DNP

65LVDS2D

DAIP1\_SPDIF\_OUT

3.3V

C174

0.01UF

0402

DNP

SN74LVC1G08

3.3V

A

C184

0.01UF

0402

DNP

SN74LVC1G08

A

J8

CON012

DNP

1

2

SPDIF\_COAX\_IN

1

U16

4

SN74LVC1G08

SOT23-5

DNP

U17

4

SN74LVC1G08

SOT23-5

DNP

2

1

2

C185

0.22UF

0805

DNP

C186

0.22UF

0805

DNP

SPDIF\_COAX\_IN

RX\_IN

R140

15.0K

0603

DNP

R141

75.0

0603

DNP

R125

10.0K

0603

DNP

C172

0.1UF

0805

DNP

Loopback Test Switch

(Default= All OFF)

For Test Purposes Only

SW6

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

3.3V

R127

249.0

0805

DNP

U2

RIN-

RIN+

NC1

NC2

SN65LVDS2D

SOIC8

DNP

DAIP2\_PLLMCLK\_OUT

DAIP3\_PLLMCLK\_IN

SPDIF\_COAX\_OUT

R128

107.0

0805

DNP

SPDIF\_COAX\_OUT

TX\_OUT

B

B

2

VCC

ROUT

NC3

GND

J7

CON012

DNP

1

R124

22

0402

DNP

R138

0

0402

SPDIF

COAX

OUT

3.3V

R137

100

0402

DNP

5V\_B

DAIP18\_SPDIF\_IN

3.3V

R136

100

0402

DNP

FER5

600

0603

R126

0

0603

5V\_PLL

AGND2

U39

1

GND

2

SREF

3

S1

4

S2

GTL2002

TSSOP8

5V\_B

C176

10UF

0805

TLC2932

8

7

6

GREF

DREF

D1

D2

5

5V\_B

C177

0.01UF

0402

TLC2932

C

C

3.3V

C173

0.01UF

0402

ADM3202

DPI9\_UART0\_TX

DPI12\_UART0\_CTS

DPI10\_UART0\_RX

DPI11\_UART0\_RTS

5V\_B

R134

200.0K

0603

C183

0.01UF

0402

5V\_PLL

C178

0.01UF

0402

AGND2

TLC2932

R135

511.0

0402

5V\_B

5V\_PLL

C179

1UF

0603

AGND2

TLC2932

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

UART Enable Switch

SERIAL PORT

(UART 0)

R139

330

0603

DNP

C169

0.1UF

0402

C168

0.1UF

0402

ON

8

7

6

5

U38

5

FIN\_B

4

FIN\_A

8

NC

1

LOGIC\_VDD

9

PFD\_INH

7

LOGIC\_GND

TLC2932

TSSOP14

Title

Size

C

Date U32

1

C1+

3

C1-

4

C2+

5

C2-

11

T1IN

10

T2IN

12

R1OUT

9

V+

V-

2

6

T1OUT

14

7

T2OUT

R1IN

13

R2OUT

R2IN

ADM3202ARNZ

SOIC16

8

R133

22

0402

VCO\_OUT

SELECT

PFD\_OUT

VCO\_IN

VCO\_VDD

BIAS

VCO\_INH

VCO\_GND

3

2

6

12

14

13

10

11

AGND2

3.3V

C170

0.1UF

0402

TX\_OUT

RX\_IN

C171

0.1UF

0402

5V\_PLL

R130

3.32K

0603

C182

0.27UF

0603

AGND2

AGND2

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

EXTERNAL PLL, SPDIF, &amp; RS-232

Board No.

A0202-2006

6-15-2007\_13:43

Sheet

9

R131

75.0K

0603

D

5V\_PLL

R132

10K

0402

D

J6

1

2

3

4

5

DB9F

VCO Selection Jumper

JP1

1

2

6

7

8

9

IDC2X1

R129

232.0

0603

C180

0.27UF

0603

AGND2

C181

0.027UF

0603

of Rev

1.0A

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

VDDINT\_SHUNT

R143

0.1

0603

VDDEXT\_SHUNT

R149

0.1

0603

A

VDDINT

C187

0.1UF

0603

DSP CORE CURRENT

A5V

TP14

VDDEXT

R150

25.5K

0603

C189

0.1UF

0603

TP13

R144

11.0K

0603

3

2

8

1

U6

IN+

IN-

RG+

RG-

AD623ARMZ

USOIC8

C188

0.01UF

0402

DSP IO CURRENT

3

2

8

1

U5

IN+

IN-

RG+

RG-

AD623ARMZ

USOIC8

V+

V-

OUT

REF

7

4

6

5

7

V+

4

V-

6

OUT

5

REF

A5V

R145

10.0K

0603

C192

0.01UF

0402

R147

10.0K

0603

2

3

R142

10.0K

0603

AGND

2

3

R148

10.0K

0603

AGND

R151

90.9K

0603

U34

AD820ARZ

SOIC8

A5V

AGND

R146

90.9K

0603

U33

6

AD820ARZ

SOIC8

A5V

C190

0.01UF

0402

6

B

AGND

C191

0.01UF

0402

B

ACH0+

ELVIS\_PWR

JP3

1

2

IDC2X1

ELVIS Voltage Selection Jumper

ACH1+

RS\_P2

RS\_P0

WS\_P4\_1

WS\_P2\_1

WS\_P0\_1

ELVIS\_5V

ELVIS\_TRIGGER\_S

ACH4+

ACH3+

ACH1+

ACH0+

FUNC\_OUT

DAC0

AGND

ELVIS\_5V

P6

A01

A02

+15\_P\_1

A03

A04

A05

A06

A07

A08

A09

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

A32

A33

A34

A35

A36

A37

A38

A39

A40

A41

A42

A43

A44

A45

A46

A47

A48

A49

A50

A51

A52

A53

A54

A55

A56

A57

A58

A59

A60

A61

+15\_P\_2

+5\_P\_1

+5\_P\_2

+5\_P\_3

GND5

RS\_P[6]

RS\_P[4]

RS\_P[2]

RS\_P[0]

GND7

KEY2

KEY4

WS\_P[6]\_1

WS\_P[4]\_1

WS\_P[2]\_1

WS\_P[0]\_1

GND9

ID6

ID4

ID2

ID0

GND11

NC1

AS\_P[6]\_1

AS\_P[4]\_1

AS\_P[2]\_1

AS\_P[0]\_1

PB\_PRES\_1

UPDATE

CONVERT

SCANCLK

TRIG1\_2

GATE1\_1

GPCTR0\_SOURCE

GPCTR0\_OUT\_1

GND13

VH\_1

AIGND2

ACH7\_1

ACH6\_1

ACH5\_1

ACH4

AIGND4

ACH3

ACH2

ACH1

ACH0

AISENSE\_1

KEY6

KEY8

NC4

FG\_SYNC\_1

FG\_SIG\_1

GND14

NC5

ZL\_1

ZH\_1

NC8

DAC0\_2

A62

GND17

VDCA\_1

-15\_P\_1

-15\_P\_2

GND1

GND2

GND3

GND4

RS\_P[7]

RS\_P[5]

RS\_P[3]

RS\_P[1]

GND6

KEY1

KEY3

WS\_P[7]\_1

WS\_P[5]\_1

WS\_P[3]\_1

WS\_P[1]\_1

GND8

ID7

ID5

ID3

ID1

GND10

AS\_P[7]\_1

AS\_P[5]\_1

AS\_P[3]\_1

AS\_P[1]\_1

+5V2

WFTRIG

STARTSCAN

EXTSRTOBE

TRIG2

SOURCE1\_1

GPCRT1\_OUT

GPCTR0\_GATE

FREQ\_OUT

GND12

VL\_1

AIGND1

ACH15\_1

ACH14\_1

ACH13\_1

ACH12

AIGND3

ACH11

ACH10

ACH9

ACH8

NC2

KEY5

KEY7

NC3

FM\_1

AM\_1

+5V3

GND15

NC6

ZM\_1

NC7

DAC1\_2

GND16

VDCB\_1

ELVIS\_SELECT

B01

B02

B03

B04

B05

B06

B07

B08

B09

B10

B11

B12

B13

B14

B15

B16

B17

B18

B19

B20

B21

B22

B23

B24

B25

B26

B27

B28

B29

B30

B31

B32

B33

B34

B35

B36

B37

B38

B39

B40

B41

B42

B43

B44

B45

B46

B47

B48

B49

B50

B51

B52

B53

B54

B55

B56

B57

B58

B59

B60

B61

B62

PCI32B

DNP

ELVIS CONNECTOR

NI ELVIS ID 32 (0010 0000)

C

1

JP2

2

IDC2X1

ELVIS Select Jumper

P11

1

3

2

4

IDC2X2

C

RS\_P3

RS\_P1

WS\_P5\_1

WS\_P3\_1

WS\_P1\_1

AS\_P3\_1

DAC1

Title

Size

C

Date DAIP4\_ELVIS\_TRIG

AIN\_LEFT

AIN\_RIGHT

DAC0

DAC1

FUNC\_OUT

ACH3+

ACH4+

1

1

2

ELVIS\_TRIGGER\_S

IDC2X1

ELVIS Programmable Flag Jumper

SW13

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

Function Generator Switch

SW1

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

7

7

8

8

DIP8

SWT016

Oscilloscope Select Switch

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

ELVIS INTERFACE

Board No.

6-15-2007\_13:43

A0202-2006

Sheet

ON

16

15

14

13

12

11

10

9

ON

12

11

10

9

8

7

JP4

D

D

AIN\_AMP\_LEFT

AIN\_AMP\_RIGHT

AIN\_AMP\_LEFT

AIN\_AMP\_RIGHT

AOUT1\_LEFT

AOUT1\_RIGHT

10

of Rev

1.0A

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

SW8

SWT013

MOMENTARY

LABEL "PB2"

SW11

SWT013

MOMENTARY

LABEL "PB3"

SW10

SWT013

MOMENTARY

LABEL "PB4"

SW9

SWT013

MOMENTARY

3.3V

C193

0.01UF

0402

74LVC14A

R179

100

0402

R165

100

0402

R166

100

0402

R167

100

0402

3.3V

R155

10K

0402

U40

1

74LVC14A

SOIC14

C195

0.01UF

C202

0.01UF

0402

ADM708

0402

IDT74FCT3244

A

A

3.3V

R175

10K

0402

C197

1UF

0402

R174

10K

0402

11

C198

1UF

0402

R173

10K

0402

C199

1UF

0402

R161

10K

0402

5

9

U40

74LVC14A

SOIC14

U40

74LVC14A

SOIC14

U40

74LVC14A

SOIC14

U40

13

C200

1UF

0402

2

74LVC14A

SOIC14

R156

10K

0402

U40

3

74LVC14A

SOIC14

C196

0.01UF

0402

ADG774A

6

10

8

12

4

R157

10

0603

R158

10

0603

R159

10

0603

R160

10

0603

C194

0.01UF

0402

ADG774A

RS\_P0

RS\_P1

SW7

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

Push Button Enable Switch

RS\_P2

3.3V

RS\_P3

ELVIS\_SELECT

C201

0.01UF

0402

SN74LVC1G08

ON

8

7

6

5

R153

10K

0402

B

FLAG1\_~IRQ1\_SW1

FLAG0\_~IRQ0\_SW2

DAIP19\_SW3

DAIP20\_SW4

WS\_P0\_1

DPI6\_LED1

WS\_P1\_1

DPI7\_LED2

WS\_P2\_1

DPI8\_LED3

WS\_P3\_1

DPI13\_LED4

WS\_P4\_1

DPI14\_LED5

WS\_P5\_1

DAIP15\_LED6

DAIP16\_LED7

MS3\_FLAG3\_IRQ3\_LED8

B

2

3

5

6

11

10

14

13

1

U24

I0A

I1A

I0B

I1B

I0C

I1C

I0D

I1D

S

15

E

ADG774ABRQZ

QSOP16

U25

I0A

I1A

I0B

I1B

I0C

I1C

I0D

I1D

S

2

3

5

6

11

10

14

13

1

15

E

ADG774ABRQZ

QSOP16

4

YA

7

YB

9

YC

12

YD

4

YA

7

YB

9

YC

12

YD

DA\_SOFT\_RESET

AS\_P3\_1

U37

2

1A1

4

6

8

11

13

15

17

1

1A2

1A3

1A4

2A1

2A2

2A3

2A4

OE1

19

OE2

IDT74FCT3244APY

SSOP20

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

R162

10K

0402

C

R152

10K

0402

LED8

YELLOW

LED001

R164

330

0603

C

RESET

SW12

SWT013

MOMENTARY

1

U18

4

SN74LVC1G08

SOT23-5

LED7

YELLOW

LED001

R163

330

0603

2

R154

10K

0402

LED6

YELLOW

LED001

R176

330

0603

U23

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

LED5

YELLOW

LED001

R177

330

0603

Title

Size

C

Date

3.3V

RESET

LED10

RED

LED001

R178

330

0603

LED4

YELLOW

LED001

R172

330

LED3

YELLOW

LED001

R171

330

0603

0603

ANALOG

D

LED2

YELLOW

LED001

R170

330

0603

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

PUSHBUTTONS, LEDS, &amp; RESET

Board No.

A0202-2006

6-15-2007\_13:43

Sheet

11

RESET

D

LED1

YELLOW

LED001

R169

330

0603

3.3V

of POWER

LED9

GREEN-SMT

LED001

R168

330

0603

Rev

1.0A

13

1

2

3

4

1

2

3

4

DATA[0:31]

ADDR[0:23]

A

5V

ADDR1

ADDR3

ADDR5

ADDR7

ADDR9

ADDR11

ADDR13

ADDR15

ADDR17

ADDR19

ADDR21

ADDR23

DATA1

DATA3

DATA5

DATA7

DATA9

DATA11

DATA13

DATA15

DATA17

DATA19

DATA21

DATA23

DATA25

DATA27

DATA29

DATA31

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

ADDR0

ADDR2

ADDR4

ADDR6

ADDR8

ADDR10

ADDR12

ADDR14

ADDR16

ADDR18

ADDR20

ADDR22

DATA0

DATA2

DATA4

DATA6

DATA8

DATA10

DATA12

DATA14

DATA16

DATA18

DATA20

DATA22

DATA24

DATA26

DATA28

DATA30

B

<!-- image -->

B

C

<!-- image -->

C

Title

Size

C

Date DPI1\_MOSI

DPI3\_SPICLK

DPI5\_SPI\_FLASH\_CS

DPI7\_LED2

DPI9\_UART0\_TX

DPI11\_UART0\_RTS

DPI13\_LED4

DAIP1\_SPDIF\_OUT

DAIP3\_PLLMCLK\_IN

DAIP5\_ADC\_DATA

DAIP7\_ADC\_BCLK

DAIP9\_DAC\_D4

DAIP11\_DAC\_D2

DAIP13\_DAC\_BCLK

DAIP15\_LED6

DAIP17\_AUDIO\_OSC

DAIP19\_SW3

ANALOG

IDC10X2

DAI

HEADER

P4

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

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

EXPANSION INTERFACE

Board No.

A0202-2006

6-15-2007\_13:43

Sheet

3.3V

3.3V

D

DPI

HEADER

P3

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

D

DPI2\_MISO

DPI4\_SPI\_AD1835\_CS

DPI6\_LED1

DPI8\_LED3

DPI10\_UART0\_RX

DPI12\_UART0\_CTS

DPI14\_LED5

DAIP2\_PLLMCLK\_OUT

DAIP4\_ELVIS\_TRIG

DAIP6\_AD1835\_MCLK

DAIP8\_ADC\_LRCLK

DAIP10\_DAC\_D3

DAIP12\_DAC\_D1

DAIP14\_DAC\_LRCLK

DAIP16\_LED7

DAIP18\_SPDIF\_IN

DAIP20\_SW4

12

of Rev

1.0A

13

1

2

3

4

1

2

3

4

ELVIS\_PWR

C220

4.7UF

0805

A

<!-- image -->

VDDINT\_SHUNT = 1.2V

<!-- image -->

D2

CMDSH-3

100MA

SOD-323

L2

1.5UH

IND003

R183

47.5K

0603

R182

10.0K

0603

R184

0

0603

A

2

5

8

4

VR1

VIN

SHDN

SYNC

GND

LT1765

SOIC8

1

BOOST

3

SW

6

FB

7

VC

C219

2200PF

0603

C218

0.18UF

0805

D1

SL22

2A

DO-214AA

C217

4.7UF

0805

D4

S2A

2A

DO-214AA

B

B

R186

0

0603

R17

24.9K

0603

C5

470PF

0603

PGND

UNREG\_IN

CT3

100UF

C

C3

10UF

1210

VR5

1

3

COMP

FB

R35

255.0K

0603

C66

10UF

0805

DNP

GND

2

PGND

PGND

MH1

MH6

MH2

MH3

MH4

GND Test Points are scattered on PCB for Test Measurement Purposes.

LABEL "GND" ON ALL TPs

TP11

TP10

TP9

TP8

TP7

TP6

TP5

TP4

TP3

C

TP2

5

IN

4

CS

6

PGATE

ADP1864

SOT23-6

R196

0

0805

C

<!-- image -->

UNREG\_IN

C2

68PF

0603

R181

80.6K

0603

R18

0

0603

R16

0.05

1206

4

3

U3

FDC658P

SOT23-6

1

2

5

6

M1

RUBBER FOOT

MSC009

Title

Size

C

Date L3

6.8UH

IND009

D5

SSB43L

4A

DO-214AA

M2

RUBBER FOOT

CT5

47UF

B

M3

RUBBER FOOT

MSC009

MSC009

ANALOG

CT6

2.2UF

B

DNP

C67

1UF

0805

DNP

M4

RUBBER FOOT

MSC009

M5

RUBBER FOOT

MSC009

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-21375 EZ-KIT Lite

POWER

Board No.

6-15-2007\_13:43

A0202-2006

D

D

<!-- image -->

3.3V

TP1

VDDEXT\_SHUNT

13

of

R195

0

0805

Sheet Rev

1.0A

13

1

2

3

4

I

## INDEX

## Numerics

2-wire interface (TWI) mode, 1-14

| A |
| - |
| AD1835A, CAD and DAC configuration registers, 1-15 DAI interface, 1-15 disconnect switch (SW15), 2-15 DPI interface, 2-5 master clock (MCLK), 2-5, 2-11 master/slave modes, 1-15, 2-11 setup switch (SW3), 2-11 ADC_DATA pins, 2-11 ADDR23-0 pins, 2-7 AMP_LEFT_IN signals, 2-13 AMP_RIGHT_IN signals, 2-13 analog audio, See audio, AD1835A analog-to-digital converters (ADCs), See AD1835A architecture, of this EZ-KIT Lite, 2-2 async memory controller, 1-13 audio codecs, See AD1835A in RCA connector (J10), 2-22 interface, xi, 1-14 oscillators, 2-4, 2-11 |

## B

| bill of materials, A-1 board design database, board schematic |
| - |
| 1-17 |
| (ADSP-21375), B-1 |
| boot |
| configuration pins (BOOTCFG1-0), 2-10 modes, 2-3, 2-10 |
| C |
| CLKCFG1-0 pins, 2-3, 2-10 CLKIN pins, 2-3, 2-10 clock |
| multiplier ratios, 2-10 |
| routing signals, 2-11 codec |
| See also AD1835A disconnect switch (SW15), 2-15 setup switch (SW7), 2-11 |
| connectors diagram of locations, 2-21 J10 (audio in RCA), 1-15, 2-22 2-6, |
| 2-7, 2-22 |
| J1-3 (expansion), 2-3, 2-5, |
| J4 (power), 1-8, 2-23 |
| J5 (audio out RCA), 1-15, 2-23 |
| J6 (RS-232), xi |
| J7-8 (S/PDIF coax), 2-24 |
| J9 (headphone out), 1-15, 2-23 |
| P3 (DPI header), 2-24 |
| P4 (DAI header), 2-25 |
| 2-25 |
| ZP4 (JTAG), 2-8, |

## Index

| contents, of this EZ-KIT Lite package, 1-2 core | DPI4 pins, 1-15, 2-7 |
| - | - |
|  | DPI5 (chip select) pins, 1-13, 2-7 |
| clock rates, 2-10 | DPI8-6 pins, 1-16, 2-7 |
| frequency, 2-3 to CLKIN ratios, 2-10 | E |
| voltage, 2-2 |  |
| current limits, 2-7 | electret microphone, 1-15, 2-12 ELVIS (Educational Laboratory Virtual Instrumentation Suite) |
| D | interface, 1-13 |
| DAC1-0 signals, 2-14 | programmable flag jumper (JP4), 2-20 |
| DAI | select jumper (JP2), 2-19 |
| block diagram, 2-4 connections, 1-15, 1-16, | trigger pins, 2-20 voltage select jumper (JP3), 2-20 EPROM/flash boot mode, 2-3 |
| 2-16 data transfer from codec, 1-14 |  |
| disabling (SW3), 2-5, 2-11 | evaluation license |
| header (P4), 2-4, 2-25 | CCES, 1-10 |
| DAI16-15 pins, 1-16 | example programs, 1-17 |
| DAI20-19 pins, 2-13, 2-17 | expansion interface, 2-3, 2-5, 2-6, 2-7, 2-22 |
| DAI4 pins, 2-20 | external |
| DAIP20-11 pins, 2-7 | memory, 1-12 |
| DATA31-0 pins, 2-7 | phase lock loop, See PLL |
| data acquisition (DAQ) devices, 1-14 | ports, 2-3, 2-10 |
| DB9 connectors, xi EZ-KIT Lite, | F |
| default configuration, of this 1-3 digital peripheral interface, See DPI | features, of this EZ-KIT Lite, x FLAG0 pins, 1-16, 2-6, 2-7, 2-13, 2-17 FLAG1 pins, 1-16, 2-6, 2-7, 2-13, 2-17 FLAG2 pins, 2-6, 2-7 |
| digital-to-analog converters (DACs), See AD1835A DIP switch (SW7), 1-3, 1-15, 2-13, 2-17 |  |
|  | FLAG3 pins, 1-17, 2-6, 2-7, 2-16 |
| DPI |  |
| block diagram, 2-5 connections, 1-13, 1-16, 2-16 | FLAG registers, 1-16 flash memory |
|  | boot mode |
| disabling (SW2), 2-5 header (P3), 2-5, 2-24 | (default), 2-10 disconnect switch (SW15), |
| DPI12-10 pins, 2-7, 2-12 | 2-15 start/end addresses, 1-12 via external port, 1-12, 2-3 |
| DPI14-13 pins, 1-16, 2-7 | sync/clock signals, 1-15, |
| DPI2-1 (MOSI-0) pins, 1-13, | frame |
| 2-7 | 2-11 |
|  | FUNCT_OUT signals, 2-14 |
| DPI3 (SPI clock) pins, 1-13, 2-7 |  |

```
G general-purpose I/O pins, 1-15, 2-6, 2-16, 2-17 H headphone out jack (J9), 2-23 I installation, of this EZ-KIT Lite, 1-8 CCES, 1-4 interrupts, config push buttons as, 1-16 I/O voltage, 2-2 IRQ0 pins, 1-16, 2-13 IRQ1 pins, 1-16, 2-13, 2-17 IRQ3 pins, 1-17 J JTAG emulation port, 2-8 header (ZP4), 2-25 jumpers JP1 (VCO select), 2-19 JP2 (ELVIS select), 2-19 JP3 (voltage select), 2-20 JP4 (ELVIS programmable flag), 2-20 JP6 (ELVIS voltage), 2-20 L LabVIEW virtual instruments, xi, 1-14 LEDs diagram of locations, 2-15 LED10 (reset), 1-8, 2-16 LED1-7 (FLAGx I/O), 1-16, 2-16 LED8 (FLAG3), 1-16, 2-6, 2-16 LED9 (power), 1-8, 2-16 ZLED3 (USB monitor), 1-8, 2-16 LEFT_IN signals, 2-14
```

```
LEFT_OUT signals, 2-13, 2-14 license restrictions, 1-11 loop-back test switches (SW6, SW14), 2-12 M M2-0 memory select pins, 1-12 master input clock (MCLK), 1-14 MS3 memory select pins, 1-12, 1-17 N notation conventions, xviii O oscilloscope config switch (SW1), 2-13 >Overbar>IRQ0 pins, 2-17 P package contents, 1-2 parallel flash memory, See flash memory parallel port control signals, 2-7 phase lock loop (PLL), xii, 2-4, 2-19 PMCTL registers, 2-3 power connector (J4), 2-23 LED (LED9), 2-16 specifications, 2-24 supply, 2-20, 2-24 push buttons diagram of locations, 2-15 See also switches by name (SWx) enable switch (SW7), 1-3, 1-15, 2-13, 2-17 R RCA cables, 1-3 connectors, xi, 1-15, 2-4
```

## Index

| reset LED (LED10), 2-16 push button (SW12), 2-17 restrictions, of the evaluation license, RIGHT_IN signals, 2-14 RIGHT_OUT signals, 2-13, 2-14 RS-232 connector (J6), xi S schematic, of ADSP-21375 EZ-KIT B-1 SDRAM chip select pin (FLAG8), 2-6 | SW3 (AD1835A codec) switch, 2-5, 2-11 SW4 (microphone) switch, 1-15, 2-12 SW6 (test) switch, 2-12 SW7(pushbutton enable) DIPswitch, 1-15, 2-13, 2-17 SW8-11 (general input) push buttons, 2-17 synchronous dynamic random access memory, See SDRAM system architecture, of this EZ-KIT Lite, 2-2 |  |
| - | - | - |
| 1-11 | 1-3, |  |
| Lite, |  |  |
|  | T technical support, xv test switches (SW6, SW14), 2-12 |  |
| controller, 1-12 control signals, 2-7 via external port, 2-3 peripheral interface, See SPI setup, of this EZ-KIT Lite, 1-3 | time-division multiplexed (TDM) mode, |  |
| serial | 1-14 U UART |  |
| signal routing units SRU2 (DPI interface), 2-5 SRU (DAI interface), 2-4 | enable switch |  |
|  | (SW5) |  |
| spacing headers, 2-25 | interface, xi, 2-5 |  |
| SPI | universal asynchronous receiver/transmitter, See |  |
| flash memory, 1-12, 2-5 master/slave boot modes, 2-3, 2-10 | UART USB cable, 1-2, 1-8, 2-16, 2-17 |  |
| port, 1-13, 1-15 of this EZ-KIT Lite, 1-8 | interface, 2-8, 2-25 |  |
| startup, CCES, 1-4 | interface chip (U34), 2-17 |  |
| SW12 (reset) push button, 2-17 |  |  |
| SW13 (ELVIS station) switch, | 1-8, 2-16 |  |
| 2-14 SW14 (test) switch, 2-12 | monitor LED (ZLED3), V |  |
| SW15 (AD1835A and flash disconnect) | VisualDSP++ environment, |  |
| switch, 2-15 | 1-9 voltage-controlled |  |
| SW1 (oscilloscope) switch, 2-13 |  |  |
|  | oscillator |  |
|  | select |  |
|  | jumper |  |
|  | switch, 2-3, 2-6, |  |
|  | (boot mode select) |  |
|  | (JP1), 2-19 |  |
|  |  | SW2 |