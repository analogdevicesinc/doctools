<!-- lastmod 2022-08-02 -->
<!-- image -->

## General Description

The  DS33M30  demo  kit  (DK)  is  an  easy-to-use evaluation  board  for  the  DS33M30  Ethernet-overSONET/SDH devices. Maxim's ChipView software is provided  with  the  demo  kit,  giving  point-and-click access  to  configuration  and  status  registers  from  a Windows ® -based\_PC. On-board LEDs indicate receive loss-of-signal, queue overflow, Ethernet link, Tx/Rx, and interrupt status.

Windows is a registered trademark of Microsoft Corp.

## Demo Kit Contents

DS33M30DK Board CD Including: ChipView Software DS33M30 Definition Files DS33M30DK Data Sheet

DS33M30 Data Sheet DS33M30 Demo Kit

<!-- image -->

## Features

- ♦ Demonstrates Key Functions of DS33M30 Ethernet Transport Chipset
- ♦ Includes Ethernet PHY Supporting Gigabit Mode
- ♦ Includes Optical SFP Module for SONET/SDH Interface
- ♦ Network Connectors, Transformers, and Termination Ease Connectivity
- ♦ Careful Layout Provides Signal Integrity
- ♦ On-Board Processor and ChipView Software Provide Point-and-Click Access to the DS33M30 Register Set
- ♦ All System Side and Overhead Pins are Easily Accessible for External Data Source/Sink
- ♦ Easy-to-Read Silkscreen Labels Identify the Signals Associated with All Connectors, Jumpers, and LEDs

## Ordering Information

| PART | TYPE |
| - | - |
| DS33M30DK | Demo Kit for DS33M30 |

<!-- image -->

1

| _________________________________________________________________________________________________ DS33M30DK | _________________________________________________________________________________________________ DS33M30DK | _________________________________________________________________________________________________ DS33M30DK | _________________________________________________________________________________________________ DS33M30DK | _________________________________________________________________________________________________ DS33M30DK |
| - | - | - | - | - |
| Table of Contents | Table of Contents | Table of Contents | Table of Contents | Table of Contents |
| 1. | BOARD FLOORPLAN.....................................................................................................................3 | BOARD FLOORPLAN.....................................................................................................................3 | BOARD FLOORPLAN.....................................................................................................................3 | BOARD FLOORPLAN.....................................................................................................................3 |
| 2. | PCB ERRATA..................................................................................................................................3 | PCB ERRATA..................................................................................................................................3 | PCB ERRATA..................................................................................................................................3 | PCB ERRATA..................................................................................................................................3 |
| 3. | FILE LOCATIONS............................................................................................................................4 | FILE LOCATIONS............................................................................................................................4 | FILE LOCATIONS............................................................................................................................4 | FILE LOCATIONS............................................................................................................................4 |
| 4. | BASIC OPERATION........................................................................................................................4 | BASIC OPERATION........................................................................................................................4 | BASIC OPERATION........................................................................................................................4 | BASIC OPERATION........................................................................................................................4 |
| 4.1 | POWERING UP THE DEMO KIT..........................................................................................................4 | POWERING UP THE DEMO KIT..........................................................................................................4 | POWERING UP THE DEMO KIT..........................................................................................................4 | POWERING UP THE DEMO KIT..........................................................................................................4 |
| 4.1.1 General .................................................................................................................................................. 4 | 4.1.1 General .................................................................................................................................................. 4 | 4.1.1 General .................................................................................................................................................. 4 | 4.1.1 General .................................................................................................................................................. 4 | 4.1.1 General .................................................................................................................................................. 4 |
| 4.2 BASIC DS33M30 I NITIALIZATION......................................................................................................4 | 4.2 BASIC DS33M30 I NITIALIZATION......................................................................................................4 | 4.2 BASIC DS33M30 I NITIALIZATION......................................................................................................4 | 4.2 BASIC DS33M30 I NITIALIZATION......................................................................................................4 | 4.2 BASIC DS33M30 I NITIALIZATION......................................................................................................4 |
| 4.2.1 Additional Configuration for DS33M30................................................................................................... 5 | 4.2.1 Additional Configuration for DS33M30................................................................................................... 5 | 4.2.1 Additional Configuration for DS33M30................................................................................................... 5 | 4.2.1 Additional Configuration for DS33M30................................................................................................... 5 | 4.2.1 Additional Configuration for DS33M30................................................................................................... 5 |
| 4.3 MONITOR AND CAPTURE ETHERNET TRAFFIC ...................................................................................5 | 4.3 MONITOR AND CAPTURE ETHERNET TRAFFIC ...................................................................................5 | 4.3 MONITOR AND CAPTURE ETHERNET TRAFFIC ...................................................................................5 | 4.3 MONITOR AND CAPTURE ETHERNET TRAFFIC ...................................................................................5 | 4.3 MONITOR AND CAPTURE ETHERNET TRAFFIC ...................................................................................5 |
| 5. | JUMPERS AND CONNECTORS.....................................................................................................5 | JUMPERS AND CONNECTORS.....................................................................................................5 | JUMPERS AND CONNECTORS.....................................................................................................5 | JUMPERS AND CONNECTORS.....................................................................................................5 |
| 6. | LINE-SIDE CONNECTIONS ............................................................................................................7 | LINE-SIDE CONNECTIONS ............................................................................................................7 | LINE-SIDE CONNECTIONS ............................................................................................................7 | LINE-SIDE CONNECTIONS ............................................................................................................7 |
| 7. | MICROCONTROLLER.....................................................................................................................7 | MICROCONTROLLER.....................................................................................................................7 | MICROCONTROLLER.....................................................................................................................7 | MICROCONTROLLER.....................................................................................................................7 |
| 8. | POWER-SUPPLY CONNECTORS..................................................................................................7 | POWER-SUPPLY CONNECTORS..................................................................................................7 | POWER-SUPPLY CONNECTORS..................................................................................................7 | POWER-SUPPLY CONNECTORS..................................................................................................7 |
| 9. | CONNECTING TO A COMPUTER ..................................................................................................7 | CONNECTING TO A COMPUTER ..................................................................................................7 | CONNECTING TO A COMPUTER ..................................................................................................7 | CONNECTING TO A COMPUTER ..................................................................................................7 |
| 10. | INSTALLING AND RUNNING THE SOFTWARE............................................................................8 | INSTALLING AND RUNNING THE SOFTWARE............................................................................8 | INSTALLING AND RUNNING THE SOFTWARE............................................................................8 | INSTALLING AND RUNNING THE SOFTWARE............................................................................8 |
| 11. | ADDRESS MAP...............................................................................................................................9 | ADDRESS MAP...............................................................................................................................9 | ADDRESS MAP...............................................................................................................................9 | ADDRESS MAP...............................................................................................................................9 |
| 12. | ADDITIONAL INFORMATION/RESOURCES..................................................................................9 | ADDITIONAL INFORMATION/RESOURCES..................................................................................9 | ADDITIONAL INFORMATION/RESOURCES..................................................................................9 | ADDITIONAL INFORMATION/RESOURCES..................................................................................9 |
| 12.1 | DS33M30 I NFORMATION..............................................................................................................9 | DS33M30 I NFORMATION..............................................................................................................9 | DS33M30 I NFORMATION..............................................................................................................9 | DS33M30 I NFORMATION..............................................................................................................9 |
| 12.3 TECHNICAL SUPPORT...................................................................................................................9 13. COMPONENT LIST........................................................................................................................10 | 12.3 TECHNICAL SUPPORT...................................................................................................................9 13. COMPONENT LIST........................................................................................................................10 | 12.3 TECHNICAL SUPPORT...................................................................................................................9 13. COMPONENT LIST........................................................................................................................10 | 12.3 TECHNICAL SUPPORT...................................................................................................................9 13. COMPONENT LIST........................................................................................................................10 | 12.3 TECHNICAL SUPPORT...................................................................................................................9 13. COMPONENT LIST........................................................................................................................10 |
| 14. SCHEMATICS................................................................................................................................14 | 14. SCHEMATICS................................................................................................................................14 | 14. SCHEMATICS................................................................................................................................14 | 14. SCHEMATICS................................................................................................................................14 | 14. SCHEMATICS................................................................................................................................14 |
| Figure 1-1. DS33M30DK Board Floorplan................................................................................................................... 3 Figure 14-1. DS33M30 PCB Layout and Schematic Hierarchy Block Page Listing.................................................. 14 | Figure 1-1. DS33M30DK Board Floorplan................................................................................................................... 3 Figure 14-1. DS33M30 PCB Layout and Schematic Hierarchy Block Page Listing.................................................. 14 | Figure 1-1. DS33M30DK Board Floorplan................................................................................................................... 3 Figure 14-1. DS33M30 PCB Layout and Schematic Hierarchy Block Page Listing.................................................. 14 | Figure 1-1. DS33M30DK Board Floorplan................................................................................................................... 3 Figure 14-1. DS33M30 PCB Layout and Schematic Hierarchy Block Page Listing.................................................. 14 | Figure 1-1. DS33M30DK Board Floorplan................................................................................................................... 3 Figure 14-1. DS33M30 PCB Layout and Schematic Hierarchy Block Page Listing.................................................. 14 |
| List of Tables and Configuration Files .............................................................................................................. 4 | List of Tables and Configuration Files .............................................................................................................. 4 | List of Tables and Configuration Files .............................................................................................................. 4 | List of Tables and Configuration Files .............................................................................................................. 4 | List of Tables and Configuration Files .............................................................................................................. 4 |
| 3-1. Definition 5-1. Jumpers and Connectors ........................................................................................................................... 5 | 3-1. Definition 5-1. Jumpers and Connectors ........................................................................................................................... 5 | 3-1. Definition 5-1. Jumpers and Connectors ........................................................................................................................... 5 | 3-1. Definition 5-1. Jumpers and Connectors ........................................................................................................................... 5 | 3-1. Definition 5-1. Jumpers and Connectors ........................................................................................................................... 5 |
| Table | Table | Table | Table | Table |
| Table Table 11-1. Address Map ............................................................................................................................................ 9 | Table Table 11-1. Address Map ............................................................................................................................................ 9 | Table Table 11-1. Address Map ............................................................................................................................................ 9 | Table Table 11-1. Address Map ............................................................................................................................................ 9 | Table Table 11-1. Address Map ............................................................................................................................................ 9 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 1. Board Floorplan

Figure 1-1. DS33M30DK Board Floorplan

<!-- image -->

## 2. PCB Errata

DS33M30DK02A0 errata:

- ♦ Silkscreen for JP08 should designate the jumper function as Mac clock enable. Instead it designates the function as MDIX enable
- ♦ Silkscreen for JP09 should designate the jumper function as MDIX enable. Instead it designates the function as Mac clock enable.
- ♦ SRAM devices U06 and UB09 have been reworked to connect pin 1 and pin 2. On the PCB this appears as a solder bridge between pin 1 and pin 2. This has been done to allow either a 128K*8 or a 512k*8 SDRAM to be installed and used as a 128K*8 device.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 3. File Locations

This demo kit relies upon several supporting files, which are provided on the CD and are available as a zip file from the Maxim website www.maxim-ic.com/DS33M30DK. All locations are given relative to the directory in the CD/zip file called '\_def\_ini\_DS33M30'.

Table 3-1. Definition and Configuration Files

| FILE NAME | FILE USAGE |
| - | - |
| . \ _DS33M_GlobalSonet.def | Top level definition file to select in ChipView's register mode. This file will autoload the remaining definition files for the DS33M30 when parallel mode is used. |
| .\ds33M_BufferMan.def .\ds33M_EncapDecap.def .\ds33M_GlobalEth.def .\ds33M_group.def .\ds33M_LanSubscriber.def .\DS33M_serial_1234.def | DS33M30 dependent files. These are called by _DS33M_GlobalSonet.def file, which is listed above. |
| .\m30_rx_tx_simulation 19mhz.mfg .\m30_STS3c_bert_LoopTime.mfg .\m30_STS3c_SONET_Loopback.mfg .\_m30_STS3c_Ethernet_Loopback.mfg .\_m30_STS3c_GFPNull_NoScramble.mfg | Files for manually configuring the DS33M30. |

## 4. Basic Operation

Note: In the following sections, software-related items are identified by bolding. Text in bold refers to items directly from the EV kit software. Text in bold and underlined refers to items from the Windows operating system.

## 4.1 Powering Up the Demo Kit

- Connect PCB power jack to the wall adapter.
- Verify that the jumpers are configured as described in Table 5-1.
- Connect RS-232 serial cable, or USB cable between the host PC and demo kit.

## 4.1.1  General

- Upon power-up the power LEDs (DS13, DS12, DS14 green) will be lit.
- PHY LINK LED should be lit if an Ethernet cable is connected. Note that there are three link LEDs, as the DS33M30 is a Gigabit mode device. The L1000 LED should be litl the L100 and L10 LEDs should not be lit.

Following are several basic system initializations.

## 4.2 Basic DS33M30 Initialization

This section covers two basic methods for configuring the DS33M30.

1. Device Driver-Based Configuration: (Note: The DS33M3001A0 board revision does not come loaded with device drivers.) If the pins J20.1+J20.2 are jumpered, the device driver autoconfigures the DS33M30 upon power-up. This enables traffic to pass from the Ethernet port to the serial port. Consult the device driver documentation  for  further  details.  To  load  the  GUI  interface  for  the  device  drivers,  go  to  the  ChipView register mode Tools menu and select Tools → Plugins → DS33M30/M33 Device Driver Demo .
2. Register-Based Configuration: EoS VC3 with two ports assigned to VCG1.
- a. Remove jumper J20.1+J20.2 to disable device drivers and reset the board.
- b. Launch ChipView.exe and select Register View .

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

- c. When prompted for a definition file, pick the file named \_DS33M30\_GlobalMicroport.def . Several additional definition files will load.
- d. Go to the File menu and select File → Memory Config File → Load .MFG file .  When prompted, select the file named \_m30\_STS3c\_GFPNull\_NoScramble.mfg .

## 4.2.1 Additional Configuration for DS33M30

- Using either a patch or crossover cable, connect the Ethernet connector to an ordinary PC or network test equipment. This should cause the link LED to turn on.
- Place a loopback connector at the SONET network side; the optical LOS LEDs should go out.
- At  this  point  any  packets  sent  to  the  DS33M30  are  echoed  back.  Incoming  packets  (i.e.,  ping)  should cause the Activity LED to blink.
- Note that ChipView.exe display settings can be changed using the Options → Settings menu.

## 4.3 Monitor and Capture Ethernet Traffic

- Although ping is mentioned, it is not the recommended frame source for testing. The ping command goes through the computer's TCPIP stack and sometimes is not sent out the PC's network connector (i.e., if the PC's  ARP  cache  is  out  of  date).  Additionally,  ping  requires  two  PCs,  as  a  Windows  PC  with  only  one adapter cannot ping itself (i.e., a local ping gets sent to 'local host' instead of out the connector). With that said, ping is still a valuable test once the prototyping stage is complete.
- Generation and capture of arbitrary (raw) packets can be accomplished using CommView . A full-featured demo is available at www.tamos.com/products/commview.
- Wireshark (formerly Ethereal) is a free packet capture utility. Download is available at www.wireshark.org.
- Adding additional Ethernet ports to a PC is rather simple when a USB-to-Ethernet adapter is used. This allows  for  end-to-end  testing  using  a  single  PC.  When  using  two  adapters,  the  PC  has  a  different  IP address  for  each  adapter.  Test  equipment  allows  selection  of  either  adapter.  Operating  system-based network traffic is sent out the default adapter, which usually is the adapter that has recently had connection to a live network.

## 5. Jumpers and Connectors

Jumpers and connectors are listed in Table 5-1. They are listed in order of appearance on the PCB from left to right, top to bottom (as viewed with SONET connector on the left side of the board).

Table 5-1. Jumpers and Connectors

| SILKSCREEN REFERENCE | FUNCTION | BASIC SETTING | SCHEMATIC PAGE | DESCRIPTION |
| - | - | - | - | - |
| J03 | Ethernet Connection | Connected | 14 | Connect to Gigabit Ethernet source. |
| JP06 + JP03 | Bias PHY Speed1 + Speed0 | Jumper P2+3(high) P2+1 (low) | 14 | If auto negotiation is enabled this setting advertises capability for 1000 speeds. If auto negotiation is disabled then this setting forces 1000Mb mode. |
| JP04 | Bias PHY ANEN | Jumper P2+3 (high) | 14 | Jumper P2+3 to enable auto negotiation. |
| JP05 | Bias PHY Duplex | Jumper P2+3 (high) | 14 | Jumper P2+3 to enable full duplex, Jumper P1.2 to force half duplex. |
| JP09 | Bias PHY MdixEn | Jumper P2+1 (high) | 14 | P2+3 disables pair swap mode, P2+1 enables pair swap mode. |
| JP08 | Bias PHY MacClkEn | Jumper P2+3 (low) | 14 | P2+3 PHY clock to mac output is disabled, P1+2 PHY clock to mac output is enabled. Mac clock only needs to be enabled in Gigabit mode. |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

| SILKSCREEN REFERENCE | FUNCTION | BASIC SETTING | SCHEMATIC PAGE | DESCRIPTION |
| - | - | - | - | - |
| DS05 | LED activity | -- | 14 | Flashes for PHY Tx-Rx activity. |
| DS06 DS07 DS09 | LED link speed | DS06 shold be lit (when linked) | 14 | LED to indicate link speed: 1000, 100, or 10Mbps. Only DS06 should be lit since the DS33M30 is GMII only. |
| J04 | PHY test points | -- | 12 | PHY test points. The connector pinout is compatible with existing PHY cards, but cannot be used with U04 on the board. |
| JP13 JP14 | Runtime options | NA | 11 | Currently the device drivers do not fit in flash, and are not loaded to the DK. |
| DS11 | Status | - | 11 | LED kit status, not lit. |
| J03 | USB | - | 11 | USB interface. See folder marked USBdrivers_CP210x for drivers. |
| J04 | RS232 DB9 connector | - | 11 | RS-232 DB-9 connector, operates in ASCII mode at 57.6K,8,N,1. |
| JP18 JP19 | Comm Port | Jumper P1+2 P1+2 | 11 | Jumper pins 1+2 to select the RS232 transceiver. Jumper pins 2+3 to select the USB to serial converter. |
| SW01 | Reset | - | 7 | System Reset button. |
| J06 | SPI | All jumpered | 6 | SPI™ bias and data pins. Control by external processor is possible after removing CS, MISO, MOSI, and SCK |
| JP15 | HIZ | Jumper P2+3 | 6 | Dut three-state control. |
| J07 | Software Debug | - | 11 | ONcE EBDI. |
| JP07 | Clock select | Jumper P2+1 | 4 | Clock selection for PHY and Ethernet side of DS33M30. |
| JP02 | Clock select | Jumper P1+2 | 4 | Clad clock selection, Jumper P1+2 to drive with 19.44MHz. Jumper P2+3 to drive with 77.76MHz clock. |
| DS08 | DS33M30 Int | - | 9 | LED, lit when DS33M30 Interrupt is asserted. |
| J01 | SFP test points | Jumper P9+10 |  | Test points for SFP module. |
| DS01 | SFP MOD0 | - | 2 | Lit when a SFP module is installed. |
| DS03 | SFP TXDISABLE | - | 2 | Lit when Tx is enabled. |
| DS02 | SFP LOS | - | 2 | Lit when fiber optic cable is removed. |
| J02 JP01 | SFP LOS/M33 LOS | Jumper | 2 | Jumper J02 to connect SFP LOS to DS33M30 LOS. If J02 is removed, then JP01 can be used to pull DS33M30 LOS high or low. |
| U01 | SFP | Installed | 2 | SFP module. |
| J05 | JTAG | - | 6 | DS33M30 JTAG. |

SPI is a trademark of Motorola, Inc.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 6. Line-Side Connections

The DS33M30DK has one optical port and one Ethernet port.

## 7. Microcontroller

The microcontroller has factory-installed firmware in on-chip nonvolatile memory. This firmware translates memory access requests from the RS-232 serial port into register accesses on the DS33M30 and the FPGAs.

## 8. Power-Supply Connectors

Connect a 5.0V wall adapter to the PCB power jack. LED DS1 provides indications that a 5.0V supply is connected properly.  The  board  power  supplies  (3.3V,  2.5V,  and  1.8V)  are  regulated  to  supply  proper  voltages  to  various circuits on the board.

## 9. Connecting to a Computer

Both USB and serial modes are supported.

To  connect  through  a  RS-232  serial  port,  set  jumpers  JP25  and  JP26  jumpers  to  pins  1+2,  identified  in  the silkscreen  as  RS232,PROCESSOR.  Connect  a  standard  DB-9  serial  cable  between  the  serial  port  on  the DS33M30DK and an available serial port on the host computer. The host computer must be a Windows-based PC. Be sure the cable is a standard straight-through cable rather than a null-modem cable. Null-modem cables prevent proper operation.

To connect through USB, set jumpers JP25 and JP26 jumpers to pins 3+2, identified in the silkscreen as USB, PROCESSOR. Connect a USB cable between the DS33M30DK USB connector and the PC. The host computer must be a Windows-based PC, which should automatically recognize the device as a virtual com port and assign the device drivers. If drivers are not automatically assigned, direct the New Hardware wizard to the driver files on the CD in the folder marked USBdrivers\_CP210x .

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 10. Installing and Running the Software

ChipView  is  a  general-purpose  program  that  supports  a  number  of  Maxim  demo  kits.  To  install  the  ChipView software, run Chipview.msi from the disk included in the DS33M30DK box or from the zip file downloadable on our website at www.maxim-ic.com/DS33M30DK.

After installation, run the ChipView program with the DS33M30DK board powered up and connected to the PC. If the  default  installation  options  were  used,  one  easy  way  to  run  ChipView  is  to  click  the Start button  on  the Windows toolbar and select Programs → ChipView → ChipView .  In  the  opening  screen,  click  the Register View button. Select the correct serial port in the Port Selection dialog box, then click OK .

Next, the Definition File Assignment window appears. This window has subwindows to select definition files for up  to four separate  boards  on  other  Maxim  evaluation  platforms.  In the active  subwindow,  select  the \_DS33M\_GlobalSonet.def definition  file  from  the  list  shown,  or  browse  to  find  it  in  another  directory.  Press  the Continue button.

After selecting the definition file, the main part of the ChipView window displays the DS33M30's register map. To select a register, click on it in the register map. When a register is selected, the full name of the register and its bit map are displayed at the bottom of the ChipView window. Bits that are logic 0 are displayed in white, while bits that are logic 1 are displayed in green.

The ChipView software supports the following actions:

- Toggle a bit. Select the register in the register map and then click the bit in the bit map.
- Write all registers. Click the Write All button and enter the value to be written.
- Write a register. Select the register, click the Write button, and enter the value to be written.
- Read a register. Select the register in the register map and click the Read button.
- Read all registers. Click the Read All button.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 11. Address Map

SPI mode address space begins at 0x0.

## Table 11-1. Address Map

| OFFSET | DEVICE | DESCRIPTION |
| - | - | - |
| 0X0000 | DS33M30 | DS33M30 registers |

## 12. Additional Information/Resources

## 12.1  DS33M30 Information

For more information about the DS33M30, refer to the DS33M30 data sheet at www.maxim-ic.com/DS33M30.

## 12.2  DS33M30DK Information

For more information about the DS33M30DK, refer to the DS33M30DK Quick View page at www.maxim-ic.com/DS33M30DK.

## 12.3 Technical Support

For additional technical support, submit your questions at www.maxim-ic.com/support.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 13. Component List

| DESIGNATION | DESCRIPTION | SUPPLIER | PART |
| - | - | - | - |
| C01, C03, C05, C06, C09, C11, CB11, CB12, CB15, CB16, CB17, CB19, CB20, CB24, CB39, CB44, CB45, CB48, CB56, CB57, CB60, CB66, CB71, CB74, CB75, CB88, CB97, CB101, CB112 | L_0603 CERAM .1uF 16V 20% X7R | AVX | 0603YC104MAT |
| Component listing on next line, begins with C02 | 0603 CERAM 4.7uF 6.3V MULTILAYER | Digi-Key | ECJ-1VB0J475M |
| C02, C04, C07, CB05, CB07, CB18, CB21, CB22, CB25, CB31, CB32, CB33, CB35, CB38, CB42, CB43, CB46, CB47, CB49, CB50, CB51, CB53, CB55, CB61, CB62, CB63, CB64, CB67, CB68, CB70, CB72, CB73, CB76, CB77, CB78, CB79, CB80, CB81, CB83, CB84, CB86, CB89, CB90, CB94, CB95, CB103, CB105, CB109, CB110, CB116, CB121 | C02, C04, C07, CB05, CB07, CB18, CB21, CB22, CB25, CB31, CB32, CB33, CB35, CB38, CB42, CB43, CB46, CB47, CB49, CB50, CB51, CB53, CB55, CB61, CB62, CB63, CB64, CB67, CB68, CB70, CB72, CB73, CB76, CB77, CB78, CB79, CB80, CB81, CB83, CB84, CB86, CB89, CB90, CB94, CB95, CB103, CB105, CB109, CB110, CB116, CB121 | C02, C04, C07, CB05, CB07, CB18, CB21, CB22, CB25, CB31, CB32, CB33, CB35, CB38, CB42, CB43, CB46, CB47, CB49, CB50, CB51, CB53, CB55, CB61, CB62, CB63, CB64, CB67, CB68, CB70, CB72, CB73, CB76, CB77, CB78, CB79, CB80, CB81, CB83, CB84, CB86, CB89, CB90, CB94, CB95, CB103, CB105, CB109, CB110, CB116, CB121 | C02, C04, C07, CB05, CB07, CB18, CB21, CB22, CB25, CB31, CB32, CB33, CB35, CB38, CB42, CB43, CB46, CB47, CB49, CB50, CB51, CB53, CB55, CB61, CB62, CB63, CB64, CB67, CB68, CB70, CB72, CB73, CB76, CB77, CB78, CB79, CB80, CB81, CB83, CB84, CB86, CB89, CB90, CB94, CB95, CB103, CB105, CB109, CB110, CB116, CB121 |
| C08, C10, C12, CB04, CB08, CB09, CB10, CB14, CB30, CB40, CB65, CB85, CB107 | L_0603 CERAM .01uF 50V 10% X7R | AVX | 06035C103KAT |
| C1, C13, C14, C15, C16, C17, C18, CB120 , CB23, CB27, CB28, CB29, CB41, CB87, CB98, CB106 | 1206 CERAM 10uF 10V 20% | Panasonic | ECJ-3YB1A106M |
| CB01, CB02, CB03, CB13, CB111 | D CASE TANT 470uF 6.3V 20% | KEM | T491D477M006AS |
| CB06, CB26, CB34, CB36, CB37, CB52, CB54, CB58, CB59, CB69, CB82, CB91, CB92, CB93, CB96, CB102, CB108, CB114, CB115 | 0603 CERAM .1uF 16V 10% | Panasonic | ECJ-1VB1C104K |
| CB104, CB117 | L_1206 CERAM 1uF 16V 10% | Panasonic | ECJ-3YB1C105K |
| CB113 | 1206 CERAM 4.7uF 25V 10% X5R | Panasonic | ECJ-3YB1E475K |
| CB99, CB100, CB118, CB119 | L_D CASE TANT 68uF 16V 20% | Panasonic | ECS-T1CD686R |
| DB01 | SCHOTTKY DIODE, 1 AMP 40 VOLT | Internatioanl Rectifier | 10BQ040 |
| DS01, DS03, DS11 , DS04, DS12, DS14 | L_LED, GREEN, SMD | Panasonic | LN1351C |
| DS02, DS08, DS10 | L_LED, RED, SMD | Panasonic | LN1251C |
| DS05, DS06, DS07, DS09 | LED, GREEN/GREEN, SMD | LUMEX | 67-1362-1-ND |
| DS13 | LED, RED/GREEN, SMD | LITEON | 160-1172-1-ND |
| GND_TP01, GND_TP02, GND_TP03, GND_TP04, GND_TP05, GND_TP06, GND_TPB01, GND_TPB02, GND_TPB03 | STANDARD GROUND CLIP | KEYSTONE | 4954 |
| H01, H02, H03, H04, H05, H08 | KIT, 4-40 HARDWARE, .50 NYLON STANDOFF AND NYLON HEX-NUT | Labstock | 4-40KIT4 |
| J01 | TERMINAL STRIP, 10 PIN, DUAL ROW, VERT | Digi-Key | S2012-05-ND |
| J02, JB01 | 100 MIL 2 POS JUMPER | Labstock | NA |
| J03 | CONNECTOR, SINGLE LEVEL, GIGABIT RJ-45, 10 PIN | Halo Electronics | HFJ11-1G02E |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

| J04 | PLUG, SMD, 50 PIN, 2 ROW VERTICAL | Samtec | SFM-125-L2-S-D-LC |
| - | - | - | - |
| J05 | L_TERMINAL STRIP, 10 PIN, DUAL ROW, VERT | Samtec | TSW-105-07-T-D |
| J06 | HEADER, 14 PIN, DUAL ROW, VERT | Samtec | HDR-TSW-107-14-T- D |
| J07 | 100 MIL 2*7 POS JUMPER | Labstock | NA |
| J08 | L_CONN, DB9 RA, LONG CASE | AMP | 747459-1 |
| J09 | TYPE B SINGLE RT ANGLE, BLACK | Digi-Key | WM17108-ND |
| JB02 | CONN 2.1MM/5.5MM PWRJACK RT ANGLE PCB, closed frame, high current 24VDC@5A also requires 5V ACDC adapter INPUT 100-240VAC 50- 60HZ 0.6A OUTPUT DC 5V 2.6A. PN DMS050260- P5P-SZ. MODEL 3Z- 161WP05 | CUI, INC | PJ-002AH |
| JP01, JP02, JP03, JP04, JP05, JP06, JP07, JP08, JP09, JP13, JP14, JP15, JP18, JP19 | 100 MIL 3 POS JUMPER | Labstock | NA |
| L01, L02 | 1uH ±10% 0805 Multilayer Ceramic 400 mA | TDK | GLF2012T1R0M |
| L1 | FERRITE 3A 100 OHM AT 100 MHZ 1206 SMD | Steward | HI1206N101R-10 |
| R01, R03, R04, RB19 | RES 0603 0.0 Ohm 1/16W 5% | Panasonic | ERJ-3GEY0R00V |
| R02 | RES 0603 1.0M Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ105V |
| RB01, RB18 , RB03, RB20, RB22 | RES 0603 330 Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ331V |
| RB02, RB04, RB12, RB13, RB14 | RES 0603 30 Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ300V |
| RB05 | RES 0603 2.2K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ222V |
| RB06, RB07, RB16 | RES 0603 2.0K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ202V |
| RB08 | RES 0603 100 Ohm 1/16W 1% | Panasonic | ERJ-3EKF1000V |
| RB09, RB11 | RES 0603 1.00K Ohm 1/16W 1% | Panasonic | ERJ-3EKF1001V |
| RB15 | RES 0603 9.76K Ohm 1/16W 1% | Panasonic | ERJ-3EKF9761V |
| RB17, RB21 | L_RES 0603 10K Ohm 1/16W 5% | Panasonic | ERJ-3GEYJ103V |
| RP01, RP02, RP03, RP04, RP05, RP06, RP07, RP08, RPB12 | RESISTOR, 4 PACK, 30 OHM 5PCT QUAD 0603 | Panasonic | EXB-V8V300JX |
| RPB01, RPB07, RPB20, RPB24 | RESISTOR, 4 PACK, 330 OHM 5PCT QUAD 0603 | Panasonic | EXB-V8V331JX |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

| RPB02, RPB08, RPB11, RPB17, RPB19 | RESISTOR, 4 PACK, 1K OHM 5PCT QUAD 0603 | Panasonic | EXB-V8V102JX |
| - | - | - | - |
| RPB03, RPB04, RPB13, RPB15, RPB18, RPB21, RPB22, RPB23, RPB25, RPB26, RPB27, RPB28, RPB29 | RESISTOR, 4 PACK, 10K OHM 5PCT QUAD 0603 | Panasonic | EXB-V8V103JX |
| RPB05, RPB06, RPB14 | RESISTOR, 4 PACK, 2.2K OHM 5PCT QUAD 0603 | Panasonic | EXB-V8V222JX |
| RPB09, RPB10 | RESISTOR, 4 PACK, 50 OHM 2PCT QUAD 0603 | KOA | CN1J4TTD500G |
| SW01 | SWITCH MOM 4PIN SINGLE POLE | Panasonic | EVQPAE04M |
| TP01 | TEST POINT, 1 PLATED HOLE, DO NOT STUFF | Labstock | NA |
| U01 | SFP host / receptacle | PARTS_KIT | SFP_HOST-TYCO |
| U02 | GIG PHYTER V, 10/100/1000 ETHERNET PHYSICAL LAYER, 128 PIN QFP | National Semiconductor | DP83865DVH |
| U03 | ETHERNET EXTENSION DEVICE | Dallas Semiconductor | DS33M30 |
| U04 | DOUBLE DATA RATE (DDR) SDRAM 2-2-2 TIMING 256MBITX16 TSSOP | MICRON | MT46V16M16TG-75E |
| U05 | MMC2107 PROCESSOR | Motorola | MMC2107 |
| U06, UB09 | CYPRESS SRAM, LAB STOCK | Labstock | NA |
| U07 | IC, SINGLE-CHIP USB TO UART BRIDGE, 28 PIN QFN | SIL | CP2101 |
| U1 | SPI SERIAL EEPROM 8M 8 PIN SOIC 3.3V | Atmel | AT26DF081A |
| UB01 | IC, LINEAR REG 1.5W, 2.5V or Adj, 1A, 16TSSOP- EP | Maxim | MAX1793EUE-25 |
| UB02 | IC, LINEAR REG 1.5W, 1.8V or Adj, 1A, 16TSSOP- EP | Maxim | MAX1793EUE-18 |
| UB03 | MICROPROCESSOR VOLTAGE MONITOR, 3.08V RESET, 4PIN SOT143 | Maxim | MAX811TEUS-T |
| UB04, UB05, UB07 | IC, LINEAR REG 1.5W, 3.3V or Adj, 1A, 16TSSOP- EP | Maxim | MAX1793EUE-33 |
| UB06 | HIGH SPEED BUFFER | FAIRCHILD | NC7SZ86 |
| UB08 | Dual RS-232 transceivers with 3.3V/5V internal capacitors | MAXIM | MAX3233E |
| XB01 | XTAL LOW PROFILE 8.0MHZ | ECL | EC1-8.000M |
| YB01 | OSCILLATOR, CRYSTAL CLOCK, 3.3V - 19.44 MHZ | SaRonix | SOCKET+NTH089A3- 19.44 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

| YB02 | SOCKETED OSCILLATOR, CRYSTAL CLOCK, 3.3V - 25.000 MHZ | SaRonix | NTH089AA3- 25.000+SOCKET |
| - | - | - | - |
| YB03 | OSCILLATOR, CRYSTAL CLOCK, 3.3V - 77.76 MHZ | SaRonix | SOCKET+NTH089A3- 77.7600 |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ DS33M30DK

## 14. Schematics

The DS33M30DK schematics are featured in the following pages. The schematic contains three hierarchal blocks: Microcontroller, Ethernet PHY, and Ethernet Test Points.

All signals inside a hierarchy block are local, with exception for VCC and ground. In-port and out-port connectors are used to allow signals inside a hierarchy block to become accessible as pins on the hierarchy blocks symbol. From here blocks are wired together as if they were ordinary components. Figure 14-1 shows the system diagram in terms of hierarchal blocks with schematic page numbers given for each functional block.

Figure 14-1. DS33M30 PCB Layout and Schematic Hierarchy Block Page Listing

<!-- image -->

14 of 28

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE1

:

CR-1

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

DS33M30DK

P.1,9-11

D

P.2

MICROPORT.

SERDES.

D

P.3-4,12,13-15

ETHERNET.

P.4

OSCILLATORS.

P.5

DDR MEMORY.

P.6

BIAS+CONFIG.

P.7-8

POWER.

V1\_8

V3\_3

H1

K8

K9

K5

K4

J9

H9

H4

J4

M12

M1

J2

J11

6D2

M30\_CS

H10

CS*

CVDD2\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_1.8V

VDD\_3.3V

VDD\_3.3V

VDD\_3.3V

VDD\_3.3V

U03

V3\_3

8

RPB13

1

DUT\_MT0

1B4

7

2

DUT\_MT1

1B4

6

10K

3

DUT\_MT3

1B4

C

C

6D2

D0\_SPI\_MISO

J10

SDO

REFCLK

D11

DUT\_CLADCLK

4C6

5

4

DUT\_MT4

1B4

6D2

D1\_SPI\_MOSI

H11

SDI

V3\_3

8

RPB15

1

DUT\_TEST\_EN

1B1

6D2

D2\_SPI\_CLK

K10

SCLK

MT4

G3

DUT\_MT4

1C7

MT3

H3

DUT\_MT3

1C7

7

2

9A7v

6C7

1B8

M30\_INT

G10

INT*

DS33M30

MT1

A1

DUT\_MT1

1C7

6

10K

3

MT0

C2

DUT\_MT0

1C7

5

4

6D2

D5\_SPI\_SWAP

M11

SPISWAP

B

6D2

D7\_SPI\_CPOL

L11

CPOL

JTRST*

F1

DUT\_JTRST\_N

6A5

6A8

B

6D2

D6\_SPI\_CPHA

K11

CPHA

JTMS

G2

DUT\_JTMS

6A7

6A8

1B7

DUT\_TEST\_EN

D1

TEST*

JTCLK

H2

DUT\_JTCLK

6A7

6A8

6C7

DUT\_HIZ\_N

B1

HIZ*

JTDI

E1

DUT\_JTDI

6A7

6A8

BLOCK

HIERARCHY

MICROPROCESSOR

9B6v

4B4

1A8

7B3

RESET\_SYS

C1

RST*

JTDO

F2

DUT\_JTDO

6A7

CVSS2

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

VSS

VSS

VSS

9B6v

9B6v

6D3

SPI\_SS

SPI\_CS

INT3

6D3

SPI\_SCK

SPI\_SCK

INT4

9B7v

6D3

SPI\_MOSI

SPI\_MOSI

INT2

M30\_INT

1B1

6C7

9A7v

9B7v

6D3

SPI\_MISO

SPI\_MISO

INT5

PHY\_INT

4B4

G1

H6

H7

H8

J5

H5

D2

D12

J6

J7

J8

L12

L1

K7

K6

MISC\_IO&lt;8..1&gt;

CS\_X1

MISC\_IO&lt;9&gt;

CS\_X2

MISC\_IO&lt;10&gt;

CS\_X3

A

MISC\_IO&lt;11&gt;

MISC\_IO&lt;12&gt;

CS\_X4

CS\_X5

A

RD\_DUT

WR\_DUT

D\_DUT&lt;7..0&gt;

A\_DUT\_&lt;12..0&gt;

DS33M30DK

OF

BEGINNING

RESET\_IN

RESET\_SYS

7B3

1B1

4B4

9B6v DATE:

DS33M30DK02A0

TITLE:

03/10/2008

P.1,9-11

MICROPORT.

\_motprocrescard\_dn

1/8(BLOCK)

PAGE:

1/14(TOTAL)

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

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE2

:

CR-2

1

2

3

4

5

6

7

8

L02

V3\_3

L01

V3\_3

SFP\_VCCT

2B5

SFP\_VCCR

2B5

1UH

1UH

D

.1UF

CB19

4.7UF

CB21

4.7UF

CB18

4.7UF

CB22

.1UF

CB15

D

V1\_8

V3\_3

F10

F11

E12

U03

U01

C

1

VEET

VEET

20

TVDD\_1.8V

RVDD\_1.8V

HVDD\_3.3V

C

2A6

2A3

SFP\_TX\_FAULT

2

TX\_FAULT

TD-

19

DUT\_SFP\_TDN

K12

TDN

2A5

2A3

SFP\_TXDISABLE

3

TX\_DISABLE

TD+

18

DUT\_SFP\_TDP

J12

TDP

2A3

SFP\_I2C\_SDA

SFP\_MOD2

4

2A6

MOD-DEF2

VEET

17

2A3

SFP\_I2C\_CLK

SFP\_MOD1

5

2A6

MOD-DEF1

VCCT

16

SFP\_VCCT

2D2

2A3

SFP\_DEV\_DETECT

SFP\_MOD0

6

2A5

2A6

MOD-DEF0

SFP\_HOST

VCCR

15

SFP\_VCCR

2D3

DS33M30

2A6

2A1

SFP\_RATE

7

RATE

VEER

14

2A8

2A6

2A5

2A1

SFP\_LOS

8

LOS

RD+

13

DUT\_SFP\_RDP

G12

RDP

9

VEER

RD-

12

DUT\_SFP\_RDN

10

VEER

CGND

CGND

CGND

CGND

CGND

CGND

CGND

CGND

CGND

CGND

CGND

VEER

11

RB08

F12

RDN

100

B

2A8

DUT\_LOS

H12

LOS

RHVSS

TVSS

B

30

29

31

28

26

27

25

23

24

22

21

E11

G11

V3\_3

8

RPB02

1

7

2

JMP\_3

3

J02

J01

6

1K

3

JP01

2

DUT\_LOS

1

2

SFP\_LOS

2A6

2A1

JMP\_2

2B2

2A5

5

4

1

2B2

2A8

2A6

2A5

SFP\_LOS

2

2

1

1

SFP\_DEV\_DETECT

2B1

V3\_3

2B2

2A6

SFP\_RATE

4

4

3

3

SFP\_TX\_FAULT

2C2

2A6

A

6

8

6

5

5

SFP\_I2C\_SDA

2C2

SFP

THE

DETECT

DEVICE

AS

GROUNDED IN

SERVES

MOD0 IS

2C2

PINS

FOR OPEN DRAIN

PULLUPS

2A3

SFP\_TX\_FAULT

1

RPB04

8

A

8

7

7

SFP\_I2C\_CLK

2B2

V3\_3

2C3

SFP\_MOD2

2

7

10

10

9

9

SFP\_TXDISABLE

2A5

2C2

8

RPB01

7

DS03

1

GREEN

DS01

GREEN

1

2

SFP\_MOD0

2A6

2B3

2B3

SFP\_MOD1

3

10K

6

2

1

2

SFP\_TXDISABLE

2A3

2C2

2B3

2A5

SFP\_MOD0

4

5

CONN\_10P

6

330

3

5

4

DS02

2

1

SFP\_LOS

2A1

2A6

2A8

2B2

RED

2B2

2A8

2A5

2A1

SFP\_LOS

8

RPB03

1

2B2

2A1

SFP\_RATE

7

2

6

10K

3

DATE:

DS33M30DK02A0

TITLE:

5

4

03/10/2008

P.2

SERDES.

2/8(BLOCK)

PAGE:

2/14(TOTAL)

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

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE3

:

CR-3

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

U03

1

RPB12

8

2

7

4C4

ETH\_RX\_ERR

M8

RXERR

TXERR

K1

3

30

6

GMII\_TX\_ER\_

4C3

4A2

4D4

ETH\_RXDV

L9

RXDV

TXEN

J1

4

5

ETH\_TX\_EN

4C3

C

4D3

ETH\_RX\_CLK

L6

RXCLK

C

7

L10

RXD[7]

TXD[7]

L4

8

RP04

1

7

6

L8

RXD[6]

TXD[6]

J3

7

2

6

5

M9

RXD[5]

TXD[5]

M4

6

30

3

5

4

L7

RXD[4]

TXD[4]

K3

5

4

4

3

M7

RXD[3]

DS33M30

TXD[3]

L3

8

RP05

1

3

2

M10

RXD[2]

TXD[2]

M3

7

2

2

1

M6

RXD[1]

TXD[1]

L2

6

30

3

1

ETH\_TXD&lt;7..0&gt;

4C4

4C3

4D3

4C3

4D4

ETH\_RXD&lt;7..0&gt;

0

L5

RXD[0]

TXD[0]

K2

5

4

0

B

B

GTXCLK

LANCLKI

MDIO

MDC

M5

M2

E2

G9

30

RB12

GTXCLK

DUT\_LAN\_CLK

4A5

ETH\_MDIO

4B4

ETH\_MDC

4B4

A

4C3

A

4A2

DATE:

DS33M30DK02A0

TITLE:

03/10/2008

P.3-4,12,13-15

ETHERNET.

3/8(BLOCK)

PAGE:

3/14(TOTAL)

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

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE4

:

CR-4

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

\_phy\_imbus\_mb\_dn

USED ON BOTTOM OF MOTHERBOARD

2.2K

RB05

\_phy\_dp83865bvh\_dn

D

D

PT1\_COL\_DET

ETH\_COL\_DET

12C5v

13A1v

COL\_DET

PT1\_RXD&lt;3..0&gt;

13B7v

13A7v

12C5v ETH\_RXD&lt;3..0&gt;

12B5v

4D3

4C3

3B2

ETH\_RXD&lt;7..0&gt;

RXD&lt;7..0&gt;

3B2

13B7v

4D4

12C5v

ETH\_RXDV

12C5v

3C3

13A1v

RXDV

V3\_3

YB03

PT1\_RXDV

PT1\_RX\_CLK

ETH\_RX\_CLK

RX\_CLK

OSC

PT1\_RX\_CRS

ETH\_RX\_CRS

13A1v

12C5v

RX\_CRS

PT1\_RX\_ERR

ETH\_RX\_ERR

12B5v

3C3

13A1v

RX\_ERR

8

VCC

1

1

PT1\_TXD&lt;3..0&gt;

13B7v

12C5v

12B5v

4C3

3B6

ETH\_TXD&lt;3..0&gt;

4C4

3B6

12C5v

13B7v

ETH\_TXD&lt;7..0&gt;

TXD&lt;7..0&gt;

5

OUT

GND

4

PT1\_TX\_CLK

ETH\_TX\_CLK

TX\_CLK

PT1\_TX\_EN

ETH\_TX\_EN

13A7v

12B5v

4A2

3C6

GMII\_TX\_ER\_

TX\_EN

TX\_ER\_

ONLY

77.76MHZ\_3.3V\_SOCKET

PT2\_COL\_DET

13B1v

12B5v

4B1

4A7

C

PT2\_RXD&lt;3..0&gt;

ETH\_RXD&lt;7..4&gt;

3B2

4D4

12B5v

CLK\_TO\_MAC

13A7v

CLKTOMAC

13B7v

12B5v

4A2

3A4

GTXCLK

GMII\_CLKFROM\_MAC

CLKTOMAC\_TESTPNT

GMII

1C4

DUT\_CLADCLK

RB02

30

2

JP02

V3\_3

YB01

3

JMP\_3

C

PT2\_RXDV

PT2\_RX\_CLK

1

OSC

PT2\_RX\_CRS

8

VCC

1

1

PT2\_RX\_ERR

PT2\_TXD&lt;3..0&gt;

ETH\_TXD&lt;7..4&gt;

4C4

3B6

12B5v

13B7v

5

OUT

GND

4

PT2\_TX\_CLK

(LAN)

ETHERNET

PT2\_TX\_EN

19.44MHZ\_3.3V\_SOCKET

SPARE

CONNECTORS

LAN\_CLK

AV\_LAN\_CLK

LAN\_CLK

OSC25M

PY25MHZOSC

PHYOSC25M

GMII\_CLKFROM\_MAC

B

GMII\_TX\_ER\_

GMII\_CLKTOMAC\_BUF

MDC

MDIO

ETH\_MDC

ETH\_MDIO

MDC

MDIO

B

RESET\_B

PHY\_INT

RESET\_SYS

PHY\_INT

RESET\_B

PHY\_INT

SPARE&lt;4..1&gt;

YB02

CLK\_TO\_MAC

4A7

4C3

12B5v

13B1v

V3\_3

OSC

25.000MHZ\_3.3V\_SOCKET

GMII\_TX\_ER\_

3C6

4C3

12B5v

13A7v GTXCLK

4C3

3A4

12B5v

13B7v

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

13B4v

12B5v

4B4

PY25MHZOSC

RB04

REFC\_25M

NOT CONNECTION

30

JMP\_3

5

OUT

GND

4

3A4

DUT\_LAN\_CLK

RB14

3

A

30

2

JP07

A

12B5v

4B4

AV\_LAN\_CLK

RB13

30

MHZ)

ONLY

IS

MODE (50

RMII

IN

USED

ETH\_REF\_CLK

1

CLK\_TO\_MAC

4C3

4B1

12B5v

13B1v DATE:

DS33M30DK02A0

TITLE:

03/10/2008

P.3-4,12,13-15

ETHERNET.

4/8(BLOCK)

PAGE:

4/14(TOTAL)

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

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE5

:

CR-5

1

2

3

4

5

6

7

8

V2\_5

D

4.7UF

CB43

.01UF

CB40

1.00K

RB09

DDR\_VREF

5D2

5D6

5D5

DDR\_VREF

5D2

V2\_5

V1\_8

D

V2\_5

4.7UF

CB46

.01UF

C10

1.00K

RB11

F6

G6

G8

G4

D3

D10

F3

E10

B11

B12

U03

5D6

5D5

DDR\_VREF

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

5A8

VREF

VDDQ\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

VDDQ\_2.5V

VDDP\_2.5V

VDDP\_2.5V

VDDQ\_2.5V

AVDD\_1.8V

SDA[0]

SDA[1]

D9

0

DDR\_A&lt;12..0&gt;

5A4

E9

1

LDM

20

DDR\_LDM

5B8

SDA[2]

B10

2

CK\_INV

46

DDR\_CKINV

5B8

SDA[3]

C10

3

5C5

DDR\_UDQS

51

UDQS

CS

24

DDR\_CS

5B8

5C1

DDR\_UDQS

A6

SDUDQS

SDA[4]

A10

4

C

5C5

DDR\_LDQS

16

15

65

LDQS

DQ15

U04

CK

45

DDR\_CK

5B8

CKE

44

DDR\_CKE

5B8

5A1

5C1

DDR\_LDQS

DDR\_DQ&lt;15..0&gt;

15

C6

SDLDQS

SDA[5]

A11

5

C

A2

SDDQ[15]

SDA[6]

C9

6

14

63

DQ14

WE

21

DDR\_WE

5B8

14

A3

SDDQ[14]

SDA[7]

B9

7

13

62

DQ13

MT46V16M16BG75

RAS

23

DDR\_RAS

5B8

13

A4

SDDQ[13]

SDA[8]

A9

8

12

60

DQ12

CAS

22

DDR\_CAS

5B8

12

B4

SDDQ[12]

SDA[9]

C8

9

11

59

DQ11

BA1

27

DDR\_BA1

5B8

11

C4

SDDQ[11]

SDA[10]

F8

10

10

57

DQ10

BA0

26

DDR\_BA0

5B8

10

A5

SDDQ[10]

SDA[11]

B8

11

9

56

DQ9

A12

42

12

9

B5

SDDQ[9]

SDA[12]

B7

12

8

54

DQ8

A11

41

11

8

C5

SDDQ[8]

SDBA[0]

D8

DDR\_BA0

5B3

7

13

DQ7

A10/AP

28

10

7

F5

SDDQ[7]

DS33M30

SDBA[1]

E8

DDR\_BA1

5C3

6

11

DQ6

A9

40

9

6

E5

SDDQ[6]

SDCAS*

D7

DDR\_CAS

5C3

B

5

10

DQ5

A8

39

8

5

D5

SDDQ[5]

SDRAS*

E7

DDR\_RAS

5C3

B

4

8

DQ4

A7

38

7

4

F4

SDDQ[4]

SDWE*

E6

DDR\_WE

5C3

3

7

DQ3

A6

37

6

3

E4

SDDQ[3]

SDCLKEN

C7

DDR\_CKE

5C3

2

5

DQ2

A5

36

5

2

D4

SDDQ[2]

SDCLKN

A7

DDR\_CKINV

5C3

1

4

DQ1

A4

35

4

1

C3

SDDQ[1]

SDCLKP

A8

DDR\_CK

5C3

0

2

DQ0

A3

32

3

0

B3

SDDQ[0]

SDCS*

F7

DDR\_CS

5C3

5C4

DDR\_DQ&lt;15..0&gt;

A2

A1

31

2

SDLDM

D6

DDR\_LDM

5C3

30

1

SDUDM

B6

DDR\_UDM

5C3

A0

29

0

AVSS

VSSQ

VSSQ

VSSQ

VSSQ

VSSQ

VSSQ

VSSQ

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

5C8

C12

B2

C11

A12

G7

G5

E3

F9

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

A

FOR DDR

V2\_5

.01UF

CB30

4.7UF

CB72

4.7UF

CB25

4.7UF

CB63

.1UF

CB56

.1UF

CB57

.1UF

CB16

.1UF

CB60

4.7UF

CB31

4.7UF

CB86

.1UF

CB44

DATE:

DS33M30DK02A0

TITLE:

03/10/2008

P.5

DDR MEMORY.

5/8(BLOCK)

PAGE:

5/14(TOTAL)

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

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE6

:

CR-6

1

2

3

4

5

6

7

8

J06

1C1

D0\_SPI\_MISO

2

2

1

1

SPI\_MISO

1A5

D

1C1

D1\_SPI\_MOSI

4

4

3

3

SPI\_MOSI

1B5

D

1B1

D2\_SPI\_CLK

6

6

5

5

SPI\_SCK

1A5

1C1

M30\_CS

8

8

7

7

SPI\_SS

1B5

1

RPB18

8

D5\_SPI\_SWAP

10

10

9

9

1

RPB19

8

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

JP15

2

8

RPB20

1

DUT\_HIZ\_N

1B1

C

7

2

1

6

330

3

5

4

M30\_INT

1B1

1B8

DS10

B

RB17

B

10K

J05

6A8

1B4

DUT\_JTRST\_N

1

1

TMS

2

DUT\_JTMS

1B4

6A8

3

3

TCK

4

DUT\_JTCLK

1B4

6A8

5

5

TDI

6

DUT\_JTDI

1B4

6A8

7

7

TDO

8

V3\_3

DUT\_JTDO

1B4

9

GND

VCC

10

A

CONN\_10P

A

8

RPB17

1

DUT\_JTMS

6A7

1B4

7

2

DUT\_JTCLK

6A7

1B4

6

1K

3

DUT\_JTDI

6A7

1B4

DATE:

DS33M30DK02A0

TITLE:

5

4

DUT\_JTRST\_N

6A5

1B4

03/10/2008

P.6

BIAS+CONFIG.

6/8(BLOCK)

PAGE:

6/14(TOTAL)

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

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE7

:

CR-7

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

CB35

.1UF

CB52

4.7UF

CB83

.1UF

CB34

.1UF

CB82

4.7UF

CB67

10UF

CB41

.01UF

CB85

.1UF

CB26

.1UF

CB54

4.7UF

CB64

4.7UF

CB38

10UF

CB28

10UF

CB87

.1UF

CB69

.1UF

CB59

4.7UF

CB84

10UF

CB27

.1UF

CB37

.1UF

CB36

10UF

CB29

.01UF

CB107

CB81

4.7UF

CB70

4.7UF

CB23

10UF

CB116

4.7UF

CB06

.1UF

CB58

.1UF

UB01

C

MAX1793\_U

C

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

3.08V

SW01

UB03

V3\_3

V2\_5

.1UF

CB17

4.7UF

C04

470UF

1

11

CB13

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

1

4

MAX811\_U

2

3

3

MR*

VCC

4

330

RB22

2

1

DS14

V2\_5

2.5V

V3\_3

1

GND

RESET*

2

RESET\_SYS

1A8

1B1

4B4

GREEN

B

B

.1UF

CB97

4.7UF

CB110

470UF

1

CB02

2

UB02

A

NC7SZ86\_U

RB20

2

1

DS12

4

BUFFER

V1\_8

MAX1793\_U

A

UB06

1

V1\_8

12

OUT1

IN1

2

330

13

OUT2

IN2

.1UF

4.7UF

470UF

1

14

OUT3

IN3

3

4

4.7UF

4.7UF

470UF

1

15

OUT4

IN4

5

CB05

CB07

CB01

2

GREEN

C01

C02

CB03

2

11

SET

RST

6

10

GND

SHDN

7

DATE:

DS33M30DK02A0

TITLE:

17

GND

03/10/2008

P.7-8

POWER.

SHOULD

AND V2.5

RESISTANCE

7/8(BLOCK)

PAGE:

7/14(TOTAL)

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

LONG,

2.5V

OUTPUT

OHM OF

0.05

BETWEEN THE

INCH

1

IS:

BUILD

SHARING

LOAD

BETWEEN REGULATOR

TRACES

LONG ENOUGH TO

ENSURE

GEOMETRY FOR THIS

TRACE

TO

BE

1.8V

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE8

:

CR-8

1

2

3

4

5

6

7

8

D

V3\_3

D

.1UF

CB96

.1UF

CB102

4.7UF

CB105

.1UF

CB93

.1UF

CB92

4.7UF

CB103

10UF

CB106

.1UF

CB91

.1UF

CB115

4.7UF

CB121

.1UF

CB114

.1UF

CB108

4.7UF

CB109

10UF

CB98

3.3V

C

100O100MZHPBF

L1

JB02

UB05

C

MAX1793\_U

V5\_0

1

2

12

OUT1

IN1

2

10UF

C1

13

OUT2

IN2

3

1

UB07

MAX1793\_U

0.0

R03

10UF

C16

CB100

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

V5\_0

V3\_3

2

10

GND

SHDN

7

DB01

2

3

IN1

OUT1

12

0.0

IN2

OUT2

13

R04

17

GND

AMP

1

1

V5\_0

0.0

R01

3.3V

B

B

10UF

C17

10UF

C15

10UF

CB120

10UF

C13

68UF

1

CB118

1

CB119

68UF

4

IN3

OUT3

14

5

IN4

OUT4

15

2

2

6

RST

3.3V

SET

11

68UF

1

CB99

C18

10UF

2

2

1

7

SHDN

GND

10

GND

17

2

RED\_GREEN

4

RED

2

3

4

1

3

DS13

GREEN

4.7UF

CB95

4.7UF

CB94

470UF

1

CB111

12

MAX1793\_U

OUT1

IN1

2

UB04

V5\_0

2

5

6

7

8

13

OUT2

IN2

3

330

14

OUT3

IN3

4

4

3

2

RPB24

1

10UF

C14

15

11

OUT4

IN4

5

SET

RST

6

POWEROK

8A4

10

GND

SHDN

7

8A8

POWEROK

17

GND

A

1% REGULATOR

3.3V

A

DATE:

DS33M30DK02A0

TITLE:

H08

H04

H05

GND\_TPB01

GND\_TP03

GND\_TPB02

GND\_TP01

GND\_TP04

GND\_TPB03

GND\_TP06

GND\_TP05

03/10/2008

P.7-8

POWER.

8/14(TOTAL)

8/8(BLOCK)

PAGE:

SCULLY

STEVE

ENGINEER:

1

4

H02

1

4

1

4

H03

1

4

1

4

H01

1

4

GND\_TP02

.50STANDOFF\_\_NUT

1

2

3

4

5

6

7

8

\_rc\_top\_dn\_.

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

10B7

D

1UF

CB104

.1UF

1

CB101

0.0

RB19

11D3

FLASH\_VPP

VRH

TEA

TA

RCON

OE

RW

10C7

10B4

D

V3\_3

11D5

11D5

10B7

10B4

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

U05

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

U05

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

10B7

10B3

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

1A7^

11D5

10D1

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

1A6^

10C4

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

11D4

ONCE\_DE\_B

143

DE*

TXD1

69

PROCSER\_OUT

B

6

24

A6

D16

25

16

1B6^

OUT

SPI\_CS

94

SS*

RXD1

70

PROCSER\_IN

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

9A6

ENABLE\_CALLBACKS\_H

9A6

ENABLE\_DRIVER\_H

USER\_LED2

CS\_SPI\_FLASH

A

10C4

10D7

10C7

10A6

10A2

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

V3\_3

11D3

11D4

11D5

11D6

11D6

IN

OUT

9A7

11C8

3

JMP\_3

JP13

2

10D4

9A6

8

RPB21

1

ENABLE\_DRIVER\_H

9A7

DS08

1B6^

10D2

BLOCK

PROCESSOR HIERARCHY

OF

BEGINNING

JMP\_3

JP14

3

1

2

7

2

ENABLE\_CALLBACKS\_H

9A7

1B7^

DATE:

DS33M30DK02A0

TITLE:

1

6

10K

3

03/10/2008

5

4

INT2

9A7

10D2

1B7^

V3\_3

RB03

1

2

INT2

9A7

9A6

10D2

1B7^

1/3(BLOCK)

PAGE:

9/14(TOTAL)

SCULLY

STEVE

ENGINEER:

330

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

\_motprocrescard\_dn.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE1\_I10@\_RC\_LIB\.\_MOTPROCRESCARD\_DN\(SCH\_1):PAGE2

:

CR-10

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

1A7^

V3\_3

8

RPB26

1

PD&lt;26&gt;

9A2

10A6

D

IN

IN

9A7

9A6

1B7^

7

2

PD&lt;17&gt;

9A2

10A2

3.3V

6

10K

3

PD&lt;16&gt;

9A2

10A2

MODE

MASTER

1A7^

11D5

9B5

OUT

RESET\_IN

U1

5

4

PD&lt;21&gt;

9A2

10A2

V3\_3

8

VCC

SI

5

SPI\_MOSI

1B6^

3

WP*

SO

2

SPI\_MISO

9A7

8

RPB27

1

PD&lt;23&gt;

9A2

10A2

DRIVE

FULL

7

HOLD*

SCK

6

SPI\_SCK

9A7

1A6^

7

2

PD&lt;22&gt;

9A2

10A2

9B5

6

10K

3

PD&lt;28&gt;

9A2

10A6

1A6^

4

GND

CS*

1

CS\_SPI\_FLASH

9A8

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

CS\_X1

CS\_X5

8MBIT

OUT

CS\_X2

CS\_X3

AT26DF081\_U

C

OUT

WR\_DUT

C

OUT

OUT

RD\_DUT

A\_DUT\_&lt;12..0&gt;

8

RPB22

1

IO

D\_DUT&lt;7..0&gt;

7

2

RCON

9D3

IO

MISC\_IO&lt;8..1&gt;

6

10K

3

PD&lt;19&gt;

BOOT

9A2

10A2

IO

MISC\_IO&lt;9&gt;

5

4

PD&lt;18&gt;

INTERN

IO

MISC\_IO&lt;10&gt;

IO

MISC\_IO&lt;11&gt;

IO

MISC\_IO&lt;12&gt;

10B7

10B7

9B5

9D3

9D7

V3\_3

9D7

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

U06

16

22

30

24

29

1

32

UB09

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

10D7

10C7

9A2

PD&lt;23..16&gt;

12

11

10

9

8

7

6

5

10D7

10C7

9A2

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

9A1

10A8

17

16

15

14

13

12

11

10

PA&lt;17..1&gt;

10A5

9A1

DATE:

DS33M30DK02A0

TITLE:

03/10/2008

2/3(BLOCK)

PAGE:

10/14(TOTAL)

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

\_motprocrescard\_dn.

NAME:

BLOCK

CON14P

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE1\_I10@\_RC\_LIB\.\_MOTPROCRESCARD\_DN\(SCH\_1):PAGE3

:

CR-11

1

2

3

4

5

6

7

8

CON14P

XB01

2

1

ONCE\_TDI

9D6

9A6

OSC\_MCU

4

3

2107\_TDO

9D6

1

1

8.0MHZ

6

5

ONCE\_TCLK

9A6

CAP

FOR

POPULATE

PADS

PLACE

DO NOT

BUT

1.0M

R02

1

D

D

KEY

ALIGN

8

7

V3\_3

9A6

ONCE\_TMS

10

9

RESET\_IN

V3\_3

9B5

10D1

1A7^

2

8

RPB29

1

ONCE\_DE\_B

12

9B5

11

2

7

2

ONCE\_TRST\_B

14

9A6

13

6

10K

3

FLASH\_VPP

1

V5\_0

2

9D3

9A7

XTAL

5

4

JB01

DS11

1

RB18

GREEN

1

2

2

1

KIT\_STATUS

9A7

330

C

C

2

CHIP

OUTPUT

A

VDD IS

(UNUSED)

2

1

ON CP2101

6

11A5

USB\_DOUT

26

TXD

VDD

.1UF

1

4.7UF

CB112

10K

CB113

RB21

USB

UB08

V3\_3

1

2

J09

MAX3233E

11B5

USB\_DIN

25

RXD

1

AS

AND RTS

RPACK

USE

DTR

8

RPB23

1

24

RTS*

TESTPOINTS

CONNECTION

7

2

23

CTS*

USBDM

5

2

3

4

VDD

GND

DAT-

DAT+

USB

19

18

T2OUT

INVALID*

2

GND

T2IN

3

6

10K

3

28

DTR*

U07

USBDP

4

17

V-

T1IN

4

UART\_DIGIN

11A5

20

R2IN

R2OUT

1

5

4

27

B

8

RPB25

1

1

DSR*

DCD*

CP2101

VBUS

8

15

C2+

R1OUT

6

UART\_DIGOUT

11A5

B

5

16

C2-

FORCEON

5

7

2

2

RI*

RST*

9

14

C1-

T1OUT

7

PRT1\_OUT

11A8

6

10K

3

SSPL

18

11B4

NC7

REGIN

7

13

C1+

R1IN

8

PRT1\_IN

11A8

12

V+2

VCC

9

5

4

19

NC8

20

NC9

SUSPEND\_LOW*

11

SSPL

11B2

22

21

NC10

SUSPEND\_HIGH

12

11B2

USB\_DIN

JMP\_3

3

NC11

1

11B8

UART\_DIGIN

11

V+1

FORCEOFF*

10

JP18

2

PROCSER\_OUT

9B8

NC6

NC5

NC4

NC3

NC2

NC1

GND

1UF

CB117

11B2

USB\_DOUT

JMP\_3

3

1

17

16

15

14

13

10

3

2

JP19

2

PROCSER\_IN

9B8

11B8

UART\_DIGOUT

1

A

V3\_3

8

RPB28

1

J08

A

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

11B8

8

H

C

3

PRT1\_IN

11B8

DATE:

DS33M30DK02A0

TITLE:

9

J

D

4

E

5

03/10/2008

3/3(BLOCK)

PAGE:

11/14(TOTAL)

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

J04

SMT

IO

PT1\_RX\_CRS

IO

PT1\_RXDV

I78

NA

SFM-125-L2-S-D-LC

IO

PT1\_RXD&lt;3..0&gt;

4D3^

12C1

PT1\_RXD&lt;3..0&gt;

0

2

2

1

1

RESET\_B

12A8

4B3^

IO

PT2\_TXD&lt;3..0&gt;

IO

PT2\_TX\_EN

V1\_8

1

4

4

3

3

C

IO

PT2\_TX\_CLK

2

6

6

5

5

0

PT1\_TXD&lt;3..0&gt;

12D1

4C3^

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

C

IO

PT2\_RX\_CLK

IO

PT2\_COL\_DET

4D3^

12D1

PT1\_RX\_CRS

12

12

11

11

2

IO

PT2\_RX\_ERR

4D3^

12C1

PT1\_RXDV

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

12D1

4C3^

IO

PT2\_RX\_CRS

IO

PT2\_RXDV

4D3^

12D1

PT1\_RX\_CLK

18

18

17

17

PT1\_TX\_CLK

12D1

4C3^

IO

PT2\_RXD&lt;3..0&gt;

4D3^

12D1

PT1\_COL\_DET

20

20

19

19

4C3^

12D1

PT1\_RX\_ERR

22

22

21

21

GMII\_CLKFROM\_MAC

12A4

4B1^

24

24

23

23

GMII\_TX\_ER\_

12A4

4B1^

4B3^

12A8

PHY\_INT

26

26

25

25

GMII\_CLKTOMAC\_BUF

12A4

4B1^

12A7

SPARE

28

28

27

27

OSC25M

IO

4B3^

4C3^

12B1

PT2\_RXD&lt;3..0&gt;

0

30

30

29

29

LAN\_CLK

12A8

4B3^

B

1

32

32

31

31

B

34

34

33

33

0

PT2\_TXD&lt;3..0&gt;

12C1

4C3^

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

12C1

PT2\_RX\_CRS

40

40

39

39

2

12C1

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

12C1

12C1

PT2\_RX\_CLK

46

46

45

45

PT2\_TX\_CLK

12C1

12C1

PT2\_COL\_DET

48

48

47

47

MDIO

12A8

4B3^

12C1

PT2\_RX\_ERR

50

50

49

49

MDC

12A8

4B3^

A

A

MOTHERBOARD TO RESOURCE CARD

CONNECTORS FOR LAN

LAN\_CLK

IO

MDC

IO

DATE:

DS33M30DK02A0

TITLE:

4B1^

12B6

IO

03/10/2008

4B1^

12B6

IO

GMII\_CLKFROM\_MAC

MDIO

IO

GMII\_TX\_ER\_

RESET\_B

IO

1/1(BLOCK)

PAGE:

12/14(TOTAL)

SCULLY

STEVE

ENGINEER:

4B1^

12B6

IO

GMII\_CLKTOMAC\_BUF

SPARE

IO

12B4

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

\_rc\_top\_dn\_\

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

4B4^

13B3

IN

PHYOSC25M

4B4^

LAN\_CLK

IO

4B4^

14B5

MDC

IO

13C3

4B4^

13D2

D

D

MDIO

IO

13C3

14B5

4B4^

RESET\_B

IO

13D6

14B5

PHY\_INT

IO

13C3

14B5

4B4^

9.76K

RB15

BG\_REF

RESET\_B

4B4^

SPARE&lt;4..1&gt;

IO

V1\_8

V2\_5

V1\_8

V3\_3

4C4^

13B7

13B7

13A7

4C4^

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

PLACE

CLOSE

13B1

IO

CLKTOMAC\_TESTPNT

4C4^

13B1

IO

CLKTOMAC

4C4^

13B7

IO

TXD&lt;7..0&gt;

4B4^

13D2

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

RB06

TDI

31

1

RP01

8

2.0K

4C4^

13B7

IO

TX\_EN

4B4^

14B5

13D2

MDIO

80

MDIO

TDO

28

2

7

C

4C4^

13B1

IO

TX\_CLK

V2\_5

0603\_2PCT\_50

RPB10

PHY\_INT

3

INTERRUPT*

8

1

MDIA\_P

14C3

108

MDIA\_P

TMS

27

3

30

6

C

4D4^

13B1

IO

RX\_CLK

4D4^

13A1

IO

4C4^

13A1

IO

4D4^

13B1

IO

COL\_DET

RX\_ERR

RX\_CRS

4D4^

13A1

IO

RXDV

V2\_5PHY

TO

50OHM

PHY

RESISTORS

TO

7

RPB09

6

5

8

2

MDIA\_N

14C3

109

MDIA\_N

CRS/RGMII\_SEL1

40

RX\_CRS\_BUF

13A2

3

MDIB\_P

14C3

114

MDIB\_P

COL

39

COL\_DET\_BUF

13B2

4

MDIB\_N

14C3

115

MDIB\_N

TX\_CLK/RGMII\_SEL0

60

TX\_CLK\_BUF

13B2

1

MDIC\_P

14C3

120

MDIC\_P

TXD&lt;0&gt;/TX0

76

0

TCK

24

4

5

4D4^

13A8

IO

RXD&lt;7..0&gt;

1

RP07

8

2

7

13C1

4D4^

RX\_CLK

3

30

6

RX\_CLK\_BUF

13B7

STIPLINE

MAINTAIN

CLOSE

MDI

PLACE

7

2

MDIC\_N

14B3

121

MDIC\_N

TXD&lt;1&gt;/TX1

75

1

6

5

3

MDID\_P

14B3

126

MDID\_P

TXD&lt;2&gt;/TX2

72

2

4

MDID\_N

14B3

127

MDID\_N

TXD&lt;3&gt;/TX3

71

3

0603\_2PCT\_50

PHYOSC25M

86

13C1

TX\_CLK

4

5

TX\_CLK\_BUF

13C7

13B2

CLKOUT\_BUF

87

CLK\_IN

CLK\_OUT

U02

TXD&lt;4&gt;

TXD&lt;5&gt;

68

4

67

5

4C4^

B

13B2

CLKTOMAC\_BUF

85

CLK\_TO\_MAC

DP83865\_U

TXD&lt;6&gt;

66

6

4C4^

13C1

CLKTOMAC

1

RP08

8

CLKTOMAC\_BUF

13B3

14D4

NON\_IEEE\_STRAP

1

NON\_IEEE\_STRAP

TXD&lt;7&gt;

65

7

13C1

4C4^

TXD&lt;7..0&gt;

B

CLKTOMAC\_TESTPNT

2

7

14D4

MAN\_MDIX\_STRAP\_\_TX\_TCLK

6

MAN\_MDIX\_STRAP/TX\_TCLK

3

30

6

14B6

ACTIVITYLED\_SPEED0

7

ACTIVITY\_LED/SPEED0\_STRAP

PIN40

PIN39

OUTPUT

COL

TX\_EN/TXEN\_ER

62

TX\_EN

13C1

4C4^

CLKOUT

TP01

4

5

CLKOUT\_BUF

13B3

14B6

LINK10LED\_SPEED1

8

LINK10\_LED/SPEED1\_STRAP

4D4^

13C1

COL\_DET

1

RP02

8

COL\_DET\_BUF

13C7

14B6

LINK100LED\_DUPLEX

9

LINK100\_LED/DUPLEX\_STRAP

PIN44

PIN41

[PIN56:PIN45]

CRS

GTX\_CLK/TCK

79

GMII\_CLKFROM\_MAC

13D1

4C4^

RXER

4D4^

13C1

RX\_CRS

2

7

RX\_CRS\_BUF

13C7

14B6

LINK1000LED\_ANEN

10

LINK1000\_LED/AN\_EN\_STRAP

PIN57

RXDV

PIN60

RXD[0:7]

TX\_ER

61

TX\_ER\_

13C1

13A7

4C4^

4C4^

13C1

RX\_ERR

3

30

6

RX\_ERR\_BUF

13A7

13A4

A0\_DUPLEX

13

DUPLEX\_LED/PHYADDR&lt;0&gt;\_STRAP

PIN87

PIN85

RXCLK

TXCLK

CLKTOMAC

RX\_CLK

57

RX\_CLK\_BUF

13B2

CLKOUT

RXD&lt;0&gt;/RX0

56

1

RP06

8

0

RXD&lt;1&gt;/RX1

55

2

7

1

4D4^

13C1

RXDV

4

5

RXDV\_BUF

13A7

8

RPB08

1

14

PHYADDR&lt;1&gt;\_STRAP

7

2

17

PHYADDR&lt;2&gt;\_STRAP

6

1K

3

18

PHYADDR&lt;3&gt;\_STRAP

PIN62

PIN61

[PIN76:PIN65]

INPUT

5

4

95

PHYADDR&lt;4&gt;\_STRAP

PIN79

TXEN

TXERR

RXD&lt;2&gt;/RX2

52

3

30

6

2

TXD[0:7]

RXD&lt;3&gt;/RX3

51

4

5

3

PIN86

PIN81

MDC

CLKIN

GTXCLK

RXD&lt;4&gt;

50

1

RP03

8

4

RXD&lt;5&gt;

47

2

7

5

A

14C4

MULTI\_EN\_STRAP\_\_TX\_TRIGGER

94

MULTI\_EN\_STRAP/TX\_TRIGGER

RXD&lt;6&gt;

46

3

30

6

6

14C4

MDIX\_EN\_STRAP

89

MDIX\_EN\_STRAP

RXD&lt;7&gt;

45

4

5

7

13B1

4D4^

RXD&lt;7..0&gt;

A

14C4

MAC\_CLK\_EN\_STRAP\_\_TX\_SYN\_CLK

88

MAC\_CLK\_EN\_STRAP/TX\_SYN\_CLK

RX\_ER/RXDV\_ER

41

RX\_ERR\_BUF

13A2

VSS&lt;1..35&gt;

RX\_DV/RCK

44

RXDV\_BUF

13A2

DATE:

DS33M30DK02A0

TITLE:

13/14(TOTAL)

1/2(BLOCK)

PAGE:

SCULLY

STEVE

ENGINEER:

V3\_3

GREEN

2

DS04

RB07

1

RB01

330

128

8

RPB11

1

V3\_3

7

2

TX\_ER\_

13C1

13B7

4C4^

V3\_3

2.0K

A0\_DUPLEX

13A3

6

1K

3

GND

5

4

03/10/2008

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

\_phy\_dp83865bvh\_dn.

NAME:

BLOCK

@\_RC\_LIB\.\_RC\_TOP\_DN\_\(SCH\_1):PAGE4\_I7@\_RC\_LIB\.\_PHY\_DP83865BVH\_DN\(SCH\_1):PAGE2

:

CR-14

1

2

3

4

5

6

7

8

V2\_5

FOR DECOUPLE

CAPS

MX.+-

OF

V3\_3

V3\_3

3

JMP\_3

13B3

NON\_IEEE\_STRAP

RB16

8

RPB05

1

2.0K

2.2K

2

JP04

D

D

4.7UF

CB78

4.7UF

CB42

.01UF

CB08

.01UF

CB10

.01UF

CB09

.01UF

CB65

3

3

1

1

1

2

2

4

4

L1000OB

GREEN\_GREEN

DS06

J03

13B3

MAN\_MDIX\_STRAP\_\_TX\_TCLK

8

RPB14

1

V3\_3

3

JMP\_3

13A3

MULTI\_EN\_STRAP\_\_TX\_TRIGGER

7

2

2

JP09

7

RPB05

2

CMR CHOKES

TD0+

1

MDIA\_P

13C3

13A3

MDIX\_EN\_STRAP

6

2.2K

3

3

2.2K

2

JP05

J1

X4

750

X4

UF

0.01

13A3

MAC\_CLK\_EN\_STRAP\_\_TX\_SYN\_CLK

5

4

JP08

3

3

1

1

1

MX0+

TD0-

2

MDIA\_N

13C3

1

2

2

4

4

L100OB

GREEN\_GREEN

J2

MX0-

DS07

C

TD1+

3

MDIB\_P

13C3

V3\_3

C

J3

MX1+

3

JMP\_3

TD1-

6

MDIB\_N

13C3

RPB05

3

J6

MX1-

2.2K

2

JP06

TD2+

4

MDIC\_P

13C3

3

2

3

1

1

2

4

4

L10OB

1

J4

MX2+

TD2-

5

MDIC\_N

13B3

V3\_3

GREEN\_GREEN

J5

MX2- TD3+

7

MDID\_P

13B3

7

2

MDIO

13C3

13D2

4B4^

13B3

LINK10LED\_SPEED1

6

330

3

3

JMP\_3

13B3

ACTIVITYLED\_SPEED0

5

4

5

RPB05

4

TD3-

8

MDID\_N

13B3

5

4

PHY\_INT

13C3

13D2

4B4^

2.2K

2

JP03

8

RPB06

1

RESET\_B

13D2

13D6

4B4^

13B3

LINK100LED\_DUPLEX

7

2

V3\_3

13B3

LINK1000LED\_ANEN

8

RPB07

1

DS09

J7

MX3+

6

2.2K

3

J8

B

MX3-

2KV

1000PF,

VCC

V2\_5

9

3

3

1

1

1

B

11

12

SH1

10

DS05

2

2

GREEN\_GREEN

4

4

LACTOB

SH2

GND

SAME RPACK

THE

USE

DO NOT FOLLOW DATASHEET

RES

HERE

2.2K

OPTIONS

STRAP

CHECK THAT

CONN\_HFJ11\_1G02E\_U

V3\_3

.01UF

C12

.01UF

C08

.1UF

C05

.1UF

C03

.1UF

C09

.1UF

C06

.1UF

CB74

.1UF

CB12

4.7UF

CB55

4.7UF

CB77

4.7UF

CB49

4.7UF

CB73

4.7UF

CB53

4.7UF

C07

4.7UF

CB62

V2\_5

A

.01UF

CB04

.1UF

CB39

.1UF

CB88

4.7UF

CB79

4.7UF

CB80

4.7UF

CB32

4.7UF

CB33

V1\_8

A

.01UF

CB14

.1UF

CB48

.1UF

CB71

.1UF

CB75

.1UF

C11

.1UF

CB66

.1UF

CB24

.1UF

CB20

.1UF

CB45

.1UF

CB11

4.7UF

CB47

4.7UF

CB50

4.7UF

CB76

4.7UF

CB68

4.7UF

CB51

4.7UF

CB89

4.7UF

CB61

4.7UF

CB90

DATE:

DS33M30DK02A0

TITLE:

03/10/2008

2/2(BLOCK)

PAGE:

14/14(TOTAL)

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

\_phy\_dp83865bvh\_dn.

NAME:

BLOCK