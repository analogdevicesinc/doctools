<!-- lastmod 2025-11-17 -->
Analog Devices, Inc. One Analog Way Wilmington, MA 01887

## ADAA245X-EV-A1CA Manual

Revision 2.0, March 2025 Part Number ADAA245X-EV-A1CA

<!-- image -->

## Copyright Information

© 2025 Analog Devices, Inc., ALL RIGHTS RESERVED. This document may not be reproduced in any form without prior, express written consent from Analog Devices, Inc.

## Disclaimer

Analog Devices, Inc. reserves the right to change this product without prior notice. Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use; nor for any infringement of patents or other rights of third parties which may result from its use. No license is granted by implication or otherwise under the patent rights of Analog Devices, Inc.

## Trademark and Service Mark Notice

All other brand and product names are trademarks or service marks of their respective owners.

## Regulatory Compliance

The ADAA245X-EV-A1CA evaluation board is designed to be used solely in a laboratory environment. The board is not intended for use as a consumer-end product or as a portion of a consumer-end product. The board is an open system design, which does not include a shielded enclosure and, therefore, may cause interference to other electrical devices in close proximity. This board should not be used in or near any medical equipment or RF devices.

The ADAA245X-EV-A1CA evaluation board contains ESD (electrostatic discharge) sensitive devices. Electrostatic charges readily accumulate on the human body and equipment and can discharge without detection. Permanent damage may occur on devices subjected to high-energy discharges. Proper ESD precautions are recommended to avoid performance degradation or loss of functionality. Store unused boards in the protective shipping package.

<!-- image -->

## Contents

| Preface |
| - |
| Purpose of This Manual.................................................................................................................................1-2 |
| Manual Contents...........................................................................................................................................1-2 |
| Technical Support..........................................................................................................................................1-2 |
| Supported Integrated Circuit .........................................................................................................................1-3 |
| Supported Tools.............................................................................................................................................1-3 |
| Product Information......................................................................................................................................1-3 |
| Analog Devices Website..............................................................................................................................1-3 |
| EngineerZone.............................................................................................................................................1-3 |
| Using the Board |
| Product Overview..........................................................................................................................................2-1 |
| Package Contents...........................................................................................................................................2-1 |
| Default Configuration ...................................................................................................................................2-1 |
| Reference Design Information .......................................................................................................................2-2 |
| 24AA512T - 512K I 2 C Serial EEPROM .......................................................................................................2-2 |
| ADAA2457 - Automotive Audio Bus (A 2 B 2.0) Transceiver ..........................................................................2-2 |
| ADM6315 - Open-Drain Microprocessor Supervisory Circuit ......................................................................2-3 |
| MAX20075D - 36V, 600mA/1.2A Mini Buck Converter with 3.5µA IQ ......................................................2-3 |
| Hardware Reference |
| Switches.........................................................................................................................................................3-1 |
| Reset Pushbutton ( S1 ) ..............................................................................................................................3-1 |
| 2 |
| A B Connectors ( P1, P2 ) .......................................................................................................................3-3 |
| A 2 B Breakout Header 1 ( P3 ).....................................................................................................................3-3 |
| A 2 B Breakout Header 2 ( P4 ).....................................................................................................................3-3 |

| A 2 B MINI ( P5 ).........................................................................................................................................3-4 |
| - |
| Barrel-Jack Input ( P6 ) ...............................................................................................................................3-5 |
| SigmaStudio+( P8 ) .....................................................................................................................................3-5 |
| Jumpers .........................................................................................................................................................3-5 |
| Wakeup Select ( JP1 ).................................................................................................................................3-6 |
| SIO6 LED Enable ( JP2 )...........................................................................................................................3-6 |
| SIO7 LED Enable ( JP3 )...........................................................................................................................3-7 |
| Clock Source Select ( JP5 ) .........................................................................................................................3-7 |
| Mode Select Pins ( JP6, JP7, and JP8 )............................................................................................3-7 |
| OA-SPI Select ( JP9, JP10, and JP11 ) ...........................................................................................3-8 |
| Local VDDIO Voltage Select ( JP12 ) ........................................................................................................3-9 |
| VDDIO Source Select ( JP13 )...................................................................................................................3-9 |
| Local VDDIO Wakeup Source ( JP14 )......................................................................................................3-9 |
| LEDs .............................................................................................................................................................3-9 |
| SIO6 LED ( DS1 ) ....................................................................................................................................3-10 |
| SIO7 LED ( DS2 ) ....................................................................................................................................3-10 |
| VDDIO Power Status LED Indicator ( DS3 ) ...........................................................................................3-10 |
| Reset LED ( DS4 ).....................................................................................................................................3-10 |
| USBi LED ( DS7 ).....................................................................................................................................3-11 |

## 1   Preface

Thank you for purchasing the Analog Devices, Inc. ADAA245X-EV-A1CA evaluation board.

The ADAA245X-EV-A1CA is an validation/evaluation board to evaluate various peripherals of ADAA2457 A 2 B (Automotive Audio Bus) transceiver. Refer to datasheet/manual to get more details about ADAA2457. The ADAA245X-EV-A1CA can be configured as a Main Node or a Local Powered Sub (LPS) node. These evaluation boards are intended to be used with the SigmaStudio+ ®  graphical development tool.

Block Diagram of Evaluation Board:

<!-- image -->

Along with its graphical DSP signal flow development, SigmaStudio+ also includes other features to speed up the design cycle from product concept to release. SigmaStudio+ includes tools for intuitively setting control registers, calculating tables of filter coefficients, visualizing filter magnitude and phase responses, generating C header files, and sequencing a series of controls to ease your transition from SigmaStudio+ to system implementation on your microcontroller.

## Purpose of This Manual

This manual provides instructions for installing the product hardware (board). This manual describes the operation and configuration of board components and provides guidelines for running code on the board.

## Manual Contents

The manual consists of:

- Using the board

Provides basic board information.

- Hardware Reference

Provides information about the hardware aspects of the board.

- Bill of Materials

A companion file in PDF format that lists all of the components used on the board is available on the website at https://my.analog.com/en/myanalog/a2b/a2b-technology.html.

- Schematic

A companion file in PDF format documenting all of the circuits used on the board is available on the website at https://my.analog.com/en/myanalog/a2b/a2b-technology.html.

## Technical Support

You can reach Analog Devices technical support in one of the following ways:

- Post your questions in the A 2 B support community at EngineerZone ® :

[http://ez.analog.com/a2b/](https://ez.analog.com/a2b/)

- Submit your questions to technical support directly at:

[http://www.analog.com/support](http://www.analog.com/support)

- E-mail your questions about A 2 B transceiver applications to:

[A2B.auto.support@analog.com](mailto:processor.tools.support@analog.com)

- For SigmaStudio+ support send your email to:

[ssplus\_support@analog.com](mailto:processor.tools.support@analog.com)

- Contact your Analog Devices sales office or authorized distributor. Locate one at:

[http://www.analog.com/adi-sales](http://www.analog.com/adi-sales)

## Supported Integrated Circuit

This evaluation system supports the Analog Devices ADAA2457 IC.

## Supported Tools

Information about SigmaStudio+ and the A 2 B software plug-in for the ADAA245X-EV-A1CA evaluation board is available at: www.analog.com/SigmaStudio+.

## Product Information

Information about the ADAA2457 product family is available at: www.analog.com/A2B

## Analog Devices Website

The Analog Devices website, http://www.analog.com, provides information about a broad range of products - analog integrated circuits, amplifiers, converters, transceivers, and digital signal processors.

Also note, MyAnalog.com is a free feature of the Analog Devices website that allows customization of a web page to display only the latest information about products you are interested in. You can choose to receive weekly e-mail notifications containing updates to the web pages that meet your interests, including documentation errata against all manuals. MyAnalog.com provides access to books, application notes, data sheets, code examples, and more.

Visit MyAnalog.com to sign up. If you are a registered user, just log on. Your user name is your e-mail address.

## EngineerZone

EngineerZone is a technical support forum from Analog Devices, Inc. It allows you direct access to ADI technical support engineers. You can search FAQs and technical information to get quick answers to your embedded processing and DSP design questions.

Use EngineerZone to connect with other DSP developers who face similar design challenges. You can also use this open forum to share knowledge and collaborate with the ADI support team and your peers. Visit http:// ez.analog.com to sign up.

## 2   Using the Board

This chapter provides information on the major components and peripherals on the board, along with instructions for installing and setting up the emulation software.

## Product Overview

The board features:

- Analog Devices ADAA2457 - Automotive Audio Bus (A 2 B 2.0) Transceiver
- Analog Devices MAX20075D - 36V, 600mA/1.2A Mini Buck Converter with 3.5µA IQ
- Analog Devices ADM6315 - Open-Drain Microprocessor Supervisory Circuit
- Microchip 24AA512T - 512K I 2 C Serial EEPROM

## Package Contents

Your ADAA245X-EV-A1CA package contains the following items.

- ADAA245X-EV-A1CA board
- EVAL-A2B-USBI
- Mini50 0.5M cable
- A2B Software - Online Request Document
- 12V Barrel-Jack Power Supply

Contact the vendor where you purchased your ADAA245X-EV-A1CA evaluation board or contact Analog Devices, Inc. if any item is missing.

## Default Configuration

The Default Hardware Setup figure shows the default settings for jumpers and switches and the location of the jumpers, switches, connectors, and LEDs. Confirm that your board is in the default configuration before using the board.

Figure 2-1: Default Hardware Setup

<!-- image -->

## Reference Design Information

A reference design info package is available for download on the Analog Devices Web site. The package provides information on the schematic design, layout, fabrication, and assembly of the board.

The information can be found at:

[https://my.analog.com/en/myanalog/a2b/a2b-technology.html](https://my.analog.com/en/myanalog/a2b/a2b-technology.html)

## 24AA512T - 512K I 2 C Serial EEPROM

The Microchip Technology Inc. 24AA512 is a 512Kb (64K x 8) Serial Electrically Erasable PROM (EEPROM), capable of operation across a broad voltage range (1.7V to 5.5V). It has been developed for advanced, low-power applications such as personal communications and data acquisition. This device also has a page write capability of up to 128 bytes of data. This device is capable of both random and sequential reads up to the 512K boundary. Functional address lines allow up to eight devices on the same bus, for up to 4 Mbit address space. This device is available in the standard 8-pin plastic DIP , SOIJ and DFN packages.

## ADAA2457 - Automotive Audio Bus (A 2 B 2.0) Transceiver

Automotive Audio Bus (A 2 B® 2.0) devices are the next generation of transceivers (ADAA245x) that quadruple the available bus bandwidth relative to existing A 2 B 1.0 devices making them particularly well suited for high definition (HD) audio transport in ECU connectivity applications. A2B 2.0 devices are not compatible with A 2 B 1.0 line coding but ADAA245x devices are compatible with existing A 2 B 1.0 cabling and connector infrastructure.

A 2 B provides a multichannel, multistream digital audio link over distances of up to 15 m between nodes. It embeds bidirectional synchronous pulse code modulation (PCM) data (for example, digital audio from I2S/TDM interface), clock, and synchronization signals, as well as asynchronous data (for example, Ethernet packets) onto a single differential wire pair. A 2 B supports a direct point to point or line connection and allows multiple, daisy-chained nodes at different locations to contribute and/or use time division multiplexed channel content.

A 2 B is a single main node, multiple subordinate node system where the transceiver at the host controller is part of the main node. The main node generates clock, synchronization, and framing for all subordinate nodes. The main A 2 B transceiver is programmable over a control bus (I2C or SPI) for configuration and read back. An extension of this control bus is embedded in the A 2 B data stream, which grants direct access to registers and status information on subordinate transceivers, as well as I2C to I2C, SPI to SPI, SPI to I2C and GPIO to GPIO communication over distance.

The transceiver can connect directly to general-purpose digital signal processors (DSPs) or microprocessors, fieldprogrammable gate arrays (FPGAs), application specific integrated circuits (ASICs), microphones, accelerometers, analog-to-digital converters (ADCs), digital-to-analog converters (DACs), and codecs through a multichannel I2S/TDM interface. It also provides a pulse density modulation (PDM) interface for direct connection of up to four PDM digital microphones. The transceiver's pulse width modulated (PWM) outputs can control LED drivers or voltage regulators. GPIO status and control is directly conveyed between nodes.

## ADM6315 - Open-Drain Microprocessor Supervisory Circuit

The ADM6315 is a reliable voltage-monitoring device that is suitable for use in most voltage-monitoring applications.

The ADM6315 is designed to monitor as little as a 1.8% degradation of a power supply voltage. The ADM6315 can monitor all voltages (at 100 mV increments) from 2.5 V to 5 V.

Included in this circuit is a debounced manual reset input. RESET can be activated using an ordinary switch (pulling MR low), a low input from another digital device, or a degradation of the supply voltage.

The manual reset function is very useful, especially if the circuit in which the ADM6315 is operating enters into a state that can be detected only by the user. Allowing the user to reset a system manually can reduce the damage or danger that could otherwise be caused by an out-of-control or locked-up system.

## MAX20075D - 36V, 600mA/1.2A Mini Buck Converter with 3.5µA IQ

The MAX20075D/MAX20076D/MAX25276D are small, synchronous buck converters with integrated high-side and low-side switches. The MAX20076D/MAX25276D are designed to deliver up to 1.2A and the MAX20075D up to 0.6A, with 3.5V to 36V input voltages, while using only 3.5µA quiescent current at no load. The devices provide an accurate output voltage of ±2% within the normal operation input range of 6V to 18V. With 20ns minimum on time capability, the converter is capable of large input-to output conversion ratios. Voltage quality can be monitored by observing the PGOOD signal. The devices can operate in dropout by running at 99% duty cycle, making them ideal for automotive and industrial applications. The devices offer two fixed output voltages of 5V and 3.3V. In addition, the devices can be configured for 1V to 10V output voltages using an external resistor-divider. Frequency is internally fixed at 2.1MHz, which allows for small external components and reduced output ripple, and guarantees no AM interference. The devices automatically enter skip mode at light loads with ultra-low quiescent current of 3.5µA at no load. The devices offer pin-enabled spread-spectrum frequency modulation designed to minimize EMI-radiated emissions due to the modulation frequency. The MAX20075D/MAX20076D/ MAX25276D are available in small (3mm x 3mm) 12-pin TDFN and side-wettable TDFN packages with an exposed pad, and use very few external components.

## 3   Hardware Reference

This chapter describes the hardware design of the ADAA245X-EV-A1CA evaluation board.

## Switches

Figure 3-1: Switch Locations

<!-- image -->

## Reset Pushbutton ( S1 )

The Reset Pushbutton is used to reset the A 2 B transceiver. The Reset LED ( DS4 ) is used to indicate when the board is in reset.

## Connectors

This section describes connector functionality and provides information about mating connectors. The connector locations are shown in the Connector Locations figure.

Figure 3-2: Connector Locations TOP

<!-- image -->

Figure 3-3: Connector Locations BOTTOM

<!-- image -->

## A 2 B Connectors ( P1, P2 )

P1, P2 are used to connect upstream towards a main node, or downstream towards a sub node in the A 2 B chain. These connectors allow the ADAA2457 on the ADAA245X-EV-A1CA board to communicate to other A 2 B devices on the bus.

<!-- image -->

| Part Description | Manufacturer | Part Number |
| - | - | - |
| Mini50 | Molex | 34912-8020 |
| Mating Cable | Mating Cable | Mating Cable |
| A 2 B Cable | A 2 B Cable | A 2 B Cable |

## A 2 B Breakout Header 1 ( P3 )

The A 2 B Breakout Header is a 0.1" header that used for probing purposes or connecting the ADAA245X-EV-A1CA to other boards. This connector breaks out the signals for TDM/I2S pins from the ADAA2457. Refer to the schematic for the connector's pinout.

## A 2 B Breakout Header 2 ( P4 )

The A 2 B Breakout Header is a 0.1" header that used for probing purposes or connecting the ADAA245X-EV-A1CA to other boards. Refer to the schematic for the connector's pinout.

## A 2 B MINI ( P5 )

The A2B Interface is a high speed connection that allows for interfacing with some other boards such as the ADAA24XX-EV-B2BX. This connector brings out the signals for I 2 S, I 2 C, SPI, GPIO, 1.8v power, 3.3v power, and an optional +12v input for the ADAA245X-EV-A1CA . The following table contains the pinout for the A 2 B MINI Connector:

| Signal | Pin | Pin | Signal | Signal | Pin | Pin | Signal |
| - | - | - | - | - | - | - | - |
| GND | 1 | 2 | GND | NC | 51 | 52 | NC |
| BCLK0 | 3 | 4 | BCLK1 | GND | 53 | 54 | GND |
| GND | 5 | 6 | GND | RESET* | 55 | 56 | NC |
| SYNC0 | 7 | 8 | SYNC1 | GND | 57 | 58 | GND |
| GND | 9 | 10 | GND | IRQ0 | 59 | 60 | NC |
| SIO0 | 11 | 12 | CLKOUT | GND | 61 | 62 | GND |
| GND | 13 | 14 | GND | CITO0 | 63 | 64 | CITO1 |
| SIO1 | 15 | 16 | CLKIN | GND | 65 | 66 | GND |
| GND | 17 | 18 | GND | COTI0 | 67 | 68 | COTI1 |
| SIO2 | 19 | 20 | MDO/IRQE | GND | 69 | 70 | GND |
| GND | 21 | 22 | GND | SCLK0 | 71 | 72 | SCLK1 |
| SIO3 | 23 | 24 | MD1/TS6 | GND | 73 | 74 | GND |
| GND | 25 | 26 | GND | TS0* | 75 | 76 | TS6 |
| SIO4 | 27 | 28 | MD2/TS7 | GND | 77 | 78 | GND |
| GND | 29 | 30 | GND | IRQE | 79 | 80 | TS7 |
| SIO5 | 31 | 32 | WAKEUP | GND | 81 | 82 | GND |
| GND | 33 | 34 | GND | SDA | 83 | 84 | VDDIO |
| SIO6 | 35 | 36 | ADC0 | GND | 85 | 86 | NC |
| GND | 37 | 38 | GND | SCL | 87 | 88 | NC |
| SIO7 | 39 | 40 | ADC1 | GND | 89 | 90 | GND |
| GND | 41 | 42 | GND | GND | 91 | 92 | GND |
| NC | 43 | 44 | NC | GND | 93 | 94 | GND |
| GND | 45 | 46 | GND | NC | 95 | 96 | +12V |
| NC | 47 | 48 | NC | NC | 97 | 98 | +12V |
| GND | 49 | 50 | GND | NC | 99 | 100 | +12V |

## Barrel-Jack Input ( P6 )

This connector is used to power the board with a provided 12V power supply. Power is required when the board is operating in both Main and Local-Powered Sub modes. Alternatively the ADAA245X-EV-A1CA can receive power from the Wire-to-Board connector () or from the board interfaced using the A2B MINI Connector ( P5 ).

| Part Description | Manufacturer | Part Number |
| - | - | - |
| 2.1 mmpower jack | CUI | PJ-102AH |
| Mating Cable | Mating Cable | Mating Cable |
| 12.0VDC@1.6A power supply | CUI | SMI18-12-V-P5R |

## SigmaStudio+( P8 )

This connector interfaces with SigmaStudio+ through the EVAL-A2B-USBI board. The pinout can be found in the schematic.

## Jumpers

This section describes functionality of the configuration jumpers. The Jumper Locations figure shows the jumper locations.

Figure 3-4: Jumper Locations

<!-- image -->

## Wakeup Select ( JP1 )

The Wakeup Select Jumper allows the user to select if the ADAA245X-EV-A1CA Board (and potentially any boards interfacing through P5 ) will wake upon A2B bus activity. The user has the choice of either enabling or disabling the Wakeup feature.

| Pins | Function |
| - | - |
| 1-2 | Disabled (Default) |
| 2-3 | Enabled |

## SIO6 LED Enable ( JP2 )

The SIO6 LED Enable Jumper allows the user to Enable/Disable the ability for SIO6 pin of ADAA245x to control a LED ( DS1 ).

| Pins | Function |
| - | - |
| 1-2 | Enabled (Default) |
| Not Populated | Disabled |

## SIO7 LED Enable ( JP3 )

The SIO7 LED Enable Jumper allows the user to Enable/Disable the ability for SIO7 pin of ADAA245x to control a LED ( DS2 ).

| Pins | Function |
| - | - |
| 1-2 | Enabled (Default) |
| Not Populated | Disabled |

## Clock Source Select ( JP5 )

The Clock Source Select Jumper allows the user to select how the clock source for the ADAA245x. The user can select between the on board 24.576MHz Oscillator or source the clock from the A2B MINI Connector interface.

| Pins | Function |
| - | - |
| 1-2 | A2B MINI Connector (Default) |
| 2-3 | Local Oscillator |

## Mode Select Pins ( JP6, JP7, and JP8 )

The Mode Select Pin Jumpers allows the user to select how the Mode of Operation for the ADAA245x. The user can select between tying the pin to HIGH or LOW via the jumpers. By not populating the jumper the pin is left floating. Mode ID 0 is the default setting for the board.

| Mode ID | Mode Pins | Mode Pins | Mode Pins | Function Options | Function Options | Function Options |
| - | - | - | - | - | - | - |
| Mode ID | JP6 MDO | JP7 MD1 | JP8 MD2 | Transceiver Mode ADR2:ADR1 |  | CLKOUT |
| 0 | LOW | LOW | LOW | Main Node | [00] | Disabled |
| 1 | LOW | LOW | FLOAT | Main Node | [01] | Disabled |
| 2 | LOW | LOW | HIGH | Main Node | [10] | Disabled |
| 3 | LOW | FLOAT | LOW | Main Node | [11] | Disabled |
| 5 | LOW | FLOAT | HIGH | Main Node | [11] | CLKIN |
| 6 | LOW | HIGH | LOW | Main Node | [00] | CLKIN |
| 7 | LOW | HIGH | FLOAT | Main Node | [0 1] | CLKIN |
| 8 | LOW | HIGH | HIGH | Main Node | [10] | CLKIN |
| 9 | FLOAT | LOW | LOW | Subordinate Node | [00] | Disabled |
| 10 | FLOAT | LOW | FLOAT | Subordinate Node | [0 1] | Disabled |
| 11 | FLOAT | LOW | HIGH | Subordinate Node | [10] | Disabled |
| 12 | FLOAT | FLOAT | LOW | Subordinate Node | [11] | 24.576 MHz |
| 13 | FLOAT | FLOAT | FLOAT | Subordinate Node | [11] | Disabled |
| 14 | FLOAT | FLOAT | HIGH | Subordinate Node | [11] | 12.288 MHz |
| 15 | FLOAT | HIGH | LOW | Subordinate Node | [00] | Disabled |
| 16 | FLOAT | HIGH | FLOAT | Subordinate Node | [0 1] | Disabled |
| 17 | FLOAT | HIGH | HIGH | Subordinate Node | [10] | Disabled |
| 18 | HIGH | LOW | LOW | Subordinate Node | [00] | 24.576 MHz |
| 19 | HIGH | LOW | FLOAT | Subordinate Node | [0 1] | 24.576 MHz |
| 20 | HIGH | LOW | HIGH | Subordinate Node | [10] | 24.576 MHz |
| 21 | HIGH | FLOAT | LOW | Subordinate Node | [00] | 12.288 MHz |
| 22 | HIGH | FLOAT | FLOAT | Subordinate Node | [0 1] | 12.288 MHz |
| 23 | HIGH | FLOAT | HIGH | Subordinate Node | [10] | 12.288 MHz |
| 24 | HIGH | HIGH | LOW | Subordinate Node | [00] | CLKIN |
| 25 | HIGH | HIGH | FLOAT | Subordinate Node | [0 1] | CLKIN |
| 26 | HIGH | HIGH | HIGH | Subordinate Node | [10] | CLKIN |

## OA-SPI Select ( JP9, JP10, and JP11 )

The OA-SPI Select Jumper allows the user to select between using the SIO0, SIO1, and SIO2 pins of the with their default Audio function (I2S/TDM) or their alternate OA\_SPI function.

| Pins | Function |
| - | - |
| 1-2 | Audio Routing (Default) |
| 2-3 | OA-SPI Mode |

## Local VDDIO Voltage Select ( JP12 )

The Local VDDIO Voltage Select Jumper allows the user to choose the output voltage of the Local VDDIO Regulator.

| Pins | Function |
| - | - |
| 1-2 | 3.3V (Default) |
| Not Populated | 1.8V |

## VDDIO Source Select ( JP13 )

The VDDIO Source Select Jumper allows the user to select the VDDIO voltage Source for the ADAA245X-EVA1CA Board. The user can choose between the local MAX20075D Regulator, or choose to use the A2B MINI Connector ( P5 ) Interface (Pin 84) as the source . If choosing not to source VDDIO from the A2B MINI Connector ( P5 ) Interface, care should be taken to ensure that VDDIO is chosen with respect to any boards the ADAA245XEV-A1CA may interface with.

| Pins | Function |
| - | - |
| 1-2 | Local Regulator (Default) |
| 2-3 | Local 3.3V Regulator |

## Local VDDIO Wakeup Source ( JP14 )

The Local VDDIO Wakeup Source Jumper allows the user to choose how the Local VDDIO Regulator is Enabled/ Activated. The user can choose have the Local VDDIO regulator Enabled/Activated via the 12V Input (Barrel-Jack Connector ) or Enabled/Activated via the WAKEUP signal from

| Pins | Function |
| - | - |
| 1-2 | 3.3V (Default) |
| Not Populated | 1.8V |

## LEDs

This section describes the on-board LEDs. The LED Locations figure shows the LED locations.

Figure 3-5: LED Locations

<!-- image -->

## SIO6 LED ( DS1 )

When enabled via SIO6 LED Enable ( JP2 ), the SIO6 LED can be controlled by the ADAA245x's SIO6 pin.

## SIO7 LED ( DS2 )

When enabled via SIO7 LED Enable ( JP3 ), the SIO7 LED can be controlled by the ADAA245x's SIO7 pin.

## VDDIO Power Status LED Indicator ( DS3 )

LED indication for Local VDDIO Regulator.

DS3 : +1.8V/+3.3V

## Reset LED ( DS4 )

When ON, it indicates that the board is in reset. A master reset is asserted by pressing S1, which activates the LED. The LED can also come on if activated via a HW\_RESET or USB\_RESET. For more information, see Reset Pushbutton (SW1). The LED can also come on if a reset is asserted by any board interfacing through the A2B MINI Connector (P5).

## USBi LED ( DS7 )

The USBi LED indicates that USBi or Aardvark is connected and on.