<!-- lastmod 2015-09-25 -->
<!-- image -->

## FEATURES

True single-supply operation

Input voltage range extends below ground Output swings rail-to-rail Single-supply capability from 5 V to 30 V Dual-supply capability from ±2.5 V to ±15 V High load drive

Capacitive load drive of 350 pF, G = +1

Minimum output current of 15 mA

Excellent ac performance for low power 800 µA maximum quiescent current per amplifier Unity-gain bandwidth: 1.8 MHz Slew rate of 3 V/μs

Good dc performance

800 µV maximum input offset voltage

2 µV/°C typical offset voltage drift

25 pA maximum input bias current

Low noise

13 nV/√Hz @ 10 kHz No phase inversion

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range (-55°C to +125°C)

Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Photodiode preamps Active filters 12-bit to 14-bit data acquisition systems Low power references and regulators

## Single-Supply, Rail-to-Rail Low Power FET-Input Op Amp

AD822-EP

## CONNECTION DIAGRAM

<!-- image -->

## GENERAL DESCRIPTION

The AD822-EP is a dual precision, low power FET input op amp that can operate from a single supply of 5 V to 30 V or dual supplies of ±2.5 V to ±15 V . It has true single-supply capability with an input voltage range extending below the negative rail, allowing the AD822 to accommodate input signals below ground in the single-supply mode. Output voltage swing extends to within 10 mV of each rail, providing the maximum output dynamic range.

Figure 2. Input Voltage Noise vs. Frequency

<!-- image -->

Offset voltage of 800 µV maximum, offset voltage drift of 2 µV/°C, input bias currents below 25 pA, and low input voltage noise provide dc precision with source impedances up to a gigaohm. The 1.8 MHz unity-gain bandwidth, -93 dB THD at 10 kHz, and 3 V/µs slew rate are provided with a low supply current of 800 µA per amplifier.

## AD822-EP

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Enhanced Product Features ............................................................ | 1 |
| Applications....................................................................................... | 1 |
| Connection Diagram ....................................................................... | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 4 |

## REVISION HISTORY

6/10-Revision 0: Initial Version

| Absolute Maximum Ratings ......................................................... | 10 |
| - | - |
| Thermal Resistance.................................................................... | 10 |
| ESD Caution................................................................................ | 10 |
| Typical Performance Characteristics ........................................... | 11 |
| Outline Dimensions....................................................................... | 18 |
| Ordering Guide .......................................................................... | 18 |

The AD822-EP drives up to 350 pF of direct capacitive load as a follower and provides a minimum output current of 15 mA. This allows the amplifier to handle a wide range of load conditions. Its combination of ac and dc performance, plus the outstanding load drive capability, results in an exceptionally versatile amplifier for the single-supply user.

The AD822-EP operates over the military temperature range of -55°C to +125°C.

The AD822-EP is offered in an 8-lead SOIC\_N package.

Full details about this enhanced product are available in the AD822 data sheet, which should be consulted in conjunction with this data sheet.

## AD822-EP

Figure 3. Gain-of-2 Amplifier; VS = 5 V, 0 V, VIN = 2.5 V Sine Centered at 1.25 V, RL = 100 Ω

<!-- image -->

## SPECIFICATIONS

VS = 0 V , 5 V @ TA = 25°C, VCM = 0 V , VOUT = 0.2 V , unless otherwise noted.

Table 1.

|  |  | T Grade | T Grade | T Grade |  |
| - | - | - | - | - | - |
| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| DC PERFORMANCE |  |  |  |  |  |
| Initial Offset |  |  | 0.1 | 0.8 | mV |
| Maximum Offset Over Temperature |  |  | 0.5 | 1.2 | mV |
| Offset Drift |  |  | 2 |  | µV/°C |
| Input Bias Current | V CM = 0V to 4V |  | 2 | 25 | pA |
| At T MAX |  |  | 0.5 | 6 | nA |
| Input Offset Current |  |  | 2 | 20 | pA |
| At T MAX |  |  | 0.5 |  | nA |
| Open-Loop Gain | V OUT = 0.2V to 4V |  |  |  |  |
|  | R L = 100 kΩ | 500 | 1000 |  | V/mV |
| T MIN to T MAX |  | 400 |  |  | V/mV |
|  | R L = 10 kΩ | 80 | 150 |  | V/mV |
| T MIN to T MAX |  | 80 |  |  | V/mV |
|  | R L = 1 kΩ | 15 | 30 |  | V/mV |
| T MIN to T MAX |  | 10 |  |  | V/mV |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |
| Input Voltage Noise |  |  |  |  |  |
| f = 0.1 Hz to 10 Hz |  |  | 2 |  | µV p-p |
| f = 10 Hz |  |  | 25 |  | nV/√Hz |
| f = 100 Hz |  |  | 21 |  | nV/√Hz |
| f = 1 kHz |  |  | 16 |  | nV/√Hz |
| f = 10 kHz |  |  | 13 |  | nV/√Hz |
| Input Current Noise |  |  |  |  |  |
| f = 0.1 Hz to 10 Hz |  |  | 18 |  | fA p-p |
| f = 1 kHz |  |  | 0.8 |  | fA/√Hz |
| Harmonic Distortion | R L = 10 kΩ to 2.5V |  |  |  |  |
| f = 10 kHz | V OUT = 0.25V to 4.75V |  | -93 |  | dB |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| Unity-Gain Frequency |  |  | 1.8 |  | MHz |
| Full Power Response | V OUT p-p = 4.5V |  | 210 |  | kHz |
| Slew Rate |  |  | 3 |  | V/µs |
| Settling Time |  |  |  |  |  |
| To 0.1% | V OUT = 0.2V to 4.5V |  | 1.4 |  | µs |
| To 0.01% | V OUT = 0.2V to 4.5V |  | 1.8 |  | µs |
| MATCHING CHARACTERISTICS |  |  |  |  |  |
| Initial Offset |  |  |  | 1.0 | mV |
| Maximum Offset Over Temperature |  |  |  | 1.6 | mV |
| Offset Drift |  |  | 3 |  | µV/°C |
| Input Bias Current |  |  |  | 20 | pA |
| Crosstalk @f = 1 kHz | R L = 5 kΩ |  | -130 |  | dB |
| Crosstalk @f = 100 kHz | R L = 5 kΩ |  | -93 |  | dB |

| Parameter | Test Conditions/Comments | Min | T Grade Typ | Max | Unit |
| - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Voltage Range 1 , T MIN toT MAX |  | -0.2 |  | +4 | V |
| Common-Mode Rejection Ratio (CMRR) | V CM = 0V to 2V | 66 | 80 |  | dB |
| T MIN to T MAX | V CM = 0V to 2V | 66 |  |  | dB |
| Input Impedance |  |  |  |  |  |
| Differential |  |  | 10 13 &#124;&#124;0.5 |  | Ω&#124;&#124;pF |
| CommonMode |  |  | 10 13 &#124;&#124;2.8 |  | Ω&#124;&#124;pF |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| Output Saturation Voltage 2 |  |  |  |  |  |
| V OL -V EE | I SINK = 20 µA |  | 5 | 7 | mV |
| T MIN to T MAX |  |  |  | 10 | mV |
| V CC -V OH | I SOURCE = 20 µA |  | 10 | 14 | mV |
| T MIN to T MAX |  |  |  | 20 | mV |
| V OL -V EE | I SINK =2mA |  | 40 | 55 | mV |
| T MIN to T MAX |  |  |  | 80 | mV |
| V CC -V OH | I SOURCE =2mA |  | 80 | 110 | mV |
| T MIN to T MAX |  |  |  | 160 | mV |
| V OL -V EE | I SINK =15mA |  | 300 | 500 | mV |
| T MIN to T MAX |  |  |  | 1000 | mV |
| V CC -V OH | I SOURCE =15mA |  | 800 | 1500 | mV |
| T MIN to T MAX |  |  |  | 1900 | mV |
| Operating Output Current |  | 15 |  |  | mA |
| T MIN to T MAX |  | 12 |  |  | mA |
| Capacitive Load Drive |  |  | 350 |  | pF |
| POWER SUPPLY |  |  |  |  |  |
| Quiescent Current, T MIN to T MAX |  |  | 1.24 | 1.6 | mA |
| Power Supply Rejection | V+ = 5V to 15V | 66 | 80 |  | dB |
| T MIN to T MAX |  | 66 |  |  | dB |

1  This is a functional specification. Amplifier bandwidth decreases when the input common-mode voltage is driven in the range (V+ - 1 V) to V+. Common-mode error voltage is typically less than 5 mV with the common-mode voltage set at 1 V below the positive supply.

2 VOL - VEE is defined as the difference between the lowest possible output voltage (VOL) and the negative voltage supply rail (VEE). VCC - VOH is defined as the difference between the highest possible output voltage (VOH) and the positive supply voltage (VCC).

## AD822-EP

VS = ±5 V @ TA = 25°C, VCM = 0 V , VOUT = 0 V , unless otherwise noted.

## Table 2.

|  |  | T Grade | T Grade | T Grade |  |
| - | - | - | - | - | - |
| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| DC PERFORMANCE |  |  |  |  |  |
| Initial Offset |  |  | 0.1 | 0.8 | mV |
| Maximum Offset Over Temperature |  |  | 0.5 | 1.5 | mV |
| Offset Drift |  |  | 2 |  | µV/°C |
| Input Bias Current | V CM = -5V to +4V |  | 2 | 25 | pA |
| At T MAX |  |  | 0.5 | 6 | nA |
| Input Offset Current |  |  | 2 | 20 | pA |
| At T MAX |  |  | 0.5 |  | nA |
| Open-Loop Gain | V OUT = -4V to +4V |  |  |  |  |
|  | R L = 100 kΩ | 400 | 1000 |  | V/mV |
| T MIN to T MAX |  | 400 |  |  | V/mV |
|  | R L = 10 kΩ | 80 |  |  | V/mV |
| T MIN to T MAX |  | 80 | 150 |  | V/mV |
|  | R L = 1 kΩ | 20 | 30 |  | V/mV |
| T MIN to T MAX |  | 10 |  |  | V/mV |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |
| f = 0.1 Hz to 10 Hz |  |  | 2 |  | µV p-p |
| f = 10 Hz |  |  | 25 |  | nV/√Hz |
| f = 100 Hz |  |  | 21 |  | nV/√Hz |
| f = 1 kHz |  |  | 16 |  | nV/√Hz |
| f = 10 kHz |  |  | 13 |  | nV/√Hz |
| Input Current Noise |  |  |  |  |  |
| f = 0.1 Hz to 10 Hz |  |  | 18 |  | fA p-p |
| f = 1 kHz |  |  | 0.8 |  | fA/√Hz |
| Harmonic Distortion | R L = 10 kΩ |  |  |  |  |
| f = 10 kHz | V OUT = ±4.5V |  | -93 |  | dB |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| Unity-Gain Frequency |  |  | 1.9 |  | MHz |
| Full Power Response | V OUT p-p = 9V |  | 105 |  | kHz |
| Slew Rate |  |  | 3 |  | V/µs |
| Settling Time |  |  |  |  |  |
| to 0.1% | V OUT = 0V to ±4.5V |  | 1.4 |  | µs |
| to 0.01% | V OUT = 0V to ±4.5V |  | 1.8 |  | µs |
| MATCHING CHARACTERISTICS |  |  |  |  |  |
| Initial Offset |  |  |  | 1.0 | mV |
| Maximum Offset Over Temperature |  |  |  | 3 | mV |
| Offset Drift |  |  | 3 |  | µV/°C |
| Input Bias Current |  |  |  | 25 | pA |
| Crosstalk @f = 1 kHz Crosstalk @f = 100 kHz | R L = 5 kΩ R = 5 kΩ |  | -130 -93 |  | dB dB |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Voltage Range 1 , T MIN toT MAX |  | -5.2 |  | +4 | V |
| Common-Mode Rejection Ratio (CMRR) | V CM = -5V to +2V | 66 | 80 |  | dB |
| T MIN to T MAX | V CM = -5V to +2V | 66 |  |  | dB |
| Input Impedance |  |  |  |  |  |
| Differential |  |  | 10 13 &#124;&#124;0.5 |  | Ω&#124;&#124;pF |
| CommonMode |  |  | 10 13 &#124;&#124;2.8 |  | Ω&#124;&#124;pF |

| Parameter | Test Conditions/Comments | Min | T Grade Typ | Max | Unit |
| - | - | - | - | - | - |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| Output Saturation Voltage 2 |  |  |  |  |  |
| V OL -V EE | I SINK = 20 µA |  | 5 | 7 | mV |
| T MIN to T MAX |  |  |  | 10 | mV |
| V CC -V OH | I SOURCE = 20 µA |  | 10 | 14 | mV |
| T MIN to T MAX |  |  |  | 20 | mV |
| V OL -V EE | I SINK =2mA |  | 40 | 55 | mV |
| T MIN to T MAX |  |  |  | 80 | mV |
| V CC -V OH | I SOURCE =2mA |  | 80 | 110 | mV |
| T MIN to T MAX |  |  |  | 160 | mV |
| V OL -V EE | I SINK =15mA |  | 300 | 500 | mV |
| T MIN to T MAX |  |  |  | 1000 | mV |
| V CC -V OH | I SOURCE =15mA |  | 800 | 1500 | mV |
| T MIN to T MAX |  |  |  | 1900 | mV |
| Operating Output Current |  | 15 |  |  | mA |
| T MIN to T MAX |  | 12 |  |  | mA |
| Capacitive Load Drive |  |  | 350 |  | pF |
| POWER SUPPLY |  |  |  |  |  |
| Quiescent Current, T MIN to T MAX |  |  | 1.3 | 1.6 | mA |
| Power Supply Rejection | V SY = ±5V to ±15V | 66 | 80 |  | dB |
| T MIN to T MAX |  | 66 |  |  | dB |

1  This is a functional specification. Amplifier bandwidth decreases when the input common-mode voltage is driven in the range (V+ - 1 V) to V+. Common-mode error voltage is typically less than 5 mV with the common-mode voltage set at 1 V below the positive supply.

2 VOL - VEE is defined as the difference between the lowest possible output voltage (VOL) and the negative voltage supply rail (VEE). VCC - VOH is defined as the difference between the highest possible output voltage (VOH) and the positive supply voltage (VCC).

## AD822-EP

VS = ±15 V @ TA = 25°C, VCM = 0 V , VOUT = 0 V , unless otherwise noted.

## Table 3.

| Parameter | Test Conditions/Comments | Min | T Grade Typ | Max | Unit |
| - | - | - | - | - | - |
| DC PERFORMANCE |  |  |  |  |  |
| Initial Offset |  |  | 0.4 | 2 | mV |
| Maximum Offset Over Temperature |  |  | 0.5 | 3 | mV |
| Offset Drift |  |  | 2 |  | µV/°C |
| Input Bias Current | V CM = 0V |  | 2 | 25 | pA |
|  | V CM = -10V |  | 40 |  | pA |
| At T MAX | V CM = 0V |  | 0.5 | 6 | nA |
| Input Offset Current |  |  | 2 | 20 | pA |
| At T MAX |  |  | 0.5 |  | nA |
| Open-Loop Gain | V OUT = -10V to +10V |  |  |  |  |
|  | R L = 100 kΩ | 500 | 2000 |  | V/mV |
| T MIN to T MAX |  | 500 |  |  | V/mV |
|  | R L = 10 kΩ | 100 | 500 |  | V/mV |
| T MIN to T MAX |  | 100 |  |  | V/mV |
|  | R L = 1 kΩ | 30 | 45 |  | V/mV |
| T MIN to T MAX |  | 20 |  |  | V/mV |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |
| Input Voltage Noise |  |  |  |  |  |
| f = 0.1 Hz to 10 Hz |  |  | 2 |  | µV p-p |
| f = 10 Hz |  |  | 25 |  | nV/√Hz |
| f = 100 Hz |  |  | 21 |  | nV/√Hz |
| f = 1 kHz |  |  | 16 |  | nV/√Hz |
| f = 10 kHz |  |  | 13 |  | nV/√Hz |
| Input Current Noise |  |  |  |  |  |
| f = 0.1 Hz to 10 Hz |  |  | 18 |  | fA p-p |
| f = 1 kHz |  |  | 0.8 |  | fA/√Hz |
| Harmonic Distortion | R L = 10 kΩ |  |  |  |  |
| f = 10 kHz | V OUT = ±10V |  | -85 |  | dB |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| Unity-Gain Frequency |  |  | 1.9 |  | MHz |
| Full Power Response | V OUT p-p = 20V |  | 45 |  | kHz |
| Slew Rate |  |  | 3 |  | V/µs |
| Settling Time |  |  |  |  |  |
| to 0.1% | V OUT = 0V to ±10V |  | 4.1 |  | µs |
| to 0.01% | V OUT = 0V to ±10V |  | 4.5 |  | µs |
| MATCHING CHARACTERISTICS |  |  |  |  |  |
| Initial Offset |  |  |  | 3 | mV |
| Maximum Offset Over Temperature |  |  |  | 4 | mV |
| Offset Drift |  |  | 3 |  | µV/°C |
| Input Bias Current |  |  |  | 25 | pA |
| Crosstalk @f = 1 kHz | R L = 5 kΩ |  | -130 |  | dB |
| Crosstalk @f = 100 kHz | R L = 5 kΩ |  | -93 |  | dB |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Voltage Range 1 , T MIN toT MAX |  | -15.2 |  | +14 | V |
| Common-Mode Rejection Ratio (CMRR) | V CM = -15V to +12V | 70 | 80 |  | dB |
| T MIN to T MAX | V CM = -15V to +12V | 70 |  |  | dB |
| Input Impedance |  |  |  |  |  |
| Differential |  |  | 10 13 &#124;&#124;0.5 |  | Ω&#124;&#124;pF |
| CommonMode |  |  | 10 13 &#124;&#124;2.8 |  | Ω&#124;&#124;pF |

| Parameter | Test Conditions/Comments | Min | T Grade Typ | Max | Unit |
| - | - | - | - | - | - |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| Output Saturation Voltage 2 |  |  |  |  |  |
| V OL -V EE | I SINK = 20 µA |  | 5 | 7 | mV |
| T MIN to T MAX |  |  |  | 10 | mV |
| V CC -V OH | I SOURCE = 20 µA |  | 10 | 14 | mV |
| T MIN to T MAX |  |  |  | 20 | mV |
| V OL -V EE | I SINK =2mA |  | 40 | 55 | mV |
| T MIN to T MAX |  |  |  | 80 | mV |
| V CC -V OH | I SOURCE =2mA |  | 80 | 110 | mV |
| T MIN to T MAX |  |  |  | 160 | mV |
| V OL -V EE | I SINK =15mA |  | 300 | 500 | mV |
| T MIN to T MAX |  |  |  | 1000 | mV |
| V CC -V OH | I SOURCE =15mA |  | 800 | 1500 | mV |
| T MIN to T MAX |  |  |  | 1900 | mV |
| Operating Output Current |  | 20 |  |  | mA |
| T MIN to T MAX |  | 15 |  |  | mA |
| Capacitive Load Drive |  |  | 350 |  | pF |
| POWER SUPPLY |  |  |  |  |  |
| Quiescent Current, T MIN to T MAX |  |  | 1.4 | 1.8 | mA |
| Power Supply Rejection | V SY = ±5V to ±15V | 70 | 80 |  | dB |
| T MIN to T MAX |  | 70 |  |  | dB |

1  This is a functional specification. Amplifier bandwidth decreases when the input common-mode voltage is driven in the range (V+ - 1 V) to V+. Common-mode error voltage is typically less than 5 mV with the common-mode voltage set at 1 V below the positive supply.

2 VOL - VEE is defined as the difference between the lowest possible output voltage (VOL) and the negative voltage supply rail (VEE). VCC - VOH is defined as the difference between the highest possible output voltage (VOH) and the positive supply voltage (VCC).

## ABSOLUTE MAXIMUM RATINGS

## Table 4.

| Parameter | Rating |
| - | - |
| Supply Voltage | ±18V Observe Maximum Junction Temperature |
| Internal Power Dissipation 8-Lead SOIC_N (R) |  |
| Input Voltage | ((V+) + 0.2 V) to ((V-) - 20 V) |
| Output Short-Circuit Duration | Indefinite |
| Differential Input Voltage | ±30V |
| Storage Temperature Range (R) | -65°C to +150°C |
| Operating Temperature Range | -55°C to +125°C |
| Maximum Junction Temperature | 150°C |
| Lead Temperature (Soldering, 60 sec) | 260°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 5. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 8-lead SOIC_N (R) | 160 | 43 | °C/W |

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. Typical Distribution of Offset Voltage (390 Units)

<!-- image -->

Figure 5. Typical Distribution of Offset Voltage Drift (100 Units)

<!-- image -->

Figure 6. Typical Distribution of Input Bias Current (213 Units)

<!-- image -->

Figure 7. Input Bias Current vs. Common-Mode Voltage; VS = 5 V, 0 V, and VS = ±5 V

Figure 8. Input Bias Current vs. Common-Mode Voltage; VS = ±15 V

<!-- image -->

Figure 9. Input Bias Current vs. Temperature; VS = 5 V, VCM = 0 V

<!-- image -->

<!-- image -->

Figure 10. Open-Loop Gain vs. Load Resistance

<!-- image -->

Figure 11. Open-Loop Gain vs. Temperature

<!-- image -->

Figure 12. Input Error Voltage vs. Output Voltage for Resistive Loads

Figure 13. Input Error Voltage with Output Voltage Within 300 mV of Either Supply Rail for Various Resistive Loads; VS = ±5 V

<!-- image -->

Figure 14. Input Voltage Noise vs. Frequency

<!-- image -->

09208-015

Figure 15. Total Harmonic Distortion (THD) vs. Frequency

<!-- image -->

<!-- image -->

Figure 16. Open-Loop Gain and Phase Margin vs. Frequency

<!-- image -->

Figure 17. Output Impedance vs. Frequency

<!-- image -->

Figure 18. Output Swing and Error vs. Settling Time

<!-- image -->

Figure 19. Common-Mode Rejection vs. Frequency

Figure 20. Absolute Common-Mode Error vs. Common-Mode Voltage from Supply Rails (VS - VCM)

<!-- image -->

Figure 21. Output Saturation Voltage vs. Load Current

<!-- image -->

<!-- image -->

Figure 22. Output Saturation Voltage vs. Temperature

<!-- image -->

Figure 23. Short-Circuit Current Limit vs. Temperature

<!-- image -->

Figure 24. Quiescent Current vs. Supply Voltage vs. Temperature

Figure 25. Power Supply Rejection vs. Frequency

<!-- image -->

Figure 26. Large Signal Frequency Response

<!-- image -->

<!-- image -->

Figure 27. Crosstalk vs. Frequency

<!-- image -->

Figure 28. Unity-Gain Follower

<!-- image -->

09208-030

Figure 29. 20 V p-p, 25 kHz Sine Wave Input; Unity-Gain Follower; VS = ±15 V, RL = 600 Ω

<!-- image -->

Figure 30. Crosstalk Test Circuit

09208-032

Figure 31. Large Signal Response Unity-Gain Follower; VS = ±15 V, RL = 10 kΩ

<!-- image -->

09208-033

<!-- image -->

Figure 32. Small Signal Response Unity-Gain Follower; VS = ±15 V, RL = 10 kΩ

<!-- image -->

09208-034

Figure 33. VS = 5 V, 0 V; Unity-Gain Follower Response to 0 V to 4 V Step

<!-- image -->

Figure 34. Unity-Gain Follower

## AD822-EP

Figure 35. Gain-of-Two Inverter

<!-- image -->

09208-037

<!-- image -->

Figure 36. VS = 5 V, 0 V; Unity-Gain Follower Response to 0 V to 5 V Step

<!-- image -->

Figure 37. VS = 5 V, 0 V; Unity-Gain Follower Response to 40 mV Step, Centered 40 mV above Ground, RL = 10 kΩ

<!-- image -->

Figure 38. VS = 5 V, 0 V; Gain-of-2 Inverter Response to 20 mV Step, Centered 20 mV Below Ground, RL = 10 kΩ

Figure 39. VS = 5 V, 0 V; Gain-of-2 Inverter Response to 2.5 V Step, Centered -1.25 V Below Ground, RL = 10 kΩ

<!-- image -->

Figure 40. VS = 3 V, 0 V; Gain-of-2 Inverter, VIN = 1.25 V, 25 kHz, Sine Wave Centered at -0.75 V, RL = 600 Ω

<!-- image -->

GND

100

90

10

0%

.

.

V IN

V OUT

Figure 41. (a) Response with RP = 0; VIN from 0 V to +VS (b) VIN = 0 V to +VS + 200 mV VOUT = 0 V to +VS RP = 49.9 kΩ

.

.

1V

.

.

.

.

1V

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

(a)

<!-- image -->

5V

RP

.

.

.

.

10µs

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

09208-042

## AD822-EP

## OUTLINE DIMENSIONS

## ORDERING GUIDE

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AA

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLYAND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 42. 8-Lead Standard Small Outline Package [SOIC\_N] Narrow Body (R-8)

Dimensions shown in millimeters and (inches)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD822TRZ-EP | -55°C to +125°C | 8-Lead SOIC_N | R-8 |
| AD822TRZ-EP-R7 | -55°C to +125°C | 8-Lead SOIC_N | R-8 |

1  Z = RoHS Compliant Part.

SPICE model is available at www.analog.com.

012407-A

## NOTES

AD822-EP

NOTES

<!-- image -->