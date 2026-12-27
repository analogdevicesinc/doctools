<!-- lastmod 2025-09-05 -->
<!-- image -->

## Customization Script and OPCode Command

## MAX77958 Guide

Rev 5; 7/2024

## Abstract

The  MAX77958  Customization  Script  and  OPCode  Command  Guide  explains  how  system designers can use the MAX77958 and describes the control registers that can be configured by OPCode commands.

## Table of Contents

| Standard Firmware | .......................................................................................................................5 |
| - | - |
| Customization Script.....................................................................................................................6 |  |
| Customization Commands........................................................................................................7 |  |
| Event List...................................................................................................................................9 |  |
| Customization Script Download Flowchart..............................................................................16 |  |
| Customization Update Flowchart for MTP...............................................................................17 |  |
| OPCode 0x60 - Action MTP Update Flowchart.......................................................................18 |  |
| OPCode Commands...................................................................................................................19 |  |
| Simplified Block Diagram of the OPCode Command Process................................................19 |  |
| OPCode Command Format.....................................................................................................19 |  |
| OPCode Example | .......................................................................................................................22 |
| OPCode Register Information.....................................................................................................23 |  |
| 0x01: BC CTRL1 Config Read | ................................................................................................23 |
| 0x02: BC CTRL1 Config Write | ................................................................................................23 |
| 0x03: BC CTRL2 Config Read | ................................................................................................23 |
| 0x04: BC CTRL2 Config Write | ................................................................................................24 |
| 0x05: Control1 Read | ...............................................................................................................24 |
| 0x06: Control1 Write................................................................................................................25 |  |
| 0x0B: CC Control1 Read.........................................................................................................25 |  |
| 0x0C: CC Control1 Write.........................................................................................................26 |  |
| 0x11: CC Control4 Read | .........................................................................................................26 |
| 0x12: CC Control4 Write | .........................................................................................................27 |
| 0x23: GPIO Control Read | .......................................................................................................27 |
| 0x24: GPIO Control Write........................................................................................................28 |  |
| 0x27: GPIO0 GPIO1 ADC Read .............................................................................................28 |  |
| 0x2F: Get Sink Cap.................................................................................................................29 |  |
| 0x30: Current Src Cap.............................................................................................................30 |  |
| 0x31: Get Source Cap.............................................................................................................30 |  |
| 0x32: Src Cap Request | ...........................................................................................................31 |
| 0x33: Set Src Cap...................................................................................................................31 |  |

| 0x34: Send Get Request.........................................................................................................32 |  |
| - | - |
| 0x35: Read the Response for Get Request ............................................................................33 |  |
| 0x36: Send Get Response ......................................................................................................33 |  |
| 0x37: Send Swap Request......................................................................................................34 |  |
| 0x38: Send Swap Response...................................................................................................35 |  |
| 0x3A: APDO SrcCap Request.................................................................................................35 |  |
| 0x3C: Set PPS | ........................................................................................................................37 |
| 0x3E: SNK PDO Request........................................................................................................38 |  |
| 0x3F: SNK PDO Set................................................................................................................39 |  |
| 0x4A: Get PD Message...........................................................................................................40 |  |
| 0x55: Customer Configuration Read.......................................................................................40 |  |
| 0x56: Customer Configuration Write .......................................................................................43 |  |
| 0x64: Set GPIO7 and GPIO8 as Interrupt ...............................................................................44 |  |
| 0x85: Master I2C Control Read...............................................................................................44 |  |
| 0x86: Master I2C Control Write...............................................................................................45 |  |
| Firmware Update | ........................................................................................................................46 |
| Firmware Update through AP..................................................................................................46 |  |
| Firmware Update Flowchart | ....................................................................................................46 |

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 6/2020 | Initial release | - |
| 1 | 3/2021 | Add OPCode. • 0x34: Send Get Request • 0x64: Set GPIO7 and GPIO8 As Interrupt | P.31 P.43 |
| 2 | 12/2022 | Add OPCode. • 0x03/0x04: BC CTRL2 Read/Write | P.22 P.23 |
| 3 | 4/2023 | Add Customization Commands • i2c_write8_masked • i2c_read8 • DET_SDP/ DET_CDP/ DET_DCP • IRQ_EXT7_INITIALIZE • SNK_RDY / SRC_RDY Add MTP Customization update flow chart | P.8 P.11 P.12 P.13 P.17 |
| 4 | 2/2024 | Modify OPCode 0x85's format Add Action MTP update flow chart | P.43 P.18 |
| 5 | 7/2024 | Fixed typo for 0x04 OPCode Removed overlapped OPCode Info (0x56) | P.24 P.43 |

## Standard Firmware

The standard firmware controls all USB Type-C and power delivery related functions. This part of the firmware is expected to be familiar to for all system designers as it follows the USB Type-C and PD 3.0 specification.

Another  portion  of  the  MTP  is  reserved  for  the  customization  scripts;  system  designers  can program this area to make the MAX77958 satisfy the system definition.

If the standard firmware is updated, the customization script will be automatically removed. When updating the standard firmware and customization script, standard firmware needs to be updated first.

The  MAX77958  can  be  customized  to  operate  with  specific  applications  using  customization scripts and OPCode commands.

Customization  scripts  are  recommended  for  autonomous  systems  without  an  application processor and OPCode commands are recommended for systems with an application processor.

Detailed descriptions of each method are illustrated in the following sections.

## Customization Script

The customization script is the core of the configurability of the MAX77958 when used in the autonomous configuration. It allows the user to configure either a GPIO state or perform an I 2 C action when an event is detected on the USB Type-C interface. The customization script is written in  the  graphical  user  interface  (GUI).  The  software  translates  the  customization  script  to hexadecimal format and writes it to the IC configuration area. The configuration by GUI must be stored in the MTP area of the IC to start operating as per the customization commands.

Figure 1 shows the simple implementation of the customization script. Developers can define the functions and the sequences for each Event ID listed on the Event Item List using the MAX77958 GUI. The GUI provides users not only the interface to create the customized code but also the functionality to detect syntax errors in the script usage.

Figure 1. User Programming of Customization Script

<!-- image -->

## Customization Commands

Table 1 lists the syntax operation of customization commands recognized by the GUI.

Table 1. Commands for Peripheral Device

| TYPE | COMMAND | DESCRIPTION |
| - | - | - |
| Comment | ; | Any character after ';' is ignored |
| Directives | .event [ID] or .event [name] | The directive is to indicate the start point of action. See the Event Item List regarding the number/name of Event. ID: Event ID, name: Name of Event List |
| Directives | .end | The directive is to indicate the end point of action. One Event should be started ".event_[ ]" and ended ".end". |
| Directives | .dev_map [name] [id] | Mapping device name to device id. available to use name or id in the script. name: the name mapped to the id. id: I 2 C slave address declared in Custom Config (0x56 OPCode) |
| Directives | .label [name] | The directive is to indicate the destination of goto_if_equal(….), goto_if_greater, goto_if_less command and goto(...) command. |

Table 2 lists the commands recognized by the GUI for customizing the behavior of the IC.

Table 2. Commands for Operation

| TYPE | COMMAND | DESCRIPTION |
| - | - | - |
| I 2 C Command | i2c_write8(dev_id, address, data) | Function to write 8-bit hex data |
| I 2 C Command | i2c_write8_masked(dev_id, address, data, mask) | Function to write 8-bit hex data with mask |
| I 2 C Command | i2c_read8(dev_id, address, mask) | Function to read 8-bit hex data |
| GPIO Command | gpio_write(gpio no, state) | Function to write values to a specific GPIO |
| Register Command | reg_write(register_name, data, mask) | Function to write values to a specific internal register |
| Register Command | reg_read(register_name, mask) | Function to read values from a specific internal register |
| Common | delay_ms(time) | Time delay during (time) ms. Time = 1~5 (min: 1, max: 5) The delay may cause a timeout issue with PD communication, so use this API with care. |
| Flow Control Command | goto(label_name) | Jump statement used to go to to a specific label, cannot be used to jump to another event. |
| Flow Control Command | goto_if_equal_r(var_read, data_b, label_name) | Jump statement used to go to a specific label if the read value var_read and data_b are equal, cannot be used to jump to another event. |
| Flow Control Command | goto_if_greater_r(var_read, data_b, label_name) | Jump statement used to go to a specific label if the read value var_read is greater than or equal to data_b cannot be used to jump to another event. |
| Flow Control Command | goto_if_less_r(var_read, data_b, label_name) | Jump statement used to go to a specific label if the read value var_read is less than or equal to data_b, cannot be used to jump to another event. |

## Event List

The events related to changes on the physical pins on the USB Type-C connector, MAX77958 pins, or registers as well as requirements according to PD messages are summarized in Table 3.

Table 3. Event List

| ID | NAME | TRIGGERED BY | TYPICAL USE | SAMPLE CUSTOMIZATION COMMANDS |
| - | - | - | - | - |
| 0 | REQ_TURN_ON _VBUS message in Mode or PD message V BUS is lower than vSafe0V | Hard_reset PD SOURCE PR_Swap when | 1. Hard Reset: When MAX77958 is under the SOURCE Mode and is required to turn on V BUS 2. PR_Swap: MAX77958 is requested to become the new SOURCE and is required to turn on V BUS | .dev_map chg 0 .event REQ_TURN_ON_V BUS i2c_write8(chg, 0x16, 0x8A); I 2 C Mode Enable, TURN ON V BUS .end |
| 1 | REQ_TURN _OFF_VBUS | Hard_reset PD message in SOURCE Mode or PR_Swap PD message when V BUS is higher than vSafe5V, USB port is disconnected, or enters contract as SINK | 1. Hard Reset: When MAX77958 is under the SOURCE Mode and is required to turn off V BUS 2. PR_Swap or USB port disconnect or enter contract as SINK: MAX77958 is the old SOURCE and is required to turn off V BUS | .dev_map chg 0 .event REQ_TURN_OFF_ VBUS i2c_write8(chg, 0x16, 0x82); I 2 C Mode Enable, TURN OFF V BUS .end |
| 4 | DET_ATTACHED _SNK | Entering the Attached.SNK state, Rp is detected on one of the CCx | SINK Mode: System can pull current from V BUS | .dev_map chg 0 .event DET_ATTACHED_ SNK i2c_write8(chg, 0x16, 0x85) ); I 2 C Mode Enable, Charger on, DCDC on .end |
| 5 | DET_ATTACHED _SRC | Entering the Attached.SRC state, Rd is detected on one of the CCx | SOURCE Mode: External device requests power from V BUS | .dev_map chg 0 .event DET_ATTACHED_ SRC i2c_write8(chg, 0x16, 0x8A); I 2 C Mode Enable, OTG on .end |
| 6 | DET_UNATTACH ED_DRP | Entering the unattached DRP mode, CCx is open | DRP.Mode (UnAttached state) MAX77958 is waiting for an attached port. | .event DET_UNATTACHE D_DRP gpio_write(4, 1) .end |
| 7 | DET_AUDIO _ACCESSORY | Detected Audio Accessory, Ra is detected on both CC lines | Audio signal path enable: DN to DN1, DP to DP2 switches | .event DET_AUDIO_ACC ESSORY reg_write(BC_CTR L1_CTRL2, 0x0900, 0x3F00) |

|  |  |  |  | .end |
| - | - | - | - | - |
| 8 | DET_DEBUG _SRC | Detected Debug Accessory, Rd is detected on both CC lines | Debug path enable: DN to DN1, DP to DP2 switches | .event DET_DEBUG_SRC reg_write(BC_CTR L1_CTRL2, 0x0900, 0x3F00) .end |
| 9 | DET_DEBUG _SNK | Detected Debug Accessory, Rp is detected on both CC lines | Debug path enable: DN to DN1, DP to DP2 switches | .event DET_DEBUG_SNK reg_write(BC_CTR L1_CTRL2, 0x0900, 0x3F00) .end |
| 11 | DET_CC1 _ACTIVE | Detected Rp or Rd on CC1 | Notify CC1 is active to external MUX | .event DET_CC1_ACTIVE gpio_write(1, 1) .end |
| 12 | DET_CC2 _ACTIVE | Detected Rp or Rd on CC2 | Notify CC2 is active to external MUX | .event DET_CC2_ACTIVE gpio_write(1, 0) .end |
| 16 | DET_SINKCCI _0P5 | MAX77958 is under SINK mode, detected 56kΩ Rp (500mA source) | Set charger input current limit to 500mA | .dev_map chg 0 .event DET_SINKCCI_0P 5 i2c_write8_masked (chg, 0x1E, 0x0B, 0x0B) .end |
| 17 | DET_SINKCCI _1P5 | MAX77958 is under SINK mode, detected 22kΩ Rp (1.5A source) | Set charger input current limit to 1.5A | .dev_map chg 0 .event DET_SINKCCI_1P 5 i2c_write8_masked (chg, 0x1E, 0x1F, 0x1F) .end |
| 18 | DET_SINKCCI _3P0 | MAX77958 is under SINK mode, detected 10kΩ Rp (3.0A source) | Set charger input current limit to 3.0A | 0 i2c_write8_masked (chg, 0x1E, 0x3D, |

| 19 | DET_SDP | Detected SDP (Standard Downstream Port) | Notify SDP device is connected on the Type-C connector | .dev_map chg 0 .event DET_SDP i2c_read8(chg, 0x1E, 0xff) goto_if_less_r(var_ read, 0xA, if_0) goto(if_end) .label if_0 i2c_write8(chg, 0x1E, 0xA) .label if_end |
| - | - | - | - | - |
| 20 | DET_CDP | Detected CDP (Charging Downstream Port) | Notify CDP device is connected on the Type-C connector | .end .dev_map chg 0 .event DET_CDP i2c_read8(chg, 0x1E, 0xff) goto_if_less_r(var_ read, 0xB, if_0) goto(if_end) .label if_0 i2c_write8(chg, 0x1E, 0xB) .label if_end .end |
| 21 | DET_DCP | Detected DCP (Dedicated Charging Port) | Notify DCP charger is connected on the Type-C connector | .dev_map chg 0 .event DET_DCP i2c_read8(chg, 0x1E, 0xff) goto_if_less_r(var_ read, 0x4D, if_0) goto(if_end) .label if_0 i2c_write8(chg, 0x1E, 0x4D) .label if_end .end |
| 24 | DET_VSAFE5V | Detected V BUS is higher than vSafe5V | Indication V BUS is present | .event DET_VSAFE5V gpio_write(3, 1) .end |
| 25 | DET_VSAFE0V | Detected V BUS is lower than vSafe0V | Indication V BUS is not present and Enable External discharge circuit on the V BUS Path | .event DET_VSAFE0V gpio_write(3, 0) .end |
| 37 | DET_MOISTURE | Detected Moisture | Notify moisture is present on the Type-C connector | .event DET_MOISTURE gpio_write(8, 1) .end |
| 38 | DET_DRY | Detected Dry | Notify no moisture is present on the Type-C connector | .event DET_DRY gpio_write(8, 0) .end |

| 40 | REC_PD_HARDR ESET_SNK | In sink mode, received hard-reset PD Message | Required charger input current limit to minimum value the sink shall not draw more than iSafe0mA when V BUS is driven to vSafe0V | .dev_map chg 0 .event REC_PD_HARDR ESET_SNK i2c_write8(chg, 0x1E, 0x00); 100mA end |
| - | - | - | - | - |
| 41 | DONE_PD_HARD RESET_SNK In sink mode, hard- reset sequence completed |  | Required charger current limit to acquired value, the sink can draw current expected | .dev_map chg 0 .event DONE_PD_HARD RESET_SNK i2c_write8(chg, 0x1E, 0x3D); CHGIN_ILIM 3A .end |
| 49 | IRQ_EXT7_INITIA LIZE | GPIO 8 is initialized before being used | Set the GPIO 8's configuration | .event IRQ_EXT7_INITIAL IZE gpio_write(8, 0) .end |
| 50 | DONE_POR | MAX77958 Power on sequence completed | Configure external device register to be initial setting | .dev_map chg 0 .event DONE_POR i2c_write8(chg, 0x16, 0x80); I 2 C Mode Enable, Charger=OTG=DC DC off .end |
| 51 ~5 9 | DET_GPIO# _LOW | Detected GPIO# of MAX77958 going from high to low | Indication for GPIO# changes from high to low | .dev_map chg 0 .event DET_GPIO8_LOW gpio_write(7, 1) .end |
| 60 | USBPD_IDLE | MAX77958 Power on sequence completed, PD communication chan ges to the idle state, waiting for PD message. | Set the external device to the initial state | .event USBPD_IDLE i2c_write8(chg, 0x16, 0x80); I 2 C Mode Enable, Charger=OTG=DC DC off .end .event SNK_RDY |
| 64 | SNK_RDY | PD sink is at a stable power with no on- going negotiation, ready to respond to requests from Source | Notify MAX77958 is ready to work as Sink | gpio_write(3, 0) .end |

<!-- image -->

| 65 | SRC_RDY | PD source is at a stable power with no on-going negotiation, ready to respond to requests from Sink | Notify MAX77958 is ready to work as Source | .event SRC_RDY gpio_write(3, 1) .end |
| - | - | - | - | - |
| 66 ~7 1 | SNK_REQ_POS# | When MAX77958 is configured source mode, MAX77958 advertises the PDO options. | Set external charger OTG voltage and current limit based on the system definition. | .event SNK_REQ_POS0 i2c_write8(chg, 0x1F, 0x8F) .end |
| 73 | REQ_SWITCH_C ONTROL _SDP_CDP | Detected SDP or CDP | Set USB Switch to close | .event REQ_SWITCH_CO NTROL_SDP_CDP reg_write(BC_CTR L1_CTRL2, 0x0900, 0x3F00) .end |
| 74 | REQ_SWITCH _CONTROL_DCP | Detected DCP | Set USB Switch to open | .event REQ_SWITCH_CO NTROL_DCP reg_write(BC_CTR L1_CTRL2, 0x0020, 0x0020) .end .event |
| 75 | REQ_SWITCH _CONTROL_DCD TO | Detected Data Contact Detection Timeout | Set USB Switch to close | reg_write(BC_CTR L1_CTRL2, |
| DET_SINKPDI _0P0_TO_0P5 |  | When SrcCap Current is detected 0<SrcCur<0.5A | Set input current limit to the minimum value | 83 DET_SINKPDI_0P 0_TO_0P5 i2c_write8(chg, 0x1E, 0x02) |
|  | DET_SINKPDI _0P5_TO_1P0 | When SrcCap Current is detected 0.5A<=SrcCur<1A | Set input current limit to 0.5A | 84 DET_SINKPDI_0P 5_TO_1P0 i2c_write8(chg, 0x1E, 0x0B) |
| 85 | DET_SINKPDI _1P0_TO_1P5 | When SrcCap Current is detected 1A<=SrcCur<1.5A | Set input current limit to 1.0A | DET_SINKPDI_1P 0_TO_1P5 i2c_write8(chg, 0x1E, 0x15) |

| 86 | DET_SINKPDI _1P5_TO_2P0 | When SrcCap Current is detected 1.5A<=SrcCur<2A | Set input current limit to 1.5A | .event DET_SINKPDI_1P 5_TO_2P0 i2c_write8(chg, 0x1E, 0x1F) .end |
| - | - | - | - | - |
| 87 | DET_SINKPDI _2P0_TO_2P5 | When SrcCap Current is detected 2A<=SrcCur<2.5A | Set input current limit to 2.0A | .event DET_SINKPDI_2P 0_TO_2P5 i2c_write8(chg, 0x1E, 0x29) .end |
| 88 | DET_SINKPDI _2P5_TO_3P0 | When SrcCap Current is detected 2.5A<=SrcCur<3A | Set input current limit to 2.5A | .event DET_SINKPDI_2P 5_TO_3P0 i2c_write8(chg, 0x1E, 0x33) .end |
| 89 | DET_SINKPDI _3P0_TO_3P5 | When SrcCap Current is detected 3A<=SrcCur<3.5A | Set input current limit to 3.0A | .event DET_SINKPDI_3P 0_TO_3P5 i2c_write8(chg, 0x1E, 0x3D) .end |
| 90 | DET_SINKPDI _3P5_TO_4P0 | When SrcCap Current is detected 3.5A<=SrcCur<4A | Set input current limit to 3.5A | .event DET_SINKPDI_3P 5_TO_4P0 i2c_write8(chg, 0x1E, 0x47) .end |
| 91 | DET_SINKPDI _UPPER_4P0 | When SrcCap Current is detected SrcCur>=4A | For the input current limit higher than 4A, set it according to the customer definition | .event DET_SINKPDI_UP PER_4P0 i2c_write8(chg, 0x1E, 0x51) .end |

## Customization Script GUI Interface

Figure 2. Description of Customization Script Generation GUI

<!-- image -->

## Customization Script Download Flowchart

The following flowchart describes the process of using the GUI to edit or create a customization script and convert the script to programmable data in the IC.

Figure 3. Downloading Customization Script

<!-- image -->

## Customization Update Flowchart for MTP

The following flowchart describes the process of updating .cus script in MTP.

Figure 4. Updating Customization Script

<!-- image -->

## OPCode 0x60 - Action MTP Update Flowchart

The following flowchart describes the process of updating action in MTP block.

Figure 5. Updating Action in MTP Block

<!-- image -->

## OPCode Commands

All configuration and control commands to the MAX77958 are sent and received as a packet using an OPCode to identify the packet. The MAX77958 contains a 32-byte buffers for reading and writing OPCode commands.

## Simplified Block Diagram of the OPCode Command Process

Figure 6. OPCode Command Process

<!-- image -->

- 1)  The host AP sends the OPCode Command.
- 2)  The MAX77958 FW processes the received command.
- 3) When the process of the command by the firmware is finished, a USB Type-C Interrupt occurs.
- 4)  MAX77958 sends INT to notify the host AP that the processing of the command was completed.

## OPCode Command Format

Messages sent to the MAX77958

The  0x21  register  requires  an  OPCode  command.  0x22  to  0x41  registers  contain  optional messages written by the user, which should be between 0 and 32 bytes in length. These registers are not cleared automatically, the values remain until they are overwritten with new messages by the application processor. The 0x41 register should contain a last message that is recognizable by the MAX77958.

Example 1: OPCode command that does not have a message register

Write 0x21 register: OPCode command

Write 0x41 register: by default, 0 is recognized by the MAX77958

Example 2: OPCode command that has one message register

Write 0x21 register: OPCode command

Write 0x22 register: optional message

Write 0x41 register: by default, 0 is recognized by the MAX77958

Example 3: OPCode command with two message registers

Write 0x21 register: OPCode command

Write 0x22 register: first message

Write 0x23 register: second message

Write 0x41 register: by default, 0 is recognized by the MAX77958

## Messages received from MAX77958

The 0x51 register contains the OPCode command identifying the message type. 0x52 to 0x71 registers  contain  messages  returned  by  the  MAX77958.  These  registers  are  not  cleared automatically,  values  remain  until  overwritten  with  new  messages  by  the  MAX77958.  After APCmdRes Interrupt occurs, the message returned by the MAX77958 can be read in a flexible from 0 to 32 bytes.

Example 1: OPCode command that has a returned message register

Read 0x51 register: OPCode command returned by MAX77958

Read 0x52 register: message returned by MAX77958

Example 2: OPCode command that has two returned message registers

Read 0x51 register: OPCode command returned by MAX77958

Read 0x52 register: first message returned by MAX77958

Read 0x53 register: second message returned by MAX77958

| ADDR [HEX] | NAME | DEFAULT [HEX] | USB- C TYPE | AP TYPE | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| 0x20 | Reserved | 0x00 | RO | RW | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 |
| 0x21 | AP_DATAOUT0 | 0x00 | RO | RW | AP Request OPCode | AP Request OPCode | AP Request OPCode | AP Request OPCode | AP Request OPCode | AP Request OPCode | AP Request OPCode | AP Request OPCode |
| 0x22 | AP_DATAOUT1 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x23 | AP_DATAOUT2 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x24 | AP_DATAOUT3 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x25 | AP_DATAOUT4 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x26 | AP_DATAOUT5 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x27 | AP_DATAOUT6 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x28 | AP_DATAOUT7 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x29 | AP_DATAOUT8 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x2A | AP_DATAOUT9 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x2B | AP_DATAOUT10 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x2C | AP_DATAOUT11 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x2D | AP_DATAOUT12 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x2E | AP_DATAOUT13 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x2F | AP_DATAOUT14 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x30 | AP_DATAOUT15 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x31 | AP_DATAOUT16 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x32 | AP_DATAOUT17 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x33 | AP_DATAOUT18 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x34 | AP_DATAOUT19 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x35 | AP_DATAOUT20 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x36 | AP_DATAOUT21 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x37 | AP_DATAOUT22 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x38 | AP_DATAOUT23 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |

| 0x39 | AP_DATAOUT24 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| - | - | - | - | - | - | - | - | - | - | - | - | - |
| 0x3A | AP_DATAOUT25 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x3B | AP_DATAOUT26 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x3C | AP_DATAOUT27 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x3D | AP_DATAOUT28 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x3E | AP_DATAOUT29 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x3F | AP_DATAOUT30 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x40 | AP_DATAOUT31 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x41 | AP_DATAOUT32 | 0x00 | RO | RW | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x42- 0x50 | Not used | 0x00 | RO | RO | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 | 0x00 |
| 0x51 | AP_DATAIN0 | 0x00 | RW | RO | MAX77958 Response OPCode | MAX77958 Response OPCode | MAX77958 Response OPCode | MAX77958 Response OPCode | MAX77958 Response OPCode | MAX77958 Response OPCode | MAX77958 Response OPCode | MAX77958 Response OPCode |
| 0x52 | AP_DATAIN1 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x53 | AP_DATAIN2 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x54 | AP_DATAIN3 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x55 | AP_DATAIN4 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x56 | AP_DATAIN5 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x57 | AP_DATAIN6 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x58 | AP_DATAIN7 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x59 | AP_DATAIN8 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x5A | AP_DATAIN9 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x5B | AP_DATAIN10 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x5C | AP_DATAIN11 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x5D | AP_DATAIN12 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x5E | AP_DATAIN13 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x5F | AP_DATAIN14 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x60 | AP_DATAIN15 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x61 | AP_DATAIN16 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x62 | AP_DATAIN17 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x63 | AP_DATAIN18 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x64 | AP_DATAIN19 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x65 | AP_DATAIN20 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x66 | AP_DATAIN21 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x67 | AP_DATAIN22 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x68 | AP_DATAIN23 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x69 | AP_DATAIN24 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x6A | AP_DATAIN25 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x6B | AP_DATAIN26 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x6C | AP_DATAIN27 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x6D | AP_DATAIN28 | 0x00 |  | RO | B7 |  | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x6E | AP_DATAIN29 | 0x00 | RW RW | RO | B7 | B6 B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x6F | AP_DATAIN30 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x70 | AP_DATAIN31 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |
| 0x71 | AP_DATAIN32 | 0x00 | RW | RO | B7 | B6 | B5 | B4 | B3 | B2 | B1 | B0 |

## OPCode Example

This is an example of using OPCode in AP and how to write OPCode.

- A DRP shall transition to either Unattached.SNK or Unattached.SRC.
- Request Sink Mode setting from AP to MAX77958 via Customer Configuration OPCode(0x56)

// I 2 C address, Register Address, OPCode Command

I2C\_WRITE(0x4A, 0x21, 0x56)

// I 2 C address, Register Address, Sink mode only

I2C\_WRITE(0x4A, 0x22, 0x50)

// I 2 C address, Register Address, USB VID 0x0B6A

I2C\_WRITE(0x4A, 0x23, 0x6A)

I2C\_WRITE(0x4A, 0x24, 0x0B)

// I 2 C address, Register Address, USB PID 0x6860

I2C\_WRITE(0x4A, 0x25, 0x60)

I2C\_WRITE(0x4A, 0x26, 0x68)

// I 2 C address, Register Address, SRC PDO voltage 5000mV

I2C\_WRITE(0x4A, 0x27, 0x00)

I2C\_WRITE(0x4A, 0x28, 0x64)

// I 2 C address, Register Address, SRC PDO Max Current 1500mV

I2C\_WRITE(0x4A, 0x29, 0x00)

I2C\_WRITE(0x4A, 0x2A, 0x96)

// I 2 C address, Register Address, End of command

// End of command shall be written to be recognized by MAX77958

I2C\_WRITE(0x4A, 0x41, 0x00)

- MAX77958's firmware sets the Sink Mode only
- TYPE-C FSM of MAX77958 shall set Unattached.SNK
- When APCmdRes Interrupt occurs, AP can check the setting result from 0x52 to 0x71 register.

// Slave address, Register Address, Respond Data

I2C\_READ(0x4A, 0x51, 0x56)

## OPCode Register Information

This is read/write register information of OPCode.

0x01: BC CTRL1 Config Read

| ADDR | BITFIELD | BC_CTRL1 | BC_CTRL1 | BC_CTRL1 | RESET | 0X81 | 0X81 | 0X81 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 |
| 0x51 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 | 0x01 |
| 0x52 | DCDCpl | RSVD | RSVD | RSVD | NikonDet | RSVD | CHGDetMan | CHGDetEn |
| BITFIELD | BITFIELD | BIT | RES ET | DESCRIPTION | DESCRIPTION | DESCRIPTION | DECODE | DECODE |
| DCDCpl | DCDCpl | 7 | 1 | Data Contact | Detection Wait | Time | 0 = 2000ms = 900ms | 0 = 2000ms = 900ms |
| RSVD | RSVD | 6:4 | 0 | Reserved | Reserved | Reserved |  |  |
| Nikon | Detection | 3 | 0 |  |  |  | 0 = Not enabled | 0 = Not enabled |
| RSVD | RSVD |  | 0 | Nikon Charger Detection | Nikon Charger Detection | Nikon Charger Detection | 1 = Enabled | 1 = Enabled |
|  |  | 2 |  | Reserved | Reserved | Reserved |  |  |
| CHGDetMan | CHGDetMan | 1 | 0 | Force Manual Run of Charger Detection, Bit Auto Resets to 0 | Force Manual Run of Charger Detection, Bit Auto Resets to 0 | Force Manual Run of Charger Detection, Bit Auto Resets to 0 | 0 = Not enabled = Request | manual run of |
| CHGDetEn | CHGDetEn | 0 | 1 | Enable Charger Detection | Enable Charger Detection | Enable Charger Detection | charger detection 0 = Not enabled = Enabled, detection runs | charger every time |

0x02: BC CTRL1 Config Write

| ADDR | BITFIELD | BC_CTRL1 | BC_CTRL1 | BC_CTRL1 | RESET | 0X81 | 0X81 | 0X81 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 |
| 0x22 | DCDCpl | RSVD | RSVD | RSVD | NikonDet | RSVD | CHGDetMan | CHGDetEn |
| 0x51 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 | 0x02 |

0x03: BC CTRL2 Config Read

| ADDR | BITFIELD | BC_CTRL2 | BC_CTRL2 | BC_CTRL2 | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x03 | 0x03 | 0x03 | 0x03 | 0x03 | 0x03 | 0x03 | 0x03 |

| 0x51 | 0x03 | 0x03 | 0x03 | 0x03 | 0x03 |
| - | - | - | - | - | - |
| 0x52 | RSVD | RSVD | DNMonEn DPDNMan | DPDrv | DNDrv |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DECODE |
| RSVD | RSVD | 7:6 | 0 | Reserved |  |
|  |  | 5 | 0 | Enable monitor of D- line with VDATREF comparator | 0 = Disabled. DNVDATREF will be set to 0 |
| DNMonEn | DNMonEn |  |  |  | 1 = Enabled |
|  |  | 4 | 0 | DP and DN Manual Control | 0 = Resources on DP and DN are controlled by charger detection (ChgDetEn bit) |
| DPDNMan | DPDNMan |  |  |  | 1 = Drive voltages on DP and DN according to DPDrv and DNDrv values |
|  |  |  |  |  | 0 = Ground (20K resistor to GND) |
| DPDrv | DPDrv | 3:2 | 0 | Force voltage on DP | 1 = 0.6V |
|  |  |  |  |  | 2 = 3.0V |
|  |  |  |  |  | 3 = Open |
|  |  |  |  |  | 0 = Ground (20K resistor |
| DNDrv | DNDrv |  | 1 | Force voltage on DN | to GND) 1 = 0.6V |
|  |  | 1:0 |  |  | 2 = 3.0V |
|  |  |  |  |  | 3 = Open |

## 0x04: BC CTRL2 Config Write

| ADDR | BITFIELD | BC_CTRL2 | BC_CTRL2 | BC_CTRL2 | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 |
| 0x22 | RSVD | RSVD | DNMonEn | DPDNMan | DPDrv | DPDrv | DNDrv | DNDrv |
| 0x51 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 | 0x04 |

## 0x05: Control1 Read

| ADDR | BITFIELD | CONTROL1 | CONTROL1 | CONTROL1 | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 |
| 0x51 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 | 0x05 |
| 0x52 | RSVD | RSVD | COMP2Sw | COMP2Sw | COMP2Sw | COMN1Sw | COMN1Sw | COMN1Sw |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |

| RSVD | 7:6 | 0 | Reserved |  |
| - | - | - | - | - |
| COMP2Sw | 5:3 | 0 | Control of COMP2 Switches | 000 = Open |
| COMP2Sw | 5:3 | 0 | Control of COMP2 Switches | 010 to 111 = Open |
| COMN1Sw | 2:0 | 0 | Control of COMN1 Switches | 000 = Open |
| COMN1Sw | 2:0 | 0 | Control of COMN1 Switches | DN1(USB) 010 to 111 = Open |
| COMN1Sw | 2:0 | 0 | Control of COMN1 Switches |  |

0x06: Control1 Write

| ADDR | BITFIELD | CONTROL1 | CONTROL1 | CONTROL1 | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 |
| 0x22 | RSVD | RSVD | COMP2Sw | COMP2Sw | COMP2Sw | COMN1Sw | COMN1Sw | COMN1Sw |
| 0x51 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 | 0x06 |

0x0B: CC Control1 Read

| ADDR | BITFIELD | CC_CONTROL1 | CC_CONTROL1 | CC_CONTROL1 | RESET | 0X81 | 0X81 | 0X81 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B |
| 0x51 | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B | 0x0B |
| 0x52 | CCVcnEn | CCTry SnkEn | RSVD | CCDbgSrcEn | CCDbgSnkEn | CCAudEn | CCSrcEn | CCSnkEn |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
|  | CCVcnEn | 7 | 1 | Force State of | V CONN | 0 = Force V CONN off (both external boost converter and V CONN switch) | 0 = Force V CONN off (both external boost converter and V CONN switch) | 0 = Force V CONN off (both external boost converter and V CONN switch) |
|  |  |  |  | 1 on | 1 on | = Automatic operation based State Machine | = Automatic operation based State Machine | = Automatic operation based State Machine |
|  |  | 6 | 0 | Allow Transition to TrySnk | Allow Transition to TrySnk | 0 = Try SINK is disabled | 0 = Try SINK is disabled | 0 = Try SINK is disabled |
| CCTrySnkEn | CCTrySnkEn |  |  | States 1 | States 1 | = Try SINK is enabled | = Try SINK is enabled | = Try SINK is enabled |
| RSVD | RSVD | 5 | 0 | Reserved | Reserved |  |  |  |
|  |  | 4 | 0 | Enable Detection of Type-C | Enable Detection of Type-C | 0 = Disabled | 0 = Disabled | 0 = Disabled |
| CCDbgSrcEn | CCDbgSrcEn |  |  | Debug Source Adapter 1 | Debug Source Adapter 1 | = Enabled | = Enabled | = Enabled |
|  |  | 3 | 0 | Enable Detection of Type-C | Enable Detection of Type-C | 0 = Disabled | 0 = Disabled | 0 = Disabled |
| CCDbgSnkEn | CCDbgSnkEn |  |  | Debug Sink Adapter 1 | Debug Sink Adapter 1 | = Enabled | = Enabled | = Enabled |
| CCAudEn | CCAudEn | 2 | 0 | 0 = | 0 = | Disabled | Disabled | Disabled |

|  |  |  | Enable Detection of Type-C Audio Adapter | 1 = Enabled |
| - | - | - | - | - |
| CCSrcEn | 1 | 0 | Enable Detection of Type-C Source Adapter | 0 = Disabled 1 = Enabled |
| CCSnkEn | 0 | 1 | Enable Detection of Type-C Sink Adapter | 0 = Disabled 1 = Enabled |

0x0C: CC Control1 Write

<!-- image -->

| ADDR | BITFIELD | CC_CONTROL1 | CC_CONTROL1 | CC_CONTROL1 | RESET | 0X81 | 0X81 | 0X81 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C |
| 0x22 | CCVcnEn | CCTrySnkEn | RSVD | CCDbgSrcEn | CCDbgSnkEn | CCAudEn | CCSrcEn | CCSnkEn |
| 0x51 | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C | 0x0C |

0x11: CC Control4 Read

| ADDR | BITFIELD | CC_CONTROL4 | CC_CONTROL4 | CC_CONTROL4 | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 |
| 0x51 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 | 0x11 |
| 0x52 | CCVcnOcpEn | RSVD | RSVD | RSVD | RSVD | RSVD | CCDrpPhase | CCDrpPhase |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
| CCVcnOcpEn | CCVcnOcpEn | 7 | 0 | CONN OCP | enable | 0 = V CONN OCP does have impact on V CONN SW and BOOST | 0 = V CONN OCP does have impact on V CONN SW and BOOST | 0 = V CONN OCP does have impact on V CONN SW and BOOST |
| RSVD | RSVD | 6:1 | 0 | Reserved | Reserved |  |  |  |
| CCDrpPhase | CCDrpPhase | 1:0 | 0 | Unattached.SRC |  | 00 = 35% 10 = 45% | 00 = 35% 10 = 45% | 00 = 35% 10 = 45% |

0x12: CC Control4 Write

| ADDR | BITFIELD | CC_CONTROL4 | CC_CONTROL4 | CC_CONTROL4 | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 |
| 0x22 | CCVcnOcpEn | RSVD | RSVD | RSVD | RSVD | RSVD | CCDrpPhase | CCDrpPhase |
| 0x51 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 | 0x12 |

0x23: GPIO Control Read

| ADDR | NAME | GPIO_READ | GPIO_READ | GPIO_READ | RES ET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 |
| 0x51 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 | 0x23 |
| 0x52 | GPIO3 Output | GPIO3 Direction | GPIO2 Output | GPIO2 Direction | GPIO1 Output | GPIO1 Direction | GPIO0 Output | GPIO0 Direction |
| 0x53 | GPIO7 Output | GPIO7 Direction | GPIO6 Output | GPIO6 Direction | GPIO5 Output | GPIO5 Direction | GPIO4 Output | GPIO4 Direction |
| 0x54 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | GPIO8 Output | GPIO8 Direction |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DECODE | DECODE | DECODE | DECODE |
| GPIO3_OUT | GPIO3_OUT | 7 | 0 | GPIO3 Output | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High |
| GPIO3_Direction | GPIO3_Direction | 6 | 0 | GPIO3 Direction | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output |
| GPIO2_OUT | GPIO2_OUT | 5 | 0 | GPIO2 Output | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High |
| GPIO2_Direction | GPIO2_Direction | 4 | 0 | GPIO2 Direction | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output |
|  | GPIO1_OUT | 3 | 0 | GPIO1 Output | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High |
| GPIO1_Direction | GPIO1_Direction | 2 | 0 | GPIO1 Direction | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output |
| GPIO0_OUT | GPIO0_OUT | 1 | 0 | GPIO0 Output | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High | 0 = Low 1 = High |
| GPIO0_Direction | GPIO0_Direction | 0 | 0 | GPIO0 Direction | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output | 0 = Input 1 = Output |
| GPIO7_OUT | GPIO7_OUT | 7 | 0 |  | 0 = Low | 0 = Low | 0 = Low | 0 = Low |
|  |  |  |  | GPIO7 Output | 1 = High | 1 = High | 1 = High | 1 = High |
| GPIO7_Direction | GPIO7_Direction | 6 | 0 |  | 0 = Input | 0 = Input | 0 = Input | 0 = Input |

|  |  |  | GPIO7 Direction | 1 = Output |
| - | - | - | - | - |
| GPIO6_OUT | 5 | 0 | GPIO6 Output | 0 = Low |
| GPIO6_OUT | 5 | 0 | GPIO6 Output | 1 = High |
| GPIO6_Direction | 4 | 0 | GPIO6 Direction | 0 = Input |
| GPIO6_Direction | 4 | 0 | GPIO6 Direction | 1 = Output |
| GPIO5_OUT | 3 | 0 | GPIO5 Output | 0 = Low |
| GPIO5_OUT | 3 | 0 | GPIO5 Output | 1 = High |
| GPIO5_Direction | 2 | 0 | GPIO5 Direction | 0 = Input |
| GPIO5_Direction | 2 | 0 | GPIO5 Direction | 1 = Output |
| GPIO4_OUT | 1 | 0 | GPIO4 Output | 0 = Low |
| GPIO4_OUT | 1 | 0 | GPIO4 Output | 1 = High |
| GPIO4_Direction | 0 | 0 | GPIO4 Direction | 0 = Input |
| GPIO4_Direction | 0 | 0 | GPIO4 Direction | 1 = Output |
| GPIO8_OUT | 1 | 0 | GPIO8 Output | 0 = Low |
| GPIO8_OUT | 1 | 0 | GPIO8 Output | 1 = High |
| GPIO8_Direction | 0 | 0 | GPIO8 Direction | 0 = Input |
| GPIO8_Direction | 0 | 0 | GPIO8 Direction | 1 = Output |

## 0x24: GPIO Control Write

| ADDR | NAME | GPIO_WRITE | GPIO_WRITE | GPIO_WRITE | RESET | RESET |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 |
| 0x22 | GPIO3 Output | GPIO3 Direction | GPIO2 Output | GPIO2 Direction | GPIO1 Output | GPIO1 Direction | GPIO0 Output | GPIO0 Direction |
| 0x23 | GPIO7 Output | GPIO7 Direction | GPIO6 Output | GPIO6 Direction | GPIO5 Output | GPIO5 Direction | GPIO4 Output | GPIO4 Direction |
| 0x24 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | GPIO8 Output | GPIO8 Direction |
| 0x51 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 | 0x24 |

## 0x27: GPIO0 GPIO1 ADC Read

| ADDR | NAME | SBU_READ | SBU_READ | SBU_READ | RESET | 0X00 | 0X00 | 0X00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 |
| 0x51 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 | 0x27 |
| 0x52 | SBU1 | SBU1 | SBU1 | SBU1 | SBU1 | SBU1 | SBU1 | SBU1 |
| 0x53 | SBU2 | SBU2 | SBU2 | SBU2 | SBU2 | SBU2 | SBU2 | SBU2 |

| BITFIELD | BIT | RESET | DESCRIPTION | DECODE |
| - | - | - | - | - |
| SBU1 | 7:0 | 0 | Indicates value on V BUS Input of SBU1 | The value of SBU1 ADC range |
| SBU2 | 7:0 | 0 | Indicates value on V BUS Input of SBU2 | The value of SBU2 ADC range |

## 0x2F: Get Sink Cap

The Get\_Sink\_Cap (get sink capabilities) message can be sent by a port to request the sink capabilities and dual-role power capability of its port partner. The port responds by returning a Sink\_Capabilities message.

| ADDR | BITFIELD | GET_SRC_CAP | GET_SRC_CAP | GET_SRC_CAP | GET_SRC_CAP | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 |  |  |  |  | 0x2F | 0x2F | 0x2F | 0x2F | 0x2F |
| 0x51 |  |  |  |  | 0x2F | 0x2F | 0x2F | 0x2F | 0x2F |
| 0x52 | NumOfPDO | NumOfPDO | NumOfPDO | NumOfPDO | PwrRole | DataRole | RSVD | RSVD | RSVD |
| 0x53 | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] |
| 0x54 | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] |
| 0x55 | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] |
| 0x56 | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
|  | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] |
|  | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] |
|  | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] |
|  | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
| NumOfPDO | NumOfPDO | 7:5 |  | Number of Power Data Objects | Number of Power Data Objects | Number of Power Data Objects |  |  |  |
|  |  | 4 |  | Power Role of Current | Power Role of Current | Power Role of Current | 0 = Sink | 0 = Sink | 0 = Sink |
| PwrRole | PwrRole | 4 |  | Source | Source | Source | 1 = Source | 1 = Source | 1 = Source |
|  |  | 3 |  |  |  |  | 0 = UFP | 0 = UFP | 0 = UFP |
| DataRole | DataRole | 3 |  | Data Role of Current Source | Data Role of Current Source | Data Role of Current Source | 1 = DFP | 1 = DFP | 1 = DFP |
| RSVD | RSVD | 2:0 |  | Reserved | Reserved | Reserved |  |  |  |

## 0x30: Current Src Cap

The PDO is requested by sink and accepted by source among source capabilities.

| ADDR | BITFIELD | CUR_SEL_SRC_CAP | CUR_SEL_SRC_CAP | CUR_SEL_SRC_CAP | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 |
| 0x51 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 | 0x30 |
| 0x52 | RSVD | RSVD | SEL_PDO_POS | SEL_PDO_POS | SEL_PDO_POS | NumOfPDO | NumOfPDO | NumOfPDO |
| 0x53 | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] |
| 0x54 | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] |
| 0x55 | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] |
| 0x56 | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
|  | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] |
|  | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] |
|  | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] |
|  | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
| RSVD | RSVD | 7:6 |  | Reserved | Reserved |  |  |  |
|  |  | 5:3 |  |  |  | 0b : Unselected - Should send request message using OPCODE 0x32, SrcCap Request | 0b : Unselected - Should send request message using OPCODE 0x32, SrcCap Request | 0b : Unselected - Should send request message using OPCODE 0x32, SrcCap Request |
| SEL_PDO_POS | SEL_PDO_POS | 5:3 |  | Position of POD | Position of POD | 1b - 7b : Selected PDO number | 1b - 7b : Selected PDO number | 1b - 7b : Selected PDO number |
| NumOfPDO | NumOfPDO | 2:0 |  | Number of Power Data Objects | Number of Power Data Objects |  |  |  |

## 0x31: Get Source Cap

The Get\_Source\_Cap (get source capabilities) message can be sent by a port to request the source  capabilities  and  dual-role  power  capability  of  its  port  partner.  The  port  responds  by returning a Source\_Capabilities message. The port responds by returning a Source\_Capabilities Message Addr.

| ADDR | BITFIELD | GET_SRC_CAP | GET_SRC_CAP | GET_SRC_CAP | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 |
| 0x51 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 | 0x31 |
| 0x52 | NumOfPDO | NumOfPDO | NumOfPDO | PwrRole | DataRole | RSVD | RSVD | RSVD |

| 0x53 | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] |
| - | - | - | - | - |
| 0x54 | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] |
| 0x55 | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] |
| 0x56 | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
|  | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] |
|  | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] |
|  | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] |
|  | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] |
| BITFIELD | BITFIELD | BIT | DESCRIPTION | DECODE |
| NumOfPDO | NumOfPDO | 7:5 | Number of Power Data Objects |  |
| PwrRole | PwrRole | 4 | Role of | Power Current Source 0 = Sink |
|  |  | 4 | Role of | 1 = Source |
|  |  | 3 | Role of Current | Data Source 0 = UFP |
| DataRole | DataRole | 3 | Role of Current | 1 = DFP |
| RSVD | RSVD | 2:0 |  | Reserved |

## 0x32: Src Cap Request

Send the request message as the response of Source\_Capablities message to port partner.

| ADDR | BITFIELD | SRC_CAP_REQ | SRC_CAP_REQ | SRC_CAP_REQ | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 |
| 0x22 | RSVD | RSVD | RSVD | RSVD | RSVD | Req_PDO_Pos | Req_PDO_Pos | Req_PDO_Pos |
| 0x51 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 | 0x32 |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
| RSVD | RSVD | 7:3 |  | Reserved | Reserved |  |  |  |
| Req_PDO_Pos | Req_PDO_Pos | 2:0 |  | Request Position of POD | Request Position of POD |  |  |  |

## 0x33: Set Src Cap

Set the current device's source capabilities.

| ADDR | BITFIELD | SET_SRC_CAP | SET_SRC_CAP | SET_SRC_CAP | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x33 | 0x33 | 0x33 | 0x33 | 0x33 | 0x33 | 0x33 | 0x33 |
| 0x22 | RSVD | RSVD | RSVD | RSVD | RSVD | NumOfPDO | NumOfPDO | NumOfPDO |
| 0x23 | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] |

| 0x24 | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] |
| - | - | - | - | - | - |
| 0x25 | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] |
| 0x26 | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
|  | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] |
|  | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] |
|  | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] |
|  | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] |
| 0x51 | 0x33 | 0x33 | 0x33 | 0x33 | 0x33 |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DECODE |
| RSVD | RSVD | 7:3 |  | Reserved |  |
| NumOfPDO | NumOfPDO | 2:0 |  | Number of Power Data Objects |  |

## 0x34: Send Get Request

Send the Get request Message and get the response by port partner.

| ADDR | BITFIELD | SEND_GET_REQ |  |  | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
|  | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x34 |  |  |  |  |  |  |  |
| 0x22 | RSVD | RSVD | RSVD | RSVD | RSVD | Req_Msg_Type |  |  |
| 0x23 | ExtDB0 |  |  |  |  |  |  |  |
| 0x24 | ExtDB1 |  |  |  |  |  |  |  |
| 0x51 | 0x34 |  |  |  |  |  |  |  |
| BITFIELD |  | BIT | RESET | DESCRIPTION |  | DECODE |  |  |
| RSVD |  | 7:3 |  | Reserved |  |  |  |  |
| Req_Msg_Type |  | 2:0 | Request | Message | Type | 000 - Get_Source_Cap_Extended 010 - Get_Battery_Cap |  |  |
|  |  |  |  |  |  | 001 - Get_Status |  |  |
| ExtDB0 | 7:0 |  |  | Extended Data (GBCDB, GBSDB, | Block or |  |  |  |
| ExtDB1 | 7:0 |  |  | GMIDB) offset 0 Extended Data Block (GMIDB) offset 1 |  |  |  |  |

## 0x35: Read the Response for Get Request

Read the response for the Get Request message by the port partner.

This OPCode should be used after PDMsg (0x35-0x39) interrupt happens.

| ADDR | READ_GET_REQ_RESP b5 | RESET | RESET | RESET | b6 |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b4 | b3 | b2 | b1 | b0 | 0x21 0x51 | 0x35 | 0x35 |
| RespMsgType | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] | Data Object(s) or Extended Message Header[7:0] |
| Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] | Object(s) or Extended Message Header[15:8] |
| Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
| Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| BIT RESET | DESCRIPTION | DESCRIPTION | DESCRIPTION | DECODE | DESCRIPTION | DESCRIPTION | DESCRIPTION | DESCRIPTION |
|  | Response Message | Response Message | Response Message | Response Message | Response Message | Response Message | Response Message | Response Message |
|  | 0x02 - Battery_Cap | 0x02 - Battery_Cap | 0x02 - Battery_Cap | 0x02 - Battery_Cap | 0x02 - Battery_Cap | 0x02 - Battery_Cap | 0x02 - Battery_Cap | 0x02 - Battery_Cap |
| 0x04 - Manufacturer_Info |  |  |  |  |  |  |  |  |
| Message Data Length Bytes except Message | Header | Header | Header | Header | Header | Header | Header | Header |

## 0x36: Send Get Response

Send the response for Get Request message to port partner.

| ADDR | BITFIELD | SEND_GET_RESP | SEND_GET_RESP | SEND_GET_RESP | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x36 | 0x36 | 0x36 | 0x36 | 0x36 | 0x36 | 0x36 | 0x36 |
| 0x22 | RespMsgType | RespMsgType | RespMsgType | MsgDataLen | MsgDataLen | MsgDataLen | MsgDataLen | MsgDataLen |
| 0x23 | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] |
| 0x24 | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] |
| 0x25 | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |

| 0x26 |  |  | Data Object(s) or Data | Data Object(s) or Data |
| - | - | - | - | - |
| 0x27 |  |  | Data Object(s) or Data | Data Object(s) or Data |
| 0x28 |  |  | Data Object(s) or Data | Data Object(s) or Data |
| 0x29 |  |  | ••••••••••••• | ••••••••••••• |
| 0x2A |  |  | Data Object(s) or Data | Data Object(s) or Data |
|  |  |  | Data Object(s) or Data | Data Object(s) or Data |
|  |  |  | Data Object(s) or Data | Data Object(s) or Data |
|  |  |  | Data Object(s) or Data | Data Object(s) or Data |
| 0x51 |  |  | 0x36 |  |
| BITFIELD | BIT | RESET | DESCRIPTION | DECODE |
|  | 7:5 |  | Response Message Type | 0x00 - Source_Cap_Extended |
|  |  |  |  | 0x01 - Status |
| RespMsgType | RespMsgType |  |  | 0x02 - Battery_Cap |
|  |  |  |  | 0x03 - Battery_Status |
|  |  |  |  | 0x04 - Manufacturer_Info |
| MsgDataLen | 4:0 |  | Message Data Length Bytes except Message Header |  |

## 0x37: Send Swap Request

Send the Swap Request message to port partner.

| ADDR | NAME | SWAP_REQ | SWAP_REQ | SWAP_REQ | SWAP_REQ | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 |
| 0x22 |  |  |  |  |  |  |  | Swap_Name | Swap_Name |
| 0x51 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 | 0x37 |
| 0x52 | Result | Result | Result | Result | Result | Result | Result | Result | Result |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE | DECODE |
|  |  | 1:0 |  |  |  | 0x00 : N/A | 0x00 : N/A | 0x00 : N/A | 0x00 : N/A |
|  |  | 1:0 |  |  |  | 0x01 : DR SWAP | 0x01 : DR SWAP | 0x01 : DR SWAP | 0x01 : DR SWAP |
| Swap_Name | Swap_Name | 1:0 |  |  |  | 0x02 : PR SWAP | 0x02 : PR SWAP | 0x02 : PR SWAP | 0x02 : PR SWAP |
|  |  | 1:0 |  |  |  | 0x03 : V CONN SWAP | 0x03 : V CONN SWAP | 0x03 : V CONN SWAP | 0x03 : V CONN SWAP |
|  |  | 7:0 |  |  |  | 0x00 : Wait | 0x00 : Wait | 0x00 : Wait | 0x00 : Wait |
|  |  | 7:0 |  |  |  | 0x01 : Accepted from port partner | 0x01 : Accepted from port partner | 0x01 : Accepted from port partner | 0x01 : Accepted from port partner |
| Result | Result | 7:0 |  |  |  | 0x02 : Rejected from port partner | 0x02 : Rejected from port partner | 0x02 : Rejected from port partner | 0x02 : Rejected from port partner |
|  |  | 7:0 |  |  |  | 0xFA : Not Support | 0xFA : Not Support | 0xFA : Not Support | 0xFA : Not Support |

| 0xFC : No Connection |
| - |
| 0xFD : Already Running |
| 0xFE : Moisture detection is enabled |
| 0xFF : Fail to send request |

## 0x38: Send Swap Response

Set the Swap Response for the Swap Request message.

| ADDR | NAME | SWAP_REQ_RESPONSE | SWAP_REQ_RESPONSE | SWAP_REQ_RESPONSE | RESET | 0x00 | 0x00 | 0x00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 |
| 0x22 |  |  | PR_SWP_Resp | PR_SWP_Resp | DR_SWP_Resp | DR_SWP_Resp | V CONN _SWP_Resp | V CONN _SWP_Resp |
| 0x51 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 | 0x38 |
| BITFIELD |  | BIT | RESET | DESCRIPTION | DECODE | DECODE | DECODE | DECODE |
| PR_SWP_Resp |  | 5:4 |  | Response of PR Swap | 0x00 : Accept Sink Role, Reject Source Role 0x01 : Role 0x02 : | Accept Source Accept Dual | Role, Role (Sink | Reject Sink |

## 0x3A: APDO SrcCap Request

| ADDR | NAME | APDO_SRCCAP_REQUEST | APDO_SRCCAP_REQUEST | APDO_SRCCAP_REQUEST | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x3A | 0x3A | 0x3A | 0x3A | 0x3A | 0x3A | 0x3A | 0x3A |
| 0x22 | REQ_APDO_POS | REQ_APDO_POS | REQ_APDO_POS | REQ_APDO_POS | REQ_APDO_POS | REQ_APDO_POS | REQ_APDO_POS | REQ_APDO_POS |
| 0x23 | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW |
| 0x24 | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH |

| 0x25 | RSVD | OPERATING_CURRENT | OPERATING_CURRENT | OPERATING_CURRENT | OPERATING_CURRENT |
| - | - | - | - | - | - |
| 0x51 | 0x3A | 0x3A | 0x3A | 0x3A | 0x3A |
| 0x52 Result | 0x52 Result | 0x52 Result | 0x52 Result | 0x52 Result | 0x52 Result |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DECODE |
| REQ_APDO_POS | REQ_APDO_POS | 7:0 |  | Request Position of PDO | PDO Position |
|  |  | 7:0 |  | Low bit of | 0x0000 = Min Output Voltage |
|  |  | 7:0 |  |  | 0x0001 = 20mV (Low 0x01, High 0x00) |
|  |  | 7:0 |  |  | 0x0002 = 40mV (Low 0x02, High 0x00) |
|  |  | 7:0 |  |  | 0x0003 = 60mV |
| OUTPUT_VOLTAGE_LOW | OUTPUT_VOLTAGE_LOW | 7:0 |  | Output Voltage | 0x0004 = 80mV |
|  |  | 7:0 |  |  | 0x0005 = 100mV |
|  |  | 7:0 |  |  | … |
|  |  | 7:0 |  |  | 0x00FA = 5000mV (Low 0xFA, High 0x00) |
|  |  | 7:0 |  |  | … |
|  |  | 7:0 |  | High bit of Output Voltage | 0x01C2 = 9000mV (Low 0xC2, High 0x01) |
| OUTPUT_VOLTAGE_HIGH | OUTPUT_VOLTAGE_HIGH | 7:0 |  |  | … |
|  |  | 7:0 |  |  | 0x03E8 = 20000mV (Low 0xE8, High 0x03) |
|  |  | 7:0 |  |  | 0x00 = Max Operating Current |
|  |  | 7:0 |  |  | 0x01 = 50mA |
|  |  | 7:0 |  |  | 0x02 = 100mA |
|  |  | 7:0 |  |  | 0x03 = 150mA |
|  |  | 7:0 |  |  | … |
|  |  | 7:0 |  |  | 0x1E = 1500mA |
| OPERATING_CURRENT | OPERATING_CURRENT | 7:0 |  | Operate Current | … |
|  |  | 7:0 |  |  | 0x28 = 2000mA |
|  |  | 7:0 |  |  | … |
|  |  | 7:0 |  |  | 0x3C = 3000mA |
|  |  | 7:0 |  |  | … |
|  |  | 7:0 |  |  | 0x7C = 6200mA |
|  |  | 7:0 |  |  | 0x7D - 0xFF = Reserved |

| Result | 7:0 | Result | 0x00 = Sent APDO Request Message |
| - | - | - | - |
| Result | 7:0 | Result | 0x01 = Error, Invalid APDO Position |
| Result | 7:0 | Result | 0x02 = Error, Invalid Output Voltage |
| Result | 7:0 | Result | 0x03 = Error, Invalid Operating Current |
| Result | 7:0 | Result | 0x04 = Error, PPS Function Off |
| Result | 7:0 | Result | 0x05 = Error, Not in SNK Ready State |
| Result | 7:0 | Result | 0x06 = Error, PD 2.0 Contract |
| Result | 7:0 | Result | 0x07 = Error, SinkTxNg |

## 0x3C: Set PPS

| ADDR | NAME | SET_PPS | SET_PPS | SET_PPS | RESET | 0x00 | 0x00 | 0x00 |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C |
| 0x22 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | PPS On |
| 0x23 | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW | DEFAULT_OUTPUT_VOLTAGE_LOW |
| 0x24 | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH | DEFAULT_OUTPUT_VOLTAGE_HIGH |
| 0x25 | RSVD | DEFAULT_OPERATING_CURRENT | DEFAULT_OPERATING_CURRENT | DEFAULT_OPERATING_CURRENT | DEFAULT_OPERATING_CURRENT | DEFAULT_OPERATING_CURRENT | DEFAULT_OPERATING_CURRENT | DEFAULT_OPERATING_CURRENT |
| 0x51 | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C | 0x3C |
| 0x52 | Result | Result | Result | Result | Result | Result | Result | Result |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DECODE | DECODE | DECODE | DECODE |
|  | AGE_LOW | 7:0 |  | Default Voltage | 0x0000 = Min Output Voltage | 0x0000 = Min Output Voltage | 0x0000 = Min Output Voltage | 0x0000 = Min Output Voltage |
|  |  |  |  |  | 0x0001 = 20mV (Low 0x01, High 0x00) | 0x0001 = 20mV (Low 0x01, High 0x00) | 0x0001 = 20mV (Low 0x01, High 0x00) | 0x0001 = 20mV (Low 0x01, High 0x00) |
|  |  |  |  |  | 0x0002 = 40mV (Low 0x02, High 0x00) | 0x0002 = 40mV (Low 0x02, High 0x00) | 0x0002 = 40mV (Low 0x02, High 0x00) | 0x0002 = 40mV (Low 0x02, High 0x00) |
| DEFAULT_OUTPUT_VOLT | DEFAULT_OUTPUT_VOLT |  |  | Low bit of Output | 0x0003 = 60mV | 0x0003 = 60mV | 0x0003 = 60mV | 0x0003 = 60mV |
|  |  |  |  |  | 0x0004 = 80mV | 0x0004 = 80mV | 0x0004 = 80mV | 0x0004 = 80mV |
|  |  |  |  |  | 0x0005 = 100mV | 0x0005 = 100mV | 0x0005 = 100mV | 0x0005 = 100mV |
|  |  |  |  |  | … | … | … | … |
| DEFAULT_OUTPUT_VOLT AGE_HIGH | DEFAULT_OUTPUT_VOLT AGE_HIGH | 7:0 |  |  | 0x00FA = 5000mV (Low 0xFA, High 0x00) | 0x00FA = 5000mV (Low 0xFA, High 0x00) | 0x00FA = 5000mV (Low 0xFA, High 0x00) | 0x00FA = 5000mV (Low 0xFA, High 0x00) |

|  |  | High bit of Default Output Voltage | … |
| - | - | - | - |
|  |  | High bit of Default Output Voltage | 0x01C2 = 9000mV (Low 0xC2, High 0x01) |
|  |  | High bit of Default Output Voltage | … |
|  |  | High bit of Default Output Voltage | 0x03E8 = 20000mV (Low 0xE8, High 0x03) |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x00 = Max Operating Current, |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x01 = 50mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x02 = 100mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x03 = 150mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | … |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x1E = 1500mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | … |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x28 = 2000mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | … |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x3C = 3000mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | … |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x7C = 6200mA |
| DEFAULT_OPERATING_C URRENT | 0 | Default Operate Current | 0x7D - 0xFF = Reserved |
| Result | 0 | Result | 0x00 = PPS Off |
| Result | 0 | Result | 0x01 = PPS On |
| Result | 0 | Result | 0x06 = DP Configured State |

## 0x3E: SNK PDO Request

| ADDR | BITFIELD | SNK_PDO_REQUEST_READ | SNK_PDO_REQUEST_READ | SNK_PDO_REQUEST_READ | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E |
| 0x22 | Read SNK PDO | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x51 | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E | 0x3E |
| 0x52 | Number of PDOs | Number of PDOs | Number of PDOs | Number of PDOs | Number of PDOs | Number of PDOs | Number of PDOs | Number of PDOs |
| 0x53 | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] |
| 0x54 | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] |
| 0x55 | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] |
| 0x56 | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] |
| ••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• |
|  | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] |

|  | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] |
| - | - | - | - | - |
|  | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] |
|  | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] |
| BITFIELD BIT | BITFIELD BIT | RESET | DESCRIPTION | DECODE |
| RSVD | 6:0 |  | Reserved |  |
| Read SNK PDO | 7 |  | Read SNK PDO | 0x0 = RAM |
| Read SNK PDO |  |  | Read SNK PDO | 0x1 = MTP |

## 0x3F: SNK PDO Set

The maximum SNK PDO number is 5.

| ADDR | BITFIELD | SNK_PDO_SET_SET | SNK_PDO_SET_SET | SNK_PDO_SET_SET | SNK_PDO_SET_SET | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - | - |
|  | b7 | b6 | b5 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F |
| 0x22 | Write SNK PDO | RSVD | RSVD | RSVD | RSVD | RSVD | NumOfPDO | NumOfPDO | NumOfPDO |
| 0x23 | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] | PDO1[7:0] |
| 0x23 | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] | PDO1[15:8] |
| 0x24 | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] | PDO1[23:16] |
| 0x25 | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] | PDO1[31:24] |
| 0x26 | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• | •••••••• |
| ••• | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] | PDOx[7:0] |
|  | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] | PDOx[15:8] |
|  | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] | PDOx[23:16] |
|  | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] | PDOx[31:24] |
| 0x51 | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F | 0x3F |
| 0x52 | Write SNK PDO | RSVD | RSVD | RSVD | RSVD | RSVD | NumOfPDO | NumOfPDO | NumOfPDO |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
| Write SNK PDO | Write SNK PDO | 7 |  | Write SNK PDO | Write SNK PDO | Write SNK PDO | 0x0 = RAM 0x1 = MTP | 0x0 = RAM 0x1 = MTP | 0x0 = RAM 0x1 = MTP |
| RSVD | RSVD | 6:3 |  | Reserved | Reserved | Reserved |  |  |  |
| NumOfPDO | NumOfPDO | 2:0 |  | Number of Power Data Objects | Number of Power Data Objects | Number of Power Data Objects |  |  |  |

## 0x4A: Get PD Message

Get sent or received PD message.

| ADDR | BITFIELD | GETPDMSG | GETPDMSG | GETPDMSG | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A |
| 0x22 |  |  |  |  |  |  |  | RX/TX |
| 0x51 | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A | 0x4A |
| 0x52 | RX/TX | MsgType | MsgType | MsgDataLen | MsgDataLen | MsgDataLen | MsgDataLen | MsgDataLen |
| 0x53 | MsgHeader[7:0] | MsgHeader[7:0] | MsgHeader[7:0] | MsgHeader[7:0] | MsgHeader[7:0] | MsgHeader[7:0] | MsgHeader[7:0] | MsgHeader[7:0] |
| 0x54 | MsgHeader[15:8] | MsgHeader[15:8] | MsgHeader[15:8] | MsgHeader[15:8] | MsgHeader[15:8] | MsgHeader[15:8] | MsgHeader[15:8] | MsgHeader[15:8] |
| 0x55 | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] | Data Objcet(s) or Extended Message Header[7:0] |
| 0x56 | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] | Data Object(s) or Extended Message Header[15:8] |
| 0x57 | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| 0x58 | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| 0x59 | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| 0x5A | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
|  | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
|  | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
|  | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
|  | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data | Data Object(s) or Data |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
|  | RX/TX | 7 |  | RX or TX Message | RX or TX Message | 0b = RX Message = TX | Message | 0b = RX Message = TX |
|  |  | 6:5 |  | Message | Type | 00b = Control Message | 00b = Control Message | 00b = Control Message |
| MsgType | MsgType |  |  |  |  |  |  |  |
| MsgDataLen | MsgDataLen | 4:0 |  | Message Data Length Bytes except Message | Message Data Length Bytes except Message |  |  |  |

0x55: Customer Configuration Read

| ADDR | BITFIELD | CUSTOM_CONFIG_IN FO | CUSTOM_CONFIG_IN FO | CUSTOM_CONFIG_IN FO | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
|  | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 |
| 0x51 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 |

| 0x52 | Moisture Detection | Memory Update | TypeC_State | TrySNKMode | AudioAcc | DbgTargetSNK | DbgTargetSRC |
| - | - | - | - | - | - | - | - |
| 0x53 | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] |
| 0x54 | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] |
| 0x55 | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] |
| 0x56 | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] |
| 0x57 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x58 | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] |
| 0x59 | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] |
| 0x5A | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] |
| 0x5B | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] |
| 0x5C | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x5D | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x5E | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x5F | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x60 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x61 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x62 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x63 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x64 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x65 | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] |
| 0x66 | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] |
| 0x67 | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] |
| 0x68 | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DECODE | DECODE | DECODE |
| DbgTargetSRC | DbgTargetSRC | 0 | 0 | Debug Target Source Mode | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable |
| DbgTargetSNK | DbgTargetSNK | 1 | 0 | Debug Target Sink Mode | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable |
| AudioAcc | AudioAcc | 2 | 0 | Audio Accesory Mode | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable |
| TrySNKMode | TrySNKMode | 3 | 0 | CC Try SNK Mode | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable | 0 = Disable 1 = Enable |
|  | TypeC_State | 5:4 | 2 | TypeC State Machine | 0 = SRC 1 = SNK 2 = DRP | 0 = SRC 1 = SNK 2 = DRP | 0 = SRC 1 = SNK 2 = DRP |
| Memory Update | Memory Update | 6 | 0 | Apply MTP Memory | 0 = RAM | 0 = RAM | 0 = RAM |
| Moisture Detection | Moisture Detection |  |  |  | 1 = Update Customer Configuration Area of Memory 0 = Disable 1 = Enable | 1 = Update Customer Configuration Area of Memory 0 = Disable 1 = Enable | 1 = Update Customer Configuration Area of Memory 0 = Disable 1 = Enable |
|  |  | 7 | 0 | Enable Moisture Detection |  |  |  |

| VID | 15:0 | 0B6A | Custom VID |  |
| - | - | - | - | - |
| PID | 15:0 | 6860 | Custom PID |  |
| SRC_PDO_V | 15:0 | 64 | SRC PDO Voltage Output voltage in units of 50mV. Valid values are 0-400 (0-20000 mV). | Valid range is 0~5000mV (in 50mV step). |
| SRC_PDO_MaxI | 15:0 | 96 | SRC PDO Max Current PDO Type is set to 0 (fixed), or 2 (variable), then this field represents the maximum operating current in units of 10mA. If PDO Type is not set to 0 (fixed), 2 (variable), or 3 (PPS), then this field shall be ignored by testers. | Valid range is 0~5000mA (in 10mA step). |
| SID1 | 7:0 | 69 | I 2 C Slave Address 1 |  |
| SID1 | 7:0 | 69 | Used when defining dev_map in customization command on GUI. (.dev_map chg 0) |  |
| SID2 | 7:0 | 69 | I 2 C Slave Address 2 |  |
| SID2 | 7:0 | 69 | Used when defining dev_map in customization command on GUI. (.dev_map chg 1) |  |
| SID3 | 7:0 | 35 | I 2 C Slave |  |
| SID3 | 7:0 | 35 | Address 3 Used when defining dev_map in customization command on |  |
| SID4 | 7:0 | 28 | chg 2) I 2 C Slave Address 4 |  |

| Used when defining dev_map in customization command on GUI. (.dev_map chg 3) |
| - |

0x56: Customer Configuration Write

| ADDR | BITFIELD | CUSTOM_CONFIG_INFO | CUSTOM_CONFIG_INFO | CUSTOM_CONFIG_INFO | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x56 | 0x56 | 0x56 | 0x56 | 0x56 | 0x56 | 0x56 | 0x56 |
| 0x22 | Moisture Detection | Memory Update | TypeC_State | TypeC_State | TrySNKMode | AudioAcc | DbgTarget SNK | DbgTarget SRC |
| 0x23 | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] | VID[7:0] |
| 0x24 | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] | VID[15:8] |
| 0x25 | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] | PID[7:0] |
| 0x26 | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] | PID[15:8] |
| 0x27 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x28 | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] | SRC_PDO_V[7:0] |
| 0x29 | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] | SRC_PDO_V[15:8] |
| 0x2A | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] | SRC_PDO_MaxI[7:0] |
| 0x2B | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] | SRC_PDO_MaxI[15:8] |
| 0x2C | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x2D | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x2E | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x2F | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x30 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x32 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x33 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x34 | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD | RSVD |
| 0x35 | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] | SID1[7:0] |
| 0x36 | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] | SID2[7:0] |
| 0x37 | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] | SID3[7:0] |
| 0x38 | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] | SID4[7:0] |
| 0x51 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 | 0x55 |

0x64: Set GPIO7 and GPIO8 as Interrupt

| ADDR | BITFIELD | GPIO7_GPIO8_INT_SET_REQ | GPIO7_GPIO8_INT_SET_REQ | GPIO7_GPIO8_INT_SET_REQ | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
| ADDR | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 |
| 0x22 | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT |
| 0x51 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 | 0x64 |
| 0x52 | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT | ReqGPIOSetINT |
| 0x53 | Result | Result | Result | Result | Result | Result | Result | Result |
| BITFIELD | BITFIELD | BIT | RESET | DESCRIPTION | DESCRIPTION | DECODE | DECODE | DECODE |
|  |  | 7:0 |  |  |  | 0x07 = Set GPIO7 as Interrupt. | 0x07 = Set GPIO7 as Interrupt. | 0x07 = Set GPIO7 as Interrupt. |
| ReqGPIOSetINT | ReqGPIOSetINT | 7:0 |  |  |  | 0x08 = Set GPIO8 as Interrupt. | 0x08 = Set GPIO8 as Interrupt. | 0x08 = Set GPIO8 as Interrupt. |
|  |  | 7:0 |  |  |  | 0x0F = Set GPIO7 and GPIO8 as Interrupt. | 0x0F = Set GPIO7 and GPIO8 as Interrupt. | 0x0F = Set GPIO7 and GPIO8 as Interrupt. |
| Result | Result | 7:0 |  | Result of request to set | Result of request to set | 0x00 = Success | 0x00 = Success | 0x00 = Success |
|  |  | 7:0 |  | GPIO as an interrupt. | GPIO as an interrupt. | 0xFF = Fail | 0xFF = Fail | 0xFF = Fail |

0x85: Master I 2 C Control Read

| ADDR | NAME | MASTER_I2C_READ | MASTER_I2C_READ | MASTER_I2C_READ | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
|  | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 |
| 0x22 | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] |
| 0x23 | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] |
| 0x24 | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] |
| 0x51 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 | 0x85 |
| 0x52 | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] |
| 0x53 | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] |
| 0x54 | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] |
| 0x55 | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] |
| 0x56 | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] |
| 0x57 | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] |
| 0x58 | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
| 0x63 | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] |
| 0x64 | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] |
| 0x65 | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] |

| BITFIELD | BIT | RESET | DESCRIPTION | DECODE |
| - | - | - | - | - |
| SID | 7:0 |  | Slave Address | Slave Address |
| REG | 7:0 |  | Register | Indicate the read register |
| LEN | 7:0 |  | Length | Length for the read register |
| Data0 | 7:0 |  | Read Data | 1st Read Data |
| Data1 | 7:0 |  | Read Data | 2nd Read Data |
| Data2 | 7:0 |  | Read Data | 3rd Read Data |
| Data3 | 7:0 |  | Read Data | 4th Read Data |
| ••• |  |  | ••• | ••• |
| Data14 | 7:0 |  | Read Data | 15th Read Data |
| Data15 | 7:0 |  | Read Data | 16th Read Data |
| Data16 | 7:0 |  | Read Data | 17th Read Data |

## 0x86: Master I 2 C Control Write

| ADDR | NAME | MASTER_I2C_WRITE | MASTER_I2C_WRITE | MASTER_I2C_WRITE | RESET |  |  |  |
| - | - | - | - | - | - | - | - | - |
|  | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| 0x21 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 |
| 0x22 | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] | SID[7:0] |
| 0x23 | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] | REG[7:0] |
| 0x24 | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] | LEN[7:0] |
| 0x25 | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] | Data0[7:0] |
| 0x26 | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] | Data1[7:0] |
| 0x27 | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] | Data2[7:0] |
| 0x28 | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] | Data3[7:0] |
| ••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• | ••••••••••••• |
| 0x33 | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] | Data14[7:0] |
| 0x34 | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] | Data15[7:0] |
| 0x35 | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] | Data16[7:0] |
| 0x51 |  |  |  |  |  |  |  |  |
|  | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 | 0x86 |

## Firmware Update

The firmware can be updated through the AP, MAX77958 GUI, or MAX77958 dongle board.

## Firmware Update through AP

At boot time, the AP compares the firmware version within the hex file to the target to determine if the firmware needs to be updated.

## Firmware Update Flowchart

Figure 7. Flowchart for Firmware Update

<!-- image -->

Issues with RAM, decrypting data, or MTP read/write operations can prevent Secure FW mode from proceeding.

## Firmware Update through GUI Interface

1. Select Firmware Update Menu on GUI.
2. Firmware Version verification.

Figure 8. How to Update Firmware

<!-- image -->

The firmware version updated from 06.41 to 06.46.

Figure 9. How to Verify Firmware Version

<!-- image -->

©2024 by Analog Devices, Inc. All rights reserved. Information in this publication concerning the devices, applications, or technology described is intended to suggest possible uses and may be superseded. ANALOG DEVICES, INC. DOES NOT ASSUME LIABILITY FOR OR PROVIDE A REPRESENTATION OF ACCURACY OF THE INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED IN THIS DOCUMENT. ADI ALSO DOES NOT ASSUME LIABILITY FOR INTELLECTUAL PROPERTY INFRINGEMENT RELATED IN ANY MANNER TO USE OF INFORMATION, DEVICES, OR TECHNOLOGY DESCRIBED HEREIN OR OTHERWISE. The information contained within this document has been verified according to the general principles of electrical and mechanical engineering or registered trademarks of Analog Devices, Inc. All other product or service names are the property of their respective owners.