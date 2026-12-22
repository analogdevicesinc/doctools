<!-- lastmod 2018-02-27 -->
<!-- image -->

## Enhanced Product

## FEATURES

Bidirectional level translation Operates from 1.15 V to 5.5 V Low quiescent current &lt;5 µA No direction pin Supports defense and aerospace applications (AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly and test site One fabrication site Product change notification Qualification data available on request

## APPLICATIONS

SPI and MICROWIRE level translation Low voltage ASIC level translation Smart card readers Cell phones and cell phone cradles Portable communications devices Telecommunications equipment Network switches and routers Storage systems (SAN/NAS)

## GENERAL DESCRIPTIONS

The ADG3304-EP is a bidirectional logic level translator that contains four bidirectional channels. It can be used in multivoltage digital system applications, such as data transfer between a low voltage digital signal processing controller and a higher voltage device using SPI® and MICROWIRE™ interfaces. The internal architecture allows the device to perform bidirectional logic level translation without an additional signal to set the direction in which the translation takes place.

The voltage applied to VCCA sets the logic levels on the A side of the device, while VCCY sets the levels on the Y side. For proper operation, VCCA must always be less than VCCY. The VCCAcompatible logic signals applied to the A side of the device appear as VCCY-compatible levels on the Y side. Similarly, VCCY-

## Low Voltage, 1.15 V to 5.5 V, 4-Channel,

## Bidirectional Logic Level Translator

[ADG3304-EP](http://www.analog.com/ADG3304?doc=ADG3304-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

compatible logic levels applied to the Y side of the device appear as VCCA-compatible logic levels on the A side.

The enable pin (EN) provides three-state operation on both the A side and the Y side pins. When the EN pin is pulled low, the terminals on both sides of the device are in the high impedance state. The EN pin is referred to the VCCA supply voltage and driven high for normal operation.

The ADG3304-EP is available in compact 14-lead TSSOP package.

Full details about this enhanced product are available in the ADG3304 data sheet, which should be consulted in conjunction with this data sheet.

## ADG3304-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Descriptions ....................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

## 2/2018-Rev. 0 to Rev. A

Change to Features Section ............................................................. 1

Changes to Ordering Guide ............................................................ 8

## 10/2010-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................6 |
| - |
| ESD Caution...................................................................................6 |
| Pin Configurations and Function Descriptions............................7 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

VCCY = 1.65 V to 5.5 V , VCCA = 1.15 V to VCCY, GND = 0 V , TA = -55°C to +125°C unless otherwise noted.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - | - |
| LOGIC INPUTS/OUTPUTS |  |  |  |  |  |  |
| A Side |  |  |  |  |  |  |
| Input High Voltage 2 | V IHA | V CCA = 1.2V + 0.1 V/-0.05V | V CCA × 0.88 |  |  | V |
|  |  | V CCA = 1.8V ± 0.15V | V CCA × 0.72 |  |  | V |
|  |  | V CCA = 2.5V ± 0.2V | 1.7 |  |  | V |
|  |  | V CCA = 3.3V ± 0.3V | 2.2 |  |  | V |
|  |  | V CCA = 5V ± 0.5V | V CCA × 0.7 |  |  | V |
| Input LowVoltage 2 | V ILA | V CCA = 1.2V + 0.1 V/-0.05V |  |  | V CCA ×0.35 | V |
|  |  | V CCA = 1.8V ± 0.15V |  |  | V CCA ×0.35 | V |
|  |  | V CCA = 2.5V ± 0.2V |  |  | 0.7 | V |
|  |  | V CCA = 3.3V ± 0.3V |  |  | 0.8 | V |
|  |  | V CCA = 5V ± 0.5V |  |  | V CCA × 0.3 | V |
| Output High Voltage | V OHA | V Y =V CCY , I OH = 20 µA | V CCA - 0.4 |  |  | V |
| Output LowVoltage | V OLA | V Y = 0 V, I OL = 20 µA |  |  | 0.4 | V |
| Capacitance 2 | C A | f = 1 MHz, EN = 0 |  | 9 |  | pF |
| Leakage Current | I LA, Hi-Z | V A = 0 V/V CCA , EN = 0 |  |  | ±1 | µA |
| Y Side |  |  |  |  |  |  |
| Input High Voltage 2 | V IHY | V CCY = 1.8V ± 0.15V | V CCY × 0.67 |  |  | V |
|  |  | V CCY = 2.5V ± 0.2V | 1.7 |  |  | V |
|  |  | V CCY = 3.3V ± 0.3V | 2 |  |  | V |
| 2 |  | V CCY = 5V ± 0.5V | V CCY × 0.7 |  |  | V |
| Input LowVoltage | V ILY | V CCY = 1.8V ± 0.15V |  |  | V CCY ×0.35 | V |
|  |  | V CCY = 2.5V ± 0.2V |  |  | 0.7 | V |
|  |  | V CCY = 3.3V ± 0.3V |  |  | 0.8 | V |
|  |  | V CCY = 5V ± 0.5V |  |  | V CCY ×0.25 | V |
| Output High Voltage | V OHY | V A =V CCA , I OH = 20 µA | V CCY - 0.4 |  |  | V |
| Output LowVoltage | V OLY | V A = 0 V, I OL = 20 µA |  |  | 0.4 | V |
| Capacitance 2 | C Y | f = 1 MHz, EN = 0 |  | 6 |  | pF |
| Leakage Current | I LY, Hi-Z | V Y = 0 V/V CCY , EN = 0 |  |  | ±1 | µA |
| Enable (EN) |  |  |  |  |  |  |
| Input High Voltage 2 | V IHEN | V CCA = 1.2V + 0.1 V/-0.05V | V CCA × 0.88 |  |  | V |
|  |  | V CCA = 1.8V ± 0.15V | V CCA × 0.72 |  |  | V |
|  |  | V CCA = 2.5V ± 0.2V | 1.7 |  |  | V |
|  |  | V CCA = 3.3V ± 0.3V | 2.2 |  |  | V |
|  |  | V CCA = 5V ± 0.5V | V CCA × 0.7 |  |  | V |
| Input LowVoltage 2 | V ILEN | V CCA = 1.2V + 0.1 V/-0.05V |  |  | V CCA ×0.35 | V |
|  |  | V CCA = 1.8V ± 0.15V |  |  | V CCA ×0.35 | V |
|  |  | V CCA = 3.3V ± 0.3V |  |  |  | V |
|  |  |  |  |  | 0.8 |  |
|  |  | V CCA = 5V ± 0.5V |  |  | V CCA × 0.3 | V |
| Leakage Current | I LEN | V EN = 0 V/V CCA ,V A = 0V |  |  | ±1 | µA |
| Capacitance 2 | C EN |  |  | 3 |  | pF |
| Enable Time 2 | t EN | R S = R T =50Ω |  | 1 | 1.8 | µs |
|  |  | V Y = 0 V/V CCY (Y → A) |  |  |  |  |

## ADG3304-EP

## Enhanced Product

| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - | - |
| SWITCHING CHARACTERISTICS 2 |  |  |  |  |  |  |
| 3.3V ± 0.3V≤V CCA ≤V CCY ,V CCY =5V±0.5V |  |  |  |  |  |  |
| A → Y Level Translation |  | R S = R T = 50 Ω, C L = 50 pF |  |  |  |  |
| Propagation Delay | t P, A → Y |  |  | 6 | 15 | ns |
| Rise Time | t R, A → Y |  |  | 2 | 5 | ns |
| Fall Time | t F, A → Y |  |  | 2 | 5 | ns |
| Maximum Data Rate | D MAX, A → Y |  |  | 50 |  | Mbps |
| Channel-to-Channel Skew | t SKEW, A → Y |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW, A → Y |  |  | 3 |  | ns |
| Y → A Level Translation |  | R S = R T = 50 Ω, C L = 15 pF |  |  |  |  |
| Propagation Delay | t P,Y → A |  |  | 4 | 10 | ns |
| Rise Time | t R,Y → A |  |  | 1 | 5 | ns |
| Fall Time | t F,Y → A |  |  | 3 | 10 | ns |
| Maximum Data Rate | D MAX,Y → A |  |  | 50 |  | Mbps |
| Channel-to-Channel Skew | t SKEW,Y → A |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW,Y → A |  |  | 2 |  | ns |
| 1.8V ± 0.15V≤V CCA ≤V CCY ,V CCY = 3.3V ± 0.3V |  |  |  |  |  |  |
| A → YTranslation |  | R S = R T = 50 Ω, C L = 50 pF |  |  |  |  |
| Propagation Delay | t P, A → Y |  |  | 8 | 15 | ns |
| Rise Time | t R, A → Y |  |  | 2 | 8 | ns |
| Fall Time | t F, A → Y |  |  | 2 | 8 | ns |
| Maximum Data Rate | D MAX, A → Y |  |  | 50 |  | Mbps |
| Channel-to-Channel Skew | t SKEW, A → Y |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW, A → Y |  |  | 4 |  | ns |
| Y → ATranslation |  | R S = R T = 50 Ω, C L = 15 pF |  |  |  |  |
| Propagation Delay | t P,Y → A |  |  | 5 | 12 | ns |
| Rise Time | t R,Y → A |  |  | 2 | 5 | ns |
| Fall Time | t F,Y → A |  |  | 2 | 5 | ns |
| Maximum Data Rate | D MAX,Y → A |  |  | 50 |  | Mbps |
| Channel-to-Channel Skew | t SKEW,Y → A |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW,Y → A |  |  | 3 |  | ns |
| 1.15V to 1.3V≤V CCA ≤V CCY ,V CCY = 3.3V ± 0.3V |  |  |  |  |  |  |
| A → YTranslation |  | R S = R T = 50 Ω, C L = 50 pF |  |  |  |  |
| Propagation Delay | t P, A → Y |  |  | 9 | 27 | ns |
| Rise Time | t R, A → Y |  |  | 3 | 8 | ns |
| Fall Time | t F, A → Y |  |  | 2 | 8 | ns |
| Maximum Data Rate | D MAX, A → Y |  |  | 40 |  | Mbps |
| Channel-to-Channel Skew | t SKEW, A → Y |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW, A → Y |  |  | 10 |  | ns |
| Y → ATranslation |  | R S = R T = 50 Ω, C L = 15 pF |  |  |  |  |
| Propagation Delay | t P,Y → A |  |  | 5 | 13 | ns |
| Rise Time | t R,Y → A |  |  | 2 | 6 | ns |
| Fall Time | t F,Y → A |  |  | 2 | 6 | ns |
| Maximum Data Rate | D MAX,Y → A |  |  | 40 |  | Mbps |
| Channel-to-Channel Skew | t SKEW,Y → A |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW,Y → A |  |  | 4 |  | ns |

## Enhanced Product

## ADG3304-EP

| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - | - |
| 1.15V to 1.3V≤V CCA ≤V CCY ,V CCY = 1.8V ± 0.3V |  |  |  |  |  |  |
| A → YTranslation |  | R S = R T = 50 Ω, C L = 50 pF |  |  |  |  |
| Propagation Delay | t P, A → Y |  |  | 12 | 35 | ns |
| Rise Time | t R, A → Y |  |  | 7 | 18 | ns |
| Fall Time | t F, A → Y |  |  | 3 | 8 | ns |
| Maximum Data Rate | D MAX, A → Y |  |  | 25 |  | Mbps |
| Channel-to-Channel Skew | t SKEW, A → Y |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW, A → Y |  |  | 15 |  | ns |
| Y → ATranslation |  | R S = R T = 50 Ω, C L = 15 pF |  |  |  |  |
| Propagation Delay | t P,Y → A |  |  | 14 | 40 | ns |
| Rise Time | t R,Y → A |  |  | 5 | 24 | ns |
| Fall Time | t F,Y → A |  |  | 2.5 | 10 | ns |
| Maximum Data Rate | D MAX,Y → A |  |  | 25 |  | Mbps |
| Channel-to-Channel Skew | t SKEW,Y → A |  |  | 3 |  | ns |
| Part-to-Part Skew | t PPSKEW,Y → A |  |  | 23.5 |  | ns |
| 2.5V ± 0.2V≤V CCA ≤V CCY ,V CCY = 3.3V ± 0.3V |  |  |  |  |  |  |
| A → YTranslation |  | R S = R T = 50 Ω, C L = 50 pF |  |  |  |  |
| Propagation Delay | t P, A → Y |  |  | 7 | 15 | ns |
| Rise Time | t R, A → Y |  |  | 2.5 | 6 | ns |
| Fall Time | t F, A → Y |  |  | 2 | 8 | ns |
| Maximum Data Rate | D MAX, A → Y |  |  | 60 |  | Mbps |
| Channel-to-Channel Skew | t SKEW, A → Y |  |  | 1.5 |  | ns |
| Part-to-Part Skew | t PPSKEW, A → Y |  |  | 4 |  | ns |
| Y → ATranslation |  | R S = R T = 50 Ω, C L = 15 pF |  |  |  |  |
| Propagation Delay | t P,Y → A |  |  | 5 | 12 | ns |
| Rise Time | t R,Y → A |  |  | 1 | 6 | ns |
| Fall Time | t F,Y → A |  |  | 3 | 8 | ns |
| Maximum Data Rate | D MAX,Y → A |  |  | 60 |  | Mbps |
| Channel-to-Channel Skew | t SKEW,Y → A |  |  | 2 |  | ns |
| Part-to-Part Skew | t PPSKEW,Y → A |  |  | 3 |  | ns |
| POWER REQUIREMENTS |  |  |  |  |  |  |
| Power Supply Voltages | V CCA | V CCA ≤V CCY | 1.15 |  | 5.5 | V |
|  | V CCY |  | 1.65 |  | 5.5 | V |
| Quiescent Power Supply Current | I CCA | V A = 0 V/V CCA ,V Y = 0 V/V CCY , V CCA =V CCY = 5.5 V, EN = 1 |  | 0.17 | 5 | µA |
| I Three-State Mode Power Supply Current | CCY I Hi-Z, A | V A = 0 V/V CCA ,V Y = 0 V/V CCY , V CCA =V CCY = 5.5 V, EN = 1 V CCA =V CCY = 5.5 V, EN = 0 |  | 0.27 0.1 | 5 5 | µA µA |
|  | I Hi-Z,Y | V CCA =V CCY = 5.5 V, EN = 0 |  | 0.1 | 5 | µA |

1 TA for typical specifications is +25°C.

2  Guaranteed by design, not production tested.

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 2.

| Parameter | Rating |
| - | - |
| V CCA toGND | -0.3V to +7V |
| V CCY toGND | V CCA to +7V |
| Digital Inputs (A) | -0.3V to (V CCA + 0.3 V) |
| Digital Inputs (Y) | -0.3V to (V CCY + 0.3 V) |
| EN toGND | -0.3V to +7V |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| θ JA Thermal Impedance (4-Layer Board) 14-LeadTSSOP | 112.6°C/W |
| Lead Temperature, Soldering |  |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Only one absolute maximum rating can be applied at any one time.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 2. 14-Lead TSSOP Pin Configuration

<!-- image -->

Table 3. 14-Lead TSSOP Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V CCA | Power Supply Voltage Input for the A1 to A4 Input/Output (I/O) Pins (1.15V≤V CCA ≤V CCY |
| 2 | A1 | Input/Output A1. Referenced toV CCA . |
| 3 | A2 | Input/Output A2. Referenced toV CCA . |
| 4 | A3 | Input/Output A3. Referenced toV CCA . |
| 5 | A4 | Input/Output A4. Referenced toV CCA . |
| 6, 9 | NC | No Connect. |
| 7 | GND | Ground. |
| 8 | EN | Active High Enable Input. |
| 10 | Y4 | Input/Output Y4. Referenced toV CCY . |
| 11 | Y3 | Input/Output Y3. Referenced toV CCY . |
| 12 | Y2 | Input/Output Y2. Referenced toV CCY . |
| 13 | Y1 | Input/Output Y1. Referenced toV CCY . |
| 14 | V CCY | Power Supply Voltage Input for theY1 toY4 I/O Pins (1.65V≤V CC ≤ 5.5 V). |

## Table 4. Truth Table

| EN | YI/O Pins | AI/O Pins |
| - | - | - |
| 0 | Hi-Z 1 | Hi-Z 1 |
| 1 | Normal operation 2 | Normal operation 2 |

## OUTLINE DIMENSIONS

<!-- image -->

Figure 3. 14-Lead Thin Shrink Small Outline Package [TSSOP] (RU-14) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG3304SRU-EP-RL7 | -55°C to +125°C | 14-Lead Thin Shrink Small Outline Package [TSSOP] | RU-14 |
| ADG3304SRUZ-EP-RL7 | -55°C to +125°C | 14-Lead Thin Shrink Small Outline Package [TSSOP] | RU-14 |

## ORDERING GUIDE

1  Z= RoHS Compliant Part.

<!-- image -->