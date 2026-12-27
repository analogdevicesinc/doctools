<!-- lastmod 2025-07-16 -->
<!-- image -->

## Evaluating the AD8370, 750MHz Digitally Controlled Variable Gain Amplifier

## FEATURES

- Full featured evaluation board for the AD8370-ACE-EVALZ
- Single supply operation
- Easy to use interface with Analysis | Control | Evaluation (ACE) Software

## EQUIPMENT NEEDED

- 5V DC power supply
- [EVAL-SDP-CS1Z (SDP-S)](https://www.analog.com/SDP-S)
- Signal generator
- Spectrum analyzer
- Microsoft Windows PC with a USB port

## DOCUMENTS NEEDED

- AD8370 data sheet

## SOFTWARE NEEDED

- ACE software
- ACE AD8370 plug-in software

## GENERAL DESCRIPTION

The AD8370-ACE-EVALZ evaluation board allows the manual control of the AD8370 through the USB port on a Microsoft ® Windows ® PC via a SDP-S interface board.

Additional information on the AD8370 is provided in the AD8370 data sheet. Consult the data sheet in conjunction with this user guide when using the AD8370-ACE-EVALZ evaluation board.

## EVALUATION BOARD PHOTOGRAPH

Figure 1. Evaluation Board Photograph

<!-- image -->

## TABLE OF CONTENTS

| Features................................................................ | 1 |
| - | - |
| Equipment Needed................................................1 |  |
| Documents Needed...............................................1 |  |
| Software Needed...................................................1 |  |
| Evaluation Board Photograph................................1 |  |
| General Description...............................................1 |  |
| Evaluation Board Connection Diagram................. | 3 |
| Evaluation Board Hardware...................................4 |  |
| Hardware Setup................................................. | 4 |

## REVISION HISTORY

7/2025-Revision 0: Initial Version

| Evaluation Board Software Quick Start |
| - |
| Procedures.......................................................... 5 |
| Installing the ACE Software and AD8370 Plug-Ins............................................................5 |
| Single-Tone Demonstration with ACE................5 |
| Evaluation Board Schematic................................. 8 |
| Ordering Information..............................................9 |
| Evaluation Boards..............................................9 |

## EVALUATION BOARD CONNECTION DIAGRAM

See Figure 2 for the typical measurement setup.

Figure 2. AD8370-ACE-EVALZ Typical Measurement Setup

<!-- image -->

## EVALUATION BOARD HARDWARE

## HARDWARE SETUP

The hardware is connected as shown in Figure 3. To power up the AD8370-ACE-EVALZ, use 5V at 100mA DC power supplies. Connect the SDP-S to the PC through a USB cable.

Figure 3. AD8370-ACE-EVALZ and SDP-S Connections

<!-- image -->

Table 1 to connect the equipment needed to evaluate the AD8370ACE-EVALZ.

Table 1. AD8370-ACE-EVALZ Equipment Connections

| Equipment | Connection |
| - | - |
| Power Supply | 5V (5.0V) GND1 (GND) |
| Signal Source | J1 |
| Signal Generator | Set the source to 70MHz with a -40dBm output signal level (see Figure 2) |
| SDP-S | P2 |
| Signal Analyzer | J3 |
| Spectrum Analyzer | Connect to port (see Figure 2) |

## Table 2. SDP-S Connections

| Equipment | Connection |
| - | - |
| PC USB Cable | J2 |

## EVALUATION BOARD SOFTWARE QUICK START PROCEDURES

## INSTALLING THE ACE SOFTWARE AND AD8370 PLUG-INS

The AD8370-ACE-EVALZ evaluation board connects to the SDPS for quick evaluation of the AD8370. The AD8370-ACE-EVALZ evaluation board is configured over the USB from a panel within the ACE Software , which can be downloaded from the Analysis | Control | Evaluation (ACE) Software website at www.analog.com/ace. When the ACE Software installation is complete, the user must install the AD8370 evaluation board ACE plug-ins that are provided with the evaluation package to the hard drive of the PC.

The plug-in for the AD8370 product family can be downloaded and installed in two different ways once the ACE Software is already installed:

1. Launch the ACE Software application by going to Tools → Manage Plugins , under Available Package search for the AD8370 and install the selected plug-in.
2. Create an account on the Analog Devices myAnalog website and submit a request for the AD8370.acezip file.

Once the AD8370.acezip file is downloaded on your PC, doubleclick on the file, and it installs the plug-in and launches the ACE Software automatically. Note that, if using Internet Explorer , it is possible that the .acezip file extension automatically changes to .zip during the download. If this happens, simply rename the extension back to .acezip and double-click the file to install it.

## SINGLE-TONE DEMONSTRATION WITH ACE

Use the following settings to configure the AD8370 to amplify a 70MHz sine wave using the ACE software:

1. Configure the hardware according to the Hardware Setup section and what is shown in Figure 2.
2. Set the frequency of the signal generator to 70MHz and the output level to -40dBm.
3. Connect the spectrum analyzer to RF\_OUT connector.
4. Launch the ACE Software application. This action displays the initial ACE Software Start page as shown in Figure 4. The AD8370 Board is detected automatically and displays under Attached Hardware . The current at 5.0V consumes around 76mA.
5. Click the AD8370 Board icon in Figure 4 to open the AD8370 Board level view.
6. Click the AD8370 icon in Figure 5 to open the Chip level view.
7. Set Gain Code 127 and select High Gain Mode , which is the maximum gain, and click Apply Change in Figure 6.
8. Measure the signal levels with a signal analyzer. However, this value is affected by cabling and balun losses on signal path. Assume -4.5dBm is measured with the signal analyzer, and that the device gain is roughly calculated as 36.9dB (power gain) and 33.9dB (voltage gain). With a measured -4.5dBm on the signal analyzer, the input signal is -40dBm on the signal generator, the board losses are 1.4 dB (which is from two pieces of on-board balun), cable losses are 0.1dB, and series resistor (R S ) = 200Ω and load resistor (R L ) = 100Ω.

<!-- image -->

## EVALUATION BOARD SOFTWARE QUICK START PROCEDURES

<!-- image -->

Figure 4. Initial ACE Start Page

<!-- image -->

GOC

Figure 5. AD8370 Board Level View

<!-- image -->

## EVALUATION BOARD SOFTWARE QUICK START PROCEDURES

Figure 6. AD8370 Chip Level View

<!-- image -->

900

## EVALUATION BOARD SCHEMATIC

Figure 7. AD8370-ACE-EVALZ Schematic

<!-- image -->

## ORDERING INFORMATION

## EVALUATION BOARDS

## Table 3. Evaluation Boards

| Model 1 | Description |
| - | - |
| AD8370-ACE-EVALZ | Evaluation Board |

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->