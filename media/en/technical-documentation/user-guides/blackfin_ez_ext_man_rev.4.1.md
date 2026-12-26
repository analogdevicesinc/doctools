<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Blackfin ®  EZ-Extender ® Manual

Revision 4.1, July 2012 Part Number

82-000735-01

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

The Blackfin EZ-Extender is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Blackfin EZ-Extender has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the 'CE' mark.

The Blackfin EZ-Extender has been appended to Analog Devices, Inc. EMC Technical File (EMC TF) referenced 'DSPTOOLS1' dated December 21, 1997 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA1.017

Issued by: Technology International (Europe) Limited 56 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The Blackfin EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview ....................................................................... | viii |
| - | - |
| Purpose of This Manual ................................................................ | ix |
| Intended Audience ........................................................................ | ix |
| Manual Contents ........................................................................... | x |
| What's New in This Manual ........................................................... | x |
| Technical Support ......................................................................... | xi |
| Supported Products ...................................................................... | xii |
| Product Information .................................................................... | xii |
| Analog Devices Web Site ........................................................ | xii |
| EngineerZone ........................................................................ | xiii |
| Related Documents ...................................................................... | xiv |
| EZ-EXTENDER INTERFACES |  |
| ADC and Mixed-Signal HSC Interface .......................................... | 1-1 |
| DAC HSC Interface ...................................................................... | 1-2 |
| Camera Interface ........................................................................... | 1-3 |
| LCD Interface ............................................................................... | 1-4 |

## Contents

## EZ-EXTENDER HARDWARE REFERENCE

| System Architecture ...................................................................... | 2-1 |
| - | - |
| DIP Switches and Jumpers ............................................................ | 2-4 |
| Direction Control Switch (SW1) | ............................................. 2-4 |
| Clock Routing Switch (SW2) .................................................. | 2-5 |
| General Frame Sync Routing Switch (SW3) | ............................. 2-7 |
| LCD Frame Sync Routing Switch (SW4) | ................................. 2-8 |
| MISO Disconnect Jumper (P7) | ............................................... 2-9 |
| SMA Connector Clock Disconnect Jumper (P10) .................... | 2-9 |
| PPI Data Routing Jumper (P36) ............................................ | 2-10 |
| External Clock Disable Jumper (P37) .................................... | 2-11 |

EZ-EXTENDER BILL OF MATERIALS

EZ-EXTENDER SCHEMATIC

INDEX

## PREFACE

Thank you for purchasing the Blackfin EZ-Extender®, Analog Devices (ADI) extender board to the EZ-KIT Lite® evaluation system for ADSP-BF533 and ADSP-BF561 Blackfin® processors.

The Blackfin processors are embedded processors that support a Media Instruction Set Computing (MISC) architecture. This architecture is the natural merging of RISC, media functions, and digital signal processing (DSP) characteristics towards delivering signal processing performance in a microprocessor-like environment.

The Blackfin EZ-Extender is designed to be used in conjunction with the CrossCore ® Embedded Studio (CCES) and VisualDSP++ ®  software development environments. The development environment facilitates advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and Blackfin EZ-Extender assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools .

Example programs are available to demonstrate the capabilities of the Blackfin EZ-Extender board.

## Product Overview

The Blackfin EZ-Extender is a separately sold assembly that plugs onto the expansion interface of the ADSP-BF533/BF561 EZ-KIT Lite evaluation system.

The board extends the capabilities of the evaluation system by providing a connection between the parallel peripheral interface (PPI) of the ADSP-BF533 processor (the PPI0 and PPI1 interfaces of the ADSP-BF561 processor), an Analog Devices high-speed converter (HSC) evaluation board, a camera evaluation board, and an LCD display device. Moreover, the extender broadens the range of the EZ-KIT Lite applications by providing surface mounted (SMT) footprints for breadboard capabilities and access to all of the pins on the EZ-KIT Lite's expansion interface.

Please visit www.analog.com/EX1-Extender for additional information, including CCES support.

The extender features:

- High-speed converter (HSC) evaluation board interface
- 40-pin, right angle, 0.1 in. spacing, female socket to connect to analog-to-digital converter (ADC) boards
- 40-pin straight, 0.1 in. spacing header to connect to digital-to-analog converter (DAC) boards
- Switches for routing and direction selection
- RJ-45 with serial peripheral interconnect (SPI) to configure converter registers

- Camera interface
- Connection to OmniVision OV6630AA evaluation boards (This part is no longer available.)
- 32-pin, right angle, 0.1 in. spacing, female socket
- LCD interface
- 32-pin, right angle FLZ-type connector to connect to LCD displays
- SMT footprint area
- 1206 and 805 footprints
- SOIC24 and SOIC20 footprints
- Dimensions
- 5 in (H) x 5 in (W)

## Purpose of This Manual

The Blackfin EZ-Extender Manual describes the operation and configuration of the components on the board. A schematic and a bill of materials are provided as a reference for future ADSP-BF533 and ADSP-BF561 Blackfin processor board designs.

## Intended Audience

This manual is a user's guide and reference to the Blackfin EZ-Extender. Programmers who are familiar with the Analog Devices Blackfin processor architecture, operation, and development tools are the primary audience for this manual.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'EZ-Extender Interfaces' on page 1-1 Provides basic board information.
- Chapter 2, 'EZ-Extender Hardware Reference' on page 2-1 Provides information on the hardware aspects of the board.
- Appendix A, 'EZ-Extender Bill Of Materials' on page A-1 Provides a list of components used to manufacture the Blackfin EZ-Extender board.
- Appendix B, 'EZ-Extender Schematic' on page B-1 Provides the resources to allow extender board-level debugging or to use as a reference design. Appendix B is part of the online help.

## What's New in This Manual

This is revision 4.1 of the Blackfin EZ-Extender Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

```
to: processor.support@analog.com or processor.china@analog.com (Greater China support)
```

[www.analog.com/adi-sales](http://www.analog.com/adi-sales)

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Products

The Blackfin EZ-Extender is an extender board to the ADSP-BF533 and ADSP-BF561 EZ-KIT Lite evaluation systems.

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
| • ADSP-BF531/ADSP-BF532/ ADSP-BF533 Blackfin Embedded Processor Data Sheet • ADSP-BF561 Blackfin Embedded Symmetric Multiprocessor Data Sheet | General functional description, pinout, and timing of the processor |
| • ADSP-BF533 Blackfin Processor Hardware Reference • ADSP-BF561 Blackfin Processor Hardware Reference | Description of the internal processor architecture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |

<!-- image -->



If you plan to use the EZ-KIT Lite board in conjunction with a JTAG emulator, also refer to the documentation that accompanies the emulator.

## 1 EZ-EXTENDER INTERFACES

The Blackfin EZ-Extender board offers the following interfaces.

- 'ADC and Mixed-Signal HSC Interface' on page 1-1
- 'DAC HSC Interface' on page 1-2
- 'Camera Interface' on page 1-3
- 'LCD Interface' on page 1-4

The following sections describe each extender interface.

## ADC and Mixed-Signal HSC Interface

The Blackfin EZ-Extender can connect to an analog-to-digital converter (ADCs) and a mixed-signal HSC evaluation board via the ADC/mixed-signal HSC interface. The ADC/mixed-signal HSC interface consists of a 40-pin female header, which contains all of the control and data signals necessary to transfer data between the processor's parallel peripheral interface (PPI) and the HSC evaluation board. Additionally, the extender provides a RJ-45 connector, which contains all of the serial peripheral interconnect (SPI) signals necessary to configure the control registers of capable HSC converters. For a block diagram of this interface, see Figure 2-1 on page 2-2.

Before using the Blackfin EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the PPI, route the PPI clocks, and disable the push buttons.

To configure the Blackfin EZ-Extender to connect to an ADC or mixed-signal HSC evaluation board, first determine the source of the PPI clock. To learn about possible clock settings, refer to 'Clock Routing Switch (SW2)' on page 2-5. It is also necessary to determine the direction of the data and frame synchronization signals. The direction is dependent upon the type of the board to which you connect. With ADC boards, it is necessary to set up the data driver on the extender as a receiver. With mixed-signal boards, the data direction can change and a programmable flag is used to change the direction in real time. The frame sync signals are dependent on the external user interface; thus, the functionality of the interface must be taken into consideration. For more information, refer to 'System Architecture' on page 2-1 and 'DIP Switches and Jumpers' on page 2-4.

Refer to the Analog Devices Web site at www.analog.com/EX1-Extender for more information about the daughter card. To learn more about Analog Devices data converters, go to www.analog.com .

## DAC HSC Interface

The Blackfin EZ-Extender can connect to digital-to-analog converter HSC evaluation boards via the DAC HSC interface. The DAC HSC interface consists of a 40-pin male header, which contains all of the control and data signals necessary to transfer data from the processor's PPI to the DAC evaluation board. Your extender kit includes the cable used to make a connection. For more information about this interface, see Figure 2-1 on page 2-2.

Before using the Blackfin EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the PPI, route the PPI clocks, and disable the push buttons.

To configure the Blackfin EZ-Extender to connect to a DAC evaluation board, first determine the source of the PPI clock. To learn about possible clock settings, refer to 'Clock Routing Switch (SW2)' on page 2-5. It is also necessary to determine the direction and source of the data and frame synchronization signals. If your processor holds more than one PPI, the DAC interface allows you to communicate with either PPI0 or PPI1 of the processor. The direction of the frame sync signals is dependent on the target; thus, the functionality of the interface must be taken into consideration. For more information, refer to 'System Architecture' on page 2-1 and 'DIP Switches and Jumpers' on page 2-4.

Example programs can be found in the software installation directory. To learn more about Analog Devices data converters, go to www.analog.com .

## Camera Interface

The Blackfin EZ-Extender camera interface is a right-angle 32-pin connector with control signals compatible to the ITU-R BT.656 camera interface specification. Specifically, the extender's camera interface is directly compatible with camera interface boards, such as the Omnivision OV6630AA evaluation module (this part is no longer available). To learn more about the OV6630AA evaluation module, go to http://www.ovt.com . For a block diagram of the camera interface, see Figure 2-1 on page 2-2.

Before using the Blackfin EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the PPI, route the PPI clocks, and disable the push buttons.

To configure the Blackfin EZ-Extender to connect to a camera, first determine the source of the PPI clock. To learn about possible clock settings, refer to 'Clock Routing Switch (SW2)' on page 2-5. It is also necessary to set the direction of the data and the frame sync signals. The direction of frame synchronization signals depends on the camera's configuration.

The data must be set as an input to the PPI port. For more information, refer to 'System Architecture' on page 2-1 and 'DIP Switches and Jumpers' on page 2-4.

## LCD Interface

The LCD interface is intended to drive an LCD display device. A 32-pin, right-angle FLZ-type connector is provided to connect the data and control lines of commercially available LCD panels. For a block diagram of this interface, see Figure 2-1 on page 2-2.

A timing and functional analysis is required to determine if a specific LCD can connect to the Blackfin EZ-Extender. An example of a display which does connect to the extender is the Sharp LQ058T5DRQ1 display (this display is no longer available).

Please note that the power for the backlight feature of the LCD must be provided by the customer. Information on the backlight inverter module (part number LXM1614-14-11) needed to connect to the LCD panel is available at http://www.microsemi.com/en/sites/ default/files/LXM1614-14-11.pdf . The part number of the connector on the EZ-Extender is JST32FLZ-SM1-R-TB . The cable connecting the JST part to the data port on the LCD is available from Parlex Corporation (part number 050-32-76B).

Before using the Blackfin EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the PPI, route the PPI clocks, and disable the push buttons.

To configure the EZ-Extender to connect to the LCD interface, first determine the source of the PPI clock and the source and direction of the data and frame sync signals. If your target processor holds more than one PPI, the LCD interface allows you to communicate with either PPI0 or PPI1 of the processor. For more information, refer to 'System Architecture' on page 2-1 and 'DIP Switches and Jumpers' on page 2-4.

Example programs can be found in the installation directory. To learn more about Analog Devices LCD drivers, go to www.analog.com .

## LCD Interface

## 2 EZ-EXTENDER HARDWARE REFERENCE

This chapter describes the hardware design of the Blackfin EZ-Extender. The following topics are covered.

- 'System Architecture' on page 2-1 Describes the configuration of the extender and explains how the board components interface with the processor and EZ-KIT Lite.
- 'DIP Switches and Jumpers' on page 2-4 Describes the function of the configuration DIP switches.

## System Architecture

A detailed block diagram of the Blackfin EZ-Extender is shown in Figure 2-1. Note that the arrow in the bidirectional driver symbols denotes the direction of the driver when in transmit mode. The bidirectional driver is in transmit mode when the direction pin is pulled high. Use the diagram in conjunction with information in 'DIP Switches and Jumpers' section of this manual to configure your Blackfin EZ-Extender.

Before using the EZ-Extender, familiarize yourself with the documentation and schematics of the target board and the EZ-KIT Lite. For example, on the EZ-KIT Lite, it may be necessary to disable other devices on the PPI, route the PPI clocks, and disable the push buttons.

The block diagram in Figure 2-1 shows that all of the interfaces have clock signals, frame sync signals, data signals and, possibly, general-purpose signals. Each signal's configuration depends on how your interface operates.

## System Architecture

Figure 2-1. Blackfin EZ-Extender Block Diagram

<!-- image -->

The EZ-Extender holds two clock signals, TX\_CLK and RX\_CLK . The TX\_CLK signal is used as an output to the interface you are using. The TX\_CLK signal can be generated in three ways: applying a signal via an SMA connector, populating a socket with an oscillator, or using a 27 MHz signal provided by the EZ-KIT Lite. Only one of these sources can be used at a time, the other sources must be disabled. For how to disable the TX\_CLK sources, see 'SMA Connector Clock Disconnect Jumper (P10)' on page 2-9 and 'External Clock Disable Jumper (P37)' on page 2-11. The RX\_CLK signal is generated by the target board. Both the TX\_CLK and RX\_CLK can connect to the PPI\_CLK signal as an input to the processor. See 'Clock Routing Switch (SW2)' on page 2-5 for more information.

The ADC/mixed-signal HSC interface and camera interface have two frame sync signals, FSYNC1 and FSYNC2 . For information on how to set the direction and the source of these signals, refer to 'Direction Control Switch (SW1)' on page 2-4 and 'General Frame Sync Routing Switch (SW3)' on page 2-7.

The LCD interface has two frame sync signals, FSYNC1\_LCD and FSYNC2\_LCD . These signals are always outputs, but it is possible set the source of the signals. For more information see, 'LCD Frame Sync Routing Switch (SW4)' on page 2-8.

The ADC/mixed-signal HSC interface and camera interface connect to the DATA\_A[15:0] parallel bus. The DAC HSC interface and the LCD interface connect to the DATA\_B[15:0] parallel bus. The DATA\_A bus is attached to only the PPI0 bus, while DATA\_B[15:0] can connect to either PPI0 or PPI1 busses. This allows access to all of the interfaces with a single PPI port or access to two separate interfaces with two PPI ports. For more information about the routing of the PPI data signals see, 'PPI Data Routing Jumper (P36)' on page 2-10. To configure the direction of the DATA\_A signals, see 'Direction Control Switch (SW1)' on page 2-4.

## DIP Switches and Jumpers

The following section describes the function of all of the jumpers and switches on the EZ-Extender. Before connecting the extender, make sure you understand each possible settings effect on your application.

## Direction Control Switch (SW1)

The PPI interface is bidirectional and half-duplex. A designated DIP switch, SW1 , provides an independent direction control for the DATA\_A bus and the sync signals ( FSYNC1 and FSYNC2 ) going to the camera interface and ADC/mixed-signal HSC interface, as illustrated in Figure 2-1 on page 2-2. Each of the signals can be hardwired to be either transmit or receive, or can be changed in real time using the PF0 processor programmable flag pin.

<!-- image -->



If the PF0 programmable flag is intended for direction control, ensure the flag is not used for other purposes on the EZ-KIT Lite board (the motherboard).

When the switch connects a direction control signal to ground ( GND ), the corresponding signal (or signals) being controlled is an input.

The SW1 DIP switch settings are summarized in Table 2-1 through Table 2-3.

Table 2-1. SW1 Data Direction Control Positions 1 and 2

| SW1 Position 1 | SW1 Position 2 | Function |
| - | - | - |
| OFF | OFF | EZ-KIT Lite is transmitter |
| ON | OFF | PF0 sets the direction: 0 = EZ-KIT Lite is receiver 1 = EZ-KIT Lite is transmitter |
| OFF | ON | EZ-KIT Lite is receiver |
| ON | ON | Do not use |

## EZ-Extender Hardware Reference

Table 2-2. SW1 FSYNC1 Direction Control Positions 3 and 4

| SW1 Position 3 | SW1 Position 4 | Function |
| - | - | - |
| OFF | OFF | EZ-KIT Lite is transmitter |
| ON | OFF | PF0 sets the direction: 0 = EZ-KIT Lite is receiver 1 = EZ-KIT Lite is transmitter |
| OFF | ON | EZ-KIT Lite is receiver |
| ON | ON | Do not use |

Table 2-3. SW1 FSYNC2 Direction Control Positions 5 and 6

| SW1 Position 5 | SW1 Position 6 | Function |
| - | - | - |
| OFF | OFF | EZ-KIT Lite is transmitter |
| ON | OFF | PF0 sets the direction: 0 = EZ-KIT Lite is receiver 1 = EZ-KIT Lite is transmitter |
| OFF | ON | EZ-KIT Lite is receiver |
| ON | ON | Do not use |

## Clock Routing Switch (SW2)

The source of the clock input signals PPI0\_CLK and PPI1\_CLK are configured through the SW2 DIP switch settings, as illustrated in Figure 2-1 on page 2-2. The SW2 settings are summarized in Table 2-4 and Table 2-5.

Table 2-4. PPI0\_CLK Source Settings

| SW2 Position 1 RX_CLK | SW2 Position 2 TX_CLK | PPI0_CLK Source |
| - | - | - |
| OFF | OFF | The PPI0_CLK signal is not generated by the EZ-Extender |
| OFF | ON | TX_CLK ; this signal must be generated by one of the user-configured PPI clock sources |

## DIP Switches and Jumpers

Table 2-4. PPI0\_CLK Source Settings (Cont'd)

| SW2 Position 1 RX_CLK | SW2 Position 2 TX_CLK | PPI0_CLK Source |
| - | - | - |
| ON | OFF | RX_CLK |
| ON | ON | RX_CLK ; in this configuration, the RX_CLK sig- nal is also routed to the TX_CLK as an output |

Table 2-5. PPI1\_CLK Source Settings

| SW2 Position 3 RX_CLK | SW2 Position 4 TX_CLK | PPI1_CLK Source |
| - | - | - |
| OFF | OFF | The PPI1_CLK signal is not generated by the EZ-Extender |
| OFF | ON | TX_CLK ; this signal must be generated by one of the user-configured PPI clock sources |
| ON | OFF | RX_CLK |
| ON | ON | RX_CLK ; in this configuration, the RX_CLK signal is also routed to the TX_CLK as an output |

## Possible user-configured PPI clock sources are:

- 27 MHz clock signal from the EZ-KIT Lite (not available on ADSP-BF533 EZ-KIT Lite). See 'External Clock Disable Jumper (P37)' on page 2-11.
- A local oscillator, by populating the oscillator socket ( U10 ).
- An external clock source using the SMA connector ( J5 ). See 'SMA Connector Clock Disconnect Jumper (P10)' on page 2-9.
-  Only one of these sources can be used at a time -ensure that all of the other sources are disabled.

<!-- image -->

## General Frame Sync Routing Switch (SW3)

Frame synchronization signals FSYNC1 and FSYNC2 get configured through the SW3 DIP switch settings, as illustrated in Figure 2-1 on page 2-2.

The FSYNC1 signal can be set by either the PF2 programmable flag or the processor's PPI0\_SYNC1 signal. The FSYNC2 signal can be set by either the PF3 programmable flag or the PPI0\_SYNC2 signal. Table 2-6 and Table 2-7 depict the available options. Note that the source of the PPI0\_SYNC1 and PPI0\_SYNC2 signals is dependent on the EZ-KIT Lite to which you connect.

<!-- image -->



If the PF2 or PF3 programmable flags are used, ensure the flags are not used for other purposes on the EZ-KIT Lite board (the mother board).

Table 2-6. FSYNC1 Source Settings

| SW3 Position 1 RX_CLK | SW3 Position 2 TX_CLK | FSYNC1 Source |
| - | - | - |
| OFF | OFF | FSYNC1 signal is used |
| OFF | ON | FSYNC1 signal is not used |
| ON | OFF | FSYNC1 = PF2 |
| - | - | All others, do not use |

Table 2-7. FSYNC2 Source Settings

| SW3 Position 3 RX_CLK | SW3 Position 4 TX_CLK | FSYNC2 Source |
| - | - | - |
| OFF | OFF | FSYNC2 signal is used |
| OFF | ON | FSYNC2 signal is not used |
| ON | OFF | FSYNC2 = PF3 |
| - | - | All others, do not use |

## LCD Frame Sync Routing Switch (SW4)

Frame synchronization signals FSYNC1\_LCD and FSYNC2\_LCD get configured through the SW4 DIP switch settings, as illustrated in Figure 2-1 on page 2-2.

The FSYNC1\_LCD signal can be set by the PF2 programmable flag, PPI0\_SYNC1 , or PPI1\_SYNC1 signal. The FSYNC2\_LCD signal can be set by the PF3 programmable flag, PPI0\_SYNC2 , or PPI1\_SYNC2 signal. Table 2-8 and Table 2-9 depict the available options.

<!-- image -->



If the PF2 or PF3 programmable flag is used, ensure the flag is not used for other purposes on the EZ-KIT Lite board (the mother board).

Table 2-8. FSYNC1\_LCD Source Settings

| SW4 Position 1 PF2 | SW4 Position 2 PPI0_SYNC1 | SW4 Position 3 PPI1_SYNC1 | FSYNC1_LCD Source |
| - | - | - | - |
| OFF | OFF | OFF | FSYNC1_LCD signal is used |
| OFF | ON | OFF | FSYNC1_LCD = PPI0_SYNC1 |
| OFF | OFF | OFF | FSYNC1_LCD = PPI1_SYNC1 |
| ON | OFF | ON | FSYNC1_LCD = PF2 |
| - | - | - | All other configurations should not be used |

Table 2-9. FSYNC2\_LCD Source Settings

| SW4 Position 4 PF2 | SW4 Position 5 PPI0_SYNC2 | SW4 Position 6 PPI1_SYNC2 | FSYNC2_LCD Source |
| - | - | - | - |
| OFF | OFF | OFF | FSYNC2_LCD signal is used |
| OFF | ON | OFF | FSYNC2_LCD = PPI0_SYNC2 |
| OFF | OFF | OFF | FSYNC2_LCD = PPI1_SYNC2 |
| ON | OFF | ON | FSYNC2_LCD = PF3 |
| - | - | - | All other configurations should not be used |

## MISO Disconnect Jumper (P7)

The SO signal of the SPI connector ( J1 ) is driven by a buffer to the processor's MISO signal, as illustrated in Figure 2-1 on page 2-2. When the SPI connector is not in use, remove the jumper to prevent any interfering with other devices on the SPI bus.

## SMA Connector Clock Disconnect Jumper (P10)

The SMA connector ( J5 ) provides the ability to input a clock from a signal generator or other clock source. This signal is first put though a buffer, as illustrated in Figure 2-1 on page 2-2. When the SMA connector is not in use, remove the jumper to prevent any interfering with other devices on the net.

## PPI Data Routing Jumper (P36)

The flexibility of the EZ-Extender used with the Blackfin processor's single and double PPI requires the PPI data signals to be routed accordingly. Figure 2-2 and Figure 2-3 show the data flow when P36 is installed and when it is not installed.

<!-- image -->



When connecting to the OV6630AA evaluation module, ensure that the P36 jumper is not installed. The signals attached to PPI1 are used as input by the camera.

Figure 2-2. P36 Not Installed Data Flow

<!-- image -->

Figure 2-3. P36 Installed Data Flow

<!-- image -->

## External Clock Disable Jumper (P37)

The EZ-KIT Lite provides a 27 MHz clock, which can be used as a transmit clock for all of the interfaces as illustrated in Figure 2-1 on page 2-2. When the 27 MHz clock is not being used, remove the jumper to prevent the TX\_CLK signal from being driven. For information about other transmit clock sources, see 'Clock Routing Switch (SW2)' on page 2-5.

## A EZ-EXTENDER BILL OF MATERIALS

The bill of materials corresponds to 'EZ-Extender Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 74LVX244M SOIC20 | U8 | FAIRCHILD | 74LVX244M |
| 2 | 1 | SN74AHC1G00 SOT23-5 | U13 | TI | SN74AHC1G00DBVR |
| 3 | 6 | SN74LVC1G125 SOT23-5 | U4-6,U9,U12, U14 | TI | 74LVC1G125DBVRE4 |
| 4 | 4 | 74LVTH16245MEA SSOP48 | U1-2,U10-11 | FAIRCHILD | 74LVTH16245MEA |
| 5 | 1 | SN74LVC1G14DBV R SOT23-5 | U3 | DIGI-KEY | 296-11607-1-ND |
| 6 | 1 | DIP8DIP8SOC | U7 | MILL-MAX | 614-43-308-31-007000 |
| 7 | 3 | 0.0545x2CON018 | P1-3 | SAMTEC | TFC-145-32-F-D |
| 8 | 2 | DIP6 SWT017 | SW1,SW4 | C&K | TDA06H0SB1 |
| 9 | 1 | IDC 16X2 IDC16X2RASOC | J2 | SAMTEC | SSW-116-02-F-D-RA |
| 10 | 1 | IDC 20X2 IDC20X2RASOC | J3 | SAMTEC | SSW-120-02-G-D-RA |
| 11 | 1 | RJ45 8PIN CON_RJ45 | J1 | TYCO | 1-16609214-1 |
| 12 | 2 | DIP4 SWT018 | SW2-3 | ITT | TDA04HOSB1 |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 13 | 1 | SMA XPINS CON043 | J5 | JOHNSON COMP | 142-0701-201 |
| 14 | 1 | IDC 20x2 IDC20x2_S | P8 | AMP/TYCO | 5499910-9 |
| 15 | 1 | FLZ 32-PIN CON044 | J6 | JST | 32FLZ-SM1-R-TBLF |
| 16 | 5 | IDC2X1IDC2X1 | P7,P9-10,P36-37 | FCI | 90726-402HLF |
| 17 | 1 | 511/8W5%1206 | R9 | VISHAY | CRCW120651R0JKEA |
| 18 | 25 | 0.1UF 50V 10% 0805 | C1-10,C12-26 | AVX | 08055C104KAT |
| 19 | 14 | 10K1/10W5%0805 | R5-7,R11-12, R15-16,R21-25, R28,R30 | VISHAY | CRCW080510K0JNEA |
| 20 | 4 | 331/10W5%0805 | R10,R13,R18, R29 | VISHAY | CRCW080533R0JNEA |
| 21 | 5 | 10UF16V10%B | CT1-5 | AVX | TAJB106K016R |
| 22 | 2 | 01/10W5%0805 | R1,R14 | VISHAY | CRCW08050000ZSEA |
| 23 | 4 | 221/10W5%0805 | R3-4,R26-27 | VISHAY | CRCW080522R0JNEA |
| 24 | 3 | 1.2K 1/10W 5% 0805 | R17,R19-20 | VISHAY | CRCW08051K20JNEA |
| 25 | 8 | 22 125MW 5% RNS001 | RN1-8 | CTS | 744C083220JP |
| 26 | 1 | 10K 1/2W 10% RES002 | R8 | COPAL ELECT | CT9EW103 |

1

2

3

4

A

B

C

D

<!-- image -->

1

2

| BLACKFIN EZ-EXTENDER | BLACKFIN EZ-EXTENDER | BLACKFIN EZ-EXTENDER | BLACKFIN EZ-EXTENDER | BLACKFIN EZ-EXTENDER | BLACKFIN EZ-EXTENDER |
| - | - | - | - | - | - |
| SCHEMATIC | SCHEMATIC | SCHEMATIC | SCHEMATIC | SCHEMATIC | SCHEMATIC |
|  |  |  | 3 |  |  |
|  | C Size Board No. | A0186-2003 TITLE | Rev 2.0 |  |  |
|  | Date 4-24-2006_9:34 | Sheet | of 7 1 |  |  |

A

B

C

D

1

2

3

4

PPI0\_D[0:15]

PPI0\_D0

PPI0\_D2

A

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

P1\_76

P1\_78

P1\_80

P1\_82

P1\_84

P1\_86

5V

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

CON018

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

P1\_[5:86]

PPI0\_D1

PPI0\_D3

5V

CT1

10UF

B

Expanison Connector

P1

PPI0\_D0

PPI0\_D2

C17

0.1UF

0805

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

B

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

45X2

CON017

DNP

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

EXPANSION INTERFACE (TYPE B)

MOSI

MISO

PPI0\_SYNC2

(TMR2)

EXP\_PPI0\_CLK

PPI0\_D1

PPI0\_D3

PF[0:3]

PF2

PF0

PPI0\_D5

PPI0\_D7

PPI0\_D9

PPI0\_D11

PPI0\_D13

PPI0\_D15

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

P2\_36

P2\_38

P2\_40

P2\_42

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

CT2

10UF

B

Expanison Connector

P2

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

C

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

P2\_35

P2\_37

P2\_39

P2\_41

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

C4

0.1UF

0805

PPI0\_D4

PPI0\_D6

PPI0\_D8

PPI0\_D10

PPI0\_D12

PPI0\_D14

PF3

PF1

P2\_[5:86]

SCK

MOSI

MISO

(TMR2)

PPI0\_SYNC2

PPI0\_SYNC1

(TMR1)

Title

Size

C

Date PF2

PF0

PPI0\_D5

PPI0\_D7

PPI0\_D9

PPI0\_D11

PPI0\_D13

PPI0\_D15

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

P2\_36

P2\_38

P2\_40

P2\_42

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

P5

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

45X2

CON017

DNP

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN EZ-EXTENDER

EXPANSION CONNECTOR 1 AND 2

Board No.

A0186-2003

4-24-2006\_9:34

Sheet

2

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

P2\_35

P2\_37

P2\_39

P2\_41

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

D

PPI0\_D4

PPI0\_D6

PPI0\_D8

PPI0\_D10

PPI0\_D12

PPI0\_D14

PF3

PF1

SCK

PPI0\_SYNC1

(TMR1)

Rev

2.0

7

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

CT4

10UF

B

Expanison Connector

P3

A

A

C5

0.1UF

0805

5V

CT3

10UF

B

Expanison Connector

P3

PPI1\_SYNC2

C15

0.1UF

0805

PPI1\_D0

PPI1\_D2

PPI1\_D4

PPI1\_D6

PPI1\_D8

PPI1\_D10

PPI1\_D12

PPI1\_D14

P3\_6

P3\_8

P3\_28

P3\_30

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

5V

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

CON018

B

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

B

PPI1\_D1

PPI1\_D3

PPI1\_D5

PPI1\_D7

PPI1\_D9

PPI1\_D11

PPI1\_D13

PPI1\_D15

EXPANSION INTERFACE (TYPE B)

P3\_[1:90]

PPI1\_D0

PPI1\_D2

PPI1\_D4

PPI1\_D6

PPI1\_D8

PPI1\_D10

PPI1\_D12

PPI1\_D14

PIN 18 SIGNAL (OMNI PWDN)

ADSP-BF533

ADSP-BF561

PA7\_A

EXP\_PPI1\_CLK

PPI1\_SYNC2

PPI1\_SYNC1

EXT\_27MHZ\_CLK

PPI1\_D10 (=PF34)

P3\_6

P3\_8

P3\_28

P3\_30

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

P6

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

45X2

CON017

DNP

C

3.3V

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

Title

Size

C

Date PPI1\_D[0:15]

PIN 17 SIGNAL (OMNI RST)

ADSP-BF533

ADSP-BF561

PA6\_A

PPI1\_D11 (=PF35)

EXP\_PPI1\_CLK

PPI1\_SYNC1

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN EZ-EXTENDER

EXPANSION CONNECTOR 3

Board No.

A0186-2003

4-24-2006\_9:34

Sheet

D

3

of Rev

2.0

7

1

2

3

4

1

2

3

4

OMNIVISION\_PWDN

PF[0:3]

SCL

TX\_CLK

C13

0.1UF

0805

3.3V

CT5

10UF

B

LCD Connector

A

A

PF1

Y0

Y2

Y4

Y6

UV0

UV2

UV4

UV6

Camera Interface

J2

DATA\_A0

DATA\_A2

DATA\_A4

DATA\_A6

PWDN

SDA

SCL

GND

GND

EXCLK

DATA\_A8

DATA\_A10

DATA\_A12

DATA\_A14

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

DATA\_A1

DATA\_A3

DATA\_A5

DATA\_A7

RESET

FODD

HREF

VSYNC

PCLK

VIN

VIN

DATA\_A9

DATA\_A11

DATA\_A13

DATA\_A15

31

IDC16X2RASOC

LCD Connector

J6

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

20

21

22

23

24

25

26

27

28

29

30

31

32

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

CON044

LSB

MSB

Y1

Y3

Y5

Y7

PF3

UV1

UV3

UV5

UV7

DATA\_B0

DATA\_B1

DATA\_B2

DATA\_B3

DATA\_B4

DATA\_B5

DATA\_B6

DATA\_B7

DATA\_B8

DATA\_B9

DATA\_B10

DATA\_B11

DATA\_B12

DATA\_B13

DATA\_B14

DATA\_B15

R22

10K

0805

B

INV\_SCREEN

THERMISTOR1

THERMISTOR2

B

OMNIVISION\_RESET

5V

FSYNC1

FSYNC2

RX\_CLK

TX\_CLK

FSYNC1\_LCD

FSYNC2\_LCD

3.3V

R21

10K

0805

TP127

R2

0

0805

DNP

C1

0.1UF

0805

TP128

3.3V

R1

0

0805

C2

0.1UF

0805

TP129

TP130

C

ADC/Mixed Signal HSC Interface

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

40

39

IDC20X2RASOC

DAC HSC Interface

P8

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

40

39

IDC20X2\_S

C

DATA\_B15

DATA\_B14

DATA\_B13

DATA\_B12

DATA\_B11

DATA\_B10

DATA\_B9

DATA\_B8

DATA\_B7

DATA\_B6

DATA\_B5

DATA\_B4

DATA\_B3

DATA\_B2

DATA\_B1

DATA\_B0

DATA\_A0

DATA\_A1

DATA\_A2

DATA\_A3

DATA\_A4

DATA\_A5

DATA\_A6

DATA\_A7

DATA\_A8

DATA\_A9

DATA\_A10

DATA\_A11

DATA\_A12

DATA\_A13

DATA\_A14

DATA\_A15

TX\_CLK

Title

Size

C

Date DATA\_A[0:15]

TX\_CLK

FSYNC2

RX\_CLK

FSYNC1

DATA\_B[0:15]

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN EZ-EXTENDER

HSC/OMNIVISON/LCD CONNECTORS

Board No.

A0186-2003

4-24-2006\_9:34

Sheet

4

of

D

Rev

2.0

7

1

2

3

4

1

2

3

4

DATA\_A[0:15]

DATA\_B[0:15]

A

DATA\_A0

DATA\_A1

DATA\_A2

DATA\_A3

DATA\_A4

DATA\_A5

DATA\_A6

DATA\_A7

DATA\_A8

DATA\_A9

DATA\_A10

DATA\_A11

DATA\_A12

DATA\_A13

DATA\_A14

DATA\_A15

DATA\_B0

DATA\_B1

DATA\_B2

DATA\_B3

DATA\_B4

DATA\_B5

DATA\_B6

DATA\_B7

DATA\_B8

DATA\_B9

DATA\_B10

DATA\_B11

DATA\_B12

DATA\_B13

DATA\_B14

DATA\_B15

A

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

1

2

3

4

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

RN2

R1A

R2A

R3A

R4A

22

RNS001

RN3

R1A

R2A

R3A

R4A

22

RNS001

RN4

R1A

R2A

R3A

R4A

22

RNS001

RN5

R1A

R2A

R3A

R4A

22

RNS001

RN6

R1A

R2A

R3A

R4A

22

RNS001

RN7

R1A

R2A

R3A

R4A

22

RNS001

RN8

R1A

R2A

R3A

R4A

22

RNS001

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

DATA\_A\_R0

DATA\_A\_R1

DATA\_A\_R2

DATA\_A\_R3

DATA\_A\_R4

DATA\_A\_R5

DATA\_A\_R6

DATA\_A\_R7

DATA\_A\_R8

DATA\_A\_R9

DATA\_A\_R10

DATA\_A\_R11

DATA\_A\_R12

DATA\_A\_R13

DATA\_A\_R14

DATA\_A\_R15

DATA\_B\_R0

DATA\_B\_R1

DATA\_B\_R2

DATA\_B\_R3

DATA\_B\_R4

DATA\_B\_R5

DATA\_B\_R6

DATA\_B\_R7

DATA\_B\_R8

DATA\_B\_R9

DATA\_B\_R10

DATA\_B\_R11

DATA\_B\_R12

DATA\_B\_R13

DATA\_B\_R14

DATA\_B\_R15

JUMPER PLUG IN FOR LOOPBACK TEST/BF533

SJ2

P36

SHORTING

JUMPER

DEFAULT=NOT INSTALLED

DNP

1

2

DATA\_A\_R[0:15]

DATA\_B\_R[0:15]

DATA\_A\_R0

DATA\_A\_R1

DATA\_A\_R2

DATA\_A\_R3

DATA\_A\_R4

DATA\_A\_R5

DATA\_A\_R6

DATA\_A\_R7

DATA\_A\_R8

2

3

5

6

8

9

11

12

13

DATA\_A\_R9

14

16

DATA\_A\_R10

17

DATA\_A\_R11

19

DATA\_A\_R12

20

DATA\_A\_R13

22

DATA\_A\_R14

23

DATA\_A\_R15

DATA\_B\_R0

DATA\_B\_R1

DATA\_B\_R2

DATA\_B\_R3

DATA\_B\_R4

DATA\_B\_R5

DATA\_B\_R6

DATA\_B\_R7

DATA\_B\_R8

2

3

5

6

8

9

11

12

13

DATA\_B\_R9

14

16

DATA\_B\_R10

17

DATA\_B\_R11

19

DATA\_B\_R12

20

DATA\_B\_R13

22

DATA\_B\_R14

23

DATA\_B\_R15

U1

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

IDC2X1

1A1

1A2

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

T/~R1

T/~R2

OE1

47

46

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

24

48

OE2

25

74LVTH16245MEA

SSOP48

U10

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

1A2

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

T/~R1

T/~R2

OE1

47

46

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

24

48

OE2

25

74LVTH16245MEA

SSOP48

3.3V

R7

10K

0805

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

3.3V

B

B

R23

10K

0805

1

2

U13

4

SN74AHC1G00

SOT23-5

PPI0\_D[0:15]

DIR\_DAT

DATA\_B\_R0

1A1

47

DATA\_B\_R1

DATA\_B\_R2

DATA\_B\_R3

DATA\_B\_R4

DATA\_B\_R5

DATA\_B\_R6

DATA\_B\_R7

DATA\_B\_R8

1A2

46

44

1A3

43

1A4

41

1A5

40

1A6

38

1A7

37

1A8

36

DATA\_B\_R9

2A1

35

2A2

33

2A3

DATA\_B\_R10

32

2A4

DATA\_B\_R11

30

2A5

DATA\_B\_R12

29

2A6

DATA\_B\_R13

27

2A7

DATA\_B\_R14

26

2A8

DATA\_B\_R15

1

T/~R1

24

T/~R2

48

OE1

25

OE2

74LVTH16245MEA

SSOP48

R28

10K

0805

3.3V

U11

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

3.3V

C20

0.1UF

0805

74LVTH16245MTD

U10

C

FSYNC1

FSYNC2

PPI1\_D[0:15]

C

1

IDC2X1

FSYNC1\_LCD

FSYNC2\_LCD

3.3V

C7

0.1UF

0805

C19

0.1UF

0805

P9

74LVTH16245MTD

U1

C8

0.1UF

0805

2

3.3V

R3

22

0805

R4

22

0805

C26

0.1UF

0805

U13

Title

Size

C

Date R26

22

0805

R27

22

0805

3.3V

C22

0.1UF

0805

74LVTH16245MTD

3.3V

C9

0.1UF

0805

74LVTH16245MTD

U11

U2

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN EZ-EXTENDER

DATA/FSYNC BUFFERS

Board No.

A0186-2003

4-24-2006\_9:34

Sheet

U2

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

47

1A1

46

1A2

44

1A3

43

1A4

41

1A5

40

1A6

38

1A7

37

1A8

36

2A1

35

2A2

33

2A3

32

2A4

30

2A5

29

2A6

27

2A7

26

2A8

1

T/~R1

24

T/~R2

48

OE1

25

OE2

74LVTH16245MEA

SSOP48

1

4

2

SN74LVC1G125

SOT23-5

1

4

2

SN74LVC1G125

SOT23-5

C21

0.1UF

0805

U12

U14

R6

10K

0805

D

3.3V

C18

0.1UF

0805

D

R5

10K

0805

FS1

FS2

FS1\_LCD

FS2\_LCD

3.3V

C24

0.1UF

0805

U12

5

DIR\_FS1

DIR\_FS2

3.3V

C23

0.1UF

0805

of

U14

Rev

2.0

7

1

2

3

4

1

2

3

4

DIR\_DAT

DIR\_FS1

DIR\_FS2

SW1 (1-12) = OFF

SW1 (2-11) = OFF

SW1 (3-10) = OFF

SW1 (4-9) = OFF

SW1 (5-8) = OFF

SW1 (6-7) = OFF

SJ3

SHORTING

JUMPER

DEFAULT=NOT INSTALLED

DNP

EXT\_27MHZ\_CLK

R9

51

1206

A

J5

SMA

CON043

2

1

A

Direction Control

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

DIP6

SWT017

ON

12

11

10

9

8

7

3.3V

R16

10K

0805

R17

1.2K

0805

C25

0.1UF

0805

SN74LVC1G125

U9

3.3V

C3

0.1UF

0805

1

U7

OE/NC

DIP8SOC

R19

1.2K

0805

R20

1.2K

0805

P37

1

2

IDC2X1

U3

2

4

SN74LVC1G14DBVR

SOT23-5

3.3V

U9

PF0

3.3V

1

2

4

SN74LVC1G125

SOT23-5

R18

33

0805

OUT

5

CLOCK SQUARING CIRCUITRY

R10

33

0805

R11

10K

0805

R8

10K

RES002

R12

10K

0805

R30

10K

0805

RX\_CLK

R29

33

0805

TP4

TP1

1

P10

IDC2X1

3.3V

SW3 (1-8) = OFF

SW3 (2-7) = OFF

SW3 (3-6) = OFF

SW3 (4-5) = OFF

2

C11

0.1UF

0805

DNP

SN74LVC1G14

U3

3.3V

B

SJ1

C16

0.1UF

0805

SN74LVC1G125

U4

B

FS1

FS2

FS1\_LCD

FS2\_LCD

SW2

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

SW2 (1-8) = OFF

SW2 (2-7) = OFF

SW2 (3-6) = OFF

SW2 (4-5) = OFF

SHORTING

JUMPER

DEFAULT=NOT INSTALLED

DNP

3.3V

3.3V

C10

0.1UF

0805

SN74LVC1G125

U5

ON

8

7

6

5

3.3V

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

R24

10K

0805

TX\_CLK

C14

0.1UF

0805

SN74LVC1G125

U6

ON

ON

OSC

U7

8

7

6

5

12

11

10

9

8

7

R25

10K

0805

3.3V

C12

0.1UF

0805

PF2

PF3

PF2

PF3

U5

1

2

4

SN74LVC1G125

SOT23-5

U4

1

2

4

SN74LVC1G125

SOT23-5

PF[0:3]

MOSI

SCK

PPI1\_D[0:15]

3.3V

C6

0.1UF

0805

74LVX244M

U8

PF[0:3]

PPI0\_SYNC1

PPI0\_SYNC2

PPI1\_SYNC1

PPI1\_SYNC2

R13

33

0805

R14

0

0805

PPI1\_D10

PPI1\_D11

C

TP3

C

SW4 (1-12) = OFF

SW4 (2-11) = OFF

SW4 (3-10) = OFF

SW4 (4-9) = OFF

SW4 (5-8) = OFF

SW4 (6-7) = OFF

MISO

U8

2

1A1

4

1A2

6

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

74LVX244M

SOIC20

PF1

PF0

TP2

EXP\_PPI0\_CLK

EXP\_PPI1\_CLK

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

1

P7

Title

Size

C

Date

2

IDC2X1

BMOSI

BSCK

BCS\_L

3.3V

1

R15

10K

0805

U6

4

2

SN74LVC1G125

SOT23-5

MISO\_IN

OMNIVISION\_PWDN

OMNIVISION\_RESET

SCL

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN EZ-EXTENDER

CONFIGURATION - SPI INTERFACE

Board No.

A0186-2003

4-24-2006\_9:34

Sheet

6

D

SPI INTERFACE

J1

1

2

3

4

5

6

7

8

D

CON\_RJ45

of Rev

2.0

7

1

2

3

4

1

2

3

4

TP99

TP5

TP32

TP53

1

1

1

1

P17

0805

P16

0805

P18

0805

P19

0805

2

2

2

2

TP126

TP6

TP7

TP8

TP9

TP10

TP11

TP12

A

TP108

TP21

TP43

TP69

A

1

3

5

7

9

11

13

15

SOIC16

TP123

TP124

TP125

TP80

TP101

TP103

TP104

P13

2

4

6

8

10

12

14

16

P33

1

2

3

SOT23D

1

1

1

1

P20

0805

P21

0805

P22

0805

P23

0805

TP13

TP14

TP15

TP16

TP17

TP18

TP19

TP20

2

2

2

2

TP94

TP100

TP102

TP105

TP106

TP110

TP112

TP114

1

1

1

1

P24

0805

P25

0805

P26

0805

P27

0805

2

2

2

2

TP52

TP50

TP51

TP54

TP56

TP55

TP58

1

3

5

7

9

11

13

TP57

15

<!-- image -->

TP107

TP109

TP111

TP113

TP115

TP118

TP120

TP121

P12

SOIC16

2

4

6

8

10

12

14

16

1

1

1

1

P28

0805

P29

0805

P30

0805

P31

0805

TP59

TP60

TP61

TP62

TP63

TP64

TP65

TP66

2

2

2

2

B

TP116

TP117

TP119

TP122

B

C

TP89

TP91

TP90

TP33

TP34

TP36

TP35

TP38

TP37

TP40

TP39

TP41

TP42

C

P34

1

3

5

2

4

6

SOT23-6

PRT\_NUM=DNE

P15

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

SOIC20

TP92

TP93

TP95

TP22

TP23

TP24

TP25

TP26

TP27

TP28

TP29

TP30

TP31

TP46

TP44

TP45

TP68

TP86

TP84

TP85

TP82

TP83

TP79

TP81

TP88

TP87

P35

1

3

5

SOT23-6

P14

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

TP49

TP48

TP47

TP76

TP75

TP67

TP74

TP73

TP72

TP71

TP70

TP77

TP78

SOIC20

<!-- image -->

Title BLACKFIN EZ-EXTENDER

## BREADBOARD AREA FOOTPRINTS

Size

C

Date Board No.

A0186-2003

4-24-2006\_9:34

Sheet

7

2

4

6

D

D

of Rev

2.0

7

1

2

3

4

## I INDEX

| A ADC | D |
| - | - |
| (analog-to-digital converter) interface, 1-1 | DAC (digital-to-analog converter) interface, 1-2 |
| ADC/mixed-signal HSC interface, 2-3, 2-4 ADSP-BF533/561 processors MIS0 signal, 2-9 programmable flags, 2-4, 2-7, 2-8 architecture, of this EZ-Extender, 2-1 | data directing, 1-2, 1-3, 1-4, 2-4 signals, See PPI0, PPI1 transfer (PPI/HSC), 1-1 DATA_A net, 2-3, 2-4 DATA_B net, 2-3 |
| B bidirectional drivers, 2-1 bill of materials, A-1 | dimensions, of this EZ-Extender, ix DIP switches, See SWx direction control switch (SW1), 2-4 |
| block diagram, of this EZ-Extender, 2-1 board schematic, B-1 breadboard capabilities, viii | E expansion interface, viii |
| C camera | external clock disable jumper (P37), 2-11 F |
| See also OmniVision interface, 2-3, 2-4 clock disconnect jumper routing switch (SW2), | features, of this EZ-Extender, viii FLZ-type connector, 1-4 frame sync signals, 1-2, 1-3, 1-4, 2-1 FSYNC1-2 (ADC/HCS) frame sync signals, 2-3, 2-4, 2-7 |
| (P10), 2-5 | FSYNC1-2 (LCD) frame sync signals, |
| signals, 2-1, 2-3, 2-5 |  |
|  | 2-3, |
|  | 2-9 |

2-8

## Index

| G | P |
| - | - |
| general frame sync routing switch (SW3), 2-7 | P10 (SMA connector clock disconnect) jumper, 2-9 |
| general-purpose signals, 2-1 | P36 (PPI data routing) jumper, 2-10 P37 (ext clock disable) jumper, 2-11 |
| H | P7 (MISO disconnect) jumper, 2-9 parallel peripheral interfaces |
| HSC (high-speed converter), viii, 1-1, 1-2 | See also PPI0, PPI1 clocks, 1-1, 1-2, 1-3, 1-4 |
| I | clock sources, 2-6 |
| interfaces | PF0 programmable flag, 2-4 PF2-3 programmable flags, 2-7, 2-8 |
| ADC and mixed-signal HSC, 1-1 camera, 1-3 | PPI0_CLK signal, 2-3, 2-5 |
| DAC high-speed converter (HSC), 1-2 LCD display, 1-4 | PPI0 net, 2-3 PPI0_SYNC1-2 signals, 2-7, 2-8 PPI1_CLK signal, 2-3, 2-5 |
| J | PPI1 net, 2-3 PPI1_SYNC1-2 signals, 2-8 |
| jumpers, See Px | programmable flags, See PFx |
| L | R |
| LCD | RJ-45 connector, viii, 1-1 |
| backlight inverters, 1-4 frame sync routing switch (SW4), 2-8 | RX_CLK signal, 2-3, 2-6 |
| interface, 1-4, 2-3 | S schematic, B-1 |
| M | serial peripheral interconnect, See SPI |
| MISO | SMA connector (J5), 2-3, 2-6, 2-9 |
| disconnect jumper (P7), 2-9 signal, 2-9 | SO signal, 2-9 SPI |
| mixed-signal HSC interface, 1-1 | connector (J1) signals, 1-1 |
|  | surface mounted (SMT) footprints, viii |
| OmniVision OV6630AA module, 1-3, | SW2 (clock routing) switch, 2-5 |
| See also camera | SW3 (gen frame sync routing) switch, |
|  | SW4(LCDframe sync routing) switch, |
|  | 2-8 |
|  | 2-7 |
| 2-10 |  |
|  | SW1 (direction control) switch, 2-4 |
| O |  |

```
T
```

```
technical support, xi transmit clock, 2-11 mode, 2-1 TX_CLK signal, 2-3, 2-5, 2-11
```

## Index