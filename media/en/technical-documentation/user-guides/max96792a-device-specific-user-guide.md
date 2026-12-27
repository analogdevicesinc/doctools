<!-- lastmod 2025-04-07 -->
<!-- image -->

## AHEAD OF WHAT'S POSSIBLE

## MAX96792A Dual GMSL3 to CSI-2 Deserializer

## User Guide Authored by: GMSL SerDes Applications Team

## UG-2233

<!-- image -->

## Device Overview

This user guide is intended to be used in conjunction with other documents such as the MAX96792A data sheets, errata documents, and other user and design guides. It provides explanations, examples, and instructions to help set up video configurations and use various features.

Examples may be shown without errata writes that are necessary to ensure reliable operation in production. Contact the Analog Devices, Inc. field applications engineer or representative to obtain the errata documents. The user should include any relevant errata writes in the final production software. In addition to the errata, it is also important to have the latest revision of the GMSL device for testing.

The GMSL3 serial links use packet-based, bidirectional architecture with forward and reverse channels. The forward channel transfers data from the serializer to the deserializer; the reverse channel transfers data from the deserializer to the serializer. The GMSL3 devices have a forward channel serial bit rate of 3Gbps, 6Gbps, or 12Gbps and reverse channel serial bit rate of 187.5Mbps. See below table for supported data rates/features by part number.

The MAX96792A is a full featured GMSL3/2 deserializer device. The MAX96792A is capable of 3Gbps, 6Gbps, or 12Gbps forward link rate (selectable with resistors connected to the CFG pin or with register writes) with a 187.5Mbps reverse direction rate.

Table 1. MAX96792A High-Level Features

| PartNumber | Forward Link Rate | Coax/STP | MIPI Output | GMSLLinks | ASIL Rating |
| - | - | - | - | - | - |
| MAX96792A | 3Gbps, 6Gbps, or 12Gbps | Coax or STP | DPHY or CPHY | 2 | B |

Note :  This is a not a complete list of device differences. See the device data sheets for all feature details.

## Application Use Case

In a typical configuration, the MAX96792A deserializer accepts two GMSL3 links that are used to support two cameras in the 1MP to 8MP range, see Figure 1 . Typically, each camera's image sensor feeds the video into the D -PHY CSI-2 input port of a serializer. The serializer then takes that data, converts it to GMSL, and sends it out over the link to a MAX96792A deserializer. In Figure 1 , there are two MAX96793s operating independently and sending data out to a MAX96792A deserializer. Coax or shielded twisted-pair (STP) cables can be used for the GMSL link.

Figure 1. MAX96792A Two Camera Application Example

<!-- image -->

## Architecture

The MAX96792A video path starts with two GMSL PHYs that route to two internal video pipes (Pipe Y and Z) which connect to a CSI-2 controller and end with mobile industry processor interface (MIPI) PHYs. The default video path settings are shown in Figure 2 . Depending on the use case, PHY to pipe, pipe to controller, and controller to MIPI PHY can be altered.

Figure 2. MAX96792A Video Path (2x4 D-PHY Mode)

<!-- image -->

## Startup and Programming Sequence

The GMSL3 SerDes devices have many application use cases and features that work in conjunction with each other.

To avoid feature and system sequencing issues, Table 2 outlines the preferred sequence order. Features or configuration changes may not be required and may be skipped in the start-up sequence. This depends on system requirements and data configurations.

Table 2. GMSL3 SerDes Start-Up Sequence

| GMSL3 Start-Up and Programming Sequence | GMSL3 Start-Up and Programming Sequence | GMSL3 Start-Up and Programming Sequence |
| - | - | - |
| Sequence Number | Configuration Setup | Notes |
| 0 | Ramp-Up Voltage Power Supply | -No power supply voltage sequencing required; voltage rails are internally independent and managed by on-chip power managementblock. |
| 1 | Release PWNDBPin(L → H) (If necessary) |  |
| I | 2 C Wake-Up Time | Time from power-up or rising edge of PWDNBfor local register access. For remote register access, I 2 C wakeup is the same as GMSL Link Lock time. |
| 2 | CFG Pins Automatically Set Link | -CFG pins sampled on every power-on reset (POR) and/or PWDNBL → Htransition |

| 3 | Link Configuration (Single Link vs. Multilink Operation Setup) | Somedeserializers power up in single-linkmode while others in multilink modes. Read register mapfor correct registers to set up correct link operation mode. See Multilink Operation section for more information. |
| - | - | - |
| 4 | GMSL Link Lock is Established | -If GMSL Link Lock is not established, verify the following: 1) Voltage rails are correct per DS specification. 2) Datarate, Coax/STP mode, and GMSL settings match between serializer and deserializer. |
| 5 | I 2 C Rate Adjustment (If necessary) | SerDes has I 2 C rate register settings that need to match up to I 2 C main. |
| 6 | SER I 2 C Device Address Reassignment (If necessary) | Reassigning SER I 2 C device address can help in multicamera systems |
| 7 | Disable DES CSI Output | -Set register bitfield CSI_OUT_EN=0 |
| 8 | DES Errata Settings (If necessary) | -Ensure errata settings match DEV_REV and use case |
| 9 | DES MIPI TX Configuration | -MIPI Port Config -Lane Count -Lane Mapping/Polarity Swap -Pipe to Controller Mapping -Deskew (>1.5Gbps/Lane) -MIPI Data Rate |
| 10 | DES GPIO and Other Feature Configuration | -GPIO Forwarding -FSYNC -I 2 C/UART Pass-through Channels -Line Fault |
| 11 | DES Interrupt Handling (ERRB) and ASIL Configuration | -See Error Flags section and Safety Documents of the Deserializer for more information. |
| 12 | SER Errata Settings (If necessary) | -Ensure Errata settings match DEV_REV and use case |
| 13 | SER MIPI RX Configuration | -Lane Count -Lane Mapping/Polarity Swap -Pipe to Controller Mapping -Deskew (>1.5Gbps/Lane) -MIPI Continuous vs. Noncontinuous Mode |
| 14 | SER GPIO and Other Feature Configuration | -GPIO Forwarding -FSYNC -I 2 C/UART Pass-through Channels -Reference Clock Out -ADC -Line Fault |
| 15 | SER Interrupt Handling (ERRB) and ASIL Configuration | -See Error Flags section and Safety Documents of the Serializer for more information. |

| 16 | RESET LINK=1 | -Reset whole data path to allow configuration and errata settings to take effect. (While this bit is '1' remote access to link is not possible.) |
| - | - | - |
| 17 | RESET LINK=0 | -Release of reset, link relocks. Remote access is possible after link is locked. |
| 18 | DES Enable CSI Output | -Set register bitfield CSI_OUT_EN=1 |
| 19 | Enable Deserializer Register CRC Safety Mechanism (If necessary) | Review Safety documents of the Deserializer for more information. See RegisterCRC section for more information. |
| 20 | Enable Serializer Register CRC Safety Mechanism (If necessary) | Review Safety documents of the Serializer for more information. See RegisterCRC section for more information. |
| 21 | Start Video Source |  |

## Note(s) :

- Perform any configuration changes before video starts.
- If changes are needed after video has started; stop the video, then make changes, and restart the video.
- Dynamic configuration is not supported.

## Video Configuration

## Overview

The forward video paths of the MAX96792A deserializers are configured with the following programming:

- Pixel and Tunneling Mode
- Link Initialization
- Multilink Operation
- Link Lock Check
- Video Pipe Selection and Routing
- MIPI Controller and PHY Settings
- Datatype (DT)/Virtual Channel (VC) Filtering and Overrides

Enable the video only after the video path is configured; dynamic configuration is not supported. The following subsections detail the operation of each of these steps with descriptions of relevant registers and programming examples.

## Pixel and Tunneling Mode

The MAX96792A supports both pixel and tunneling modes. Always ensure that both serializer and deserializer are in pixel or tunneling mode.

Pixel mode provides the ability for systems to manipulate data types, bits per pixel (BPP), and virtual channels. This mode can be used when the incoming data must be manipulated over the serial link before outputting from the deserializer.

Tunneling mode can be used when data integrity is a major system concern as it ensures end-to-end data integrity. End-to-end data protection is a common requirement for Advanced Driver Assistance Systems (ADAS), where data may not be altered from the transmitter to the downstream receiver. In tunneling mode, data may not be changed as it is protected with an end-to-end cyclic redundancy check (CRC) and is passed from serializer to deserializer without any manipulation. In tunneling mode, any combination of data type, BPP, and virtual channel may be transmitted if the video bandwidth total does not exceed the link bandwidth.

Figure 3. Pixel and Tunneling Mode Comparison

<!-- image -->

The following tables show MAX96792A registers to enable pixel or tunneling mode and the mode differences.

Table 3. MAX96792A Pixel and Tunneling Mode Register Settings

| Register Address | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| 0x474 | TUN_EN | 0 | 0b0 | 0b0: Pixel Mode 0b1: TunnelingMode |
| 0x4B4 | TUN_EN | 0 | 0b0 | 0b0: Pixel Mode 0b1: TunnelingMode |

## Table 4. MAX96792A Features Supported by Pixel Mode vs. Tunneling Mode

| Feature | Pixel Mode | TunnelingMode |
| - | - | - |
| Video Processing (Watermarking)* | Supported | Not Supported |
| Virtual Channel Reassignment | Supported | Not Supported |
| Synchronous Aggregation | Not Supported | Not Supported |
| First ComeFirst Serve Aggregation | Supported | Supported** |
| Compatibility with Legacy GMSL2 Pixel Parts | Supported | Not Supported |
| D-PHY to C-PHY Translation | Supported | Not Supported |
| C-PHY to D-PHY Translation | Supported | Not Supported |
| Mixed Mode (One GMSL link is C-PHY and other GMSL link is D-PHY) | Supported | Supported |
| End-to-End CRC coverage for video | Not Supported | Supported |
| Video Line CRC (LCRC) | Supported | Supported |
| GMSL Packet CRC (VID_PXL_CRC) | Supported | Supported |

| Line length >8k pixels at 24BPP | Not Supported | Supported |
| - | - | - |
| 16-Channel Virtual Channel Support | Supported | Supported |

## Link Initialization

Link initialization establishes the device link modes and speeds. The MAX96792A device family is a GMSL3 Dual GMSL3 to CSI-2 Deserializer that can support coax or STP cables. Using the following registers, select the GMSL link rate and coax or STP connectivity. Any changes to the GMSL link should be followed by a link reset to reinitialize the link (toggle RESET\_LINK=1 and then RESET\_LINK=0). The CFG pins are the preferred method of setting up the GMSL rate and transmission mode. The selected configuration becomes the new default on power-up once the CFG pins are set and the part is power cycled. The following tables show capabilities of MAX96792A devices and its link initialization registers.

Table 5. MAX96792A Basic Settings (CFG1 Pin)

| CFG1 Value | Coax/STP | Data Rate | TransmissionMode |
| - | - | - | - |
| 0 | STP | 6Gbps | Tunneling Mode |
| 1 | STP | 12Gbps | Tunneling Mode |
| 2 | STP | 3Gbps | Pixel Mode |
| 3 | STP | 6Gbps | Pixel Mode |
| 4 | COAX | 6Gbps | Tunneling Mode |
| 5 | COAX | 12Gbps | Tunneling Mode |
| 6 | COAX | 3Gbps | Pixel Mode |
| 7 | COAX | 6Gbps | Pixel Mode |

Table 6. MAX96792A Link Initialization Registers

| Register Address | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| 0x0001 | RX_RATE | 1:0 | 0b10 | 0b00: RSVD 0b01: 3Gbps 0b10: 6Gbps 0b11: 12Gbps |
| 0x0004 | RX_RATE_B | 1:0 | 0b10 | 0b00: RSVD 0b01: 3Gbps 0b10: 6Gbps 0b11: 12Gbps |
| 0x0011 | CXTP_A | 0 | 0b1 | 0b0: Shielded twisted pair drive 0b1: Coax drive |
| 0x0011 | CXTP_B | 2 | 0b1 | 0b0: Shielded twisted pair drive 0b1: Coax drive |
| 0x0010 | RESET_ALL | 7 | 0b0 | 0b0:No action 0b1: Activate chip rest |
| 0x0010 | RESET_LINK | 6 | 0b0 | 0b0: Release link A reset |

|  |  |  |  | 0b1: Activate link A reset |
| - | - | - | - | - |
| 0x0013 | RESET_LINK_B | 0 | 0b0 | 0b0: Release link B reset 0b1: Activate link B reset |
| 0x0010 | RESET_ONESHOT | 5 | 0b0 | 0b0:No action 0b1: Reset data path |

Note : A link reset on CSI-2 serializers resets the entire data path of any video connected to the PHY. Link resets should not be used when video is being fed to the device. Doing this may corrupt data and have unintended consequences.

## Multilink Operation

The MAX96792A can operate in single- or dual-link operation modes. By default, the MAX96792A has AUTO\_LINK=1 enabled. This me ans whichever link powers up first (GMSL Link A or Link B) it 'automatically' establishes Link Lock and have control channel access (I 2 C or UART). To access both GMSL links for dual-link operation, the MAX96792A must be placed in reverse splitter mode. See Table 7 for register settings required.

Table 7. MAX96792A Single- vs. Dual-Link Operation

| Link Access | AUTO_LINK (Reg 0x10) | LINK_CFG (Reg 0x10) | LINK_EN_A/B (Reg 0xF00) |
| - | - | - | - |
| Link A Only | 0x1 | 0x01 or 0x10 | 0x01 |
| Link B Only | 0x1 | 0x01 or 0x10 | 0x10 |
| LinksAandB (Reverse splitter mode) | 0x1 | 0x11 | 0x11 |

## Link Lock Check

If the MAX96792A device configuration is correct, the link automatically locks upon connection.

Pin #3 (MFP1) is used as LOCK indication by default. Bit 3 in register 0x0013 asserts if Link A is locked, Bit 3 in register 0x5009 asserts if Link B is locked.

## Video Pipe Selection

Video pipes must be configured to match video streams between the deserializer and serializer. This programming step is typically done following link initialization and ensures that the deserializer properly receives video data from the serializer. By default, the deserializer is programmed to accept the most common stream from the serializers and configuration is not usually needed.

The MAX96792A has two video pipes (video pipe Y and Z) that can select one of four stream IDs from the serializer. By default, the MAX96792A selects stream ID 0b10 for both GMSL links A and B.

Figure 4. MAX96792A Video Pipe Path

<!-- image -->

## Video Pipe Selection Registers

Select the serializer stream ID to match the video streams (STR\_ID) from the serializers for each deserializer video pipe. The GMSL3 camera serializers can have up to four video pipes (X, Y, Z, and U). These are annotated as 2 bits representing the stream ID. Pipe X = 0b00, Pipe Y = 0b01, Pipe Z = 0b10, and Pipe U = 0b11.

By default, the MAX96792A deserializer selects stream 0b10, which is the default for most CSI-2 serializers.

## Table 8. MAX96792A Video Pipe Selection Registers

| Register Address | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| 0x160 | VIDEO_PIPE_EN (Pipe Y) | 0 | 0b1 | 0b0: Video Pipe Disabled 0b1: Video Pipe Enabled |
| 0x160 | VIDEO_PIPE_EN (Pipe Z) | 1 | 0b1 | 0b0: Video Pipe Disabled 0b1: Video Pipe Enabled |
| 0x161 | VIDEO_PIPE_SEL_Y | 2:0 | 0b010 | 0b000: GMSL Link A, str_id=00 0b001: GMSL Link A, str_id=01 0b010: GMSL Link A, str_id=10 0b011: GMSL Link A, str_id=11 0b100: GMSL Link B, str_id=00 0b101: GMSL Link B, str_id=01 0b110: GMSL Link B, str_id=10 0b111: GMSL Link B, str_id=11 |
| 0x161 | VIDEO_PIPE_SEL_Z | 5:3 | 0b110 | 0b000: GMSL Link A, str_id=00 0b001: GMSL Link A, str_id=01 |

| 0b010: GMSL Link A, str_id=10 0b011: GMSL Link A, str_id=11 0b100: GMSL Link B, str_id=00 0b101: GMSL Link B, str_id=01 0b110: GMSL Link B, str_id=10 0b111: GMSL Link B, str_id=11 |
| - |

## Video Pipe to MIPI Controller Mapping (VC/DT Mapping and Filtering)

Video pipe to MIPI controller mapping can be configured to send video pipe data from one GMSL link to a specific MIPI controller and MIPI PHY output of the deserializer. In addition, MIPI controller mapping can also be used to change the VC mapping of individual MIPI data types and aggregate data to one output.

Video data is mapped from the video pipes to the CSI-2 Tx controllers. Each video pipe has dedicated register address space for pipe-to-controller mapping. This is used to aggregate data from multiple video pipes to a single CSI-2 output port. A video pipe can only be routed to a single controller.

The pipe-to-controller mapping registers can be used to overwrite any previously assigned VC to data within a video pipe. This is done by setting the 2 MSBs in the MAP\_SRC register to the existing VC and then setting the 2 MSBs in the MAP\_DST register to the target VC.

## Default Mapping:

- Pipe Y → Controller 1
- Pipe Z → Controller 2

Figure 5. MAX96792A Video Pipe to MIPI Controller Mapping Block Diagram

<!-- image -->

Table 9. MAX96792A Video PIpe to MIPI PHY Controller Register

| RegisterName | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| MIPI_TX11 | MAP_EN_L[7:0] | 7:0 | 0x00 | Mapping enable low byte [7:0]. Each bit enables 1 of 8 mapping and distribution entries (defined in |

|  |  |  |  | MAP_SRC_x, MAP_DST_x and MAP_DPHY_DST_x) for the current video stream. Nonmatched VC and DT pass to the corresponding CSI-2 controller. 0bxxxxxxx1: Enable MAP_SRC_0 and MAP_DST_0 registers … 0b1xxxxxxx: Enable MAP_SRC_7 and MAP_DST_7 registers |
| - | - | - | - | - |
| MIPI_TX12 | MAP_EN_H[7:0] | 7:0 | 0x00 | Mapping enable high byte [15:8]. Each bit enables 1 of 8 mapping and distribution entries (defined in MAP_SRC_x, MAP_DST_x and MAP_DPHY_DST_x) for the current video stream. Nonmatched VC and DT pass to the corresponding CSI-2 controller. 0bxxxxxxx1: Enable MAP_SRC_8 and MAP_DST_8 registers … 0b1xxxxxxx: Enable MAP_SRC_15 and MAP_DST_15 registers |
| MIPI_TX13-43 (odd registers) | MAP_SRC_{0-15} | 7:0 | 0x00 | Source DTandVC(present in the corresponding pipe) that are mapped to the corresponding destination DT and VC and routed to the PHY configured in MIPI_TX45-48. Bit [7:6]: Virtual Channel Bit [5:0]: Data type |
| MIPI_TX14-44 (even registers) | MAP_DST_{0-15} | 7:0 | 0x00 | Destination DTandVCthat are routed to the PHY configured in MIPI_TX45-48. Bit [7:6]: Virtual Channel Bit [5:0]: Data type |
| MIPI_TX45 | MAP_DPHY_DEST_{0- 3}[1:0] | 7:0 | 0x00 | CSI-2 Controller Destination for the corresponding MAP_SRC_x and MAP_DST_x registers Bits [7:6]=Destination controller for Map 3 Bits [5:4]=Destination controller for Map 2 Bits [3:2]=Destination controller for Map 1 Bits [1:0]=Destination controller for Map 0 0b00: Not supported 0b01:Map to MIPI PHY1 0b10:Map to MIPI PHY2 0b11: Not supported |
| MIPI_TX46 | MAP_DPHY_DEST_{4- 7}[1:0] | 7:0 | 0x00 | CSI-2 Controller Destination for the corresponding MAP_SRC_x and MAP_DST_x registers |

|  |  |  |  | Bits [7:6]=Destination controller for Map 7 Bits [5:4]=Destination controller for Map 6 Bits [3:2]=Destination controller for Map 5 Bits [1:0]=Destination controller for Map 4 0b00: Not supported 0b01:Map to MIPI PHY1 0b10:Map to MIPI PHY2 0b11: Not supported |
| - | - | - | - | - |
| MIPI_TX47 | MAP_DPHY_DEST_{8- 11}[1:0] | 7:0 | 0x00 | CSI-2 Controller Destination for the corresponding MAP_SRC_x and MAP_DST_x registers Bits [7:6]=Destination controller for Map 11 Bits [5:4]=Destination controller for Map 10 Bits [3:2]=Destination controller for Map 9 Bits [1:0]=Destination controller for Map 8 0b00: Not supported 0b01:Map to MIPI PHY1 0b10:Map to MIPI PHY2 0b11: Not supported |
| MIPI_TX48 | MAP_DPHY_DEST_{12- 15}[1:0] | 7:0 | 0x00 | CSI-2 Controller Destination for the corresponding MAP_SRC_x and MAP_DST_x registers Bits [7:6]=Destination controller for Map 15 Bits [5:4]=Destination controller for Map 14 Bits [3:2]=Destination controller for Map 13 Bits [1:0]=Destination controller for Map 12 0b00: Not supported 0b01:Map to MIPI PHY1 0b10:Map to MIPI PHY2 0b11: Not supported |

## Video Pipe to Controller Routing Example

This example takes RAW12 + EMB8 from VCO on Pipe Y and outputs it on DES MIPI Port A. To maximize the GMSL bandwidth the EMB8 bpp is doubled from 8BPP to 16BPP and the RAW12 is zero padded to become 16BPP.

#Serializer settings, I2C address=0x80

0x04,0x80,0x03,0x12,0x04, // bpp8dblz: Send 8-bit pixels as 16-bit (for EMB8)

0x04,0x80,0x03,0x1E,0x2C, // Set minimum bpp for Pipe Z to 12 (for RAW12) and  soft\_bppz\_en=1

0x04,0x80,0x01,0x11,0x50, // Set maximum bpp for Pipe Z to 16

0x04,0x80,0x01,0x10,0x60, // Disable auto bpp for Pipe Z

#Deserializer settings, I2C address=0x98

// un-double 8 bit data type

0x04,0x98,0x04,0x73,0x10, // ALT2\_MEM\_MAP8 CTRL1: Alternate memory map enabled

0x04,0x98,0x04,0xB3,0x10, // ALT2\_MEM\_MAP8 CTRL1: Alternate memory map enabled

0x04,0x98,0x04,0x4B,0x0F,

0x04,0x98,0x04,0x4D,0x2C,

0x04,0x98,0x04,0x4E,0x2C,

0x04,0x98,0x04,0x4F,0x00,

0x04,0x98,0x04,0x50,0x00,

0x04,0x98,0x04,0x51,0x01,

0x04,0x98,0x04,0x52,0x01,

0x04,0x98,0x04,0x53,0x12,

0x04,0x98,0x04,0x54,0x12,

0x04,0x98,0x04,0x6D,0x55,

## Video Lock Check

The MAX96792A register 0x01FC bit 0 (VIDEO\_LOCK) asserts if it is receiving valid video data on Pipe Y, register 0x21C bit 0 (VIDEO\_LOCK) asserts if it is receiving valid video data on Pipe Z.

## DT/VC Software Override

The software override manually overrides the video DT (i.e., packet header), VC number, or BPP. This operation affects the video data between the video pipe(s) and the MIPI controller(s). Overriding the DT and VC information is used for MIPI controller mapping. If the received video data is from a serializer in parallel mode (e.g., GMSL1 serializers), it is necessary to specify the desired DT, VC, and BPP with the software override.

Note : The VC can be changed individually. However, DT and BPP must be adjusted together to ensure settings compatibility.

## Software Override

The data type, virtual channel, and BPP overrides must be enabled to take effect. Enable override\_bpp\_vc\_dt\_y/z bit for video streams that require the override of the VC, DT, and BPP.

Table 10. MAX96792A Software Override Registers

| Register Address | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |

// Enable 4 mappings for Pipe Y

// Map RAW12, VC0

// Map frame start, VC0

// Map frame end, VC0

// Map EMB8, VC0

// All mappings to PHY1 (MIPI Port A)

| 0x314 | soft_vc_y | 7:4 | 0b0000 | Pipe Y VC Override 0b0000=VC0 Assignment 0b1111=VC15 Assignment |
| - | - | - | - | - |
| 0x315 | soft_vc_z | 3:0 | 0b0000 | Pipe Z VC Override 0b0000=VC0 Assignment 0b1111=VC15 Assignment |
| 0x316 | soft_dt_y_h | 7:6 | 0b00 | Pipe Y DT Override High Bits |
| 0x317 | soft_dt_y_l | 3:0 | 0b0000 | Pipe Y DT Override LowBits |
| 0x317 | soft_dt_z_h | 7:4 | 0b0000 | Pipe Z DTOverride High Bits |
| 0x318 | soft_dt_z_l | 1:0 | 0b00 | Pipe Z DTOverride LowBits |
| 0x319 | soft_bpp_y | 4:0 | 0b00000 | Pipe Y Software defined BPP |
| 0x319 | soft_bpp_z_h | 7:5 | 0b000 | Pipe Z Software-defined BPP High Bits |
| 0x31A | soft_bpp_z_l | 1:0 | 0b00 | Pipe Z Software-defined BPP LowBits |
| 0x31D | override_bpp_vc_dty | 7 | 0b0 | 0b0=Disable software override for BPP, VC, and DT 0b1=Enable software override for BPP, VC, and DT |
| 0x320 | override_bpp_vc_dtz | 6 | 0b0 | 0b0=Disable software override for BPP, VC, and DT 0b1=Enable software override for BPP, VC, and DT |

## Software Override Programming Examples

The following script performs a series of VC, DT, and BPP software overrides on video Pipe Y.

#DES I2C Address=0x98

# VC/DT/BPP Software override for Pipe Y.

# VC 0 override for pipe Y

0x98,0x0314,0x00

# RAW12 (0x2C) DT override for pipe Y

0x98,0x0316,0x80

0x98,0x0317,0x0C

# 12 BPP override for pipe Y

0x98,0x0319,0x0C

# Enable the software override for pipe Y

0x98,0x031D,0x80

## Extended Virtual Channels

Virtual channels allow the serial link system to differentiate video inputs by the VC assigned to them. When extended VCs are enabled, the standard 2-bit VC selection is extended to 4-bit (D-PHY), increasing the number of available VCs to 16 for D-PHY applications. The increase in available VCs allows systems to support more camera inputs.

Extended virtual channels are enabled individually for each controller (1 or 2) on the MAX96792A. Any video pipe routed to a controller with virtual channel extension enabled uses the extended VCs. Table 11 describes the registers for VC extension.

Table 11. MAX96792A Extended Virtual Channel Registers

| Register Address | Bits | Default Value | Decode |
| - | - | - | - |
| 0x044A/0x048A | 3 | 0x00 | CSI_VCX_EN: 0 = VC extension Disabled 1 = VC extension Disabled Controller 1 and Controller 2 virtual channel enable. |
| 0x510 | 7:2 | 0x00 | Pipe Y, Extended VC MAP_SRC/DST_0 Register: Bits [7:5]: SRC Virtual Channel Bits [4:2]: DST Virtual Channel |
| 0x51F | 7:2 | 0x00 | Pipe Y, Extended VC MAP_SRC/DST_15 Register: Bits [7:5]: SRC Virtual Channel Bits [4:2]: DST Virtual Channel |
| 0x520 | 7:2 | 0x00 | Pipe Z, Extended VC MAP_SRC/DST_0 Register: Bits [7:5]: SRC Virtual Channel Bits [4:2]: DST Virtual Channel |
| 0x52F | 7:2 | 0x00 | Pipe Z, Extended VC MAP_SRC/DST_15 Register: Bits [7:5]: SRC Virtual Channel Bits [4:2]: DST Virtual Channel |

## Pixel Mode

Pixel mode supports VC extension as well as overriding VC in the deserializer. If the incoming video source is using extended VCs, VCX needs to be enabled on the serializer and deserializer.

See Table 11 for extended VCs and VC override registers' details.

## Pixel Mode Programming Example

This example routes video Pipe Z to Controller 1 and changes the source virtual channel (VC=0) to the extended virtual channel (VC = 5). DES I2C address=0x98.

// Pipe Z mapping to controller 1

0x04,0x98,0x04,0x8B,0x07, // Enable three mappings

0x04,0x98,0x04,0xAD,0x15, // Send all mapped data to Controller 1

0x04,0x98,0x04,0x4A,0xD8, // Enable VC extension on Controller 1

0x04,0x98,0x05,0x20,0x04, // Mapping 0 source data, extended VC = 0-&gt;5

0x04,0x98,0x04,0x8D,0x2C, // Mapping 0 source data.

RAW12 pixels with VC = 0-&gt;5

0x04,0x98,0x04,0x8E,0x6C, // Mapping 0 destination data. RAW12 pixels with VC = 0-&gt;5

0x04,0x98,0x05,0x21,0x04, // Mapping 1 source data, extended VC = 0-&gt;5

0x04,0x98,0x04,0x8F,0x00, // Mapping 1 source data. RAW12 Frame start with VC = 0-&gt;5

0x04,0x98,0x04,0x90,0x40, // Mapping 1 destination data. RAW12 Frame start with VC = 0-&gt;5

0x04,0x98,0x05,0x22,0x04, // Mapping 2 source data, extended VC = 0-&gt;5

0x04,0x98,0x04,0x91,0x01, // Mapping 2 source data. RAW12 Frame end with VC = 0-&gt;5

0x04,0x98,0x04,0x92,0x41, // Mapping 2 destination data. RAW12 Frame end with VC = 0-&gt;5

## Tunneling Mode

Tunnel mode does not support overriding of the VC; however, it supports VC extension. If the incoming video source is using extended VCs, VCX needs to be enabled on serializer and deserializer.

## Tunneling Mode Programming Example

0x04,0x80,0x03,0x31,0xB0, // ctrl1\_vcx\_en=1, enable VCX on Serializer controller 1

0x04,0x98,0x04,0x4A,0xD8, // CSI\_VCX\_EN=1, enable VCX on Deserializer controller 1

## MIPI Controller and PHY Settings

## MIPI PHY Settings

The MIPI PHY settings contain programming options for output data rate, number of lanes, lane mapping, polarity swapping and port selection.

The MAX96792A GMSL3 to CSI-2 Deserializer has four two-lane capable MIPI PHYs (PHY 0, 1, 2, 3) controlled by two MIPI controllers (Ctrl 1 and 2) to establish up to dual four-lane output ports. Table 12 contains the MIPI PHY setting registers.

The 1x1, 1x2, 1x3, and 1x4 configurations per port use lane count settings. See Table 12 for register write details.

Table 12. MAX96792A MIPI PHY Setting Registers

| Register Address | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| 0x330 | phy_1x4 | 1 | 0b0 | 0b0: 1x4 configuration not selected 0b1: MIPI output configured in one 4- Lane MIPI Ports |
| 0x330 | phy_2x4 | 2 | 0b1 | 0b0: 2x4 configuration not selected 0b1: MIPI output configured in two 4- Lane MIPI Ports |
| 0x332 | phy_stdby_n | 7:4 | 0b1111 | 0bxxx0: Put PHY0 in standby mode 0bxx0x: Put PHY1 in standby mode 0bx0xx: Put PHY2 in standby mode 0b0xxx: Put PHY3 in standby mode |

| 0x333 | phy0_lane_map | 3:0 | 0b0100 | MIPI PHY0 to Port A lane mapping in 2x4 Bits[1:0] mapPHY0datalane 0 Bits[3:2] mapPHY0datalane 1 Decode: 0bXX00 MapPHY0D0to Port A D0 0bXX01 MapPHY0D0to Port A D1 0bXX10 MapPHY0D0to Port A D2 0bXX11 MapPHY0D0to Port A D3 0b00XX MapPHY0D1to Port A D0 0b01XX MapPHY0D1to Port A D1 0b10XX MapPHY0D1to Port A D2 0b11XX MapPHY0D1to Port A D3 |
| - | - | - | - | - |
| 0x333 | phy1_lane_map | 7:4 | 0b0100 | MIPI PHY1 to Port A lane mapping in 2x4 Bits[1:0] mapPHY1datalane 0 Bits[3:2] mapPHY1datalane 1 Decode: 0bXX00 MapPHY1D0to Port A D0 0bXX01 MapPHY1D0to Port A D1 0bXX10 MapPHY1D0to Port A D2 0bXX11 MapPHY1D0to Port A D3 0b00XX MapPHY1D1to Port A D0 0b01XX MapPHY1D1to Port A D1 0b10XX MapPHY1D1to Port A D2 |
| 0x334 | phy2_ lane_map | 3:0 | 0b0100 | 0b11XX MapPHY1D1to Port A D3 MIPI PHY2 to Port B lane mapping in 2x4 Bits[1:0] mapPHY2datalane 0 Bits[3:2] mapPHY2datalane 1 Decode: 0bXX00 MapPHY2D0to Port B D0 0bXX01 MapPHY2D0to Port B D1 0bXX10 MapPHY2D0to Port B D2 0bXX11 MapPHY2D0to Port B D3 0b00XX MapPHY2D1to Port B D0 0b01XX MapPHY2D1to Port B D1 0b10XX MapPHY2D1to Port B D2 0b11XX MapPHY2D1to Port B D3 |
| 0x334 | phy3_lane_map | 7:4 | 0b0100 | MIPI PHY3 to Port B lane mapping in 2x4 |

|  |  |  |  | Bits[1:0] mapPHY3datalane 0 Bits[3:2] mapPHY3datalane 1 Decode: 0bXX00 MapPHY3D0to Port B D0 0bXX01 MapPHY3D0to Port B D1 0bXX10 MapPHY3D0to Port B D2 0bXX11 MapPHY3 D0 to Port B D3 0b00XX MapPHY3D1to Port B D0 0b01XX MapPHY3D1to Port B D1 0b10XX MapPHY3D1to Port B D2 0b11XX MapPHY3D1to Port B D3 |
| - | - | - | - | - |
| 0x335 | phy0_pol_map | 2:0 | 0b000 | 0bxx0: Normal polarity for Lane 0 0bxx1: Inverse polarity for Lane 0 0bx0x: Normal polarity for Lane 0 0bx1x: Inverse polarity for Lane 1 0b0xx: Normal polarity for Clock Lane 0b1xx: Inverse polarity for Clock Lane |
| 0x335 | phy1_pol_map | 5:3 | 0b000 | 0bxx0: Normal polarity for Lane 0 0bxx1: Inverse polarity for Lane 0 0bx0x: Normal polarity for Lane 0 0bx1x: Inverse polarity for Lane 1 0b0xx: Normal polarity for Clock Lane 0b1xx: Inverse polarity for Clock Lane |
| 0x336 | phy2_pol_map | 2:0 | 0b000 | 0bxx0: Normal polarity for Lane 0 0bxx1: Inverse polarity for Lane 0 0bx0x: Normal polarity for Lane 0 0bx1x: Inverse polarity for Lane 1 0b0xx: Normal polarity for Clock Lane 0b1xx: Inverse polarity for Clock Lane |
| 0x336 | phy3_pol_map | 5:3 | 0b000 | 0bxx0: Normal polarity for Lane 0 0bxx1: Inverse polarity for Lane 0 0bx0x: Normal polarity for Lane 0 0bx1x: Inverse polarity for Lane 1 0b0xx: Normal polarity for Clock Lane 0b1xx: Inverse polarity for Clock Lane |
| 0x33F | RST_MIPITX_LOC | 2:1 | 0b00 | Bit 1 for Controller 1 Bit 2 for Controller 2 0b0: Do not reset 0b1: Reset the MIPI Controller |
| 0x44A | CSI2_LANE_CNT | 7:6 | 0b11 | 0b00: One data lane 0b01: Twodata lanes 0b10: Three data lanes 0b11: Four data lanes |
| 0x48A | CSI2_LANE_CNT | 7:6 | 0b11 | 0b00: One data lane |

|  |  |  |  | 0b01: Twodata lanes 0b10: Three data lanes 0b11: Four data lanes |
| - | - | - | - | - |
| 0x320 | phy1_csi_tx_dpll_predef _freq | 4:0 | 0x01111 | Set DPLL frequency on multiples of 100Mbps 0b00001=100Mbps/lane data rate … 0b11001=2500Mbps/lane data rate |
| 0x323 | phy2_csi_tx_dpll_predef _freq | 4:0 | 0x01111 | Set DPLL frequency on multiples of 100Mbps 0b00001=100Mbps/lane data rate … 0b11001=2500Mbps/lane data rate |

## MIPI Data Lane and Polarity Swap

The MAX96792A supports lane swapping for pins on the same MIPI port.

The data pins can be swapped within each port, but the clock location is fixed. For example, in 2x4 mode, the default mappings of the D0, D1, D2, and D3 pairs can be swapped to different output pins. Additionally, the polarity of each output data and clock pair can be inverted.

See Table 12 for relevant registers. Figure 6 shows the default lane mapping that matches device pinout. Figure 7 demonstrates the polarity swap example.

Figure 6. MAX96792A 2x4 DPHY Default Lane Mapping

<!-- image -->

Figure 7. MAX96792A 2x4 DPHY Lane Swap Example

<!-- image -->

## Lane Swap Programming Example

Following are the Figure 7 lane swap example register writes. Register 0x333 is for MIPI Port A and 0x334 is for MIPI Port B.

## #DES I2C Address=0x98

0x04,0x98,0x03,0x33,0x72, // (Default)  (Lane Map - PHY0 D0): Lane 2 |  (Lane Map - PHY0 D1): Lane 0 |  (Lane Map PHY1 D0): Lane 3 | (Default)  (Lane Map - PHY1 D1): Lane 1

0x04,0x98,0x03,0x34,0x1B, //  (Lane Map - PHY2 D0): Lane 3 |  (Lane Map - PHY2 D1): Lane 2 |  (Lane Map - PHY3 D0): Lane 1 |  (Lane Map - PHY3 D1): Lane 0

## MIPI D-PHY Deskew Settings

The D-PHY deskew mechanism is only relevant to lane speeds greater than 1.5Gbps per lane (deskew optional for data rates below 1.5Gbps/lane). Periodic deskew requires a continuous clock and the clock lane always in the highspeed mode. Deskew is initiated by the transmitter under CSI-PPI control.

The initial transmit deskew is set with DESKEW\_INIT[7:0] in register 0x0443. All settings must be configured before video streams are received. After video lock, the MIPI Tx clock lane starts automatically and an automatic deskew pattern is generated before the first HS data transmission. For system flexibility, an additional initial deskew pattern can be inserted by changing DESKEW\_INIT bit 5 any time after the clock lane is enabled. Note that DESKEW\_INIT bit 4 must be set to trigger a manual deskew.

The periodic deskew is initiated by setting bit 7 of DESKEW\_PER[7:0] in register 0x0444. The period interval has a programmable range from every 1 to 128 frames. Table 13 contains the relevant MIPI D-PHY deskew registers.

Table 13. MAX96792A MIPI D-PHY Deskew Registers

| Register | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| 0x443 | DESKEW_INT |  | 0b000000 01 | Bit [7]: Sets auto-initial deskew calibration on or off 0b0=Auto initial deskew off 0b1=Auto initial deskew on Bit [6]: RSVD Bit [5]: Any bit change initiates an initial calibration if 'Bit [4]=1' Bit[4] Selects manual initial on or off Bit [3} RSVD Bits [2:0] Selects initial deskew width 0b000=RSVD 0b001= 2 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b010= 3 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b011= 4 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b100= 5 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b101= 6 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b110= 7 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b111= 8 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI |
| 0x444 | DESKEW_PER | 7:0 | 0b000000 01 | Bit [7]: Enable periodic deskew calibration 0b0=Deskew off 0b1=Deskew enabled Bit [6]: Selects generation on rising or falling edge of VS 0b0=Falling Edge 0b1=Rising Edge Bits [5:3]: Selects periodic interval 0b001=Every frame 0b010=Every 2 frames |

| 0b011=Every 4 frames 0b100=Every 8 frames 0b101=Every 16 frames 0b110=Every 32 frames 0b111=Every 64 frames 0b000=Every 128 frames Bits [2:0] Select initial deskew width 0b000=RSVD 0b001=2 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b010=3 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b011=4 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b100=5 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b101=6 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b110=7 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI 0b111=8 x 32k UI -(t_lpx+t_hs_przero)[UI] - 16 UI |
| - |

## Deskew Register Example

#DES I2C Address=0x98

- # Enable initial deskew packets with the minimum width 32K UI on controller 1 for port A 0x98, 0x443, 0x80
- # Enable periodic deskew packets with width 2K UI every 2 frames

0x98, 0x444, 0x91

## I 2 C Control Channels

## Overview

The primary I 2 C control channel is used to provide access to both serializer and deserializer registers across the GMSL link. This provides flexibility where the registers for both serializer and deserializer are accessible from whichever side the main microcontroller resides (for camera applications, the main microcontroller typically resides on the deserializer side).

The pass-through I 2 C channels are used to send I 2 C data across the GMSL Link. The pass-through channels can access the remote-side devices connected through the corresponding pass-through ports but cannot access the serializer or deserializer registers.

When making changes to any of the serializer's or deserializer's I 2 C configuration, such as enabling or disabling I 2 C channels, a 10µs delay from the write acknowledgment (ACK) to the next transaction is required.

## Port Access and Routing

The multifunction pins (MFPs) shown in Table 14 are used for the I 2 C primary and pass-through channels.

## Table 14. MAX96792A MFPs for I 2 C

| MFP Pin | Default Function | I 2 CFunction #1 | I 2 CFunction #2 | Notes |
| - | - | - | - | - |

www.analog.com On power-up, the device should be set to I 2 C mode by the CFG0 latch. The function names in the MFPs table and ensuing I 2 C sections assume that the device has been configured for I 2 C mode.

| MFP0 | GPIO0 | SDA1_RX1 | SDA2_RX2 | Enable I 2 C pass-through by register |
| - | - | - | - | - |
| MFP1 | LOCK | SCL1_TX1 | SCL2_TX2 | Enable I 2 C pass-through by register |
| MFP5 | RX1 | SDA1_RX1 | SDA2_RX2 | Enable I 2 C pass-through by register |
| MFP6 | TX1 | SCL1_TX1 | SCL2_TX2 | Enable I 2 C pass-through by register |
| MFP11 | SDA_RX or RX | N/A | N/A | I 2 C or UART function selected by CFG0 pin |
| MFP12 | SCL_TX or TX | N/A | N/A | I 2 C or UART function selected by CFG0 pin |

By default, the primary I 2 C control channel lines are brought out on MFP11 and MFP12 for SDA and SCL, respectively. One can disable the prim ary control channel's line access by setting field DIS\_LOCAL\_CC in register 0x1. One can also disable access to remote device control by setting field DIS\_REM\_CC in register 0x1.

## CRC for I 2 C and Message Counter Transactions

The MAX96792A devices have the option to add CRC and a message counter to the I 2 C interface. The interface protocols are the same as in legacy designs, but there are new bytes introduced in the packets to support CRC and a message counter. The ECU and SerDes device each keep a copy of a message counter, which increments each transaction. The message counter and CRC bytes are sent in each transaction to ensure data integrity. Features are available only on primary I 2 C control channel, not supported for pass-through channels. Features are disabled by default and need to be enabled with register writes.

Note : These features can only be used with I 2 C host controller that supports addition of this CRC.

## CRC for I 2 C Transactions

The CRC feature is used to detect corrupt data written on the serializer's primary I 2 C control channel. Each I 2 C transaction has a corresponding CRC packet associated with it. If a CRC is detected, the command is not executed, and the transaction is reported as Not Acknowledge (NACK).

The MAX96792A CRC feature is enabled by setting fields CC\_CRC\_EN and CC\_CRC\_MSGCNTR\_OVR in register 0x300F.

## Message Counter for I 2 C Transactions

The message counter feature is used to detect missing or repeated I 2 C transactions. For every transaction, the message counter is incremented accordingly while a copy of the counter is maintained on both ends of the I 2 C link. If a mismatch between copies is found, then the transaction is rejected.

The MAX96792A message counter feature is enabled by setting fields CC\_MSGCNTR\_EN and CC\_CRC\_MSGCNTR\_OVR in register 0x300F.

## Enabling CRC for I 2 C and Message Counter

Following are the register writes to enable CRC for I 2 C and Message counter for primary I 2 C control channel.

(This only works with I 2 C host controller that supports CRC/Message counter.)

#DES I2C Address=0x98

#Enable CRC and Message Counter on DES

0x98,0x300F,0x07

## I 2 C Registers

Table 15 has registers that are needed to enable/disable primary and pass-through I 2 C channels.

Table 15. MAX96792A I 2 C Registers

| Register Address | Bits | POR | Decode |
| - | - | - | - |
| 0x01 | 7:4 | 0x00 | Bit [7]: Enables pass-through I 2 C Control Channel 2 (SDA2, SCL2) Bit [6]: Enables pass-through I 2 C Control Channel 1 (SDA1, SCL1) Bit [5]: Disables primary I 2 CControl Channel connection to SDA and SCL pins Bit [4]: Disables access to remote device Control Channel over GMSL3 Link A connection |
| 0x03 | 6 | 0x09 | Bit [6]: Enables swap of pass-through 1 assignment for pass-through 2 assignment |
| 0x03 | 2 | 0b0 | Bit [2]: Disables access to remote device Control Channel over GMSL3 Link B connection |
| 0x04 | 5:4 | 0b00 | Bit [5]: Disables pass-through channel 1 on GMSL3 LinkB Bit [4]: Disables pass-through channel 1 on GMSL3 Link A |
| 0x05 | 4 | 0b0 | Bit [4]: Disables pass-through channel 2 on GMSL3 Link A |
| 0x06 | 5:4 | 0b0 | Bit [5]: Disables pass-through channel 2 on GMSL3 LinkB Bit [4]: Enables I 2 C when set to a 1 or UART when set to a 0*** |
| 0x300F | 4:0 | 0x06 | Bit [4:3]: Message Counter Enable 0b00: Primary I 2 C/UART Control Channel 0b01: Pass-through I 2 C/UART Channel 1 0b10: Pass-through I 2 C/UART Channel 2 0b11: RSVD Bit [2]: Enables I 2 C/UART message counter* Bit [1]: Enables I 2 C/UART CRC packeting* Bit [0]: Enables manual override of I 2 C CRC or message counter configuration** |
| 0x3008 | 0 | 0x00 | Bit [0]: Resets Message Counter Value |
| 0x3009 | 1:0 | 0b00 | Bit [1]: Rests Reset Message Counter Error Count to 0 Bit [0]: Resets CRC Error Count to 0 |
| 0x300A | 7:0 | 0b000000 00 | Bits [7:0] Reads I 2 C/UART CRC Value |
| 0x300B | 7:0 | 0b000000 00 | Bits [7:0] Reads I 2 C/UART Message Counter LowBits |
| 0x300C | 7:0 | 0b000000 00 | Bits [7:0] Reads I 2 C/UART Message Counter High Bits |

| 0x300D | 7:0 | 0b000000 00 | Bits [7:0] Reads number of I 2 C/UART CRC errors |
| - | - | - | - |
| 0x300E | 7:0 | 0b000000 00 | Bits [7:0] Reads number I 2 C/UART Message Counter errors |

## Enabling I 2 C Pass-Though Channels

When enabling an I 2 C pass-through channel, other MFP functions must be disabled first.

With the MAX96792A, the user can bring out the first pass-through I 2 C channel (SDA1\_RX1/SCL1\_TX1) on MFP0/MFP1 or MFP5/6. The second pass-through I 2 C channel (SDA2\_RX2/SCL2\_TX2) can also be programmed on MFP0/MFP1 or MFP5/6. Pass-through channels are enabled by setting the fields IIC\_1\_EN and IIC\_2\_EN in register 0x1.

## Control Channel Programming Example

The following example shows the register writes needed to enable I 2 C pass-through channel 1 on the MAX96792A.

#DES I2C Address=0x98

#SER I2C Address=0x80

#Enable I2C Pass-through channel 1 on DES

0x98,0x0001,0x42

#Disable UART Pass-through channel 1 on DES

0x98,0x0003,0x43

#Enable I2C Pass-through channel 1 on SER

0x80,0x0001,0x48

## I 2 C Broadcasting

## Overview

When transmitting to a multiple-link input deserializer or multiple deserializers, each device on the serializer side requires a unique address for individual programming and identification. Through I 2 C translation and address reassignment, each serializer and image sensor can have both a unique address and a broadcasting address. This allows for selective programming of each device and the ability to broadcast commands to all devices simultaneously. When broadcasting, if any remote GMSL I 2 C port acknowledges the packet, it acknowledges for all remote GMSL I 2 C ports.

Note : When making changes to any of the serializer's or deserializer's I 2 C configuration, such as enabling or disabling an I 2 C port, at least a 10µs delay from the write ACK to the next transaction is required.

An example of I 2 C broadcasting is discussed in the following section. Two equivalent camera modules, including an image sensor and GMSL3 serializer with the same respective addresses, are connected to two GMSL3 deserializers with different device addresses. Each of the camera modules comprises a serializer at the default I 2 C address 0x80 and an image sensor at address 0x20.

Figure 8. I 2 C Interfaced Camera-Module System with Default Address Settings and Dual Deserializer

<!-- image -->

## I 2 C Broadcasting Technique

The I 2 C broadcasting technique helps to communicate with multiple camera-serializer modules with a single microcontroller, which in turn streamlines the transmission process.

## The general procedure is to:

- Isolate a single camera/serializer module for remote I 2 C access, meaning no other device with the same address should be connected to the I 2 C data line.
- Change the serializer address to a unique address.
- Modify the first I 2 C address translation register with a common source address but the unique destination address. This is to streamline the interface with the serializer.
- Modify the second I 2 C address translation register with a unique source address but the default image sensor addresses for the destination address. This is to streamline the interface with the image sensor.
- Repeat this process for each camera serializer module.

Note : When making changes to any of the serializer or deserializer's I 2 C configuration, such as enabling or disabling an I 2 C port, at least a 10µs delay from the write ACK to the next transaction is required.

## I 2 C Broadcasting GMSL3 Use Case Example

The procedure for the I 2 C broadcasting example is as follows:

- Isolate camera module 1 by disabling camera module 2's GMSL link (RESET\_LINK = 1).
- Change the serializer device address in camera module 1 from 0x80 to 0x82. This is done with a register write to DEV\_ADDR[6:0] located in REG0.
- Modify the first address translation register in this serializer to give a broadcast address (0xC4) to the serializer. Program 0xC4 into the source register SRC\_A[6:0], and 0x82 in the destination register DST\_A[6:0]. Thus, for the serializer in camera module 1, anything sent to address 0xC4 is sent to address 0x82 instead.

- Modify the second translation register in this serializer to give a unique address to the image sensor. Program 0x22 into the source register SRC\_B[6:0] and 0x20 into the destination register DST\_B[6:0]. Thus, for the serializer in camera module 1, anything sent to address 0x22 is sent to address 0x20 instead.
- Isolate camera module 2 by disabling camera module 1's GMSL link (RESET\_LINK = 1) and enabling camera 2's GMSL link (RESET\_LINK = 0).
- Change the serializer device address in camera module 2 from 0x80 to 0x84. This is done with a register write to DEV\_ADDR[6:0] located in REG0.
- Modify the first address translation register in this serializer to give a broadcast address (0xC4) to the serializer. Program 0xC4 into the source register SRC\_A[6:0] and 0x84 in the destination register DST\_A[6:0]. Thus, for the serializer in camera module 2, anything sent to address 0xC4 is sent to address 0x84 instead.
- Modify the second translation register in this serializer to give a unique address to the image sensor. Program 0x24 into the source register SRC\_B[6:0] and 0x20 into the destination register DST\_B[6:0]. Thus, for the serializer in camera module 2, anything sent to address 0x24 is sent to address 0x20 instead.
- Now, enable all the links for remote primary I 2 C port access.
- All devices should be present on the I 2 C bus. Continue with any additional required system configuration.

Figure 9. Two Camera-Module System with Translated Address Settings and Dual Deserializer

<!-- image -->

Table 16. I 2 C Broadcasting Example -Serializer

| Old I 2 C Address | NewI 2 CAddress | SRC_A (SER, 0x42) | DST_A (SER, 0x43) | Sink Devices |
| - | - | - | - | - |
| 0x80 | 0x82 | 0xC4 | 0x82 | Serializer in Camera Module 1 |
| 0x80 | 0x84 | 0xC4 | 0x84 | Serializer in Camera Module 2 |

0 shows how the serializers are assigned a single device address to allow writes to all devices as a broadcast. This allows I 2 C host controller to broadcast with address 0xC4.

Table 17. I 2 C Broadcasting Example - Image Sensor

| Old I 2 C Address | NewI 2 CAddress | SRC_B (SER, 0x44) | DST_B (SER, 0x45) | Sink Devices |
| - | - | - | - | - |
| 0x20 | 0x22 | 0x22 | 0x20 | Serializer in Camera Module 1 |

| 0x20 | 0x24 | 0x24 | 0x20 | Serializer in Camera Module 2 |
| - | - | - | - | - |

Table 17 shows how each image sensor is assigned a unique device address. This allows I 2 C host controller to isolate I 2 C commands to only one image sensor.

## I 2 C Broadcasting Programming Example

This script sets up the I 2 C broadcasting as shown in Figure 9 .

#DES I2C Address=0x98

- # Disable GMSL Link B

0x98,0x0013,0x1

- # Change I2C address for this Link A serializer

0x80,0x0000,0x82

- # Set Ser source to 0xC4

0x82,0x0042,0xC4

- # Set Ser destination to 0x82

0x82,0x0043,0x82

- # Set Image sensor source to 0x22

0x82,0x0044,0x22

- # Set Image sensor destination to 0x20

0x82,0x0045,0x20

- # Enable GMSL Link B

0x98,0x0013,0x10

- # Disable GMSL Link A

0x98,0x0010,0x51

- # Change I2C address for this Link B serializer

0x80,0x0000,0x84

- # Set Ser source to 0xC4

0x84,0x0042,0xC4

- # Set Ser destination to 0x84

0x84,0x0043,0x84

- # Set Image sensor source to 0x24

0x84,0x0044,0x24

- # Set Image sensor destination to 0x20

0x84,0x0045,0x20

# Enable GMSL Link A

0x98,0x0010,0x31

## UART Control Channel

## Overview

The primary universal asynchronous receiver/transmitter (UART) control channel is used to provide access to both serializer and deserializer registers across the GMSL link. This provides flexibility where the registers for both serializer and deserializer are accessible from whichever side the main microcontroller resides (for camera applications, the main microcontroller typically resides on the deserializer side).

The pass-through UART channels are used to send UART data across the GMSL Link. The pass-through channels can access the remote-side devices connected through the corresponding pass-through ports but cannot access the serializer or deserializer registers.

Note : When making changes to any of the serializer's or deserializer's UART configuration, such as enabling or disabling an UART channels, a 10µs delay from the write ACK to the next transaction is required.

## Base Mode

Base mode allows the device registers of both the serializer and the deserializer to be accessed by the host microcontroller. It is the default mode for the primary UART control channel on power-up.

## Bypass Mode

In the bypass mode, both the serializer and deserializer ignore all UART commands from the microcontroller. The serializer/deserializer registers are not accessible and the microcontroller can freely communicate with any peripherals using its defined UART protocol. In this mode, the UART commands are still sent over the GMSL3 link. This mode prevents inadvertent programming of the serializer/deserializer registers and can be switched in and out of during normal operation.

## Port Access and Routing

The MFPs shown in Table 18 are used for the UART primary and pass-through channels.

Table 18. MAX96792A MFP Pins for UART

| MFP Pin | Default Function | UARTFunction #1 | UARTFunction #2 | Notes |
| - | - | - | - | - |
| MFP0 | GPIO0 | RX1 | RX2 | Enables UART pass- through by register |
| MFP1 | LOCK | TX1 | TX2 | Enables UART pass- through by register |
| MFP5 | RX1 | RX2 | N/A | Enables UART pass- through by register |
| MFP6 | TX1 | TX2 | N/A | Enables UART pass- through by register |

| MFP11 | SDA_RX or RX | N/A | N/A | I 2 C or UART function selected by CFG0 pin |
| - | - | - | - | - |
| MFP12 | SCL_TX or TX | N/A | N/A | I 2 C or UART function selected by CFG0 pin |

On power-up, the device should be set to UART mode by the CFG0 latch. The function names in this MFP table and ensuing UART sections assume the device has been configured for UART mode.

By default, the primary UART control channel lines are brought out on MFP11 and MFP12 for RX and TX, respectively. The user can disable the primary control channel's line access by setting field DIS\_LOCAL\_CC in register 0x01. One can also disable access to remote device control by setting field DIS\_REM\_CC in register 0x01.

## CRC for UART and Message Counter Transactions

The MAX96792A devices have the option to add CRC and a message counter to the UART interface. The interface protocols are the same as in legacy designs, but there are new bytes introduced in the packets to support CRC and a message counter. The ECU and SerDes device each keep a copy of a message counter, which increments each transaction. The message counter and CRC bytes are sent in each transaction to ensure data integrity. Features are available only on primary UART control channel, not supported for pass-through channels. Features are disabled by default and need to be enabled with register writes.

Note : These features can only be used with UART Host controller that supports addition of this CRC.

## CRC for UART Transactions

The CRC feature is used to detect corrupt data written on the UART control channel. Each UART transaction has a corresponding CRC packet associated with it. The host microcontroller must compute and send a CRC byte after each data byte.

- If the host microcontroller is writing to the serializer registers, then the serializer receives the data byte, calculates the CRC using an identical CRC engine, and verifies a match before accepting the data byte. If a mismatch is detected, then the write is not accepted, and the error counter is incremented.
- If the host microcontroller is reading the serializer registers, then the serializer calculates the CRC byte and appends it to the output data stream. The host microcontroller's CRC engine should then calculate its ow n CRC byte and compare it with the one received from the serializer to determine if there is a mismatch.

The MAX96792A CRC feature is enabled by setting fields CC\_CRC\_EN and CC\_CRC\_MSGCNTR\_OVR in register 0x300F.

## Message Counter for UART Transactions

The message counter feature is used to detect missing or repeated UART transactions. For every transaction, the message counter is incremented accordingly while a copy of the counter is maintained on both ends of the UART transaction. If a mismatch between copies is found, then the transaction is rejected.

The MAX96792A message counter feature is enabled by setting fields CC\_MSGCNTR\_EN and CC\_CRC\_MSGCNTR\_OVR in register 0x300F.

## Enabling CRC for UART and Message Counter

Following are the register writes to enable CRC for UART and Message counter for primary UART control channel. (It only works with UART Host controller that supports CRC/Message counter.)

#DES UART Address=0x98

## #Enable CRC and Message Counter on DES

0x98,0x300F,0x07

## UART Registers

The following table has registers that are needed to enable/disable primary and pass-through UART channels.

Table 19. MAX96792A UART Registers

| Register Address | Bits | POR | Decode |
| - | - | - | - |
| 0x01 | 5:4 | 0x00 | Bit [5]: Disables primary UART Control Channel connection to RX and TX pins Bit [4]: Disables access to remote device control-channel over GMSL3 Link A connection |
| 0x03 | 6:4 | 0x05 | Bit [6] Enables swap of pass-through 1 assignment for pass-through 2 assignment Bit [5]: Enables UART pass-through Channel 2 Bit [4]: Enables UART pass-through Channel 1 |
| 0x03 | 2 | 0b0 | Bit [2]: Disables access to remote device control channel over GMSL3 Link B connection |
| 0x04 | 5:4 | 0b00 | Bit [5]: Disables pass-through Channel 1 on GMSL3 LinkB Bit [4]: Disables pass-through Channel 1 on GMSL3 Link A |
| 0x05 | 4 | 0b0 | Bit [4]: Disables pass-through Channel 2 on GMSL3 Link A |
| 0x06 | 5:4 | 0b0 | Bit [5]: Disables pass-through Channel 2 on GMSL3 LinkB Bit [4]: UARTenabled when set to a 0*** |
| 0x300F | 4:0 | 0x06 | Bit [4:3]: Message Counter Enable 0b00: Primary I2C/UART Control Channel 0b01: Pass-through I2C/UART Channel 1 0b10: Pass-through I2C/UART Channel 2 0b11: RSVD Bit [2]: Enables I 2 C/UART message counter* Bit [1]: Enables I 2 C/UART CRC packeting* Bit [0]: Enables manual override of UART CRC or message counter configuration** |
| 0x3008 | 0 | 0x00 | Bit [0]: Resets Message Counter Value |
| 0x3009 | 1:0 | 0b00 | Bit [1]: Rests Reset Message Counter Error Count to 0 Bit [0]: Resets CRC Error Count to 0 |
| 0x300A | 7:0 | 0b000000 00 | Bits [7:0]: Reads I 2 C/UART CRC Value |
| 0x300B | 7:0 | 0b000000 00 | Bits [7:0]: Reads Message Counter LowBits |
| 0x300C | 7:0 | 0b000000 00 | Bits [7:0]: Reads Message Counter High Bits |
| 0x300D | 7:0 | 0b000000 00 | Bits [7:0]: Reads number of I 2 C/UART CRC errors |
| 0x300E | 7:0 | 0b000000 00 | Bits [7:0]: Reads number Message Counter errors |

*Only active when Bit [2] is also set to 1.

**If set to a 0, then CRC and message counter features are disabled.

***This bit is set according to the CFG0 pin value on power-up. Writing to this register is not recommended.

## Serial Peripheral Interface

## Overview

The SPI is available on the MAX96792A. Unlike I 2 C and UART, SPI cannot be used to modify any registers in either serializer or deserializer, it is only used to transfer SPI data across the GMSL link. Typical SPI use cases are to send commands for other devices or to stream data other than video data (e.g., for sensors). GMSL devices support SPI transmission rate up to 25MHz.

Figure 10 shows the GMSL SPI architecture. On each side of the link, the GMSL devices become part of a mainsubordinate pair and have transmit and receive buffers inside. On the local side, an internal SPI subordinate receives data from an external SPI main or microcontroller and transmits it across the serial link. On the remote side, the device receives the data from GMSL link and uses an internal SPI main to transmit the data to the external SPI main/subordinate devices.

Figure 10. GMSL3 SPI Architecture

<!-- image -->

## MFP/CFG Pin Setup for SPI

- Refer to the latest device data sheets for SPI MFP pins. Some MFP pins may have default alternate functions that must be disabled before enabling SPI. MFP status tool in the GMSL GUI can be used to verify the MFP functions

that are enabled/disabled. If any of the SPI pins are also used as CFG pins, do not let any external SPI devices pull the CFG pins up or down until the GMSL devices power up and the CFG pins are latched. Power on the GMSL parts with the external SPI main device not connected, or not pulling on the CFG pins, otherwise, the GMSL part boots up into an unwanted configuration.

- RO (Read Only) is an input bit that determines if the SPI subordinate is in read or write mode.
- BNE (Buffer Not Empty) is an output bit that shows the receive FIFO state. BNE is low when the buffer is empty; BNE is high when there is data in the buffer. This bit is used to determine the status of the buffer for data transfers and avoiding buffer overflow.

## SPI Setup Registers

The following table shows some of the important setup registers for enabling SPI. Register block in the data sheet has additional details for configuring the SPI main, subordinate, SCLK timings, etc.). See the programming script in the SPI Example with Register Writes section as an example.

Table 20. MAX96792A SPI Register Settings

| Register | BitfieldName | Bits | Default Value | Description |
| - | - | - | - | - |
| 0x170 | SPI_EN | 0 | 0 | 0 = SPI not enabled 1 = SPI enabled |
| 0x170 | MST_SLVN | 1 | 0 | 0 = SPI subordinate 1 = SPI main |
| 0x170 | SPI_IGNR_ID | 2 | 1 | 0 = Accepts packets with proper ID 1 = Ignores ID and accept all packets (recommended) |
| 0x172 | SPIM_SS1_ACT_H | 0 | 1 | 0 = SS1 is active low 1 = SS1 is active high |
| 0x172 | SPIM_SS2_ACT_H | 1 | 1 | 0 = SS2 is active low 1 = SS2 is active high |
| 0x176 | RWN_IO_EN | 0 | 0 | 0 = Do not bring ROout to MFP pin 1 = Bring out ROto MFP pin |
| 0x176 | BNE_IO_EN | 1 | 0 | 0 = Do not bring BNE out to MFP pin 1 = Bring out BNE to MFP pin |
| 0x176 | BNE | 5 | 0 | 0 = No bytes to read 1 = Bytes ready to read |
| 0x177 | SPI_TX_OVRFLW | 6 | 0 | 0 = No overflow 1 = Overflow |
| 0x177 | SPI_RX_OVRFLW | 7 | 0 | 0 = No overflow 1 = Overflow |

## SPI Initialization

Configure serializer and deserializer in the following order to initialize SPI (starting from the default values):

Configure SPI mode 0 or 3 on the serializer and deserializer.

Set SS output polarity (remote side).

Set the clock delay and SCLK rate high/low times (in number of 300MHz clocks).

Program the IO pin enables (BNE/RO/SS1/SS2).

Configure internal GMSL Main/Subordiante mode, SPI ID (if needed), and enable SPI.

## SPI Example with Register Writes

SPI Setup Example Script (0x80 is the serializer address, 0x98 is the deserializer address), assuming microcontroller or external SPI main is on serializer side.*

0x98,0x003,0x3  #disable pass-through UART 0x98,0x162,0x0  #select SPI link A on deserializer (SPI\_LINK\_SELECT). 0x80,0x170,0x9  #enable SPI, default set to subordinate, and ignore the SPI header ID 0x80,0x171,0x1D #default, sets SPI packet size and GMSL link scheduler priority. 0x80,0x172,0x0  #default, subordinate select (SS) is active low, SPI mode is 0. 0x80,0x173,0x0  #default, delay between assertion of subordinate select (SS) and SPI clock (SCLK) start 0x80,0x176,0x3  #enable RO and BNE 0x80,0x178,0x0  #default, timeout delay 0x98,0x170,0xB  #Enable SPI channel, set as main 0x98,0x171,0x1D #default, sets SPI packet size and GMSL link scheduler priority. 0x98,0x172,0x0  #default, subordinate select is active low, SPI mode is 0. 0x98,0x173,0x1E #default, delay between assertion of subordinate select and clock start. 0x98,0x174,0x1E #SPI clock low time 0x98,0x175,0x1E #SPI clock high time 0x98,0x176,0xC  #Enable subordinate select 1 (SS1) and 2 (SS2), RO and BNE not enabled 0x98,0x178,0x0  #SPI timeout delay

*If microcontroller or external SPI main is on Deserializer side, swap the Ser and Des register writes in the script.

Figure 11 and Figure 12 show MFP pins being used for SPI after running this script.

Figure 11. SPI MFP Pin Settings for Serializer

<!-- image -->

Figure 12. SPI MFP Pin Settings for Deserializer

<!-- image -->

## SPI Example using GMSL GUI and Evaluation Boards

- It is recommended to set the SCLK output rate equal or more than the SCLK input rate to avoid buffer overflow in the ser or des. The SCLK rate can be set using register writes.
- Disconnect external SPI main device or do not pull CFG pins on Ser and Des.
- Power up EV boards (ensure that VDDIO on the external SPI main device matches the VDDIO on GMSL Ser and Des)
- Start GMSL GUI.
- Load GMSL script to enable SPI.
- Reconnect external SPI main device.
- Set RO high and write 0xA0, 0xA4(0xA0-0xA3 are used for SPI ID selection, 0xA4 asserts SS1, 0xA5 asserts SS2, and 0xA6 de-asserts both SS1 and SS2).
- As a best practice, before starting SPI data transfer, check BNE to ensure that the buffer is empty. If BNE is high, there is data in the RX buffer that is ready to be read by the external SPI main device. Set RO high and write FF until BNE = 0.
- Set RO low and start the SPI data transfer.

## SPI With and Without Video Running

The SPI Tx FIFO is 16 bytes and Rx FIFO is 32 bytes. The following screenshots show the SPI oscilloscope probes on the SPI clock and data output (the receiving end at the deserializer). When there is no video through the GMSL link, the SPI data is transferred consistently without any delay, however when the GMSL link is utilized 90% by video data, there may be some intermittent pauses during the SPI data transmission. This is because video data has higher priority as compared to SPI data transfer. The 32-byte buffer compensates for this scheduling delay and makes continuous streaming of the data possible.

Figure 13. SPI Clock and Data at Final Output (at External SPI Subordinate), No Video on GMSL Link

<!-- image -->

Figure 14. SPI Clock and Data at Final Output (at External SPI Subordinate), 92% Video on GMSL Link

<!-- image -->

Data Integrity and Avoiding Buffer Overflow In general, SPI streams continuously and without having the SPI external main/generator read back any of the values. However, the techniques in this section are additional steps that are recommended to be implemented in the system to ensure that all the data is sent correctly.

After an SPI data byte is sent across the GMSL link, the GMSL device on the remote side sends the data out on the MFP pins. It also sends the data back across the link so that the external SPI main device can read back the data.

State of RO pin dictates direction of data movement.

- RO = 0:  Data transmitted between main and subordinate by MOSI
- RO = 1:  Data transmitted between subordinate and main by MISO, BNE is high if there are bytes in this buffer to be read back.

Note that the word 'read' in the name of the RO pin does not mean that it is an output pin; it is in fact an input pin that is toggled externally high or low depending on read or write operation.

It is recommended to limit the amount of 'Bytes in Transit' (bytes that have been sent but not received back) to 16. The external SPI main device can compute this value (= valid bytes sent -valid bytes read).

One way of doing this is to send the data in a group of 16 bytes or less. If more than 16 bytes are sent at a time, it is still possible (depending on timing) that all the data is sent properly but it is not possible to easily be sure that the data was sent properly.

Following is an example of transferring 4 bytes of SPI data across the GMSL link:

- RO is pulled high, and the A0 and A4 control commands are sent.
- RO is pulled low, and 4 bytes of SPI data (0x80, 0x04, 0x01, 0x47) are sent from the external SPI main device to the GMSL input side (serializer).
- The last three signals in the graph show SPI data output from the remote side of the link (Deserializer), and there may be some delay between the input and output of the SPI data across the GMSL link.
- RO is high, and the bytes are read back by the external SPI main device. Note : BNE is high which indicates that SPI data bytes from the external SPI subordinate are available to be read.

GMSL2SPIImplementation

<!-- image -->

## Figure 15. SPI Transmission Example

Each Rx and Tx SPI buffer has overflow detection logic with status bits that can be monitored by registers SPI\_TX\_OVRFLW and SPI\_RX\_OVRFLW.

## Frame Synchronization

## Overview

Frame synchronization (FSYNC) is used to align image frames sent from multiple sources in surround-view applications and is required for deserializer functions like concatenation. In FSYNC mode, the deserializer sends a sync signal to each serializer connected; the serializers then send the signal to the connected image sensor.

Video frame synchronization occurs by synchronizing the vertical sync (VS) signals of the various video streams at the image sensors. This is done on the serializer side of the link by enabling GPIO tunneling and selecting a GPIO to act as an output to the image sensor.

There are two types of FSYNC methods available on the GMSL3 CSI-2 deserializers: internal and external frame syncs. The internal frame sync indicates the GMSL3 CSI-2 deserializer generates the sync signal internally from its internal clock. The sync signal frequency must be specified in terms of the onboard crystal clock (25MHz) in the FSYNC period registers. The deserializer may be configured as a main that generates the FSYNC and outputs it on an MFP pin, or as a subordinate. If configured as a subordinate, it may accept an FSYNC output from another deserializer configured as the main.

With external frame sync, the GMSL3 CSI-2 deserializer forwards a sync signal generated by a system-on-chip (SoC). In the GMSL3 application, any of the serializer or deserializer general-purpose inputs/outputs (GPIOs) can be used as a sync signal input/output by using GPIO forwarding.

Figure 16. Frame Alignment (Without Frame Sync)

<!-- image -->

## Configuration

The frame synchronization can be enabled on any MFP of the serializer. This is done by making the selected MFP a generalpurpose output. The deserializer must be programmed to send the FSYNC signal to the selected MFP's RX\_ID to ensure the FSYNC signal is transmitted across the link. The deserializer programming is determined by whether the frame sync is generated externally by an SoC, or internally by the deserializer.

## Programming Example

## External FSYNC

The following example sets up Deserializer MFP8 to accept FYSNC signal from SoC/ECU and outputs on Serializer MFP8.

Figure 18. External Frame Sync Example

<!-- image -->

Figure 17. Frame Alignment (Frame Sync Enabled)

<!-- image -->

#DES I2C Address=0x98

#SER I2C Address=0x80

#SER MFP8 Outputs FSYNC

0x80,0x02D6,0x84 # GPIO RX Tunnel Enabled, 1MΩ Pull-Down

0x80,0x02D7,0x68 # Pull-up, Push-pull, TX\_ID=0x08

0x80,0x02D8,0x48 # RX\_ID=0x08

#DES MFP8 Accepts FYSNC Signal

0x98,0x03E0,0x08 # FSYNC mode set to external

0x98,0x03EF,0x86 # FYSNC enabled on Pipe Y and Z

0x98,0x02C8,0x83 # GPIO TX tunnel Enabled

0x98,0x02C9,0x68 # TX\_ID=0x08

0x98,0x02CA,0x48 # RX\_ID=0x08

## Power Manager and Sleep Mode

## Overview

The MAX96792A includes an integrated power manager that ensures the reliable and efficient operation of various power functions. The power manager controls the internal switched supply domains during the full sequence of power states so that the device powers up and down smoothly. During power-up, the power manager guards the device until the internal supplies have been validated and the digital core assumes normal operations. In all power modes, the power manger monitors power supplies for under and overvoltage conditions. In sleep mode, the power manager minimizes current consumption and can quickly restore device configurations after waking up.

Table 21. MAX96792A Power Manager and Sleep Mode Availability

| PartNumber | Power Manager | Sleep Mode |
| - | - | - |
| MAX96792A | Supported | Supported |

## Device Power Operation

The power manager block minimizes required user interaction while providing extensive diagnostic indicators. Power manager status registers can be polled for valid supply levels, and a system-level interrupt (ERRB=0) can be generated in the case of a device power failure.

The MAX96792A uses common power rails (VDD, VDD18, VTERM, and VDDIO) and an integrated internal VDD\_SW regulator.

Note : If the power manager sends an ERRB interrupt due to a power fail condition, check PWR0, PWR1, and other diagnostic registers to identify the source of the failure. Refer to the Voltage Monitoring section of the respective data sheet for additional details.

## Power Supplies

The MAX96792A shares a common set of power supply voltages that power universal functions such as the digital core, GMSL link circuitry, and GPIO. These power supplies are summarized as follows:

- VDD: The input voltage to the VDD rail can be between 1.0V and 1.2V. An Internal LDO regulates the voltage to 1.0V.
- VDD18 :1.8 V power rail.
- VTERM: 1.2 V power rail.
- VDDIO : 1.8 V or 3.3 V I/O power rail for I/O.
- VDD\_SW: (CAP\_VDD pin): Internal 1.0 V power rail that powers the digital core logic.

External power is supplied directly to VDD, VDD18, VTERM, and VDDIO, but the VDD\_SW (CAP\_VDD pin) just has external capacitors connected.

## Power Manager States

At device power-up, the power manager block automatically controls the power sequencing process. Power supplies can ramp in any order and do not need to be externally sequenced. When power is applied, the power manager senses the presence of each domain. When the voltage threshold is reached for all supplies, the power manager signals to the other device domains that power is stable and begins to transition into run mode.

The power manager state machine has four power states: boot, run, saved, and reset (power down/sleep). The power manager circuitry is in the 'always -on' V DD18 domain so that all power domains may be managed and monitored during the full sequence of power states. This architecture allows for a seamless resume from the sleep to run mode and draws minimal current. Retention memories are also powered by the VDD18 domain so that device configuration and register settings can be saved and restored.

Figure 19 shows the state diagram for the power manager.

Figure 19. Power Manager State Diagrams

<!-- image -->

## Reset (Power Down/Sleep)

Power down and sleep are two substates of the reset state.

The device enters the power-down state if the PWDNB pin is asserted (low), VDD\_sw falls below the internally set threshold, or if any other supply falls below the associated POR value. In power down, all registers in the digital core revert to default reset values. Power failure latches are retained unless VDD18 falls too low. De-asserting PWDNB (high) releases the chip from the power-down state and into the boot state.

Sleep is a low-power consumption state that preserves the configurations and settings saved in the previous state and enables a much faster return to running operation than from power down. When the device is in the run state, the system (µC/SoC) can initiate sleep state with an I 2 C/UART command (SLEEP = 1). Sleep mode is entered automatically after the retention memory is loaded following the SLEEP=1 command. In the sleep state, the VDD18 supply must be continuously maintained to ensure that previous configurations and settings are preserved. It is recommended that all other supplies be maintained during sleep mode to simplify the sleep and wake-up sequences.

## BOOT

The device can enter the boot state from reset after external supplies have ramped up or the device has resumed operation from sleep. In boot, all power switches are turned on, and all power manager subblocks are enabled. When all post-switch supplies are valid, the chip enters run state. The power manager has an inrush current control feature; in boot state, the core supply switches are turned on gradually.

## RUN

The run state is the normal operating mode of the device. The device enters run when all power supplies to the chip are valid. Once entering this state, the crystal begins to warm up, on-board calibration is initiated, and the GMSL handshake begins the process of establishing link lock.

## SAVED

Saved mode is initiated with an I 2 C/UART command (SLEEP = 1) while the device is in run mode. Before the power manager enters the saved state, the core saves the current device configuration and register values to retention memory. In the saved state, all power switches are turned off and the power manager blocks are disabled. The device enters the sleep state.

## Sleep Mode

Sleep mode provides a low power state from which prior configuration information is automatically loaded upon wakeup. This enables very fast recovery from low power sleep to full run operation by eliminating the need for the user to reprogram configuration registers as is required after a full power cycle.

In run mode (normal operation), writing (SLEEP=1) starts the process of saving device configuration and register settings. The power manager shuts down all internal power supplies, the clocks are disabled, and the chip enters the very low power consumption sleep state. VDD18 must remain stable to provide continuous power to the data retention memory, and it is recommended that all supplies be maintained in their nominal operating range.

## Sleep and Wake-Up Sequences

There are two ways to enable and wake up from sleep mode. Depending on the device (remote or local to microcontroller) that is desired to be in sleep mode, the following procedures can be used.

## Enable SLEEP Mode

- Remote device
- Write SLEEP = 1 to remote device
- Write RESET\_LINK = 1 to local device ( Note : Perform within 8ms after the SLEEP = 1 command)
- Local device
- Write register WAKE\_EN\_A = WAKE\_EN\_B = 0 to local device. ( Note : This prevents the local device from being woken up from the remote side.)
- Write RESET\_LINK = 1 to local device
- Write SLEEP = 1 to local device

## Wake-Up (Exit Sleep Mode):

- Remote device
- Write RESET\_LINK = 0 to local device (or power-up/wake-up the local device)
- Wait for LOCK = 1
- Write SLEEP = 0 to remote device ( Note : Perform within 8ms after LOCK = 1)
- Local device
- Perform a dummy I 2 C/UART transaction ( Note : This wakes up the device.)

- Wait 5ms
- Write SLEEP = 0 to local device
- Write RESET\_LINK = 0 to local device to enable the link

If devices at both ends of a GMSL link are sleeping, the host processor must initiate the wake-up sequence by waking up the local device first and waiting for link lock. The host can then immediately disable sleep mode in the remote device.

The opposite sequence is used when transitioning devices at both ends of a GMSL link into sleep mode. The host must first configure sleep mode in the remote device while the link is locked. It can then immediately place the local device in sleep mode.

## Sleep Mode Limitations

Sleep mode should not be used in conjunction with RESET\_ALL.

The GMSL3 family includes a global soft reset function called RESET\_ALL. This is a self-clearing reset command that is intended to reset all subsystems to their default configurations. However, if a device has previously gone through a sleep/wake cycle, issuing a RESET\_ALL resets the device and erroneously loads the contents of the retention memory that had been stored when the most recent SLEEP command was executed. As a result, the device 'resets' to the state that had been configured prior to entering sleep mode previously rather than recovering in a clean power-up default state. The most severe implication of this is that the (SLEEP=1) state is saved in the retention memory, so the device recovers from reset and immediately enters sleep mode.

Due to this described behavior, RESET\_ALL and sleep should never be used together.

## Not All Registers are Saved in Retention Memory

Most key registers corresponding to common device configuration are saved in retention memory. However, applications requiring extensive low-level configuration or infrequently used features may require writing to registers that are not saved in retention after resume from sleep. In these cases, full recovery from sleep mode to the pre-sleep device state requires some repeated register configuration following resume from sleep. Registers that are stored in retention memory are marked with '*' in th e register map in the data sheet.

## Register CRC

## Overview

This device includes a register CRC to alert if the device is accidentally placed into an undesired state. This is done by calculating a CRC value based on the state of the specific control reg isters' values. These control registers program certain device and system parameters such as, but not limited to, GMSL link speed, MIPI port configuration, and GPIO configuration. If any of these parameters are changed mid-operation, the device configuration changes and the ERRB output of the device is activated.

The period within the CRC calculations is programmable from 2ms to ~500ms.

## Usage Models

There are two usage modes to employ register CRC (basic and rolling). There is also a register block to skip specific registers from CRC calculation.

## Basic CRC

The basic mode simply calculates a CRC value during each 'CRC\_PERIOD' and checks that this value remains unchanged. The calculated CRC value is deposited in the REGCRC\_MSB/LSB registers. Errors are indicated on the interrupt pin, which can be enabled or disabled using the standard interrupt mechanism.

## Rolling CRC

The rolling CRC mode incorporates a rotating 2bit counter that is incremented each 'CRC\_PERIOD' so that the CRC value changes through four values in a repeating fashion. The calculated CRC value is deposited in the REGCRC\_MSB/LSB registers. In this mode, poll the CRC value to verify the CRC value is cycling through these four values and has not stopped working. ERRB is not indicated as the CRC value is changing periodically, and the usage mode is to have the user poll the CRC register.

## Skipping Registers from CRC Calculation

If desired, registers can be removed from the CRC calculation using SKIPX\_MSB[7:0] and SKIPX\_LSB[7:0]; where X = 0 to 7.

Note : The register CRC protection mechanism must be enabled as the final function on the chip (including all interrupt ERRB flags); no register writes to CRC protected registers can occur after enabling the register CRC, or the CRC is corrupted.

## System Implementation

Follow these steps to enable the Register CRC feature.

1. Configure SerDes link per use case. Program any 'SKIP' registers to avoid CRC calculation. Example: Skipping GPIO\_C register 0x02D8: SKIP0\_MSB=0x02, SKIP0\_LSB=0xD8.
2. Enable video.
3. Enable the REG CRC feature.
- a. Basic CRC
- i. Set REG\_CRC\_ERR\_OEN = 1b'1.
- ii. Set I2C\_WR\_COMPUTE = 0b'1.
- iii. Set CRC\_PERIOD[7] = 1'b1 (corresponds to a CRC period of ~250 ms).
- iv. Set PERIODIC\_COMPUTE = 1b'1.
- v. Set CHECK\_CRC bit = 1b'1.
- vi. Read calculated CRC MSB/LSB and store. Example: 'REGCRC\_Original', REGCRC\_MSB[7:0], REGCRC\_LSB[7:0]
- b. Rolling CRC
- i. Set GEN\_ROLLING\_CRC = 1'b1.
- ii. Follow steps for basic CRC mode.
1. Read calculated CRC MSB/LSB and store. Example: 'REGCRC\_Original', REGCRC\_MSB[7:0], REGCRC\_LSB[7:0].

2. There are four individual CRCs calculated automatically that should be checked per CRC\_PERIOD.
4. *If REG\_CRC\_ERR\_FLAG only asserts, do the following:
- a. Rewrite register values to get back to the original state.
- b. Read calculated CRC MSB/LSB.
- i. If new calculated C RC MSB/LSB = 'REGCRC\_Original', registers are back to the original state.
1. Do RESET\_CRC = 1'b1.
2. Continue system operation.
- ii. If new calculated CRC MSB/LSB ≠ 'REGCRC\_Original', a different register must have been written.
1. Restart the link.
2. Reconfigure the SerDes link.

*Events that trigger REG\_CRC\_FLAG may also simultaneously trigger other ERRB flags. Prioritize error handling accordingly.

## Register CRC Registers

Table 22. MAX96792A Register CRC Registers

| RegisterName | Register Function | Register Address |
| - | - | - |
| FS_INTR0 | Register CRC Error Flag to ERRB | 0x3010 |
| FS_INTR1 | Register CRC Error Flag | 0x3011 |
| REGCRC0 | Register CRC Feature Enable | 0x3000 |
| REGCRC1 | Register CRC Period | 0x3001 |
| REGCRC2 | Register CRC LSB | 0x3002 |
| REGCRC3 | RegisterCRCMSB | 0x3003 |
| REGCRC8 | Skip Register 0 LSB | 0x3030 |
| REGCRC9 | Skip Register0MSB | 0x3031 |
| REGCRC10 | Skip Register 1 LSB | 0x3032 |
| REGCRC11 | Skip Register1MSB | 0x3033 |
| REGCRC12 | Skip Register 2 LSB | 0x3034 |
| REGCRC13 | Skip Register2MSB | 0x3035 |
| REGCRC14 | Skip Register 3 LSB | 0x3036 |
| REGCRC15 | Skip Register3MSB | 0x3037 |
| REGCRC16 | Skip Register 4 LSB | 0x3038 |
| REGCRC17 | Skip Register4MSB | 0x3039 |
| REGCRC18 | Skip Register 5 LSB | 0x303A |
| REGCRC19 | Skip Register5MSB | 0x303B |
| REGCRC20 | Skip Register 6 LSB | 0x303C |
| REGCRC21 | Skip Register6MSB | 0x303D |
| REGCRC22 | Skip Register 7 LSB | 0x303E |

| REGCRC23 | Skip Register7MSB | 0x303F |
| - | - | - |

## Register CRC Protected Status Registers

There are video status registers that change logic levels depending on whether there is input video. It is recommended to reset the CRC value when system changes states (that is, with or without video running). Another option is to 'SKIP' these status registers.

Table 23. MAX96792A Video Status CRC Protected Registers

| Register | Bitfield(s) |
| - | - |
| VPRBS Y | VIDEO_LOCK, Pipe Y |
| VPRBS Z | VIDEO_LOCK, Pipe Z |
| BACKTOP1 | CSIPLLY_LOCK, Pipe Y |
| BACKTOP1 | CSIPLLZ_LOCK, Pipe Z |
| GPIOX: GPIO C | GPIO RECVED |
| INTR9 | ERR_RX_RECVED |

Note : Where X is the GPIO number. It is recommended to skip GPIO\_RECVED register from the CRC calculation.

## Register CRC Skip Example

Table 24. MAX96792A Video Status Register CRC Skip Registers

| Register | Bitfield(s) | Register Address | SKIPx_LSB | SKIPx_MSB |
| - | - | - | - | - |
| VPRBS Y | VIDEO_LOCK, Pipe Y | 0x1FC | 0xFC | 0x01 |
| VPRBS Z | VIDEO_LOCK, Pipe Z | 0x21C | 0x1C | 0x02 |
| BACKTOP1 | CSIPLLY_LOCK, Pipe Y | 0x308 | 0x08 | 0x03 |
| BACKTOP1 | CSIPLLZ_LOCK, Pipe Z | 0x308 | 0x08 | 0x03 |
| GPIOX: GPIO C | GPIO RECVED | Varies | Varies | Varies |
| INTR9 | ERR_RX_RECVED | 0x21 | 0x21 | 0x00 |

## Reference over Reverse

## Overview

All GMSL3 parts must receive an external clock for full function (typically through a crystal). Some serializers can get a reference clock through reference clock over reverse channel (RoR). In RoR, there is no need to connect a crystal next to the serializer because the deserializer is supplying the reference signal on the reverse channel of the GMSL link.

Using RoR instead of the crystal oscillator (XTAL) provides several advantages, including:

- Reduced system cost
- Increased reliability
- Reduced board area
- Simplified board layout

Note : RoR is a serializer function. Check the serializer user guide for more information.

Figure 20. RoR Block Diagram

<!-- image -->

The MAX96792A supports RoR mode and can send reference signal to a companion serializer that also supports RoR mode.

## Enabling RoR Mode by CFG Pins

The MAX96792A device automatically detects whether RoR feature is enabled, no additional deserializer configuration is required. Serializer selects between XTAL or RoR mode by CFG0. See the serializer user guide for more RoR information.

## GMSL Link Lock in RoR Mode

The GMSL link lock time in the RoR mode is same as crystal mode. Refer to the device data sheet for lock time specifications.

## RoR Jitter Considerations

While the RoR jitter does affect the serializer transmit signal, the jitter bandwidth is limited and can be tracked by the clock recovery circuit in the deserializer. The deserializer clock input source must meet the data sheet requirements for reference clock input jitter.

## Spread Spectrum Clocking

Spread Spectrum Clocking (SSC) is an alternate configuration for the GMSL link that helps with EMI. SSC is supported in RoR mode. If it is used, it is enabled only in the deserializer. The serializer clock follows the deserializer clock modulation and consequently, the serializer operates with a spread spectrum clock as well.

## Recovery After Loss of GMSL Link Lock

The PLL used to recover the clock from the reverse channel has a narrow bandwidth of approximately 1MHz. The narrow bandwidth makes it robust to glitches on the link. However, if the clock reference is lost, the link automatically resets and the RoR synchronization sequence is repeated to regain link lock. The time needed to relock is the same as the initial lock time.

## Power on Self-Test (LBIST/MBIST)

## Overview

POST runs on the chip during the power-up sequence and is turned off afterwards. During POST, a portion of the logic is tested using the logic built-in self-test (LBIST) and memories are tested using the memory built-in self-test (MBIST).

The runtime for POST is under 10ms and cannot be bypassed. Following POST, a status register contains a bit indicating pass/fail for LBIST and a bit for MBIST pass/fail. Although LBIST/MBIST testing may fail, the chip continues the bring-up operation, enabling continued functionality.

As LBIST and MBIST operate on multiple blocks, LBIST and MBIST pass/fail bits indicate that all LBIST subblocks or all MBIST memories passed. Therefore, a failure in one of the LBIST sub-blocks or one of the MBIST memories indicates that the entire LBIST or MBIST operation failed.

## Operation

POST cannot be bypassed. There are no configuration bits for this function. During start-up, do not attempt to configure the part until 15ms after power is applied. The status of the POST step is checked by reading the following table's register bit fields.

Note : If LBIST or MBIST fails, do not use the device (shut down the application).

Table 25. MAX96792A POST Status Registers

| Register | BitfieldName | Bits | Default Value | Decode |
| - | - | - | - | - |
| 0x3020 | POST_DONE | 7 | 0 | 0b0= POST did not run 0b1= POST is run |
|  | POST_MBIST_PASSED | 6 | 0 | 0b0= POST MBIST has failed 0b1= POST MBIST has passed |
|  | POST_LBIST_PASSED | 5 | 0 | 0b0= POST LBIST has failed 0b1= POST LBIST has passed |

## Bandwidth Efficiency Optimization

## Overview

Before implementing a new design, it is critical to do bandwidth (BW) calculations to verify that the right devices and settings are used. If this is not done, it is possible that data is lost or corrupted. Although the MAX96792A family can transmit at 3Gbps, 6Gbps, or 12Gbps depending on part number and configuration, the maximum allowable video payload is smaller due to the overhead of the GMSL link. The video payload should not exceed the values shown in this table.

Table 26. GMSL3 Maximum Video Payloads

| GMSL3 Mode | MaximumVideo Payload |
| - | - |
| 3Gbps Mode (NRZ) | 2.6Gbps (2600Mbps) |
| 6Gbps Mode (NRZ) | 5.2Gbps (5200Mbps) |
| 12Gbps Mode (PAM4*) | 9.7Gbps (9700Mbps) |

## Calculating Bandwidth

The basic video payload can be calculated using the following equations:

𝐿𝐴𝑁𝐸\_𝐶𝑁𝑇 × 𝐿𝐴𝑁𝐸\_𝑅𝐴𝑇𝐸

<!-- formula-not-decoded -->

𝑉𝑖𝑑𝑒𝑜 𝑃𝑎𝑦𝑙𝑜𝑎𝑑 = 𝑃𝐶𝐿𝐾 × 𝑏𝑝𝑝

Note : (1) Htotal and Vtotal must include the horizontal and vertical blanking. (2) Use a BPP of 9 when calculating the BW for 8BPP datatypes. This is the minimum BPP required for the video pipe.

If the lane speeds on the MIPI receiver are fast enough to handle the video payload, the part should not overflow. After calculating the video payload, overhead is added to calculate the total GMSL bandwidth.

𝑉𝑖𝑑𝑒𝑜 𝐵𝑊 = [(𝑣𝑖𝑑𝑒𝑜 𝑝𝑎𝑦𝑙𝑜𝑎𝑑) + (𝑣𝑖𝑑𝑒𝑜 𝑝𝑎𝑐𝑘𝑒𝑡 ℎ𝑒𝑎𝑑𝑒𝑟) + (𝑣𝑖𝑑𝑒𝑜 𝑝𝑖𝑥𝑒𝑙 𝐶𝑅𝐶)] × (9𝑏10𝑏 𝑒𝑛𝑐𝑜𝑑𝑖𝑛𝑔) × (𝑠𝑦𝑛𝑐 𝑤𝑜𝑟𝑑𝑠) × (𝑓𝑜𝑟𝑤𝑎𝑟𝑑 𝑒𝑟𝑟𝑜𝑟 𝑐𝑜𝑟𝑟𝑒𝑐𝑡𝑖𝑜𝑛) ∗

<!-- formula-not-decoded -->

The majority of GMSL3 serial link bandwidth comprises video transmission. The total link bandwidth consumed by video is derived from the incoming video stream and calculated by multiplying the pixel clock (PCLK) expressed in MHz, BPP, and GMSL3 link overhead factors. Note that control channel features (e.g., GPIO, SPI) affect link bandwidth consumption and must be considered if enabled.

∗ Only applies when GMSL FEC is enabled. Bandwidth utilization for all control channel and side channel communication increases by 6.7% when FEC is enabled. FEC is optional for GMSL2 operation.

Note : FEC is mandatory when operating in GMSL3 12Gbps mode.

## Optimizing Bandwidth

Data can be manipulated over the GMSL link to utilize the bandwidth more efficiently. The easiest way to optimize the bandwidth consumption is by using tunneling mode. In tunneling mode, all BPPs are forced to 24 regardless of datatype and this allows for the PCLK and overall bandwidth to be reduced. Another common way of optimizing the bandwidth is by double or tripling the BPP. When transmitting an 8BPP datatype at 16BPP or 24BPP, less bandwidth is consumed for the same reason as when using tunneling mode. With regards to bandwidth, zero padding has the opposite effect compared to what doubling or tripling has. Zero padding always consumes more bandwidth so this method of data manipulation should only be used when necessary.

## Bandwidth Optimization Example

The GMSL GUI has a very useful tool called Bandwidth Calculator that is used for calculating the total GMSL bandwidth consumed by the link. The following example compares the tool's calculations between identical pixel mode links with and without utilizing double mode.

Case 1: Transmitting four lanes of RAW8 data at 1100Mbps/lane without doubling the BPP

- RAW8 datatype, without doubling, gives a total GMSL BW of roughly 5,829Mbps.
- Note that the pipe BPP is 9 instead of 8. This is the minimum BPP supported on the pipe.

Figure 21. Bandwidth Calculations without Doubling

<!-- image -->

Case 2: Transmitting four lanes of RAW8 data at 1100Mbps/lane with doubling the BPP to 16

- RAW8 datatype, with doubling, gives a total GMSL BW of roughly 5,064Mbps.
- Doubling the BPP saved over 750Mbps worth of BW
- Note that the pipe BPP is 16, confirming that RAW8 was doubled.

Figure 22. Bandwidth Calculations with Doubling

<!-- image -->

## MIPI Packet Counter

## Overview

The MIPI packet count registers are used to determine whether MIPI data is flowing. This is usually done as a debugging step if the video is not being received.

## MIPI Packet Counter Registers

Each GMSL link has a built-in, 8-bit received packet counter. Within the MIPI PHY/Controller there are packet counters implemented that can be used to verify data is being transferred within the serializer and deserializer. Sequential reads returning different values indicate that data is being transmitted by the associated MIPI controller, PHY, or function.

The MAX96792A has packet counters for MIPI Controller and PHY.

Table 27. MAX96792A MIPI Counter Registers

| Register | Bits | Default Value | Description | Decode |
| - | - | - | - | - |
| 0x342 | 7:4 | 0x00 | Packet count of CSI-2 Controller 2 | 0bXXXx: Toggling bits indicate MIPI data is active on the Controller 2 |
|  | 3:0 | 0x00 | Packet count of CSI-2 Controller 1 | 0bXXXx: Toggling bits indicate MIPI data is active on the Controller 1 |
| 0x343 | 7:4 | 0x00 | Packet count of CSI-2 duplicate Controller 2 | 0bXXXx: Toggling bits indicate MIPI data is active on the duplicate Controller 2 |

|  | 3:0 | 0x00 | Packet count of CSI-2 duplicate Controller 1 | 0bXXXx: Toggling bits indicate MIPI data is active on the duplicate Controller 1 |
| - | - | - | - | - |
| 0x344 | 7:4 | 0x00 | Packet count of MIPI PHY 1 | 0bXXXx: Toggling bits indicate MIPI data is active on PHY 1 |
| 0x344 | 3:0 | 0x00 | Packet count of MIPI PHY 0 | 0bXXXx: Toggling bits indicate MIPI data is active on PHY 0 |
| 0x345 | 7:4 | 0x00 | Packet count of MIPI PHY 3 | 0bXXXx: Toggling bits indicate MIPI data is active on PHY 3 |
| 0x345 | 3:0 | 0x00 | Packet count of MIPI PHY 2 | 0bXXXx: Toggling bits indicate MIPI data is active on PHY 2 |

## Packet Counter Example

The following example demonstrates the use case of the MIPI Packet counters.

Setup:  MAX96793 and MAX96792A with SV4E Introspect Generator and Analyzer.

- Connect the SV4E Introspect generator to the MAX96793.
- Connect Link A of the MAX96792A to the MAX96793.
- Generate a CSI\_RGB888 Pattern on the Introspect Generator.
- Check PCLKDET on the MAX96793 and video lock on the MAX96792A.
- Now check registers 0x38D, 0x38E, 0x390 on the MAX96793 to check if bits are toggling.
- Now check registers 0x342, 0x344 and 0x345 on the MAX96792A to check if bits are toggling.
- If the bits are not toggling, then check the parts configuration.

## HSYNC, VSYNC, DE (HVD) Outputs and Counters

## Overview

The GMSL3 CSI-2 deserializers are capable of outputting the VS or DE signals from the video pipe data streams. The MFP pin can be selected to output from the video pipe.

GPIOs generally multiplex with multiple functions. Therefore, to output sync pulses, the default or higher-priority GPIO function(s) of the above pins must be disabled.

<!-- image -->

Figure 23. HS, VS, and DE Outputs from GPIOs

The MAX96792A can output VS or DE signals on MFP0 or MFP3 pins.

Table 28. MAX96792A Sync Pulse Output Registers

| Register | BitfieldName | Bits | Default Value | Decode |
| - | - | - | - | - |
| 0x540 | VS_OUT1 | 7:5 | 0b000 | 0b001=Pipe Y 0b010=Pipe Z |
| 0x541 | VS_OUT2 | 7:5 | 0b000 | 0b001=Pipe Y 0b010=Pipe Z |
| 0x542 | HS_OUT1 | 7:5 | 0b000 | 0b001=Pipe Y 0b010=Pipe Z |

Alternatively, sync pulse signals can be monitored through registers. Registers 0x575 contain status flags indicating the detection of DE/HS/VS signals for each video pipe. The polarity of the HS/VS signals is accessed in the same register. HVD counters may also be read to verify the pipe count values match the expected video input values. Additionally, comparators may be set up and enabled to flag dropped frames or lines as errors. See Table 29 for additional information.

Table 29. MAX96792A Sync Signal Status Registers

| Register | BitfieldName | Bits | Default Value | Decode |
| - | - | - | - | - |
| 0x575 | DE_DET_Y, VS_DET_Y, HS_DET_Y | 6:4 | 0b000 | Bit 6: DE Activity on Pipe Y 0b0=No activity present 0b1=Active DE Signal Bit 5: VS Activity on Pipe Y 0b0=No activity present 0b1=Active VS Signal Bit 4: HS Activity on Pipe Y 0b0=No activity present 0b1=Active HS Signal |
| 0x575 | VS_POL_Y, HS_POL_Y | 1:0 | 0b00 | Bit 1: VS Polarity Status on Pipe Y 0b0=Active low 0b1=Active high Bit 0: HS Polarity Status on Pipe Y 0b0=Active low 0b1=Active high |
| 0x576 | DE_DET_Z, VS_DET_Z, HS_DET_Z | 6:4 | 0b000 | Bit 6: DE Activity on Pipe Z 0b0=No activity present 0b1=Active DE Signal Bit 5: VS Activity on Pipe Z 0b0=No activity present 0b1=Active VS Signal |

|  |  |  | Bit 4: HS Activity on Pipe Z 0b0=No activity present 0b1=Active HS Signal |
| - | - | - | - |
| 0x576 | VS_POL_Z, HS_POL_Z | 1:0 | Bit 1: VS Polarity Status on Pipe Y 0b0=Active low 0b1=Active high Bit 0: HS Polarity Status on Pipe Y 0b0=Active low 0b1=Active high |

## Programming Example

#DES I2C Address=0x98

#Enable VS\_OUT2 on MFP0 from Pipe Y

0x98,0x0540,0x20

Enable HS\_OUT1 on MFP3 from Pipe Y

0x98,0x0542,0x80

## Error Flags

## Overview

The device contains many internal error detection mechanisms to alert the system or user of any issues. Error flags are register bits that can be checked to see if an error has occurred.

The error bar (ERRB) pin is an MFP pin that logically NORs many of the errors. Whether an error is included in the ERRB output depends on if its output-enable (OEN) bitfield is set high. Most OENs are high by default.

Figure 24. MAX96792A ERRB Reporting Flow

<!-- image -->

## Device Error Flags

The MAX96792A ERRB pin (active low) is available on MFP4 and is enabled by default. In addition, register bitfield ERROR (register 0x13 bit 2) goes HIGH when device has an error. Table 30 below lists all the error flags in the MAX96792A.

Table 30. MAX96792A Error Flags Table

| Error Flag | Error Description |
| - | - |
| DEC_ERR_FLAG | Errors detected in GMSL packet on Link A |
| DEC_ERR_FLAG_B | Errors detected in GMSL packet on Link B |
| IDLE_ERR_FLAG | Idle-Word Error Flag on Link A |
| IDLE_ERR_FLAG_B | Idle-Word Error Flag on Link B |
| LFLT_INT | Line-Fault Interrupt Asserted when either one of line-fault monitors indicates a fault status |
| MEM_INT_ERR_FLAG | Memory Error Flag |
| REM_ERR_FLAG | Received remote side error status |
| PHY_INT_A | PHY interrupt on Link A |
| PHY_INT_B | PHY interrupt on Link B |
| WM_ERR_FLAG | Watermark Error Flag |
| PKT_CNT_FLAG | Packet Count Error Flag onLink A |
| PKT_CNT_FLAG_B | Packet Count Error Flag onLink B |
| RT_CNT_FLAG | ARQ Retransmission Event Flag for Link A |
| RT_CNT_FLAG_B | ARQ Retransmission Event Flag for Link B |
| MAX_RT_FLAG | ARQ Maximum Retransmission Event Flag for Link B |
| MAX_RT_FLAG_B | ARQ Maximum Retransmission Event Flag for Link B |
| FEC_RX_ERR_FLAG | FEC Receive Errors Flag on Link A |
| FEC_RX_ERR_FLAG_B | FEC Receive Errors Flag on Link B |
| EOM_ERR_FLAG_A | Eye opening monitor Error Flag on Link A |
| EOM_ERR_FLAG_B | Eye opening monitor Error Flag on Link B |
| VID_PXL_CRC_ERROR | GMSL Packet CRC Error Flag |
| VPRBS_ERR_FLAG | Video PRBS Error Flag |
| LCRC_ERR_FLAG | Line CRC Error Flag |
| FSYNC_ERR_FLAG | Frame Synchronization Error Flag |
| VDDBAD_INT_FLAG | Power Supply Error Flag: Internal LDOUnder Voltage Error |
| VDDCMP_INT_FLAG | Power Supply Error Flag: VDD18, VDDIO, CAP_VDD and VTERM Under Voltage Error |
| VDD_OV_FLAG | Power Supply Error Flag: VDD Overvoltage Flag |
| VDD18_OV_FLAG | Power Supply Error Flag: VDD18 Overvoltage Flag |
| MEM_ECC_ERR1_INT | 2-Bit Uncorrectable Memory ECC Error Flag |
| MEM_ECC_ERR2_INT | 1-Bit Uncorrectable Memory ECC Error Flag |
| EFUSE_CRC_ERR_FLAG | An issue with the device EFUSE has occurred, the device should no longer be used. |
| RTTN_CRC_INT | Retention Memory Restore CRC Error Flag |
| I2C_UART_ CRC_ERR_INT | I 2 C/UART CRC error flag. Asserted when CRC byte sent does not match calculated value. |
| I2C_UART_MSGCNTR_ ERR_INT | I 2 C/UART message counter error flag. Asserted when two message counter bytes sent do not match expected count value. |
| VIDEO_MEM_OVERFLOW | Backtop Memory Overflow Error Flag |

| LOSS_OF_LOCK_FLAG | Loss of Lock Detection Error Flag |
| - | - |
| VID_OVERFLOW_FLAG | Video Pipe Overflow Error Flag |
| TUN_ECC_CORR_ERR | Tunnel Mode: Correctable errors on DPHY ECC or CPHY header CRC Error Flag |
| TUN_ECC_UNCORR_ERR | Tunnel Mode: Uncorrectable errors on DPHY ECC or CPHY header CRC Error Flag |
| TUN_DATA_CRC_ERR | Tunnel Mode: DPHY/CPHY Data CRC Error Flag Error Flag |
| CMD_OVERFLOW2 | CommandFIFOoverflow occurred on Pipe Y |
| CMD_OVERFLOW3 | CommandFIFOoverflow occurred on Pipe Z |
| CMP_STATUS | V DD18 , V DDIO , and V DD_SW Voltage Error |
| LMO_Y | Line memoryoverflow occurred on Pipe Y |
| LMO_Z | Line memoryoverflow occurred on Pipe Z |
| VID_SEQ_ERR | Video RX sequence error detection for Pipe Y |
| VID_SEQ_ERR | Video RX sequence error detection for Pipe Z |
| STATUS | MIPI Tx Status Register: The register is split into decode segments: Bit [0] SYNC modeenable Bit [1] Video sync flag Bit [2] Loss of video sync flag Bit [3] Tunneling mode: DPHY ECC (correctable) Bit [4] Tunneling mode: DPHY ECC (uncorrectable) Bit [5] Tunneling mode: DPHY data CRC error |

## General-Purpose Input and Output

## Overview

This section explains the GPIO function of MFP pins. The GPIO blocks communicate and regenerate state changes of GPIO pins from one side of the serial link to the other. An input GPIO value on one side of the GMSL link may be sent to any of the GPIO outputs on the opposite side of the link.

Depending on the pin, they can be used as either full or partial GPIO pins or for other functionality (e.g., I 2 C, LOCK, ERRB, etc.). Refer to the data sheets for additional details on GPIO capabilities and default states after power-up.

The MAX96792A family has 12 MFPs, refer to the data sheet for full details.

## Operation

GPIO pin mapping is coordinated across the serial link through GPIO 'pin ID' assignments. Each GPIO input is assigned a pin ID that is included in the packet sent across the serial link and corresponds with a GPIO output. By default, the GPIO mapping is GPIO0 to GPIO0, GPIO1 to GPIO1, GPIO2 to GPIO2, etc. The GPIO mappings can be changed through registers.

The MAX96792A uses 5-bit pin IDs that can support mapping up to 32 GPIO pins. Note that the usable number of GPIOs is limited by the specific GPIO pinout. Each GPIO is controlled by three registers: GPIO\_A, GPIO\_B, and GPIO\_C. In the register documentation, the GPIO mapping is sequential (the first three GPIO registers correspond to GPIO0, then next three to GPIO1, etc.). Additional details related to these registers can be found in the GPIO Registers section of the respective data sheet.

When programming GPIOs, it is important to program the GPIO Rx before the GPIO Tx to avoid asynchronous initial states. For example, if Tx is low but Rx is high, the first transition of Tx from low to high is ignored by Rx as Rx is already high. All subsequent transitions are correctly observed.

Figure 25. GPIO Forwarding Example with a Transition from MFP3 to MFP0

<!-- image -->

Figure 26. GPIO Forwarding Timing Diagram

<!-- image -->

## MFP Capabilities: GPIO, GPI, GPO and ODO

The MAX96792A have thirteen MFPs; five of these MFPs are GPIO (general-purpose input or output), two are GPO (general-purpose output), four are GPI (general-purpose input) and two are GPI\_ODO (general-purpose input, open-drain output) which are reserved for the primary control channel. Table 31 shows the GPIO capabilities of each MFP.

Table 31. MAX96792A Multifunction (MFP) Capabilities

| PinName | Capability |
| - | - |
| MFP0 | GPIO0 |
| MFP1 | GPIO1 |
| MFP2 | GPO2 |
| MFP3 | GPO3 |
| MFP4 | GPIO4 |
| MFP5 | GPIO5 |
| MFP6 | GPIO6 |
| MFP7 | GPI7 |
| MFP8 | GPI8 |
| MFP9 | GPI9 |
| MFP10 | GPI10 |
| MFP11 | GPI11_ODO11 |
| MFP12 | GPI12_ODO12 |

## GPIO Pull-Up and Pull-Down Resistor Setup

Each GPIO can be programmed to have either a pull-up, pull-down, or no resistor. The pull-up or pull-down resistance can be set to either 40kΩ or 1MΩ.

The resistor is configured with the PULL\_UPDN\_SEL[1:0] register:

- 00: No resistor
- 01: Pull-up resistor
- 10: Pull-down resistor
- 11: Reserved

The resistance value of the resistor is set using the RES\_CFG register:

- 0: 40 kΩ
- 1: 1 MΩ

## GPIO Output Driver Setup

The GPIO output driver can be enabled or disabled. When enabled, the output driver can be configured to be either open-drain or push-pull. The output driver is enabled by writing GPIO\_OUT\_DIS = 0 and disabled by writing GPIO\_OUT\_DIS = 1. The output driver is configured for the open-drain mode (i.e., NMOS output driver enabled) by writing OUT\_TYPE = 0 and for push-pull mode (i.e., both NMOS and PMOS output driver enabled) by writing OUT\_TYPE = 1.

## Configuring GPIO Forwarding

GPIO forwarding is the transmission and regeneration of state changes of GPIO pins on the local side of the serial link to the corresponding GPIO pins on the remote side. To forward the pin value, the local and remote side GPIOs must be properly configured. Each GPIO has configurable registers GPIO\_TX\_ID and GPIO\_RX\_ID used for mapping GPIO pins across the serial link. Note that this configuration applies to both the serializer-to-deserializer and deserializer-to-serializer communications.

Configuring Input GPIO:

- Set GPIO\_TX\_ID with a value from 0 to 31 to assign the GPIO pin ID.
- Write GPIO\_TX\_EN = 1 to enable the GPIO transmit block.

Configuring Output GPIO:

- Set GPIO\_RX\_ID with a value from 0 to 31 to assign the GPIO pin ID. This must be the same value used for GPIO\_TX\_ID to map the input and output GPIO pins.
- Write GPIO\_RX\_EN = 1 to enable the GPIO receive block for the GPIO pin.

By default, the GPIO\_TX\_ID and GPIO\_RX\_ID are the same value as the GPIO number. For example, the default GPIO\_TX\_ID and GPIO\_RX\_ID values for GPIO1 is 1. Accordingly, GPIO1 is mapped to GPIO1 on the opposite side of the serial link by default.

## GPIO Broadcasting

The same concept of GPIO forwarding can be configured so that a transition on a single GPIO input is mapped to multiple GPIO outputs (broadcasting). To do this, set the GPIO\_TX\_ID of the input GPIO to the same GPIO\_RX\_ID of multiple output GPIO pins. Figure 27 is an example of this configuration.

Figure 27. GPIO Broadcasting

<!-- image -->

## GPIO Delay Compensation

In the nondelay-compensated mode (default), the GPI transition is sent as fast as possible across the link, based on priority and available link bandwidth. As a result, there is a variable delay between an input transition and the subsequent transition on the other side of the GMSL3 link. Delay compensation can be used to ensure that the timing delay between input transition and output transition is constant. Table 32 shows the typical values and the next table's registers show how to set delay compensation.

Table 32. GPIO (with/without) Delay Compensation Values

| Direction | Delay Compensation | Delay |
| - | - | - |
| GPIO Forwarding from Serializer to Deserializer | 0 | 1us |
|  | 1 | 3.5us (default) |
| GPIO Forwarding from Deserializer to Serializer | 0 | 6us |
| GPIO Forwarding from Deserializer to Serializer | 1 | 15us (default) |

Table 33. MAX96792A GPIO Delay Compensation Delay Registers

| Register | BitfieldName | Bits | Default Value | Decode |
| - | - | - | - | - |
| 0x30 | GPIO_FWD_CDLY | 5:0 | 0b000001 | Bit [5:0]: 0bxxxxxx Compensation delay multiplier for the forward direction. This must be the same value as GPIO_FWD_CDLY of the chip on the other side of the link. Total delay is the (value + 1) multiplied by 1.7μs. Default delay is 3.4μs. |
| 0x31 | GPIO_REV_CDLY | 5:0 | 0b001000 | Bit [5:0]: 0bxxxxxx Compensation delay multiplier for the reverse direction. This must be the same value as GPIO_REV_CDLY of the chip on the other side of the link. Total delay is the (value + 1) multiplied by 1.7μs. Default delay is 3.4μs. |

## Toggling GPIO Manually with Registers

GPIO pins can be manually controlled through I 2 C or UART register writes. Write to the local device to toggle local GPIO pins; write to the remote device using the control channel to toggle remote GPIO pins.

- Set GPIO\_OUT\_DIS = 0 to enable the output driver and configure OUT\_TYPE to the desired output mode (opendrain or push-pull).
- Set GPIO\_RX\_EN = 0 to disable the GPIO receive block for the GPIO pin. This sets the GPIO to receive its value from the bitfield GPIO\_OUT instead of from the value being transmitted across the GMSL3 link.
- Set GPIO\_OUT to the desired value.

Table 34. MAX96792A GPIO Registers

| Register | Bits | Default Value | Decode |
| - | - | - | - |
| 0x2B0 | 7:0 | 0x83 | GPIO0 A: Bit 7: RES_CFG 0=40kΩ 1=1MΩ Bit 6: RSVD Bit 5: TX_COMP_EN 0=Jitter compensation disabled 1=Jitter compensation enabled Bit 4: GPIO_OUT 0=Drive output to LOW(0) 1=Drive output to HIGH (1) Bit 3: GPIO_IN, 0=GPIO input level LOW(0) 0=GPIO input level HIGH (1) Bit 2: GPIO_RX_EN 0=Disable receiving from the link. 1=Enable receiving from the link Bit 1: GPIO_TX_EN 0=Disable transmitting to the link. 1=Enable transmitting to the link Bit 0: GPIO_OUT_DIS 0=Output driver enabled 1=Output driver disabled |
| 0x2B1 | 7:0 | 0xA0 | GPIO0 B: Bit [7:6]: Resistor Configuration 00=None 01=Pull-up 10=Pull-down |

<!-- image -->

|  |  |  | Bit 5: OUT_TYPE 0 = Open-drain 1 = Push-pull Bit [4:0]: GPIO_TX_ID Address=0-31 |
| - | - | - | - |
| 0x2B2 | 7:0 | 0x40 | GPIO0 C: Bit 6: GPIO_RECVED 0=Received GPIO Value 0 1=Received GPIO Value 1 Bit [4:0]: GPIO_RX_ID Address=0 to 31 |
| 0x2B3 to 0x2D6 | … | … | Repeat Registers A, B, C for GPIO1 to GPIO12. |

## GPIO Programming Example

In this example, GPIO0 on a GMSL3 serializer is forwarded across the link to GPIO0 on a MAX96792A deserializer. This example can be adjusted to use different GPIO pins or forward a GPIO on the local side to the remote side, depending on the desired application. An important note is to set up the GPIO Rx side before setting up the GPIO Tx side to prevent asynchronous states.

Figure 28. GPIO Forwarding Programming Example

<!-- image -->

www.analog.com #DES I2C Address=0x98 #SER I2C Address=0x80 #Setup SER MFP0 Pin #1MΩ Pull -Up, Open Drain 0x80,0x02BE,0x83 0x80,0x02BF,0x40 0x80,0x02C0,0x40 #Setup DES MFP0 Pin #1MΩ Pull -Up, Open Drain 0x98,0x02B0,0x84 0x98,0x02B1,0x40

0x98,0x02B2,0x40

## MFP Slew Rate

The MAX96792A MFPs have configurable rise and fall times (slew rate). This parameter may be referred to as the I/O 'speed (control)', 'slew (rate)', or 'edge rate' in register control bit names. Note that the MFP slew rate cannot be adjusted independently on a per-pin basis. MFPs are divided into separate speed groups; the slew rate adjustment register contains a bitfield for each group that configures the rise and fall time to all pins in the group. Refer to the data sheet for the relevant register map and MFP speed grouping details.

The MFP edge transitions must be fast enough to meet the application's requirement; however, the high -speed I/O of the GMSL link and video protocols (e.g., MIPI) are sensitive to coupling and crosstalk from MFP transitions. Take care at a system level to prevent high edge rates and high frequencies on the MFP inputs close to these I/O. In general, the MFP pins should be configured to the slowest slew rate that allows proper function to mitigate I/O interference.

Note : Coupling refers to both inductive and capacitive coupling. Higher VDDIO supply values increase the MFP edge rate and energy. This can introduce additional noise into the high-speed I/O.

High MFP slew rates, especially combined with high toggle frequencies, near the GMSL or high-speed video pins may adversely affect performance of the data path, including CRC errors, 9b10b code or disparity errors, reduction of link margin, and/or loss of link lock.

## Configuration

The MFPs are divided into speed groups by digital function. The slew rate adjustment register configures the rise and fall times for each MFP in the group simultaneously. The MFP slew rate can be adjusted at any time, and the changes are applied immediately.

The MFP slew rate configuration applies to all pins in the speed group regardless of the enabled function of the pin. For example, the speed setting is applied to a GPIO and a dedicated pin function if both are in the same MFP speed group.

Refer to the corresponding device's data sheet Control- and Side-Channel Typical Rise and Fall Times section for VDDIO timing details. The following tables present Slew Rate Registers and the typical rise and fall times for the MAX96792A.

Table 35. MAX96792A MFP Slew Rate Registers

| Register | BitfieldName | Bits | Default Value | Description |
| - | - | - | - | - |
| 0x570 | PIO00_SLEW | 1:0 | 0x10 | MFP0 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |
|  | PIO01_SLEW | 3:2 | 0x11 | MFP1 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |
|  | PIO02_SLEW | 5:4 | 0x11 | MFP2 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |
|  | PIO03_SLEW | 7:6 | 0x11 | MFP3 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |

| 0x571 | PIO04_SLEW | 1:0 | 0x11 | MFP4 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |
| - | - | - | - | - |
|  | PIO07_SLEW | 7:6 | 0x10 | MFP7 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |
| 0x572 | PIO08_SLEW | 1:0 | 0x10 | MFP8 Slew Rate 0b00=Fastest Slew Rate 0b11=Slowest Slew Rate |

Table 36. MAX96792A Typical MFP Rise/Fall Times

| Register Value | Rise Time | Rise Time | Fall Time | Fall Time |
| - | - | - | - | - |
|  | VDDIO=1.8V | VDDIO=3.3V | VDDIO=1.8V | VDDIO=3.3V |
| 0x00 | 1ns | 0.6ns | 0.8ns | 0.5ns |
| 0x01 | 2.1ns | 1.1ns | 2ns | 1.1ns |
| 0x10 | 4ns | 2.3ns | 4.3ns | 2.3ns |
| 0x11 | 9ns | 5ns | 10ns | 5ns |
| I2C | N/A | N/A | 40ns | 30ns |

## VPRBS Generator and Checker

## Overview

One way to verify the link is functional and check for issues is to run a pseudorandom binary sequence (PRBS) test. During this testing, the serializer generates the video PRBS (VPRBS) signal and the deserializer checks it.

In conjunction with the VPRBS generator/checker, the serializer error generator feature can also be used to validate errors can be seen on the deserializer. The MIPI input to the serializer must be disabled before running this test.

Table 37. MAX96792A Video PRBS Generator and Checker Registers

| Register | Bits | Default Value | Description | Decode |
| - | - | - | - | - |
| 0x1FC, 0x21C | 7 | 0x1 | Pattern generator clock source for video PRBS7, PRBS9, PRBS24, checkerboard, and gradient patterns. | 0b0: 150MHz 0b1: 375MHz (default) |
|  | 4 | 0b0 | Enables video PRBS24 generator/checker | 0b0: Disabled 0b1: Enabled |
|  | 3 | 0b0 | Enables video PRBS7 generator/checker | 0b0: Disabled 0b1: Enabled |
|  | 2 | 0b0 | Enables video PRBS9 generator/checker | 0b0: Disabled 0b1: Enabled |
| 0x1FB, 0x21B | 7:0 | 0x00 | Video PRBS error counter, clears on read | 0xXX: Number of video PRBS errors since last read |
| 0x1D | 2 | 0b1 | Enables reporting of video PRBS errors (VPRBS_ERR_FLAG - 0x2A) at ERRB pin. | 0b0: Disable video PRBS error reporting |

|  |  |  |  | 0b1: Enable video PRBS error reporting |
| - | - | - | - | - |
| 0x1F | 2 | 0b0 | Video PRBS Error Flag. Asserted when VPRBS_ERR (0x1DB) > | 0b0: VPRBS_ERR = 0 0b1: VPRBS_ERR > 0 |

## Programming Example

The following script configures a MAX96793 and a MAX96792A to conduct the standard VPRBS test. In this test, the serializer generates a PRBS pattern and the deserializer checks it. For this test, the serializer must have PCLK and no video must be running into the serializer.

#DES I2C Address=0x98

#SER I2C Address=0x80

# Connect Serializer GMSL link to Deserializer GMSL link A

#Disable auto bpp on serializer

0x80,0x0110,0x60

#Enable serializer internal PCLK generation, PCLK = 150MHz

0x80,0x024F,0x0D

#Enable serializer pattern generator

0x80,0x026B,0x01

#Delay for 3ms

#Enable PRBS checker for deserializer

0x98,0x01FC,0x90

#Delay for 3ms

#Enable serializer VPRBS generator

0x80,0x026B,0x81

#Verify serializer has PCLKDET = 1

0x80,0x0112,0x8A

#Verify deserializer has VIDEO\_LOCK = 1 for Pipe Y

0x98,0x01FC,0x91

#Verify deserializer does not have PRBS errors VPBRB\_ERR = 0x00

0x98,0x01FB,0x00

#Optional Step: Enable Serializer errors to verify setup and PRBS error detection

#Note: Error generation also creates decode and idle errors, so these must be cleared as well.

#Enable serializer error generator

0x80,0x0029,0x18

#Delay for a short time to accumulate errors.

#Disable serializer error generator

0x80,0x0029,0x08

#Verify deserializer has PRBS errors VPBRB\_ERR &gt; 0x00, 0xFF is used as the read value in this example, but errors may vary. VPRBS Errors should clear after reading this register.

0x98,0x01FB,0xFF

## Video Pattern Generator

## Overview

The video pattern generator (VPG) creates either a checkerboard or gradient pattern with programable parameters. These patterns can be used to replace the incoming video or in conjunction with the VTG to create an RGB888 video pattern when no video is present on the serializer input.

The serializer and deserializer have an internal VPG that accommodates a wide range of resolutions and frame rates. The VPG does not require an external PCLK source from the CSI-2 input and uses the external 25MHz crystal clock (i.e., REFCLK input) to derive four different pixel clock (PCLK) options. Link lock is not required to use the VPG when being outputted on deserializer, link lock is required if using serializer as VPG source.

The VPG has its own register block settings for timing configurations. See the following tables for register settings required.

There are two clock configuration registers that set the PCLK value for the video pipes. The video pattern PCLK frequency can optionally be set to 25MHz/75MHz/150MHz/375MHz. This internal PCLK is not related to the MIPI CSI2 port clock rate, which must be set to accommodate the VPG data stream.

The GMSL SerDes GUI can be used to set up the VPG and to generate VPG register write example codes.

Figure 29. VPG - Gradient Pattern

<!-- image -->

Figure 30. VPG - Checkerboard Pattern

<!-- image -->

Figure 31. GMSL VTG and VPG Checkerboard Example

<!-- image -->

Table 38. MAX96792A Video Pattern Registers

| Register | Bits | Default Value | Description |
| - | - | - | - |
| 0x240 | 7:0 | 0x03 | Pattern Generator 0/1 Register: Bit 7: Generates VS according to the timing setting. Bit 6: Generates HS according to the timing setting. Bit 5: Generates DE according to the timing setting. Bit 4: Inverts VSYNC of Video Timing Generator. Bit 3: Inverts HSYNC of Video Timing Generator. Bit 2: Inverts DE of Video Timing Generator. |

|  |  |  | Bits [1:0]: Video Interface Timing Generation Mode. |
| - | - | - | - |
| 0x241 | 5:4 | 0x00 | Pattern Generator Mode Register: Bits [5:4]: Pattern selection. 01 = Color Gradient 10 = Checkerboard |
| 0x242 | 7:0 | 0x00 | VS Delay Register 2: VS Delay in terms of PCLK cycles. (Bits [23:16]) |
| 0x243 | 7:0 | 0x00 | VS Delay Register 1: VS Delay in terms of PCLK cycles. (Bits [15:8]) |
| 0x244 | 7:0 | 0x00 | VS Delay Register 0: VS Delay in terms of PCLK cycles. (Bits [7:0]) |
| 0x245 | 7:0 | 0x00 | VS High Register 2: VS High Period in terms of PCLK cycles. (Bits [23:16]) |
| 0x246 | 7:0 | 0x00 | VS High Register 1: VS High Period in terms of PCLK cycles. (Bits [15:8]) |
| 0x247 | 7:0 | 0x00 | VS High Register 0: VS High Period in terms of PCLK cycles. (Bits [7:0]) |
| 0x248 | 7:0 | 0x00 | VS LowRegister 2: VS Low Period in terms of PCLK cycles. (Bits [23:16]) |
| 0x249 | 7:0 | 0x00 | VS LowRegister 1: VS Low Period in terms of PCLK cycles. (Bits [15:8]) |
| 0x24A | 7:0 | 0x00 | VS LowRegister 0: VS Low Period in terms of PCLK cycles. (Bits [7:0]) |
| 0x24B | 7:0 | 0x00 | V2H Register 2: VS edge to the rising edge of the first HS in terms of PCLK cycles. (Bits [23:16]) |
| 0x24C | 7:0 | 0x00 | V2H Register 1: VS edge to the rising edge of the first HS in terms of PCLK cycles. (Bits [15:8]) |
| 0x24D | 7:0 | 0x00 | V2H Register 0: VS edge to the rising edge of the first HS in terms of PCLK cycles. (Bits [7:0]) |
| 0x24E | 7:0 | 0x00 | HS High Register 1: HS High Period in terms of PCLK cycles. (Bits [15:8]) |
| 0x24F | 7:0 | 0x00 | HS High Register 0: HS High Period in terms of PCLK cycles. (Bits [7:0]) |
| 0x250 | 7:0 | 0x00 | HS LowRegister 1: HS Low Period in terms of PCLK cycles. (Bits [15:8]) |
| 0x251 | 7:0 | 0x00 | HS LowRegister 0: HS Low Period in terms of PCLK cycles. (Bits [7:0]) |
| 0x252 | 7:0 | 0x00 | HS Count Register 1: HS pulses per frame. (Bits [15:8]) |
| 0x253 | 7:0 | 0x00 | HS Count Register 0: HS pulses per frame. (Bits [7:0]) |
| 0x254 | 7:0 | 0x00 | V2D Register 2: VS edge to the rising edge of the first DE in terms of PCLK cycles. (Bits [23:16]) |
| 0x255 | 7:0 | 0x00 | V2D Register 1: |

|  |  |  | VS edge to the rising edge of the first DE in terms of PCLK cycles. (Bits [15:8]) |
| - | - | - | - |
| 0x256 | 7:0 | 0x00 | V2D Register 0: VS edge to the rising edge of the first DE in terms of PCLK cycles. (Bits [7:0]) |
| 0x257 | 7:0 | 0x00 | DE High Register 1: DE High Period in terms of PCLK cycles. (Bits [15:8]) |
| 0x258 | 7:0 | 0x00 | DE High Register 0: DE High Period in terms of PCLK cycles. (Bits [7:0]) |
| 0x259 | 7:0 | 0x00 | DE LowRegister 1: DE Low Period in terms of PCLK cycles. (Bits [15:8]) |
| 0x25A | 7:0 | 0x00 | DE LowRegister 0: DE Low Period in terms of PCLK cycles. (Bits [7:0]) |
| 0x25C | 7:0 | 0x00 | DE Count Register 0: DE pulses per frame. (Bits [7:0]) |
| 0x25D | 7:0 | 0x00 | Gradient Increment Register: Set color gradient increment. |
| 0x25E | 7:0 | 0x00 | CHRK_COLOR_A_L Register: Checkerboard modecolor A low byte. RGB888 color Red (0-255). |
| 0x25F | 7:0 | 0x00 | CHRK_COLOR_A_M Register: Checkerboard modecolor A mid byte. RGB888 color Green (0-255). |
| 0x260 | 7:0 | 0x00 | CHRK_COLOR_A_H Register: Checkerboard modecolor A high byte. RGB888 color Blue (0-255). |
| 0x261 | 7:0 | 0x00 | CHRK_COLOR_B_L Register: Checkerboard modecolor B low byte. RGB888 color Red (0-255). |
| 0x262 | 7:0 | 0x00 | CHRK_COLOR_B_M Register: Checkerboard modecolor B mid byte. RGB888 color Green (0-255). |
| 0x263 | 7:0 | 0x00 | CHRK_COLOR_B_H Register: Checkerboard modecolor B high byte. RGB888 color Blue (0-255). |
| 0x264 | 7:0 | 0x00 | CHRK_RPT_A Register: Checkerboard mode color A repeat count. |
| 0x265 | 7:0 | 0x00 | CHRK_RPT_B Register: Checkerboard modecolor B repeat count. |
| 0x266 | 7:0 | 0x00 | CHRK_ALT Register: Checkerboard modealternate line count. |
| 0x330 | 7 | 0x00 | MIPI PHY Mode Select Register: Bit 7: Set to force all MIPI clocks running. Used with the MAX96792A internal pattern generator. |

Table 39. MAX96792A VPG PCLK Setting Registers

| Register | Bits | Default Value | Description |
| - | - | - | - |
| 0x38 | 1:0 | 0x00 | PIN_DRV_EN_0 Register: Bit [1:0]: Set video pattern PCLK frequency. 00=25MHz default 01=75MHz 10 = PATGEN_CLK_SRC determines PCLK frequency 11 = PATGEN_CLK_SRC determines PCLK frequency |

| 0x1FC | 7 | 0x01 | PATGEN_CLK_SRC Register: Select clock source for video pattern on Pipe Y. 00=150MHz 01=375MHz Work together with Pattern CLK Freq register. |
| - | - | - | - |
| 0x21C | 7 | 0x01 | PATGEN_CLK_SRC Register: Select clock source for video pattern on Pipe Z. 00=150MHz 01=375MHz Work together with Pattern CLK Frequency register. |

Table 40 is a reference table for VPG PCLK selection. This is an alternative method of setting the pattern generator clock frequency with additional options for the PCLK frequency.

Table 40. MAX96792A Video Pattern PCLK Selection

| Bitfield Name/Register | Bitfield Name/Register |  |
| - | - | - |
| PIN_DRV_EN_0 0x38, [1:0] | PATGEN_CLK_SRC Pipe Y: 0x1FC [7] Pipe Z: 0x21C [7] | PCLK Frequency |
| 00 | X | 25MHz |
| 01 | X | 75MHz |
| 1x | 0 | 150MHz |
| 1x | 1 (Default) | 375MHz |

## Programming Example

# ------------------------

# Script that sets up pattern generator in MAX96792A out on MIPI Port A

- # Settings: 8MP @8fps, RGB888

# ------------------------

#DES I2C Address=0x98

0x98,0x0240,0x13

0x98,0x0242,0x00

0x98,0x0243,0x00

0x98,0x0244,0x00

0x98,0x0245,0x00

0x98,0x0246,0x50

0x98,0x0247,0x78

0x98,0x0248,0x8A

0x98,0x0249,0x4E 0x98,0x024A,0x40 0x98,0x024B,0x00 0x98,0x024C,0x00 0x98,0x024D,0x00 0x98,0x024E,0x00 0x98,0x024F,0x2C 0x98,0x0250,0x0F 0x98,0x0251,0xEC 0x98,0x0252,0x08 0x98,0x0253,0x9D 0x98,0x0254,0x02 0x98,0x0255,0x94 0x98,0x0256,0x98 0x98,0x0257,0x0F 0x98,0x0258,0x00 0x98,0x0259,0x01 0x98,0x025A,0x18 0x98,0x025B,0x08 0x98,0x025C,0x70 0x98,0x0241,0x20 0x98,0x025D,0x04 0x98,0x01FC,0x00 0x98,0x0038,0x01 0x98,0x0240,0xf3

## Use Case Programming Examples

## Overview

www.analog.com Analog Devices | 73 The following use case examples demonstrate how many of the features described throughout this document can be used together to program a SerDes system. These examples may need to be manipulated or completely changed for more specific use cases. The basic flow of programming and important steps is annotated to give a broad picture of the requirements users can expect to get a system working.

The format of the programming examples throughout this section follow the format allowable by the GMSL GUI for .CPP files, so that users may copy them for use immediately.

## Use Case Examples

Following examples (Description, Block Diagram, and Script) shown are with the MAX96792A deserializer and the MAX96793 serializers.

## Use Case Example #1

Example #1 is a common use case that that takes two image sensors data and aggregates them out of one DES MIPI output port. In this example, the image sensor outputted data on the same virtual channel (VC0), but one image data stream VC was renumbered in the DES. Now, the SoC can filter data between the two image sensors.

-Image Sensor #1 (Input to SER):

Virtual Channel: VC0

Data Type(s): RAW12 &amp; EMB8

-Image Sensor #2 (Input to SER):

Virtual Channel: VC0

Data Type(s): RAW16 &amp; EMB8

-DES MIPI Output A (Input to SoC):

VC0, RAW12 &amp; EMB8

VC1, RAW16 &amp; EMB8

Figure 32. MAX96792A Use Case Example #1

<!-- image -->

// GMSL-A / Serializer: MAX96793 (Pixel Mode) / Mode: 1x4 / Device Address: 0x80 / Multiple-VC Case: Single VC / Multiple-VC Pipe Sharing: N/A

// PipeZ:

// Input Stream: VC0 RAW12 PortB (D-PHY)

// Input Stream: VC0 EMB8 PortB (D-PHY)

www.analog.com

```
// GMSL-B / Serializer: MAX96793 (Pixel Mode) / Mode: 1x4 / Device Address: 0x80 / Multiple-VC Case: Single VC / Multiple-VC Pipe Sharing: N/A // PipeZ: // Input Stream: VC0 RAW16 PortB (D-PHY) // Input Stream: VC0 EMB8 PortB (D-PHY) // Deserializer: MAX96792A / Mode: 2 (1x4) / Device Address: 0x98 // PipeY: // GMSL-A Input Stream: VC0 RAW12 PortB - Output Stream: VC0 RAW12 PortA (D-PHY) // GMSL-A Input Stream: VC0 EMB8 PortB - Output Stream: VC0 EMB8 PortA (D-PHY) // PipeZ: // GMSL-B Input Stream: VC0 RAW16 PortB - Output Stream: VC1 RAW16 PortA (D-PHY) // GMSL-B Input Stream: VC0 EMB8 PortB - Output Stream: VC1 EMB8 PortA (D-PHY) 0x04,0x98,0x03,0x13,0x00, //  (CSI_OUT_EN): CSI output disabled // Single Link Initialization Before Serializer Device Address Change 0x04,0x98,0x00,0x10,0x02, //  (AUTO_LINK): Disabled |  (LINK_CFG): 0x2 0x04,0x98,0x0F,0x00,0x02, //  (LINK_EN_A): Disabled | (Default)  (LINK_EN_B): Enabled 0x04,0x98,0x00,0x12,0x24, //  (RESET_ONESHOT LINK B): Activated 0x00,0x78, // GMSL-B Serializer Address Change from 0x80 to 0x82 0x04,0x80,0x00,0x00,0x82, // DEV : REG0 | DEV_ADDR (DEV_ADDR): 0x41 // Link Initialization for Deserializer 0x04,0x98,0x00,0x10,0x23, // (Default)  (AUTO_LINK): Disabled |  (LINK_CFG): 0x3 |  (RESET_ONESHOT LINK A): Activated 0x04,0x98,0x00,0x12,0x24, // (Default)  (RESET_ONESHOT LINK B): Activated 0x00,0x78, // Video Transmit Configuration for Serializer(s) 0x04,0x80,0x00,0x02,0x03, // DEV : REG2 | VID_TX_EN_Z (VID_TX_EN_Z): Disabled 0x04,0x82,0x00,0x02,0x03, // DEV : REG2 | VID_TX_EN_Z (VID_TX_EN_Z): Disabled // // INSTRUCTIONS FOR GMSL-A SERIALIZER MAX96793
```

```
www.analog.com Analog Devices | 76 // // MIPI DPHY Configuration 0x04,0x80,0x03,0x30,0x00, // MIPI_RX : MIPI_RX0 | (Default) RSVD (Port Configuration): 1x4 0x04,0x80,0x03,0x83,0x00, // MIPI_RX_EXT : EXT11 | Tun_Mode (Tunnel Mode): Disabled 0x04,0x80,0x03,0x31,0x30, // MIPI_RX : MIPI_RX1 | (Default) ctrl1_num_lanes (Port B - Lane Count): 4 0x04,0x80,0x03,0x32,0xE0, // MIPI_RX : MIPI_RX2 | (Default) phy1_lane_map (Lane Map - PHY1 D0): Lane 2 | (Default) phy1_lane_map (Lane Map - PHY1 D1): Lane 3 0x04,0x80,0x03,0x33,0x04, // MIPI_RX : MIPI_RX3 | (Default) phy2_lane_map (Lane Map - PHY2 D0): Lane 0 | (Default) phy2_lane_map (Lane Map - PHY2 D1): Lane 1 0x04,0x80,0x03,0x34,0x00, // MIPI_RX : MIPI_RX4 | (Default) phy1_pol_map (Polarity - PHY1 Lane 0): Normal | (Default) phy1_pol_map (Polarity - PHY1 Lane 1): Normal 0x04,0x80,0x03,0x35,0x00, // MIPI_RX : MIPI_RX5 | (Default) phy2_pol_map (Polarity - PHY2 Lane 0): Normal | (Default) phy2_pol_map (Polarity - PHY2 Lane 1): Normal | (Default) phy2_pol_map (Polarity - PHY2 Clock Lane): Normal // Controller to Pipe Mapping Configuration 0x04,0x80,0x03,0x08,0x64, // FRONTTOP : FRONTTOP_0 | (Default) RSVD (CLK_SELZ): Port B | (Default) START_PORTB (START_PORTB): Enabled 0x04,0x80,0x03,0x11,0x40, // FRONTTOP : FRONTTOP_9 | (Default) START_PORTBZ (START_PORTBZ): Start Video 0x04,0x80,0x03,0x18,0x6C, // FRONTTOP : FRONTTOP_16 | mem_dt1_selz (mem_dt1_selz): 0x6C 0x04,0x80,0x03,0x19,0x52, // FRONTTOP : FRONTTOP_17 | mem_dt2_selz (mem_dt2_selz): 0x52 0x04,0x80,0x03,0x15,0x80, //  (independent_vs_mode): Enabled 0x04,0x80,0x03,0x0D,0x01, // FRONTTOP : FRONTTOP_5 | VC_SELZ_L (VC_SELZ_L): 0x1 // Double Mode Configuration 0x04,0x80,0x03,0x12,0x04, // FRONTTOP : FRONTTOP_10 | bpp8dblz (bpp8dblz): Send 8-bit pixels as 16-bit 0x04,0x80,0x03,0x1E,0x2C, // FRONTTOP : FRONTTOP_22 | soft_bppz (soft_bppz): 0xC | soft_bppz_en (soft_bppz_en): Software override enabled // Pipe Configuration 0x04,0x80,0x00,0x5B,0x01, // CFGV__VIDEO_Z : TX3 | TX_STR_SEL (TX_STR_SEL Pipe Z): 0x1 // // INSTRUCTIONS FOR GMSL-B SERIALIZER MAX96793 // // MIPI DPHY Configuration
```

```
0x04,0x82,0x03,0x30,0x00, // MIPI_RX : MIPI_RX0 | (Default) RSVD (Port Configuration): 1x4 0x04,0x82,0x03,0x83,0x00, // MIPI_RX_EXT : EXT11 | Tun_Mode (Tunnel Mode): Disabled 0x04,0x82,0x03,0x31,0x30, // MIPI_RX : MIPI_RX1 | (Default) ctrl1_num_lanes (Port B - Lane Count): 4 0x04,0x82,0x03,0x32,0xE0, // MIPI_RX : MIPI_RX2 | (Default) phy1_lane_map (Lane Map - PHY1 D0): Lane 2 | (Default) phy1_lane_map (Lane Map - PHY1 D1): Lane 3 0x04,0x82,0x03,0x33,0x04, // MIPI_RX : MIPI_RX3 | (Default) phy2_lane_map (Lane Map - PHY2 D0): Lane 0 | (Default) phy2_lane_map (Lane Map - PHY2 D1): Lane 1 0x04,0x82,0x03,0x34,0x00, // MIPI_RX : MIPI_RX4 | (Default) phy1_pol_map (Polarity - PHY1 Lane 0): Normal | (Default) phy1_pol_map (Polarity - PHY1 Lane 1): Normal 0x04,0x82,0x03,0x35,0x00, // MIPI_RX : MIPI_RX5 | (Default) phy2_pol_map (Polarity - PHY2 Lane 0): Normal | (Default) phy2_pol_map (Polarity - PHY2 Lane 1): Normal | (Default) phy2_pol_map (Polarity - PHY2 Clock Lane): Normal // Controller to Pipe Mapping Configuration 0x04,0x82,0x03,0x08,0x64, // FRONTTOP : FRONTTOP_0 | (Default) RSVD (CLK_SELZ): Port B | (Default) START_PORTB (START_PORTB): Enabled 0x04,0x82,0x03,0x11,0x40, // FRONTTOP : FRONTTOP_9 | (Default) START_PORTBZ (START_PORTBZ): Start Video 0x04,0x82,0x03,0x18,0x6E, // FRONTTOP : FRONTTOP_16 | mem_dt1_selz (mem_dt1_selz): 0x6E 0x04,0x82,0x03,0x19,0x52, // FRONTTOP : FRONTTOP_17 | mem_dt2_selz (mem_dt2_selz): 0x52 0x04,0x82,0x03,0x15,0x80, //  (independent_vs_mode): Enabled 0x04,0x82,0x03,0x0D,0x01, // FRONTTOP : FRONTTOP_5 | VC_SELZ_L (VC_SELZ_L): 0x1 // Double Mode Configuration 0x04,0x82,0x03,0x12,0x04, // FRONTTOP : FRONTTOP_10 | bpp8dblz (bpp8dblz): Send 8-bit pixels as 16-bit 0x04,0x82,0x03,0x1E,0x30, // FRONTTOP : FRONTTOP_22 | soft_bppz (soft_bppz): 0x10 | soft_bppz_en (soft_bppz_en): Software override enabled // Pipe Configuration 0x04,0x82,0x00,0x5B,0x02, // CFGV__VIDEO_Z : TX3 | (Default) TX_STR_SEL (TX_STR_SEL Pipe Z): 0x2 // INSTRUCTIONS FOR DESERIALIZER MAX96792A // Video Pipes And Routing Configuration 0x04,0x98,0x01,0x61,0x31, //  (STR_SELY): Link A Stream Id 1 | (Default)  (STR_SELZ): Link B Stream Id 2 // Pipe to Controller Mapping Configuration 0x04,0x98,0x04,0x4B,0x0F, //  (MAP_EN_L Pipe Y): 0xF 0x04,0x98,0x04,0x4C,0x00, // (Default)  (MAP_EN_H Pipe Y): 0x0
```

```
0x04,0x98,0x04,0x4D,0x2C, //  (MAP_SRC_0 Pipe Y DT): 0x2C | (Default)  (MAP_SRC_0 Pipe Y VC): 0x0 0x04,0x98,0x04,0x4E,0x2C, //  (MAP_DST_0 Pipe Y DT): 0x2C | (Default)  (MAP_DST_0 Pipe Y VC): 0x0 0x04,0x98,0x04,0x4F,0x00, // (Default)  (MAP_SRC_1 Pipe Y DT): 0x0 | (Default)  (MAP_SRC_1 Pipe Y VC): 0x0 0x04,0x98,0x04,0x50,0x00, // (Default)  (MAP_DST_1 Pipe Y DT): 0x0 | (Default)  (MAP_DST_1 Pipe Y VC): 0x0 0x04,0x98,0x04,0x51,0x01, //  (MAP_SRC_2 Pipe Y DT): 0x1 | (Default)  (MAP_SRC_2 Pipe Y VC): 0x0 0x04,0x98,0x04,0x52,0x01, //  (MAP_DST_2 Pipe Y DT): 0x1 | (Default)  (MAP_DST_2 Pipe Y VC): 0x0 0x04,0x98,0x04,0x53,0x12, //  (MAP_SRC_3 Pipe Y DT): 0x12 | (Default)  (MAP_SRC_3 Pipe Y VC): 0x0 0x04,0x98,0x04,0x54,0x12, //  (MAP_DST_3 Pipe Y DT): 0x12 | (Default)  (MAP_DST_3 Pipe Y VC): 0x0 0x04,0x98,0x04,0x6D,0x55, //  (MAP_DPHY_DST_0 Pipe Y): 0x1 |  (MAP_DPHY_DST_1 Pipe Y): 0x1 | (MAP_DPHY_DST_2 Pipe Y): 0x1 |  (MAP_DPHY_DST_3 Pipe Y): 0x1 0x04,0x98,0x04,0x8B,0x0F, //  (MAP_EN_L Pipe Z): 0xF 0x04,0x98,0x04,0x8C,0x00, // (Default)  (MAP_EN_H Pipe Z): 0x0 0x04,0x98,0x04,0x8D,0x2E, //  (MAP_SRC_0 Pipe Z DT): 0x2E | (Default)  (MAP_SRC_0 Pipe Z VC): 0x0 0x04,0x98,0x04,0x8E,0x6E, //  (MAP_DST_0 Pipe Z DT): 0x2E |  (MAP_DST_0 Pipe Z VC): 0x1 0x04,0x98,0x04,0x8F,0x00, // (Default)  (MAP_SRC_1 Pipe Z DT): 0x0 | (Default)  (MAP_SRC_1 Pipe Z VC): 0x0 0x04,0x98,0x04,0x90,0x40, // (Default)  (MAP_DST_1 Pipe Z DT): 0x0 |  (MAP_DST_1 Pipe Z VC): 0x1 0x04,0x98,0x04,0x91,0x01, //  (MAP_SRC_2 Pipe Z DT): 0x1 | (Default)  (MAP_SRC_2 Pipe Z VC): 0x0 0x04,0x98,0x04,0x92,0x41, //  (MAP_DST_2 Pipe Z DT): 0x1 |  (MAP_DST_2 Pipe Z VC): 0x1 0x04,0x98,0x04,0x93,0x12, //  (MAP_SRC_3 Pipe Z DT): 0x12 | (Default)  (MAP_SRC_3 Pipe Z VC): 0x0 0x04,0x98,0x04,0x94,0x52, //  (MAP_DST_3 Pipe Z DT): 0x12 |  (MAP_DST_3 Pipe Z VC): 0x1 0x04,0x98,0x04,0xAD,0x55, //  (MAP_DPHY_DST_0 Pipe Z): 0x1 |  (MAP_DPHY_DST_1 Pipe Z): 0x1 | (MAP_DPHY_DST_2 Pipe Z): 0x1 |  (MAP_DPHY_DST_3 Pipe Z): 0x1 // Double Mode Configuration 0x04,0x98,0x04,0x73,0x10, //  (ALT2_MEM_MAP8 CTRL1): Alternate memory map enabled // MIPI DPHY Configuration 0x04,0x98,0x03,0x30,0x04, // (Default)  (Port Configuration): 2 (1x4) 0x04,0x98,0x04,0x4A,0xD0, // (Default)  (Port A - Lane Count): 4 0x04,0x98,0x03,0x33,0x4E, // (Default)  (Lane Map - PHY0 D0): Lane 2 | (Default)  (Lane Map - PHY0 D1): Lane 3 | (Default)  (Lane Map - PHY1 D0): Lane 0 | (Default)  (Lane Map - PHY1 D1): Lane 1
```

0x04,0x98,0x03,0x35,0x00, // (Default)  (Polarity - PHY0 Lane 0): Normal | (Default)  (Polarity - PHY0 Lane 1): Normal | (Default)  (Polarity - PHY1 Lane 0): Normal | (Default)  (Polarity - PHY1 Lane 1): Normal | (Default)  (Polarity - PHY1 Clock Lane): Normal

0x04,0x98,0x04,0x43,0x81, //  (Controller 1 Auto Initial Deskew): Enabled

// This is to set predefined (coarse) CSI output frequency

// CSI Phy 1 is 2200 Mbps/lane.

0x04,0x98,0x1D,0x00,0xF4,

0x04,0x98,0x03,0x20,0x36,

0x04,0x98,0x1D,0x00,0xF5,

0x04,0x98,0x03,0x32,0x34, //  (phy\_Stdby\_2): Put PHY2 in standby mode |  (phy\_Stdby\_3): Put PHY3 in standby mode

0x04,0x98,0x03,0x13,0x02, //  (CSI\_OUT\_EN): CSI output enabled

// Video Transmit Configuration for Serializer(s)

0x04,0x80,0x00,0x02,0x43, // DEV : REG2 | VID\_TX\_EN\_Z (VID\_TX\_EN\_Z): Enabled

0x04,0x82,0x00,0x02,0x43, // DEV : REG2 | VID\_TX\_EN\_Z (VID\_TX\_EN\_Z): Enabled

## Use Case Example #2

Example #2 is a use case that takes two image sensors' data and sends them independently out of two DES MIPI outputs.

- -Image Sensor #1 (Input to SER):

Virtual Channel: VC0

Data Type(s): RAW12 &amp; EMB8

-Image Sensor #2 (Input to SER):

Virtual Channel: VC0

Data Type(s): RAW10 &amp; EMB8

- -DES MIPI Output A (Input to SoC):

VC0, RAW12 &amp; EMB8

- -DES MIPI Output B (Input to SoC):

VC0, RAW10 &amp; EMB8

Figure 33. MAX96792A Use Case Example #2

<!-- image -->

// GMSL-A / Serializer: MAX96793 (Tunnel Mode) / Mode: 1x4 / Device Address: 0x80 / Multiple-VC Case: Single VC / Multiple-VC Pipe Sharing: N/A // PipeZ: // Input Stream: VC0 RAW12 PortB (D-PHY) // Input Stream: VC0 EMB8 PortB (D-PHY) // GMSL-B / Serializer: MAX96793 (Tunnel Mode) / Mode: 1x4 / Device Address: 0x80 / Multiple-VC Case: Single VC / Multiple-VC Pipe Sharing: N/A // PipeZ: // Input Stream: VC0 RAW10 PortB (D-PHY) // Input Stream: VC0 EMB8 PortB (D-PHY) // Deserializer: MAX96792A / Mode: 2 (1x4) / Device Address: 0x98 // PipeY: // GMSL-A Input Stream: VC0 RAW12 PortB - Output Stream: VC0 RAW12 PortA (D-PHY) // GMSL-A Input Stream: VC0 EMB8 PortB - Output Stream: VC0 EMB8 PortA (D-PHY) // PipeZ: // GMSL-B Input Stream: VC0 RAW10 PortB - Output Stream: VC0 RAW10 PortB (D-PHY) // GMSL-B Input Stream: VC0 EMB8 PortB - Output Stream: VC0 EMB8 PortB (D-PHY) 0x04,0x98,0x03,0x13,0x00, //  (CSI\_OUT\_EN): CSI output disabled // Single Link Initialization Before Serializer Device Address Change 0x04,0x98,0x00,0x10,0x02, //  (AUTO\_LINK): Disabled |  (LINK\_CFG): 0x2 0x04,0x98,0x0F,0x00,0x02, //  (LINK\_EN\_A): Disabled | (Default)  (LINK\_EN\_B): Enabled

```
www.analog.com Analog Devices | 81 0x04,0x98,0x00,0x12,0x24, //  (RESET_ONESHOT LINK B): Activated 0x00,0x78, // GMSL-B Serializer Address Change from 0x80 to 0x82 0x04,0x80,0x00,0x00,0x82, // DEV : REG0 | DEV_ADDR (DEV_ADDR): 0x41 // Link Initialization for Deserializer 0x04,0x98,0x00,0x10,0x23, // (Default)  (AUTO_LINK): Disabled |  (LINK_CFG): 0x3 |  (RESET_ONESHOT LINK A): Activated 0x04,0x98,0x00,0x12,0x24, // (Default)  (RESET_ONESHOT LINK B): Activated 0x00,0x78, // Video Transmit Configuration for Serializer(s) 0x04,0x80,0x00,0x02,0x03, // DEV : REG2 | VID_TX_EN_Z (VID_TX_EN_Z): Disabled 0x04,0x82,0x00,0x02,0x03, // DEV : REG2 | VID_TX_EN_Z (VID_TX_EN_Z): Disabled // // INSTRUCTIONS FOR GMSL-A SERIALIZER MAX96793 // // MIPI DPHY Configuration 0x04,0x80,0x03,0x30,0x00, // MIPI_RX : MIPI_RX0 | (Default) RSVD (Port Configuration): 1x4 0x04,0x80,0x03,0x83,0x80, // MIPI_RX_EXT : EXT11 | (Default) Tun_Mode (Tunnel Mode): Enabled 0x04,0x80,0x03,0x31,0x30, // MIPI_RX : MIPI_RX1 | (Default) ctrl1_num_lanes (Port B - Lane Count): 4 0x04,0x80,0x03,0x32,0xE0, // MIPI_RX : MIPI_RX2 | (Default) phy1_lane_map (Lane Map - PHY1 D0): Lane 2 | (Default) phy1_lane_map (Lane Map - PHY1 D1): Lane 3 0x04,0x80,0x03,0x33,0x04, // MIPI_RX : MIPI_RX3 | (Default) phy2_lane_map (Lane Map - PHY2 D0): Lane 0 | (Default) phy2_lane_map (Lane Map - PHY2 D1): Lane 1 0x04,0x80,0x03,0x34,0x00, // MIPI_RX : MIPI_RX4 | (Default) phy1_pol_map (Polarity - PHY1 Lane 0): Normal | (Default) phy1_pol_map (Polarity - PHY1 Lane 1): Normal 0x04,0x80,0x03,0x35,0x00, // MIPI_RX : MIPI_RX5 | (Default) phy2_pol_map (Polarity - PHY2 Lane 0): Normal | (Default) phy2_pol_map (Polarity - PHY2 Lane 1): Normal | (Default) phy2_pol_map (Polarity - PHY2 Clock Lane): Normal // Controller to Pipe Mapping Configuration 0x04,0x80,0x03,0x08,0x64, // FRONTTOP : FRONTTOP_0 | (Default) RSVD (CLK_SELZ): Port B | (Default) START_PORTB (START_PORTB): Enabled 0x04,0x80,0x03,0x11,0x40, // FRONTTOP : FRONTTOP_9 | (Default) START_PORTBZ (START_PORTBZ): Start Video
```

```
www.analog.com Analog Devices | 82 0x04,0x80,0x03,0x15,0x00, // (Default)  (independent_vs_mode): Disabled // Pipe Configuration 0x04,0x80,0x00,0x5B,0x00, // CFGV__VIDEO_Z : TX3 | TX_STR_SEL (TX_STR_SEL Pipe Z): 0x0 // // INSTRUCTIONS FOR GMSL-B SERIALIZER MAX96793 // // MIPI DPHY Configuration 0x04,0x82,0x03,0x30,0x00, // MIPI_RX : MIPI_RX0 | (Default) RSVD (Port Configuration): 1x4 0x04,0x82,0x03,0x83,0x80, // MIPI_RX_EXT : EXT11 | (Default) Tun_Mode (Tunnel Mode): Enabled 0x04,0x82,0x03,0x31,0x30, // MIPI_RX : MIPI_RX1 | (Default) ctrl1_num_lanes (Port B - Lane Count): 4 0x04,0x82,0x03,0x32,0xE0, // MIPI_RX : MIPI_RX2 | (Default) phy1_lane_map (Lane Map - PHY1 D0): Lane 2 | (Default) phy1_lane_map (Lane Map - PHY1 D1): Lane 3 0x04,0x82,0x03,0x33,0x04, // MIPI_RX : MIPI_RX3 | (Default) phy2_lane_map (Lane Map - PHY2 D0): Lane 0 | (Default) phy2_lane_map (Lane Map - PHY2 D1): Lane 1 0x04,0x82,0x03,0x34,0x00, // MIPI_RX : MIPI_RX4 | (Default) phy1_pol_map (Polarity - PHY1 Lane 0): Normal | (Default) phy1_pol_map (Polarity - PHY1 Lane 1): Normal 0x04,0x82,0x03,0x35,0x00, // MIPI_RX : MIPI_RX5 | (Default) phy2_pol_map (Polarity - PHY2 Lane 0): Normal | (Default) phy2_pol_map (Polarity - PHY2 Lane 1): Normal | (Default) phy2_pol_map (Polarity - PHY2 Clock Lane): Normal // Controller to Pipe Mapping Configuration 0x04,0x82,0x03,0x08,0x64, // FRONTTOP : FRONTTOP_0 | (Default) RSVD (CLK_SELZ): Port B | (Default) START_PORTB (START_PORTB): Enabled 0x04,0x82,0x03,0x11,0x40, // FRONTTOP : FRONTTOP_9 | (Default) START_PORTBZ (START_PORTBZ): Start Video 0x04,0x82,0x03,0x15,0x00, // (Default)  (independent_vs_mode): Disabled // Pipe Configuration 0x04,0x82,0x00,0x5B,0x03, // CFGV__VIDEO_Z : TX3 | TX_STR_SEL (TX_STR_SEL Pipe Z): 0x3 // INSTRUCTIONS FOR DESERIALIZER MAX96792A // Video Pipes And Routing Configuration 0x04,0x98,0x01,0x61,0x38, //  (STR_SELY): Link A Stream Id 0 |  (STR_SELZ): Link B Stream Id 3 // Double Mode Configuration // MIPI DPHY Configuration 0x04,0x98,0x03,0x30,0x04, // (Default)  (Port Configuration): 2 (1x4)
```

```
0x04,0x98,0x04,0x74,0x09, //  (Port A Tunnel Mode): Enabled 0x04,0x98,0x04,0x4A,0xD0, // (Default)  (Port A - Lane Count): 4 0x04,0x98,0x03,0x33,0x4E, // (Default)  (Lane Map - PHY0 D0): Lane 2 | (Default)  (Lane Map - PHY0 D1): Lane 3 | (Default)  (Lane Map - PHY1 D0): Lane 0 | (Default)  (Lane Map - PHY1 D1): Lane 1 0x04,0x98,0x03,0x35,0x00, // (Default)  (Polarity - PHY0 Lane 0): Normal | (Default)  (Polarity - PHY0 Lane 1): Normal | (Default)  (Polarity - PHY1 Lane 0): Normal | (Default)  (Polarity - PHY1 Lane 1): Normal | (Default)  (Polarity - PHY1 Clock Lane): Normal // This is to set predefined (coarse) CSI output frequency // CSI Phy 1 is 1500 Mbps/lane. 0x04,0x98,0x1D,0x00,0xF4, 0x04,0x98,0x03,0x20,0x2F, // (Default) 0x04,0x98,0x1D,0x00,0xF5, 0x04,0x98,0x04,0xB4,0x0F, //  (Port B Tunnel Mode): Enabled 0x04,0x98,0x04,0x8A,0xD0, // (Default)  (Port B - Lane Count): 4 0x04,0x98,0x03,0x34,0xE4, // (Default)  (Lane Map - PHY2 D0): Lane 0 | (Default)  (Lane Map - PHY2 D1): Lane 1 | (Default)  (Lane Map - PHY3 D0): Lane 2 | (Default)  (Lane Map - PHY3 D1): Lane 3 0x04,0x98,0x03,0x36,0x00, // (Default)  (Polarity - PHY2 Lane 0): Normal | (Default)  (Polarity - PHY2 Lane 1): Normal | (Default)  (Polarity - PHY3 Lane 0): Normal | (Default)  (Polarity - PHY3 Lane 1): Normal | (Default)  (Polarity - PHY2 Clock Lane): Normal // This is to set predefined (coarse) CSI output frequency // CSI Phy 2 is 1500 Mbps/lane. 0x04,0x98,0x1E,0x00,0xF4, 0x04,0x98,0x03,0x23,0x2F, // (Default) 0x04,0x98,0x1E,0x00,0xF5, // Tunnel Mode Configuration 0x04,0x98,0x03,0x13,0x02, //  (CSI_OUT_EN): CSI output enabled // Video Transmit Configuration for Serializer(s) 0x04,0x80,0x00,0x02,0x43, // DEV : REG2 | VID_TX_EN_Z (VID_TX_EN_Z): Enabled 0x04,0x82,0x00,0x02,0x43, // DEV : REG2 | VID_TX_EN_Z (VID_TX_EN_Z): Enabled
```

## Revision History

| REVISIONNUMBER | REVISION DATE | DESCRIPTION |
| - | - | - |
| 0 | 6/24 | Initial release |