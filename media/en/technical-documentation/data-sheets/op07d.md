<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Low offset voltage: 150 µV max

Input offset drift: 1.5 µV/°C max

Low noise: 0.25 μV p-p

High gain CMRR and PSRR: 115 dB min

Low supply current: 1.1 mA

Wide supply voltage range: ±4 V to ±18 V operation

## APPLICATIONS

Medical and industrial instrumentation

Sensors and controls

Thermocouple

RTDs

Strain bridges

Shunt current measurements

Precision filters

## GENERAL DESCRIPTION

The OP07D is a precision, ultralow offset amplifier. It integrates low power (1.1 mA typical), low input bias current (±1 nA maximum), and high CMRR/PSRR (130 dB) in the small DIP package. Operation is fully specified from ±5 V to ±15 V supply.

The OP07D provides higher accuracy than industry-standard OP07-type amplifiers due to Analog Devices' iPolar™ process, which supports enhanced performance in a smaller footprint. These performance enhancements include wider output swing, lower power, and higher CMRR (common-mode rejection ratio) and PSRR (power supply rejection ratio). The OP07D maintains stability of offsets and gain virtually regardless of variations in time or temperature. Excellent linearity and gain accuracy can be maintained at high closed-loop gains.

The OP07D is fully specified over the extended industrial temperature range of -40°C to +125°C. The OP07D amplifier is available in 8-lead DIP and the popular 8-lead, narrow SOIC lead-free packages.

## 150 μV Maximum Offset Voltage Op Amp

OP07D

## PIN CONFIGURATIONS

Figure 1. 8-Lead SOIC\_N (R-8), 8-Lead DIP (N-8)

<!-- image -->

## OP07D

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Pin Configurations ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

## 2/11-Rev. 0 to Rev. A

Changes to Output Voltage Swing Parameter  ............................... 4

Changes to Figure 42  ...................................................................... 12

Updated Outline Dimensions ....................................................... 13

Changes to Ordering Guide .......................................................... 14

## 12/05-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................5 |  |
| - | - |
| Thermal Resistance.......................................................................5 |  |
| ESD Caution...................................................................................5 |  |
| Typical Performance Characteristics ..............................................6 |  |
| Outline Dimensions....................................................................... | 13 |
| Ordering Guide .......................................................................... | 14 |

## SPECIFICATIONS

VS = ±5.0 V, T A = 25°C, unless otherwise specified.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  | 40 | 150 | μV |
|  |  | 0°C ≤T A ≤ 70°C |  |  | 250 | μV |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 350 | μV |
| Input Bias Current | I B |  |  | 0.2 | 1 | nA |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 1 | nA |
| Input Offset Current | I OS |  |  | 0.1 | 1 | nA |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 1 | nA |
| Input Voltage Range |  |  | -3.5 |  | +3.5 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = ±3V | 120 | 127 |  | dB |
| Open-Loop Gain |  | -40°C ≤T A ≤ +125°C | 120 |  |  | dB |
|  | A VO | R L = 2 kΩ to ground,V O = ±3V | 1000 | 10,000 |  | V/mV |
| Offset Voltage Drift |  | -40°C ≤T A ≤ +125°C | 1000 |  |  | V/mV |
|  | ∆ V OS / ∆ T | 0°C ≤T A ≤ 70°C |  | 0.5 | 1.8 | μV/°C |
|  |  | -40°C ≤T A ≤ +125°C |  | 0.5 | 1.4 | μV/°C |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage Swing | V OUT | R L = 10 kΩ to ground | ±3.95 | ±4.1 |  | V |
|  |  | -40°C ≤T A ≤ +125°C | ±3.95 |  |  | V |
|  |  | R L = 2 kΩ to ground | ±3.9 | ±4 |  | V |
|  |  | -40°C ≤T A ≤ +125°C | ±3.9 |  |  | V |
| Short-Circuit Current | I SC |  |  | 27 |  | mA |
| Output Current | I O | V O = 3.5V |  | 15 |  | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = ±4.0V to ±18.0V | 115 | 130 |  | dB |
|  |  | 0°C ≤T A ≤ 70°C | 115 |  |  | dB |
| Supply |  | -40°C ≤T A ≤ +125°C | 110 |  |  | dB |
| Current/Amplifier | I SY | V O = 0V |  | 1.1 | 1.25 | mA |
|  |  | 0°C ≤T A ≤ 70°C |  |  | 1.45 | mA |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 1.75 | mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 10 kΩ |  | 0.2 |  | V/μs |
| Gain Bandwidth Product | GBP |  |  | 0.6 |  | MHz |
| Phase Margin |  |  |  | 80 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.28 |  | μV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 10 |  | nV/ √ Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.074 |  | pA/ √ Hz |

## OP07D

VS = ±15 V, T A = 25°C, unless otherwise specified.

Table 2.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  | 45 | 150 | μV |
|  |  | 0°C ≤T A ≤ 70°C |  |  | 250 | μV |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 350 | μV |
| Input Bias Current | I B |  |  | 0.2 | 1 | nA |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 1 | nA |
| Input Offset Current | I OS |  |  | 0.2 | 1 | nA |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 1 | nA |
| Input Voltage Range |  |  | -13.5 |  | +13.5 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = ±13.0V | 120 | 140 |  | dB |
| Open-Loop Gain | A VO | R L = 2 kΩ to ground,V O = ±11V -40°C ≤T A ≤ +125°C | 1000 1000 | 10,000 |  | V/mV V/mV |
| Offset Voltage Drift | ∆ V OS / ∆ T | 0°C ≤T A ≤ 70°C |  | 0.5 | 2.5 | μV/°C |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage Swing | V OUT | R L = 10 kΩ to ground | ±13.95 | ±14 |  | V |
|  |  | -40°C ≤T A ≤ +125°C | ±13.9 |  |  | V |
|  |  | R L = 2 kΩ to ground -40°C ≤T A ≤ +125°C | ±13.75 ±13.7 | ±13.8 |  | V V |
| Short-Circuit Current | I SC |  |  | 30 |  | mA |
| Output Current | I O | V O = 13.5V |  | 15 |  | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = ±4.0V to ±18.0V | 115 | 130 |  | dB |
|  |  | 0°C ≤T A ≤ 70°C -40°C ≤T ≤ +125°C | 115 110 |  |  | dB dB |
| Supply Current/Amplifier | I SY | A V O = 0V |  | 1.1 | 1.3 | mA |
|  |  | 0°C ≤T A ≤ 70°C |  |  | 1.55 | mA |
|  |  | -40°C ≤T A ≤ +125°C |  |  | 1.85 | mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 10 kΩ |  | 0.2 |  | V/μs |
| Gain Bandwidth Product | GBP |  |  | 0.6 |  | MHz |
| Phase Margin |  |  |  | 80 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.25 |  | μV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 10 |  | nV/ √ Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.074 |  | pA/ √ Hz |

## ABSOLUTE MAXIMUM RATINGS

## Table 3.

| Parameter | Rating |
| - | - |
| Supply Voltage | ±18V |
| Input Voltage | ±V supply |
| Differential Input Voltage | ±0.7V |
| Output Short-Circuit Duration toGND | Indefinite |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +125°C |
| Junction Temperature Range | -65°C to +150°C |
| Lead Temperature (Soldering, 10 sec) | +300°C |

## ESD CAUTION

ESD  (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily  accumulate  on the human  body  and  test  equipment  and  can  discharge  without  detection.  Although  this  product  features proprietary  ESD  protection  circuitry,  permanent  damage  may  occur  on  devices  subjected  to  high  energy electrostatic discharges. Therefore, proper ESD precautions are recommended  to  avoid performance degradation or loss of functionality.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

Table 4.

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 8-Lead DIP (N-8) | 103 | 43 | °C/W |
| 8-Lead SOIC (R-8) | 158 | 43 | °C/W |

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 2. Number of Amplifiers vs. Offset Voltage

<!-- image -->

<!-- image -->

Figure 4. Number of Amplifiers vs. TCV OS

<!-- image -->

Figure 5. Number of Amplifiers vs. TCV OS

Figure 6. Offset Voltage vs. Temperature

<!-- image -->

Figure 7. Offset Voltage vs. Temperature

<!-- image -->

<!-- image -->

Figure 8. Supply Current vs. Temperature

Figure 9. Positive Output Voltage Swing vs. Temperature

<!-- image -->

Figure 10. Positive Output Voltage Swing vs. Temperature

<!-- image -->

## OP07D

<!-- image -->

Figure 11. Negative Output Voltage Swing vs. Temperature

Figure 12. Negative Output Voltage Swing vs. Temperature

<!-- image -->

Figure 13. Input Bias Current vs. Temperature

<!-- image -->

## OP07D

<!-- image -->

Figure 14. Input Bias Current vs. Temperature

<!-- image -->

Figure 15. CMRR vs. Temperature

<!-- image -->

Figure 16. Open-Loop Gain vs. Temperature

Figure 18. Short-Circuit Current vs. Temperature

<!-- image -->

<!-- image -->

Figure 19. Supply Current vs. Supply Voltage

<!-- image -->

<!-- image -->

Figure 20. Output Voltage Swing vs. Load Current

<!-- image -->

Figure 21. Output Voltage Swing vs. Load Current

<!-- image -->

Figure 22. Open-Loop Gain and Phase vs. Frequency

<!-- image -->

Figure 23. Closed-Loop Gain vs. Frequency

Figure 24. Closed-Loop Gain vs. Frequency

<!-- image -->

Figure 25. Overshoot vs. Capacitive Load

<!-- image -->

## OP07D

<!-- image -->

Figure 26. Overshoot vs. Capacitive Load

<!-- image -->

<!-- image -->

Figure 28. PSRR vs. Frequency

<!-- image -->

Figure 29. Output Impedance vs. Frequency

Figure 30. Output Impedance vs. Frequency

<!-- image -->

Figure 31. Voltage Noise Density vs. Frequency

<!-- image -->

<!-- image -->

Figure 32. Current Noise Density vs. Frequency

<!-- image -->

<!-- image -->

Figure 34. Large-Signal Transient

<!-- image -->

Figure 35. Large-Signal Transient

Figure 36. Positive Overload Recovery

<!-- image -->

Figure 37. Negative Overload Recovery

<!-- image -->

<!-- image -->

Figure 38. Positive Overload Recovery

<!-- image -->

Figure 39. Negative Overload Recovery

Figure 40. No Phase Reversal

<!-- image -->

Figure 41. Voltage Noise (0.1 Hz to 10 Hz)

<!-- image -->

05867-049

Figure 42. Optional Offset Nulling Circuit

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AA

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 43. 8-Lead Standard Small Outline Package [SOIC\_N] Narrow Body

(R-8)

Dimensions shown in millimeters and (inches)

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-001

CONTROLLING DIMENSIONSARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN. CORNER LEADS MAY BE CONFIGURED AS WHOLE OR HALF LEADS.

Figure 44. 8-Lead Plastic Dual In-Line Package [PDIP] (N-8)

Dimensions shown in inches and (millimeters)

012407-A

070606-A

| OP07D |
| - |

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| OP07DNZ | -40°C to +125°C | 8-Lead PDIP | N-8 |
| OP07DRZ | -40°C to +125°C | 8-Lead SOIC_N | R-8 |
| OP07DRZ-REEL | -40°C to +125°C | 8-Lead SOIC_N | R-8 |
| OP07DRZ-REEL7 | -40°C to +125°C | 8-Lead SOIC_N | R-8 |

1 Z = RoHS Compliant Part.

| OP07D |
| - |

## NOTES

| OP07D |
| - |

NOTES

<!-- image -->