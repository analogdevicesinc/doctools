<!-- lastmod 2015-10-07 -->
<!-- image -->

## ADN8833CB-EVALZ/ADN8833CP-EVALZ

UG-857

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADN8833 Ultracompact 1 A Thermoelectric Cooler (TEC) Controller Driver

## FEATURES

Evaluation boards for the ADN8833

1.0 A TEC driver for digital control systems Operating voltage range: V IN = 2.7 V to 5.5 V TEC voltage and current operation monitoring Independent TEC heating and cooling current limit settings Programmable maximum TEC voltage External synchronization from 1.85 MHz to 3.25 MHz Output for TEC module wires 2.5 V reference output Disable jumper 40 mm × 25 mm WLCSP evaluation board size 45 mm × 25 mm LFCSP evaluation board size

## DOCUMENTS NEEDED

ADN8833 data sheet

## GENERAL DESCRIPTION

The ADN8833CB-EVALZ and ADN8833CP-EVALZ are configurable evaluation boards designed to work with various TEC modules. The ADN8833 on the evaluation board delivers bidirectional current through the TEC controller using two pairs of the complementary integrated MOSFETs in an H-bridge configuration.

## ADN8833CB-EVALZ AND ADN8833CP-EVALZ EVALUATION BOARDS

Figure 1. ADN8833CB-EVALZ WLCSP Evaluation Board

<!-- image -->

Figure 2. ADN8833CP-EVALZ LFCSP Evaluation Board

<!-- image -->

The voltage across the TEC is proportional to the voltage of the control signal applied to the CONT input pin.

With the on-board passive components and TEC cooling and heating current limits set to 1 A, the maximum TEC voltage is programmed to 3 V. To modify the cooling and heating TEC current limits and maximum TEC voltage setting, change the values of the corresponding components.

## UG-857

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Documents Needed.......................................................................... 1 |
| ADN8833CB-EVALZ and ADN8833CP-EVALZ Evaluation |
| Boards................................................................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Using the Evaluation Board............................................................. 3 |
| Board Connection........................................................................ 3 |
| Maximum TEC Voltage............................................................... 3 |

## REVISION HISTORY

10/15-Revision 0: Initial Version

| Cooling and Heating TEC current Limits .................................4 |
| - |
| PWMOperation Frequency ........................................................4 |
| Read the TEC Voltage...................................................................5 |
| Read the TEC Current..................................................................5 |
| TEC Driver Control......................................................................5 |
| Evaluation Board Schematics and Artwork...................................6 |
| Ordering Information.................................................................... 10 |
| Bill of Materials........................................................................... 10 |

## USING THE EVALUATION BOARD

## BOARD CONNECTION

Apply a power source to the VIN (ADN8833CB-EVALZ)/VIN+ (ADN8833CP-EVALZ) and GND terminals. Connect the TEC module to TEC+ and TEC-. The power source voltage must not exceed 5.5 V , the maximum operation input voltage of the ADN8833. Apply the TEC driver control signal to the CONT terminal and AGND. Remove the shunt from the VLIM/SD jumper to enable the controller.

## MAXIMUM TEC VOLTAGE

The maximum TEC cooling voltage is set to 3 V by the values of RV1 = 6.65 kΩ and RV2 = 10 kΩ.

To change the setting, modify the value of RV1 using the equations provided in the Using a Resistor Divider to Set the TEC Voltage Limit section (for more information, refer to the ADN8833 data sheet) or following the recommended values in Table 1.

## Using a Resistor Divider to Set the TEC Voltage Limit

Calculate the cooling and heating limits using the following equations:

VVLIM\_COOLING = VREF × RV2 /( RV1 + RV2 )

Table 1. Setting the Maximum TEC Voltage (RV2 = 10 kΩ)

| V TEC_MAX_COOLING (V) 1 | V VLIM_COOLING (V) 2 | R V1 (kΩ) 3 | V TEC_COOLING (V) 4 | R V1 &#124;&#124;R V2 (kΩ) 3 | V VLIM_HEATING (V) 5 | V TEC_MAX_HEATING (V) 6 | V TEC_HEATING (V) 7 |
| - | - | - | - | - | - | - | - |
| 4.750 | 2.375 | 0.53 | 2.438 | 0.5 | 2.370 | 4.740 | 0.065 |
| 4.500 | 2.250 | 1.11 | 2.375 | 1.0 | 2.240 | 4.480 | 0.130 |
| 4.250 | 2.125 | 1.76 | 2.313 | 1.5 | 2.110 | 4.220 | 0.195 |
| 4.000 | 2.000 | 2.50 | 2.250 | 2.0 | 1.980 | 3.960 | 0.260 |
| 3.750 | 1.875 | 3.33 | 2.188 | 2.5 | 1.850 | 3.700 | 0.325 |
| 3.500 | 1.750 | 4.29 | 2.125 | 3.0 | 1.720 | 3.440 | 0.390 |
| 3.250 | 1.625 | 5.38 | 2.063 | 3.5 | 1.590 | 3.180 | 0.455 |
| 3.000 | 1.500 | 6.67 | 2.000 | 4.0 | 1.460 | 2.920 | 0.520 |
| 2.750 | 1.375 | 8.18 | 1.938 | 4.5 | 1.330 | 2.660 | 0.585 |
| 2.500 | 1.250 | 10.00 | 1.875 | 5.0 | 1.200 | 2.400 | 0.650 |
| 2.250 | 1.125 | 12.22 | 1.813 | 5.5 | 1.070 | 2.140 | 0.715 |
| 2.000 | 1.000 | 15.00 | 1.750 | 6.0 | 0.940 | 1.880 | 0.780 |
| 1.750 | 0.875 | 18.57 | 1.688 | 6.5 | 0.810 | 1.620 | 0.845 |
| 1.500 | 0.750 | 23.33 | 1.625 | 7.0 | 0.680 | 1.360 | 0.910 |
| 1.250 | 0.625 | 30.00 | 1.563 | 7.5 | 0.550 | 1.100 | 0.975 |
| 1.000 | 0.500 | 40.00 | 1.500 | 8.0 | 0.420 | 0.840 | 1.040 |
| 0.750 | 0.375 | 56.67 | 1.438 | 8.5 | 0.290 | 0.580 | 1.105 |
| 0.500 | 0.250 | 90.00 | 1.375 | 9.0 | 0.160 | 0.320 | 1.170 |
| 0.250 | 0.125 | 190.00 | 1.313 | 9.5 | 0.030 | 0.060 | 1.235 |

where VREF = 2.5 V .

VVLIM\_HEATING = VVLIM\_COOLING -ISINK\_VLIM × RV1 || RV2

where ISINK\_VLIM = 10 µA.

VTEC\_MAX\_COOLING = VVLIM\_COOLING × AVLIM where AVLIM = 2 V/V .

VTEC\_MAX\_HEATING = VVLIM\_HEATING × AVLIM

Figure 3. Programming the Maximum TEC Voltage

<!-- image -->

## COOLING AND HEATING TEC CURRENT LIMITS

The maximum TEC cooling and heating current limits are both set to 1 A by the values of R C1 = 90.9 kΩ and R C2 = 37.4 kΩ. To change the settings, use the equations provided in Using a Resistor Divider to Set the TEC Current Limit section (for more information, refer to the ADN8833 the data sheet) or use the values recommended in Table 3.

## Using a Resistor Divider to Set the TEC Current Limit

The internal current sink circuitry connected to ILIM draws a 40 µA current when the ADN8833 drives the TEC in a cooling direction, which allows a high cooling current. Use the following equations to calculate the maximum TEC currents:

VILIM\_HEATING = VREF × RC2 /( RC1 + RC2 ) where VREF = 2.5 V . VILIM\_COOLING = VILIM\_HEATING + I SINK\_ILIM × RC1 || RC2 where I SINK\_ILIM = 40 µA. CS COOLING ILIM COOLING MAX TEC R V I 1.25V \_ \_ \_ -= where RCS = 0.525 V/A.

<!-- formula-not-decoded -->

Figure 4. Programming the TEC Current Cooling and Heating Limits

<!-- image -->

## PWM OPERATION FREQUENCY

The frequency of the PWM TEC driver stage can be configured at the 3-pin jumper, J1. Apply the external synchronization clock signal to the middle pin of the jumper.

## Table 2. PWM Frequency Selection

| EN/SY Pin | PWMOperation Frequency |
| - | - |
| Low (<0.8 V) | Shutdown |
| Open | Shutdown |
| High (>2.1 V) | 2MHz |
| External Clock Signal (High > 2.1 V, Low < 0.8 V) | From 1.85MHz to 3.25 MHz |

Table 3. Values of the Resistor Divider for ILIM Settings

| I TEC_MAX_COOLING (A) 1 | V ILIM_COOLING (V) 2 | I TEC_MAX_HEATING (A) 3 | V ILIM_HEATING (V) 4 | R C1 (kΩ) 5 | R C2 (kΩ) 5 | R C1 &#124;&#124;R C2 (kΩ) 5 |
| - | - | - | - | - | - | - |
| 1.1 | 1.828 | -1.1 | 0.673 | 107.3 | 39.5 | 28.875 |
| 1.0 | 1.775 | -1.0 | 0.725 | 90.5 | 37.0 | 26.250 |
| 0.9 | 1.723 | -0.9 | 0.778 | 76.0 | 34.3 | 23.625 |
| 0.8 | 1.670 | -0.8 | 0.830 | 63.3 | 31.4 | 21.000 |
| 0.7 | 1.618 | -0.7 | 0.883 | 52.1 | 28.4 | 18.375 |
| 0.6 | 1.565 | -0.6 | 0.935 | 42.1 | 25.2 | 15.750 |
| 0.5 | 1.513 | -0.5 | 0.988 | 33.2 | 21.7 | 13.125 |
| 0.4 | 1.460 | -0.4 | 1.040 | 25.2 | 18.0 | 10.500 |
| 0.3 | 1.408 | -0.3 | 1.093 | 18.0 | 14.0 | 7.875 |
| 0.2 | 1.355 | -0.2 | 1.145 | 11.5 | 9.7 | 5.250 |
| 0.1 | 1.303 | -0.1 | 1.198 | 5.5 | 5.0 | 2.625 |

## READ THE TEC VOLTAGE

The voltage on the VTEC output pin is proportional to the voltage across the TEC and is measured at Connector J5/Pin 1 (ADN8833CB-EVALZ, the WLCSP evaluation board) or J6/Pin 11 (ADN8833CP-EVALZ, the LFCSP evaluation board). The relationship between the voltage on the VTEC output and the voltage across the TEC is as follows:

<!-- formula-not-decoded -->

where:

VTEC is the voltage across the TEC.

VLDR is the voltage measured at the LDR pin.

VSFB is the voltage measured at the SFB pin.

VVTEC is the voltage measured at the VTEC pin.

VREF is the reference voltage, 2.5 V .

## READ THE TEC CURRENT

The voltage on the ITEC output pin is proportional to the TEC current, and is measured at Connector J5/Pin 2 (ADN8833CBEVALZ) or J6/Pin 12 (ADN8833CP-EVALZ). Calculate the TEC current from the ITEC pin voltage as follows:

<!-- formula-not-decoded -->

where:

I TEC is the TEC current; defined as the current flowing into the TEC positive terminal TEC+ and out of the TEC negative terminal, TEC-.

VITEC is the voltage measured at the ITEC pin.

VREF is the reference voltage, 2.5 V .

RCS is the current sense gain, 0.525 V/A.

## TEC DRIVER CONTROL

The TEC driver has a linear driver LDR and a PWM driver with an SW output and a voltage feedback input pin, SFB. It is controlled by the voltage signal at the CONT pin. The equations for the linear and PWM driver outputs, respectively, are as follows:

<!-- formula-not-decoded -->

where:

is determined by the voltage at the VDD pin as

VCONT is the voltage at the CONT pin. VB

<!-- formula-not-decoded -->

The VLDR and V SFB voltages are limited by the power supply voltage with the upper limit of V VDD and the lower limit of 0 V .

## EVALUATION BOARD SCHEMATICS AND ARTWORK

Figure 5. ADN8833CB-EVALZ WLCSP Evaluation Board Schematic

<!-- image -->

13313-006

Figure 6. ADN8833CP-EVALZ LFCSP Evaluation Board Schematic

<!-- image -->

Figure 7. ADN8833CB-EVALZ Evaluation Board Top Layer

<!-- image -->

Figure 8. ADN8833CB-EVALZ Evaluation Board Third Layer

<!-- image -->

13313-009

Figure 9. ADN8833CB-EVALZ Evaluation Board Second Layer

<!-- image -->

13313-010

Figure 10. ADN8833CB-EVALZ Evaluation Board Bottom Layer

<!-- image -->

Figure 11. ADN8833CP-EVALZ Evaluation Board Top Layer

<!-- image -->

Figure 13. ADN8833CP-EVALZ Evaluation Board Third Layer

<!-- image -->

13313-012

Figure 12. ADN8833CP-EVALZ Evaluation Board Second Layer

<!-- image -->

13313-014

Figure 14. ADN8833CP-EVALZ Evaluation Board Bottom Layer

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 4. ADN8833CB-EVALZ WLCSP Evaluation Board

| Quantity | Reference | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 2 | C1, C2 | Ceramic capacitor, 10 µF, 10 V, 10%, X7R, 0805 | TaiyoYuden | LMK212B7106KG-TD |
| 4 | C3, C4, C5, C9 | Ceramic capacitor, 0.1 µF, 10 V, 10%, X7R, 0603 | Kemet | C0603C104K8RACTU |
| 1 | C10 | Tantalum capacitor, 100 µF, 6.3 V, 20%, 1411 | Vishay | 293D107X96R3B2TE3 |
| 1 | J1 | Jumper, 3-pin | Samtec | TSW-103-08-G-S |
| 1 | J2 | Jumper, 2-pin | Samtec | TSW-103-08-G-S |
| 2 | J4, J5 | Connector, double row, male, 12-pin | Samtec | TSW-112-08-G-D |
| 1 | L1 | Inductor, 1 µH | TOKO | 1286AS-H-1R0M |
| 1 | R1 | Resistor, 6.65 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | CRCW06036K65FKEA |
| 1 | R2 | Resistor, 10 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | ERJ-3EKF1002V |
| 1 | R3 | Resistor, 90.9 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060390K9FKEA |
| 1 | R4 | Resistor, 37.4 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060337K4FKEA |
| 1 | R5 | Resistor, 10.0 Ω, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060310R0FKEA |
| 1 | R19 | Resistor, 49.9 Ω, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060349R9FKEA |
| 8 | TP1, TP4, TP9, TP11, TP15, TP17, TP18, TP19 | Test point | Samtec | TSW-103-08-G-S |
| 1 | U1 | Ultracompact, 1 A, TEC driver,WLCSP package | Analog Devices, Inc. | ADN8833ACBZ-R7 |

Table 5. ADN8833CP-EVALZ LFCSP Evaluation Board

| Quantity | Reference | Description | Manufacturer | Part Number |
| - | - | - | - | - |
| 2 | C2, C12 | Ceramic capacitor, 10 µF, 10 V, 10%, X7R, 0805 | TaiyoYuden | LMK212B7106KG-TD |
| 5 | C3, C4, C5, C9, C11 | Ceramic capacitor, 0.1 µF, 10 V, 10%, X7R, 0603 | Kemet | C0603C104K8RACTU |
| 1 | C10 | Tantalum capacitor, 100 µF, 6.3 V, 20%, 1411 | Vishay | 293D107X06R3B2T |
| 1 | J1 | Jumper, 3-pin | Samtec | TSW-103-08-G-S |
| 1 | J2 | Jumper, 2-pin | Samtec | TSW-103-08-G-S |
| 2 | J4, J6 | Connector, male, 12-pin | Samtec | TSW-112-08-G-D |
| 1 | L1 | Inductor, 1 µH | Coilcraft | XFL3012-102ME |
| 1 | R1 | Resistor, 6.65 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | CRCW06036K65FKEA |
| 1 | R2 | Resistor, 10 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | ERJ-3EKF1002V |
| 1 | R3 | Resistor, 90.9 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060390K9FKEA |
| 1 | R4 | Resistor, 37.4 kΩ, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060337K4FKEA |
| 1 | R5 | Resistor, 10.0 Ω, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060310R0FKEA |
| 1 | R19 | Resistor, 49.9 Ω, 1/10 W, 1%, 0603, SMD | Vishay | CRCW060349R9FKEA |
| 7 | TP1, TP2, TP4, TP9, TP15, TP17, TP18 | Test point | Keystone | 5010 |
| 2 | TP2, TP11 | Connector | MILL-MAX | 3102-2-00-21-00-08-0 |
| 1 | U1 | Ultracompact, 1 A, TEC driver, LFCSP package | Analog Devices | ADN8833ACPZ-R7 |

## NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement.  This Agreement is made by and between you ('Customer') and Analog Devices, Inc. (' ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer agrees to  return to ADI the Evaluation  Board  at that  time.  LIMITATION OF  LIABILITY . THE  EVALUATION  BOARD PROVIDED  HEREUNDER  IS PROVIDED 'AS  IS' AND  ADI  MAKES NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2015  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property of  their respective  owners. UG13313-0-10/15(0)

<!-- image -->