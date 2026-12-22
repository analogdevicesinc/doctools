<!-- lastmod 2015-12-01 -->
<!-- image -->

## Known Good Die

## FEATURES

FET input amplifier 1 pA input bias current Low cost High speed: 145 MHz, -3 dB bandwidth (G = +1) 180 V/µs slew rate (G = +2) Low noise 7 nV/√Hz (f = 10 kHz) 0.6 fA/√Hz (f = 10 kHz) Wide supply voltage range: 5 V to 24 V Single-supply and rail-to-rail output Low offset voltage 1.5 mV maximum High common-mode rejection ratio: -100 dB SFDR -88 dBc @ 1 MHz Low power: 6.4 mA/amplifier typical supply current Known good die (KGD): these die are fully guaranteed to data sheet specifications

## APPLICATIONS

Photodiode preamps Filters A/D drivers Level shifting Buffering

1 Protected by U.S. patent numbers 6,486,737B1; 6,518,842B1

## Low Distortion, High Speed

## Rail-to-Rail Input/Output Amplifier

[AD8065-KGD-CHIP](http://www.analog.com/AD8065-KGD-CHIP)

## GENERAL DESCRIPTION

The AD8065-KGD-CHIP FastFET™ amplifier is a voltage feedback amplifier with a FET input offering high performance and ease of use. With a wide supply voltage range from 5 V to 24 V , and the ability to operate on single supplies, with a bandwidth of 145 MHz, the AD8065-KGD-CHIP is designed to work in a variety of applications. For added versatility, the amplifier also features a rail-to-rail output.

Despite the low cost, the amplifiers provide excellent overall performance. The differential gain and phase errors of 0.02% and 0.02°, respectively, along with 0.1 dB flatness out to 7 MHz, make these amplifiers ideal for video applications. Additionally, they offer a high slew rate of 180 V/µs, excellent distortion (SFDR of -88 dBc at 1 MHz), extremely high common-mode rejection of -100 dB, and a low input offset voltage of 1.5 mV maximum under warmed up conditions. The AD8065-KGD-CHIP operates using only a 6.4 mA/amplifier typical supply current and are capable of delivering up to 30 mA of load current.

The AD8065-KGD-CHIP is rated to work over the industrial temperature range of -40°C to +85°C.

Additional application and technical information can be found in the AD8065 data sheet.

## AD8065-KGD-CHIP

## TABLE OF CONTENTS

| Features ......................................................................................1 |
| - |
| Applications...............................................................................1 |
| General Description.................................................................1 |
| Revision History .......................................................................2 |
| Specifications.............................................................................3 |
| Absolute Maximum Ratings....................................................5 |

## REVISION HISTORY

10/12-Revision 0: Initial Version

| ESD Caution..........................................................................5 |
| - |
| Pad Configuration and Function Descriptions ....................6 |
| Outline Dimensions .................................................................7 |
| Die Specifications and Assembly Recommendations......7 |
| Ordering Guide.....................................................................7 |

## SPECIFICATIONS

VS = ±5 V at TA = 30°C, RL = 1 kΩ to midsupply, G = 1, unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Status | Unit |
| - | - | - | - | - | - | - |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| -3 dB Bandwidth | G=+1,V O = 0.2V p-p | 100 | 145 |  | GBD 1 | MHz |
|  | G=+2,V O = 0.2V p-p |  | 50 |  |  | MHz |
|  | G=+2,V O = 2V p-p |  | 42 |  |  | MHz |
| Bandwidth for 0.1 dB Flatness | G=+2,V O = 0.2V p-p |  | 7 |  |  | MHz |
| Input Overdrive Recovery Time | G=+1, -5.5V to +5.5V |  | 175 |  |  | ns |
| Output RecoveryTime | G=-1, -5.5V to +5.5V |  | 170 |  |  | ns |
| Slew Rate | G=+2,V O = 4V step | 130 | 180 |  | GBD 1 | V/µs |
| Settling Time to 0.1% | G=+2,V O = 2V step |  | 55 |  |  | ns |
|  | G=+2,V O = 8V step |  | 205 |  |  | ns |
| NOISE/HARMONIC PERFORMANCE |  |  |  |  |  |  |
| SFDR | f C =1MHz,G=+2,V O =2Vp-p |  | -88 |  |  | dBc |
|  | f C =5MHz,G=+2,V O =2Vp-p |  | -67 |  |  | dBc |
|  | f C =1MHz,G=+2,V O =8Vp-p |  | -73 |  |  | dBc |
| Third-Order Intercept | f C = 10 MHz, R L = 100Ω |  | 24 |  |  | dBm |
| Input Voltage Noise | f = 10 kHz |  | 7 |  |  | nV/√Hz |
| Input Current Noise | f = 10 kHz |  | 0.6 |  |  | fA/√Hz |
| Differential Gain Error | NTSC, G=+2, R L = 150Ω |  | 0.02 |  |  | % |
| Differential Phase Error | NTSC, G=+2, R L = 150Ω |  | 0.02 |  |  | Degrees |
| DC PERFORMANCE |  |  |  |  |  |  |
| Input Offset Voltage | V CM = 0V |  | 0.4 | 1.5 | Tested | mV |
| Input Offset Voltage Drift |  |  | 1 | 17 | GBD 1 | µV/°C |
| Input Bias Current |  |  | 2 |  |  | pA |
|  | T MIN to T MAX |  | 25 |  |  | pA |
| Input Offset Current |  |  | 1 |  |  | pA |
|  | T MIN to T MAX |  | 1 |  |  | pA |
| Open-Loop Gain | V O = ±3V, R L = 1 kΩ | 100 | 113 |  | Tested | dB |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Common-ModeInputImpedance |  |  | 1000 &#124;&#124; 2.1 |  |  | GΩ&#124;&#124;pF |
| Differential Input Impedance |  |  | 1000 &#124;&#124; 4.5 |  |  | GΩ&#124;&#124;pF |
| InputCommon-ModeVoltageRange FET Input Range | +1V | -5 to +1.7 | -5.0 to +2.4 |  | GBD 1 Tested | V |
| Common-Mode Rejection Ratio OUTPUT CHARACTERISTICS Output Voltage Swing | V CM = -1V to R L = 1 kΩ | -85 -4.88 to | -100 -4.94 to +4.95 |  | Tested | dB V |
|  | R L = 150Ω |  | -4.8 to +4.7 |  |  | V |
| Output Current | V O =9Vp-p,SFDR≥-60dBc, |  | 35 |  |  | mA |
| Short-Circuit Current |  |  | 90 |  |  | mA |
| Capacitive Load Drive | 30% overshootG=+1 |  | 20 |  |  | pF |
| POWER SUPPLY |  |  |  |  |  |  |
| Operating Range |  | 5 |  | 24 | Tested | V |
| Quiescent Current per Amplifier |  |  | 6.4 | 7.2 | Tested | mA |
| Power Supply Rejection Ratio | V S ± 2V | -85 | -100 |  | Tested | dB |

1  GBD = Guaranteed By Design.

## AD8065-KGD-CHIP

VS = ±12 V at TA = 30°C, RL = 1 kΩ to midsupply, unless otherwise noted.

## Table 2.

| Parameter | TestConditions/Comments | Min | Typ | Max | Status | Unit |
| - | - | - | - | - | - | - |
| DYNAMIC PERFORMANCE -3 dB Bandwidth Slew Rate | G=+1,V O = 0.2V p-p G=+2,V O = 4V step | 100 130 | 145 180 |  | GBD 1 GBD 1 | MHz V/µs |
| DC PERFORMANCE Input Offset Voltage Input Offset Voltage Drift Input Bias Current Input Offset Current Open-Loop Gain | V CM = 0V V O = ±10V | 103 | 0.4 1 3 2 114 | 1.5 17 | Tested GBD 1 Tested | mV µV/°C pA pA dB |
| INPUT CHARACTERISTICS InputCommon-ModeVoltageRange FET Input Range Common-Mode Rejection Ratio | V CM = -1V to +1V | -12 to +8.5 -85 | -12.0 to +9.5 -100 |  | GBD 1 Tested | V dB |
| OUTPUT CHARACTERISTICS Output Voltage Swing POWER SUPPLY Power Supply Rejection Ratio | R L = 1 kΩ | -11.8 to +11.8 | -11.9 to +11.9 |  | Tested | V |
| Quiescent Current per Amplifier | V S ± 2V | -84 | -93 6.6 | 7.4 | Tested Tested | dB mA |

1  GBD = Guaranteed By Design.

VS = +5 V at TA = 30°C, RL = 1 kΩ to midsupply, unless otherwise noted.

## Table 3.

| Parameter | TestConditions/Comments | Min | Typ | Max | Status | Unit |
| - | - | - | - | - | - | - |
| DYNAMIC PERFORMANCE -3 dB Bandwidth Slew Rate | G=+1,V O = 0.2V p-p G=+2,V O = 2V step | 125 105 | 155 160 |  | GBD 1 GBD 1 | MHz V/µs |
| DC PERFORMANCE Input Offset Voltage Input Offset Voltage Drift Input Bias Current Input Offset Current Open-Loop Gain | V CM = 1.0V V O = 1V to 4V | 100 | 0.4 1 1 1 113 | 1.5 17 | Tested GBD 1 Tested | mV µV/°C pA pA dB |
| INPUT CHARACTERISTICS InputCommon-ModeVoltageRange FET Input Range Common-Mode Rejection Ratio | V CM = 1V to 2V | 0 to 1.7 -78 | 0 to 2.4 -91 |  | GBD 1 Tested | V dB |
| OUTPUT CHARACTERISTICS Output Voltage Swing POWER SUPPLY | R L = 1 kΩ | 0.1 to 4.85 | 0.03 to 4.95 |  | Tested | V |
| Power Supply Rejection Ratio Quiescent Current per Amplifier | V S ± 2V | -78 | -100 6.4 | 7.0 | Tested Tested | dB mA |

1  GBD = Guaranteed by Design.

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| Supply Voltage | 26.4V |
| Common-Mode Input Voltage | V EE - 0.5V toV CC + 0.5V |
| Differential Input Voltage | ±1.8V |
| Storage Temperature | -65°C to +125°C |
| Operating Temperature Range | -40°C to +105°C |
| Junction Temperature | 150°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## ESD CAUTION

<!-- image -->

## PAD CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

11011-001

Figure 1. AD8065 Die Pad Configuration

Table 5. Pad Function Descriptions

| Pad No. | X-Axis | Y-Axis | Mnemonic | Description |
| - | - | - | - | - |
| 2 | -485 | 254 | -IN | Inverting Input. |
| 3 | -485 | -172 | +IN | Noninverting Input. |
| 4 | 201 | -301 | -V S | Negative Supply. |
| 6 | 343 | -189 | V OUT | Output. |
| 7 | 485 | 25 | +V S | Positive Supply. |

## OUTLINE DIMENSIONS

Figure 2. 6-Pad Bare Die [CHIP] (C-6-5) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 6. Typical Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 1205 × 855 | µm |
| Die Size | 47.4 × 33.7 | Mil |
| Thickness | 483 | µm |
| Bond Pads (Min Size) | 92 × 92 | µm |
| Bond Pad Composition | 1%Copper Doped Aluminum | % |
| Backside | Si | Not Applicable |
| Passivation | Doped oxide/SiN | Not Applicable |
| ESD | HBM1000 | V |

## Table 7. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Ablestik 84-1LMIS R4 |
| Bonding Method | 1 mil gold |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD8065-KGD-CHIP | -40°C to +85°C | 6-Pad Bare Die [CHIP] | C-6-5 |

## AD8065-KGD-CHIP

NOTES

<!-- image -->

Known Good Die