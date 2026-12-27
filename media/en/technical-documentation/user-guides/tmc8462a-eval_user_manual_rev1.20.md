<!-- lastmod 2023-09-13 -->
## TMC8462A-EVAL

Document Revision V1.20 · 2022-Sept-05

The TMC8462A-EVAL is designed for evaluating all features of the TMC8462A-BA EtherCAT Slave Controller. It can be used as bus interface module for EtherCAT applications.

<!-- image -->

- Laboratory Automation · Drives

## Applications

## Simplified Block Diagram

<!-- image -->

©2022 TRINAMIC Motion Control GmbH &amp; Co. KG, Hamburg, Germany Terms of delivery and rights to technical change reserved. Download newest version at: www.trinamic.com

<!-- image -->

<!-- image -->

- TMC8462A-BA EtherCAT Slave Controller

## Features

- Board supply voltage: 5V to 35V
- SPI PDI interface
- Dual RJ45 TPC connector
- SPI interface for TRINAMIC's MultiFunction and Control IO Block (MFC IO)
- Interface to TRINAMIC's evaluation board concept
- Access to all chip functions via pin headers and connectors
- CADdesignfiles available for download on www.trinamic.com
- Semiconductor Handling · Robotics
- Factory Automation · Connected Sensors

<!-- image -->

## Contents

| 1 | Getting Started 1.1 | Getting Started 1.1 | 3 |
| - | - | - | - |
|  |  | First Start-Up . . . . . . . . . . . . . | 4 |
| 2 | Evaluation Board Sections and Components 2.1 Evaluation Board Connectors . . . . . . . | Evaluation Board Sections and Components 2.1 Evaluation Board Connectors . . . . . . . | 6 |
|  |  | Evaluation Board Pin Headers | 6 |
|  | 2.2 |  | 6 |
|  | 2.3 | . . Evaluation Board Jumper Settings | 8 |
| 3 | Evaluation Board Design Files | Evaluation Board Design Files | 11 |
| 4 | Example XML File | Example XML File | 11 |
| 5 | Revision History 5.1 | Revision History 5.1 | 14 |
|  |  | Document Revision . . . . . . . . . |  |

14

<!-- image -->

## 1 Getting Started

- TMC8462A-EVAL

## You need

- TRINAMIC's Landungsbruecke
- Eselsbruecke connector board
- Firmware for Landungsbruecke with simple implementation of the ESM (EtherCAT State Machine)
- Power Supply 5V-35V for the evaluation board itself
- RJ45 network cables and additional cables you need for your setup
- Latest TMCL-IDE
- EtherCAT master system (Beckhoff TwinCAT, SOEM, Omron, Ancosys...)

Figure 1: TMC8462A-EVAL kit with Landungsbruecke, Eselsbruecke and TMC8462A-EVAL

<!-- image -->

NOTICE

The Landungsbruecke operates on USB Power Supply. All other voltages are generated from the evaluation board supply 5V-35V. The kit works only when both supplies are connected.

<!-- image -->

## Precautions

- Do not exceed the maximum rated supply supply voltage! · START WITH POWER SUPPLY OFF!
- Do not mix up connections or short-circuit pins.

## 1.1 First Start-Up

2. Open the TMCL-IDE and connect the Landungsbruecke via USB to the computer. For Windows 10 no extra USB driver needed. On Windows 7 and 8 machines the TMCL-IDE can install the driver automatically.
1. Make sure that the latest version of the TMCL-IDE is installed. The TMCL-IDE can be downloaded from www.trinamic.com/support/software/tmcl-ide/.
3. Verify that the Landungsbruecke is using the latest firmware version. The firmware version is shown in the connected device tree. The latest firmware is always available online at https://www.trinamic.com/support/ kits/details/landungsbruecke/
4. The TMCL-IDE needs room to show all important information and to provide a good overview. Therefore, arrange the main window related to your needs. We recommend using full screen.
5. The TMCL-IDE includes a dialogue for diagnostic tasks for the controller board. Further, the dialogue provides an overview of the connected evaluation board (controller and/or driver). The TMC8462EVAL should appear under "controller" by automatic detection. In case it does not appear, the evaluation board can also be selected manually. A window should pop up immediately after connecting the evaluation kit the first time. The window shows the general status of the connected evaluation

Figure 2: Firmware Version

<!-- image -->

Figure 3: Landungsbruecke Dialogue

<!-- image -->

<!-- image -->

- board. The second tab of the dialogue offers the possibility to choose basic settings or to reset the module.
7. For operation with the Landungsbruecke and the TMCL-IDE please make sure that JP3 on the evaluation board is set on positions 1-2. This should basically be the default factory setting. It configures the SPI channels mode. Setting 1-2 is required for the Landungsbruecke.
6. If not yet done also connect your Ethernet TPC cables into the RJ45 bus connections of the TMC8462AEVAL to connect to other EtherCAT slaves and your EtherCAT master system.

<!-- image -->

Figure 4: Top view of TMC8462A-EVAL

<!-- image -->

## 2 Evaluation Board Sections and Components

The tactile switch S1 in the upper right corner triggers a manual reset of the ESC and the PHYs.

Figure 4 top view of the TMC8462A-EVAL shows the main connectors (green), signal pin headers (light blue), and jumper options (red). The on-chip reset circuit takes care for proper power-on reset.

## 2.1 Evaluation Board Connectors

Connector ID

Description

Table 1: Board connectors

| J1 | Power supply connector for the evaluation board. Connect Ground and Supply here (5V-35V). Type: AKL320-02 by RIA |
| - | - |
| J2 | Left side 44-pin connector with control signals going to TRINAMIC's Lan- dungsbruecke controller board or a users own controller board. The Esels- bruecke connector board fits onto this connector. Type: HLE-122-02-F-DV by Samtec |
| J3 | Right side 44-pin connector with configurable MFCIOsignals of TMC8462A- BA. Type: HLE-122-02-F-DV by Samtec |
| J9 | DoubleRJ45twistedpaircopper(TPC)connectortoconnecttheTMC8462A- EVAL to the EtherCAT bus. 10/100BaseT with integrated transformers. Type: 7499021125 by Wuerth Elektronik |

Please check the online available design files and schematic data for the connectors' signal connections and pinning.

## 2.2 Evaluation Board Pin Headers

There are 5 pin header groups on the TMC8462A-EVAL- J4 to J8.

Pin Header ID

Description

Table 2: Pin header groups

| J4 | General control signals |
| - | - |
| J5 | MFC IO 16x low-voltage/digital IOs |
| J6 | MFC IO 3x high-voltage IOs, pin group 1 using VIO1 |
| J7 | MFC IO 3x high-voltage IOs, pin group 2 using VIO2 |
| J7 | MFC IO 2x high-voltage IOs, pin group 3 using VIO3 |

J4 contains various control and debug signals.

Using a 2-pin jumper bridge across pin 5 and pin 6 (RESET\_OUT to RST\_IN) enables using the internal reset signal of the ESC. Thereby, the EtherCAT master or the local host can issue a TMC8462A-BA device reset by writing a special character sequence into ESC registers 0x0040 or 0x0041.

The distributed clocks synchronization output trigger signals and input latch signals are available along with some PDI debug signals.

<!-- image -->

Pin #

Description Pin #

Description

Table 3: Pin header J4 pinning - general control signals

| 1 | SYNC_OUT0 | 2 | LATCH_IN0 |
| - | - | - | - |
| 3 | SYNC_OUT1 | 4 | LATCH_IN1 |
| 5 | RESET_OUT | 6 | RST_IN |
| 7 | +3.3V (= TMC8462A-BA SW0 output) | 8 | MFC_NES_EXT |
| 9 | PDI_SOF | 10 | GND |
| 11 | PDI_EOF | 12 | +3.3V (= TMC8462A-BA SW0 output) |
| 13 | CLK_16MHZ_OUT | 14 | +5V (from LDO U1) |
| 15 | GND | 16 | GND |

J5 allows access to all 16 low-voltage MFC IOs. They are using VCCIO = +3.3V. The actual function of these 16 MFC IOs is defined by the configuration of the MFC IO block's crossbar matrix and functional sub-blocks.

Pin #

Description Pin #

Description

Table 4: Pin header J5 pinning - MFC IO 16x low-voltage/digital IOs

| 1 | GND | 2 | +3.3V (= TMC8462A-BA SW0 output) |
| - | - | - | - |
| 3 | MFCIO08 | 4 | MFCIO00 |
| 5 | MFCIO09 | 6 | MFCIO01 |
| 7 | MFCIO10 | 8 | MFCIO02 |
| 9 | MFCIO11 | 10 | MFCIO03 |
| 11 | MFCIO12 | 12 | MFCIO04 |
| 13 | MFCIO13 | 14 | MFCIO05 |
| 15 | MFCIO14 | 16 | MFCIO06 |
| 17 | MFCIO15 | 18 | MFCIO07 |
| 19 | GND | 20 | +3.3V (= TMC8462A-BA SW0 output) |

J6, J7, and J8 allow access to all 8 high-voltage MFC IOs. The voltage at these pins is configurable and can be up to the supply voltage. The 8 high-voltage MFC IOs are divided into three groups where each group has its own supply voltage. On the TMC8462A-EVAL VIO1 and VIO2 are the same and directly driven by VOUT . VIO2 can be selected using The actual function of these 8 MFC IOs is defined by the configuration of the MFC IO block's crossbar matrix and functional sub-blocks.

| 1 | VOUT (= TMC8462A-BA SW1 output, configurable) |
| - | - |
| 2 | MFCHVIO00 |
| 3 | MFCHVIO01 |
| 4 | MFCHVIO02 |

<!-- image -->

Pin #

Description Pin #

Description

Table 5: Pin header J6 pinning - MFC IO 3x high-voltage IOs, pin group 1 using VIO1

| 5 | GND |
| - | - |

Pin #

Description

Table 6: Pin header J7 pinning - MFC IO 3x high-voltage IOs, pin group 2 using VIO2

| 1 | VIO2 (= selectable and configurable) |
| - | - |
| 2 | MFCHVIO03 |
| 3 | MFCHVIO04 |
| 4 | MFCHVIO05 |
| 5 | GND |

Pin #

Description

Table 7: Pin header J8 pinning - MFC IO 2x high-voltage IOs, pin group 3 using VIO3

| 1 | VOUT (= TMC8462A-BA SW1 output, configurable) |
| - | - |
| 2 | MFCHVIO06 |
| 3 | MFCHVIO07 |
| 4 | GND |

## 2.3 Evaluation Board Jumper Settings

Jumper ID

Default Connection Pins Description Jumper ID

| JP1 | 2-3 | JP1 selects the voltage used for bank 2 of the high voltage IOs VIO2. The default setting selects VOUT of the configurable buck regulator of TMC8462A-BA. The VOUT itself can further be selected with JP2. The second option of JP1 is to used a dedicated fixed 5V voltage regulator output. |
| - | - | - |

<!-- image -->

Default Connection Pins Description Jumper ID

<!-- image -->

<!-- image -->

Default Connection Pins Description

| JP5 | 2-3 | JP5 selects the actual source of the low active (not) emer- gency switch input MFC_NES. MFC_NES has a weak internal pull down and must be driven high for normal operation. The default setting of JP5 configures the source of MFC_NES com- ing from pin header J4 at pin 8. The second option is that MFC_NES is driven by pin 23 of the 44-pin connector J2, for ex- ample by a connected TRINAMIC Landungsbruecke controller board. |
| - | - | - |

Table 8: Board jumper options and defaults

<!-- image -->

## 3 Evaluation Board Design Files

Thefiles are available on the evaluation board website at https://www.trinamic.com/support/eval-kits/ .

All design files for our evaluation boards are available for free. We offer the original ECAD files, Gerber data, the BOM, and PDF copies. Typically, the ECAD files are in KiCAD format. Some (older) evaluation boards may only be available in Eagle, Altium, or PADS format. Please check schematics for Jumper settings and input/output connector description.

Note If files are missing on the website or something is wrong please send us a note.

## 4 Example XML File

- The MFC IO configuration vector, which is defined as category 1 data to be automatically loaded in the ESC Parameter RAM at 0x0580-0x05E1. It is all zero in this configuration.

The following example XML file is used as default configuration for the TMC8462A-EVAL. This XML file is available for download from the evaluation board's website. Besides the standard ESI/XML configuration it includes the following blocks:

- DC mode configuration example
- ESC configuration &lt;ConfigData&gt; with general/start-up PDI and interface configuration

```
1 <?xml version="1.0"?> <EtherCATInfo xmlns:xsi="http://www.w3.org/2001/XMLSchema -instance" 3 xsi:noNamespaceSchemaLocation="EtherCATInfo.xsd" Version="1.6"> <Vendor> 5 <Id>#x286</Id> <Name>Trinamic Motion Control GmbH &amp; Co. KG</Name> 7 <ImageData16x14>424dd6020000000000003600000028000000100000000e0000000 100180000000000a0020000130b0000130b000000000000000000 9 ... b3b3b3b3b3b3b3b3b3b3b3b3b3b3b3b3b3b3acacac1c1c1c 11 </ImageData16x14> </Vendor> 13 <Descriptions> <Groups> 15 <Group> <Type>TrinamicEVAL</Type> 17 <Name LcId="1033">EVAL Boards</Name> <Name LcId="1031">EVAL Boards</Name> 19 </Group> </Groups> 21 <Devices> <Device Physics="YY"> 23 <Type ProductCode="#x26483054" RevisionNo="#x00010128"> TMC8462 -EVAL Default</Type> 25 <Name LcId="1033">TMC8462 -EVAL Default</Name> <Name LcId="1031">TMC8462 -EVAL Default</Name> 27 <Info> <StateMachine>
```

<!-- image -->

```
29 <Timeout> <PreopTimeout>2000</PreopTimeout> 31 <SafeopOpTimeout>9000</SafeopOpTimeout> <BackToInitTimeout>5000</BackToInitTimeout> 33 <BackToSafeopTimeout>200</BackToSafeopTimeout> </Timeout> 35 </StateMachine> <Mailbox> 37 <Timeout> <RequestTimeout>100</RequestTimeout> 39 <ResponseTimeout>2000</ResponseTimeout> </Timeout> 41 </Mailbox> </Info> 43 <GroupType>TrinamicEVAL</GroupType> 45 <Dc> <OpMode> 47 <Name>Synchron</Name> <Desc>FreeRun/SM-Synchron</Desc> 49 <AssignActivate>#x0</AssignActivate> </OpMode> 51 <OpMode> <Name>DC</Name> 53 <Desc>DC-Synchron</Desc> <AssignActivate>#x300</AssignActivate> 55 <CycleTimeSync0 Factor="1">0</CycleTimeSync0> <ShiftTimeSync0>0</ShiftTimeSync0> 57 <CycleTimeSync1 Factor="1">0</CycleTimeSync1> <ShiftTimeSync1>0</ShiftTimeSync1> 59 </OpMode> </Dc> 61 <Eeprom> 63 <ByteSize>2048</ByteSize> <!--General/Start -up ESC Configuration --> 65 <ConfigData>050E034EC40900000000</ConfigData> 67 <!--MFC IO configuration vector --> <!--Category 1 data is required for the MFC IO configuration --> 69 <!--This configuration is automatically written from EEPROM to --> <!--memory area 0x0580:0x05FF (ESC Parameter RAM). --> 71 <Category> <CatNo>1</CatNo> 73 <Data> 0000000000000000000000000000000000000000000000000000000 75 0000000000000000000000000000000000000000000000000000000 0000000000000000000000000000000000000000000000000000000 77 0000000000000000000000000000000 </Data> 79 </Category> </Eeprom> 81 <ImageData16x14>424dd6020000000000003600000028000000100000000e0000000
```

<!-- image -->

<!-- image -->

<!-- image -->

## 5 Revision History

## 5.1 Document Revision

Version Date Author Description

| 1.00 | 2018-02-26 | SK | Initial release. |
| - | - | - | - |
| 1.10 | 2018-06-15 | SK | Update of getting started section. |
| 1.20 | 2022-08-29 | SK | Update from TMC8462 to TMC8462A version. |

Table 9: Document Revision

<!-- image -->