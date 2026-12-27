<!-- lastmod 2025-09-05 -->
## PD60-4H-1461-CoE Hardware Manual

PD60-4H-1461-CoE is a single axis stepper motor servo drive for up to +48V supply voltage and up to 3Nm torque. A built-in magnetic encoder is used for closed loop operation of the motor. The modulecommunicatesusing the CANopen over EtherCAT® protocol. The PD60-4H-1461-CoE comes with a housing and can be interfaced with M8 type connectors.

Hardware Version V1.10 | Document Revision V1.20 · 2022-SEP-14

<!-- image -->

## Applications

- Manufacturing
- Lab-Automation

## Simplified Block Diagram

<!-- image -->

<!-- image -->

- Robotics

## Features

- Up to 3Nm
- Supply Voltage +24 to +48V DC
- Field Oriented Control (FOC) of the stepper motor
- CoE protocol
- Integrated position feedback · EtherCAT® interface
- NEMA24 size stepper motor
- Housing
- CNC
- Factory Automation

<!-- image -->

<!-- image -->

## Contents

| 2 | Order Codes | Order Codes | 4 |
| - | - | - | - |
| 3 | Mechanical and Electrical Interfacing . . . . . . . . . . . . . | Mechanical and Electrical Interfacing . . . . . . . . . . . . . | 5 5 |
|  | 3.1 Module Size | . . . . . . . |  |
|  | 3.2 | Supply Buffering . . . . . . . . . . . . . . . . . | 6 |
| 4 | Connectors and Signals | Connectors and Signals | 7 |
|  | 4.1 4.2 | Supply Connector C1 . . . . . . . . . EtherCAT IN Port | 8 9 |
|  | 4.3 | . . . . . . Connector C2 . . . . . . . . |  |
|  | 4.4 | . EtherCAT OUT Port Connector C3 . . . . . . . . . . . . . . . . . . . | 10 |
|  |  | LEDs Signals . . . . . . . . | 11 |
| 5 | Operational Ratings and Characteristics 5.1 Ratings . . . . . . | Operational Ratings and Characteristics 5.1 Ratings . . . . . . | 12 |
|  | 5.2 | Absolute Maximum | 12 |
|  |  | . . . . . Operational Ratings (Ambient Temperature 25°C) Requirements . . . . . . . . . . . . . . . | 12 12 |
| 6 | 5.3 Other 5.4 Torque | curve . . . . . . . . . . . . . . . . . . . | 13 |
|  | Figures Index | Figures Index | 14 |
| 7 | Tables Index | Tables Index | 15 |
| 8 | Supplemental Directives Producer Information | Supplemental Directives Producer Information | 16 |
|  | 8.1 8.2 | . . . . . . . . . . . . . . Copyright . . . . . . . . . . . . . | 16 16 |
|  | 8.3 | . . . . . . . . . Trademark Designations and Symbols . . . . . Target User . . . . . . . . . . . . . . | 16 16 |
|  |  | . . . . . . Disclaimer: |  |
|  | 8.4 8.5 |  | 16 |
|  | 8.6 | Life Support Systems . . . . . . . . Disclaimer: Intended Use . . . . . | 16 |
|  | 8.7 | . . . . . . . Collateral Documents & Tools . . . . . . . . . . | 17 |
| 9 | Revision History | Revision History | 18 |
|  | 9.1 | . . . . . . . . . . . . . . . . |  |
|  | 9.2 | 9.2 |  |
|  | Hardware Revision Document Revision | . . . . . . . . . . . . . . . . | 18 18 |

<!-- image -->

1

Features

3

## 1 Features

## Controller &amp; Driver

PD60-4H-1461-CoE is a single axis stepper motor servo drive for up to +48V supply voltage and ca. 3Nm torque. A built-in magnetic encoder is used for closed loop operation of the motor. The module communicates using the CANopen over EtherCAT® protocol. The PD60-4H-1461-CoE comes with a housing and can be interfaced with M8 type connectors.

- Motor current: up to 9A RMS
- Closed loop / FOC stepper motor operation
- Supply voltage: +24...+48V DC (nominal)
- Integrated Hall position sensor with a resolution of 16384

## Interface and IO

- Temperature rating: -30...+60° (standard version)
- 1x M8 power input connector
- -1x M8 EtherCAT IN port
- 1x EtherCAT interface
- -1x M8 EtherCAT OUT port
- Max. dimension: 152.5mm x 64mm x 73mm (L/W/H)

## Mechanical data

- Weight: ca. 1.6kg
- Forced cooling via housing and motor
- NEMA24 sized stepper motor with up to 3Nm

## Software

- CANopen-over-EtherCAT (COE) with DS402 standard protocol stack. Please see PD60-4H-1461-CoE COE firmware manual for more details.

<!-- image -->

## 2 Order Codes

Order Code

Order Code Description

| PD60-4H-1461-CoE | Stepper Motor Servo Drive, CANopen-over- EtherCAT firmware, housing, M8 connec- tors, Weight: ca. 1.6kg | 152mm x 64mm x 73mm |
| - | - | - |

Table 1: PD60-4H-1461-CoE Order Codes

A cable loom set is available for this module:

| PD-1461-CABLE | Cable loom for PD60-4H-1461-CoE : • 1x M8 cable for connecting to master (M8-RJ45) • 1x M8 cable for connecting multiple M8 drives (M8-M8) • 1x M8 cable for power (M8-open leads) |
| - | - |

Description Size (LxWxH)

Table 2: PD60-4H-1461-CoE Cable Loom

<!-- image -->

## 3 Mechanical and Electrical Interfacing

The PD60-4H-1461-CoE comes potted inside an aluminum housing with an overall size of 152.5mm (overall length including shaft) x 64mm (width) x 73mm (height).

152,5

## 3.1 Module Size

<!-- image -->

Figure 1: PD60-4H-1461-CoE Dimensions (all values in mm. Not for scale!)

<!-- image -->

## 3.2 Supply Buffering

LowESRelectrolyte caps are recommended to be connected to the power supply lines as close as possible to the drives. √

PD60-4H-1461-CoE includes limited onboard capacitance of ca. 450uF. Depending on your application and power supply make sure to add sufficient capacitors to the driver input to stabilize supply.

Rule of thumb for sizing the capacitance: C = 1000 µF A ∗ I SUPPLY with I SUPPLY = I rms ∗ 2 The capacitors should be selected with regard to high ripple current rating and providing enough headroom regarding the voltage rating. In addition to power stabilization (buffer) and filtering this added capacitor will also reduce any voltage spikes which might otherwise occur from a combination of high inductance power supply wires and the ceramic capacitors. In addition, it will limit slew-rate of power supply voltage at the module.

<!-- image -->

In addition, a regulated power supply is highly recommended.

## 4 Connectors and Signals

The PD60-4H-1461-CoE has 3 connectors altogether.

## NOTICE

NOTICE

Connector Description Start with power supply OFF and do not connect or disconnect motor during operation! Motor cable and motor inductance might lead to voltage spikes whenthemotoris(dis)connected while energized. These voltage spikes might exceed voltage limits of the driver MOSFETs and might permanently damage them. Therefore, always switch off / disconnect power supply or at least disable driver stage before connecting / disconnecting motor.

Take care of polarity, wrong polarity can destroy the board!

Figure 2: PD60-4H-1461-CoE side connectors (M8 type)

<!-- image -->

Type

| C1 | Power supply | M8, 4-pin, male, A-coding, Binder Series 718, PN 866319112100004 |
| - | - | - |
| C2 | EtherCAT IN port | M8, 4-pin, female, A-coding, Binder Series 718, PN 866618112100004 |
| C3 | EtherCAT OUT port | M8, 4-pin, female, A-coding, Binder Series 718, PN 866618112100004 |

Table 3: PD60-4H-1461-CoE connectors

<!-- image -->

## 4.1 Supply Connector C1

PN: 866319112100004, Series 718

Type: M8, 4-pin, male, A-coding Manufacturer: Binder

Figure 3: M8 power connector pins

<!-- image -->

Pin Signal Description

| 1 | GND | Supply ground |
| - | - | - |
| 2 | GND | Supply ground |
| 3 | +VM | Main drive supply, +24V...+48V DC |
| 4 | +VM | Main drive supply, +24V...+48V DC |

Table 4: Supply connector C1

<!-- image -->

## 4.2 EtherCAT IN Port Connector C2

PN: 866618112100004, Series 718

<!-- image -->

Figure 4: M8 EtherCAT IN pins

| 1 | TD+ | Transmit Data Plus, positive signal for the TD differential pair |
| - | - | - |
| 2 | RD+ | Receive Data Plus, positive signal for the RD differential pair |
| 3 | RD- | Receive Data Minus, negative signal for the RD differential pair |
| 4 | TD- | Transmit Data Minus, negative signal for the TD differential pair |

Type: M8, 4-pin, female, A-coding Manufacturer: Binder

Pin Signal Description

Table 5: EtherCAT IN connector C2

<!-- image -->

## 4.3 EtherCAT OUT Port Connector C3

PN: 866618112100004, Series 718

Figure 5: M8 EtherCAT OUT pins

<!-- image -->

Pin Signal Description

Table 6: EtherCAT OUT connector C3

| 1 | TD+ | Transmit Data Plus, positive signal for the TD differential pair |
| - | - | - |
| 2 | RD+ | Receive Data Plus, positive signal for the RD differential pair |
| 3 | RD- | Receive Data Minus, negative signal for the RD differential pair |
| 4 | TD- | Transmit Data Minus, negative signal for the TD differential pair |

Type: M8, 4-pin, female, A-coding Manufacturer: Binder

<!-- image -->

注，

1、产品表面不能有刮伤、变形、油污、毛剩等不良，

2、产品加工位置周边以及所有孔位倒角C0.2~

C0.3去毛剩（通孔需双面倒角），

## 4.4 LEDs Signals

f

巨

男

核对 1 精

CLASS

&gt; 8以下

&gt;8玉

＞飘1-ll沁

铝挤毓号

&gt;ll贮

米重1-四II I  &gt;400釭

未注尺

The PD60-4H-1461-CoE has 5 LEDs on the top side of the housing as given in the following drawing. 64

丈

9

LED Name

3、未标注尺寸公差按赈公差表加工，

4、外翼等级标准按黑我司厂内

d

5、周转方式s使用胶筐周转，铎屡用隔褫隔开，

Figure 6: PD60-4H-1461-CoE LEDs

<!-- image -->

Description HONGTECH

Table 7: PD60-4H-1461-CoE LEDs

| MCU | 核准 MCU status LED / heart beat | 核 对 制图 Green LED |
| - | - | - |
| 员标准管控， L/A IN | EtherCAT link IN status and activity | 孔威 2021-9-10 Green LED |
| L/A OUT | EtherCAT link OUT status and activity | Green LED |
| ECAT RUN | EtherCAT state machine RUN LED | Green LED |
| ECAT ERR | EtherCAT state machine ERR LED | Red LED |

鸿赞散热科技有限公司

TIIL,DlllllllllllllNOl'AI:  鹤-tl880JID血1

材质

Comment MATERIAL:

表面处理

文件编号

<!-- image -->

虹庇 1 日期 1

REV.  LTR.

妇諒据

1 签名

DA兀REVISION ORIGINOR

SIGN

CHECKED

A4-1

AL6061

客

厂

## 5 Operational Ratings and Characteristics

## 5.1 Absolute Maximum Ratings

Parameter

| Driver supply voltage | + VM | -0.5 | +56 | V |
| - | - | - | - | - |
| Working temperature range | T A | -30 | +60 | ° C |
| Storage temperature range | T S | -30 | +60 | ° C |

Table 8: Absolute maximum ratings

| NOTICE | manent damage to the device. This is a stress rating only and functional opera- tion of the device at those or any other conditions above those indicated in the operation listings of this specification is not implied. Exposure to maximum rat- ing conditions for extended periods may affect device reliability. |
| - | - |

## 5.2 Operational Ratings (Ambient Temperature 25°C)

Parameter

| Driver supply voltage | + VM | +24 |  | +48 | V |
| - | - | - | - | - | - |
| Ambient temperature | T A |  | +25 |  | ° C |

## 5.3 Other Requirements

Specifications Description or Value Symbol Symbol Min Min Abs. Max Typ Max Unit Unit

Table 9: Operational ratings

Table 10: Other requirements and characteristics

| Cooling | Free air or heat sink mounted depending on application and duty cycle |
| - | - |
| Working environment | Avoid dust, water, oil mist and corrosive gases, no condensation, no frosting |

1 This is the maximum current rating. This is not for continuous operation but depends on duty cycle, ambient temperature, and cooling.

<!-- image -->

## 5.4 Torque curve

The maxmimum torque of ca. 3 Nm can be reached in standstill operation.

<!-- image -->

Figure 7: PD60-4H-1461-CoE Torque curve closed-loop at 48V and 9A.

<!-- image -->

## 6 Figures Index

|  | . . . . . . . . | . . . . . . . . | . . . . . . . . | . . . . . . . . | . . . . . . . . | . . . . . . . . |
| - | - | - | - | - | - | - |
| 1 | PD60-4H-1461-CoE Dimensions PD60-4H-1461-CoE side | . | 5 7 | 5 6 | M8 EtherCAT OUT pins . | 10 11 |
| 2 3 | . connectors . . . . . . . . . . . . | . |  |  | . PD60-4H-1461-CoE LEDs . |  |
| 4 | M8 power connector pins M8 EtherCAT IN pins . . . | . . | 8 9 | 7 | . . . . PD60-4H-1461-CoE Torque curve | 13 |

<!-- image -->

## 7 Tables Index

|  | Loom |  |  | maximum . . . . . . |  |
| - | - | - | - | - | - |
| 2 3 | PD60-4H-1461-CoE Cable PD60-4H-1461-CoE connectors | 4 7 | 8 9 | Absolute ratings Operational . . . . . | 12 |
| 4 | . . . . . . | 8 |  | ratings | 12 12 |
|  | Supply connector C1 EtherCAT IN | 9 | 10 11 | . . . . . . Other requirements and characteristics Hardware Revision . . . . . . . . . . . |  |
| 5 | connector C2 . . EtherCAT . |  |  | . . . . . . . . . . | 18 18 |
| 6 | . OUT connector C3 | 10 | 12 | Document Revision . |  |

PD60-4H-1461-CoE LEDs . . . .

.

.

.

.

11

<!-- image -->

1

PD60-4H-1461-CoE Order Codes

.

.

.

4

7

## 8 Supplemental Directives

## 8.2 Copyright

## 8.1 Producer Information

TRINAMIC owns the content of this user manual in its entirety, including but not limited to pictures, logos, trademarks, and resources. © Copyright 2022 TRINAMIC. All rights reserved. Electronically published by TRINAMIC, Germany.

## 8.3 Trademark Designations and Symbols

Redistribution of sources or derived formats (for example, Portable Document Format or Hypertext Markup Language) must retain the above copyright notice, and the complete data sheet, user manual, and documentation of this product including associated application notes; and a reference to other available product-related documentation.

Trademark designations and symbols used in this documentation indicate that a product or feature is owned and registered as trademark and/or patent either by TRINAMIC or by other manufacturers, whose products are used or referred to in combination with TRINAMIC's products and TRINAMIC's product documentation.

## 8.4 Target User

This Hardware Manual is a non-commercial publication that seeks to provide concise scientific and technical user information to the target user. Thus, trademark designations and symbols are only entered in the Short Spec of this document that introduces the product at a quick glance. The trademark designation /symbol is also entered when the product or feature name occurs for the first time in the document. All trademarks and brand names used are property of their respective owners.

The documentation provided here, is for programmers and engineers only, who are equipped with the necessary skills and have been trained to work with this type of product.

## 8.5 Disclaimer: Life Support Systems

The Target User knows how to responsibly make use of this product without causing harm to himself or others, and without causing damage to systems or devices, in which the user incorporates the product.

TRINAMIC Motion Control GmbH &amp; Co. KG does not authorize or warrant any of its products for use in life support systems, without the specific written consent of TRINAMIC Motion Control GmbH &amp; Co. KG.

Information given in this document is believed to be accurate and reliable. However, no responsibility is assumed for the consequences of its use nor for any infringement of patents or other rights of third parties which may result from its use. Specifications are subject to change without notice.

Life support systems are equipment intended to support or sustain life, and whose failure to perform, when properly used in accordance with instructions provided, can be reasonably expected to result in personal injury or death.

## 8.6 Disclaimer: Intended Use

The data specified in this user manual is intended solely for the purpose of product description. No representations or warranties, either express or implied, of merchantability, fitness for a particular purpose or of any other nature are made hereunder with respect to information/specification or the products to which information refers and no guarantee with respect to compliance to the intended use is given.

<!-- image -->

TRINAMIC products are not designed nor intended for use in military or aerospace applications or environments or in automotive applications unless specifically designated for such use by TRINAMIC. TRINAMIC conveys no patent, copyright, mask work right or other trade mark right to this product. TRINAMIC assumes no liability for any patent and/or other trade mark rights of a third party resulting from processing or handling of the product and/or any other use of the product.

In particular, this also applies to the stated possible applications or areas of applications of the product. TRINAMIC products are not designed for and must not be used in connection with any applications where the failure of such products would reasonably be expected to result in significant personal injury or death (safety-Critical Applications) without TRINAMIC's specific written consent.

## 8.7 Collateral Documents &amp; Tools

This product documentation is related and/or associated with additional tool kits, firmware and other items, as provided on the product page at: www.trinamic.com.

<!-- image -->

## 9 Revision History

## 9.1 Hardware Revision

Version Date Author

## 9.2 Document Revision

Version Date Author Description Description

| V1.00 | 2022-JAN-04 | SK | First release. |
| - | - | - | - |
| V1.10 | 2022-JUL-19 | FV | Updated Features, Drawing and Torque curve. |
| V1.20 | 2022-SEP-14 | FV | Updated product picture. |

Table 11: Hardware Revision

| V1.10 | 2021-JAN-10 | MM/SK | Release Version |
| - | - | - | - |

Table 12: Document Revision

<!-- image -->