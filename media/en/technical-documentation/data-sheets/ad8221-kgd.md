<!-- lastmod 2019-10-03 -->
<!-- image -->

## Known Good Die

## FEATURES

## Easy to use

Gain set with 1 external resistor (gain range 1 to 1000) Wide power supply operating range: ±2.3 V to ±18 V Temperature range for specified performance: -40°C to +85°C Operational up to 125°C 1 Excellent ac specifications 80 dB minimum CMRR to 10 kHz (gain = 1) 825 kHz typical, small signal -3 dB bandwidth (gain = 1) 2 V/µs typical slew rate (gain = 1) Low noise 8 nV/√Hz maximum input voltage noise at 1 kHz 0.25 µV p-p noise (gain = 100 to 1000) High accuracy dc performance 80 dB minimum CMRR dc to 60 Hz with 1 kΩ source impedance (gain = 1) 70 µV maximum input offset voltage 0.9 µV/°C maximum input offset voltage, average temperature coefficient 1.5 nA maximum input bias current Known Good Die (KGD): these die are fully guaranteed to

data sheet specifications.

## APPLICATIONS

Weigh scales Industrial process controls Bridge amplifiers Precision data acquisition systems Medical instrumentation Strain gages Transducer interfaces

## GENERAL DESCRIPTION

The AD8221-KGD is a gain programmable, high performance instrumentation amplifier (in-amp) that delivers high CMRR over frequency. High CMRR over frequency allows the AD8221KGD to reject wideband interference and line harmonics, greatly simplifying filter requirements. The AD8221-KGD maintains a minimum common-mode rejection ratio (CMRR) of 80 dB to 10 kHz at a gain = 1. Possible applications include precision data acquisition, biomedical analysis, and aerospace instrumentation.

Low voltage offset, low offset drift, low gain drift, high gain accuracy, and high CMRR make this device an excellent choice in applications that demand the best dc performance possible, such as bridge signal conditioning.

[Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=AD8221-KGD.pdf&product=AD8221-KGD&rev=0)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No lic ense is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## Precision Instrumentation Amplifier

[AD8221-KGD](https://www.analog.com/AD8221?doc=AD8221-KGD.pdf)

## CONNECTION DIAGRAM

<!-- image -->

Programmable gain affords the user design flexibility. A single resistor sets the gain from 1 to 1000. The AD8221-KGD operates on both single and dual supplies and is well suited for applications where ±10 V input voltages are encountered.

The AD8221-KGD is available in an 8-pad bare die, making it ideal for multichannel or space-constrained applications.

Performance is specified over the -40°C to +85°C industrial temperature range. Furthermore, the AD8221-KGD is operational from -40°C to +125°C 1 .

Additional application and technical information can be found in the AD8221 data sheet.

[1  See the AD8221 data sheet for expected operation from 85°C to 125°C.](https://www.analog.com/AD8221?doc=AD8221-KGD.pdf)

## [AD8221-KGD](https://www.analog.com/AD8221?doc=AD8221-KGD.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Connection Diagram ....................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 6 |

## REVISION HISTORY

9/2019-Revision 0: Initial Version

## Known Good Die

| ESD Caution...................................................................................6 |
| - |
| Pin Configuration and Function Descriptions..............................7 |
| Outline Dimensions..........................................................................8 |
| Die Specifications and Assembly Recommendations...............8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

Supply voltage (VS) = ±15 V, REF voltage (VREF) = 0 V , TA = 25°C, gain = 1, and load resistance (RL) = 2 kΩ, unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| CMRR |  |  |  |  |  |
| DC to 60 Hz with 1 kΩ Source Imbalance | Common-mode voltage (V CM ) = -10V to +10V |  |  |  |  |
| Gain = 1 |  | 80 |  |  | dB |
| Gain = 10 |  | 100 |  |  | dB |
| Gain = 100 |  | 120 |  |  | dB |
| Gain = 1000 |  | 130 |  |  | dB |
| At 10 kHz | V CM = -10V to +10V |  |  |  |  |
| Gain = 1 |  | 80 |  |  | dB |
| Gain = 10 |  | 90 |  |  | dB |
| Gain = 100 |  | 100 |  |  | dB |
| Gain = 1000 |  | 100 |  |  | dB |
| NOISE | RTI noise = √e NI 2 + (e NO /Gain) 2 |  |  |  |  |
| Voltage Noise, 1 kHz |  |  |  |  |  |
| Input Voltage Noise, e NI | +IN voltage (V +IN ), -IN voltage (V -IN ),V REF = 0V |  |  | 8 | nV/√Hz |
| Output Voltage Noise, e NO |  |  |  | 75 | nV/√Hz |
| Return to Input (RTI) | Frequency = 0.1 Hz to 10 Hz |  |  |  |  |
| Gain = 1 |  |  | 2 |  | µV p-p |
| Gain = 10 |  |  | 0.5 |  | µV p-p |
| Gain = 100 to 1000 |  |  | 0.25 |  | µV p-p |
| Current Noise | Frequency = 1 kHz |  | 40 |  | fA/√Hz |
|  | Frequency = 0.1 Hz to 10 Hz |  | 6 |  | pAp-p |
| VOLTAGE OFFSET 1 |  |  |  |  |  |
| Input Offset,V OSI | V S = ±5Vto ±15V |  |  | 70 | µV |
| Over Temperature | T A = -40°C to +85°C |  |  | 135 | µV |
| Average Temperature Coefficient |  |  |  | 0.9 | µV/°C |
| Output Offset,V OSO | V S = ±5Vto ±15V |  |  | 600 | µV |
| Over Temperature | T A = -40°C to +85°C |  |  | 1.00 | mV |
| Average Temperature Coefficient |  |  |  | 9 | µV/°C |
| Offset RTI vs. Supply (Power Supply Ratio) | V S = ±2.3V to ±18V |  |  |  |  |
| Gain = 1 |  | 90 | 110 |  | dB |
| Gain = 10 |  | 110 | 120 |  | dB |
| Gain = 100 |  | 124 | 130 |  | dB |
| Gain = 1000 |  | 130 | 140 |  | dB |
| INPUT CURRENT |  |  |  |  |  |
| Input Bias Current |  |  | 0.5 | 1.5 | nA |
| Over Temperature | T A = -40°C to +85°C |  |  | 2.0 | nA |
| Average Temperature Coefficient |  |  | 1 |  | pA/°C |
| Input Offset Current |  |  | 0.2 | 0.6 | nA |
| Over Temperature | T A = -40°C to +85°C |  |  | 0.8 | nA |
| Average Temperature Coefficient |  |  | 1 |  | pA/°C |

## [AD8221-KGD](https://www.analog.com/AD8221?doc=AD8221-KGD.pdf)

## Known Good Die

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| REFERENCE INPUT |  |  |  |  |  |
| Input Reference (R IN ) |  |  | 20 |  | kΩ |
| Input Current (I IN ) | V IN+ ,V IN- ,V REF = 0V |  | 50 | 60 | µA |
| Voltage Range |  | -V S |  | +V S | V |
| Reference Gain to Output |  |  | 1 ± 0.0001 |  | V/V |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range | V S = ±2.3V to ±18V | ±2.3 |  | ±18 | V |
| Quiescent Current |  |  | 0.9 | 1 | mA |
| Over Temperature | T A = -40°C to +85°C |  | 1 | 1.2 | mA |
| DYNAMIC RESPONSE |  |  |  |  |  |
| Small Signal -3 dB Bandwidth |  |  |  |  |  |
| Gain = 1 |  |  | 825 |  | kHz |
| Gain = 10 |  |  | 562 |  | kHz |
| Gain = 100 |  |  | 100 |  | kHz |
| Gain = 1000 |  |  | 14.7 |  | kHz |
| Settling Time 0.01% | 10V step |  |  |  |  |
| Gain = 1 to 100 |  |  | 10 |  | µs |
| Gain = 1000 |  |  | 80 |  | µs |
| Settling Time 0.001% | 10V step |  |  |  |  |
| Gain = 1 to 100 |  |  | 13 |  | µs |
| Gain = 1000 |  |  | 110 |  | µs |
| Slew Rate | Gain = 1 | 1.5 | 2 |  | V/µs |
|  | Gain = 5 to 100 | 2 | 2.5 |  | V/µs |
| GAIN | Gain = 1 + (49.4 kΩ/R G ) |  |  |  |  |
| Gain Range |  | 1 |  | 1000 | V/V |
| Gain Error | Output voltage (V OUT ) ± 10V |  |  |  |  |
| Gain = 1 |  |  |  | 0.03 | % |
| Gain = 10 |  |  |  | 0.3 | % |
| Gain = 100 |  |  |  | 0.3 | % |
| Gain = 1000 |  |  |  | 0.3 | % |
| Gain Nonlinearity | V OUT = -10V to +10V |  |  |  |  |
| Gain = 1 to 10 | R L = 10 kΩ |  | 3 | 10 | ppm |
| Gain = 100 | R L = 10 kΩ |  | 5 | 15 | ppm |
| Gain = 1000 | R L = 10 kΩ |  | 10 | 40 | ppm |
| Gain = 1 to 100 | R L = 2 kΩ |  | 10 | 95 | ppm |
| Gain vs. Temperature |  |  |  |  |  |
| Gain = 1 |  |  | 3 | 10 | ppm/°C |
| Gain > 1 2 |  |  |  | -50 | ppm/°C |
| INPUT |  |  |  |  |  |
| Input Impedance |  |  |  |  |  |
| Differential |  |  | 100&#124;&#124;2 |  | GΩ/pF |
| Common Mode |  |  | 100&#124;&#124;2 |  | GΩ/pF |
| Input Operating Voltage Range Over Temperature Input Operating Voltage Range | V S = ±2.3V to ±5V T A = -40°C to +85°C V S = ±5Vto ±18V | -V S + 1.9 -V S -V S |  | +V S - 1.1 +V S - 1.2 +V S - 1.2 | V V V |
| Over Temperature | T A = -40°C to +85°C | -V S + 2.0 |  | +V S - 1.2 | V |

## Known Good Die

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| OUTPUT | R L = 10 kΩ |  |  |  |  |
| Output Swing | V S = ±2.3V to ±5V | -V S + 1.1 |  | +V S - 1.2 | V |
| Over Temperature | T A = -40°C to +85°C | -V S + 1.4 |  | +V S - 1.3 | V |
| Output Swing | V S = ±5Vto ±18V | -V S + 1.2 |  | +V S - 1.4 | V |
| Over Temperature | T A = -40°C to +85°C | -V S + 1.6 |  | +V S - 1.5 | V |
| Short-Circuit Current |  |  | 18 |  | mA |
| TEMPERATURE RANGE |  |  |  |  |  |
| Specified Performance |  | -40 |  | +85 | °C |
| Operating Range 4 |  | -40 |  | +125 | °C |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Supply Voltage | ±18V |
| Internal Power Dissipation | 200mW |
| Output Short-Circuit Current | Indefinite |
| Input Voltage (Common-Mode) | ±V S |
| Differential Input Voltage | ±V S |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range 1 | -40°C to +125°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pad Configuration

<!-- image -->

## Table 3. Pad Function Descriptions

| Pad No. 1 | Mnemonic 1 | PadType | XCoordinate (µm) 2 | YCoordinate (µm) 2 | Description |
| - | - | - | - | - | - |
| 1 | -IN | Single | -379 | +951 | Negative Input Pad |
| 2A | R G | Double | -446 | +826 | Gain Setting Pad |
| 2B | R G | Single | -615 | +474 | Gain Setting Pad |
| 3A | R G | Single | -619 | +211 | Gain Setting Pad |
| 3B | R G | Double | -490 | -190 | Gain Setting Pad |
| 4 | +IN | Single | -621 | -622 | Positive Input Pad |
| 5 | -V S | Single | +635 | -823 | Negative Power Supply Pad |
| 6 | REF | Double | +649 | -339 | Reference Voltage Pad |
| 7 | V OUT | Single | +612 | +84 | Output Pad |
| 8 | +V S | Single | +636 | +570 | Positive Power Supply Pad |

2 The pad coordinates indicate the center of each pad, referenced to the center of the die.

## OUTLINE DIMENSIONS

Figure 3. 8-Pad Bare Die [CHIP] (C-8-14)

<!-- image -->

Dimensions shown in millimeters

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 4. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 1500 × 2155 | µm |
| Scribe Line Width | 75 × 75 | µm |
| Die Size | 1575 × 2230 | µm |
| Thickness | 304.8 | µm |
| Backside | None 1 | Not applicable |
| Passivation | OxyNitride | Not applicable |
| Bond Pads (Minimum) | 76 × 76 | µm |
| Bond Pad Composition | Titanium (Ti), tungsten (W) (99.5)/aluminum (Al), copper (Cu) (0.5) | % |

## Table 5. Assembly Recommendations

| AssemblyComponent | Recommendation |
| - | - |
| Die Attach | No special requirements |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Any |

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD8221-KGD-WP | -40°C to +85°C | 8-Pad Bare Die [CHIP], Waffle Pack | C-8-14 |

<!-- image -->

03-11-2019-A