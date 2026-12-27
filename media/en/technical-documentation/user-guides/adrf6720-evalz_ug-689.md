<!-- lastmod 2018-03-20 -->
<!-- image -->

## ADRF6720-EVALZ User Guide

UG-689

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADRF6720, a Wideband Quadrature Modulator with Integrated Fractional-N PLL and VCOs

## FEATURES

Full-featured evaluation board for the ADRF6720

On-board USB for SPI control 3.3 V operation C# software interface for serial port control

## EVALUATION KIT CONTENTS

ADRF6720 evaluation board

USB cable

## EQUIPMENT NEEDED

Analog signal sources and signal analyzer Power supplies (5 V/1 A) PC running Windows® 98 , Windows 2000, Windows ME, Windows XP, Windows Vista, or Windows 7 USB 2.0 port, recommended (USB 1.1 compatible)

## SOFTWARE NEEDED

ADRF6720 control software

## GENERAL DESCRIPTION

The ADRF6720 is a wideband quadrature modulator with an integrated synthesizer ideally suited for 3G and 4G communication systems. The ADRF6720 consists of a high linearity broadband modulator, an integrated fractional-N

phase-locked loop (PLL), and four low phase noise multicore voltage controlled oscillators (VCOs).

The ADRF6720 LO signal can be generated internally via the on-chip integer-N and fractional-N synthesizers, or externally via a high frequency, low phase noise LO signal. The internal integrated synthesizer enables LO coverage from 356.25 MHz to 2855 MHz using the multi-core VCOs. In the case of internal LO generation or external LO input, quadrature signals are generated with a divide-by-2 phase splitter. When the ADRF6720 is operated with an external 1 × LO input, a polyphase filter generates the quadrature inputs to the mixer.

The ADRF6720 offers digital programmability for carrier feedthrough optimization, sideband suppression, HD3/IP3 optimization, and high-side or low-side LO injection.

The ADRF6720 is fabricated using an advanced silicongermanium BiCMOS process. It is available in a 40 pin, RoHScompliant, 6 mm × 6 mm LFCSP package with an exposed paddle. This user guide describes the evaluation board for the ADRF6720, which provides all of the support circuitry required to operate the ADRF6720 in its various configurations and the application software used to interface with the device.

The ADRF6720 data sheet, which provides additional information, should be consulted when working with this evaluation board.

## TYPICAL SETUP

<!-- image -->

12299-001

## UG-689

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| Software Needed............................................................................... 1 |
| General Description......................................................................... 1 |
| Typical Setup ..................................................................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware............................................................ 3 |
| Introduction.................................................................................. 3 |
| Power Supply................................................................................. 3 |

## REVISION HISTORY

5 /14-Revision 0: Initial Version

| Baseband Inputs ............................................................................3 |
| - |
| LO Input/Output...........................................................................3 |
| RF (Modulator) Output................................................................3 |
| Evaluation Board Control Software................................................4 |
| Installing Evaluation Software and the Driver ..........................4 |
| Using ADRF6720 Evaluation Software ......................................4 |
| Schematics and Artwork ..................................................................7 |
| Ordering Information.................................................................... 10 |
| Bill of Materials........................................................................... 10 |

## EVALUATION BOARD HARDWARE

## INTRODUCTION

The ADRF6720 evaluation board provides all of the support circuitry required to operate the ADRF6720 in its various modes and configurations. Figure 2 shows the typical bench setup used to evaluate the performance of the ADRF6720.

## POWER SUPPLY

The ADRF6720 evaluation board requires a 3.3 V power supply. Connect the 3.3 V power terminals as like Figure 2.

## BASEBAND INPUTS

Drive the baseband inputs (I+, I-, Q+, and Q-) from a differential source. Place a shunt 125 Ω external resistor across the I and Q inputs to match the differential 100 Ω impedance interface. The nominal drive level used in the evaluation of the ADRF6720 is 1 V p-p differential (or 500 mV p-p on each pin). All the baseband inputs must be externally dc biased at 0.5 V.

## LO INPUT/OUTPUT

The ADRF6720 offers two alternatives for generating the differential LO input signal: externally via a high frequency low phase noise LO signal or internally via the on-chip fractional-N synthesizer. In either case, the differential LO signal can be routed off chip to the SMA connector labeled LO\_OUT+ and LO\_OUT-.

For internal LO configuration using the on-chip fractional-N synthesizer, apply a low phase noise reference signal to the REFIN connector. The PLL reference input can support a wide frequency range since the divide or multiplication blocks can be used to increase or decrease the reference frequency to the desired value before it is passed to the phase frequency detector (PFD). The integrated synthesizer enables continuous LO coverage from 356.25 MHz to 2855 MHz.

For optimum performance using an external LO source, drive the LO inputs LOIN and LOIP differentially. The ADRF6720 evaluation board integrates footprints for both the Mini-Circuits TC1-1-43A+ balun and the Johanson 2500BL14M050T to satisfy the wide input frequency range of the external LO inputs. Unless an ac-coupled balun/transformer is used to generate the differential LO, the inputs must be ac-coupled. The input impedance of the differential LO signals is 50 Ω.

## RF (MODULATOR) OUTPUT

The RF output is available at the RF\_OUT SMA connector, which can drive a 50 Ω load.

Figure 2. ADRF6720 Typical Measurement Setup

<!-- image -->

## EVALUATION BOARD CONTROL SOFTWARE

The ADRF6720 evaluation board is configured with a USB friendly interface to allow programmability of the ADRF6720 registers.

## INSTALLING EVALUATION SOFTWARE AND THE DRIVER

The following instructions describe how to install the ADRF6720 control software, as well as the Cypress Generic USB driver, onto a Windows computer running either a 32 or 64-bit operating system. Install the necessary software before plugging the USB cable to the computer. (The following instructions are specific for Windows XP , Windows Vista, and Windows 7. However, the software is compatible with Windows 98, Windows 2000, and Windows ME.)

1. Extract the ADRF6720\_Control\_SW\_Rev0\_0\_3.zip file.
2. Next, run the file ADRF6720\_Rev0\_0\_3\_install.exe from the extracted .zip file. An icon should appear on your desktop with the Analog Devices, Inc., logo, titled ADRF6720\_Rev0\_0\_3 .
3. Once the installer is finished, install the USB driver. Plug the RFG USB adapter into the PC using a USB cable.
4. In Windows XP, right click My Computer and select Properties &gt; Device Manager . Then select the Hardware tab and Device Manager . In Windows Vista, right click My Computer and select Device Manager .

In Windows 7, select Device Manager

.

5. In Device Manager , select the last category, Universal Serial Bus Controllers . There will be an entry that either has a yellow flag on it (for unknown device) or is labeled ADF4xxx USB Driver (if you have installed the previous ADRF6x0x or Analog Devices, Inc., Limerick PLL software). Right click this device and select update driver . Browse to select the directory where you unzip. Click Next to complete the driver installation successfully. In Windows 7, install the USB signed driver. Run ADI\_RFG\_Drivers\_Win7.exe in the attached zip file. Windows 7 will then recognize the CyUSB driver as a signed driver.

## USING ADRF6720 EVALUATION SOFTWARE

The ADRF6720 evaluation software offers a block diagram view of how the registers affect the major functional blocks of the ADRF6720. The main screen of the evaluation software is shown in Figure 3. Table 1 shows the functionality of the software main screen.

Before reading or writing to the registers, validate the USB connection by reading the USB indicators at the lower left corner of the software. The DUT to GUI button reads the register values from the device and updates the user interface. An automatic write to the chip is initiated every time a register value is changed from the user interface.

The PLL synthesizer blocks have some behind the scenes calculations where the user only needs to specify the PLL reference and desired LO frequency and the software calculates and sets the INT, FRAC, and MOD values accordingly. The green boxes require user input while the yellow boxes are read only.

The Engineering tab as shown in Figure 4 allows specific reads and writes to the individual registers. The address and data fields must be input in decimal format.

12299-003

Figure 3. Main Screen of the ADRF6720 Control Software

<!-- image -->

Table 1. Main Screen Functionality

| Label | Function |
| - | - |
| A | Shows software version. |
| B | When the USB driver is installed and USB block works correctly, it shows FX2 USBdevice found, connected . |
| C | DUTtoGUI button. |
| D | Set automatically according to Label E selection. External LO: Check MOD_EN and uncheck VCO_LDO_EN , CP_EN , REF_BUF_EN , and VCO_EN . However, it is okay to enable all. Internal LO: Click Enable All to enable all blocks related to internal LO. |
| E | Sets LO path. External LO: Set to 1XLO Path_EXT_1X_LO for Polyphase Filter Path in quadrature LO generation. Set to 2XLOPath_EXT_2X_LO with 2× External LO for Div 2 Phase Splitter Path in quadrature LO generation. Internal LO: Set it at 2XLO Path_INT_2X_VCO for Div 2 Phase Splitter Path in quadrature LO generation Set it at 1XLO Path_INT_1X_VCO for Polyphase Filter Path in quadrature LO generation |
| F1 to F7 | Internal LO related. F1: Sets frequency and step size; press the Enter key to update. F2: VCO_SEL andVCO frequency are set up automatically by setting Label F1.VCO frequency is 2× to LO frequency. F3: Sets the PLL reference input and divider; ensures PFD frequency at the 11.4MHz to 40 MHz. (Itcanbelockedabove 40 MHz.) F4: Used to optimize internal LO but not usually necessary to tune. F5: Used to optimize spur performance. F6: Selects NEG . F7: Fine tune control of theVTUNE temperature profile. SetVTUNE_DAC_SLOPE to 10 andVTUNE_DAC_OFFSET to 180. |
| G | Set tunable balun over a frequency band (see Table 2). |
| H | Set POLi and POLq to control setting for wanted signal at upper side or lower side to LO. POLi = POLq: Low-side LO injection when Qleads I POLi ≠ POLq: High-side LO injection when Qleads I |

| Label | Function |
| - | - |
| I | LO leakage, sideband suppression, linearity optimization. I1: DCOFFI, DCOFFQ: control setting for LO leakage nulling. I2: I_LO, Q_LO: control setting for sideband suppression nulling. I3: MOD_RDAC, MOD_CDAC: optimize the linearity (harmonics, IMD) performance. |
| J | Selects LO output path. LO_DRV1X_EN: Enables 1 × LO output path (after the quadrature divider) and enables LO output driver. LO_DRV2X_EN: Enables 2 × LO output path (before the quadrature divider) and enables LO output driver. DRVDIV2_EN :Select either 2× or 1× the frequency of the LO on 2× LO output path |
| K | ENOP MASK: enable/disable individual blocks. |
| L | Programmable resistors forVCO LDO, set VCO_LDO_R4SEL(3) to 3 and for VCO_LDO_R2SEL(10) to 10. |

## Table 2. Balun Settings

Figure 4. Engineering Tab of the ADRF6720 Control Software

| BAL_CIN | BAL_COUT | Frequency Range (MHz) |
| - | - | - |
| 0 | 0 | F RF > 1730 |
| 1 | 0 | 1550 < F RF < 1730 |
| 2 | 0 | 1380 < F RF < 1550 |
| 3 | 0 | 1250 < F RF < 1380 |
| 4 | 0 | 1170 < F RF < 1250 |
| 8 | 0 | 1100 < F RF < 1170 |
| 9 | 0 | 1020 < F RF < 1100 |
| 10 | 0 | 970 < F RF < 1020 |
| 11 | 0 | 930 < F RF < 970 |
| 12 | 0 | 890 < F RF < 930 |
| 13 | 0 | 840 < F RF < 890 |
| 14 | 0 | 820 < F RF < 840 |
| 15 | 0 | 740 < F RF < 820 |
| 15 | 3 | 680 < F RF < 740 |

<!-- image -->

12299-004

## SCHEMATIC S AND ARTWORK

Figure 5. Evaluation Board Schematic

<!-- image -->

Rev. 0 | Page 7 of 12

Figure 6. USB Interface Circuitry on the Customer Evaluation Board

<!-- image -->

Figure 7. ADRF6720 Evaluation Board Top

<!-- image -->

12299-008

Figure 8. ADRF6720 Evaluation Board Bottom

<!-- image -->

## ORDERING INFORMATION BILL OF MATERIALS

Table 3.

| Qty | Reference Designator | Description | Manufacturer | PartNumber |
| - | - | - | - | - |
| 1 |  | PCB (see Table 4) | Analog Devices Supplied | 08-20_a03333c |
| 3 | 3P3V_F, VCC_TCXO, VPOS_AMP | Connector PCB test point red | Components Corporation | TP-104-01-02 |
| 4 | GND1to GND4 | Connector PCB test point black | Components Corporation | TP-104-01-00 |
| 1 | MUXOUT_TP | Connector PCB test point yellow | Components Corporation | TP-104-01-04 |
| 1 | P4 | Conn-PCB RECEPT mini-USB Type B SMT | Mill-Max | 897-43-005-00-100001 |
| 8 | I+, I-, Q+, Q-, LO_IN+, RF_OUT,AMP_OUT,LO_OUT+ | Conn-PCB COAX SMAend launch | Johnson | 142-0701-851 |
| 1 | REF_IN | Conn-PCBSMAST | Tyco | 1-1478979-0 |
| 23 | C1, C4, C6 to C8, C20, C22, C23, C28 to C30, C33, C35 to C39, C48, C53, C62, C64, C66, C68 | Cap cer X7R C0402, 10%, 16 V 0.1 µF | Murata | GRM155R71C104KA88D |
| 16 | C2, C5, C9 to C11, C14, C15, C19, C21, C25 to C27, C31, C32, C73, C74 | Cap chip mono cer C0G C0402, 5%, 50 V 100 pF | Murata | GRM1555C1H101JD01D |
| 1 | C12 | Cap cer C0G C0402, 5%, 50 V 1000 pF | Murata | GRM1555C1H102JA01 |
| 4 | C3, C24, C50, C56 | Cap cer X5R C0603, 20%, 6.3 V 10 µF | Murata | GRM188R60J106ME47D |
| 4 | C34, C49, C54, C55 | Cap cer monolithic X5R, C0805, 10%, 16 V 10 µF | Murata | GRM21BR61C106KE15L |
| 1 | C42 | Cap cer C0G, C0402, ±0.5 pF, 25 V 0.5 pF | Kemet | C0402C508D3GACTU |
| 1 | C43 | Cap cer monolithic X5R, C1206, 10%, 25 V 10 µF | Murata | GRM31CR61E106KA12L |
| 1 | C44 | Cap monolithic cer X7R, C0603, 10%, 25 V 10000 pF | Murata | GRM188R71E103KA01D |
| 3 | C45, C69, C70 | Cap cer NP0, C0603, 5%, 50 V 22 PF | Phycomp (Yageo) | CC0603JRNP09BN220 |
| 1 | C46 | Cap cer C0402, 0.25PF, 50 V 1.5 PF | Phycomp (Yageo) | 0402CG159C9B200 |
| 1 | C47 | Cap cer C0402, 5%, 50 V 22 PF | Phycomp (Yageo) | 0402CG220J9B200 |
| 2 | C51, C63 | Cap mono cer X5R, C0603, 10%,25V1µF | Murata | GRM188R61E105KA12D |
| 1 | C52 | Cap cer C0G, C0603, 5%, 100 V 1000 pF | TDK | C1608C0G2A102J |
| 2 | C57, C59 | Cap cer X7R, C0402, 5%, 50 V 2700 pF | Murata | GRM155R71H272JA01 |
| 1 | C58 | Cap cer X7R, C0603, 5%, 50 V 0.1 µF | Murata | GRM188R71H104JA93D |
| 1 | C60 | Cap cer X7R, C0402, 5%, 50 V 1500 pF | Murata | GRM155R71H152JA01 |
| 2 | C65, C67 | Cap cer multilayer NP0, C0402, 5%, 50 V 10 pF | Phycomp (Yageo) | CC0402JRNP09BN100 |
| 1 | L8 | Chip inductor L7144,5%15nH | Coilcraft | 0603CS-15NXJLU |
| 24 | R1to R4, R6, R9, C40, R13, R14, R17 to R21, R28, R31, R33 to R36, R39, R40, R55, R60 | Res film SMDR0402, 5%,1/16W0Ω | Panasonic | ERJ-2GE0R00X |
| 1 | R12 | Res film SMDR0402, 5%, 1/16W300Ω | Panasonic | ERJ-2GEJ301X |
| 2 | R22, R24 | Res film SMDR0603, 1%,1/16W0Ω | Multicomp | MC0603WG00000T5E-TC |
| 1 | R23 | Res thick film chip, R0402, 5%, 1/10W5.6Ω | Panasonic | ERJ-2GEJ5R6X |
| 1 | R26 | Res film SMDR0402, 5%, 1/16W820Ω | Panasonic | ERJ-2GEJ821X |
| 1 | R27 | Res chip SMDR0402, 5%, 1/16W2kΩ | Yageo | RC0402JR-072KL |
| 1 | R30 | Res ultra-PREC ultra-reliability MFchip R0402, 0.1%, 1/16 W49.9Ω | SUSUMU | RG1005P-49R9-B-T5 |
| 2 | R5, R7 | Res prec thick film chip R0402, 1%, 1/10W127Ω | Panasonic | ERJ-2RKF1270X |
| 4 | R8, R56, R59, R63 | Res film SMDR0603, 1%, 1/10W2kΩ | Yageo-Phycomp | 9C06031A2001FKHFT |
| 1 | R57 | Res prec thick film chip R0603, 1%, 50 V, 1/10 W78.7 kΩ | Panasonic | ERJ-3EKF7872V |

| Qty | Reference Designator | Description | Manufacturer | PartNumber |
| - | - | - | - | - |
| 1 | R58 | Res prec thick film chip R0603, 1%, 50 V, 1/10W140 kΩ | Panasonic | ERJ-3EKF1403V |
| 1 | R61 | Res prec thick film chip R0402, 1%, 1/16W10 kΩ | Panasonic | ERJ-2RKF1002X |
| 1 | R62 | Res prec thick film chip R0402, 1%, 1/16W49.9Ω | Panasonic | ERJ-2RKF49R9X |
| 2 | R64, R66 | Res PREC thick film chip R0603, 1%, 50 V, 1/10W100 kΩ | Panasonic | ERJ-3EKF1003V |
| 1 | S1 | SWPCBmount slide, SWSECMA0903201 | SECMA | 09-03-201-02 |
| 3 | D1, CR1, CR2 | LED 570 NMWTRclr LED0805SMD (green) | ROHM | SML-210MTT86 |
| 2 | T1, T3 | XFMR RF SMT AT224-1 | Mini-Circuits | TC1-1-43A+ |
| 1 | U1 | IC-ADI wideband quadratureMOD QFN40_6X6_PAD4_6X4_6 | Analog Devices, Inc. | ADRF6720ACPZ |
| 1 | U2 | IC-ADI 400MHZ-2700MHZ driver RF ampSOT-89, 5 V | Analog Devices, Inc. | ADL5320ARKZ |
| 1 | U3 | IC-ADI high ACC. low IQ ADJ low drop reg QFN8_3X3_PAD1_75X1_45 | Analog Devices, Inc. | ADP3334ACPZ |
| 1 | U5 | IC 64KBIT EEPROM, SO8 | Microchip | 24LC64-I-SN |
| 1 | U6 | IC HS USB peripheral,3 V-3.6 V, QFN56_8X8_PAD5_2X4_5 | Cypress Semiconductor | CY7C68013A-56LTXC |
| 1 | Y1 | IC crystal SMDXTALNX3225 24.000000MEGHZ | NDK | NX3225SA-24.000000MHZ |
| 1 | Y2 | IC crystal OSC prelim, 3.3 V YSML98W79H35_B 38.4MHz | Rakon | 509540 |

These components are part of the printed circuit board (PCB) or should not be installed.

Table 4. ADRF6720 Evaluation Board Bill of Materials-Do Not Install

| Qty | Reference Designator | Description | Manufacturer 1 | Part No. |
| - | - | - | - | - |
| 3 | C13, C71, C72 | Cap cer X7R C0402, 10%, 50 V 330 pF | Murata | GRM155R71H331KA01D |
| 3 | C16 to C18 | Do not install (TBD_C0402) TBD0402 | N/A | TBD0402 |
| 8 | C41, C76, C77, C79, C86, C88, C89, C91 | Cap cer C0G SMDC0402, ±0.25 pF, 50 V 3.3 pF | Murata | GJM1555C1H3R3CB01D |
| 4 | C75, C78, C81, C84 | Cap cer C0G SMDC0402, ±0.25 pF, 50 V 2 pF | Murata | GJM1555C1H2R0CB01D |
| 4 | C80,C82,C83,C85 | Cap mono cer C0G C0402, 5%, 50 V 20 pF | Murata | GRM1555C1H200JZ01D |
| 2 | C87, C90 | Cap chip mono cer C0G C0402, ±0.1 pF, 50 V 6 pF | Murata | GRM1555C1H6R0BZ01 |
| 2 | LO_IN-, LO_OUT- | Conn-PCB coax SMAend launch | Johnson | 142-0701-851 |
| 1 | P3 | Conn-PCB HDR ST 10P | Samtec | TSW-105-08-G-D |
| 11 | R11, R15, R16, R25, R32, R37, R38, R43, R77, R81, R82 | Res film SMDR0402, 5%,1/16W0Ω | Panasonic | ERJ-2GE0R00X |
| 3 | R67, R78, R79 | Res prec thick film chip R0402, 1%, 1/10W1K | Panasonic | ERJ-2RKF1001X |
| 2 | T2, T4 | XFMR 2.5 GHz balun, T0603-6P | Johanson Technology | 2500BL14M050T |
| 4 | VCC_LO, VCC_RF, VCC_VCO, VTUNE_TP | Conn-PCB test point red | Components Corporation | TP-104-01-02 |

1 N/A = not applicable.

UG-689

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2014  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG12299-05 /14(0)

<!-- image -->