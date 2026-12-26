<!-- lastmod 2018-07-10 -->
<!-- image -->

## Enhanced Product

## FEATURES

Low power: as low as 35 µA in measurement mode and 0.1 µA in standby mode at VS = 2.5 V Power consumption scales automatically with bandwidth Embedded, 32-level FIFO buffer minimizes processor load -3 dB bandwidth of up to 1.6 kHz Bandwidth selectable via serial command

Shock event detection Activity/inactivity monitoring Supply voltage range: 2.0 V to 3.6 V I/O voltage range: 1.7 V to VS SPI (3- or 4-wire) and I 2 C digital interfaces 10,000 g shock survival Pb free/RoHS compliant

Small and thin: 3 mm × 5 mm × 1 mm LGA package

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard)

Extended industrial temperature range: -55°C to +105°C Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Product change notification Qualification data available on request

## APPLICATIONS

Concussion and head trauma detection High force event detection

## 3-Axis, ±200 g Digital MEMS Accelerometer

[ADXL375-EP](http://www.analog.com/ADXL375?doc=ADXL375-EP.pdf)

## GENERAL DESCRIPTION

The ADXL375-EP is a small, thin, 3-axis accelerometer that provides low power consumption and high resolution measurement up to ±200 g . The digital output data is formatted as 16-bit, twos complement data and is accessible through a serial peripheral interface (SPI) (3- or 4-wire) or I 2 C digital interface.

An integrated memory management system with a 32-level first in, first out (FIFO) buffer can be used to store data to minimize host processor activity and lower overall system power consumption.

Low power modes enable intelligent motion-based power management with threshold sensing and active acceleration measurement at extremely low power dissipation.

The ADXL375-EP is supplied in a small, thin, 3 mm × 5 mm × 1 mm, 14-terminal land grid array (LGA).

Additional application and technical information can be found in the ADXL375 data sheet.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADXL375-EP.pdf&product=ADXL375-EP&rev=0)

## [ADXL375-EP](http://www.analog.com/ADXL375?doc=ADXL375-EP.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |

## REVISION HISTORY

7/2018-Revision 0: Initial Version

## Enhanced Product

| Thermal Resistance.......................................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Pin Configuration and Function Descriptions..............................5 |
| Typical Performance Characteristics ..............................................6 |
| Outline Dimensions..........................................................................7 |
| Ordering Guide .............................................................................7 |

## SPECIFICATIONS

TA = 25°C, VS = 2.5 V , VDD I/O = 2.5 V , acceleration = 0 g , CS = 10 µF tantalum, CI/O = 0.1 µF, and output data rate (ODR) = 800 Hz, unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ 1 | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Measurement Range 2 |  | ±180 | ±200 |  | g |
| Nonlinearity | Percentage of full scale |  | ±0.25 |  | % |
| Cross-Axis Sensitivity 3 |  |  | ±2.5 |  | % |
| SENSITIVITY | Each axis |  |  |  |  |
| Sensitivity at X OUT ,Y OUT , Z OUT 2, 4 | ODR ≤ 800 Hz | 18.4 | 20.5 | 22.6 | LSB/ g |
| Scale Factor at X OUT ,Y OUT , Z OUT 2, 4 | ODR ≤ 800 Hz | 44 | 49 | 54 | m g /LSB |
| Sensitivity Change Due to Temperature |  |  | ±0.02 |  | %/°C |
| 0 g OFFSET | Each axis |  |  |  |  |
| 0 g Output for X OUT ,Y OUT , Z OUT |  | -6000 | ±400 | +6000 | m g |
| 0 g Offset vs. Temperature |  |  | ±10 |  | m g /°C |
| NOISE | X-, y-, and z-axes |  | 5 |  | m g /√Hz |
| OUTPUT DATA RATE AND BANDWIDTH 5 | User selectable |  |  |  |  |
| Output Data Rate (ODR) 4, 6 |  | 0.1 |  | 3200 | Hz |
| SELF-TEST 7 |  |  |  |  |  |
| Output Change in Z-Axis |  |  | 6.4 |  | g |
| POWER SUPPLY |  |  |  |  |  |
| Operating Voltage Range (V S ) |  | 2.0 | 2.5 | 3.6 | V |
| Interface Voltage Range (V DDI/O ) |  | 1.7 | 1.8 | V S | V |
| Supply Current |  |  |  |  |  |
| Measurement Mode | ODR ≥ 100 Hz |  | 145 |  | µA |
|  | ODR ≤ 3 Hz |  | 35 |  | µA |
| Standby Mode |  |  | 0.1 |  | µA |
| Turn-On and Wake-UpTime 8 | ODR = 3200 Hz |  | 1.4 |  | ms |
| TEMPERATURE |  |  |  |  |  |
| Operating Temperature Range |  | -55 |  | +105 | °C |
| WEIGHT |  |  |  |  |  |
| Device Weight |  |  | 30 |  | mg |

1 Typical specifications are for at least 68% of the population of devices and are based on the worst case of mean ± 1 σ distribution, except for sensitivity, which represents the target value.

2  Minimum and maximum specifications represent the worst case of mean ± 3 σ distribution and are not guaranteed in production.

3 Cross axis sensitivity is defined as coupling between any two axes.

4 The output format for the 1600 Hz and 3200 Hz output data rates is different from the output format for the other output data rates. For more information, see the ADXL375 data sheet.

5  Bandwidth is the -3 dB frequency and is half the output data rate: bandwidth = ODR/2.

6 Output data rates &lt; 6.25 Hz exhibit additional offset shift with increased temperature.

7 Self test change is defined as the output ( g ) when the SELF\_TEST bit = 1 (DATA\_FORMAT register, Address 0x31) minus the output ( g ) when the SELF\_TEST bit = 0. Due to device filtering, the output reaches its final value after 4 × τ when enabling or disabling self test, where τ = 1/(data rate). For the self test to operate correctly, the part must be in normal power operation (LOW\_POWER bit = 0 in the BW\_RATE register, Address 0x2C).

8  Turn on and wake-up times are determined by the user defined bandwidth. At a 100 Hz data rate, the turn on and wake-up times are each approximately 11.1 ms. For other data rates, the turn on and wake-up times are each approximately τ + 1.1 ms, where τ = 1/(data rate).

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration, Any Axis Unpowered | 10,000 g |
| Powered | 10,000 g |
| V S | -0.3V to +3.9V |
| V DDI/O | -0.3V to +3.9V |
| Digital Pins | -0.3V toV DDI/O + 0.3V or 3.9 V, whichever is less |
| Output Short-Circuit Duration (Any Pin to Ground) | Indefinite |
| Temperature Range |  |
| Powered | -55°C to +105°C |
| Storage | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection, junction to ambient thermal resistance measured in a one cubic foot sealed enclosure. θJC is the junction to case thermal resistance.

## Table 3. Package Characteristics

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| CC-14-1 1 | 150 | 85 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V DDI/O | Digital Interface Supply Voltage. |
| 2 | GND | Ground. This pin must be connected to ground. |
| 3 | RESERVED | Reserved. This pin must be connected toV S or left open. |
| 4 | GND | Ground. This pin must be connected to ground. |
| 5 | GND | Ground. This pin must be connected to ground. |
| 6 | V S | Supply Voltage. |
| 7 | CS | Chip Select. |
| 8 | INT1 | Interrupt 1 Output. |
| 9 | INT2 | Interrupt 2 Output. |
| 10 | NC | Not Internally Connected. |
| 11 | RESERVED | Reserved. This pin must be connected to ground or left open. |
| 12 | SDO/ALT ADDRESS | SPI 4-Wire Serial Data Output (SDO)/I 2 C Alternate Address Select (ALT ADDRESS). |
| 13 | SDA/SDI/SDIO | I 2 C Serial Data (SDA)/SPI 4-Wire Serial Data Input (SDI)/SPI 3-Wire Serial Data Input and Output (SDIO). |
| 14 | SCL/SCLK | I 2 C Serial Communications Clock (SCL)/SPI Serial Communications Clock (SCLK). |

16865-002

## TYPICAL PERFORMANCE CHARACTERISTICS

Figure 3. X-Axis Offset Drift, 15 Devices Soldered to PCB, VS = 2.5 V

<!-- image -->

16865-004

<!-- image -->

Figure 4. Y-Axis Offset Drift, 15 Devices Soldered to PCB, VS = 2.5 V

<!-- image -->

Figure 5. Z-Axis Offset Drift, 15 Devices Soldered to PCB, VS = 2.5 V

<!-- image -->

Figure 6. X-Axis Sensitivity vs. Temperature, 15 Devices Soldered to PCB, VS = 2.5 V

Figure 7. Y-Axis Sensitivity vs. Temperature, 15 Devices Soldered to PCB, VS = 2.5 V

<!-- image -->

Figure 8. Z-Axis Sensitivity vs. Temperature, 15 Devices Soldered to PCB, VS = 2.5 V

<!-- image -->

## OUTLINE DIMENSIONS

PKG-003340

Figure 9. 14-Terminal Land Grid Array [LGA]

<!-- image -->

(CC-14-1) Dimensions shown in millimeters

| Model 1 | Temperature Range | Measurement Range ( g ) | Specified Voltage (V) | Package Description | Package Option |
| - | - | - | - | - | - |
| ADXL375SCCZ-EP | -55°C to +105°C | ±200 | 2.5 | 14-Terminal Land Grid Array [LGA] | CC-14-1 |
| ADXL375SCCZ-EP-RL7 | -55°C to +105°C | ±200 | 2.5 | 14-Terminal Land Grid Array [LGA] | CC-14-1 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

I 2 C refers to a communications protocol originally developed by Philips Semiconductors (now NXP Semiconductors).

<!-- image -->