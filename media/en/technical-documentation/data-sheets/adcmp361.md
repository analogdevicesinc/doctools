<!-- lastmod 2015-01-26 -->
<!-- image -->

Data Sheet

## FEATURES

400 mV ± 0.275% threshold Supply range: 1.7 V to 5.5 V Low quiescent current: 6.5 µA typical Input range includes ground Internal hysteresis: 9.3 mV typical Low input bias current: ±5 nA maximum Dual open-drain outputs Small SOT-23 package Qualified for automotive applications

## APPLICATIONS

Li-Ion monitoring Threshold detectors Relay driving Optoisolator driving Industrial control systems

Handheld instruments

## GENERAL DESCRIPTION

The ADCMP361 is a single low power, high accuracy comparator with a 400 mV reference in a 5-lead SOT-23 package. The internal 400 mV reference provides the ability to monitor low voltage supplies. The device operates on a supply voltage from 1.7 V to 5.5 V and only draws 6.5 µA typical, making it suitable for low power system monitoring and portable applications. Hysteresis is included in the comparators.

There are dual open-drain outputs to enable the comparator and reference circuit to be used in an inverting or noninverting configuration. The outputs can be pulled to any voltage up to a maximum of 5.5 V . The output stage is guaranteed to sink greater than 5 mA over temperature

The device is suitable for portable, commercial, industrial, and automotive applications.

## Single 0.275% Comparator and Reference with Dual Polarity Outputs

[ADCMP361](http://www.analog.com/ADCMP361?doc=ADCMP361.pdf)

## FUNCTIONAL BLOCK DIAGRAM

Figure 2. Typical Li-Ion Monitoring Application

<!-- image -->

<!-- image -->

Figure 3. Li-Ion Monitoring Waveforms

<!-- image -->

## ADCMP361

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Absolute Maximum Ratings............................................................ | 4 |
| Thermal Characteristics .............................................................. | 4 |
| ESD Caution.................................................................................. | 4 |
| Pin Configuration and Function Descriptions............................. | 5 |
| REVISION HISTORY | REVISION HISTORY |
| 5/14-Rev. Ato Rev. B | 5/14-Rev. Ato Rev. B |
| Changes to Adding Hysteresis Section and Added Figure 32; Renumbered Sequentially.............................................................. | 11 |
| 3/11-Rev. 0 to Rev.A | 3/11-Rev. 0 to Rev.A |
| Changes to Features Section............................................................ | 1 |
| Changes to Adding Hysteresis Section ........................................ | 11 |
| Added Figure 31, Renumbered Sequentially .............................. | 10 |
| Updated Outline Dimensions....................................................... | 12 |
| Changes to Ordering Guide.......................................................... | 12 |
| Added Automotive Products Section .......................................... | 12 |

2/07-Revision 0: Initial Version

| Typical Performance Characteristics ..............................................6 |
| - |
| Application Information................................................................ 11 |
| Comparators and Internal Reference ...................................... 11 |
| Power Supply............................................................................... 11 |
| Inputs ........................................................................................... 11 |
| Outputs........................................................................................ 11 |
| Adding Hysteresis....................................................................... 11 |
| Outline Dimensions....................................................................... 12 |
| Ordering Guide .......................................................................... 12 |
| Automotive Products................................................................. 12 |

## SPECIFICATIONS

VDD = 1.7 V to 5.5 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage | 399.3 | 400.4 | 401.5 | mV | V DD = 3.3 V, T A = 25°C |
|  | 391.2 | 400.4 | 407.7 | mV | V DD = 1.7V |
|  | 393.1 | 400.4 | 405.9 | mV | V DD = 3.3V |
|  | 393.1 | 400.4 | 405.8 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage | 381.1 | 391.1 | 400.9 | mV | V DD = 1.7V |
|  | 381.2 | 391.1 | 398.4 | mV | V DD = 3.3V |
|  | 381.0 | 391.1 | 398.2 | mV | V DD = 5.5V |
| Hysteresis=V TH(R) -V TH(F) | 2 | 9.3 | 13.5 | mV |  |
| Threshold Voltage Accuracy |  |  | ±0.275 | % | T A = 25°C,V DD = 3.3V |
| Threshold Voltage Temperature Coefficient |  | 16 |  | ppm/°C |  |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current |  | 6.5 | 9 | µA | V DD = 1.7V |
|  |  | 7.0 | 10 | µA | V DD = 5.5V |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  | 0.01 | 5 | nA | V DD = 1.7 V,V IN =V DD |
|  |  | 0.01 | 5 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAIN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  | 140 | 220 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  | 140 | 220 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  | 0.01 | 1 | µA | V DD = 1.7 V,V OUT =V DD |
|  |  | 0.01 | 1 | µA | V DD = 1.7 V,V OUT = 5.5V |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| High-to-Low Propagation Delay 2, 4 |  | 10 |  | µs | V DD = 5 V,V OL = 400mV |
| Low-to-High Propagation Delay 2, 4 |  | 8 |  | µs | V DD = 5 V,V OH = 0.9×V DD |
| Output Rise time 2, 4 |  | 0.5 |  | µs | V DD = 5 V,V O = (0.1 to 0.9)×V DD |
| Output Fall time 2, 4 |  | 0.07 |  | µs | V DD = 5 V,V O = (0.1 to 0.9)×V DD |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| V DD IN | -0.3V to +6V -0.3V to +6V -0.3V to +6V |
| OUT, |  |
| OUT |  |
| Operating Temperature Range | -40°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Lead Temperature |  |
| Soldering (10 sec) | 300°C |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL CHARACTERISTICS

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType | θ JA | Unit |
| - | - | - |
| 5-Lead SOT-23 | 240 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 4. Pin Configuration

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | OUT | Noninverting Open-Drain Output. |
| 2 | GND | Ground. |
| 3 | IN | Monitors analog input voltage on comparator.The other input of the comparator is connected to a 400 mVreference. |
| 4 | V DD | Power Supply. |
| 5 | OUT | Inverting Open-Drain Output. |

## Table 4. Pin Function Descriptions

ADCMP361

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 5. Distribution of Rising Input Threshold Voltage

<!-- image -->

Figure 6. Distribution of Hysteresis

<!-- image -->

Figure 7. Rising Input Threshold Voltage vs. Supply Voltage

<!-- image -->

Figure 8. Distribution of Falling Input Threshold Voltage

Figure 9. Rising Input Threshold Voltage vs. Temperature

<!-- image -->

Figure 10. Hysteresis vs. Temperature

<!-- image -->

<!-- image -->

Figure 11. Hysteresis vs. Supply Voltage

<!-- image -->

Figure 12. Quiescent Supply Current vs. Supply Voltage

<!-- image -->

Figure 13. Supply Current vs. Output Sink Current

<!-- image -->

Figure 14. Minimum Supply Voltage

Figure 15. Start-Up Supply Current

<!-- image -->

Figure 16. Supply Current vs. Output Sink Current

<!-- image -->

<!-- image -->

Figure 17. Supply Current vs. Output Sink Current

<!-- image -->

Figure 18. Low Level Input Bias Current

<!-- image -->

Figure 19. Output Saturation Voltage vs. Output Sink Current

<!-- image -->

Figure 20. Below Ground Input Bias Current

Figure 21. High Level Input Bias Current

<!-- image -->

Figure 22. Output Saturation Voltage vs. Output Sink Current

<!-- image -->

<!-- image -->

Figure 23. Output Saturation Voltage vs. Output Sink Current

<!-- image -->

Figure 24. Short-Circuit Current vs. Output Voltage

<!-- image -->

Figure 25. Propagation Delay vs. Input Overdrive

Figure 26. Short-Circuit Current vs. Output Voltage

<!-- image -->

Figure 27. Output Leakage Current vs. Output Voltage

<!-- image -->

06496-027

Figure 28. Rise and Fall Times vs. Output Pull-Up Resistor

<!-- image -->

## ADCMP361

Figure 29. Noninverting and Inverting Comparators Propagation Delay

<!-- image -->

## APPLICATION INFORMATION

The ADCMP361 is a low power comparator and reference circuit featuring a 400 mV reference that operates from 1.7 V to 5.5 V . The comparator is 0.275% accurate with a built-in hysteresis of 9.3 mV . There are two outputs, one the inverse of the other. This enables the ADCMP361 to be used as an inverting or a noninverting comparator circuit. These opendrain outputs are capable of sinking 40 mA.

## COMPARATORS AND INTERNAL REFERENCE

The comparator has one input available externally; the other comparator input is connected internally to the 400 mV reference. The rising input threshold voltage of the comparators is designed to be equal to that of the reference.

## POWER SUPPLY

The ADCMP361 is designed to operate from 1.7 V to 5.5 V . A 100 nF decoupling capacitor is recommended between VDD and GND.

## INPUTS

The comparator input is limited to the maximum VDD voltage range. The voltage on these inputs can be above VDD but never above the maximum allowed VDD voltage. When adding a resistor string to the input, take care when choosing resistor values. This is due to the fact that the input bias current will be in parallel with the bottom resistor, R2, of the input resistor divider string. This bottom resistor must therefore be chosen carefully in order to reduce the error introduced by this bias current (see Figure 30).

Figure 30. Input Bias Current Effect on Input Resistor String

<!-- image -->

## OUTPUTS

The open-drain comparator outputs are limited to the maximum specified VDD voltage range, regardless of the VDD voltage. These outputs are capable of sinking up 40 mA.

## ADDING HYSTERESIS

To prevent oscillations at the output caused by noise or slowly moving signals passing the switching threshold, each comparator has built-in hysteresis of approximately 9.3 mV . Positive feedback can be used to increase hysteresis.

For the configuration shown in Figure 31, two resistors are used to create different switching thresholds, depending on whether the input signal is increasing or decreasing in magnitude. When the input voltage is increasing, the threshold is above VREF, and when it is decreasing, the threshold is below VREF. VIN\_HI is the high input threshold used to trigger the output low to high transmission. VIN\_LO is the low input threshold used to trigger the output high to low transmission.

The upper input threshold level is given by

<!-- formula-not-decoded -->

assuming RLOAD &gt;&gt; R2, RPULLUP where VREF = 0.4 V .

The lower input threshold level is given by

<!-- formula-not-decoded -->

The hysteresis is the difference between these voltage levels and is given by

Figure 31. Comparator Configuration with Added Hysteresis

<!-- image -->

Figure 32. Noninverting Comparator Configuration with Hysteresis

<!-- image -->

<!-- image -->

## OUTLINE DIMENSIONS

Figure 33. 5-Lead Small Outline Transistor Package [SOT-23] (RJ-5) Dimensions shown in millimeters

<!-- image -->

## ORDERING GUIDE

| Model 1, 2 | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADCMP361YRJZ-REEL7 | -40°C to +125°C | 5-Lead SOT-23 | RJ-5 | M99 |
| ADCMP361WRJZ-RL7 | -40°C to +125°C | 5-Lead SOT-23 | RJ-5 | M99 |

## AUTOMOTIVE PRODUCTS

The ADCMP361W models are available with controlled manufacturing to support the quality and reliability requirements of automotive applications. Note that these automotive models may have specifications that differ from the commercial models; therefore, designers should review the Specifications section of this data sheet carefully. Only the automotive grade products shown are available for use in automotive applications. Contact your local Analog Devices account representative for specific product ordering information and to obtain the specific Automotive Reliability reports for these models.

<!-- image -->