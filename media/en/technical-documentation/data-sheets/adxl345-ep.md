<!-- lastmod 2015-12-01 -->
<!-- image -->

## Enhanced Product

## FEATURES

Ultralow power: as low as 23 µA in measurement mode and 0.1 µA in standby mode at VS = 2.5 V (typical) Power consumption scales automatically with bandwidth User-selectable resolution from 10 to 13 bits 4 m g /LSB scale factor in all g ranges 32-sample FIFO minimizes host processor load Single tap, double tap, and free-fall detection Activity/inactivity monitoring Supply voltage range: 2.0 V to 3.6 V I/O voltage range: 1.7 V to VS SPI (3- and 4-wire) and I 2 C digital interfaces Flexible interrupt modes mappable to either interrupt pin Measurement ranges selectable via serial command Bandwidth selectable via serial command 10,000 g shock survival Pb free/RoHS compliant

Small and thin: 3 mm × 5 mm × 1 mm LGA package

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Extended industrial temperature range (-55°C to +105°C) Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification

Qualification data available on request

## APPLICATIONS

Industrial equipment

Aerospace equipment

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADXL345-EP.pdf&product=ADXL345-EP&rev=B)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No lic ense is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## 3-Axis, ±2 /±4 /±8 /±16

## g g g g Digital Accelerometer

[ADXL345-EP](http://www.analog.com/ADXL345?src=ADXL345.pdf)

## GENERAL DESCRIPTION

The ADXL345-EP is an extended performance version of the ADXL345, which is a small, thin, ultralow power, 3-axis accelerometer with high resolution (13-bit) measurement at up to ±16 g . Digital output data is formatted as 16-bit twos complement and is accessible through either a SPI (3- or 4-wire) or I 2 C digital interface.

The ADXL345-EP is well suited for extended temperature range industrial and aerospace equipment. It measures the static acceleration of gravity in tilt-sensing applications, as well as dynamic acceleration resulting from motion or shock. Its high resolution (3.9 m g /LSB) enables measurement of inclination changes less than 1.0°.

Several special sensing functions are provided. Activity and inactivity sensing detect the presence or lack of motion by comparing the acceleration on any axis with user-set thresholds. Tap sensing detects single and double taps in any direction. Freefall sensing detects if the device is falling. These functions can be mapped individually to either of two interrupt output pins. An integrated memory management system with a 32-level first in, first out (FIFO) buffer can be used to store data to minimize host processor activity and lower overall system power consumption.

Low power modes enable intelligent motion-based power management with threshold sensing and active acceleration measurement at extremely low power dissipation.

The ADXL345-EP is supplied in a small, thin, 3 mm × 5 mm × 1 mm, 14-lead, enhanced plastic package.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## ADXL345-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Related Documents .......................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

4/13-Rev. A to Rev. B

Deleted Package Information Section, Figure 2, and Table 4, Renumbered Sequentially  .................................................................  5

2/13-Rev. 0 to Rev. A

Changes 354 to 345 in Figure 2  ....................................................... 5

12/11-Revision 0: Initial Version

## RELATED DOCUMENTS

The ADXL345-EP is, by definition, an extended performance variation of the ADXL345 accelerometer. All ADXL345 datasheet descriptions are applicable and not repeated in this document, so users should refer to it for complete functionality and product description. Information and data in this ADXL345-EP subset datasheet supersede those in the standard ADXL345 datasheet.

Absolute Maximum Ratings ............................................................5

Thermal Resistance .......................................................................5

ESD Caution...................................................................................5

Pin Configuration and Function Descriptions  ..............................6

Typical Performance Characteristics ..............................................7

Outline Dimensions ..........................................................................9

Ordering Guide .............................................................................9

## SPECIFICATIONS

TA = 25°C, VS = 2.5 V, VDD I/O = 1.8 V , acceleration = 0 g , CS = 10 µF tantalum, CI/O = 0.1 µF, output data rate (ODR) = 800 Hz, unless otherwise noted. All minimum and maximum specifications are guaranteed. Typical specifications are not guaranteed.

## Table 1.

| Parameter | Test Conditions | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Measurement Range | User selectable |  | ±2, ±4,±8,±16 |  | g |
| Nonlinearity | Percentage of full scale |  | ±0.5 |  | % |
| Inter-Axis Alignment Error |  |  | ±0.1 |  | Degrees |
| Cross-Axis Sensitivity 2 |  |  | ±1 |  | % |
| OUTPUT RESOLUTION | Each axis |  |  |  |  |
| All g Ranges | 10-bit resolution |  | 10 |  | Bits |
| ±2 g Range | Full resolution |  | 10 |  | Bits |
| ±4 g Range | Full resolution |  | 11 |  | Bits |
| ±8 g Range | Full resolution |  | 12 |  | Bits |
| ±16 g Range | Full resolution |  | 13 |  | Bits |
| SENSITIVITY | Each axis |  |  |  |  |
| Sensitivity at X OUT ,Y OUT , Z OUT | All g -ranges, full resolution | 230 | 256 | 282 | LSB/ g |
|  | ±2 g , 10-bit resolution | 230 | 256 | 282 | LSB/ g |
|  | ±4 g , 10-bit resolution | 115 | 128 | 141 | LSB/ g |
|  | ±8 g, 10-bit resolution | 57 | 64 | 71 | LSB/ g |
|  | ±16 g, 10-bit resolution | 29 | 32 | 35 | LSB/ g |
| Sensitivity Deviation from Ideal | All g -ranges |  | ±1.0 |  | % |
| Scale Factor at X OUT ,Y OUT , Z OUT | All g -ranges, full resolution | 3.5 | 3.9 | 4.3 | m g/ LSB |
|  | ±2 g , 10-bit resolution | 3.5 | 3.9 | 4.3 | m g/ LSB |
|  | ±4 g, 10-bit resolution | 7.1 | 7.8 | 8.7 | m g/ LSB |
|  | ±8 g, 10-bit resolution | 14.1 | 15.6 | 17.5 | m g/ LSB |
|  | ±16 g, 10-bit resolution | 28.6 | 31.2 | 34.5 | m g/ LSB |
| Sensitivity Change Due to Temperature |  |  | ±0.01 |  | %/°C |
| 0 g OFFSET | Each axis |  |  |  |  |
| 0 g Output for X OUT ,Y OUT |  | -150 | 0 | +150 | m g |
| 0 g Output for Z OUT |  | -250 | 0 | +250 | m g |
| 0 g Output Deviation from Ideal, X OUT ,Y OUT |  |  | ±35 |  | m g |
| 0 g Output Deviation from Ideal, Z OUT |  |  | ±40 |  | m g |
| 0 g Offset vs. Temperature for X-, Y-Axes |  |  | ±0.4 |  | mg/°C |
| 0 g Offset vs. Temperature for Z-Axis |  |  | ±1.2 |  | m g /°C |
| NOISE |  |  |  |  |  |
| X-, Y-Axes | ODR=100Hzfor±2 g , 10-bit resolution or all g -ranges, full resolution |  | 0.75 |  | LSB rms |
| Z-Axis | ODR=100Hzfor±2 g , 10-bit resolution or all g -ranges, full resolution |  | 1.1 |  | LSBrms |
| OUTPUT DATA RATE AND BANDWIDTH | User selectable |  |  |  |  |
| Output Data Rate (ODR) 3, 4, 5 |  | 0.1 |  | 3200 | Hz |
| SELF-TEST 6 |  |  |  |  |  |
| Output Change in X-Axis |  | 0.20 |  | 2.10 | g |
| Output Change in Y-Axis |  | -2.10 |  | -0.20 | g |
| Output Change in Z-Axis |  | 0.30 |  | 3.40 | g |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range (V S ) |  | 2.0 | 2.5 | 3.6 | V |
| Interface Voltage Range (V DDI/O ) |  | 1.7 | 1.8 | V S | V |
| Supply Current | ODR≥100Hz |  | 140 |  | µA |
| Standby Mode Leakage Current | ODR<10Hz |  | 23 0.1 |  | µA µA |
| Turn-On andWake-UpTime 7 | ODR=3200 Hz |  | 1.4 |  | ms |

## ADXL345-EP

| Parameter | Test Conditions | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| TEMPERATURE |  |  |  |  |  |
| Operating Temperature Range |  | -55 |  | +105 | °C |
| WEIGHT |  |  |  |  |  |
| Device Weight |  |  | 30 |  | mg |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration Any Axis, Unpowered | 10,000 g 10,000 g |
| Any Axis, Powered |  |
| V S | -0.3V to +3.9V |
| V DD I/O | -0.3V to +3.9V |
| Digital Pins | -0.3V toV DDI/O + 0.3V or 3.9 V, whichever is less |
| All Other Pins | -0.3V to +3.9V |
| Output Short-Circuit Duration (Any Pin to Ground) | Indefinite |
| Temperature Range Powered | -55°C to +105°C |
| Storage | -65°C to +150°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

Table 3. Package Characteristics

| PackageType | θ JA | θ JC | DeviceWeight |
| - | - | - | - |
| 14-Terminal LGA | 150°C/W | 85°C/W | 30mg |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration (Top View)

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V DDI/O | Digital Interface Supply Voltage. |
| 2 | GND | This pin must be connected to ground. |
| 3 | RESERVED | Reserved. This pin must be connected toV S or left open. |
| 4 | GND | This pin must be connected to ground. |
| 5 | GND | This pin must be connected to ground. |
| 6 | V S | Supply Voltage. |
| 7 | CS | Chip Select. |
| 8 | INT1 | Interrupt 1 Output. |
| 9 | INT2 | Interrupt 2 Output. |
| 10 | NC | Not Internally Connected. |
| 11 | RESERVED | Reserved. This pin must be connected to ground or left open. |
| 12 | SDO/ALT ADDRESS | Serial Data Output (SPI 4-Wire)/Alternate I 2 C Address Select (I 2 C). |
| 13 | SDA/SDI/SDIO | Serial Data (I 2 C)/Serial Data Input (SPI 4-Wire)/Serial Data Input and Output (SPI 3-Wire). |
| 14 | SCL/SCLK | Serial Communications Clock. SCL is the clock for I 2 C, and SCLK is the clock for SPI. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. X-Axis Zero g Offset vs. TemperatureEight Parts in Sockets, VS = 3.6 V

<!-- image -->

Figure 4. Y-Axis Zero g Offset vs. TemperatureEight Parts in Sockets, VS = VDD I/O = 3.6 V

<!-- image -->

Figure 5. Z-Axis Zero g Offset vs. TemperatureEight Parts in Sockets, VS = VDD I/O = 3.6 V

<!-- image -->

Figure 6. X-Axis Zero g Offset vs. TemperatureEight Parts in Sockets, VS = 2.5 V

Figure 7. Y-Axis Zero g Offset vs. TemperatureEight Parts Soldered to PCB, VS = VDD I/O = 2.5 V

<!-- image -->

Figure 8. Z-Axis Zero g Offset vs. TemperatureEight Parts Soldered to PCB, VS = VDD I/O = 2.5 V

<!-- image -->

<!-- image -->

Figure 9. X-Axis Sensitivity vs. TemperatureEight Parts in Sockets, VS = VDD I/O = 2.5 V

Figure 10. Z-Axis Sensitivity vs. TemperatureEight Parts in Sockets, VS = VDD I/O = 2.5 V

<!-- image -->

Figure 11. Y-Axis Sensitivity vs. TemperatureEight Parts in Sockets, VS = VDD I/O = 2.5 V

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

(CC-14-1) Solder Terminations Finish Is Au over Ni Dimensions shown in millimeters

| Model 1 | Measurement Range ( g ) | Specified Voltage (V) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL345TCCZ-EP | ±2, ±4, ±8, ±16 | 2.5 | -55°C to +105°C | 14-Terminal Land Grid Array [LGA] | CC-14-1 |
| ADXL345TCCZ-EP-RL7 | ±2, ±4, ±8, ±16 | 2.5 | -55°C to +105°C | 14-Terminal Land Grid Array [LGA] | CC-14-1 |
| ADXL345TCCZ-EP-RL | ±2, ±4, ±8, ±16 | 2.5 | -55°C to +105°C | 14-Terminal Land Grid Array [LGA] | CC-14-1 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

## ADXL345-EP

## NOTES

## Enhanced Product

## NOTES

ADXL345-EP

ADXL345-EP

NOTES

Analog Devices offers specific products designated for automotive applications; please consult your local Analog Devices sales representative for details. Standard products sold by Analog Devices are not designed, intended, or approved for use in life support, implantable medical devices, transportation, nuclear, safety, or other equipment where malfunction of the product can reasonably be expected to result in personal injury, death, severe property damage, or severe environmental harm. Buyer uses or sells standard products for use in the above critical applications at Buyer's own risk and Buyer agrees to defend, indemnify, and hold harmless Analog Devices from any and all damages, claims, suits, or expenses resulting from such unintended use.

©2009-2013  Analog  Devices,  Inc.  All  rights  reserved.  Trademarks  and registered  trademarks  are  the  property  of  their  respective  owners. D10413-0-4/13( B )

<!-- image -->