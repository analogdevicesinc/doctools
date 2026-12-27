<!-- lastmod 2025-09-05 -->
## WVGA/LCD EI3 Extender Board   Manual

an EZ-Extender ®  product

Revision 1.0, April 2012

Part Number

82-000254-01

<!-- image -->

Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Copyright Information

©2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, CrossCore, Blackfin, EZ-KIT Lite, EZ-Board, and EZ-Extender are registered trademarks of Analog Devices, Inc.

EngineerZone is a trademark of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The WVGA/LCD EI3 Extender Board is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The WVGA/LCD EI3 Extender Board is in the process of being certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the 'CE' mark.

The extender board contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview .......................................................................... | vii |
| - | - |
| Purpose of This Manual ............................................................... | viii |
| Intended Audience .......................................................................... | ix |
| Manual Contents ............................................................................ | ix |
| What's New in This Manual ............................................................. | x |
| Technical Support ............................................................................ | x |
| Supported Processors ....................................................................... | xi |
| Product Information ....................................................................... | xi |
| Analog Devices Web Site .......................................................... | xii |
| EngineerZone ........................................................................... | xii |
| Related Documents ....................................................................... | xiii |
| USING WVGA/LCD EI3 EXTENDER BOARD |  |
| Package Contents .......................................................................... | 1-2 |
| Supported Operating Systems ........................................................ | 1-2 |
| System Requirements .................................................................... | 1-3 |
| Extender Board Installation ........................................................... | 1-3 |
| LCD ............................................................................................. | 1-4 |

## Contents

| LCD Touch Controller (AD7879) | ................................................ 1-5 |
| - | - |
| Capacitive Touch Controller (AD7147) | ........................................ 1-5 |
| Digital Accelerometer (ADXL345) | ................................................ 1-6 |
| Expansion Interface III ................................................................. | 1-7 |
| Example Programs ........................................................................ | 1-7 |
| Board Design Database ................................................................. | 1-8 |
| WVGA/LCD EI3 EXTENDER BOARD HARDWARE REFERENCE |  |
| System Architecture ...................................................................... | 2-2 |
| Software-Controlled Switches (SoftConfig) | ................................... 2-3 |
| Overview of SoftConfig ........................................................... | 2-3 |
| Programming SoftConfig on the WVGA/LCD EI3 |  |
| Extender Board ....................................................................... | 2-7 |
| LCD SPI Chip Select ............................................................ | 2-13 |
| PPICLK_DIR Select ............................................................. | 2-13 |
| LCD Mode Select ................................................................ | 2-13 |
| AD7879 PENIRQ Signal ...................................................... | 2-13 |
| AD7879 SPI Chip Select ....................................................... | 2-14 |
| AD7147 Interrupt Signal ...................................................... | 2-14 |
| ADXL345 Interrupt Signals .................................................. | 2-14 |
| ADXL345 TWI/SPI Mode Select .......................................... | 2-14 |
| ADXL345 SPI Chip Select .................................................... | 2-15 |
| Connectors ................................................................................. | 2-16 |
| Expansion Interface III (EI3) Connectors (J1-2) .................... | 2-17 |

INDEX

## Contents

| Expansion Interface III (EI3) Connectors (P1-2) ................... | 2-17 |
| - | - |
| Power Connector (P4) ........................................................... | 2-17 |
| LCD Connector (P5) ............................................................. | 2-18 |
| Power LED (LED1) .................................................................... | 2-18 |
| WVGA/LCD EI3 EXTENDER BOARD BILL OF MATERIALS |  |
| WVGA/LCD EI3 EXTENDER BOARD SCHEMATIC |  |
| Title Page .................................................................................... | B-1 |
| EI3 Connectors/GPIO Extender ................................................... | B-2 |
| EI3 Unused Connectors ............................................................... | B-3 |
| Buffers/Clock/Pu ll-Ups ............................................................... | B-4 |
| Soft Config and Reset .................................................................. | B-5 |
| LCD Connector and Mode Switches ............................................. | B-6 |
| Accelerometer/Touch Screen/Cap Touch/Power ............................ | B-7 |
| TWI/SPI Flash ............................................................................. | B-8 |

## PREFACE

Thank you for purchasing the WVGA/LCD EI3 Extender Board, an EZ-Extender ®  for EZ-KIT Lite ® /EZ-Board ® evaluation systems with the Expansion Interface III (EI3).

The EZ-KIT Lite/EZ-Board and WVGA/LCD EI3 Extender Board are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) development environment.

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools/ .

## Product Overview

The WVGA/LCD EI3 Extender Board is a separately sold daughter board that plugs onto the IE3 of an EZ-KIT Lite/EZ-Board evaluation system. The extender board aids the design and prototyping phases of embedded processor-targeted applications.

The board extends the capabilities of the evaluation system by providing a connection between the parallel peripheral interface (PPI) of the processor and on-board 4.1 inch liquid crystal display (LCD). The serial peripheral interface (SPI) and two-wire interface (TWI) of the processor are used to communicate with the LCD, AD7879 touch screen controller, AD7147 capacitive touch controller, and ADXL345 digital accelerometer on the extender.

The product features:

- LCD with touch screen
- NEC NL8048HL11-01B 4.1 inch WVGA LCD with resistive touch
- 800 (horizontal) x 480 (vertical) landscape
- LCD backlight
- LCD touch screen controller
- Analog Devices AD7879 touch screen controller
- Capacitive touch controller
- Analog Devices AD7147 capacitive touch controller
- Four push buttons and one scroll wheel
- Digital accelerometer
- Analog Devices ADXL345 3-axis digital accelerometer
- Software-controlled switches for board configuration
- Expansion Interface III
- No power supply required: derives power from the EZ-KIT Lite/EZ-Board
- CE certified

## Purpose of This Manual

The WVGA/LCD EI3 Extender Board Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for run- ning your own code on the WVGA/LCD EI3 Extender Board. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts that describe your target architecture and hardware development tools.

Programmers who are unfamiliar with the CrossCore Embedded Studio programming environment or the mating evaluation board, should refer to the CCES online help or the manual describing the board (see 'Related Documents').

## Manual Contents

The manual consists of:

- Chapter 1, 'Using WVGA/LCD EI3 Extender Board' on page 1-1 Provides basic product information.
- Chapter 2, 'WVGA/LCD EI3 Extender Board Hardware Reference' on page 2-1.

Provides information about the product's hardware components.

- Appendix A, 'WVGA/LCD EI3 Extender Board Bill Of Materials' on page A-1
- Provides a list of hardware components used to manufacture the board.
- page B-1
- Appendix B, 'WVGA/LCD EI3 Extender Board Schematic' on Provides all of the circuits on the extender board.

## What's New in This Manual

This is the first revision of the WVGA/LCD EI3 Extender Board Manual .

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone TM : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- ·
- E-mail your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

[www.analog.com/adi-sales](http://www.analog.com/adi-sales)

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Processors

This extender board supports EZ-KIT Lite/EZ-Board evaluation systems with IE3.

## Product Information

Product information can be obtained from the Analog Devices Web site and CCES online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, MyAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. MyAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit MyAnalog.com to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| Processor Data Sheet | General functional description, pinout, and timing of the processor. |
| Processor Hardware Reference | Description of the internal processor architec- ture and all register functions. |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions. |

Table 2. Related CCES Publications

| Title | Description |
| - | - |
| ADSP-BF609 EZ-KIT Lite Evaluation System Manual | Description of the boards' interfaces and hard- ware components. |
| CrossCore Embedded Studio Licensing Guide | Description of the product's licensing options, installation, and activation. |
| CrossCore Embedded Studio Assembler and Pre- processor Manual | Description of the assembler functions and commands. |
| CrossCore Embedded Studio C/C++ Complier and Library Manual for Blackfin Processors | Description of the complier functions and com- mands for Blackfin processors. |
| CrossCore Embedded Studio Linker and Utilities Manual | Description of the linker functions and com- mands. |
| CrossCore Embedded Studio Loader and Utilities Manual | Description of the loader/splitter functions and commands. |

## Related Documents

## 1 USING WVGA/LCD EI3 EXTENDER BOARD

This chapter provides the setup procedure for the WVGA/LCD EI3 Extender Board and evaluation board and describes the interfaces the extender supports.

The information is presented in the following order.

- 'Package Contents' on page 1-2
- 'Supported Operating Systems' on page 1-2
- 'System Requirements' on page 1-3
- 'Extender Board Installation' on page 1-3
- 'LCD' on page 1-4
- 'LCD Touch Controller (AD7879)' on page 1-5
- 'Capacitive Touch Controller (AD7147)' on page 1-5
- 'Digital Accelerometer (ADXL345)' on page 1-6
- 'Expansion Interface III' on page 1-7
- 'Example Programs' on page 1-7
- 'Board Design Database' on page 1-8

For information about the CCES integrated development environment (IDE), refer to the online help.

## Package Contents

Your WVGA/LCD EI3 Extender Board package contains the following items.

- WVGA/LCD EI3 extender board
- A bag containing hardware for securing the extender board onto the EZ-KIT Lite/EZ-Board
- Release notes containing information about the product download

Contact the vendor where you purchased your extender board or contact Analog Devices, Inc. if any item is missing.

## Supported Operating Systems

CCES is supported on the following operating systems:

- Windows ®  XP Professional SP3 (32-bit only)
- Windows Vista ™  Business, Enterprise, or Ultimate SP2 (32-bit only)
- Windows 7 Professional, Enterprise, or Ultimate (32- and 64-bit)

-  Windows Vista and Windows 7 users may experience User Access Control (UAC) related errors if the software is installed into a pro- tected location, such as Program Files or Program Files (x86) . We recommend installing the software in a non-UAC-protected location.

## System Requirements

Verify that your PC has these minimum requirements for the CCES installation:

- 2 GHz single-core processor
- 1 GB RAM
- 8 GB available disk space
- One open USB port

<!-- image -->



A faster disk drive decreases the build time, especially for a large amount of source files .

## Extender Board Installation

Follow these instructions to ensure correct operation of the product hardware and software.

1. Attach the extender board to the EZ-KIT Lite/EZ-Board.

The J1 connector on the extender board can be connected to the P1A , P2A , or P3A connector on the EZ-KIT Lite/EZ-Board. Refer to the example program for a reference to the proper connector.

2. Use the provided hardware to secure the extender to the EZ-KIT Lite/EZ-Board.

Insert the screws through the top of the board and screw into the standoff on the bottom side of the board. Insert the plastic spacers between the bottom side of the EZ-KIT Lite/EZ-Board and to the top side of the extender.

3. Connect the EZ-KIT Lite/EZ-Board to a personal computer (PC) running CCES with the product BSP. Refer to the EZ-KIT Lite/EZ-Board manual for instructions.

## LCD

The WVGA/LCD EI3 Extender Board is shipped with a NEC 4.1 inch WVGA (800 x 480) liquid crystal display (LCD) with backlight. All of the LCD data, touch screen pins, and power pins connect to the display via a single connector ( P5 ). The 24-bit display connects to the processer via the processor's parallel peripheral interface (PPI).

The extender can be configured for 16-bit mode (RGB 565), 18-bit mode (RGB 666), or 24-bit mode (RGB 888) operation. The configuration is performed via a software switch (see 'LCD Mode Select' on page 2-13) and 'WVGA/LCD EI3 Extender Board Schematic' on page B-1).

The display also uses the serial peripheral interface (SPI) of the processor for register configurations.

The clock signal used for the LCD can be connected to the on-board oscillator or generated from the processor (see 'PPICLK\_DIR Select' on page 2-13 for more information).

The LCD backlight circuit is controlled via a GPIO signal on the AD7879 touch screen controller.

For more information about the LCD, go to the NEC Web site.

An example program demonstrating capabilities of the LCD is available by installing the WVGA/LCD EI3 Extender Board BSP.

## LCD Touch Controller (AD7879)

The WVGA/LCD EI3 Extender Board is equipped with an Analog Devices resistive touch controller (AD7879). The AD7879 controller is connected to the LCD touch screen via four pins (X+, X-, Y+, Y-). You can access the controller via the SPI of the processor. The controller generates an interrupt request for the processor whenever the user touches the LCD. The processor uses the SPI to read the appropriate registers on the controller.

An interrupt signal from the AD7879 controller is connected to a GPIO signal of the processor. The GPIO signal is configured via a software switch. The SPI is used for communications between the controller and processor; the SPI signals are configured via software as well. Refer to 'AD7879 PENIRQ Signal' and 'AD7879 SPI Chip Select' on page 2-14 for details.

For more information about the AD7879 touch controller, go to www.analog.com and search for AD7879 .

An example program demonstrating capabilities of the touch controller is available by installing the product BSP.

## Capacitive Touch Controller (AD7147)

The WVGA/LCD EI3 Extender Board is equipped with an Analog Devices CapTouch ®  programmable controller (AD7147) for applications implementing push buttons and scroll wheels. The four push button sensors and one scroll wheel are located on the top side of the extender's printed circuit board (PCB).

The AD7147 controller generates an interrupt request for the processor whenever a user touches the push button or the scroll wheel. The two-wire interface (TWI) is used for communications between the controller and processor. The push buttons and scroll wheel are copper pads on the PCB. Touch the respective button or traverse around the wheel with a finger to enable sensor pads and generate an interrupt request. An interrupt signal from the controller is connected to a GPIO signal on the processor. The GPIO signal is configured via a software switch. Refer to 'AD7147 Interrupt Signal' for more information.

For more information about the AD7147 capacitive touch controller, go to www.analog.com and search for AD7147 .

An example program demonstrating capabilities of the touch controller is available by installing the product BSP.

## Digital Accelerometer (ADXL345)

The WVGA/LCD EI3 Extender Board is equipped with an Analog Devices 3-axis accelerometer (ADXL345) with high -resolution (13-bit) measurement at up to +/- 16g. Digital output data is formatted as 16-bit twos complement and accessible through SPI or TWI.

Two interrupt signals from the ADXL345 accelerometer are connected to two GPIO signal of the processor. The GPIO signals are configured via a software switch (see 'ADXL345 Interrupt Signals'). The SPI port or the TWI port is used for communications between the controller and processor; see 'ADXL345 TWI/SPI Mode Select' for more information. The SPI signals are configured via software as described in 'ADXL345 SPI Chip Select'. Refer to 'WVGA/LCD EI3 Extender Board Schematic' on page B-1 for more information.

For more information about the ADXL345 accelerometer, go to www.analog.com and search for ADXl345 .

An example program demonstrating capabilities of the accelerometer is available by installing the product BSP.

## Expansion Interface III

The Expansion Interface III (EI3) allows an extender board to be used across various hardware platforms that have the same expansion interface connectors.

The EI3 implemented on the WVGA/LCD EI3 Extender Board contains the PPI, SPI, TWI and GPIO ports. These signals are used for the peripherals on the extender. Signals that are not used on the extender are passed through to two connectors on the bottom side of the board ( P1 and P2 ) and can be used for stacking another EI3 extender board. The connectors contain a majority of the processor's signals. For pinout information, go to 'WVGA/LCD EI3 Extender Board Schematic' on page B-1. The mechanical dimensions of the expansion connectors can be obtained by contacting 'Technical Support'.

For more information about extender boards, visit the Analog Devices Web site ( www.analog.com ).

Limits to current and interface speed must be taken into consideration when using the EI3. Current for the EI3 can be sourced from the EZ-KIT Lite/EZ-Board; therefore, the current should be limited to 200 mA for 5V and 300 mA for the 3.3V planes. If more current is required, then a separate power connector and a regulator must be designed on the daughter card. Additional circuitry can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## Example Programs

Example programs are included with the WVGA/LCD EI3 Extender Board BSP. Example programs demonstrate various capabilities of the product. The support package is installed on top of CrossCore Embedded Studio. Once installed, the example programs can be found in the &lt; install\_path &gt;\WVGA\_LCD\_EI3\_Extender\_Board-Rel X.X.X \WVGA\_LCD\_EI3 directory where X.X.X denotes the support package release number.

## Board Design Database

A .zip file containing all of the electronic information required for the design, layout, fabrication and assembly of the product is available for download from the Analog Devices board design database at:

[http://www.analog.com/en/processors-dsp/blackfin/processors/board-design-database/resources/index.html .](http://www.analog.com/en/processors-dsp/blackfin/processors/board-design-database/resources/index.html)

## 2 WVGA/LCD EI3 EXTENDER BOARD HARDWARE REFERENCE

This chapter describes the hardware design of the WVGA/LCD EI3 Extender Board.

The following topics are covered.

- 'System Architecture' on page 2-2 Describes the board's configuration and explains how the board components interface with the processor.
- 'Software-Controlled Switches (SoftConfig)' on page 2-3 List and describe signals routed through the software-controlled switches.
- 'Connectors' on page 2-16 Describes the on-board connectors.
- 'Power LED (LED1)' on page 2-18 Describes the on-board LED.

## System Architecture

A block diagram of the WVGA/LCD EI3 Extender Board is shown in Figure 2-1.

Figure 2-1. Block Diagram

<!-- image -->

## Software-Controlled Switches (SoftConfig)

On the WVGA/LCD EI3 Extender Board, all of the traditional mechanical switches and jumpers have been replaced by I 2 C software-controlled switches. Refer to any SoftConfig*.c file found in the installation directory of CCES for an example of how to set up the SoftConfig features of the product through software.

The SoftConfig section of this manual serves as a reference to any user that intends to modify an existing software example. If software provided by ADI is used, there should be little need to reference this section.

<!-- image -->

Care should be taken when changing SoftConfig settings not to create a conflict between interfaces. The same GPIO signal and SPICS should not be configured for more than one interface.

## Overview of SoftConfig

In order to further clarify the use of electronic single FET switches and multi-channel bus switches, an example of each is illustrated and compared to a traditional mechanical switching solution. This is a generic example. After the generic discussion, there is a detailed explanation of the SoftConfig interface specific to the extender board.

Figure 2-2 shows two individual FET switches (Pericom PI3A125CEX) with reference designators UA and UB . Net names ENABLE\_A and ENABLE\_B control UA and UB . In this example, the default FET switch enable settings are controlled by resistors RA and RB which pull the enable pin 1 of UA and UB to ground (low). In a real example, these enable signals are controlled by the Microchip IO expander. The default pull-down resistors connects the signals EXAMPLE\_SIGNAL\_A and EXAMPLE\_SIGNAL\_B and also connects signals EXAMPLE\_SIGNAL\_C and EXAMPLE\_SIGNAL\_D . To disconnect EXAMPLE\_SIGNAL\_A from EXAMPLE\_SIGNAL\_B , the Microchip IO expander is used to change ENABLE\_A to a logic 1 through software that interfaces with the Microchip. The same procedure for ENABLE\_B disconnects EXAMPLE\_SIGNAL\_C from EXAMPLE\_SIGNAL\_D .

Figure 2-2. Example of Individual FET Switches

<!-- image -->

Figure 2-3 shows the equivalent circuit to Figure 2-2 but utilizes mechanical switches that are in the same package. The default is shown by black boxes located closer to the ON label of the switches. In order to disconnect these switches, physically move the switch to the OFF position.

Figure 2-3. Example of Mechanical Switch Equivalent to Figure 2-2

<!-- image -->

Figure 2-4 shows a bus switch example, reference designator UC (Pericom PI3LVD512ZHE), selecting between lettered functionality and numbered functionality. The signals on the left side are multiplexed signals with naming convention letter\_number . The right side of the circuit shows the signals separated into letter and number, with the number on the lower group (eg. 0B1 ) and the letter on the upper group (eg. 0B2 ). The default setting is controlled by the signal CONTROL\_LETTER\_NUMBER which is pulled low. This selects the number signals on the right to be connected to the multiplexed signals on the left by default. In this example, the Microchip IO expander is not shown but controls the signal CONTROL\_LETTER\_NUMBER and allows the user to change the selection through software.

Figure 2-5 shows the equivalent circuit to Figure 2-4 but utilizes mechanical switches. Notice the default for reference designators SWC and SWD is illustrated by black boxes located closer to the ON label of the switches to enable the number signals by default. Note the default setting for reference designators SWE and SWF is OFF . In order to connect the letters instead of the numbers, the user physically changes all switches on SWC and SWD to the OFF position and all switches on SWE and SEF to the ON position.

## Software-Controlled Switches (SoftConfig)

Figure 2-4. Example of Bus Switch

<!-- image -->

## WVGA/LCD EI3 Extender Board Hardware Reference

Figure 2-5. Example of Mechanical Switch Equivalent to Figure 2-4

<!-- image -->

## Programming SoftConfig on the WVGA/LCD EI3 Extender Board

On the WVGA/LCD EI3 Extender Board, a single Xilinx XC2C256 complex programmable logic device (CPLD) controls individual and

## Software-Controlled Switches (SoftConfig)

electronic bus switches via TWI. The device has the following programming characteristics:

- There are seven programmable GPIO registers.
- Each GPIO register controls eight signals (software switches).
- By default, the GPIO signals function as input signals; therefore, all electronic switches are in the OFF state.

| GPIO Register | Register Address |
| - | - |
| GPIOA | 0x03 |
| GPIOB | 0x05 |
| GPIOC | 0x07 |
| GPIOD | 0x09 |
| GPIOE | 0x0b |
| GPIOF | 0x0d |
| GPIOG | 0x0f |

The signals must be programmed as output signals to override their default values. The following table shows the register addresses and values that must be written to them to program the signals as output signals.

| IODIR Register | IODIR Register Address | Value to be Written to Program Signals as Outputs |
| - | - | - |
| IODIRA | 0x02 | 0 |
| IODIRB | 0x04 | 0 |
| IODIRC | 0x06 | 0 |
| IODIRD | 0x08 | 0 |
| IODIRE | 0x0a | 0 |

| IODIR Register | IODIR Register Address | Value to be Written to Program Signals as Outputs |
| - | - | - |
| IODIRF | 0x0c | 0 |
| IODIRG | 0x0e | 0 |

Each of the examples in the BSP includes source files that program the soft switches, even if the default settings are being used. The README for each example identifies only the signals that are being changed from their default values. The code that programs the soft switches is located in the SoftConfig\_LCD.c file in each example.

Page 2 of 'WVGA/LCD EI3 Extender Board Schematic' on page B-1 shows how the GPIO expander is connected to the board's ICs.

U14-16 are 24-bit bus switches. The switches select how the LCD module is connected to the processor. You can select a 16-, 18-, or 24-bit interface.

U31-41 are 2-port bus switches. The switches select the GPIO signals to be used as interrupts and SPICS signals to connect to various IC on the extender.

The U44-45 switches select the interface to communicate with the accelerometer: SPI or TWI.

Table 2-1 through Table 2-6 show the output signals of the GPIO expander ( U10 ) with a TWI address of 0100 111 X , where X represents the read or write bit. The signals that control an individual FET have an entry

## Software-Controlled Switches (SoftConfig)

under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled.

Table 2-1. Output Signals of GPIO Expander (U10 Port A)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ~TOUCH_SCREEN_IRQ_GPIO0 | Touch screen interrupt | U41 | U19 | OFF |
| 1 | ~TOUCH_SCREEN_IRQ_GPIO1 | Touch screen interrupt | U41 | U19 | OFF |
| 2 | ~TOUCH_SCREEN_IRQ_GPIO2 | Touch screen interrupt | U41 | U19 | OFF |
| 3 | ~TOUCH_SCREEN_IRQ_GPIO3 | Touch screen interrupt | U41 | U19 | OFF |
| 4 | ~TOUCH_SCREEN_IRQ_GPIO4 | Touch screen interrupt | U4 0 | U19 | OFF |
| 5 | ~TOUCH_SCREEN_IRQ_GPIO5 | Touch screen interrupt | U4 0 | U19 | OFF |
| 6 | ~TOUCH_SCREEN_IRQ_GPIO6 | Touch screen interrupt | U4 0 | U19 | OFF |
| 7 | ~TOUCH_SCREEN_IRQ_GPIO7 | Touch screen interrupt | U4 0 | U19 | OFF |

Table 2-2. Output Signals of GPIO Expander (U10 Port B )

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ~CAP_TOUCH_INT_GPIO0 | Cap touch interrupt | U38 | U7 | OFF |
| 1 | ~CAP_TOUCH_INT_GPI01 | Cap touch interrupt | U38 | U7 | OFF |
| 2 | ~CAP_TOUCH_INT_GPIO2 | Cap touch interrupt | U38 | U7 | OFF |
| 3 | ~CAP_TOUCH_INT_GPIO3 | Cap touch interrupt | U38 | U7 | OFF |
| 4 | ~CAP_TOUCH_INT_GPIO4 | Cap touch interrupt | U37 | U7 | OFF |
| 5 | ~CAP_TOUCH_INT_GPIO5 | Cap touch interrupt | U37 | U7 | OFF |
| 6 | ~CAP_TOUCH_INT_GPIO6 | Cap touch interrupt | U37 | U7 | OFF |
| 7 | ~CAP_TOUCH_INT_GPIO7 | Cap touch interrupt | U37 | U7 | OFF |

## WVGA/LCD EI3 Extender Board Hardware Reference

Table 2-3. Output Signals of GPIO Expander (U10 Port C)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ~ADXL_INT1_GPIO0 | Accelerometer interrupt 1 | U33 | U27 | OFF |
| 1 | ~ADXL_INT1_GPIO1 | Accelerometer interrupt 1 | U33 | U27 | OFF |
| 2 | ~ADXL_INT1_GPIO2 | Accelerometer interrupt 1 | U33 | U27 | OFF |
| 3 | ~ADXL_INT1_GPIO3 | Accelerometer interrupt 1 | U33 | U27 | OFF |
| 4 | ~ADXL_INT1_GPIO4 | Accelerometer interrupt 1 | U34 | U27 | OFF |
| 5 | ~ADXL_INT1_GPIO5 | Accelerometer interrupt 1 | U34 | U27 | OFF |
| 6 | ~ADXL_INT1_GPIO6 | Accelerometer interrupt 1 | U34 | U27 | OFF |
| 7 | ~ADXL_INT1_GPIO7 | Accelerometer interrupt 1 | U34 | U27 | OFF |

Table 2-4. Output Signals of GPIO Expander (U10 Port D)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ~ADXL_INT1_GPIO0 | Accelerometer interrupt 2 | U35 | U27 | OFF |
| 1 | ~ADXL_INT1_GPIO1 | Accelerometer interrupt 2 | U35 | U27 | OFF |
| 2 | ~ADXL_INT1_GPIO2 | Accelerometer interrupt 2 | U35 | U27 | OFF |
| 3 | ~ADXL_INT1_GPIO3 | Accelerometer interrupt 2 | U35 | U27 | OFF |
| 4 | ~ADXL_INT1_GPIO4 | Accelerometer interrupt 2 | U36 | U27 | OFF |
| 5 | ~ADXL_INT1_GPIO5 | Accelerometer interrupt 2 | U36 | U27 | OFF |
| 6 | ~ADXL_INT1_GPIO6 | Accelerometer interrupt 2 | U36 | U27 | OFF |
| 7 | ~ADXL_INT1_GPIO7 | Accelerometer interrupt 2 | U36 | U27 | OFF |

## Software-Controlled Switches (SoftConfig)

Table 2-5. Output Signals of GPIO Expander (U10 Port E)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ~TOUCH_SCREEN_SPICS_ SPICSA | Touch screen SPI chip select | U39 | U19 | OFF |
| 1 | ~TOUCH_SCREEN_SPICS_ SPICSB | Touch screen SPI chip select | U39 | U19 | OFF |
| 2 | ~TOUCH_SCREEN_SPICS_ SPICSC | Touch screen SPI chip select | U39 | U19 | OFF |
| 3 | ~LCD_SPICS_SPICSA | LCD SPI chip select | U31 | LCD | OFF |
| 4 | ~LCD_SPICS_SPICSB | LCD SPI chip select | U31 | LCD | OFF |
| 5 | ~LCD_SPICS_SPICSC | LCD SPI chip select | U31 | LCD | OFF |
| 6 | Not Used |  |  |  |  |
| 7 | PPICLK_DIR | Selects if the PPI clock is an input or output on the extender | U1 | U8 | I nput |

Table 2-6. Output Signals of GPIO Expander (U10 Port F)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ~ADXL_SPICS_SPICSA | Accelerometer SPI chip select | U32 | U27 | OFF |
| 1 | ~ADXL_SPICS_SPICSB | Accelerometer SPI chip select | U32 | U27 | OFF |
| 2 | ~ADXL_SPICS_SPICSC | Accelerometer SPI chip select | U32 | U27 | OFF |
| 3 | ~ADXL_SPI_MODE | Enable SPI on accelerometer | U45 | U27 | OFF |
| 4 | ADXL_TWI_MODE | Enable TWI on accelerometer | U44 | U27 | OFF |
| 5 | ~24_BIT_LCD_MODE | 24-bit LCD mode | U16 | LCD | OFF |
| 6 | ~18_BIT_LCD_MODE | 18-bit LCD mode | U15 | LCD | OFF |
| 7 | ~16_BIT_LCD_MODE | 16-bit LCD mode | U14 | LCD | OFF |

## LCD SPI Chip Select

The LCD SPICS switch connects the chip select pin of the serial peripheral interconnect interface (SPI) of the LCD to one of three SPI select pins of the processor. U10 ports GPE3 , GPE4 , and GPE5 select the connection to the appropriate SPICS signal via the U31 bus switch.

## PPICLK\_DIR Select

The PPICLK\_DIR select switch determines whether the LCD clock is generated by an on -board oscillator or by the processor. By driving the PPICLK\_DIR signal ( U10 port GPE7 ) high, the on-board oscillator is enabled and driven to the LCD and processor via the U1 dual -supply bus transceiver. By driving the PPICLK\_DIR signal low, the on-board oscillator is disabled, and the clock from the processor is driven to the LCD via the U1 dual -supply bus transceiver.

## LCD Mode Select

The LCD mode select switch determines whether the interface to the processor's PPI is 16, 18, or 24 bits. In 16-bit mode, RGB565 is supported. In 18-bit mode, RGB666 is supported. In 24-bit mode, RGB888 is supported. The LCD mode is selected by driving low the 24\_BIT\_LCD\_MODE ( U10 port GPF5 ), 18\_BIT\_LCD\_MODE ( U10 port GPF6 ), or 16\_BIT\_LCD\_MODE ( U10 port GPF7 ) signal. Driving one of these signals low enables the appropriate bus switch ( U14-16 ).

## AD7879 PENIRQ Signal

The AD7879 PENIRQ switch connects the interrupt signal of the AD7879 touch screen controller to one of eight GPIO pins of the processor. U10 ports GPA0-7 select the connection to the appropriate GPIO signal via the U40 and U41 bus switches.

## AD7879 SPI Chip Select

The AD7879 SPICS connects the chip select pin of the SPI of the AD7879 touch screen controller to one of three SPI select pins of the processor. U10 ports GPE0 , GPE1 , and GPE2 are used to select the connection to the appropriate SPICS signal via the U39 bus switch.

## AD7147 Interrupt Signal

The AD7147 INT signal connects the interrupt signal of the AD7147 touch controller to one of eight GPIO pins of the processor. U10 ports GPB0-7 select the connection to the appropriate GPIO signal via the U37 and U38 bus switches.

## ADXL345 Interrupt Signals

The ADXL345 INT1 and INT2 connect the interrupt signals of the ADXL345 accelerometer to one of eight GPIO pins of the processor. U10 ports GPC0-7 and GPD0-7 select the connection to the appropriate GPIO signal via the U33-36 bus switch.

## ADXL345 TWI/SPI Mode Select

The ADXL345 TWI/SPI mode select pin configures the interface connected to the ADXL345 accelerometer. When the accelerometer's interface is configured for SPI, the appropriate SPICS must also be configured.

To configure the ADXL345 accelerometer for operating in SPI mode, the ~ADXL345\_SPI\_MODE signal ( U10 port GPF3 ) is driven low to enable the U45 bus switch.

To configure the ADXL345 accelerometer for operating in TWI mode, the ~ADXL345\_TWI\_MODE signal ( U10 port GPF4 ) is driven high to enable the U44 TWI switch.

## ADXL345 SPI Chip Select

The ADXL345 SPICS pin connects the chip select pin of the SPI of the ADXL345 accelerometer to one of three SPI select pins of the processor. U10 ports GPF0 , GPF1 , and GPF2 select the connection to the appropriate SPICS signal via the U32 bus switch.

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-6.

Figure 2-6. Connector Locations

<!-- image -->

## Expansion Interface III (EI3) Connectors (J1-2)

Two board-to-board connectors ( J1 and J2 ) provide signals from the SPI, TWI, UART, SPORT, and GPIO interfaces of the processor. The connectors are located on the top side of the board. For more information, see 'Expansion Interface III' on page 1-7.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | HIROSE | FX8-120S-SV(21) |
|  | Mating Connector |  |
| 120-pin, 0.6 mm | HIROSE | FX8-120P-SV1(91) |

## Expansion Interface III (EI3) Connectors (P1-2)

Two board-to-board connectors ( P1 and P2 ) provide signals from the SPI, TWI, UART, SPORT, and GPIO interfaces of the processor. The connectors are located on the bottom side of the board and used when stacking another board under the extender board. For more information, see 'Expansion Interface III' on page 1-7.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | HIROSE | FX8-120P-SV1(91) |
|  | Mating Connector |  |
| 120-pin, 0.6 mm | HIROSE | FX8-120S-SV(21) |

## Power Connector (P4)

By design, the extender board derives its power from the EZ-KIT Lite/EZ-Board. If the EZ-KIT Lite/EZ-Board is not able to supply enough power to the extender, an external power supply can be connected to the extender via P4 .

## Power LED (LED1)

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 0.65 mm power jack | CUI | 045-0883R |
| Mating Connector | Mating Connector | Mating Connector |
| 5.0VDC@3.6A power supply | GLOBETEK | GS-1750(R) |

## LCD Connector (P5)

The LCD connector ( P5 ) is used to connect the LCD to the extender board. The backlight power pins, four resistive touch pins, LCD SPI interface, data, sync, and clock pins of the LCD connect to P5 via a single flex cable.

## Power LED (LED1)

When the power LED ( LED1 ) lights solid (green), it indicates that the power is being supplied to the board properly.

## A WVGA/LCD EI3 EXTENDER BOARD BILL OF MATERIALS

The bill of materials corresponds to 'WVGA/LCD EI3 Extender Board Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 25MHZ OSC003 | U8 | EPSON | SG-8002CA MP |
| 2 | 2 | SN74AVCA16424 5 TVSOP48 | U5-U6 | TI | 74AVCA164245VRE4 |
| 3 | 1 | SN74LVC1G08 SOT23-5 | U18 | TI | SN74LVC1G08DBVR |
| 4 | 3 | SN74CB3Q16211 TSSOP56 | U14-U16 | DIGI-KEY | 296-17629-1-ND |
| 5 | 12 | PI3C3125 TSSOP14 | U31-U41,U45 | PERICOM | PI3C3125 |
| 6 | 1 | PCA9525 TSSOP8 | U44 | DIGI KEY | 568-6665-2-ND |
| 7 | 1 | SN74AVC2T245 QFN10 | U1 | DIGIKEY | 296-23684-1-ND |
| 8 | 1 | XC2C256 VQ100 | U10 | XILINX | XC2C256-7VQG100C |
| 9 | 1 | SN74CB3Q3125 TSSOP14 | U11 | DIGI-KEY | 296-16804-1-ND |
| 10 | 1 | AD7879 LFCSP_VQ16 | U19 | ANALOG DEVICES | AD7879ACPZ-500R7 |
| 11 | 1 | AD7147-1 LFCSP_VQ24 | U7 | ANALOG DEVICES | AD7147ACPZ-1500RL7 |
| 12 | 1 | ADP120-AUJZ18 R7 TSOT5 | VR3 | ANALOG DEVICES | ADP120-AUJZ18R7 |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 13 | 1 | ADP1715 MSOP8 | VR2 | ANALOG DEVICES | ADP1715ARMZ-3.3-R7 |
| 14 | 1 | ADP1613 MSOP8 | VR1 | ANALOG DEVICES | ADP1613ARMZ-R7 |
| 15 | 1 | ADXL345BCCZ LGA14 | U27 | ANALOG DEVICES | ADXL345BCCZ |
| 16 | 1 | ADP121-AUJZ30 TSOT5 | VR4 | ANALOG DEVICES | ADP121-AUJZ30R7 |
| 17 | 1 | PWR .65MM CON027 | P4 | DIGI-KEY | CP1-022PJCT-ND |
| 18 | 1 | 1A RESETABLE 1206 | F1 | RAYCHEM | NANOSMDC110F-2 |
| 19 | 2 | .6MM 120PIN HIROSE_FX8-120 P-SV1(91) | P1-P2 | HIROSE | FX8-120P-SV1(91) |
| 20 | 2 | .6MM 120PIN HIROSE_FX8-120 S-SV(21) | J1-J2 | HIROSE | FX8-120S-SV(21) |
| 21 | 1 | FPC 51PIN HIROSE_FH23-5 1S-0_3SHW(06) | P5 | HIROSE | FH23-51S-0.3SHW(06 |
| 22 | 1 | 0.1UF 50V 10% 0805 | C27 | AVX | 08055C104KAT |
| 23 | 1 | 600 100MHZ 200MA 0603 | FER1 | DIGI-KEY | 490-1014-2-ND |
| 24 | 7 | 10K 31MW 5% RNET8 | RN1-RN7 | CTS | 746X101103JP |
| 25 | 2 | 1UF 10V 10% 0805 | C28-C29 | AVX | 0805ZC105KAT2A |
| 26 | 2 | 10UF 6.3V 10% 0805 | C56,C68 | AVX | 08056D106KAT2A |

## WVGA/LCD EI3 Extender Board Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 27 | 2 | 0.1UF 10V 10% 0402 | C58-C59 | AVX | 0402ZD104KAT2A |
| 28 | 48 | 0.1UF 10V 10% 0402 | C1-C8,C13-C22, C25-C26,C33, C36,C39-C53, C55,C57,C60- C67,C70 | AVX | 0402ZD104KAT2A |
| 29 | 14 | 10K 1/16W 5% 0402 | R2,R6,R9-R10, R16,R23-R25, R29,R32,R37, R52-R54 | VISHAY | CRCW040210K0FKE |
| 30 | 20 | 10K 1/16W 5% 0402 | R1,R4,R19-R22, R26-R28,R30- R31,R43-R51 | VISHAY | CRCW040210K0FKE |
| 31 | 6 | 0 1/16W 5% 0402 | R34-R36,R38- R40 | PANASONIC | ERJ-2GE0R00X |
| 32 | 1 | 0 1/16W 5% 0402 | R5 | PANASONIC | ERJ-2GE0R00X |
| 33 | 1 | 33 1/16W 5% 0402 | R18 | VISHAY | CRCW040233R0JNE |
| 34 | 1 | 1A SK12 DO-214AA | D10 | DIODES INC | B120B-13-F |
| 35 | 2 | 0.1UF 16V 10% 0603 | C30,C32 | AVX | 0603YC104KAT2A |
| 36 | 1 | 4.7UF 25V 20% 0805 | C23 | AVX | 0805ZD475KAT2A |
| 37 | 1 | 10K 1/10W 5% 0603 | R14 | VISHAY | CRCW060310K0JNE |
| 38 | 3 | 10UF 10V 10% 0805 | C24,C34,C54 | PANASONIC | ECJ-2FB1A106K |
| 39 | 2 | 2.0K 1/16W 1% 0603 | R11,R15 | PANASONIC | ERJ-3EKF2001V |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 40 | 2 | 2.0K 1/16W 1% 0603 | R12,R17 | PANASONIC | ERJ-3EKF2001V |
| 41 | 2 | 1.1K 1/16W 1% 0402 | R55-R56 | PANASONIC | ERJ-2RKF1101X |
| 42 | 2 | 1.1K 1/16W 1% 0402 | R57-R58 | PANASONIC | ERJ-2RKF1101X |
| 43 | 1 | 430 1/16W 1% 0402 | R33 | DIGI-KEY | 311-430LRCT-ND |
| 44 | 1 | 47.0K 1/16W 1% 0402 | R8 | ROHM | MCR01MZPF4702 |
| 45 | 1 | 1UF 50V 10% 0603 | C31 | DIGI-KEY | 587-1257-2-ND |
| 46 | 1 | 15uH 20% IND015 | L1 | COILCRAFT | MSS4020-153ML |
| 47 | 3 | .5A B0540W SOD-123 | D7-D9 | DIODES INC | B0540W-7-F |
| 48 | 1 | .5A BZT52C33S SOD-323 | D11 | DIODES INC | BZT52C33S-7-F |
| 49 | 6 | 2.2UF 25V 10% 0805 | C9,C11-C12, C35,C37,C69 | DIGI KEY | 445-6860-2-ND |
| 50 | 3 | 1A MBR130LSFT1G SOD-123FL | D3-D5 | ON SEMI | MBR130LSFT1G |
| 51 | 1 | 30A GSOT03 SOT23-3 | D6 | VISHAY | GSOT03-GS08 |
| 52 | 1 | GREEN 0603 | LED1 | DIGI KEY | 475-1409-2-ND |
| 53 | 1 | 1UF 50V 10% 0805 | C38 | DIGI KEY | 490-4736-2-ND |

## WVGA/LCD EI3 Extender Board Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 54 | 1 | 100K 1/4W 20% TRIM_PVG3A104 C01R00 | R3 | DIGIKEY | 490-2645-1-ND |
| 55 | 1 | 43.2 1/10W 1% 0402 | R13 | PANASONIC | ERJ-2RKF43R2X |

1

2

3

4

A

A

B

D

C

## SCHEMATIC WVGA/LCD EI3 Extender Board

<!-- image -->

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

PWR\_IN

EI3\_PPICLK

EI3\_PPIFS2

EI3\_PPID0

EI3\_PPID2

EI3\_PPID4

EI3\_PPID6

EI3\_PPID8

EI3\_PPID10

EI3\_PPID12

EI3\_PPID14

EI3\_PPID16

EI3\_PPID18

EI3\_PPID20

EI3\_PPID22

SPORT0\_CLK

SPORT0\_FS

SPORT0\_TDV

SPORT0\_D0

SPORT0\_D1

SPORT\_INT

EI3\_SPICLK

EI3\_SPIMISO

EI3\_SPISEL1

EI3\_SPISELB

EI3\_EXP\_BOOT

EI3\_TWI\_A0

EI3\_SCL

EI3\_SDA

EI3\_GPIO0

EI3\_GPIO2

EI3\_GPIO4

EI3\_GPIO6

VIN

TMR\_A

TMR\_C

UART0\_RX

WAKE

RESET\_IN

CLKOUT

A

J1

94

PPI0\_CLK

95

PPI0\_FS2

101

PPI0\_D0

102

PPI0\_D2

103

PPI0\_D4

105

PPI0\_D6

106

PPI0\_D8

107

PPI0\_D10

108

PPI0\_D12

12

PPI0\_D14

111

PPI0\_D16

112

PPI0\_D18

113

PPI0\_D20

114

PPI0\_D22

99

PPI0\_INT

87

SPORT0\_CLK

89

SPORT0\_FS

29

SPORT0\_TDV

88

SPORT0\_D0

32

SPORT0\_D1

35

SPORT\_INT

82

SPI0\_CLK

83

SPI0\_MISO

33

SPI0\_D2

39

SPI0\_SEL1/SPI0\_SS*

37

SPI0\_SEL\_B

61

EXT\_BOOT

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

UART0\_RX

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

22

RSVD3

25

RSVD5

53

RSVD7

55

RSVD9

67

RSVD11

70

RSVD13

97

RSVD15

119

RSVD17

HIROSE\_FX8-120S-SV(21)

To Motherboard

A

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

50

SPI0\_RDY

84

SPI0\_MOSI

34

SPI0\_D3

85

SPI0\_SEL\_A

SPI0\_SEL\_C 38

42

SCL1*

41

SDA1*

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

UART0\_TX

64

SLEEP*

57

RESET\_OUT*

5

USB\_VCC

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

21

RSVD2

24

RSVD4

51

RSVD6

54

RSVD8

66

RSVD10

68

RSVD12

96

RSVD14

100

RSVD16

SCL1

SDA1

EI3\_PPIFS1

EI3\_PPID1

EI3\_PPID3

EI3\_PPID5

EI3\_PPID7

EI3\_PPID9

EI3\_PPID11

EI3\_PPID13

EI3\_PPID15

EI3\_PPID17

EI3\_PPID19

EI3\_PPID21

EI3\_PPID23

SPORT1\_CLK

SPORT1\_FS

SPORT1\_TDV

SPORT1\_D0

SPORT1\_D1

EI3\_SPIMOSI

EI3\_SPISELA

EI3\_SPISELC

EI3\_GPIO1

EI3\_GPIO3

EI3\_GPIO5

EI3\_GPIO7

TMR\_B

TMR\_D

UART0\_TX

SLEEP

EI3\_RESET

USB\_VCC

VIO

PWR\_IN

VIN

SPORT0\_CLK

SPORT0\_FS

SPORT0\_TDV

SPORT0\_D0

SPORT0\_D1

SPORT\_INT

EI3\_TWI\_A0

EI3\_SCL

EI3\_SDA

EI3\_GPIO0

EI3\_GPIO2

EI3\_GPIO4

EI3\_GPIO6

TMR\_A

TMR\_C

UART0\_RX

WAKE

RESET\_IN

CLKOUT

B

B

P1

94

PPI0\_CLK

95

PPI0\_FS2

101

PPI0\_D0

102

PPI0\_D2

103

PPI0\_D4

105

PPI0\_D6

106

PPI0\_D8

107

PPI0\_D10

108

PPI0\_D12

12

PPI0\_D14

111

PPI0\_D16

112

PPI0\_D18

113

PPI0\_D20

114

PPI0\_D22

99

PPI0\_INT

87

SPORT0\_CLK

89

SPORT0\_FS

29

SPORT0\_TDV

88

SPORT0\_D0

32

SPORT0\_D1

35

SPORT\_INT

82

SPI0\_CLK

83

SPI0\_MISO

33

39

37

61

56

SPI0\_D2

SPI0\_SEL1/SPI0\_SS*

SPI0\_SEL\_B

EXT\_BOOT

TWI0\_A0*

79

SCL0*

80

SDA0*

43

GPIO0

44

45

47

48

49

59

65

GPIO2

GPIO4

GPIO6

TMR\_A

TMR\_C

UART0\_RX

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

17

28

40

52

63

GND3

GND5

GND7

GND9

GND11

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

22

25

53

55

RSVD3

RSVD5

RSVD7

RSVD9

67

RSVD11

70

RSVD13

97

RSVD15

119

RSVD17

HIROSE\_FX8-120P-SV1(91)\_MH

To Daughterboard

27

PPI\_FS1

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

PPI0\_D15

110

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

50

SPI0\_RDY

84

SPI0\_MOSI

34

SPI0\_D3

85

SPI0\_SEL\_A

SPI0\_SEL\_C 38

42

SCL1*

41

SDA1*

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

UART0\_TX

64

SLEEP*

57

RESET\_OUT*

5

USB\_VCC

VIO

116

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

GND20

104

115

GND22

GND24

118

21

RSVD2

24

RSVD4

51

RSVD6

54

RSVD8

66

RSVD10

68

RSVD12

96

RSVD14

100

RSVD16

SPORT1\_CLK

SPORT1\_FS

SPORT1\_TDV

SPORT1\_D0

SPORT1\_D1

SCL1

SDA1

EI3\_GPIO1

EI3\_GPIO3

EI3\_GPIO5

EI3\_GPIO7

TMR\_B

TMR\_D

UART0\_TX

SLEEP

EI3\_RESET

USB\_VCC

VIO

3.3V

C2

0.1UF

0402

3.3V

R23

10K

0402

R26

10K

0402

DNP

1.8V

C65

0.1UF

0402

C1

0.1UF

0402

C

Only unused or shared signals are brought out to P1

to use for a stacking daughterboard

3.3V

R24

10K

0402

R30

10K

0402

DNP

C

R25

10K

0402

R31

10K

0402

DNP

C66

0.1UF

0402

C57

0.1UF

0402

R21

10K

0402

DNP

R19

10K

0402

DNP

3.3V

C67

0.1UF

0402

C63

0.1UF

0402

EI3\_SCL

EI3\_SDA

R22

10K

0402

DNP

R4

10K

0402

R27

10K

0402

DNP

R1

10K

0402

DNP

DNP

HW\_SW\_RESET

EI3\_GPIO0

EI3\_GPIO1

EI3\_GPIO2

EI3\_GPIO3

PWR\_IN

C64

0.1UF

0402

R40

0402

R28

10K

0402

DNP

R20

10K

0402

DNP

JP1

1

3

5

7

IDC4X2

DNP

TP1

TP2

Title

Size

C

Date

2

4

6

8

1.8V

0

5

26

57

20

38

51

88

98

23

22

97

D

TWI Address 0100 111x

x is the R/W bit. Read - 1, Write - 0

SoftConfig control signals

U10

VCCAUX

VCC\_1

VCC\_2

VCCIO\_1

VCCIO\_2

VCCIO\_3

VCCIO\_4

VCCIO\_5

SCL

SDA

A0

96

A1

95 A2

1

A3

2

3

4

99

48

47

45

83

A4

A5

A6

RESET

TCK

TMS

TDI

TDO

XC2C256

VQ100

ANALOG

93

GPA0

91

GPA1

90

GPA2

10

GPA3

11

GPA4

92

GPA5

12

GPA6

13

GPA7

8

GPB0

29

GPB1

30

GPB2

9

GPB3

34

GPB4

35

GPB5

36

GPB6

28

GPB7

24

GPC0

16

GPC1

17

GPC2

15

GPC3

14

GPC4

81

GPC5

80

GPC6

27

GPC7

19

GPD0

77

GPD1

18

GPD2

76

GPD3

37

GPD4

74

GPD5

82

GPD6

73

GPD7

32

GPE0

72

GPE1

71

GPE2

70

GPE3

33

GPE4

85

GPE5

86

GPE6

87

GPE7

78

GPF0

89

GPF1

68

GPF2

67

GPF3

66

GPF4

65

GPF5

79

GPF6

53

GPF7

GPG0

44

GPG1

GPG2

GPG3

GPG4

GPG5

GPG6

54

55

56

52

50

49

GPG7

46

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

WVGA/LCD EI3 Extender Board

EI3 Connectors/GPIO Extender

Board No.

A0254-2010

2/13/12

Sheet

2

D

TOUCH\_SCREEN\_IRQ\_GPIO0

TOUCH\_SCREEN\_IRQ\_GPIO1

TOUCH\_SCREEN\_IRQ\_GPIO2

TOUCH\_SCREEN\_IRQ\_GPIO3

TOUCH\_SCREEN\_IRQ\_GPIO4

TOUCH\_SCREEN\_IRQ\_GPIO5

TOUCH\_SCREEN\_IRQ\_GPIO6

TOUCH\_SCREEN\_IRQ\_GPIO7

CAP\_TOUCH\_INT\_GPIO0

CAP\_TOUCH\_INT\_GPIO1

CAP\_TOUCH\_INT\_GPIO2

CAP\_TOUCH\_INT\_GPIO3

CAP\_TOUCH\_INT\_GPIO4

CAP\_TOUCH\_INT\_GPIO5

CAP\_TOUCH\_INT\_GPIO6

CAP\_TOUCH\_INT\_GPIO7

ADXL\_INT1\_GPIO0

ADXL\_INT1\_GPIO1

ADXL\_INT1\_GPIO2

ADXL\_INT1\_GPIO3

ADXL\_INT1\_GPIO4

ADXL\_INT1\_GPIO5

ADXL\_INT1\_GPIO6

ADXL\_INT1\_GPIO7

ADXL\_INT2\_GPIO0

ADXL\_INT2\_GPIO1

ADXL\_INT2\_GPIO2

ADXL\_INT2\_GPIO3

ADXL\_INT2\_GPIO4

ADXL\_INT2\_GPIO5

ADXL\_INT2\_GPIO6

ADXL\_INT2\_GPIO7

TOUCH\_SCREEN\_SPICS\_SPICSA

TOUCH\_SCREEN\_SPICS\_SPICSB

TOUCH\_SCREEN\_SPICS\_SPICSC

LCD\_SPICS\_SPICSA

LCD\_SPICS\_SPICSB

LCD\_SPICS\_SPICSC

PPICLK\_DIR

ADXL\_SPICS\_SPICSA

ADXL\_SPICS\_SPICSB

ADXL\_SPICS\_SPICSC

ADXL\_SPI\_MODE

ADXL\_TWI\_MODE

24\_BIT\_LCD\_MODE

18\_BIT\_LCD\_MODE

16\_BIT\_LCD\_MODE

of Rev

1.0

8

1

2

3

4

1

2

3

4

PWR\_IN

A

VIN\_P2

A

PPI\_CLK\_J2

PPI\_FS2\_J2

PPI\_D0\_J2

PPI\_D2\_J2

PPI\_D4\_J2

PPI\_D6\_J2

PPI\_D8\_J2

PPI\_D10\_J2

PPI\_D12\_J2

PPI\_D14\_J2

PPI\_D16\_J2

PPI\_D18\_J2

PPI\_D20\_J2

PPI\_D22\_J2

PPI\_INT\_J2

SPORT0\_CLK\_J2

SPORT0\_FS\_J2

SPORT0\_TDV\_J2

SPORT0\_D0\_J2

SPORT0\_D1\_J2

SPORT\_INT\_J2

SPI0\_CLK\_J2

SPI0\_MISO\_J2

SPI0\_D2\_J2

SPI0\_SEL1/SPI0\_SS\_J2

SPI0\_SEL\_B\_J2

TWI\_A0\_J2

SCL0\_J2

SDA0\_J2

GPIO0\_J2

GPIO2\_J2

GPIO4\_J2

GPIO6\_J2

TMR\_A\_J2

TMR\_C\_J2

UART0\_RX\_J2

WAKE\_J2

RESET\_IN\_J2

CLKOUT\_J2

J2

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

HIROSE\_FX8-120S-SV(21)

To Motherboard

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

50

SPI0\_RDY

84

SPI0\_MOSI

34

SPI0\_D3

85

SPI0\_SEL\_A

SPI0\_SEL\_C 38

42

SCL1*

41

SDA1*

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

UART0\_TX

64

SLEEP*

57

RESET\_OUT*

5

USB\_VCC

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

21

RSVD2

24

RSVD4

51

RSVD6

54

RSVD8

66

RSVD10

68

RSVD12

96

RSVD14

100

RSVD16

PPI\_FS1\_J2

PPI\_FS3\_J2

PPI\_D1\_J2

PPI\_D3\_J2

PPI\_D5\_J2

PPI\_D7\_J2

PPI\_D9\_J2

PPI\_D11\_J2

PPI\_D13\_J2

PPI\_D15\_J2

PPI\_D17\_J2

PPI\_D19\_J2

PPI\_D21\_J2

PPI\_D23\_J2

SPORT1\_CLK\_J2

SPORT1\_FS\_J2

SPORT1\_TDV\_J2

SPORT1\_D0\_J2

SPORT1\_D1\_J2

SPI0\_RDY\_J2

SPI0\_MOSI\_J2

SPI0\_D3\_J2

SPI0\_SEL\_A\_J2

SPI0\_SEL\_C\_J2

SCL1\_J2

SDA1\_J2

GPIO1\_J2

GPIO3\_J2

GPIO5\_J2

GPIO7\_J2

TMR\_B\_J2

TMR\_D\_J2

UART0\_TX\_J2

SLEEP\_J2

RESET\_OUT\_J2

USB\_VCC

VIO

B

B

PWR\_IN

VIN\_P2

PPI\_CLK\_J2

PPI\_FS2\_J2

PPI\_D0\_J2

PPI\_D2\_J2

PPI\_D4\_J2

PPI\_D6\_J2

PPI\_D8\_J2

PPI\_D10\_J2

PPI\_D12\_J2

PPI\_D14\_J2

PPI\_D16\_J2

PPI\_D18\_J2

PPI\_D20\_J2

PPI\_D22\_J2

PPI\_INT\_J2

SPORT0\_CLK\_J2

SPORT0\_FS\_J2

SPORT0\_TDV\_J2

SPORT0\_D0\_J2

SPORT0\_D1\_J2

SPORT\_INT\_J2

SPI0\_CLK\_J2

SPI0\_MISO\_J2

SPI0\_D2\_J2

SPI0\_SEL1/SPI0\_SS\_J2

SPI0\_SEL\_B\_J2

TWI\_A0\_J2

SCL0\_J2

SDA0\_J2

GPIO0\_J2

GPIO2\_J2

GPIO4\_J2

GPIO6\_J2

TMR\_A\_J2

TMR\_C\_J2

UART0\_RX\_J2

WAKE\_J2

RESET\_IN\_J2

CLKOUT\_J2

P2

94

PPI0\_CLK

95

PPI0\_FS2

101

PPI0\_D0

102

PPI0\_D2

103

PPI0\_D4

105

PPI0\_D6

106

PPI0\_D8

107

PPI0\_D10

108

PPI0\_D12

12

PPI0\_D14

111

PPI0\_D16

112

PPI0\_D18

113

PPI0\_D20

114

PPI0\_D22

99

PPI0\_INT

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

98

GND19

109

GND21

117

GND23

2

RSVD1

22

25

53

55

67

RSVD3

RSVD5

RSVD7

RSVD9

RSVD11

70

RSVD13

97

RSVD15

119

RSVD17

HIROSE\_FX8-120P-SV1(91)\_MH

To Daughterboard

27

PPI\_FS1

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

SPORT1\_FS

SPORT1\_TDV

SPORT1\_D0

SPORT1\_D1

SPI0\_RDY

90

30

91

31

50

SPI0\_MOSI

84

34

SPI0\_D3

SPI0\_SEL\_A

85

SPI0\_SEL\_C 38

SCL1*

42

SDA1*

GPIO1

GPIO3

41

78

77

GPIO5

76

74

GPIO7*

TMR\_B

TMR\_D*

UART0\_TX

SLEEP*

RESET\_OUT*

73

72

62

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

21

RSVD4

RSVD6

RSVD8

RSVD10

RSVD12

RSVD14

RSVD16

24

51

54

66

68

96

100

C

PPI\_FS1\_J2

PPI\_FS3\_J2

PPI\_D1\_J2

PPI\_D3\_J2

PPI\_D5\_J2

PPI\_D7\_J2

PPI\_D9\_J2

PPI\_D11\_J2

PPI\_D13\_J2

PPI\_D15\_J2

PPI\_D17\_J2

PPI\_D19\_J2

PPI\_D21\_J2

PPI\_D23\_J2

SPORT1\_CLK\_J2

SPORT1\_FS\_J2

SPORT1\_TDV\_J2

SPORT1\_D0\_J2

SPORT1\_D1\_J2

SPI0\_RDY\_J2

SPI0\_MOSI\_J2

SPI0\_D3\_J2

SPI0\_SEL\_A\_J2

SPI0\_SEL\_C\_J2

SCL1\_J2

SDA1\_J2

GPIO1\_J2

GPIO3\_J2

GPIO5\_J2

GPIO7\_J2

TMR\_B\_J2

TMR\_D\_J2

UART0\_TX\_J2

SLEEP\_J2

RESET\_OUT\_J2

USB\_VCC

VIO

C

Title

Size

C

Date

D

The signals are passed from J2 to P2

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

WVGA/LCD EI3 Extender Board

EI3 Unused Connectors

Board No.

A0254-2010

2/13/12

Sheet

D

3

of Rev

1.0

8

1

2

3

4

1

2

3

4

EI3\_PPID0

EI3\_PPID1

EI3\_PPID2

EI3\_PPID3

EI3\_PPID4

EI3\_PPID5

EI3\_PPID6

EI3\_PPID7

EI3\_PPID8

EI3\_PPID9

EI3\_PPID10

EI3\_PPID11

EI3\_PPID12

EI3\_PPID13

EI3\_PPID14

EI3\_PPID15

EI3\_PPID16

EI3\_PPID17

EI3\_PPID18

EI3\_PPID19

EI3\_PPID20

EI3\_PPID21

EI3\_PPID22

EI3\_PPID23

EI3\_PPIFS2

EI3\_PPIFS1

EI3\_SPICLK

EI3\_SPIMOSI

EI3\_SPISELA

EI3\_SPISELB

EI3\_SPISELC

A

3.3V

A

U5

2

1B1

3

1B2

5

1B3

6

1B4

8

1B5

9

1B6

11

1B7

12

1B8

13

2B1

14

2B2

16

2B3

17

2B4

19

2B5

20

2B6

22

2B7

23

2B8

1

1DIR

24

2DIR

48

25

7

18

1OE

2OE

VCCB\_1

1A1 47

1A2

46

1A3

1A4

1A5

1A6

1A7

1A8

2A1

2A2

2A3

2A4

2A5

2A6

2A7

2A8

VCCA\_1

44

43

41

40

38

37

36

35

33

32

30

29

27

26

31

VCCB\_2

VCCA\_2

42

SN74AVCA164245

TVSOP48

U6

2

1B1

3

1B2

5

1B3

6

1B4

8

1B5

9

1B6

11

1B7

12

1B8

13

2B1

14

2B2

16

2B3

17

2B4

19

2B5

20

2B6

22

2B7

23

2B8

1

1DIR

24

2DIR

48

1OE

25

7

18

2OE

VCCB\_1

1A1 47

1A2

46

1A3

1A4

1A5

1A6

1A7

1A8

2A1

2A2

2A3

2A4

2A5

2A6

2A7

2A8

VCCA\_1

44

43

41

40

38

37

36

35

33

32

30

29

27

26

31

VCCB\_2

VCCA\_2

42

SN74AVCA164245

TVSOP48

PPID0

PPID1

PPID2

PPID3

PPID4

PPID5

PPID6

PPID7

PPID8

PPID9

PPID10

PPID11

PPID12

PPID13

PPID14

PPID15

PPID16

PPID17

PPID18

PPID19

PPID20

PPID21

PPID22

PPID23

PPIFS2

PPIFS1

SPICLK

SPIMOSI

SPISELA

SPISELB

SPISELC

3.3V

C44

0.1UF

0402

3.3V

C39

0.1UF

0402

C45

0.1UF

0402

C41

0.1UF

0402

C46

0.1UF

0402

C42

0.1UF

0402

EI3\_PPICLK

B

C43

0.1UF

0402

C40

0.1UF

0402

B

R39

0

0402

3.3V

3.3V

C10

27PF

0402

DNP

PPICLK\_DIR

C62

0.1UF

0402

6

VCCB

5

B1

4

B2

2

U1

VCCA

7

A1 8

A2

9

1DIR

10

OE

2DIR

1

SN74AVC2T245

QFN10

3.3V

4

VDD

GND

25MHZ

2

OSC003

1

U8

OE

OUT

3

R18

33

0402

R37

10K

0402

3.3V

C14

0.1UF

0402

C

TOUCH\_SCREEN\_IRQ\_GPIO0

TOUCH\_SCREEN\_IRQ\_GPIO1

TOUCH\_SCREEN\_IRQ\_GPIO2

TOUCH\_SCREEN\_IRQ\_GPIO3

TOUCH\_SCREEN\_IRQ\_GPIO4

TOUCH\_SCREEN\_IRQ\_GPIO5

TOUCH\_SCREEN\_IRQ\_GPIO6

TOUCH\_SCREEN\_IRQ\_GPIO7

CAP\_TOUCH\_INT\_GPIO0

CAP\_TOUCH\_INT\_GPIO1

CAP\_TOUCH\_INT\_GPIO2

CAP\_TOUCH\_INT\_GPIO3

CAP\_TOUCH\_INT\_GPIO4

CAP\_TOUCH\_INT\_GPIO5

CAP\_TOUCH\_INT\_GPIO6

CAP\_TOUCH\_INT\_GPIO7

ADXL\_INT1\_GPIO0

ADXL\_INT1\_GPIO1

ADXL\_INT1\_GPIO2

ADXL\_INT1\_GPIO3

ADXL\_INT1\_GPIO4

ADXL\_INT1\_GPIO5

ADXL\_INT1\_GPIO6

ADXL\_INT1\_GPIO7

ADXL\_INT2\_GPIO0

ADXL\_INT2\_GPIO1

ADXL\_INT2\_GPIO2

ADXL\_INT2\_GPIO3

ADXL\_INT2\_GPIO4

ADXL\_INT2\_GPIO5

ADXL\_INT2\_GPIO6

ADXL\_INT2\_GPIO7

PPICLK

PPICLK\_DIR

C13

0.1UF

0402

C

RN2

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

RN1

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

RN4

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

RN5

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

Title

Size

C

Date

5

COM1

10

COM2

5

COM1

10

COM2

5

COM1

10

COM2

5

COM1

10

COM2

3.3V

TOUCH\_SCREEN\_SPICS\_SPICSA

TOUCH\_SCREEN\_SPICS\_SPICSB

TOUCH\_SCREEN\_SPICS\_SPICSC

TOUCH\_SCREEN\_SPICS

LCD\_SPICS\_SPICSA

LCD\_SPICS\_SPICSB

LCD\_SPICS\_SPICSC

ADXL\_SPICS\_SPICSA

ADXL\_SPICS\_SPICSB

ADXL\_SPICS\_SPICSC

ADXL\_SPICS

CAP\_TOUCH\_INT

TOUCH\_SCREEN\_IRQ

ADXL\_INT1

ADXL\_INT2

24\_BIT\_LCD\_MODE

18\_BIT\_LCD\_MODE

16\_BIT\_LCD\_MODE

ADXL\_SPI\_MODE

LCD\_SPICS

ANALOG

RN3

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

RN6

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

RN7

1 R1

2

R2

3

4

6

7

8

9

R3

R4

R5

R6

R7

R8

10K

RNET8

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

WVGA/LCD EI3 Extender Board

Buffers/Clock/Pull-Ups

Board No.

A0254-2010

2/13/12

Sheet

D

D

COM1

5

COM2

10

5

COM1

10

COM2

COM1

5

COM2

10

4

3.3V

of Rev

1.0

8

1

2

3

4

1

2

3

4

TOUCH\_SCREEN\_IRQ\_GPIO0

EI3\_GPIO0

TOUCH\_SCREEN\_IRQ\_GPIO1

EI3\_GPIO1

TOUCH\_SCREEN\_IRQ\_GPIO2

EI3\_GPIO2

TOUCH\_SCREEN\_IRQ\_GPIO3

EI3\_GPIO3

TOUCH\_SCREEN\_IRQ\_GPIO4

EI3\_GPIO4

TOUCH\_SCREEN\_IRQ\_GPIO5

EI3\_GPIO5

TOUCH\_SCREEN\_IRQ\_GPIO6

EI3\_GPIO6

TOUCH\_SCREEN\_IRQ\_GPIO7

EI3\_GPIO7

CAP\_TOUCH\_INT\_GPIO0

CAP\_TOUCH\_INT\_GPIO1

CAP\_TOUCH\_INT\_GPIO2

CAP\_TOUCH\_INT\_GPIO3

CAP\_TOUCH\_INT\_GPIO4

CAP\_TOUCH\_INT\_GPIO5

CAP\_TOUCH\_INT\_GPIO6

CAP\_TOUCH\_INT\_GPIO7

ADXL\_INT1\_GPIO0

ADXL\_INT1\_GPIO1

ADXL\_INT1\_GPIO2

ADXL\_INT1\_GPIO3

ADXL\_INT1\_GPIO4

ADXL\_INT1\_GPIO5

ADXL\_INT1\_GPIO6

ADXL\_INT1\_GPIO7

ADXL\_INT2\_GPIO0

ADXL\_INT2\_GPIO1

ADXL\_INT2\_GPIO2

ADXL\_INT2\_GPIO3

ADXL\_INT2\_GPIO4

ADXL\_INT2\_GPIO5

ADXL\_INT2\_GPIO6

ADXL\_INT2\_GPIO7

A

A

U41

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U40

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U38

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U37

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U33

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U34

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U35

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U36

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

B3

3

6

8

11

3

6

8

11

3

6

8

11

3

6

8

11

3

6

8

11

3

6

8

11

3

6

8

11

3

6

8

11

TOUCH\_SCREEN\_IRQ

3.3V

C60

0.1UF

0402

CAP\_TOUCH\_INT

3.3V

C3

0.1UF

0402

C50

0.1UF

0402

C52

0.1UF

0402

ADXL\_INT1

3.3V

ADXL\_INT2

3.3V

C61

0.1UF

0402

C4

0.1UF

0402

C49

0.1UF

0402

C51

0.1UF

0402

B

B

TOUCH\_SCREEN\_SPICS\_SPICSA

SPISELA

TOUCH\_SCREEN\_SPICS\_SPICSB

SPISELB

TOUCH\_SCREEN\_SPICS\_SPICSC

SPISELC

LCD\_SPICS\_SPICSA

LCD\_SPICS\_SPICSB

LCD\_SPICS\_SPICSC

ADXL\_SPICS\_SPICSA

ADXL\_SPICS\_SPICSB

ADXL\_SPICS\_SPICSC

3.3V

R2

10K

0402

EI3\_RESET

SOFT\_RESET

R6

10K

0402

1

2

U18

4

SN74LVC1G08

SOT23-5

3.3V

R32

10K

0402

U39

1 OE0

2

A0

4

OE1

5

A1

10

OE2

9

A2

13

OE3

12

A3

PI3C3125

TSSOP14

U31

1 OE0

2

A0

4

OE1

5

A1

10

OE2

9

A2

13

OE3

12

A3

PI3C3125

TSSOP14

U32

1 OE0

2

A0

4

OE1

5

A1

10

OE2

9

A2

13

OE3

12

A3

PI3C3125

TSSOP14

3.3V

HW\_SW\_RESET

B0

B1

B2

B3

B0

B1

B2

B3

B0

B1

B2

3

6

8

11

3

6

8

11

3

6

8

B3

11

C

C5

0.1UF

0402

C

TOUCH\_SCREEN\_SPICS

LCD\_SPICS

ADXL\_SPICS

ADXL\_TWI\_MODE

EI3\_SDA

EI3\_SCL

C6

0.1UF

0402

3.3V

C7

0.1UF

0402

3.3V

C8

0.1UF

0402

C47

0.1UF

0402

ADXL\_SPI\_MODE

ADXL\_SPICS

SPICLK

SPIMOSI

3.3V

EI3\_SPIMISO

R58

R57

1.1K

0402

DNP

1.1K

0402

DNP

R29

10K

R54

10K

0402

0402

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

WVGA/LCD EI3 Extender Board

SoftConfig and Reset

Board No.

A0254-2010

2/13/12

Sheet

Title

Size

C

Date C48

0.1UF

0402

8

1

5

6

3

U45

1 OE0

2

A0

4

5

10

9

13

12

OE1

A1

OE2

A2

OE3

A3

PI3C3125

TSSOP14

U44

VCC

ENABLE

DIR

SDA\_IN

SCL\_IN

PCA9525

TSSOP8

3

B0

6

B1

8

B2

11

B3

GND 4

7

SDA\_OUT

2

SCL\_OUT

D

D

R53

10K

0402

3.3V

R52

10K

0402

3.3V

R55

ADXL\_CS

ADXL\_SCL\_SCLK

ADXL\_SDA\_SDI

ADXL\_SDO

R56

1.1K

0402

1.1K

0402

Rev

1.0

8

5

of

1

2

3

4

1

2

3

4

PPID0

PPID1

PPID2

PPID3

PPID4

PPID5

PPID6

PPID7

PPID8

PPID9

PPID10

PPID11

PPID12

PPID13

PPID14

PPID15

16\_BIT\_LCD\_MODE

3.3V

C70

0.1UF

0402

A

A

PPIFS2

PPIFS1

PPICLK

2

3

4

5

6

7

9

10

11

12

13

14

56

15

16

18

20

21

22

23

24

25

26

27

28

55

U14

1A1

1A2

1A3

1A4

1A5

1A6

1A7

1A8

1A9

1A10

1A11

1A12

1OE

2A1

2A2

2A3

2A4

2A5

2A6

2A7

2A8

2A9

2A10

2A11

2A12

2OE

SN74CB3Q16211

GND2

19

3.3V

17

VCC

GND1

8

GND3

38

54

1B1

53

1B2

52

1B3

51

1B4

50

1B5

48

1B6

47

1B7

46

1B8

45

1B9

44

1B10

43

1B11

42

1B12

41

2B1

40

2B2

39

2B3

37

2B4

36

2B5

35

2B6

34

2B7

33

2B8

32

2B9

31

2B10

30

2B11

29

2B12

49 GND4

TSSOP56

16-Bit Mode

C71

C72

C73

27PF

0402

DNP

27PF

0402

DNP

U11

1 1OE

2

1A

4

5

10

9

13

12

2OE

2A

3OE

3A

4OE

4A

4B

SN74CB3Q3125

TSSOP14

27PF

0402

DNP

1B

3

2B

3B

6

8

11

B0

B1

B2

B3

B4

B5

B6

B7

G0

G1

G2

G3

G4

G5

G6

G7

R0

R1

R2

R3

R4

R5

R6

R7

3.3V

B0

B1

B2

B3

B4

B5

B6

B7

G0

G1

G2

G3

G4

G5

G6

G7

R0

R1

R2

R3

R4

R5

R6

R7

C15

0.1UF

0402

B

PPID0

PPID1

PPID2

PPID3

PPID4

PPID5

PPID6

PPID7

PPID8

PPID9

PPID10

PPID11

PPID12

PPID13

PPID14

PPID15

PPID16

PPID17

18\_BIT\_LCD\_MODE

P5

11

B0

12

B1

13

B2

14

B3

15

B4

16

B5

17

B6

18

B7

19

G0

20 G1

21

G2

22

G3

23

G4

24

G5

25

G6

26

G7

27

R0

28

R1

29

R2

30

R3

31

R4

32

R5

33

R6

34

R7

8

VSYNC

7

HSYNC

9

CLK

HIROSE\_FH23-51S-0\_3SHW(06)

FPC

B

LED1\_CATHODE

LED1\_ANODE

LED2\_CATHODE

LED2\_ANODE

XL

YD

XR

YU

RESET

CS

SCL

SI

VCOMIN

VCCIO

VCC1

VCC2

VCC3

GND1

GND2

GND3

GND4

GND5

GND6

U15

2

1A1

3

1A2

4

1A3

5

1A4

6

1A5

7

1A6

9

1A7

10

1A8

11

1A9

12

1A10

13

1A11

14

1A12

56

1OE

15

2A1

16

2A2

18

2A3

20

2A4

21

2A5

22

2A6

23

2A7

24

2A8

25

2A9

26

2A10

27

2A11

28

2A12

55

2OE

SN74CB3Q16211

GND2

19

3.3V

17

VCC

GND1

8

1B1

1B2

1B3

1B4

1B5

1B6

1B7

1B8

54

53

52

51

50

48

47

46

1B9

45

44

1B10

43

1B11

42

1B12

2B1

41

2B2

2B3

2B4

2B5

2B6

2B7

2B8

40

39

37

36

35

34

33

2B9

32

31

2B10

30

2B11

29

2B12

49 GND4

GND3

38

TSSOP56

18-Bit Mode

3.3V

3.0V

49

48

51

50

43

44

45

46

6

39

36

37

40

41

2

3

4

1

5

10

35

42

47

LED-

LED+

X\_MINUS

Y\_PLUS

X\_PLUS

Y\_MINUS

HW\_SW\_RESET

LCD\_SPICS

SPICLK

SPIMOSI

3.0V

C18

0.1UF

0402

C19

0.1UF

0402

3.3V

B0

B1

B2

B3

B4

B5

B6

B7

G0

G1

G2

G3

G4

G5

G6

G7

R0

R1

R2

R3

R4

R5

R6

R7

3.3V

C20

0.1UF

0402

C16

0.1UF

0402

R5

0

0402

DNP

C21

0.1UF

0402

C

C

PPID0

PPID1

PPID2

PPID3

PPID4

PPID5

PPID6

PPID7

PPID8

PPID9

PPID10

PPID11

PPID12

PPID13

PPID14

PPID15

PPID16

PPID17

PPID18

PPID19

PPID20

PPID21

PPID22

PPID23

24\_BIT\_LCD\_MODE

3.3V

R8

47.0K

0402

R3

100K

R7

100K

0402

DNP

U16

2

1A1

3

1A2

4

1A3

5

1A4

6

1A5

7

1A6

9

1A7

10

1A8

11

1A9

12

1A10

13

1A11

14

1A12

56

1OE

15

2A1

16

2A2

18

2A3

20

2A4

21

2A5

22

2A6

23

2A7

24

2A8

25

2A9

26

2A10

27

2A11

28

2A12

55

2OE

SN74CB3Q16211

GND2

19

3.3V

17

VCC

GND1

8

GND3

38

54

1B1

53

1B2

52

1B3

51

1B4

50

1B5

48

1B6

47

1B7

46

1B8

45

1B9

44

1B10

43

1B11

42

1B12

41

2B1

40

2B2

39

2B3

37

2B4

36

2B5

35

2B6

34

2B7

33

2B8

32

2B9

31

2B10

30

2B11

29

2B12

49 GND4

TSSOP56

24-Bit Mode

ANALOG

B0

B1

B2

B3

B4

B5

B6

B7

G0

G1

G2

G3

G4

G5

G6

G7

R0

R1

R2

R3

R4

R5

R6

R7

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

WVGA/LCD EI3 Extender Board

LCD Connector and Mode Switches

Board No.

A0254-2010

2/13/12

Sheet

6

Title

Size

C

Date

3.3V

D

C17

0.1UF

0402

D

of Rev

1.0

8

1

2

3

4

1

2

3

4

X\_PLUS

X\_MINUS

Y\_PLUS

Y\_MINUS

ADXL\_CS

ADXL\_SCL\_SCLK

ADXL\_SDA\_SDI

ADXL\_SDO

3.3V

LED1

GREEN

0603

R33

430

0402

LCDBACKLIGHT\_EN

R35

0402

R36

0402

R16

10K

0402

5V

A

3.3V

3.3V

C31

1UF

0603

A

U19

15 VCC

16

X+

4

1

5

7

17

X-

Y+

Y-

GND1

GND2

AD7879

LFCSP\_VQ16

FER1

600

0603

VDD\_ADXL

0

0

BACKLIGHT POWER

L1

15uH

IND015

C23

4.7UF

0805

6

CS

14

SCL

8

DIN

6

9

DOUT

AUX

13

12

PENIRQ

U27

VDD

1

VDDIO

7 CS

14

SCL/SCLK

13

12

2

4

5

SDA/SDI/SDIO

SDO/ALT\_ADD

GND1

GND2

GND3

ADXL345BCCZ

LGA14

TWI Address 0101 011x

x is the R/W bit. Read - 1, Write - 0

C38

1UF

0805

6

7

3

4

VR1

VIN

FREQ

EN

GND

ADP1613

MSOP8

R34

0402

INT1

INT2

8

9

SW

FB

5

2

SS

8

COMP 1

0

D9

B0540W

B0540W

SOD-123

R11

2.0K

0603

C32

0.1UF

0603

TOUCH\_SCREEN\_SPICS

SPICLK

SPIMOSI

EI3\_SPIMISO

LCDBACKLIGHT\_EN

TOUCH\_SCREEN\_IRQ

3.3V

ADXL\_INT1

ADXL\_INT2

C55

0.1UF

0402

D8

B0540W

B0540W

SOD-123

D7

B0540W

B0540W

SOD-123

C30

0.1UF

0603

VDD\_ADXL

C53

0.1UF

0402

R17

0603

DNP

R12

0603

DNP

C28

1UF

0805

C29

1UF

0805

3.3V

B

C33

0.1UF

0402

B

C54

10UF

0805

R15

2.0K

0603

C27

0.1UF

0805

C34

10UF

0805

D11

BZT52C33S

SOD-323

R14

10K

0603

W6

SCROLL\_WHEEL

MSC011

LED+

LED-

R13

43.2

0402

W4

PUSHBUTTON

MSC012

W3

PUSHBUTTON

MSC012

W2

PUSHBUTTON

MSC012

W1

PUSHBUTTON

MSC012

VIN

3

5V

CON027

P4

USB\_VCC

2

1

PWR\_IN

C

D5

MBR130LSFT1G

SOD-123FL

D4

MBR130LSFT1G

SOD-123FL

D3

MBR130LSFT1G

SOD-123FL

C

F1

1A

1206

C37

2.2UF

0805

5V

C36

0.1UF

0402

VR2

EN

IN

SS

ADP1715

MSOP8

TWI Address 0101 100x

x is the R/W bit. Read - 1, Write - 0

3.3V

U7

19 CIN0

20

CIN1

21

22

23

24

1

2

3

4

5

6

7

1

2

4

CIN2

CIN3

CIN4

CIN5

CIN6

CIN7

CIN8

CIN9

CIN10

CIN11

CIN12

AD7147-1

LFCSP\_VQ24

C11

2.2UF

0805

GND1

GND2

5

VCC

11

12

VDRIVE

INT

17

GPIO

18

15

SCLK

13

SDA

16

ADD1

14

ADD0

9

BIAS

8

AC\_SHIELD

10

GND1

25

GND2

VR4

1

INPUT

3 EN

OUT

GND3

6

7

8 GND4

Title

Size

C

Date

3

R38

0402

AC\_SHIELD

D10

SK12

0

W5

COPPER

1A

3.0V

5

OUTPUT

GND

2

ADP121-AUJZ30

TSOT5

C35

2.2UF

0805

DO-214AA

ANALOG

D6

GSOT03

R10

10K

0402

C68

10UF

0805

VR3

1

INPUT

3 EN

C12

2.2UF

SOT23-3

0805

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

WVGA/LCD EI3 Extender Board

Accelerometer/TouchScreen/Cap Touch/Power

Board No.

A0254-2010

2/13/12

Sheet

7

of Rev

1.0

8

OUTPUT

R9

10K

0402

C22

0.1UF

0402

5

GND

2

ADP120-AUJZ18R7

TSOT5

C9

2.2UF

0805

3.3V

3.3V

C25

0.1UF

0402

3.3V

D

CAP\_TOUCH\_INT

SOFT\_RESET

EI3\_SCL

EI3\_SDA

C26

0.1UF

0402

C24

10UF

0805

C56

10UF

0805

D

1.8V

C69

2.2UF

0805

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

C

These parts will be populated by internal people who want to use this board with the SDP.

<!-- image -->

B

<!-- image -->

<!-- image -->

D

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | WVGA/LCD EI3 Extender Board TWI/SPI Flash | WVGA/LCD EI3 Extender Board TWI/SPI Flash | WVGA/LCD EI3 Extender Board TWI/SPI Flash |
| - | - | - | - |
| C Size | Board No. |  | 1.0 Rev |
| Date | 2/13/12 | Sheet | 8 of |

C

1

2

3

4

## I INDEX

| A AD7147 interrupt signal, 2-14 AD7879 PENIRQ signal, 2-13 AD7879 SPI chip select, 2-14 ADXL345 interrupt signals, 2-14 ADXL345 SPI chip select, 2-15 ADXL345 TWI/SPI mode select, 2-14 architecture, of this Extender Board, 2-2 | E example programs, 1-7 expansion interface III (EI3), 1-7, 2-17 F FET switches, 2-3, 2-4 G |
| - | - |
|  | GPIO |
| B | expander (U10), 2-9 GPIO signals, 1-5, 2-9 |
| bill of materials, A-1 board design database, 1-8 board schematic (WVGA/LCD EI3 Extender | I |
| Board), B-1 bus switch example, 2-6 C capacitive touch controller, 1-5 | installation, of this Extender Board, 1-3 |
| connectors diagram of locations, 2-16 J1-2 (expansion), 2-17 P1-2 (expansion), 2-17 P4 (power), 2-17 P5 (LCD), 1-4, 2-18 contents, of this Extender Board package, 1-2 customer support, -x | L LCD backlight, 1-4 connector (P5), 1-4, 2-18 mode select switch, 2-13 SPI chip select switch, touch controller, 1-5 touch screen, 1-5 LED1 (power), 2-18 |
|  | 2-13 |
| D |  |
|  | M |
|  | mechanical switch equivalent, 2-5, |
|  | 2-7 |
| digital accelerometer, 1-6 |  |

## Index

| O operating systems, supported, 1-2 P package contents, 1-2 parallel peripheral interface (PPI), power connector (P4), 2-17 power LED (LED1), 2-18 PPICLK_DIR select switch, 2-13 PPICLK select, 1-4 | serial peripheral interface (SPI), 1-4, 1-6 SoftConfig (software-controlled switches) examples, 2-3 on the Extender Board, 2-9 overview, 2-3 programming, 2-7 SPICS signals, 2-9 supported operating systems, 1-2 system architecture, of this Extender Board, 2-2 system requirements, 1-3 T touch controller, 1-5 |
| - | - |
| 1-4 programmable controller, 1-5 S | touch controller (capacitive), 1-5 |
| schematic, of WVGA/LCD EI3 Extender Board, B-1 | two-wire interface (TWI), 1-5, 1-6, 2-8 |