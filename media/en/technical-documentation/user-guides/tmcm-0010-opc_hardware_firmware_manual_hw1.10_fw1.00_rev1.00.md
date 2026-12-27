<!-- lastmod 2025-09-05 -->
## TMCM-0010-OPC Hardware/Firmware Manual

TMCM-0010-OPC is a simple over-voltage protection module that helps to limit a voltage rail at a configurable maximum level. The voltage is limited by switching a resistive load (brake resistor) connected to the module. The module can be configured via USB using Trinamic's TMCL-IDE.

Hardware Version V1.10 | Document Revision V1.00 · 2021-Feb-03

<!-- image -->

## Applications

- Test setups
- Lab testing

## Simplified Block Diagram

<!-- image -->

©2021 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

- Voltage Limitation

## Features

- Configurable overvoltage protection
- Supply Voltage 9V..48V
- USB configuration interface
- On-boardconfiguration EEPROMto save default settings · Heat-sink mountable
- Drive circuit protection

## Contents

| 2 | Order Codes | Order Codes | 3 |
| - | - | - | - |
| 3 | Mechanical Information | Mechanical Information | 3 |
| 4 | Connectors and LEDs Power . . . . . | Connectors and LEDs Power . . . . . | 4 |
|  | 4.1 4.2 | and Supply Connector Brake Resistor Connector . . | 4 |
|  | 4.3 | . . . . . . . . | 4 |
|  | USB | Trigger Output Header . . . . . . . . . | 4 |
|  | 4.4 4.5 | Connection . . . . . . . . . . LEDs . . . . | 5 |
|  | Status | . . . . . . . . . . . | 5 |
| 5 | Functional Description 5.1 | Functional Description 5.1 | 6 6 |
|  | Parameters 5.2 . | . |  |
|  | Software Functions and Binary Command Format . . . . | . . | 6 |
|  | 5.2.1 | . . . . |  |
| 5.3 |  | Checksum Calculation Format . . . . . . . . . . . . . . | 7 7 |
| 5.4 | Reply 5.3.1 Status Codes | Reply 5.3.1 Status Codes | 8 |
| 5.5 | . . . . . . . TMCL Command Overview . . . . | . . . . . . . TMCL Command Overview . . . . |  |
|  | . . . . . . . . . . Detailed TMCL Command Descriptions . . | . . . . . . . . . . Detailed TMCL Command Descriptions . . | 9 9 |
|  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . |  |
|  | 5.5.1 5.5.2 | SAP (Set Axis Parameter) | 10 11 |
|  |  | GAP (Get Axis Parameter) . |  |
|  | 5.5.3 5.5.4 | . STAP (Store Axis Parameter) RSAP (Restore Axis Parameter) | 12 13 |
|  | . . . . . . . | . | 14 |
|  | 5.6 Axis Parameters . . . . . Typical Application | . . . | 14 |
|  | 5.7 Wiring . . . . | 5.7 Wiring . . . . | 16 |
| 6 | Operational Ratings and Characteristics 6.1 Absolute Maximum Ratings . . . . . . . | Operational Ratings and Characteristics 6.1 Absolute Maximum Ratings . . . . . . . | 16 |
|  | Electrical Characteristics | Electrical Characteristics |  |
|  | . 6.2 (Ambient Temperature 6.3 Other Requirements . . . . . . . . . . . . | . 6.2 (Ambient Temperature 6.3 Other Requirements . . . . . . . . . . . . | 16 16 |
| 7 | Figures Index | Figures Index | 17 |
| 8 |  |  | 18 |
|  | Tables Index | Tables Index |  |
| 9 | Supplemental Directives | . | 19 19 |
|  | 9.1 Producer Information . . . . . . . . 9.2 Copyright . . . . . . . . . . . . . . . . Symbols | . | 19 |
|  |  |  | 19 |
|  | 9.3 | Trademark Designations and . . . . . . . . . . . . . |  |
|  | 9.4 Target User 9.5 | . . | 19 19 |
|  | Disclaimer: Life Support Systems 9.6 . . | . . . |  |
|  | Disclaimer: Intended Use . 9.7 Collateral Documents & Tools | . . . . . . | 19 20 |
|  | . . . | . . . |  |
| 10 | . . . . . | . . . . . | 21 21 |
|  | Revision History 10.1 Hardware Revision . 10.2 Firmware Revision . | . . . . . . . . . . | 21 |
|  | 10.3 Document Revision . | . . . . . . . . . . |  |
|  |  |  | 21 |

3

<!-- image -->

1

Features

## 1 Features

- Supply Voltage +9V to +48V DC

TMCM-0010-OPC is a simple over-voltage protection module that helps to limit a voltage rail at a configurable maximum level. The voltage is limited by switching a resistive load (brake resistor) connected to the module. The module can be configured via USB using Trinamic's TMCL-IDE.

- Supply rail monitoring with external brake resistor
- Trigger output as feedback to control system
- Active limitation of supply rail to a configured maximum value
- USB interface for configuration and firmware updates via bootloader

## 2 Order Codes

- TMCL-based protocol for online configuration and permanent parameter settings

Order Code Description

Table 1: Order codes

| TMCM-0010-OPC | Over-voltage protection module, supply input, external brake re- sistor connector, USB configuration interface | 45x39x9 (mm) |
| - | - | - |

## 3 Mechanical Information

The size of TMCM-0010-OPC is approximately 45mm x 39mm. There are 4 mounting holes for M3 screws for mounting the TMCM-0010-OPC to a carrier board or heat sink (highlighted in green). The maximum component height is 9mm.

Figure 1: TMCM-0010-OPC top view mechanical dimensions

<!-- image -->

Size (LxWxH)

<!-- image -->

## 4 Connectors and LEDs

Figure 2: TMCM-0010-OPC connectors

<!-- image -->

## 4.1 Power and Supply Connector

The supply connector is of type Metz Connect 31349102 in 5mm pitch. The mating female connector is Metz Connect 31330102.

Pin no.

Pin name Description

Table 2: Power and supply connector

| 1 | GND | Supply ground |
| - | - | - |
| 2 | + V Supply | Supply voltage +9V to +48V DC |

## 4.2 Brake Resistor Connector

The supply connector is of type Metz Connect 31182102 in 3,5mm pitch. The mating female connector is Metz Connect 31169102.

Pin no.

Description

## 4.3 Trigger Output Header

Pin name

Table 3: Brake resistor connector

| 1 | + V Supply | Supply voltage output to first (upper) terminal of brake resistor |
| - | - | - |
| 2 | BRAKE | Connection to second (lower) terminal of brake resistor |

The trigger output is a simple 2-pin header in standard 0.1" pitch.

Pin no.

Pin name Description Pin no.

| 1 | GND | Supply ground |
| - | - | - |

<!-- image -->

Pin name Description

## 4.4 USB Connection

## 4.5 Status LEDs

Table 4: Trigger output header

| 2 | OUT | Trigger output, +3.3V, open collector |
| - | - | - |

The USB interface requires a USB Micro connector. Interface standard is USB 2.0. TMCM-0010-OPC is handled as a virtual COM device / CDC device.

The TMCM-0010-OPC has one green status LED.

- A fast blinking LED (0.1s) indicates bootloader mode.
- A blinking LED (1s) indicates normal operation of the module.

<!-- image -->

Figure 3: TMCM-0010-OPC LED

<!-- image -->

## 5 Functional Description

The TMCM-0010-OPC measures the actual supply voltage. If the brake chopper is enabled and the actual supply voltage is higher than the brake chopper voltage limit, the brake chopper output will be switched on. If the actual supply voltage is lower than the (voltage limit - hysteresis), the brake chopper output will be switched off.

## 5.1 Software Functions and Parameters

The software runs on a microprocessor and consists of two parts. The boot loader is installed by TRINAMIC during production. It remains untouched throughout its entire product lifetime. The firmware can be updated by the user. New versions can be downloaded free of charge from the product's web page at www.trinamic.com.

Normally, the module will just switch to transmission and occupy the bus for a reply, otherwise it will stay in receive mode. It will not send any data over the interface without receiving a command first.

The TMCM-0010-OPC supports TMCL direct mode (binary commands). In direct mode the TMCL communication over USB follows a strict master/slave relationship. That is, a host computer (e.g. PC/PLC) acting as the interface bus master will send a command to the TMCM-0010-OPC. The TMCL interpreter on the module will then interpret this command, read inputs and write outputs or whatever is necessary according to the specified command. As soon as this step has been done, the module will send a reply back over the interface to the bus master. Only then the master should transfer the next command.

The Trinamic Motion Control Language (TMCL) provides a set of structured control commands. Every command has a binary representation and a mnemonic. The binary format is used to send commands from the host to a module in direct mode, whereas the mnemonic format is used for easy usage of the commandswhendeveloping standalone TMCL applications using the TMCL-IDE. There is also a set of configuration variables which allow individual configuration of the module.

## 5.2 Binary Command Format

The binary command format with RS-232, RS-485, RS-422 and USB is as follows:

Every command has a mnemonic and a binary representation. When commands are sent from a host to a module, the binary format has to be used. Every command consists of a one-byte command field, a one-byte type field, a one-byte motor/bank field and a four-byte value field. So the binary representation of a command always has seven bytes. When a command is to be sent via RS-232, RS-485, RS-422 or USB interface, it has to be enclosed by an address byte at the beginning and a checksum byte at the end. In these cases it consists of nine bytes.

<!-- image -->

## 5.2.1 Checksum Calculation

TMCL Command Format

Table 5: TMCL Command Format

| Bytes | Meaning |
| - | - |
| 1 | Module address |
| 1 | Command number |
| 1 | Type number |
| 1 | Motor or Bank number |
| 4 | Value (MSB first!) |
| 1 | Checksum |

The checksum is calculated by adding up all bytes (including the module address byte) using 8-bit addition as shown in this C code example:

```
✶ ✉♥/a115 ✐ ❣ ♥ ❡ ❞ ❝❤❛/a114 ✐✱ ❈❤❡❝❦/a115✉♠ ❀ ✉♥/a115 ✐ ❣ ♥ ❡ ❞ ❝❤❛/a114 ❈♦♠♠❛♥❞❬✾❪❀ ✸ ✴✴❙❡/a116 /a116 ❤ ❡ ❈♦♠♠❛♥❞ ❛/a114 /a114 ❛ ② /a116 ♦ /a116 ❤ ❡ ❞❡/a115 ✐ /a114 ❡ ❞ ❝♦♠♠❛♥❞ ✺ ❈❤❡❝❦/a115✉♠ ❂ ❈♦♠♠❛♥❞❬✵❪❀ ❢♦/a114 ✭ ✐ ❂✶❀ ✐❁✽❀ ✐✰✰✮ ✼ ❈❤❡❝❦/a115✉♠ ✰❂ ❈♦♠♠❛♥❞❬✐❪❀ ✾ ❈♦♠♠❛♥❞❬✽❪❂❈❤❡❝❦/a115✉♠❀ ✴✴✐♥/a115❡/a114/a116 ❝❤❡❝❦/a115✉♠ ❛/a115 ❧❛/a115 /a116 ❜②/a116 ❡ ♦❢ /a116 ❤ ❡ ❝♦♠♠❛♥❞ ✴✴◆♦✇✱ /a115 ❡ ♥ ❞ ✐/a116 /a116 ♦ /a116 ❤ ❡ ♠♦❞✉❧❡
```

Every time a command has been sent to a module, the module sends a reply. The reply format with RS232, RS-485, RS-422 and USB is as follows:

TMCL Reply Format

## 5.3 Reply Format

| Bytes | Meaning |
| - | - |
| 1 | Reply address |
| 1 | Module address |
| 1 | Status (e.g. 100 means no error) |
| 1 | Command number |
| 4 | Value (MSB first!) |
| 1 | Checksum |

Table 6: TMCL Reply Format

<!-- image -->

## 5.3.1 Status Codes

The reply contains a status code. The status code can have one of the following values:

TMCL Status Codes

| Code | Meaning |
| - | - |
| 100 | Successfully executed, no error |
| 1 | Wrong checksum |
| 2 | Invalid command |
| 3 | Wrong type |
| 4 | Invalid value |
| 5 | Configuration EEPROM locked |
| 6 | Command not available |

Table 7: TMCL Status Codes

<!-- image -->

## 5.4 TMCL Command Overview

This sections gives a short overview of the available TMCL commands.

Overview of all TMCL Commands

Table 8: Overview of all TMCL Commands

| Command | Number | Parameter | Description |
| - | - | - | - |
| SAP | 5 | <parameter>, <motor number>, <value> | Set axis parameter |
| GAP | 6 | <parameter>, <motor number> | Get axis parameter |
| STAP | 7 | <parameter>, <motor number>, <value> | Store axis parameter |
| RSAP | 8 | <parameter>, <motor number> | Restore axis parameter |

## 5.5 Detailed TMCL Command Descriptions

The module specific commands are explained in more detail on the following pages. They are listed according to their command number.

<!-- image -->

## 5.5.1 SAP (Set Axis Parameter)

With this command most of the parameters of the module can be specified. The settings will be stored in SRAM and therefore are volatile. Thus, information will be lost after power off. For a table with parameters and values which can be used together with this command please refer to section 5.6.

Internal function: The specified value is written to the axis parameter specified by the parameter number. Related commands: GAP Mnemonic: SAP &lt;parameter number&gt;, &lt;axis&gt;, &lt;value&gt;

## Binary representation:

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 5 | see chapter 5.6 | 0 | <value> |

Example Set brake chopper voltage limit to 50.0V. ( Mnemonic: SAP 2, 0, 500)

Binary Form of SAP 2, 0, 500

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 05 h |
| Type | 02 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 01 h |
| Value (Byte 0) | F4 h |
| Checksum | FD h |

<!-- image -->

## 5.5.2 GAP (Get Axis Parameter)

Internal function:

Most parameters of the TMCM-0010-OPC can be adjusted using e.g. the SAP command. With the GAP parameter they can be read out. For a table with parameters and values that can be used together with this command please refer to section 5.6.

Related commands: Mnemonic:

GAP &lt;parameter number&gt;, &lt;axis&gt;

The specified value gets copied to the accumulator. SAP

## Binary representation:

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 6 | see chapter 5.6 | 0 | <value> |

Example Get the actual brake chopper voltage limit. ( Mnemonic: GAP 2, 0)

Binary Form of GAP 2, 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 06 h |
| Type | 02 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 09 h |

<!-- image -->

## 5.5.3 STAP (Store Axis Parameter)

Internal function: The axis parameter specified by the type and bank number will be stored in the EEPROM.

This command is used to store TMCL axis parameters permanently in the EEPROM of the module. This command is mainly needed to store the default configuration of the module. For a table with parameters and values which can be used together with this command please refer to dection 5.6.

Related commands: Mnemonic:

STAP &lt;parameter number&gt;, &lt;bank&gt;

SAP, GAP, RSAP.

## Binary representation:

Binary Representation

Example Store axis parameter 2. ( Mnemonic: STAP 2, 0)

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 7 | see chapter 5.6 | 0 | 0 (don't care) |

Binary Form of STAP 2, 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 07 h |
| Type | 02 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 0A h |

<!-- image -->

## 5.5.4 RSAP (Restore Axis Parameter)

Internal function: The axis parameter specified by the type and bank number will be restored from the EEPROM.

With this command the contents of an axis parameter can be restored from the EEPROM. By default, all axis parameters are automatically restored after power up. An axis parameter that has been changed before can be reset to the stored value by this instruction. For a table with parameters and values which can be used together with this command please refer to section 5.6.

Related commands: Mnemonic:

RSAP &lt;parameter number&gt;, &lt;bank&gt;

SAP, GAP

## Binary representation:

Binary Representation

| Instruction | Type | Motor/Bank | Value |
| - | - | - | - |
| 8 | see chapter 5.6 | 0 | 0 (don't care) |

Example Restore axis parameter 2. ( Mnemonic: RSAP 2, 0)

Binary Form of RSAP 2, 0

| Field | Value |
| - | - |
| Target address | 01 h |
| Instruction number | 08 h |
| Type | 02 h |
| Motor/Bank | 00 h |
| Value (Byte 3) | 00 h |
| Value (Byte 2) | 00 h |
| Value (Byte 1) | 00 h |
| Value (Byte 0) | 00 h |
| Checksum | 0B h |

<!-- image -->

## 5.6 Axis Parameters

The TMCM-0010-OPC supports the parameter shown in the following table.

Axis parameters of the TMCM-0010-OPC module

Table 9: All TMCM-0010-OPC Axis parameters

| Number | Axis parameter | Description | Range [Units] | Default | Access |
| - | - | - | - | - | - |
| 0 | supply voltage | The actual supply voltage. | 0 . . . 600 [0.1V] | 240 | R |
| 1 | enable brake chopper | Enable brake chopper functionality. 0 - Deactivate brake chopper. 1 - Activate brake chopper. | 0 . . . 1 | 0 | RWE |
| 2 | brake chopper voltage limit | If the brake chopper is enabled and supply voltage exceedsthis value, the brake chopper output will be acti- vated. | 50 . . . 600 [0.1V] | 260 | RWE |
| 3 | brake chopper hysteresis | An activated brake chopper will be disabled if the actual supply volt- age is lower than (limit voltage- hysteresis). | 0 . . . 50 [0.1V] | 5 | RWE |
| 4 | brake chopper lower voltage limit | Shows the lower voltage limit which results from brake chopper (voltage limit - hysteresis). | 0 . . . 600 [0.1V] | 255 | R |
| 5 | brake chopper active | A value unequal to zero indicates an active brake chopper. | 0 . . . 600 | 255 | R |

The access abbreviations means R for readonly, and RWE for read/write/storeable in EEPROM for directly use after next reboot.

## 5.7 Typical Application Wiring

- Connect the power supply to the TMCM-0010-OPC supply connector in parallel to your application.

The following diagram shows the typical application scenario.

- Connect the brake resistor terminals to the brake connector.
- In case you want to monitor when the TMCM-0010-OPC detects an over-voltage condition and actively switches the supply rail to the brake resistor you need to connect the trigger output to an application input or to your higher-level assembly.
- If not yet done use the USB connection for configuration and monitoring.

<!-- image -->

<!-- image -->

Figure 4: Typical application scenario

<!-- image -->

## 6 Operational Ratings and Characteristics

## 6.1 Absolute Maximum Ratings

Parameter

| Supply voltage | +9 | +60 | V |
| - | - | - | - |
| Max. ADC measurement range |  | +60 | V |
| Working temperature | -30 | +40 | ° C |

## NOTICE

Min Max Unit

Never Exceed the absolute maximum ratings! Stresses above those listed under "'Absolute Maximum Ratings"' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

## 6.2 Electrical Characteristics (Ambient Temperature 25° C)

Parameter

## 6.3 Other Requirements

Specifications Description or Value Symbol Min Typ Max Unit

Table 12: Other Requirements and Characteristics

| Cooling | Free air or heat sink mounted |
| - | - |
| Working environment | Avoid dust, water, oil mist and corrosive gases, no condensation, no frosting |
| Working temperature | -30° C to +40° C |

Table 11: Electrical Characteristics

| Supply voltage | VDD | +9 | +48 | V |
| - | - | - | - | - |
| Power consumption | P | 37 | 38 | mW |
| Supply current draw at 24V | I V DD | 1.54 | 1.56 | mA |

<!-- image -->

## 7 Figures Index

| 1 | TMCM-0010-OPC top view mechani- cal dimensions . . . . . . . . . . . . . 3 TMCM-0010-OPC connectors . . . . . 4 3 TMCM-0010-OPC LED . . . . . . . . . 4 Typical application scenario . . . . . . |
| - | - |
| 2 |  |

<!-- image -->

## 8 Tables Index

|  | Power and . . |  |  | . . . . . . . . |  |
| - | - | - | - | - | - |
| 2 | supply connector . . . . . | 4 4 | 11 | Electrical Characteristics | 16 |
| 3 4 | Brake resistor connector header . . . . . . |  | 12 | Other Requirements and Characteris- tics . . . . . . . . . . . . . . . . . . . |  |
|  | Trigger output TMCL Command . . . . . | 5 7 |  | . . | 16 |
| 5 | Format . . . . . . . . |  | 13 | Hardware Revision . . . . . . . . . . . | 21 |
| 6 7 | TMCL Reply Format TMCL Status Codes | 7 8 | 14 | . . . . . . . . . . . |  |
| 8 |  |  |  | Firmware Revision | 21 |
|  | . . . . . . . . Overview of all TMCL Commands | 9 | 15 | Document Revision . . . . . . . . . . . | 21 |

All TMCM-0010-OPC Axis parameters

14

<!-- image -->

1

Order codes

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

3

9

## 9 Supplemental Directives

## 9.2 Copyright

## 9.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2021 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 9.3 Trademark Designations and Symbols

Redistributions of source or derived format (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete Datasheet User Manual documentation of this product including associated Application Notes; and a reference to other available productrelated documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 9.4 Target User

This Hardware/Firmware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 9.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 9.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 9.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 10 Revision History

## 10.1 Hardware Revision

Version Date Author

## 10.2 Firmware Revision

Version Date Author

| 1.00 | 05.04.2019 | ED | First release. |
| - | - | - | - |

## 10.3 Document Revision

Version Date Author Description Description Description

Table 13: Hardware Revision

| 1.10 | 03.04.2019 | SK | First Version. |
| - | - | - | - |

Table 14: Firmware Revision

| 1.00 | 10.04.2019 | SK/ED | Initial release. |
| - | - | - | - |

Table 15: Document Revision

<!-- image -->