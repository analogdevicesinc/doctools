<!-- lastmod 2025-09-05 -->
## Video Encoder EI3 Extender Board Manual

## an EZ-Extender ®  product

Revision 1.1, November 2012

Part Number 82-000252-01

<!-- image -->

Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Copyright Information

© 2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, Blackfin, CrossCore, EngineerZone, EZ-Board, EZ-Extender, EZ-KIT Lite, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The Video Encoder EI3 Extender Board is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Video Encoder EI3 Extender Board has been certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the ' CE ' mark.

The Video Encoder EI3 Extender Board has been appended to Analog Devices, Inc. EMC Technical File (EMC TF) referenced DSPTOOLS1 , issue 2 dated June 4, 2008 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA2.045 dated September 3, 2012.

N

Issued by: Technology International (Europe) Limited 56 Shrivenham Hundred Business Park  Shrivenham, Swindon, SN6 8TY, UK

The extender board contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->



## CONTENTS

## PREFACE

| Product Overview ......................................................................... | ix |
| - | - |
| Purpose of This Manual ................................................................. | x |
| Intended Audience ........................................................................ | xi |
| Manual Contents .......................................................................... | xi |
| What's New in This Manual ......................................................... | xii |
| Technical Support ........................................................................ | xii |
| Supported Products ..................................................................... | xiii |
| Product Information ................................................................... | xiii |
| Analog Devices Web Site ....................................................... | xiii |
| EngineerZone ......................................................................... | xiv |
| Related Documents ....................................................................... | xv |
| Notation Conventions ................................................................... | xv |
| USING VIDEO ENCODER EI3 EXTENDER BOARD |  |
| Package Contents .......................................................................... | 1-2 |
| Video Encoder EI3 Extender Board Installation ............................. | 1-2 |
| High Performance HDMI Transmitter (ADV7511) ........................ | 1-3 |
| Multi-Format Video Encoder (ADV7431) ..................................... | 1-4 |

## Contents

| Expansion Interface III | ................................................................. 1-5 |
| - | - |
| Example Programs ........................................................................ | 1-6 |
| Board Design Database | ................................................................. 1-7 |
| VIDEO ENCODER EI3 EXTENDER BOARD HARDWARE REFERENCE | VIDEO ENCODER EI3 EXTENDER BOARD HARDWARE REFERENCE |
| System Architecture ...................................................................... | 2-2 |
| Software-Controlled Switches (SoftConfig) | ................................... 2-3 |
| Overview of SoftConfig | ........................................................... 2-3 |
| Programming SoftConfig | ........................................................ 2-7 |
| Video Encoder Mode Select ................................................... | 2-10 |
| ADV7511_INT_GPIOx Signal ............................................. | 2-10 |
| 27MHZ_CLK_EN Signal ..................................................... | 2-10 |
| 74MHZ_CLK_EN Signal ..................................................... | 2-10 |
| SPORT_ENABLE Signal ...................................................... | 2-10 |
| Connectors ................................................................................. 2-11 | Connectors ................................................................................. 2-11 |
| Expansion III (EI3) Connectors (J4) ...................................... | 2-12 |
| S-Video Connector (J2) ........................................................ | 2-12 |
| Component Connector (J14) ................................................ | 2-13 |
| HDMI Connector (J5) .......................................................... | 2-13 |
| Composite Connector (J6) .................................................... | 2-14 |
| Power Connector (P1) ........................................................... | 2-14 |
| LEDs ......................................................................................... | 2-15 |
| HDMI Detect LED (LED1) .................................................. | 2-15 |
| Power LED (LED2) .............................................................. | 2-15 |

## VIDEO ENCODER EI3 EXTENDER BOARD BILL OF MATERIALS VIDEO ENCODER EI3 EXTENDER BOARD SCHEMATIC INDEX

## Contents

## PREFACE

Thank you for purchasing the Video Encoder EI3 Extender Board, an EZ-Extender ®  product for EZ-KIT Lite ® /EZ-Board ® evaluation systems with the expansion interface 3 (EI3).

The EZ-KIT Lite/EZ-Board and Video Encoder EI3 Extender Board are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) development environment.

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools .

## Product Overview

The Video Encoder EI3 Extender Board is a separately sold daughter board that plugs onto the expansion interface 3 (EI3) of an EZ-KIT Lite/EZ-Board evaluation system. The extender board aids the design and prototyping phases of embedded processor-targeted applications.

The board extends the capabilities of the evaluation system by providing a connection between the parallel peripheral interface (PPI) of the processor and the ADV7511 and ADV7341 video encoders. The SPORT is used for transmitting audio data. The two-wire interface (TWI) port of the processor is used to communicate to the video encoders and SoftConfig on the extender.



The following is a list of the Video Encoder EI3 Extender Board interfaces.

- Video interface
- ADV7511 - 225 MHz, high performance HDMI transmitter with ARC
- ADV7341- multi-format video encoder, six 12-bit noiseshaped video DACs
- Video connectors
- One HDMI
- One SVIDEO
- One component
- One composite
- No power supply required: derives power from the EZ-KIT Lite/EZ-Board
- CE certified
- Traditional mechanical switches and jumpers for changing the board's factory setup have been removed in favor of I 2 C-controlled software switches.

## Purpose of This Manual

The Video Encoder EI3 Extender Board Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the Video Encoder EI3 Extender Board. Finally, a schematic and a bill of materials are provided for reference.



## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture, instruction set, and C/C++ programming languages.

Programmers who are unfamiliar with Analog Devices processors can use this manual, but should supplement it with other texts that describe your target architecture and hardware development tools.

Programmers who are unfamiliar with the CrossCore Embedded Studio programming environment or the mating evaluation board, should refer to the CCES online help.

## Manual Contents

The manual consists of:

- Chapter 1, 'Using Video Encoder EI3 Extender Board' on page 1-1 

Provides basic board information.

- Chapter 2, 'Video Encoder EI3 Extender Board Hardware Reference' on page 2-1  Provides information about the product's hardware components.
- Appendix A, 'Video Encoder EI3 Extender Board Bill Of Materials' on page A-1  Provides a list of hardware components used to manufacture the extender board.
- Appendix B, 'Video Encoder EI3 Extender Board Schematic' on page B-1 

Provides all circuits on the extender board.

## What's New in This Manual

This is the second revision of the Video Encoder EI3 Extender Board Manual . It includes the updated regulatory compliance section and minor modifications based on the errata report against the first revision.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® :  http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support



- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ ® :

Choose Help &gt; Email Support . This creates an e-mail to  processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications
- to:  processor.support@analog.com or  processor.china@analog.com (Greater China support)
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)



- Contact your Analog Devices sales office or authorized distributor. Locate one at:  www.analog.com/adi-sales
- Send questions by mail to:  Processors and DSP Technical Support Analog Devices, Inc.  Three Technology Way  P.O. Box 9106  Norwood, MA 02062-9106 

USA

## Supported Products

This extender board supports EZ-KIT Lite/EZ-Board evaluation systems with the expansion interface 3.

## Product Information

Product information can be obtained from the Analog Devices Web site and the CCES online help system.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual





title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog.com is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog.com (found on the Analog Devices home page) to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.



## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| Processor Data Sheet | General functional description, pinout, and timing of the processor |
| Processor Hardware Reference | Description of the internal processor architecture and all register functions |
| Blackfin® Processor Programming Reference | Description of all allowed processor assembly instructions |

## Notation Conventions

Text conventions used in this manual are identified and described as follows. Additional conventions, which apply only to specific chapters, may appear throughout this document.

| Example | Description |
| - | - |
| Close command ( File menu) | Titles in reference sections indicate the location of an item within the CCES environment's menu system (for example, the Close command appears on the File menu). |
| {this &#124; that} | Alternative required items in syntax descriptions appear within curly brackets and separated by vertical bars; read the example as this or that . One or the other is required. |
| [this &#124; that] | Optional items in syntax descriptions appear within brackets and sepa- rated by vertical bars; read the example as an optional this or that . |
| [this,…] | Optional item lists in syntax descriptions appear within brackets delim- ited by commas and terminated with an ellipse; read the example as an optional comma-separated list of this . |



## Notation Conventions

<!-- image -->

<!-- image -->

<!-- image -->

| Example | Description |
| - | - |
| . SECTION | Commands, directives, keywords, and feature names are in text with letter gothic font. |
| filename | Non-keyword placeholders appear in text with italic style format. |
|  | Note: For correct operation, ...  A Note provides supplementary information on a related topic. In the online version of this book, the word Note appears instead of this symbol. |
|  | Caution: Incorrect device operation may result if ...  Caution: Device damage may result if ...  A Caution identifies conditions or inappropriate usage of the product that could lead to undesirable results or product damage. In the online version of this book, the word Caution appears instead of this symbol. |
|  | Warning: Injury to device users may result if ...  A Warning identifies conditions or inappropriate usage of the product that could lead to conditions that are potentially hazardous for the devices users. In the online version of this book, the word Warning appears instead of this symbol. |



## 1 USING VIDEO ENCODER EI3 EXTENDER BOARD

This chapter provides the setup procedure for the Video Encoder EI3 Extender Board and describes the interfaces the extender supports.

The information is presented in the following order.

- 'Package Contents' on page 1-2
- 'Video Encoder EI3 Extender Board Installation' on page 1-2
- 'High Performance HDMI Transmitter (ADV7511)' on page 1-3
- 'Multi-Format Video Encoder (ADV7431)' on page 1-4
- 'Expansion Interface III' on page 1-5
- 'Example Programs' on page 1-6
- 'Board Design Database' on page 1-7



## Package Contents

Your Video Encoder EI3 Extender Board package contains the following items.

- Video Encoder EI3 Extender Board
- A bag containing hardware for securing the extender board on the EZ-KIT Lite/EZ-Board
- Video cables - one HDMI and one component
- Release note containing information about the product download

Contact the vendor where you purchased your extender board or contact Analog Devices, Inc. if any item is missing.

## Video Encoder EI3 Extender Board Installation

Follow these instructions to ensure correct operation of the product hardware and software.

1. Attach the extender board to the EZ-KIT Lite/EZ-Board.

The J1 connector on the extender board can be connected to the P1A , P2A , or P3A connector on the EZ-KIT Lite/EZ-Board. Refer to the example program for a reference to the proper connector.

2. Use the provided hardware to secure the extender to the EZ-KIT Lite/EZ-Board. See Figure 1-1.



Figure 1-1. Assembled Board Diagram

<!-- image -->

3. Refer to the EZ-KIT Lite/EZ-Board manual for information on connecting to a personal computer (PC) and running CCES.

## High Performance HDMI Transmitter (ADV7511)

The ADV7511 is a 225 MHz high-definition multimedia interface (HDMI) transmitter, which is ideal for home entertainment products including DVD players/receivers, digital set top boxes, A/V receivers, gaming consoles and PCs.

The digital video interface contains an HDMI v1.4 and a DVI v1.0 compatible transmitter and supports all HDTV formats (including 1080p with 12-bit Deep Color). The ADV7511 supports the HDMI v1.4 spe-



cific features, HEAC (ARC), and 3D video. In addition, the ADV7511 supports x.v.Color, high bit rate audio and programmable AVI Info Frames features. With the inclusion of HDCP, the ADV7511 allows the secure transmission of protected content as specified by the HDCP v1.4 protocol.

The ADV7511 high-performance HDMI transmitter with ARC connects to the PPI, SPORT, TWI and GPIO of the processor. This device supports up to 1080p.

The ADV7511 can be configured to generate an interrupt based on various events. The TWI port is used for communication between the transmitter and processor. The PPI is used for transmitting video data. The SPORT is used for transmitting audio data. An interrupt signal from the transmitter is connected to a GPIO signal on the processor. The GPIO signal is configured via a software switch. Refer to 'Software-Controlled Switches (SoftConfig)' on page 2-3 for more information.

For more information about the ADV7511, go to www.analog.com and search for ADV7511.

An example program demonstrating capabilities of the ADV7511 is available by installing the Video Encoder EI3 Extender Board Support Package (BSP).

## Multi-Format Video Encoder (ADV7431)

The ADV7341 is a high speed, digital-to-analog video encoder. Six high speed, NSV, 3.3V, 12-bit video DACs provide support for composite (CVBS), S-Video (Y-C), and component (YPrPb/RGB) analog outputs in standard definition (SD), enhanced definition (ED), or high definition (HD) video formats.

The ADV7341 has a 30-bit pixel input port that can be configured in a variety of ways. SD video formats are supported over an SDR interface



and ED/HD video formats are supported over SDR and DDR interfaces. Pixel data can be supplied in either the YCrCb or RGB color space.

The part also supports embedded EAV/SAV timing codes, external video synchronization signals, and I 2 C communication protocol.

In addition, simultaneous SD and ED/HD input and output are supported. Full-drive DACs ensure that external output buffering is not required, while 216 MHz (SD and ED) and 297 MHz (HD) oversampling ensures that external output filtering is not required.

The ADV7341 multi-format video encoder connects to the PPI and TWI of the processor. This device supports up to 1080i/720p.

The TWI port is used for communications between the encoder and processor. The PPI is used for transmitting video data. Refer to 'Software-Controlled Switches (SoftConfig)' on page 2-3 for more information.

For more information about the ADV7341, go to www.analog.com and search for ADV7341.

An example program demonstrating capabilities of the ADV7341 is available by installing the Video Encoder EI3 Extender Board Support Package (BSP).

## Expansion Interface III

The Expansion Interface III (EI3) allows an extender board to be tested across various hardware platforms that have the same expansion interface connectors.

The EI3 implemented on the Video Encoder EI3 Expander Board contains the PPI, SPORT, TWI and GPIO ports. These signals are used for the peripherals on the extender. For pinout information, go to Appendix B, 'Video Encoder EI3 Extender Board Schematic'. The



## Example Programs

mechanical dimensions of the expansion connectors can be obtained by contacting 'Technical Support'.

The Video Encoder EI3 Extender Board supports interfacing with EZ-Boards which are operating at an IO voltage of 3.3V. Other IO voltages are not supported.

The Video Encoder EI3 Extender Board supports being powered from either the EZ-Board or through the on board 5V power connector ( P1 ).

For more information about other daughter boards, visit the Analog Devices Web site.

Limits to current and interface speed must be taken into consideration when using the EI3. Current for the EI3 can be sourced from the EZ-KIT Lite/EZ-Board; therefore, the current should be limited to 200 mA for 5V and 300 mA for the 3.3V planes. If more current is required, then a separate power connector and a regulator must be designed on the daughter card. Additional circuitry can add extra loading to signals, decreasing their maximum effective speed.

<!-- image -->

Analog Devices does not support and is not responsible for the effects of additional circuitry.

## Example Programs

Example programs are included with the Video Encoder EI3 Extender Board Support Package (BSP). Example programs demonstrate various capabilities of the product. The support package is installed on top of CrossCore Embedded Studio. Once installed, the example programs can be found in the following directory: 

&lt; install\_path &gt;\Video\_Encoder\_EI3\_Extender\_Board-Rel X.X.X \Video\_E ncoder\_EI3 , where X.X.X denotes the support package release number.



## Board Design Database

A .zip file containing all of the electronic information required for the design, layout, fabrication, and assembly of the product is available for download from the Analog Devices board design database at: 

[http://www.analog.com/en/processors-dsp/blackfin/processors/board-design-database/resources/index.html .](http://www.analog.com/en/processors-dsp/blackfin/processors/board-design-database/resources/index.html)





## 2 VIDEO ENCODER EI3 EXTENDER BOARD HARDWARE REFERENCE

This chapter describes the hardware design of the Video Encoder EI3 Extender Board.

The following topics are covered.

- 'System Architecture' on page 2-2  Describes the daughter board configuration and explains how the board components interface with the processor and EZ-KIT Lite.
- 'Software-Controlled Switches (SoftConfig)' on page 2-3 Lists and describes the software-controlled switches.



- 'Connectors' on page 2-11  Shows the locations and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.
- 'LEDs' on page 2-15  Describes the on-board LEDs.



## System Architecture

A block diagram of the Video Encoder EI3 Extender Board is shown in Figure 2-1.

Figure 2-1. Video Encoder EI3 Extender Board Block Diagram

<!-- image -->



## Software-Controlled Switches (SoftConfig)

On the Video Encoder EI3 Extender Board, all of the traditional mechanical switches/jumpers have been replaced by I 2 C software-controlled switches. Refer to any SoftConfig*.c file found in the installation directory of CCES for an example of how to set up the SoftConfig feature of the product through software.

The SoftConfig section of this manual serves as a reference to any user that intends to modify an existing software example. If software provided by ADI is used, there should be little need to reference this section.

<!-- image -->

Care should be taken when changing SoftConfig settings not to create a conflict with interfaces. The same GPIO signal and SPICS should not be configured for more than one interface.

## Overview of SoftConfig

In order to further clarify the use of electronic single FET switches and multi-channel bus switches, an example of each is illustrated and compared to a traditional mechanical switching solution. This is a generic example. After this generic discussion there is a detailed explanation of the SoftConfig interface specific to the extender.

Figure 2-2 shows two individual FET switches (Pericom PI3A125CEX) with reference designators UA and UB . Net names ENABLE\_A and ENABLE\_B control UA and UB . The default FET switch enable settings in this example are controlled by resistors RA and RB which pull the enable pin 1 of UA and UB to ground (low). In a real example, these enable signals are controlled by the Microchip IO expander. The default pull-down resistors connect the signals EXAMPLE\_SIGNAL\_A and EXAMPLE\_SIGNAL\_B and also connect signals EXAMPLE\_SIGNAL\_C and EXAMPLE\_SIGNAL\_D . To disconnect EXAMPLE\_SIGNAL\_A from EXAMPLE\_SIGNAL\_B , the Microchip IO expander is



used to change ENABLE\_A to a logic 1 through software that interfaces with the Microchip. The same procedure for ENABLE\_B would disconnect EXAMPLE\_SIGNAL\_C from EXAMPLE\_SIGNAL\_D .

Figure 2-2. Example of Individual FET Switches

<!-- image -->

Figure 2-3 shows the equivalent circuit to Figure 2-2 but utilizes mechanical switches that are in the same package. The default is shown by black boxes located closer to the ON label of the switches. In order to disconnect these switches, physically move the switch to the OFF position.

Figure 2-3. Example of Mechanical Switch Equivalent to Figure 2-2

<!-- image -->



Figure 2-4 shows a bus switch example, reference designator UC (Pericom PI3LVD512ZHE), selecting between lettered functionality and numbered functionality. The signals on the left side are multiplexed signals with naming convention letter\_number .

Figure 2-4. Example of Bus Switch

<!-- image -->

The right side of the circuit shows the signals separated into letter and number, with the number on the lower group (eg. 0B1 ) and the letter on the upper group (eg. 0B2 ). The default setting is controlled by the signal CONTROL\_LETTER\_NUMBER which is pulled low. This selects the number signals on the right to be connected to the multiplexed signals on the left by



default. In this example, the Microchip IO expander is not shown but controls the signal CONTROL\_LETTER\_NUMBER and allows the user to change the selection through software.

Figure 2-5 shows the equivalent circuit to Figure 2-4 but utilizes mechanical switches. Notice the default for reference designators SWC and SWD is illustrated by black boxes located closer to the ON label of the switches to enable the number signals by default. Note the default setting for reference designators SWE and SWF is OFF . In order to connect the letters instead of the numbers, the user physically changes all switches on SWC and SWD to the OFF position and all switches on SWE and SEF to the ON position.

Figure 2-5. Example of Mechanical Switch Equivalent to Figure 2-4

<!-- image -->



## Programming SoftConfig

On the Video Encoder EI3 Extender Board, a single Microchip MCP23017 device controls individual and electronic bus switches via TWI. The device has the following programming characteristics:

- There are two programmable GPIO registers.
- Each GPIO register controls eight signals (software switches).
- By default, the GPIO signals function as input signals; therefore, all electronic switches are in the OFF state.

| GPIO Register | Register Address |
| - | - |
| GPIOA | 0x12 |
| GPIOB | 0x13 |

The signals must be programmed as output signals to override their default values. The following table shows the Microchip register addresses and values that must be written to them to program the signals as output signals.

| IODIR Register | IODIR Register Address | Value to be Written to Program Signals as Outputs |
| - | - | - |
| IODIRA | 0x00 | 0 |
| IODIRB | 0x01 | 0 |



Each example in Cross Core Embedded Studio includes source files that program the soft switches, even if the default settings are being used. The README for each example identifies only the signals that are being changed from their default values. The code that programs the soft switches is located in two files:

- SoftConfig\_Encoder.c for configuring the extender board
- SoftConfig\_ xxx .c for configuring the EZ-KIT Lite/EZ-Board; xxx identifies the EZ-KIT Lite/EZ-Board file in each example.



Page 2 of Appendix B, 'Video Encoder EI3 Extender Board Schematic' shows how the GPIO signals are connected to the board's ICs.

U13 and U10-U13 are 24-bit bus switches. They are used to select how the transmitter/encoder is connected to the processor. You can select an 8-bit, 16-bit, or 24-bit interface.

U8-U9 are 2-port bus switches. They are used for selecting which GPIO signals to use as the interrupt.

U18 is an 8-port bus switch. It is used to connect/disconnect the SPORT to the ADV7511.

Table 2-1 and Table 2-2 show the output signals of the GPIO expander ( U10 ) with a TWI address of 0100 101 X , where X represents the read or write bit. The signals that control an individual FET have an entry under the FET column. The Component Connected column shows the board IC that is connected if the FET is enabled.



## Video Encoder EI3 Extender Board Hardware Reference

Table 2-1. Output Signals of GPIO Expander (U19 Port A)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | 24_BIT_ADV7511 | 24-bit video mode | U10 | U14 | Off |
| 1 | 24_BIT_ADV7341 | 24-bit video mode | U11 | U2 | Off |
| 2 | 16_BIT_ADV7511 | 16-bit video mode | U13 | U14 | Off |
| 3 | 16_BIT_ADV7341 | 16-bit video mode | U12 | U2 | Off |
| 4 | 27MHZ_CLK_EN | Enable 27 MHz oscillator |  | U15 | Off |
| 5 | 74MHZ_CLK_EN | Enable 74 MHz oscillator |  | U14 | Off |
| 6 | 8_BIT_ADV7341 | 8-bit video mode | U3 | U2 | Off |
| 7 | SPORT_ENABLE | Enable SPORT interface | U18 | U14 | Off |

Table 2-2. Output Signals of GPIO Expander (U19 Port B)

| Bit | Signal Name | Description | FET | Component Connected | Default |
| - | - | - | - | - | - |
| 0 | ADV7511_INT_GPIO0 | Transmitter interrupt | U9 | U14 | Off |
| 1 | ADV7511_INT_GPIO1 | Transmitter interrupt | U9 | U14 | Off |
| 2 | ADV7511_INT_GPIO2 | Transmitter interrupt | U19 | U14 | Off |
| 3 | ADV7511_INT_GPIO3 | Transmitter interrupt | U9 | U14 | Off |
| 4 | ADV7511_INT_GPIO4 | Transmitter interrupt | U8 | U14 | Off |
| 5 | ADV7511_INT_GPIO5 | Transmitter interrupt | U8 | U14 | Off |
| 6 | ADV7511_INT_GPIO6 | Transmitter interrupt | U8 | U14 | Off |
| 7 | ADV7511_INT_GPIO7 | Transmitter interrupt | U8 | U14 | Off |



## Video Encoder Mode Select

The Video Encoder Mode Select determines whether the interface to the processors PPI is 8, 16 or 24 bits. The Video Encoder Mode select is chosen by driving low either the 24\_BIT\_ADV7511 , 16\_BIT\_ADV7511 , 24\_BIT\_ADV7341 , 16\_BIT\_ADV7341 or 8\_BIT\_ADV7341 signal ( U20 ports GPA0-GPA3 , GPA6 . Driving one of these signals low enables the appropriate bus switches ( U10-U13 and U3 ).

## ADV7511\_INT\_GPIOx Signal

The ADV7511\_INT\_GPIOx signal connects the interrupt signal of the ADV7511 to one of eight GPIO pins of the processor. U20 ports GPB0-GPB7 are used to select the connection to the appropriate GPIO signal via the U8 and U9 bus switch.

## 27MHZ\_CLK\_EN Signal

The 27MHZ\_CLK\_EN signal is used to enable the onboard 27 MHz oscillator which connects to the ADV7511 and ADV7341. U20 port GPA4 is used to enable and disable the oscillator. The default is disabled.

## 74MHZ\_CLK\_EN Signal

The 74MHZ\_CLK\_EN signal is used to enable the onboard 74.25 MHz oscillator which connects to the ADV7511 and ADV7341. U20 port GPA5 is used to enable and disable the oscillator. The default is disabled.

## SPORT\_ENABLE Signal

The SPORT\_ENABLE signal connects the audio signal of the ADV7511 to the SPORT interface of the processor. U20 port GPA7 is used to enable or disable the connection via the U18 bus switch. The default is disabled.



## Connectors

This section describes connector functionality and provides information about mating connectors. Figure 2-6 shows the locations of all connectors on the Video Encoder EI3 Extender Board.

<!-- image -->

Figure 2-6. Connector Locations

<!-- image -->



Connectors denoted by a dotted line are located on the opposite side of the board.



## Expansion III (EI3) Connectors (J4)

One board-to-board connectors ( J4 ) provide signals from the PPI, SPORT, TWI, and GPIO interfaces of the processor. The connector is located on the bottom side of the board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 120-pin, 0.6 mm | HIROSE | FX8-120S-SV(21) |
| Mating Connector | Mating Connector | Mating Connector |
| 120-pin, 0.6 mm | HIROSE | FX8-120P-SV1(91) |

## S-Video Connector (J2)

The S-Video connector ( J2 ) is a DIN connector which connects to the ADV7341. This connector can be used for Y-C mode and supports SD, ED, and HD video modes.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| S-Video | CUI | MD-40SM |
| Mating Cable | Mating Cable | Mating Cable |
| S-Video Cable | Belkin | F8V308-06 |



## Component Connector (J14)

The Component connector ( J14 ) is a group of three RCA jacks which connect to the ADV7341. This connector can be used for YPrPb and RGB modes and supports SD, ED, and HD video modes.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Component (3x1 RCA) | CUI | RCJ-32265 |
| Mating Cable | Mating Cable | Mating Cable |
| Component Cable | Belkin | AV21000-06 |

## HDMI Connector (J5)

The HDMI connector ( J5 ) is an HDMI receptacle that is connected to the ADV7511. This connector can be used for YCbCr and RGB modes and supports SD, ED, and HD video modes. It supports ARC and is v.1.4 compliant.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| HDMI | FCI | 10029449-002TLF |
| Mating Cable | Mating Cable | Mating Cable |
| HDMI Cable | Mediabridge | 91-02X-06B |



## Composite Connector (J6)

The Composite connector ( J6 ) is a single RCA jack which connects to the ADV7341. This connector can be used for CVBS and supports SD, ED, and HD video modes.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Composite (1 RCA) | Switchcraft | PJRAN1X1U01X |
| Mating Cable | Mating Cable | Mating Cable |
| Composite Cable | Kobiconn | 17FH101 |

## Power Connector (P1)

Under normal circumstances the power connector is not needed because the Video Encoder EI3 Extender Board derives its power from the EZ-KIT Lite/EZ-Board. If the EZ-KIT Lite/Video Encoder EI3 Extender Board is not able to supply enough power to the Video Encoder EI3 Extender Board, then an external power supply can be connected to P14 which will power the Video Encoder EI3 Extender Board and EZ-KIT Lite/EZ-Board.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 0.65 mm power jack | CUI | 045-0883R |
| Mating Cable | Mating Cable | Mating Cable |
| 5.0VDC@3.6A power supply | GLOBETEK | GS-1750(R) |



## LEDs

This section describes the on-board LEDs.

## HDMI Detect LED (LED1)

When LED1 is lit solid (yellow), it indicates that an HDMI device has been detected (connected to the HDMI connector ( J5 )).

## Power LED (LED2)

When LED2 is lit solid (green), it indicates that power is being supplied to the board properly.



## LEDs



## A VIDEO ENCODER EI3 EXTENDER BOARD BILL OF MATERIALS

The bill of materials corresponds to 'Video Encoder EI3 Extender Board Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | SN74LVC1G125 SOT23-5 | U22 | TI | 74LVC1G125DBVRE4 |
| 2 | 2 | SN74LVC1G04 SOT23-5 | U4-U5 | TI | SN74LVC1G04DBVT |
| 3 | 1 | 27MHZ OSC003 | U15 | EPSON | SG-8002CA-MP |
| 4 | 5 | SN74CB3Q16211 TSSOP56 | U3,U10-U13 | DIGI-KEY | 296-17629-1-ND |
| 5 | 1 | SN74AVC4T245 SOIC16 | U1 | DIGI-KEY | 296-17930-1-ND |
| 6 | 1 | SN74AVC8T245 TSSOP24 | U18 | TI | SN74AVC8T245PW |
| 7 | 1 | 12MHZ OSC015 | U17 | DIGI-KEY | 535-9413-2-ND |
| 8 | 1 | MCP23017 QFN65P600X600-29N | U19 | DIGI-KEY | MCP23017-E/ML-ND |
| 9 | 3 | PI3C3125 TSSOP14 | U7-U9 | PERICOM | PI3C3125 |
| 10 | 1 | 74.25MHZ OSC003 | U16 | CTS | CB3LV-3I-74M2500 |
| 11 | 1 | 74AVC24T245 LFBGA84 | U6 | DIGI-KEY | 296-17662-1-ND |
| 12 | 1 | ADV7341BSTZ LQFP64 | U2 | ADI | ADV7341BSTZ |
| 13 | 3 | ADA4430 SC70_6 | U23-U25 | ADI | ADA4430-1YKSZ-R2 |
| 14 | 1 | ADP1706-1.8V LFCSP8 | VR2 | ADI | ADP1706ACPZ-1.8-R7 |
| 15 | 1 | ADP1706-3.3V LFCSP8 | VR1 | ADI | ADP1706ACPZ-3.3-R7 |
| 16 | 1 | 10MA AD1580BRTZ SOT23D | D7 | ADI | AD1580BRTZ-R2 |



| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 17 | 1 | ADV7511KSTZ LQFP100 | U14 | ADI | ADV7511KSTZ |
| 18 | 1 | RCA 1X1 CON012 | J6 | SWITCH- CRAFT | PJRAN1X1U01X |
| 19 | 1 | PWR .65MM CON027 | P1 | DIGI-KEY | CP1-022PJCT-ND |
| 20 | 1 | 1A RESETABLE 1206 | F1 | RAYCHEM | NANOSMDC110F-2 |
| 21 | 1 | HDMI 19P FCI_10029449-002TLF | J5 | FCI | 10029449-002LF |
| 22 | 1 | RCA 3X1 CUI-STACK_RCJ-32265 | J1 | DIGI-KEY | CP-1446-ND |
| 23 | 1 | MINI-DIN 4PIN CUI-STACK_MD-40SM | J2 | DIGI-KEY | CP-2240-ND |
| 24 | 1 | .6MM 120PIN HIROSE_FX8-120S-SV(21) | J4 | HIROSE | FX8-120S-SV(21) |
| 25 | 1 | YELLOW LED001 | LED1 | DIGI-KEY | P512TR-ND |
| 26 | 3 | 10K 1/10W 5% 0805 | R5,R7,R9 | VISHAY | CRCW080510K0JNEA |
| 27 | 3 | 10K 1/10W 5% 0805 | R6,R8,R10 | VISHAY | CRCW080510K0JNEA |
| 28 | 2 | 10K 31MW 5% RNET8 | RN1-RN2 | CTS | 746X101103JP |
| 29 | 9 | 10UH 10% 1008 | L1-L9 | PANASONIC | ELJ-FC100KF |
| 30 | 9 | 10UF 6.3V 10% 0805 | C22,C49,C58, C66,C68, C84-C85,C92, C95 | AVX | 08056D106KAT2A |



## Video Encoder EI3 Extender Board Bill Of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 31 | 45 | 0.1UF 10V 10% 0402 | C1-C4,C7-C12, C14-C19,C23, C26,C29-C30, C35-C37,C40, C43-C44,C51, C53-C54,C57, C60-C62,C64, C70,C72-C73, C76-C77,C80, C82,C87,C90, C93,C96 | AVX | 0402ZD104KAT2A |
| 32 | 19 | 0.01UF 16V 10% 0402 | C41-C42,C45, C48,C50,C52, C55-C56,C59, C65,C69,C71, C74-C75,C81, C83,C86,C91, C94 | AVX | 0402YC103KAT2A |
| 33 | 12 | 10K 1/16W 5% 0402 | R3-R4, R14-R16,R18, R25,R28-R29, R40,R43,R46 | VISHAY | CRCW040210K0FKED |
| 34 | 2 | 4.7K 1/16W 5% 0402 | R30,R38 | VISHAY | CRCW04024K70JNED |
| 35 | 2 | 0 1/16W 5% 0402 | R57-R58 | PANASONIC | ERJ-2GE0R00X |
| 36 | 7 | 0 1/16W 5% 0402 | R11,R13, R26-R27,R49-R 51 | PANASONIC | ERJ-2GE0R00X |
| 37 | 5 | 33 1/16W 5% 0402 | R1-R2,R12, R17,R56 | VISHAY | CRCW040233R0JNEA |
| 38 | 2 | 2.2UF 10V 10% 0805 | C38-C39 | AVX | 0805ZD225KAT2A |
| 39 | 4 | 4.7UF 6.3V 20% 0603 | C46-C47,C63, C67 | AVX | 06036D475MAT2A |
| 40 | 6 | 75.0 1/10W 1% 0603 | R41-R42, R47-R48, R52-R53 | DALE | CRCW060375R0FKEA |



| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 41 | 2 | 1UF 6.3V 20% 0402 | C20-C21 | PANASONIC | ECJ-0EB0J105M |
| 42 | 1 | GREEN LED001 | LED2 | PANASONIC | LN1361CTR |
| 43 | 1 | 1.1K 1/16W 1% 0402 | R37 | PANASONIC | ERJ-2RKF1101X |
| 44 | 2 | 430 1/16W 1% 0402 | R19,R54 | DIGI-KEY | 311-430LRCT-ND |
| 45 | 1 | VARISTOR V5.5MLA 30A 0603 | R55 | LITTLE- FUSE | V5.5MLA0603 |
| 46 | 2 | 0.15UF 10V 10% 0603 | C31,C33 | AVX | 0603ZC154KAT2A |
| 47 | 3 | 1A MBR130LSFT1G SOD-123FL | D4-D6 | ON SEMI | MBR130LSFT1G |
| 48 | 1 | 27K 1/16W 5% 0402 | R20 | PANASONIC | ERJ-2GEJ273X |
| 49 | 8 | 4700PF XXX 2A FIL_NFE61PT | FER1-FER8 | DIGI-KEY | 490-2554-2-ND |
| 50 | 1 | 887 1/10W 1% 0603 | R32 | DIGI-KEY | 311-887HRTR-ND |
| 51 | 3 | 5A RCLAMP0524 DIO_RCLAMP0524 | D9-D11 | SEMTECH | RCLAMP0524P.TCT |
| 52 | 1 | 30MA DB3X314 DIO_DB3X314 | D8 | PANASONIC | DB3X314K0L |
| 53 | 2 | 49.9 1/16W 1% 0402 | R23-R24 | STACKPOLE | RMCF0402FT49R9 |
| 54 | 3 | 2.0K 1/10W 1% 0402 | R21-R22,R31 | PANASONIC | ERJ-2RKF2001X |
| 55 | 1 | 4.12K 1/10W 1% 0402 | R33 | PANASONIC | ERJ-2RKF4121X |
| 56 | 2 | 0.012UF 10V 10% 0402 | C32,C34 | DIGI-KEY | 399-3009-2-ND |
| 57 | 2 | 169.0 1/10W 1% 0402 | R35-R36 | PANASONIC | ERJ-2RKF1690X |
| 58 | 1 | 510.0 1/10W 1% 0402 | R34 | PANASONIC | ERJ-2RKF5100X |
| 59 | 3 | 300.0 1/10W 1% 0402 | R39,R44-R45 | PANASONIC | ERJ-2RKF3000X |
| 61 | 3 | 100MA BAT54S SOT23D | D1-D3 | FAIRCHILD | BAT54S |



1

2

3

4

A

A

B

D

C

## Video Encoder EI3 Extender Board Schematic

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

EI3\_SPORT0\_CLK

EI3\_SPORT0\_FS

EI3\_SPORT0\_D0

EI3\_SPORT0\_D1

EI3\_SCL

EI3\_SDA

EI3\_GPIO0

EI3\_GPIO2

EI3\_GPIO4

EI3\_GPIO6

PWR\_IN

VIN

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

A

J4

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

HIROSE\_FX8-120S-SV(21)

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

USB\_VCC

EI3\_PPIFS1

EI3\_PPIFS3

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

EI3\_SPORT1\_CLK

EI3\_SPORT1\_FS

EI3\_SPORT1\_D0

EI3\_SPORT1\_D1

EI3\_GPIO1

EI3\_GPIO3

EI3\_GPIO5

EI3\_GPIO7

EI3\_RESET

TP7

B

EI3\_SPORT0\_CLK

EI3\_SPORT0\_FS

27MHZ\_CLK\_EN

74MHZ\_CLK\_EN

B

U4

SN74LVC1G04

SOT23-5

U5

SN74LVC1G04

SOT23-5

3.3V

C30

0.1UF

0402

R57

0

0402

DNP

R58

0

0402

DNP

3.3V

R25

10K

0402

C29

0.1UF

0402

R4

10K

0402

1

U15

OE

GND

27MHZ

2

OSC003

3.3V

U16

1

OE

GND

74.25MHZ

2

OSC003

3.3V

C2

0.1UF

0402

4

VDD

EI3\_SPORT1\_CLK

EI3\_SPORT1\_FS

3.3V

4

VDD

OUT

OUT

3

3

C3

0.1UF

0402

R1

33

0402

R2

33

0402

3.3V

R3

10K

0402

C

U7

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

C

EI3\_SCL

EI3\_SDA

EI3\_RESET

3.3V

R10

10K

0805

R7

10K

0805

DNP

3

B0

6

B1

8

B2

11

B3

C4

0.1UF

0402

R9

10K

0805

DNP

R6

10K

0805

R11

0402

R8

10K

0805

R5

10K

0805

DNP

R56

33

0402

3.3V

TP16

Title

Size

C

Date

0

D

TWI Address 0100 101x

x is the R/W bit. Read - 1, Write - 0

SoftConfig control signals

U19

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

C96

0.1UF

0402

PPICLK

ANALOG

GPA0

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

28

1

2

3

GPB7

4

24\_BIT\_ADV7511

24\_BIT\_ADV7341

16\_BIT\_ADV7511

16\_BIT\_ADV7341

27MHZ\_CLK\_EN

74MHZ\_CLK\_EN

8\_BIT\_ADV7341

SPORT\_ENABLE

ADV7511\_INT\_GPIO0

ADV7511\_INT\_GPIO1

ADV7511\_INT\_GPIO2

ADV7511\_INT\_GPIO3

ADV7511\_INT\_GPIO4

ADV7511\_INT\_GPIO5

ADV7511\_INT\_GPIO6

ADV7511\_INT\_GPIO7

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

Video Encoder EI3 Extender Board

EI3 Connector/GPIO Extender

Board No.

A0252-2010

3/6/12

Sheet

2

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

3.3V

R14

10K

0402

PPICLK

EI3\_PPIFS1

EI3\_PPIFS2

EI3\_PPIFS3

3.3V

3.3V

R15

10K

0402

B4

D4

H4

L4

A

U6

VCCA1

VCCA2

VCCA3

VCCA4

N4

VCCA5

B6

1A1

B5

1A2

C6

1A3

C5

1A4

D6

2A1

D5

2A2

E6

2A3

E5

2A4

F6 3A1

F5

3A2

G6

G5

3A3

3A4

H6

4A1

H5

4A2

J6

4A3

J5

4A4

K6

5A1

K5

5A2

L6

L5

M6

M5

N6

5A3

5A4

6A1

6A2

6A3

N5

6A4

A6

1OE

P6

1DIR

A5

2OE

P5

2DIR

A4

3OE

P4

3DIR

A3

4OE

P3

4DIR

A2

5OE

P2

5DIR

A1

6OE

P1

6DIR

74AVC24T245

LFBGA84

U1

1

4

5

6

7

2

3

VCCA

1A1

1A2

2A1

2A2

1DIR

VCCB

1B1

1B2

2B1

2B2

16

13

12

11

10

1OE

15

2DIR

2OE 14

SN74AVC4T245

SOIC16

3.3V

C8

0.1UF

0402

3.3V

A

C7

0.1UF

0402

VCCB1

VCCB2

VCCB3

VCCB4

VCCB5

1B1

1B2

1B3

1B4

2B1

2B2

2B3

2B4

3B1

3B2

3B3

3B4

4B1

4B2

4B3

4B4

5B1

5B2

5B3

5B4

6B1

6B2

6B3

6B4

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

B3

D3

H3

L3

N3

B1

B2

C1

C2

D1

D2

E1

E2

F1

F2

G1

G2

H1

H2

J1

J2

K1

K2

L1

L2

M1

M2

N1

N2

C3

C4

E3

E4

F3

F4

G4

J3

J4

K3

K4

M3

GND13

M4

3.3V

3.3V

TP4

R12

0402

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

3.3V

3.3V

33

C10

0.1UF

0402

C9

0.1UF

0402

C36

0.1UF

0402

C62

0.1UF

0402

EI3\_PPICLK

PPIFS1

PPIFS2

C37

0.1UF

0402

C76

0.1UF

0402

C61

0.1UF

0402

C77

0.1UF

0402

B

B

C

<!-- image -->

<!-- image -->

C

<!-- image -->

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

24\_BIT\_ADV7511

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

16\_BIT\_ADV7511

TP8

A

U10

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

TSSOP56

24-Bit Mode

RGB 4:4:4

TP11

U13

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

TSSOP56

16-Bit Mode

YCbCr 4:2:2

A

3.3V

17

VCC

GND1

8

3.3V

17

VCC

GND1

8

GND2

19

GND2

19

GND3

38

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

ADV7511\_D4

ADV7511\_D5

ADV7511\_D6

ADV7511\_D7

ADV7511\_D8

ADV7511\_D9

ADV7511\_D10

ADV7511\_D11

ADV7511\_D16

ADV7511\_D17

ADV7511\_D18

ADV7511\_D19

ADV7511\_D20

ADV7511\_D21

ADV7511\_D22

ADV7511\_D23

ADV7511\_D28

ADV7511\_D29

ADV7511\_D30

ADV7511\_D31

ADV7511\_D32

ADV7511\_D33

ADV7511\_D34

ADV7511\_D35

ADV7511\_D20

ADV7511\_D21

ADV7511\_D22

ADV7511\_D23

ADV7511\_D24

ADV7511\_D25

ADV7511\_D26

ADV7511\_D27

ADV7511\_D28

ADV7511\_D29

ADV7511\_D30

ADV7511\_D31

ADV7511\_D32

ADV7511\_D33

ADV7511\_D34

ADV7511\_D35

3.3V

C14

0.1UF

0402

3.3V

C18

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

PPID18

PPID19

PPID20

PPID21

PPID22

PPID23

24\_BIT\_ADV7341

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

16\_BIT\_ADV7341

TP9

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

U11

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

TSSOP56

24-Bit Mode

RGB 4:4:4

TP10

U12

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

TSSOP56

16-Bit Mode

YCbCr 4:2:2

B

3.3V

17

VCC

GND1

8

3.3V

17

VCC

GND1

8

GND2

19

GND2

19

GND3

38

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

ADV7341\_C2

ADV7341\_C3

ADV7341\_C4

ADV7341\_C5

ADV7341\_C6

ADV7341\_C7

ADV7341\_C8

ADV7341\_C9

ADV7341\_Y2

ADV7341\_Y3

ADV7341\_Y4

ADV7341\_Y5

ADV7341\_Y6

ADV7341\_Y7

ADV7341\_Y8

ADV7341\_Y9

ADV7341\_S2

ADV7341\_S3

ADV7341\_S4

ADV7341\_S5

ADV7341\_S6

ADV7341\_S7

ADV7341\_S8

ADV7341\_S9

ADV7341\_C2

ADV7341\_C3

ADV7341\_C4

ADV7341\_C5

ADV7341\_C6

ADV7341\_C7

ADV7341\_C8

ADV7341\_C9

ADV7341\_Y2

ADV7341\_Y3

ADV7341\_Y4

ADV7341\_Y5

ADV7341\_Y6

ADV7341\_Y7

ADV7341\_Y8

ADV7341\_Y9

C

C

3.3V

3.3V

C16

0.1UF

0402

C17

0.1UF

0402

PPID0

PPID1

PPID2

PPID3

PPID4

PPID5

PPID6

PPID7

8\_BIT\_ADV7341

3.3V

R29

10K

0402

TP6

Title

Size

C

Date U3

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

TSSOP56

8-Bit Mode

YCbCr 4:2:2

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

Video Encoder EI3 Extender Board

Video Modes

Board No.

A0252-2010

D

3.3V

17

VCC

GND1

8

3/6/12

GND2

19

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

D

ADV7341\_S2

ADV7341\_S3

ADV7341\_S4

ADV7341\_S5

ADV7341\_S6

ADV7341\_S7

ADV7341\_S8

ADV7341\_S9

Sheet

4

3.3V

of C1

0.1UF

0402

Rev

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

ADV7511\_AVDD

C19

0.1UF

0402

ADV7511\_AVDD

R18

10K

0402

1

A

U17

OE

GND

12MHZ

2

OSC015

TWI Address 0111 001x

x is the R/W bit. Read - 1, Write - 0

ADV7511\_INT

EI3\_SCL

EI3\_SDA

A

4

VDD

OUT

3

R17

33

0402

CEC\_CLK

TP19

PPICLK

PPIFS1

PPIFS2

ADV7511\_33

R30

4.7K

0402

R13

0402

TP12

TP13

ADV7511\_D4

ADV7511\_D5

ADV7511\_D6

ADV7511\_D7

ADV7511\_D8

ADV7511\_D9

ADV7511\_D10

ADV7511\_D11

ADV7511\_D16

ADV7511\_D17

ADV7511\_D18

ADV7511\_D19

ADV7511\_D20

ADV7511\_D21

ADV7511\_D22

ADV7511\_D23

ADV7511\_D24

ADV7511\_D25

ADV7511\_D26

ADV7511\_D27

ADV7511\_D28

ADV7511\_D29

ADV7511\_D30

ADV7511\_D31

ADV7511\_D32

ADV7511\_D33

ADV7511\_D34

ADV7511\_D35

0

TP14

R31

2.0K

0402

TP25

B

ADV7511\_BGVDD

ADV7511\_PVDD

ADV7511\_PLVDD

ADV7511\_DVDD

U14

79

CLK

98

HSYNC

2

VSYNC

97

DE

96

D0

95

D1

94

D2

93

D3

92

D4

91

D5

90

D6

89

D7

88

D8

87

D9

86

D10

85 D11

84

D12

83

D13

82

D14

81

D15

80

D16

78

D17

74

D18

73

D19

72

D20

71

D21

70

D22

69

D23

68

D24

67

D25

66

D26

65

D27

64

D28

63

D29

62

D30

61

D31

60

D32

59

D33

58

D34

57

D35

45

INT

38

PD

55

SCL

56

SDA

LQFP100

ADV7511KSTZ

B

1

19

DVDD1

49

DVDD2

76

DVDD3

GND1

18

77

DVDD4

GND2

20

DVDD5

GND3

22

GND4

23

21

24

PVDD1

GND5

27

25

PVDD2

GND6

31

PVDD3

GND7

37

GND8

44

26

BGVDD

GND9

75

GND10

99

29

34

AVDD1

GND11

100

41

AVDD2

AVDD3

ADV7511\_AVDD

ADV7511\_33

47

DVDD\_33V

R32

887

0603

TXC-

TXC+

TX0-

TX0+

TX1-

TX1+

32

33

35

36

39

40

TX2-

42

43

TX2+

CEC

48

CEC\_CLK

DDCSCL

DDCSDA

HEAC-

HEAC+

HPD

DSD0

DSD1

DSD2

DSD3

DSD4/DST\_ST

DSD5/DST\_FL

DSD\_CLK/DST\_CLK

SPDIF

I2S0

I2S1

I2S2

I2S3

MCLK

SCLK

LRCLK

SPDIF\_OUT

50

53

54

51

52

30

3

4

5

6

7

8

9

10

12

13

14

15

11

16

17

TXC-

TXC+

TX0-

TX0+

TX1-

TX1+

TX2-

TX2+

HEAC-/HPD

SPORT0\_D0

SPORT0\_D1

SPORT1\_D0

SPORT1\_D1

SPORT0\_CLK

SPORT0\_FS

46

R\_EXT

28

Close to U14 as possible and opposite pcb side

C

ADV7511\_33

R20

27K

0402

D8

DB3X314

DIO\_DB3X314

5V

C

R21

2.0K

0402

R22

2.0K

0402

CEC

CEC\_CLK

DDCSCL

DDCSDA

3.3V

Title

Size

C

Date ADV7511\_DVDD

R23

49.9

0402

HEAC-/HPD

C23

0.1UF

0402

R24

49.9

0402

3/6/12

C20

1UF

0402

C21

1UF

0402

U22

1

SN74LVC1G125

SOT23-5

ANALOG

ADV7511\_PVDD

R27

0

0402

LED1

YELLOW

LED001

R19

430

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

Video Encoder EI3 Extender Board

ADV7511

Board No.

A0252-2010

D

D

L1

10UH

1008

C22

10UF

0805

HEAC+

HEAC-/HPD

ADV7511\_PLVDD

R28

10K

0402

HDMI Device Detected

Sheet

5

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

A

A

B

D

C

<!-- image -->

<!-- image -->

20 Cotton Road

Nashua, NH 03063

PH: 1-800-ANALOGD

| Title | Video Encoder EI3 Extender Board ADV7341 | Video Encoder EI3 Extender Board ADV7341 | Video Encoder EI3 Extender Board ADV7341 |
| - | - | - | - |
| C Size | A0252-2010 Board No. | A0252-2010 Board No. | 1.0 Rev |
| 3/6/12 Date | 3/6/12 Date | 6 Sheet | 8 of |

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

100 Ohm diff pairs

(50 Ohms to GND)

TX2+

TX2-

TX1+

TX1-

TX0+

TX0-

TXC+

TXC-

HEAC+

HEAC-/HPD

CEC

DDCSCL

DDCSDA

A

1

5V

3.3V

2

D1

BAT54S

3

SOT23D

R49-R51 should be very close to J3.

DAC3

DAC1

DAC2

PPIFS1

PPIFS2

J5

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

15

16

17

18

19

TMDS\_DATA2+

TMDS\_SHIELD2

TMDS\_DATA2-

TMDS\_DATA1+

TMDS\_SHIELD1

TMDS\_DATA1-

TMDS\_DATA0+

TMDS\_SHIELD0

TMDS\_DATA0-

TMDS\_CLOCK+

TMDS\_CLK\_SHIELD

TMDS\_CLOCK-

CEC

HEC

SCL

SDA

DDC/CEC\_GND

+5V

HOT\_PLUG\_DETECT

FCI\_10029449-002TLF

HDMI

R55

VARISTOR

0603

CEC

1

3

2

D2

BAT54S

SOT23D

R49

0

0402

1

R50

0

0402

3

2

D3

BAT54S

SOT23D

R51

0

0402

1

D9

IN1

2

IN2

4 IN3

5

IN4

3

GND1

OUT1

OUT2

OUT3

OUT4

GND2

RCLAMP0524

DIO\_RCLAMP0524

1

2

3

13

14

9

15

12

2

1

4

3

6

B

Component

B

5

CUI-STACK\_RCJ-32265

RCA

J3

RED

GREEN

BLUE

HS

VS

VGA\_5V

VGA\_SCL

VGA\_SDA

GND9

GND1 4

5

GND2

6

GND3

7

GND4

8

GND5

10

GND6

11

GND7

16

GND8

17

EDAC\_634-015-263-032

DSUB

DNP

HDMI

HEAC-/HPD

DDCSDA

DDCSCL

HEAC+

J1

R

G

10

9

7

6

8

B

VGA

D10

1

IN1

2

IN2

4 IN3

5

IN4

3

GND1

OUT1

10

9

OUT2

7

OUT3

6

OUT4

8

GND2

RCLAMP0524

DIO\_RCLAMP0524

TXC-

TXC+

TX0-

TX0+

ADV7341\_33

C43

0.1UF

0402

ADV7341\_33

C44

0.1UF

0402

ADV7341\_33

C40

0.1UF

0402

1

D11

IN1

2

IN2

4 IN3

5

IN4

3

GND1

OUT1

10

9

OUT2

7

OUT3

6

OUT4

8

GND2

RCLAMP0524

DIO\_RCLAMP0524

C

C

C42

0.01UF

0402

C45

0.01UF

0402

C41

0.01UF

0402

Place close to ADV7341

TX1-

TX1+

TX2-

TX2+

DAC5

Place close to ADV7341

DAC6

DAC4

R44

300.0

0402

R45

300.0

0402

U24

1 VIN

2

GND

3

SAG

ADA4430

SC70\_6

U25

1 VIN

2

GND

3

SAG

ADA4430

SC70\_6

Place close to ADV7341

S-Video

U23

1 VIN

2

GND

3

SAG

ADA4430

SC70\_6

VS+

PD

VOUT

6

5

4

2

1

Terminator close to video filter

Composite

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

Video Encoder EI3 Extender Board

Video Connectors

Board No.

A0252-2010

Sheet

R39

300.0

0402

Title

Size

C

Date

6

VS+

5

PD

VOUT

4

6

VS+

5

PD

VOUT

4

ADV7341\_33

ADV7341\_33

ADV7341\_33

3/6/12

R43

10K

0402

R46

10K

0402

R42

75.0

0603

R47

75.0

0603

Terminators close to video filters

75 Ohm traces

R40

10K

0402

R41

75.0

0603

D

D

75 Ohm traces

J2

3

Y

4

2

GND1 1

GND2

GND3

GND4

5

6

C

GND5

7

CUI-STACK\_MD-40SM

MINI-DIN

J6

RCA

CON012

7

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

3.3V

LED2

GREEN

LED001

R54

430

0402

P1

3

5V\_POWER

CON027

VIN

1

A

USB\_VCC

2

A

PWR\_IN

TP24

TP23

D4

MBR130LSFT1G

SOD-123FL

D5

MBR130LSFT1G

SOD-123FL

D6

MBR130LSFT1G

SOD-123FL

TP20

F1

1A

1206

TP21

TP3

5V

TP22

C47

4.7UF

0603

C63

4.7UF

0603

B

1.8V @ 1A

TP1

VR2

1 EN

3

IN1

4

8

IN2

SS

ADP1706-1.8V

LFCSP8

C48

0.01UF

0402

VR1

1 EN

3

IN1

4

8

IN2

SS

ADP1706-3.3V

LFCSP8

C75

0.01UF

0402

3.3V @ 1A

B

5

OUT1

6

OUT2

7

SENSE

2

GND

5

OUT1

6

OUT2

SENSE

7

2

GND

TP2

1.8V

C46

4.7UF

0603

C67

4.7UF

0603

3.3V

FER1

1 IN

NFE61PT472

FIL\_NFE61PT

FER2

1 IN

NFE61PT472

FIL\_NFE61PT

FER3

1 IN

NFE61PT472

FIL\_NFE61PT

FER4

1 IN

NFE61PT472

FIL\_NFE61PT

FER5

1 IN

NFE61PT472

FIL\_NFE61PT

FER6

1 IN

NFE61PT472

FIL\_NFE61PT

FER7

1 IN

NFE61PT472

FIL\_NFE61PT

FER8

1 IN

NFE61PT472

FIL\_NFE61PT

3

OUT

2

GND

3

OUT

2

GND

3

OUT

2

GND

3

OUT

2

GND

3

OUT

2

GND

3

OUT

2

GND

3

OUT

2

GND

3

OUT

2

GND

L2

10UH

1008

L3

10UH

1008

L4

10UH

1008

L5

10UH

1008

L6

10UH

1008

L7

10UH

1008

L8

10UH

1008

L9

10UH

1008

C

ADV7511\_DVDD

C49

10UF

0805

ADV7511\_PVDD

C58

10UF

0805

ADV7511\_BGVDD

C66

10UF

0805

ADV7511\_AVDD

C68

10UF

0805

ADV7341\_DVDD

C84

10UF

0805

ADV7341\_PVDD

C85

10UF

0805

ADV7511\_33

C92

10UF

0805

ADV7341\_33

C95

10UF

0805

C

C50

0.01UF

0402

C59

0.01UF

0402

C65

0.01UF

0402

C69

0.01UF

0402

C83

0.01UF

0402

C86

0.01UF

0402

C91

0.01UF

0402

C94

0.01UF

0402

C51

0.1UF

0402

C60

0.1UF

0402

C64

0.1UF

0402

C70

0.1UF

0402

C82

0.1UF

0402

C87

0.1UF

0402

C90

0.1UF

0402

C93

0.1UF

0402

C52

0.01UF

0402

C71

0.01UF

0402

C81

0.01UF

0402

Title

Size

C

Date C53

0.1UF

0402

C72

0.1UF

0402

C80

0.1UF

0402

C55

0.01UF

0402

C74

0.01UF

C54

0.1UF

0402

C73

0.1UF

0402

0402

ANALOG

C56

0.01UF

D

C57

0.1UF

0402

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

Video Encoder EI3 Extender Board

Power

Board No.

A0252-2010

D

3/6/12

Sheet

8

of Rev

1.0

8

1

2

3

4

I

## INDEX

| Numerics 27MHZ_CLK_EN signal, 2-10 74MHZ_CLK_EN signal, 2-10 A ADV7341 video encoder, ix ADV7511_INT_GPIOx signal, 2-10 ADV7511 video encoder, ix architecture, of Video Encoder EI3 Extender Board, 2-2 | composite (J6), 2-14 expansion III (EI3) (J4), 2-12 HDMI (J5), 2-13 power (P1), 2-14 single RCA jack, 2-14 S-video DIN (J2), 2-12 triple RCA jack (J4), 2-13 contents, of this extender board package, 1-2 D design reference info, 1-7 |
| - | - |
|  | E |
| B bill of materials, A-1 block diagram of Video Encoder EI3 Extender Board, 2-2 board design database, 1-7 board schematic (Video Encoder EI3 Extender Board), B-1 bus switch, 2-5 | EngineerZone, xiv expansion III (EI3) connectors (J4), 2-12 extender board block diagram, 2-2 |
| example, 2-5 | F FET switches, 2-3 example, 2-4 |
| C component connector (J14), 2-13 composite connector (J6), 2-14 configuration, of Video Encoder EI3 Board, 1-2 connector locations, 2-11 | H HDMI connector (J5), 2-13 HDMI Detect LED (LED1), 2-15 |
| Extender connectors 120-pin 0.6 mmpitch, 2-12 component (J14), 2-13 | I installation, of Video Encoder EI3 Extender Board, 1-2 interfaces, x |

## Index

| L LEDs, 2-15 HDMI Detect (LED1), 2-15 power (LED2), 2-15 M mechanical switch, 2-4, 2-6 N | 27MHZ_CLK_EN, 2-10 74MHZ_CLK_EN, 2-10 ADV7511_INT_GPIOx, 2-10 SPORT_ENABLE, 2-10 video encoder mode select, 2-10 SoftConfig, 2-3 overview, 2-3 programming switches, 2-7 software-controlled switches (SoftConfig), 2-3 |
| - | - |