<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Blackfin ®  USB-LAN EZ-Extender ®  Manual

Revision 2.2, July 2012

Part Number 82-000845-01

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

The Blackfin USB-LAN EZ-Extender is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Blackfin USB-LAN EZ-Extender has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC amended by 93/68/EEC and therefore carries the ' CE ' mark.

The Blackfin USB-LAN EZ-Extender has been appended to Analog Devices, Inc. Technical Construction File (TCF) referenced ' DSPTOOLS1 ' dated December 21, 1997 and was awarded CE Certification by an appointed European Competent Body as listed below.

Technical Certificate No: Z600ANA1.022

<!-- image -->

Issued by:

Technology International (Europe) Limited 60 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The Blackfin USB-LAN EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview ....................................................................... | viii |
| - | - |
| Purpose of This Manual ................................................................ | ix |
| Intended Audience ........................................................................ | ix |
| Manual Contents ........................................................................... | x |
| What's New in This Manual .......................................................... | xi |
| Technical Support ......................................................................... | xi |
| Supported Products ...................................................................... | xii |
| Product Information .................................................................... | xii |
| Analog Devices Web Site ........................................................ | xii |
| EngineerZone ........................................................................ | xiii |
| Related Documents ...................................................................... | xiv |
| USB-LAN EZ-EXTENDER INTERFACES |  |
| USB-LAN EZ-Extender Setup ....................................................... | 1-1 |
| USB Software ......................................................................... | 1-2 |
| Ethernet Software .................................................................... | 1-3 |
| USB 2.0 Interface ......................................................................... | 1-3 |
| Ethernet Interface ......................................................................... | 1-4 |

## Contents

| Optional ADSP-BF537 EZ-KIT Lite Interfaces ............................. | 1-5 |
| - | - |
| Power-Over-Ethernet .............................................................. | 1-5 |
| MII Interface .......................................................................... | 1-6 |
| USB-LAN EZ-EXTENDER HARDWARE REFERENCE | USB-LAN EZ-EXTENDER HARDWARE REFERENCE |
| System Architecture ...................................................................... | 2-2 |
| Jumper Settings ............................................................................ | 2-3 |
| Power Select Jumper (JP1) ....................................................... | 2-4 |
| LAN Power Jumper (JP2) ........................................................ | 2-5 |
| Link Jumper (JP3) .................................................................. | 2-5 |
| Switch Settings ............................................................................. | 2-6 |
| ADDR Enable Switch (SW1.1) ............................................... | 2-6 |
| FLAGS Enable Switch (SW1.2) ............................................... | 2-7 |
| USB IRQ Enable Switch (SW1.3) ........................................... | 2-7 |
| Test Mode Enable Switch (SW1.4) .......................................... | 2-8 |
| Serial ROM Enable Switch (SW2.1) ........................................ | 2-8 |
| IOS[2:0] Switch (SW2.2, SW2.3, SW2.4) ............................... | 2-9 |
| USB-LAN EZ-EXTENDER BILL OF MATERIALS | USB-LAN EZ-EXTENDER BILL OF MATERIALS |
| USB-LAN EZ-EXTENDER SCHEMATIC | USB-LAN EZ-EXTENDER SCHEMATIC |

INDEX

## PREFACE

Thank you for purchasing the Blackfin ®  USB-LAN EZ-Extender ® , Analog Devices, Inc. extender board to the EZ-KIT Lite ®  evaluation system for the ADSP-BF533, ADSP-BF537, and ADSP-BF561 Blackfin processors.

Blackfin processors are embedded processors that support a Media Instruction Set Computing (MISC) architecture. This architecture is the natural merging of RISC, media functions, and digital signal processing characteristics towards delivering signal processing performance in a microprocessor-like environment.

EZ-KIT Lites and USB-LAN EZ-Extenders are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) and VisualDSP++ ®  software development environments. The development environment facilitates advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and USB-LAN EZ-Extender assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools .

## Product Overview

The Blackfin USB-LAN EZ-Extender is a separately sold extender board that plugs onto the expansion interface of the ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite evaluation system.

The extender board aids the design and prototyping phases of the ADSP-BF533, ADSP-BF537, or ADSP-BF561 processor targeted applications.

The board extends the capabilities of the evaluation system by providing a connection between the asynchronous memory bus of the Blackfin processor (asynchronous memory bank 3) and either a USB 2.0 or a 10/100 Mbps Ethernet device.

Please visit www.analog.com/EX1-USBLAN for additional information, including CCES support.

The following is a list of the Blackfin USB-LAN EZ-Extender interfaces.

- USB 2.0 interface:
- PLX Technology NetChip 2272 device
- USB driver and application code
- USB logo certified
- Ethernet interface:
- SMSC LAN 91C111 device supported on the ADSP-BF533 and ADSP-BF561 EZ-KIT Lites
- IEEE802.3.AF compliant Power-Over-Ethernet (PoE) application on the ADSP-BF537 EZ-KIT Lite

- SMSC Media Independent Interface (MII) connector to evaluate different PHYs with the ADSP-BF537 EZ-KIT Lite
- Ethernet stack and application code
- No power supply required: derives power from the EZ-KIT Lite
- CE certified
- Dimensions: 3.13 in. (height) x 3.6 in. (width)

Before using any of the interfaces, follow the setup procedure in 'USB-LAN EZ-Extender Setup' on page 1-1.

Example programs are available to demonstrate capabilities of the Blackfin USB-LAN EZ-Extender board.

## Purpose of This Manual

The Blackfin USB-LAN EZ-Extender Manual describes operation and configuration of the extender board's components. A schematic and a bill of materials are provided as a reference for future Blackfin processor board designs.

## Intended Audience

This manual is a user's guide and reference to the Blackfin USB-LAN EZ-Extender. Programmers who are familiar with the Analog Devices Blackfin processor architecture, operation, and development tools are the primary audience for this manual.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'USB-LAN EZ-Extender Interfaces' on page 1-1 Provides basic board information.
- Chapter 2, 'USB-LAN EZ-Extender Hardware Reference' on page 2-1 Provides information on the hardware aspects of the board.
- Appendix A, 'USB-LAN EZ-Extender Bill of Materials' on page A-1
- Provides a list of components used to manufacture the

EZ-Extender board.

- Appendix B, 'USB-LAN EZ-Extender Schematic' on page B-1 Provides the resources to allow EZ-KIT Lite board-level debugging or to use as a reference design. Appendix B is part of the online help.

## What's New in This Manual

This is revision 2.2 of the Blackfin USB-LAN EZ-Extender Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support
- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- E-mail your questions about processors and processor applications to:

```
processor.support@analog.com or processor.china@analog.com (Greater China support)
```

## Supported Products

- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor. Locate one at:

[www.analog.com/adi-sales](http://www.analog.com/adi-sales)

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Products

The Blackfin USB-LAN EZ-Extender is designed as an extender board to the ADSP-BF533, ADSP-BF537, and ADSP-BF561 EZ-KIT Lite evaluation systems.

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

## 1 USB-LAN EZ-EXTENDER INTERFACES

This chapter provides the setup procedures for both the Blackfin USB-LAN EZ-Extender and the EZ-KIT Lite (ADSP-BF533, ADSP-BF537 or ADSP-BF561) and describes the interfaces the extender supports.

The information is presented in the following order.

- 'USB-LAN EZ-Extender Setup' on page 1-1
- 'USB 2.0 Interface' on page 1-3
- 'Ethernet Interface' on page 1-4
- 'Optional ADSP-BF537 EZ-KIT Lite Interfaces' on page 1-5

## USB-LAN EZ-Extender Setup

It is very important to set up all components of the system containing the Blackfin USB-LAN EZ-Extender, then apply power to the system. The following procedure is recommended for the correct setup.

Power your system after these steps are completed:

1. Read the applicable design interface section in this chapter-the text provides an overview of the interfac capabilities.
2. Read 'System Architecture' on page 2-2 to understand the physical connections of the extender board. For detailed information, refer to 'USB-LAN EZ-Extender Schematic' on page B-1.

3. Remove any rubber feet that may be attached to the EZ-KIT Lite. Install the four nylon feet and screws provided with the USB-LAN EZ-Extender in place of the rubber feet, in the mounting holes of the EZ-KIT Lite's printed circuit board (PCB). Flip the EZ-KIT Lite upside down so that the three expansion headers ( J1-3 ) are facing up.
4. Set the switches and jumpers on the USB-LAN EZ-Extender board. Use the block diagram in Figure 2-1 on page 2-2 in conjunction with 'Jumper Settings' on page 2-3 and 'Switch Settings' on page 2-6.
5. Set the switches and jumpers on the EZ-KIT Lite board. If not already, familiarize yourself with the EZ-KIT Lite documentation and schematic drawings (see 'Product Information').

Compare the expansion interface signals of the USB-LAN EZ-Extender board with the EZ-KIT Lite signals to ensure there is no contention. For example, it may be necessary to disable other devices connected to the expansion interface of the processor and disable the push buttons on the EZ-KIT Lite.

6. Install the USB-LAN EZ-Extender on the EZ-KIT Lite via the three-connector expansion interface.
7. Configure any other interfacing boards; for example, another EZ-Extender board.

## USB Software

For information on the USB software (host-side and device-side), refer to the readme text files in the Examples folder of the installation directory.

## Ethernet Software

For information on the LAN software, refer to the readme text files in the Examples folder of the installation directory.

## USB 2.0 Interface

The Blackfin USB-LAN EZ-Extender enables a connection between a USB 2.0 chip and Blackfin processor without any other programmable logic. The PLX Technology's NetChip 2272 device ties directly to the asynchronous memory bank 3 of the Blackfin processor. You can read from and write to the USB 2.0 controller by addressing the named memory bank directly.

You can reset the NetChip 2272 processor by asserting LOW these flag pins:

- PF11 on the ADSP-BF533 processor
- PF6 on the ADSP-BF537 processor
- PF11 on the ADSP-BF561 processor

The flag pins can be used for push buttons or LEDs on the respective EZ-KIT Lite; consequently, you must make the proper changes to that EZ-KIT Lite. The switch settings required for each of the respective EZ-KIT Lites are described in the readme text files in the Examples folder of the installation directory. The readme file describes the USB software, source code, drivers, and explains how to run a USB-based application.

<!-- image -->



For correct switch settings, refer to the schematic drawing of the respective device.

The USB IRQ line of the extender connects to PF10 on the ADSP-BF533/ADSP-BF561 processors and PF7 on the ADSP-BF537 processors. The flag pins can be used for push buttons or LEDs on the respective EZ-KIT Lites; consequently, you must make the proper changes to that EZ-KIT Lite.

When writing to and reading from the USB device using the EZ-KIT Lite, use memory addresses from Table 1-1.

Table 1-1. USB Device Memory

| Device Connects to | Starting Address | Ending Address |
| - | - | - |
| ADSP-BF533 EZ-KIT Lite | 0x2030 0000 | 0x2030 007F |
| ADSP-BF537 EZ-KIT Lite | 0x2030 0000 | 0x2030 007F |
| ADSP-BF561 EZ-KIT Lite | 0x2C00 0000 | 0x2C00 007F |

## Ethernet Interface

The USB-LAN EZ-Extender allows you to connect a 10/100 Mbps Ethernet chip to a Blackfin processor. The SMSC LAN91C111 device ties directly to the asynchronous memory bank 3 of the processor. You can read from and write to the Ethernet controller by addressing the named memory bank directly.

You can reset the Ethernet device by asserting the board reset on the ADSP-BF533 and ADSP-BF561 EZ-KIT Lites. The reset connects to a supervisory reset circuit managed by the Analog Devices ADM708 IC. ADM708 also asserts a reset to the Ethernet device at power-up.

The Ethernet IRQ line connects to the PF9 flag pin of the ADSP-BF533 processor and PF9 of the ADSP-BF561 processor. The flag pins can be used for push buttons or LEDs on the respective EZ-KIT Lites; consequently, you must make the proper changes to that EZ-KIT Lite. The switch settings required for each of the respective EZ-KIT Lites are described in the readme text files in the Examples folder of the installation directory. The readme file describes the LAN software, source code, drivers, and explains how to run an Ethernet application.

<!-- image -->



For correct switch settings, refer to the schematic drawing of the respective device.

When writing to and reading from the Ethernet device using the EZ-KIT Lite, use memory ranges from Table 1-2.

Table 1-2. LAN Device Memory

| Device Connects to | Starting Address | Ending Address |
| - | - | - |
| ADSP-BF533 EZ-KIT Lite | 0x2031 0000 | 0x2031 FFFF |
| ADSP-BF561 EZ-KIT Lite | 0x2C01 0000 | 0x2C01 FFFF |

## Optional ADSP-BF537 EZ-KIT Lite Interfaces

'Power-Over-Ethernet' and 'MII Interface' are two optional interfaces of the ADSP-BF537 EZ-KIT Lite. A description of each interface is as follows.

## Power-Over-Ethernet

When used in conjunction with the ADSP-BF537 EZ-KIT Lite, the Blackfin USB-LAN EZ-Extender allows you to power both the EZ-KIT Lite and extender via a 10/100 Mbps switch or a Midspan device that supports IEEE802.3.AF.

The ADSP-BF537 EZ-KIT Lite and extender must not be powered via the 7.5V supply when in Power-over-Ethernet (PoE) mode. You can make the appropriate jumper changes to the EZ-KIT Lite and extender, then connect the kit to the extender to power both boards via the switch or the Midspan device. You must use a switch or a Midspan device that supports power via the data pairs. The PoE circuitry does not work if a Midspan device powers only over the spare pins.

Table 1-3 shows a recommended Midspan device that supports both power over the spare pins and power over the data pairs.

Table 1-3. Midspan Device

| Power Sourcing Equipment | Manufacturer | Part Number |
| - | - | - |
| Midspan device | POWERDSINE 6 | PD-8006/AC |

Use the Ethernet connector on the EZ-KIT Lite for PoE applications. Power-over-Ethernet does not work properly if the Ethernet connector is used on the extender board. When in PoE mode, the blinking LEDs ( LED1-6] ) confirm successful power-up. Since PoE is intended as a simple demonstration of the power circuitry, you are not able to start a VisualDSP ++ session while in PoE mode.

Refer to 'Power Select Jumper (JP1)' on page 2-4 for the extender's PoE settings. Refer to the ADSP-BF537 EZ-KIT Lite Evaluation System Manual for the EZ-KIT Lite's PoE settings.

## MII Interface

The Media Independent Interface (MII) allows you to evaluate different PHY devices with the ADSP-BF537 EZ-KIT Lite. A separately purchased PHY evaluation board connects directly to the USB-LAN EZ-Extender. You need to purchase the J2 connector and solder it in order to connect the two boards. The part numbers for the SMSC evaluation boards and J2 connector are shown in Table 1-4.

Table 1-4. PHY Devices

| Part Description | Manufacturer | Manufacturer Part # |
| - | - | - |
| J2 20 x 2 connector | AMP/TYCO ELECTRONICS | 787170-4 |
| MII evaluation board | SMSC | EVB185 |
| MII evaluation board | SMSC | EVB183 |

## Optional ADSP-BF537 EZ-KIT Lite Interfaces

## 2 USB-LAN EZ-EXTENDER HARDWARE REFERENCE

This chapter describes the hardware design of the Blackfin USB-LAN EZ-Extender.

The following topics are covered.

- 'System Architecture' on page 2-2 Describes the board configuration and explains how the board components interface with the processor and EZ-KIT Lite.
- 'Jumper Settings' on page 2-3 Describes the on-board configuration jumpers.
- 'Switch Settings' on page 2-6 Describes the on-board switches.

## System Architecture

A block diagram of the Blackfin USB-LAN EZ-Extender is shown in Figure 2-1.

Figure 2-1. Block Diagram

<!-- image -->

## Jumper Settings

Before using the Blackfin USB-LAN EZ-Extender, follow the setup procedure in 'USB-LAN EZ-Extender Setup' on page 1-1.

Figure 2-2 shows the locations of all jumper headers. A two-pin jumper can be placed on the respective jumper header for different functionality. The following sections describe all possible jumper settings and associated functionality.

Figure 2-2. Jumper Locations

<!-- image -->

## Power Select Jumper (JP1)

By default, the power select jumper, JP1 , must have no jumpers on any of its pins. The jumpers can be used only when the extender is plugged onto an ADSP-BF537 EZ-KIT Lite (see Table 2-1).

Table 2-1. JP1 Settings

| Source of 5V Power | JP1 Setting |
| - | - |
| EZ-KIT Lite power | No jumpers (default) |
| USB test mode (do not use) | JP1.1 and JP1.2 |
| Power-over-Ethernet | JP1.2 and JP1.3 |

When using the extender with an ADSP-BF533 or an ADSP-BF561 EZ-KIT Lite, you must not place any jumpers on JP1 . Placing a jumper on JP1 can damage the extender board and/or the EZ-KIT Lite. You must power the ADSP-BF533/ADSP-BF561 EZ-KIT Lite and USB-LAN EZ-Extender with the 7.5V power supply provided with the EZ-KIT Lite.

When using the extender with an ADSP-BF537 EZ-KIT Lite with the Power-over-Ethernet feature, you must place a jumper between JP1 pin 2 and JP1 pin 3. You must power both the EZ-KIT Lite and USB-LAN EZ-Extender with the CAT5E Ethernet cable, which provides power over the signal pairs. The Ethernet cable must be plugged into the Ethernet connector of the ADSP-BF537 EZ-KIT Lite, but not the USB-LAN EZ-Extender. Use the 7.5V power supply provided with the EZ-KIT Lite.

When using the extender with an ADSP-BF537 EZ-KIT Lite without the Power-over-Ethernet, you must not place any jumpers on JP1 . You must power both the EZ-KIT Lite and extender with the 7.5V power supply provided with the EZ-KIT Lite.

For an overview of the Power-over-Ethernet interface, refer to 'Power-Over-Ethernet' on page 1-5.

## LAN Power Jumper (JP2)

The LAN power jumper, JP2 , is used to power the SMSC 91C111 device with 3.3V (see Table 2-2). By default and in general, the jumper is plugged in for extra flexibility. You must make changes to JP2 only when no power is applied to the USB-LAN EZ-Extender and/or the EZ-KIT Lite.

Table 2-2. JP2 Settings

| Functionality | JP2 Setting |
| - | - |
| No power to the LAN91C111 | No jumper |
| All other cases | JP2.1 and JP2.2 (default) |

## Link Jumper (JP3)

The link jumper, JP3 , connects directly to the link status pin of the SMSC 91C111 device (see Table 2-3). The default setting is to keep JP3 unpopulated. When JP3 is populated, it sends a logic 0 or LOW to the input port used to convey the LINK status ( EPHSR bit 14). For more information about populating the link jumper, refer to the SMSC LAN91C111 data sheet.

Table 2-3. JP3 Settings

| Functionality | JP3 Setting |
| - | - |
| Logic low on 91C111 link status pin | JP3.1 and JP3.2 |
| All other cases | No jumper (default) |

## Switch Settings

Before using the Blackfin USB-LAN EZ-Extender, follow the setup procedure in 'USB-LAN EZ-Extender Setup' on page 1-1.

Figure 2-3 shows the locations of all switches. The following sections describe all possible switch settings and associated functionality.

Figure 2-3. Switch Locations

<!-- image -->

## ADDR Enable Switch (SW1.1)

The address enable switch, SW1.1 , is used to control output of the Blackfin address bus buffer (see Table 2-4). By default, the switch is set to ON . When SW1.1 is OFF , you cannot communicate to the USB or Ethernet processor. The address enable switch adds flexibility to the processors because you can turn the switch OFF when capacitive loading is an issue present with other peripherals on the EZ-KIT Lite.

Table 2-4. SW1.1 Settings

| Functionality | SW1.1 Setting |
| - | - |
| Blackfin address buffer ( U1 ) enabled | ON (default) |
| Blackfin address buffer ( U1 ) disabled | OFF |

## FLAGS Enable Switch (SW1.2)

The flags enable switch, SW1.2 , is used to control output of the Blackfin flags multiplexer (see Table 2-5). By default, the SW1.2 switch is set to ON . When SW1.2 is OFF , you cannot communicate to the USB or Ethernet processor. The flags enable switch adds flexibility to the extender-when the switch is OFF , the flags can be used for other peripherals on the EZ-KIT Lite.

Table 2-5. SW1.2 Settings

| Functionality | SW1.2 Setting |
| - | - |
| FLAGS ( U12 ) enabled | ON (default) |
| Blackfin FLAGS ( U12 ) disabled | OFF |

## USB IRQ Enable Switch (SW1.3)

The USB IRQ enable switch, SW1.3 , is used to control a connection between the Netchip 2272 IRQ line and respective flag pin of the Blackfin processor (see Table 2-6). The switch connects the USB\_IRQ line with PF10 on the ADSP-BF533/ADSP-BF561 processor and PF7 on the ADSP-BF537 processor. By default, the USB IRQ enable switch is ON . When SW1.3 is OFF , communication with the USB device cannot be established. The SW1.3 adds flexibility to the extender-when the switch is OFF , the flag can be used for other peripherals on the EZ-KIT Lite.

## Switch Settings

Table 2-6. SW1.3 Settings

| Functionality | SW1.3 Setting |
| - | - |
| USB IRQ enabled | ON (default) |
| USB IRQ disabled | OFF |

## Test Mode Enable Switch (SW1.4)

The test mode enable switch, SW1.4 , is an internal test pin and should not be used (see Table 2-7). By default SW1.4 is OFF .

Table 2-7. SW1.4 Settings

| Functionality | SW1.4 Setting |
| - | - |
| Test mode enabled | ON |
| Test mode disabled | OFF (default) |

## Serial ROM Enable Switch (SW2.1)

The serial ROM enable switch, SW2.1 , is used to control a connection between the LAN91C111 Ethernet chip and its serial ROM ( U3 ) (see Table 2-8). When the switch is disabled, the Ethernet chip loads its Media Access Control (MAC) address from the serial ROM. By default SW2.1 is OFF . When the switch is ON , you cannot communicate with the provided Ethernet application code. The switch adds flexibility to the extenderyou can modify the application code and generate another MAC address when SW2.1 is ON .

Table 2-8. SW2.1 Settings

| Functionality | SW2.1 Setting |
| - | - |
| Serial ROM disabled | ON |
| Serial ROM enabled | OFF (default) |

## IOS[2:0] Switch (SW2.2, SW2.3, SW2.4)

The IOS[2:0] bits on the Blackfin USB-LAN EZ-Extender are connected directly to the IOS[2:0] pins of the LAN91C111 Ethernet chip. By default, the switches are OFF . The IOS[2:0] pins are used in conjunction with the Serial ROM Enable Switch (SW2.1) to select between the predefined EEPROM configurations. For more information about the switches, refer to the SMSC LAN91C111 data sheet.

## Switch Settings

## A USB-LAN EZ-EXTENDER BILL OF MATERIALS

The bill of materials corresponds to 'USB-LAN EZ-Extender Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 25MHZ OSC005 | Y1 | EPSON | MA-505 25.0000 MHZ |
| 2 | 1 | SN74AHC1G00 SOT23-5 | U2 | TI | SN74AHC1G00DBVR |
| 3 | 1 | PI74AVC+16244 TSSOP48 | U1 | PERICOM SEMI | PI74AVC+16244AE |
| 4 | 1 | 93LC46B SOIC8 | U3 | MICROCHIP | 93LC46B/SNG |
| 5 | 1 | LAN91C111 TQFP128 | U7 | SMSC | LAN91C111-NU |
| 6 | 1 | NET2272 TQFP64 | U9 | NET CHIP | NET2272REV1A-LF |
| 7 | 3 | PI3B16245 TSSOP48 | U10,U16-17 | PERICOM SEMI | PI3B16245AE |
| 8 | 1 | PI3B3257 TSSOP16 | U12 | PERICOM SEMI | PI3B3257LE |
| 9 | 1 | 74LVC139 TSSOP16 | U5 | PHILIPS | 74LVC139PW |
| 10 | 1 | 30MHZ OSC010 | Y2 | ECLIPTEK | E2SAA10-30.000M |
| 11 | 1 | PA1134 ICS005 | T1 | PULSE | PA1134NL |
| 12 | 1 | PS2911-1 ICS006 | U8 | NEC | PS2911-1-F3-A |
| 13 | 1 | SI3440DV TSOP6 | U11 | VISHAY | Si3440DV-T1-E3 |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 14 | 1 | TLV431A SOT23-3 | U13 | ON-SEMI | TLV431ASN1T1G |
| 15 | 1 | LTC4267 SSOP16 | U4 | LINEAR TECH | LTC4267CGN#PBF |
| 16 | 1 | ADP3330ARTZ-33 SOT23-6 | VR2 | ANALOG DEVICES | ADP3330ARTZ3.3-RL7 |
| 17 | 1 | ADP3330ARTZ-25 SOT23-6 | VR1 | ANALOG DEVICES | ADP3330ARTZ-2.5-R7 |
| 18 | 1 | USB 4PIN CON009 | J3 | MILL MAX | 897-43-004-90-000000 |
| 19 | 3 | 0.05 45x2 CON018 | P1-3 | SAMTEC | TFC-145-32-F-D |
| 20 | 2 | DIP4 SWT018 | SW1-2 | ITT | TDA04HOSB1 |
| 21 | 1 | RJ45 8PIN CON_RJ45B | J1 | HALO ELEC- TRONIC | HFJ11-2450E-RL |
| 22 | 2 | IDC 2X1 IDC2X1 | JP2-3 | FCI | 90726-402HLF |
| 23 | 1 | IDC 3X1 IDC3X1 | JP1 | FCI | 90726-403HLF |
| 24 | 1 | 0 1/4W 5% 1206 | R56 | KOA | 0.0ECTRk7372BTTED |
| 25 | 2 | YELLOW LED001 | LED1-2 | PANASONIC | LN1461C |
| 26 | 7 | 0.01UF 100V 10% 0805 | C1,C3,C6,C8, C11,C13,C16 | AVX | 08051C103KAT2A |
| 27 | 36 | 0.1UF 50V 10% 0805 | C2,C7,C9-10, C12,C19-27, C30-41,C43, C48-56 | AVX | 08055C104KAT |
| 28 | 32 | 10K 1/10W 5% 0805 | R1-4,R8,R10-18, R36-45,R48,R57, R60-65 | VISHAY | CRCW080510K0JNEA |
| 29 | 1 | 33 1/10W 5% 0805 | R55 | VISHAY | CRCW080533R0JNEA |
| 30 | 1 | 4.7K 1/10W 5% 0805 | R34 | VISHAY | CRCW08054K70JNEA |

## USB-LAN EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 31 | 1 | 1M 1/10W 5% 0805 | R6 | VISHAY | CRCW08051M00JNEA |
| 32 | 1 | 1.5K 1/10W 5% 0805 | R20 | VISHAY | CRCW08051K50FKEA |
| 33 | 3 | 10UF 16V 10% B | CT1-3 | AVX | TAJB106K016R |
| 34 | 1 | 300MA LL4148 DL35 | D3 | DIODES INC | LL4148-13 |
| 35 | 5 | 600 100MHZ 500MA 1206 | FER1-4,FER7 | STEWARD | HZ1206B601R-10 |
| 36 | 1 | 11.0K 1/8W 1% 1206 | R25 | VISHAY | CRCW120611K0FKEA |
| 37 | 2 | 30PF 100V 5% 1206 | C14-15 | AVX | 12061A300JAT2A |
| 38 | 1 | 47.0K 1/10W 1% 0805 | R7 | VISHAY | CRCW080547K0FKEA |
| 39 | 4 | 0 1/10W 5% 0805 | R28-29,R46,R54 | VISHAY | CRCW08050000Z0EA |
| 40 | 1 | 3.32K 1/10W 1% 0805 | R53 | PANASONIC | ERJ-6ENF3321V |
| 41 | 2 | 42 100MHZ 4A 0805 | FER5-6 | DIGI-KEY | 587-1768-2-ND |
| 42 | 2 | 39.0 1/10W 1% 0805 | R19,R21 | DIGI-KEY | 311-39.0CRTR-ND |
| 43 | 4 | 0.47UF 16V 10% 0805 | C4-5,C44-45 | AVX | 0805YC474KAT2A |
| 44 | 3 | 1UF 10V 10% 0805 | C17-18,C42 | AVX | 0805ZC105KAT2A |
| 45 | 1 | 680UF 6.3V 10% E | CT6 | AVX | TPSE687K006R0045 |
| 46 | 1 | 100.0 1/10W 1% 0805 | R51 | DIGI-KEY | 311-100CRCT-ND |
| 47 | 2 | 10PF 50V 5% 0805 | C46-47 | AVX | 08055A100JAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 48 | 4 | 24.9 1/10W 1% 0805 | R26-27,R30-31 | DIGI-KEY | 311-24.9CRTR-ND |
| 49 | 2 | 49.9 1/10W 1% 0805 | R32-33 | DIGI-KEY | 311-49.9CRCT-ND |
| 50 | 1 | 2.43K 1/10W 1% 0805 | R5 | DIGI-KEY | 311-2.43KCRTR-ND |
| 51 | 1 | 40A SMAJ58A DIO003 | D1 | DIODES INC | SMAJ58A-13-F |
| 52 | 1 | 10A SBM1040 DIO004 | D2 | DIODES INC | SBM1040-13-F |
| 53 | 1 | 0.8A HD01 MDIP4 | D4 | DIODES INC | HD01-T |
| 54 | 1 | 68.1 1/10W 1% 0805 | R47 | VISHAY | CRCW080568R1FNEA |
| 55 | 1 | 6.81K 1/10W 1% 0805 | R49 | VISHAY | CRCW08056K81FNEA |
| 56 | 1 | 0.12 1/10W 1% 0603 | R50 | PANASONIC | ERJ-3RSFR12V |
| 57 | 2 | 330 1/8W 5% 1206 | R22-23 | DALE | CRCW1206330RJNEA |
| 58 | 1 | 10.0K 1/8W 1% 1206 | R52 | DALE | CRCW120610K0FKEA |
| 59 | 1 | 4.7UF 10V 20% B | CT4 | DIGI-KEY | 399-3724-2-ND |
| 60 | 1 | 1K 1/8W 5% 0805 | R9 | DIGI-KEY | 311-1.0KARTR-ND |

1

2

3

4

A

A

B

D

C

## BLACKFIN USB-LAN EZ-EXTENDER SCHEMATIC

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

A

<!-- image -->

A

B

B

533\_PF11

533\_PF9

AMS3

ARE

## EXPANSION INTERFACE (TYPE B)

3.3V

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

533\_PF10

AWE

C

3.3V

R61

10K

0805

C

R60

10K

0805

R45

10K

0805

R8

10K

0805

TP2

TXD0

TXD2

TX\_EN

TP3

CLK\_OUT\_EXP1

PHYINT

RXD0

RXD2

RX\_DV

RX\_ER

MDC

561\_ABE3

561\_ABE2

ABE1

ABE0

Title

Size

C

Date

3.3V 5V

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

ANALOG

537\_DMAR

TXD1

TXD3

TX\_CLK

COL

RXD1

RXD3

RX\_CLK

CRS

MDIO

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN USB-LAN EZ-EXTENDER

EXPANSION INTERFACE

Board No.

A0187-2003

10-11-2007\_16:18

Sheet

D

D

1

2

U2

4

SN74AHC1G00

SOT23-5

Decoupling Cap for U2

3.3V

C27

0.1UF

0805

2

of RESET

Rev

2.1

6

1

2

3

4

1

2

3

4

DSP\_D[0:31]

USB\_EN

LAN\_EN

DSP\_D0

DSP\_D1

DSP\_D2

DSP\_D3

DSP\_D4

DSP\_D5

DSP\_D6

DSP\_D7

DSP\_D8

DSP\_D9

DSP\_D10

DSP\_D11

DSP\_D12

DSP\_D13

DSP\_D14

DSP\_D15

DSP\_D0

DSP\_D1

DSP\_D2

DSP\_D3

DSP\_D4

DSP\_D5

DSP\_D6

DSP\_D7

DSP\_D8

DSP\_D9

DSP\_D10

DSP\_D11

DSP\_D12

DSP\_D13

DSP\_D14

DSP\_D15

DSP\_D16

DSP\_D17

DSP\_D18

DSP\_D19

DSP\_D20

DSP\_D21

DSP\_D22

DSP\_D23

DSP\_D24

DSP\_D25

DSP\_D26

DSP\_D27

DSP\_D28

DSP\_D29

DSP\_D30

DSP\_D31

A

A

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

48

25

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

48

25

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

48

25

U17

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

OE1

OE2

TSSOP48

U16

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

OE1

OE2

TSSOP48

U10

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

OE1

OE2

TSSOP48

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

A17

0

0

1

1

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

23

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

23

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

23

A16

0

1

0

1

USB\_D0

USB\_D1

USB\_D2

USB\_D3

USB\_D4

USB\_D5

USB\_D6

USB\_D7

USB\_D8

USB\_D9

USB\_D10

USB\_D11

USB\_D12

USB\_D13

USB\_D14

USB\_D15

LAN\_D0

LAN\_D1

LAN\_D2

LAN\_D3

LAN\_D4

LAN\_D5

LAN\_D6

LAN\_D7

LAN\_D8

LAN\_D9

LAN\_D10

LAN\_D11

LAN\_D12

LAN\_D13

LAN\_D14

LAN\_D15

LAN\_D16

LAN\_D17

LAN\_D18

LAN\_D19

LAN\_D20

LAN\_D21

LAN\_D22

LAN\_D23

LAN\_D24

LAN\_D25

LAN\_D26

LAN\_D27

LAN\_D28

LAN\_D29

LAN\_D30

LAN\_D31

BF561 DSP ADDR RANGE

0x2C00 0000

-

USB\_D[0:15]

LAN\_D[0:31]

PERIPHERAL

0x2C00 007F

0x2C01 0000

0x2C02 0000

0x2C03 0000

-

-

-

0x2C01 FFFF

0x2C02 FFFF

0x2C03 FFFF

USB

LAN

N/A

N/A

DSP\_A16

DSP\_A17

AMS3

Decoupling Caps for U10

3.3V

C30

0.1UF

0805

C31

0.1UF

0805

A17

0

0

1

1

A16

0

1

0

1

B

B

R65

10K

0805

C33

0.1UF

0805

U5

1A0

2

3

1A1

14

2A0

13

2A1

1

EN1

15

EN2

TSSOP16

C32

0.1UF

0805

Decoupling Caps for U17

3.3V

C56

0.1UF

0805

Decoupling Caps for U5

3.3V

C34

0.1UF

0805

BF533/BF537 DSP ADDR RANGE

0x2030 0000

-

0x2030 007F

0x2031 0000

0x2032 0000

0x2033 0000

-

-

-

0x2031 FFFF

0x2032 FFFF

0x2033 FFFF

C55

0.1UF

0805

3.3V

R63

10K

0805

4

1Y0

5

1Y1

6

1Y2

7

1Y3

12

2Y0

11

2Y1

10

2Y2

9

2Y3

R62

10K

R64

10K

0805

0805

Decoupling Caps for U16

3.3V

C52

0.1UF

0805

C54

0.1UF

0805

PERIPHERAL

USB

LAN

N/A

N/A

C51

0.1UF

0805

C53

0.1UF

0805

USB\_EN

LAN\_EN

C50

0.1UF

0805

C49

0.1UF

0805

ADDR1

561\_ABE3

R35

0

0805

DNP

R34

4.7K

0805

C

C

DSP\_A[1:15]

3.3V

R54

0

0805

R4

10K

0805

ADDR\_EN

561\_PF9\_537\_PF5

561\_PF10\_537\_PF7

561\_PF11\_537\_PF6

561\_ADDR1

533\_PF9

533\_PF10

533\_PF11

ADDR1

FLAG\_EN

561\_PF12

DSP\_A1

DSP\_A2

DSP\_A3

DSP\_A4

DSP\_A5

DSP\_A6

DSP\_A7

DSP\_A8

DSP\_A9

DSP\_A10

DSP\_A11

DSP\_A12

DSP\_A13

DSP\_A14

DSP\_A15

3.3V

R1

10K

U1

47

1A1

46

1A2

44

1A3

43

1A4

41

2A1

40

2A2

38

2A3

37

2A4

36

3A1

35

3A2

33

3A3

32

3A4

30

4A1

29

4A2

27

4A3

26

4A4

1

OE1

48

OE2

25

OE3

24

OE4

PI74AVC+16244

TSSOP48

R3

10K

0805

SEL=0 FOR BF561 USE

SEL=0 FOR BF537 USE

SEL=1 FOR BF533 USE

USB\_IRQ

561\_ADDR1

Title

Size

C

Date

0805

3.3V

U12

2

IA0

5

IB0

11

IC0

14

ID0

3

IA1

6

IB1

10

IC1

13

ID1

15

EN

1

SEL

TSSOP16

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

YA

YB

YC

YD

4

7

9

12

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

3.3V\_USB

R2

10K

0805

ADDR[1:15]

D

Decoupling Caps for U1

3.3V

C38

0.1UF

0805

LAN\_IRQ

533\_561\_USB\_IRQ

USB\_RESET

LAN\_ADDR1

DEFAULT SETTING = ON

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

ANALOG

C39

0.1UF

0805

Decoupling Cap for U12

3.3V

C40

0.1UF

0805

ADDR\_EN

FLAG\_EN

533 OPERATION

561 OPERATION

C37

0.1UF

0805

*

SW1.1

ON

U1

ENABLED

*

SW1.2

ON

U12

ENABLED

SW1.3

*

ON

ON

537 OPERATION

ON

* Denotes default position

ADDR\_EN

FLAG\_EN

533\_561\_USB\_IRQ

537\_DMAR

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN USB-LAN EZ-EXTENDER

BUS SWITCHES

Board No.

10-11-2007\_16:18

A0187-2003

D

ON

8

7

6

5

Sheet

3

C36

0.1UF

0805

SW1.1

OFF

U1

HI-Z

SW1.2

OFF

U12

HI-Z

SW1.4

*

OFF

OFF

OFF

Rev

2.1

6

of

1

2

3

4

1

2

3

4

C46

10PF

0805

Y2

30MHZ

OSC010

C47

10PF

0805

3.3V\_USB

A

ADDR[2:6]

USB\_RESET

USB\_ALE

USB\_EN

ARE

AWE

USB\_DMARD

USB\_DMAWR

USB\_DACK

USB\_EOT

USB\_TEST

USB\_TRST

USB\_TCM2

USB\_VBUS

R5

2.43K

0805

AGND

AVCC 2.5V

A

1

48

3

15

11

27

42

55

7

U9

VDDC1

VDDC2

VDD25

AVDD

PVDD

VDDIO1

VDDIO2

VDDIO3

VDD33

NET2272

TQFP64

ADDR2

ADDR3

ADDR4

ADDR5

ADDR6

R7

47.0K

U9

LA0

LA1

LA2

LA3

LA4

RESET

ALE

CS

IOR

IOW

DMARD

DMAWR

DACK

EOT

TEST

TRST

TMC2

XIN

XOUT

RREF

VBUS

NET2272

TQFP64

0805

USB 2.0

32

31

30

29

28

58

53

61

59

60

50

34

51

52

18

40

17

25

26

13

64

USB 2.0

24

VSSC1

VSSC2

VSSIO1

VSSIO2

VSSIO3

GND1

GND2

AVSS1

AVSS2

COM

56

33

41

54

4

10

12

14

16

AGND

LD0

LD1

LD2

LD3

LD4

LD5

LD6

LD7

LD8

LD9

LD10

LD11

LD12

LD13

LD14

LD15

LCLKO

DREQ

IRQ

RSDM

DM

DP

RSDP

RPU

19

20

21

22

23

35

36

37

38

39

43

44

45

46

47

49

57

62

63

9

8

6

5

2

USB\_D0

USB\_D1

USB\_D2

USB\_D3

USB\_D4

USB\_D5

USB\_D6

USB\_D7

USB\_D8

USB\_D9

USB\_D10

USB\_D11

USB\_D12

USB\_D13

USB\_D14

USB\_D15

USB\_LCLK0

USB\_DREQ

R20

1.5K

0805

TP4

B

USB\_D[0:15]

3.3V\_USB

R9

10K

0805

R19

39.0

0805

R21

39.0

0805

USB\_DMARD

USB\_DMAWR

USB\_ALE

USB\_DACK

USB\_EOT

USB\_TEST

USB\_TRST

USB\_TCM2

USB\_DREQ

B

USB\_IRQ

USB\_VBUS

3.3V\_USB

3.3V\_USB

R10

10K

0805

R12

10K

0805

R11

10K

0805

R13

10K

0805

FER5

42

0805

R14

10K

0805

V\_SELECT

R46

0

0805

FER6

42

0805

R15

10K

0805

R16

10K

0805

C42

1UF

0805

1

2

3

4

5

R6

1M

0805

VCC

D-

D+

GND

SHELL

CON009

USB

R17

10K

0805

J3

C1

0.01UF

0805

R18

10K

0805

C2

0.1UF

0805

AVCC

AGND

C

5V

C45

0.47UF

0805

Decoupling Caps for U9

C3

CT1

0.01UF

0805

C

10UF

B

VR1

2

INPUT

6

SD

C4

0.47UF

0805

2

6

VR2

INPUT

SD

C7

0.1UF

0805

1

OUTPUT

3

ERR

GND

4

ADP3330ARTZ-25

SOT23-6

1

OUTPUT

3

ERR

GND

4

ADP3330ARTZ-33

SOT23-6

2.5V

C6

0.01UF

0805

Title

Size

C

Date

2.5V

C5

0.47UF

0805

3.3V\_USB

C44

0.47UF

0805

Decoupling Caps for U9

C9

C8

0.1UF

0805

0.01UF

CT2

10UF

0805

B

ANALOG

D

AVCC

3.3V\_USB

C11

0.01UF

FER1

600

1206

C10

0.1UF

0805

0805

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN USB-LAN EZ-EXTENDER

USB

Board No.

10-11-2007\_16:18

A0187-2003

D

2.5V

Sheet FER2

600

1206

FER7

600

1206

SHGND

Decoupling Caps for U9

C12

C13

0.1UF

0805

0.01UF

0805

4

AGND

of CT3

10UF

B

Rev

2.1

6

1

2

3

4

1

2

3

4

3.3V\_LAN

R36

10K

0805

U3

6

PE

MicroWire

7

PRE

EEPROM DISABLED

*

Serial EEPROM

LAN\_ADDR1

ADDR[2:15]

1

CS

2

SK

DI

3

DO

93LC46B

SOIC8

ABE0

ABE1

561\_ABE2

561\_ABE3

LAN\_EN

RESET

LAN\_ADS

LAN\_LCLK

LAN\_RDYRTN

ARE

AWE

LAN\_DATACS

LAN\_CYCLE

LAN\_W/R~

LAN\_VLBUS

SW2.1

SW2.2

ON

EEPROM ENABLED

OFF

X

X

* Denotes Default Setting

"X"  DENOTES DON'T CARE VALUE

PLEASE REFER TO SMSC DATASHEET FOR MORE INFO ON IOS[2:0]

Decoupling Caps for U7

3.3V\_LAN

C21

0.1UF

0805

4

C17

C19

1UF

0805

0.1UF

0805

A

SW2.3

X

X

A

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

SW2.4

X

X

C20

0.1UF

0805

ON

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

8

7

6

5

78

79

80

81

82

83

84

85

86

87

88

89

90

91

92

10

9

7

8

6

5

4

3

94

95

96

97

41

30

37

42

46

31

32

34

35

36

40

U7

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

EECS

EESK

EEDO

EEDI

ENEEP

IOS2

IOS1

IOS0

BE0

BE1

BE2

BE3

AEN

RESET

ADS

LCLK

RDYRTN

RD

WR

DATACS

CYCLE

W/R~

VLBUS

LAN91C111

TQFP128

C22

0.1UF

0805

10/100

ETHERNET

C23

0.1UF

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

ARDY

SRDY

INTR0

LDEV

LEDA

107

106

105

104

102

101

100

99

76

75

74

73

71

70

69

68

66

65

64

63

61

60

59

58

56

55

54

53

51

50

49

48

38

43

29

45

22

LEDB

23

Decoupling Cap for U3

3.3V\_LAN

C43

0.1UF

0805

C24

0.1UF

0805

LAN\_D0

LAN\_D1

LAN\_D2

LAN\_D3

LAN\_D4

LAN\_D5

LAN\_D6

LAN\_D7

LAN\_D8

LAN\_D9

LAN\_D10

LAN\_D11

LAN\_D12

LAN\_D13

LAN\_D14

LAN\_D15

LAN\_D16

LAN\_D17

LAN\_D18

LAN\_D19

LAN\_D20

LAN\_D21

LAN\_D22

LAN\_D23

LAN\_D24

LAN\_D25

LAN\_D26

LAN\_D27

LAN\_D28

LAN\_D29

LAN\_D30

LAN\_D31

C18

1UF

0805

LAN\_ARDY

LAN\_IRQ

Decoupling Caps for U7

B

LAN\_D[0:31]

R22

330

1206

LED1

YELLOW

LED001

TX

A3V

C25

0.1UF

0805

B

3.3V\_LAN

C26

0.1UF

0805

R23

330

1206

LED2

YELLOW

LED001

RX

3.3V\_LAN

FER3

600

1206

3.3V

A3V

1

JP2

IDC2X1

IDC

JP2 Default = ON

A3V

R55

33

0805

R24

1M

0805

DNP

Y1

OSC005

25MHZ

C14

30PF

1206

2

3.3V\_LAN

3.3V\_LAN

U7

1

VDD1

33

VDD2

44

VDD3

62

VDD4

77

VDD5

98

VDD6

110

VDD7

120

VDD8

11

AVDD1

16

AVDD2

24

GND1

39

GND2

52

GND3

57

GND4

67

GND5

72

GND6

93

GND7

103

GND8

108

GND9

117

GND10

13

AGND1

19

AGND2

128

XTAL2

127

C15

30PF

1206

R56

0

1206

XTAL1

LAN91C111

TQFP128

SHGND2

C

14

TPO+

TPO-

15

17

TPI+

TPI-

18

LNK

20

21

LBK

CNTRL

28

RBIAS

RXD0

RXD1

RXD2

RXD3

10/100

TXD0

ETHERNET

TXD1

TXD2

12

124

123

122

121

116

115

114

TXD3

113

111

TXEN100

119

CRS100

112

COL100

RX\_DV

125

RX\_ER

MDI

126

25

MDO

26

27

MCLK

RX25

118

109

TX25

CSOUT

2

47

X25OUT

C

1

JP3

IDC2X1

IDC

2

JP3 Default = OFF

R25

11.0K

1206

LAN\_LCLK

LAN\_RDYRTN

LAN\_DATACS

LAN\_CYCLE

LAN\_W/R~

LAN\_VLBUS

LAN\_ARDY

LAN\_ADS

Title

Size

C

Date A3V

R26

24.9

0805

R37

10K

0805

R44

10K

0805

C16

0.01UF

0805

R27

24.9

0805

R38

10K

R39

10K

0805

0805

ANALOG

R32

49.9

0805

3.3V\_LAN

R40

10K

R41

10K

0805

0805

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN USB-LAN EZ-EXTENDER

LAN

Board No.

10-11-2007\_16:18

A0187-2003

D

R28

0

0805

R29

0

0805

R30

24.9

0805

R31

24.9

0805

A3V

D

R33

49.9

0805

A3V

R42

10K

0805

Sheet

5

J1

1

2

3

4

5

6

7

8

CON\_RJ45B

R43

10K

0805

of Rev

2.1

6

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

POE\_PWR

1

JP1

2

3

IDC3X1

SOURCE OF 5V PWR

EZ-KIT POWER

USB TEST MODE

POE POWER

ADSP-BF537 EZ-KIT LITE ONLY

*DENOTES DEFAULT SETTING

B

B

POWER OVER ETHERNET CIRCUITRY

FOR USE WITH ADSP-BF537 EZ-KIT LITE ONLY

<!-- image -->

WARNING: THE EZ-KIT LITE MUST NOT BE POWERED

WHEN THESE JUMPERS ARE POPULATED.

V\_SELECT

5V

JP1 SETTING

*

NO JUMPER

JP1 and JP2

JP2 and JP3

<!-- image -->

C

C

Title

Size

C

Date ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN USB-LAN EZ-EXTENDER

POE, MII, PWR SELECTION

Board No.

A0187-2003

10-11-2007\_16:18

Sheet

D

D

6

of Rev

2.1

6

1

2

3

4

## I INDEX

## A

| address enable switch (SW1.1), 2-6 ADSP-BF533/37/61 processors asynchronous memory bank, 1-3, programmable flags, 1-3, 1-4, 2-7 architecture, of USB-LAN 2-2 |  |
| - | - |
| 1-4 EZ-Extender, B | Ethernet interface, viii, 1-4 cable, 2-4 software documentation, 1-3 expansion interface, viii, 1-2 F |
| bill of materials, A-1 | flag pins, See programmable flags (PFs) flags enable switch (SW1.2), 2-7 |
| board schematic(USB-LANEZ-Extender), B-1 C configuration, of USB-LAN EZ-Extender, 1-1 | I interfaces, See Ethernet, USB, PoE, MII |
| connectors J1-3 (expansion), 1-2 J2 (PHY devices), 1-6 | IOS switch (SW2.2-2.4), 2-9 IRQ line, 1-4, 2-7 J J2 connector, 1-6 jumpers |
|  | map of locations, 2-3 JP1 (power), 2-4 JP2 (LAN power), 2-5 |
| D dimensions, of Blackfin |  |
| USB-LAN | JP3 (link power), 2-5 |
| EZ-Extender, ix | LAN devices, viii, |
|  | 1-5, 2-8 power jumper (JP2), 2-5 |
|  | link jumper (JP3), 2-5 |
|  | L |

## Index

| M Media Access Control (MAC) address, 2-8 Media Independent interface (MII) (ADSP-BF537 processors), 1-6 Midpan devices, 1-5 O optional interfaces, 1-5 P PHY devices, 1-6 Power-over-Ethernet (PoV) interface (ADSP-BF537 processors), 1-5, 2-4 power select jumper (JP1), 2-4 product overview, viii programmable flags (PFs) PF10 (ADSP-BF533/61 USB_IRQ), 1-4, 2-7 PF11 (ADSP-BF533/61 USB devices), 1-3 PF6 (ADSP-BF537 USB devices), 1-3 PF7 (ADSP-BF537 USB_IRQ), 1-4, 2-7 PF9 (ADSP-BF533/61 Ethernet IRQ), 1-4 | S schematic, of USB-LAN EZ-Extender, B-1 serial ROMenable switch (SW2.1), 2-8, 2-9 setup, of USB-LAN EZ-Extender, 1-1 SMSC 91C111 device, 2-5 supervisory reset circuit, 1-4 SW1.1 (address enable) switch, 2-6 SW1.2 (flag enable) switch, 2-7 SW1.3 (USB IRQ enable) switch, 2-7 SW1.4 (test mode enable) switch, 2-8 SW2.1 (serial ROMenable) switch, 2-8, 2-9 SW2.2-2.4 (IOS) switch, 2-9 switches See also SWx diagram of locations, 2-6 system architecture, 2-2 T technical support, xi test mode enable switch (SW1.4), 2-8 U |
| - | - |