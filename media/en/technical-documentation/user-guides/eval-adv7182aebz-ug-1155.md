<!-- lastmod 2017-09-20 -->
<!-- image -->

## [EVAL-ADV7182AEBZ User Guide](http://www.analog.com/EVAL-ADV7182AEBZ?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)

UG-1155

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADV7182A 10-Bit, SDTV Video Decoder with Differential Inputs

## FEATURES

Four video input ports capable of accepting any of the following formats: single-ended CVBS, differential CVBS, S-Video (Y/C), and component (YPbPr)

Digital (ITU-R BT.656) and YPbPr outputs

## EVALUATION BOARD KIT CONTENTS

EVAL-ADV7182AEBZ evaluation board 7.5 V power supply block

USB cable

## HARDWARE NEEDED

Source of one or more of the following video inputs: singleended CVBS, differential CVBS, S-Video (Y/C), and/or component (YPbPr)

PC

TV or display with YPbPr input

CVBS input cable(s) S-Video cable(s) Component cable(s)

## SOFTWARE NEEDED

DVP Evaluation Software ADV7182A script

Windows OS

## GENERAL DESCRIPTION

The EVAL-ADV7182AEBZ evaluation kit is the platform provided by Analog Devices, Inc., to evaluate the ADV7182A video decoder. The EVAL-ADV7182AEBZ evaluation kit contains an EVAL-ADV7182AEBZ evaluation board and all of its necessary peripherals.

This user guide provides a detailed overview of the EVALADV7182AEBZ evaluation board hardware and the software required to use it.

The ADV7182A data sheet should be consulted in conjunction with this user guide when using the EVAL-ADV7182AEBZ evaluation board.

EngineerZone can be accessed to find additional information on the ADV7182A.

## PHOTOGRAPH OF THE EVAL-ADV7182AEBZ EVALUATION BOARD

Figure 1.

<!-- image -->

16020-001

## UG-1155

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Board Kit Contents....................................................... 1 |
| Hardware Needed............................................................................. 1 |
| Software Needed............................................................................... 1 |
| General Description......................................................................... 1 |
| Photograph of the EVAL-ADV7182AEBZ.................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware............................................................ 3 |
| Evaluation Board Overview........................................................ 3 |

## REVISION HISTORY

8/2017-Revision 0: Initial Version

## [EVAL-ADV7182AEBZ User Guide](http://www.analog.com/EVAL-ADV7182AEBZ?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)

| Evaluation Board Description .....................................................4 |
| - |
| Evaluation Board Software...............................................................7 |
| Software Required.........................................................................7 |
| Downloading the ADV7182A Script Files.................................7 |
| Downloading DVP Eval Software...............................................7 |
| Installing DVP Eval Software ......................................................7 |
| Loading the ADV7182A Script Files ..........................................7 |
| Configuring the Evaluation Board..................................................8 |

## EVALUATION BOARD HARDWARE EVALUATION BOARD OVERVIEW

The EVAL-ADV7182AEBZ evaluation board features an ADV7182A video decoder and an ADV7391 video encoder. Four analog video inputs (AIN1 to AIN4) are connected to the ADV7182A video decoder. The ADV7182A can receive analog video in several different format configurations; hardware configuration changes might be required to support certain formats, for example, single-ended CVBS vs. differential CVBS (see Table 1). The ADV7182A converts the analog video received into an ITU-R BT.656-compatible digital stream. The digital stream is connected to the ADV7391 video encoder. The ADV7391 converts the digital stream back into analog video that is output via three analog video outputs.

## Analog Video Input Format Configurations

## Configuring AIN3 and AIN4 for Single-Ended CVBS

To configure the AIN3 and AIN4 inputs to receive single-ended CVBS, make the following resistor changes on the evaluation board:

1. Remove Resistor R20.
2. Replace Resistor R33 and Resistor R35 with 24 Ω resistors.
3. Replace Resistor R28 and Resistor R29 with 51 Ω resistors.

## Configuring AIN1 and AIN2 for Differential CVBS

To configure AIN1 and AIN2 to receive differential CVBS, make the following resistor changes on the evaluation board:

1. Replace Resistor R24 and Resistor R25 with 1.3 kΩ resistors
2. Replace Resistor R21 and Resistor R23 with 430 Ω resistors.
3. Replace Resistor R26 with a 75 Ω resistor for pseudo differential CVBS or with a 150 Ω resistor for fully differential CVBS.
4. Connect the positive input to AIN1 and the negative input to AIN2.

## Configuring AIN3 and AIN4 for S-Video (Y/C)

To configure AIN3 and AIN4 to receive S-Video (Y/C), make the following resistor changes on the evaluation board:

1. Remove Resistor R20.
2. Replace Resistor R33 and Resistor R35 with 24 Ω resistors.
3. Replace Resistor R28 and Resistor R29 with 51 Ω resistors.
4. Connect the luma channel (Y) to AIN3 and the chroma channel (C) to AIN4.

## Configuring AIN1, AIN2, and AIN3 for YPrPb

To configure AIN1, AIN2, and AIN3 to receive YPrPb, make the following resistor changes on the evaluation board:

1. Remove Resistor R20.
2. Replace Resistor R33 and Resistor R35 with 24 Ω resistors.
3. Replace Resistor R28 and Resistor R29 with 51 Ω resistors.
4. Connect the luma channel (Y) to AIN1, the Pb channel to AIN2, and the Pr channel to AIN3.

Table 1. Analog Video Input Format Configurations for the EVAL-ADV7182AEBZ Evaluation Board

| Configuration | A IN 1 | A IN 2 | A IN 3 | A IN 4 |
| - | - | - | - | - |
| Default | Single-Ended CVBS Input 1 | Single-Ended CVBS Input 2 | Differential CVBS Input 1, positive channel | Differential CVBS Input 1, negative channel |
| Single-Ended (SE) CVBS | Default | Default | See the Configuring A IN 3 and A IN 4 for Single-Ended CVBS section | See the Configuring A IN 3 and A IN 4 for Single-Ended CVBS section |
| Differential CVBS | See the Configuring A IN 1 and A IN 2 for Differential CVBS section | See the Configuring A IN 1 and A IN 2 for Differential CVBS section | Default | Default |
| S-Video (Y/C) | S-Video Input 1(Y-channel) | S-Video Input 1(C-channel) | See the Configuring A IN 3 and A IN 4 for S-Video (Y/C) section | See the Configuring A IN 3 and A IN 4 for S-Video (Y/C) section |
| Component (YPbPr) | See the Configuring A IN 1, A IN 2, and A IN 3 for YPrPb section | See the Configuring A IN 1, A IN 2, and A IN 3 for YPrPb section | See the Configuring A IN 1, A IN 2, and A IN 3 for YPrPb section | Not applicable |

## EVALUATION BOARD DESCRIPTION

This section outlines how to power up, communicate with, and use the evaluation board. For an outline of the evaluation board connections, see Figure 2.

## Power Supply

To power up the evaluation board, connect a mains cable to the 7.5 V power supply block included in the EV AL-ADV7182AEBZ evaluation kit. Connect the output jack plug of the 7.5 V power supply block to the input power connector (J8) on the evaluation board. LED D6 illuminates when the power supply is enabled and successfully connects to the evaluation board.

Only use the 7.5 V power supply block provided with the evaluation kit to power the evaluation board.

## Communicating with the Evaluation Board

To establish communication with the evaluation board, connect the USB cable included in the EV AL-ADV7182AEBZ evaluation kit to a computer with DVP Eval Software installed. Connect the USB cable to the USB connector (J7) on the evaluation board. LED D7 illuminates when the USB cable successfully connects between an active USB port and the evaluation board.

## Connecting Input Video

Connect an analog video input(s) to the desired analog input (AIN1 to AIN4) of the evaluation board. Refer to Table 1 to determine how different types of input (for example, singleended CVBS and S-Video) connect to the evaluation board. Refer to the ADV7182A data sheet for more information on input muxing options.

## Connecting Output Video

To observe the output of the evaluation board, connect a YPrPb cable from the analog video output connector (J1) of the evaluation board to a television or other sink device.

Ensure the television or other sink device supports the output format of the evaluation board (480i/576i).

## Probing the Digital Video Stream

ADV7182AEBZ output stream of the ADV7182A can be probed with an oscilloscope or a logic analyzer via a header (J5) on the evaluation board. There are also individual test points for the LLC, HS, and VS/FIELD/SFL signals.

## Other Considerations

The 28.63636 MHz crystal (Y1) on the evaluation board does not oscillate until the ADV7182A is configured (see the Configuring the Evaluation Board section). The I 2 C master works independently of the crystal, using a ring-oscillator in the ADV7182A.

Specific components on the evaluation board are outlined in Table 2 and highlighted in Figure 3. Additional details on components are outlined in Table 3.

<!-- image -->

WITH USB PORT

Figure 2. Outline of Evaluation Board Connections

Figure 3. ADV7182A Evaluation Board

<!-- image -->

16020-002

16020-102

Table 2. Essential Evaluation Board Components

| Reference Designator | Function | Description |
| - | - | - |
| J2 to J4, J6 J1 J8 D6 J7 D7 | Analog video inputs Analog video output Power Power enabled LED USB USB connected LED | Analog video inputs (A IN 1 to A IN 4) connected to the ADV7182A video decoder. Analog video outputs connected to the ADV7391 encoder. Connection for 7.5V power supply. A 7.5V power supply block is included in the EVAL- ADV7182AEBZ evaluation kit. The LED illuminates when the 7.5V supply is connected and enabled. Connecting a USB cable between this connector and a PC with DVP Eval Software and ADV7182A scripts 1 installed allows control of the evaluation board. See the Evaluation Board Software section for more information on DVP Eval Software and ADV7182A scripts. The LED illuminates when the USB cable is connected between an active USB port on a PC and the evaluation board. |

Table 3 . Additional Evaluation Board Components

| Reference Designator | Function | Description |
| - | - | - |
| J5 | P0 to P7 digital outputs | P0 to P7 digital outputs. Digital video output from the ADV7182A. |
| LLC | LLC output | Line locked clock (LLC) output from the ADV7182A. |
| HS | HS output | Horizontal sync output from the ADV7182A. |
| VS | VS/FIELD/SFL output | Vertical sync/field/sub-carrier frequency lock output from the ADV7182A. |
| INTRQ | INTRQ output | Interrupt output from the ADV7182A. |
| DAC1toDAC3 | DAC 1 to DAC 3 | TheYPrPb outputs from the ADV7391 are accessible via the DAC1, DAC2, and DAC3 test points. |
| Reset and S2 | Reset | The evaluation board can be reset by pressing and releasing the push button S2. The evaluation board can also bereset by momentarily connecting the Reset test point to 0V. |
| SDA and SCL | I 2 C communication bus | Test points. The SDA (I 2 C data) and SCL (I 2 C clock) test points provide access to the I 2 C communication bus on the evaluation board. This allows an external I 2 C master to be connected instead of using a PC to configure the evaluation board. |
| K3 | EEPROM programming | Never short Jumper K3 and only employ K3 during initial programming. This can disable the USB interface on the evaluation board. |
| K7 | Synchronization control | Jumper K7 controls which synchronization signal is sent from the VS/FIELD/SFL pin of the ADV7182A to the ADV7391 encoder. If the VS/FIELD/SFL pin is configured for either vertical synchronization or field synchronization, place a jumper in Position A. If the VS/FIELD/SFL pin is configured for the subcarrier frequency lock (SFL) signal, place a jumper in Position B. Jumper K7 can be not inserted if none of the above cases are in use. |

## EVALUATION BOARD SOFTWARE

## SOFTWARE REQUIRED

To complete the initial setup of the evaluation board, download the following:

- [ ADV7182A script files](http://www.analog.com/ADV7182?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)
- [ DVP Eval Software](https://ez.analog.com/thread/94696?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)

## DOWNLOADING THE ADV7182A SCRIPT FILES

To download the ADV7182A script files, complete the following steps:

1. Go to the ADV7182A product page.
2. Download the ADV7182A\_Cust.zip file
3. Unzip the file ADV7182A\_Cust.zip file

## [DOWNLOADING DVP EVAL SOFTWARE](https://ez.analog.com/thread/94696?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)

To download the DVP Eval Software, complete the following steps:

1. Open the Install DVP Eval Software thread on EngineerZone.
2. Download the Install DVP Eval Latest Source 10-1411.exe.zip file.
3. Unzip the Install DVP Eval Latest Source 10-1411.exe.zip file.

## [INSTALLING THE DVP EVAL SOFTWARE](https://ez.analog.com/thread/94696?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)

To install the DVP Eval Software, complete the following steps:

1. Run the executable file Install DVP Eval Latest Source 1014-11.exe.zip .
2. Read the Software License Agreemen t. If in agreement, click the I Agree button.
3. Select the desired Desktop or Start Menu shortcuts and click the Next button.
4. Select an installation destination folder and click the Install button (see Figure 4). It is recommended to use the default destination folder. Selecting a different destination folder can cause compatibility issues with some versions of Windows® OS.
5. Restart the PC after installing the DVP Eval Software.

16020-003

Figure 4. Installation Destination for DVP Eval Software

<!-- image -->

## LOADING THE ADV7182A SCRIPT FILES

This section describes how to combine the ADV7182A script files with the DVP Eval Software.

1. If possible, disconnect the PC from the internet, as some automatic backup agents can interfere with the script file loading process.
2. Copy the unzipped ADV7182A\_Cust folder to the following directory: C:\Documents and Settings\USER\_NAME\My Documents\Analog Devices\DVP Eval Latest Source 10-14-11\xml\New Boards
3. The location of this folder is influenced by the install location of the DVP Eval Software and USER\_NAME must be defined by the user.
4. Open the DVP Eval Software by selecting Start &gt; All Programs &gt; Analog Devices &gt; DVP Eval Latest Source 10-14-11 .
5. Select File &gt; Update Boards to combine the ADV7182A script files with the DVP Eval Software. (see Figure 5).

16020-004

Figure 5. Update Board Files on the DVP Eval Software

<!-- image -->

6. After the Update Boards process completes, click OK on the Update Boards Successful window. The PC can now reconnect to the internet if it is disconnected.

## CONFIGURING THE EVALUATION BOARD

After connecting and powering up the hardware and downloading and installing the software, begin using the evaluation board.

To configure the evaluation board, complete the following steps:

1. Select Start &gt; All Programs &gt; Analog Devices &gt; DVP Eval Latest Source 10-14-11 .
2. Click the Choose Board button in the top left corner of the DVP Eval Software window to open the Board Selector window (see Figure 6).
3. Select ADV7182A\_CUST in the Rx list box of the Board Selector window, select None in the MotherBoard list box and select None in the Tx list box.
4. Click the Load button. A window similar to Figure 7 appears.
5. Select Scripts &gt; ADV7182A\_CUST to select and run a script to configure the evaluation board (see Figure 8).
6. To monitor the registers of the ADV7182A or the ADV7391, click on the associated device tab within the DVP Eval Software (see Figure 8).

Figure 6. Board Selector Window of DVP Eval Software

<!-- image -->

Figure 7. DVP Eval Software After Connecting the ADV7182A Evaluation Board

<!-- image -->

## [EVAL-ADV7182AEBZ User Guide](http://www.analog.com/EVAL-ADV7182AEBZ?doc=EVAL-ADV7182AEBZ-UG-1155.pdf)

Figure 8. Running EVAL-ADV7182AEBZ Script on DVP Eval Software

<!-- image -->

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device .  Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2017  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG16020-0-8/17(0)

<!-- image -->