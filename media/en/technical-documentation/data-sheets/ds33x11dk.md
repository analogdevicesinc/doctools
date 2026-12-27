<!-- lastmod 2022-08-02 -->
## General Description

The  DS33X11  demo  kit  (DK)  is an easy-to-use evaluation board for the DS33X11 Ethernet-over-PDH device.  The  demo  kit  contains  an  option  for  either T3/E3 or T1/E1 serial links. All PDH  links are complete with line interface, transformers, and network  connections.  Maxim's  ChipView  software  is provided  with  the  demo  kit,  giving  point-and-click access  to  configuration  and  status  registers  from  a Windows ® -based PC. On-board LEDs indicate receive  loss-of-signal,  queue  overflow,  Ethernet  link, Tx/Rx, and interrupt status.

Windows is a registered trademark of Microsoft Corp.

## Ordering Information

| PART | TYPE |
| - | - |
| DS33X11DK | Demo card, T3/E3, T1/E1 |

Demo Kit Contents

DS33X11DK Main Board CD-ROM Includes: ChipView Software and Manual DS33X11DK Data Sheet Configuration Files

<!-- image -->

Features

- ♦ Demonstrates Key Functions of  DS33X11 Ethernet Transport Chipset
- ♦ Includes  DS26521  T1/E1  SCT,  DS3170  T3/E3 SCT,  Transformers,  BNC,  and  RJ48  Network Connectors and Termination
- ♦ Includes Ethernet PHY Supporting 10/100 and Gigabit Modes
- ♦ Provides Support for Hardware and Software Modes
- ♦ On-Board MMC2107 Processor and ChipView Software  Provide  Point-and-Click  Access  to the  DS33X11,  DS26528,  DS3170,  and  PHY Registers
- ♦ All DS33X11 Interface Pins are Easily Accessible for External Data Source/Sink
- ♦ LEDs for Loss-of-Signal, Ethernet Link, Tx/Rx, and Interrupt Status
- ♦ Easy-to-Read  Silkscreen  Labels  Identify  the Signals Associated with All Connectors, Jumpers, and LEDs

Demo Kit Board

<!-- image -->

MIXYN

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Maxim Integrated Products   1

| _______________________________________________________________________________________ DS33X11DK Table of Contents | _______________________________________________________________________________________ DS33X11DK Table of Contents | _______________________________________________________________________________________ DS33X11DK Table of Contents |
| - | - | - |
| 1. SYSTEM | 1. SYSTEM | FLOORPLAN......................................................................................................4 |
| 2. PCB | 2. PCB | ERRATA.....................................................................................................................4 |
| 3. FILE LOCATIONS..............................................................................................................5 | 3. FILE LOCATIONS..............................................................................................................5 |  |
| 4. | BASIC OPERATION...........................................................................................................6 | BASIC OPERATION...........................................................................................................6 |
| 4.1 POWERING | 4.1 POWERING | UP THE DEMO KIT..........................................................................................................6 |
| 4.1.1 General | 4.1.1 General | .................................................................................................................................................. 6 |
| 4.2 BASIC DS33X11 INITIALIZATION ......................................................................................................6 | 4.2 BASIC DS33X11 INITIALIZATION ......................................................................................................6 |  |
| 4.2.1 Additional Configuration | 4.2.1 Additional Configuration | for DS33X11................................................................................................... 7 |
| 4.3 MONITOR | 4.3 MONITOR | AND CAPTURE ETHERNET TRAFFIC ...................................................................................7 |
| 5. | LEDS, CONFIGURATION SWITCHES, JUMPERS, AND CONNECTORS.......................7 | LEDS, CONFIGURATION SWITCHES, JUMPERS, AND CONNECTORS.......................7 |
| 6. REGISTER ACCESS........................................................................................................10 | 6. REGISTER ACCESS........................................................................................................10 |  |
| 6.1 ADDRESS MAP | 6.1 ADDRESS MAP | ..............................................................................................................................10 |
| 6.2 CONTROL | 6.2 CONTROL | THROUGH EXTERNAL PROCESSOR.................................................................................10 |
| 6.3 SPI MODE | 6.3 SPI MODE | ....................................................................................................................................10 |
| 7. ADDITIONAL INFORMATION/RESOURCES..................................................................11 | 7. ADDITIONAL INFORMATION/RESOURCES..................................................................11 | MAC AND PHY REGISTERS...........................................................................................................10 |
|  | ...............................................................................................................11 | ...............................................................................................................11 |
| 7.1 DS33X11 INFORMATION | 7.1 DS33X11 INFORMATION |  |
| 7.2 | 7.2 |  |
| 7.3 TECHNICAL SUPPORT....................................................................................................................11 8. COMPONENT LIST..........................................................................................................12 | 7.3 TECHNICAL SUPPORT....................................................................................................................11 8. COMPONENT LIST..........................................................................................................12 |  |
| 9. | SCHEMATICS ..................................................................................................................19 | SCHEMATICS ..................................................................................................................19 |

| _______________________________________________________________________________________ DS33X11DK List of Figures 4 |
| - |
| Figure 1-1. DS33X11 System Floorplan...................................................................................................................... |
| List of Tables Table 3-1. File Details.................................................................................................................................................. 5 |
| Table 5-1. Main Board PCB Configuration .................................................................................................................. 7 |
| Table 6-1. Overview of Daughter Card Address Map................................................................................................ 10 |
| Table 8-1. Component List ........................................................................................................................................ 12 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 1. System Floorplan

Figure 1-1. DS33X11 System Floorplan

<!-- image -->

## 2. PCB Errata

## DS33X11DK01A0 board errata:

- SSTL\_TESTI pin should have been pulled high (done via rework).
- Silkscreen at JP21 was backwards (fixed by swapping oscillators to make silkscreen correct).
- Needs a reset controller (added by rework).
- Three-pin bias jumpers are missing +- silkscreen.

## DS33X11DK02A0 board errata:

- There are no errata for DS33X11DK02A0.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 3. File Locations

This demo kit relies upon several supporting files, which are provided on the CD-ROM and are available as a zip file from the Maxim website at www.maxim-ic.com/DS33X11DK.

All locations are given relative to the top directory of the CD-ROM/zip file. The DS33X11, DS3170, and DS26521 register definition files and configuration files are listed in Table 3-1.

Table 3-1. File Details

| FILE NAME | FILE USAGE |
| - | - |
| .\DS33X11_cfg_demo_gui\_ds33x161_GlobalMicroport.def | Top-level definition file to select in ChipView's register mode. This file will autoload the remaining definition files for the DS33X11. (Note that the wan files still need to be loaded (either DS).) |
| .\DS33X11_cfg_demo_gui\ds33x161_Lan.def .\DS33X11_cfg_demo_gui\ds33x161_BufferMan.def .\DS33X11_cfg_demo_gui\ds33x161_EncapDecap.def .\DS33X11_cfg_demo_gui\ds33x161_Vcat.def .\DS33X11_cfg_demo_gui\ds33x161_SerialPort.def | DS33X11 dependent files. These are called by the _ds33x161_GlobalMicroport.def file listed above. |
| .\DS33X11_cfg_demo_gui\ds33x11_lan_T3wan_ext.mfg | File for manually configuring the DS33X11 to interface with the DS3170. |
| .\DS33X11_cfg_demo_gui\ds33x11_lan_T1wan_ext.mfg | File for manually configuring the DS33X11 to interface with the DS26521. |
| .\DS33X11_cfg_demo_gui\x11_wan1.eset | GUI interface for loading settings when running the Xchip plug-in (launched from the Tools menu of the ChipView program). |
| .\DS33X11_cfg_demo_gui\te3_ds3170\ds3170_evbrd.def | Top-level definition file to select the DS3170 T3/E3 transceiver. This file will autoload the remaining definition files for the DS3170. |
| .\DS33X11_cfg_demo_gui\te3_ds3170\misc1_p1.def .\DS33X11_cfg_demo_gui\te3_ds3170\feac_frac_p1.def .\DS33X11_cfg_demo_gui\te3_ds3170\ttrace_p1.def .\DS33X11_cfg_demo_gui\te3_ds3170\ds3_p1.def .\DS33X11_cfg_demo_gui\te3_ds3170\e3751_p1.def .\DS33X11_cfg_demo_gui\te3_ds3170\e3832_p1.def .\DS33X11_cfg_demo_gui\te3_ds3170\port1.def | DS3170 dependent files. These are called by the ds3170_evbrd.def file listed above. |
| .\DS33X11_cfg_demo_gui\te3_ds3170\70_t3_sct_needscoaxlb.mfg | Configuration file for T3 mode. |
| .\DS33X11_cfg_demo_gui\ds26521\DS26521_GLOBAL_T1.def | Top-level definition file to select the DS26521 T1/E1 transceiver. This file will autoload the remaining definition files for the DS26521. |
| .\DS33X11_cfg_demo_gui\ds26521\DS26521_1_LIU_BERT.def .\DS33X11_cfg_demo_gui\ds26521\DS26521_1_T1.def | DS26521dependent files. These are called by DS26521_GLOBAL_T1.def file listed above. |
| .\DS33X11_cfg_demo_gui\ds26521\t1_config.mfg | Configuration file for T1 mode. |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 4. Basic Operation

Note: In the following sections, software-related items are identified by bolding. Text in bold refers to items directly from the demo kit (DK) software. Text in bold and underlined refers to items from the Windows operating system.

## 4.1 Powering Up the Demo Kit

- Connect the PCB power jack to the wall adapter.
- Verify that the jumpers are configured as described in Table 5-1.
- Connect the RS232 serial cable or USB cable between the host PC and the demo kit.

## 4.1.1  General

- Upon power-up the power LEDs (DS33, DS34, DS35 green) will be lit.  Transceiver RLOS  +  LTC  LED (DS38, DS37 red) will be lit.
- PHY LINK LED (DS07 green) should be lit if the Ethernet is connected. Ensure that the JP15 (DS33X11 RefClk) setting matches link mode. For Gigabit mode JP15 should be set to drive RefClk with 125MHz. For 10/100Mb modes, RefClk should be driven with 25MHz.

Following are several basic system initializations.

## 4.2 Basic DS33X11 Initialization

This section covers three basic methods for configuring the DS33X11.

- 1) Device  Driver-Based  Configuration.  If  the  pins  J50.1+J50.2  are  unjumpered,  the  device  driver  will  auto configure the DS33X11 upon power-up. This enables traffic to pass from the Ethernet port to the serial port. Refer to the device driver documentation for further details.
- 2) Register-Based Configuration-T1 Mode
- a) Install jumper J50.1+J50.2 to disable device drivers, and then reset the board. Ensure that J50.9+J50.10 is not installed.
- b) Launch ChipView.exe and select Register View .
- c) When prompted for a definition file, pick the file named \_ds33x161\_GlobalMicroport.def , Six additional definition files will load.
- d) Go to the File menu and select File → Definition File . When prompted, select DS26521\_GLOBAL\_T1.def .
- e) Go to the File menu and select File → Memory Config File → Load .MFG file. When prompted, select the file named ds33x11\_lan\_T1wan\_ext.mfg .
- f) Go to the File menu and select File → Memory Config File → Load .MFG file. When prompted, select the file named t1\_config.mfg .
- 3) Register-Based Configuration-T3 Mode
- a) Install Jumper J50.1+J50.2 to disable device drivers, and then reset the board. Ensure that J50.9+J50.10 is installed.
- b) Launch ChipView.exe and select Register View .
- c) When prompted for a definition file, pick the file named \_ds33x161\_GlobalMicroport.def . Six additional definition files will load.
- d) Go to the File menu and select File → Definition File . When prompted select ds3170\_evbrd.def .
- e) Go to the File menu and select File → Memory Config File → Load .MFG file . When prompted, select the file named ds33x11\_lan\_T3wan\_ext.mfg .
- f) Go to the File menu and select File → Memory Config File → Load .MFG file . When prompted, select the file named 70\_t3\_sct\_needscoaxlb.mfg .

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 4.2.1  Additional Configuration for DS33X11

- Using  a  patch  or  crossover  cable,  connect  the  Ethernet  connector  to  an  ordinary  PC  or  network  test equipment. This should cause the link LED to turn on.
- Place a loopback connector at the T1E1 network side; RLOS and LTC LEDs should go out (DS38, DS37).
- At this point any packets sent to the DS33X11 are echoed back. Incoming packets (i.e., ping) should cause the Activity LED to blink.
- Note that ChipView.exe display settings can be changed using the Options → Settings menu.

## 4.3 Monitor and Capture Ethernet Traffic

- Although  ping  is  mentioned,  it  is not recommended.  The  ping  command  goes  through  the  computer's TCPIP stack and sometimes will not be sent out the PC's network connector (i.e., if the PC's ARP cache is out of date). Additionally, ping requires two PCs, as a PC with only one adapter cannot ping itself (a local ping gets sent to 'local host' instead of out the connector). However, ping is still a valuable test once the prototyping stage is complete.
- Generation and capture of arbitrary (raw) packets can be accomplished using CommView. A time-limited demo is available at www.tamos.com/products/commview.
- Wireshark is an excellent (and free) packet capture utility. Download is available at www.wireshark.org.
- Adding additional Ethernet ports to a PC is rather simple when a USB-to-Ethernet adapter is used. This allows  for  end-to-end  testing  using  a  single  PC.  When  using  two  adapters  the  PC  has  a  different  IP address  for  each  adapter.  Test  equipment  allows  selection  of  either  adapter.  Operating  -system-based network traffic is sent out of the default adapter; usually this is the adapter that has recently had connection to a live network.

## 5. LEDs, Configuration Switches, Jumpers, and Connectors

The DS33X11DK has several configuration switches, oscillators, and jumpers. Table 5-1 provides a description of these signals, given in order of appearance on the PC board, from top to bottom and then left to right (with the board held so that the RS232 and USB connectors are on the right-hand side of the board).

## Table 5-1. Main Board PCB Configuration

| SILKSCREEN REFERENCE | FUNCTION | BASIC SETTING | SCHEMATIC PAGE | DESCRIPTION |
| - | - | - | - | - |
| J44+J45 | WAN Network Connection | - | 40 | T3/E3 jumpers for network interface. Used with 2-pin coax adapter (provided). |
| J47 | WAN Network Connection | - | 42 | T1/E1 RJ45 connector for network interface. |
| J46 | Power Jack | - | 28 | System power. Always connected to 5V wall adapter (provided). |
| J43 | USB | - | 32 | USB interface. |
| J51 | RS232 DB9 Connector | - | 32 | RS232 DB9 connector, operates in ASCII mode at 57.6K,8,N,1. |
| DS33, DS34, DS35 | LED | ON | 35 | Power OK LEDs for 1.8V, 2.5V, and 3.3V power supplies. All three LEDs must be lit. |
| J48+J49 | Test Points | Not used | 42 | Address Data Bus Test Points. See Section 6.2 regarding control by external processor. Silkscreen for these signals is provided a few inches to the left of the signals. |
| YB08 (PCB solder side) | Oscillator | - | 40 | Oscillator for T3/E3 MCLK. Silkscreen and target are provided on top side of PCB. |
| DS36 | LED | User setting (OFF) | 40 | DS3170 general-purpose I/O LED. Not configured by ini files. |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| SILKSCREEN REFERENCE | FUNCTION | BASIC SETTING | SCHEMATIC PAGE | DESCRIPTION |
| - | - | - | - | - |
| J50 | Configuration | • P1+P2: Jumper to enable drivers (remove to disable drivers). • P3+P4: Jumper to enable interrupt handlers (this jumper is only valid when drivers are enabled). • P5+P6: Jumper to set for looptime-WAN TxClock driven by RxClock. Remove to set for source time WAN TxClock driven by oscillator (this jumper is only valid when drivers are enabled). • P7+P8: Reserved, currently has no impact on system. • P9+P10: Jumper to enable T3/E3 mode, remove jumper to set T1/E1 mode. This jumper controls FET switches U22 and UB34. | • P1+P2: Jumper to enable drivers (remove to disable drivers). • P3+P4: Jumper to enable interrupt handlers (this jumper is only valid when drivers are enabled). • P5+P6: Jumper to set for looptime-WAN TxClock driven by RxClock. Remove to set for source time WAN TxClock driven by oscillator (this jumper is only valid when drivers are enabled). • P7+P8: Reserved, currently has no impact on system. • P9+P10: Jumper to enable T3/E3 mode, remove jumper to set T1/E1 mode. This jumper controls FET switches U22 and UB34. | • P1+P2: Jumper to enable drivers (remove to disable drivers). • P3+P4: Jumper to enable interrupt handlers (this jumper is only valid when drivers are enabled). • P5+P6: Jumper to set for looptime-WAN TxClock driven by RxClock. Remove to set for source time WAN TxClock driven by oscillator (this jumper is only valid when drivers are enabled). • P7+P8: Reserved, currently has no impact on system. • P9+P10: Jumper to enable T3/E3 mode, remove jumper to set T1/E1 mode. This jumper controls FET switches U22 and UB34. |
| J52 | FPGA JTAG | Not used | 34 | JTAG Test Points for Lattice FPGA. Not shared with other devices. |
| J53 | Test Point | - | 41 | DS26521 Test Points (see silkscreen at top of board). TCLK, REFCLKIO, TSYSCLK, TSIG, RSYSCLK, TSSYNCIO, TSER, RM_RFSYNC, RSIG. |
| DS37-DS38 | DS26521 LEDs | - | 41 | DS26521 LTC and RLOS Pins. Should be off when configured and connected to another device. Check TCLK setting if LEDs flicker on/off. |
| JP16 | Bias PHY ManMDIX | Jumper P1+2 (high) | 37 | Default MDIX Setting. P1+2 PHY is set to straight mode; P2+3 PHY is in crossover mode. |
| JP17 | Bias PHY MultiEn | Jumper P1+2 (high) | 37 | PHY Advertisement Setting. P2+3 selects multiple node priority (switch or hub). P1+2 selects single node priority (NIC). |
| JP18 | Bias PHY MdixEn | Jumper P2+3 (low) | 37 | P2+3 enables pair swap mode. P1+3 disables pair swap mode. |
| JP19 | Bias PHY MacClkEn | Jumper P2+3 (low) | 37 | P2+3 PHY clock to MAC output is enabled. P1+2 PHY clock to MAC output is disabled. |
| JP20 | PHY Clock In | Jumper P1+2 (high) | 38 | PHY Clock Input. Always set for P1+2, driving PHY with 25MHz oscillator. Setting P2+3 would drive with DS33X11 RefClk and work in MII mode, but not in GMII mode (this jumper is removed in DS33X11DK02A0). |
| YB09 (PCB solder side) | 125MHz Oscillator | Not populated | 24 | 125MHz Oscillator. Can be jumpered to DS33X11 RefClk. This oscillator is not populated. In GMII mode RefClk is driven by PHY clock out (using jumper JP101). |
| YB10 (PCB solder side) | 25MHz Oscillator | - | 24 | 25MHz Oscillator. Used for PHY clock in (MII+GMII). Used for DS33X11 RefClk in MII mode. |
| YB11 | 125MHz Oscillator | - | 24 | DS33X11 SysClock. |
| JB05+JB04 (PCB solder side) | Connector/Test Points | - | 36 | Test Points for interface signals between PHY and DS33X11. |
| J54 | DS33X11 Test Points | - | 22 | Test Points for RGCLK, RSYNC, RDAT, TGCLK, TSYNC, TDAT. |
| JP15, JP101 | DS33X11 RefClk | JP15.1+JP15.2, JP101 installed | 24 | JP15 selects DS33X11 RefClk source: • JP15.1+2 to select PHY MacClkOut (GMII mode). • JP15.2+3 to select 25MHz oscillator (MII mode). JP101 should always be installed as it connects MacClkOut to JP15.1. |
| J2 | Ethernet Connection | - | 38 | RJ45 Ethernet Connector. Used in 10/100 and Gigabit modes. |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| SILKSCREEN REFERENCE | FUNCTION | BASIC SETTING | SCHEMATIC PAGE | DESCRIPTION |
| - | - | - | - | - |
| JP26 | Bias PHY ANEN | Jumper P2+3 (high) | 38 | Jumper P2+3 to enable auto negotiation. |
| JP24 | Bias PHY Duplex | Jumper P2+3 (high) | 38 | Jumper P2+3 to enable full duplex. Jumper P1.2 to force half duplex. |
| JP27+JP26 | Bias PHY Speed1 + Speed0 | Jumper P1+2 (low) P1+2 (low) | 38 | If auto negotiation is enabled, this setting advertises capability for 10/100/1000 speeds. If auto negotiation is disabled, this setting forces 10Mb mode. |
| JP25 | Bias PHY NonIEEE | Jumper P2+3 (high) | 38 | Jumper P2+3 to enable IEEE-compliant operation. |
| DS41 | LED Duplex | - | 36 | LED is on in full-duplex mode. |
| DS46+42 DS47+43 DS48+45 | LED Link Speed | 1 of the 6 should be lit (when linked) | 36 | LED to indicate link speed-1000Mbps, 100Mbps, or 10Mbps. Only one of the six LEDs should be lit. See the JP15+JP101 description for setting in GMII vs. MII mode. |
| DS44+39 | LED Activity | - | 36 | Flashes for PHY TX-RX activity. |
| J57 | JTAG | Jumpered P1+3 P7+9 | 27 | JTAG for DS33X11, DS26521, and DS3170. DS33X11 can be isolated from DS26521 and DS3170. Jumpers on P1+3 and P7+9 prevent the devices from entering JTAG mode. |
| JP21 YB12, YB13 | DS26521 MCLK Select | Jumpered P2+3 | 42 | Jumper P2+3 for 1.544MHz. Jumper P1+2 for 2.048MHz. |
| J55.1-J55.8 | DS33X11 SPI Test Points | Jumpered P1+2 P3+4 P5+6 P7+8 | 27 | SPI Test Points for DS33X11. The first four jumpers are installed to connect the DS33X11 to the processor SPI port (MISO, MOSI, SCLK, CS). |
| J55.9+J55.10 | DS33X11 Bias SPI SWAP | Jumpered P9+10 (high) | 27 | Processor default is to transfer MSB first. Jumper P9+10 to match this setting. |
| J55.11-J55.14 | DS33X11 Bias SPI CPHA Bias SPI CPOL | Both jumpered | 27 | Processor default is to have normal phase and idle high. See the SPI section (Section 6.3) for further detail. |
| DS40 | LED | - | 27 | DS33X11 interrupt LED. |
| JP22 | DS33X11 Bias RMII | Jumpered P1+2 (low) | 27 | Jumper P1+2 for MII mode. Jumper P2+3 for RMII mode (RMII mode is not available in this demo kit). |
| JP28 | DS33X11 Bias DCE | Jumpered P1+2 (low) | 27 | Jumper P1+2 for DTE mode. Jumper P2+3 for DCE mode. (This demo kit does not support DCE mode.) |
| J58 | OnCe | Not used | 32 | OnCe debug connector for MMC2107 microcontroller. |
| JB06 (PCB solder side) | Flash VPP | Not used | 32 | For programming flash memory. |
| DS50 | LED | ON | 32 | LED to display kit status. Should be on. |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 6. Register Access

## 6.1 Address Map

The external device address space begins at 0x81000000. All offsets given in Table 6-1 are relative to this offset.

Table 6-1. Overview of Daughter Card Address Map

| OFFSET | DEVICE | DESCRIPTION |
| - | - | - |
| 0X0000 to 0X0087 | FPGA | Processor board identification. |
| 0X1000 to 0X1FFF | - | Reserved. |
| 0X4000 to 0X5FFF | DS26521 | DS26521 T1/E1 device. Uses CS_X2. |
| 0X8000 to 0X9FFF | DS3170 | DS3170 T3/E3 device. Uses CS_X4. |

All  device  registers  can  be  easily  modified  using  the  ChipView  host-based  user-interface  software  with  the definition files previously mentioned.

## 6.2 Control Through External Processor

The demo kit is intended to be controlled using the on-board microcontroller and a host PC. However, the demo kit has jumper points to allow it to be controlled by an external processor. The DS33X11 can be controlled in SPI mode by attaching to the signals at J55 pins 2, 4, 6, 8. The transceivers (DS26521 and DS3170) can be controlled by jumpering J49.12+14. Doing so pulls up the tristate\_bus signal and places the FPGA in a high-impedance mode (see the Address Map section).

## 6.3 SPI Mode

The DS33X11 uses SPI mode and is addressed differently than devices that use a parallel address/data bus. The DS33X11 does not have an address offset. Its base address starts at 0x00. Table 5-1 details the default bias levels for SPI configuration pins. To change these settings the processor's SPI settings must also change. The processor SPI settings can be changed in ChipView's terminal mode using the SPISG S function.

## 6.4 MAC and PHY Registers

The MAC and PHY are accessed indirectly. This process is automated by the indirect register module. To load this module, first select the DS33X162 device driver demo plugin using the Tools → Plugins menu. Once the device driver demo loads, select the indirect register module from the Tools → Indirect register menu. The first tab of the menu has a selection for the device bus mode. Select SPI mode when using the DS33X11.

To test that the indirect register section is working, try to reset the PHY. Select the PHY tab, change the Padd field to 00001 to select the PHY at MDIO address 1. In the Data write field  enter 00 00 80 00. Click the Write PHY button. At this point the link LED of the PHY should go out (and turn back on in a few seconds).

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 7. Additional Information/Resources

## 7.1 DS33X11 Information

For  more  information  about  the  DS33X11,  refer  to  the  DS33X11  data  sheet  available  on  our  website  at www.maxim-ic.com/DS33X11.

## 7.2 DS33X11DK Information

For more information about the DS33X11DK, including software downloads, refer to the DS33X11DK data sheet available on the our website at www.maxim-ic.com/DS33X11DK.

## 7.3 Technical Support

For additional technical support, go to www.maxim-ic.com/support.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 8. Component List

Table 8-1 shows the component list for the DS33X11 and DS33X162 demo kits and resource cards. This BOM contains  the  part  listing  for  four  boards.  These  boards  are  the  DS33X11DK,  DS33X162DK,  DualPhyRC,  and GigPhyRC. Each reference designator is only used once. For example, U25 only appears on the DS33X11DK and is not used on any of the other boards. See Table 5-1.

Table 8-1. Component List

DESIGNATION

C02, C22, C145, CB19, CB23,

CB42, CB95, CB129, CB303,

CB319, CB445, CB447, CB452,

CB460, CB463

Reference designators shown on

next row QTY

15

231

DESCRIPTION

D CASE TANT 470uF

6.3V 20%

0603 CERAM 4.7uF 6.3V

MULTILAYER

SUPPLIER

KEM

UNK

PART

T491D477M006AS

ECJ-1VB0J475M

C03, C08, C11, C14, C15, C16, C17, C21, C24, C29, C33, C45, C49, C51, C52, C91, C92, C96, C97, C115, C119, C120, C122, C123, C129, C137, C138, C141, C142, C146, C149, C151, C153, C158, C258, C263, C265, CB01, CB04, CB06, CB09, CB13, CB16, CB17, CB21, CB24, CB26, CB27, CB28, CB36, CB37, CB41, CB44, CB45, CB46, CB47, CB48, CB58, CB60, CB66, CB67, CB74, CB75, CB76, CB78, CB80, CB84, CB92, CB93, CB98, CB99, CB100, CB104, CB107, CB114, CB115, CB116, CB118, CB123, CB125, CB126, CB137, CB138, CB141, CB144, CB151, CB155, CB158, CB163, CB164, CB166, CB170, CB171, CB172, CB179, CB181, CB183, CB185, CB186, CB188, CB189, CB191, CB192, CB193, CB195, CB197, CB198, CB201, CB204, CB209, CB215, CB218, CB221, CB222, CB227, CB229, CB230, CB231, CB234, CB235, CB239, CB243, CB249, CB251, CB255, CB258, CB263, CB264, CB267, CB270, CB271, CB273, CB276, CB277, CB278, CB284, CB287, CB293, CB294, CB297, CB298, CB302, CB304, CB306, CB307, CB320, CB322, CB327, CB328, CB341, CB343, CB344, CB345, CB347, CB348, CB351, CB352, CB353, CB357, CB358, CB364, CB365, CB366, CB367, CB369, CB370, CB371, CB375, CB376, CB379, CB380, CB388, CB392, CB393, CB395, CB396, CB399, CB400, CB401, CB404, CB405, CB406, CB407, CB408, CB409, CB415, CB416, CB423, CB424, CB425, CB427, CB431, CB436, CB438, CB441, CB442, CB446, CB449, CB453, CB454, CB462, CB467, CB760, CB766, CB768, CB777, CB779, CB789, CB790, CB791, CB792, CB793, CB795, CB798, CB802, CB804, CB805, CB807, CB808, CB810, CB812, CB813, CB815, CB816, CB817, CB818, CB824, CB827, CB856, CB857, CB859 Reference designators shown on next row 114 L\_0603 CERAM .01uF 50V 10% X7R AVX 06035C103KAT

C04, C05, C06, C07, C09, C10, C18, C20, C32, C37, C40, C41, C42, C50, C57, C70, C89, C98, C104, C113, C114, C118, C125, C133, C134, C136, C148, C150, C261, C266, CB03, CB11, CB14, CB20, CB30, CB34, CB52, CB55, CB61, CB69, CB71, CB73, CB83, CB103, CB109, CB112, CB119, CB120, CB128, CB139, CB150, CB157, CB161, CB167, CB173, CB187, CB194, CB205, CB206, CB207, CB213, CB216, CB217, CB219, CB223, CB224, CB225, CB228, CB240, CB256, CB259, CB261, CB275, CB285, CB295, CB300, CB308, CB332, CB350, CB354, CB359, CB361, CB381, CB385, CB391, CB398, CB402, CB413, CB414, CB419, CB428, CB432, CB435, CB439, CB443, CB444, CB448, CB451, CB466, CB468, CB761, CB765, CB770, CB771, CB772, CB776, CB794, CB803, CB806, CB811, CB819, CB823, CB853, CB855

| C110, C112, CB86, CB87 | 4 | L_0603 CERAM 22pF 25V 5% NPO | AVX | 06033A220JAT |
| - | - | - | - | - |
| C156, C259, CB51, CB762, CB763, CB764, CB767, CB769, CB773, CB774, CB775, CB780, CB782, CB786, CB787, CB788 | 16 | 0603 CERAM 0.1uF 16V 10% | Phycomp | 06032R104K7B20D |
| C25, C126, CB10, CB31, CB33, CB88, CB89, CB102, CB145, CB146, CB147, CB315, CB333, CB338, CB363, CB368, CB383, CB417, CB418, CB437 | 20 | L_1206 CERAM 10uF 10V 20% | Panasonic | ECJ-3YB1A106M |
| C28, C31, C132, CB25, CB32, CB35, CB38, CB40, CB43, CB56, CB68, CB81, CB85, CB96, CB105, CB313, CB321, CB324, CB372, CB373, CB384, CB394, CB397, CB410, CB411, CB412, CB422, CB450 | 28 | 0603 CERAM .1uF 16V 10% | Panasonic | ECJ-1VB1C104K |
| C39, C44, C54, C55, C56, C60, C61, C64, C99, C100, C101, C102, C103, C105, C106, C107, C108, C109 | 18 | 1206 CERAM 10uF 10V 20% | Panasonic | ECJ-3YB1A106M |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| DESIGNATION | QTY | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - | - |
| C58, C63, C67, C69, C73, C76, C77, C86, C87, CB108, CB153, CB208, CB238, CB252, CB253, CB254 | 16 | 1206 CERAM 0.1uF 25V 10% | Panasonic | ECJ-3VB1E104K |
| C59, C62, C65, C66, C68, C71, C72, C75, C78, C79, C80, C81, C82, C83, C84, C85, C116 | 17 | 1206 CERAM 560pf 50V 5% | AVXZ | 12065A561JAT2A |
| Reference designators shown on | 226 | L_0603 CERAM .1uF | AVX | 0603YC104MAT |
| next row (begins with C01) 16V 20% X7R C01, C12, C13, C19, C23, C26, C27, C30, C34, C35, C36, C38, C43, C46, C47, C48, C53, C74, C88, C90, C93, C94, C95, C111, C117, C121, C124, C127, C128, C130, C131, C135, C139, C140, C143, C144, C147, C152, C154, C155, C157, C260, C262, C264, CB02, CB05, CB07, CB12, CB18, CB22, CB29, CB39, CB49, CB53, CB57, CB59, CB62, CB63, CB64, CB65, CB70, CB72, CB77, CB79, CB82, CB90, CB91, CB94, CB97, CB101, CB106, CB110, CB111, CB113, CB117, CB121, CB122, CB124, CB130, CB131, CB132, CB133, CB134, CB135, CB136, CB140, CB142, CB148, CB149, CB152, CB154, CB156, CB159, CB160, CB162, CB165, CB168, CB169, CB174, CB175, CB176, CB177, CB178, CB180, CB182, CB184, CB190, CB196, CB199, CB200, CB202, CB203, CB210, CB211, CB212, CB214, CB220, CB226, CB232, CB233, CB236, CB237, CB241, CB242, CB244, CB245, CB246, CB247, CB248, CB250, CB257, CB260, CB262, CB266, CB268, CB269, CB272, CB274, CB280, CB282, CB283, CB286, CB288, CB289, CB296, CB299, CB301, CB305, CB309, CB310, CB311, CB312, CB314, CB316, CB317, CB318, CB323, CB325, CB326, CB329, CB330, CB331, CB334, CB335, CB336, CB337, CB339, CB340, CB342, CB346, CB349, CB355, CB356, CB360, CB362, CB374, CB377, CB378, CB382, CB386, CB387, CB389, CB390, CB403, CB420, CB421, CB426, CB430, CB433, CB434, CB440, CB455, CB456, CB457, CB458, CB459, CB461, CB464, CB465, CB469, CB470, CB757, CB758, CB759, CB778, CB781, CB783, | next row (begins with C01) 16V 20% X7R C01, C12, C13, C19, C23, C26, C27, C30, C34, C35, C36, C38, C43, C46, C47, C48, C53, C74, C88, C90, C93, C94, C95, C111, C117, C121, C124, C127, C128, C130, C131, C135, C139, C140, C143, C144, C147, C152, C154, C155, C157, C260, C262, C264, CB02, CB05, CB07, CB12, CB18, CB22, CB29, CB39, CB49, CB53, CB57, CB59, CB62, CB63, CB64, CB65, CB70, CB72, CB77, CB79, CB82, CB90, CB91, CB94, CB97, CB101, CB106, CB110, CB111, CB113, CB117, CB121, CB122, CB124, CB130, CB131, CB132, CB133, CB134, CB135, CB136, CB140, CB142, CB148, CB149, CB152, CB154, CB156, CB159, CB160, CB162, CB165, CB168, CB169, CB174, CB175, CB176, CB177, CB178, CB180, CB182, CB184, CB190, CB196, CB199, CB200, CB202, CB203, CB210, CB211, CB212, CB214, CB220, CB226, CB232, CB233, CB236, CB237, CB241, CB242, CB244, CB245, CB246, CB247, CB248, CB250, CB257, CB260, CB262, CB266, CB268, CB269, CB272, CB274, CB280, CB282, CB283, CB286, CB288, CB289, CB296, CB299, CB301, CB305, CB309, CB310, CB311, CB312, CB314, CB316, CB317, CB318, CB323, CB325, CB326, CB329, CB330, CB331, CB334, CB335, CB336, CB337, CB339, CB340, CB342, CB346, CB349, CB355, CB356, CB360, CB362, CB374, CB377, CB378, CB382, CB386, CB387, CB389, CB390, CB403, CB420, CB421, CB426, CB430, CB433, CB434, CB440, CB455, CB456, CB457, CB458, CB459, CB461, CB464, CB465, CB469, CB470, CB757, CB758, CB759, CB778, CB781, CB783, | next row (begins with C01) 16V 20% X7R C01, C12, C13, C19, C23, C26, C27, C30, C34, C35, C36, C38, C43, C46, C47, C48, C53, C74, C88, C90, C93, C94, C95, C111, C117, C121, C124, C127, C128, C130, C131, C135, C139, C140, C143, C144, C147, C152, C154, C155, C157, C260, C262, C264, CB02, CB05, CB07, CB12, CB18, CB22, CB29, CB39, CB49, CB53, CB57, CB59, CB62, CB63, CB64, CB65, CB70, CB72, CB77, CB79, CB82, CB90, CB91, CB94, CB97, CB101, CB106, CB110, CB111, CB113, CB117, CB121, CB122, CB124, CB130, CB131, CB132, CB133, CB134, CB135, CB136, CB140, CB142, CB148, CB149, CB152, CB154, CB156, CB159, CB160, CB162, CB165, CB168, CB169, CB174, CB175, CB176, CB177, CB178, CB180, CB182, CB184, CB190, CB196, CB199, CB200, CB202, CB203, CB210, CB211, CB212, CB214, CB220, CB226, CB232, CB233, CB236, CB237, CB241, CB242, CB244, CB245, CB246, CB247, CB248, CB250, CB257, CB260, CB262, CB266, CB268, CB269, CB272, CB274, CB280, CB282, CB283, CB286, CB288, CB289, CB296, CB299, CB301, CB305, CB309, CB310, CB311, CB312, CB314, CB316, CB317, CB318, CB323, CB325, CB326, CB329, CB330, CB331, CB334, CB335, CB336, CB337, CB339, CB340, CB342, CB346, CB349, CB355, CB356, CB360, CB362, CB374, CB377, CB378, CB382, CB386, CB387, CB389, CB390, CB403, CB420, CB421, CB426, CB430, CB433, CB434, CB440, CB455, CB456, CB457, CB458, CB459, CB461, CB464, CB465, CB469, CB470, CB757, CB758, CB759, CB778, CB781, CB783, | next row (begins with C01) 16V 20% X7R C01, C12, C13, C19, C23, C26, C27, C30, C34, C35, C36, C38, C43, C46, C47, C48, C53, C74, C88, C90, C93, C94, C95, C111, C117, C121, C124, C127, C128, C130, C131, C135, C139, C140, C143, C144, C147, C152, C154, C155, C157, C260, C262, C264, CB02, CB05, CB07, CB12, CB18, CB22, CB29, CB39, CB49, CB53, CB57, CB59, CB62, CB63, CB64, CB65, CB70, CB72, CB77, CB79, CB82, CB90, CB91, CB94, CB97, CB101, CB106, CB110, CB111, CB113, CB117, CB121, CB122, CB124, CB130, CB131, CB132, CB133, CB134, CB135, CB136, CB140, CB142, CB148, CB149, CB152, CB154, CB156, CB159, CB160, CB162, CB165, CB168, CB169, CB174, CB175, CB176, CB177, CB178, CB180, CB182, CB184, CB190, CB196, CB199, CB200, CB202, CB203, CB210, CB211, CB212, CB214, CB220, CB226, CB232, CB233, CB236, CB237, CB241, CB242, CB244, CB245, CB246, CB247, CB248, CB250, CB257, CB260, CB262, CB266, CB268, CB269, CB272, CB274, CB280, CB282, CB283, CB286, CB288, CB289, CB296, CB299, CB301, CB305, CB309, CB310, CB311, CB312, CB314, CB316, CB317, CB318, CB323, CB325, CB326, CB329, CB330, CB331, CB334, CB335, CB336, CB337, CB339, CB340, CB342, CB346, CB349, CB355, CB356, CB360, CB362, CB374, CB377, CB378, CB382, CB386, CB387, CB389, CB390, CB403, CB420, CB421, CB426, CB430, CB433, CB434, CB440, CB455, CB456, CB457, CB458, CB459, CB461, CB464, CB465, CB469, CB470, CB757, CB758, CB759, CB778, CB781, CB783, | next row (begins with C01) 16V 20% X7R C01, C12, C13, C19, C23, C26, C27, C30, C34, C35, C36, C38, C43, C46, C47, C48, C53, C74, C88, C90, C93, C94, C95, C111, C117, C121, C124, C127, C128, C130, C131, C135, C139, C140, C143, C144, C147, C152, C154, C155, C157, C260, C262, C264, CB02, CB05, CB07, CB12, CB18, CB22, CB29, CB39, CB49, CB53, CB57, CB59, CB62, CB63, CB64, CB65, CB70, CB72, CB77, CB79, CB82, CB90, CB91, CB94, CB97, CB101, CB106, CB110, CB111, CB113, CB117, CB121, CB122, CB124, CB130, CB131, CB132, CB133, CB134, CB135, CB136, CB140, CB142, CB148, CB149, CB152, CB154, CB156, CB159, CB160, CB162, CB165, CB168, CB169, CB174, CB175, CB176, CB177, CB178, CB180, CB182, CB184, CB190, CB196, CB199, CB200, CB202, CB203, CB210, CB211, CB212, CB214, CB220, CB226, CB232, CB233, CB236, CB237, CB241, CB242, CB244, CB245, CB246, CB247, CB248, CB250, CB257, CB260, CB262, CB266, CB268, CB269, CB272, CB274, CB280, CB282, CB283, CB286, CB288, CB289, CB296, CB299, CB301, CB305, CB309, CB310, CB311, CB312, CB314, CB316, CB317, CB318, CB323, CB325, CB326, CB329, CB330, CB331, CB334, CB335, CB336, CB337, CB339, CB340, CB342, CB346, CB349, CB355, CB356, CB360, CB362, CB374, CB377, CB378, CB382, CB386, CB387, CB389, CB390, CB403, CB420, CB421, CB426, CB430, CB433, CB434, CB440, CB455, CB456, CB457, CB458, CB459, CB461, CB464, CB465, CB469, CB470, CB757, CB758, CB759, CB778, CB781, CB783, |
| CB08, CB15, CB54, CB127, CB143, CB279, CB281, CB290, CB291, CB292 | 10 | L_D CASE TANT 68uF 16V 20% | Panasonic | ECS-T1CD686R |
| CB265, CB429 | 2 | L_1206 CERAM 1uF 16V 10% | Panasonic | ECJ-3YB1C105K |
| DB01, DB02, DB03 | 3 | SCHOTTKY DIODE, 1 AMP 40 VOLT | International Rectifier | 10BQ040 |
| DS01, DS02, DS03, DS33, DS34, DS35, DS41, DS42, DS43, DS44, DS45, DS46, DS47, DS48, DS49, DS75, DS76, DS77, DS78, DS79, DS80, DS81, DS82, DS83 | 24 | LED, GREEN, SMD | Panasonic | LN1351C |
| DS04, DS05, DS06, DS07, DS17, DS18, DS19, DS20, DS21, DS24, DS25, DS26, DS36, DS37, DS38, DS39, DS40 | 17 | L_LED, RED, SMD | Panasonic | LN1251C |
| DS08, DS50, DS63, DS64, DS65, DS66 | 6 | L_LED, GREEN, SMD | Panasonic | LN1351C |
| DS09, DS10, DS11, DS12, DS13, DS14, DS15, DS16, DS22, DS23, DS27, DS28, DS29, DS30, DS31, DS32, DS71, DS72, DS73, DS74 | 20 | LED, RED, SMD | Panasonic | LN1251C |
| DS67, DS68, DS69, DS70 | 4 | LED, AMBER, SMD | Panasonic | LN1451C |
| H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12 | 12 | KIT, 4-40 HARDWARE, .50 NYLON STANDOFF AND NYLON HEX-NUT | NA | 4-40KIT4 |
| J01, J12, J13, J17, J18 | 5 | TERMINAL STRIP, 16 PIN, DUAL ROW, VERT | Samtec | TSW-108-07-T-D |
| J02, J50 | 2 | TERMINAL STRIP, 10 PIN, DUAL ROW, VERT | NA | NA |
| J03, J43 | 2 | TYPE B SINGLE RT ANGLE, BLACK | MOL | NA |
| J04, J51 | 2 | L_CONN, DB9 RA, LONG CASE | AMP | 747459-1 |
| J05, J06, J48, J49 | 4 | NON POPULATED HEADER, 14 PIN, DUAL ROW, VERT | Samtec | NOPOP-HDR-TSW-107-14-T-D |
| J07, J08, J10, J11 | 4 | NOPOP TERMINAL STRIP, 16 PIN, DUAL ROW, VERT | Samtec | NOPOP-TSW-108-07-T-D |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| DESIGNATION | QTY | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - | - |
| J09, J14, J20, J21, J22, J23, J52, J53, J57 | 9 | L_TERMINAL STRIP, 10 PIN, DUAL ROW, VERT | Samtec | TSW-105-07-T-D |
| J15, J46 | 2 | CONN 2.1MM/5.5MM PWRJACK RT ANGLE PCB, closed frame, high current 24VDC@5A also requires 5V ACDC adapter INPUT 100- 240VAC 50-60HZ 0.6A OUTPUT DC 5V 2.6A. PN DMS050260-P5P-SZ. MODEL 3Z-161WP05 | DIGIKEY | CP-002AH-ND |
| J16, J24 | 2 | CONNECTOR, STACKED OCTAL JACK, 64-PIN, SHIELDED | MOL | SD-44520-001 |
| J19, J25, JB06 | 3 | 100 MIL 2 POS JUMPER | NA | NA |
| J26, J27, J28, J29, J30, J31, J32, J33, J34, J35, J36, J37, J38, J39, J40, J41, J44, J45 | 18 | L_2 PIN HEADER, .100 CENTERS, VERTICAL | Samtec | TSW-102-07-T-S |
| J42, J58 | 2 | 100 MIL 2*7 POS JUMPER | NA | NA |
| J47 | 1 | L_RJ48 8 PIN SINGLE PORT CONNECTOR | MOLEX | 15-43-8588 |
| J54, J93, J94, J95, J96 | 5 | L_TERMINAL STRIP, 10 PIN, DUAL ROW, VERT DO NOT POPULATE | DNP | DNP |
| J55 | 1 | HEADER, 14 PIN, DUAL ROW, VERT | Samtec | HDR-TSW-107-14-T-D |
| J56, J98 | 2 | CONNECTOR, PULSEJACK, 16 PIN | Pulse | JK0654218Z |
| J91, J92 | 2 | CONNECTOR, FASTJACK SINGLE, 8 PIN FOR NATIONAL PHY | Halo Electronics | HFJ11-2450E |
| J97, J99 | 2 | SOCKET, SMD, 50 PIN, 2 ROW VERTICAL | Samtec | TFM-125-02-S-D-LC |
| JB01, JB05 | 2 | PLUG, SMD, 50 PIN, 2 ROW VERTICAL | Samtec | SFM-125-L2-S-D-LC |
| JB02, JB04 | 2 | TESTPOINTS FOR SMD 50 PIN, 2 ROW VERTICAL | NA | NA_NOTPOPULATED |
| JB03 | 1 | 100 MIL 2 POS JUMPER DO NOT POPULATE | NOPOP | NA |
| Reference designators shown on next row (begins with JP01) | 49 | 100 MIL 3 POS JUMPER | NA | NA |
| JP01, JP02, JP03, JP04, JP05, JP06, JP07, JP08, JP09, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23, JP24, JP25, JP26, JP27, JP28, JP29, JP67, JP68, JP69, JP70, JP71, JP72, JP73, JP74, JP75, JP76, JP77, JP78, JP79, JP80, JP81, JP82, JP83, JP84, JP85, JP86 | JP01, JP02, JP03, JP04, JP05, JP06, JP07, JP08, JP09, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23, JP24, JP25, JP26, JP27, JP28, JP29, JP67, JP68, JP69, JP70, JP71, JP72, JP73, JP74, JP75, JP76, JP77, JP78, JP79, JP80, JP81, JP82, JP83, JP84, JP85, JP86 | JP01, JP02, JP03, JP04, JP05, JP06, JP07, JP08, JP09, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23, JP24, JP25, JP26, JP27, JP28, JP29, JP67, JP68, JP69, JP70, JP71, JP72, JP73, JP74, JP75, JP76, JP77, JP78, JP79, JP80, JP81, JP82, JP83, JP84, JP85, JP86 | JP01, JP02, JP03, JP04, JP05, JP06, JP07, JP08, JP09, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23, JP24, JP25, JP26, JP27, JP28, JP29, JP67, JP68, JP69, JP70, JP71, JP72, JP73, JP74, JP75, JP76, JP77, JP78, JP79, JP80, JP81, JP82, JP83, JP84, JP85, JP86 | JP01, JP02, JP03, JP04, JP05, JP06, JP07, JP08, JP09, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23, JP24, JP25, JP26, JP27, JP28, JP29, JP67, JP68, JP69, JP70, JP71, JP72, JP73, JP74, JP75, JP76, JP77, JP78, JP79, JP80, JP81, JP82, JP83, JP84, JP85, JP86 |
| R01, R02, R42, R43, RB01, RB02, RB04, RB39, RB46, RB47, RB62, RB87, RB88, RB89, RB90, RB91, RB107, RB128, RB231, RB232 | 20 | RES 0603 0.0 Ohm 1/16W 5% | Panasonic | ERJ-3GEY0R00V |
| R03, R05, RB09, RB10, RB12, RB14, RB26, RB28, RB96, RB97, RB100, RB113, RB114, RB115, RB116, RB118, RB120, RB122, | 19 | RES 0603 30 Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ300V |
| RB123 R04, RB03, RB05, RB07, RB13, RB18, RB23, RB24, RB25, RB92, RB99, RB101, RB104, RB106, RB121 | 15 | L_RES 0603 330 Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ331V |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| DESIGNATION | QTY | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - | - |
| R06, R07, R39, R41 | 4 | RES 0603 24.3 Ohm 1/16W 1% | Panasonic | ERJ-3EKF24R3V |
| R08, RB06, RB15, RB17, RB19, RB20, RB21, RB43, RB45 | 9 | L_RES 0603 1.0K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ102V |
| R09, R10, R11, R12, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, R32, R33, R34, R35, RB32, RB33, RB48, RB49, RB50, RB51 | 32 | RES 1206 61.9 Ohm 1/8W 1% | Panasonic | ERJ-8ENF61R9V |
| R13, RB30, RB31, RB60, RB61, RB109, RB110, RB111, RB127 | 9 | L_RES 0603 10K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ103V |
| R36, R40 | 2 | RES 0603 1.0M Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ105V |
| R37, R38 | 2 | RES 0805 61.9 Ohm 1/10W 1% | Panasonic | ERJ-6ENF61R9V |
| RB08, RB41, RB98, RB108 | 4 | RES 0603 10K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ103V |
| RB11, RB95 | 2 | RES 0603 1.5K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ152V |
| RB119, RB246 | 2 | RES 0603 9.76K Ohm 1/16W 1% | Panasonic | ERJ-3EKF9761V |
| RB125, RB126, RB129, RB245, RB248, RB249 | 6 | RES 0603 2.0K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ202V |
| RB16, RB22, RB131, RB132 | 4 | L_RES 0603 0 Ohm 1/16W 1% | AVX | CJ10-000F |
| RB233, RB234, RB235, RB236, RB239, RB241 | 6 | RES 0603 2.2K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ222V |
| RB237, RB238 | 2 | RES 0603 4.87K Ohm 1/16W 1% | Panasonic | ERJ-3EKF4871V |
| RB27, RB124, RB130, RB247 | 4 | RES 0603 330 Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ331V |
| RB29, RB34, RB35, RB36, RB37, RB38 | 6 | RES 0603 51 Ohm 1/10W 5% - SEE SPECIAL INSTRUCTIONS | Panasonic | ERJ-3GEY0R00V |
| RB40, RB44, RB112, RB240, RB242, RB243, RB244 | 7 | RES 0603 30 Ohm 1/16W | Panasonic | ERJ-3GEYJ300V |
| RB42, RB117 | 2 | RES 0805 10K Ohm 1/10W 1% | Panasonic | ERJ-6ENF1002V |
| RB52, RB53, RB54, RB55, RB56, RB57, RB58, RB59, RB63, RB64, RB65, RB66, RB67, RB68, RB69, RB70, RB103, RB105 | 18 | RES 0603 332 Ohm 1/16W 1% | Panasonic | ERJ-3EKF3320V |
| RB71, RB72, RB73, RB74, RB75, RB76, RB77, RB78, RB79, RB80, RB81, RB82, RB83, RB84, RB85, RB86, RB93, RB94, RB102 | 19 | RES 0603 51 Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ510V |
| RP01, RP02, RP03, RP04, RP05, RP06, RP41, RP42, RP43, RP44, RP48, RP49, RPB07, RPB10, RPB109, RPB110 | 16 | 4 PACK RESISTOR 24 OHM 2 PCT | KOA | CN1J4TTD240G |
| RP07, RP08, RP09, RP10, RP12, RP45, RP46, RP47, RP50, RP51, RPB15, RPB19, RPB93, RPB98, RPB107, RPB108, RPB131, RPB132, RPB144, RPB145 | 20 | 4 PACK RESISTOR 50 OHM 2 PCT | KOA | CN1J4TTD500G |
| See next row (begins with RP11) | 62 | 4 PACK RESISTOR 30 OHM 5% QUAD 0402 | PANASONIC | EXB-N8V300JX |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| DESIGNATION | QTY | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - | - |
| RP11, RP13, RP15, RP16, RP17, RP18, RP19, RP20, RP25, RP26, RP27, RP28, RP29, RP30, RP31, RP32, RP33, RP34, RP35, RP36, RP37, RP38, RP39, RP84, RP85, RP86, RP87, RP88, RP89, RP91, RP92, RP93, RP94, RPB05, RPB08, RPB09, RPB11, RPB13, RPB16, RPB18, RPB21, RPB24, RPB25, RPB30, RPB35, RPB43, RPB44, RPB51, RPB52, RPB58, RPB59, RPB60, RPB61, RPB62, RPB63, RPB64, RPB65, RPB84, RPB87, RPB91, RPB99, RPB143 | RP11, RP13, RP15, RP16, RP17, RP18, RP19, RP20, RP25, RP26, RP27, RP28, RP29, RP30, RP31, RP32, RP33, RP34, RP35, RP36, RP37, RP38, RP39, RP84, RP85, RP86, RP87, RP88, RP89, RP91, RP92, RP93, RP94, RPB05, RPB08, RPB09, RPB11, RPB13, RPB16, RPB18, RPB21, RPB24, RPB25, RPB30, RPB35, RPB43, RPB44, RPB51, RPB52, RPB58, RPB59, RPB60, RPB61, RPB62, RPB63, RPB64, RPB65, RPB84, RPB87, RPB91, RPB99, RPB143 | RP11, RP13, RP15, RP16, RP17, RP18, RP19, RP20, RP25, RP26, RP27, RP28, RP29, RP30, RP31, RP32, RP33, RP34, RP35, RP36, RP37, RP38, RP39, RP84, RP85, RP86, RP87, RP88, RP89, RP91, RP92, RP93, RP94, RPB05, RPB08, RPB09, RPB11, RPB13, RPB16, RPB18, RPB21, RPB24, RPB25, RPB30, RPB35, RPB43, RPB44, RPB51, RPB52, RPB58, RPB59, RPB60, RPB61, RPB62, RPB63, RPB64, RPB65, RPB84, RPB87, RPB91, RPB99, RPB143 | RP11, RP13, RP15, RP16, RP17, RP18, RP19, RP20, RP25, RP26, RP27, RP28, RP29, RP30, RP31, RP32, RP33, RP34, RP35, RP36, RP37, RP38, RP39, RP84, RP85, RP86, RP87, RP88, RP89, RP91, RP92, RP93, RP94, RPB05, RPB08, RPB09, RPB11, RPB13, RPB16, RPB18, RPB21, RPB24, RPB25, RPB30, RPB35, RPB43, RPB44, RPB51, RPB52, RPB58, RPB59, RPB60, RPB61, RPB62, RPB63, RPB64, RPB65, RPB84, RPB87, RPB91, RPB99, RPB143 | RP11, RP13, RP15, RP16, RP17, RP18, RP19, RP20, RP25, RP26, RP27, RP28, RP29, RP30, RP31, RP32, RP33, RP34, RP35, RP36, RP37, RP38, RP39, RP84, RP85, RP86, RP87, RP88, RP89, RP91, RP92, RP93, RP94, RPB05, RPB08, RPB09, RPB11, RPB13, RPB16, RPB18, RPB21, RPB24, RPB25, RPB30, RPB35, RPB43, RPB44, RPB51, RPB52, RPB58, RPB59, RPB60, RPB61, RPB62, RPB63, RPB64, RPB65, RPB84, RPB87, RPB91, RPB99, RPB143 |
| RP14, RPB04, RPB06, RPB14, RPB20, RPB22, RPB54, RPB55, RPB56, RPB66, RPB77, RPB79, RPB89, RPB92, RPB94, RPB95, RPB96, RPB97, RPB100, RPB101, RPB103, RPB150 | 22 | 4 PACK RESISTOR 10K OHM 5% QUAD 0402 | PANASONIC | EXB-N8V103JX |
| RP21, RP22, RP23, RP24, RPB26, RPB27, RPB28, RPB29, RPB31, RPB32, RPB33, RPB34, RPB36, RPB38, RPB39, RPB40, RPB41, RPB42, RPB45, RPB46, RPB47, RPB49, RPB50, RPB53 | 24 | 4 PACK RESISTOR 20 OHM 5% QUAD 0402 | PANASONIC | EXB-N8V200JX |
| RP40, RP90, RPB01, RPB02, RPB03, RPB12, RPB17, RPB37, RPB57, RPB67, RPB68, RPB69, RPB70, RPB71, RPB74, RPB78, RPB80, RPB82, RPB83, RPB85, RPB90, RPB104, RPB149 | 23 | 4 PACK RESISTOR 1K OHM 5% QUAD 0402 | PANASONIC | EXB-N8V102JX |
| RPB23, RPB48, RPB72, RPB73, RPB75, RPB76, RPB81, RPB86, RPB102, RPB105, RPB133, RPB135, RPB147 | 13 | 4 PACK RESISTOR 330 OHM 5% QUAD 0402 | PANASONIC | EXB-N8V331JX |
| RPB88, RPB106, RPB134, RPB136, RPB137, RPB138, RPB139, RPB140, RPB141, RPB142, RPB146, RPB148 | 12 | 4 PACK RESISTOR 2.2K OHM 5% QUAD 0402 | PANASONIC | EXB-N8V222JX |
| SW01 | 1 | SWITCH MOM 4PIN SINGLE POLE | Panasonic | EVQPAE04M |
| T01, T02, T03 | 3 | XFMR, OCTAL T3/E3, 1 TO 2, SMT 32 PIN | Pulse | T3049 |
| TB01, TB02, TB03, TB04 | 4 | XFMR, XMIT/RCV, 1 TO 2 AND 1 TO 1, SMT 32 PIN | Pulse | TX1475 |
| TB05 | 1 | XFMR, 1CT_1CT & 1CT_2CT, 12P SMT | Pulse | TX1277 |
| TP01, TPB01, TPB02, TPB07, TPB08, TPB09 | 6 | TESTPOINT, 1 PLATED HOLE, DO NOT STUFF | NA | NA |
| U01, U19 | 2 | USB UART (USB - 8 bit FIFO), 32 PIN LQFP | FTD | FT245BM |
| U02 | 1 | ETHERNET EXTENSION DEVICE 16 WAN 2 LAN | DALLAS SEMICONDUC TOR | NA |
| U03, UB29 | 2 | SPI SERIAL EEPROM 2M 8 PIN SOIC 2.7V to 3.6V | Atmel | AT25F2048N-10SU-2.7 |
| U04, U05, U06, U07, U11, U22, UB12, UB14, UB15, UB17, UB19, UB34 | 12 | IC, OCT BUFFER FET SWITCH 5V 20-PIN TSSOP | Philips | CBT3244APW |
| U08, U15 | 2 | IC, OCTAL TRANSCEIVER 0-70C 256P BGA | Dallas Semiconductor | DS26528N |
| U09, U10, U12, UB13, UB18, UB20 | 6 | BAD PARTNUM IC, OCT BUFFER FET SWITCH 5V TSOP | Philips | CBT3244APW-T |
| U13, U23, UB22, UB33 | 4 | CYPRESS SRAM, LAB STOCK | NA | NA |
| U14, U24 | 2 | IC, FPGA, 1.2V, 20X20 TQFP, 144 PIN | Lattice | LFEC3E-3T144C |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| DESIGNATION | QTY | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - | - |
| U16, U17 | 2 | QUAD TRIPLE DUAL SINGLE ATM PACKET PHYs FOR DS3 E3 STS1 0-70C 400P BGA | Dallas Semiconductor | DS3184 |
| U18, U27 | 2 | MMC2107 PROCESSOR | Motorola | MMC2107 |
| U20 | 1 | DS3/E3 SCT, 11X11 CSBGA, 100 PIN | Dallas Semiconductor | DS3170 |
| U21 | 1 | IC, SINGLE T1 E1 J1 TRANSCEIVER, 10X10 LQFP, 64-PIN | Dallas Semiconductor | DS26521 |
| U25 | 1 | ETHERNET EXTENSION DEVICE 1 WAN 2 LAN | Dallas Semiconductor | NA |
| U26, U33 | 2 | GIG PHYTER V, 10/100/1000 ETHERNET PHYSICAL LAYER, 128 PIN QFP | National Semiconductor | DP83865BVH |
| U31, U32 | 2 | IC, DP83848C PHYTER 10/100 ETHERNET TRANSCEIVER, 48 PIN TQFP | National Semiconductor | DP83848C |
| UB01, UB28, UB70 | 3 | HIGH SPEED BUFFER | FAIRCHILD | NC7SZ86 |
| UB02, UB36 | 2 | SINK SOURCE DDR TERMINATION REGULATOR | AVNET | LP2995M |
| UB03, UB35 | 2 | DOUBLE DATA RATE (DDR) SDRAM 2-2-2 TIMING 256MBITX16 TSSOP | MICRON | NA |
| UB04, UB30 | 2 | IC, LINEAR REG 1.5W, 1.8V or Adj, 1A, 16TSSOP-EP | Maxim | MAX1793EUE-18 |
| UB05, UB06, UB37, UB38 | 4 | IC, LINEAR REG 1.5W, 2.5V or Adj, 1A, 16TSSOP-EP | Maxim | MAX1793EUE-25 |
| UB07, UB08, UB09, UB11, UB16, UB23, UB24, UB25, UB26, UB27 | 10 | IC, LINEAR REG 1.5W, 3.3V or Adj, 1A, 16TSSOP-EP | Maxim | MAX1793EUE-33 |
| UB10, UB31 | 2 | Dual RS-232 transceivers with 3.3V/5V internal | MAXIM | NA |
| UB21, UB32 | 2 | IC, LDO REGULATOR WITH RESET,1.20V OUTPUT 300 MA, 6 PIN SOT23 | Maxim | MAX1963EZT120-T |
| XB01, XB02 | 2 | XTAL LOW PROFILE 8.0MHZ | ECL | EC1-8.000M |
| Y01, YB07 | 2 | XTAL, LOW PROFILE, 6.00 MHZ | Pletronics | LP49-26-6.00M |
| YB01, YB03, YB09, YB11 | 4 | SOCKETED OSCILLATOR, CRYSTAL CLOCK, 3.3V - 125.000 MHZ | ECLIPTEK | EC1325HSTS-125.000M+SOCKET |
| YB02, YB10 | 2 | SOCKETED OSCILLATOR, CRYSTAL CLOCK, 3.3V - 25.000 MHZ | SaRonix | NTH089AA3-25.000+SOCKET |
| YB04 | 1 | OSCILLATOR, CRYSTAL CLOCK, 5.0V - 44.736 MHZ | SaRonix | NTH089AA-44.736 |
| YB05 | 1 | OSCILLATOR + Socket, CRYSTAL CLOCK, 3.3V - 2.048 MHZ | SaRonix | SOCKET+NTH039A3-2.0480 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

| DESIGNATION | QTY | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - | - |
| YB06 | 1 | OSCILLATOR + Socket, CRYSTAL CLOCK, 5V - 1.544 MHZ | SaRonix | SOCKET+NTH039A-1.5440 |
| YB08 | 1 | OSCILLATOR, CRYSTAL CLOCK, 3.3V - 44.736 MHZ | SaRonix | NTH089AA3-44.736 |
| YB12 | 1 | OSCILLATOR, CRYSTAL CLOCK, 3.3V - 1.544 MHZ | SaRonix | NTH039A3-1.5440 |
| YB13 | 1 | OSCILLATOR, CRYSTAL CLOCK, 3.3V - 2.048 MHZ | SaRonix | NTH039A3-2.0480 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33X11DK

## 9. Schematics

The  DS33X11DK  schematics  are  featured  in  the  following  pages.  As  this  is  a  hierarchal  schematic  some explanation follows. The schematic contains six hierarchal blocks: the microcontroller, DS26521, DS3170, Ethernet PHY, Ethernet Test Points, and Power Supply.

All signals inside a hierarchy block are local, with exception for VCC and ground. In-port and out-port connectors are used to allow signals inside a hierarchy block to become accessible as pins on the hierarchy blocks symbol. From here blocks are wired together as if they were ordinary components. The system diagram is shown again below, with schematic page numbers given for each functional block.

<!-- image -->

1

2

3

4

5

6

7

8

INDEX

/

CONTENTS

DS33X11DK

P.4,12-16

D

P.6-7,18,19-20

P.5,21(T3),22-23(T1)

MICROPORT.

WAN.

ETHERNET.

D

P.7

P.8

P.9

DDR MEMORY.

OSCILLATORS.

BIAS+CONFIG.

P.10-11,17

POWER.

V3\_3

V1\_8

H1

K12

F11

M2

M7

H7

H6

H12

M5

G7

L1

G6

M11

F1

U25

C

VD\_3.3V

VD\_3.3V

VD\_3.3V

VD\_3.3V

VD\_3.3V

VD\_3.3V

VD\_3.3V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

C

DUT\_HIZ\_N

F10

HIZ*

RESET\_SYS

F2

RST*

DUT\_JTMS

G2

DUT\_JTCLK

G3

JTMS

DUT\_JTDI

H3

JTCLK

SPI\_MISO

DUT\_JTDO

H2

JTDI

SPI\_MOSI

J4

D0\_SPI\_MISO

DUT\_JTRST\_N

G4

JTDO

SPI\_CLK

K4

D1\_SPI\_MOSI

SPI\_SWAP

L4

D2\_SPI\_CLK

J5

D5\_SPI\_SWAP

JTRST\_N

DUT\_SYSCLK

8

1

E12

SYSCLK

DS33X11\_U

SPI\_CPHA

K5

D6\_SPI\_CPHA

INTERFACE

MICROPORT

SPI\_CPOL

L5

D7\_SPI\_CPOL

B

RPB97

7

2

6

10K

3

F4

F5

K3

5

4

RPB92

8

1

L2

NC\_DNU

NC\_DNU

NC\_DNU

NC\_DNU

FLOAT

CS*

INT*

J3

X162\_CS

B

G5

X162\_INT

MICROPROCESSOR

7

2

K2

L6

6

10K

3

STMD

K6

V3\_3

5

4

F3

NC\_GND

NC\_GND

NC\_GND

GROUND

SPI\_MOSI

SPI\_SS

BLOCK

HIERARCHY

SPI\_MOSI

INT2

X162\_INT

SPI\_CS

INT3

TE1\_INT

NC\_VCC

SPI\_SCK

SPI\_SCK

INT4

TE3\_INT

10K

SPI\_MISO

SPI\_MISO

INT5

PHY\_INT

VSS

VSS

VSS

VSS

VSS

VSS

VSS

VSS

VSS

VSS

VSS

TE1\_ENL&lt;8..1&gt;

ENABLE\_DRIVER\_H

MISC\_IO&lt;8..1&gt;

CS\_X1

NC7SZ86\_U

ENABLE\_CALLBACKS\_H

MISC\_IO&lt;9&gt;

CS\_X2

X162\_CS

MISC\_IO&lt;10&gt;

CS\_X3

TE1\_L\_CS

A

STMD

INVERTER

4

U3

1

RESET\_SYS

M12

F12

M6

K1

J6

M1

J7

F7

F6

G11

M9

LOOP\_SOURCETIME\_A

MISC\_IO&lt;11&gt;

CS\_X4

LOOP\_SOURCETIME\_B

MISC\_IO&lt;12&gt;

CS\_X5

TE3\_L\_CS

A

RD\_DUT

RD

WR\_DUT

WR

D\_DUT&lt;7..0&gt;

DATA&lt;7..0&gt;

A\_DUT\_&lt;12..0&gt;

ADDR&lt;12..0&gt;

DS33X11DK

OF

BEGINNING

RESET\_IN

RESET\_SYS

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

P.4,12-16

MICROPORT.

\_motprocrescard\_dn

1/8(BLOCK)

PAGE:

4/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

JTMS

WAN\_JTMS

JTCLK

WAN\_JTCK

JTDI

WAN\_JTDI

D

JTDO

WAN\_JT1TOT3\_TD

D

JTRST

WAN\_JTRST

\_ds26521dk01a0dutdn\_

TE1\_RGCLK1

RCHCLK521

RESET521

RESET\_SYS

TE1\_RDATA1

RSER521

INT521

TE1\_INT

J54

TE1\_RSYNC1

RSYNC521

A\_DUT&lt;12..0&gt;

ADDR&lt;12..0&gt;

TE1\_TGCLK1

TCHCLK521

D\_DUT&lt;7..0&gt;

DATA&lt;7..0&gt;

2

2

1

1

TE1\_TDATA1

TSER521

RD\_DUT

RD

WAN\_RGCLK1

4

4

3

3

WAN\_TGCLK1

TE1\_TSYNC1

TSYNC521

CS\_X3

TE1\_L\_CS

WAN\_RSYNC1

6

6

5

5

WAN\_TSYNC1

WR\_DUT

WR

8

8

7

7

C

WAN\_RDATA1

10

10

9

9

WAN\_TDATA1

C

CONN\_10P

JTMS

WAN\_JTMS

JTCLK

WAN\_JTCK

U25

TE3\_RCLKI

TE3\_TCLKI

JTDI

WAN\_JT1TOT3\_TD

JTDO

WAN\_JTDO

JTRST

WAN\_JTRST

RCLK1

G1

WAN\_RGCLK1

TE3\_RDATA1

RDATA1

J2

WAN\_RDATA1

TE3\_TDATA1

TE3\_RSER

TE3\_TSER

\_TE3WAN\_DN

T3\_INT

TE3\_INT

RSYNC1

J1

WAN\_RSYNC1

TE3\_RSYNC1

B

DS33X11\_U

TCLK1

M3

WAN\_TGCLK1

TE3\_TSYNC1

TE3\_RSOFO

TE3\_TSOFO

ADDR&lt;10..0&gt;

ADDR&lt;10..0&gt;

DAT&lt;7..0&gt;

DATA&lt;7..0&gt;

B

WAN INTERFACE

TSYNC1

M4

WAN\_TSYNC1

TE3\_RGCLK1

TE3\_RGCLK

RD

RD

TDATA1

L3

WAN\_TDATA1

TE3\_TGCLK1

TE3\_TGCLK

CS

TE3\_L\_CS

WR

WR

RESET\_B

RESET\_SYS

U22

UB34

TE1\_TDATA1

8

RPB91

1

WAN\_TDATA1

TE3\_TDATA1

7

2

PORT1\_TE3\_ENL

1

1OE*

VCC

20

20

VCC

1OE*

1

TE1\_ENL&lt;1&gt;

CBT3244A\_U

V5\_0

CBT3244A\_U

6

30

3

19

A

TE3\_TGCLK1

2

2OE*

OCTAL

SWITCH

GND

10

10

1A1

FET

1Y1

18

WAN\_TGCLK1

18

GND

OCTAL

SWITCH

2OE*

19

1Y1

FET

1A1

2

TE1\_TGCLK1

A

5

4

TE3\_TSYNC1

4

1A2

1Y2

16

WAN\_TSYNC1

16

1Y2

1A2

4

TE1\_TSYNC1

6

1A3

1Y3

14

14

1Y3

1A3

6

TE3\_RGCLK1

8

1A4

1Y4

12

WAN\_RGCLK1

12

1Y4

1A4

8

TE1\_RGCLK1

TE3\_RSYNC1

9

2Y1

2A1

11

WAN\_RSYNC1

11

2A1

2Y1

9

TE1\_RSYNC1

P.5,21(T3),22-23(T1)

WAN.

DATE:

DS33X42X82X162EE01A0

TITLE:

TE3\_RDATA1

7

2Y2

2A2

13

WAN\_RDATA1

13

2A2

2Y2

7

TE1\_RDATA1

5

2Y3

2A3

15

15

2A3

2Y3

5

V3\_3

3

2Y4

2A4

17

PORT1\_TE3\_ENL

17

2A4

2Y4

3

06/07/2006

2/8(BLOCK)

PAGE:

5/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

D

D

U25

ETH\_RX\_CLK

RB122

30

J12

RXCLK1

COL1

G10

ETH\_COL\_DET

0

8

RP37

1

J8

TXD[0]

RXD[0]

J10

0

C

1

7

2

2

6

30

3

J9

TXD[1]

RXD[1]

J11

1

C

H8

TXD[2]

RXD[2]

H10

2

ETH\_TXD&lt;7..0&gt;

3

5

4

ETH\_TX\_CLK

8

RP33

1

H9

TXD[3]

RXD[3]

H11

3

ETH\_RXD&lt;7..0&gt;

L12

TXCLK1

RXDV1

F9

ETH\_RXDV

ETH\_TX\_EN

7

2

ETH\_GMII\_TX\_ER\_

6

30

3

F8

TXEN1

DS33X11\_U

G8

TXER1

INTERFACE

ETHERNET

CRS1

G12

ETH\_RX\_CRS

RXER1

G9

ETH\_RX\_ERR

ETH\_GMII\_CLKFROM\_MAC

5

4

PB\_GMII\_CLKFROM\_MAC

4

8

RP35

1

L8

TXD[4]

RXD[4]

L10

4

5

7

2

6

6

30

3

K8

TXD[5]

RXD[5]

L11

5

L9

TXD[6]

RXD[6]

K10

6

B

ETH\_TXD&lt;7..0&gt;

7

5

4

K9

TXD[7]

RXD[7]

K11

7

ETH\_RXD&lt;7..0&gt;

B

DCE\_SEL

RMII\_SEL

MDC

MDIO

REFCLK

GTX\_CLK1

L7

K7

H5

H4

M8

M10

A

DUT\_DCE\_SEL

DUT\_RMII\_SEL

ETH\_MDC

ETH\_MDIO

DUT\_REF\_CLK

PB\_GMII\_CLKFROM\_MAC

A

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

P.6-7,18,19-20

ETHERNET.

3/8(BLOCK)

PAGE:

6/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

PIN

50

SINGLE

CARD PLUG-CONNECTORS

I.M.

V3\_3

CARD

ETHERNET

TO

FOR CONNECTION

USED ON BOTTOM OF MOTHERBOARD

\_phy\_imbus\_mb\_dn

2.2K

R101

\_phy\_dp83865bvh\_dn

D

D

PT1\_COL\_DET

ETH\_COL\_DET

COL\_DET

PT1\_RXD&lt;3..0&gt;

PT1\_RXDV

ETH\_RXD&lt;3..0&gt;

ETH\_RXD&lt;7..0&gt;

ETH\_RXDV

RXD&lt;7..0&gt;

RXDV

PT1\_RX\_CLK

ETH\_RX\_CLK

RX\_CLK

PT1\_RX\_CRS

ETH\_RX\_CRS

RX\_CRS

PT1\_RX\_ERR

ETH\_RX\_ERR

RX\_ERR

PT1\_TXD&lt;3..0&gt;

ETH\_TXD&lt;3..0&gt;

ETH\_TXD&lt;7..0&gt;

TXD&lt;7..0&gt;

PT1\_TX\_CLK

ETH\_TX\_CLK

TX\_CLK

PT1\_TX\_EN

ETH\_TX\_EN

ETH\_GMII\_TX\_ER\_

TX\_EN

TX\_ER\_

ONLY

PT2\_COL\_DET

C

PT2\_RXD&lt;3..0&gt;

ETH\_RXD&lt;7..4&gt;

CLK\_TO\_MAC

CLK\_TO\_MAC\_TESTPNT

ETH\_GMII\_CLKFROM\_MAC

CLKTOMAC

CLKTOMAC\_TESTPNT

GMII\_CLKFROM\_MAC

GMII

C

PT2\_RXDV

PT2\_RX\_CLK

PT2\_RX\_CRS

PT2\_RX\_ERR

PT2\_TXD&lt;3..0&gt;

ETH\_TXD&lt;7..4&gt;

PT2\_TX\_CLK

(LAN)

ETHERNET

PT2\_TX\_EN

V3\_3

YB11

OSC

125.000MHZ\_3.3V\_SOCKET

SPARE

CONNECTORS

REF\_CLK

AV\_REF\_CLK

REF\_CLK

8

VCC

1

1

OSC25M

PY25MHZOSC

PHYOSC25M

B

GMII\_TX\_ER\_

GMII\_CLKTOMAC\_BUF

GMII\_CLKFROM\_MAC

MDC

MDIO

ETH\_MDC

ETH\_MDIO

MDC

DUT\_SYSCLK

RB118

MDIO

30

5

OUT

GND

4

B

RESET\_B

PHY\_INT

RESET\_SYS

PHY\_INT

PHY\_INT

RESET\_B

SPARE&lt;4..1&gt;

YB10

CLK\_TO\_MAC\_TESTPNT

V3\_3

OSC

25.000MHZ\_3.3V\_SOCKET

ETH\_GMII\_TX\_ER\_

ETH\_GMII\_CLKFROM\_MAC

8

VCC

1

1

BUS)

TESTPOINTS

AS

RESOURCE CARD

A

TO

FOR USE

INTENDED

CONNECTOR (I.M.

IS

ETHERNET

PY25MHZOSC

RB114

NOT CONNECTION

30

5

OUT

GND

4

RB115

30

DUT\_REF\_CLK

R7

3

JMP\_3

A

0.0

2

JP15

A

AV\_REF\_CLK

RB116

30

MHZ)

MHZ)

MHZ)

(50

(25

(125

RMII

DUT\_REF\_CLK:

1

GMII

MII

CLK\_TO\_MAC

MODE

GMII

IN

CLK\_TO\_MAC

USE

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

P.6-7,18,19-20

ETHERNET.

4/8(BLOCK)

PAGE:

7/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

V2\_5

RESISTOR)

BOM

SIMPLIFY

SAME VALUE

THE

USES

COMPONENT VALUES

DIVIDER

PHY

1% WAS CHOSEN TO

4.87K

DP83848

(THE

OF

RESISTOR

D

TPB02

4.7UF

C267

.01UF

C150

4.87K

VREF\_FROM\_VREG

V2\_5

4.7UF

CB443

.01UF

C134

4.87K

R3

R4

VREF\_FROM\_VREG

V2\_5

V2\_5

D

VREF\_FROM\_VREG

V1\_8

D6

C6

B1

E4

B12

E10

A2

C7

D12

U25

49

61

9

3

55

15

33

18

1

VREF

VDDQ

VDDQ

VDDQ

VDDQ

VDDQ

VDD

VDD

VDD

UDM

47

DDR\_UDM

LDM

20

DDR\_LDM

VREF

VDDP\_2.5V

VDDP\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

AVDD\_1.8V

SD\_A[0]

SD\_A[1]

A3

0

DDR\_A&lt;12..0&gt;

D2

1

CK\_INV

46

DDR\_CKINV

DDR\_UDQS

C

DDR\_LDQS

51

UDQS

CS

24

DDR\_CS

DDR\_UDQS

D7

15

65

16

LDQS

DQ15

UB35

CK

45

CKE

44

DDR\_CK

DDR\_CKE

DDR\_LDQS

DDR\_DQ&lt;15..0&gt;

15

E8

SD\_UDQS

SD\_LDQS

SD\_A[2]

B2

2

SD\_A[3]

14

63

DQ14

WE

21

DDR\_WE

14

B9

A9

SD\_DQ[15]

SD\_A[4]

D1

3

SD\_A[5]

C1

4

C

13

62

DQ13

MT46V16M16BG75

RAS

23

DDR\_RAS

13

D9

SD\_DQ[14]

12

60

DQ12

CAS

22

DDR\_CAS

12

C9

SD\_DQ[13]

11

59

DQ11

BA1

27

DDR\_BA1

11

E9

SD\_DQ[12]

DS33X11\_U

SD\_A[6]

E1

5

C2

6

10

57

DQ10

BA0

26

DDR\_BA0

10

B8

SD\_DQ[11]

DDR INTERFACE

SD\_A[7]

E2

7

SD\_A[8]

SD\_A[9]

B3

8

SD\_DQ[10]

9

56

DQ9

A12

42

12

9

D8

SD\_DQ[9]

SD\_A[10]

A4

9

8

54

DQ8

A11

41

11

8

C8

SD\_DQ[8]

SD\_A[11]

C3

10

7

13

DQ7

A10/AP

28

10

7

C10

SD\_DQ[7]

SD\_A[12]

B4

11

6

11

DQ6

A9

40

9

6

D10

B

5

10

DQ5

A8

39

8

5

B10

SD\_DQ[6]

SD\_BA[0]

D3

12

SD\_DQ[5]

SD\_BA[1]

D4

DDR\_BA0

4

8

DQ4

A7

38

7

4

A10

SD\_DQ[4]

SD\_CAS*

C4

DDR\_BA1

D5

DDR\_CAS

B

3

7

DQ3

A6

37

6

3

C11

2

5

DQ2

A5

36

5

2

D11

SD\_DQ[3]

SD\_DQ[2]

SD\_RAS*

SD\_WE*

B5

DDR\_RAS

1

4

DQ1

A4

35

4

1

B11

0

2

DQ0

A3

32

3

0

A11

SD\_DQ[1]

SD\_CLKEN

C5

DDR\_WE

SD\_DQ[0]

SD\_CLK*

E5

DDR\_CKE

SD\_CLK

A7

DDR\_CKINV

A8

DDR\_CK

DDR\_DQ&lt;15..0&gt;

A2

A1

31

2

30

1

SD\_CS*

A5

DDR\_CS

A0

29

0

SD\_LDM

E6

DDR\_LDM

SD\_UDM

E7

DDR\_UDM

VSS

VSS

VSS

VSSQ

VSSQ

VSSQ

VSSQ

VSSQ

NC

NC

NC

NC

NC

DNU

DNU

DDR\_A&lt;12..0&gt;

AVSS

VSSO

VSSO

VSSO

VSSO

VSSO

VSSO

VSSO

A

66

48

34

52

64

12

6

58

17

43

25

53

14

50

19

C12

A1

B7

B6

A6

E3

E11

A12

A

FOR DDR

V2\_5

DATE:

DS33X42X82X162EE01A0

TITLE:

.01UF

C136

4.7UF

C146

4.7UF

C151

4.7UF

C142

.1UF

CB461

.1UF

C139

.1UF

C152

.1UF

C135

0.1UF

1

C156

4.7UF

CB425

4.7UF

CB431

06/07/2006

P.8

DDR MEMORY.

2

5/8(BLOCK)

PAGE:

8/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

J55

D0\_SPI\_MISO

2

2

1

1

SPI\_MISO

D

D1\_SPI\_MOSI

4

4

3

3

SPI\_MOSI

D

D2\_SPI\_CLK

6

6

5

5

SPI\_SCK

X162\_CS

8

8

7

7

SPI\_SS

1

8

RPB100

D5\_SPI\_SWAP

10

10

9

9

1

8

RPB104

2

7

D6\_SPI\_CPHA

12

12

11

11

2

7

V3\_3

3

10K

6

D7\_SPI\_CPOL

14

14

13

13

3

1K

6

4

5

4

5

CONN\_14P

V3\_3

3

C

J50

V3\_3

JP29

2

8

RPB105

1

DUT\_HIZ\_N

C

7

2

DUT\_DCE\_SEL

ENABLE\_DRIVER\_H

2

2

1

1

1

RPB78

8

3

1

6

330

3

DUT\_RMII\_SEL

ENABLE\_CALLBACKS\_H

4

4

3

3

2

LOOP\_SOURCETIME\_A

6

6

5

5

3

1K

7

6

JP28

2

5

4

X162\_INT

LOOP\_SOURCETIME\_B

8

8

7

7

4

5

1

3

TE1\_ENL&lt;1&gt;

10

10

9

9

1

RPB80

8

7

JP22

2

2

CONN\_10P

3

1K

6

1

4

5

DS40

B

RB127

B

SETTINGS

DRIVER

DEVICE

10K

INSTALLED

IS

INSTALLED

IS

WHEN JUMPER

WHEN JUMPER

HANDLING

INTERRUPT

DRIVERS

DEVICE

ENABLES

ENABLES

ENABLE\_CALLBACKS\_H:

ENABLE\_DRIVER\_H:

TCLK&lt;=REFCLKIO

HAVE

TCLK&lt;=RCLK

HAVE

AND 9-12

AND 9-12

MODE ONLY)

1-4

1-4

WAN PORTS

WAN PORTS

DRIVER

(IN

LOOP\_SOURCETIME\_A:

INSTALLED

NOT INSTALLED

IS

IS

WHEN JUMPER

WHEN JUMPER

J57

DS33X11

WITH

NOT USED

IS

LOOP\_SOURCETIME\_B:

WAN\_JTMS

1

RPB99

8

DUT\_JTMS

2

TMS

1

1

DUT\_JTRST\_N

WAN\_JTCK

2

7

DUT\_JTCLK

4

TCK

3

3

3

30

6

DUT\_JTDI

6

TDI

5

5

WAN\_JTDO

WAN\_JTDI

4

5

DUT\_JTDO

V3\_3

8

TDO

7

7

WAN\_JTRST

10

VCC

GND

9

A

CONN\_10P

A

8

RPB101

1

DUT\_JTMS

7

2

DUT\_JTCLK

6

10K

3

DUT\_JTDI

DATE:

DS33X42X82X162EE01A0

TITLE:

5

4

DUT\_JTRST\_N

06/07/2006

P.9

BIAS+CONFIG.

6/8(BLOCK)

PAGE:

9/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

D

V1\_8

V2\_5

V2\_5

V3\_3

V3\_3

D

4.7UF

CB401

.1UF

CB372

4.7UF

CB396

.1UF

CB394

.1UF

CB384

4.7UF

CB371

10UF

CB363

.01UF

CB413

.1UF

CB411

.1UF

CB412

4.7UF

CB409

4.7UF

CB405

10UF

CB437

10UF

CB417

.1UF

CB422

.1UF

CB410

4.7UF

CB404

10UF

CB418

.1UF

C132

.1UF

CB397

10UF

CB383

.01UF

CB432

CB393

4.7UF

CB365

4.7UF

CB368

10UF

CB424

4.7UF

CB450

.1UF

CB373

.1UF

UB38

C

MAX1793\_U

C

0.0

R43

12

OUT1

IN1

2

13

OUT2

IN2

3

14

OUT3

IN3

4

15

OUT4

IN4

5

V2\_5

CB470

.1UF

4.7UF

C158

470UF

1

11

CB463

10

SET

RST

6

GND

SHDN

7

2

17

GND

RB104

2

1

DS34

V2\_5

330

2.5V

V3\_3

GREEN

UB37

B

MAX1793\_U

B

0.0

R42

12

OUT1

IN1

2

13

OUT2

IN2

3

14

OUT3

IN3

15

OUT4

IN4

4

5

.1UF

CB301

4.7UF

CB298

470UF

1

CB447

2

V3\_3

4\_AMP\_POWER\_SUPPLY

V5\_0

SUPPLY\_OUTPUT

REGULATOR\_INPUT

1

J46

.1UF

C157

4.7UF

CB462

470UF

1

11

CB460

10

SET

RST

6

GND

SHDN

7

4.7UF

CB380

4.7UF

CB367

470UF

1

CB303

DB03

2

RESET\_OUT

2

17

GND

AMP

1

2

1

2.5V

2

3.08V

UB30

A

U1

NC7SZ86\_U

BUFFER

V1\_8

MAX1793\_U

A

RB101

2

1

DS33

4

UB28

1

V1\_8

12

OUT1

IN1

2

V3\_3

MAX811\_U

SW1

1

330

4

VCC

MR*

3

4

13

OUT2

IN2

C117

C120

RESET\_SYS

R9

1.0K

2

RESET*

GND

1

3

2

GREEN

.1UF

4.7UF

CB319

470UF

1

14

OUT3

IN3

3

4

15

OUT4

IN4

5

4.7UF

CB453

4.7UF

CB449

470UF

1

CB445

2

11

SET

RST

6

2

10

GND

SHDN

7

DATE:

DS33X42X82X162EE01A0

TITLE:

17

GND

06/07/2006

P.10-11,17

POWER.

SHOULD

7/8(BLOCK)

PAGE:

10/76(TOTAL)

SCULLY

STEVE

ENGINEER:

COPPER

OZ

1

WIDE,

MIL

10

1% REGULATORS

AND V2.5

RESISTANCE

OHM OF

0.05

2.5V

LONG,

OUTPUT

INCH

1

IS:

BETWEEN THE

BUILD

SHARING

LOAD

ENSURE

LONG ENOUGH TO

GEOMETRY FOR THIS

BETWEEN REGULATOR

TRACES

BE

TO

TRACE

1.8V

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

V5\_0

V3\_3

D

.1UF

CB282

.1UF

CB288

.1UF

CB289

.1UF

C127

.1UF

CB340

.01UF

CB285

.01UF

CB451

.01UF

CB300

.01UF

CB308

.01UF

CB295

.01UF

C114

D

V3\_3

.1UF

CB296

.1UF

CB318

.1UF

CB283

.1UF

CB280

.1UF

CB326

.1UF

CB286

4.7UF

CB302

4.7UF

CB306

4.7UF

CB345

4.7UF

CB322

4.7UF

CB304

4.7UF

C123

4.7UF

C119

4.7UF

C122

4.7UF

C129

4.7UF

CB436

4.7UF

CB441

4.7UF

CB400

4.7UF

CB415

4.7UF

CB344

4.7UF

CB343

4.7UF

CB320

4.7UF

CB327

4.7UF

CB351

4.7UF

CB375

4.7UF

CB294

4.7UF

C115

C

.1UF

CB311

.1UF

CB312

.1UF

CB314

.1UF

CB339

.1UF

CB325

.1UF

CB305

.1UF

C124

.1UF

C131

.1UF

C130

.1UF

CB421

.1UF

CB440

.1UF

CB430

.1UF

CB426

.1UF

CB342

.1UF

CB316

.1UF

CB331

.1UF

CB309

.1UF

CB317

.1UF

CB374

.1UF

CB334

.1UF

CB329

.1UF

CB323

.1UF

V3\_3

CB346

4.7UF

CB278

4.7UF

CB293

4.7UF

CB307

4.7UF

CB284

4.7UF

CB287

4.7UF

CB297

C

V2\_5

V3\_3

.01UF

CB361

.01UF

CB385

.01UF

CB444

.01UF

CB350

.01UF

C113

.01UF

C118

.01UF

C125

.01UF

C133

.01UF

CB435

.01UF

CB419

.01UF

CB439

.01UF

CB414

.1UF

CB377

.1UF

CB434

.1UF

CB465

.1UF

CB455

B

B

4.7UF

CB438

4.7UF

CB446

4.7UF

CB454

4.7UF

CB442

V1\_8

A

V2\_5

.1UF

CB321

4.7UF

CB328

.1UF

CB313

.1UF

CB324

4.7UF

CB341

10UF

CB315

A

.01UF

CB466

.01UF

CB468

.1UF

CB464

.1UF

CB469

.1UF

C147

4.7UF

CB467

4.7UF

CB427

4.7UF

C137

TP8

TP7

TP6

TP5

TP4

TP3

TP2

TP1

DATE:

DS33X42X82X162EE01A0

TITLE:

.50STANDOFF\_\_NUT

.50STANDOFF\_\_NUT

.50STANDOFF\_\_NUT

.50STANDOFF\_\_NUT

.50STANDOFF\_\_NUT

.50STANDOFF\_\_NUT

06/07/2006

P.10-11,17

POWER.

H06H09H08H07H10H12

8/8(BLOCK)

PAGE:

11/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

4

1

4

1

4

1

4

1

4

1

4

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_\

BLOCK:

PARENT

\_ds33x11dk\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

VDDSYN

D

1UF

CB429

.1UF

CB433

0.0

RB128

FLASH\_VPP

VRH

TEA

TA

RCON

OE

RW

D

V3\_3

9

19

33

45

65

77

129

141

123

103

74

115

87

112

113

92

102

99

97

95

59

VDD1

VDD2

VDD3

VDD4

VDD5

VDD6

VDD7

VDD8

VDDSYN

VDDH

VDDF

VDDA

VPP

VRL

VRH

VSTBY

TEA*

TA*

SHS*

OE*

RW

U27

2107\_TDO

ONCE\_TDI

PQA0

PQA1

PQA3

PQA4

PQB0

PQB1

PQB2

PQB3

EB0

EB1

EB2

EB3

TIM\_16H\_8L

U27

22

116

A22

135

133

111

110

109

108

107

106

105

104

101

100

98

96

88

21

117

A21

D31

144

31

20

119

A20

D30

1

30

TDO

TDI

PQA0

PQA1

PQA3

PQA4

PQB0

PQB1

PQB2

PQB3

EB0*

EB1*

EB2*

EB3*

INT6*

C

19

121

18

122

A19

A18

MMC2107

D29

D28

2

29

CSE1

60

CSE1

3

28

CSE0

62

CSE0

ICOC23

52

ICOC23

C

ICOC22

53

ICOC22

17

131

16

132

A17

A16

PORT

D27

4

27

TC2

67

D26

5

26

TC1

78

TC2

TC1

MMC2107

ICOC21

54

ICOC21

15

134

A15

D25

7

25

CS3

81

14

136

A14

D24

10

24

CS2

83

CS3*

CS2*

CONTROL

ICOC20

ICOC13

55

ICOC20

56

ICOC13

13

137

A13

D23

12

23

CS1

85

CS1*

ICOC12

57

ICOC12

12

139

A12

D22

15

22

CS0

86

CS0*

ICOC11

58

ICOC11

11

6

A11

D21

16

21

RESET\_IN

118

RESET*

ICOC10

61

ICOC10

10

11

A10

D20

17

20

CPUCLK\_OUT

128

CLKOUT

TEST

63

TEST

GND

9

13

A9

D19

20

19

PROC\_RESET\_OUT

120

RSTOUT*

TXD2

66

SCI2\_OUT

B

8

14

A8

D18

21

18

OUT

SPI\_SCK

93

SCK

RXD2

68

SCI2\_IN

7

23

A7

D17

22

17

ONCE\_DE\_B

143

DE*

TXD1

69

SCI1\_OUT

B

6

24

A6

D16

25

16

OUT

SPI\_CS

94

SS*

RXD1

70

SCI1\_IN

5

26

A5

D15

27

4

28

A4

D14

30

15

14

TMS

TRST*

TCLK

EXTAL

XTAL

MISO

MOSI

YC0

INT0*

INT1*

INT2*

INT3*

INT4

INT5*

INT7*

3

29

A3

D13

31

2

47

A2

D12

34

13

12

138

142

130

125

124

91

90

80

71

72

75

79

82

84

89

PA&lt;22..0&gt;

1

0

49

A1

D11

35

11

50

A0

VSS1

VSS2

VSS3

VSS4

VSS5

VSS6

VSS7

VSS8

VSSSYN

VSSF

VSSA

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

8

18

32

44

64

76

127

140

126

73

114

51

48

46

43

42

41

40

39

38

37

D10

36

A

ONCE\_TMS

ONCE\_TRST\_B

ONCE\_TCLK

OSC\_MCU

XTAL

SPI\_MISO

SPI\_MOSI

YCO

INT2

KIT\_STATUS

RUN\_KIT\_USR

INT4

INT3

USER\_LED2

USER\_LED1

A

PD&lt;31..0&gt;

0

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

IN

OUT

BLOCK

PROCESSOR HIERARCHY

OF

BEGINNING

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

1/5(BLOCK)

PAGE:

12/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

2007

11:03:56

14

May

Mon

PRINTED

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_motprocrescard\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

CONFIGURATION

RESET

INT5

INT4

IN

D

INT3

INT2

IN

V3\_3

8

RPB94

1

PD&lt;26&gt;

D

IN

IN

7

2

PD&lt;17&gt;

6

10K

3

PD&lt;16&gt;

MODE

MASTER

OUT

RESET\_IN

5

4

PD&lt;21&gt;

8

RPB95

1

PD&lt;23&gt;

DRIVE

FULL

7

2

PD&lt;22&gt;

6

10K

3

PD&lt;28&gt;

5

4

PLL

W/

XTAL

OUT

CS\_X4

OUT

OUT

OUT

OUT

CS\_X2

CS\_X1

CS\_X5

INTERNAL

CS\_X3

ENABLE

FLASH

C

OUT

WR\_DUT

C

OUT

OUT

RD\_DUT

A\_DUT\_&lt;12..0&gt;

8

RPB96

1

RCON

IO

D\_DUT&lt;7..0&gt;

7

2

IO

MISC\_IO&lt;8..1&gt;

6

10K

3

PD&lt;19&gt;

BOOT

IO

MISC\_IO&lt;9&gt;

FOR

WHEN SET

IO

MISC\_IO&lt;10&gt;

TO GND

LOAD

10K

A

HAS

D18

BOOT INTERNAL

5

4

PD&lt;18&gt;

INTERN/EXTERN

IO

MISC\_IO&lt;11&gt;

IO

MISC\_IO&lt;12&gt;

V3\_3

V3\_3

B

CS0

OE

EB1

CY62128V

CS0

OE

EB0

CY62128V

B

16

22

30

24

29

1

32

U23

16

22

30

24

29

1

32

UB33

23

21

IO7

GND

CE1*

CE2

OE*

WE*

N\_C

VCC

A16

2

17

A15

31

16

31

21

IO7

GND

CE1*

CE2

OE*

WE*

N\_C

VCC

A16

2

1

21

19

22

20

IO6

20

18

IO5

CY62128V

A14

3

15

30

20

19

17

IO4

A13

28

14

29

19

IO6

18

15

IO3

A12

4

13

28

18

IO5

CY62128V

A14

3

3

17

14

IO2

A11

25

12

27

17

IO4

A13

28

4

16

13

IO1

A10

23

11

26

15

IO3

A12

4

5

IO0

A9

26

10

25

14

IO2

A11

25

6

A8

27

9

24

13

IO1

A10

23

7

IO0

A9

26

8

A8

27

9

A

A15

31

2

A

A0

A1

A2

A3

A4

A5

A6

A7

A0

A1

A2

A3

A4

A5

A6

A7

PD&lt;23..16&gt;

12

11

10

9

8

7

6

5

PD&lt;31..24&gt;

12

11

10

9

8

7

6

5

1

2

3

4

5

6

7

8

PA&lt;17..1&gt;

17

16

15

14

13

12

11

10

PA&lt;17..1&gt;

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

2/5(BLOCK)

PAGE:

13/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_motprocrescard\_dn.

NAME:

BLOCK

CON14P

J58

1

2

3

4

5

6

7

8

CON14P

2

1

ONCE\_TDI

OSC\_MCU

4

3

2107\_TDO

8.0MHZ

XB02

1

6

5

ONCE\_TCLK

D

KEY

ALIGN

8

7

PADS FOR CAP

DO NOT POPULATE

BUT

PLACE

1.0M

R40

1

D

V3\_3

ONCE\_TMS

10

9

RESET\_IN

V3\_3

2

8

RPB103

1

ONCE\_DE\_B

12

11

2

7

2

ONCE\_TRST\_B

14

13

6

10K

3

FLASH\_VPP

1

V5\_0

5

4

JB06

2

XTAL

CONSOLDIATE)

(BOM

470OHM

AVCC RES USED TO BE

330OHM

TODO\_REMOVETHISNOTE:

RB130

DS50

GREEN

1

2

2

1

KIT\_STATUS

330

C

V5\_0

330

RB99

C

V3\_3

2

.1UF

C111

USB

13

26

3

30

1

2

C104

0

25

D0

VCCIO

VCC2

VCC1

AVCC

3V3OUT

.01UF

6

1

1

2

1

30

RB96

2

1

J43

UB31

V3\_3

2

3

1

24

D1

2

23

D2

USBDM

8

30

RB97

4

VDD

GND

DAT-

DAT+

USB

20

MAX3233E

R2IN

R2OUT

1

19

T2OUT

INVALID*

2

1

2

18

GND

T2IN

3

3

22

D3

USBDP

7

1.5K

RB95

10K

RB98

5

17

V-

T1IN

4

SCI1\_OUT

4

21

D4

B

5

20

D\_DUT&lt;7..0&gt;

6

19

D5

D6

U19

RSTOUT#

5

6.00MHZ

YB07

2

1

1

RB100

30

2

V3\_3

16

C2-

FORCEON

5

C112

1

14

C1-

T1OUT

7

PRT1\_OUT

15

C2+

R1OUT

6

SCI1\_IN

B

7

18

D7

FT245BM\_U

XTIN

27

2

1

22PF

13

C1+

R1IN

8

PRT1\_IN

12

V+2

VCC

9

RD#USB

16

RD#

C110

11

V+1

FORCEOFF*

10

WRUSB

15

WR

XTOUT

28

2

2

1

TXE#USB

14

TXE#

RESET#

4

22PF

RXF#USB

12

RXF#

EECS

32

SI\_WUUSB

11

SI\_WU

EESK

1

PWREN#USB

10

PWREN#

EEDATA

2

A

GND2

GND1

AGND

TEST

31

V3\_3

8

RPB77

1

J51

A

17

9

29

7

2

6

10K

3

6

F

A

1

5

4

7

G

B

2

PRT1\_OUT

8

H

C

3

PRT1\_IN

DATE:

DS33X42X82X162EE01A0

TITLE:

9

J

D

4

E

5

06/07/2006

3/5(BLOCK)

PAGE:

14/76(TOTAL)

SCULLY

STEVE

ENGINEER:

CONN\_DB9P

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_motprocrescard\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

V3\_3

8

RPB79

1

INT5

7

2

INT4

D

6

10K

3

INT3

EB1

EB0

CS2

CS1

CS0

RW

OE

MISC\_IO&lt;2&gt;

MISC\_IO&lt;1&gt;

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

PD&lt;31..16&gt;

D

5

4

INT2

111

112

113

114

115

116

118

119

120

121

122

123

124

127

129

130

131

132

133

134

135

137

138

139

140

141

142

D\_DUT&lt;7..0&gt;

J49

NOPOP

PT25B

PT25A

PT23A

PT22B

PT22A/TDQS22

PT21B

PT21A

PT20B

PT20A

PT19B/VREF2\_1

PT19A/VREF1\_1

PT18B

PT18A

PT17B/PCLKC0\_0

PT17A/PCLKT0\_0

PT16B/VREF1\_0

PT16A/VREF2\_0

PT15B

PT15A

PT14B

PT14A/TDQS14

PT13B

PT13A

PT12B

PT12A

PT10B

PT10A

0

2

2

1

1

1

DS39

INT2

MISC\_IO&lt;4&gt;

107

PR2A/VREF2\_2

106

PR2B/VREF1\_2

CS\_X4

4

4

3

3

2

CS\_X3

6

6

5

5

3

V3\_3

RB121

1

2

INT\_LED

105

PR7A

CS\_X2

8

8

7

7

4

330

MISC\_IO&lt;6&gt;

WR\_DUT

104

PR7B

2

1

BANK

103

C

RD\_DUT

12

12

11

11

6

RD\_DUT

102

PR8A

PR8B

BANK

PLL

INPUT

PL2A/VREF2\_7

2

MISC\_IO&lt;3&gt;

0

BANK

7

PL2B/VREF1\_7

3

MISC\_IO&lt;5&gt;

BANK

PL7A

4

CPUCLK\_OUT

PL7B

PL8B

PL8A

5

0

6

1

7

2

C

CS\_X1

10

10

9

9

5

WR\_DUT

14

14

13

13

7

MISC\_IO&lt;7&gt;

101

PR9A/PCLKT2\_0

PLL

SI\_WUUSB

100

PR9B/PCLKC2\_0

INPUT

PLL

PL9A/PCLKT7\_0

8

MISC\_IO&lt;8&gt;

CONN\_14P

PWREN#USB

86

PR12A/DOUT/CSO*

97\_IO

INPUT

PL9B/PCLKC7\_0

9

MISC\_IO&lt;9&gt;

A\_DUT\_&lt;12..0&gt;

J48

NOPOP

TRISTATE\_AD\_BUS

MEM\_SO

88

MEM\_SI

87

PR11A/D7/SPID0

PR11B/BUSY/SISPI

U24

PL11A/LLM0\_PLLT\_IN\_A

20

3

2

2

2

1

1

12

MEM\_CS

85

PR12B/DI/CSSPI*

LFEC\_T144\_U

PLL

INPUT

PL11B/LLM0\_PLLC\_IN\_A

21

4

PL12A/LLM0\_PLLT\_FB\_A

22

5

1

4

4

3

3

0

6

6

5

5

8

INT3

8

8

7

7

7

RD#USB

INT2

10

10

9

9

6

WRUSB

83

PR13A/RLM0\_PLLT\_IN\_A

PORT

I/O

PL12B/LLM0\_PLLC\_FB\_A

23

6

5

TXE#USB

82

PR13B/RLM0\_PLLC\_IN\_A

PL13A

25

7

PA&lt;16..0&gt;

B

V3\_3

TRISTATE\_AD\_BUS

12

12

11

11

4

RXF#USB

81

PR14A/RLM0\_PLLT\_FB\_A

PLL

INPUT

PL13B

26

8

79

PR14B/RLM0\_PLLC\_FB\_A

6

PL14A

27

9

2

1

14

14

13

13

3

MEM\_SCK

MISC\_IO&lt;10&gt;

78

PR15A/RDQS15

RB107

0.0

77

CONN\_14P

FOR TQFP144

PIN77

AT

MEM\_SCK MUST BE

MISC\_IO&lt;11&gt;

76

USERFPGA2

75

PR15B

PR16A

PR16B

3

BANK

BANK

PL14B

PL15A/LDQS15

PL15B

29

10

B

30

11

31

12

PROCESSOR

FPGA.

THE

TO

OF

TRISTATE

TO

12+14

DATABUSS

USER

THE

PINS

DIFFERENT

JUMPER

ADDRESS

ALLOWS

THE

THIS

CONNECT A

INT5

74

PR18A/VREF1\_3

4

BANK

INPUT

PLL

5

BANK

PL16B

33

14

PL18A/VREF1\_6

34

15

RB111

10K

PL16A

32

13

PB25B/D6/SPID1

PB24B/D5/SPID2

PB23B/D4/SPID3

PB23A

PB22B/D3/SPID4

PB22A/BDQS22

PB21B/D1/SPID6

PB21A/D2/SPID5

PB20B/D0/SPID7

PB20A/VREF2\_4

PB19B/CS*

PB19A/VREF1\_4

PB18B/CS1*

PB18A/WRITE*

PB17B/PCLKC5\_0

PB17A/PCLKT5\_0

PB16B/VREF1\_5

PB16A/VREF2\_5

PB15B

PB15A

PB14B

PB14A/BDQS14

PB13B

PB11B

PB11A

PB10B

PB10A

PL18B/VREF2\_6

35

16

A

70

69

68

67

66

65

64

62

61

60

59

58

57

56

53

51

50

49

48

47

46

45

43

42

41

40

39

A

CS\_X3

CS\_X4

CS\_X5

12

11

10

9

8

7

6

5

4

3

2

1

0

CS\_X2

CS\_X1

MISC\_IO&lt;12&gt;

A\_DUT\_&lt;12..0&gt;

0

1

2

3

4

5

6

7

DATE:

DS33X42X82X162EE01A0

TITLE:

D\_DUT&lt;7..0&gt;

06/07/2006

4/5(BLOCK)

PAGE:

15/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_motprocrescard\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

I24

J52

D

V3\_3

L\_TMS

L\_TCK

2

4

TMS

1

1

TCK

3

3

D

L\_TDI

1

36

24

44

38

71

55

84

73

108

125

110

143

136

L\_TDO

6

8

TDI

5

5

10

TDO

7

7

VCC

GND

9

V3\_3

VCCIO7

VCCIO6B

VCCIO6A

VCCIO5B

VCCIO5A

VCCIO4B

VCCIO4A

VCCIO3B

VCCIO3A

VCCIO2

VCCIO1B

VCCIO1A

VCCIO0B

VCCIO0A

10K

RB110

10K

RB109

CONN\_10P

V1\_2

13

VCC1

92

VCC2

TCK

14

L\_TCK

99

VCC3

I10

97\_IO

TDI

16

L\_TDI

C

V3\_3

19

VCCJ

U24

TDO

TMS

18

L\_TDO

17

L\_TMS

I26

2.7V

C

54

VCCAUX1

LFEC\_T144\_U

UB29

126

VCCAUX2

CONTROL

CFG2

CFG1

89

V3\_3

90

8

VCC

SI

5

MEM\_SI

10K

RB117

10

XRES

RESISTOR

TO PIN

10K,1%

NEEDS

LOW FOR

CLOSE

PLACE

MODE

ALL

SPI3

CFG0

91

3

WP*

SO

2

MEM\_SO

MEM\_SCK

94

CCLK

7

HOLD*

SCK

6

MEM\_SCK

95

INIT*

PROGRAM*

93

RESET\_IN

4

GND

CS*

1

MEM\_CS

97

DONE

AT25160A\_U

B

10K

RB108

NC2

NC1

GND10

GND9

GND8

GND7/GND0

GND6B/GND5

GND6A

GND5

GND4

GND3B

GND3A/GND4

GND2/GND1

GND1

GND0

B

12

11

98

96

15

144

37

28

52

63

80

72

109

117

128

I28

UB32

MAX1963

V3\_3

V1\_2

6

OUT

IN

1

10UF

C126

10UF

CB333

10UF

CB338

.1UF

CB336

.1UF

CB330

.1UF

CB335

5

4

IC

SHDN*

3

RST*

GND

2

A

A

BLOCK

PROCESSOR HIERARCHY

END OF

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

5/5(BLOCK)

PAGE:

16/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_motprocrescard\_dn.

NAME:

BLOCK

1

2

3

4

5

6

3.3V

7

8

UB26

MAX1793\_U

REGULATOR1\_OUTPUT

12

OUT1

IN1

2

REGULATOR\_INPUT

IN

13

OUT2

IN2

3

D

1

SHOULD

OZ COPPER

1

WIDE,

MIL

10

1% REGULATORS

AND V3.3

LONG,

3.3V

BETWEEN REGULATOR OUTPUT

INCH

1

0.06

BETWEEN THE

IS:

SHARING

TO ENSURE LOAD

GEOMETRY FOR THIS

LONG ENOUGH TO BUILD

BE

TRACES

0.0

RB87

10UF

C106

CB292

68UF

14

15

OUT3

IN3

4

D

OUT4

IN4

5

11

SET

RST

6

TRACE

SUPPLY\_OUTPUT

2

10

GND

SHDN

7

OHM OF RESISTANCE

OUT

DS35

17

GND

1

GREEN

2

0.0

RB88

3.3V

1

RB106

UB23

MAX1793\_U

330

REGULATOR2\_OUTPUT

2

12

OUT1

IN1

2

REGULATOR\_INPUT

C

13

OUT2

IN2

3

C

14

OUT3

IN3

4

DC POWER SUPPLY

PROTECTION

BIAS

5V

REVERSE

10UF

C109

15

11

OUT4

IN4

5

SET

RST

6

10

GND

SHDN

7

17

GND

REGULATOR\_INPUT

3.3V

1% REGULATOR

3.3V

DB02

AMP

1

1

10UF

C100

10UF

C102

10UF

C101

10UF

C103

68UF

1

CB281

1

UB25

MAX1793\_U

CB279

68UF

REGULATOR3\_OUTPUT

2

B

2

2

12

OUT1

IN1

2

REGULATOR\_INPUT

B

3.3V

13

OUT2

IN2

3

1

UB27

MAX1793\_U

0.0

RB89

10UF

C107

CB291

68UF

14

15

OUT3

IN3

4

OUT4

IN4

5

11

SET

RST

6

REGULATOR5\_OUTPUT

0.0

SUPPLY\_OUTPUT

2

10

GND

SHDN

7

REGULATOR\_INPUT

2

IN1

OUT1

12

17

GND

3

IN2

OUT2

13

RB91

4

IN3

OUT3

14

5

IN4

OUT4

15

68UF

1

CB290

C108

10UF

UB24

0.0

RB90

3.3V

6

RST

SET

11

7

SHDN

GND

10

2

MAX1793\_U

A

GND

17

REGULATOR4\_OUTPUT

12

OUT1

IN1

2

REGULATOR\_INPUT

A

13

OUT2

IN2

3

SUPPLY\_OUTPUT

14

OUT3

IN3

4

330

END OF PHY

/

BEGINNING

10UF

C105

15

11

OUT4

IN4

SET

RST

5

6

RB92

RESET\_OUT

OUT

BLOCK

HIERARCHY

POWER SUPPLY

10

GND

SHDN

7

RESET

OPEN DRAIN

DATE:

DS33X42X82X162EE01A0

TITLE:

17

GND

06/07/2006

1/1(BLOCK)

PAGE:

17/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1% REGULATOR

3.3V

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

power\_supply\_4amp\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

V3\_3

I67

V3\_3

IO

PT1\_TXD&lt;3..0&gt;

D

IO

PT1\_TX\_EN

GND

I68

D

IO

PT1\_TX\_CLK

IO

PT1\_RX\_CLK

IO

PT1\_COL\_DET

IO

PT1\_RX\_ERR

IO

PT1\_RX\_CRS

CONNECTOR (PLUG)

TESTPOINTS

IO

PT1\_RXDV

IO

PT1\_RXD&lt;3..0&gt;

SMT

SFM-125-L2-S-D-LC

NA

I103

JB05

NA\_NOTPOPULATED

SMTTP

NA

JB04

I78

PT1\_RXD&lt;3..0&gt;

0

2

2

1

1

RESET\_B

IO

IO

PT2\_TXD&lt;3..0&gt;

PT2\_TX\_EN

PT1\_RXD&lt;3..0&gt;

0

2

2

1

1

RESET\_B

V1\_8

1

4

4

3

3

C

IO

PT2\_TX\_CLK

IO

PT2\_RX\_CLK

V1\_8

1

4

4

3

3

6

6

5

5

0

PT1\_TXD&lt;3..0&gt;

IO

PT2\_COL\_DET

2

6

6

5

5

0

PT1\_TXD&lt;3..0&gt;

2

8

8

7

7

1

C

8

8

7

7

1

3

10

10

9

9

3

10

10

9

9

PT1\_RX\_CRS

12

12

11

11

2

IO

IO

PT2\_RX\_ERR

IO

PT2\_RXDV

PT2\_RX\_CRS

PT1\_RX\_CRS

12

12

11

11

2

PT1\_RXDV

PT1\_RXDV

V3\_3

14

IO

PT2\_RXD&lt;3..0&gt;

PT1\_RX\_CLK

16

14

13

13

3

V3\_3

14

16

14

13

13

3

16

15

15

PT1\_TX\_EN

16

15

15

PT1\_TX\_EN

PT1\_RX\_CLK

18

18

17

17

PT1\_TX\_CLK

18

18

17

17

PT1\_TX\_CLK

PT1\_COL\_DET

20

20

19

19

PT1\_COL\_DET

20

20

19

19

PT1\_RX\_ERR

22

22

21

21

GMII\_CLKFROM\_MAC

PT1\_RX\_ERR

22

22

21

21

GMII\_CLKFROM\_MAC

24

24

23

23

GMII\_TX\_ER\_

24

24

23

23

GMII\_TX\_ER\_

PHY\_INT

26

26

25

25

GMII\_CLKTOMAC\_BUF

PHY\_INT

26

26

25

25

GMII\_CLKTOMAC\_BUF

SPARE

28

28

27

27

OSC25M

IO

B

SPARE

28

28

27

27

OSC25M

PT2\_RXD&lt;3..0&gt;

0

30

30

29

29

REF\_CLK

B

PT2\_RXD&lt;3..0&gt;

0

30

30

29

29

REF\_CLK

1

32

32

31

31

1

32

32

31

31

34

34

33

33

0

PT2\_TXD&lt;3..0&gt;

34

34

33

33

0

PT2\_TXD&lt;3..0&gt;

2

36

36

35

35

1

2

36

36

35

35

1

3

38

38

37

37

3

38

38

37

37

PT2\_RX\_CRS

40

40

39

39

2

PT2\_RX\_CRS

40

40

39

39

2

PT2\_RXDV

V2\_5

42

42

41

41

3

PT2\_RXDV

V2\_5

42

42

41

41

3

44

44

43

43

PT2\_TX\_EN

44

44

43

43

PT2\_TX\_EN

PT2\_RX\_CLK

46

46

45

45

PT2\_TX\_CLK

PT2\_RX\_CLK

46

46

45

45

PT2\_TX\_CLK

PT2\_COL\_DET

48

48

47

47

MDIO

PT2\_COL\_DET

48

48

47

47

MDIO

PT2\_RX\_ERR

50

50

49

49

MDC

PT2\_RX\_ERR

50

50

49

49

MDC

A

A

PHY

END OF

&amp;

BEGINNING

MOTHERBOARD TO RESOURCE CARD

CONNECTORS FOR LAN

REF\_CLK

BLOCK

HIERARCHY

TESTPOINT

CONNECTOR +

MDC

IO

IO

DATE:

DS33X42X82X162EE01A0

TITLE:

IO

06/07/2006

IO

GMII\_CLKFROM\_MAC

GMII\_TX\_ER\_

MDIO

IO

RESET\_B

IO

1/1(BLOCK)

PAGE:

18/76(TOTAL)

SCULLY

STEVE

ENGINEER:

IO

GMII\_CLKTOMAC\_BUF

SPARE

IO

PHY\_INT

IO

1

2

3

4

5

6

7

8

2008

14:00:23

11

Feb

Mon

PRINTED

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_phy\_imbus\_mb\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

ON &lt;PGNM\_GIGABITPHYMOTHERBRDCONNECTOR&gt;

SCHEMATIC

&lt;TXT\_GIGABITPHYMOTHERBRDCONNECTOR&gt;.

PHYOSC25M

IN

REF\_CLK

IO

MDC

D

MDIO

IO

D

IO

RESET\_B

PHY\_INT

IO

9.76K

RB119

BG\_REF

RESET\_B

IO

IO

GMII\_CLKFROM\_MAC

TX\_ER\_

100

98

123

96

92

90

34

102

33

RES

BG\_REF

TO

9.76K

CLOSE

PLACE

IO

SPARE&lt;4..1&gt;

IO

V1\_8

V2\_5

V1\_8

V3\_3

IO

CLKTOMAC\_TESTPNT

IO

CLKTOMAC

IO

TXD&lt;7..0&gt;

MDC

81

MDC

1V8\_AVDD3

1V8\_AVDD2

1V8\_AVDD1\_&lt;1..5&gt;

2V5\_AVDD&lt;1..2&gt;

CORE\_VDD&lt;1..8&gt;

IO\_VDD&lt;1..12&gt;

VDD\_SEL\_STRAP

BG\_REF

RESET*

TRST*

32

RB125

TDI

31

1

RP39

8

2.0K

IO

TX\_EN

MDIO

80

MDIO

TDO

28

2

7

C

IO

TX\_CLK

V2\_5

8

RPB93

1

MDIA\_P

108

MDIA\_P

PHY\_INT

3

INTERRUPT*

TMS

27

3

30

6

C

IO

RX\_CLK

IO

IO

IO

COL\_DET

IO

RXDV

RX\_CRS

RX\_ERR

V2\_5PHY

TO

50OHM

PHY

RESISTORS

TO

7

5

6

8

50

3

MDIB\_P

114

MDIB\_P

COL

39

COL\_DET\_BUF

RPB98

1

MDIC\_P

120

MDIC\_P

TXD&lt;0&gt;/TX0

76

0

TCK

24

4

5

2

MDIA\_N

109

MDIA\_N

CRS/RGMII\_SEL1

40

RX\_CRS\_BUF

4

MDIB\_N

115

MDIB\_N

TX\_CLK/RGMII\_SEL0

60

TX\_CLK\_BUF

IO

RXD&lt;7..0&gt;

2

7

1

RP32

8

RX\_CLK

3

30

6

RX\_CLK\_BUF

STIPLINE

MAINTAIN

CLOSE

MDI

PLACE

7

2

MDIC\_N

121

MDIC\_N

TXD&lt;1&gt;/TX1

75

1

6

5

50

3

MDID\_P

126

MDID\_P

TXD&lt;2&gt;/TX2

72

2

4

MDID\_N

127

MDID\_N

TXD&lt;3&gt;/TX3

71

3

PHYOSC25M

86

TX\_CLK

4

5

TX\_CLK\_BUF

CLKOUT\_BUF

87

CLK\_IN

CLK\_OUT

U26

TXD&lt;4&gt;

TXD&lt;5&gt;

68

4

67

5

B

CLKTOMAC\_BUF

85

CLK\_TO\_MAC

DP83865\_U

TXD&lt;6&gt;

66

6

CLKTOMAC

1

RP31

8

CLKTOMAC\_BUF

NON\_IEEE\_STRAP

1

NON\_IEEE\_STRAP

TXD&lt;7&gt;

65

7

TXD&lt;7..0&gt;

B

CLKTOMAC\_TESTPNT

2

7

MAN\_MDIX\_STRAP\_\_TX\_TCLK

6

MAN\_MDIX\_STRAP/TX\_TCLK

3

30

6

ACTIVITYLED\_SPEED0

7

ACTIVITY\_LED/SPEED0\_STRAP

CLKOUT

TP01

4

5

CLKOUT\_BUF

LINK10LED\_SPEED1

8

LINK10\_LED/SPEED1\_STRAP

PIN40

PIN39

OUTPUT

COL

TX\_EN/TXEN\_ER

62

TX\_EN

PIN41

PIN44

RXER

CRS

GTX\_CLK/TCK

79

GMII\_CLKFROM\_MAC

COL\_DET

1

RP38

8

COL\_DET\_BUF

LINK100LED\_DUPLEX

9

LINK100\_LED/DUPLEX\_STRAP

RX\_CRS

2

7

RX\_CRS\_BUF

LINK1000LED\_ANEN

10

LINK1000\_LED/AN\_EN\_STRAP

PIN57

[PIN56:PIN45]

RXDV

TX\_ER

61

TX\_ER\_

RX\_ERR

3

30

6

RX\_ERR\_BUF

A0\_DUPLEX

13

DUPLEX\_LED/PHYADDR&lt;0&gt;\_STRAP

PIN60

PIN85

PIN87

TXCLK

RXCLK

RXD[0:7]

RX\_CLK

57

RX\_CLK\_BUF

CLKTOMAC

CLKOUT

RXD&lt;0&gt;/RX0

56

1

RP34

8

0

RXD&lt;1&gt;/RX1

55

2

7

1

RXDV

4

5

RXDV\_BUF

8

RP40

1

14

PHYADDR&lt;1&gt;\_STRAP

7

2

17

PHYADDR&lt;2&gt;\_STRAP

PIN62

PIN61

INPUT

TXERR

RXD&lt;2&gt;/RX2

52

3

30

6

2

6

1K

3

18

PHYADDR&lt;3&gt;\_STRAP

5

4

95

PHYADDR&lt;4&gt;\_STRAP

PIN79

PIN86

PIN81

CLKIN

[PIN76:PIN65]

MDC

GTXCLK

TXEN

RXD&lt;3&gt;/RX3

51

4

5

3

TXD[0:7]

RXD&lt;4&gt;

50

1

RP36

8

4

RXD&lt;5&gt;

47

2

7

5

A

MULTI\_EN\_STRAP\_\_TX\_TRIGGER

94

MULTI\_EN\_STRAP/TX\_TRIGGER

RXD&lt;6&gt;

46

3

30

6

6

MDIX\_EN\_STRAP

89

MDIX\_EN\_STRAP

RXD&lt;7&gt;

45

4

5

7

RXD&lt;7..0&gt;

A

MAC\_CLK\_EN\_STRAP\_\_TX\_SYN\_CLK

88

MAC\_CLK\_EN\_STRAP/TX\_SYN\_CLK

RX\_ER/RXDV\_ER

41

RX\_ERR\_BUF

VSS&lt;1..35&gt;

RX\_DV/RCK

44

RXDV\_BUF

BLOCK

HIERARCHY

PHY

GIGABIT

OF

BEGINNING

DATE:

DS33X42X82X162EE01A0

TITLE:

19/76(TOTAL)

1/2(BLOCK)

PAGE:

SCULLY

STEVE

ENGINEER:

V3\_3

DS41

GREEN

2

2.0K

A0\_DUPLEX

5

4

RB126

1

RB124

330

128

8

RPB90

1

V3\_3

7

2

TX\_ER\_

V3\_3

06/07/2006

6

1K

3

GND

1

2

3

4

5

6

7

8

2008

13:39:44

11

Feb

Mon

PRINTED

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_phy\_dp83865bvh\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

ON &lt;PGNM\_GIGABITPHYMOTHERBRDCONNECTOR&gt;

SCHEMATIC

&lt;TXT\_GIGABITPHYMOTHERBRDCONNECTOR&gt;.

V2\_5

FOR DECOUPLE

MX.+-

OF

CAPS

V3\_3

3

JMP\_3

8

DS46

RPB106

1

2.2K

2

JP23

D

D

4.7UF

CB352

4.7UF

CB399

.01UF

CB381

DEFAULT\_CAPACITOR\_1PF\_2\_1

.01UF

CB448

DEFAULT\_CAPACITOR\_1PF\_2\_1

.01UF

CB402

DEFAULT\_CAPACITOR\_1PF\_2\_1

.01UF

CB359

DEFAULT\_CAPACITOR\_1PF\_2\_1

V3\_3

GREEN

DS42

GREEN

1

2

1

2

1

L1000OB

3

J2

NON\_IEEE\_STRAP

RB129

2.0K

2

JP25

V3\_3

JMP\_3

3

3

1

2

JMP\_3

JP16

3

7

DS47

RPB106

2

2.2K

2

JP24

JMP\_3

CMR CHOKES

TD0+

1

MDIA\_P

J1

X4

750

X4

UF

0.01

1

JMP\_3

DS43

TD0-

2

MDIA\_N

2

JP17

1

GREEN

GREEN

2

1

2

1

L100OB

MX0+

J2

MX0-

MAN\_MDIX\_STRAP\_\_TX\_TCLK

8

RPB88

1

1

3

JMP\_3

C

TD1+

3

MDIB\_P

MULTI\_EN\_STRAP\_\_TX\_TRIGGER

7

2

2

JP18

V3\_3

C

J3

MX1+

MDIX\_EN\_STRAP

6

2.2K

3

1

3

JMP\_3

3

JMP\_3

TD1-

6

MDIB\_N

MAC\_CLK\_EN\_STRAP\_\_TX\_SYN\_CLK

5

4

2

J6

MX1- TD2+

4

MDIC\_P

1

JP19

6

DS45

RPB106

3

2.2K

2

JP27

DS48

GREEN

GREEN

1

J4

MX2+

2

2

1

1

L10OB

TD2-

5

MDIC\_N

J5

MX2-

LINK1000LED\_ANEN

8

RPB102

1

TD3+

7

MDID\_P

LINK100LED\_DUPLEX

7

2

V3\_3

J7

MX3+

LINK10LED\_SPEED1

6

330

3

3

JMP\_3

TD3-

8

MDID\_N

ACTIVITYLED\_SPEED0

5

4

5

DS49

RPB106

4

2.2K

2

JP26

DS44

2KV

1000PF,

VCC

V2\_5

9

1

GREEN

GREEN

2

1

B

B

J8

MX3-

2

1

LACTOB

11

12

SH1

10

SH2

GND

SAME RPACK

THE

USE

DO NOT FOLLOW DATASHEET

RES

HERE

2.2K

CHECK THAT

OPTIONS

STRAP

CONN\_HFJ11\_1G02E\_U

V3\_3

8

RPB89

1

RESET\_B

V3\_3

7

2

MDIO

6

10K

3

V2\_5

5

4

PHY\_INT

.01UF

?

.01UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

A

A

.01UF

?

.1UF

?

.1UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

V1\_8

BLOCK

HIERARCHY

PHY

GIGABIT

END OF

.01UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

.1UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

4.7UF

?

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

2/2(BLOCK)

PAGE:

20/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

2008

13:39:17

11

Feb

Mon

PRINTED

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_phy\_dp83865bvh\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

V3\_3

IN

OUT

IN

IN

IN

44.736MHZ\_3.3V

V3\_3

D

T3MCLK

JTRST

JTDO

JTDI

JTMS

JTCLK

IN

WR

IN

IN

RD

CS

V3\_3

OSC

YB08

D

D6

G2

H1

G3

E3

F4

C5

A7

D10

K10

K4

D1

B1

E5

D5

C4

B3

A5

C2

B2

A1

G4

8

VCC

1

1

NC

CLKO

REFCLK

AVDDC

AVDDJ

AVDDT

AVDDR

VDD6

VDD5

VDD4

VDD3

VDD2

VDD1

JTRST*

JTDO

JTDI

JTMS

JTCLK

WR*/RW

RD*/DS*

CS*

ALE

T3MCLK

2

RB102

5

1

OUT

GND

4

51

OHM 2P

75

OUT

TE3\_TCLKI

B7

TLCLK

J44

S

1

7

T03

26

TE3\_TXP

D9

TNEG

A&lt;1&gt;

J2

1

E9

TPOS/TDAT

A&lt;0&gt;/BSWAP

K5

0

G

TREF1

332

RB105

E1

E2

TXP1

A&lt;2&gt;

K2

2

TXP2

A&lt;3&gt;

H3

3

2

8

25

TE3\_TXN

F1

TXN1

A&lt;4&gt;

J3

4

C

51

RB94

2:1

OUT

TE3\_RCLKI

A8

RLCLK

A&lt;6&gt;

H4

F2

TXN2

A&lt;5&gt;

K3

5

6

ADDR&lt;10..0&gt;

C

IN

OHM 2P

75

F10

RPOS/RDAT

A&lt;7&gt;

J4

7

J45

S

1

5

T03

28

TE3\_RXP

A4

RXP

F9

RNEG/RLCV

A&lt;8&gt;

H5

8

G

RREF1

332

RB103

A3

RXN

U20

D&lt;0&gt;/SPI\_MISO

J5

0

DAT&lt;7..0&gt;

6

27

TE3\_RXN

C7

E10

TOH

DS3170\_BGA\_U

D&lt;1&gt;/SPI\_MOSI

D&lt;2&gt;/SPI\_SCLK

K9

1

IO

J6

2

TOHEN

D7

TOHCLK

D&lt;3&gt;

H6

3

G9

TOHSOF

D&lt;4&gt;

K7

4

B6

ROH

D&lt;5&gt;/SPI\_SWAP

J7

5

B

C9

ROHCLK

D&lt;6&gt;/SPI\_CPHA

H7

6

F8

ROHSOF

D&lt;7&gt;/SPI\_CPOL

K8

7

B

D&lt;8&gt;

J8

8

RPB82

1

2

51

RB93

2:1

C10

TCLKI

D&lt;9&gt;

G6

7

2

A9

TSOFI

D&lt;10&gt;

J9

6

1K

3

IN

TE3\_TSER

B10

TSER

D&lt;11&gt;

5

J10

4

IN

TE3\_TGCLK

8

RPB84

1

B9

TCLKO/TGCLK

D&lt;12&gt;

H8

8

RPB83

1

OUT

TE3\_TSOFO

7

2

C8

TSOFO/TDEN

D&lt;13&gt;

H9

7

2

OUT

TE3\_RSER

6

30

3

C6

RSER

D&lt;14&gt;

6

H10

1K

3

IN

TE3\_RGCLK

5

4

A6

RCLKO/RGCLK

D&lt;15&gt;

G8

5

4

RB112

B8

RSOFO/RDEN

OUT

TE3\_RSOFO

30

A

RST*

HIZ*

TEST*

GPIO&lt;8&gt;

GPIO&lt;7&gt;

GPIO&lt;6&gt;

GPIO&lt;5&gt;

GPIO&lt;4&gt;

GPIO&lt;3&gt;

GPIO&lt;2&gt;

GPIO&lt;1&gt;

AVSSC

AVSSJ

AVSST

AVSSR

VSS6

VSS5

VSS4

VSS3

VSS2

VSS1

SPI

WIDTH

MODE

INT*

RDY*

A

RED

2

WIDTH

MODE

T3\_INT

V3\_3

WAN BLOCK

TE3

END DS33X11

&amp;

BEGINNING

RESET\_B

E6

B4

F5

D4

D3

G5

F6

G7

F7

E7

E8

G1

D2

E4

B5

DS36

A2

A10

G10

K6

K1

C1

C3

H2

F3

D8

J1

8

RPB81

1

1

TRANSFORMERS AND CONNECTORS)

SCT,

(DS3170

IN

7

2

OUT

DATE:

DS33X42X82X162EE01A0

TITLE:

V3\_3

6

330

3

06/07/2006

5

4

1/1(BLOCK)

PAGE:

21/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_te3wan\_dn.

NAME:

BLOCK

1

2

3

4

5

6

7

8

OUT

RSER521

8

RPB87

1

PB\_RSER521

IN

IN

IN

IN

D

OUT

RSYNC521

7

2

PB\_RSYNC521

OUT

RCHCLK521

5

4

PB\_RCHCLK521

D

OUT

TSYNC521

6

30

3

PB\_TSYNC521

OUT

TCHCLK521

RB113

PB\_TCHCLK521

V3\_3

REFCLKIO521

IN

RESET521

MCLK521

BTS521

INT521

SPISEL521

WR\_DUT

RD\_DUT

CS\_X3

30

IN

TSER521

21

40

9

5

42

38

39

2

37

1

36

35

34

DVDD

ACVDD

ARVDD

ATVDD

REFCLKIO

RESET*

MCLK

BTS

INT*

SPI\_SEL

WR/RW*

RD/DS*

CS*

TTIP

6

TTIP

RTIP

10

RTIP

DS38

V3\_3

RRING

11

RRING

TRING

7

TRING

8

RPB86

1

BTS521

PB\_RSER521

57

RSER

TXENABLE

13

TXENABLE521

C

7

2

TXENABLE521

RCLK521

56

RCLK

TSER

64

TSER521

C

2

6

1

330

3

AL\_RSIGF\_FLOS521

RSYSCLK521

55

RSYSCLK

TCLK

63

TCLK521

RB120

REFCLKIO521

DS37

5

4

RLF\_LTC521

PB\_RSYNC521

54

RSYNC

TSYSCLK

62

30

TSYSCLK521

RM\_RFSYNC521

53

RM/RFSYNC

TSYNC

61

PB\_TSYNC521

8

RPB85

1

SCANMO521

RSIG521

52

RSIG

U21

TSSYNCIO

60

TSSYNCIO521

7

2

SCANEN521

AL\_RSIGF\_FLOS521

51

6

1K

3

SPISEL521

RLF\_LTC521

50

AL/RSIGF/FLOS

RLF/LTC

DS26521\_U

TSIG

TCHBLK/CLK

59

TSIG521

58

PB\_TCHCLK521

5

4

PB\_RCHCLK521

49

RCHBLK/CLK

BPCLK521

48

BPCLK

A&lt;0&gt;

25

0

A&lt;1&gt;

24

1

J53

0

33

D&lt;0&gt;/SPI\_MISO

A&lt;2&gt;

23

1

32

D&lt;1&gt;/SPI\_MOSI

A&lt;3&gt;

20

B

REFCLKIO521

2

2

1

1

TCLK521

2

31

D&lt;2&gt;/SPI\_CLK

A&lt;4&gt;

19

4

4

3

3

TSYSCLK521

3

30

D&lt;3&gt;

A&lt;5&gt;

18

2

4

3

5

A\_DUT&lt;12..0&gt;

B

TSIG521

6

6

5

5

RSIG521

10

10

9

9

RM\_RFSYNC521

8

8

7

7

RSYSCLK521

TSSYNCIO521

TSER521

D\_DUT&lt;7..0&gt;

4

6

5

29

D&lt;4&gt;

A&lt;6&gt;

17

6

28

D&lt;5&gt;/SPI\_SWAP

A&lt;7&gt;

16

7

27

D&lt;6&gt;/SPI\_CPHA

A&lt;8&gt;

15

8

7

26

D&lt;7&gt;/SPI\_CPOL

A&lt;12&gt;

14

12

IN

CONN\_10P

IO

DVSS

ACVSS

ARVSS

ATVSS

SCAN\_ENABLE

SCAN\_MODE

JTDO

JTDI

JTCLK

JTMS

JTRST

22

41

12

8

4

SCANEN521

3

SCANMO521

43

JTDO

44

45

46

47

JTDI

JTCLK

JTMS

JTRST

A

A

OUT

IN

IN

IN

IN

BLOCK

HIERARCHY

DS26521DK

OF

BEGINNING

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

1/2(BLOCK)

PAGE:

22/76(TOTAL)

SCULLY

STEVE

ENGINEER:

FOR ADDR/DATA/CTRL

PROCESSOR BLOCK

MICRO

THE

AND TESTPOINTS

IN

ARE

INT\_LED

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_ds26521dk01a0dutdn\_.

NAME:

BLOCK

1

2

3

4

5

6

7

8

D

D

C

J47

9

TB05

4

TTIP

C

H

8

8

5

560PF

C116

7

G

6

TRING

F

6

7

1:2

5

E

D

4

3

C

B

2

12

TB05

1

RTIP

1

A

B

2.048MHZ\_3.3V

CONN\_RJ48

11

2

B

YB13

V3\_3

OSC

3

RRING

8

VCC

1

1

10

1:1

1

1

3

JMP\_3

5

OUT

GND

4

R37

61.9

R38

61.9

MCLK521

RB123

30

2

MCLK521PREBUF

JP21

2

2

1

1

1.544MHZ\_3.3V

V3\_3

YB12

OSC

.1UF

C121

A

8

VCC

1

1

2

A

5

OUT

GND

4

BLOCK

HIERARCHY

DS26521DK

END OF

DATE:

DS33X42X82X162EE01A0

TITLE:

06/07/2006

2/2(BLOCK)

PAGE:

23/76(TOTAL)

SCULLY

STEVE

ENGINEER:

1

2

3

4

5

6

7

8

\_ds33x11dk\_dn\

BLOCK:

PARENT

\_ds26521dk01a0dutdn\_.

NAME:

BLOCK