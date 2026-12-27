<!-- lastmod 2024-08-14 -->
## MAX96752 User Guide UG-2231 Revision 0

<!-- image -->

## TABLE OF CONTENTS

| About the User Guide ................................................................................................................................................................................2 |
| - |
| Device Overview.........................................................................................................................................................................................2 |
| Start-up and Programming Sequence .....................................................................................................................................................2 |
| Register Configuration Sequencing - MAX96752................................................................................................................................2 |
| Dual-View ...................................................................................................................................................................................................3 |
| Pixel-Interleaved Dual-View Mode.......................................................................................................................................................4 |
| Side-by-Side Dual-View Mode ..............................................................................................................................................................5 |
| Line Interleaved Dual-View Mode ........................................................................................................................................................6 |
| Color Lookup Table (LUT) .........................................................................................................................................................................7 |
| Overview................................................................................................................................................................................................7 |
| Configuration.........................................................................................................................................................................................7 |
| oLDI Deserializers .............................................................................................................................................................................8 |
| Readback Restriction .......................................................................................................................................................................8 |
| Enabling LUTs ...................................................................................................................................................................................9 |
| Video Configuration and Routing .............................................................................................................................................................9 |
| Video Pipe Selection .............................................................................................................................................................................9 |
| Video Pipe Routing Registers ...............................................................................................................................................................9 |
| Dual oLDI Deserializer Video Configuration and Routing .......................................................................................................................9 |
| Overview................................................................................................................................................................................................9 |
| Operation.............................................................................................................................................................................................10 |
| LVDS Data Mapping ........................................................................................................................................................................11 |
| Single Pixel per Clock Output....................................................................................................................................................11 |
| Dual Pixel per Clock Output.......................................................................................................................................................12 |
| Output Programming.....................................................................................................................................................................13 |
| Color Lookup Table (LUT) ..............................................................................................................................................................13 |
| Spread-Spectrum Clocking............................................................................................................................................................13 |
| Odd/Even Pixel Interleaving in Dual oLDI Mode...........................................................................................................................14 |
| Video Replication and Dual-View Splitter Mode...........................................................................................................................14 |
| Application Examples .........................................................................................................................................................................14 |
| Configuration.......................................................................................................................................................................................17 |
| Programming Examples.................................................................................................................................................................19 |
| Stream at Single oLDI Output....................................................................................................................................................19 |
| Stream at Dual oLDI Output ......................................................................................................................................................20 |

| Swap Port Lane Mappings and Invert Signal............................................................................................................................20 |
| - |
| Status and Debug Registers................................................................................................................................................................20 |
| Status and Error Bits.......................................................................................................................................................................20 |
| Debug Procedure............................................................................................................................................................................21 |
| I 2 C Control Channel .................................................................................................................................................................................21 |
| Overview..............................................................................................................................................................................................21 |
| Port Access and Routing.....................................................................................................................................................................21 |
| I 2 C Registers.........................................................................................................................................................................................22 |
| Enabling I 2 C Pass-Through Channels.................................................................................................................................................22 |
| Control Channel Programming Example...........................................................................................................................................22 |
| UART Control Channel.............................................................................................................................................................................23 |
| Overview..............................................................................................................................................................................................23 |
| Base Mode............................................................................................................................................................................................23 |
| Bypass Mode........................................................................................................................................................................................23 |
| Port Access and Routing.....................................................................................................................................................................23 |
| UART Registers ....................................................................................................................................................................................24 |
| Serial Peripheral Interface ......................................................................................................................................................................24 |
| Overview..............................................................................................................................................................................................24 |
| MFP/CFG Pin Setup for SPI .................................................................................................................................................................25 |
| SPI Setup Registers .............................................................................................................................................................................25 |
| SPI Initialization ..................................................................................................................................................................................26 |
| SPI Example with Register Writes ......................................................................................................................................................26 |
| SPI Example using GMSL GUI and Evaluation Boards ......................................................................................................................28 |
| SPI With and Without Video Running.................................................................................................................................................28 |
| Data Integrity and Avoiding Buffer Overflow ....................................................................................................................................29 |
| General-Purpose Input and Output (GPIO)............................................................................................................................................31 |
| Overview..............................................................................................................................................................................................31 |
| Operation.............................................................................................................................................................................................31 |
| GPIO, GPI,GPO and ODO....................................................................................................................................................................32 |
| GPIO Pull-up and Pull-Down Resistor Setup.....................................................................................................................................32 |
| GPIO Output Driver Setup...................................................................................................................................................................33 |
| Configuring GPIO Forwarding ............................................................................................................................................................33 |
| GPIO Broadcasting..............................................................................................................................................................................33 |
| GPIO Delay Compensation .................................................................................................................................................................34 |
| Toggling GPIO Manually with Registers.............................................................................................................................................34 |

| GPIO Programming Example..............................................................................................................................................................35 |  |
| - | - |
| MFP Slew Rate .....................................................................................................................................................................................36 |  |
| Configuration..................................................................................................................................................................................37 |  |
| Audio.........................................................................................................................................................................................................37 |  |
| Overview..............................................................................................................................................................................................37 |  |
| Pin Access and Routing.......................................................................................................................................................................38 |  |
| Audio Setup Registers.........................................................................................................................................................................38 |  |
| Power Manager and Sleep Mode............................................................................................................................................................39 |  |
| Overview..............................................................................................................................................................................................39 |  |
| Device Power Operation.....................................................................................................................................................................39 |  |
| Power Supplies....................................................................................................................................................................................40 |  |
| Power Manager States ........................................................................................................................................................................40 |  |
| Reset (Power Down/Sleep) ............................................................................................................................................................41 |  |
| BOOT................................................................................................................................................................................................41 |  |
| RUN..................................................................................................................................................................................................42 |  |
| SAVED ..............................................................................................................................................................................................42 |  |
| Sleep Mode......................................................................................................................................................................................42 |  |
| Wake-up Sequences .......................................................................................................................................................................42 |  |
| Sleep Mode Limitations..................................................................................................................................................................42 |  |
| Not All Registers are Saved ............................................................................................................................................................43 |  |
| Voltage Monitoring/ADC..........................................................................................................................................................................43 |  |
| Overview..............................................................................................................................................................................................43 |  |
| Architecture.....................................................................................................................................................................................43 |  |
| Operation.............................................................................................................................................................................................43 |  |
| V DD Monitoring Details.....................................................................................................................................................................43 |  |
| Undervoltage Monitoring of V DD ................................................................................................................................................44 |  |
| V DD18 Monitoring Details ..................................................................................................................................................................44 |  |
| Undervoltage Monitoring of V DD18 ..............................................................................................................................................44 |  |
| V DDIO Monitoring Details ..................................................................................................................................................................44 |  |
| Error Reporting and Status.................................................................................................................................................................45 |  |
| ERRB Configuration ........................................................................................................................................................................45 |  |
| Latching Status Bits and Clearing Errors ......................................................................................................................................45 |  |
| Bandwidth Efficiency Optimization........................................................................................................................................................45 | Overview..............................................................................................................................................................................................45 |
| Calculating Bandwidth .......................................................................................................................................................................45 |  |
| www.analog.com Analog Devices | &#124; 4 |

Error Flags ................................................................................................................................................................................................  46

Overview ..............................................................................................................................................................................................  46

Device Error Flags  ................................................................................................................................................................................  47

Complete Use Case Programming Examples ........................................................................................................................................  48

Use Case Example 1 ............................................................................................................................................................................  48

Use Case Example 1 Script .............................................................................................................................................................  48

Use Case Example 2 ............................................................................................................................................................................  49

Use Case Example 2 Script .............................................................................................................................................................  49

## About the User Guide

This user guide is intended to be used in conjunction with other documents such as the device specific data sheets, errata documents, and other user and design guides. It provides explanations, examples, and instructions to help setup video configurations and use various features.

Examples shown in this guide do not consider errata fixes that may be necessary to ensure reliable operation in production. To obtain errata documents, on the Analog Devices website, search for a specific part, and review the Documentation section. Make sure to include any relevant errata writes in the final production software. In addition to the errata, it is also important to have the latest revision of the GMSL device for testing.

## Device Overview

GMSL2 serial links use packet-based, bidirectional architecture with forward and reverse channels. The forward channel transfers data from the serializer to the deserializer; the reverse channel transfers data from the deserializer to the serializer. GMSL2 devices have a forward serial bit rate of 6Gbps or 3Gbps and reverse channel serial bit rate of 187.5Mbps. See below for supported data rates/features by part number.

The MAX96752 is a full-featured GMSL2 Deserializer device. The MAX96752 is capable of 6Gbps or 3Gbps forward link rate (selectable by pulling up or down the CXTP pin and selectable with register writes). This device has a 187.5Mbps reverse direction rate.

Table 1. Comparison of the MAX96752 Family High Level Features

| Part Number | Forward Link Rate | Coax/STP | Output | GMSLLinks | ASIL Rating |
| - | - | - | - | - | - |
| MAX96752 | 3 or 6Gbps | Coax or STP | Dual oLDI | 2 | B |

The MAX96752 has 5 two-state configuration pins for bootstrapping the device address, GMSL link rate, STP/COAX modes, and I2C/UART Control Channel Modes.

CXTP pin selects coaxial operation at 6Gbps when set high or selects shielded-twisted-pair operational mode at 3Gbps when set low.

I2CSEL pin selects I2C operation of the Primary Control Channel when set high or selects UART operation of the Primary Control Channel when set low.

ADD0, ADD1, and ADD2 pins allow configuration of different device addresses.

## Start-up and Programming Sequence

## Register Configuration Sequencing -MAX96752

Aside from the sequencing required for the GMSL link and video throughput, there are sequencing requirements for the register configurations of features in GMSL devices. The register configuration sequences are divided into groups. The configuration groups must be done in sequence as described below, but the sequence of configurations within each group is flexible.

Table 2. Configuration Sequencing

| Feature/Event | Action/Observation | Sequence Group |
| - | - | - |
| Power Up* | Power the device and raisePWDNB | 0 |
| Link Reset* | Set RESET_LINK = 1. Hold link in reset during configuration to prevent multi-master I2C conflicts with remote side of the GMSL link. | 1 |
| GMSLPHYConfig | Configure GMSL PHY and optimizations, if needed. | 2 |
| Color Mapping Config -> LUT | Configure and enable the Color Lookup Table. | 2 |
| Watermark | Configure and enable watermark before video throughput. | 2 |
| I2S Config | Configure I2S routing, Stream ID, and enable ports. | 2 |
| oLDI Config* | Configure oLDI port - single vs dual, lane swapping, etc. | 2 |
| Main I2C / UART Config and CRC | Configuration changes from default (eg CRC ARQ). | 2 |
| I2C / UART PT Config | Configuration and enabling of passthrough channels. | 2 |
| SPI Config and CRC | Configuration and enabling of SPI channels. | 2 |
| GPIO Config | Configuration and enabling of GPIO channels. | 2 |
| V-sync Output Config | Configuration and enabling of V-Sync Output is a debug feature. Enable if needed. Should not be used in production. | 2 |
| Interrupt handling (ERRB) | Enable selected errors to the ERRB pin for system error handling and ASIL requirements. Depending on the configuration chosen, may need to clear initial conditions (may need to be done after links are locked). | 2 |
| SSC Config and Enable | Configure Spread Spectrum Clocking. Deserializer must be configured before serializer. | 2 |
| Release Link Reset* | Set RESET_LINK = 0 | 3 |
| LINK Lock* | Observe LINK LOCK through register or pin. | 4 |
| Video Lock* | Observe VIDEO LOCK if there is video throughput. Video Lock indicates there is video output from the deserializer | 5 |

## Dual-View

Dual-view is a configurable feature that enables a single serializer to support two different video streams. A serializer with dual-view enabled can receive a video stream comprising two videos combined into a single frame. This combined frame is called a superframe.

The dual-view block takes the incoming superframe video stream, splits it into two video streams according to the enabled mode, and outputs the video onto two independent GMSL stream IDs. The output video streams can then be routed to one or more deserializers depending on the application.

In the example below, a superframe of 3840x1200 at 60Hz is created in the SoC by combining two videos side-byside into a single frame. The superframe is output from the SoC and received by the serializer. The serializer, with symmetric dual-view enabled, splits the superframe into two separate video streams marked as Video A and Video B in Figure 1 . Each of these streams is 1920x1200 at 60Hz.

Total Resolution = 3840x1200 @ 60Hz

Figure 1. Example of Side-by-Side Symmetric Dual-View

<!-- image -->

Symmetric Dual-view modes require that constituent videos (i.e., the subframes) of the incoming superframe have identical timing (i.e., active resolution, blanking interval, and frame rate). Three types of symmetric dual-view superframes are supported:

- Pixel-interleaved Dual-view mode
- Side-by-side Dual-view mode
- Line-interleaved Dual-view mode

The choice of Dual-view mode is dependent on the superframe timing as output by the SoC and received by the serializer. In each mode, the serializer should be configured to match the superframe that was created by the SoC. When configured, the superframe is split into two symmetrical video frames by the dual-view block of the serializer and output onto two independent GMSL stream IDs. Figure 2 shows the timings for each subframe, Video A and Video B. Single Frame Timing

Figure 2. Single Frame Timing

<!-- image -->

## Pixel-Interleaved Dual-View Mode

Pixel-interleaved mode (also known as Column-interleaved mode) separates the video stream by assigning every odd pixel to one stream and every even pixel to another stream ( Figure 3 ). This includes the horizontal blanking, which is split in half and symmetrically distributed to the two video streams. Vertical blanking timing is maintained from superframe to each subframe video stream. The PCLK is divided by two for each subframe.

Figure 3. Pixel-Interleaved Dual-View Mode

<!-- image -->

## Side-by-Side Dual-View Mode

Side-by-side mode is used to split the superframe in half by creating subframes from the left and right halves of the superframe as shown in Figure 4 . Side-by-side Dual-view mode works by first converting the superframe data into pixel-interleaved data. Then, the pixel-interleaved data is separated by assigning every odd pixel to one stream and every even pixel to another stream. When side-by-side Dual-view mode is enabled, the dual-view block measures the length of the superframe line that contains the side-by-side image format. Assuming that the pixel-length of the line is 2N, the pixels are reordered in the following sequencing:

<!-- formula-not-decoded -->

The odd pixels are sent to one video stream and even are sent to another stream.

Horizontal blanking is split symmetrically between streams, and vertical timing is maintained from superframe to the two subframe video streams. The PCLK is divided by two for each subframe.

Figure 4. Side-by-Side Dual-View Mode

<!-- image -->

## Line Interleaved Dual-View Mode

In Line-interleaved mode, the incoming data is split horizontally line-by-line ( Figure 5 ). Odd lines (beginning with the first active line of a frame) contain Video A; even lines contain Video B. When Line-interleaved mode is enabled, odd lines are split into one video stream and even into the other. Horizontal blanking timing is maintained from superframe to subframe, but vertical timing is symmetrically split between streams. The PCLK is divided by two for the subframes. Superframe Timing

Figure 5. Line-Interleaved Dual-View Mode

<!-- image -->

## Color Lookup Table (LUT)

## Overview

All GMSL2 oLDI and eDP/DP deserializers contain Color Lookup Tables (LUT) that support automatic 1:1 translation of all RGB888 pixel color values to any desired RGB888 pixel color values. The LUTs are generally used for color filtering or gamma correction.

The color LUT enables 1:1 translation of 8-bit color input data to any 8-bit color output values. The color LUT comprises three discrete color channels that accept 8-bit wide input for each color (i.e., red, green, and blue) with 256-entry depth. Each LUT RGB color sub-system has a separate configuration register block that can be programmed to automatically translate incoming pixel data. If color translation is needed, all three color LUTs must be configured and enabled.

No configuration of the color LUTs is required for a straight 1:1 mapping of the input data to output data. By default, the color LUTs are disabled and bypassed such that pixel values are not translated to other values. If pixel value translation is needed, the LUT registers should be programmed before enabling the color LUT block.

All oLDI deserializers have one video pipe and one LUT, while eDP/DP deserializers have four video pipes and four LUTs.

Figure 6 shows the LUT and LUT RGB sub-system architecture with incoming pixel data, the RBG LUTs, and the output pixel data. Note that each color can be user-programmed independently.

Figure 6. RGB Pixel Data Translation using Color Lookup Tables (LUT)

<!-- image -->

## Configuration

At power-up, the LUTs are assigned random values but are not enabled. The LUTs should first be configured via the appropriate register space(s) before setting the register enable bit.

The beginning of the register address space for each LUT corresponds to the LSB of the respective color.

The LUT can be reverted to a 1:1 straight color mapping after the random value assignment at power-up. For example, use the following programming pattern to revert the red color LUT of the oLDI deserializer to 1:1 mapping values:

- 0x1000 = 0x00
- 0x1001 = 0x01
- 0x1002 = 0x02
- …
- 0x10FF = 0xFF

Enable the LUT using the LUT\_x\_EN register bit after programming the LUT registers.

The tables below contain the LUT register information. These include the address range for each LUT and their corresponding enable bits.  After configuring, the incoming pixel data will automatically translate to the new output LUT values after enabling the LUT enable bit.

Note: LUTs cannot be partially enabled. If color translation is needed, all three LUTs must be enabled. See Enabling LUTs for more information.

## oLDI Deserializers Table 3. oLDI Deserializer LUT Registers

| Field / Register Name | Address Range / RegisterName | Bit Position | Default Value | Description |
| - | - | - | - | - |
| LUT_A (RED) register space | 0x1000 - 0x10FF |  | Random | Address Range for RED LUT Data |
| LUT_B (GREEN) register space | 0x1100 - 0x11FF |  | Random | Address Range for GREEN LUT Data |
| LUT_C (BLUE) register space | 0x1200 - 0x12FF |  | Random | Address Range for BLUE LUT Data |
| LUT_A_EN | 0x01CD / OLDI0 | 0 | 0: Disabled | Enables LUT_A (RED) translation |
| LUT_B_EN | 0x01CD / OLDI0 | 1 | 0: Disabled | Enables LUT_B (GREEN) translation |
| LUT_C_EN | 0x01CD / OLDI0 | 2 | 0: Disabled | Enables LUT_C (BLUE) translation |

## Readback Restriction

The following sequence is common in typical use cases:

- Program the LUT translation values.
- Readback the LUT translation values (to ensure proper programming).
- Enable the LUT.

LUT translation values will not readback correctly (e.g., 0xFF) in GMSL2 devices unless valid video data is received by the deserializer. The internal block is powered down until valid video data is received.

However, writes to the LUT are always valid (even when valid video data does not exist) if the I2C/UART ACK is received to confirm the register write. To confirm the LUT values by reading back via I2C/UART, valid video data is required.

## Enabling LUTs

Although LUT\_A, LUT\_B, and LUT\_C have separate enable registers in GMSL2 devices, the LUTs cannot be enabled partially. All LUTs (i.e., LUT\_A, LUT\_B, and LUT\_C) in a single video pipe must be enabled/disabled together for proper operation.

If configuration of a single color LUT is required, but the others are not, configure the single LUT with the desired translation values and the remaining LUTs with 1:1 mapping values. For example, if only red color translation is needed, populate LUT\_A with the desired translation values and fill green (LUT\_B) and blue (LUT\_C) with the linear 1:1 translation values.

## Video Configuration and Routing

## Video Pipe Selection

Video pipes must be configured to match video streams between the deserializer and serializer. This programming step is typically done following link initialization and ensures that the deserializer properly receives video data from the serializer. By default, the deserializer is programmed to accept the most common stream from the serializers, and configuration is not usually needed.

## Video Pipe Routing Registers

Select the serializer stream ID to match the video streams (STR\_ID) from the serializers for each deserializer video pipe. GMSL serializers can have up to four video pipes (X, Y, Z, and U). These are annotated as 2 bits representing the stream ID (Ex. Pipe X = 0b00, Pipe Y = 0b01, Pipe Z = 0b10, and Pipe U = 0b11). GMSL display deserializers have usually one video pipe which is also annotated as 2 bits representing the stream ID.

By default, the MAX96752 serializer video pipes are turned on and stream ID 0b00 is selected.

Table 4. MAX96752 Video Pipe Routing Registers

| Register Address | BitfieldName | Bits | POR | Decode |
| - | - | - | - | - |
| 0x50 | STR_SEL[1:0] | 1:0 | 0b00 | 0b00: Receive str_id=00 0b01: Receive str_id=01 0b10: Receive str_id=10 0b11: Receive str_id=11 |

## Dual oLDI Deserializer Video Configuration and Routing

## Overview

OpenLDI (oLDI) is a high-bandwidth digital-video interface that uses low-voltage differential signaling (LVDS) to transmit digital video without digital-to-analog conversion or complex decoding protocols. GMSL2 oLDI deserializers convert single- or dual-link GMSL2 input to single or dual oLDI video output with flexible output configurations, a color lookup table (LUT) for gamma correction, and programmable spread-spectrum clocking (SSC).

oLDI output configurations:

- Single port (4 or 8 lanes) or dual port (2x4 lanes)
- 1x4, 2x4, or 1x8 oLDI output lane configurations

Each port supports pixel clock rates up to 150MHz (300MHz in dual port mode). Refer to the Bandwidth Efficiency Optimization subsection for additional information.

## Operation

GMSL2 oLDI deserializers receive GMSL data from the serial link and convert it to video data. The video data is then transmitted by the video pipes and mapped to ports A and/or B of the output interface. The output video interface has user-configurable port arrangements and can transmit single or dual oLDI video in either oLDI or VESA formats (see LVDS Data Mapping below).

Table below contains the oLDI output video interface pin numbers, names, and descriptions.

Table 5. Dual oLDI Interface Pin Descriptions

| Pin Number | PinName | Function |
| - | - | - |
| TxOUT_A3+ | LVDS Data Output Port A | 30 |
| TxOUT_A3- | LVDS Data Output Port A | 31 |
| TxOUT_A2+ | LVDS Data Output Port A | 32 |
| TxOUT_A2- | LVDS Data Output Port A | 33 |
| TxOUT_A1+ | LVDS Data Output Port A | 36 |
| TxOUT_A1- | LVDS Data Output Port A | 37 |
| TxOUT_A0+ | LVDS Data Output Port A | 38 |
| TxOUT_A0- | LVDS Data Output Port A | 39 |
| TxCLK_OUTA+ | LVDS Clock Output Port A | 34 |
| TxCLK_OUTA- | LVDS Clock Output Port A | 35 |
| TxOUT_B3+ | LVDS Data Output Port B | 46 |
| TxOUT_B3- | LVDS Data Output Port B | 47 |
| TxOUT_B2+ | LVDS Data Output Port B | 48 |
| TxOUT_B2- | LVDS Data Output Port B | 49 |
| TxOUT_B1+ | LVDS Data Output Port B | 52 |
| TxOUT_B1- | LVDS Data Output Port B | 53 |
| TxOUT_B0+ | LVDS Data Output Port B | 54 |
| TxOUT_B0- | LVDS Data Output Port B | 55 |
| TxCLK_OUTB+ | LVDS Clock Output Port B | 50 |
| TxCLK_OUTA- | LVDS Clock Output Port B | 51 |

The GMSL2 oLDI deserializer generates the oLDI clock output from the tracked and measured clock frequency of the video input at the connected serializer. Figure 7 shows the LVDS pulse positions with the oLDI clock.

Figure 7. LVDS pulse positions

<!-- image -->

GMSL2 oLDI deserializers can be configured as single port (4 or 8 lanes) or dual port (2x4 lanes) to accommodate a range of display applications. Each port supports pixel clock (PCLK) rates up to 150MHz and a combined PCLK of 300MHz in Dual-port mode. Video data can be mapped to oLDI ports A, B, or both. Additionally, video lanes can be inverted and/or swapped to assist in compatibility with display interfaces. Both oLDI and VESA output formats are supported.

## LVDS Data Mapping

The following sections provide the LVDS data mapping for single- and dual-port oLDI output.

## Single Pixel per Clock Output

Figure 8. Single oLDI Port Mapping (oLDI/Format 1)

<!-- image -->

Figure 9. Single oLDI Port Mapping (VESA/Format 2)

<!-- image -->

## Dual Pixel per Clock Output

The first pixel is mapped to TxOUTA.

Figure 10. Dual oLDI Port Mapping (oLDI/Format 1)

<!-- image -->

Figure 11. Dual oLDI Port Mapping (VESA/Format 2)

<!-- image -->

## Output Programming

- Output ports are configurable as 1x4, 1x8, or 2x4 lanes. Refer to the Configuration section for programming details related to this block.
- oLDI ports can be configured as 4-lane (for RGB888) or 3-lane (for RGB666) with the OLDI\_4TH\_LANE register bit.
- The oLDI output lanes can be inverted and/or swapped. The LANE\_SEL\_* registers select the output pin mapping for the port and lane designated by the register name; the LANE\_INV\_* registers invert the polarity of the port and lane designated by the register name.
- Vertical sync (VS) can be viewed on GPIO01. An optional single-cycle glitch filter is enabled with the VS\_OUT\_EN register bit.

## Color Lookup Table (LUT)

The LUT enables 1:1 translation of 8-bit RGB color input data to any 8-bit RGB color output values. The feature is primarily intended for color filtering and gamma correction. The LUT consists of three discrete color channels that accept 8-bit wide entry for each color (i.e., red, green, and blue) with 256-entry depth. Refer to the Color Lookup Table (LUT) section for additional information and configuration details.

## Spread-Spectrum Clocking

The oLDI output port can be programmed to have 0.5% center spread-spectrum clocking (SSC) with a 20kHz to 40kHz triangular modulation frequency. It is possible to program the spread-spectrum percentage up to 4% with the config\_spread\_bit\_ratio bitfield (register DPLL\_3).

Note: oLDI SSC mode programming is independent of the GMSL high-speed clock SSC mode.

## Odd/Even Pixel Interleaving in Dual oLDI Mode

The oLDI output processor can split the output of the two oLDI ports at half the PCLK frequency by using the activehigh or active-low versions of the DE or HS signals for even/odd pixel alignment or no alignment.

In Single-port mode, the maximum oLDI PCLK of 150MHz supports up to FHD (1920x1080 24-bit/60Hz) or equivalent. In Dual-port mode, the interleaved even and odd pixels of the video stream are split and routed to the A and B output ports and transmitted to a single display. This process divides the video PCLK by a factor of two at the oLDI ports. For FHD video, the clocking on each port is approximately 75MHz and is below the FM radio band.

In Dual-port mode, the GMSL2 oLDI deserializers support up to a 300MHz PCLK if both GMSL2 link inputs are used. This enables display of interleaved WQXGA (2560x1600 24-bit/60Hz) or equivalent video. If only one GMSL link is used, the maximum PCLK is limited to approximately 217MHz by the 6Gbps link bandwidth. This enables display of 2560x1080 24-bit/60Hz video or equivalent.

## Video Replication and Dual-View Splitter Mode

oLDI deserializer replication enables identical FHD (or equivalent) video to be sent to two displays. Dual-view splitter mode supports column-interleaved FHD displays with different content split from a single video stream. Ports A and B can be swapped as needed. Note that side-by-side to column-interleaved conversion is processed on the serializer side; reference the Dual-View section for additional information.

## Application Examples

GMSL2 oLDI deserializers have a single video pipeline and support single video streams, video replication, and dual-view splitting.

The application examples illustrated below show a GMSL2 system with an HMDI source and HDMI serializer. These configurations are also possible with MIPI DSI and CSI-2 sources. Reference the appropriate serializer section for configuration details. GMSL2 oLDI deserializer programming is detailed below in the Configuration section.

In Figure 12 , the serializer transmits a single video stream to the oLDI deserializer. The oLDI deserializer outputs to one connected display in either single or dual oLDI mode.

Figure 12. Serializer Single Link Mode with oLDI Deserializer Single or Dual Mode

<!-- image -->

In Figure 13 , the serializer in pixel-interleaved dual-view mode receives a superframe from the video source. The dual-view block splits the superframe and transmits the pixel-interleaved data on the serial link. The oLDI

deserializer operates in splitter mode to split pixel-interleaved data into two video streams. The streams are transmitted from separate oLDI ports to two connected displays.

Figure 13. Serializer Dual-View Mode with oLDI Deserializer Splitter Mode

<!-- image -->

The GMSL2 system in Figure 14 is configured for GMSL2 dual link mode. Video is transmitted from the serializer on dual GMSL2 links. The oLDI deserializer outputs to one connected display in either single or dual oLDI mode.

Figure 14. Single Video Stream and GMSL2 Dual Link Mode

<!-- image -->

The serializer in Figure 15 transmits a replicated video stream in GMSL2 dual link mode to two connected oLDI deserializers. Each oLDI deserializer outputs to one connected display in either single or dual oLDI mode.

Figure 15. Single Video Stream with Serializer Replication

<!-- image -->

In Figure 16 , the serializer transmits one video stream to the oLDI deserializer. The deserializer replicates the video by sending identical streams to both oLDI ports, which are connected to separate displays.

Figure 16. Single Video Stream with oLDI Deserializer Replication

<!-- image -->

## Configuration

This section contains the registers relevant to oLDI output. oLDI port configuration registers are presented in Table 6 . Reference the Programming Examples section below for use-case applications. Note that applications may require serializer configuration (refer to appropriate sections in this document for details).

For proper operation in oLDI Splitter Mode, the display timing parameters must have an even number of PCLK cycles before the oLDI split. If this is not applied, the synchronization between line starts of the two LVDS ports may become skewed.

Program the output format of the LVDS port with OLDI\_FORMAT with the format of the connected display to ensure proper color mapping.

Note: All registers in Table 6 (except OLDI SSEN) must only be set when VID\_LOCK = 0. The OLDI\_SPL\_POL bit in register OLDI1 (0x1CE) must always be set to 0 for dual oLDI applications.

Table 6. oLDI Port Configuration Registers

| Register Address | Bitfield | Description | Decode |
| - | - | - | - |
| OLDI_OUTSEL | Selects which oLDI port to use for this data output. | 0b0: Port A 0b1: Port B | 0x1CE |
| OLDI_FORMAT | Output format of LVDS port. | 0b0: oLDI 0b1: VESA | 0x1CE |
| OLDI_4TH_LANE | oLDI lane count. | 0: 4 lanes 1: 3 lanes | 0x1CE |
| OLDI_SWAP_AB | Swaps oLDI ports A and B. | 0b0: Ports A and B not swapped 0b1: Ports A and B swapped | 0x1CE |
| OLDI_SPL_EN | oLDI Splitter enable. | 0b0: Splitter disabled 0b1: Splitter enabled | 0x1CE |
| OLDI_SPL_MODE | oLDI Splitter mode. | 0b00: Random 0b01: Split with HS 0b10: Split with VS 0b11: Split with DE | 0x1CE |
| OLDI_SPL_POL | Set to 0 for dual oLDI applications. | 0b0: Falling edge 0b1: Rising edge | 0x1CE |
| PD_LVDS_B | Selects power-up/power-down status for LVDS output driver B. | 0b0: LVDS output driver B powered up 0b1: LVDS output driver B powered down | 0x1CF |
| PD_LVDS_A | Selects power-up/power-down status for LVDS output driver A. | 0b0: LVDS output driver A powered up 0b1: LVDS output driver A powered down | 0x1CF |
| OLDI_DUP | Selects whether or not to duplicate oLDI at both ports | 0b0: oLDI not duplicated 0b1: oLDI duplicated at both ports | 0x1CF |
| SSEN | Enables spread spectrum oLDI output clock. Spread percentage is adjusted from OLDIPLL registers. Default percentage is 0.5%. | 0b0: Spread spectrum disabled 0b1: Spread spectrum enabled | 0x1CF |

Table 7 contains registers used to output polarity inversion and output pin mapping. Polarity is inverted on a laneby-lane basis. The pin mapping registers enable programming the pin assignments for the oLDI output ports and lanes. It is not recommended to change the default settings of these registers unless the TCON or the timing converter device requires such custom changes.

Table 7. oLDI Output Polarity Inversion and Pin Mapping Registers

| Register Address | Bitfield | Description | Decode |
| - | - | - | - |
| 0x1D0 LANE_INV_B0 | Lane B0 polarity inversion | 0b0: Lane polarity not inverted 0b1: Lane polarity inverted |  |
| LANE_INV_A0 | Lane A0 polarity inversion | 0b0: Lane polarity not inverted 0b1: Lane polarity inverted | 0x1D0 |
| LANE_INV_B1 | Lane B1 polarity inversion | 0b0: Lane polarity not inverted 0b1: Lane polarity inverted | 0x1D1 |
| 0x1D1 LANE_INV_A1 | Lane A1 polarity | inversion inverted | 0b0: Lane polarity not 0b1: Lane polarity inverted |
| LANE_SEL_B0[2:0] | Selects oLDI Port B Lane 0 output pins | 0b000: Output from B0 0b001: Output from B1 0b010: Output from B2 0b011: Output from B3 0b100: Output from BCLK 0b101: Reserved 0b110: Reserved 0b111: Reserved | 0x1D0 |
| LANE_SEL_A0[2:0] | Selects oLDI Port A Lane 0 output pins | 0b010: Output from A2 0b011: Output from A3 0b100: Output from ACLK 0b101: Reserved 0b110: Reserved | 0x1D0 |
| LANE_SEL_B1[2:0] | Selects oLDI Port B Lane 1 output pins | 0b000: Output from B0 0b001: Output from B1 0b010: Output from B2 0b011: Output from B3 0b100: Output from BCLK 0b101: Reserved 0b110: Reserved 0b111: Reserved | 0x1D1 |
| LANE_SEL_A1[2:0] | Selects oLDI Port A Lane 1 output pins | 0b000: Output from A0 0b001: Output from A1 0b010: Output from A2 0b011: Output from A3 0b100: Output from ACLK 0b101: Reserved 0b110: Reserved 0b111: Reserved | 0x1D1 |

PRBS registers are presented in Table 8 .

Table 8. PRBS Registers

| Register Address | Bitfield | Description | Decode |
| - | - | - | - |
| VPRBS_FAIL | Video PRSB pass/fail. | 0b0: Video PRBS check passed 0b1: Video PRBS check failed | 0x1CD |
| VPRBS_CHK_EN | Enables video PRBS | checker. 0b0: Video PRBS checker disabled 0b1: Video PRBS checker enabled | 0x1CD |

Table 9 contains registers used to enable the LUT; reference the Color Lookup Table (LUT) section for additional information.

## Table 9. LUT Registers

| Register Address | Bitfield | Description | Decode |
| - | - | - | - |
| LUT_C_EN | Enables Color C lookup table (LUT) [23:16] | 0b0: Color C LUT disabled 0b1: Color C LUT enabled | 0x1CD |
| LUT_B_EN | Enables Color B lookup table (LUT) [15:8] | 0b0: Color B LUT disabled 0b1: Color B LUT enabled | 0x1CD |
| LUT_EN_A | Enables Color A lookup table (LUT) [7:0] | 0b0: Color A LUT disabled 0b1: Color A LUT enabled | 0x1CD |

Sync signals can be viewed on GPIO01 if enabled with the registers in Table 10 . Reference the device-specific data sheet for pin-mapping details.

## Table 10. GPIO Sync Signal Output

| Register Address | Bitfield | Description | Decode |
| - | - | - | - |
| 0x1CF | VS_OUT_EN | Output VSYNC from GPIO. | 0b0: VSYNC not output 0b1: Output VSYNC from GPIO |

## Programming Examples

## Stream at Single oLDI Output

Perform the following writes in the oLDI deserializer:

OLDI\_OUTSEL = Select LVDS output port (A or B) to put the LVDS video data

OLDI\_FORMAT = Select the mapping format (oLDI or VESA) for the LVDS port

OLDI\_4TH\_LANE = Select 24- or 18-bit output (i.e., 4- or 3-lane output port)

OLDI\_DUP = Select if the same video should be duplicated on both LVDS ports

## Stream at Dual oLDI Output

Perform the following writes in the oLDI deserializer:

OLDI\_FORMAT = Select the mapping format (oLDI or VESA) for the LVDS port

OLDI\_4TH\_LANE = Select 24- or 18-bit output (i.e., 4- or 3-lane output port)

OLDI\_SPL\_MODE = 3

OLDI\_SPL\_EN = 1

OLDI\_SWAP\_AB = Swap routing of even or odd pixels to ports A and B

OLDI\_SPL\_POL = 0

## Swap Port Lane Mappings and Invert Signal

Swap port A lanes 1 and 2, and invert lane 2 polarity. Perform the following writes in the oLDI deserializer:

LANE\_SEL\_A1 = 2 (lane 1 pins output internal lane 2)

LANE\_SEL\_A2 = 1 (lane 2 pins output internal lane 1)

LANE\_INV\_A2 = 1 (invert polarity of lane 2 pins)

## Status and Debug Registers

## Status and Error Bits

The following register bits provide status and error information related to LVDS output.

VID\_LOCK -(register VIDEO\_RX8) -Indicates that a valid video stream is received for the selected channel ID, the video pipeline is locked, and that the video stream is properly recovered by the LVDS to drive the display.

VID\_PKT\_DET -(register VIDEO\_RX8) -Indicates that a stream of video packet for the selected stream ID is detected by the deserializer.

DUAL\_OLDI\_AUTO\_RST\_ALIGNED -(register VRX46) -This bitfield reports if the oLDI output has reset itself after detecting a non-alignment on the oLDI outputs. Only applicable if DUAL\_OLDI\_AUTO\_RST\_ALIGN = 1.

OUT\_STUCK\_ERR\_FLAG -(register INTR3) -Flag is asserted when the oLDI output is stuck either low or high. Enable with the OUT\_STUCK\_ERR\_OEN bit. The flag is cleared when read if the output stuck event has been resolved.

OUT\_OPEN\_ERR\_FLAG -(register INTR3) -Flag is asserted when the oLDI output is open. Enable with the OUT\_OPEN\_ERR\_OEN bit. The flag is cleared when read if the output open even has been resolved.

Refer to the Error Flags section for additional information.

The following video receiver status registers and interrupts may also be used:

- Line CRC interrupt (LCRC\_ERR\_FLAG).
- Video block length error interrupt (VID\_BLK\_LEN\_ERR).
- Video sequence number error (VID\_SEQ\_ERR).

## Debug Procedure

If the oLDI deserializer is not performing as expected, perform the following sequence:

Ensure that minimum and maximum frequency limits have not been exceeded.

Verify that a valid video stream is detected by the deserializer (VID\_PKT\_DET).

Verify that a valid video stream is received and recovered for the selected channel ID and that it is properly recovered by the LVDS (VID\_LOCK).

Ensure that the oLDI split control signal is properly mapped to the falling edge of the DE signal (OLDI\_SPL\_MODE and OLDI\_SPL\_POL).

Ensure that oLDI ports A and B are properly mapped (OLDI\_SWAP\_AB).

Set DUAL\_OLDI\_AUTO\_RST\_ALIGN = 1 if pixels are being swapped between oLDI Tx ports in Dual oLDI mode applications.

Check that the 4 th  LVDS lane is not disabled for 24-bit video (OLDI\_4TH\_LANE).

## I 2 C Control Channel

## Overview

The primary I 2 C control channel is used to provide access to both serializer and deserializer registers across the GMSL link. This provides flexibility where the registers for both serializer and deserializer are accessible from whichever side the main microcontroller resides. For camera applications, the main microcontroller typically resides on the deserializer side, while for display applications, the main microcontroller typically resides on the serializer side.

The pass-through I 2 C channels are used to send I 2 C data across the GMSL link. The pass-through channels can access the remote-side devices connected through the corresponding pass-through ports but cannot access the serializer or deserializer registers.

When making changes to any of the serializer or deserializer I 2 C configuration, such as enabling or disabling an I 2 C channel, a 10µs delay from the write acknowledgement (ACK) to the next transaction is required.

## Port Access and Routing

The MFPs shown in the table below are used for the I2C primary and pass-through channels.

## · MAX96752 Pins for I 2 C

| Pin | Default Function | I 2 C Function | Notes |
| - | - | - | - |
| 40 | GPIO03 | SDA1 | Enable I 2 C pass-through via register |
| 42 | GPIO05 | SCL1 | Enable I 2 C pass-through via register |
| 27 | SDIR | SDA2 | Enable I 2 C pass-through via register |
| 29 | WSIR | SCL2 | Enable I 2 C pass-through via register |
| 8 | SDA_RX | N/A | I 2 C or UART function selected via CFG0 pin |
| 9 | SCL_TX | N/A | I 2 C or UART function selected via CFG0 pin |
| 1 | I2CSEL | I2CSEL | Selects I 2 C or UART on power-up. Latch high to select I 2 C. |

On power-up the device should be set to I 2 C mode via the CFG0 latch. The function names in the above MFP table and ensuing I 2 C sections assume the device has been configured for I 2 C mode.

By default, the primary I 2 C control channel lines are brought out on MFP8 and MFP9 for SDA and SCL, respectively. One can disable the primary control channel's line access by setting field DIS\_LOCAL\_CC in register 0x1. One can also disable access to remote device control by setting field DIS\_REM\_CC in register 0x1.

## I 2 C Registers

Below table has registers that are needed to enable/disable primary and pass-through I 2 C channels.

Table 11. MAX96752 I 2 C Registers

| Register Address | Bits | POR | Decode |
| - | - | - | - |
| 0x01 | 4 | 0b0 | IIC_1_EN, Bit [4] Enable I 2 C pass-through channel 1 |
| 0x01 | 5 | 0b0 | IIC_2_EN, Bit [5] Enable I 2 C pass-through channel 2 |
| 0x02 | 5 | 0b0 | DIS_LOCAL_CC, Bit [5]: Disable primary I 2 C Control Channel connection to SDA and SCL pins |
| 0x02 | 4 | 0b0 | DIS_REM_CC, Bit [4]: Disable access to remote device control-channel over GMSL link |
| 0x03 | 4 | 0b0 | I2CSEL, Bit [4] select between UART and I 2 C for Primary Control Channel. Bootstrapped with the I2CSEL pin |

## Enabling I 2 C Pass-Through Channels

When enabling a I 2 C pass-through channel, other MFP functions must be disabled first.

With MAX96752 the user can bring out the first pass-through I 2 C channel (SDA1\_RX1/SCL1\_TX1) on pin 40/pin 42. The second pass-through I2C channel (SDA2\_RX2/SCL2\_TX2) can also be programmed on pin 27/ pin 29. Passthrough channels are enabled by setting the fields IIC\_1\_EN and IIC\_2\_EN in register 0x1.

## Control Channel Programming Example

Below example shows the register writes needed to enable I 2 C pass-through channel 1 on MAX96751 and MAX96752.

#DES I2C Address=0x90

#SER I2C Address=0x80

#Enable I2C Pass-through channel 1 on DES

0x90,0x0001,0x12

#Enable I2C Pass-through channel 1 on SER

0x80,0x0001,0x58

## UART Control Channel

## Overview

The primary UART control channel is used to provide access to both serializer and deserializer registers across the GMSL link. This provides flexibility where the registers for both serializer and deserializer are accessible from whichever side the main microcontroller resides (for camera applications, the main microcontroller typically resides on the deserializer side).

The pass-through UART channels are used to send UART data across the GMSL Link. The pass-through channels can access the remote-side devices connected through the corresponding pass-through ports but cannot access the serializer or deserializer registers.

Note: When making changes to any of the serializer or deserializer UART configuration, such as enabling or disabling an UART channels, a 10µs delay from the write acknowledgement (ACK) to the next transaction is required.

## Base Mode

Base mode allows the device registers of both the serializer and deserializer to be accessed by the host microcontroller. It is the default mode for the primary UART control channel on power-up.

## Bypass Mode

In Bypass mode, both the serializer and deserializer ignore all UART commands from the microcontroller. The serializer/deserializer registers are not accessible, and the microcontroller can freely communicate with any peripherals using its defined UART protocol. In this mode, the UART commands are still sent over the GMSL link. This mode prevents inadvertent programming of the serializer/deserializer registers and can be switched in and out of during normal operation.

## Port Access and Routing

The MFPs shown in the table below are used for the UART primary and pass-through channels.

Table 12. MAX96752 MFP pins for UART

| Pin | Default Function | UARTFunction #1 | Notes |
| - | - | - | - |
| 40 | GPIO03 | RX1 | Enable UART pass-through via register |
| 42 | GPIO05 | TX1 | Enable UART pass-through via register |
| 27 | GPIO06 | RX2 | Enable UART pass-through via register |
| 29 | GPIO08 | TX2 | Enable UART pass-through via register |
| 8 | SDA _RX | RX | I2C or UART function selected via I2CSEL pin |
| 9 | SCL_TX | TX | I2C or UART function selected via I2CSEL pin |
| 1 | I2CSEL | I2CSEL | Selects I 2 C or UART on power-up. Latch low to select UART. |

On power-up the device should be set to UART mode via the I2CSEL pin state. The function names in the above MFP table and ensuing UART sections assume the device has been configured for UART mode.

By default, the primary UART control channel lines are brought out on MFP8 and MFP9 for RX and TX, respectively. The user can disable the primary control channel's line access by setting field DIS\_LOCAL\_CC in register 0x01. One can also disable access to remote device control by setting field DIS\_REM\_CC in register 0x01.

## UART Registers

## Table 13. MAX96752 UART Registers

| Register Address | Bits | POR | Decode |
| - | - | - | - |
| 0x02 | 5 | 0b0 | DIS_LOCAL_CC, Bit [5]: Disable primary UART Control Channel connection to RX and TX pins |
| 0x02 | 4 | 0b0 | DIS_REM_CC, Bit [4]: Disable access to remote device control-channel over GMSL link |
| 0x03 | 2 | 0b0 | UART_1_EN, Bit [2] Enable UART pass-through channel 1 |
| 0x03 | 3 | 0b0 | UART_2_EN, Bit [3] Enable UART pass-through channel 2 |
| 0x03 | 4 | 0b0 | I2CSEL, Bit [4] select between UART and I 2 C for primary Control Channel. Bootstrapped with the I2CSEL pin |

## Serial Peripheral Interface

## Overview

SPI interface is available on the GMSL devices. Unlike I 2 C and UART, SPI cannot be used to modify any registers in either serializer or deserializer; it is only used to transfer SPI data across the GMSL link. Typical SPI use cases are to send commands for other devices or to stream data other than video data (e.g. for sensors). GMSL devices support SPI transmission rate up to 25MHz.

The figure below shows the GMSL SPI architecture. On each side of the link, the GMSL devices become part of a main-subordinate pair and have transmit and receive buffers inside. On the local side, an internal SPI slave receives data from an external SPI main or micro-controller and transmits it across the serial link. On the remote side, the device receives the data from GMSL link and uses an internal SPI master to transmit the data to the external SPI peripheral/subordinate devices.

Figure 17. GMSL2 SPI Architecture

<!-- image -->

## MFP/CFG Pin Setup for SPI

- Refer to the latest device data sheets for SPI MFP pins. Some MFP pins may have default alternate functions that must be disabled before enabling SPI. MFP status tool in the GMSL GUI can be used to verify the MFP functions that are enabled/disabled. If any of the SPI pins are also used as CFG pins, do not let any external SPI devices pull the CFG pins up or down until the GMSL devices power up and the CFG pins are latched. Power on the GMSL parts with the external SPI main device not connected or not pulling on the CFG pins; otherwise, the GMSL part will boot-up into an unwanted configuration.
- RO (Read Only) is an input bit that determines if the SPI subordinate is in Read or Write mode.
- BNE (Buffer Not Empty) is an output bit that shows the receive FIFO state. BNE is low when the buffer is empty. BNE is high when there is data in the buffer. This bit is used to determine the status of the buffer for data transfers and avoiding buffer overflow.

## SPI Setup Registers

The table below shows some of the important setup registers for enabling SPI interface. Register block in the data sheet will have additional details for configuring the SPI main, subordinate, SCLK timings, etc.). See the programming script in the section below as an example.

## Table 14. MAX96752  SPI Register Settings

| Register | BitfieldName | Bits | Default Value | Description |
| - | - | - | - | - |
| 0x160 | SPI_EN | 0 | 0 | 0 = SPI not enabled |

|  |  |  |  | 1 = SPI enabled |
| - | - | - | - | - |
| 0x160 | MST_SLVN | 1 | 0 | 0 = SPI subordinate 1 = SPI main |
| 0x160 | SPI_IGNR_ID | 2 | 1 | 0 = Accept packets with proper ID 1 = Ignore ID and accept all packets (recommended) |
| 0x162 | SPIM_SS1_ACT_H | 0 | 1 | 0 = SS1 is active low 1 = SS1 is active high |
| 0x162 | SPIM_SS2_ACT_H | 1 | 1 | 0 = SS2 is active low 1 = SS2 is active high |
| 0x166 | RWN_IO_EN | 0 | 0 | 0 = Do not bring ROout to MFP pin 1 = Bring out ROto MFP pin |
| 0x166 | BNE_IO_EN | 1 | 0 | 0 = Do not bring BNE out to MFPpin 1 = Bring out BNE to MFP pin |
| 0x166 | BNE | 5 | 0 | 0=Nobytes to read 1 = Bytes ready to read |
| 0x167 | SPI_TX_OVRFLW | 6 | 0 | 0=Nooverflow 1 = Overflow |
| 0x167 | SPI_RX_OVRFLW | 7 | 0 | 0=Nooverflow 1 = Overflow |

## SPI Initialization

Configure the serializer and deserializer in the following order to initialize SPI (starting from the default values) on GMSL devices:

1. Configure SPI mode 0 or 3 on the serializer and deserializer.
2. Set SS output polarity (remote side).
3. Set the clock delay and SCLK rate high/low times (in number of 300MHz clocks).
4. Program the IO pin enables (BNE/RO/SS1/SS2).
5. Configure internal GMSL Main/Subordinate mode, SPI ID (if needed), and enable SPI.

## SPI Example with Register Writes

Below is the SPI setup example script for MAX96751 with its accompanying device MAX96752 (0x80 is the serializer address, 0x90 is the deserializer address), assuming micro-controller or external SPI main is on the serializer side*.

0x80,0x160,0x09  #enable SPI, default set to subordinate, and ignore the SPI header ID.

0x80,0x161,0x1D #default, sets SPI packet size and GMSL link scheduler priority.

0x80,0x162,0x00  #subordinate select (SS) is active low, SPI mode is 0.

0x80,0x163,0x00  #default, delay between assertion of subordinate select (SS) and SPI clock (SCLK) start.

0x80,0x166,0x03  #enable RO and BNE.

0x80,0x168,0x00  #default, timeout delay.

0x90,0x160,0x0B  #Enable SPI channel, set as main.

0x90,0x161,0x1D #default, sets SPI packet size and GMSL link scheduler priority.

0x90,0x162,0x00  #default, subordinate select is active low, SPI mode is 0.

0x90,0x163,0x00 #default, delay between assertion of subordinate select and clock start.

0x90,0x164,0x1E #SPI clock low time.

0x90,0x165,0x1E #SPI clock high time.

0x90,0x166,0x0C  #Enable subordinate select 1 (SS1) and 2 (SS2), RO and BNE not enabled.

0x90,0x168,0x00  #SPI timeout delay.

*Note: If micro-controller or external SPI main is on the deserializer side, swap the Ser and Des register writes in the script.

Figure 18 and Figure 19 show MFP pins being used for SPI after running the above script.

Figure 18. SPI MFP Pin Settings for MAX95751

<!-- image -->

Figure 19. SPI MFP Pin Settings for MAX96752

<!-- image -->

## SPI Example using GMSL GUI and Evaluation Boards

- It is recommended to set the SCLK output rate equal or more than the SCLK input rate to avoid buffer overflow in the SER or DES. The SCLK rate can be set using register writes.
- Disconnect external SPI main device or do not pull CFG pins on SER and DES.

Power up EV boards (ensure that VDDIO on the external SPI main device matches the VDDIO on GMSL SER and DES).

- Start GMSL GUI.
- Load GMSL script to enable SPI interface.
- Reconnect external SPI main device.
- Set RO (Read Only) high and write 0xA0, 0xA4(0xA0-0xA3 are used for SPI ID selection, 0xA4 asserts SS1, 0xA5 asserts SS2, and 0xA6 de-asserts both SS1 and SS2).
- As a best practice, before starting SPI data transfer, check BNE (Buffer Not Empty) to ensure that the buffer is empty. If BNE is high, there is data in the RX buffer that is ready to be read by the external SPI main device. Set RO high and write FF until BNE = 0.
- Set RO low and start the SPI data transfer.

## SPI With and Without Video Running

The SPI Tx FIFO is 16 bytes and Rx FIFO is 32 bytes. The below screenshots show the SPI oscilloscope probes on the SPI clock and data output (the receiving end at the deserializer). When there is no video through the GMSL link, the SPI data is transferred consistently without any delay; however, when the GMSL link is utilized 90% by video data, there may be some intermittent pauses during the SPI data transmission. This is because video data has higher priority compared to SPI data transfer. The 32-byte buffer compensates for this scheduling delay and makes continuous streaming of the data possible.

Figure 20. SPI Clock and Data at Final Output (at External SPI Subordinate), No Video on GMSL Link

<!-- image -->

Figure 21. SPI Clock and Data at Final Output (at External SPI Subordinate), 92% Video on GMSL Link

<!-- image -->

## Data Integrity and Avoiding Buffer Overflow

In general, SPI will stream continuously and without having the SPI external main/generator read back any of the values. However, the techniques in this section are additional steps that are recommended to be implemented in the system to ensure that all the data is sent correctly.

After a SPI data byte is sent across the GMSL link, the GMSL device on the remote side will send the data out on the MFP pins. It will also send the data back across the link so that the external SPI main device can read back the data.

State of RO (Read Only) pin dictates direction of data movement.

- RO = 0:  Data transmitted between main and subordinate via MOSI
- RO = 1:  Data transmitted between subordinate and main via MISO, BNE will be high if ther e are bytes in this buffer to be read back.

Note that the word 'read' in the name of the RO pin does not mean that it is an output pin; it is, in fact, an input pin that is toggled externally high or low depending on read or write operation.

It is recommended to limit the amount of 'bytes in transit' (bytes that have been sent but not received back) to 16. The external SPI main device can compute this value (= valid bytes sent -valid bytes read).

One way of doing this is to send the data in a group of 16 bytes or less. If more than 16 bytes are sent at a time, it is still possible (depending on timing) that all the data will be sent properly, but it will not be possible to easily be sure that the data was sent properly.

Below is an example of transferring 4 bytes of SPI data across the GMSL link:

- RO is pulled high, and the A0 and A4 control commands are sent.
- RO is pulled low, and 4 bytes of SPI data (0x80, 0x04, 0x01, 0x47) are sent from the external SPI main device to the GMSL input side (serializer).
- The last three signals in the graph show SPI data output from the remote side of the link (deserializer), there may be some delay between the input and output of the SPI data across the GMSL link.
- RO is high, and the bytes are read back by the external SPI main device (BNE is high, which indicates that SPI data bytes from the external SPI subordinate are available to be read.).

Figure 22. SPI Transmission Example

<!-- image -->

Each Rx and Tx SPI buffer has overflow detection logic with status bits that can be monitored by registers SPI\_TX\_OVRFLW and SPI\_RX\_OVRFLW.

## General-Purpose Input and Output (GPIO)

## Overview

This section explains the GPIO function of MFP pins. The GPIO blocks communicate and regenerate state changes of GPIO pins from one side of the serial link to the other. An input GPIO value on one side of the GMSL link may be sent to any of the GPIO outputs on the opposite side of the link.

Depending on the pin, they can be used as either full or partial general-purpose input and output (GPIO) pins or for other functionality (e.g., I 2 C, LOCK, ERRB, etc.). Refer to the data sheets for additional details on GPIO capabilities and default states after power-up.

The MAX96752 family has 15 multifunction pins (MFPs), refer to datasheet for full details.

## Operation

GPIO pin mapping is coordinated across the serial link through GPIO 'pin ID' assignments. Each GPIO input is assigned a pin ID that is included in the packet sent across the serial link and corresponds with a GPIO output. By default, the GPIO mapping is GPIO0 to GPIO0, GPIO1 to GPIO1, GPIO2 to GPIO2, etc. The GPIO mappings can be changed through registers.

GMSL devices use 5-bit pin IDs that can support mapping up to 32 GPIO pins. Note that the usable number of GPIOs is limited by the specific GPIO pinout. Each GPIO is controlled by three registers: GPIO\_A, GPIO\_B, and GPIO\_C. In the register documentation, the GPIO mapping is sequential (i.e., the first three GPIO registers correspond to GPIO0, then the next three to GPIO1, etc.). Additional detail s related to these registers can be found in the 'GPIO Registers' section of the respective data sheet.

When programming GPIOs, it is important to program the GPIO Rx before the GPIO Tx to avoid asynchronous initial states. For example, if Tx is low but Rx is high, the first transition of Tx from low to high is ignored by Rx as Rx is already high. All subsequent transitions are correctly observed.

Figure 23. GPIO Forwarding Example with a Transition from MFP3 to MFP0

<!-- image -->

Figure 24. GPIO Forwarding Timing Diagram

<!-- image -->

## GPIO, GPI, GPO and ODO

The MAX96752 has 15 GPIOs; 11 of these MFPs are GPIO (general-purpose input or output), 4 are GPO (generalpurpose-output). Table 15 shows the GPIO capabilities of each GPIO pin.

Table 15. MAX96752 GPIO Capabilities

| Pin | Capability |
| - | - |
| 19 | GPIO01 |
| 45 | GPIO02 |
| 40 | GPIO03 |
| 41 | GPIO04 |
| 42 | GPIO05 |
| 27 | GPIO06 |
| 28 | GPIO07 |
| 29 | GPIO08 |
| 11 | GPIO09 |
| 12 | GPIO10 |
| 24 | GPIO11 |
| 25 | GPIO12 |
| 26 | GPO13 |
| 8 | GPO14 |
| 9 | GPO15 |

## GPIO Pull-up and Pull-Down Resistor Setup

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

The GPIO output driver can be enabled or disabled. When enabled, the output driver can be configured to be either open-drain or push-pull. The output driver is enabled by writing GPIO\_OUT\_DIS = 0 and disabled by writing GPIO\_OUT\_DIS = 1. The output driver is configured for open-drain mode (i.e., NMOS output driver enabled) by writing OUT\_TYPE = 0 and for push-pull mode (i.e., both NMOS and PMOS output driver enabled) by writing OUT\_TYPE = 1.

## Configuring GPIO Forwarding

GPIO forwarding is the transmission and regeneration of state changes of GPIO pins on the local side of the serial link to the corresponding GPIO pins on the remote side. To forward the pin value, the local and remote side GPIOs must be properly configured. Each GPIO has configurable registers GPIO\_TX\_ID and GPIO\_RX\_ID used for mapping GPIO pins across the serial link. Note that this configuration applies to both the serializer-to-deserializer and deserializer-to-serializer communications.

## Configuring Input GPIO:

- Set GPIO\_TX\_ID with a value from 0 to 31 to assign the GPIO pin ID.
- Write GPIO\_TX\_EN = 1 to enable the GPIO transmit block.

## Configuring Output GPIO:

- Set GPIO\_RX\_ID with a value from 0 to 31 to assign the GPIO pin ID. This must be the same value used for GPIO\_TX\_ID to map the input and output GPIO pins.
- Write GPIO\_RX\_EN = 1 to enable the GPIO receive block for the GPIO pin.

By default, the GPIO\_TX\_ID and GPIO\_RX\_ID are the same value as the GPIO number. For example, the default GPIO\_TX\_ID and GPIO\_RX\_ID values for GPIO1 is 1. Accordingly, GPIO1 is mapped to GPIO1 on the opposite side of the serial link by default.

## GPIO Broadcasting

The same concept of GPIO forwarding can be configured so that a transition on a single GPIO input is mapped to multiple GPIO outputs (broadcasting). To do this, set the GPIO\_TX\_ID of the input GPIO to the same GPIO\_RX\_ID of multiple output GPIO pins. Figure 25 is an example of this configuration.

Figure 25. GPIO Broadcasting

<!-- image -->

## GPIO Delay Compensation

In the non-delay-compensated mode (default), the GPI transition is sent as fast as possible across the link, based on priority and available link bandwidth. As a result, there is a variable delay between an input transition and the subsequent transition on the other side of the GMSL2 link. Delay compensation can be used to ensure that the timing delay between input transition and output transition is constant. Table 16 shows the typical values and below registers show how to set delay compensation.

Table 16. GPIO (with/without) Delay Compensation Values

| Direction | Delay Compensation | Delay |
| - | - | - |
| GPIO Forwarding from Serializer to Deserializer | 0 | 1us |
|  | 1 | 3.5us (default) |
| GPIO Forwarding from Deserializer to Serializer | 0 | 6us |
| GPIO Forwarding from Deserializer to Serializer | 1 | 15us (default) |

## Toggling GPIO Manually with Registers

GPIO pins can be manually controlled through I 2 C or UART register writes. Write to the local device to toggle local GPIO pins; write to the remote device using the control channel to toggle remote GPIO pins.

- Set GPIO\_OUT\_DIS = 0 to enable the output driver and configure OUT\_TYPE to the desired output mode (opendrain or push-pull).
- Set GPIO\_RX\_EN = 0 to disable the GPIO receive block for the GPIO pin. This sets the GPIO to receive its value from the bitfield GPIO\_OUT instead of from the value being transmitted across the GMSL2 link.
- Set GPIO\_OUT to the desired value.

Table 17. MAX96752 GPIO Registers

| Register | Bits | Default Value | Decode |
| - | - | - | - |
| 0x203 | 7:0 | 0x83 | GPIO1 A: Bit 7: RES_CFG 0=40kΩ 1=1MΩ Bit 6: RSVD Bit 5: TX_COMP_EN 0=Jitter compensation disabled 1=Jitter compensation enabled Bit 4: GPIO_OUT 0=Drive output to LOW(0) 1=Drive output to HIGH (1) Bit 3: GPIO_IN 0=GPIO input level LOW(0) 0=GPIO input level HIGH (1) |

| Register | Bits | Default Value | Decode |
| - | - | - | - |
|  |  |  | Bit 2: GPIO_RX_EN 0=Disable receiving from the link. 1=Enable receiving from the link Bit 1: GPIO_TX_EN 0=Disable transmitting to the link. 1=Enable transmitting to the link Bit 0: GPIO_OUT_DIS 0=Output driver enabled 1=Output driver disabled |
| 0x204 | 7:0 | 0xA0 | GPIO1 B: Bit [7:6]: Resistor Configuration 00=None 01=Pull-up 10=Pull-down Bit 5: OUT_TYPE 0 = Open-drain 1 = Push-pull Bit [4:0]: GPIO_TX_ID Address=0-31 |
| 0x205 | 7:0 | 0x40 | GPIO1 C: Bit 7: OVR_RES_CFG[0] 0=Received GPIO Value 0 1=Received GPIO Value 1 Bit [4:0]: GPIO_RX_ID Address=0 to 31 |
| 0x206 to 0x22F | … | … | Repeat Registers A, B, C for GPIO2 to GPIO15. |

## GPIO Programming Example

In this example, GPIO0 on a serializer is forwarded across the link to GPIO1 on a deserializer. This example can be adjusted to use different GPIO pins or forward a GPIO on the local side to the remote side, depending on the desired application. An important note is to set up the GPIO Rx side before setting up the GPIO Tx side to prevent asynchronous states.

Figure 26. GPIO Forwarding Programming Example

<!-- image -->

#DES I2C Address=0x90 #SER I2C Address=0x80 #Setup SER MFP0 Pin #1M ohm Pull-Up, Open Drain 0x80,0x0200,0x83 0x80,0x0201,0x40 0x80,0x0202,0x40 #Setup DES MFP0 Pin #1M ohm Pull-Up, Open Drain 0x90,0x0203,0x84 0x90,0x0204,0x40 0x90,0x0205,0x40

## MFP Slew Rate

The MFPs have configurable rise and fall times (slew rate). This parameter may be referr ed to as the I/O 'speed (control),' 'slew (rate),' or 'edge rate' in register control bit names. Note that the MFP slew rate cannot be adjusted independently on a per-pin basis. MFPs are divided into separate speed groups; the slew rate adjustment register contains a bitfield for each group that configures the rise and fall time to all pins in the group. Refer to the data sheet for the relevant register map and MFP speed grouping details.

The MFP edge transitions must be fast enough to meet the application' s requirement; however, the high-speed I/O of the GMSL link and video protocols (e.g., MIPI) are sensitive to coupling and crosstalk from MFP transitions. Take care at a system level to prevent high edge rates and high frequencies on the MFP inputs close to these I/O. In general, the MFP pins should be configured to the slowest slew rate that allows proper function to mitigate I/O interference.

Note: Coupling refers to both inductive and capacitive coupling. Higher VDDIO supply values increase the MFP edge rate and energy. This can introduce additional noise into the high-speed I/O.

High MFP slew rates, especially combined with high toggle frequencies, near the GMSL or high-speed video pins may adversely affect performance of the data path, including CRC errors, 9b10b code or disparity errors, reduction of link margin, and/or loss of link lock.

## Configuration

MFPs are divided into speed groups by digital function. The slew rate adjustment register configures the rise and fall times for each MFP in the group simultaneously. The MFP slew rate can be adjusted at any time, and the changes are applied immediately.

The MFP slew rate configuration applies to all pins in the speed group regardless of the enabled function of the pin. For example, the speed setting is applied to a GPIO and a dedicated pin function if both are in the same MFP speed group.

Refer to the corresponding device's data sheet 'Control - and SideChannel Typical Rise and Fall Times' section for VDDIO timing details. The table below represents slew rate registers and the typical rise and fall times.

Table 18. MAX96752 MFP Slew Rate Registers

| Register | BitfieldName | Bits | Default Value | Description |
| - | - | - | - | - |
| 0x244 | GPIO_SPEED_A[1:0] | 1:0 | 0x10 | Controls GPIO Speed Group A (GPIO1) transition time. First value is for VDDIO = 1.8V, second value is for V DDIO = 3.3V 0 2ns, 1ns 1 4ns, 2ns 2 8ns, 4ns |
|  | GPIO_SPEED_B[1:0] | 3:2 | 0x11 | 3 16ns, 8ns Controls GPIO Speed GroupB (GPIO 2-13) transition time. First value is for VDDIO = 1.8V, second value is for V DDIO = 3.3V 0 2ns, 1ns 1 4ns, 2ns 2 8ns, 4ns 3 16ns, 8ns |

## Audio

## Overview

I 2 S or TDM is available on GMSL devices. Typical use case is to send audio data from one end to the other via the GMSL link. GMSL2 devices support bidirectional transmission of audio (i.e., I 2 S or TDM) over the forward and reverse channels of the serial link.

Figure 27. Audio Architecture Example

<!-- image -->

## Pin Access and Routing

## Table 19. MAX96752 Pins for Audio

| Pin | Default Function | Audio Function #1 | Notes |
| - | - | - | - |
| 26 | WS | Word Select | Word- Select input with internal 1MΩpull - down to ground. Supports forward audio from serializer to deserializer |
| 25 | SCK | Serial Clock | I 2 S/TDM Serial Clock input with internal 1MΩpull -down to ground. Supports forward audio from serializer to deserializer. |
| 24 | SD | Serial Data | I 2 S/TDM Serial-Data input with an internal 1MΩpull -down to ground. Supports forward audio from serializer to deserializer. |
| 27 | SDIR | Serial Data Input Reverse | I 2 S/TDM Serial-Data input with an internal 1MΩpull -down to ground. Supports reverse audio from deserializer to serializer |
| 28 | SCKIR | Serial Clock Input Reverse | I 2 S/TDM Serial-Clock Input with an internal 1MΩpull -down to ground. Supports reverse audio from the deserializer to the serializer. |
| 29 | WSIR | Word Select Input Reverse | I 2 S/TDM Serial-Word Select input with an internal 1MΩpull -down to ground. Supports reverse audio from the deserializer to the serializer. |

## Audio Setup Registers

## Table 20. MAX96752 Audio Register Settings

| Register | BitfieldName | Bits | Default Value | Description |
| - | - | - | - | - |
| 0x02 | AUD_TX_EN | 2 | 1 | 0 = Audio Transmit Channel over reverse channel Disabled 1 = Audio Transmit Channel over reverse channel Enabled |

| Register | BitfieldName | Bits | Default Value | Description |
| - | - | - | - | - |
| 0x140 | AUD_EN_RX | 0 | 1 | 0 = Audio Receiver Disabled 1 = Audio Receiver Enabled |
| 0x121 | AUD_STR_TX[1:0] | 4, 5 | 0b00 | 0b00 = Transmit Channel over reverse channel Use Audio Stream ID 0 0b01 = Transmit Channel over reverse channel Use Audio Stream ID 1 0b10 = Transmit Channel over reverse channel Use Audio Stream ID 2 0b11 = Transmit Channel over reverse channel Use Audio Stream ID 3 |
| 0x146 | AUD_STRM[1:0] | 2,3 | 0b00 | 0b00 = Receive Channel receive Audio Stream ID 0 0b01 = Receive Channel receive Audio Stream ID 1 0b10 = Receive Channel receive Audio Stream ID 2 0b11 = Receive Channel receive Audio Stream ID 3 |

## Power Manager and Sleep Mode

## Overview

The power manager ensures the reliable and efficient operation of various power functions. The power manager controls the internal switched supply domains during the full sequence of power states so that the device powers up and down smoothly. During power-up, the power manager guards the device until the internal supplies have been validated and the digital core assumes normal operations. In all power modes, the power manager monitors power supplies for under- and over-voltage conditions. In Sleep mode, the power manager minimizes current consumption and can quickly restore device configurations after waking up.

- MAX96752 Power Manager and Sleep Mode Availability

| Part Number | Power Manager | Sleep Mode |
| - | - | - |
| MAX96752 | Supported | Supported |

## Device Power Operation

The power manager block minimizes required user interaction while providing extensive diagnostic indicators. Power manager status registers can be polled for valid supply levels, and a system-level interrupt (ERRB=0) can be generated in the case of a device power failure.

MAX96752 uses power rails (VREG, VDDD, VREGA, VDDA, VDDIO, and VDD18 ).

Note: If the power manager sends an ERRB interrupt due to a power fail condition, check PWR0, PWR1, and other diagnostic registers to identify the source of the failure. Refer to the voltage monitoring section of the respective data sheet for additional details.

## Power Supplies

GMSL devices share a common set of power supply voltages that power universal functions such as the digital core, GMSL link circuitry, and GPIO. These power supplies are summarized below.

## For MAX96752:

- VREG: Internal 1.0V Digital Regulator Supply. If using regulator, connect a input voltage between 1.71V and 1.89V. If not used, make no connection.
- VDDD: The input voltage to the VDDD rail can be between 0.95V and 1.05V.
- VREGA: 1.0V Digital Regulator Supply. If using regulator, connect an input voltage between 1.71V and 1.89V. If not used, make no connection.
- VDDA: The input voltage to the VDDA rail can be between 0.95V and 1.05V.
- VDDIO : 1.8 V or 3.3 V I/O power rail for I/O.
- VDD18 : 1.8 V or 3.3 V I/O power rail for I/O.

External power is supplied directly to VREG, VDDD, VREGA, V DDA , V DDIO , and VDD18

## Power Manager States

At device power-up, the power manager block automatically controls the power sequencing process. Power supplies can ramp in any order and do not need to be externally sequenced. When power is applied, the power manager senses the presence of each domain. When the voltage threshold is reached for all supplies, the power manager signals to the other device domains that power is stable and begins to transition into Run mode.

The power manager state machine has four power states: boot, run, saved, and reset (power down/sleep). The power manager circuitry is in the 'always -on' V DD18 domain so that all power domains may be managed and monitored during the full sequence of power states. This architecture allows for a seamless resume from the Sleep to Run mode and draws minimal current. Retention memories are also powered by the VDD18 domain so that device configuration and register settings can be saved and restored.

Figure 28 shows the state diagram for the power manager.

Figure 28. Power Manager State Diagrams

<!-- image -->

## Reset (Power Down/Sleep)

Power down and sleep are two sub-states of the reset state.

The device will enter the power down state if the PWDNB pin is asserted (low), VDD\_sw falls below the internally set threshold, or if any other supply falls below the associated POR value. In power down, all registers in the digital core revert to default reset values. Power failure latches are retained unless VDD18 falls too low. De-asserting PWDNB (high) releases the chip from the power down state and into the boot state.

Sleep is a low-power consumption state that preserves the configurations and settings saved in the previous state and enables a much faster return to running operation than from power down. When the device is in the run state, the system (µC/SoC) can initiate sleep state with an I 2 C/UART command (SLEEP = 1). Sleep mode is entered automatically after the retention memory is loaded following the SLEEP=1 command. In the sleep state, the VDD18 supply must be continuously maintained to ensure that previous configurations and settings are preserved. It is recommended that all other supplies be maintained during Sleep mode to simplify the sleep and wakeup sequences.

## BOOT

The device can enter the boot state from reset after external supplies have ramped up or the device has resumed operation from sleep. In boot, all power switches are turned on, and all power manager sub-blocks are enabled. When all post-switch supplies are valid, the chip enters run state. The power manager has an inrush current control feature. In boot state, the core supply switches are turned on gradually.

## RUN

The run state is the normal operating mode of the device. The device enters run when all power supplies to the chip are valid. Once entering this state, the crystal begins to warm up, on-board calibration is initiated, and the GMSL handshake begins the process of establishing link lock.

## SAVED

Saved mode is initiated with an I 2 C/UART command (SLEEP = 1) while the device is in run. Before the power manager enters the saved state, the core saves the current device configuration and register values to retention memory. In the saved state, all power switches are turned off and the power manager blocks are disabled. The device enters the sleep state.

## Sleep Mode

Sleep mode provides a low power state from which prior configuration information is automatically loaded upon wakeup. This enables very fast recovery from low power sleep to full run operation by eliminating the need for the user to reprogram configuration registers as is required after a full power cycle.

In Run mode (normal operation), writing (SLEEP=1) starts the process of saving device configuration and register settings. The power manager shuts down all internal power supplies, the clocks are disabled, and the chip enters the very low power consumption sleep state. VDD18 must remain stable to provide continuous power to the data retention memory, and it is recommended that all supplies be maintained in their nominal operating range.

All GPIO pins are Hi-Z in power-down and sleep states.

## Wake-up Sequences

There are two ways to wake up from Sleep mode:

- Local Wake-Up: Local wake-up entails the local host processor initiating a dummy control channel transaction, which briefly wakes up the device. In I2C mode, the initial temporary wake-up requires four falling edges on SDA. Depending on the device address used, there may need to be multiple consecutive dummy transactions issued by the host to achieve the required four SDA falling edges. The dummy transaction(s) must immediately be followed by the host processor setting SLEEP=0 to permanently exit Sleep mode. The device automatically returns to Sleep mode if SLEEP remains set to 1.
- Remote Wake-Up: All GMSL devices include wake-up detectors to observe GMSL link activity and briefly turn on the device when activity is detected. The link can then lock, providing an opportunity for a remote host to disable Sleep mode (setting SLEEP=0). The device automatically reverts to Sleep mode if SLEEP remains set to 1.

## Sleep Mode Limitations

Sleep mode should not be used in conjunction with RESET\_ALL.

The GMSL2 family includes a global soft reset function called RESET\_ALL. This is a self-clearing reset command that is intended to reset all sub-systems to their default configurations. However, if a device has previously gone through a sleep/wake cycle, issuing a RESET\_ALL resets the device and erroneously loads the contents of the retention memory that had been stored when the most recent SLEEP command was executed. As a result, the device will reset to the state that had been configured prior to entering Sleep mode previously rather than recovering in a clean power-up default state. The most severe implication of this is that the (SLEEP=1) state is saved in the retention memory, so the device will recover from reset and immediately enter Sleep mode.

Due to the above-described behavior, RESET\_ALL and sleep should never be used together.

## Not All Registers are Saved

Most key registers corresponding to common device configuration are saved in retention memory. However, applications requiring extensive low-level configuration or infrequently used features may require writing to registers that are not saved in retention after resume from sleep. In these cases, full recovery from Sleep mode to the pre-sleep device state requires some repeated register configuration following resume from sleep. Registers that are stored in retention memory are marked with '*' in the register map in the data sheet.

## Voltage Monitoring/ADC

## Overview

GMSL2 devices monitor various onboard supply voltages and provide alerts for over- or undervoltage conditions. Dedicated status register flags are driven by internal comparators that measure each supply voltage relative to an internal voltage reference. These registers are latching status flags. Supply voltages with latching status flags retain alerts and can be used to capture temporary conditions and be read back later, at which time the previously latched state is cleared. Many status flags have user-configurable parameters including custom voltage thresholds and the option to report status registers to the ERRB pin, which will assert low when an errant condition is sensed. Reference the GMSL2 Error Reporting (ERRB Pin) section for additional information.

## Architecture

Most GMSL2 devices include a common set of power supplies that provide power to the digital core (VDD), GMSL link circuitry (VDD18), and general GPIO pins (VDDIO). All devices include undervoltage monitoring on the common set of power supplies with some providing extended monitoring capabilities. Each GMSL2 product family has unique, family-specific power supplies with dedicated functionality. Examples here include HDMI power (VDD33). These family-specific power supplies are not typically monitored.

The following table details the power supplies for which voltage monitoring is available.

Table 21. Power Supply Monitoring Functions Available for MAX96752

| SupplyName | Description | Monitor Functions Available |
| - | - | - |
| V DD | Internal 1V digital core supply | Undervoltage, Overvoltage |
| V DD18 | GMSL 1.8V supply | Undervoltage |
| V DDIO | 1.8V to 3.3V I/O supply | Undervoltage |

## Operation

## VDD Monitoring Details

Undervoltage (UV) and overvoltage (OV) monitoring of VDD\_SW (the primary 1V core supply) is included on nearly all GMSL2 devices (VDD OV monitoring is not available on HDMI and advanced HDMI serializers). VDD\_sw is typically derived from VDD/VREG either via an internal LDO or series switches.

## Undervoltage Monitoring of VDD

An undervoltage condition on VDD nominally occurs when VDD &lt; 0.82V. Note that the precise threshold varies some between devices. Refer to the data sheet specific to the part number to verify the specified VDD undervoltage threshold for a given device.

In the case of an undervoltage condition, the power manager triggers a reset of the digital core and resets all registers powered by VDD. When power has recovered, the reset is released. The reset of the digital core ensures that a brownout does not result in corruption of the registers.

The presence of an undervoltage event is recorded via two status flags:

Table 22. VDD Undervoltage Status Flags

| Bitfield | Description |
| - | - |
| VDDBAD_STATUS[1], VDDBAD_STATUS[0] | Latched high following undervoltage event. |
| CMP_STATUS[2] | Latched low following undervoltage. |

The memory that maintains the VDDBAD\_STATUS and CMP\_STATUS[2] bits is powered by the 1.8V power supply; as a result, they are persistent following a reset triggered by a VDD undervoltage event. This enables a VDD undervoltage event to be reported following the recovery of the VDD power supply, and the associated interrupt flags, VDDBAD\_INT\_FLAG and VDDCMP\_INT\_FLAG, can drive ERRB low to alert the system of a brownout.

To clear VDDBAD\_INT\_FLAG, the associated VDDBAD\_STATUS bits must be read first to clear. After the VDDBAD\_STATUS bits are cleared, VDDBAD\_INT\_FLAG can then be read, at which point the flag will be cleared. The process to clear VDDCMP\_INT\_FLAG is similar (i.e., the associated CMP\_STATUS bit must be cleared first via reading).

## VDD18 Monitoring Details

All GMSL2 devices include undervoltage monitoring of VDD18.

## Undervoltage Monitoring of VDD18

An undervoltage condition on VDD18 is nominally flagged when VDD18 &lt; 1.625V. Note that the precise threshold varies some between devices. Refer to the data sheet specific to the part number to verify the specified VDD18 undervoltage threshold for a given device.

In the case of an undervoltage condition, the status register bit CMP\_STATUS[0] is latched low. The error can be flagged using the VDDCMP\_INT\_FLAG, which can be configured to drive the fault condition to the ERRB pin. The error status is cleared by first reading CMP\_STATUS[0] and then reading VDDCMP\_INT\_FLAG.

## VDDIO Monitoring Details

VDDIO includes undervoltage monitoring only; overvoltage monitoring is not available. This monitoring is available to all GMSL2 devices. An undervoltage condition on VDDIO is nominally flagged when VDDIO &lt; 1.625V. Note that the precise threshold varies some between devices. Refer to the data sheet specific to the part number to verify the specified VDDIO undervoltage threshold for a given device.

In the case of an undervoltage condition, the status register bit CMP\_STATUS[1] is latched low. The error can be flagged using the VDDCMP\_INT\_FLAG, which can be configured to drive the fault condition to the ERRB pin. The error status is cleared by first reading CMP\_STATUS[1] and then reading VDDCMP\_INT\_FLAG.

## Error Reporting and Status

## ERRB Configuration

The ERRB pin can be used to notify the system of undervoltage and overvoltage conditions. Each of the available monitor functions can be separately routed to the ERRB pin as described in the above sections detailing the various voltage monitors. The user-configurable register fields are listed below. These register fields, when set to 1, enable the reporting of the associated undervoltage/overvoltage condition to the ERRB pins (i.e., the error condition will assert ERRB low. Reference the GMSL2 Error Reporting (ERRB Pin) section for additional information.

Table 23. ERRB Pin Reporting Enable for Undervoltage and Overvoltage Conditions for MAX96752

| Bitfield | Description |
| - | - |
| VDDBAD_INT_OEN | Asserts ERRB low when VDDBAD_INT_FLAG = 1 (VDD_sw UV) |
| VDDCMP_INT_OEN | Asserts ERRB low when VDDCMP_INT_FLAG = 1 (VDD18, VDDIO, VTERM, and/or VDD_sw UV) |
| VDD_OV_OEN | Asserts ERRB low when VDD_OV_OEN = 1 (VDD_sw OV) |

## Latching Status Bits and Clearing Errors

The status flags that drive ERRB are latching. They are set in the event of an error condition; the error indication is persistent following recovery of the error. The flags and other associated bits are cleared automatically when read. Note that some of the flags are driven by status bits that are also latched and must be cleared prior to clearing the flag. Flags associated with overvoltage conditions only become active when the video path is active. If the video path is not active, the flag bits will not be set in the event of an overvoltage.

## Bandwidth Efficiency Optimization

## Overview

Before implementing a new design, it is critical to do bandwidth (BW) calculations to verify that the right devices and settings are used. If this is not done, it is possible that data will be lost or corrupted. Although the MAX96752 family can transmit at 6Gbps/187.5Mbps depending on part number and configuration, the maximum allowable video payload is smaller due to the overhead of the GMSL link. The video payload should not exceed the values shown in this table.

Table 24. GMSL2 Maximum Video Payloads

| GMSL2 Mode | MaximumVideo Payload |
| - | - |
| 3Gbps Mode (NRZ) | 2.6Gbps (2600Mbps) |
| 6Gbps Mode (NRZ) | 5.2Gbps (5200Mbps) |

## Calculating Bandwidth

The basic video payload can be calculated using the equations below.

<!-- formula-not-decoded -->

Note: (1) Htotal and Vtotal must include the horizontal and vertical blanking. (2) Use a BPP of 9 when calculating the BW for 8 BPP datatypes. This is the minimum BPP required for the video pipe.

If the lane speeds on the MIPI receiver are fast enough to handle the video payload, the part should not overflow. After calculating the video payload, overhead is added to calculate the total GMSL bandwidth.

𝑉𝑖𝑑𝑒𝑜 𝐵𝑊 = [(𝑣𝑖𝑑𝑒𝑜 𝑝𝑎𝑦𝑙𝑜𝑎𝑑) + (𝑣𝑖𝑑𝑒𝑜 𝑝𝑎𝑐𝑘𝑒𝑡 ℎ𝑒𝑎𝑑𝑒𝑟) + (𝑣𝑖𝑑𝑒𝑜 𝑝𝑖𝑥𝑒𝑙 𝐶𝑅𝐶)] ∗ (9𝑏10𝑏 𝑒𝑛𝑐𝑜𝑑𝑖𝑛𝑔) ∗ (𝑠𝑦𝑛𝑐 𝑤𝑜𝑟𝑑𝑠) ∗ (𝑓𝑜𝑟𝑤𝑎𝑟𝑑 𝑒𝑟𝑟𝑜𝑟 𝑐𝑜𝑟𝑟𝑒𝑐𝑡𝑖𝑜𝑛) ∗

<!-- formula-not-decoded -->

The majority of GMSL2 serial link bandwidth comprises video transmission. The total link bandwidth consumed by video is derived from the incoming video stream and calculated by multiplying the pixel clock (PCLK) expressed in MHz, bits per pixel (bpp), and GMSL2 link overhead factors. Note that control channel features (e.g., GPIO, SPI) affect link bandwidth consumption and must be considered if enabled.

Note: '*' only applies when GMSL FEC is enabled. Bandwidth utilization for all control channel and side channel communication increases by 6.7% when forward-error correction (FEC) is enabled. FEC is optional for GMSL2 operation.

## Error Flags

## Overview

The device contains many internal error detection mechanisms to alert the system or user of any issues. Error flags are register bits that can be checked to see if an error has occurred.

The error bar (ERRB) pin is an MFP pin that logically NORs many of the errors. Whether an error is included in the ERRB output depends on if its output-enable (OEN) bitfield is set high. Most OENs are high by default.

Figure 29. ERRB Reporting Flow

<!-- image -->

## Device Error Flags

MAX96752 ERRB pin (active low) is available on pin 14 and is enabled by default. In addition, register bitfield ERROR (register 0x13 bit 2) goes HIGH when device has an error. Table 25 lists all of the error flags in this device.

## Table 25. MAX96752 Error Flags Table

| Error Flag | Error Description |
| - | - |
| DEC_ERR_FLAG_A | Errors detected in GMSL packet on Link A |
| DEC_ERR_FLAG_B | Errors detected in GMSL packet on Link B |
| IDLE_ERR_FLAG | Idle-Word Error Flag on Link A and B |
| REM_ERR_FLAG | Received remote side error status |
| WM_ERR_FLAG | Watermark Error Flag |
| PKT_CNT_FLAG | Packet Count Error Flag on Link A |
| RT_CNT_FLAG | ARQ Retransmission Event Flag for Link A |
| MAX_RT_FLAG | ARQ Maximum Retransmission Event Flag for Link A and B |
| VID_PXL_CRC_ERR_FLAG | Flag is asserted when video pixel CRC error count is greater than 0 |
| APRBS_ERR_FLAG | Flag is asserted when the Audio PRBS checker detects at least one error (APRBS_ERR > 0) while the Audio PRBS test is running |
| VPRBS_ERR_FLAG | Flag is asserted when video PRBS error is greater than 0 (VPRBS_ERR > 0) |
| LCRC_ERR_FLAG | Flag is asserted when video line CRC error is detected |
| VDDBAD_INT_FLAG | V DD supply fault flag |
| VDDCMP_INT_FLAG | Flag is asserted when the internal voltage comparator detects that selected internal V DD node is below a threshold. |

## Complete Use Case Programming Examples

The following use case examples demonstrate how many of the features described throughout this document can be used together to program a SerDes system. These examples may need to be manipulated or completely changed for more specific use cases. The basic flow of programming and important steps is annotated to give a broad picture of the requirements users can expect to get a system working with the MAX96751 serializer and MAX96752 deserializer. The format of the programming examples throughout this section will follow the format allowable by the GMSL GUI for .csv files, so that users may copy them for use immediately.

## Use Case Example 1

This example has the following characteristics:

- One MAX96751 connected to one MAX96752 using GMSL link A only
- Initial I2C address of serializer is 0x80
- Initial I2C address of deserializer is 0x90
- Link rate = 6 Gbps
- The serializer receives HDMI data on its HDMI input port
- The deserializer outputs dual oLDI data on oLDI ports A and B

Figure 30. Use Case Example 1 Diagram

<!-- image -->

## Use Case Example 1 Script

#Single Video Stream, Single GMSL2 Link at Either 3Gbps or 6Gbps, OLDI Deserializer with Single or Dual OLDI Outputs

#PHY A, Dual OLDI

#SER 0x80

#DES 0x90

#Video Start

0x80,0x01,0xC8

#DES

0x90,0x1CE,0x5E

## Use Case Example 2

This example has the following characteristics:

- One MAX96751 connected to one MAX96752 using GMSL Links A and B
- Initial I2C address of serializer is 0x80
- Initial I2C address of deserializers is 0x90
- Link rate = 6 Gbps (on each PHY)
- The serializer receives HDMI data on its HDMI input port
- The deserializer outputs dual OLDI data on OLDI ports A and B

<!-- image -->

## Use Case Example 2 Script

#Single Video Stream, Dual GMSL2 Links with Both at Either 3Gbps or 6Gbps. OLDI Deserializer with Single or Dual OLDI

#DUAL LINK, Dual OLDI

#SER 0x80

#DES 0x90

#DES

0x90,0x10,0x00

0x90,0x10,0x20

#SER

0x80,0x10,0x00

0x80,0x10,0x20

0x80,0x53,0x30

#Video Start

0x80,0x01,0xC8

#DES

0x90,0x1CE,0x5E