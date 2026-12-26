<!-- lastmod 2021-07-23 -->
<!-- image -->

## EVAL-ADCA3270 User Guide UG-1931

One Technology Way · P .O. Box 9106 · Norwood, MA 02062-9106, U.S.A. · Tel: 781.329.4700 · Fax: 781.461.3113 · www.analog.com

## Evaluating the ADCA3270 DOCSIS 3.1 Power Doubler Amplifier, 45 MHz to 1218 MHz

## FEATURES

2-layer evaluation board with heat sink 75 Ω RF male connectors

## EVALUATION KIT CONTENTS

ADCA3270-EVALZ evaluation board

## EQUIPMENT NEEDED

RF signal generator

RF spectrum analyzer DOCSIS 3.0 and DOCSIS 3.1 signal generator DOCSIS 3.0 and DOCSIS 3.1 signal analyzer RF network analyzer 25 V, 500 mA power supply 0 V to 3 V voltage measurement unit range

## GENERAL DESCRIPTION

The ADCA3270-EVALZ evaluation board consists of a 2-layer printed circuit board (PCB) fabricated from a 32 mil laminate mounted to an aluminum heat sink. The heat sink assists in providing thermal relief to the device as well as mechanical support to the PCB. Mounting holes on the heat sink allow attachment to larger heat sinks for improved thermal management.

The ADCA3270-EVALZ is populated with components to interface the IC to a typical CATV application. J1 (RF\_IN) and J2 (RF\_OUT) are 75 Ω, N type, male connectors. The respective RF traces of the ports have a 75 Ω characteristic impedance. The ADCA3270-EVALZ is populated with components suitable for use over the -30°C to +110°C operating temperature range of the ADCA3270.

## ADCA3270-EVALZ PHOTOGRAPH (TOP SIDE)

Figure 1.

<!-- image -->

Access to VCC and GND is through a 3-pin header (P1) on the ADCA3270-EVALZ. The TSEN pin monitors the on-chip thermistor voltage.

RF traces are 75 Ω microstrip. Package ground leads and the exposed paddle connect directly to the ground plane. Multiple vias connect the LGA\_CAV ground paddle to the bottom ground plane to provide adequate electrical conduction and thermal conduction to the heat sink. The transfer of heat from the ADCA3270-EVALZ ground to the heat sink is further facilitated by the insertion of a piece of indium approximately the footprint of the LGA\_CAV between the ADCA3270-EVALZ bottom and the heat sink. There are no components on the bottom side of the PCB.

Consult the ADCA3270 data sheet in conjunction with this user guide when using the ADCA3270-EVALZ evaluation board.

26042-001

## UG-1931

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Evaluation Kit Contents................................................................... 1 |
| Equipment Needed........................................................................... 1 |
| ADCA3270-EVALZ Photograph (Top Side) ................................ 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Operating the ADCA3270-EVALZ................................................ 3 |

## REVISION HISTORY

7/2021-Revision 0: Initial Version

<!-- image -->

## [EVAL-ADCA3270 User Guide](https://www.analog.com/EVAL-ADCA3270)

| Recommended Bias Sequences ...................................................3 |
| - |
| Evaluation Board Schematic and Assembly Drawings.................4 |
| ADCA3270-EVALZ Assembly Information..............................6 |
| Ordering Information.......................................................................7 |

Bill of Materials  ..............................................................................7

## OPERATING THE ADCA3270-EVALZ

A 25 V , 500 mA power supply is required to provide the bias to the ADCA3270 on the ADCA3270-EVALZ board. Connect the positive terminal of the 25 V power supply to the VCC pin on P1 and the ground terminal to the GND pin. Connect the positive terminal of the voltage measurement unit to the TSEN pin and the ground terminal to the GND pin.

See the ADCA3270 data sheet for the typical dc current (total) supply value to expect when powering up the VCC supply and to convert the voltage readout on the TSEN pin to temperature (°C).

## RECOMMENDED BIAS SEQUENCES

## During Power-Up

The recommended bias sequence during power-up follows:

1. Set VCC to 24 V.
2. Apply the RF signal.

## During Power-Down

The recommended bias sequence during power-down follows:

1. Turn off the RF signal.
2. Set VCC to 0 V .

## Table 1. Header Connections to the ADCA3270

| Connector | Header Pin | ADCA3270 Pin |
| - | - | - |
| P1 | 1 | TSEN |
|  | 2 | GND |
|  | 3 | VCC |

## RF Measurements

To evaluate the ADCA3270, connect a 75 Ω RF signal source to the N type, male connector (J1), which can be a single or multitone source for distortion measurements, or a wideband DOCSIS signal source for analyzing modulation error ratio (MER) or bit error rate (BER) measurements. This input must not exceed 75 dBmV. The 75 Ω RF output signal is available on the N type, male connector (J2) and can interface directly with instruments (such as a spectrum analyzer or vector network analyzer) with a 75 Ω input impedance.

## EVALUATION BOARD SCHEMATIC AND ASSEMBLY DRAWINGS

Figure 2. ADCA3270-EVALZ Evaluation Board Schematic

<!-- image -->

<!-- image -->

26042-003

Figure 3. ADCA3270-EVALZ Assembly Drawing (Top Side)

<!-- image -->

Figure 4. ADCA3270-EVALZ Assembly Drawing (Bottom Side, No Components)

## ADCA3270-EVALZ ASSEMBLY INFORMATION

The PCB for the ADCA3270-EVALZ is assembled using normal manufacturing practices, excluding the J1 and J2 connectors, and the custom external aluminum heat sink. Once the PCB is assembled, it is mounted with 10 screws to the external heat sink as shown in Figure 5. The transfer of heat from the ADCA3270-EVALZ ground to the heat sink is enhanced by the

## [EVAL-ADCA3270 User Guide](https://www.analog.com/EVAL-ADCA3270)

insertion of a thin sheet of indium cut to approximately the footprint of the ADCA3270 and located between the via array on the bottom of the PCB (underneath the ADCA3270) and the heat sink. The J1 and J2 connectors are then mounted to the heat sink using two screws for each (see Figure 6). Then, the center conductor for the RF connectors is soldered to the PCB. Once complete, the ADCA3270-EVALZ is ready for testing.

Figure 5. ADCA3270-EVALZ Top Side, Fully Assembled

<!-- image -->

Figure 6. ADCA3270-EVALZ Side View

<!-- image -->

## ORDERING INFORMATION

## BILL OF MATERIALS

Table 2. Bill of Materials UG-1931

| Quantity | Designator | Description | Manufacturer |
| - | - | - | - |
| 1 | PCB | Not applicable | Analog Devices, Inc. |
| 1 | C10 | 0.01 µF capacitor | TDK |
| 1 | C11 | 2.2 µF capacitor | AVX |
| 6 | C4, C7, C8, C15, C18, and C19 | 10 nF capacitors | Samsung |
| 2 | C5, C6 | 2.0 pF capacitors | AVX |
| 1 | D1 | Precision, micropower shunt mode voltage reference, ADR5045AKSZ | Analog Devices |
| 3 | E1, E2, E3 | 1 kΩ at 100MHz | TaiyoYuden Co., Ltd. |
| 1 | E4 | 220 Ωat 100 MHz | TaiyoYuden Co., Ltd. |
| 2 | J1, J2 | 75 Ω, Ntype, male connectors, PE4504 | PASTERNACK |
| 1 | L1 | 2.2 µH | TaiyoYuden Co., Ltd. |
| 1 | P1 | 3-pin header, 087898-0306 | Molex Products |
| 1 | R12 | 0 Ωresistor | VISHAY |
| 1 | R4 | 0 Ωresistor | Panasonic |
| 1 | R5 | 1.5 kΩ resistor | Panasonic |
| 1 | R6 | 5.1 kΩ resistor | Panasonic |
| 1 | R7 | 3.3 kΩ resistor | Panasonic |
| 1 | R8 | 10 kΩ resistor | Stackpole Electronics, Inc. |
| 2 | T1, T3 | MRFXF0035 | MiniRF |
| 1 | T2 | MRFXF0026 | MiniRF |
| 1 | U1 | DOCSIS 3.1 power doubler amplifier,45MHzto 1218MHz, ADCA3270 | Analog Devices |
| 1 | External heat sink | E042774 | Analog Devices |
| 10 | Screws, 4-40,1/4 | 90403A106 | McMaster-Carr Supply Company |
| 10 | C1 to C3, C12, C13, C16, C17, C20 to C22 1 | 0402 capacitors | Not applicable |
| 1 | C14 2 | 0603 capacitor | Not applicable |
| 1 | C9 2 | 2.2 µF capacitor | AVX |
| 1 | D2 2 | PMEG10010ELRX | Nexperia USA, Inc. |
| 6 | R1, R2, R3, R9, R10, R11 1 | 0402 | Not applicable |

NOTES

<!-- image -->

## ESD Caution

ESD (electrostatic discharge) sensitive device . Charged devices and circuit boards can discharge without detection. Although this product features patented or proprietary protection circuitry, damage may occur on devices subjected to high energy ESD. Therefore, proper ESD precautions should be taken to avoid performance degradation or loss of functionality.

## Legal Terms and Conditions

By using the evaluation board discussed herein (together with any tools, components documentation or support materials, the 'Evaluation Board'), you are agreeing to be bound by the terms and conditions set forth below ('Agreement') unless you have purchased the Evaluation Board, in which case the Analog Devices Standard Terms and Conditions of Sale shall govern. Do not use the Evaluation Board until you have read and agreed to the Agreement. Your use of the Evaluation Board shall signify your acceptance of the Agreement. This Agreement is made by and between you ('Customer') and Analog Devices, Inc. ('ADI'), with its principal place of business at One Technology Way, Norwood, MA 02062, USA. Subject to the terms and conditions of the Agreement, ADI hereby grants to Customer a free, limited, personal, temporary, non-exclusive, non-sublicensable, non-transferable license to use the Evaluation Board FOR EVALUATION PURPOSES ONLY. Customer understands and agrees that the Evaluation Board is provided for the sole and exclusive purpose referenced above, and agrees not to use the Evaluation Board for any other purpose. Furthermore, the license granted is expressly made subject to the following additional limitations: Customer shall not (i) rent, lease, display, sell, transfer, assign, sublicense, or distribute the Evaluation Board; and (ii) permit any Third Party to access the Evaluation Board. As used herein, the term 'Third Party' includes any entity other than ADI, Customer, their employees, affiliates and in-house consultants. The Evaluation Board is NOT sold to Customer; all rights not expressly granted herein, including ownership of the Evaluation Board, are reserved by ADI. CONFIDENTIALITY. This Agreement and the Evaluation Board shall all be considered the confidential and proprietary information of ADI. Customer may not disclose or transfer any portion of the Evaluation Board to any other party for any reason. Upon discontinuation of use of the Evaluation Board or termination of this Agreement, Customer agrees to promptly return the Evaluation Board to ADI. ADDITIONAL RESTRICTIONS. Customer may not disassemble, decompile or reverse engineer chips on the Evaluation Board. Customer shall inform ADI of any occurred damages or any modifications or alterations it makes to the Evaluation Board, including but not limited to soldering or any other activity that affects the material content of the Evaluation Board. Modifications to the Evaluation Board must comply with applicable law, including but not limited to the RoHS Directive. TERMINATION. ADI may terminate this Agreement at any time upon giving written notice to  Customer.  Customer  agrees  to  return  to  ADI  the  Evaluation  Board  at  that  time.  LIMITATION  OF  LIABILITY . THE  EVALUATION  BOARD  PROVIDED  HEREUNDER  IS  PROVIDED 'AS  IS'  AND  ADI  MAKES  NO WARRANTIES OR REPRESENTATIONS OF ANY KIND WITH RESPECT TO IT. ADI SPECIFICALLY DISCLAIMS ANY REPRESENTATIONS, ENDORSEMENTS, GUARANTEES, OR WARRANTIES, EXPRESS OR IMPLIED, RELATED TO THE EVALUATION BOARD INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, TITLE, FITNESS FOR A PARTICULAR PURPOSE OR NONINFRINGEMENT OF INTELLECTUAL PROPERTY RIGHTS. IN NO EVENT WILL ADI AND ITS LICENSORS BE LIABLE FOR ANY INCIDENTAL, SPECIAL, INDIRECT, OR CONSEQUENTIAL DAMAGES RESULTING FROM CUSTOMER'S POSSESSION OR USE OF THE EVALUATION BOARD, INCLUDING BUT NOT LIMITED TO LOST PROFITS, DELAY COSTS, LABOR COSTS OR LOSS OF GOODWILL. ADI'S TOTAL LIABILITY FROM ANY AND ALL CAUSES SHALL BE LIMITED TO THE AMOUNT OF ONE HUNDRED US DOLLARS ($100.00). EXPORT. Customer agrees that it will not directly or indirectly export the Evaluation Board to another country, and that it will comply with all applicable United States federal laws and regulations relating to exports. GOVERNING  LAW. This Agreement shall be governed by and construed in accordance with the substantive laws of the Commonwealth of Massachusetts (excluding conflict of law rules). Any legal action regarding this Agreement will be heard in the state or federal courts having jurisdiction in Suffolk County, Massachusetts, and Customer hereby submits to the personal jurisdiction and venue of such courts. The United Nations Convention on Contracts for the International Sale of Goods shall not apply to this Agreement and is expressly disclaimed.

©2021  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks are the property  of their respective owners. UG26042-7/21(0)

<!-- image -->