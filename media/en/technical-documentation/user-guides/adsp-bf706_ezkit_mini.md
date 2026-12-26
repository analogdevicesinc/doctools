<!-- lastmod 2021-04-07 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## ADSP-BF706 EZ-KIT Mini ™ Evaluation System Manual

Revision 1.1, January 2015

Part Number 82-000586-01

<!-- image -->

## Copyright Information

©2015 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EngineerZone, and SigmaDSP are registered trademarks of Analog Devices, Inc.

Blackfin+ and EZ-KIT Mini are trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADSP-BF706 EZ-KIT Mini is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADSP-BF706 EZ-KIT Mini is in the process of being certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the ' CE ' mark.

The EZ-KIT Mini evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Mini boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview | ............................................................................ x |
| - | - |
| Purpose of This Manual | ................................................................. xii |
| Intended Audience | ......................................................................... xii |
| Manual Contents | .......................................................................... xiii |
| What's New in This Manual | .......................................................... xiii |
| Technical Support | .......................................................................... xiv |
| Supported Processors | ...................................................................... xiv |
| Supported Tools | .............................................................................. xv |
| Product Information | ....................................................................... xv |
| Analog Devices Website | ............................................................. xv |
| EngineerZone | ........................................................................... xvi |
| Notation Conventions | .................................................................... xvi |
| USING ADSP-BF706 EZ-KIT MINI |  |
| Package Contents | .......................................................................... 1-2 |
| ADSP-BF706 EZ-KIT Mini | .......................................................... 1-2 |
| Default Configuration | ................................................................... 1-3 |
| EZ-KIT Mini Installation | .............................................................. 1-4 |

## Contents

| EZ-KIT Mini Session Startup ....................................................... | 1-4 |
| - | - |
| Evaluation License ........................................................................ | 1-7 |
| SPI Flash ...................................................................................... | 1-8 |
| Audio Codec ................................................................................ | 1-8 |
| USB Interface ............................................................................... | 1-8 |
| ADSP-BF706 EZ-KIT Mini for Arduino Uno R3 Connectivity | ..... 1-9 |
| External Connection Points .......................................................... | 1-9 |
| Debug Interface ............................................................................ | 1-9 |
| Power-On-Self Test ..................................................................... | 1-10 |
| Power Architecture ..................................................................... | 1-10 |
| Power Measurements .................................................................. | 1-11 |
| Example Programs ...................................................................... | 1-11 |
| Reference Design Information ..................................................... | 1-12 |
| ADSP-BF706 EZ-KIT MINI HARDWARE REFERENCE | ADSP-BF706 EZ-KIT MINI HARDWARE REFERENCE |
| System Architecture ...................................................................... | 2-2 |
| Push Buttons ................................................................................ | 2-3 |
| Reset Push Button (SW1) ........................................................ | 2-3 |
| GPIO Push Button (SW2) ...................................................... | 2-3 |
| Jumpers ........................................................................................ | 2-4 |
| Power Jumpers (P14-15) .......................................................... | 2-4 |
| Debug Agent Jumper (ZJP1) ................................................... | 2-5 |
| Power Selection Jumper (JP2) .................................................. | 2-5 |
| Bulk Decoupling for USB Host Mode (P13) | ............................ 2-5 |

## Contents

| LEDs ............................................................................................ | 2-6 |
| - | - |
| GPIO LED (LED0) ................................................................. | 2-6 |
| Reset LED (LED1) .................................................................. | 2-7 |
| Power LED (LED2) ................................................................. | 2-7 |
| Status LED (ZLED1) .............................................................. | 2-7 |
| Connectors ................................................................................... | 2-8 |
| USB Connector (P8) ............................................................... | 2-9 |
| USB Connector (ZP1) ............................................................. | 2-9 |
| Audio Connectors (J1-2) ......................................................... | 2-9 |
| ADSP-BF706 EZ-KIT MINI BILL OF MATERIALS |  |
| ADSP-BF706 EZ-KIT MINI SCHEMATIC |  |

## Contents

## PREFACE

Thank you for purchasing the ADSP-BF706 EZ-KIT Mini™, Analog Devices, Inc. low-cost evaluation system for the ADSP-BF706 Blackfin® processors.

The ADSP-BF706 processor is a member of the Blackfin family of products. Blackfin processors combine a dual-MAC state-of-the-art signal processing engine, the advantages of a clean, orthogonal RISC-like microprocessor instruction set, and single-instruction, multiple-data (SIMD) multimedia capabilities into a single instruction-set architecture. New enhancements to the Blackfin+™ core add 32-bit MAC and 16-bit complex MAC support, cache enhancements, branch prediction and other instruction set improvements-all while maintaining instruction set compatibility to previous Blackfin products.

The EZ-KIT Mini is shipped with all of the necessary hardware-you can start the evaluation immediately. The package contains the standalone evaluation board and USB cable. The EZ-KIT Mini ships with an on-board debug agent.

## Product Overview

The evaluation board is designed to be used in conjunction with the CrossCore® Embedded Studio (CCES) development tools to test capabilities of the ADSP-BF706 Blackfin processor. The CCES development environment aids advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers

## Product Overview

The board features:

- Analog Devices ADSP-BF706 processor
- 88-Lead LFCSP (QFN) package
- 25 MHz CLKIN core crystal
- Quad SPI Flash (SPI2)
- 32M bit serial flash memory
- Winbond W25Q32
- Audio
- ADAU1761 low-power stereo codec
- Line-in
- Headphone

- USB0 interface
- Micro-AB connector
- RESET controller
- Analog Devices ADM6384 microprocessor supervisory circuits
- Debug (JTAG/SWD) interface
- USB Mini-B connector
- Power measurement
- VDD\_INT and VDD\_EXT
- LEDs
- Four LEDs: one power (green), one board reset (red), one general-purpose (amber), and one debug status (multi-colored)
- Push buttons
- Two push buttons: one reset and one IRQ/Flag
- External connection point connectors
- EPPI0
- SPORT
- TWI
- TMR
- GPIOs
- USB bus-powered

- Other features
- ADSP-BF706 EZ-KIT Mini for Arduino Uno R3 connectivity
- Boot mode strapped to SPI master
- 0.051 ohm resistors for processor current measurement

For information about the hardware components of the EZ-KIT Mini, refer to ADSP-BF706 EZ-KIT Mini Bill Of Materials.

## Purpose of This Manual

The ADSP-BF706 EZ-KIT Mini Evaluation System Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the ADSP-BF706 EZ-KIT Mini. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts (such as the ADSP-BF70x Blackfin+ Processor Hardware Reference and the ADSP-BF70x Blackfin+ Processor Programming Reference ) that describe your target architecture.

Programmers who are unfamiliar with CrossCore Embedded Studio should refer to the CCES online help.

## Manual Contents

The manual consists of:

- Chapter 1, Using ADSP-BF706 EZ-KIT Mini Describes EZ-KIT Mini functionality from a programmer's perspective and provides a simplified memory map of the processor.
- Chapter 2, ADSP-BF706 EZ-KIT Mini Hardware Reference Provides information about the EZ-KIT Mini hardware components.
- Appendix A, ADSP-BF706 EZ-KIT Mini Bill Of Materials Provides a list of hardware components used to manufacture the EZ-KIT Mini board.
- Appendix B, ADSP-BF706 EZ-KIT Mini Schematic Lists the resources for board-level debugging.

## What's New in This Manual

This is the second edition (Revision 1.1) of the ADSP-BF706 EZ-KIT Mini Evaluation System Manual . Changes to this manual from the previous revision (Revision 1.0) include an updated Bill of Materials and a revised schematic.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone®: ez.analog.com/community/dsp
- Submit your questions to technical support directly at: www.analog.com/support
- Email your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:
- www.analog.com/adi-sales
- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Processors

This evaluation system supports the Analog Devices ADSP-BF706 Blackfin processors.

## Supported Tools

Information on supported tools for the ADSP-BF706 EZ-KIT Mini and the ADSP-BF70x family of Blackfin processors is available at: www.analog.com/BF706EZKitMini .

## Product Information

Product information can be obtained from the Analog Devices website and the CCES online help system.

## Analog Devices Website

The Analog Devices website, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog.com is a free feature of the Analog Devices website that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly email notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog.com (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your email address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to Analog Devices technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the Analog Devices support team and your peers. Visit ez.analog.com to sign up.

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

## 1 USING ADSP-BF706 EZ-KIT MINI

This chapter provides information about developing programs for the ADSP-BF706 EZ-KIT Mini evaluation system.

The following topics are covered.

- Package Contents
- ADSP-BF706 EZ-KIT Mini
- Default Configuration
- EZ-KIT Mini Installation
- EZ-KIT Mini Session Startup
- Evaluation License
- SPI Flash
- Audio Codec
- USB Interface
- ADSP-BF706 EZ-KIT Mini for Arduino Uno R3 Connectivity
- External Connection Points
- Debug Interface
- Power-On-Self Test
- Power Architecture

## Package Contents

- Power Measurements
- Example Programs
- Reference Design Information

## Package Contents

Your ADSP-BF706 EZ-KIT Mini package contains the following items.

- ADSP-BF706 EZ-KIT Mini
- USB Mini-B to Standard-A cable
- Rubber feet in a bag
- Release note

Contact the vendor where you purchased your EZ-KIT Mini or contact Analog Devices, Inc. if any item is missing.

## ADSP-BF706 EZ-KIT Mini

The ADSP-BF706 EZ-KIT Mini has an on-board debug agent.

## Default Configuration

The ADSP-BF706 EZ-KIT Mini board is designed to run as a standalone unit.

When removing the EZ-KIT Mini board from the package, handle the board carefully to avoid the discharge of static electricity, which can damage some components.

The EZ-KIT Mini evaluation system contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused EZ-KIT Mini boards in the protective shipping package.

<!-- image -->

Figure 1-1 shows the default jumper settings. Confirm that your board is in the default configuration before using the board.

Figure 1-1. Default EZ-KIT Mini Hardware Setup

<!-- image -->

## EZ-KIT Mini Installation

It is assumed that the CrossCore Embedded Studio software is installed and running on your PC.

Follow these instructions to ensure correct operation of the product software and hardware.

To connect to the on-board debug agent of the EZ-KIT Mini:

1. Plug one side of the included USB cable into the debug agent (DA) USB ( ZP1 ) connector of the EZ-KIT Mini. Plug the other side into a USB port of the PC.
2. The status LED (labeled STATUS ) lights up green if the connection with the PC is working and the appropriate Windows driver is installed.

## EZ-KIT Mini Session Startup

It is assumed that the CrossCore Embedded Studio software is installed and running on your PC.

<!-- image -->



Note: If you connect USB to the board before installing CCES on the PC, the Windows driver wizard may not find the board drivers.

1. Navigate to the CCES environment via the Start menu.

Note that CCES is not connected to the target board.

2. Use the Debug Configurations wizard to connect to the EZ-KIT Mini board.

If a debug configuration exists already, select the appropriate configuration and click Debug . Go to step 8.

To create a debug configuration, do one of the following:

- Click the down arrow next to the bug icon , select Debug Configurations .
- Choose Run &gt; Debug Configurations .

The Debug Configuration dialog box appears.

3. Select CrossCore Embedded Studio Application and click (New launch configuration) .

<!-- image -->

The Select Processor page of the Session Wizard appears.

4. Ensure Blackfin is selected in Processor family . In Processor type , select ADSP-BF706 . Click Next .

The Select Connection Type page of the Session Wizard appears.

5. Select EZ-KIT and click Next .

The Select Platform page of the Session Wizard appears.

6. Choose the default ADSP-BF706 EZ-KIT via Debug Agent.
7. Click Finish to close the wizard.

The new debug configuration is created and added to the Debug Configurations list.

8. In the Name edit box, users can select an appropriate name to describe the configuration, otherwise a default name is provided.
9. In the Program(s) to load section, choose the program to load (if the appropriate program is not already populated) when connecting to the board. If not loading any program upon connection to the target, do not make any changes.
3.  While connected to the target, there is no way to choose a program to download. To load a program once connected, terminate the session and then load the new program.
4.  To delete a configuration, go to the Debug Configurations dialog box and select the configuration to delete. Click and choose Yes when asked if you wish to delete the selected launch configuration. Then Close the dialog box.
5.  To disconnect from the target board, click the terminate button or choose Run &gt; Terminate .

To delete a session, choose Target &gt; Session &gt; Session List . Select the session name from the list and click Delete . Click OK .

-  The default configurations that show up in the CCES Debug Configurations wizard are for JTAG mode debugging only. To use SWD mode, a new platform needs to be created using the Target Configurator. When creating a new platform, choose BF706 EZ-KIT-Mini and then select JTAG or SWD.

## Evaluation License

When starting CCES for the first time, you are prompted to install a license with a serial number or to enable evaluation of the product without a serial number. In the box that contains the EZ-KIT Mini is a business card with a serial number on it. When prompted, choose 'I have a serial number that I would like to activate' and enter the serial number shown on the card. If the evaluation license is installed but not activated, it allows 10 days of unrestricted use and then becomes disabled. The license can be re-enabled by activation. Once activated, the evaluation license offers unrestricted use for a defined period and then becomes disabled until an additional license is installed.

<!-- image -->

If installing CCES without using a serial number, you will be limited to 90 days.

An evaluation license can be upgraded to a full license. Licenses can be purchased from:

- Analog Devices directly. Call (800) 262-5645 or 781-937-2384 or go to:

www.analog.com/buyonline .

- Analog Devices, Inc. local sales office or authorized distributor. To locate one, go to:

www.analog.com/adi-sales .

## SPI Flash

The ADSP-BF706 processor has three SPI interfaces: SPI0, SPI1, and SPI2. SPI2 is connected to a Winbond W25Q32BC 32 Mb serial flash memory with dual and quad SPI support. This flash is used for booting and scratchpad space. The boot mode of the ADSP-BF706 EZ-KIT Mini is SPI master, which is set by resistors on the board.

For more information, refer to the SPI flash example in the POST, which is included in the ADSP-BF706 EZ-KIT Mini Board Support Package.

## Audio Codec

The ADAU1761 ( U2 ) is a SigmaDSP® low power, stereo audio codec (24 bits) connected to the ADSP-BF706 EZ-KIT Mini through TWI and SPORT0 interfaces. Line-in is provided through a 3.5 mm audio jack ( J1 ) and headphone connected to a 3.5 mm jack ( J2 ). When cables are inserted, the loopback from J2 to J1 is disconnected.

C onnector P7 allows connection to the unused microphone and line-out functionality of the audio codec.

Refer to ADSP-BF706 EZ-KIT Mini Schematic for more information.

## USB Interface

The ADSP-BF706 processor has an integrated USB PHY; the EZ-KIT Mini provides a micro-AB connector ( P8 ).

See Power Architecture for information on powering an external USB device.

## ADSP-BF706 EZ-KIT Mini for Arduino Uno R3 Connectivity

The ADSP-BF706 EZ-KIT Mini supports shield use through connectors P2 , P3 , P5 , and P6 , allowing compatibility with the Arduino Uno R3 boards. The connectors are not provided, but can be purchased online. The connectors are standard 0.1" stackable headers that allow for more than one shield to be attached. Signal output from the Arduino Uno R3 board is buffered on the ADSP-BF706 EZ-KIT Mini to ensure that the voltage level is tolerant with the ADSP-BF706 processor. Output signals from the ADSP-BF706 processor drive at 3.3V to connectors P2 , P3 , and P5 . See ADSP-BF706 EZ-KIT Mini Schematic for more details.

## External Connection Points

Connectors P1 , P4 , and P9 allow a user to attach wires to processor signals for interfaces such as EPPI, SPORT, TWI, TMR and GPIO of the ADSP-BF706 processor.

## Debug Interface

The EZ-KIT Mini has an on-board debug agent which provides software development with one piece of hardware.

## Power-On-Self Test

The Power-On-Self-Test Program (POST) tests all EZ-KIT Mini peripherals and validates functionality as well as connectivity to the processor. Once assembled, each EZ-KIT Mini is fully tested for an extended period of time with POST. All EZ-KIT Mini boards are shipped with POST preloaded into flash memory. The POST is executed by resetting the board and pressing the proper push button(s). The POST also can be used as a reference for a custom software design or hardware troubleshooting.

Note that the source code for the POST program is included in the ADSP-BF706 EZ-KIT Mini Board Support Package along with the readme.html file that describes how the board is configured to run POST.

## Power Architecture

The ADSP-BF706 EZ-KIT Mini has two methods to power the boardthrough the debug agent's USB mini connector ( ZP1 ) or through the micro USB connector ( P8 ) attached to the ADSP-BF706 processor.

By selecting the jumper positioning on JP2 , the power source can be swapped between the two. Only change the JP2 jumper setting when both USB cables are removed.

- Method 1. To configure the board to use the 5V power from the debug agent's USB mini connector, set JP2 to positions 1 and 2 (labeled DA ).
- Method 2. To configure the board to use power from the USB micro connector, set JP2 to positions 2 and 3 (labeled 706 ).

The debug agent can be powered separately, even with the JP2 setting of the 706 as the power source (jumper on positions 2 and 3 ), by inserting a USB cable connected to a PC in both the micro and mini USB connector.

If the ADSP-BF706 EZ-KIT Mini is acting as a USB host through connector P8 and needs to supply power to a bus-powered device, install P13 to allow the appropriate bulk capacitance.

The voltage domains of the ADSP-BF706 EZ-KIT Mini are 3.3V ( VDD\_ EXT , 3V\_SLEEP ) and 1.1V ( VDD\_INT ). These voltage domains are provided by VR1 , VR2 , and VR3 .

A FET switch ( U10 ) controls the 5V to the USB devices over the USB0\_ VBUS signal.

## Power Measurements

Locations are provided for measuring the current draw from various power planes. Precision 0.051 ohm shunt resistors are available on the VDD\_INT and VDD\_EXT voltage domains. To measure current draw, the corresponding jumper is removed, voltage across the resistor is measured using an oscilloscope, and the value of the resistor is measured using a precision multi-meter. P15 is the jumper for VDD\_EXT and P14 for VDD\_INT . Once voltage and resistance are measured, the current is calculated by dividing the voltage by the resistance. For the highest accuracy, use a differential probe for measuring the voltage across the resistor.

## Example Programs

Example Analog Devices programs are provided with the ADSP-BF706 EZ-KIT Mini Board Support Package to demonstrate various capabilities of the product. Refer to a readme file provided with each example for more information.

Various third party demos and software examples are also available at: www.analog.com/BF706EZKitMini .

## Reference Design Information

A reference design info package is available for download on the Analog Devices website. The package provides information on the design, layout, fabrication, and assembly of the EZ-KIT Mini.

The information can be found at: www.analog.com/BF706EZKitMini .

## 2 ADSP-BF706 EZ-KIT MINI HARDWARE REFERENCE

This chapter describes the hardware design of the ADSP-BF706 EZ-KIT Mini board.

The following topics are covered.

## · System Architecture

Describes the board's configuration and explains how the board components interface with the processor.

- Push Buttons

Shows the locations and describes the push buttons.

- Jumpers

Shows the locations and describes the configuration jumpers.

- LEDs

Shows the locations and describes the LEDs.

- Connectors

Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

This section describes the processor's configuration on the EZ-KIT Mini board (Figure 2-1).

Figure 2-1. EZ-KIT Mini Block Diagram

<!-- image -->

This EZ-KIT Mini is designed to demonstrate the ADSP-BF706 processor's capabilities. The ADSP-BF706 EZ-KIT Mini has a 25 MHz input clock and runs at 400 MHz internally.

USB circuitry and a micro USB AB connector are provided for connecting to the EZ-KIT Mini as a host or a device. The frequency for the USB circuit is generated by an external 24 MHz crystal.

User I/O to the processor is provided in the form of one user push button and one LED. See ADSP-BF706 EZ-KIT Mini Schematic for more information.

## Push Buttons

This section describes operation of the push buttons. The push-button locations are shown in Figure 2-2.

Figure 2-2. Push-Button Locations

<!-- image -->

## Reset Push Button (SW1)

The reset push button ( SW1 ) resets the processor ( U1 ) and is available on connector P3 .

## GPIO Push Button (SW2)

The GPIO push button ( SW2 ) is connected to the processor's PC\_02 port pin.

## Jumpers

This section describes functionality of the configuration jumpers. Figure 2-3 shows the jumper locations.

<!-- image -->

Figure 2-3. Jumper Locations

## Power Jumpers (P14-15)

Remove jumpers listed in Table 2-1 to measure the respective voltage across the adjacent sense resistor.

Table 2-1. Power Jumpers

| Power Jumper | Resistor |
| - | - |
| P14 | VDD_INT |
| P15 | VDD_EXT |

## Debug Agent Jumper (ZJP1)

Debug agent jumper ( ZJP1 ) needs jumpers across pins 1 , 3 as well as 2 , 4 for proper operation. The jumpers should run parallel to the silkscreen for ZJP1 .

## Power Selection Jumper (JP2)

Positions 1 , 2 select the debug agent as the entire board power source. 5V is supplied from ZP1 . Setting JP2 to positions 2 , 3 selects 5V power from the USB connector ( P8 ). The debug agent can still be powered through ZP1 . See Power Architecture for more details.

## Bulk Decoupling for USB Host Mode (P13)

When powering through ZP1 , a device connected to P8 can be powered by the 5V sourced via USB connector ZP1 . When using this feature, install a jumper on P13 prior to any USB cable insertion. P13 insertion adds a bulk cap to the 5V supply connected to P8 .

## LEDs

This section describes the on-board LEDs. Figure 2-4 shows the LED locations.

Figure 2-4. LED Locations

<!-- image -->

## GPIO LED (LED0)

One LED is connected to the general-purpose I/O pins of the processor (see Table 2-2). The LED is active high and is ON (amber) by writing a 1 to the correct processor signal.

Table 2-2. GPIO LED

| LED Reference Designator | Processor Programmable Flag Pin |
| - | - |
| LED0 | PC_03 |

## Reset LED (LED1)

When LED1 is ON (red), it indicates that the master reset is active. The reset LED is controlled by the Analog Devices ADM6384 supervisory reset circuit. A master reset is asserted by pressing SW1 which activates LED1 . For more information, see Reset Push Button (SW1).

## Power LED (LED2)

When LED2 is ON (green), it indicates that power is supplied to the 3V\_SLEEP domain. 3V\_SLEEP domain can be turned off for USB power-saving modes.

## Status LED (ZLED1)

Status LED ( ZLED1 ) provides the status of the debug agent.

- Green - Signifies the debug agent is powered, configured, and ready to invoke a CCES session.
- Magenta - Signifies the ICE is operating in JTAG mode. The LED blinks during USB activity between the host PC and the emulator.
- Cyan - Signifies the ICE is operating in SWD mode. The LED blinks during USB activity between the host PC and the emulator.

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-5.

Figure 2-5. Connector Locations

<!-- image -->

Connectors P2 , P3 , P5 , and P6 allow interfacing with Arduino Uno Rev 3.0 boards. Not installed by default, these connectors are 0.1" stackable headers that are available online.

Connectors P1 , P4 , and P9 are external connection points to processor signals that are not installed by default. See ADSP-BF706 EZ-KIT Mini Schematic for more details.

## USB Connector (P8)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| USB Micro-AB | Hirose | ZX62D-AB-5P8 |
| Mating Cable | Mating Cable | Mating Cable |
| USB Micro-B to Standard-A or Micro-A to Standard-A receptacle cable | Any |  |

## USB Connector (ZP1)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| USB Mini-B | DIGI-KEY | H11589CT-ND |
| Mating Cable | Mating Cable | Mating Cable |
| USB Mini-B to Standard-A cable | Any |  |

## Audio Connectors (J1-2)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 3.5 mm stereo jack | DIGI-KEY | CP1-3515SJGRTR-ND |
|  | Mating Connector |  |
| 3.5 mm cable, headphone cable | Any |  |

## Connectors

## A ADSP-BF706 EZ-KIT MINI BILL OF MATERIALS

The bill of materials corresponds to the ADSP-BF706 EZ-KIT Mini Schematic.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | ADP171AUJZ SOT95P280-5N | VR3 | ANALOG DEVICES | ADP171AUJZ-R7 |
| 2 | 2 | ADP7102ARDZ-3.3 SOIC127P600-9N | VR1,VR2 | ANALOG DEVICES | ADP7102ARDZ-3.3-R7 |
| 3 | 1 | ADM6384YKS29D1Z SC70_4 | U3 | ANALOG DEVICES | ADM6384YKS29D1Z |
| 4 | 1 | ADAU1761 QFN50P500X500-33N | U2 | ANALOG DEVICES | ADAU1761BCPZ-R7 |
| 5 | 1 | ADSP-BF706 QFN50P1200X1200-89N | U1 | ANALOG DEVICES | ADSP-BF706BCPZ-ENG |
| 6 | 5 | 10UF 6.3V 10% 0805 X5R | C31,C32,C36,C37, C40 | AVX | 08056D106KAT2A |
| 7 | 8 | 0.1UF 10V 10% 0402 X5R | C1,C6,C8-C10,C15, C17,C21 | AVX | 0402ZD104KAT2A |
| 8 | 13 | 0.01UF 16V 10% 0402 X7R | C11-C14,C18-C20, C22,C23,C26,C42, C43,C45 | AVX | 0402YC103KAT2A |
| 9 | 7 | 0.1UF 16V 10% 0603 X7R | C34,C35,C38,C39, C41,C44,C54 | AVX | 0603YC104KAT2A |
| 10 | 1 | 0.033UF 25V 10% 0603 X7R | C53 | AVX | 06033C333KAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 11 | 1 | 0.33UF 16V 10% 0603 X7R | C52 | AVX | 0603YC334KAT2A |
| 12 | 1 | IDC 4X1 IDC4X1 | P9 | BERG-FCI | 54101-T08-04LF |
| 13 | 1 | 12.288MHZ OSCL254P500X320 | U6 | DIGI-KEY | 535-10982-2-ND |
| 14 | 6 | 1UF 16V 10% 0603 X5R | C46-C51 | DIGI-KEY | 399-5090-2-ND |
| 15 | 2 | 1UF 16V 10% 0805 X7R | C25,C55 | DIGI-KEY | 399-1284-2-ND |
| 16 | 1 | GREEN LED_0603 | LED2 | DIGI-KEY | 475-1409-2-ND |
| 17 | 1 | USB-MICRO 5PIN HIROSE_ZX62D-AB-5P8 | P8 | DIGI-KEY | H11494CT-ND |
| 18 | 1 | RED LED_0603 | LED1 | DIGI-KEY | 475-2512-2-ND |
| 19 | 1 | YELLOW LED_0603 | LED0 | DIGI-KEY | 475-2558-1-ND |
| 20 | 1 | 15KV ESDA5V3SC6 SOT95P280X145-6N | D1 | DIGI-KEY | 497-6633-1-ND |
| 21 | 1 | MIC2025-1 SOIC8 | U7 | DIGI-KEY | 576-1057-ND |
| 22 | 1 | 25MHZ OSC013 | Y1 | DIGI-KEY | 535-9140-1-ND |
| 23 | 1 | 24MHZ OSC013 | Y2 | DIGI-KEY | 535-9138-2-ND |
| 24 | 1 | 74LCX125MX SOIC127P600-14N | U5 | DIGI-KEY | 74LCX125MXTR-ND |
| 25 | 2 | 3.5MM STEREO CON_SJ1-3515-SMT | J1,J2 | DIGI-KEY | CP1-3515SJGRTR-ND |
| 26 | 1 | 150UF 10V 10% D TANT-LOW-ESR | CT1 | DIGI-KEY | 478-3321-2-ND |
| 27 | 1 | 47.5K 1/10W 1% 0603 | R45 | DIGI-KEY | 311-47.5KHRTR-ND |
| 28 | 3 | 330.0 1/16W 1% 0402 | R47,R51,R52 | DIGI-KEY | 541-330LCT-ND |
| 29 | 9 | 100K 1/16W 5% 0402 | R17,R19-R21,R41, R42,R53,R60,R70 | DIGI-KEY | 541-100KJTR-ND |
| 30 | 1 | 76.8K 1/16W 1% 0402 | R71 | DIGI-KEY | 541-76.8KLCT-ND |

## ADSP-BF706 EZ-KIT Mini Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 31 | 3 | 10UF 6.3V 20% 0603 X5R | C7,C16,C24 | DIGI-KEY | 490-3896-2-ND |
| 32 | 2 | 100UF 16V 20% CAPAE660 ELEC | CT2,CT3 | DIGI-KEY | 565-2204-2-ND |
| 33 | 1 | 600 200MA 0603 | FER2 | DIGI-KEY | 490-1014-2-ND |
| 34 | 2 | IDC 6X1 IDC6X1 | P6,P7 | FCI | 90726-406HLF |
| 35 | 3 | IDC 2X1 IDC2X1 | P13-P15 | FCI | 90726-402HLF |
| 36 | 1 | IDC 6X2 IDC6X2 | P4 | FCI | 68737-412HLF |
| 37 | 1 | 600 500MA 1206 | FER1 | LAIRD TECH | HZ1206B601R-10 |
| 38 | 1 | VARISTOR V5.5MLA 30A 0603 | R1 | LITTLEFUSE | V5.5MLA0603 |
| 39 | 1 | PTC 0.5A 1206 | R57 | LITTLEFUSE | 1206L050-C |
| 40 | 4 | 18PF 50V 5% 0402 NP0 | C2-C5 | MURATA | GRM1555C1H180JZ01D |
| 41 | 1 | 15KV ESD7004 DFN50P250X100-10N | D2 | ON SEMI | ESD7004MUTAG |
| 42 | 1 | NCP380HSNA SOT95P280-6N | U10 | ON SEMI | NCP380HSNAJAAT1G |
| 43 | 2 | MOMENTARY SWT024 | SW1,SW2 | PANASONIC | EVQ-Q2K03W |
| 44 | 4 | 0 1/10W 5% 0402 | R12,R14,R15,R64 | PANASONIC | ERJ-2GE0R00X |
| 45 | 23 | 0 1/10W 5% 0402 | R2,R3,R6,R11,R13, R16,R18,R23,R25, R33-R37,R43,R44, R58,R59,R61,R62, R66,R67,R76 | PANASONIC | ERJ-2GE0R00X |
| 46 | 1 | 10UF 10V 10% 0805 X5R | C33 | PANASONIC | ECJ-2FB1A106K |
| 47 | 2 | 2.2K 1/10W 5% 0402 | R4,R5 | PANASONIC | ERJ-2GEJ222X |
| 48 | 2 | 2.0K 1/10W 1% 0402 | R24,R26 | PANASONIC | ERJ-2RKF2001X |
| 49 | 1 | 1K 1/4W 5% 0805 | R31 | PANASONIC | ERJ-P06J102V |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 50 | 1 | 120K 1/10W 1% 0402 | R54 | PANASONIC | ERJ-2RKF1203X |
| 51 | 1 | 3.01K 1/16W 1% 0402 | R69 | ROHM | MCR01MZPF3011 |
| 52 | 1 | IDC 3X1 IDC3X1_SMT | JP2 | SAMTEC | TSM-103-01-T-SV |
| 53 | 2 | 0.051 1/2W 1% 1206 | R9,R10 | SEI | CSF 1/2 0.05 1%R |
| 54 | 1 | SN74LVC1G08 SOT23-5 | U8 | TI | SN74LVC1G08DBVE |
| 55 | 1 | SI2333DS SOT23D | Q1 | VISHAY | SI2333DS-T1-E3 |
| 56 | 5 | 10K 1/16W 5% 0402 | R27,R29,R39,R63, R65 | VISHAY | CRCW040210K0FKED |
| 57 | 20 | 10K 1/16W 5% 0402 | R7,R8,R22,R28,R30, R40,R46,R48-R50, R55,R56,R68, R72-R75,R77-R79 | VISHAY | CRCW040210K0FKED |
| 58 | 1 | 33 1/16W 5% 0402 | R38 | VISHAY | CRCW040233R0JNEA |
| 59 | 1 | 1M 1/10W 5% 0603 | R32 | VISHAY | CRCW06031M00FNEA |
| 60 | 1 | 30A GSOT05 SOT23-3 | D3 | VISHAY | GSOT05-E3-08 |
| 61 | 1 | W25Q32 SO8W | U4 | WINBOND | W25Q32FVSSIG |

1

2

3

4

A

A

B

C

## Schematic ADSP-BF706 EZ-KIT-MINI

B

C

D

<!-- image -->

| Title | ADSP-BF706 EZ-KIT-MINI Title | ADSP-BF706 EZ-KIT-MINI Title | ADSP-BF706 EZ-KIT-MINI Title | ADSP-BF706 EZ-KIT-MINI Title |
| - | - | - | - | - |
| C Size | Board No. | A0586-2014 | A0586-2014 | Rev 1.1 |
| Date | 10/17/2014 | Sheet | of 1 | 5 |

D

1

2

3

4

1

2

3

4

EPPI0\_CLK

SPI2\_CLK

JTG\_TDO/SWO

SPI1\_CLK\_3P3V

SPI1\_MISO

SPI1\_MOSI\_3P3V

SPI1\_RDY

SPI1\_SS\_3P3V

TM0\_TMR0

TM0\_TMR1

SPT1\_BTDV/SPT1\_ATDV

SPT1\_ACLK

R59

0402

SPT1\_AFS

SPT1\_AD0

SPT1\_AD1

EPPI0\_FS1

EPPI0\_FS2

R11

0402

EPPI0\_FS3

EPPI0\_D07

EPPI0\_D06/SPT1\_BFS

EPPI0\_D05/SPT1\_BD0

EPPI0\_D04/SPT1\_BD1

EPPI0\_D03

EPPI0\_D02

EPPI0\_D01/TM0\_CLK

EPPI0\_D00

PB\_08

PB\_09

R16

0402

SPI2\_MISO

SPI2\_MOSI

SPI2\_D2

SPI2\_D3

SPI2\_SEL1

R62

0402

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

R2

0402

JTG\_TRST

A

0

A

0

0

0

SYS\_XTAL

SYS\_CLKIN

0

88

80

78

75

74

73

71

70

69

64

63

60

59

58

54

53

52

48

47

46

45

44

43

42

40

39

29

28

27

25

24

23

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

ADSP-BF706

TP7

U1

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

JTG\_TDO/SWO

JTG\_TRST

ADSP-BF706

56

57

21

20

79

65

68

32

31

34

37

35

33

38

85

84

86

83

87

TWI0\_SCL

TWI0\_SDA

SYS\_CLKOUT

SYS\_NMI

SYS\_RESOUT

SYS\_BMODE0

SYS\_BMODE1

19

18

12

77

15

66

67

B

PC\_00/UART1\_TX/SPT0\_AD1/EPPI0\_D15

PC\_01/UART1\_RX/SPT0\_BD1/EPPI0\_D14/SMC0\_A09/TM0\_ACI4

PC\_02/UART0\_RTS/CAN0\_RX/EPPI0\_D13/SMC0\_A10/TM0\_ACI5/SYS\_WAKE3

16

13

10

PC\_03/UART0\_CTS/CAN0\_TX/EPPI0\_D12/SMC0\_A11/TM0\_ACI0

9

8

PC\_04/SPT0\_BCLK/SPI0\_CLK/MSI0\_D1/SMC0\_A12/TM0\_ACLK0

7

PC\_05/SPT0\_AFS/TM0\_TMR3/MSI0\_CMD

6

PC\_06/SPT0\_BD0/SPI0\_MISO/MSI0\_D3

5

PC\_07/SPT0\_BFS/SPI0\_MOSI/MSI0\_D2/TM0\_ACI2

3

PC\_08/SPT0\_AD0/SPI0\_D2/MSI0\_D0

2

PC\_09/SPT0\_ACLK/SPI0\_D3/MSI0\_CLK/TM0\_ACLK2

1

PC\_10/SPT1\_BCLK/MSI0\_D4/SPI1\_SEL3/TM0\_ACLK1

3V\_SLEEP

R4

2.2K

0402

R3

0402

SYS\_NMI

SYS\_BMODE0

SYS\_BMODE1

R5

2.2K

0402

R6

0402

B

0

0

SYS\_CLKOUT

TWI0\_SCL

TWI0\_SDA

TP2

TP6

R61

0402

R58

0402

R76

0402

TP4

GP\_OUTPUT

GP\_INPUT\_3P3V

PUSH\_BUTTON

LED0

SPT0\_AFS

SPT0\_BD0

SPT0\_BFS

SPT0\_AD0

0

0

0

3V\_SLEEP

SPI1\_CLK

SPI1\_CLK\_3P3V

SPI1\_SS

SPI1\_SS\_3P3V

3V\_SLEEP

C45

0.01UF

0402

SPT0\_BCLK

SPT0\_ACLK

SPT1\_BCLK

U5

14

VCC

1 OE0

2

A0

3

O0

4

OE1

5

A1

6

13

OE2

12

A2

11

O2

OE3

10

9

A3

8

O3

GND

7

O1

74LCX125MX

DA\_5V

DA\_5V

SPI1\_MOSI

SPI1\_MOSI\_3P3V

GP\_INPUT

GP\_INPUT\_3P3V

JTG\_TMS/SWDIO

JTG\_TMS/SWDIO

JTG\_TCK/SWCLK

JTG\_TRST

JTG\_TDI

JTG\_TDO/SWO

DA\_TARGET\_RESET

DA\_PWR\_GOOD

DA\_PD

C

JTG\_TCK/SWCLK

JTG\_TRST

JTG\_TDI

JTG\_TDO/SWO

DA\_TARGET\_RESET

DA\_PWR\_GOOD

DA\_PD

DEBUG AGENT

GND

C

SYS\_HWRST

Title

Size

C

Date

"FAULT"

SYS\_FAULT

SYS\_NMI

P3

1

2

3

4

5

6

7

8

1

2

3

4

5

6

DNP

P6

DNP

Board No.

TP1

3V\_SLEEP

R7

R8

10K

10K

5V

TP13

0402

0402

Compatibility with Arduino Uno R3

SPI1\_CLK

IOREF

RESET

3.3V

5V

GND

GND

Vin

A0

A1

A2

A3

A4

A5

SPI1\_MISO

SPI1\_MOSI

R12

0402

R13

0402

R14

0402

R15

0402

External Connection Points

P4

EPPI0\_FS3

EPPI0\_D07

EPPI0\_FS1

EPPI0\_FS2

EPPI0\_D04/SPT1\_BD1

EPPI0\_CLK

TM0\_TMR1

TM0\_TMR0

SPT1\_BTDV/SPT1\_ATDV

SPT1\_ACLK

SPT1\_BCLK

SPT1\_AFS

SPT1\_AD0

SPT1\_AD1

TP9

TP10

ANALOG

DNP

TP11

EPPI0\_D00

EPPI0\_D02

EPPI0\_D01/TM0\_CLK

EPPI0\_D06/SPT1\_BFS

EPPI0\_D05/SPT1\_BD0

EPPI0\_D03

TWI0\_SCL

TWI0\_SDA

PB\_08

PB\_09

TP12

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

ADSP-BF706 EZ-KIT-MINI

Processor

A0586-2014

D

1

3

5

7

9

11

2

4

6

8

10

12

10/17/2014

SPI1\_SS

SPI1\_RDY

DNP

P1

1

2

3

4

5

6

7

8

D

GP\_INPUT

GP\_OUTPUT

Sheet

0

DNP

0

0

DNP

0

DNP

2

P9

1

2

3

4

DNP

P5

10

9

8

7

6

5

4

3

2

1

DNP

P2

8

7

6

5

4

3

2

1

DNP

of SCL

SDA

13

12

11

10

9

8

7

6

5

4

3

2

1

0

Rev

1.1

5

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

D

<!-- image -->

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

SPT0\_ACLK

SPT0\_BCLK

SPT0\_BFS

SPT0\_AFS

SPT0\_AD0

SPT0\_BD0

A

R34

0402

R35

0402

R36

0402

R37

0402

R44

0402

R33

0402

C30

22PF

0402

DNP

0

0

0

0

0

0

C27

22PF

0402

C28

22PF

0402

DNP

DNP

DAC\_SDATA

ADC\_SDATA

C29

680PF

0402

DNP

BCLK

LRCLK

B

D

C

<!-- image -->

<!-- image -->

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | ADSP-BF706 EZ-KIT-MINI Audio | ADSP-BF706 EZ-KIT-MINI Audio | ADSP-BF706 EZ-KIT-MINI Audio | ADSP-BF706 EZ-KIT-MINI Audio |
| - | - | - | - | - |
| C Size | Board No. | A0586-2014 | A0586-2014 |  |
| Date 10/17/2014 | Date 10/17/2014 |  | of 5 |  |

D

B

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

<!-- image -->

<!-- image -->

<!-- image -->

A

B

<!-- image -->

<!-- image -->

Power selection jumper

3V\_SLEEP

- 1&amp;2: Debug agent connector (ZP1) source of power
- 2&amp;3:BF706 USB connector (P8)  source of power
- 2&amp;3:Separate power sources, BF706 power from P8, and debug agent from ZP1 (requires 2 USB cables)

Add jumper to P13 when bus-powered device connected to P8.

<!-- image -->

ANALOG

DEVICES

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | ADSP-BF706 EZ-KIT-MINI Power | ADSP-BF706 EZ-KIT-MINI Power | ADSP-BF706 EZ-KIT-MINI Power | ADSP-BF706 EZ-KIT-MINI Power |
| - | - | - | - | - |
| C Size | Board No. | A0586-2014 | A0586-2014 | Rev 1.1 |
| Date 10/17/2014 | Date 10/17/2014 |  | of 5 | 5 |

D

B

<!-- image -->

R69

3.01K

0402

C

D

<!-- image -->

DA\_PD

C

1

2

3

4

## I INDEX

| A | E |  |
| - | - | - |
| ADSP-BF706 processor, x architecture, of this EZ-KIT Mini, 2-2 Arduino Uno R3, 1-9 audio codec, 1-8 | EngineerZone, xvi evaluation license, 1-7 example programs, 1-11 external connection points, |  |
| B bill of materials, A-1 board schematic (ADSP-BF706), B-1 |  |  |
| audio connectors (J1, J2), 2-9 | 1-9 |  |
| bulk decoupling for USB host mode (P13), 2-5 | G general-purpose I/O pins (GPIO), 2-6 GPIO LED (LED0), 2-6 GPIO push button (SW2), 2-3 I |  |
| jumper |  |  |
| C configuration, of this EZ-KIT Mini, 1-3 connectors | installation, of this EZ-KIT Mini, 1-3, 1-4 interfaces debug, 1-9 |  |
|  | USB, 1-8 |  |
| diagram of locations, 2-8 J1, J2 (audio), 2-9 | J jumpers bulk decoupling for USB host mode (P13), | P8 (USB), 2-9 |
| ZP1 (USB), 2-9 of this EZ-KIT Mini package, | 2-5 |  |
| contents, 1-2 | debug agent (ZJP1), 2-5 diagram of locations, |  |
| debug agent jumper (ZJP1), 2-5 | power (P14-15), 2-4 |  |
|  | 2-4 |  |
| D |  |  |
| interface, 1-9 |  |  |
|  | power selection (JP2), |  |
| default configuration, of this EZ-KIT |  |  |
|  | 2-5 |  |
| default jumper and switch settings, 1-3 |  |  |
| Mini, |  |  |
|  | 1-3 |  |
|  |  | design reference information, 1-12 |

## Index

```
L power-on-self test (POST), 1-10 S schematic, of ADSP-BF706 EZ-KIT Mini, B-1 SPI flash, 1-8 startup, of this EZ-KIT Mini, 1-4 status LED (ZLED1), 2-7 supported tools, xv system architecture, of this EZ-KIT Mini, 2-2 T technical support, xiv U USB connector (P8), 2-9 connector (ZP1), 2-9 interface, 1-8
```

```
LEDs diagram of locations, 2-6 LED0 (GPIO), 2-6 LED1 (reset), 2-7 LED2 (power), 2-7 ZLED1 (status), 2-7 license restrictions, 1-7 N notation conventions, xvi P package contents, 1-2 power architecture, 1-10 jumpers, listing, 2-4 jumpers (P14-15), 2-4 LED (LED2), 2-7 measurements, 1-11 selection jumper (JP2), 2-5 product overview, x push buttons, 2-3 SW1 (reset), 2-3 SW2 (GPIO), 2-3 R reset LED (LED1), 2-7 push button (SW1), 2-3
```