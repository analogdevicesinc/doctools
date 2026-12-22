<!-- lastmod 2017-05-03 -->
<!-- image -->

## Known Good Die

## FEATURES

Low power: 1.1 mA/amplifier Low wideband noise 2.1 nV/√Hz input voltage noise 1.4 pA/√Hz input current noise Low 1/f noise 7 nV/√Hz at 10 Hz 13 pA/√Hz at 10 Hz Low distortion: -105 dBc at 100 kHz, VO = 2 V p-p High speed 80 MHz, -3 dB bandwidth (G = +1) 12 V/µs slew rate 175 ns settling time to 0.1% Low offset voltage: 0.3 mV maximum Rail-to-rail output Wide supply range: 2.7 V to 12 V Known good die (KGD): these die are fully guaranteed to data sheet specifications

## APPLICATIONS

Low power, low noise signal processing Battery-powered instrumentation 16-bit PulSAR® ADC drivers

## GENERAL DESCRIPTION

The ADA4841-2KGD is a unity-gain stable, low noise and distortion, rail-to-rail output amplifier that has a quiescent current of 1.5 mA maximum. Its low power consumption notwithstanding, this amplifier offers low wideband voltage noise performance of 2.1 nV/  Hz and 1.4 pA/  Hz current noise, along with excellent spurious-free dynamic range (SFDR) of -105 dBc at 100 kHz. To maintain a low noise environment at lower frequencies, the amplifier has low 1/f noise of 7 nV/  Hz and 13 pA/  Hz at 10 Hz.

The ADA4841-2KGD output can swing to less than 50 mV of either rail. The input common-mode voltage range extends down to the negative supply. The ADA4841-2KGD can drive up to 10 pF of capacitive load with minimal peaking.

The ADA4841-2KGD provides the performance required to efficiently support emerging 16-bit to 18-bit analog-to-digital converters (ADCs) and is ideal for portable instrumentation, high channel count, industrial measurement, and medical applications. The ADA4841-2KGD is ideally suited to drive the AD7685/AD7686, 16-bit PulSAR ADCs.

## Low Noise and Distortion,

## Rail-to-Rail Output Amplifier

[ADA4841-2KGD](http://www.analog.com/ADA4841-2?doc=ADA4841-2KGD.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

Additional application and technical information can be found in the ADA4841-2 data sheet.

Figure 2. Harmonic Distortion vs. Frequency

<!-- image -->

## ADA4841-2KGD

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Applications....................................................................................... |
| Functional Block Diagram .............................................................. |
| General Description......................................................................... |
| Revision History ............................................................................... |
| Specifications..................................................................................... |
| ±5 VSupply................................................................................... |
| 5 VSupply...................................................................................... |
| 3 VSupply...................................................................................... |

## REVISION HISTORY

5/2017-Rev. 0 to Rev. A

Added CP-8-10 .............................................................. Throughout

Updated Outline Dimensions ......................................................... 8

Changes to Ordering Guide ............................................................ 9

9/2015-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................6 |
| - |
| ESD Caution...................................................................................6 |
| Pin Configuration and Function Descriptions..............................7 |
| Outline Dimensions..........................................................................8 |
| Die Specifications and Assembly Recommendations ..............8 |
| Ordering Guide..................................................................................9 |

## SPECIFICATIONS

## ±5 V SUPPLY

TA = 25°C, RL = 1 kΩ, G = +1, unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| -3 dB Bandwidth | V O = 0.02V p-p |  | 80 |  | MHz |
| Slew Rate | G=+1,V O = 9Vstep, R L = 1 kΩ |  | 13 |  | V/µs |
| Settling Time to 0.1% | G=+1,V O = 8Vstep |  | 650 |  | ns |
| Settling Time to 0.01% | G=+1,V O = 8Vstep |  | 1000 |  | ns |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |
| Harmonic Distortion, HD2/HD3 | f C = 100 kHz,V O = 2V p-p, G = +1 f C = 1 MHz,V O =2Vp-p |  | -111/-105 -80/-67 |  | dBc dBc |
| Input Voltage Noise | f = 100 kHz |  | 2.1 |  | nV/√Hz |
| Input Current Noise | f = 100 kHz |  | 1.4 |  | pA/√Hz |
| DC PERFORMANCE |  |  |  |  |  |
| Input Offset Voltage |  |  | 40 | 300 | µV |
| Input Offset Voltage Drift |  |  | 1 |  | µV/°C |
| Input Bias Current |  |  | 3 | 5.3 | µA |
| Input Offset Current |  |  | 0.1 | 0.5 | µA |
| Open-Loop Gain | V O = ±4V | 103 | 120 |  | dB |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Resistance |  |  |  |  |  |
| Common Mode |  |  | 90 |  | MΩ |
| Differential Mode |  |  | 25 |  | kΩ |
| Input Capacitance |  |  |  |  |  |
| CommonMode |  |  | 1 |  | pF |
| Differential Mode |  |  | 3 |  | pF |
| Input Common-ModeVoltage Range |  | -5.1 |  | +4 | V |
| Common-Mode Rejection Ratio (CMRR) | V CM = ∆4V | 95 | 115 |  | dB |
| MATCHING CHARACTERISTICS |  |  |  |  |  |
| Input Offset Voltage |  |  | 70 |  | µV |
| Input Bias Current |  |  | 60 |  | nA |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| Output Voltage Swing | G > +1 | ±4.9 | ±4.955 |  | V |
| Output Current Limit | Sourcing,V IN = +V S , R L =50ΩtoGND Sinking,V IN = -V S , R L =50ΩtoGND |  | 30 |  | mA mA |
| Capacitive Load Drive | 30% overshoot |  | 60 15 |  | pF |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range |  | 2.7 |  | 12 | V |
| Quiescent Current per Amplifier |  |  | 1.2 | 1.5 | mA |
| Positive Power Supply Rejection Ratio | +V S = +5V to +6V, -V S = -5V | 95 | 110 |  | dB |
| Negative Power Supply Rejection Ratio | +V S = +5V, -V S = -5V to -6V | 96 | 120 |  | dB |

## 5 V SUPPLY

TA = 25°C, RL = 1 kΩ, G = +1, VCM = 2.5 V , unless otherwise noted.

## Table 2.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| -3 dB Bandwidth | V O = 0.02V p-p |  | 80 |  | MHz |
| Slew Rate | V O = 2V p-p G=+1,V O = 4Vstep, R L = 1 kΩ |  | 3 12 |  | MHz V/µs |
| Settling Time to 0.1% | G=+1,V O = 2Vstep |  | 175 |  | ns |
| Settling Time to 0.01% | G=+1,V O = 2Vstep |  |  |  | ns |
|  |  |  | 550 |  |  |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |
| Harmonic Distortion, HD2/HD3 | f C = 100 kHz,V O = 2V p-p =2Vp-p |  | -109/-105 |  | dBc |
|  | f C = 1 MHz,V O |  | -78/-66 |  | dBc |
| Input Voltage Noise | f = 100 kHz |  | 2.1 |  | nV/√Hz |
| Input Current Noise | f = 100 kHz |  | 1.4 |  | pA/√Hz |
| Crosstalk | f = 100 kHz |  | -117 |  | dB |
| DC PERFORMANCE |  |  |  |  |  |
| Input Offset Voltage |  |  | 40 | 300 | µV |
| Input Offset Voltage Drift |  |  | 1 |  | µV/°C |
| Input Bias Current |  |  | 3 | 5.3 | µA |
| Input Offset Current |  |  | 0.1 | 0.4 | µA |
| Open-Loop Gain | V O = 0.5V to 4.5V | 103 | 124 |  | dB |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Resistance |  |  |  |  |  |
| Common Mode |  |  | 90 |  | MΩ |
| Differential Mode |  |  | 25 |  | kΩ |
| Input Capacitance |  |  |  |  |  |
| CommonMode |  |  | 1 |  | pF |
| Differential Mode |  |  | 3 |  | pF |
| Input Common-ModeVoltage Range |  | -0.1 |  | +4 | V |
| Common-Mode Rejection Ratio (CMRR) | V CM = ∆1.5V | 88 | 115 |  | dB |
| MATCHING CHARACTERISTICS |  |  |  |  |  |
| Input Offset Voltage |  |  | 70 |  | µV |
| Input Bias Current |  |  | 70 |  | nA |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| Output Voltage Swing | G > +1 | 0.08 to 4.92 | 0.029 to 4.974 |  | V |
| Output Current Limit | Sourcing,V IN = +V S , R L = 50 ΩtoV CM |  | 30 |  | mA |
|  | Sinking,V IN = -V S , R L = 50 ΩtoV CM |  | 60 |  | mA |
| Capacitive Load Drive | 30% overshoot |  | 15 |  | pF |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range |  | 2.7 |  | 12 | V |
| Quiescent Current per Amplifier |  |  | 1.1 | 1.4 | mA |
| Positive Power Supply Rejection Ratio | +V S = +5V to +6V, -V S = 0V | 95 | 110 |  | dB |
| Negative Power Supply Rejection Ratio | +V S = +5V, -V S = 0V to -1V | 96 | 120 |  | dB |

## 3 V SUPPLY

TA = 25°C, RL = 1 kΩ, G =+1, VCM = 1.5 V , unless otherwise noted.

## Table 3.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| -3 dB Bandwidth | V O = 0.02V p-p |  | 80 |  | MHz |
| Slew Rate | G=+1,V O = 2Vstep, R L = 1 kΩ |  | 12 |  | V/µs |
| Settling Time to 0.1% | G=+1,V O = 1Vstep |  | 120 |  | ns |
| Settling Time to 0.01% | G=+1,V O = 1Vstep |  | 250 |  | ns |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |
| Harmonic Distortion, HD2/HD3 | f C = 100 kHz,V O = 1V p-p |  | -97/-100 |  | dBc |
|  | f C = 1 MHz,V O =1Vp-p |  | -79/-80 |  | dBc |
| Input Voltage Noise | f = 100 kHz |  | 2.1 |  | nV/√Hz |
| Input Current Noise | f = 100 kHz |  | 1.4 |  | pA/√Hz |
| DC PERFORMANCE |  |  |  |  |  |
| Input Offset Voltage |  |  | 40 | 300 | µV |
| Input Offset Voltage Drift |  |  | 1 |  | µV/°C |
| Input Bias Current |  |  | 3 | 5.3 | µA |
| Input Offset Current |  |  | 0.1 | 0.5 | µA |
| Open-Loop Gain | V O = 0.5V to 2.5V | 101 | 123 |  | dB |
| INPUT CHARACTERISTICS |  |  |  |  |  |
| Input Resistance |  |  |  |  |  |
| Common Mode |  |  | 90 |  | MΩ |
| Differential Mode |  |  | 25 |  | kΩ |
| Input Capacitance |  |  |  |  |  |
| CommonMode |  |  | 1 |  | pF |
| Differential Mode |  |  | 3 |  | pF |
| Input Common-ModeVoltage Range |  | -0.1 |  | +2 | V |
| Common-Mode Rejection Ratio (CMRR) | V CM = ∆0.4V | 86 | 115 |  | dB |
| MATCHING CHARACTERISTICS |  |  |  |  |  |
| Input Offset Voltage |  |  | 70 |  | µV |
| Input Bias Current |  |  | 60 |  | nA |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| Output Voltage Swing | G > +1 | 0.045 to 2.955 | 0.023 to 2.988 |  | V |
| Output Current Limit | Sourcing,V IN = +V S , R L = 50 ΩtoV CM |  | 30 |  | mA |
|  | Sinking,V IN = -V S , R L = 50 ΩtoV CM |  | 60 |  | mA |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range |  | 2.7 |  | 12 | V |
| Quiescent Current per Amplifier |  |  | 1.1 | 1.3 | mA |
| Positive Power Supply Rejection Ratio | +V S = +3V to +4V, -V S = 0V | 95 | 110 |  | dB |
| Negative Power Supply Rejection Ratio | +V S = +3V, -V S = 0V to -1V | 96 | 120 |  | dB |

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| Supply Voltage | 12.6V |
| Common-Mode Input Voltage | -V S - 0.5V to +V S + 0.5V |
| Differential Input Voltage | ±1.8V |
| Storage Temperature Range | -65°C to +125°C |
| Junction Temperature | 150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | X-Axis | Y-Axis | Description |
| - | - | - | - | - |
| 1A, 1B | OUT1 | -463, -393 | +363 | Output 1, Double Bond Pad |
| 2 | -IN1 | -597 | +334 | Inverting Input 1 |
| 3 | +IN1 | -597 | -250 | Noninverting Input 1 |
| 4A, 4B | -V S | -36, +35 | -363 | Negative Supply, Double Bond Pad |
| 5 | +IN2 | +603 | -363 | Noninverting Input 2 |
| 6 | -IN2 | +603 | -245 | Inverting Input 2 |
| 7 | OUT2 | +568 | +363 | Output 2 |
| 8A, 8B | +V S | -36, +35 | +363 | Positive Supply, Double Bond Pad |

## OUTLINE DIMENSIONS

Figure 4. 8-Pad Bare Die [CHIP] (C-8-4) Dimensions shown in millimeters

<!-- image -->

Figure 5. 8-Pad Bare Die [CHIP] (C-8-10) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

Table 6. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Scribe Line Width | 75 | µm |
| Die Size (Maximum Size) | 1525 × 940 | µm |
| Thickness |  |  |
| ADA4841-2KGD-WP | 305 | µm |
| ADA4841-2KGD-PT | 254 | µm |
| Bond Pads (Minimum Size) | 70 × 70 | µm |
| Bond Pad Composition | 0.5% AlCu | % |
| Backside | Silicon on insulator (SOI) | Not applicable |
| Passivation | Doped-oxide/SiN | Not applicable |
| ESD, Human Body Model (HBM) | 2000 | V |

09-17-2015-A

04-21-2017-A

## Known Good Die

## Table 7. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Ablestik 84-1LMISR4 |
| Bonding Method | 1 mil gold |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADA4841-2KGD-WP | -40°C to +125°C | 8-Pad Bare Die [CHIP], Waffle Package | C-8-4 |
| ADA4841-2KGD-PT | -40°C to +125°C | 8-Pad Bare Die [CHIP], Pocket Tape | C-8-10 |

<!-- image -->