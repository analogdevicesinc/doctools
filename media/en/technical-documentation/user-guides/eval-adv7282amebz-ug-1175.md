<!-- lastmod 2017-09-20 -->
<!-- image -->

## EVAL-ADV7282AMEBZ User Guide UG-1175

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluation Board for the ADV7282A-M 10-Bit, 4× Oversampled SDTV Video Decoder with Differential Inputs

## FEATURES

Six video input ports capable of accepting any of the following formats: single-ended CVBS, differential CVBS, S-Video (Y/C), and component (YPbPr) MIPI CSI-2 Tx output

## EVALUATION BOARD KIT CONTENTS

EVAL-ADV7282AMEBZ evaluation board 7.5 V power supply block USB cable

## HARDWARE NEEDED

Source of one or more of the following video inputs: singleended CVBS, differential CVBS, S-Video (Y/C), and/or component (YPbPr)

PC

MIPI CSI-2 Tx analyzer CVBS input cable(s) S-Video cable(s) Component cable(s) SMA cable(s)

## SOFTWARE NEEDED

DVP evaluation software ADV7282A-M script

Windows OS

## GENERAL DESCRIPTION

The EVAL-ADV7282AMEBZ evaluation kit is the platform provided by Analog Devices, Inc., to evaluate the ADV7282A-M video decoder. The EVAL-ADV7282AMEBZ evaluation kit contains an EVAL-ADV7282AMEBZ evaluation board and all of its necessary peripherals.

This user guide provides a detailed overview of the EVALADV7282AMEBZ evaluation board hardware and the software required to use it.

The ADV7282A-M data sheet and the ADV7280A/ADV7281A/ ADV7282A Device Manual should be consulted in conjunction with this user guide when using the EV AL-ADV7282AMEBZ evaluation board

EngineerZone can be accessed to find additional information about the ADV7282A-M.

## PHOTOGRAPH OF THE EVAL-ADV7282AMEBZ EVALUATION BOARD

<!-- image -->

16167-001

Figure 1.

## UG-1175

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Board Kit Contents....................................................... 1 |
| Hardware Needed............................................................................. 1 |
| Software Needed............................................................................... 1 |
| General Description......................................................................... 1 |
| Photograph of the EVAL-ADV7282AMEBZ Evaluation Board.................................................................................................. 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware............................................................ 3 |
| Evaluation Board Overview........................................................ 3 |

## REVISION HISTORY

9/2017-Revision 0: Initial Version

<!-- image -->

| Evaluation Board Description .....................................................4 |
| - |
| Evaluation Board Software...............................................................8 |
| Software Required.........................................................................8 |
| Downloading the ADV7282A-M Script Files ...........................8 |
| Downloading the DVP Eval Software ........................................8 |
| Installing DVP Eval Software ......................................................8 |
| Loading the ADV7282A-M Script Files.....................................8 |
| Configuring the Evaluation Board..................................................9 |

## EVALUATION BOARD HARDWARE EVALUATION BOARD OVERVIEW

The EVAL-ADV7282AMEBZ evaluation board features an ADV7282A-M video decoder and a bank of subminiature version A (SMA) connectors. Six analog video inputs (AIN1 to AIN6) are connected to the ADV7282A-M video decoder. The ADV7282A-M can receive analog video in several different formats; hardware configuration changes can be required to support certain configurations, for example, single-ended CVBS vs. differential CVBS (see Table 1). The ADV7282A-M converts the analog video received into a mobile industry processor interface (MIPI®) CSI-2 Tx (MIPI Tx) digital stream. The ADV7282A-M MIPI Tx output consists of one differential data channel (D0P and D0N) and one differential clock channel (CLKP and CLKN); both channels are available at the SMA connectors on the evaluation board.

## Analog Video Input Format Configurations

## Configuring AIN5 and AIN6 for Single-Ended CVBS

To configure the AIN5 and AIN6 inputs to receive single-ended CVBS, make the following resistor changes on the evaluation board:

1. Remove resistor R51.
2. Replace resistors R33 and R35 with 24 Ω resistors.
3. Replace resistors R28 and R29 with 51 Ω resistors.

## Configuring AIN1 and AIN2 for Differential CVBS

To configure AIN1 and AIN2 to receive differential CVBS, make the following resistor changes on the evaluation board:

1. Replace resistors R24 and R25 with 1.3 kΩ resistors.
2. Replace resistors R21 and R23 with 430 Ω resistors.
3. Replace R54 with a 75 Ω resistor for pseudo differential CVBS or with a 150 Ω resistor for fully differential CVBS.
4. Connect the positive input to AIN1 and the negative input to AIN2.

## Configuring AIN3 and AIN4 for Differential CVBS

To configure AIN3 and AIN4 to receive differential CVBS, make the following resistor changes on the evaluation board:

1. Replace resistors R11 and R12 with 1.3 kΩ resistors.
2. Replace resistors R4 and R10 with 430 Ω resistors.
3. Replace resistor R32 with a 75 Ω for pseudo differential CVBS or with a 150 kΩ for fully differential CVBS.
4. Connect the positive input to AIN3 and the negative input to AIN4.

## Configuring AIN5 and AIN6 for S-Video (Y/C)

To configure AIN5 and AIN6 to receive S-Video (Y/C), make the following resistor changes on the evaluation board:

1. Remove resistor R51.
2. Replace resistors R33 and R35 with 24 Ω resistors.
3. Replace resistors R28 and R29 with 51 Ω resistors.
4. Connect the luma channel (Y) to AIN5 and the chroma channel (C) to AIN6.

Table 1. Analog Video Input Format Configurations for the EVAL-ADV7282AMEBZ Evaluation Board

| Configuration | A IN 1 | A IN 2 | A IN 3 | A IN 4 | A IN 5 | A IN 6 |
| - | - | - | - | - | - | - |
| Default | Single-Ended CVBS Input 1 | Single-Ended CVBS Input 2 | Single-Ended CVBS Input 3 | Single-Ended CVBS Input 4 | Differential CVBS Input 1, positive channel | Differential CVBS Input 1, negative channel |
| Single-Ended CVBS | Default | Default | Default | Default | SeetheConfiguring A IN 5andA IN 6for Single-EndedCVBS section | SeetheConfiguring A IN 5andA IN 6for Single-EndedCVBS section |
| Differential CVBS | SeetheConfiguring A IN 1andA IN 2for DifferentialCVBS section | SeetheConfiguring A IN 1andA IN 2for DifferentialCVBS section | SeetheConfiguring A IN 3andA IN 4for DifferentialCVBS section | SeetheConfiguring A IN 3andA IN 4for DifferentialCVBS section | Default | Default |
| S-Video (Y/C) | S-Video Input 1 (Y channel) | S-Video Input 1 (C channel) | S-Video Input 2 (Y channel) | S-Video Input 2 (C channel) | SeetheConfiguring A IN 5andA IN 6for S-Video (Y/C) section | SeetheConfiguring A IN 5andA IN 6for S-Video (Y/C) section |
| YPrPb | YPrPb Input 1 (Y channel) | YPrPb Input 1 (Pb channel) | YPrPb Input 1 (Pr channel) | Not applicable | Not applicable | Not applicable |

## EVALUATION BOARD DESCRIPTION

This section outlines how to power up, communicate with, and use the evaluation board. For an outline of the evaluation board connections, see Figure 2.

## Power Supply

To power up the evaluation board, connect a mains cable to the 7.5 V power supply block included in the EV AL-ADV7282AMEBZ evaluation kit. Connect the output jack plug of the 7.5 V power supply block to the input power connector (J8) on the evaluation board. LED D6 illuminates when the power supply is enabled and successfully connects to the evaluation board.

Only use the 7.5 V power supply block provided with the evaluation kit to power the evaluation board.

## Communicating with the Evaluation Board

To establish communication with the evaluation board, connect the USB cable included in the EV AL-ADV7282AMEBZ evaluation kit to a computer with DVP Eval Software installed. Connect the USB cable to the USB connector (J7) on the evaluation board. LED D7 illuminates when the USB cable successfully connects between an active USB port and the evaluation board.

## [EVAL-ADV7282AMEBZ User Guide](http://www.analog.com/EVAL-ADV7282AMEBZ?doc=EVAL-ADV7282AMEBZ-UG-1175.pdf)

## Connecting Input Video

Connect an analog video input(s) to the desired analog input (AIN1 to AIN6) of the evaluation board. Refer to Table 1 to determine how different types of input (for example, singleended CVBS and S-Video) connect to the evaluation board. Refer to the ADV7282A-M data sheet and the ADV7280A/ ADV7281A/ADV7282A Device Manual for more information on input muxing options.

## Connecting Output Video

To observe the output of the evaluation board, connect the MIPI Tx output SMA connectors to a MIPI Tx compatible receiver.

## Other Considerations

The 28.63636 MHz crystal (Y1) on the evaluation board does not oscillate until the ADV7282A-M. is configured (see the Configuring the Evaluation Board section). The I 2 C master works independently of the crystal, using a ring oscillator in the ADV7282A-M.

Specific components on the evaluation board are outlined in Table 2 and highlighted in Figure 3. Additional details on components are outlined in Table 3.

Figure 2. Outline of Evaluation Board Connections

<!-- image -->

16167-002

<!-- image -->

16167-003

Figure 3. ADV7282A-M. Evaluation Board

<!-- image -->

<!-- image -->

## Table 2. Essential Evaluation Board Components

| Reference Designator | Function | Description |
| - | - | - |
| J1 to J6 D0N, D0P, CLKN, J8 | Analog video inputs MIPI Tx outputs Power Power enabled LED USB | Analog video inputs (A IN 1 to A IN 6) connected to the ADV7282A-M video decoder. MIPI Tx data (D0P and D0N) and clock (CLKP and CLKN) outputs. Connection for 7.5V power supply. A 7.5V power supply block is included in the EVAL-ADV7282AMEBZ evaluation kit. The LED illuminates when the 7.5V supply is connected and enabled. Connecting a USB cable between this connector and a PC with DVP Eval and ADV7282A-M scripts 1 installed allows control of the evaluation board. See |
| CLKP |  |  |
| D6 |  |  |
| J7 |  | Software the Evaluation Board Software section for more information on DVP Eval Software and ADV7282A-M scripts. |
| D7 | USB connected LED | The LED illuminates when the USB cable is connected between an active USB port on a PC and the evaluation board. |

## Table 3. Additional Evaluation Board Components

| Reference Designator | Function | Description |
| - | - | - |
| INTRQ | INTRQ output | Interrupt output from the ADV7282A-M. |
| Reset and S2 | Reset | The evaluation board can be reset by pressing and releasing the push button'S2'. The evaluation boardcan alsoberesetby momentarily connecting the'Reset'test point to 0V. |
| SDA and SCL | I 2 C communication bus | Test points. The SDA (I 2 C data) and SCL (I 2 C clock) test points provide access to the I 2 C communication bus on the evaluation board. This allows an external I 2 C master to be connected instead of using a PC to configure the evaluation board. |
| GPO0, GP01, GP02 K3 | General purpose output EEPROM programming | General purpose output test points. Never short Jumper K3 and only employ K3 during initial programming. K3 can disable the USB interface on the evaluation board. |

## EVALUATION BOARD SOFTWARE

## SOFTWARE REQUIRED

To complete the initial setup of the evaluation board, it is necessary to download the following:

- [ADV7282A-M script files](http://www.analog.com/ADV7282?doc=EVAL-ADV7282AMEBZ-UG-1175.pdf)
- [DVP Eval Software](https://ez.analog.com/thread/94696?doc=EVAL-ADV7282AMEBZ-UG-1175.pdf)

## DOWNLOADING THE ADV7282A-M SCRIPT FILES

To download the ADV7282A-M script files, complete the following steps:

1. Go to the ADV7282A-M product page.
2. Download the ADV7282AM\_Cust.zip file.
3. Unzip the ADV7282AM\_Cust.zip file.

## [DOWNLOADING THE DVP EVAL SOFTWARE](https://ez.analog.com/thread/94696?doc=EVAL-ADV7282AMEBZ-UG-1175.pdf)

To download the DVP Eval Software, complete the following steps:

1. Open the Install DVP Eval Software thread on EngineerZone.
2. Download the Install DVP Eval Latest Source 10-1411.exe.zip file.
3. Unzip the Install DVP Eval Latest Source 10-1411.exe.zip file.

## [INSTALLING DVP EVAL SOFTWARE](https://ez.analog.com/thread/94696?doc=EVAL-ADV7280AEBZ-UG-1179.pdf)

To install the DVP Eval Software, complete the following steps:

1. Run the executable file Install DVP Eval Latest Source 1014-11.exe.zip .
2. Read the Software License Agreement. If in agreement, click the I Agree button.
3. Select the desired Desktop or Start Menu shortcuts, and click the Next button.
4. Select an installation destination folder and click the Install button (see Figure 4). It is recommended to use the default destination folder. Selecting a different destination folder can cause compatibility issues with some versions of the Windows® OS.
5. Restart the PC after the installing the DVP Eval Software.

Figure 4. Installation Destination for DVP Eval Software

<!-- image -->

<!-- image -->

## [LOADING THE ADV7282A-M SCRIPT FILES](http://www.analog.com/ADV7282?doc=EVAL-ADV7282AMEBZ-UG-1175.pdf)

This section describes how to combine the ADV7282A-M script files with the DVP Eval Software.

1. If possible, disconnect the PC from the internet, as some automatic backup agents can interfere with the script file loading process.
2. Copy the unzipped ADV7282AM\_Cust folder to the following directory: C:\Documents and Settings\USER\_NAME\My Documents\Analog Devices\DVP Eval Latest Source 10-14-11\xml\New Boards.
3. The location of this folder is influenced by the install location of the DVP Eval Software and USER\_NAME must be defined by the user.
4. Open the DVP Eval Software by selecting Start &gt; All Programs &gt; Analog Devices &gt; DVP Eval Latest Source 10-14-11.
5. Select File &gt; Update Boards to combine the ADV7282A-M script files with the DVP Eval Software (see Figure 5).

16167-005

Figure 5. Update Board Files on the DVP Eval Software

<!-- image -->

6. After the Update Boards process completes, click OK on the Update Boards Successful window. The PC can now reconnect to the internet if it is disconnected.

## CONFIGURING THE EVALUATION BOARD

After connecting and powering up the hardware and downloading and installing the software, begin using the evaluation board.

To configure the evaluation board, complete the following steps:

1. Select Start &gt; All Programs &gt; Analog Devices &gt; DVP Eval Latest Source 10-14-11 .
2. Click the Choose Board button in the top left corner of the DVP Eval Software window to open the Board Selector window (see Figure 6).
3. Select ADV7282AM\_CUST in the Rx list box of the Board Selector window, select None in the MotherBoard list box, and select None in the Tx list box.
4. Click the Load button. A window similar to Figure 7 appears.
5. Select Scripts &gt; ADV7282AM\_CUST to select and run a script to configure the evaluation board (see Figure 8).
6. To monitor the registers of the ADV7282A-M, click on the associated device tab within the DVP Eval Software (see Figure 8).

Figure 6. Board Selector Window of DVP Eval Software

<!-- image -->

Figure 7. DVP Eval Software After Connecting the EVAL-ADV7282A-M Board

<!-- image -->

## [EVAL-ADV7282AMEBZ User Guide](http://www.analog.com/EVAL-ADV7282AMEBZ?doc=EVAL-ADV7282AMEBZ-UG-1175.pdf)

16167-008

Figure 8. Running EVAL-ADV7282A-M Script on DVP Eval Software

<!-- image -->

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2017  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG16167-0-9/17(0)

<!-- image -->