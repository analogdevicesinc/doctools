<!-- lastmod 2015-12-01 -->
<!-- image -->

## FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range (-55°C to +125°C) Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification Qualification data available on request Wide bandwidth: 15 MHz Low offset voltage: 325 µV maximum Low noise: 9.5 nV/√Hz @ 1 kHz Single-supply operation: 2.7 V to 12 V Low supply current: 850 μA maximum Rail-to-rail output swing Low TCVOS: 1 µV/°C typical High slew rate: 13 V/µs No phase inversion Unity-gain stable

## APPLICATIONS

Portable instrumentation Sampling ADC amplifiers Precision filters

## 15 MHz, Rail-to-Rail, Dual Operational Amplifier

OP262-EP

## PIN CONFIGURATION

Figure 1. 8-Lead Narrow-Body SOIC (R Suffix)

<!-- image -->

## GENERAL DESCRIPTION

The OP262-EP is a low power, precision op amp that features a rail-to-rail output and a 15 MHz bandwidth. With its low offset voltage of 45 µV (typical) and low noise, it is well suited for precision filter and control applications.

This product operates from a single supply as low as 2.7 V or from dual supplies up to ±6 V . The OP262-EP is specified over the military temperature range (-55°C to +125°C) and is available in an 8-lead SOIC\_N package.

Additional applications information is available in the OP162/OP262/OP462 data sheet.

## OP262-EP

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Pin Configuration............................................................................. | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Electrical Characteristics............................................................. | 3 |

## REVISION HISTORY

7/10-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................6 |  |
| - | - |
| ESD Caution...................................................................................6 |  |
| Typical Performance Characteristics ..............................................7 |  |
| Outline Dimensions....................................................................... | 11 |
| Ordering Guide .......................................................................... | 11 |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

VS = 5.0 V , VCM = 0 V , TA = 25°C, unless otherwise noted.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  | 45 | 325 | µV |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 1 | mV |
| Input Bias Current | I B |  |  | 360 | 600 | nA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 650 | nA |
| Input Offset Current | I OS |  |  | ±2.5 | ±25 | nA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | ±40 | nA |
| Input Voltage Range | V CM |  | 0 |  |  | V |
|  | CMRR | +125°C |  |  | 4 |  |
| Common-Mode Rejection |  | 0V≤V CM ≤ 4.0 V, -55°C ≤T A ≤ | 70 | 110 |  | dB |
| Large Signal Voltage Gain | A VO | R L = 2 kΩ, 0.5≤V OUT ≤ 4.5V |  | 30 |  | V/mV |
|  |  | R L = 10 kΩ, 0.5≤V OUT ≤ 4.5V R L = 10 kΩ, -55°C ≤T A ≤ +125°C | 65 40 | 88 |  | V/mV V/mV |
| Offset Voltage Drift 1 | ∆V OS /∆T |  |  | 1 |  | µV/°C |
| Bias Current Drift | ∆I B /∆T |  |  | 250 |  | pA/°C |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage Swing High | V OH | I L = 250 µA, -55°C ≤T A ≤ +125°C I | 4.95 | 4.99 |  | V |
|  |  | L =5mA | 4.85 | 4.94 |  | V |
| Output Voltage Swing Low | V OL | I L = 250 µA, -55°C ≤T A ≤ +125°C I L =5mA |  | 14 65 | 50 150 | mV mV |
| Short-Circuit Current | I SC | Short to ground |  | ±80 |  | mA |
| Maximum Output Current | I OUT |  |  | ±30 |  | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = 2.7V to 7V |  | 120 |  | dB |
|  |  | -55°C ≤T A ≤ +125°C | 90 |  |  | dB |
| Supply Current/Amplifier | I SY | V OUT = 2.5V |  | 500 | 700 | µA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 850 | µA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | 1V<V OUT < 4 V, R L = 10 kΩ |  | 10 |  | V/µs |
| Settling Time | t S | To 0.1%, A V = -1,V O = 2V step |  | 540 |  | ns |
| Gain Bandwidth Product | GBP |  |  | 15 |  | MHz |
| Phase Margin | φ m |  |  | 61 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.5 |  | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 9.5 |  | nV/√Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.4 |  | pA/√Hz |

1 Offset voltage drift is the average of the -55°C to +25°C delta and the +25°C to +125°C delta.

## OP262-EP

VS = 3.0 V , VCM = 0 V , TA = 25°C, unless otherwise noted.

## Table 2.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  | 50 | 325 | µV |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 1 | mV |
| Input Bias Current | I B |  |  | 360 | 600 | nA |
| Input Offset Current | I OS |  |  | ±2.5 | ±25 | nA |
| Input Voltage Range | V CM |  | 0 |  | 2 | V |
| Common-Mode Rejection | CMRR | 0V≤V CM ≤ 2.0 V, -55°C ≤T A ≤ +125°C | 70 | 110 |  | dB |
| Large Signal Voltage Gain | A VO | R L = 2 kΩ, 0.5V≤V OUT ≤ 2.5V |  | 20 |  | V/mV |
|  |  | R L = 10 kΩ, 0.5V≤V OUT ≤ 2.5V | 20 | 30 |  | V/mV |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage Swing High | V OH | I L = 250 µA | 2.95 | 2.99 |  | V |
|  |  | I L =5mA | 2.85 | 2.93 |  | V |
| Output Voltage Swing Low | V OL | I L = 250 µA |  | 14 | 50 | mV |
|  |  | I L =5mA |  | 66 | 150 | mV |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = 2.7V to 7V |  | 110 |  | dB |
|  |  | -55°C ≤T A ≤ +125°C | 60 |  |  | dB |
| Supply Current/Amplifier | I SY | V OUT = 1.5V |  | 500 | 650 | µA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 850 | µA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 10 kΩ |  | 10 |  | V/µs |
| Settling Time | t S | To 0.1%, A V = -1,V O = 2V step |  | 575 |  | ns |
| Gain Bandwidth Product | GBP |  |  | 15 |  | MHz |
| Phase Margin | φ m |  |  | 59 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.5 |  | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 9.5 |  | nV/√Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.4 |  | pA/√Hz |

VS = ±5.0 V , VCM = 0 V , TA = 25°C, unless otherwise noted.

Table 3.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  | 25 | 325 | µV |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 1 | mV |
| Input Bias Current | I B |  |  | 260 | 500 | nA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 650 | nA |
| Input Offset Current | I OS |  |  | ±2.5 | ±25 | nA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | ±40 | nA |
| Input Voltage Range | V CM |  | -5 |  | +4 | V |
| Common-Mode Rejection | CMRR | -4.9V≤V CM ≤ +4.0 V, -55°C ≤T A ≤ +125°C | 70 | 110 |  | dB |
| Large Signal Voltage Gain | A VO | R L = 2 kΩ, -4.5V≤V OUT ≤ +4.5V |  | 35 |  | V/mV |
|  |  | R L = 10 kΩ, -4.5V≤V OUT ≤ +4.5V | 75 | 120 |  | V/mV |
|  |  | -55°C ≤T A ≤ +125°C | 25 |  |  | V/mV |
| Long-Term Offset Voltage 1 | V OS |  |  |  | 600 | µV |
| Offset Voltage Drift 2 | ∆V OS /∆T |  |  | 1 |  | µV/°C |
| Bias Current Drift | ∆I B /∆T |  |  | 250 |  | pA/°C |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage Swing High | V OH | I L = 250 µA, -55°C ≤T A ≤ +125°C | 4.95 | 4.99 |  | V |
|  |  | I L =5mA | 4.85 | 4.94 |  | V |
| Output Voltage Swing Low | V OL | I L = 250 µA, -55°C ≤T A ≤ +125°C I =5mA |  | -4.99 -4.94 | -4.95 -4.85 | V V |
| Short-Circuit Current | I SC | Short to ground |  | ±80 |  | mA |
| Maximum Output Current | I OUT |  |  | ±30 |  | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = ±1.35V to ±6V |  | 110 |  | dB |
|  |  | -55°C ≤T A ≤ +125°C | 60 |  |  | dB |
| Supply Current/Amplifier | I SY | V OUT = 0V |  | 650 | 800 | µA |
|  |  | -55°C ≤T A ≤ +125°C |  |  | 1.15 | mA |
|  |  | V OUT = 0V -55°C ≤T ≤ +125°C |  | 550 | 775 1 | µA mA |
| Supply Voltage Range | V S |  | 3.0 (±1.5) |  | 12 (±6) | V |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | -4V<V OUT < +4V, R L = 10 kΩ |  | 13 |  | V/µs |
| Settling Time | t S | To 0.1%, A V = -1,V O = 2V step |  | 475 |  | ns |
| Gain Bandwidth Product | GBP |  |  | 15 |  | MHz |
| Phase Margin | φ m |  |  | 64 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.5 |  | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 9.5 |  | nV/√Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.4 |  | pA/√Hz |

1 Long-term offset voltage is guaranteed by a 1000 hour life test performed on three independent lots at 125°C, with an LTPD of 1.3.

2 Offset voltage drift is the average of the -55°C to +25°C delta and the +25°C to +125°C delta.

## ABSOLUTE MAXIMUM RATINGS

## Table 4.

| Parameter | Min |
| - | - |
| Supply Voltage | ±6V |
| Input Voltage 1 | ±6V |
| Differential Input Voltage 2 | ±0.6V |
| Internal Power Dissipation SOIC (S) | Observe Derating Curves |
| Output Short-Circuit Duration | Observe Derating Curves |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +125°C |
| Junction Temperature Range | -65°C to +150°C |
| Lead Temperature Range, (Soldering, 10 sec) | 300°C |

1 For supply voltages greater than 6 V, the input voltage is limited to less than or equal to the supply voltage.

2 For differential input voltages greater than 0.6 V, the input current should be limited to less than 5 mA to prevent degradation or destruction of the input devices.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

| Table 5. PackageType | θ JA 1 | θ JC | Unit |
| - | - | - | - |
| 8-Lead SOIC (R) | 157 | 56 | °C/W |

1 θJA is specified for the worst-case conditions, that is, θJA is specified for a device soldered in circuit board for SOIC package .

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

<!-- image -->

Figure 5. Input Offset Voltage vs. Temperature

Figure 6. Input Bias Current vs. Temperature

<!-- image -->

Figure 7. Input Offset Current vs. Temperature

<!-- image -->

<!-- image -->

Figure 8. Output High Voltage vs. Temperature

<!-- image -->

Figure 9. Output Low Voltage vs. Temperature

<!-- image -->

Figure 10. Open-Loop Gain vs. Temperature

<!-- image -->

Figure 11. Output Low Voltage to Supply Rail vs. Load Current

Figure 12. Supply Current/Amplifier vs. Temperature

<!-- image -->

Figure 13. Supply Current/Amplifier vs. Supply Voltage

<!-- image -->

GAIN (dB)

<!-- image -->

## OP262-EP

<!-- image -->

Figure 17. Step Size vs. Settling Time

Figure 18. Small-Signal Overshoot vs. Capacitance

<!-- image -->

Figure 19. Voltage Noise Density vs. Frequency

<!-- image -->

## OP262-EP

<!-- image -->

Figure 20. Current Noise Density vs. Frequency

Figure 21. Output Impedance vs. Frequency

<!-- image -->

Figure 23. PSRR vs. Frequency

<!-- image -->

<!-- image -->

09256-029

Figure 24. 0.1 Hz to 10 Hz Noise

<!-- image -->

Figure 25. No Phase Reversal (VIN = 12 V p-p, VS = ±5 V, AV = 1)

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN. COMPLIANT TO JEDEC STANDARDS MS-012-AA

Figure 26. 8-Lead Standard Small Outline Package [SOIC\_N]

Narrow Body (R-8)

Dimensions shown in millimeters and (inches)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| OP262TRZ-EP | -55°C to +125°C | 8-Lead Standard Small Outline Package [SOIC_N] | R-8 |
| OP262TRZ-EP-R7 | -55°C to +125°C | 8-Lead Standard Small Outline Package [SOIC_N] | R-8 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

012407-A

OP262-EP

NOTES

<!-- image -->