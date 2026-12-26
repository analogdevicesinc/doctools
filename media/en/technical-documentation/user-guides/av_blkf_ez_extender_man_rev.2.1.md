<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Blackfin ®  A-V EZ-Extender ® Manual

Revision 2.1, July 2012 Part Number

82-000870-01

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

The Blackfin A-V EZ-Extender is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Blackfin A-V EZ-Extender has been certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the 'CE' mark .

The Blackfin A-V EZ-Extender has been appended to Analog Devices, Inc. EMC Technical File (EMC TF) referenced DSPTOOLS1 , issue 2 dated June 4, 2008 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA1.023 dated December 2, 2004.

Issued by: Technology International (Europe) Limited 56 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The Blackfin A-V EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview .......................................................................... | x |
| - | - |
| Purpose of This Manual ................................................................ | xi |
| Intended Audience ....................................................................... | xii |
| Manual Contents ......................................................................... | xii |
| What's New in This Manual ........................................................ | xiii |
| Technical Support ....................................................................... | xiii |
| Supported Processors .................................................................... | xiv |
| Product Information .................................................................... | xiv |
| Analog Devices Web Site ........................................................ | xiv |
| EngineerZone .......................................................................... | xv |
| Related Documents ...................................................................... | xvi |
| A-V EZ-EXTENDER INTERFACES |  |
| A-V EZ-Extender Setup ................................................................ | 1-2 |
| Analog Audio Interface .................................................................. | 1-3 |
| Analog Video Interface .................................................................. | 1-4 |
| Camera Module Interfaces ............................................................. | 1-4 |

## Contents

| Flat Panel Display Interface ........................................................... | 1-6 |
| - | - |
| Example Programs ........................................................................ | 1-7 |
| A-V EZ-EXTENDER HARDWARE REFERENCE |  |
| System Architecture ...................................................................... | 2-2 |
| Jumpers ........................................................................................ | 2-7 |
| Video Test Loopback Jumpers (JP1.1/2, JP1.3/4, JP1.5/6) | ....... 2-8 |
| Connector Voltage Selection Jumper (JP2) | ............................... 2-8 |
| TWI Source Selection Jumpers (JP3.3/5/7, JP3.4/6/8) | ............. 2-8 |
| PDWN Connect Jumper (JP3.9/10) | ........................................ 2-9 |
| Decoder HSYNC Disconnect Jumper (JP3.11/12) | ................... 2-9 |
| Decoder VSYNC Connect Jumper (JP3.13/14) | ........................ 2-9 |
| Encoder HREF Connect Jumper (JP3.15/16) ........................ | 2-10 |
| Encoder VSYNC Connect Jumper (JP3.17/18) ...................... | 2-10 |
| Decoder Output Enable Jumper (JP3.19/20) ......................... | 2-10 |
| SNAPSHOT_FODD Disconnect Jumper (JP3.21/22) ........... | 2-10 |
| PPI Clock Setup Jumpers (JP4.1/2, JP4.3/4, JP4.5/6, JP4.7/8) ................................... | 2-11 |
| PPI0 D8-15 Enable Jumper (JP5.1/2) ................................... | 2-11 |
| VID_OUT Data Bus Control Jumpers (JP5.3/4, JP5.5/6) ...... | 2-12 |
| PPI0_SYNC1 Direction Setup Jumper (JP6.1/3/5) ................ | 2-12 |
| PPI0_SYNC2 Direction Setup Jumper (JP6.2/4/6) ................ | 2-13 |
| I 2 S Enable Jumper (JP7.1/2) ................................................. | 2-13 |
| SPORT Data Connect Jumpers (JP7.3/4, JP7.5/6) ................ | 2-13 |

## Contents

|  | VID_OUT Bus SYNC Source Select Jumpers (JP8.1/3/5, JP8.2/4/6) ........................................................ | 2-14 |
| - | - | - |
|  | VID_OUT Bus SYNC Enable Jumper (JP8.7/8) .................... | 2-14 |
|  | AV_RESET Source Jumper (JP9.1/3/5) .................................. | 2-14 |
|  | PPI0_D Direction Setup Jumper (JP9.2/4/6) ......................... | 2-15 |
|  | Audio Loopback Jumpers (JP10.1/2, JP10.3/4) ...................... | 2-15 |
| A-V | EZ-EXTENDER BILL OF MATERIALS |  |
| A-V | EZ-EXTENDER SCHEMATIC |  |

## Contents

## PREFACE

Thank you for purchasing the Blackfin ®  A-V EZ-Extender ® , Analog Devices, Inc. daughter board to the EZ-KIT Lite ®  evaluation system for the ADSP-BF533, ADSP-BF537, and ADSP-BF561 Blackfin processors.

Blackfin processors are embedded processors that support a Media Instruction Set Computing (MISC) architecture. This architecture is the natural merging of RISC, media functions, and digital signal processing characteristics towards delivering signal processing performance in a microprocessor-like environment.

EZ-KIT Lites and A-V EZ-Extenders are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) and VisualDSP++ ® software development environments. The development environment facilitates advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and A-V EZ-Extender assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools .

## Product Overview

The Blackfin A-V EZ-Extender is a separately sold daughter board that plugs onto the expansion interface of the ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite evaluation system. The extender board aids the design and prototyping phases of the ADSP-BF533, ADSP-BF537, or ADSP-BF561 processor targeted applications.

The board extends the evaluation system capabilities by providing a connection to a video decoder; video encoder; multiple camera evaluation boards; flat panel display; and 3-stereo input channel, 2-stereo output channel audio codec.

Please visit www.analog.com/EX1-AV for additional information, including CCES support.

The board features:

- Analog audio interface
- AD1836A Analog Devices 96 kHz audio codec
- Five 3.5 mm audio jacks, stacked in one connector
- Analog video interface
- ADV7183B video decoder with three input RCA phono jacks
- ADV7179 video encoder with three output RCA phono jacks
- OmniVision camera module interface
- Connection to OmniVision camera evaluation modules; for example, OV6630AA (this part is no longer available)
- 32-pin, right-angle, 0.1 in. spacing, female socket

- Micron camera module interface
- Connection to Micron camera evaluation modules; for example, MT9V022 (this part is no longer available)
- 26-pin, right-angle, 0.1 in. spacing, female socket
- Kodak camera module interface
- Connection to Kodak camera evaluation modules; for example, KAC-9628 (this part is no longer available)
- 28-pin, right- angle, 0.1 in. spacing, female socket
- Flat panel display interface (FPDI)
- Connection to flat panel displays; for example, NL6448BC20-08E
- DF9B-31S-1V connector

Before using any of the interfaces, follow the procedure in 'A-V EZ-Extender Interfaces' on page 1-1.

Example programs are available to demonstrate the Blackfin A-V EZ-Extender capabilities.

## Purpose of This Manual

The Blackfin A-V EZ-Extender Manual provides instructions for installing the product hardware (board). The text describes operation and configuration of the board components and provides guidelines for running your own code on the A-V EZ-Extender. Finally, a schematic and a bill of materials are provided for reference.

## Intended Audience

The primary audience for this manual is a programmer who is familiar with Analog Devices processors. This manual assumes that the audience has a working knowledge of the appropriate processor architecture and instruction set.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'A-V EZ-Extender Interfaces' on page 1-1 Provides basic board information.
- Chapter 2, 'A-V EZ-Extender Hardware Reference' on page 2-1 Provides information on the hardware aspects of the board.
- Appendix A, 'A-V EZ-Extender Bill of Materials' on page A-1 Provides a list of components used to manufacture the board.
- Appendix B, 'A-V EZ-Extender Schematic' on page B-1 Provides the resources to allow EZ-KIT Lite board-level debugging or to use as a reference design. Appendix B is part of the online help.

## What's New in This Manual

This is revision 2.1 of the Blackfin A-V EZ-Extender Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- ·
- E-mail your questions about processors and processor applications to:

```
processor.support@analog.com or processor.china@analog.com (Greater China support)
```

- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

[www.analog.com/adi-sales](http://www.analog.com/adi-sales)

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Processors

This extender board supports Analog Devices ADSP-BF533, ADSP-BF537, and ADSP-BF561 Blackfin embedded processors.

## Product Information

Product information can be obtained from the Analog Devices Web site and the online help.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/processors/technical\_library . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, MyAnalog is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. MyAnalog provides access to books, application notes, data sheets, code examples, and more.

Visit MyAnalog to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| • ADSP-BF531/ADSP-BF532/ADSP-BF533 Blackfin Embedded Processor Data Sheet • ADSP-BF534/ADSP-BF536/ADSP-BF537 Blackfin Embedded Processor Data Sheet • ADSP-BF561 Blackfin Embedded Symmetric Multiprocessor Data Sheet | General functional description, pinout, and timing of the processor |
| • ADSP-BF533 Blackfin Processor Hardware Reference • ADSP-BF537 Blackfin Processor Hardware Reference • ADSP-BF561 Blackfin Processor Hardware Reference | Description of the internal processor architec- ture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |

## 1 A-V EZ-EXTENDER INTERFACES

This chapter provides a setup procedure for the Blackfin A-V EZ-Extender and EZ-KIT Lite (ADSP-BF533, ADSP-BF537, or ADSP-BF561). The chapter also describes each evaluation interface the extender supports.

The information is presented in the following order.

- 'A-V EZ-Extender Setup' on page 1-2
- 'Analog Audio Interface' on page 1-3
- 'Analog Video Interface' on page 1-4
- 'Camera Module Interfaces' on page 1-4
- 'Flat Panel Display Interface' on page 1-6
- 'Example Programs' on page 1-7

## A-V EZ-Extender Setup

It is very important to set up all components of the system containing the Blackfin A-V EZ-Extender, then apply power to the system.

Power your system after these steps are completed:

1. Read the applicable design interface section in this chapter-the text provides an overview of the interface capabilities.
2. Read 'System Architecture' on page 2-2 to understand the physical connections of the extender board. For more detailed information, refer to 'A-V EZ-Extender Schematic' on page B-1.
3. Set the jumpers on the extender board. Use the block diagram in Figure 2-1 on page 2-3 in conjunction with 'Jumpers' on page 2-7.
4. Set the switches and jumpers on the EZ-KIT Lite board. If not already, familiarize yourself with the documentation and schematic drawing of the EZ-KIT Lite (see 'Related Documents'). Compare the expansion interface signals of the extender with the EZ-KIT Lite signals to ensure there is no contention. For example, it may be necessary to disable other devices connected to the parallel peripheral interface (PPI) of the processor, change the routing of the PPI clocks, and disable the push buttons.
5. Configure any other interfacing boards; for example, another EZ-Extender or a camera evaluation board.

## Analog Audio Interface

The Blackfin A-V EZ-Extender supports audio applications with the on-board AD1836A multichannel 96 kHz audio codec. The AD1836A codec is a high-performance single-chip device that provides three stereo digital-to-analog converters (outputs) and two stereo analog-to-digital converters (inputs), using Analog Devices patented multibit sigma-delta architecture. The board includes a serial peripheral interface (SPI) port, enabling the processor to adjust volume and other parameters. For a general overview of the audio interface connections, see Figure 2-1 on page 2-3; for details, see 'A-V EZ-Extender Schematic' on page B-1.

SPORT0 of the expansion interface connects to the serial port of the AD1836A codec. The processor is capable of transferring data to the audio codec in time-division multiplexed (TDM) mode or I 2 S mode. In I 2 S mode, the codec can operate at a 96 kHz sample rate and allows two channels of output. In TDM mode, the codec can operate at a maximum of 48 kHz sample rate and allows simultaneous use of all input and output channels. To operate in I 2 S mode, install the JP7.1/2 jumper. For more information, see 'I2S Enable Jumper (JP7.1/2)' on page 2-13.

Internal registers of the AD1836A audio codec can be programmed via the SPI port of the processor. (For information on how to program the configuration registers, refer to the AD1836A data sheet.) The AD1836A codec reset comes from a flag pin located at PPI1\_D11 of the expansion interface or from the reset signal on the EZ-KIT Lite. For information on how to configure the reset, see 'AV\_RESET Source Jumper (JP9.1/3/5)' on page 2-14.

Before using the interface, follow the procedure in 'A-V EZ-Extender Setup' on page 1-2.

For more information about the codec, go to www.analog.com/AD1836A .

## Analog Video Interface

The Blackfin A-V EZ-Extender supports video input and output applications with an on-board video encoder and decoder. The ADV7179 video encoder provides up to three output channels of analog video, while the ADV7183B video decoder provides up to three input channels of analog video. Both the encoder and decoder connect to PPI0 of the expansion interface, while the encoder also can connect to PPI1 (if the processor has two PPI ports). For a general overview of the analog video interface connectors, see Figure 2-1 on page 2-3; for details, see 'AV\_RESET Source Jumper (JP9.1/3/5)' on page 2-14.

To use ADV7179 and ADV7183B, set up all of the jumpers related to the PPI data signals, frame sync signals, and clock signal. To program the internal register of video devices, configure the 2-wire interface signals (see 'TWI Source Selection Jumpers (JP3.3/5/7, JP3.4/6/8)' on page 2-8). Finally, determine the source of encoder or decoder reset, as described in 'AV\_RESET Source Jumper (JP9.1/3/5)' on page 2-14.

Before using the interface, follow the procedure in 'A-V EZ-Extender Setup' on page 1-2.

For more information about ADV7179 and ADV7183B, go to www.analog.com/ADV7179 and www.analog.com/ADV7183B .

## Camera Module Interfaces

The Blackfin A-V EZ-Extender has three right-angle connectors ( J4 , J6 , and P4 ) with control signals necessary to interface with three camera evaluation modules from different manufactures. For a general overview of the camera interface connections, see Figure 2-1 on page 2-3; for details, see 'A-V EZ-Extender Schematic' on page B-1. Figure 1-1 shows the orientation of the camera modules as each camera connects to the board.

Figure 1-1. Camera Orientation

<!-- image -->

J6 is a connector designated for a Micron camera sensor evaluation module. The interface has been tested with the Micron MT9V022 camera. For information about Micron camera sensors and evaluation boards, go to http://www.micron.com .

J4 is a connector designated for an OmniVision camera sensor evaluation module. The interface has been tested with the OmniVision OV6630AA camera. For information about OmniVision camera sensors and evaluation boards, go to http://www.ovt.com .

P4 is a connector designated for a Kodak camera sensor evaluation module. The interface has been tested with the Kodak KAC-9628 camera. For information about Kodak camera sensors and evaluation boards, go to http://www.kodak.com .

To connect the Blackfin A-V EZ-Extender to a camera module, first determine the source of the PPI clock. To learn about possible clock settings, refer to 'PPI Clock Setup Jumpers (JP4.1/2, JP4.3/4, JP4.5/6, JP4.7/8)' on page 2-11. Then set the direction of the data and frame sync signals, which depend on the camera's configuration. The data must be set as input to the PPI port; refer to 'System Architecture' on page 2-2 and 'Jumpers' on page 2-7 for details.

Before using the camera interfaces, follow the procedure in 'A-V EZ-Extender Setup' on page 1-2.

## Flat Panel Display Interface

The flat panel display interface (FPDI) consists of a 31-pin DB9 connector linked to the PPI port and frame sync signals of the processor. For a general overview of the display interface connections, see Figure 2-1 on page 2-3; for details, see the 'A-V EZ-Extender Schematic' on page B-1.

A timing and functional analysis is required to determine whether a specific LCD module can connect to the Blackfin A-V EZ-Extender. An example of display that can connect to the extender is the NEC NL6448BC20-08 display.

<!-- image -->



The power for the backlight feature of the LCD module must be provided by the customer (use the backlight inverter recommended by the manufacturer). In addition, it is necessary to purchase a cable to connect the Blackfin A-V EZ-Extender to the display; for example, FDC31/xxxxAFF03 from Axon Cable ( www.axon-cable.com , part number FDC31/xxxxAFF03 ). Different length cables are available.

Before using the interface, follow the procedure in 'A-V EZ-Extender Setup' on page 1-2.

## Example Programs

Example programs are provided with the A-V EZ-Extender EZ-KIT Lite to demonstrate various capabilities of the product. The programs are included in the product installation kit and can be found in the Examples folder of the installation. Refer to a readme file provided with each example for more information.

CCES users are encouraged to use the example browser to find examples included with the EZ-KIT Lite Board Support Package.

## Example Programs

## 2 A-V EZ-EXTENDER HARDWARE REFERENCE

This chapter describes the hardware design of the Blackfin A-V EZ-Extender.

The following topics are covered.

- 'System Architecture' on page 2-2 Describes the extender board configuration and explains how the board components interface with the processor and EZ-KIT Lite.
- 'Jumpers' on page 2-7

Describes the configuration jumpers.

## System Architecture

A block diagram of the Blackfin A-V EZ-Extender is shown in Figure 2-1.

Not shown in the diagram is the analog audio interface, which is a simple connection between the serial port of the processor and AD1836A audio codec. The audio interface connects directly to SPORT0 of the expansion interface.

In Figure 2-1, unidirectional buffers are show as triangle symbols, while bidirectional buffers are shown as two overlapping triangles. For both types of buffers, an output-enable signal comes out of the top and is active LOW . For bidirectional buffers, a second signal for the direction is shown. When this net is pulled HIGH , the buffer is driving in the direction of the arrow in the center; when LOW , the buffer is driving in the opposite direction.

<!-- image -->

Before applying power to the system, follow the procedure in 'A-V EZ-Extender Setup' on page 1-2.

The video interface can be split into two main signal sets: VID\_IN and VID\_OUT . Both signal sets consist of a 16-bit data bus, two frame sync signals, and a data clock. VID\_IN connects to the video decoder and all camera interfaces. VID\_IN connects only to the PPI0 of the EZ-KIT Lite. VID\_OUT connects to the video encoder and flat panel display interface. On the expansion interface, VID\_OUT connects to either PPI0 or PPI1 of the EZ-KIT Lite.

## A-V EZ-Extender Hardware Reference

Figure 2-1. A-V EZ-Extender Block Diagram

<!-- image -->

## System Architecture

Table 2-1 summarizes the signals coming and going on the expansion interface connectors.

Table 2-1. Signals of Expansion Interface Connectors

| Net/Bus Name (Direction) | Blackfin A-V EZ-Extender Function | Relevant Configuration Jumpers |
| - | - | - |
| PPI0_D[0:15] (Bi) | Connects the processor's PPI0 data pins to the VID_IN_D[0:15] or VID_OUT_D[0:15] buses, depend- ing on the jumper settings. This allows PPI0 to interface with all video interfaces on the board. The bus can be bidirectional, where the direction is fixed with a jumper or controlled by a flag pin. | JP5.3/4 , JP9.2/4/6 |
| PPI0_CLK (Output) | The clock related to the data on PPI0 . This can come from an on-board oscillator, one of the video interfaces, or a socket that allows a user-supplied oscillator. | JP4.1/2 , JP4.3/4 , JP4.5/6 , JP4.7/8 |
| PPI0_SYNC1 (Bi) | The frame sync signal going to the processor's PPI0_SYNC1 pin. The signal behaves as HSYNC or HREF for the video interfaces. The signal also can be used to drive the FPDI's HS signal. The signal can be bidirec- tional, where the direction is fixed with a jumper or con- trolled by a flag pin. | JP6.1/3/5 , JP8.1/3/5 , JP8.7/8 |
| PPI0_SYNC2 (Bi) | The frame sync signal going to the processor's PPI0_SYNC2 pin. The signal behaves as VSYNC or VREF for the video interfaces. In addition, the signal can drive the FPDI's VS signal. The signal can be bidirectional, where the direction is fixed with a jumper or controlled by a flag pin. | JP6.2/4/6 , JP8.2/4/6 , JP8.7/8 |
| PPI1_D[0:15] (Bi) | Connects the processor's PPI1 data pins to the VID_OUT_D[0:15] bus. The VID_OUT_D[0:15] bus interfaces with the output video interfaces (FPDI and video encoder). The bus can be bidirectional but intended to be an input. Changing the direction is necessary only for test purposes and allows PPI0 to loop-back to PPI1 . Note: D2 , D3 , and D10 of the bus have other functions (follows). | JP5.3/4 , JP5.5/6 , JP3.9/10 , JP3.3/5/7 JP3.4/6/8 |

## A-V EZ-Extender Hardware Reference

Table 2-1. Signals of Expansion Interface Connectors (Cont'd)

| Net/Bus Name (Direction) | Blackfin A-V EZ-Extender Function | Relevant Configuration Jumpers |
| - | - | - |
| PPI1_D10 (Bi) | The multifunction net that typically functions as the D10 pin of PPI1 but, with a jumper, also can connect to the PDWN input of the OmniVision and Kodak camera inter- faces. | JP3.9/10 , JP5.3/4 , JP5.5/6 |
| PPI1_D2 (Bi) | The multifunction net typically functions as the D2 pin of PPI1 but also can function as the data signal for the pro- cessor's 2-wire interface (TWI). Used to program the internal configuration registers of most video interfaces. | JP3.3/5/7 , JP5.3/4 , JP5.5/6 |
| PPI1_D3 (Bi) | The multifunction net typically functions as the D2 pin of PPI1 but also can function as the data signal for the pro- cessor's TWI. Used to program the internal configuration registers of most video interfaces. | JP3.4/6/8 , JP5.3/4 , JP5.5/6 |
| FLAG_SDA (Bi) | In systems whose processor does not have a TWI, the sig- nal connects to one of the processor's flag pins to emulate the TWI data pin and configure the internal registers of most video interfaces. | JP3.3/5/7 |
| FLAG_SCL_DIR_ CTRL (Input) | In systems whose processor does not have a TWI, the sig- nal connects to one of the processor's flag pins to emulate the TWI clock signal and configure the internal registers of most video interfaces. | JP3.4/6/8 |
| PPI1_CLK (Output) | The clock driving the EZ-KIT Lite's PPI1 clock input. The source of this clock can be PPI0_CLK , the on-board 27 MHz oscillator, or a socket accepting oscillators of other frequencies. | JP4.1/2 , JP4.3/4 , JP4.5/6 , JP4.7/8 |
| PPI1_FS1 (Input) | The signal driven to the HS signal of the FPDI. The out- put going to the FPDI can be disabled by a jumper. | JP8.1/3/5 , JP8.7/8 |
| PPI1_FS2 (Input) | The signal driven to the VS signal of the FPDI. The out- put going to the FPDI can be disabled by a jumper. | JP8.2/4/6 , JP8.7/8 |
| SNAPSHOT_FODD_ SSEL (Bi) | The audio codec's SPI slave select signal; also can connect to the SNAPSHOT input of the Kodak interface or the FODD output of the OmniVision interface. | JP3.21/22 |
| SCK (Input) | The SPI serial clock used to program the control register of the AD1836A audio codec. |  |

Table 2-1. Signals of Expansion Interface Connectors (Cont'd)

| Net/Bus Name (Direction) | Blackfin A-V EZ-Extender Function | Relevant Configuration Jumpers |
| - | - | - |
| MOSI (Output) | The SPI serial output data signal used to program the control register of the AD1836A audio codec. |  |
| MISO (Output) | The SPI serial input data signal used to read the control register of the AD1836A audio codec. |  |
| RSCLK0 (Bi) | The processor's SPORT0 receive clock signal connected to the serial clock on the digital side of the audio codec's analog input. In I 2 S mode, the signal can connect to the TSCLK0 net. | JP7.1/2 |
| RFS0 (Bi) | The processor's SPORT0 receive frame sync signal con- nected to the frame sync on the digital side of the audio codec's analog input. In I 2 S mode, the signal can connect to the TFS0 net. | JP7.1/2 |
| DR0PRI (Output) | A connection to the data output of the audio codec; can be disconnected with a jumper if needed for another pur- pose. | JP7.3/4 |
| DR0SEC (Output) | A secondary connection to the data output of the audio codec. Can be disconnected with a jumper if needed for another purpose. | JP7.5/6 |
| TSCLK0 (Bi) | The processor's SPORT0 transmit clock signal, connects to the serial clock on the digital side of the audio codec's analog output. In I 2 S mode, the signal can connect to the RSCLK0 net. | JP7.1/2 |
| TFS0 (Bi) | The processor's SPORT0 transmit frame sync signal. Con- nects to the frame sync on the digital side of the audio codec's analog output. In I 2 S mode, the signal can con- nect to the RFS0 net. | JP7.1/2 |
| DT0PRI (Input) | A connection to the data input of the audio codec. |  |
| DT0SEC (Input) | A secondary connection to the data input of the audio codec. |  |

## Jumpers

Before using the Blackfin A-V EZ-Extender, follow the procedure in 'A-V EZ-Extender Setup' on page 1-2.

Figure 2-2. Jumper Locations

<!-- image -->

Figure 2-2 shows the jumper header locations. The jumper headers are divided to show each jumper's placement and rotation. The jumpers are described by the pins of the header on which the jumpers can be placed.

For example, JP3.4/6/8 refers to a single jumper that can be placed across pins 4 and 6 (or pins 6 and 8 ) of JP3 . The dark pin indicates pin 1 of each header.

## Video Test Loopback Jumpers (JP1.1/2, JP1.3/4, JP1.5/6)

For test purposes only, the video test jumpers loop-back the video encoder's output signals to the video decoder's input signals. By default, none of the video test loopback jumpers are installed.

## Connector Voltage Selection Jumper (JP2)

The camera module and LCD display interfaces can be powered via the extender. The actual voltage of the interfaces, 3.3V or 5V, is determined by the JP2 jumper's placement (see Table 2-2).

Table 2-2. Jumper Locations and Connector Voltages

| Jumper Location | Connector Voltage |
| - | - |
| JP2.1/2 | 3.3V |
| JP2.2/3 | 5V |
| Not installed | No power |

## TWI Source Selection Jumpers (JP3.3/5/7, JP3.4/6/8)

Due to the fact that some Blackfin processors feature a built-in 2-wire interface (TWI), while others need to emulate the interface with programmable flags, two jumpers are provided to plug the A-V EZ-Extender to both TWI sources (see Table 2-3).

Table 2-3. Jumper Locations and TWI Interface Sources

| Jumper Location | TWI Interface Source |
| - | - |
| JP3.3/5 and JP3.4/6 | Programmable flags |
| JP3.5/7 and JP3.6/8 | 2-wire interface of the processor |

## PDWN Connect Jumper (JP3.9/10)

Depending on the application, the PDWN pin of the OmniVision and Kodak cameras can be left floating or controlled by a flag pin (see Table 2-4).

Table 2-4. PWDN Pin Connections

| JP3.9/10 Jumper | PDWN Connection |
| - | - |
| Uninstalled | PDWN is not used and, by default, the cameras function in standard mode |
| Installed | The PDWN functionality of the cameras is controlled by a flag pin of the processor. |

## Decoder HSYNC Disconnect Jumper (JP3.11/12)

To connect the horizontal sync signal of the video decoder to the PPI0 frame sync signal of the processor, install jumper JP3.11/12 ; otherwise, the decoder's horizontal sync is disconnected.

## Decoder VSYNC Connect Jumper (JP3.13/14)

To connect the vertical sync signal of the video decoder to the PPI0 frame sync signal of the processor, install jumper JP3.13/14 ; otherwise, the decoder's vertical sync is disconnected.

## Encoder HREF Connect Jumper (JP3.15/16)

To connect the horizontal sync signal of the video encoder to the PPI0 frame sync signal of the processor, install jumper JP3.15/16 ; otherwise, the encoder's horizontal reference is disconnected.

## Encoder VSYNC Connect Jumper (JP3.17/18)

To connect the vertical sync signal of the video encoder to the PPI0 frame sync signal of the processor, install jumper JP3.17/18 ; otherwise, the encoder's vertical sync is disconnected.

## Decoder Output Enable Jumper (JP3.19/20)

When installed, jumper JP3.19/20 enables the video decoder's data output signals on the VID\_IN bus.

## SNAPSHOT\_FODD Disconnect Jumper (JP3.21/22)

The SNAPSHOT\_FODD net of the Blackfin A-V EZ-Extender is a general-purpose flag pin. The flag pin connects to SNAPSHOT (the Kodak camera evaluation board's signal) and FODD (the OmniVision camera evaluation board' control signal). Do not install the jumper unless the processor needs to control these signals. The flag pin also connects to the SPI select pin of the AD1836A audio codec-do not install JP3.21/22 when using the audio interfaces.

## PPI Clock Setup Jumpers (JP4.1/2, JP4.3/4, JP4.5/6, JP4.7/8)

The PPI\_CLK signals of PPI0 and PPI1 are configured by the clock setup jumpers (see Table 2-5). For more information, refer to Figure 2-1 on page 2-4.

Table 2-5. PPI Clock Setup Jumper Results

| Jumper Location | Result |
| - | - |
| JP4.1/2 | Connects EXT_VID_CLK to the on-board 27 MHz oscillator. For more infor- mation about the EXT_VID_CLK signal, see the JP4.3/4 description. |
| JP4.3/4 | Connects PPI0_CLK to the EXT_VID_CLK net. The EXT_VID_CLK net is the external clock, which drives the input clock of all three camera module con- nectors, plus the flat panel display connector. Depending on the JP4 jumper installation, EXT_VID_CLK can be generated by the PIXEL_CLK net, the VDEC_CLKOUT net, a socket ( U8 ), or the on-board 27 MHz oscillator. |
| JP4.5/6 | Connects VDEC_CLKOUT to PPI0_CLK ; VDEC_CLKOUT drives the PPI0 clock when the video decoder is used. |
| JP4.7/8 | Connects the PIXEL_CLK net, which is an output from the three camera inter- faces, to PPI0_CLK . |

## PPI0 D8-15 Enable Jumper (JP5.1/2)

The JP5.1/2 jumper, when is not installed, disables the upper eight bits of the PPI0 data bus. This allows the signals connected to the upper eight bits of the PPI data bus of the EZ-KIT Lite to be used elsewhere on the board.

To disable and re-use the upper eight bits of the VID\_IN and PPI0 data busses, install JP5.1/2 .

## VID\_OUT Data Bus Control Jumpers (JP5.3/4, JP5.5/6)

The JP5.3/4 and JP5.5/6 jumpers are used together to set up the direction of and enable/disable the VID\_OUT data bus drivers. Table 2-6 shows different combinations of JP5.3/4 and JP5.5/6 .

Table 2-6. Video Out Data Bus Control Jumper Combinations

| JP5.3/4 | JP5.5/6 | VID_OUT Status |
| - | - | - |
| Uninstalled | Uninstalled | VID_OUT , PPI1 are all not driven; PPI0 depends on the state of JP9.2/4/6 |
| Uninstalled | Installed | PPI1 drives VID_OUT |
| Installed | Uninstalled | PPI0 drives VID_OUT |
| Installed | Installed | PPI0 drives VID_OUT , and VID_OUT drives PPI1 (loop-back mode) |

## PPI0\_SYNC1 Direction Setup Jumper (JP6.1/3/5)

The direction of the PPI0\_SYNC1 signal can be either fixed or programmed, depending on the state of a general-purpose flag. Table 2-7 shows how to set up the PPI0\_SYNC1 direction.

Table 2-7. Setting Direction of PPI0\_SYNC1 (JP6.1/3/5)

| Jumper Location | PPI0_SYNC1 Direction |
| - | - |
| JP6.1/3 | Controlled by a flag pin |
| JP6.3/5 | Input to the processor |
| Uninstalled | Output from the processor |

## PPI0\_SYNC2 Direction Setup Jumper (JP6.2/4/6)

The direction of the PPI0\_SYNC2 signal can be either fixed or programmed, depending on the state of a general-purpose flag. Table 2-8 shows how to set the PPI0\_SYNC2 direction.

Table 2-8. Setting Direction of PPI0\_SYNC2 (JP6.2/4/6)

| Jumper Location | PPI0_SYNC2 Direction |
| - | - |
| JP6.2/4 | Controlled by a flag pin |
| JP6.4/6 | Input to the processor |
| Uninstalled | Output from the processor |

## I 2 S Enable Jumper (JP7.1/2)

When JP7.1/2 is installed, the SPORT signals are routed for I 2 S SPORT communication protocol mode. To accomplish this, the receive and transmit clocks of the processor are driven by the output clock of the AD1836A audio codec. The same is done for the frame sync signals.

## SPORT Data Connect Jumpers (JP7.3/4, JP7.5/6)

The JP7.3/4 and JP7.5/6 jumpers connect data output pins ( ASDATA1 and ASDATA2 ) of the audio codec to the primary and secondary SPORT data input pins of the processor. The audio codec is driving these pins; with the help of the JP7.3/4 and JP7.5/6 jumpers, the processor's pins can be re-used when the codec is disabled.

## VID\_OUT Bus SYNC Source Select Jumpers (JP8.1/3/5, JP8.2/4/6)

The source of the PPI frame sync signals depends on the PPI port driving the VID\_OUT bus. When using PPI0 , place the jumpers at JP8.1/3 and JP8.2/4 . When using PPI1 , place the jumpers at JP8.3/5 and JP8.4/6 .

## VID\_OUT Bus SYNC Enable Jumper (JP8.7/8)

To enable the VID\_OUT frame sync signals, install JP8.7/8 .

## AV\_RESET Source Jumper (JP9.1/3/5)

The source of ICs reset on the Blackfin A-V EZ-Extender is controlled by either a flag pin or a system reset; the latter also resets the Blackfin processor (see Table 2-9).

Table 2-9. Jumper Reset Sources

| Jumper Location | Reset Source |
| - | - |
| JP9.1/3 | Flag pin multiplexed with PPI1_D11 |
| JP9.3/5 | System reset generator |
| Uninstalled | ICs are not reset |

## PPI0\_D Direction Setup Jumper (JP9.2/4/6)

The direction of the PPI0\_D[15:0] signals can be a fixed direction or can be programmed, depending on the state of a general-purpose flag. Table 2-10 shows how to set up the PPI0\_D[15:0] direction.

Table 2-10. Setting Direction of PPI0\_D[15:0] (JP9.2/4/6)

| Jumper Location | PPI0_D[15:0] Direction |
| - | - |
| JP9.2/4 | Controlled by a flag pin |
| JP9.4/6 | Input to the processor |
| Uninstalled | Output from the processor |

## Audio Loopback Jumpers (JP10.1/2, JP10.3/4)

The JP10.1/2 and JP10.3/4 jumpers loop-back audio input to output for test purposes and should not be installed.

## Jumpers

## A A-V EZ-EXTENDER BILL OF MATERIALS

The bill of materials corresponds to 'A-V EZ-Extender Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | SN74AHC1G00 SOT23-5 | U9 | TI | SN74AHC1G00DBVR |
| 2 | 1 | 12.288MHZ OSC003 | U18 | DIGI-KEY | SG-8002CA-PCC-ND (12.288M) |
| 3 | 5 | SN74LVC1G125 SOT23-5 | U15,U17,U19,U29- 30 | TI | 74LVC1G125DBVRE4 |
| 4 | 1 | 27MHZ OSC003 | U1 | DIGI-KEY | SG-8002CA-PCC-ND (27.00M) |
| 5 | 1 | SN74LVC1G32 SOT23-5 | U6 | TI | SN74LVC1G32DBVRE4 |
| 6 | 1 | 74LVTH16244MT D TSSOP48 | U10 | FAIRCHILD | 74LVTH16244MTD |
| 7 | 3 | 74LVTH16245MT D TSSOP48 | U11,U14,U16 | FAIRCHILD | 74LVTH16245MTD |
| 8 | 1 | ADP3336ARMZ MSOP8 | VR1 | ANALOG DEVICES | ADP3336ARMZ-REE |
| 9 | 1 | 10MA AD1580BRTZ SOT23D | D1 | ANALOG DEVICES | AD1580BRTZ-REEL7 |
| 10 | 3 | AD8061ARTZ SOT23-5 | U3-5 | ANALOG DEVICES | AD8061ARTZ-REEL |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 11 | 8 | AD8606ARZ SOIC8 | U20-23,U25-28 | ANALOG DEVICES | AD8606ARZ |
| 12 | 1 | AD1836AASZ MQFP52 | U24 | ANALOG DEVICES | AD1836AASZ |
| 13 | 1 | ADV7179KCPZ LFCSP40 | U7 | ANALOG DEVICES | ADV7179KCPZ |
| 14 | 1 | ADV7183BKSTZ LQFP80 | U2 | ANALOG DEVICES | ADV7183BKSTZ |
| 15 | 1 | DIP 8 DIP8SOC | U8 | MILL-MAX | 614-43-308-31-007000 |
| 16 | 3 | 0.05 45x2 CON018 | P1-3 | SAMTEC | TFC-145-32-F-D |
| 17 | 3 | .05 45X2 CON019 | J1-3 | SAMTEC | SFC-145-T2-F-D-A |
| 18 | 1 | RCA 3X2 CON024 | J7 | SWITCH- CRAFT | PJRAS3X2S01X |
| 19 | 5 | IDC 3X2 IDC3X2_SMT | JP1,JP5-7,JP9 | SAMTEC | TSM-103-01-T-DV |
| 20 | 1 | IDC 16X2 IDC16X2RASOC | J4 | SAMTEC | SSW-116-02-F-D-RA |
| 21 | 1 | IDC 13X2 IDC13X2_M_SMT | JP3 | SAMTEC | TSM-113-01-T-DV |
| 22 | 2 | IDC 4X2 IDC4X2_M_SMT | JP4,JP8 | SAMTEC | TSM-104-01-T-DV |
| 23 | 1 | FPDI 31PIN CON034 | P6 | FCI | 68737-428HLF |
| 24 | 1 | IDC 13x2RA IDC13x2_F_RA | J6 | SAMTEC | SSW-113-02-F-D-RA |
| 25 | 1 | IDC 3X1 IDC3X1 | JP2 | FCI | 90726-403HLF |
| 26 | 1 | IDC 2X2 IDC2X2 | JP10 | SULLINS | PBC02DAAN |
| 27 | 8 | 0.22UF 25V 10% 0805 | C73,C85,C101, C112,C120-121, C135,C138 | AVX | 08053C224FAT |
| 28 | 1 | 33 1/10W 5% 0805 | R49 | VISHAY | CRCW080533R0JNEA |

## A-V EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 29 | 1 | 1.5K 1/10W 5% 0805 | R1 | VISHAY | CRCW08051K50FKEA |
| 30 | 6 | 10UF 16V 10% B | CT1-4,CT12-13 | AVX | TAJB106K016R |
| 31 | 5 | 600 100MHZ 200MA 0603 | FER4-8 | DIGI-KEY | 490-1014-2-ND |
| 32 | 4 | 600 100MHZ 500MA 1206 | FER1-3,FER9 | STEWARD | HZ1206B601R-10 |
| 33 | 10 | 10UF 16V 20% CAP002 | CT5-11,CT14-16 | PANASONIC | EEE1CA100SR |
| 34 | 2 | 22 1/10W 5% 0805 | R53,R55 | VISHAY | CRCW080522R0JNEA |
| 35 | 6 | 0.68UH 10% 0805 | L1-3,L7-9 | MURATA | LQM21NNR68K10D |
| 36 | 1 | .082UF 50V 5% 0805 | C5 | AVX | 08055C823JAT2A |
| 37 | 3 | 2.2UH 10% 0805 | L4-6 | DIGI-KEY | 490-1119-2-ND |
| 38 | 4 | 22 125MW 5% RNS001 | RN1-4 | CTS | 744C083220JP |
| 39 | 1 | 147.0K 1/10W 1% 0805 | R36 | DIGI-KEY | 311-147KCRTR-ND |
| 40 | 1 | 76.8K 1/10W 1% 0805 | R38 | DIGI-KEY | 311-76.8KCRTR-ND |
| 41 | 1 | 1.2K 1/16W 5% 0402 | R42 | PANASONIC | ERJ-2GEJ122X |
| 42 | 57 | 0.1UF 16V 10% 0603 | C1,C4,C7-8,C10-15, C17,C19,C22-23, C26,C30,C32-34, C37-38,C40,C43-44, C46-49,C51-57, C60-69,C75-76,C78, C81,C99,C115, C124,C130-132, C144-145 | AVX | 0603YC104KAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 43 | 11 | 0.01UF 16V 10% 0603 | C2-3,C6,C16,C25, C29,C36,C41,C50, C58,C110 | AVX | 0603YC103KAT2A |
| 44 | 5 | 10UF 10V +80/-20% 0805 | C42,C45,C59, C79-80 | PANASONIC | ECJ-2FF1A106Z |
| 45 | 2 | 1UF 16V 10% 0603 | C27,C39 | PANASONIC | ECJ-1VB1C105K |
| 46 | 12 | 330PF 50V 5% 0603 | C18,C20-21,C28, C31,C35,C98,C104, C107-108,C133, C137 | AVX | 06035A331JAT2A |
| 47 | 3 | 22 1/10W 5% 0603 | R146-148 | VISHAY | CRCW060322R0JNEA |
| 48 | 19 | 10K 1/10W 5% 0603 | R3-4,R10,R32,R37, R44-45,R47,R51, R54,R56-60,R107, R141,R149-150 | VISHAY | CRCW060310K0JNEA |
| 49 | 2 | 100K 1/10W 5% 0603 | R39-40 | VISHAY | CRCW0603100KJNEA |
| 50 | 8 | 0 1/10W 5% 0603 | R2,R15,R20,R25, R111,R115,R130, R135 | PHYCOMP | 232270296001L |
| 51 | 1 | 10 1/10W 5% 0603 | R143 | VISHAY | CRCW060310R0JNEA |
| 52 | 6 | 1K 1/10W 5% 0603 | R13-14,R18-19,R23- 24 | DIGI-KEY | 311-1.0KGRTR-ND |
| 53 | 4 | 237.0 1/10W 1% 0603 | R64,R70,R106,R110 | DIGI-KEY | 311-237HRTR-ND |
| 54 | 4 | 750.0K 1/10W 1% 0603 | R65,R69,R127,R129 | DIGI-KEY | 311-750KHRTR-ND |
| 55 | 6 | 11.0K 1/10W 1% 0603 | R82,R90,R93-94, R123,R126 | DIGI-KEY | 311-11.0KHRTR-ND |
| 56 | 12 | 5.49K 1/10W 1% 0603 | R75,R83,R86-87, R89,R99-101,R116, R119,R131-132 | DIGI-KEY | 311-5.49KHRTR-ND |

## A-V EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 57 | 6 | 3.32K 1/10W 1% 0603 | R81,R91-92,R95, R124-125 | DIGI-KEY | 311-3.32KHRTR-ND |
| 58 | 6 | 1.65K 1/10W 1% 0603 | R74,R84-85,R88, R117-118 | DIGI-KEY | 311-1.65KHRTR-ND |
| 59 | 6 | 49.9K 1/10W 1% 0603 | R96-97,R108-109, R137-138 | DIGI-KEY | 311-49.9KHRTR-ND |
| 60 | 6 | 604.0 1/10W 1% 0603 | R98,R102-104,R133, R136 | DIGI-KEY | 311-604HRTR-ND |
| 61 | 16 | 5.76K 1/10W 1% 0603 | R61-63,R67,R72-73, R76-77,R105,R120- 122,R128,R134, R139-140 | DIGI-KEY | 311-5.76KHRTR-ND |
| 62 | 8 | 120PF 50V 5% 0603 | C71,C74,C82-83, C127-128,C141, C143 | AVX | 06035A121JAT2A |
| 63 | 12 | 100PF 50V 5% 0603 | C77,C91-92,C97, C105-106,C109, C118,C129,C134, C13 | AVX | 06035A101JAT2A |
| 64 | 10 | 1000PF 50V 5% 0603 | C9,C24,C72,C86, C93,C100,C103, C111,C117,C119 | PANASONIC | ECJ-1VC1H102J |
| 65 | 6 | 220PF 50V 5% 0603 | C87,C94-96, C125-126 | PANASONIC | ECJ-1VC1H221J |
| 66 | 6 | 680PF 50V 5% 0603 | C84,C88-90, C122-123 | PANASONIC | ECJ-1VC1H681J |
| 67 | 6 | 2200PF 50V 5% 0603 | C102,C113-114, C116,C140,C142 | PANASONIC | ECJ-1VB1H222K |
| 68 | 7 | 33.0 1/10W 1% 0603 | R5,R8,R33,R68, R142,R144-145 | DIGI-KEY | 311-33.0HRTR-ND |
| 69 | 6 | 2.74K 1/10W 1% 0603 | R71,R78-80, R112-113 | DIGI-KEY | 311-2.74KHRTR-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 70 | 12 | 75.0 1/10W 1% 0603 | R11-12,R16-17,R21- 22,R26-31 | DALE | CRCW060375R0FKEA |
| 71 | 1 | 680 1/8W 5% 1206 | R114 | VISHAY | CRCW1206680RFNEA |
| 72 | 1 | 150.0 1/8W 1% 1206 | R41 | VISHAY | CRCW1206150RFKEA |
| 73 | 1 | GREEN LED001 | LED1 | PANASONIC | LN1361CTR |
| 74 | 2 | 3.5MM DUAL_STEREO CON066 | J8-J9 | SWITCH- CRAFT | 35RAPC7JS |
| 75 | 1 | 3.5MM STEREO_JACK CON_SJ-3523-SMT | J10 | DIGI-KEY | CP-3523SJCT-ND |

1

2

3

4

A

A

B

C

## Schematic Blackfin A-V  EZ-Extender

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

P1\_5

P1\_7

P1\_9

P1\_11

P1\_13

P1\_15

P1\_17

P1\_19

P1\_21

P1\_23

P1\_25

P1\_27

P1\_29

P1\_31

P1\_33

P1\_35

P1\_39

P1\_41

P1\_43

P1\_45

P1\_47

P1\_49

P1\_51

P1\_53

P1\_55

P1\_57

P1\_59

P1\_61

P1\_63

P1\_65

P1\_67

P1\_69

PPI0\_D1

PPI0\_D3

P1\_77

P1\_79

P1\_81

P1\_83

P1\_85

5V

C45

10UF

0805

5V

A

Bottom Of Board

P1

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

CON018

C46

0.1UF

0603

A

P1\_6

P1\_8

P1\_10

P1\_12

P1\_14

P1\_16

P1\_18

P1\_20

P1\_22

P1\_24

P1\_26

P1\_28

P1\_30

P1\_32

P1\_34

P1\_36

P1\_40

P1\_42

P1\_44

P1\_46

P1\_48

P1\_50

P1\_52

P1\_54

P1\_56

P1\_58

P1\_60

P1\_62

P1\_64

P1\_66

P1\_68

P1\_70

PPI0\_D0

PPI0\_D2

P1\_76

P1\_78

P1\_80

P1\_82

P1\_84

P1\_86

Expanison Connector PPI0\_D0

PPI0\_D2

P1\_6

P1\_8

P1\_10

P1\_12

P1\_14

P1\_16

P1\_18

P1\_20

P1\_22

P1\_24

P1\_26

P1\_28

P1\_30

P1\_32

P1\_34

P1\_36

P1\_40

P1\_42

P1\_44

P1\_46

P1\_48

P1\_50

P1\_52

P1\_54

P1\_56

P1\_58

P1\_60

P1\_62

P1\_64

P1\_66

P1\_68

P1\_70

P1\_76

P1\_78

P1\_80

P1\_82

P1\_84

P1\_86

Top Of Board

J1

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

P1\_5

P1\_7

P1\_9

P1\_11

P1\_13

P1\_15

P1\_17

P1\_19

P1\_21

P1\_23

P1\_25

P1\_27

P1\_29

P1\_31

P1\_33

P1\_35

P1\_39

P1\_41

P1\_43

P1\_45

P1\_47

P1\_49

P1\_51

P1\_53

P1\_55

P1\_57

P1\_59

P1\_61

P1\_63

P1\_65

P1\_67

P1\_69

P1\_77

P1\_79

P1\_81

P1\_83

P1\_85

B

EXPANSION INTERFACE (TYPE B)

P1\_[5:86]

SCK

PPI0\_SYNC1

DR0SEC

DR0PRI

RFS0

RSCLK0

PPI0\_D1

PPI0\_D3

P2\_23

R149

10K

0603

FLAG\_SDA

PPI0\_CLK

PPI0\_D4

PPI0\_D6

PPI0\_D8

PPI0\_D10

PPI0\_D12

PPI0\_D14

P2\_5

P2\_7

P2\_11

P2\_15

P2\_17

P2\_19

P2\_21

P2\_23

P2\_27

P2\_29

P2\_31

P2\_33

P2\_55

P2\_59

P2\_61

P2\_63

P2\_65

P2\_67

P2\_69

P2\_71

P2\_73

P2\_77

P2\_79

P2\_81

P2\_83

P2\_85

3.3V

C59

10UF

0805

Bottom Of Board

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

CON018

C48

0.1UF

0603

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

C

3.3V

P2\_6

P2\_8

P2\_16

P2\_18

P2\_20

P2\_22

P2\_26

P2\_28

P2\_30

P2\_32

P2\_34

P2\_60

P2\_62

P2\_64

P2\_66

P2\_68

P2\_70

P2\_72

P2\_74

P2\_78

P2\_80

P2\_82

P2\_84

P2\_86

C

PPI0\_D5

PPI0\_D7

PPI0\_D9

PPI0\_D11

PPI0\_D13

PPI0\_D15

MOSI

MISO

PPI0\_SYNC2

DT0SEC

DT0PRI

TFS0

TSCLK0

Expanison Connector 2

Title Top Of Board J2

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

20 Cotton Road

Nashua, NH 03063

P2\_6

P2\_8

P2\_16

P2\_18

P2\_20

P2\_22

P2\_26

P2\_28

P2\_30

P2\_32

P2\_34

P2\_60

P2\_62

P2\_64

P2\_66

P2\_68

P2\_70

P2\_72

P2\_74

P2\_78

P2\_80

P2\_82

P2\_84

P2\_86

ANALOG

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

EXPANSION INTERFACE (1, 2)

Board No.

A0193-2004

07-06-2011\_15:16

Sheet

Size

C

Date MOSI

MISO

PPI0\_SYNC2

DT0SEC

DT0PRI

TFS0

TSCLK0

SNAPSHOT\_FODD\_SSEL

FLAG\_SCL\_DIR\_CTRL

PPI0\_D5

PPI0\_D7

PPI0\_D9

PPI0\_D11

PPI0\_D13

PPI0\_D15

D

D

P2\_5

P2\_7

P2\_11

P2\_15

P2\_17

P2\_19

P2\_21

P2\_23

P2\_27

P2\_29

P2\_31

P2\_33

P2\_55

P2\_59

P2\_61

P2\_63

P2\_65

P2\_67

P2\_69

P2\_71

P2\_73

P2\_77

P2\_79

P2\_81

P2\_83

P2\_85

PPI0\_D4

PPI0\_D6

PPI0\_D8

PPI0\_D10

PPI0\_D12

PPI0\_D14

2

P2\_[5:86]

SCK

PPI0\_SYNC1

DR0SEC

DR0PRI

RFS0

RSCLK0

FLAG\_SDA

PPI0\_D[15:0]

Rev

2.1

12

of

1

2

3

4

1

2

3

4

PPI1\_CLK

PPI1\_D1

PPI1\_D3

PPI1\_D5

PPI1\_D7

PPI1\_D9

PPI1\_D11

PPI1\_D13

PPI1\_D15

PPI1\_FS1

3.3V

C80

10UF

0805

C81

0.1UF

0603

A

A

P3\_5

P3\_7

P3\_29

P3\_31

P3\_33

P3\_35

P3\_37

P3\_39

P3\_45

P3\_47

P3\_49

P3\_51

P3\_53

P3\_55

P3\_57

P3\_59

P3\_61

P3\_63

P3\_67

P3\_69

P3\_71

P3\_73

P3\_75

P3\_77

P3\_79

P3\_81

P3\_83

P3\_85

P3\_89

5V

C79

10UF

0805

Bottom Of Board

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

CON018

C78

0.1UF

0603

5V

P3\_6

P3\_8

P3\_28

P3\_32

P3\_34

P3\_36

P3\_38

P3\_42

P3\_46

P3\_48

P3\_50

P3\_52

P3\_54

P3\_56

P3\_58

P3\_60

P3\_62

P3\_64

P3\_68

P3\_70

P3\_72

P3\_74

P3\_76

P3\_78

P3\_80

P3\_82

P3\_84

P3\_86

P3\_90

PPI1\_D0

PPI1\_D2

PPI1\_D4

PPI1\_D6

PPI1\_D8

PPI1\_D10

PPI1\_D12

PPI1\_D14

RESET

PPI1\_FS2

PPI1\_D0

PPI1\_D2

PPI1\_D4

PPI1\_D6

PPI1\_D8

PPI1\_D10

PPI1\_D12

PPI1\_D14

B

## EXPANSION INTERFACE (TYPE B)

3.3V

Expanison Connector 2

P3\_6

P3\_8

P3\_28

P3\_32

P3\_34

P3\_36

P3\_38

P3\_42

P3\_46

P3\_48

P3\_50

P3\_52

P3\_54

P3\_56

P3\_58

P3\_60

P3\_62

P3\_64

P3\_68

P3\_70

P3\_72

P3\_74

P3\_76

P3\_78

P3\_80

P3\_82

P3\_84

P3\_86

P3\_90

B

Top Of Board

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

P3\_5

P3\_7

P3\_29

P3\_31

P3\_33

P3\_35

P3\_37

P3\_39

P3\_45

P3\_47

P3\_49

P3\_51

P3\_53

P3\_55

P3\_57

P3\_59

P3\_61

P3\_63

P3\_67

P3\_69

P3\_71

P3\_73

P3\_75

P3\_77

P3\_79

P3\_81

P3\_83

P3\_85

P3\_89

PPI1\_D1

PPI1\_D3

PPI1\_D5

PPI1\_D7

PPI1\_D9

PPI1\_D11

PPI1\_D13

PPI1\_D15

PPI1\_FS1

PPI1\_D[15:0]

P3\_[1:90]

PPI1\_CLK

C

DEC\_DATA\_OE

C

3.3V

R37

10K

0603

FLAG\_SDA

SDA

PPI1\_D2

PWDN

VDEC\_HS

VDEC\_VS

VENC\_HREF

VENC\_VSYNC

SNAPSHOT\_FODD

Title

Size

C

Date

5V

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

JP3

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

IDC13X2\_M\_SMT

9 Jumpers

ANALOG

POWER

LED1

GREEN

LED001

R114

680

1206

FLAG\_SCL\_DIR\_CTRL

SCL

PPI1\_D3

to TWI of ADSP-BF537 EZ-KIT Lite

PPI1\_D10

VID\_IN\_SYNC1\_HREF

VID\_IN\_SYNC2\_VSYNC

SNAPSHOT\_FODD\_SSEL

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

EXPANSION INTERFACE (3)

Board No.

A0193-2004

07-06-2011\_15:16

Sheet

3.3V

D

D

5V

3

of Rev

2.1

12

1

2

3

4

1

2

3

4

VID\_IN\_D[15:0]

3.3V

C62

0.1UF

0603

74LVTH16245MTD

A

VID\_IN\_D0

VID\_IN\_D1

VID\_IN\_D2

VID\_IN\_D3

VID\_IN\_D4

VID\_IN\_D5

VID\_IN\_D6

VID\_IN\_D7

VID\_IN\_D8

VID\_IN\_D9

VID\_IN\_D10

VID\_IN\_D11

VID\_IN\_D12

VID\_IN\_D13

VID\_IN\_D14

2

3

5

6

8

9

11

12

13

14

16

17

19

20

22

VID\_IN\_D15

PPI1\_D11

AV\_RESET

23

C56

0.1UF

0603

A

U11

1B1

1B2

1B3

1B4

1B5

1B6

1B7

1B8

2B1

2B2

2B3

2B4

2B5

2B6

2B7

2B8

1A1

47

1A2 46

1A3

44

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

T/R1

T/R2

OE1

OE2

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

1

24

48

25

74LVTH16245MTD

TSSOP48

3.3V

R46

10K

0603

DNP

R150

10K

0603

3.3V

C55

0.1UF

0603

SN74ALVTH16244

1

3

5

JP9

2

4

6

IDC3X2\_SMT

C61

0.1UF

0603

1

2

3

4

RN1

R1A

R2A

R3A

R4A

22

RNS001

VID\_IN\_DIR\_CTRL

PPI0\_HI\_EN

3.3V

R44

10K

0603

3.3V

C66

0.1UF

0603

SN74ALVTH16244

R1B

R2B

8

7

R3B

6

R4B 5

1

2

3

4

RN2

R1A

R2A

R3A

R4A

22

RNS001

FLAG\_SCL\_DIR\_CTRL

VID\_IN\_DIR\_CTRL

C76

0.1UF

0603

PPI0\_D0

PPI0\_D1

PPI0\_D2

PPI0\_D3

R1B

R2B

8

7

R3B

6

R4B 5

1

2

3

4

B

PPI0\_D4

PPI0\_D5

PPI0\_D6

PPI0\_D7

RN3

R1A

R2A

R3A

R4A

22

RNS001

B

R1B

R2B

8

7

R3B

6

R4B 5

1

2

3

4

PPI0\_D[15:0]

PPI0\_D8

PPI0\_D9

PPI0\_D10

PPI0\_D11

RN4

R1A

R2A

R3A

R4A

22

RNS001

JP5

1

3

5

R1B

R2B

8

7

R3B

6

R4B 5

2

4

6

IDC3X2\_SMT

PPI0\_D12

PPI0\_D13

PPI0\_D14

PPI0\_D15

3.3V

R54

10K

0603

R57

10K

0603

R59

10K

0603

PPI1\_D[15:0]

PPI0\_HI\_EN

PPI0\_EN

PPI1\_EN

C

C

PPI0\_EN

PPI0\_EN

PPI1\_EN

PPI0\_D0

PPI0\_D1

PPI0\_D2

PPI0\_D3

PPI0\_D4

PPI0\_D5

PPI0\_D6

PPI0\_D7

PPI0\_D8

PPI0\_D9

PPI0\_D10

PPI0\_D11

PPI0\_D12

PPI0\_D13

PPI0\_D14

PPI0\_D15

PPI1\_D0

PPI1\_D1

PPI1\_D2

PPI1\_D3

PPI1\_D4

PPI1\_D5

PPI1\_D6

PPI1\_D7

PPI1\_D8

PPI1\_D9

PPI1\_D10

PPI1\_D11

PPI1\_D12

PPI1\_D13

PPI1\_D14

PPI1\_D15

Title

Size

C

Date U10

47 1A1

46

1A2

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

1

48

25

24

1A3

1A4

2A1

2A2

2A3

2A4

3A1

3A2

3A3

3A4

4A1

4A2

4A3

4A4

OE1

OE2

OE3

OE4

74LVTH16244MTD

TSSOP48

U16

47

1A1

46 1A2

44

1A3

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

1

24

48

25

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

T/R1

T/R2

OE1

OE2

74LVTH16245MTD

TSSOP48

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

DATA ROUTING

Board No.

10-06-2011\_09:57

A0193-2004

D

2

1Y1

3

1Y2

5

1Y3

6

1Y4

8

2Y1

9

2Y2

11

2Y3

12

2Y4

13

3Y1

14

3Y2

16

3Y3

17

3Y4

19

4Y1

20

4Y2

22

4Y3

23

4Y4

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

VID\_OUT\_D0

VID\_OUT\_D1

VID\_OUT\_D2

VID\_OUT\_D3

VID\_OUT\_D4

VID\_OUT\_D5

VID\_OUT\_D6

VID\_OUT\_D7

VID\_OUT\_D8

VID\_OUT\_D9

VID\_OUT\_D10

VID\_OUT\_D11

VID\_OUT\_D12

VID\_OUT\_D13

VID\_OUT\_D14

VID\_OUT\_D15

VID\_OUT\_D0

VID\_OUT\_D1

VID\_OUT\_D2

VID\_OUT\_D3

VID\_OUT\_D4

VID\_OUT\_D5

VID\_OUT\_D6

VID\_OUT\_D7

VID\_OUT\_D8

VID\_OUT\_D9

VID\_OUT\_D10

VID\_OUT\_D11

VID\_OUT\_D12

VID\_OUT\_D13

VID\_OUT\_D14

VID\_OUT\_D15

D

VID\_OUT\_D[15:0]

Sheet

4

of Rev

2.1

12

1

2

3

4

1

2

3

4

VID\_IN\_SYNC1\_HREF

VID\_IN\_SYNC2\_VSYNC

VID\_OUT\_SYNC\_EN

VID\_OUT\_SYNC1

3.3V

C51

0.1UF

0603

OSC SOC

A

R53

22

0805

R55

22

0805

U15

1

2

4

SN74LVC1G125

SOT23-5

3.3V

C64

0.1UF

0603

SN74LVC1G125

A

2

3

5

6

8

9

11

12

13

14

16

17

19

20

22

U14

1B1

1B2

1B3

1B4

1B5

1B6

1B7

1B8

2B1

2B2

2B3

2B4

2B5

2B6

2B7

23

2B8

74LVTH16245MTD

TSSOP48

R146

22

0603

PPI0\_SYNC1

VID\_OUT\_SYNC1

PPI1\_FS1

VID\_OUT\_SYNC\_EN

3.3V

3.3V

C67

0.1UF

0603

SN74LVC1G125

C69

0.1UF

0603

SN74LVC1G125

1A1

47

1A2 46

1A3

44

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

T/R1

T/R2

OE1

OE2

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

1

24

48

25

PPI0\_SYNC1

PPI0\_SYNC2

VID\_IN\_SYNC1\_DIR\_CTL

VID\_IN\_SYNC1\_DIR\_CTL

VID\_IN\_SYNC2\_DIR\_CTL

VID\_OUT\_SYNC\_EN

VID\_OUT\_SYNC1\_HREF

VID\_OUT\_SYNC2

1

3

5

7

JP8

B

Video In Frame Sync Setup

3.3V

R56

10K

0603

U17

JP6

1

3

2

4

5

6

IDC3X2\_SMT

2 Jumpers

1

2

4

SN74LVC1G125

SOT23-5

3.3V

R58

10K

0603

Video Out Frame Sync Setup

2

PPI0\_SYNC2

4

6

8

IDC4X2\_M\_SMT

3 Jumpers

3.3V

C65

0.1UF

0603

74LVTH16245MTD

C68

0.1UF

0603

VID\_OUT\_SYNC2

PPI1\_FS2

3.3V

C63

0.1UF

0603

SN74LVC1G125

R51

10K

0603

B

R147

22

0603

FLAG\_SCL\_DIR\_CTRL

VID\_IN\_SYNC2\_DIR\_CTL

VID\_OUT\_SYNC2\_VSYNC

27MHZ\_CLK

C

PPI Clock Setup

U19

1

2

4

SN74LVC1G125

SOT23-5

EXT\_VID\_CLK

C

3.3V

R43

10K

0603

DNP

R148

22

0603

U8

1 OE/NC

DIP8SOC

3.3V

R48

10K

0603

JP4

1

3

5

OUT

2

4

6

7

8

IDC4X2\_M\_SMT

4 Jumpers TP9

R50

0

0805

R52

0

0805

Title

Size

C

Date

5

R49

33

0805

VDEC\_CLKOUT

PIXEL\_CLK

TP10

PPI0\_CLK

TP11

ANALOG

TP12

PPI1\_CLK

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

FS/CLK CONFIG

Board No.

07-06-2011\_15:16

A0193-2004

D

D

EXT\_VID\_CLK

Sheet

5

of Rev

2.1

12

1

2

3

4

1

2

3

4

AV\_RESET

SDA

EXT\_VID\_CLK

PWDN

SDA

SCL

EXT\_VID\_CLK

VID\_IN\_D0

VID\_IN\_D2

VID\_IN\_D4

VID\_IN\_D6

VID\_IN\_D8

VID\_IN\_D10

VID\_IN\_D12

VID\_IN\_D14

A

VID\_IN\_D1

VID\_IN\_D3

VID\_IN\_D5

VID\_IN\_D7

VID\_IN\_D9

Y0

Y2

Y4

Y6

PWDN

SDA

SCL

GND

GND

EXCLK

UV0

UV2

UV4

UV6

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

J6

CONN\_SUPPLY

1

VID\_IN\_D0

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

IDC13X2\_F\_RA

CONN\_SUPPLY

J4

VID\_IN\_D2

VID\_IN\_D4

VID\_IN\_D6

VID\_IN\_D8

1

Y1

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

Y3

Y5

Y7

RESET

FODD

HREF

VSYNC

PCLK

VIN

VIN

UV1

UV3

UV5

UV7

31

IDC16X2RASOC

VID\_IN\_D1

VID\_IN\_D3

VID\_IN\_D5

VID\_IN\_D7

VID\_IN\_D9

VID\_IN\_D11

VID\_IN\_D13

VID\_IN\_D15

VID\_IN\_D[15:0]

VID\_IN\_SYNC1\_HREF

VID\_IN\_SYNC2\_VSYNC

SCL

PIXEL\_CLK

SNAPSHOT\_FODD

see JP3

VID\_IN\_SYNC1\_HREF

VID\_IN\_SYNC2\_VSYNC

PIXEL\_CLK

B

Micron Interface

U9

4

SN74AHC1G00

SOT23-5

OmniVision Interface

B

1

2

AV\_RESET

3.3V

C60

0.1UF

0603

SN74AHC1G00

C

<!-- image -->

Flat Panal Display Interface

CONN\_SUPPLY

P6

VCC1

VCC2

CK

HS

VS

R0

R1

R2

R3

R4

R5

G0

G1

G2

G3

G4

G5

B0

B1

B2

B3

B4

B5

ENAB

GND1

GND2

GND3

GND4

GND5

CON034

C

28

29

2

3

4

6

7

8

9

10

11

13

14

15

16

17

18

20

21

22

23

24

25

27

30

31

1

5

12

19

26

VID\_OUT\_D0

VID\_OUT\_D1

VID\_OUT\_D2

VID\_OUT\_D3

VID\_OUT\_D4

VID\_OUT\_D5

VID\_OUT\_D6

VID\_OUT\_D7

VID\_OUT\_D8

VID\_OUT\_D9

VID\_OUT\_D10

VID\_OUT\_D11

VID\_OUT\_D12

VID\_OUT\_D13

VID\_OUT\_D14

VID\_OUT\_D15

R9

10K

0603

DNP

EXT\_VID\_CLK

VID\_OUT\_SYNC1\_HREF

VID\_OUT\_SYNC2\_VSYNC

VID\_OUT\_D[15:0]

CONN\_SUPPLY

R4

R2

10K

0603

R7

10K

0603

DNP

0

0603

R6

10K

0603

DNP

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

PPI0 SETUP

Board No.

07-06-2011\_15:16

A0193-2004

D

Title

Size

C

Date

D

<!-- image -->

Sheet

6

of Rev

2.1

12

1

2

3

4

1

2

3

4

VIDEO\_AVIN1

VIDEO\_AVIN4

VIDEO\_AVIN5

VID\_OUT\_D[7:0]

27MHZ\_CLK

AV\_RESET

3.3V

C58

0.01UF

0603

C52

0.1UF

0603

ADV7179

U27

3.3V

R39

100K

0603

C50

0.01UF

0603

A

JP1

1

3

5

2

4

6

IDC3X2\_SMT

SDA

SCL

C57

0.1UF

0603

A

VID\_OUT\_D7

VID\_OUT\_D6

VID\_OUT\_D5

VID\_OUT\_D4

VID\_OUT\_D3

VID\_OUT\_D2

VID\_OUT\_D1

VID\_OUT\_D0

R40

100K

0603

C49

0.1UF

0603

VIDEO\_DAC\_A

VIDEO\_DAC\_C

VIDEO\_DAC\_B

VIDEO ENCODER

U7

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

W1

COPPER

C53

0.1UF

0603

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

AGND2

(WHITE) OUT

(RED) IN

3.3V

R47

10K

0603

R41

150.0

1206

A3V

C30

0.1UF

0603

AGND2

AD8061

DAC\_C

AVIN5

C54

0.1UF

0603

B

DAC\_B

AVIN4

1

2

R42

1.2K

0402

VENC\_HREF

VENC\_VSYNC

D1

AD1580BRTZ

SOT23D

10MA

C29

0.01UF

0603

B

DAC\_A

AVIN1

C47

0.1UF

0603

FER4

600

0603

A3V

C33

0.1UF

0603

AGND2

AD8061

A3V

see JP3

see JP3

C32

0.1UF

0603

A3V

C37

0.1UF

0603

AGND2

AD8061

C36

0.01UF

0603

Composite Video

Component Video

Differential Component Video

S Video L1

0.68UH

0805

R11

75.0

0603

L2

0.68UH

0805

R16

75.0

0603

L3

0.68UH

0805

R21

75.0

0603

DAC A

CVSB

G

Y

Y

L4

2.2UH

0805

C18

330PF

0603

AGND2

L5

2.2UH

0805

C20

330PF

0603

AGND2

L6

2.2UH

0805

C21

330PF

0603

AGND2

C

DAC B

CVSB

B

U

C

DAC C

C

R

V

C

L7

0.68UH

0805

C28

330PF

0603

L8

0.68UH

0805

C31

330PF

0603

L9

0.68UH

0805

C35

330PF

0603

R26

75.0

0603

R28

75.0

0603

R30

75.0

0603

R14

1K

0603

4

3

R19

1K

0603

4

3

R24

1K

0603

4

3

U3

U4

U5

R13

1K

0603

A3V

5

2

R18

1K

0603

A3V

5

2

R23

1K

0603

A3V

5

2

Title

Size

C

Date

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

3

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

VIDEO ENCODER (OUT)

Board No.

A0193-2004

07-06-2011\_15:16

Sheet

R12

75.0

0603

R17

75.0

0603

R22

75.0

0603

D

J7

CON024

9

J7

CON024

5

DAC B

6

VIDEO\_DAC\_C

DAC C

J7

CON024

D

VIDEO\_DAC\_A

DAC A

VIDEO\_DAC\_B

7

of Rev

2.1

12

1

2

3

4

1

2

3

4

Composite Video

Differential Component Video

S Video J7

CON024

9

J7

CON024

6

J7

CON024

3

AGND2

3.3V

C41

0.01UF

0603

SN74LVC1G32

AVIN1

AVIN4

AVIN5

3.3V

C17

0.1UF

0603

27MHZ OSC

7

4

1

A

AVIN1

CVBS

Y

Y

A

AVIN4

CVBS

V

AVIN5

CVBS

U

C

VIDEO\_AVIN1

VIDEO\_AVIN4

VIDEO\_AVIN5

C40

0.1UF

0603

3.3V

C13

0.1UF

0603

3.3V

R10

10K

0603

R15

0

0603

R20

0

0603

R25

0

0603

U1

1 OE

27MHZ

OSC003

R27

75.0

0603

AGND2

C16

0.01UF

0603

C25

0.01UF

0603

ADV7183

U28

OUT

3

R29

75.0

0603

R5

33.0

0603

R31

75.0

0603

C1

0.1UF

0603

AGND2

1.8V

DVDD\_ADV7183

C26

0.1UF

0603

CT1

10UF

B

C11

0.1UF

0603

AGND2

3.3V

C43

0.1UF

0603

FER2

600

1206

C10

0.1UF

0603

C19

0.1UF

0603

C34

0.1UF

0603

C22

0.1UF

0603

CT3

10UF

B

C8

0.1UF

0603

C15

0.1UF

0603

AGND2

FER1

600

1206

B

27MHZ\_CLK

SDA

SCL

AV\_RESET

C12

0.1UF

0603

B

C9

1000PF

0603

CT4

10UF

B

C38

0.1UF

0603

AGND2

PVDD\_ADV7183

C4

0.1UF

0603

CT2

10UF

B

R34

10K

0603

DNP

C14

0.1UF

0603

C23

0.1UF

0603

C3

0.01UF

0603

R35

10K

0603

DNP

TP1

TP2

TP3

C24

1000PF

0603

C7

0.1UF

0603

R45

10K

0603

C6

0.01UF

0603

AGND2

3.3V

R3

10K

0603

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

VIDEO DECODER

U2

XTAL

P15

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

73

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

VID\_IN\_D7

VID\_IN\_D6

VID\_IN\_D5

VID\_IN\_D4

VID\_IN\_D3

VID\_IN\_D2

VID\_IN\_D1

VID\_IN\_D0

C

PVDD\_ADV7183

C2

0.01UF

0603

DVDD\_ADV7183

FER3

600

1206

VID\_IN\_D[7:0]

R8

33.0

0603

R1

1.5K

0805

1.8V

3.3V

1

2

Title

Size

C

Date U6

4

SN74LVC1G32

SOT23-5

C5

.082UF

0805

VDEC\_HS

VDEC\_VS

VDEC\_FIELD

VDEC\_VREF

VDEC\_HREF

DEC\_DATA\_OE

see JP3

see JP3

R33

33.0

0603

3.3V

R32

10K

0603

C39

1UF

0603

20 Cotton Road

Nashua, NH 03063

ANALOG

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

VIDEO DECODER (IN)

Board No.

A0193-2004

07-06-2011\_15:16

Sheet

TP4

3.3V

TP5

7

8

6

TP6

VR1

IN1

IN2

SD

D

VDEC\_CLKOUT

1

OUT1

2

OUT2

3

OUT3

GND

FB 5

4

ADP3336ARMZ

MSOP8

D

R38

76.8K

0805

R36

147.0K

0805

8

1.8V

of C27

1UF

0603

Rev

2.1

12

1

2

3

4

1

2

3

4

I2S\_EN

RFS0

I2S\_EN

DR0PRI

DR0SEC

RFS0

RSCLK0

AV\_RESET

3.3V

C144

0.1UF

0603

SN74LVC1G125

U29

1

2

4

SN74LVC1G125

SOT23-5

3.3V

R141

10K

0603

3.3V

1

3

5

JP7

A

AGND

C145

0.1UF

0603

SN74LVC1G125

A

2

4

6

IDC3X2\_SMT

3 Jumpers

R142

33.0

0603

R143

10

0603

AD1836\_CLK

SNAPSHOT\_FODD\_SSEL

SCK

MOSI

MISO

IN1L+

IN1L-

IN1R+

IN1R-

IN2L1

IN2L2

IN2R2

IN2R1

R144

33.0

0603

ADC1 LEFT

ADC1 RIGHT

ADC2 LEFT

ADC2 RIGHT

C93

1000PF

0603

C100

1000PF

0603

TFS0

C103

1000PF

0603

3.3V

I2S\_EN

RSCLK0

3.3V

R107

10K

0603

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

U24

ASDATA1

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

C111

1000PF

0603

C75

0.1UF

0603

12.288MHZ OSC

GND1

1

40

5V1

GND2

39

52

3.3V

5V2

U30

1

2

4

SN74LVC1G125

SOT23-5

AUDIO CODEC

3.3V

5V

A5V

FER9

600

1206

10

15

A5V1

AGND1

11

A5V2

AGND2

14

AGND3

28

C110

0.01UF

0603

AGND4

29

46

3V

R145

33.0

0603

OUT1L+

8

9

OUT1L-

OUT1R+

31

OUT1R-

30

OUT2L+

6

7

OUT2L-

OUT2R+

33

OUT2R-

32

OUT3L+

4

5

OUT3L-

OUT3R+

35

OUT3R-

DSDATA1

DSDATA2

DSDATA3

DLRCLK

DBCLK

FILTR

FILTD

5V

C124

0.1UF

0603

AD1836

34

38

41

42

36

37

13

12

TSCLK0

CT12

10UF

B

A5V

C115

0.1UF

0603

AGND

B

AGND

C99

0.1UF

0603

B

C131

0.1UF

0603

C130

0.1UF

0603

OUT1L+

OUT1L-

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

CT13

U18

1 OE

OUT

12.288MHZ

OSC003

DAC1 LEFT

DAC1 RIGHT

DAC2 LEFT

DAC2 RIGHT

DAC3 LEFT

DAC3 RIGHT

R135

0

0603

C132

10UF

B

0.1UF

0603

3.3V

R60

10K

0603

5

6

W2

MSC\_COPPER

AGND

3

U27

7

AD8606ARZ

SOIC8

R130

0

0603

R68

33.0

0603

A5V

C120

0.22UF

0805

AGND

AD8606

R111

0

0603

AD1836\_CLK

AD1836\_VREF

3

2

C

U27

1

AD8606ARZ

SOIC8

R115

0

0603

C

IN1

OUT1

ADC1\_LEFT

ADC1\_RIGHT

DAC1\_LEFT

DAC1\_RIGHT

ADC2\_LEFT

ADC2\_RIGHT

DAC2\_LEFT

DAC2\_RIGHT

DAC3\_LEFT

DAC3\_RIGHT

Title

Size

C

Date IN2

OUT2

JP10

1

3

2

4

IDC2X2

ANALOG

OUT3

J8

2

3

1

4

7

8

5

6

CON066

3.5MM

J9

2

3

1

4

7

8

5

6

CON066

3.5MM

J10

2

3

1

CON\_SJ-3523-SMT

3.5MM

3.5MM

AGND

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

AUDIO

Board No.

21-06-2011\_10:31

A0193-2004

D

D

Sheet IN1

OUT1

IN2

OUT2

OUT3

9

of Rev

2.1

12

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

C112

0.22UF

0805

AGND

AD8606

B

C

<!-- image -->

A5V

B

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

BLACKFIN A-V EZ-EXTENDER

AUDIO OUT(CH1)

Board No.

07-06-2011\_15:16

A0193-2004

Sheet

D

10

of Rev

2.1

12

1

2

3

4

1

2

3

4

DAC2 RIGHT

AD1836\_VREF

OUT2L-

DAC2 LEFT

OUT2L+

OUT2R-

OUT2R+

A

A

R126

11.0K

0603

R119

5.49K

0603

R113

2.74K

0603

R123

11.0K

0603

R116

5.49K

0603

R112

2.74K

0603

C137

330PF

0603

C123

680PF

0603

C133

330PF

0603

C122

680PF

0603

R132

5.49K

0603

R131

5.49K

0603

R125

3.32K

0603

R118

1.65K

0603

R124

3.32K

0603

R117

1.65K

0603

C136

100PF

0603

2

3

C126

220PF

0603

C134

100PF

0603

6

5

C125

220PF

0603

U25

1

AD8606ARZ

SOIC8

AGND

U25

7

AD8606ARZ

SOIC8

AGND

A5V

C135

0.22UF

0805

AGND

AD8606

R133

604.0

0603

C140

2200PF

0603

R136

604.0

0603

C142

2200PF

0603

B

CT15

10UF

CAP002

CT14

10UF

CAP002

A5V

C101

0.22UF

0805

AGND

AD8606

B

R138

49.9K

0603

R137

49.9K

0603

DAC2\_RIGHT

DAC2\_LEFT

OUT3R-

DAC3 RIGHT

OUT3R+

OUT3L-

DAC3 LEFT

OUT3L+

C

C

R94

11.0K

0603

R87

5.49K

0603

R80

2.74K

0603

R82

11.0K

0603

R75

5.49K

0603

R71

2.74K

0603

C108

330PF

0603

C90

680PF

0603

C98

330PF

0603

C84

680PF

0603

R101

5.49K

0603

R89

5.49K

0603

R95

3.32K

0603

R88

1.65K

0603

R81

3.32K

0603

R74

1.65K

0603

Title

Size

C

Date C109

100PF

0603

6

5

C96

220PF

0603

C97

100PF

0603

2

3

C87

220PF

0603

AGND

ANALOG

R96

49.9K

0603

R97

49.9K

0603

R103

604.0

0603

C114

2200PF

0603

R98

604.0

0603

C102

2200PF

0603

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN A-V EZ-EXTENDER

AUDIO OUT(CH2, CH3)

Board No.

A0193-2004

07-06-2011\_15:16

Sheet

U22

7

AD8606ARZ

SOIC8

AGND

U22

1

AD8606ARZ

SOIC8

CT9

10UF

CAP002

CT10

10UF

CAP002

D

D

DAC3\_RIGHT

DAC3\_LEFT

Rev

2.1

12

11

of

1

2

3

4

1

2

3

4

ADC1\_RIGHT

AD1836\_VREF

A

A

B

<!-- image -->

FER7

600

0603

CT11

10UF

CAP002

C129

100PF

0603

R122

5.76K

0603

R105

5.76K

0603

R127

750.0K

0603

A5V

C121

0.22UF

0805

AGND

AD8606

R121

5.76K

0603

C128

120PF

0603

U26

7

AD8606ARZ

SOIC8

R120

5.76K

0603

C127

120PF

0603

U26

1

AD8606ARZ

SOIC8

C138

0.22UF

0805

AGND

AD8606

AGND

A5V

C73

0.22UF

0805

AGND

AD8606

AGND

6

5

2

3

A5V

A5V

C85

0.22UF

0805

AGND

AD8606

R106

237.0

0603

R110

237.0

0603

B

AGND

C119

1000PF

0603

C117

1000PF

0603

C118

100PF

0603

IN1R-

ADC1 RIGHT

IN1R+

ADC2\_LEFT

ADC2\_RIGHT

C

C

FER5

600

0603

FER8

600

0603

CT5

10UF

CAP002

C91

100PF

0603

AGND

AGND

AGND

CT16

10UF

CAP002

C139

100PF

0603

AGND

R76

5.76K

0603

R67

5.76K

0603

R69

750.0K

0603

R140

5.76K

0603

R128

5.76K

0603

R129

750.0K

0603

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

R61

5.76K

0603

C71

120PF

0603

U20

1

AD8606ARZ

SOIC8

R72

5.76K

0603

C82

120PF

0603

U20

7

AD8606ARZ

SOIC8

R134

5.76K

0603

C141

120PF

0603

U28

1

AD8606ARZ

SOIC8

R139

5.76K

0603

C143

120PF

0603

U28

7

AD8606ARZ

SOIC8

ANALOG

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

BLACKFIN A-V EZ-EXTENDER

AUDIO IN(CH1, CH2)

Board No.

A0193-2004

10-06-2011\_09:57

Sheet

D

D

12

of Rev

2.1

12

1

2

3

4

## I INDEX

## Numerics

| 2-wire interface (TWI) signals, 1-4, 2-5 source selection jumpers, 2-8 | audio interface, See audio interface video interface, See video interface architecture, of this EZ-Extender, 2-2 ASDATA1-2 (AD1836A output) pins, 2-13 audio |
| - | - |
| A AD1836A audio codecs, 2-5, 2-6, 2-10, ADSP-BF533/37/61 processors flag pins, 2-5, 2-9, 2-14 parallel peripheral interfaces (PPI0-1), |  |
| 2-13 1-2, 1-4, 1-6, 2-4 serial peripheral interface (SPI), 1-3 SPORT signals, 2-13 ADV7179 video encoders connections, 1-4 HREF connect jumper, 2-10 VSYNC connect jumper, 2-10 ADV7183B video decoders connections, 1-4 HSYNC disconnect jumper, 2-9 output enable jumper, 2-10 VSYNC connect jumper, 2-9 | codecs, See AD1836A audio codecs interface, x, 1-3, 2-2 loopback jumpers, 2-15 AV_RESET source jumper, 2-14 B bidirectional buffers, 2-2 bill of materials, A-1 block diagram, of AV EZ-Extender, 2-3 board schematic (Blackfin AV EZ-Extender), B-1 C camera module interfaces, 1-4, 2-11 connectors DB9, 1-6 |

analog

## Index

```
D data clock, 2-2 pins, See PPI0_Dx, PPI1_Dx DB9 connector, 1-6 DR0PRI net, 2-6 DR0SEC net, 2-6 DT0PRI net, 2-6 DT0SEC net, 2-6 Dx pins, 2-5 E example programs, 1-7 expansion interface, 1-3, 1-4, 2-4 EXT_VID_CLK net, 2-11 F flag pins, ADSP-BF533/37/61 processors, 2-5, 2-9, 2-14 FLAG_SCL_DIR_CTRL net, 2-5 FLAG_SDA net, 2-5 flat panel display interface, See FPDI FODD (OmniVision control) signal, 2-10 FPDI connections, xi, 1-6, 2-2 HS signal, 2-4, 2-5 VS signal, 2-4, 2-5 frame sync signals, 2-2, 2-14 G general-purpose flags, 2-10, 2-12, 2-13, 2-15
```

```
H HREF connection jumper, 2-10 signal, 2-4 HS signal, 2-4, 2-5 HSYNC disconnect jumper, 2-9 signal, 2-4 I I2S mode, 1-3, 2-6, 2-13 installation, of Blackfin AV EZ-Extender, 1-2 interfaces, See audio interface, video interface, flat panel display interface, camera module interfaces J JP10.1/2 (audio loop-back) jumper, 2-15 JP10.3/4 (audio loop-back) jumper, 2-15 JP1.1/2 (video loop-back) jumper, 2-8 JP1.3/4 (video loop-back) jumper, 2-8 JP1.5/6 (video loop-back) jumper, 2-8 JP2 (voltage select) jumper, 2-8 JP3.11/12 (ADV7183B HSYNC disconnect) jumper, 2-9 JP3.13/14 (ADV7183B VSYNC connect) jumper, 2-9 JP3.15/16 (ADV7179 HREF connect) jumper, 2-10 JP3.17/18 (ADV7179 VSYNC connect) jumper, 2-10 JP3.19/20 (ADV7183B enable) jumper, 2-10 JP3.21/22 (SNAPSHOT_FODD) jumper, 2-5, 2-10 JP3.3/5/7 (TWI source) jumper, 2-4, 2-5, 2-8
```

| JP3.4/6/8 (TWI source) jumper, 2-4, 2-5, 2-8 JP3.9/10 (PDWN connect) jumper, 2-4, 2-5, 2-9 JP4.1/2 (PPI clock) jumper, 2-4, 2-5, 2-11 JP4.3/4 (PPI clock) jumper, 2-4, 2-5, 2-11 JP4.5/6 (PPI clock) jumper, 2-4, 2-5, 2-11 JP4.7/8 (PPI clock) jumper, 2-4, 2-5, 2-11 JP5.1/2 (PPI0 data enable) jumper, 2-11 JP5.3/4 (video out control) jumper, 2-4, 2-5, 2-12 JP5.5/6 (video out control) jumper, 2-4, 2-5, 2-12 JP6.1/3/5 (PPIO_SYNC1 direct) jumper, 2-4, 2-12 JP6.2/4/6 (PPI0_SYNC2 direct) jumper, 2-4, 2-13 JP7.1/2 (I2S enable) jumper, 1-3, 2-6, 2-13 JP7.3/4 (SPORT connect) jumper, 2-6, | M Micron camera interface, xi connector (J6), 1-5 MISO net, 2-6 MOSI net, 2-6 multibit sigma-delta architecture, 1-3 O |
| - | - |
|  | OmniVision camera interface, x, 1-5, 2-5, 2-9 connector (J4), 1-5 control signal (FODD), 2-10 |
|  | P |
|  | parallel peripheral |
| 2-13 JP7.5/6 (SPORT connect) jumper, 2-6, 2-13 JP8.1/3/5 (video out SYNCselect) 2-4, 2-5, 2-14 JP8.2/4/6 (video out SYNCselect) 2-4, 2-5, 2-14 JP8.7/8 (video out SYNC enable) jumper, 2-4, 2-5, 2-14 | interfaces See also PPI0,PPI1,ADSP-BF533/37/61 processors audio module connections, 1-4 camera module connections, 1-6 clock setup jumpers, 2-11 driving VID_OUT bus, 2-12, 2-14 of ADSP-BF533/37/61 EZ-KIT Lites, 2-2 PDWN connect jumper, 2-9 input signal, 2-5 PIXEL_CLK net, 2-11 PPI0 data bus enable jumper, 2-11 data direction setup jumper, 2-15 frame SYNC signals, 2-9 PPI0_CLK net, 2-4, 2-11 |
| jumper, jumper, |  |
| JP9.1/3/5 (reset) jumper, 2-14 JP9.2/4/6 (PPI0 direction) jumper, 2-4, 2-15 |  |
| jumpers See also jumpers by name (JPx) |  |
| map of locations, 2-7 |  |
|  | PPI0_Dx nets, 2-4, 2-15 PPI0_SYNC1-2 |
| K |  |
| Kodak camera interface, xi, 2-5, | direction setup jumpers, 2-12, |
| 2-9 connector (P4), 1-5 | 2-13 nets, 2-4 PPI1_CLK net, 2-5, 2-11 |
|  | 2-14 |
| SNAPSHOT signal, 2-10 |  |
|  | PPI1_Dx nets, 1-3, 2-4, 2-5, |

## Index

| PPI1_FS1-2 nets, 2-5 product overview, x | system |
| - | - |
|  | architecture, of Blackfin AV EZ-Extender, 2-2 |
| R | reset, 2-14 |
| RCA phono jacks, x reset, 1-3 AD1836A, 1-3 RFS0 net, 2-6 RSCLK0 net, 2-6 S schematic, of Blackfin B-1 SCK net, 2-5 serial peripheral setup, of this SNAPSHOT_FODD 2-10 SNAPSHOT (Kodak SPI serial clock (SCK), 2-5 serial input data signal serial output data SPORT configuring for I2S data connect jumpers, | T technical support, xiii TFS0 net, 2-6 time-division multiplexed (TDM) mode, 1-3 TSCLK0 net, 2-6 U unidirectional buffers, 2-2 V VDEC_CLKOUT net, 2-11 video interface, 1-4, 2-2, 2-4, 2-5 decoders, See ADV7183B video decoders encoders, See ADV7179 video encoders test loopback jumpers, 2-8 VID_IN bus, 2-2, 2-4, 2-10 VID_OUT bus control jumpers, 2-12 signals, 2-2, 2-4 SYNC enable jumper, 2-14 SYNC source select jumpers, 2-14 voltage selection jumper, 2-8 VS signal, 2-4, 2-5 |
| camera) signal, (MISO), 2-6 signal (MOSI), 2-6 mode, 2-13 2-13 SPORT0 connections, 1-3, 2-2 |  |
| AV EZ-Extender, |  |
| interface, See SPI EZ-Extender, 1-2 |  |
| disconnect jumper, |  |
| SNAPSHOT_FODD_SSEL net, 2-5 |  |
| 2-10 |  |
| receive clock signal (RSCLK0), 2-6 |  |
| receive frame SYNC signal (RFS0), |  |
| transmit clock signal (TSCLK0), 2-6 | VSYNC connect jumper, 2-9, |
| transmit frame SYNC signal (TFS0), 2-6 | 2-10 |
| 2-6 |  |