<!-- lastmod 2015-01-26 -->
<!-- image -->

Data Sheet

## FEATURES

Window monitoring with minimum processor I/O Individually monitoring N rails with only N + 1 processor I/O 400 mV , ± 0.275% threshold at VDD = 3.3 V, 25°C Supply range: 1.7 V to 5.5 V Low quiescent current: 17 µA maximum at 125°C Input range includes ground Internal hysteresis: 9.2 mV typical Low input bias current: 2.5 nA maximum Open-drain outputs Power good indication output Designated over voltage indication output Low profile (1 mm), 6-lead TSOT package

## APPLICATIONS

Supply voltage monitoring Li-Ion monitoring Portable applications

Handheld instruments

## GENERAL DESCRIPTION

The ADCMP671 voltage monitor consists of two low power, high accuracy comparators and reference circuits. It operates on a supply voltage from 1.7 V to 5.5 V and draws 17 µA maximum, making it suitable for low power system monitoring and portable applications. The part is designed to monitor and report supply undervoltage and overvoltage fault. The low input bias current and voltage reference allows resistor adjustable UV and OV threshold down to 400 mV. The ADCMP671 has two opendrain outputs: the PWRGD output indicates that the supply is within the UV and OV window, and the OV output indicates that the supply is overvoltage. This output combination allows users to window monitor N supplies with an N + 1 processor input/output (I/O). Each output is guaranteed to sink greater than 5 mA over temperature.

The ADCMP671 is available in 6-lead TSOT package. The device operates over the -40°C to +125°C temperature range.

## Low Power, Adjustable UV and OV Monitor with 400 mV, ±0.275% Reference

[ADCMP671](http://www.analog.com/ADCMP671)

## FUNCTIONAL BLOCK DIAGRAM

Figure 2. Comparator Thresholds vs. Temperature

<!-- image -->

<!-- image -->

## ADCMP671

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Applications....................................................................................... |
| Functional Block Diagram .............................................................. |
| General Description......................................................................... |
| Revision History ............................................................................... |
| Specifications..................................................................................... |
| Absolute Maximum Ratings............................................................ |
| Thermal Resistance ...................................................................... |
| ESD Caution.................................................................................. |
| Pin Configuration and Function Descriptions............................. |

## REVISION HISTORY

11/11-Revision 0: Initial Version

| Typical Performance Characteristics ..............................................9 |
| - |
| Applications Information.............................................................. 14 |
| Comparators and Internal Reference ...................................... 14 |
| Power Supply............................................................................... 14 |
| Inputs ........................................................................................... 14 |
| Hysteresis..................................................................................... 14 |
| Voltage Monitoring Scheme ..................................................... 14 |
| Outputs........................................................................................ 15 |
| Outline Dimensions....................................................................... 16 |
| Ordering Guide .......................................................................... 16 |

## SPECIFICATIONS

VDD = 1.7 V to 5.5 V , TA = 25°C, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage (V TH(R) ) | 396.6 | 400.4 | 404.3 | mV | V DD = 1.7V |
|  | 399.3 | 400.4 | 401.5 | mV | V DD = 3.3V |
|  | 398.5 | 400.4 | 402.2 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage(V TH(F) ) | 387 | 391 | 395.4 | mV | V DD = 1.7V |
|  | 389.2 | 391 | 392.9 | mV | V DD = 3.3V |
|  | 388.5 | 391 | 393.2 | mV | V DD = 5.5V |
| Rising Input Threshold Voltage Accuracy |  |  | ±0.275 | % | V DD = 3.3V |
| Falling Input Threshold Voltage Accuracy |  |  | ±0.475 | % | V DD = 3.3V |
| Hysteresis=V TH(R) -V TH(F) | 7.8 | 9.2 | 11.1 | mV |  |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  | 0.01 | 1 | nA | V DD = 1.7 V,V IN =V DD |
|  |  | 0.01 | 1 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  | 140 | 200 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  | 130 | 200 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  | 0.01 | 0.1 | µA | V DD = 1.7 V,V OUT =V DD |
|  |  | 0.01 | 0.1 | µA | V DD = 1.7 V,V OUT = 5.5V |
| DYNAMIC PERFORMANCE 2, 4 |  |  |  |  |  |
| High-to-Low Propagation Delay |  | 10 |  | µs | V DD = 5.5 V,V OL =400mV |
| Low-to-High Propagation Delay |  | 8 |  | µs | V DD = 5.5 V,V OH = 0.9×V DD |
| Output Rise Time |  | 0.5 |  | µs | V DD = 5.5 V,V OUT = (0.1 to 0.9)×V DD |
| Output Fall Time |  | 0.07 |  | µs | V DD = 5.5 V,V OUT = (0.1 to 0.9)×V DD |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current 5 |  | 5.7 | 10 | µA | V DD = 1.7V |
|  |  | 6.5 | 11 | µA | V DD = 5.5V |

## ADCMP671

VDD = 1.7 V to 5.5 V , 0°C ≤ TA ≤ 70°C, unless otherwise noted.

## Table 2.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage (V TH(R) ) | 395.3 |  | 405.3 | mV | V DD = 1.7V |
|  | 397.3 |  | 403.3 | mV | V DD = 3.3V |
|  | 396.8 |  | 403.8 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage (V TH(F) ) | 385.8 |  | 397.3 | mV | V DD = 1.7V |
|  | 386.2 |  | 394.8 | mV | V DD = 3.3V |
|  | 385.8 |  | 395.2 | mV | V DD = 5.5V |
| Rising Input Threshold Voltage Accuracy |  |  | ±0.75 | % | V DD = 3.3V |
| Falling Input Threshold Voltage Accuracy |  |  | ±1.1 | % | V DD = 3.3V |
| Hysteresis=V TH(R) -V TH(F) | 6.8 |  | 12.2 | mV |  |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  |  | 1 | nA | V DD = 1.7 V,V IN =V DD |
|  |  |  | 1 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAIN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  |  | 250 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  |  | 250 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  |  | 0.1 | µA | V DD = 1.7 V,V OUT =V DD |
|  |  |  | 0.1 | µA | V DD = 1.7 V,V OUT = 5.5V |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current 4 |  |  | 13 | µA | V DD = 1.7V |
|  |  |  | 14 | µA | V DD = 5.5V |

VDD = 1.7 V to 5.5 V , -40°C ≤ TA ≤ +85°C, unless otherwise noted.

## Table 3.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage (V TH(R) ) | 391.2 |  | 407.8 | mV | V DD = 1.7V |
|  | 393.1 |  | 405.9 | mV | V DD = 3.3V |
|  | 393.5 |  | 405.4 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage (V TH(F) ) | 383.3 |  | 400.9 | mV | V DD = 1.7V |
|  | 384.7 |  | 398.4 | mV | V DD = 3.3V |
|  | 384.4 |  | 398.2 | mV | V DD = 5.5V |
| Rising Input Threshold Voltage Accuracy |  |  | ±1.6 | % | V DD = 3.3V |
| Falling Input Threshold Voltage Accuracy |  |  | ±1.75 | % | V DD = 3.3V |
| Hysteresis=V TH(R) -V TH(F) | 5.4 |  | 12.6 | mV |  |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  |  | 1 | nA | V DD = 1.7 V,V IN =V DD |
|  |  |  | 1 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAIN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  |  | 250 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  |  | 250 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  |  | 0.1 | µA | V DD = 1.7 V,V OUT =V DD |
|  |  |  | 0.1 | µA | V DD = 1.7 V,V OUT = 5.5V |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current 4 |  |  | 14 | µA | V DD = 1.7V |
|  |  |  | 15 | µA | V DD = 5.5V |

## ADCMP671

VDD = 1.7 V to 5.5 V , -40°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 4.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| THRESHOLDS 1 |  |  |  |  |  |
| Rising Input Threshold Voltage (V TH(R) ) | 391.2 |  | 407.8 | mV | V DD = 1.7V |
|  | 393.1 |  | 405.9 | mV | V DD = 3.3V |
|  | 393.1 |  | 405.8 | mV | V DD = 5.5V |
| Falling Input Threshold Voltage (V TH(F) ) | 381.1 |  | 400.9 | mV | V DD = 1.7V |
|  | 381.2 |  | 398.4 | mV | V DD = 3.3V |
|  | 381 |  | 398.2 | mV | V DD = 5.5V |
| Rising Input Threshold Voltage Accuracy |  |  | ±1.6 | % | V DD = 3.3V |
| Falling Input Threshold Voltage Accuracy |  |  | ±2.2 | % | V DD = 3.3V |
| Hysteresis=V TH(R) -V TH(F) | 5.4 |  | 13.5 | mV |  |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Bias Current |  |  | 2.5 | nA | V DD = 1.7 V,V IN =V DD |
|  |  |  | 2.5 | nA | V DD = 1.7 V,V IN = 0.1V |
| OPEN-DRAIN OUTPUTS |  |  |  |  |  |
| Output LowVoltage 2 |  |  | 250 | mV | V DD = 1.7 V, I OUT =3mA |
|  |  |  | 250 | mV | V DD = 5.5 V, I OUT =5mA |
| Output Leakage Current 3 |  |  | 0.1 | µA | V DD = 1.7 V,V OUT =V DD |
|  |  |  | 0.1 | µA | V DD = 1.7 V,V OUT = 5.5V |
| POWER SUPPLY |  |  |  |  |  |
| Supply Current 4 |  |  | 16 | µA | V DD = 1.7V |
|  |  |  | 17 | µA | V DD = 5.5V |

## ABSOLUTE MAXIMUM RATINGS

Table 5.

| Parameter | Rating |
| - | - |
| V DD | -0.3V to +6V |
| INH, INL | -0.3V to +6V |
| OV, PWRGD | -0.3V to +6V |
| Output Short-Circuit Duration 1 | Indefinite |
| Input Current | -10mA |
| Operating Temperature Range | -40°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Lead Temperature |  |
| Soldering (10 sec) | 300°C |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |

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

<!-- image -->

Table 7. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | PWRGD | Open-Drain Active High Power Good Output. It asserts when the input falls within the UV and OV window, for example, INH high and INL low. |
| 2 | GND | Ground. |
| 3 | INH | Monitors for Supply Undervoltage FaultThrough an External Resistor Divider Network. It is internally connected to the noninverting input of a comparator.The other input of the comparator is connected to a 400 mVreference. |
| 4 | INL | Monitors for Supply Overvoltage FaultThrough an External Resistor Divider Network. It is internally connected to the inverting input of a comparator.The other input of the comparator is connected to a 400 mVreference. |
| 5 | V DD | Power Supply Pin. |
| 6 | OV | Open-Drain Output Active Low Overvoltage Fault Indication Output. It asserts when there is an overvoltage fault, for example, INL high. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

<!-- image -->

Figure 5. Distribution of Hysteresis

<!-- image -->

Figure 6. Rising Input Threshold Voltage vs. Temperature for Four Typical Parts

<!-- image -->

Figure 7. Distribution of Falling Input Threshold Voltage

Figure 8. Rising Input Threshold Voltage vs. Temperature for Various VDD Voltages

<!-- image -->

Figure 9. Rising Input Threshold Voltage vs. Supply Voltage

<!-- image -->

<!-- image -->

Figure 10. Hysteresis vs. Temperature for Four Typical Parts

<!-- image -->

Figure 11. Hysteresis vs. Supply Voltage

<!-- image -->

Figure 12. Quiescent Supply Current vs. Supply Voltage

<!-- image -->

Figure 13. Hysteresis vs. Temperature for Various VDD Voltages

Figure 14. Minimum Supply Voltage

<!-- image -->

Figure 15. Start-Up Supply Current

<!-- image -->

<!-- image -->

Figure 16. Supply Current vs. Output Sink Current for TA = -40°C

<!-- image -->

Figure 17 . Supply Current vs. Output Sink Current for TA = 85°C

<!-- image -->

Figure 18. Low Level Input Bias Current vs. Input Voltage

Figure 19. Supply Current vs. Output Sink Current for TA = 25°C

<!-- image -->

Figure 20. Below Ground Input Bias Current vs. Input Voltage

<!-- image -->

10160-021

Figure 21. High Level Input Bias Current vs. Input Voltage

<!-- image -->

<!-- image -->

Figure 22. Output Saturation Voltage vs. Output Sink Current for TA = 25°C

<!-- image -->

Figure 23. Output Saturation Voltage vs. Output Sink Current for TA = 85°C

<!-- image -->

Figure 24. Output Short-Circuit Current vs. Output Voltage

<!-- image -->

Figure 25. Output Saturation Voltage vs. Output Sink Current for TA = -40°C

Figure 26. Output Short-Circuit Current vs. Output Voltage

<!-- image -->

Figure 27. Output Leakage Current vs. Output Voltage

<!-- image -->

10160-028

<!-- image -->

Figure 28. Propagation Delay vs. Input Overdrive

<!-- image -->

Figure 29. Propagation Delay

<!-- image -->

Figure 30. Rise and Fall Times vs. Output Pull-Up Resistor

<!-- image -->

Figure 31. Output Voltage vs. Supply Voltage with Both INH and INL Low

Figure 32. Output Voltage vs. Supply Voltage with INH High and INL Low

<!-- image -->

Figure 33. Output Voltage vs. Supply Voltage with Both INH and INL High

<!-- image -->

## APPLICATIONS INFORMATION

The ADCMP671 is a UV and OV monitor with a built-in 400 mV reference that operates from 1.7 V to 5.5 V . The comparator is 0.275% accurate with a built-in hysteresis of 9.2 mV . The outputs are open-drain, capable of sinking 40 mA.

## COMPARATORS AND INTERNAL REFERENCE

There are two comparators inside the ADCMP671. The comparator with its noninverting input connected to the INH pin (and its inverting input connected internally to the 400 mV reference) is for undervoltage detection, and the comparator with its inverting input available through the INL pin (and its noninverting input connected internally to the 400 mV reference) is for overvoltage detection. The rising input threshold voltage of the comparators is designed to be equal to that of the reference.

## POWER SUPPLY

The ADCMP671 is designed to operate from 1.7 V to 5.5 V . A 0.1 µF decoupling capacitor is recommended between VDD and GND.

## INPUTS

The comparator inputs are limited to the maximum VDD voltage range. The voltage on these inputs can be more than VDD but never more than the maximum allowed VDD voltage. When adding a resistor string to the input, choose resistor values carefully because the input bias current is in parallel with the bottom resistor of the string. Therefore, choose the bottom resistor first to control the error introduced by the bias current.

To minimize the number of external components use three resistor dividers to program the UV and OV thresholds.

## HYSTERESIS

To prevent oscillations at the output caused by noise or slowly moving signals passing the switching threshold, each comparator has a built-in hysteresis of approximately 8.9 mV .

## VOLTAGE MONITORING SCHEME

When monitoring a supply rail, the desired nominal operating voltage for monitoring is denoted by VM, IM is the nominal current through the resistor divider, VOV is the overvoltage trip point, and VUV is the undervoltage trip point.

Figure 34 illustrates the voltage monitoring input connection. Three external resistors, RX, RY, and RZ, divide the positive voltage for monitoring (VM) into the high-side voltage (VH) and lowside voltage (VL). The high-side voltage is connected to the INH pin, and the low-side voltage is connected to the INL pin.

10160-034

Figure 34. Undervoltage/Overvoltage Monitoring Configuration

<!-- image -->

To trigger an overvoltage condition, the low-side voltage (in this case, VL) must exceed the 0.4 V threshold on the INL pin. The low-side voltage, VL, is given by the following equation:

<!-- formula-not-decoded -->

Also,

<!-- formula-not-decoded -->

Therefore, RZ, which sets the desired trip point for the overvoltage monitor, is calculated using the following equation:

<!-- formula-not-decoded -->

To trigger the undervoltage condition, the high-side voltage, VH, must fall below the 0.4 V threshold on the INH pin. The highside voltage, VH, is given by the following equation:

<!-- formula-not-decoded -->

Because RZ is already known, RY can be expressed as follows:

<!-- formula-not-decoded -->

When RY and RZ are known, RX is calculated using the following equation:

<!-- formula-not-decoded -->

If VM, IM, VOV, or VUV changes each step must be recalculated.

## Data Sheet

## OUTPUTS

The PWRGD output is used to indicate supply power good for the rail being monitored. It asserts if the monitored voltage falls within the UV and OV threshold window. The OV output acts as a dedicated overvoltage indication output, allows the board manager to take decisive action to protect the system from overvoltage faults. Both outputs are open-drain and can be pulled up to voltages above VDD. These outputs are capable of sinking current up to 40 mA.

In the multisupply monitoring application, multiple ADCMP671 can be used with their OV pin tied together to generate a single overvoltage fault alert signal, as shown in . During power up and power down, the power management processor of the board can manage supply sequencing based on PWRGD signals. In the event of supply overvoltage fault, the processor can react quickly to the provide necessary circuit protection because of its dedicated Figure 35 OV alert. The processor is also able to identify the faulty supply from combining the information on the PWRGD pins. This allows the processor to use the N + 1 input pins to individually monitor N channels of supplies.

## ADCMP671

Figure 35. N Rails Monitoring with N + 1 Processor I/O

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADCMP671-1YUJZ-RL7 | -40°C to +125°C | 6-Lead Thin Small Outline Transistor Package [TSOT] | UJ-6 | LLS |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->