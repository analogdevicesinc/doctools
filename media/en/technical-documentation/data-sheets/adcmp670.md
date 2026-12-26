<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Input polarities: one inverting and one noninverting

400 mV ± 1.5% threshold Supply range: 1.7 V to 5.5 V Low quiescent current: 6.5 µA typical Input range includes ground Internal hysteresis: 8.9 mV typical Low input bias current: ±10 nA maximum Open-drain outputs Supports wire-AND connections Low profile (1 mm) TSOT package Drop-in replacement for the LT6700-1

## APPLICATIONS

Li-Ion monitoring Portable applications Hand-held instruments Window comparators LED/relay driving Optoisolator driving Control systems

## GENERAL DESCRIPTION

The ADCMP670 consists of two low power, high accuracy, comparator and reference circuits in a 6-lead TSOT package. The internal 400 mV reference provides the ability to monitor low voltage supplies. The device operates on a supply voltage from 1.7 V to 5.5 V and draws only 6.5 µA typical, making it suitable for low power system monitoring and portable applications. Hysteresis is included in the comparators. The comparator outputs are open-drain and the output can be pulled up to any voltage up to 5.5 V . The output stage is guaranteed to sink greater than 5 mA over temperature.

The ADCMP670 is currently available in one model, the ADCMP670-1. This model has one inverting input and one noninverting input, making it suitable for use as a window comparator. The device is suitable for portable, commercial, industrial, and automotive applications.

## Dual Low Power 1.5% Comparator With 400 mV Reference

## ADCMP670

## FUNCTIONAL BLOCK DIAGRAM

Figure 2. Comparator Thresholds vs. Temperature

<!-- image -->

<!-- image -->

## ADCMP670

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 6 |
| Thermal Resistance ...................................................................... 6 |
| ESD Caution.................................................................................. 6 |
| Pin Configuration and Function Descriptions............................. 7 |

## REVISION HISTORY

7/09-Rev. 0 to Rev. A

Changes to Figure 12  ........................................................................ 9

2/07-Revision 0: Initial Version

| Typical Performance Characteristics ..............................................8 |
| - |
| Application Information................................................................ 13 |
| Comparators and Internal Reference ...................................... 13 |
| Power Supply............................................................................... 13 |
| Inputs ........................................................................................... 13 |
| Outputs........................................................................................ 13 |
| Adding Hysteresis....................................................................... 13 |
| Outline Dimensions....................................................................... 14 |
| Ordering Guide .......................................................................... 14 |

## SPECIFICATIONS

VDD = 1.7 V to 5.5 V , TA = 25°C, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage | 394 | 400 | 406 | mV | V DD = 1.7V |
|  | 395 | 400 | 405 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage | 386 | 391.1 | 401 | mV | V DD = 1.7V |
|  | 387 | 391.1 | 400 | mV | V DD = 5.5V |
| Hysteresis=V TH(R) -V TH(F) | 7 | 8.9 | 11 | mV |  |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  | 0.01 | 10 | nA | V DD = 1.7 V,V IN =V DD |
|  |  | 4 | 10 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  | 140 | 200 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  | 130 | 200 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  | 0.01 | 0.8 | µA | V DD =1.7 V,V OUT =V DD |
|  |  | 0.01 | 0.8 | µA | V DD =1.7 V,V OUT = 5.5V |
| DYNAMIC PERFORMANCE 2, 4 |  |  |  |  |  |
| High-to-Low Propagation Delay |  | 10 |  | µs | V DD = 5.5 V,V OL =400mV |
| Low-to-High Propagation Delay |  | 8 |  | µs | V DD = 5.5 V,V OH = 0.9×V DD |
| Output Rise Time |  | 0.5 |  | µs | V DD = 5.5 V,V O = (0.1 to 0.9)×V DD |
| Output Fall Time |  | 0.07 |  | µs | V DD = 5.5 V,V O = (0.1 to 0.9)×V DD |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current 5 |  | 5.7 | 10 | µA | V DD = 1.7V |
|  |  | 6.5 | 11 | µA | V DD = 5.5V |

## ADCMP670

VDD = 1.7 V to 5.5 V , 0°C ≤ TA ≤ 70°C, unless otherwise noted.

## Table 2.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage | 391 392.5 |  | 409 407.5 | mV mV | V DD = 1.7V V DD = 5.5V |
| Falling Input Threshold Voltage | 383.5 384.5 6.5 |  | 403.5 402.5 12.5 | mV mV mV | V DD = 1.7V V DD = 5.5V |
| Hysteresis=V TH(R) -V TH(F) INPUT CHARACTERISTICS Input Bias Current |  |  | 15 | nA nA | V DD = 1.7 V,V IN =V DD |
| OPEN-DRAIN OUTPUTS Output LowVoltage 2 |  |  | 15 250 | mV | V DD = 1.7 V,V IN = 0.1V |
| Output Leakage Current 3 |  |  | 250 1 1 13 14 | mV µA µA µA µA | V DD = 1.7 V, I OUT =3mA V DD = 5.5 V, I OUT =5mA V DD =1.7 V,V OUT =V DD V DD =1.7 V,V OUT = 5.5V |
| POWER SUPPLY Supply Current 4 |  |  |  |  | V DD = 1.7V V DD = 5.5V |

VDD = 1.7 V to 5.5 V , -40°C ≤ TA ≤ 85°C, unless otherwise noted.

## Table 3.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage | 390 |  | 410 | mV | V DD = 1.7V |
|  | 392 |  | 408 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage | 382.5 |  | 404.5 | mV | V DD = 1.7V |
|  | 383.5 |  | 403.5 | mV | V DD = 5.5V |
| Hysteresis=V TH(R) -V TH(F) | 5.5 |  | 13.0 | mV |  |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  |  | 15 | nA | V DD = 1.7 V,V IN =V DD |
|  |  |  | 15 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAIN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  |  | 250 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  |  | 250 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  |  | 1 | µA | V DD =1.7 V,V OUT =V DD |
|  |  |  | 1 | µA | V DD =1.7 V,V OUT = 5.5V |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current 4 |  |  | 14 | µA | V DD = 1.7V |
|  |  |  | 15 | µA | V DD = 5.5V |

VDD = 1.7 V to 5.5 V , -40°C ≤ TA ≤ 125°C, unless otherwise noted.

## Table 4.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage | 390 392 |  | 411 410 | mV mV | V DD = 1.7V V DD = 5.5V |
| Falling Input Threshold Voltage | 381.5 381.05 |  | 405.5 404.5 13.5 | mV mV mV | V DD = 1.7V V DD = 5.5V |
| Hysteresis=V TH(R) -V TH(F) INPUT CHARACTERISTICS Input Bias Current | 2 |  | 45 | nA | V DD = 1.7 V,V IN =V DD |
| OPEN-DRAIN OUTPUTS Output LowVoltage 2 |  |  | 45 250 | nA mV | V DD = 1.7 V,V IN = 0.1V |
| Output Leakage Current 3 |  |  | 250 1 1 16 17 | mV µA µA µA µA | V DD = 1.7 V, I OUT =3mA V DD = 5.5 V, I OUT =5mA V DD = 1.7 V,V OUT =V DD V DD = 1.7 V,V OUT = 5.5V |
| POWER SUPPLY Supply Current 4 |  |  |  |  | V DD = 1.7V V DD = 5.5V |

## ABSOLUTE MAXIMUM RATINGS

Table 5.

| Parameter | Range |
| - | - |
| V DD +INA, -INB | -0.3V to +6V -0.3V to +6V |
| OUTA, OUTB | -0.3V to +6V |
| Output Short Circuit Duration 1 | Indefinite |
| Input Current | -10mA |
| Operating Temperature Range | -40°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Lead Temperature |  |
| Soldering (10 sec) | 300°C |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |

1 When the output is shorted indefinitely, the use of a heat sink may be required to keep the junction temperature within the absolute maximum ratings.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 6. Thermal Resistance

| PackageType | θ JA | Unit |
| - | - | - |
| 6-LeadTSOT | 200 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

- [ ] 1 OUTA

- [ ] 6 OUTB

- [ ] 2 GND

- [ ] 5 V DD

- [ ] 3 +INA

- [ ] 4 -INB

ADCMP670-1

TOP VIEW

(Not to Scale)

06493-003

<!-- image -->

Figure 3. Pin Configuration

Table 7. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | OUTA | Open-Drain Output for Comparator A. |
| 2 | GND | Ground. |
| 3 | +INA | Monitors analog input voltageonComparator A. Connected to noninverting input.The other input of Comparator A is connected to a 400 mVreference. |
| 4 | -INB | Monitors analog input voltage on Comparator B. Connected to inverting input. The other input of Comparator B is connected to a 400 mVreference. |
| 5 | V DD | Power Supply Pin. |
| 6 | OUTB | Open-Drain Output for Comparator B. |

## ADCMP670

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

<!-- image -->

Figure 5. Distribution of Hysteresis

<!-- image -->

Figure 6. Rising Input Threshold Voltage vs. Temperature

<!-- image -->

Figure 7. Distribution of Falling Input Threshold Voltage

Figure 8. Rising Input Threshold Voltage vs. Temperature

<!-- image -->

Figure 9. Rising Input Threshold Voltage vs. Supply Voltage

<!-- image -->

<!-- image -->

Figure 10. Hysteresis vs. Temperature

Figure 11. Hysteresis vs. Supply Voltage

<!-- image -->

Figure 12. Quiescent Supply Current vs. Supply Voltage

<!-- image -->

## ADCMP670

<!-- image -->

Figure 13. Hysteresis vs. Temperature

Figure 14. Minimum Supply Voltage

<!-- image -->

Figure 15. Startup Supply Current

<!-- image -->

## ADCMP670

<!-- image -->

Figure 16. Supply Current vs. Output Sink Current

<!-- image -->

Figure 17. Supply Current vs. Output Sink Current

<!-- image -->

Figure 18. Low Level Input Bias Current

<!-- image -->

Figure 19. Supply Current vs. Output Sink Current

Figure 20. Below Ground Input Bias Current

<!-- image -->

Figure 21. High Level Input Bias Current

<!-- image -->

<!-- image -->

Figure 22. Output Saturation Voltage vs. Output Sink Current

Figure 23. Output Saturation Voltage vs. Output Sink Current

<!-- image -->

Figure 24. Output Short-Circuit Current

<!-- image -->

## ADCMP670

06493-023

<!-- image -->

Figure 25. Output Saturation Voltage vs. Output Sink Current

Figure 26. Output Short-Circuit Current

<!-- image -->

Figure 27. Output Leakage Current

<!-- image -->

## ADCMP670

<!-- image -->

Figure 28. Propagation Delay vs. Input Overdrive

Figure 29. Noninverting and Inverting Comparators Propagation Delay

<!-- image -->

Figure 30. Rise and Fall Times vs. Output Pull-Up Resistor

<!-- image -->

## APPLICATION INFORMATION

The ADCMP670 is a dual low power comparator with a built-in 400 mV reference that operates from 1.7 V to 5.5 V . The comparator is 1.5% accurate with a built-in hysteresis of 8.9 mV. The outputs are open-drain, capable of sinking 40 mA.

## COMPARATORS AND INTERNAL REFERENCE

Each comparator has one input available externally. Comparator A has a noninverting input and Comparator B has an inverting input available. The other comparator inputs are connected internally to the 400 mV reference. The rising input threshold voltage of the comparators is designed to be equal to that of the reference.

## POWER SUPPLY

The ADCMP670 is designed to operate from 1.7 V to 5.5 V . A 0.1 µF decoupling capacitor is recommended between VDD and GND.

## INPUTS

The comparator inputs are limited to the maximum VDD voltage range. The voltage on these inputs can be above VDD but never above the maximum allowed VDD voltage. When adding a resistor string to the input, care must be taken when choosing resistor values. This is due to the fact that the input bias current will be in parallel with the bottom resistor of the string. This bottom resistor must therefore be chosen first to control the error introduced by this bias current.

## OUTPUTS

The comparator outputs are open-drain and are also limited to the maximum specified VDD voltage range, regardless of the VDD voltage. These outputs are capable of sinking up to 40 mA. Outputs can be tied together to provide a window comparator with a single output.

## ADDING HYSTERESIS

To prevent oscillations at the output caused by noise or slowly moving signals passing the switching threshold, each comparator has built-in hysteresis of approximately 8.9 mV . Positive feedback can be used to increase hysteresis to the noninverting comparator.

## ADCMP670

## OUTLINE DIMENSIONS

<!-- image -->

* COMPLIANT TO JEDEC STANDARDS MO-193-AA WITH THE EXCEPTION OF PACKAGE HEIGHT AND THICKNESS.

Figure 31. . 6-Lead Thin Small Outline Transistor Package [TSOT] (UJ-6) Dimensions shown in millimeters

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADCMP670-1YUJZ-RL7 1 | -40°C to +125°C | 6-Lead Thin Small Outline Transistor Package [TSOT] | UJ-6 | M97 |

102808-A

## NOTES

ADCMP670

NOTES

<!-- image -->