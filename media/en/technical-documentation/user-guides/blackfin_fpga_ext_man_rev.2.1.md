<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## Blackfin ®  FPGA EZ-Extender ® Manual

Revision 2.1, July 2012 Part Number

82-000920-01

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

The Blackfin FPGA EZ-Extender is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The Blackfin FPGA EZ-Extender has been certified to comply with the essential requirements of the European EMC directive 89/336/EEC (inclusive 93/68/EEC) and, therefore, carries the 'CE' mark.

The Blackfin FPGA EZ-Extender has been appended to Analog Devices Development Tools Technical Construction File referenced 'DSPTOOLS1' dated December 21, 1997 and was awarded CE Certification by an appointed European Competent Body and is on file.

<!-- image -->

The Blackfin FPGA EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview .......................................................................... | x |
| - | - |
| Purpose of This Manual ............................................................... | xii |
| Intended Audience ....................................................................... | xii |
| Manual Contents ......................................................................... | xii |
| What's New in This Manual ........................................................ | xiii |
| Technical Support ....................................................................... | xiii |
| Supported Products ...................................................................... | xiv |
| Product Information ..................................................................... | xv |
| Analog Devices Web Site ......................................................... | xv |
| EngineerZone .......................................................................... | xv |
| Related Documents ...................................................................... | xvi |
| FPGA EZ-EXTENDER INTERFACES |  |
| FPGA EZ-Extender Setup ............................................................. | 1-1 |
| FPGA Software and Firmware ....................................................... | 1-2 |
| FPGA EZ-Extender Overview ....................................................... | 1-3 |

## Contents

## FPGA EZ-EXTENDER HARDWARE REFERENCE

| System Architecture ...................................................................... | 2-2 |
| - | - |
| Programming the FPGA ............................................................... | 2-3 |
| FPGA Programming via JTAG | ................................................ 2-4 |
| FPGA Programming via Serial ROM | ....................................... 2-5 |
| FPGA Programming via Blackfin Application | .......................... 2-6 |
| Programming the Serial ROM | ....................................................... 2-7 |
| Serial ROM via JTAG Header | ................................................. 2-7 |
| Power ........................................................................................... | 2-8 |
| Power In Header (P12) | ............................................................ 2-9 |
| 3.3V Header (P13) .................................................................. | 2-9 |
| 2.5V Header (P42) ................................................................ | 2-10 |
| 1.2V Header (P43) ................................................................ | 2-10 |
| Jumpers ...................................................................................... | 2-11 |
| Serial ROM Boot Jumper (JP1) ............................................. | 2-12 |
| Config Done Jumper (JP2) .................................................... | 2-12 |
| Config Program Jumper (JP3) ............................................... | 2-13 |
| Boot Jumper (JP4) ................................................................ | 2-13 |
| FPGA Input Jumpers (JP5) ................................................... | 2-14 |
| Push Buttons and LEDs .............................................................. | 2-15 |
| Program Push Button (SW1) ................................................. | 2-16 |
| PB1 Push Button (SW3) ....................................................... | 2-16 |
| PB2 Push Button (SW4) ....................................................... | 2-16 |
| Status LEDs (LED1-8) ......................................................... | 2-16 |

## Contents

| Power LED (LED9) ............................................................... | 2-17 |
| - | - |
| Done LED (LED10) ............................................................. | 2-17 |
| Connectors ................................................................................. | 2-17 |
| Expansion Interface (P1-3 and J1-3) ..................................... | 2-18 |
| IDC Connectors (P8, P14, P16, and P17) .............................. | 2-19 |
| IDC Connectors (P5 and P7) ................................................ | 2-20 |
| High-Speed Connector (P4) .................................................. | 2-20 |
| FPGA EZ-EXTENDER BILL OF MATERIALS |  |
| FPGA EZ-EXTENDER SCHEMATIC |  |

## Contents

## PREFACE

Thank you for purchasing the Blackfin ®  Field-Programmable Gate Array (FPGA) EZ-Extender ® , Analog Devices, Inc. (ADI) extension board to the EZ-KIT Lite ®  evaluation system for ADSP-BF533, ADSP-BF537, and ADSP-BF561 Blackfin processors.

The Blackfin processors are embedded processors that support a Media Instruction Set Computing (MISC) architecture. This architecture is the natural merging of RISC, media functions, and digital signal processing characteristics towards delivering signal processing performance in a microprocessor-like environment.

The EZ-KIT Lite and FPGA EZ-Extender are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) and VisualDSP++ ®  software development environments. The development environment facilitates advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and FPGA EZ-Extender assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

To learn more about Analog Devices development software, go to http://www.analog.com/processors/tools .

## Product Overview

The Blackfin FPGA EZ-Extender is a separately sold extension board that plugs onto the expansion interface of the ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite evaluation system. The extension board aids the design and prototyping phases of ADSP-BF533, ADSP-BF537, or ADSP-BF561 processor targeted applications.

Please visit www.analog.com/EX1-FPGA for additional information, including CCES support.

The board extends the capabilities of the evaluation system by providing a Xilinx FPGA with external memory, IDC connectors for off-board connections, and a small bread board area.

The Blackfin FPGA EZ-Extender features:

- Xilinx Spartan III Field-Programmable Gate Array
- XC3S1000
- FG456 package
- Asynchronous static random access memory (SRAM)
- Directly connected to FPGA
- 2 MB (512K x 16 bits x 2 chips)
- TSOP44 package

- 25 MHz oscillator
- Directly connected to global clock of FPGA
- Socket for auxiliary oscillator
- Directly connected to global clock of FPGA
- IDC thru-hole connectors
- Allows quick access to Blackfin and FPGA pins for probing
- Allows access to Blackfin and FPGA pins for off-board connections
- High-speed connector
- Allows access to Blackfin and FPGA pins for high-speed application
- Expansion interface connectors
- Allows access to ADI's family of Blackfin EZ-Extenders
- Two push buttons
- Directly connected to FPGA
- One with external debounce circuitry and one without
- Eight flag LEDs
- Directly connected to FPGA

Before using any of the interfaces, follow the setup procedure in 'FPGA EZ-Extender Setup' on page 1-1.

Example programs are available to demonstrate the capabilities of the Blackfin FPGA EZ-Extender board.

## Purpose of This Manual

The Blackfin FPGA EZ-Extender Manual describes the operation and configuration of the components on the extension board. A schematic and a bill of materials are provided as a reference for future Blackfin processor board designs.

## Intended Audience

This manual is a user's guide and reference to the Blackfin FPGA EZ-Extender. Programmers who are familiar with the Analog Devices Blackfin processor architecture, operation, and development tools are the primary audience for this manual. The user should also be familiar with basic FPGA development and Xilinx's Spartan III family of FPGAs.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'FPGA EZ-Extender Interfaces' on page 1-1 Provides basic board information.
- Chapter 2, 'FPGA EZ-Extender Hardware Reference' on page 2-1 Provides information on the hardware aspects of the board.

- Appendix A, 'FPGA EZ-Extender Bill of Materials' on page A-1 Provides a list of components used to manufacture the EZ-Extender board.
- Appendix B, 'FPGA EZ-Extender Schematic' on page B-1 Provides the resources to allow EZ-KIT Lite board-level debugging or to use as a reference design. Appendix B is part of the online help.

## What's New in This Manual

This is revision 2.1 of the Blackfin FPGA EZ-Extender Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

For the latest version of this manual, please refer to the Analog Devices Web site.

## Technical Support

You can reach Analog Devices processors and DSP technical support in the following ways:

- Post your questions in the processors and DSP support community at EngineerZone ® : http://ez.analog.com/community/dsp
- Submit your questions to technical support directly at: http://www.analog.com/support

- E-mail your questions about processors, DSPs, and tools development software from CrossCore Embedded Studio or VisualDSP++ :

Choose Help &gt; Email Support . This creates an e-mail to processor.tools.support@analog.com and automatically attaches your CrossCore Embedded Studio or VisualDSP++ version information and license.dat file.

- ·
- In the USA only , call 1-800-ANALOGD (1-800-262-5643)
- Contact your Analog Devices sales office or authorized distributor.
- Locate one at: www.analog.com/adi-sales
- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

```
E-mail your questions about processors and processor applications to: processor.support@analog.com or processor.china@analog.com (Greater China support)
```

## Supported Products

The Blackfin FPGA EZ-Extender is designed as an extension board to the ADSP-BF533, ADSP-BF537, and ADSP-BF561 EZ-KIT Lite evaluation systems.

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
| • ADSP-BF531/ADSP-BF532/ADSP-BF533 Blackfin Embedded Processor Data Sheet • ADSP-BF534/ADSP-BF536/ADSP-BF537 Blackfin Embedded Processor Data Sheet • ADSP-BF561 Blackfin Embedded Symmetric Multiprocessor Data Sheet | General functional description, pinout, and timing |
| • ADSP-BF533 Blackfin Processor Hardware Reference • ADSP-BF537 Blackfin Processor Hardware Reference • ADSP-BF561 Blackfin Processor Hardware Reference | Description of the internal processor architec- ture and all register functions |
| Blackfin Processor Programming Reference | Description of all allowed processor assembly instructions |

For more information on the Xilinx Spartan III FPGA, refer to the data sheet located at www.xilinx.com .

## 1 FPGA EZ-EXTENDER INTERFACES

This chapter provides the setup procedures for both the Blackfin Field-Programmable Gate Array (FPGA) EZ-Extender and EZ-KIT Lite (ADSP-BF533, ADSP-BF537 or ADSP-BF561). It also provides an overview of the extender board.

The information is presented in the following order.

- 'FPGA EZ-Extender Setup' on page 1-1
- 'FPGA Software and Firmware' on page 1-2
- 'FPGA EZ-Extender Overview' on page 1-3

## FPGA EZ-Extender Setup

It is very important to set up all of the components of the system containing the FPGA EZ-Extender before applying power to that system. The following procedure is recommended.

Power your system when these steps are completed:

1. Read the applicable design interface section in this chapter-the text provides an overview of the capabilities of the EZ-Extender.
2. Read 'System Architecture' on page 2-2 to understand the physical connections of the extender board. For detailed information, refer to 'FPGA EZ-Extender Schematic' on page B-1.

3. Remove any rubber feet attached to the EZ-KIT Lite if the feet cover the printed circuit board (PCB) mounting holes. In place of the rubber feet, install the four nylon feet and screws provided with the FPGA EZ-Extender. Install the nylon feet in the mounting holes of the EZ-KIT Lite's PCB. Flip the EZ-KIT Lite upside down so that the three expansion headers ( J1-3 ) are facing up.
4. Set the switches and jumpers on the FPGA EZ-Extender board. Use the block diagram in Figure 2-1 on page 2-2 in conjunction with 'Jumpers' on page 2-11.
5. Set the switches and jumpers on the EZ-KIT Lite board. If not already, familiarize yourself with the documentation and schematics of the EZ-KIT Lite (see 'Related Documents'). Compare the expansion interface signals of the FPGA EZ-Extender board with the signals of the EZ-KIT Lite board to ensure there is no contention. For example, it may be necessary to disable other devices connected to the expansion interface of the processor and disable the push buttons on the EZ-KIT Lite.
6. Install the FPGA EZ-Extender on the EZ-KIT Lite via the three-connector expansion interface. Figure 1-1 shows how an FPGA EZ-Extender plugs onto an EZ-KIT Lite.
7. Configure any other interfacing boards, for example, another EZ-Extender.

## FPGA Software and Firmware

For information on the FPGA software, refer to the readme text file located in the Examples folder of the installation directory.

Figure 1-1. FPGA EZ-Extender Setup

<!-- image -->

## FPGA EZ-Extender Overview

The Blackfin FPGA EZ-Extender connects a Xilinx® Spartan III Field-Programmable Gate Array (FPGA for short) to the ADSP-BF533, ADSP-BF537, or the ADSP-BF561 EZ-KIT Lite. The FPGA connects to the Blackfin processor via the expansion interface.

The extender board, by default, is powered by an external 7V power supply provided with the product. You can also power the FPGA EZ-Extender by the expansion interface of the EZ-KIT Lite or an external power supply. An external supply must be used whenever application code exceeds the recommended core and IO power supported by the FPGA EZ-Extender. For more information on the jumper and connector settings required to power the extender, review 'Power' on page 2-8 as well as 'FPGA EZ-Extender Schematic' on page B-1.

The FPGA EZ-Extender contains 2 MB of asynchronous SRAM memory, powered by a 3.3V supply. The SRAM memory connects to banks 6 and 7 of the FPGA and can perform simple data storage instructions in application-specific code.

The FPGA EZ-Extender includes a 25 MHz oscillator ( U6 ) connected to the FPGA via the dedicated global clock 1 ( GCLK1 ) pin, facilitating development of applications that require a clock. A second clock socket ( U7 ) is left unpopulated to allow a user to place an oscillator with a specific frequency for the FPGA. The second clock socket connects to the global clock 6 ( GCLK6 ) pin of the FPGA.

The extender has eight LEDs ( LED1-8 ) and two push buttons ( SW3-4 ) for applications that require status reporting and user control. The push buttons are active low and when pressed, provide a logic 0 to the respective FPGA nets. For inputs that require a permanent input low , use the jumper inputs on JP4 . When a jumper is populated on one of the four nets of JP4 , the respective pin is hard wired to a logic 0 . For more information about the LEDs, push button switches, and jumper inputs, refer to 'FPGA EZ-Extender Hardware Reference' on page 2-1.

There are various ways to program the FPGA. By default, the FPGA is programmed in its slave serial mode by the flash programming utility in CCES or VisualDSP++. The program configures the FPGA using the Blackfin processor's flag pins and/or serial port pins. For more information on how to use the flash programming utility within the development environment, refer to the readme file located in the Examples folder of the installation directory.

A second method of programming the FPGA is by using a Xilinx JTAG cable and software. The Xilinx JTAG cable connects to the FPGA JTAG header ( P15 ). For more information about programming the FPGA via a Xilinx JTAG cable, refer to the manufacturer's website at www.xilinx.com .

The third and final way to program the FPGA is via the Xilinx serial ROM on the FPGA EZ-Extender. The serial ROM used for FPGA is shipped with the extender and is pre-programmed. If the serial ROM needs to be re-programmed with new code, use an Xilinx JTAG cable and software and connect the Xilinx JTAG cable to the flash JTAG header ( P6 ).

More information about programming the serial ROM can be found at www.xilinx.com . More details about the different ways to program the FPGA can be found in 'FPGA EZ-Extender Hardware Reference' on page 2-1.

## 2 FPGA EZ-EXTENDER HARDWARE REFERENCE

This chapter describes the hardware design of the Field-Programmable Gate Array (FPGA) EZ-Extender.

The following topics are covered.

- 'System Architecture' on page 2-2 Describes the configuration of the extender board and explains how the board components interface with the processor and EZ-KIT Lite.
- 'Programming the FPGA' on page 2-3 Describes the different methods of programming the FPGA.
- 'Programming the Serial ROM' on page 2-7 Describes the method of programming the serial ROM.
- 'Power' on page 2-8 Describes the methods to power the extender board.
- 'Jumpers' on page 2-11 Describes the function of the configuration jumpers.
- 'Push Buttons and LEDs' on page 2-15 Describes the function of the push buttons and LEDs.
- 'Connectors' on page 2-17

Describes the function of the extender connectors.

## System Architecture

A block diagram of the Blackfin FPGA EZ-Extender is shown in Figure 2-1.

Figure 2-1. Block Diagram

<!-- image -->

## Programming the FPGA

Before using the Blackfin FPGA EZ-Extender, follow the steps in 'FPGA EZ-Extender Setup' on page 1-1.

Figure 2-2 is a block diagram of the FPGA programming connections.

Figure 2-2. FPGA Programming Block Diagram

<!-- image -->

## Programming the FPGA

There are three ways to program the FPGA:

- Using the FPGA JTAG header, as described in 'FPGA Programming via JTAG' on page 2-4
- Using the Xilinx serial ROM, as described in 'FPGA Programming via Serial ROM' on page 2-5
- Using the Blackfin processor, as described in 'FPGA Programming via Blackfin Application' on page 2-6

The done LED ( LED10 ) lights up once the FPGA is programmed, signifying that the task is complete. To erase the contents of the FPGA at any time, de-press the program switch SW1 .

## FPGA Programming via JTAG

To program the FPGA via the JTAG header, create the appropriate program file using the Xilinx ISE software provided at www.xilinx.com . Once the program file is created, use a Xilinx JTAG cable and connect it to P15 of the FPGA EZ-Extender (the P15 connections are shown in Table 2-1).

Table 2-1. P15 Connections for PFGA Programming via JTAG

| P15 Pin Number | Signal Name |
| - | - |
| 1 | 3.3V |
| 2 | GND |
| 3 | TCK |
| 4 | TDO |
| 5 | TDI |
| 6 | TMS |

## FPGA EZ-Extender Hardware Reference

In addition to removing JP1 (serial ROM boot jumper) as shown in Table 2-2, set the boot jumper, JP4 , to JTAG mode. The JP4 settings for JTAG boot are shown in Table 2-3. See 'Boot Jumper (JP4)' on page 2-13 for more information.

Table 2-2. JP1 Settings for FPGA Programming via JTAG

| JP1 Pin Name | Pins Connected | Jumper Setting |
| - | - | - |
| Flash done | JP1.1 and JP1.2 | Unpopulated |

Table 2-3. JP4 Settings for FPGA Programming via JTAG

| JP4 Pin Name | Pins Connected | Jumper Setting |
| - | - | - |
| M0 | JP4.1 and JP4.2 | Unpopulated |
| M1 | JP4.3 and JP4.4 | Populated |
| M2 | JP4.5 and JP4.6 | Unpopulated |

## FPGA Programming via Serial ROM

To program the FPGA with the contents of the serial ROM, populate the JP1 jumper. When populated, JP1 connects the chip enable pin of the serial ROM to the done bit of the FPGA. Once the FPGA is programmed, the done bit automatically goes high , and the enable pin of the serial ROM chip becomes a logic 1 . The JP1 settings for serial ROM boot are shown in Table 2-4. See 'Programming the Serial ROM' on page 2-7 for more information.

The done LED ( LED10 ) remains lit to signify that the FPGA is programmed. See 'Done LED (LED10)' on page 2-17 for more information.

Table 2-4. JP1 Settings for FPGA Programming via Serial ROM

| JP1 Pin Name | Pins Connected | Jumper Setting |
| - | - | - |
| Flash done | JP1.1 and JP1.2 | Populated |

## Programming the FPGA

In addition to JP1 , set the boot mode jumper, JP4 , to master serial mode. The JP4 settings for serial ROM boot are shown in Table 2-5. See 'Boot Jumper (JP4)' on page 2-13 for more information.

Table 2-5. JP4 Settings for FPGA Programming in Master Serial Mode

| JP4 Pin Name | Pins Connected | Jumper Setting |
| - | - | - |
| M0 | JP4.1 and JP4.2 | Populated |
| M1 | JP4.3 and JP4.4 | Populated |
| M2 | JP4.5 and JP4.6 | Populated |

## FPGA Programming via Blackfin Application

By default, the FPGA EZ-Extender is configured by the flash programming utility within CCES or VisualDSP++. The software is located in the Examples folder of the installation directory. The FPGA Extender readme text file located in the same folder provides all the necessary instructions required for running the application.

<!-- image -->



When generating a program file using the Xilinx software tools, remember to generate a slave serial program file in the Intel MCS-86 Hexadecimal Object ( .mcs ) file format.

To boot the FPGA from the Blackfin processor, unpopulate jumper JP1 and set jumper JP4 to slave serial mode, as shown in Table 2-6 and Table 2-7. See 'Serial ROM Boot Jumper (JP1)' on page 2-12 and 'Boot Jumper (JP4)' on page 2-13 for more information.

Table 2-6. JP1 Settings for FPGA Programming via Blackfin Processor

| JP1 Pin Name | Pins Connected | Jumper Setting |
| - | - | - |
| Flash done | JP1.1 and JP1.2 | Unpopulated |

Table 2-7. JP4 Settings for FPGA Programming via Blackfin Processor

| JP4 Pin Name | Pins Connected | Jumper Setting |
| - | - | - |
| M0 | JP4.1 and JP4.2 | Unpopulated |
| M1 | JP4.3 and JP4.4 | Unpopulated |
| M2 | JP4.5 and JP4.6 | Unpopulated |

## Programming the Serial ROM

The FPGA EZ-Extender allows the user to program the serial ROM. The serial ROM can be programmed by using a Xilinx JTAG cable, ISE software, and the flash JTAG header on the FPGA EZ-Extender.

## Serial ROM via JTAG Header

To program the serial ROM via the JTAG header, create the appropriate program file using the Xilinx software provided at www.xilinx.com . Once the program file is created, use a Xilinx JTAG cable and connect it to P6 . The P6 connections are shown in Table 2-8.

Table 2-8. P6 Connections for Serial ROM

| P6 Pin Number | Signal Name | P6 Pin Number | Signal Name |
| - | - | - | - |
| 1 | 3.3V | 4 | TDO |
| 2 | GND | 5 | TDI |
| 3 | TCK | 6 | TMS |

## Power

The FPGA EZ-Extender can be powered from the enclosed power supply, EZ-KIT Lite, or external power supply. The power source for the extender is selected based on the power requirements of the application.

An external 7V power supply is shipped with the extender board. The power supply uses three switching regulators: VR1 is used to power the 2.5V power plane, VR2 is used to power the 1.2V power plane, and VR3 is used to power the 3.3V plane. All of the regulators can supply a maximum current of 2 Amps. To understand the power requirements of your application, run the Xilinx power estimator software. The software can be located at www.xilinx.com .

Table 2-9 states the current limitations of each method. Each method requires a correctly configured header, described in the following sections.

Table 2-9. Power Limitations

| Power Source | 1.2V Supply | 2.5V Supply | 3.3V Supply |
| - | - | - | - |
| ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite | 500 mA | 500 mA | 500 mA |
| FPGA EZ-Extender power supply 1 | 2A | 2A | 2A |
| External power supply | 2A | 2A | 2A |

## Power In Header (P12)

The P12 header supplies the power to the on board 1.2V and the 2.5V regulators. The P42 and P43 headers supply the power to the external 1.2V and 2.5V planes, as described in '2.5V Header (P42)' and '1.2V Header (P43)' on page 2-10.

| Power Source | P12 Setting |
| - | - |
| FPGA EZ-Extender power supply 1 | Jumper on P12.1 and P12.2 |
| ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite 5V power supply | Jumper on P12.2 and P12.3 |

## 3.3V Header (P13)

| Power Source | P13 Setting |
| - | - |
| ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite 3.3V power supply | Jumper on P13.1 and P13.2 |
| FPGA EZ-Extender power supply 1 | Jumper on P13.2 and P13.3 |
| External power supply | No jumper; connect supply to P13.2 and GND |

<!-- image -->



When using an external power supply, do not plug in the power supply shipped with the FPGA EZ-Extender. This can seriously damage the board. As an extra measure of precaution, remove all jumpers from P12 .

## 2.5V Header (P42)

| Power Source | P42 Setting |
| - | - |
| FPGA EZ-Extender Power Supply 1 | No Jumper |
| External power supply | Connect P42.1 to external 2.5V Connect P42.2 to external GND |

- 1 Default setting

<!-- image -->



When using an external power supply, do not plug in the power supply shipped with the FPGA EZ-Extender. This can seriously damage the board. As an extra measure of precaution, remove all jumpers from P12 .

## 1.2V Header (P43)

| Power Source | P43 Setting |
| - | - |
| FPGA EZ-Extender power supply 1 | No Jumper |
| External power supply | Connect P42.1 to external 2.5V Connect P42.2 to external GND |

- 1 Default setting

<!-- image -->



When using an external power supply, do not plug in the power supply shipped with the FPGA EZ-Extender. This can seriously damage the board. As an extra measure of precaution, remove all jumpers from P12 .

## Jumpers

Before using the Blackfin FPGA EZ-Extender, follow the steps in 'FPGA EZ-Extender Setup' on page 1-1.

Figure 2-3 shows the locations of all jumper headers. A two-pin jumper can be placed on the respective jumper header for different functionality. The following sections describe all possible jumper settings and associated functionality.

Figure 2-3. Jumper Locations

<!-- image -->

## Serial ROM Boot Jumper (JP1)

By default, the serial ROM boot jumper, JP1 , is unpopulated. When unpopulated, the FPGA EZ-Extender programs via the Blackfin processor or the Xilinx JTAG header.

When JP1 is left populated, the jumper connects the serial ROM chip enable pin to the done bit of the FPGA. At power-up, the done bit is driven low by the FPGA, causing the FPGA to enable the serial ROM as a programming source. After the FPGA is programmed, the done bit is driven high by the FPGA, causing the FPGA to drive high the chip enable pin of the serial ROM.

Both JP1 and JP4 must be set up for correct FPGA programming. 'Boot Jumper (JP4)' on page 2-13 summarizes the JP4 settings. Table 2-10 summarizes the JP1 settings. See Table 2-4 on page 2-5 and Table 2-6 on page 2-6 for more information on JP1 .

Table 2-10. JP1 Settings

| Boot Source | JP1 Setting |
| - | - |
| ADSP-BF533, ADSP-BF537, or ADSP-BF561 processor via CCES or VisualDSP++ 1 | Unpopulated |
| JTAG header | Unpopulated |
| Serial ROM | Populated |

- 1 Default setting

## Config Done Jumper (JP2)

The configuration done jumper, JP2 , connects the done bit of the FPGA to the Blackfin processor's PF3 flag pin of the ADSP-BF533 and ADSP-BF561 EZ-KIT Lites or PF14 flag pin of the ADSP-BF537 EZ-KIT Lite. By default, the jumper is populated and acts as a monitor for the done bit by the Blackfin processor (the bit indicates that the FPGA programming is complete).

Table 2-11 summarizes the jumper settings.

Table 2-11. JP2 Settings

| Functionality | JP2 Setting |
| - | - |
| Done bit connected to Blackfin processor's PF3 flag pin 1 | Populated |
| Done bit disconnected from Blackfin processor's PF3 flag pin | Unpopulated |

1 Default setting

## Config Program Jumper (JP3)

The configuration program jumper, JP3 , connects the program bit of the FPGA to the Blackfin processor's flag pin. By default, JP3 is populated. The jumper assures that the program bit is asserted by the Blackfin processor to initiate the FPGA programming through development software.

Table 2-12 summarizes the jumper settings.

Table 2-12. JP3 Settings

| Functionality | JP3 Setting |
| - | - |
| Program bit connected to the Blackfin processor's flag pin 1 | Populated |
| Program bit disconnected from the Blackfin proces- sor's flag pin | Unpopulated |

## Boot Jumper (JP4)

The boot jumper, JP4 , configures the FPGA mode pins ( M[2:0] ). Based on the jumper settings, the FPGA is set to be programmed by the JTAG header, serial ROM, or Blackfin processor.

Table 2-13 summarizes the jumper settings. See Table 2-3 on page 2-5 for the JTAG header boot settings, Table 2-5 on page 2-6 for the serial ROM boot settings, and Table 2-7 on page 2-7 for the Blackfin processor boot settings.

Table 2-13. JP4 Settings

| Boot Source | JP4.1 and JP4.2 M0 | JP4.3 and JP4.4 M1 | JP4.5 and JP4.6 M2 |
| - | - | - | - |
| ADSP-BF533, ADSP-BF537, or ADSP-BF561 processor 1 | Unpopulated | Unpopulated | Unpopulated |
| JTAG header | Unpopulated | Populated | Unpopulated |
| Serial ROM | Populated | Populated | Populated |

1 Default setting

## FPGA Input Jumpers (JP5)

The FPGA input jumpers, JP5.2-5.8 , drive select FPGA nets to a logic 0 and can be used for any user logic that requires a steady state input. You can set internal pull-ups on these nets in the FPGA and, when a low is required, populate the respective jumper.

Table 2-14 summarizes the jumper settings.

Table 2-14. JP5 Settings

| Reference Designator | FPGA Pin Number |
| - | - |
| JP5.2 | Y3 |
| JP5.4 | Y2 |
| JP5.6 | U10 |
| JP5.8 | AB11 |

## Push Buttons and LEDs

Before using the Blackfin FPGA EZ-Extender, follow the steps in 'FPGA EZ-Extender Setup' on page 1-1.

Figure 2-4 shows the locations of all push buttons and LEDs. The following sections describe the associated functionality of all the push buttons and LEDs.

Figure 2-4. Push Button and LED Locations

<!-- image -->

## Program Push Button (SW1)

The program push button, SW1 , erases the contents of the FPGA. The push button can be used as a hard reset-the FPGA must be completely re-programmed once SW1 is de-pressed. See 'Programming the FPGA' on page 2-3 for more information.

## PB1 Push Button (SW3)

The PB1 push button, SW3 , is a general-purpose input push button. The switch with a connected debounce circuit eliminates the need to re-create it in the FPGA. The push button connects to pin C11 of the FPGA.

## PB2 Push Button (SW4)

The PB2 push button, SW4 , is a general-purpose input push button. The switch does not have a connected debounce circuit; you may need to create it in the FPGA if required by a specific application. The push button connects to pin H5 of the FPGA.

## Status LEDs (LED1-8)

Eight status LEDs, LED1-8 , connect to the FPGA and act as status flags in any application that requires it. Table 2-15 shows the LED/FPGA connections.

Table 2-15. Status LED (LED1-8) Settings

| Reference Designator | FPGA Pin Number |
| - | - |
| LED1 | U11 |
| LED2 | W11 |
| LED3 | AB10 |
| LED4 | Y10 |

Table 2-15. Status LED (LED1-8) Settings (Cont'd)

| Reference Designator | FPGA Pin Number |
| - | - |
| LED5 | AB9 |
| LED6 | W9 |
| LED7 | AB8 |
| LED8 | V10 |

## Power LED (LED9)

The power LED, LED9 , connects to the 2.5V power supply and, when lit, signifies that the FPGA EZ-Extender is powered properly.

## Done LED (LED10)

The done LED, LED10 , connects to the done pin of the FPGA. At power-up, the FPGA is blank and needs to be programmed. When lit, the LED indicates that the FPGA is programmed successfully.

## Connectors

Before using the Blackfin FPGA EZ-Extender, follow the steps in 'FPGA EZ-Extender Setup' on page 1-1.

This section describes the connector functionality and provides information about the mating connectors. The connector locations are shown in Figure 2-5.

Figure 2-5. Connector Locations

<!-- image -->

## Expansion Interface (P1-3 and J1-3)

Connectors P1-3 of the expansion interface are used to plug in the EZ-Extender to the ADSP-BF533, ADSP-BF537, or ADSP-BF561 EZ-KIT Lite.

## FPGA EZ-Extender Hardware Reference

Connectors J1-3 of the expansion interface are used to plug in another extender board, such as the Blackfin USB-LAN EZ-Extender. Your own custom board can be plugged into J1-3 as well.

<!-- image -->



Plugging in another EZ-Extender or a customer board to the expansion interface can de-grade the overall system performance. The extra overall load can cause the user to add wait states or slow down the system bus to get all of the boards to work properly.

For the J1-3 and P1-3 connector availability and pricing, contact Samtec.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 90-position 0.05' spacing, SMT ( J1 , J2 , J3 ) | Samtec | SFC-145-T2-F-D-A |
| 90-position 0.05' spacing ( P1 , P2 , P3 ) | Samtec | TFC-145-32-F-D |

## IDC Connectors (P8, P14, P16, and P17)

The P8 , P14 , P16 , and P17 connectors are standard 0.1' IDC headers. The connectors are in a 13 x 2 configuration and designed for signal probing, bread boarding, and other signal accesses.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC13x2 0.1' header | Berg | 54102-T08-13 |
| Mating Connector | Mating Connector | Mating Connector |
| IDC 13x2 0.1' plug | Samtec | SSW-113-01-T-D |

## IDC Connectors (P5 and P7)

The P5 and P7 connectors are standard 0.1' IDC headers. The connectors are in a 14 x 2 configuration and designed for signal probing, bread boarding, and other signal accesses.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| IDC14x2 0.1' header | FCI | 68737-428HLF |
| IDC14x2 0.1' header | Sullins | GEC14DAAN |
| Mating Connector | Mating Connector | Mating Connector |
| IDC 14x2 0.1' plug | Samtec | SSW-114-01-T-D |

## High-Speed Connector (P4)

The high-speed connector, P4 , facilitates development of applications where use of the standard IDC connectors is complicated due to signal integrity issues.

For the P4 connector and cable assembly availability and pricing, contact Samtec.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| QTS 25x2 high-speed connector | Samtec | QTS-025-01-F-D-A |
| Mating Connector | Mating Connector | Mating Connector |
| QSS 25x2 high-speed connector | Samtec | QSS-025-01-F-D-A |

## A FPGA EZ-EXTENDER BILL OF MATERIALS

The bill of materials corresponds to 'FPGA EZ-Extender Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | SN74LVC1G125 SOT23-5 | U8 | TI | 74LVC1G125DBVRE4 |
| 2 | 1 | 25MHZOSC003 | U6 | DIGI-KEY | SG-8002CA-PCC-ND (25.00M) |
| 3 | 1 | 74LVC157TSSOP16 | U2 | DIGI-KEY | 296-1225-1-ND |
| 4 | 1 | XC3S1000FG456 | U1 | XILINX | XC3S1000-4FGG456C |
| 5 | 3 | LM3475MF SOT23-5 | VR1-3 | NATIONAL SEMI | LM3475MF |
| 6 | 2 | IS61LV51216 TSOP44 | U3,U5 | ISSI | IS61LV51216-10TLI |
| 7 | 3 | SI2343DSSOT23D | Q1-3 | VISHAY | SI2343DS-T1-E3 |
| 8 | 1 | BFFPGA XCF04S "U4" | U4 | XILINX | XCF04SVOG20C |
| 9 | 1 | PWR 2.5MM_JACK CON005 | J4 | SWITCHCRAFT | RAPC712X |
| 10 | 1 | DIP8DIP8SOC | U7 | MILL-MAX | 614-43-308-31-007000 |
| 11 | 3 | MOMENTARY SWT013 | SW1,SW3-4 | PANASONIC | EVQ-PAD04M |
| 12 | 3 | 0.0545x2CON018 | P1-3 | SAMTEC | TFC-145-32-F-D |
| 13 | 3 | .0545X2CON019 | J1-3 | SAMTEC | SFC-145-T2-F-D-A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 14 | 2 | IDC14X2IDC14X2 | P5,P7 | FCI | 68737-428HLF |
| 15 | 2 | IDC6X1IDC6X1 | P6,P15 | FCI | 90726-406HLF |
| 16 | 1 | QTS25X2CON041 | P4 | SAMTEC | QTS-025-01-F-D-A |
| 17 | 2 | IDC2X1IDC2X1 | P42-43 | FCI | 90726-402HLF |
| 18 | 3 | IDC2X1IDC2X1 | JP1-3 | FCI | 90726-402HLF |
| 19 | 1 | 2.5A RESETABLE FUS001 | F1 | RAYCHEM | SMD250F-2 |
| 20 | 9 | YELLOWLED001 | LED1-8, LED10 | PANASONIC | LN1461C |
| 21 | 1 | 10UF16V10%C | C4 | AVX | TAJC106K016R |
| 22 | 3 | 3A HSM350J DO214AB | D1-3 | VISHAY GEN-SEMI | SS36-E3 |
| 23 | 1 | 600 100MHZ 200MA 0603 | FER2 | DIGI-KEY | 490-1014-2-ND |
| 24 | 1 | 2AS2ADO-214AA | D5 | VISHAY | S2A-E3 |
| 25 | 1 | 3900PF 50V 5% 0805 | C6 | PANASONIC | ECJ2VB1H392K |
| 26 | 1 | 190 100MHZ 5A FER002 | FER1 | MURATA | DLW5BSN191SQ2 |
| 27 | 7 | 10UF 6.3V 10% 0805 | C14-16,C35, C55,C83,C86 | AVX | 080560106KAT2A |
| 28 | 4 | 1000PF 10V 20% 0805 | C1-2,C10,C74 | DIGI-KEY | 311-1136-1-ND |
| 29 | 3 | 100UF10V10%C | CT1-3 | KOA | TMC1ACTTE107K |
| 30 | 5 | 0.1UF 16V 10% 0603 | C3,C38,C56, C84-85 | AVX | 0603YC104KAT2A |

## FPGA EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 31 | 56 | 0.01UF 16V 10% 0603 | C11-13, C17-34, C36-37, C39-54, C57-70,C80-82 | AVX | 0603YC103KAT2A |
| 32 | 1 | 1UF16V10%0603 | C5 | PANASONIC | ECJ-1VB1C105K |
| 33 | 3 | 10UH20%IND005 | L1-3 | COILCRAFT | MSS1278-103MLB |
| 34 | 13 | 10K1/10W5%0603 | R1,R6,R21-22, R25,R28-29, R46-51 | VISHAY | CRCW060310K0JNEA |
| 35 | 10 | 3301/10W5%0603 | R10,R24, R34-41 | VISHAY | CRCW0603330RJNEA |
| 36 | 11 | 01/10W5%0603 | R3,R9,R12, R15-16,R27, R52-54,R58-59 | PHYCOMP | 232270296001L |
| 37 | 1 | 101/10W5%0603 | R42 | VISHAY | CRCW060310R0JNEA |
| 38 | 1 | 200.0K 1/16W 1% 0603 | R20 | VISHAY | CRCW0603200KFNEA |
| 39 | 2 | 10.0K 1/10W 1% 0603 | R14,R19 | DIGI-KEY | 311-10.0KHRTR-ND |
| 40 | 3 | 33.01/10W1%0603 | R2,R4,R26 | DIGI-KEY | 311-33.0HRTR-ND |
| 41 | 5 | 1001/16W5%0402 | R5,R7-8,R23, R44 | DIGI-KEY | 311-100JRTR-ND |
| 42 | 3 | 390PF25V5%0603 | C7,C72-73 | AVX | 06033A391FAT2A |
| 43 | 1 | 4.99K 1/16W 1% 0603 | R13 | VISHAY | CRCW06034K99FKEA |
| 44 | 1 | 31.6K 1/16W 1% 0603 | R17 | PANASONIC | ERJ-3EKF3162V |
| 45 | 1 | 1.05K 1/16W 1% 0603 | R11 | PANASONIC | ERJ-3EKF1051V |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 46 | 1 | 2.15K 1/16W 1% 0603 | R18 | VISHAY | CRCW06032K15FKEA |
| 47 | 3 | 10UF10V10%0805 | C8-9,C71 | PANASONIC | ECJ-2FB1A106K |

1

2

3

4

A

A

B

D

C

## Schematic BLACKFIN FPGA EZ-EXTENDER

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

FLASH\_DOUT

DT1PRI

FLASH\_DONE

C17

0.01UF

0603

1

2

3

4

5

6

IDC6X1

3.3V

R29

10K

0603

C18

0.01UF

0603

1

2

5

11

14

3

6

10

13

15

1

U6

OE

U2

1A

2A

3A

4A

1B

2B

3B

4B

EN

~A/B

74LVC157

TSSOP16

3.3V

4

VDD

GND

25MHZ

2

OSC003

C19

0.01UF

0603

A

FLASH JTAG HEADER

3.3V

P6

A

FLASH\_TCK

FLASH\_TDO

FLASH\_TDI

FLASH\_TMS

OUT

3

C20

0.01UF

0603

1Y

2Y

3Y

4

7

9

4Y

12

25MHZ SYSTEM CLOCK

R2

33.0

0603

1.2V

C21

0.01UF

0603

FPGA

C22

0.01UF

0603

CONFIG\_CLK\_TSCLK1

FLASH\_DOUT

CONFIG\_INIT\_B\_TFS1

CONFIG\_DONE

CONFIG\_DIN\_DT1PRI

B4\_L32N\_GCKL1\_AA12

C23

C25

C24

0.01UF

0603

0.01UF

0603

0.01UF

0603

1

JP1

IDC2X1

2

FLASH\_DONE

FLASH\_TMS

FLASH\_TCK

FLASH\_TDI

FLASH\_TDO

C15

10UF

0805

3.3V

3.3V

C16

10UF

0805

R1

10K

0603

R25

10K

0603

DNP

B

U4

3

CLK

1

D0

8

OE/~RESET

10

CE

7

CF

13

CEO

5

TMS

6

TCK

4

TDI

17

TDO

XCF04S

TSSOP20

BOOTMODE JUMPER

JP4

M0

M1

M2

1

3

5

2

4

6

IDC3X2

EXTRA CLOCK SOCKET

R26

U7

OE/NC

DIP

DIP8SOC

C26

0.01UF

0603

B

33.0

0603

2.5V

C31

0.01UF

0603

FPGA

1

FPGA BOOT FLASH

(2Mbit)

3.3V

5

OUT

C27

0.01UF

0603

VCCINT

VCCO

VCCJ

NC1

NC2

NC3

NC4

NC5

NC6

GND

18

19

20

2

9

12

14

15

16

11

C30

0.01UF

0603

IO\_L32\_0\_GCLK6\_A11

C29

C28

0.01UF

0603

0.01UF

0603

C14

10UF

0805

OSC

SKT

C

FPGA JTAG HEADER

3.3V

P15

1

2

3

4

5

6

IDC6X1

FPGA\_TCK

FPGA\_TDO

FPGA\_TDI

FPGA\_TMS

FPGA\_TCK

FPGA\_TDI

FPGA\_TDO

FPGA\_TMS

CONFIG\_CLK\_TSCLK1

SW1

SWT013

MOMENTARY

C32

0.01UF

0603

3.3V

C11

0.01UF

0603

C

C12

0.01UF

0603

FLASH

R22

10K

0603

R6

10K

3.3V

R28

10K

0603

0603

CONFIG\_PROG\_B

CONFIG\_DONE

C13

0.01UF

0603

MUX

Title

Size

C

Date R21

10K

0603

R4

33.0

0603

R5

100

0402

LED10

YELLOW

LED001

R24

330

0603

R44

100

0402

R8

100

0402

R7

100

0402

1.2V

R3

0

0603

ANALOG

D

U1

A6

VCCAUX\_A6

A17

VCCAUX\_A17

F1

F22

VCCAUX\_F1

VCCAUX\_F22

U1

VCCAUX\_U1

U22

VCCAUX\_U22

AB6

VCCAUX\_AB6

AB17

VCCAUX\_AB17

G7

G8

G15

G16

VCCINT\_G7

VCCINT\_G8

VCCINT\_G15

VCCINT\_G16

H7

VCCINT\_H7

H16

VCCINT\_H16

R7

VCCINT\_R7

R16

VCCINT\_R16

T7

VCCINT\_T7

T8

T15

VCCINT\_T8

VCCINT\_T15

T16

VCCINT\_T16

A21

TCK

B1

TDI

B22

TDO

A20

TMS

AB2

M0

AA1

M1

AB3

M2

AA22

CCLK

A2

PROG\_B

AB21

DONE

B3

HSWAP\_EN

A1

GND\_A1

A22

GND\_A22

B2

GND\_B2

B21

GND\_B21

C9

GND\_C9

C14

GND\_C14

J3

J9

GND\_J3

GND\_J9

XC3S1000

FG456

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

FPGA CONFIG

Board No.

5-4-2006\_11:44

A0199-2005

D

M0

M1

M2

2.5V

GND\_J10

J10

J11

GND\_J11

J12

GND\_J12

J13

GND\_J13

J14

GND\_J14

J20

GND\_J20

K9

GND\_K9

K10

GND\_K10

K11

GND\_K11

K12

GND\_K12

K13

GND\_K13

K14

GND\_K14

L9

GND\_L9

L10

GND\_L10

L11

GND\_L11

L12

GND\_L12

L13

GND\_L13

L14

GND\_L14

M9

GND\_M9

M10

GND\_M10

M11

GND\_M11

M12

GND\_M12

M13

GND\_M13

M14

GND\_M14

N9

GND\_N9

N10

GND\_N10

N11

GND\_N11

N12

GND\_N12

N13

GND\_N13

N14

GND\_N14

P3

GND\_P3

P9

GND\_P9

P10

GND\_P10

P11

GND\_P11

P12

GND\_P12

P13

GND\_P13

P14

GND\_P14

P20

GND\_P20

Y9

GND\_Y9

Y14

GND\_Y14

AA2

GND\_AA2

AA21

GND\_AA21

AB1

GND\_AB1

AB22

GND\_AB22

Sheet

2

of Rev

1.0B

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

SRAM\_A0

SRAM\_A1

SRAM\_A2

SRAM\_A3

SRAM\_A4

SRAM\_A5

SRAM\_A6

SRAM\_A7

SRAM\_A8

SRAM\_A9

SRAM\_A10

SRAM\_A11

SRAM\_A12

SRAM\_A13

SRAM\_A14

SRAM\_A15

SRAM\_A16

SRAM\_A17

SRAM\_A18

SRAM\_CE

SRAM\_WE

SRAM\_OE

1

2

3

4

5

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

42

43

44

28

6

17

41

40

39

U5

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

WE

OE

BHE

BLE

IS61LV51216

TSOP44

<!-- image -->

A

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

7

8

9

10

13

14

15

16

29

30

31

32

35

36

37

38

B

(512k x 16bits x 2chips) 2MBYTES FPGA SRAM

SRAM\_A0

SRAM\_D16

SRAM\_D17

SRAM\_D18

SRAM\_D19

SRAM\_D20

SRAM\_D21

SRAM\_D22

SRAM\_D23

SRAM\_D24

SRAM\_D25

SRAM\_D26

SRAM\_D27

SRAM\_D28

SRAM\_D29

SRAM\_D30

SRAM\_D31

SRAM\_A1

SRAM\_A2

SRAM\_A3

SRAM\_A4

SRAM\_A5

SRAM\_A6

SRAM\_A7

SRAM\_A8

SRAM\_A9

SRAM\_A10

SRAM\_A11

SRAM\_A12

SRAM\_A13

SRAM\_A14

SRAM\_A15

SRAM\_A16

SRAM\_A17

SRAM\_A18

SRAM\_CE

SRAM\_WE

SRAM\_OE

1

2

3

4

U3

A0

A1

A2

A3

5

A4

18

A5

19

A6

20

A7

21

A8

22

A9

23

A10

24

A11

25

A12

26

A13

27

A14

42

A15

43

A16

44

A17

28

A18

6

CE

17

WE

41

OE

40

BHE

39

BLE

IS61LV51216

TSOP44

<!-- image -->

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

7

8

9

10

13

14

15

16

29

D9

30

31

D10

32

D11

35

D12

36

D13

37

D14

38

D15

SRAM\_D0

SRAM\_D1

SRAM\_D2

SRAM\_D3

SRAM\_D4

SRAM\_D5

SRAM\_D6

SRAM\_D7

SRAM\_D8

SRAM\_D9

SRAM\_D10

SRAM\_D11

SRAM\_D12

SRAM\_D13

SRAM\_D14

SRAM\_D15

C

C

FLASH\_TCK

SRAM\_D29

FLASH\_TDI

FLASH\_TMS

FLASH\_TDO

SRAM\_D30

SRAM\_D31

SRAM\_D28

SRAM\_D27

SRAM\_D25

SRAM\_D24

SRAM\_D16

SRAM\_D17

SRAM\_D19

SRAM\_D18

SRAM\_D21

SRAM\_D26

SRAM\_D20

SRAM\_A14

SRAM\_D22

SRAM\_D23

SRAM\_A18

SRAM\_A16

SRAM\_A11

SRAM\_A10

SRAM\_A15

SRAM\_A13

SRAM\_A12

SRAM\_OE

SRAM\_A17

SRAM\_A2

SRAM\_A4

SRAM\_A6

SRAM\_A8

SRAM\_WE

SRAM\_A0

SRAM\_A1

SRAM\_A3

SRAM\_A5

SRAM\_A7

SRAM\_CE

B6\_L01N\_Y3

B6\_L01P\_Y2

Title

Size

C

Date M7

N7

P7

R3

R6

Y1

W4

W3

W2

W1

V5

U5

V4

V3

V2

U1

VCCO\_6\_M7

VCCO\_6\_N7

VCCO\_6\_P7

VCCO\_6\_R3

VCCO\_6\_R6

IO\_Y1

IO\_L16N\_6\_W4

IO\_L16P\_6\_W3

IO\_L17N\_6\_W2

IO\_L17P\_6\_VREF\_6\_W1

IO\_L19N\_6\_V5

IO\_L19P\_6\_U5

IO\_L20N\_6\_V4

IO\_L20P\_6\_V3

IO\_L21N\_6\_V2

V1

IO\_L21P\_6\_V1

T6

IO\_L22N\_6\_T6

T5

IO\_L22P\_6\_T5

U4

IO\_L23N\_6\_U4

T4

IO\_L23P\_6\_T4

U3

IO\_L24N\_6\_VREF\_6\_U3

U2

IO\_L24P\_6\_U2

T3

IO\_L26N\_6\_T3

R4

IO\_L26P\_6\_R4

T2

IO\_L27N\_6\_T2

T1

IO\_L27P\_6\_T1

R5

IO\_L28N\_6\_R5

P6

R2

R1

P5

P4

P2

P1

N6

N5

N4

N3

N2

N1

M6

M5

M4

M3

M2

M1

Y3

Y2

IO\_L28P\_6\_P6

IO\_L29N\_6\_R2

IO\_L29P\_6\_R1

IO\_L31N\_6\_P5

IO\_L31P\_6\_P4

IO\_L32N\_6\_P2

IO\_L32P\_6\_P1

IO\_L33N\_6\_N6

IO\_L33P\_6\_N5

IO\_L34N\_6\_VREF\_6\_N4

IO\_L34P\_6\_N3

IO\_L35N\_6\_N2

IO\_L35P\_6\_N1

IO\_L38N\_6\_M6

IO\_L38P\_6\_M5

IO\_L39N\_6\_M4

IO\_L39P\_6\_M3

IO\_L40N\_6\_M2

IO\_L40P\_6\_VREF\_6\_M1

IO\_L01N\_6\_VRP\_6\_Y3

IO\_L01P\_6\_VRN\_6\_Y2

XC3S1000

FG456

ANALOG

D

H3

VCCO\_7\_H3

H6

VCCO\_7\_H6

J7

VCCO\_7\_J7

K7

VCCO\_7\_K7

L7

VCCO\_7\_L7

IO\_C2

C2

D1

IO\_L16N\_7\_D1

C1

IO\_L16P\_7\_VREF\_7\_C1

E4

IO\_L17N\_7\_E4

D4

IO\_L17P\_7\_D4

D3

IO\_L19N\_7\_VREF\_7\_D3

D2

IO\_L19P\_7\_D2

F4

IO\_L20N\_7\_F4

E3

IO\_L20P\_7\_E3

E1

IO\_L21N\_7\_E1

E2

IO\_L21P\_7\_E2

G6

IO\_L22N\_7\_G6

F5

IO\_L22P\_7\_F5

F2

IO\_L23N\_7\_F2

F3

IO\_L23P\_7\_F3

H5

IO\_L24N\_7\_H5

G5

IO\_L24P\_7\_G5

G3

IO\_L26N\_7\_G3

G4

IO\_L26P\_7\_G4

G1

IO\_L27N\_7\_G1

G2

IO\_L27P\_7\_VREF\_7\_G2

H1

IO\_L28N\_7\_H1

H2

IO\_L28P\_7\_H2

J4

IO\_L29N\_7\_J4

H4

IO\_L29P\_7\_H4

J5

IO\_L31N\_7\_J5

J6

IO\_L31P\_7\_J6

J1

IO\_L32N\_7\_J1

J2

IO\_L32P\_7\_J2

K5

IO\_L33N\_7\_K5

K6

IO\_L33P\_7\_K6

K3

IO\_L34N\_7\_K3

K4

IO\_L34P\_7\_K4

K1

IO\_L35N\_7\_K1

K2

IO\_L35P\_7\_K2

L5

IO\_L38N\_7\_L5

L6

IO\_L38P\_7\_L6

L3

IO\_L39N\_7\_L3

L4

IO\_L39P\_7\_L4

L1

IO\_L40N\_7\_VREF\_7\_L1

L2

IO\_L40P\_7\_L2

C3

IO\_L01N\_7\_VRP\_7\_C3

C4

IO\_L01P\_7\_VRN\_7\_C4

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

SRAM, FPGA BANKS 7 + 8

Board No.

A0199-2005

5-4-2006\_11:44

Sheet

D

3.3V

3

A11

A4

A5

D1

D2

A15

A10

D0

A14

A3

A9

D13

D7

A8

A13

PB2

D6

A12

A19

A2

A7

A1

A6

SRAM\_D3

A18

SRAM\_D2

SRAM\_D0

SRAM\_D7

SRAM\_D6

SRAM\_D13

SRAM\_D1

SRAM\_D5

SRAM\_D4

SRAM\_D8

SRAM\_D9

SRAM\_D14

SRAM\_D15

SRAM\_D11

SRAM\_D12

SRAM\_A9

SRAM\_D10

A16

D3

of Rev

1.0B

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

B

B

## EXPANSION INTERFACE TYPE B

<!-- image -->

C

Date

C

C

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

EXPANSION INTERFACE CONNECTOR 1

Board No.

A0199-2005

5-4-2006\_11:44

Sheet

4

of

D

Rev

1.0B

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

B

<!-- image -->

A

B

C

<!-- image -->

<!-- image -->

<!-- image -->

C

D

<!-- image -->

<!-- image -->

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

A

3.3V\_EI

C55

10UF

0805

Expanison Connector

P2

C56

0.1UF

0603

SCK

SPIDS0

NMI

TMR3

TMR1

DR1SEC

DR1PRI

RFS1

RSCLK1

DR0SEC

DR0PRI

RFS0

RSCLK0

PF15

PF13

PF11

PF9

PF7

PF5

PF3

PF1

AMS3

AMS2

AMS1

AMS0

ARDY

ARE

P2\_5

P2\_7

P2\_15

P2\_19

P2\_21

P2\_71

P2\_73

P2\_77

P2\_79

P2\_81

P2\_83

P2\_85

B

3.3V\_EI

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

P2\_6

P2\_8

P2\_18

P2\_20

P2\_22

PF14

PF12

PF10

PF8

PF6

PF4

PF2

PF0

P2\_72

P2\_74

P2\_78

P2\_80

P2\_82

P2\_84

P2\_86

B

TMR2

TMR0

DT1SEC

DT1PRI

CONFIG\_INIT\_B\_TFS1

CONFIG\_CLK\_TSCLK1

DT0SEC

DT0PRI

TFS0

TSCLK0

ABE3

ABE2

ABE1

ABE0

AOE

AWE

MOSI

MISO

UDEF12

Expansion Connector 2

B2\_L40P\_L22\_J2\_10

B2\_L39P\_L20\_J2\_12

IO\_L01P\_2\_VRN\_2\_C21\_J2\_16

B2\_L38P\_L18\_J2\_24

B2\_L35P\_K22\_J2\_26

B2\_L34P\_K20\_J2\_28

B2\_L33P\_K18\_J2\_30

B2\_L32P\_J22\_J2\_32

B2\_L31P\_J19\_J2\_34

B2\_L29P\_H22\_J2\_36

B2\_L28P\_J17\_J2\_38

B2\_L27P\_G22\_J2\_40

B2\_L26P\_H19\_J2\_42

B2\_L22P\_G18\_J2\_44

B2\_L24P\_F21\_J2\_46

B2\_L23P\_G19\_J2\_48

B2\_L21P\_E22\_J2\_50

B2\_L20P\_E20\_J2\_52

B2\_L19P\_F18\_J2\_54

B2\_L17P\_D22\_J2\_56

B2\_L16P\_D19\_J2\_58

ABE3

ABE2

ABE1

ABE0

AOE

AWE

P2\_6

P2\_8

P2\_18

P2\_20

P2\_22

P2\_72

P2\_74

P2\_78

P2\_80

P2\_82

P2\_84

P2\_86

Top Of Board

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

C

P2\_5

P2\_7

P2\_15

P2\_19

P2\_21

P2\_71

P2\_73

P2\_77

P2\_79

P2\_81

P2\_83

P2\_85

C

P2\_[5:86]

B2\_L40N\_L21\_J2\_9

B2\_L39N\_L19\_J2\_11

B2\_C22\_J2\_17

B2\_L38N\_L17\_J2\_23

B2\_L35N\_K21\_J2\_25

B2\_L34N\_K19\_J2\_27

B2\_L33N\_K17\_J2\_29

B2\_L32N\_J21\_J2\_31

B2\_L31N\_J18\_J2\_33

B2\_L29N\_H21\_J2\_35

B2\_L28N\_H18\_J2\_37

B2\_L27N\_G21\_J2\_39

B2\_L26N\_G20\_J2\_41

B2\_L22N\_G17\_J2\_43

B2\_L24N\_F20\_J2\_45

B2\_L23N\_F19\_J2\_47

B2\_L21N\_E21\_J2\_49

B2\_L20N\_E19\_J2\_51

B2\_L19N\_E18\_J2\_53

B2\_L17N\_D21\_J2\_55

B2\_L16N\_D20\_J2\_57

AMS3

AMS2

AMS1

AMS0

ARDY

ARE

Title

Size

C

Date ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

EXPANSION INTERFACE CONNECTOR 2

Board No.

A0199-2005

5-4-2006\_11:44

Sheet

6

of

D

Rev

1.0B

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

VCCO\_2

B2\_C22\_J2\_17

B2\_L16N\_D20\_J2\_57

B2\_L16P\_D19\_J2\_58

B2\_L17N\_D21\_J2\_55

B2\_L17P\_D22\_J2\_56

B2\_L19N\_E18\_J2\_53

B2\_L19P\_F18\_J2\_54

B2\_L20N\_E19\_J2\_51

B2\_L20P\_E20\_J2\_52

B2\_L21N\_E21\_J2\_49

B2\_L21P\_E22\_J2\_50

B2\_L22N\_G17\_J2\_43

B2\_L22P\_G18\_J2\_44

B2\_L23N\_F19\_J2\_47

B2\_L23P\_G19\_J2\_48

B2\_L24N\_F20\_J2\_45

B2\_L24P\_F21\_J2\_46

B2\_L26N\_G20\_J2\_41

B2\_L26P\_H19\_J2\_42

B2\_L27N\_G21\_J2\_39

B2\_L27P\_G22\_J2\_40

B2\_L28N\_H18\_J2\_37

B2\_L28P\_J17\_J2\_38

B2\_L29N\_H21\_J2\_35

B2\_L29P\_H22\_J2\_36

B2\_L31N\_J18\_J2\_33

B2\_L31P\_J19\_J2\_34

B2\_L32N\_J21\_J2\_31

B2\_L32P\_J22\_J2\_32

B2\_L33N\_K17\_J2\_29

B2\_L33P\_K18\_J2\_30

B2\_L34N\_K19\_J2\_27

B2\_L34P\_K20\_J2\_28

B2\_L35N\_K21\_J2\_25

B2\_L35P\_K22\_J2\_26

B2\_L38N\_L17\_J2\_23

B2\_L38P\_L18\_J2\_24

B2\_L39N\_L19\_J2\_11

B2\_L39P\_L20\_J2\_12

B2\_L40N\_L21\_J2\_9

B2\_L40P\_L22\_J2\_10

IO\_L01N\_2\_VRP\_2\_C20

IO\_L01P\_2\_VRN\_2\_C21\_J2\_16

VCCO\_2

C60

0.01UF

0603

C59

0.01UF

0603

A

C58

0.01UF

0603

FPGA

H17

H20

J16

K16

L16

C22

D20

D19

D21

D22

E18

F18

E19

E20

E21

2.5V

U1

VCCO\_2\_H17

VCCO\_2\_H20

VCCO\_2\_J16

VCCO\_2\_K16

VCCO\_2\_L16

IO\_C22

IO\_L16N\_2\_D20

IO\_L16P\_2\_D19

IO\_L17N\_2\_D21

IO\_L17P\_2\_VREF\_2\_D22

IO\_L19N\_2\_E18

IO\_L19P\_2\_F18

IO\_L20N\_2\_E19

IO\_L20P\_2\_E20

IO\_L21N\_2\_E21

E22

IO\_L21P\_2\_E22

G17

IO\_L22N\_2\_G17

G18

IO\_L22P\_2\_G18

F19

IO\_L23N\_2\_VREF\_2\_F19

G19

IO\_L23P\_2\_G19

F20

IO\_L24N\_2\_F20

F21

IO\_L24P\_2\_F21

G20

IO\_L26N\_2\_G20

H19

IO\_L26P\_2\_H19

G21

IO\_L27N\_2\_G21

G22

IO\_L27P\_2\_G22

H18

J17

H21

H22

J18

J19

J21

J22

K17

K18

K19

K20

K21

K22

L17

L18

L19

L20

L21

L22

C20

C21

C57

0.01UF

0603

IO\_L28N\_2\_H18

IO\_L28P\_2\_J17

IO\_L29N\_2\_H21

IO\_L29P\_2\_H22

IO\_L31N\_2\_J18

IO\_L31P\_2\_J19

IO\_L32N\_2\_J21

IO\_L32P\_2\_J22

IO\_L33N\_2\_K17

IO\_L33P\_2\_K18

IO\_L34N\_2\_VREF\_2\_K19

IO\_L34P\_2\_K20

IO\_L35N\_2\_K21

IO\_L35P\_2\_K22

IO\_L38N\_2\_L17

IO\_L38P\_2\_L18

IO\_L39N\_2\_L19

IO\_L39P\_2\_L20

IO\_L40N\_2\_L21

IO\_L40P\_2\_VREF\_2\_L22

IO\_L01N\_2\_VRP\_2\_C20

IO\_L01P\_2\_VRN\_2\_C21

XC3S1000

FG456

3.3V

1

P10

2

3

IDC3X1

VCCO\_2

VCCO\_3\_M16

VCCO\_3\_N16

VCCO\_3\_P16

VCCO\_3\_R17

VCCO\_3\_R20

IO\_Y21

IO\_L16N\_3\_W22

IO\_L16P\_3\_Y22

IO\_L17N\_3\_V19

IO\_L17P\_3\_VREF\_3\_W19

IO\_L19N\_3\_W21

IO\_L19P\_3\_W20

IO\_L20N\_3\_U19

IO\_L20P\_3\_V20

IO\_L21N\_3\_V22

IO\_L21P\_3\_V21

IO\_L22N\_3\_T17

IO\_L22P\_3\_U18

IO\_L23N\_3\_U21

IO\_L23P\_3\_VREF\_3\_U20

IO\_L24N\_3\_R18

IO\_L24P\_3\_T18

IO\_L26N\_3\_T20

IO\_L26P\_3\_T19

IO\_L27N\_3\_T22

IO\_L27P\_3\_T21

IO\_L28N\_3\_R22

IO\_L28P\_3\_R21

IO\_L29N\_3\_P19

IO\_L29P\_3\_R19

IO\_L31N\_3\_P18

IO\_L31P\_3\_P17

IO\_L32N\_3\_P22

IO\_L32P\_3\_P21

IO\_L33N\_3\_N18

IO\_L33P\_3\_N17

IO\_L34N\_3\_N20

IO\_L34P\_3\_VREF\_3\_N19

IO\_L35N\_3\_N22

IO\_L35P\_3\_N21

IO\_L38N\_3\_M18

IO\_L38P\_3\_M17

IO\_L39N\_3\_M20

IO\_L39P\_3\_M19

IO\_L40N\_3\_VREF\_3\_M22

IO\_L40P\_3\_M21

IO\_L01N\_3\_VRP\_3\_Y20

IO\_L01P\_3\_VRN\_3\_Y19

M16

N16

P16

R17

R20

Y21

W22

Y22

V19

W19

W21

W20

U19

V20

V22

V21

T17

U18

U21

U20

R18

T18

T20

T19

T22

T21

R22

R21

P19

R19

P18

P17

P22

P21

N18

N17

N20

N19

N22

N21

M18

M17

M20

M19

M22

M21

Y20

Y19

3.3V

C61

0.01UF

0603

C82

0.01UF

0603

C81

0.01UF

0603

FPGA

3.3V

C62

0.01UF

0603

MOSI

SCK

TMR0

TMR1

NMI

UDEF12

DR1SEC

DT1SEC

TMR3

TMR2

DR0PRI

DT0PRI

DR1PRI

DT1PRI

RFS0

TFS0

DR0SEC

DT0SEC

RFS1

CONFIG\_INIT\_B\_TFS1

RSCLK1

CONFIG\_CLK\_TSCLK1

PF15

PF14

PF13

PF12

RSCLK0

TSCLK0

PF7

PF6

PF9

PF8

PF11

PF10

PF1

PF0

PF3

PF2

PF5

PF4

SPIDS0

MISO

B

B

CONFIG\_DONE

CONFIG\_PROG\_B

JP2

1

IDC2X1

JP3

1

2

2

PF3

PF2

IDC2X1

LAYOUT NOTE: PLACE NEAR FPGA

R57

DNP

0603

R56

DNP

0603

R55

DNP

0603

B2\_L26N\_G20\_J2\_41

B2\_L26P\_H19\_J2\_42

<!-- image -->

C

B2\_L23N\_F19\_J2\_47

B2\_L24N\_F20\_J2\_45

C

B2\_L23P\_G19\_J2\_48

B2\_L24P\_F21\_J2\_46

Title

Size

C

Date

D

<!-- image -->

<!-- image -->

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

FPGA BANKS 2 + 3

Board No.

5-4-2006\_11:44

A0199-2005

Sheet

D

7

of Rev

1.0B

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

<!-- image -->

A

B

C

<!-- image -->

Title

Size

C

Date

B

C

ANALOG

D

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

EXPANSION INTERFACE CONNECTOR 3

Board No.

A0199-2005

5-4-2006\_11:44

Sheet

8

of

D

Rev

1.0B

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

B

<!-- image -->

<!-- image -->

A

<!-- image -->

B

C

<!-- image -->

C

Title

Size

C

Date

D

<!-- image -->

<!-- image -->

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

FPGA BANKS 4 + 5

Board No.

5-4-2006\_11:44

A0199-2005

Sheet

D

9

of Rev

1.0B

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

B

<!-- image -->

JP5

1

3

5

7

IDC4X2

A

B

2

4

6

8

B6\_L01N\_Y3

B6\_L01P\_Y2

B5\_U10\_J3\_81

B5\_AB11\_J3\_90

C

C

SW3

SWT013

MOMENTARY

SW4

SWT013

MOMENTARY

R23

100

0402

3.3V

Title

Size

C

Date R47

10K

0603

C5

1UF

0603

U8

1

2

4

SN74LVC1G125

SOT23-5

PB2

ANALOG

C80

0.01UF

0603

SN74LVC1G125

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

USER IO

Board No.

5-4-2006\_11:44

A0199-2005

D

R42

10

0603

PB1

D

3.3V

Sheet

10

of Rev

1.0B

12

1

2

3

4

1

2

3

4

5V\_EI

UNREG\_IN

1

P12

2

3

IDC3X1

A

A

J4

1

POWER

CON005

FER2

600

0603

R12

0

0603

R15

0

0603

3

2

C2

1000PF

0805

S2A

D5

2A

DO-214AA

C1

1000PF

0805

4

3

VR1

VIN

EN

LM3475MF

SOT23-5

C71

10UF

0805

VR2

4

3

VIN

EN

LM3475MF

SOT23-5

C8

10UF

0805

F1

2.5A

FUS001

FER1

190

FER002

4

1

2

SW

5

GND

FB

2

SW

5

GND

FB

2

1

2

1

3

2

Q1

SI2343DS

1

Q2

SI2343DS

1

SOT23D

SOT23D

3

3

2

1

2

C4

10UF

C

L3

10UH

IND005

D1

HSM350J

DO214AB

1

3A

L1

10UH

IND005

D2

HSM350J

DO214AB

3A

UNREG\_IN

C3

0.1UF

0603

B

CT1

100UF

C

CT2

100UF

C

B

R20

200.0K

0603

C6

3900PF

0805

C7

390PF

0603

R59

0

0603

C10

1000PF

0805

C73

390PF

0603

DNP

1.2V

2.5V

R18

2.15K

0603

R11

1.05K

0603

R13

4.99K

0603

R14

10.0K

0603

1

2

IDC2X1

DNP

P43

1

2

IDC2X1

DNP

P42

UNREG\_IN

R16

0

0603

C

VR3

4

VIN

3

EN

LM3475MF

SOT23-5

C9

10UF

0805

C

2

SW

5

GND

FB

2

1

Q3

SI2343DS

1

SOT23D

3

2

L2

10UH

IND005

D3

HSM350J

DO214AB

1

3A

Title

Size

C

Date CT3

100UF

C

R58

0

0603

C74

1000PF

0805

C72

390PF

0603

DNP

ANALOG

3.3V\_EI

R17

31.6K

0603

R19

10.0K

0603

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

BLACKFIN FPGA EZ-EXTENDER

POWER

Board No.

5-4-2006\_11:44

A0199-2005

D

D

1

P13

Sheet

2

3

IDC3X1

11

3.3V

of Rev

1.0B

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

TP79

TP106

TP103

TP101

A

1

1

1

1

P22

805

P23

805

P24

805

P25

805

2

2

2

2

TP83

TP85

TP84

TP74

TP72

TP73

TP70

TP71

TP77

TP107

TP105

TP102

1

3

5

7

9

11

13

15

TP93

TP96

TP98

TP99

P18

2

4

6

8

10

12

14

16

SOIC16

<!-- image -->

1

1

1

1

P26

805

P27

805

P28

805

P29

805

TP68

TP67

TP66

TP65

TP64

TP62

TP61

TP60

2

2

2

2

TP94

TP95

TP97

TP100

TP104

TP20

TP42

TP63

1

1

1

1

P30

805

P31

805

P32

805

P33

805

2

2

2

2

TP19

TP17

TP18

TP21

TP23

TP22

TP25

1

3

5

7

9

11

13

TP24

15

SOIC16

<!-- image -->

TP115

TP10

TP31

TP52

B

TP69

TP88

TP90

TP91

P19

B

2

4

6

8

10

12

14

16

P34

1

805

P35

1

805

P36

1

805

P37

1

805

TP26

TP27

TP28

TP29

TP30

TP32

TP33

TP34

2

2

2

2

TP78

TP87

TP89

TP92

C

C

<!-- image -->

TP82

TP54

TP44

TP46

TP45

TP48

TP47

TP50

TP49

TP41

TP43

P20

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

SOIC20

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

TP55

TP86

TP56

TP57

TP58

TP59

TP81

TP53

TP51

TP40

TP38

TP39

TP119

TP14

TP12

TP13

TP9

TP11

TP7

TP8

TP16

TP15

ANALOG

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

P41

SOT23-6

P21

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

SOIC20

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

## Title BLACKFIN FPGA EZ-EXTENDER PROTO AREA

Size Board No.

C

A0199-2005

Date

5-4-2006\_11:44

Sheet

12

1

3

5

2

4

6

D

D

TP37

TP36

TP35

TP4

TP125

TP118

TP124

TP123

TP122

TP121

TP120

TP5

TP6

of Rev

1.0B

12

1

2

3

4

## I INDEX

## Numerics

2.5V header (P42), 2-17

## A

ADSP-BF533/37/61 EZ-KIT Lite

interface, x, 1-3, 2-2

ADSP-BF533/37/61 processors, boot

mode settings, 2-14

architecture, of this EZ-Extender, 2-2

asynchronous static random access memory

(SRAM), x

auxiliary oscillator, xi, 1-4

## B

bill of materials, A-1

block diagram, of this EZ-Extender, 2-2

board schematic, B-1

boot jumper, See JP4

## C

configuration jumpers, See JP2, JP3

```
connectors map of locations, 2-17 J1-3 (expansion), 2-19 P1-3 (expansion), 2-18 P14 (IDC), 2-19 P15 (JTAG header), 2-4 P16-17 (IDC), 2-19 P4 (high-speed), 2-20 P5 (IDC), 2-20 P6 (JTAG), 2-7 P7 (IDC), 2-20 P8 (IDC), 2-19 D done LED (LED10), 2-17 E expansion interface connectors (P1-3, J1-3), 2-18 of ADSP-BF533/37/61 EZ-KIT Lites, x, 1-3, 2-2 external power supply, 1-3, 2-8 F Field-Programmable Gate Array, See FPGA flash programming utility, 2-6
```

## Index

```
FPGA documentation, 2-6 input jumpers (JP5), 2-14 software/firmware, 1-2 Xilinx Spartan package, x, 1-3 FPGA pins AB10 (LED3), 2-16 AB11 (JP5.8), 2-14 AB8 (LED7), 2-17 AB9 (LED5), 2-17 C11 (PB1/SW3), 2-16 H5 (PB2/SW3), 2-16 M2-0 (JP4), 2-13 U10 (JP5.6), 2-14 U11 (LED1), 2-16 V10 (LED8), 2-17 W11 (LED2), 2-16 W9 (LED6), 2-17 Y10 (LED4), 2-16 Y3-2 (JP5.2-5.4), 2-14 FPGA programming block diagram, 2-3 via ADSP-BF533/37/6 processors, 2-6 via JTAG header, 2-4 via serial ROM, 2-5 G GCLK1 (global clock 1) pin, 1-4 GCLK6 (global clock 6) pin, 1-4 general-purpose input push buttons, 2-16 H high-speed connector (P4), 2-20 I IDC connectors, xi, 2-19, 2-20 installation, of this EZ-Extender, 1-1
```

```
J JTAG cable, 1-4, 2-7 header (P6), 1-5, 2-4, 2-7, 2-14 jumpers map of locations, 2-11 JP1 (boot jumper), 2-5, 2-12 JP2 (config done), 2-12 JP3 (config program), 2-13 JP4.1-4.6 (boot mode select), 2-5, 2-6, 2-13 JP5.2-5.6 (FPGA input), 2-14 L LEDs map of locations, 2-15 LED10 (FPGA done pin), 2-4, 2-5, 2-17 LED1-8 (status), 2-16 LED9 (power), 2-17 M M2-0 (JP4) pins, 2-5 master serial boot mode, 2-6 MCS-86 Hexadecimal Object (.mcs) file format, 2-6 O oscillator, xi, 1-4 P P12 (power in) header, 2-9 P13 (3.3V header), 2-9 P42 (2.5V header), 2-10 P43 (1.2V header), 2-10 PB1 push button (SW3), 2-16 PB2 push button (SW4), 2-16
```

## Index

| PF14 flag pin (ADSP-BF537 EZ-KIT Lite), 2-12 PF3 flag pin (ADSP-BF533/61 EZ-KIT Lite), 2-12 power 1.2V header (P43), 2-10 2.5V header (P42), 2-10 3.3V header (P13), 2-9 in header (P12), 2-9 LED (LED9), 2-17 limitations, 2-8 supplies, 1-3, 2-8 printed circuit board (PCB), 1-2 product overview, x program push button (SW1), 2-4, 2-16 push buttons See also SWx map of locations, 2-15 S | slave serial mode, 2-6 SRAM memory banks, 1-4 status reporting, 1-4, 2-16 SW1 (program) push button, 2-4, 2-16 SW3 (PB1) push button, 2-16 SW4 (PB2) push button, 2-16 switching regulators, 2-8 T TCK signal, 2-7 TDI signal, 2-7 TDO signal, 2-7 technical support, xiii TMS signal, 2-7 V VR1-3 regulators, 2-8 |
| - | - |
| schematic, B-1 serial ROM, 1-4 boot jumper (JP1), 2-12, 2-14 programming via JTAG Header, 2-7 setup, of this EZ-Extender, 1-1 | X Xilinx JTAG cable/software, 1-4, 2-4, 2-7 JTAG header, 2-12 serial ROM, 1-4 |