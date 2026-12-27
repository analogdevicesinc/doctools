<!-- lastmod 2025-08-18 -->
<!-- image -->

## Evaluating the ADE9430 High Performance, Polyphase Energy, and Class S Power Quality Monitoring IC

## FEATURES

- Energy and Class S power quality measurement evaluation board with ADE9430 multiphase energy and power quality monitoring IC
- 3-phase 4-wire, 3-phase 3-wire, or 3-wire single-phase measurements
- Direct interface with current output current transformers
- Up to 240 V rms nominal line neutral voltage measurement
- For use with the ADSW-PQ-CLS Power Quality Library

## EVALUATION KIT CONTENTS

- STM32 NUCLEO-F413ZH
- EVAL-ADE9430ARDZ evaluation board
- Current transformers

## ADDITIONAL EQUIPMENT AND SOFTWARE NEEDED

- Micro USB cable
- Voltage channel interconnects
- ADSW-PQ-CLS Power Quality Library

## DOCUMENTS NEEDED

- ADE9430 data sheet
- ADSW-PQ-CLS Power Quality Library User Guide

## ONLINE RESOURCES

- [Schematics, Layout, and Bill of Materials](https://www.analog.com/eval-ade9430)

## GENERAL DESCRIPTION

The EVAL-ADE9430ARDZ is for use with the STM32 NUCLEOF413ZH. The EVAL-ADE9430ARDZ can be directly interfaced with current transformers and voltage leads. The EVAL-ADE9430ARDZ enables quick evaluation and prototyping of energy and Class S power quality measurement systems with the ADE9430. The ADSW-PQ-CLS Power Quality Library and application examples are provided to simplify implementation of larger systems. To request access to the ADSW-PQ-CLS, fill out the software request form at: Software Request Form | Analog Devices, where the target technology must be power quality monitoring and the processor/system on chip (SoC) is the ADE9430.

## HAZARDOUS HIGH VOLTAGE

This equipment is connected to hazardous line voltages. Exercise proper caution when connecting the sensors and voltage leads. Ensure that the system is enclosed in a protective casing.

## TABLE OF CONTENTS

| Features................................................................ 1 | Current Sensors.................................................4 |
| - | - |
| Evaluation Kit Contents......................................... 1 | Voltage Sensors.................................................4 |
| Additional Equipment and Software Needed.........1 | Powering the EVAL-ADE9430ARDZ..................4 |
| Documents Needed...............................................1 | Components.......................................................5 |
| Online Resources..................................................1 | Line Voltage Connections......................................6 |
| General Description...............................................1 | 3-Phase, 4-Wire (3P4W) Wye............................6 |
| Hazardous High Voltage........................................1 | 3-Phase, 3-Wire (3P3W) Delta...........................7 |
| EVAL-ADE9430ARDZ Connection Diagram......... 3 | Notes..................................................................... 8 |
| Module Hardware.................................................. 4 |  |
| REVISION HISTORY | REVISION HISTORY |
| 8/2025-Rev. A to Rev. B Added Online Resources Section....................................................................................................................1 | 8/2025-Rev. A to Rev. B Added Online Resources Section....................................................................................................................1 |
| Deleted Ordering Information Section, Bill of Materials Section, and Table 2..................................................7 | Deleted Ordering Information Section, Bill of Materials Section, and Table 2..................................................7 |
| 1/2024-Rev. 0 to Rev. A | 1/2024-Rev. 0 to Rev. A |
| Changes to Figure 9........................................................................................................................................ 8 | Changes to Figure 9........................................................................................................................................ 8 |
| Changes to Table 2..........................................................................................................................................8 | Changes to Table 2..........................................................................................................................................8 |

5/2022-Revision 0: Initial Version

## EVAL-ADE9430ARDZ CONNECTION DIAGRAM

Figure 1. EVAL-ADE9430ARDZ Connection Diagram

<!-- image -->

## MODULE HARDWARE

## CURRENT SENSORS

The EVAL-ADE9430ARDZ is designed to work directly with the provided current output current transformers (CTs). Connect the CT leads to the SL1, SL2, SL3, and SL4 terminal blocks.

## Current Output CTs

The EVAL-ADE9430ARDZ has on-board burden resistors in the differential configuration to allow direct connection with current output CTs. With a typical 2500:1 CT, the maximum recommended current is 86 A rms. Refer to the ADE9430 data sheet to modify burden resistors for different current ranges.

## Voltage Output CTs

To use voltage output CTs, remove the R1, R2, R3, R4, R10, R11, R19, and R20 burden resistors. The maximum recommended CT output voltage is ±0.353 V rms.

## VOLTAGE SENSORS

The EVAL-ADE9430ARDZ has on-board resistor dividers to attenuate the incoming input voltage. The attenuation factor is 801. Do not exceed the 240 V rms nominal line to neutral voltage in the 3-phase, 4-wire (3P4W) wye configuration. In the 3 -wire delta configuration, when Phase B is used as the reference, do not exceed 250 V rms line to line voltage. There are 4 mm banana jacks on board to connect the voltage inputs. Use TPI A079 or equivalent leads with alligator clips to connect the voltage inputs.

## POWERING THE EVAL-ADE9430ARDZ

To power the EVAL-ADE9430ARDZ, users have two options: use a barrel power jack or the USB cable coming from the STM32 NUCLEO-F413ZH. Take the following steps to power up the EVALADE9430ARDZ:

1. Remove the EVAL-ADE9430ARDZ and STM32 NUCLEOF413ZH from their packaging.
2. Plug the STM32 NUCLEO-F413ZH into the EVALADE9430ARDZ using the Arduino ® UNO headers on the EVALADE9430ARDZ.

<!-- image -->

Figure 2. EVAL-ADE9430ARDZ to NUCLEO Pin Alignment, Align the U10 Header with the Row Farthest from the STM32 Microcontroller on the NUCLEO-F413ZH Board (U8 on the PCB)

Figure 3. EVAL-ADE9430ARDZ to STM32 NUCLEO-F413ZH Pin Alignment, Align the U10 Header with the Connectors on Each Side

<!-- image -->

Figure 4. The EVAL-ADE9430ARDZ and STM32 NUCLEO-F413ZH Mated Completely

<!-- image -->

3. Then, select one of the two power-up options that follow:

## MODULE HARDWARE

- a. Power the EVAL-ADE9430ARDZ by using the J15, 5.1 mm barrel connector. However, do not apply more than 12 V dc, and place a jumper on J2 and set it to the middle position.
- b. Power the EVAL-ADE9430ARDZ through the USB cable connected to the STM32 NUCLEO-F413ZH, and place a jumper on J2 in the position next to D7.
4. Securely screw the leads of the provided CTs to the current inputs (SL1, SL2, SL3, and SL4).
5. Connect the voltage terminals to the J5, J6, J7, and J8 connectors.
6. After setting the power jumper, plug the STM32 NUCLEOF413ZH into the PC via the USB port.
7. Program the example from the PQlib software. Refer to the ADSW-PQ-CLS Power Quality Library User Guide for this software information. To request access to the ADSW-PQ-CLS, fill out the software request form at: Software Request Form | Analog Devices, where the target technology must be power quality monitoring and the processor/system on chip (SoC) is the ADE9430.
8. Configure the serial port to talk to the PQlib via the command line interface (CLI), if applicable.

Figure 5. Jumper Position for External Power Jack

<!-- image -->

Figure 6. Jumper Position for STM32 NUCLEO-F413ZH Power

<!-- image -->

## COMPONENTS

Table 1 lists the required voltage leads and clips that can connect voltages and external current sensors to the EVALADE9430ARDZ. These leads and clips are not provided with the EVAL-ADE9430ARDZ but equivalent components can also be used.

Table 1. Required Voltage Leads and Clips

| Manufacturer | Part No. |
| - | - |
| Leads |  |
| Test Products International | A079 |
| Clips |  |
| Test Products International | A058 |
| Ponoma Electronics | 6041B |

## LINE VOLTAGE CONNECTIONS

The EVAL-ADE9430ARDZ is connected to hazardous line voltages. Exercise proper caution when connecting the sensors and voltage leads. Ensure that the system is enclosed in a protective casing.

## 3-PHASE, 4-WIRE (3P4W) WYE

The 3P4W wye connection is shown in Figure 7. Do not exceed the nominal voltage of a 240 V rms line to neutral in the wye configuration.

Figure 7. 3P4W Wye Connection

<!-- image -->

## LINE VOLTAGE CONNECTIONS

## 3-PHASE, 3-WIRE (3P3W) DELTA

The 3P3W delta connection is shown in Figure 8. Phase B is used as the reference. Therefore, the neutral channel on the EVALADE9430ARDZ is connected to Phase B. Do not exceed the 250 V rms line to line voltage in the delta configuration.

Set VCONSEL and ICONSEL to the following values to correctly set the ADE9430 for the 3P3W connection:

- Set VCONSEL to 001 so that VB = VA - VC.
- Set ICONSEL to 1 so that IB = -IA - IC.

Figure 8. 3P3W Delta Connection

<!-- image -->

## NOTES

<!-- image -->

ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Analog Way, Wilmington, MA 01887-2356, U.S.A. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates  and  in-house  consultants.  The  Evaluation  Board  is  NOT  sold  to  Customer;  all  rights  not  expressly  granted  herein,  including  ownership  of  the  Evaluation  Board,  are  reserved  by  ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed. All Analog Devices products contained herein are subject to release and availability.

<!-- image -->