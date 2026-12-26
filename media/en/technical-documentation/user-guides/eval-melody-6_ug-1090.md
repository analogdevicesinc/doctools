<!-- lastmod 2018-02-07 -->
<!-- image -->

## EVAL-MELODY-6 User Guide UG-1090

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## The EVAL-MELODY-6 Evaluation Board

## GENERAL DESCRIPTION

The EVAL-MELODY-6 evaluation board is a platform that allows users to evaluate Analog Devices products intended for decoding high quality digital audio signals.

The EVAL-MELODY-6 evaluation board provides a Blackfin® ADSP-BF524 processor for system control and a SHARC® ADSP21584KBCZ-4A dual core SHARC+ digital signal processor for audio decoding. This evaluation board also includes Highbandwidth Digital Content Protection (HDCP) 1.4 technology. To order this evaluation board, the user must be licensed for the HDCP 1.4 technology.

Full specifications for the ADSP-21584 and the ADSP-BF524 are listed in the ADSP-21584 data sheet and the ADSP-BF524 data sheet available from Analog Devices and should be consulted in conjunction with this user guide when using the evaluation board.

## FEATURES

HDMI input and output with HDCP 1.4 technology support Audio decoding and processing using the ADSP-21584 Differential line level analog audio output

## ADDITIONAL EQUIPMENT

Analog Devices, Inc., ICE-2000 USB to JTAG adapter (required for updating the ADSP-21584 firmware) 1 to 3 DB25 to RCA cables, such as the CS-2436-06 from Infinite Cables Straight through serial cable: DB9 (required for updating the ADSP-BF524 firmware)

## SOFTWARE NEEDED

[PC with a licensed copy of CrossCore Embedded Studio](http://www.analog.com/cces?doc=eval-melody-6_ug-1090.pdf)

Rev. 2.2.0 for the Windows® (required for updating the ADSP-21584 firmware)

Xilinx® Platform Cable USB and associated software needed to program the Xilinx XC2C256 CPLD

## EVAL-MELODY-6 EVALUATION BOARD PHOTOGRAPH

Figure 1.

<!-- image -->

15370-001

## UG-1090

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Additional Equipment ..................................................................... 1 |
| Software Needed............................................................................... 1 |
| General Description......................................................................... 1 |
| EVAL-MELODY-6 Evaluation Board Photograph....................... 1 |

## REVISION HISTORY

2/2017-Revision 0: Initial Version

| Revision History................................................................................2 |
| - |
| Evaluation Board Hardware.............................................................3 |
| Evaluation Board Software...............................................................5 |
| Related Links......................................................................................6 |

Related Links  ......................................................................................6

## EVALUATION BOARD HARDWARE

A block diagram of the EVAL-MELODY-6 platform is shown in Figure 2. The ADV7625 provides the digital audio input and the AD1939 handles the digital audio output. The evaluation board hardware components are described in Table 1.

Figure 3. Assembly Drawing (Top Side) of the EVAL-MELODY-6 Printed Circuit Board (PCB)

<!-- image -->

Table 1. Evaluation Board Hardware Components

| Reference Designator | Function | Description |
| - | - | - |
| J17 | Power connector | J17 is where the 5V at 3.6 A power supply is connected. |
| SW7 | ADSP-BF524 reset | This push button switch resets the ADSP-BF524 processor. |
| SW1 | ADSP-21584 reset | This push button switch resets the ADSP-21584 processor. |
| P5 | RS-232 port | RS-232 interface for ADSP-BF524 or ADSP-21584 (configurable). A straight through serial cable must be connected between a PC and this port to update the firmware for the ADSP-BF524. |
| P3 | ADSP-BF524USB port | Unused at this time. |
| J16 | ADSP-BF524 JTAG | AnICE-2000 JTAG emulator can be connected here to restore the ADSP-BF524 bootloader (u-boot) or to step through the ADSP-BF524 source code. |
| P6 | ADSP-21584 JTAG | An ICE-2000 JTAG emulator can be connected here to program the ADSP-21584 flash or to step through ADSP-21584 source code. |
| J7 | HDMIInput 1 (RXA) | HDMI connector for receiving audio and video over HDMI (from a Blu-ray player, for example). |
| J6 | HDMIInput 2 (RXB) | Unused. |
| J5 | HDMIInput 3 (RXC) | Unused. |
| J1 | HDMIInput t 4 (RXD) | Unused. |
| J2 | HDMIInput 5 (RXE) | Unused. |
| J4 | HDMIOutput 1 (TXA) | HDMI connector for transmitting audio and video over HDMI (to a TV, for example). |
| J3 | HDMIOutput 2 (TXB) | Unused. |
| D10 | ADSP-BF524 LED | Indicates status of ADSP-BF524 (flashes when firmware is running). |
| D13 | ADSP-21584 LED 1 | ADSP-21584 status LED 1 (functionality depends on software). |
| D14 | ADSP-21584 LED 2 | ADSP-21584 status LED 2 (functionality depends on software). |
| D12 | ADSP-21584 fault | If lit, this LED indicates that the ADSP-21584 has experienced a system fault. |
| P4 | Output 1 to Output 8 | DB25 female connector containing differential line level analog audio outputs (P4 Channel 1 to Channel 8). |
| P1 | Output 9 to Output 16 | Unused. |
| P2 | Output 17 to Output 24 | Unused. |

## EVALUATION BOARD SOFTWARE

The software on the EVAL-MELODY-6 evaluation board consists of firmware and a configuration code running on three devices:

- ADSP-BF524 application processor (U67)
- ADSP-21584 audio processor (U35)
- Xilinx XC2C256 CPLD (U28)

For the evaluation board to work correctly, all three devices must be configured for the desired application. The software and full documentation package for this evaluation board must be requested through the software request form (SRF) process on the Analog Devices website. For additional options, contact a local Analog Devices sales or distribution representative.

The software passes  video from RXA to TXA, processes the extracted audio in ADSP-21584, and the line level analog audio output is available on Connector P4 (Channel 1 to Channel 8). It is recommended to purchase the CS-2436-06 from Infinite Cables as its RCA cables are labeled with the channel number.

## RELATED LINKS

| Resource | Description |
| - | - |
| ADSP-21584 | SHARC+ Dual Core DSP with ARMCortex-A5 |
| ADSP-BF524 | Blackfin Embedded Processor |

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device .  Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONL Y. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to  ADI the Evaluation  Board  at  that time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2017  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG15370-0-2/17(0)

<!-- image -->