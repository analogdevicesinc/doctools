<!-- lastmod 2020-10-16 -->
<!-- image -->

## EVAL-ADM3050EEBZ User Guide UG-1436

One Technology Way · P.O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADM3050E 5.7 kV rms, Signal Isolated, Basic CAN FD Transceiver

## FEATURES

ADM3050E 12 Mbps isolated CAN FD transceiver

- 2-layer PCB with low radiated emissions, passes EN 55022 Class B

On-board LDOs for 6 V to 9 V supply, providing 5 V to the ADM3050E VDD1 pin and VDD2 pin

Screw terminal connectors for the following:

6 V to 9 V LDO, 5 V power supply to the VDD1 pin

1.8 V to 5.0 V direct power supply to VDD1 pin

6 V to 9 V LDO, 5 V power supply to the VDD2 pin

5 V direct power supply to VDD2 pin

TXD pin, RXD pin, CANH pin, CANL pin signals

Divided PCB return planes for GND1 and GND2

SMA connectors for TXD pin and RXD pin signals

## EVALUATION KIT CONTENTS

EVAL-ADM3050EEBZ evaluation board ADM3050EBRWZ ADP7104 LTC6900

## DOCUMENTS NEEDED

[ADM3050E data sheet](https://www.analog.com/ADM3050E?doc=EVAL-ADM3050EEBZ-UG-1436.pdf)

## GENERAL DESCRIPTION

The EVAL-ADM3050EEBZ allows the user to evaluate the ADM3050E signal isolated basic transceiver for controller area network (CAN) or CAN with flexible data rate (CAN FD) networks. The EVAL-ADM3050EEBZ allows all of the input and output functions to work without the need for external components.

Based on the Analog Devices, Inc., i Coupler® technology, the ADM3050E integrates logic side on-off keying (OOK) signal isolation channels and a low loop delay, high data rate CAN FD transceiver.

The EVAL-ADM3050EEBZ comes populated with the 16-lead standard small outline package (SOIC) ADM3050E. For applications requiring &gt;8 mm creepage or a smaller PCB footprint, the ADM3050E is also available in the 8-lead SOIC package with increased creepage (SOIC IC)

Full specifications of the ADM3050E can be found in the ADM3050E data sheet, available from Analog Devices and must be consulted in conjunction with this user guide when using the EVAL-ADM3050EEBZ.

## PHOTOGRAPH OF EVAL-ADM3050EEBZ

Figure 1.

<!-- image -->

17212-001

## UG-1436

## TABLE OF CONTENTS

| Features.............................................................................................. 1 |
| - |
| Evaluation Kit Contents .................................................................. 1 |
| Documents Needed.......................................................................... 1 |
| General Description......................................................................... 1 |
| Photograph of EVAL-ADM3050EEBZ......................................... 1 |
| Revision History ............................................................................... 2 |
| Evaluation Board Hardware ........................................................... 3 |
| Using the Evaluation Board........................................................ 3 |

## REVISION HISTORY

10/2020-Rev. 0 to Rev. A

Changes to Evaluation Kit Contents Section and General

Description Section .......................................................................... 1

<!-- image -->

| PCB Layout Recomendations......................................................3 |
| - |
| EN 55022 Radiated Emissions Test Results ..............................3 |
| Evaluation Board Schematic and Artwork....................................4 |
| Ordering Information.......................................................................7 |
| Bill of Materials .............................................................................7 |
| Related Links..................................................................................7 |

10/2018-Revision 0: Initial Version

## EVALUATION BOARD HARDWARE USING THE EVALUATION BOARD

Figure 1 shows the EVAL-ADM3050EEBZ. The VDD1 and VDD2 supply pins of the ADM3050E device must be supplied with input power. The VDD1 pin and the VDD2 pin can be powered directly or through the fixed output 5 V on-board low dropout (LDO) regulators. The VDD1 side LDO input supply requires a power supply voltage of 6 V to 9 V and connects to Pin 1 of Screw Terminal P3 (marked VIN\_LDO1 on the silkscreen) and Pin 2 of Screw Terminal P3 (marked RTN\_LDO1 on the silkscreen). The VDD2 side LDO input supply also requires a power supply voltage of 6 V to 9 V but connects to Pin 1 of Screw Terminal P6 (marked VIN\_LDO2 on the silkscreen) and Pin 2 of Screw Terminal P6 (marked RTN\_LDO2 on the silkscreen).

Using the LDO, the complete board can be powered by a 9 V battery (when testing for electromagnetic compatibility (EMC), for example). The ADP7104 LDO and LT3012 LDO both feature reverse current protection and can be left unpowered but connected to the EVAL-ADM3050EEBZ evaluation board when supplying power directly to the ADM3050E VDD1 and VDD2 pins. Additionally, the LT3012 is protected against reverse voltages to the input power pin. This LT3012 feature can be used in conjunction with the ADM3050E device bus fault tolerance to protect against miswire damage in applications where the supply power and CAN bus pins are manually wired.

## PCB LAYOUT RECOMENDATIONS

Place a 0.1 µF capacitor as close as possible to VDD1 and GND1 and another 0.1 µF capacitor as close as possible to VDD2 and GND2 as shown in the layout example for the EVAL-ADM3050EEBZ (see Figure 2).

17212-002

Figure 2. Layout Example for the EVAL-ADM3050EEBZ

<!-- image -->

## EN 55022 RADIATED EMISSIONS TEST RESULTS

The EVAL-ADM3050EEBZ passes the EN 55022 Class B standard.

The EVAL-ADM3050EEBZ is configured and tested with a 5 V power supplied to the VDD1 pin from the ADP7104 regulator output and the VDD2 pin from the LT3012 regulator output. The on-board LTC6900 generates the clock signal input to the TXD pin and is set to a given frequency with the on-board potentiometer. Battery packs with short leads are used for emissions testing to supply the ADP7104 regulator and the LT3012 regulator inputs.

Figure 3 shows the measurements carried out according to the EN 55032 Class B standard in a semianechoic chamber at 10 m from 30 MHz to 1 GHz. Figure 3 shows the results of the peak horizontal scan (the worst case). These results demonstrate that the ADM3050E has a greater than 6.0 dB margin below EN 55032 Class B limits on a 2-layer PCB.

Figure 3. Horizontal Scan from 30 MHz to 1 GHz with 12 Mbps Signal to TXD with 60 Ω Termination

<!-- image -->

## EVALUATION BOARD SCHEMATIC AND ARTWORK

Figure 4. EVAL-ADM3050EEBZ Schematic

<!-- image -->

Figure 6. EVAL-ADM3050EEBZ Top Layer

<!-- image -->

Figure 7. EVAL-ADM3050EEBZ Bottom Layer

<!-- image -->

Figure 8. EVAL-ADM3050EEBZ Bottom Silkscreen

<!-- image -->

17212-008

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 1.

| Component | Description | Supplier | Part No. |
| - | - | - | - |
| U1 | 5.7 kV rms, signal isolated, basic CAN FD transceiver | Analog Devices Analog Devices Devices | ADM3050EBRWZ |
| U2 | Low power, resistor set oscillator, 1 kHz to 20 MHz |  | LTC6900CS5#PBF |
| U3 | Low noise, CMOS, LDO, 5.0 V OUT | Analog | ADP7104ARDZ-5.0-R7 |
| U4 | Low dropout, micropower linear regulator | Analog Devices | LT3012BEFE#PBF |
| C1, C12 | Capacitors, 390 pF, X7R, 0603 | AVX | 0603YC391KAT2A |
| C8, C10 | Capacitors, 10 µF, X7R, 0805 | Wurth Electonik | 885012207026 |
| C4, C11 | Capacitors, 1 µF, X7R, 0603 | Wurth Electonik | 885012206076 |
| C2, C3, C9 | Capacitors, 0.1 µF, X7R, 0603 | Wurth Electonik | 885012206046 |
| C5 | Capacitor, 4700 pF, X7R, 0805 | Wurth Electonik | 885012207090 |
| C6, C7 | Capacitors, 0.01 µF, X7R, 0603 | Wurth Electonik | 885012206014 |
| E1, E2, E3, E4, E5, E6 | Ferrite beads, 1500 Ω, 0603 | Murata | BLM18HE152SN1D |
| J1, J2 | Connector, subminiature, Version A (SMA) | TE Connectivity | 5-1814832-1 |
| P1, P3, P4, P5, P6, P7 | Connectors, 2-position screw terminal block | Wurth Electonik | 691 213 710 002 |
| P2 | Connector, 3-position screw terminal block | Wurth Electonik | 691213710003 |
| R1, R2 | Resistors, 60.4 Ω, 1/10 W, 0603 | Panasonic | ERJ-3EKF60R4V |
| R12 | Resistor, 0 Ω, 1/10 W, 0603 | Panasonic | ERJ-3GEY0R00V |
| R7 | Resistor, 750 kΩ, 1/10 W, 0603 | Panasonic | ERJ-3EKF7503V |
| R8 | Resistor, 249 kΩ, 1/10 W, 0603 | Panasonic | ERJ-3EKF2493V |
| TP1, TP2, TP3, TP6, TP7, TP8 | Orange test points | Keystone | 5003 |
| TP4, TP5, TP9, TP10 | Black test points | Vero | 20-2137 |
| R3, R6, R13 | Resistors, 0 Ω, 1/10 W, 0603 (do not installed, DNI) | Panasonic | ERJ-3GEY0R00V |
| R4 | Potentiometer, 1 MΩ(DNI) | Bourns | 3296W-1-105LF |
| R5 | Resistor, 24.9 kΩ, 1/10 W, 0603 (DNI) | Panasonic | ERA-3AEB2492V |
| R9 | Resistor, 0 Ω, 1/10 W, 0805 (DNI) | Panasonic | ERJ-6GEY0R00V |

## RELATED LINKS

| Resource | Description |
| - | - |
| ADM3050E | 5.7 kV rms, signal isolated, basic CAN FD transceiver |
| AN-1123 | Controller area network (CAN) implementation guide |

UG-1436

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to Customer. Customer agrees to return to ADI the Evaluation Board at that time. LIMITATION OF LIABILITY. THE EVALUATION BOARD PROVIDED HEREUNDER IS PROVIDED 'AS IS' AND ADI MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED  TO  THE  EVALUATION  BOARD  INCLUDING,  BUT  NOT  LIMITED  TO,  THE  IMPLIED  WARRANTY  OF  MERCHANTABILITY,  TITLE,  FITNESS  FOR  A  PARTICULAR  PURPOSE  OR  NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2018-2020 Analog Devices, Inc. All rights reserved. Trademarks and  registered  trademarks  are  the  property  of  their  respective owners. UG17212-10/20(A)

<!-- image -->