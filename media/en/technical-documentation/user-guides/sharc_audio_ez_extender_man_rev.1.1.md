<!-- lastmod 2025-09-05 -->
Analog Devices, Inc. One Technology Way Norwood, Mass. 02062-9106

## SHARC ®  Audio EZ-Extender ®  Manual

Revision 1.1, August 2012

Part Number 82-000223-01

<!-- image -->

## Copyright Information

© 2012 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

Printed in the USA.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

The Analog Devices logo, CrossCore, EngineerZone, EZ-Board, EZ-Extender, SHARC, and VisualDSP++ are registered trademarks of Analog Devices, Inc.

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The SHARC Audio EZ-Extender is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer end product or as a portion of a consumer end product. The board is an open system design which does not include a shielded enclosure and therefore may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The SHARC Audio EZ-Extender has been certified to comply with the essential requirements of the European EMC directive 2004/108/EC and therefore carries the ' CE ' mark.

The SHARC Audio EZ-Extender has been appended to Analog Devices, Inc. EMC Technical File (EMC TF) referenced DSPTOOLS1 , issue 2 dated June 4, 2008 and was declared CE compliant by an appointed Notified Body (No.0673) as listed below.

Notified Body Statement of Compliance: Z600ANA2.037, dated May 21, 2010.

Issued by: Technology International (Europe) Limited 56 Shrivenham Hundred Business Park Shrivenham, Swindon, SN6 8TY, UK

The SHARC Audio EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

## CONTENTS

## PREFACE

| Product Overview .......................................................................... | x |
| - | - |
| Purpose of This Manual ................................................................ | xi |
| Intended Audience ........................................................................ | xi |
| Manual Contents ......................................................................... | xii |
| What's New in This Manual ......................................................... | xii |
| Technical Support ....................................................................... | xiii |
| Supported Products ...................................................................... | xiv |
| Product Information .................................................................... | xiv |
| Analog Devices Web Site ........................................................ | xiv |
| EngineerZone .......................................................................... | xv |
| Related Documents ...................................................................... | xvi |
| USING THE SHARC AUDIO EZ-EXTENDER |  |
| Package Contents .......................................................................... | 1-2 |
| SHARC Audio EZ-Extender Default Configuration ....................... | 1-2 |
| SHARC Audio EZ-Extender Setup ................................................ | 1-4 |
| Audio Interface ............................................................................. | 1-4 |
| Example Programs ........................................................................ | 1-6 |

## Contents

## SHARC AUDIO EZ-EXTENDER HARDWARE REFERENCE

| System Architecture ...................................................................... | 2-2 |
| - | - |
| Configuration Switches ................................................................. | 2-5 |
| Audio Loopback Switches (SW1-6) | ......................................... 2-6 |
| Audio In1 Left Selection Switch (SW7) | ................................... 2-6 |
| Audio In1 Right Selection Switch (SW8) | ................................. 2-7 |
| Audio In2 Left Selection Switch (SW9) | ................................... 2-7 |
| Audio In2 Right Selection Switch (SW10) | ............................... 2-8 |
| Audio In3 Left Selection Switch (SW11) | ................................. 2-9 |
| Audio In3 Right Selection Switch (SW12) | ............................... 2-9 |
| Audio In4 Left Selection Switch (SW13) ............................... | 2-10 |
| Audio In4 Right Selection Switch (SW14) | 2-11 |
| Audio In5 Left Selection Switch (SW15) ............................... | 2-11 |
| Audio In5 Right Selection Switch (SW16) | 2-12 |
| Audio In6 Left Selection Switch (SW17) ............................... | 2-13 |
| Audio In8 Right Selection Switch (SW18) | 2-13 |
| Memory Configuration Switch (SW19) ................................. | 2-14 |
| Soft Reset Enable Switch (SW20) .......................................... | 2-15 |
| Power LED ................................................................................. | 2-16 |

INDEX

## Contents

| Connectors ................................................................................. | 2-17 |
| - | - |
| Expansion Interface II Connector (J1) ................................... | 2-18 |
| RCA Audio Connectors (J2-7) .............................................. | 2-18 |
| Differential In/Out Connectors (P1-5) .................................. | 2-19 |
| SHARC AUDIO EZ-EXTENDER BILL OF MATERIALS | SHARC AUDIO EZ-EXTENDER BILL OF MATERIALS |
| SHARC AUDIO EZ-EXTENDER SCHEMATIC | SHARC AUDIO EZ-EXTENDER SCHEMATIC |

## Contents

## PREFACE

Thank you for purchasing the SHARC® Audio EZ-Extender ® , Analog Devices, Inc. daughter board to the EZ-Board ®  evaluation system for the ADSP-21xxx processors.

SHARC processors are based on a 32-bit super Harvard architecture that includes a unique memory architecture comprised of two large on-chip, dual-ported SRAM blocks coupled with a sophisticated IO processor, which gives a SHARC processor the bandwidth for sustained high-speed computations. SHARC processors represents today's de facto standard for floating-point processing, targeted toward premium audio applications.

The EZ-Board and SHARC Audio EZ-Extender are designed to be used in conjunction with the CrossCore ®  Embedded Studio (CCES) and VisualDSP++ ®  software development environments. The development environment facilitates advanced application code development and debug, such as:

- Create, compile, assemble, and link application programs written in C++, C, and SHARC Audio EZ-Extender assembly
- Load, run, step, halt, and set breakpoints in application programs
- Read and write data and program memory
- Read and write core and peripheral registers
- Plot memory

To learn more about Analog Devices development software, go to http://www.analog.com/dsp/tools .

## Product Overview

The SHARC Audio EZ-Extender is a separately sold daughter board that plugs onto the expansion interface II of the ADSP-21469 EZ-Board and all future SHARC evaluation boards. The daughter board aids the design and prototyping phases of analog audio applications.

The board extends the capabilities of the evaluation system by providing a connection to three analog audio codecs.

The SHARC Audio EZ-Extender features:

- Analog audio interface
- AD1939 - three Analog Devices 192 kHz audio codecs
- 24 channels of audio out (twelve stereo channels)
- Twelve channels of audio in (six stereo channels)
- TDM and I 2 S modes at 48 KHz, 96 KHz, and 192 KHz sample rates
- Single-ended input/output
- Three RCA phono jack inputs (4 x 1)
- Three RCA phono jack outputs (4 x 2)
- Differential input/output
- Two DB25 connector inputs
- Three DB25 connector outputs

All of the power necessary to operate the extender is derived from the mating EZ-Board. Before using any of the interfaces, follow the setup procedure in 'SHARC Audio EZ-Extender Setup' on page 1-4.

Example programs are available to demonstrate capabilities of the SHARC Audio EZ-Extender board.

## Purpose of This Manual

The SHARC Audio EZ-Extender Manual describes operation and configuration of the extender board components. A schematic and a bill of materials are provided as a reference guide for future SHARC processor board designs.

## Intended Audience

This manual is a user's guide and reference to the SHARC Audio EZ-Extender. Programmers who are familiar with the Analog Devices SHARC processor architecture, operation, and development tools are the primary audience for this manual.

Programmers who are unfamiliar with Analog Devices processors can use this manual but should supplement it with other texts that describe your target architecture. For the locations of these documents, see 'Related Documents'.

Programmers who are unfamiliar with CCES or VisualDSP++ should refer to the online help and user's manuals.

## Manual Contents

The manual consists of:

- Chapter 1, 'Using the SHARC Audio EZ-Extender' on page 1-1 Provides basic board information.
- Chapter 2, 'SHARC Audio EZ-Extender Hardware Reference' on page 2-1 Provides information about the hardware aspects of the board.
- Appendix A, 'SHARC Audio EZ-Extender Bill of Materials' on page A-1 Provides a list of components used to manufacture the board.
- Appendix B, 'SHARC Audio EZ-Extender Schematic' on page B-1 Provides the resources to allow board-level debugging or to use as a reference guide. Appendix B is part of the online help.

## What's New in This Manual

This is revision 1.1 of the SHARC Audio EZ-Extender Manual . The manual has been updated to include CCES information. In addition, modifications and corrections based on errata reports against the previous manual revision have been made.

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

www.analog.com/adi-sales

- Send questions by mail to: Processors and DSP Technical Support Analog Devices, Inc. Three Technology Way P.O. Box 9106 Norwood, MA 02062-9106 USA

## Supported Products

The SHARC Audio EZ-Extender is designed as an extender board to the ADSP-214xx EZ-Board evaluation systems.

## Product Information

Product information can be obtained from the Analog Devices Web site and the online help.

## Analog Devices Web Site

The Analog Devices Web site, www.analog.com , provides information about a broad range of products-analog integrated circuits, amplifiers, converters, and digital signal processors.

To access a complete technical library for each processor family, go to http://www.analog.com/dsp/tools . The manuals selection opens a list of current manuals related to the product as well as a link to the previous revisions of the manuals. When locating your manual title, note a possible errata check mark next to the title that leads to the current correction report against the manual.

Also note, myAnalog is a free feature of the Analog Devices Web site that allows customization of a Web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the Web pages that meet your interests, including documentation errata against all manuals. myAnalog provides access to books, application notes, data sheets, code examples, and more.

Visit myAnalog to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http://ez.analog.com to sign up.

## Related Documents

For additional information about the product, refer to the following publications.

Table 1. Related Processor Publications

| Title | Description |
| - | - |
| ADSP-214xx SHARC Processor Data Sheet | General functional description, pinout, and timing |
| ADSP-214xx SHARC Processor Hardware Reference | Description of the internal processor archi- tecture and all register functions |
| SHARC Processor Programming Reference | Description of all allowed processor assembly instructions |

## 1 USING THE SHARC AUDIO EZ-EXTENDER

This chapter describes the SHARC Audio EZ-Extender package contents, configuration, installation procedure, and analog audio interface.

The information is presented in the following order.

- 'Package Contents' on page 1-2 Describes the product's package contents.
- 'SHARC Audio EZ-Extender Default Configuration' on page 1-2 Describes the board's default configuration.
- 'SHARC Audio EZ-Extender Setup' on page 1-4 Provides the board's setup procedure.
- 'Audio Interface' on page 1-4 Describes the board's analog audio interface.
- 'Example Programs' on page 1-6 Describes the example programs installed with the board's software.

For more information about the mating ADSP-21469 processor, see documents referred to as 'Related Documents'.

## Package Contents

Your SHARC Audio EZ-Extender package contains the following items.

- SHARC Audio EZ-Extender board
- 3.5 mm stereo headphones
- 6-foot RCA audio cable
- 6-foot 3.5 mm/RCA x 2 Y-cable
- 3.5 mm stereo female to RCA male Y-cable

If any item is missing, contact the vendor where you purchased your EZ-Extender or contact Analog Devices, Inc.

## SHARC Audio EZ-Extender Default Configuration

The SHARC Audio EZ-Extender contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused extender boards in the protective shipping package.

<!-- image -->

The SHARC Audio EZ-Extender board is designed to run outside your personal computer as a standalone unit. You do not have to open your computer case.

## Using the SHARC Audio EZ-Extender

When removing the extender board from the package, handle the board carefully to avoid the discharge of static electricity, which may damage some components. Figure 1-1 shows the default jumper and switch settings, connector locations, and LED used in installation. Confirm that your board is in the default configuration before using the board.

Figure 1-1. EZ-Extender Lite Hardware Setup

<!-- image -->

## SHARC Audio EZ-Extender Setup

It is important to set up all components of the system containing the SHARC Audio EZ-Extender, then apply power to the system. The following procedure is recommended for the correct setup.

Power your system after these steps are completed:

1. Read the audio interface section in this chapter-the text provides an overview of the interface capabilities.
2. Read 'System Architecture' on page 2-2 to understand physical connections of the daughter board. For detailed information, refer to 'SHARC Audio EZ-Extender Schematic' on page B-1.
3. Refer to the readme files in the Examples folder of the installation directory. For custom setups, use 'System Architecture' on page 2-2 in conjunction with 'SHARC Audio EZ-Extender Hardware Reference' on page 2-1.

## Audio Interface

The SHARC Audio EZ-Extender's analog audio interface is comprised of three Analog Devices AD1939 multichannel audio codecs.

The AD1939 is a high performance, single-chip codec featuring four analog-to-digital converters (ADCs) for audio input and eight digital-to-analog converters (DACs) for audio output. This translates to twelve channels of audio in and twenty four channels of audio out. The codec/extender can input and output data at a sample rate of up to 192 kHz on all channels.

The audio interface connections are shown in Figure 2-2; more details can be found in 'SHARC Audio EZ-Extender Schematic' on page B-1. The three codec chips (referred to as 'AD1939A', 'AD1939B', and

'AD1939C') connect in parallel to the serial peripheral interface (SPI) port of the ADSP-21469 SHARC processor via the DPI pins. The SPI port of the processor is used to adjust volume and other audio parameters of each of the three codecs.

The serial ports (SPORTs) are used to transmit and receive audio data to and from the processor via the DAI pins. The analog audio channels are available via single-ended RCA connectors ( J2-7 ) or differential DB25 connectors ( P1-5 ). By default, the extender is shipped with the RCA connectors used by the AD1939 codecs for audio in and out. P1-5 are used to switch to differential mode. A standard, off the shelf DB25 connector to XLR cables is required to operate in differential mode. The P1-5 connectors require five XLR cables for full functionality. The XLR cables are not provided with the EZ-Extender. The mating cable's manufacturer and part number information can be found in 'Differential In/Out Connectors (P1-5)' on page 2-19.

The DAI pins of the master codec can be configured to transfer serial data from the codec in Time-Division Multiplexing (TDM) mode or Integrated Interchip Sound (I 2 S) mode. The master input clock ( MCLK ) of the codec is generated by the on-board 12.288 MHz oscillator. The internal PLL of the codec is used to generate varying sample rates. The codec can be set up for 48 KHz, 96 KHz, or 192 KHz frequencies. The master codec (codec A) can run at these frequencies in both TDM and I 2 S modes with all ADCs inputs and DACs outputs. Codecs B and C are wired on the EZ-Extender and allow TDM mode operations only.

- At a 48 kHz sample rate, TDM mode allows up to 16 channels of data to be sent from each chip in each direction. Each chip uses four of the 16 input channels and eight of the 16 output channels. The number of channels can be set up in the control registers and is dependent on the sample rate. As the sample rate increases, the number of possible channels decreases.

- At 96 kHz, the AD1939 operates with a maximum of eight channels in each direction. At 96 kHz, all of the TDM channels are used by all analog outputs, but there are still four extra input channels, two of which can be used by the digital inputs.
- At the 192 kHz sample rate, a maximum of four channels in each direction can be used, meaning that four of the output channels cannot be used. To run at 192 KHz with all ADCs and DACs in TDM mode, the codec must run in dual-line TDM mode.

For more information about the AD1939 codecs, go to AD1939 .

Example programs are included in the EZ-Extender installation directory to demonstrate how to configure and use the board's analog audio interface.

For more information, see 'System Architecture' on page 2-2, 'Configuration Switches' on page 2-5, 'Power LED' on page 2-16, and 'Connectors' on page 2-17.

## Example Programs

Example programs are provided with the SHARC Audio EZ-Extender EZ-KIT Lite to demonstrate various capabilities of the product. The programs are included in the product installation kit and can be found in the Examples folder of the installation. Refer to a readme file provided with each example for more information.

CCES users are encouraged to use the example browser to find examples included with the EZ-KIT Lite Board Support Package.

## 2 SHARC AUDIO EZ-EXTENDER HARDWARE REFERENCE

This chapter describes the hardware design of the SHARC Audio EZ-Extender.

The following topics are covered.

- 'System Architecture' on page 2-2 Describes the daughter board's configuration and explains how the board components interface with the processor and EZ-Board.
- 'Configuration Switches' on page 2-5 Shows the locations and describes the on-board configuration switches.
- 'Power LED' on page 2-16 Shows the location and describes the on-board power LED.
- 'Connectors' on page 2-17 Shows the locations, describes, and provides part numbers for the on-board connectors. In addition, the manufacturer and part number information is provided for the mating parts.

## System Architecture

A block diagram of the SHARC Audio EZ-Extender is shown in Figure 2-1.

Figure 2-1. SHARC Audio EZ-Extender Block Diagram

<!-- image -->

Figure 2-2 is a block diagram of the audio interface; the diagram illustrates how the serial ports are interfaced to the processor and AD1939 codecs on a mating SHARC EZ-Board. The block diagram is a high-level diagram and does not show the voltage translation circuitry or clock buffers. The schematic pages are available in 'SHARC Audio EZ-Extender Schematic' on page B-1.

Figure 2-2. Serial Port Configuration Block Diagram

<!-- image -->

The analog audio interface consists of three AD1939 audio codec ICs (referred to as 'AD1939A', 'AD1939B', and 'AD1939C'), which use up to six serial ports (SPORTs) of the processor. All of the clock and frame sync signals of the processor are driven by the master AD1939 codec (AD1939A).

The master codec can run in either Time-Division Multiplexed (TDM) mode or Integrated Interchip Sound (I 2 S) mode at a 48 KHz, 96 KHz, or 192 KHz sample rate in both modes using only two serial ports. Codecs B and C are connected to be slaves only and are hard-wired on the EZ-Extender to run in dual-line TDM. Codecs B and C can run in conjunction with codec A using six of the processor's eight serial ports for dual-line TDM operation at a 192 KHz sample rate. In all cases, the processor is wired to be a slave, and the serial port clock and frame syncs are generated by the master codec (AD1939A).

Each of the Audio EZ-Extender's codecs is configured using the SPI port of the processor. Each codec includes its own chip select pin.

The SHARC Audio EZ-Extender also is equipped with a 2-wire I 2 C serial flash memory device (M24C02). The M24C02 memory can store up to 2 KB of data, which includes a section pre-programmed with board revision data (PCB revision, BOM revision, serial number, etc.) and allows software to search for board-specific information at runtime. The flash memory device is connected to the EZ-Board via DPI pins 7 and 8. The address of the two-wire device can be modified using the DIP switch on the Audio EZ-Extender; see 'Memory Configuration Switch (SW19)' on page 2-14 for more information.

## Configuration Switches

This section describes operation of the configuration switches. Before using the SHARC Audio EZ-Extender, follow the steps documented in the readme text files in the Examples folder of the installation directory. The switch locations are shown in Figure 2-3. Switches on the bottom side of the EZ-Extender board are shown with a dashed line.

Figure 2-3. Switch Locations

<!-- image -->

## Audio Loopback Switches (SW1-6)

The audio loopback switches ( SW1-6 ) are intended for test purposes only. The switches loop-back any analog output signal generated from an AD1939 codec's digital-to-analog converter (DAC) circuit to analog-to-digital converter (ADC) circuit:

- SW1-2 are designed for the master codec (AD1939A)
- SW3-4 are designed for the secondary codec (AD1939B)
- SW5-6 are designed for the third codec (AD1939C)

By default, switches SW1-6 are all OFF .

## Audio In1 Left Selection Switch (SW7)

The audio selection switch ( SW7 ) connects the left channel of the In1 line, connected to the AD1939's ADC1 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors. The switch circuit is connected to AD1939A (codec A). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-1. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-1. Audio In1 Left Selection Switch (SW7)

| SW7 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW7.1 | ON | OFF |
| SW7.2 | OFF | ON |
| SW7.3 | ON | OFF |
| SW7.4 | OFF | ON |
| SW7.5 | ON | OFF |
| SW7.6 | OFF | ON |

## Audio In1 Right Selection Switch (SW8)

The audio selection switch ( SW8 ) connects the right channel of the In1 line, connected to the AD1939's ADC2 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors for audio in. The switch circuit is connected to AD1939A (codec A). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-2. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-2. Audio In1 Right Selection Switch (SW8)

| SW8 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW8.1 | ON | OFF |
| SW8.2 | OFF | ON |
| SW8.3 | ON | OFF |
| SW8.4 | OFF | ON |
| SW8.5 | ON | OFF |
| SW8.6 | OFF | ON |

## Audio In2 Left Selection Switch (SW9)

The audio selection switch ( SW9 ) connects the left channel of the In2 line, connected to the AD1939's ADC3 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors. The switch circuit is connected to AD1939A (codec A). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-3. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

## Configuration Switches

Table 2-3. Audio In2 Left Selection Switch (SW9)

| SW9 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW9.1 | ON | OFF |
| SW9.2 | OFF | ON |
| SW9.3 | ON | OFF |
| SW9.4 | OFF | ON |
| SW9.5 | ON | OFF |
| SW9.6 | OFF | ON |

## Audio In2 Right Selection Switch (SW10)

The audio selection switch ( SW10 ) connects the right channel of the In2 line, connected to the AD1939's ADC4 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors for audio in. The switch circuit is connected to AD1939A (codec A). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-4. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-4. Audio In2 Right Selection Switch (SW10)

| SW10 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW10.1 | ON | OFF |
| SW10.2 | OFF | ON |
| SW10.3 | ON | OFF |
| SW10.4 | OFF | ON |
| SW10.5 | ON | OFF |
| SW10.6 | OFF | ON |

## Audio In3 Left Selection Switch (SW11)

The audio selection switch ( SW11 ) connects the left channel of the In3 line, connected to the AD1939's ADC5 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors. The switch circuit is connected to AD1939B (codec B). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-5. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-5. Audio In3 Left Selection Switch (SW11)

| SW11 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW11.1 | ON | OFF |
| SW11.2 | OFF | ON |
| SW11.3 | ON | OFF |
| SW11.4 | OFF | ON |
| SW11.5 | ON | OFF |
| SW11.6 | OFF | ON |

## Audio In3 Right Selection Switch (SW12)

The audio selection switch ( SW12 ) connects the right channel of the In3 line, connected to the AD1939's ADC6 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors for audio in. The switch circuit is connected to AD1939B (codec B). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-6. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

## Configuration Switches

Table 2-6. Audio In3 Right Selection Switch (SW12)

| SW12 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW12.1 | ON | OFF |
| SW12.2 | OFF | ON |
| SW12.3 | ON | OFF |
| SW12.4 | OFF | ON |
| SW12.5 | ON | OFF |
| SW12.6 | OFF | ON |

## Audio In4 Left Selection Switch (SW13)

The audio selection switch ( SW13 ) connects the left channel of the In4 line, connected to the AD1939's ADC7 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors. The switch circuit is connected to AD1939B (codec B). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-7. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-7. Audio In4 Left Selection Switch (SW13)

| SW13 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW13.1 | ON | OFF |
| SW13.2 | OFF | ON |
| SW13.3 | ON | OFF |
| SW13.4 | OFF | ON |
| SW13.5 | ON | OFF |
| SW13.6 | OFF | ON |

## Audio In4 Right Selection Switch (SW14)

The audio selection switch ( SW14 ) connects the right channel of the In4 line, connected to the AD1939's ADC8 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors for audio in. The switch circuit is connected to AD1939B (codec B). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-8. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-8. Audio In4 Right Selection Switch (SW14)

| SW14 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P1) |
| - | - | - |
| SW14.1 | ON | OFF |
| SW14.2 | OFF | ON |
| SW14.3 | ON | OFF |
| SW14.4 | OFF | ON |
| SW14.5 | ON | OFF |
| SW14.6 | OFF | ON |

## Audio In5 Left Selection Switch (SW15)

The audio selection switch ( SW15 ) connects the left channel of the In5 line, connected to the AD1939's ADC9 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors. The switch circuit is connected to AD1939C (codec C). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-9. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

## Configuration Switches

Table 2-9. Audio In5 Left Selection Switch (SW15)

| SW15 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P2) |
| - | - | - |
| SW15.1 | ON | OFF |
| SW15.2 | OFF | ON |
| SW15.3 | ON | OFF |
| SW15.4 | OFF | ON |
| SW15.5 | ON | OFF |
| SW15.6 | OFF | ON |

## Audio In5 Right Selection Switch (SW16)

The audio selection switch ( SW16 ) connects the right channel of the In5 line, connected to the AD1939's ADC10 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors for audio in. The switch circuit is connected to AD1939C (codec C). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-10. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-10. Audio In5 Right Selection Switch (SW16)

| SW16 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P2) |
| - | - | - |
| SW16.1 | ON | OFF |
| SW16.2 | OFF | ON |
| SW16.3 | ON | OFF |
| SW16.4 | OFF | ON |
| SW16.5 | ON | OFF |
| SW16.6 | OFF | ON |

## Audio In6 Left Selection Switch (SW17)

The audio selection switch ( SW17 ) connects the left channel of the In6 line, connected to the AD1939's ADC11 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors. The switch circuit is connected to AD1939C (codec C). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-11. See also 'Differential In/Out Connectors (P1-5)' on page 2-19.

Table 2-11. Audio In6 Left Selection Switch (SW17)

| SW17 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P2) |
| - | - | - |
| SW17.1 | ON | OFF |
| SW17.2 | OFF | ON |
| SW17.3 | ON | OFF |
| SW17.4 | OFF | ON |
| SW17.5 | ON | OFF |
| SW17.6 | OFF | ON |

## Audio In8 Right Selection Switch (SW18)

The audio selection switch ( SW18 ) connects the right channel of the In8 line, connected to the AD1939's ADC12 circuit, to either the single-ended RCA connectors or the differential DB25 connector. By default, the switch is set up to use the RCA connectors for audio in. The switch circuit is connected to AD1939C (codec C). To use the standard, off the shelf DB25 connector to XLR cables, change the switch to the differential setting; see Table 2-12. See also'Differential In/Out Connectors (P1-5)' on page 2-19.

## Configuration Switches

Table 2-12. Audio In8 Right Selection Switch (SW18)

| SW18 Position | Single-Ended Mode RCA IN (Default) | Differential Mode DB25 IN (P2) |
| - | - | - |
| SW18.1 | ON | OFF |
| SW18.2 | OFF | ON |
| SW18.3 | ON | OFF |
| SW18.4 | OFF | ON |
| SW18.5 | ON | OFF |
| SW18.6 | OFF | ON |

## Memory Configuration Switch (SW19)

The memory configuration switch ( SW19 ) settings are shown in Table 2-13. For more information on the memory functionality, refer to the memory manufacturer's data sheet. By default, the memory write protection is on and as a result, the device select and address bytes are acknowledged, but the data bytes are not. In order to write to the memory device, turn the DIP switch ( SW19.1 ) OFF .

Table 2-13. Memory Configuration Switch (SW19)

| SW19 Position | Function | Switch Setting (Default) |
| - | - | - |
| SW19.1 | Write protection | ON |
| SW19.2 | ADDR0 | OFF |
| SW19.3 | ADDR1 | OFF |
| SW19.4 | ADDR2 | OFF |

## Soft Reset Enable Switch (SW20)

The software reset enable switch ( SW20 ) settings are shown in Table 2-14. The switch resets all three AD1939 codecs simultaneously via a programmable flag pin.

By default, FLAG0 is enabled and can be used to reset the three codecs. FLAG1 , FLAG2 , or FLAG3 also can be used (in place of FLAG0 ) to reset the codecs via software by changing the respective SW20 pins. To reset all three codecs via a single reset supervisor on the EZ-Board, turn all positions of SW20 to OFF .

If a soft reset is required, only one position of SW20 can be enabled at any given time.

Table 2-14. Soft Reset Enable Switch (SW20)

| SW20 Position | Processor Flag Pin | Switch Setting (Default) |
| - | - | - |
| SW20.1 | FLAG0 | ON |
| SW20.2 | FLAG1 | OFF |
| SW20.3 | FLAG1 | OFF |
| SW20.4 | FLAG3 | OFF |

## Power LED

This section describes the power LED ( LED1 ) When LED1 is lit solid, it indicates that the board is powered. Figure 2-4 shows the LED location.

Figure 2-4. Power LED Location

<!-- image -->

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in Figure 2-5. Dashed lines denote connectors located on the bottom side of the board.

Figure 2-5. Connector Locations

<!-- image -->

## Expansion Interface II Connector (J1)

The board-to-board connector ( J1 ) providing signals for the DAI and DPI interfaces and general-purpose I/O (GPIO) signals of the mating EZ-Board. J1 also provides the EZ-Extender's power. Consequently, no extra power supply is needed when using the product. The connector is located on the left edge of the board. For availability and pricing of the connector, contact Samtec.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 60-position 0.1', SMT socket | SAMTEC | SSW-130-22-F-D-VS |
|  | Mating Connector |  |
| 60-position 0.1', SMT header | SAMTEC | TSSH-130-01-L-DV-A |

## RCA Audio Connectors (J2-7)

Analog audio channels via single-ended RCA connectors ( J2-7 ).

| Part Description | Manufacturer | Part Number |
| - | - | - |
| RCA 2 x 3 | KYOYAKU ENT | WSP-256V1-09 |
| Mating Cable (shipped with the EZ-Extender) | Mating Cable (shipped with the EZ-Extender) | Mating Cable (shipped with the EZ-Extender) |
| 6' RCA audio cable | CABLESTOGO | 03171 |

## Differential In/Out Connectors (P1-5)

The differential in and out connectors ( P1-5 ) are intended for an evaluation of the AD1939 codecs via XLR connectors. A standard, off the shelf DB25 connector to XLR cables is required.

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 25-position DB25 socket | FCI | D25S24AGX00LF |
| Mating Cable | Mating Cable | Mating Cable |
| Snake (8)XLRF-25P 9.9' | HOSA | DTF-803 |
| Snake (8)XLRM-25P 9.9 | HOSA DTM | DTM-803 |

## Connectors

## A SHARC AUDIO EZ-EXTENDER BILL OF MATERIALS

The bill of materials corresponds to 'SHARC Audio EZ-Extender Schematic' on page B-1.

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 1 | 1 | 12.288MHZ OSC003 | U1 | EPSON | SG-8002CA MP |
| 2 | 3 | SN74LVC1G08 SOT23-5 | U57-59 | TI | SN74LVC1G08DBVR |
| 3 | 3 | SN74AVC8T245 TSSOP24 | U54-56 | TI | SN74AVC8T245PW |
| 4 | 1 | IDT5T30553 SOIC8 | U2 | IDT | 5T30553DCG |
| 5 | 2 | PCK3807A TSSOP20 | U60-61 | NXP | PCK3807APW |
| 6 | 3 | AD1939 LQFP64 | U3-5 | ANALOG DEVICES | AD1939YSTZ |
| 7 | 48 | AD8652ARZ SOIC_N8 | U6-53 | ANALOG DEVICES | AD8652ARZ |
| 8 | 1 | ADP1715 MSOP8 | VR1 | ANALOG DEVICES | ADP1715ARMZ- 3.3-R7 |
| 9 | 12 | DIP6 SWT017 | SW7-18 | CTS | 218-6LPST |
| 10 | 8 | DIP4 SWT018 | SW1-6,SW19-20 | ITT | TDA04HOSB1 |
| 11 | 6 | RCA 2x3 CON_RCA_6B | J2-7 | KYOYAKU ENT. | WSP-256V1-09H |
| 12 | 5 | DB25 25PIN DB25FV | P1-5 | FCI | D25S24AGX00LF |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 13 | 1 | IDC 30x2 IDC30X2_SMT_F | J1 | SAMTEC | SSW-130-22-F-D-VS |
| 14 | 6 | 10UF 6.3V 10% 0805 | C17,C20,C113,C116, C211,C214 | AVX | 08056D106KAT2A |
| 15 | 74 | 0.1UF 10V 10% 0402 | C24,C32,C34-35,C40, C42,C46-47,C52,C64- 67,C73-75,C78, C87-89,C92, C101-103,C107,C130, C132-133,C138,C140, C144-145,C150, C162-165,C171-173, C176,C185-187,C190, C199-201,C205,C228, C230-231,C236,C238, C242-243,C248, C260-263,C269-271, C274,C283-285,C288, C297-299,C303, | AVX | 0402ZD104KAT2A |
| 16 | 34 | 0.01UF 16V 10% 0402 | C1-16,C23,C112, C119-124,C210, C217-222,C308,C311, C313 | AVX | 0402YC103KAT2A |
| 17 | 14 | 10K 1/16W 5% 0402 | R1-2,R22,R24-29, R43-44,R617-619 | VISHAY | CRCW040210K0FKE D |
| 18 | 44 | 33 1/16W 5% 0402 | R3-21,R23,R30-42, R46-49,R237,R425, R612-616 | VISHAY | CRCW040233R0JNEA |
| 19 | 3 | 100UF 10V 10% C | CT2,CT43,CT84 | AVX | TPSC107K010R0075 |
| 20 | 2 | 2.2UF 10V 10% 0805 | C25-26 | AVX | 0805ZD225KAT2A |
| 21 | 1 | 1A SK12 DO-214AA | D2 | DIODES INC | B120B-13-F |
| 22 | 6 | 0.1UF 16V 10% 0603 | C18-19,C114-115, C212-213 | AVX | 0603YC104KAT2A |

## SHARC Audio EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 23 | 1 | 330 1/10W 5% 0603 | R622 | VISHAY | CRCW0603330RJNEA |
| 24 | 24 | 237.0 1/10W 1% 0603 | R53,R57,R65,R68, R77,R80-81,R84, R241,R245,R253, R256,R265,R268-269, R272,R429,R433, R441,R444,R453, R456-457,R460 | DIGI-KEY | 311-237HRTR-ND |
| 25 | 72 | 49.9K 1/10W 1% 0603 | R50,R56,R67,R71, R79,R82,R90-92, R118-119,R127-128, R147-148,R155,R164, R183-184,R191,R200, R219-220,R227,R238, R244,R255,R259, R267,R270,R278-280, R306-307,R315-316, R335-336,R343,R352, R371-372,R379,R388, R407-408,R415,R426, R432,R443,R447, R455,R458,R466-468, R494-4 | DIGI-KEY | 311-49.9KHRTR-ND |
| 26 | 3 | 562.0 1/10W 1% 0603 | R45,R236,R424 | VISHAY | CRCW0603562RFKEA |
| 27 | 3 | 390PF 25V 5% 0603 | C21,C117,C215 | AVX | 06033A391FAT2A |
| 28 | 3 | 5600PF 16V 5% 0805 | C22,C118,C216 | AVX | 0805YA562JAT2A |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 29 | 120 | 4.99K 1/16W 1% 0603 | R51,R58,R63-64, R75-76,R85-86,R93, R95-96,R106, R108-110,R126, R133-134,R136-138, R141,R150,R157, R169-170,R172-174, R177,R186,R193, R205-206,R208-210, R213,R222,R229, R239,R246,R251-252, R263-264,R273-274, R281,R283-284,R294, R296-298,R314, R321-322,R324-326, R329,R338 | VISHAY | CRCW06034K99FKEA |
| 30 | 6 | 10UF 10V 10% 0805 | C41,C139,C237, C309-310,C312 | PANASONIC | ECJ-2FB1A106K |
| 31 | 24 | 5.76K 1/16W 1% 0603 | R52,R55,R62,R66, R74,R78,R83,R87, R240,R243,R250, R254,R262,R266, R271,R275,R428, R431,R438,R442, R450,R454,R459, R463 | PANASONIC | ERJ-3EKF5761V |
| 32 | 1 | GREEN LED001 | LED1 | PANASONIC | LN1361CTR |
| 33 | 3 | 1.0K 1/16W 1% 0402 | R70,R258,R446 | PANASONIC | ERJ-2RKF1001X |
| 34 | 24 | 100K 1/16W 5% 0402 | R121-122,R151-152, R187-188,R223,R225, R309-310,R339-340, R375-376,R411,R413, R497-498,R527-528, R563-564,R599,R601 | DIGI-KEY | 541-100KJTR-ND |

## SHARC Audio EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 35 | 48 | 2.67K 1/16W 1% 0402 | R98,R100,R104,R120, R153-154,R159,R163, R189-190,R195,R199, R224,R226,R231, R235,R286,R288, R292,R308,R341-342, R347,R351,R377-378, R383,R387,R412, R414,R419,R423, R474,R476,R480, R496,R529-530,R535, R539,R565-566,R571, R575,R600,R602, R607,R611 | PANASONIC | ERJ-2RKF2671X |
| 36 | 84 | 100.0 1/16W 1% 0402 | R59-60,R72,R89, R113-117,R124,R135, R142-146,R171, R178-182,R207, R214-218,R247-248, R260,R277,R301-305, R312,R323,R330-334, R359,R366-370,R395, R402-406,R435-436, R448,R465,R489-493, R500,R511,R518-522, R547,R554-558,R583, R590-594 | DIGI-KEY | 541-100LCT-ND |
| 37 | 12 | 37.4K 1/16W 1% 0402 | R54,R61,R73,R88, R242,R249,R261, R276,R430,R437, R449,R464 | DIGI-KEY | 541-37.4KLCT-ND |
| 38 | 24 | 1000PF 50V 5% 0402 | C27-28,C33,C39,C45, C48,C54-55,C125- 126,C131,C137,C143, C146,C152-153, C223-224,C229,C235, C241,C244,C250-251 | DIGI-KEY | 490-3244-1-ND |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 39 | 12 | 100pF 50V 5% 0402 | C31,C37,C44,C50, C129,C135,C142, C148,C227,C233, C240,C246 | MURATA | GCM1555C1H101JZ1 3D |
| 40 | 24 | 300PF 100V 5% 0603 | C29-30,C36,C38,C43, C49,C51,C53,C127- 128,C134,C136,C141, C147,C149,C151, C225-226,C232,C234, C239,C245,C247, C249 | DIGI-KEY | 490-1362-2-ND |
| 41 | 48 | 2.43K 1/16W 1% 0402 | R97,R101,R105,R107, R130-131,R160-161, R166-167,R196-197, R202-203,R232-233, R285,R289,R293, R295,R318-319, R348-349,R354-355, R384-385,R390-391, R420-421,R473,R477, R481,R483,R506-507, R536-537,R542-543, R572-573,R578-579, R608-609 | DIGI-KEY | 541-2.43KLCT-ND |
| 42 | 48 | 750.0 1/16W 1% 0402 | R99,R102-103,R125, R129,R132,R158, R162,R165,R168, R194,R198,R201, R204,R230,R234, R287,R290-291,R313, R317,R320,R346, R350,R353,R356, R382,R386,R389, R392,R418,R422, R475,R478-479,R501, R505,R508,R534, R538,R541,R544, R570,R574,R577, R580,R606,R610 | DIGI-KEY | 541-750LCT-ND |

## SHARC Audio EZ-Extender Bill of Materials

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 43 | 48 | 620PF 50V 5% 0402 | C57,C62-63,C68, C70-71,C76,C80, C84-85,C90,C94, C98-99,C104,C108, C155,C160-161,C166, C168-169,C174,C178, C182-183,C188,C192, C196-197,C202,C206, C253,C258-259,C264, C266-267,C272,C276, C280-281,C286,C290, C294-295,C300,C304 | DIGI-KEY | 490-3239-1-ND |
| 44 | 48 | 680PF 50V 5% 0402 | C58-59,C61,C69,C77, C79,C82-83,C91,C93, C96-97,C105-106, C110-111,C156-157, C159,C167,C175, C177,C180-181,C189, C191,C194-195, C203-204,C208-209, C254-255,C257,C265, C273,C275,C278-279, C287,C289,C292-293, C301-302,C306-307 | DIGI-KEY | 490-3240-1-ND |
| 45 | 120 | 22UF 6.3V 20% ELEC_4MM | CT1,CT3-42,CT44- 83,CT85-123 | PANASONIC | EEE-FC0J220R |
| 46 | 24 | 22UF 6.3V 20% ELEC_5MM | C56,C60,C72,C81, C86,C95,C100,C109, C154,C158,C170, C179,C184,C193, C198,C207,C252, C256,C268,C277, C282,C291,C296, C305 | MOUSER | 647-UWP0J220MCL |

| Ref. | Qty. | Description | Reference Designator | Manufacturer | Part Number |
| - | - | - | - | - | - |
| 47 | 48 | 6.81K 1/10W 1% 0603 | R94,R111-112,R123, R139-140,R149,R156, R175-176,R185,R192, R211-212,R221,R228, R282,R299-300,R311, R327-328,R337,R344, R363-364,R373,R380, R399-400,R409,R416, R470,R487-488,R499, R515-516,R525,R532, R551-552,R561,R568, R587-588,R597,R604 | DIGI-KEY | 311-6.81KHRTR-ND |
| 48 | 3 | 806 1/10W 1% 0402 | R69,R257,R445 | VISHAY | CRCW0402806RFKE D |
| 49 | 1 | 30A GSOT03 SOT23-3 | D1 | VISHAY | GSOT03-GS08 |

1

2

3

4

A

A

B

D

C

## SCHEMATIC SHARC AUDIO EZ-EXTENDER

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

5V

3.3V

C313

0.01UF

0402

C308

0.01UF

0402

V\_SELECT

C311

0.01UF

0402

3.3V

DSP PIN

NAME

DAI\_P1

DAI\_P2

DAI\_P3

DAI\_P4

DAI\_P5

DAI\_P6

DAI\_P7

DAI\_P8

DAI\_P9

DAI\_P10

DAI\_P11

DAI\_P12

DAI\_P13

DAI\_P14

DAI\_P15

DAI\_P16

DAI\_P17

DAI\_P18

DAI\_P19

DAI\_P20

C312

10UF

0805

C309

10UF

0805

C310

10UF

0805

POWER

LED1

GREEN

LED001

R622

330

0603

PERIPHERAL NET

CONNECTED TO

NOT USED

AD1939A\_ABCLK

AD1939C\_DSDATA3

AD1939C\_DSDATA1

AD1939A\_ASDATA1

AD1939A\_ASDATA2

AD1939A\_ABCLK

AD1939A\_ALRCLK

AD1939A\_DSDATA4

AD1939A\_DSDATA3

AD1939A\_DSDATA2

AD1939A\_DSDATA1

AD1939B\_DSDATA3

AD1939B\_DSDATA1

AD1939B\_ASDATA1

AD1939C\_ASDATA1

AD1939A\_ABCLK

NOT USED

AD1939A\_ALRCLK

AD1939A\_ALRCLK

A

3.3V

A

V\_SELECT

DAI\_P5

DAI\_P6

DAI\_P7

DAI\_P8

DPI\_P3

DPI\_P7

DPI\_P11

FLAG1

FLAG3

DAI\_P15

DAI\_P16

DAI\_P17

DAI\_P19

DAI\_P20

5V

FLAG0

FLAG1

FLAG2

FLAG3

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

J1

PWR\_IN1

PWR\_IN2

VDDIO1

VDDIO2

3.3V1

3.3V2

DAI5

DAI6

DAI7

DAI8

DPI13

DPI3

DPI5

DPI6

DPI7

DPI10

DPI11

NC

FLAG1

FLAG3

DAI15

DAI16

DAI17

DAI18

DAI19

DAI20

RSVD2

RSVD4

RSVD6

GND1

GND2

GND3

GND4

GND5

GND6

DAI1

DAI2

DAI3

DAI4

DPI14

DPI4

DPI1

DPI2

DPI8

DPI9

DPI12

RESET

FLAG0

FLAG2

DAI9

DAI10

DAI11

DAI12

DAI13

DAI14

RSVD1

RSVD3

RSVD5

RSVD8

RSVD7

IDC30X2\_SMT\_F

SW20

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

PERIPHERAL NET

CONNECTED TO

SPI\_MOSI

SPI\_MISO

SPI\_CLK

AD1939A\_CS

NOT USED

NOT USED

I2C\_SDA

I2C\_SCK

NOT USED

NOT USED

AD1939B\_CS

AD1939C\_CS

NOT USED

DSP PIN

NAME

DPI\_P1

DPI\_P2

DPI\_P3

DPI\_P4

DPI\_P5

DPI\_P6

DPI\_P7

DPI\_P8

DPI\_P9

DPI\_P10

DPI\_P11

DPI\_P12

DPI\_P13

DPI\_P14

NOT USED

NOTE: DIP SWITCHES ON THE EZ-BOARD MAY NEED TO BE

C5

TURNED OFF TO USE THEM ON THIS EZ-EXTENDER

0.01UF

0402

ON

8

7

6

5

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

DAI\_P2

DAI\_P3

DAI\_P4

DPI\_P4

DPI\_P1

DPI\_P2

DPI\_P8

DPI\_P12

RESET

FLAG0

FLAG2

DAI\_P9

DAI\_P10

DAI\_P11

DAI\_P12

DAI\_P13

DAI\_P14

SOFT\_RESET

DAI\_P5

DAI\_P6

DAI\_P15

DAI\_P16

DPI\_P2

V\_SELECT

R24

10K

0402

R25

10K

0402

R41

0402

R40

0402

R39

0402

R38

0402

R42

0402

V\_SELECT

DAI\_P9

DAI\_P10

DAI\_P11

DAI\_P12

DAI\_P13

DAI\_P14

DAI\_P3

DAI\_P4

R26

10K

0402

33

33

33

33

33

R27

10K

0402

V\_SELECT

1

3

4

5

6

7

8

U54

1

VCC\_A

3

A1

4

A2

5

A3

6

A4

7

A5

8

A6

9

A7

10

A8

2

DIR

22

OE

SN74AVC8T245

TSSOP24

V\_SELECT

U55

VCC\_A

A1

A2

A3

A4

A5

A6

1

3

4

5

6

7

8

9

A7

10

A8

2

DIR

22

OE

SN74AVC8T245

TSSOP24

U56

VCC\_A

A1

A2

A3

A4

A5

A6

9

A7

10

A8

2

DIR

22

OE

SN74AVC8T245

TSSOP24

V\_SELECT

C6

0.01UF

0402

C7

0.01UF

0402

DPI\_P3

DPI\_P1

DPI\_P4

DPI\_P11

DPI\_P12

SOFT\_RESET

R28

10K

RESET

0402

R29

10K

0402

V\_SELECT

B

V\_SELECT

3.3V

B

VCC\_B1

VCC\_B2

B1

B2

B3

B4

B5

B6

B7

B8

GND1

GND2

23

24

21

20

19

18

17

16

15

14

11

12

GND3

13

VCC\_B1

23

VCC\_B2

B1

B2

B3

B4

B5

B6

B7

B8

GND1

GND2

GND3

VCC\_B1

VCC\_B2

B1

B2

B3

B4

B5

B6

B7

B8

GND1

GND2

GND3

3.3V

24

21

20

19

18

17

16

15

14

11

12

13

23

24

21

20

19

18

17

16

15

14

11

12

13

C8

0.01UF

0402

3.3V

R30

0402

R31

0402

R32

0402

R33

0402

R34

0402

R35

0402

R36

0402

R37

0402

3.3V

3.3V

R612

0402

R613

0402

V\_SELECT

C9

0.01UF

0402

33

33

33

33

33

33

33

33

AD1939A\_ASDATA1

AD1939A\_ASDATA2

AD1939B\_ASDATA1

AD1939C\_ASDATA1

SPI\_MISO

33

33

3.3V

C10

0.01UF

0402

AD1939A\_DSDATA4

AD1939A\_DSDATA3

AD1939A\_DSDATA2

AD1939A\_DSDATA1

AD1939B\_DSDATA3

AD1939B\_DSDATA1

AD1939C\_DSDATA3

AD1939C\_DSDATA1

SPI\_CLK

SPI\_MOSI

AD1939A\_CS

AD1939B\_CS

AD1939C\_CS

AD1939\_SOFT\_RESET

POWERUP\_RESET

DPI\_P4

DPI\_P11

DPI\_P12

SOFT\_RESET

SPI\_MISO

C

V\_SELECT

R44

10K

0402

R619

10K

0402

3.3V

AD1939\_OSC

AD1939A\_ABCLK

AD1939A\_ALRCLK

V\_SELECT

R43

R1

10K

0402

10K

0402

R2

10K

0402

C

SW19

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

WC

R22

10K

0402

3.3V

R623

10K

0402

DNP

R617

10K

0402

U60

1

IN

PCK3807A

TSSOP20

U61

1

IN

PCK3807A

TSSOP20

Title

Size

C

Date

1

V\_SELECT

8

1

2

3

4

R618

10K

0402

U1

OE

3.3V

4

VDD

GND

12.288MHZ

2

OSC003

U2

1

VDD

8

OE

5

2

OUT1

3

OUT2

6

OUT3

CLKIN

4

7

OUT4

GND

IDT5T30553

SOIC8

O1

O2

O3

O4

O5

O6

O7

O8

O9

O10

O1

O2

O3

O4

O5

O6

O7

O8

O9

O10

3

5

7

9

11

12

14

16

18

19

3

5

7

9

11

12

14

16

18

19

OUT

U62

VCC

E0

E1

E2

GND

M24C02

TSSOP8DW

AD1939 OSC

R23

33

0402

3

R9

0402

R8

0402

R7

0402

R6

0402

R5

0402

R4

0402

R3

0402

R10

0402

R12

0402

R13

0402

R14

0402

R15

0402

R16

0402

R17

0402

R18

0402

R11

33

33

33

33

33

33

33

33

33

33

33

33

33

33

33

33

0402

ANALOG

DAI\_P2

DAI\_P7

DAI\_P17

AD1939A\_DBCLK

AD1939B\_ABCLK

AD1939B\_DBCLK

AD1939C\_ABCLK

AD1939C\_DBCLK

DAI\_P8

DAI\_P19

DAI\_P20

AD1939A\_DLRCLK

AD1939B\_ALRCLK

AD1939B\_DLRCLK

AD1939C\_ALRCLK

AD1939C\_DLRCLK

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

EXPANSION INTERFACE, BUFFERS

Board No.

A0223-2008

6-9-2009\_15:31

Sheet

2

R19

0402

R20

0402

R21

0402

6

SCL

5

SDA

WC

7

V\_SELECT

R620

10K

0402

D

V\_SELECT

R621

10K

0402

DNP

DNP

33

33

33

D

DPI\_P8

DPI\_P7

WC

AD1939\_OSC

AD1939A\_CLKIN

AD1939B\_CLKIN

AD1939C\_CLKIN

V\_SELECT

C314

0.1UF

0402

C4

0.01UF

0402

AD1939 OSC

3.3V

C3

0.01UF

0402

C1

0.01UF

0402

C2

0.01UF

0402

of

3.3V

3.3V

3.3V

Rev

0.1

24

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

B

A

C

C

Title

D

<!-- image -->

PIN NUMBER FOR THE RESPECTIVE CONNECTOR. NOTE: THE NUMBER INSIDE EACH OF THE CIRCLES IS THE ACTUAL

<!-- image -->

<!-- image -->

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

AD1939 CODEC A (MASTER) - AUDIO PAGE 1

Size

C

A0223-2008

Date Board No.

6-9-2009\_15:31

Sheet

3

of Rev

0.1

24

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

B

C

<!-- image -->

A

B

C

Title

Size

C

Date

D

## IN1

<!-- image -->

IN1 (LEFT) SETTINGS

| SWITCH | SINGLE ENDED USE RCA IN (DEFAULT) | DIFFERENTIAL USE DB25 IN (P1) |
| - | - | - |
| SW7.1 | ON | OFF |
| SW7.2 | OFF | ON |
| SW7.3 | ON | OFF |
| SW7.4 | OFF | ON |
| SW7.5 | ON | OFF |
| SW7.6 | OFF | ON |

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

## IN1 (RIGHT) SETTINGS

| SWITCH | RCA IN (DEFAULT) SINGLE ENDED USE | DIFFERENTIAL USE DB25 IN (P1) |
| - | - | - |
| SW8.1 | ON | OFF |
| SW8.2 | OFF | ON |
| SW8.3 | ON | OFF |
| SW8.4 | OFF | ON |
| SW8.5 | ON | OFF |
| SW8.6 | OFF | ON |

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

IN1 VIA AD1939A

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

4

of Rev

0.1

24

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

IN3P

IN3N

IN4P

IN4N

Bottom Left (White)

J3

CON\_RCA\_6B

3

1

Bottom Right (Red)

J3

CON\_RCA\_6B

5

2

IN2\_SE\_L

CT11

22UF

ELEC\_4MM

R82

49.9K

0603

IN2\_SE\_R

CT10

22UF

ELEC\_4MM

R79

49.9K

0603

IN3\_R

IN3\_C

ADC3\_DIFF-

IN4\_R

IN4\_C

ADC4\_DIFF-

B

SW9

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

AD1939A\_VREF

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

SWT017

AD1939A\_VREF

B

ON

12

11

10

9

8

7

ON

12

11

10

9

8

7

CT12

22UF

ELEC\_4MM

R83

5.76K

0603

R90

49.9K

0603

R88

37.4K

0402

R87

5.76K

0603

R89

100.0

0402

CT13

22UF

IN3\_R

R78

ELEC\_4MM

5.76K

0603

R91

49.9K

0603

R73

37.4K

0402

R74

5.76K

0603

R72

100.0

0402

IN4\_R

IN3\_C

6

5

C52

0.1UF

0402

IN4\_C

6

5

C42

0.1UF

0402

2

3

2

3

C49

300PF

0603

R85

4.99K

0603

U8

1

AD8652ARZ

SOIC\_N8

C51

300PF

0603

R86

4.99K

0603

U8

7

AD8652ARZ

SOIC\_N8

C53

300PF

0603

R76

4.99K

0603

U9

1

AD8652ARZ

SOIC\_N8

C43

300PF

0603

R75

4.99K

0603

U9

7

AD8652ARZ

SOIC\_N8

ADC3\_DIFF-

R84

237.0

0603

R81

237.0

0603

5V

C47

0.1UF

0402

ADC4\_DIFF-

R77

237.0

0603

R80

237.0

0603

5V

C46

0.1UF

0402

C

C

C50

100PF

0402

C48

1000PF

0402

C44

100PF

0402

C45

1000PF

0402

C55

1000PF

0402

C54

1000PF

0402

CT14

22UF

ELEC\_4MM

CT15

22UF

ELEC\_4MM

CT16

22UF

ELEC\_4MM

CT17

22UF

ELEC\_4MM

Title

Size

C

Date ADC3LN

ADC3LP

IN2 (LEFT) SETTINGS

SINGLE ENDED USE

SWITCH

SW9.1

SW9.2

SW9.3

SW9.4

SW9.5

SW9.6

RCA IN (DEFAULT)

ON

OFF

ON

OFF

ON

IN2

DIFFERENTIAL  USE

DB25 IN (P1)

OFF

ON

OFF

ON

OFF

OFF

ON

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

IN2 (RIGHT) SETTINGS

SINGLE ENDED USE

SWITCH

SW10.1

SW10.2

SW10.3

SW10.4

SW10.5

SW10.6

RCA IN (DEFAULT)

ON

OFF

ON

OFF

ON

DIFFERENTIAL  USE

DB25 IN (P1)

OFF

ON

OFF

ON

OFF

OFF

ON

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

ADC4LN

ADC4LP

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

IN2 VIA AD1939A

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

D

5

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC1P

DAC1N

DAC2P

DAC2N

A

A

R107

2.43K

0402

R97

2.43K

0402

R101

2.43K

0402

R105

2.43K

0402

R120

2.67K

0402

R98

2.67K

0402

R100

2.67K

0402

R104

2.67K

0402

C68

620PF

0402

C57

620PF

0402

5

6

2

3

C62

620PF

0402

C63

620PF

0402

5

6

2

3

C69

680PF

0402

U10

7

AD8652ARZ

SOIC\_N8

U10

1

AD8652ARZ

SOIC\_N8

C58

680PF

0402

C59

680PF

0402

U11

7

AD8652ARZ

SOIC\_N8

U11

1

AD8652ARZ

SOIC\_N8

C61

680PF

0402

R125

750.0

0402

R95

4.99K

0603

C60

22UF

ELEC\_5MM

R96

4.99K

0603

R99

750.0

0402

R102

750.0

0402

R106

4.99K

0603

C56

22UF

ELEC\_5MM

R108

4.99K

0603

R103

750.0

0402

B

AD1939A\_VREF

B

R93

4.99K

0603

AD1939A\_VREF

R110

4.99K

0603

R94

6.81K

0603

3

2

R123

6.81K

0603

R111

6.81K

0603

5

6

R112

6.81K

0603

R124

100.0

0402

U12

1

AD8652ARZ

SOIC\_N8

R126

4.99K

0603

R113

100.0

0402

R114

100.0

0402

U12

7

AD8652ARZ

SOIC\_N8

R109

4.99K

0603

R115

100.0

0402

CT23

22UF

ELEC\_4MM

R117

100.0

0402

CT18

22UF

ELEC\_4MM

R116

100.0

0402

CT22

22UF

ELEC\_4MM

CT19

22UF

ELEC\_4MM

R127

49.9K

0603

R92

49.9K

0603

R118

49.9K

0603

R119

49.9K

0603

CT20

22UF

ELEC\_4MM

CT21

22UF

ELEC\_4MM

OUT1P

OUT1\_SE\_L

R121

100K

0402

OUT1N

OUT2P

OUT1\_SE\_R

R122

100K

0402

OUT2N

C

MIddle Left (White)

J2

CON\_RCA\_6B

4

1

Middle Right (Red)

J2

CON\_RCA\_6B

6

2

C

5V

C64

0.1UF

0402

Title

Size

C

Date

5V

C65

0.1UF

0402

5V

C66

0.1UF

0402

AD1939A\_VREF

C67

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

ANALOG

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT1 VIA AD1939A

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

D

OUT1

6

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC3P

DAC3N

DAC4P

DAC4N

A

A

R160

2.43K

0402

R161

2.43K

0402

R130

2.43K

0402

R131

2.43K

0402

R159

2.67K

0402

R163

2.67K

0402

R154

2.67K

0402

R153

2.67K

0402

C80

620PF

0402

C70

620PF

0402

5

6

2

3

C71

620PF

0402

C76

620PF

0402

5

6

2

3

C82

680PF

0402

U13

7

AD8652ARZ

SOIC\_N8

U13

1

AD8652ARZ

SOIC\_N8

C83

680PF

0402

C79

680PF

0402

U14

7

AD8652ARZ

SOIC\_N8

U14

1

AD8652ARZ

SOIC\_N8

C77

680PF

0402

R158

750.0

0402

R157

4.99K

0603

C81

22UF

ELEC\_5MM

R133

4.99K

0603

R129

750.0

0402

R162

750.0

0402

R134

4.99K

0603

C72

22UF

ELEC\_5MM

R150

4.99K

0603

R132

750.0

0402

B

AD1939A\_VREF

B

R136

4.99K

0603

AD1939A\_VREF

R137

4.99K

0603

R156

6.81K

0603

3

2

R139

6.81K

0603

R140

6.81K

0603

5

6

R149

6.81K

0603

R145

100.0

0402

U15

1

AD8652ARZ

SOIC\_N8

R141

4.99K

0603

R142

100.0

0402

R144

100.0

0402

U15

7

AD8652ARZ

SOIC\_N8

R138

4.99K

0603

R143

100.0

0402

CT27

22UF

ELEC\_4MM

R135

100.0

0402

CT28

22UF

ELEC\_4MM

R146

100.0

0402

CT26

22UF

ELEC\_4MM

CT29

22UF

ELEC\_4MM

R155

49.9K

0603

R147

49.9K

0603

R148

49.9K

0603

R128

49.9K

0603

CT24

22UF

ELEC\_4MM

CT25

22UF

ELEC\_4MM

OUT3P

R151

100K

0402

OUT3N

OUT4P

R152

100K

0402

OUT4N

C

MIddle Left (White)

J3

CON\_RCA\_6B

OUT2\_SE\_L

OUT2\_SE\_R

C

4

1

Middle Right (Red)

J3

CON\_RCA\_6B

6

2

5V

C75

0.1UF

0402

Title

Size

C

Date

5V

C74

0.1UF

C73

0.1UF

0402

0402

ANALOG

D

AD1939A\_VREF

C78

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT2 VIA AD1939A

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

5V

D

OUT2

7

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC5P

DAC5N

DAC6P

DAC6N

A

A

R196

2.43K

0402

R197

2.43K

0402

R166

2.43K

0402

R167

2.43K

0402

R195

2.67K

0402

R199

2.67K

0402

R190

2.67K

0402

R189

2.67K

0402

C94

620PF

0402

C84

620PF

0402

5

6

2

3

C85

620PF

0402

C90

620PF

0402

5

6

2

3

C96

680PF

0402

U16

7

AD8652ARZ

SOIC\_N8

U16

1

AD8652ARZ

SOIC\_N8

C97

680PF

0402

C93

680PF

0402

U17

7

AD8652ARZ

SOIC\_N8

U17

1

AD8652ARZ

SOIC\_N8

C91

680PF

0402

R194

750.0

0402

R193

4.99K

0603

C95

22UF

ELEC\_5MM

R169

4.99K

0603

R165

750.0

0402

R198

750.0

0402

R170

4.99K

0603

C86

22UF

ELEC\_5MM

R186

4.99K

0603

R168

750.0

0402

B

AD1939A\_VREF

B

R172

4.99K

0603

AD1939A\_VREF

R173

4.99K

0603

R192

6.81K

0603

3

2

R175

6.81K

0603

R176

6.81K

0603

5

6

R185

6.81K

0603

R181

100.0

0402

U18

1

AD8652ARZ

SOIC\_N8

R177

4.99K

0603

R178

100.0

0402

R180

100.0

0402

U18

7

AD8652ARZ

SOIC\_N8

R174

4.99K

0603

R179

100.0

0402

CT33

22UF

ELEC\_4MM

R171

100.0

0402

CT34

22UF

ELEC\_4MM

R182

100.0

0402

CT32

22UF

ELEC\_4MM

CT35

22UF

ELEC\_4MM

R191

49.9K

0603

R183

49.9K

0603

R184

49.9K

0603

R164

49.9K

0603

CT30

22UF

ELEC\_4MM

CT31

22UF

ELEC\_4MM

OUT5P

R187

100K

0402

OUT5N

OUT6P

R188

100K

0402

OUT6N

C

OUT3\_SE\_L

OUT3\_SE\_R

C

Top Left (White)

J2

CON\_RCA\_6B

9

7

Top Right (Red)

J2

CON\_RCA\_6B

10

8

5V

C89

0.1UF

0402

Title

Size

C

Date

5V

C88

0.1UF

C87

0.1UF

0402

0402

ANALOG

D

AD1939A\_VREF

C92

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT3 VIA AD1939A

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

5V

D

OUT3

8

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC7P

DAC7N

DAC8P

DAC8N

A

A

R232

2.43K

0402

R233

2.43K

0402

R202

2.43K

0402

R203

2.43K

0402

R231

2.67K

0402

R235

2.67K

0402

R226

2.67K

0402

R224

2.67K

0402

C108

620PF

0402

C98

620PF

0402

5

6

2

3

C99

620PF

0402

C104

620PF

0402

5

6

2

3

C110

680PF

0402

U19

7

AD8652ARZ

SOIC\_N8

U19

1

AD8652ARZ

SOIC\_N8

C111

680PF

0402

C106

680PF

0402

U20

7

AD8652ARZ

SOIC\_N8

U20

1

AD8652ARZ

SOIC\_N8

C105

680PF

0402

R230

750.0

0402

R229

4.99K

0603

C109

22UF

ELEC\_5MM

R205

4.99K

0603

R201

750.0

0402

R234

750.0

0402

R206

4.99K

0603

C100

22UF

ELEC\_5MM

R222

4.99K

0603

R204

750.0

0402

AD1939A\_VREF

B

R208

4.99K

0603

AD1939A\_VREF

R209

4.99K

0603

B

R228

6.81K

0603

3

2

R211

6.81K

0603

R212

6.81K

0603

5

6

R221

6.81K

0603

R217

100.0

0402

U21

1

AD8652ARZ

SOIC\_N8

R213

4.99K

0603

R214

100.0

0402

R216

100.0

0402

U21

7

AD8652ARZ

SOIC\_N8

R210

4.99K

0603

R215

100.0

0402

CT39

22UF

ELEC\_4MM

R207

100.0

0402

CT40

22UF

ELEC\_4MM

R218

100.0

0402

CT38

22UF

ELEC\_4MM

CT41

22UF

ELEC\_4MM

R227

49.9K

0603

R219

49.9K

0603

R220

49.9K

0603

R200

49.9K

0603

CT36

22UF

ELEC\_4MM

CT37

22UF

ELEC\_4MM

OUT7P

R223

100K

0402

OUT7N

OUT8P

R225

100K

0402

OUT8N

OUT4\_SE\_L

OUT4\_SE\_R

C

C

Top Left (White)

J3

CON\_RCA\_6B

9

7

Top Right (Red)

J3

CON\_RCA\_6B

10

8

5V

C103

0.1UF

0402

Title

Size

C

Date

5V

C102

0.1UF

C101

0.1UF

0402

0402

ANALOG

D

OUT4

AD1939A\_VREF

C107

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT4 VIA AD1939A

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

5V

D

9

of Rev

0.1

24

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

B

C

C

D

<!-- image -->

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

B

C

<!-- image -->

A

B

C

Title

Size

C

Date

D

## IN3

<!-- image -->

IN3 (LEFT) SETTINGS

| SWITCH | SINGLE ENDED USE RCA IN (DEFAULT) | DIFFERENTIAL USE DB25 IN (P1) |
| - | - | - |
| SW11.1 | ON | OFF |
| SW11.2 | OFF | ON |
| SW11.3 | ON | OFF |
| SW11.4 | OFF | ON |
| SW11.5 | ON | OFF |
| SW11.6 | OFF | ON |

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

## IN3 (RIGHT) SETTINGS

| SWITCH | RCA IN (DEFAULT) SINGLE ENDED USE | DIFFERENTIAL USE DB25 IN (P1) |
| - | - | - |
| SW12.1 | ON | OFF |
| SW12.2 | OFF | ON |
| SW12.3 | ON | OFF |
| SW12.4 | OFF | ON |
| SW12.5 | ON | OFF |
| SW12.6 | OFF | ON |

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

IN3 VIA AD1939B

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

11

of Rev

0.1

24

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

IN7P

IN7N

IN8P

IN8N

Bottom Left (White)

J5

CON\_RCA\_6B

3

1

Bottom Right (Red)

J5

CON\_RCA\_6B

5

2

IN4\_SE\_L

CT52

22UF

ELEC\_4MM

R270

49.9K

0603

IN4\_SE\_R

CT51

22UF

ELEC\_4MM

R267

49.9K

0603

IN7\_R

IN7\_C

ADC7\_DIFF-

IN8\_R

IN8\_C

ADC8\_DIFF-

B

SW13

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

AD1939B\_VREF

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

DIP6

SWT017

AD1939B\_VREF

B

ON

12

11

10

9

8

7

ON

12

11

10

9

8

7

CT53

22UF

ELEC\_4MM

R271

5.76K

0603

R278

49.9K

0603

R276

37.4K

0402

R275

5.76K

0603

R277

100.0

0402

CT54

22UF

IN7\_R

R266

ELEC\_4MM

5.76K

0603

R279

49.9K

0603

R261

37.4K

0402

R262

5.76K

0603

R260

100.0

0402

IN8\_R

IN7\_C

6

5

C150

0.1UF

0402

IN8\_C

6

5

C140

0.1UF

0402

2

3

2

3

C147

300PF

0603

R273

4.99K

0603

U24

1

AD8652ARZ

SOIC\_N8

C149

300PF

0603

R274

4.99K

0603

U24

7

AD8652ARZ

SOIC\_N8

C151

300PF

0603

R264

4.99K

0603

U25

1

AD8652ARZ

SOIC\_N8

C141

300PF

0603

R263

4.99K

0603

U25

7

AD8652ARZ

SOIC\_N8

ADC7\_DIFF-

R272

237.0

0603

R269

237.0

0603

5V

C145

0.1UF

0402

ADC8\_DIFF-

R265

237.0

0603

R268

237.0

0603

5V

C144

0.1UF

0402

C

C

C148

100PF

0402

C146

1000PF

0402

C142

100PF

0402

C143

1000PF

0402

C153

1000PF

0402

C152

1000PF

0402

CT55

22UF

ELEC\_4MM

CT56

22UF

ELEC\_4MM

CT57

22UF

ELEC\_4MM

CT58

22UF

ELEC\_4MM

Title

Size

C

Date ADC7LN

ADC7LP

IN4 (LEFT) SETTINGS

SINGLE ENDED USE

SWITCH

SW13.1

SW13.2

SW13.3

SW13.4

SW13.5

SW13.6

RCA IN (DEFAULT)

ON

OFF

ON

OFF

ON

IN4

DIFFERENTIAL  USE

DB25 IN (P1)

OFF

ON

OFF

ON

OFF

OFF

ON

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

IN4 (RIGHT) SETTINGS

SINGLE ENDED USE

SWITCH

SW14.1

SW14.2

SW14.3

SW14.4

SW14.5

SW14.6

RCA IN (DEFAULT)

ON

OFF

ON

OFF

ON

DIFFERENTIAL  USE

DB25 IN (P1)

OFF

ON

OFF

ON

OFF

OFF

ON

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

ADC8LN

ADC8LP

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

IN4 VIA AD1939B

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

D

12

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC9P

DAC9N

DAC10P

DAC10N

A

A

R295

2.43K

0402

R285

2.43K

0402

R289

2.43K

0402

R293

2.43K

0402

R308

2.67K

0402

R286

2.67K

0402

R288

2.67K

0402

R292

2.67K

0402

C166

620PF

0402

C155

620PF

0402

5

6

2

3

C160

620PF

0402

C161

620PF

0402

5

6

2

3

C167

680PF

0402

U26

7

AD8652ARZ

SOIC\_N8

U26

1

AD8652ARZ

SOIC\_N8

C156

680PF

0402

C157

680PF

0402

U27

7

AD8652ARZ

SOIC\_N8

U27

1

AD8652ARZ

SOIC\_N8

C159

680PF

0402

R313

750.0

0402

R283

4.99K

0603

C158

22UF

ELEC\_5MM

R284

4.99K

0603

R287

750.0

0402

R290

750.0

0402

R294

4.99K

0603

C154

22UF

ELEC\_5MM

R296

4.99K

0603

R291

750.0

0402

B

AD1939B\_VREF

B

R281

4.99K

0603

AD1939B\_VREF

R298

4.99K

0603

R282

6.81K

0603

3

2

R311

6.81K

0603

R299

6.81K

0603

5

6

R300

6.81K

0603

R312

100.0

0402

U28

1

AD8652ARZ

SOIC\_N8

R314

4.99K

0603

R301

100.0

0402

R302

100.0

0402

U28

7

AD8652ARZ

SOIC\_N8

R297

4.99K

0603

R303

100.0

0402

CT64

22UF

ELEC\_4MM

R305

100.0

0402

CT59

22UF

ELEC\_4MM

R304

100.0

0402

CT63

22UF

ELEC\_4MM

CT60

22UF

ELEC\_4MM

R315

49.9K

0603

R280

49.9K

0603

R306

49.9K

0603

R307

49.9K

0603

CT61

22UF

ELEC\_4MM

CT62

22UF

ELEC\_4MM

OUT9P

OUT5\_SE\_L

R309

100K

0402

OUT9N

OUT10P

OUT5\_SE\_R

R310

100K

0402

OUT10N

C

MIddle Left (White)

J4

CON\_RCA\_6B

4

1

Middle Right (Red)

J4

CON\_RCA\_6B

6

2

C

5V

C162

0.1UF

0402

Title

Size

C

Date

5V

C163

0.1UF

0402

5V

C164

0.1UF

0402

AD1939B\_VREF

C165

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

ANALOG

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT5 VIA AD1939B

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

D

OUT5

13

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC11P

DAC11N

DAC12P

DAC12N

A

A

R348

2.43K

0402

R349

2.43K

0402

R318

2.43K

0402

R319

2.43K

0402

R347

2.67K

0402

R351

2.67K

0402

R342

2.67K

0402

R341

2.67K

0402

C178

620PF

0402

C168

620PF

0402

5

6

2

3

C169

620PF

0402

C174

620PF

0402

5

6

2

3

C180

680PF

0402

U29

7

AD8652ARZ

SOIC\_N8

U29

1

AD8652ARZ

SOIC\_N8

C181

680PF

0402

C177

680PF

0402

U30

7

AD8652ARZ

SOIC\_N8

U30

1

AD8652ARZ

SOIC\_N8

C175

680PF

0402

R346

750.0

0402

R345

4.99K

0603

C179

22UF

ELEC\_5MM

R321

4.99K

0603

R317

750.0

0402

R350

750.0

0402

R322

4.99K

0603

C170

22UF

ELEC\_5MM

R338

4.99K

0603

R320

750.0

0402

B

AD1939B\_VREF

B

R324

4.99K

0603

AD1939B\_VREF

R325

4.99K

0603

R344

6.81K

0603

3

2

R327

6.81K

0603

R328

6.81K

0603

5

6

R337

6.81K

0603

R333

100.0

0402

U31

1

AD8652ARZ

SOIC\_N8

R329

4.99K

0603

R330

100.0

0402

R332

100.0

0402

U31

7

AD8652ARZ

SOIC\_N8

R326

4.99K

0603

R331

100.0

0402

CT68

22UF

ELEC\_4MM

R323

100.0

0402

CT69

22UF

ELEC\_4MM

R334

100.0

0402

CT67

22UF

ELEC\_4MM

CT70

22UF

ELEC\_4MM

R343

49.9K

0603

R335

49.9K

0603

R336

49.9K

0603

R316

49.9K

0603

CT65

22UF

ELEC\_4MM

CT66

22UF

ELEC\_4MM

OUT11P

R339

100K

0402

OUT11N

OUT12P

R340

100K

0402

OUT12N

C

MIddle Left (White)

J5

CON\_RCA\_6B

OUT6\_SE\_L

OUT6\_SE\_R

C

4

1

Middle Right (Red)

J5

CON\_RCA\_6B

6

2

5V

C173

0.1UF

0402

Title

Size

C

Date

5V

C172

0.1UF

C171

0.1UF

0402

0402

ANALOG

D

AD1939B\_VREF

C176

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT6 VIA AD1939B

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

5V

D

OUT6

14

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC13P

DAC13N

DAC14P

DAC14N

A

A

R384

2.43K

0402

R385

2.43K

0402

R354

2.43K

0402

R355

2.43K

0402

R383

2.67K

0402

R387

2.67K

0402

R378

2.67K

0402

R377

2.67K

0402

C192

620PF

0402

C182

620PF

0402

5

6

2

3

C183

620PF

0402

C188

620PF

0402

5

6

2

3

C194

680PF

0402

U32

7

AD8652ARZ

SOIC\_N8

U32

1

AD8652ARZ

SOIC\_N8

C195

680PF

0402

C191

680PF

0402

U33

7

AD8652ARZ

SOIC\_N8

U33

1

AD8652ARZ

SOIC\_N8

C189

680PF

0402

R382

750.0

0402

R381

4.99K

0603

C193

22UF

ELEC\_5MM

R357

4.99K

0603

R353

750.0

0402

R386

750.0

0402

R358

4.99K

0603

C184

22UF

ELEC\_5MM

R374

4.99K

0603

R356

750.0

0402

B

AD1939B\_VREF

B

R360

4.99K

0603

AD1939B\_VREF

R361

4.99K

0603

R380

6.81K

0603

3

2

R363

6.81K

0603

R364

6.81K

0603

5

6

R373

6.81K

0603

R369

100.0

0402

U34

1

AD8652ARZ

SOIC\_N8

R365

4.99K

0603

R366

100.0

0402

R368

100.0

0402

U34

7

AD8652ARZ

SOIC\_N8

R362

4.99K

0603

R367

100.0

0402

CT74

22UF

ELEC\_4MM

R359

100.0

0402

CT75

22UF

ELEC\_4MM

R370

100.0

0402

CT73

22UF

ELEC\_4MM

CT76

22UF

ELEC\_4MM

R379

49.9K

0603

R371

49.9K

0603

R372

49.9K

0603

R352

49.9K

0603

CT71

22UF

ELEC\_4MM

CT72

22UF

ELEC\_4MM

OUT13P

R375

100K

0402

OUT13N

OUT14P

R376

100K

0402

OUT14N

C

OUT7\_SE\_L

OUT7\_SE\_R

C

Top Left (White)

J4

CON\_RCA\_6B

9

7

Top Right (Red)

J4

CON\_RCA\_6B

10

8

5V

C187

0.1UF

0402

Title

Size

C

Date

5V

C186

0.1UF

C185

0.1UF

0402

0402

ANALOG

D

AD1939B\_VREF

C190

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT7 VIA AD1939B

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

5V

D

OUT7

15

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC15P

DAC15N

DAC16P

DAC16N

A

A

R420

2.43K

0402

R421

2.43K

0402

R390

2.43K

0402

R391

2.43K

0402

R419

2.67K

0402

R423

2.67K

0402

R414

2.67K

0402

R412

2.67K

0402

C206

620PF

0402

C196

620PF

0402

5

6

2

3

C197

620PF

0402

C202

620PF

0402

5

6

2

3

C208

680PF

0402

U35

7

AD8652ARZ

SOIC\_N8

U35

1

AD8652ARZ

SOIC\_N8

C209

680PF

0402

C204

680PF

0402

U36

7

AD8652ARZ

SOIC\_N8

U36

1

AD8652ARZ

SOIC\_N8

C203

680PF

0402

R418

750.0

0402

R417

4.99K

0603

C207

22UF

ELEC\_5MM

R393

4.99K

0603

R389

750.0

0402

R422

750.0

0402

R394

4.99K

0603

C198

22UF

ELEC\_5MM

R410

4.99K

0603

R392

750.0

0402

AD1939B\_VREF

B

R396

4.99K

0603

AD1939B\_VREF

R397

4.99K

0603

B

R416

6.81K

0603

3

2

R399

6.81K

0603

R400

6.81K

0603

5

6

R409

6.81K

0603

R405

100.0

0402

U37

1

AD8652ARZ

SOIC\_N8

R401

4.99K

0603

R402

100.0

0402

R404

100.0

0402

U37

7

AD8652ARZ

SOIC\_N8

R398

4.99K

0603

R403

100.0

0402

CT80

22UF

ELEC\_4MM

R395

100.0

0402

CT81

22UF

ELEC\_4MM

R406

100.0

0402

CT79

22UF

ELEC\_4MM

CT82

22UF

ELEC\_4MM

R415

49.9K

0603

R407

49.9K

0603

R408

49.9K

0603

R388

49.9K

0603

CT77

22UF

ELEC\_4MM

CT78

22UF

ELEC\_4MM

OUT15P

R411

100K

0402

OUT15N

OUT16P

R413

100K

0402

OUT16N

OUT8\_SE\_L

OUT8\_SE\_R

C

C

Top Left (White)

J5

CON\_RCA\_6B

9

7

Top Right (Red)

J5

CON\_RCA\_6B

10

8

5V

C201

0.1UF

0402

Title

Size

C

Date

5V

C200

0.1UF

C199

0.1UF

0402

0402

ANALOG

D

OUT8

AD1939B\_VREF

C205

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT8 VIA AD1939B

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

5V

D

16

of Rev

0.1

24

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

B

C

C

D

<!-- image -->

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

B

C

<!-- image -->

A

B

C

Title

Size

C

Date

D

## IN5

<!-- image -->

IN5 (LEFT) SETTINGS

| SWITCH | SINGLE ENDED USE RCA IN (DEFAULT) | DIFFERENTIAL USE DB25 IN (P2) |
| - | - | - |
| SW15.1 | ON | OFF |
| SW15.2 | OFF | ON |
| SW15.3 | ON | OFF |
| SW15.4 | OFF | ON |
| SW15.5 | ON | OFF |
| SW15.6 | OFF | ON |

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

## IN5 (RIGHT) SETTINGS

| SWITCH | RCA IN (DEFAULT) SINGLE ENDED USE | DIFFERENTIAL USE DB25 IN (P2) |
| - | - | - |
| SW16.1 | ON | OFF |
| SW16.2 | OFF | ON |
| SW16.3 | ON | OFF |
| SW16.4 | OFF | ON |
| SW16.5 | ON | OFF |
| SW16.6 | OFF | ON |

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

IN5 VIA AD1939C

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

18

of Rev

0.1

24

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

IN11P

IN11N

IN12P

IN12N

Bottom Left (White)

J7

CON\_RCA\_6B

3

1

Bottom Right (Red)

J7

CON\_RCA\_6B

5

2

IN6\_SE\_L

CT93

22UF

ELEC\_4MM

R458

49.9K

0603

IN6\_SE\_R

CT92

22UF

ELEC\_4MM

R455

49.9K

0603

IN11\_R

IN11\_C

ADC11\_DIFF-

IN12\_R

IN12\_C

ADC12\_DIFF-

B

SW17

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

AD1939C\_VREF

SW18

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

AD1939C\_VREF

B

ON

12

11

10

9

8

7

ON

12

11

10

9

8

7

CT94

22UF

ELEC\_4MM

R459

5.76K

0603

R466

49.9K

0603

R464

37.4K

0402

R463

5.76K

0603

R465

100.0

0402

CT95

22UF

IN11\_R

R454

ELEC\_4MM

5.76K

0603

R467

49.9K

0603

R449

37.4K

0402

R450

5.76K

0603

R448

100.0

0402

IN12\_R

2

3

IN11\_C

6

5

C248

0.1UF

0402

2

3

IN12\_C

6

5

C238

0.1UF

0402

C245

300PF

0603

R461

4.99K

0603

U40

1

AD8652ARZ

SOIC\_N8

C247

300PF

0603

R462

4.99K

0603

U40

7

AD8652ARZ

SOIC\_N8

C249

300PF

0603

R452

4.99K

0603

U41

1

AD8652ARZ

SOIC\_N8

C239

300PF

0603

R451

4.99K

0603

U41

7

AD8652ARZ

SOIC\_N8

ADC11\_DIFF-

R460

237.0

0603

R457

237.0

0603

5V

C243

0.1UF

0402

ADC12\_DIFF-

R453

237.0

0603

R456

237.0

0603

5V

C242

0.1UF

0402

C

C

C246

100PF

0402

C244

1000PF

0402

C240

100PF

0402

C241

1000PF

0402

C251

1000PF

0402

C250

1000PF

0402

CT96

22UF

ELEC\_4MM

CT97

22UF

ELEC\_4MM

CT98

22UF

ELEC\_4MM

CT99

22UF

ELEC\_4MM

Title

Size

C

Date ADC11LN

ADC11LP

IN6 (LEFT) SETTINGS

SINGLE ENDED USE

SWITCH

SW17.1

SW17.2

SW17.3

SW17.4

SW17.5

SW17.6

RCA IN (DEFAULT)

ON

OFF

ON

OFF

ON

IN6

DIFFERENTIAL  USE

DB25 IN (P2)

OFF

ON

OFF

ON

OFF

OFF

ON

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

IN6 (RIGHT) SETTINGS

SINGLE ENDED USE

SWITCH

SW18.1

SW18.2

SW18.3

SW18.4

SW18.5

SW18.6

RCA IN (DEFAULT)

ON

OFF

ON

OFF

ON

DIFFERENTIAL  USE

DB25 IN (P2)

OFF

ON

OFF

ON

OFF

OFF

ON

NOTE: DIFFERENTIAL USE REQUIRES A DB25 TO XLR CABLE.

ADC12LN

ADC12LP

ANALOG

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

IN6 VIA AD1939C

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

D

19

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC17P

DAC17N

DAC18P

DAC18N

A

A

R483

2.43K

0402

R473

2.43K

0402

R477

2.43K

0402

R481

2.43K

0402

R496

2.67K

0402

R474

2.67K

0402

R476

2.67K

0402

R480

2.67K

0402

C264

620PF

0402

C253

620PF

0402

5

6

2

3

C258

620PF

0402

C259

620PF

0402

5

6

2

3

C265

680PF

0402

U42

7

AD8652ARZ

SOIC\_N8

U42

1

AD8652ARZ

SOIC\_N8

C254

680PF

0402

C255

680PF

0402

U43

7

AD8652ARZ

SOIC\_N8

U43

1

AD8652ARZ

SOIC\_N8

C257

680PF

0402

R501

750.0

0402

R471

4.99K

0603

C256

22UF

ELEC\_5MM

R472

4.99K

0603

R475

750.0

0402

R478

750.0

0402

R482

4.99K

0603

C252

22UF

ELEC\_5MM

R484

4.99K

0603

R479

750.0

0402

B

AD1939C\_VREF

B

R469

4.99K

0603

AD1939C\_VREF

R486

4.99K

0603

R470

6.81K

0603

3

2

R499

6.81K

0603

R487

6.81K

0603

5

6

R488

6.81K

0603

R500

100.0

0402

U44

1

AD8652ARZ

SOIC\_N8

R502

4.99K

0603

R489

100.0

0402

R490

100.0

0402

U44

7

AD8652ARZ

SOIC\_N8

R485

4.99K

0603

R491

100.0

0402

CT105

22UF

ELEC\_4MM

R493

100.0

0402

CT104

22UF

ELEC\_4MM

CT100

22UF

ELEC\_4MM

R492

100.0

0402

CT101

22UF

ELEC\_4MM

R503

49.9K

0603

R468

49.9K

0603

R494

49.9K

0603

R495

49.9K

0603

CT103

22UF

ELEC\_4MM

OUT17P

CT102

22UF

ELEC\_4MM

OUT9\_SE\_L

R497

100K

0402

OUT17N

OUT18P

OUT9\_SE\_R

R498

100K

0402

OUT18N

C

MIddle Left (White)

J6

CON\_RCA\_6B

4

1

Middle Right (Red)

J6

CON\_RCA\_6B

6

2

C

5V

C260

0.1UF

0402

Title

Size

C

Date

5V

C261

0.1UF

0402

5V

C262

0.1UF

0402

AD1939C\_VREF

C263

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

ANALOG

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT9 VIA AD1939C

Board No.

6-9-2009\_15:31

A0223-2008

Sheet

D

D

OUT9

20

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC19P

DAC19N

DAC20P

DAC20N

A

A

R536

2.43K

0402

R537

2.43K

0402

R506

2.43K

0402

R507

2.43K

0402

R535

2.67K

0402

R539

2.67K

0402

R530

2.67K

0402

R529

2.67K

0402

C276

620PF

0402

C266

620PF

0402

5

6

2

3

C267

620PF

0402

C272

620PF

0402

5

6

2

3

C278

680PF

0402

U45

7

AD8652ARZ

SOIC\_N8

U45

1

AD8652ARZ

SOIC\_N8

C279

680PF

0402

C275

680PF

0402

U46

7

AD8652ARZ

SOIC\_N8

U46

1

AD8652ARZ

SOIC\_N8

C273

680PF

0402

R534

750.0

0402

R533

4.99K

0603

C277

22UF

ELEC\_5MM

R509

4.99K

0603

R505

750.0

0402

R538

750.0

0402

R510

4.99K

0603

C268

22UF

ELEC\_5MM

R526

4.99K

0603

R508

750.0

0402

B

AD1939C\_VREF

B

R512

4.99K

0603

AD1939C\_VREF

R513

4.99K

0603

R532

6.81K

0603

3

2

R515

6.81K

0603

R516

6.81K

0603

5

6

R525

6.81K

0603

R521

100.0

0402

U47

1

AD8652ARZ

SOIC\_N8

R517

4.99K

0603

R518

100.0

0402

R520

100.0

0402

U47

7

AD8652ARZ

SOIC\_N8

R514

4.99K

0603

R519

100.0

0402

CT109

22UF

ELEC\_4MM

R511

100.0

0402

CT108

22UF

ELEC\_4MM

CT110

22UF

ELEC\_4MM

R522

100.0

0402

CT111

22UF

ELEC\_4MM

R531

49.9K

0603

R523

49.9K

0603

R524

49.9K

0603

R504

49.9K

0603

CT106

22UF

ELEC\_4MM

OUT19P

R527

100K

0402

OUT19N

OUT20P

CT107

22UF

ELEC\_4MM

R528

100K

0402

OUT20N

C

MIddle Left (White)

J7

CON\_RCA\_6B

OUT10\_SE\_L

OUT10\_SE\_R

C

4

1

Middle Right (Red)

J7

CON\_RCA\_6B

6

2

5V

C271

0.1UF

0402

Title

Size

C

Date

5V

C270

0.1UF

C269

0.1UF

0402

0402

ANALOG

D

OUT10

AD1939C\_VREF

C274

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT10 VIA AD1939C

Board No.

A0223-2008

6-9-2009\_15:31

Sheet

5V

D

21

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC21P

DAC21N

DAC22P

DAC22N

A

A

R572

2.43K

0402

R573

2.43K

0402

R542

2.43K

0402

R543

2.43K

0402

R571

2.67K

0402

R575

2.67K

0402

R566

2.67K

0402

R565

2.67K

0402

C290

620PF

0402

C280

620PF

0402

5

6

2

3

C281

620PF

0402

C286

620PF

0402

5

6

2

3

C292

680PF

0402

U48

7

AD8652ARZ

SOIC\_N8

U48

1

AD8652ARZ

SOIC\_N8

C293

680PF

0402

C289

680PF

0402

U49

7

AD8652ARZ

SOIC\_N8

U49

1

AD8652ARZ

SOIC\_N8

C287

680PF

0402

R570

750.0

0402

R569

4.99K

0603

C291

22UF

ELEC\_5MM

R545

4.99K

0603

R541

750.0

0402

R574

750.0

0402

R546

4.99K

0603

C282

22UF

ELEC\_5MM

R562

4.99K

0603

R544

750.0

0402

B

AD1939C\_VREF

B

R548

4.99K

0603

AD1939C\_VREF

R549

4.99K

0603

R568

6.81K

0603

3

2

R551

6.81K

0603

R552

6.81K

0603

5

6

R561

6.81K

0603

R557

100.0

0402

U50

1

AD8652ARZ

SOIC\_N8

R553

4.99K

0603

R554

100.0

0402

R556

100.0

0402

U50

7

AD8652ARZ

SOIC\_N8

R550

4.99K

0603

R555

100.0

0402

CT115

22UF

ELEC\_4MM

R547

100.0

0402

CT114

22UF

ELEC\_4MM

CT116

22UF

ELEC\_4MM

R558

100.0

0402

CT117

22UF

ELEC\_4MM

R567

49.9K

0603

R559

49.9K

0603

R560

49.9K

0603

R540

49.9K

0603

CT112

22UF

ELEC\_4MM

OUT21P

R563

100K

0402

OUT21N

OUT22P

CT113

22UF

ELEC\_4MM

R564

100K

0402

OUT22N

C

OUT11\_SE\_L

OUT11\_SE\_R

C

Top Left (White)

J6

CON\_RCA\_6B

9

7

Top Right (Red)

J6

CON\_RCA\_6B

10

8

5V

C285

0.1UF

0402

Title

Size

C

Date

5V

C284

0.1UF

C283

0.1UF

0402

0402

ANALOG

D

OUT11

AD1939C\_VREF

C288

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT11 VIA AD1939C

Board No.

A0223-2008

6-9-2009\_15:31

Sheet

5V

D

22

of Rev

0.1

24

1

2

3

4

1

2

3

4

DAC23P

DAC23N

DAC24P

DAC24N

A

A

R608

2.43K

0402

R609

2.43K

0402

R578

2.43K

0402

R579

2.43K

0402

R607

2.67K

0402

R611

2.67K

0402

R602

2.67K

0402

R600

2.67K

0402

C304

620PF

0402

C294

620PF

0402

5

6

2

3

C295

620PF

0402

C300

620PF

0402

5

6

2

3

C306

680PF

0402

U51

7

AD8652ARZ

SOIC\_N8

U51

1

AD8652ARZ

SOIC\_N8

C307

680PF

0402

C302

680PF

0402

U52

7

AD8652ARZ

SOIC\_N8

U52

1

AD8652ARZ

SOIC\_N8

C301

680PF

0402

R606

750.0

0402

R605

4.99K

0603

C305

22UF

ELEC\_5MM

R581

4.99K

0603

R577

750.0

0402

R610

750.0

0402

R582

4.99K

0603

C296

22UF

ELEC\_5MM

R598

4.99K

0603

R580

750.0

0402

AD1939C\_VREF

B

R584

4.99K

0603

AD1939C\_VREF

R585

4.99K

0603

B

R604

6.81K

0603

3

2

R587

6.81K

0603

R588

6.81K

0603

5

6

R597

6.81K

0603

R593

100.0

0402

U53

1

AD8652ARZ

SOIC\_N8

R589

4.99K

0603

R590

100.0

0402

R592

100.0

0402

U53

7

AD8652ARZ

SOIC\_N8

R586

4.99K

0603

R591

100.0

0402

CT121

22UF

ELEC\_4MM

R583

100.0

0402

CT120

22UF

ELEC\_4MM

CT122

22UF

ELEC\_4MM

R594

100.0

0402

CT123

22UF

ELEC\_4MM

R603

49.9K

0603

R595

49.9K

0603

R596

49.9K

0603

R576

49.9K

0603

CT118

22UF

ELEC\_4MM

CT119

22UF

ELEC\_4MM

OUT23P

R599

100K

0402

OUT23N

OUT24P

R601

100K

0402

OUT24N

OUT12\_SE\_L

OUT12\_SE\_R

C

C

Top Left (White)

J7

CON\_RCA\_6B

9

7

Top Right (Red)

J7

CON\_RCA\_6B

10

8

5V

C299

0.1UF

0402

Title

Size

C

Date

5V

C298

0.1UF

C297

0.1UF

0402

0402

ANALOG

D

OUT12

AD1939C\_VREF

C303

0.1UF

0402

20 Cotton Road

Nashua, NH 03063

DEVICES

PH: 1-800-ANALOGD

SHARC AUDIO EZ-EXTENDER

OUT12 VIA AD1939C

Board No.

A0223-2008

6-9-2009\_15:31

Sheet

5V

D

23

of Rev

0.1

24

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

A

B

## DB25 Female Connectors for Conversion to XLR Connectors

<!-- image -->

<!-- image -->

B

C

<!-- image -->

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

SHARC AUDIO EZ-EXTENDER

DIFFERENTIAL AUDIO - DB25 IN/OUT

Board No.

A0223-2008

6-9-2009\_15:31

Sheet

24

of

D

Rev

0.1

24

1

2

3

4

## I INDEX

## A

```
AD1939 codec ADC10 circuit, 2-12 ADC11 circuit, 2-13 ADC12 circuit, 2-13 ADC1 circuit, 2-6 ADC2 circuit, 2-7 ADC3 circuit, 2-7 ADC4 circuit, 2-8 ADC5 circuit, 2-9 ADC6 circuit, 2-9 ADC7 circuit, 2-10 ADC8 circuit, 2-11 ADC9 circuit, 2-11 architecture, of this EZ-Extender, 2-2 audio interface, 1-4 left select switch (SW11), 2-9 left select switch (SW13), 2-10 left select switch (SW15), 2-11 left select switch (SW17), 2-13 left select switch (SW7), 2-6 left select switch (SW9), 2-7 loopback switches (SW1-6), 2-6 RCA connectors (J2-7), 2-18 right select switch (SW10), 2-8 right select switch (SW12), 2-9 right select switch (SW14), 2-11 right select switch (SW16), 2-12 right select switch (SW18), 2-13 right select switch (SW8), 2-7
```

```
B bill of materials, A-1 board schematic (SHARC Audio EZ-Extender), B-1 C configuration, of SHARC Audio EZ-Extender, 1-4 connectors diagram of locations, 2-17 J1 (expansion interface II), 2-18 J2-7 (RCA audio), 2-18 P1-5 (differential in/out), 2-19 contents, of this Audio EZ-Extender package, 1-2 D DB25 connectors (P1-5), 2-6, 2-7, 2-8, 2-9, 2-10, 2-11, 2-12, 2-13, 2-19 default configuration, of this SHARC Audio EZ-Extender, 1-2 E example programs, 1-6 expansion interface II connector (J1), 2-18
```

## Index

| L LED1 (power), 2-16 M memory config switch (SW19), 2-14 P package contents, 1-2 | SW20 (soft reset enable) switch, 2-15 SW7 (audio left select) switch, 2-6 SW8 (audio right select) switch, 2-7 SW9 (audio left select) switch, 2-7 switches, diagram of locations, 2-5 system architecture, of this EZ-Extender, 2-2 |
| - | - |
| power LED (LED1), 2-16 | T |
| R | technical support, xiii |
| RCA audio connectors (J2-7), 2-18 |  |
| cables, 1-2 |  |
| schematic, of SHARCAudioEZ-Extender, B-1 |  |
| serial port block diagram, 2-3 setup, of SHARCAudioEZ-Extender, |  |
| 1-2, 1-4 |  |
| soft reset enable switch (SW20), 2-15 |  |
| SW10 (audio right select) switch, 2-8 |  |
| SW11 (audio left select) switch, 2-9 |  |
| SW12 (audio right select) switch, 2-9 |  |
| SW13 (audio left select) switch, 2-10 |  |
| SW14 (audio right select) switch, 2-11 |  |
| SW15 (audio left select) switch, 2-11 |  |
| SW16 (audio right select) switch, |  |
| SW18 (audio right select) switch, |  |
| SW19 (memory config) switch, 2-14 |  |
| 2-13 |  |
| SW17 (audio left select) switch, 2-13 |  |
| 2-12 |  |
| SW1-6 (audio loopback) switches, 2-6 |  |