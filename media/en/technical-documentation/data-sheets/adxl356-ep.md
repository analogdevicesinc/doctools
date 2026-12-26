<!-- lastmod 2018-04-30 -->
<!-- image -->

## Enhanced Product

## FEATURES

Hermetic package offers excellent long-term stability 0 g offset vs. temperature (all axes): 0.75 m g /°C maximum Ultralow noise density (all axes): 80 µ g /√Hz Low power, VSUPPLY (LDO enabled) Measurement mode: 150 µA typical Standby mode: 21 µA typical User adjustable analog output bandwidth Integrated temperature sensor Voltage range options VSUPPLY with internal regulators: 2.25 V to 3.6 V V1P8ANA, V1P8DIG with internal LDO regulator bypassed: 1.8 V typical ± 10% 14-terminal, 6.0 mm × 5.6 mm × 2.05 mm, LCC package,

0.26 g

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly/test site One fabrication site Product change notification Qualification data available on request

## APPLICATIONS

Inertial measurement units (IMUs)/altitude and heading

reference systems (AHRSs) Platform stabilization systems Structural health monitoring Seismic imaging Tilt sensing Robotics Condition monitoring

## GENERAL DESCRIPTION

The ADXL356-EP is an analog output, low noise density, low 0 g offset drift, low power, 3-axis accelerometer with selectable measurement ranges. The ADXL356-EP supports the ±10 g and ±40 g ranges.

## Low Noise, Low Drift, Low Power, 3-Axis MEMS Accelerometer

[ADXL356-EP](http://www.analog.com/ADXL356?doc=ADXL356-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

The low noise of the ADXL356-EP over higher frequencies is ideal for wireless condition monitoring.

Additional application and technical information can be found in the ADXL356/ADXL357 data sheet.

The ADXL356-EP offers industry leading noise, minimal offset drift over temperature, and long-term stability, enabling precision application with minimal calibration.

1 Protected by U.S. Patents 8,472,270; 9,041,462; 8,665,627; 8,917,099; 6,892,576; 9,297,825; and 7,956,621.

## [ADXL356-EP](http://www.analog.com/ADXL356?doc=ADXL356-EP.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Enhanced Product Features ............................................................ |
| Applications....................................................................................... |
| Functional Block Diagram .............................................................. |
| General Description......................................................................... |
| Revision History ............................................................................... |
| Specifications..................................................................................... |
| Absolute Maximum Ratings............................................................ |

## REVISION HISTORY

4/2018-Revision 0: Initial Release

## Enhanced Product

| Thermal Resistance.......................................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Typical Performance Characteristics ..............................................7 |
| Outline Dimensions..........................................................................9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS

TA = 25°C, supply voltage (VSUPPLY) = 3.3 V , x-axis acceleration and y-axis acceleration = 0 g , z-axis acceleration = 1 g , and full-scale range = ±10 g , unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| SENSOR INPUT | Each axis |  |  |  |  |
| Output Full-Scale Range (FSR) | Supports two ranges |  | ±10/±40 |  | g |
| Resonant Frequency 1 |  |  | 5.5 |  | kHz |
| Nonlinearity | ±10 g |  | 0.1 |  | % |
| Cross Axis Sensitivity |  |  | 1 |  | % |
| SENSITIVITY | Ratiometric toV 1P8ANA |  |  |  |  |
| Sensitivity at X OUT ,Y OUT , and Z OUT | ±10 g | 73.6 | 80 | 86.4 | mV/ g |
|  | ±40 g | 18.4 | 20 | 21.6 | mV/ g |
| Sensitivity Change Due to Temperature | T A = -55°C to +125°C |  | ±0.01 |  | %/°C |
| 0 g OFFSET | Each axis, ±10 g |  |  |  |  |
| 0 g Output for X OUT ,Y OUT , and Z OUT | Referred toV 1P8ANA /2 | -375 | ±125 | +375 | m g |
| 0 g Offset vs.Temperature (X-Axis, Y-Axis, andZ-Axis) 2 | T A = -55°C to +125°C | -0.75 | ±0.5 | +0.75 | m g /°C |
| Vibration Rectification Error (VRE) 3 | Offset due to 7.5 g rms vibration, ±10 g range, in a 1 g orientation |  | <0.1 |  | g |
| NOISE DENSITY | ±10 g |  |  |  |  |
| X-Axis, Y-Axis, and Z-Axis |  |  | 80 |  | µ g /√Hz |
| Velocity RandomWalk | X-axis and y-axis |  | 45 |  | µm/sec/ √ Hr |
|  | Z-axis |  | 65 |  | µm/sec/ √ Hr |
| BANDWIDTH |  |  |  |  |  |
| Internal Low-Pass Filter Frequency SELF TEST | Fixed frequency, 50% response attenuation |  | 1500 |  | Hz |
| Output Change |  |  |  |  |  |
| Z-Axis | ±10 g range |  | 1.25 |  | g |
| POWER SUPPLY |  |  |  |  |  |
| Voltage Range |  |  |  |  |  |
| V SUPPLY 4 |  | 2.25 | 2.5 | 3.6 | V |
| Digital Interface Supply Voltage (V DDIO ) |  | V 1P8DIG | 2.5 | 3.6 | V |
| Analog Supply (V 1P8ANA ), Digital Supply (V 1P8DIG ) with Internal Low Dropout (LDO) Regulator Bypassed | V SUPPLY = 0V | 1.62 | 1.8 | 1.98 | V |
| Current |  |  |  |  |  |
| Measurement Mode |  |  |  |  |  |
| V SUPPLY (LDO Enabled) |  |  | 150 |  | µA |
| V 1P8ANA (LDO Disabled) |  |  | 138 |  | µA |
| V 1P8DIG (LDO Disabled) |  |  | 12 |  | µA |
| Standby Mode |  |  |  |  |  |
| V SUPPLY (LDO Enabled) |  |  | 21 |  | µA |
| V 1P8ANA (LDO Disabled) |  |  | 7 |  | µA |
| V 1P8DIG (LDO Disabled) |  |  | 10 |  | µA |
| Turn OnTime 5 | 10 g range |  | <10 |  | ms |
|  | Power-off to standby |  | <10 |  | ms |
| OUTPUT AMPLIFIER |  |  |  |  |  |
| Swing | No load | 0.03 |  | V 1P8ANA - | V |
| Output Series Resistance |  |  | 32 |  | kΩ |

## [ADXL356-EP](http://www.analog.com/ADXL356?doc=ADXL356-EP.pdf)

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| TEMPERATURE SENSOR |  |  |  |  |  |
| Output at 25°C |  |  | 963.3 |  | mV |
| Scale Factor |  |  | 3.0 |  | mV/°C |
| TEMPERATURE |  |  |  |  |  |
| Operating Temperature Range |  | -55 |  | +125 | °C |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Acceleration (Any Axis, 0.1 ms) | 5000 g |
| V SUPPLY ,V DDIO | 5.4V |
| V 1P8ANA ,V 1P8DIG Configured as Inputs | 1.98V |
| Digital Inputs (RANGE, ST1, ST2, STBY) | -0.3V toV DDIO + 0.3V |
| Analog Outputs (X OUT ,Y OUT ,Z OUT ,TEMP) | -0.3VtoV 1P8ANA +0.3V |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection junction to ambient thermal resistance measured in a one cubic foot sealed enclosure.

## Table 3. Thermal Resistance

| PackageType | θ JA | Unit |
| - | - | - |
| E-14-1 1 | 42 | °C/W |

1  Thermal impedance simulated values are based on a JEDEC 2S2P thermal test board with four thermal vias. See JEDEC JESD51.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | RANGE | Range Selection Pin. Set this pin to groundto selectthe±10 g range, orsetRANGEtoV DDIO to select the ±40 g range. |
| 2 | ST1 | Self Test Pin 1. This pin enables self test mode. |
| 3 | ST2 | Self Test Pin 2. This pin activates the electromechanical self test actuation. |
| 4 | TEMP | Temperature Sensor Output. |
| 5 | V DDIO | Digital Interface Supply Voltage. |
| 6 | V SSIO | Digital Ground. |
| 7 | STBY | Standby or Measurement Mode Selection Pin. Set STBY to ground to enter standby mode, or set STBY toV DDIO to enter measurement mode. |
| 8 | V 1P8DIG | Digital Supply. This pin requires a decoupling capacitor. IfV SUPPLY connectstoV SS , supply the voltage to this pin externally. |
| 9 | V SS | Analog Ground. |
| 10 | V 1P8ANA | Analog Supply. This pin requires a decoupling capacitor. IfV SUPPLY connectstoV SS , supply the voltage to this pin externally. |
| 11 | V SUPPLY | SupplyVoltage.WhenV SUPPLY equals 2.25V to 3.6 V,V SUPPLY enables the internal LDO regulators to generateV 1P8DIG andV 1P8ANA . ForV SUPPLY =V SS ,V 1P8DIG andV 1P8ANA are externally supplied. |
| 12 | X OUT | X-Axis Output. |
| 13 | Y OUT | Y-Axis Output. |
| 14 | Z OUT | Z-Axis Output. |

## TYPICAL PERFORMANCE CHARACTERISTICS

All figures include data for multiple devices and multiple lots, and they were taken in the ±10 g range, unless otherwise noted.

<!-- image -->

Figure 3. X-Axis Zero g Offset Normalized Relative to 25°C vs. Temperature for Multiple Devices

Figure 4. Y-Axis Zero g Offset Normalized Relative to 25°C vs. Temperature for Multiple Devices

<!-- image -->

Figure 5. Z-Axis Zero g Offset Normalized Relative to 25°C vs. Temperature for Multiple Devices

<!-- image -->

16381-050

Figure 6. Temperature Sensor Output and Linear Offset vs. Temperature for Multiple Devices

<!-- image -->

<!-- image -->

Figure 7. X-Axis Change in Sensitivity Relative to 25°C vs. Temperature for Multiple Devices

Figure 8. Y-Axis Change in Sensitivity Relative to 25°C vs. Temperature for Multiple Devices

<!-- image -->

Figure 9. Z-Axis Change in Sensitivity Relative to 25°C vs. Temperature for Multiple Devices

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

05-27-2016-B

Figure 10. 14-Terminal Ceramic Leadless Chip Carrier [LCC]

(E-14-1) Dimensions shown in millimeters

| Model 1 | OutputMode | Measurement Range ( g ) | Specified Voltage(V) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - | - |
| ADXL356TEZ-EP | Analog | ±10, ±40 | 3.3 | -55°C to +125°C | 14-Terminal LCC | E-14-1 |
| ADXL356TEZ-EP-RL | Analog | ±10, ±40 | 3.3 | -55°C to +125°C | 14-Terminal LCC, 13'Reel | E-14-1 |
| ADXL356TEZ-EP-RL7 | Analog | ±10, ±40 | 3.3 | -55°C to +125°C | 14-Terminal LCC, 7'Reel | E-14-1 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->