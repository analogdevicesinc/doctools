<!-- lastmod 2015-12-01 -->
<!-- image -->

## Known Good Die

## FEATURES

Extreme high temperature operation -40°C to +210°C, tested to +175°C Rail-to-rail output Low power: 1.3 mA maximum Gain bandwidth product: 9.7 MHz typical at AV = 100 Low offset voltage: 250 μV maximum Unity-gain stable High slew rate: 5.0 V/μs typical at 210°C Low noise: 4.2 nV/√Hz typical at 1 kHz and 210°C

## APPLICATIONS

Downhole drilling and instrumentation Avionics Heavy industrial High temperature environments

## GENERAL DESCRIPTION

The AD8634-KGD is a precision, 9.7 MHz bandwidth, dual amplifier that features rail-to-rail outputs. The AD8634-KGD is guaranteed to operate from 3 V to 30 V (or from ±1.5 V to ±15 V) and at very high temperatures. The AD8634-KGD is specified and characterized for -40°C to +210°C and is tested at +175°C.

The AD8634-KGD is well suited for applications that require both ac and dc precision performance. The combination of wide bandwidth, low noise, and precision makes the AD8634-KGD useful in a wide variety of applications, including filters and interfacing with a variety of sensors.

## High Temperature, Low Power

## Operational Amplifier

[AD8634-KGD](http://www.analog.com/AD8634-KGD?doc=AD8634-KGD.pdf)

## METAL MASK DIE IMAGE

Figure 1.

<!-- image -->

Additional application and technical information can be found in the AD8634 data sheet.

The AD8634-KGD is a member of a growing series of high temperature qualified products offered by Analog Devices, Inc. For a complete selection table of available high temperature products, see the high temperature product list and qualification data available at www.analog.com/hightemp.

11524-101

## AD8634-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Metal Mask Die Image..................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics,V SY = ±15.0 V................................... 3 |
| Electrical Characteristics,V SY = 5.0 V....................................... 4 |

## REVISION HISTORY

7/14-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pad Configuration And Function Descriptions ............................6 |
| Outline Dimensions..........................................................................7 |
| Die Specifications and Assembly Recommendations ..............7 |
| Ordering Guide .............................................................................7 |

## SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS, VSY = ±15.0 V

VSY = ±15.0 V , VCM = 0 V , TMIN ≤ TA ≤ TMAX, unless otherwise noted.

## Table 1.

|  |  |  | -40°C≤T A ≤ +210°C | -40°C≤T A ≤ +210°C | -40°C≤T A ≤ +210°C |  |
| - | - | - | - | - | - | - |
| Parameter | Symbol | Test Conditions/ Comments | Min | Typ | Max | Unit |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  |  | 250 | μV |
| Offset Voltage Drift | ∆V OS /∆T |  |  | 0.35 |  | μV/°C |
| Offset Voltage Matching |  | T A =T MAX |  |  | 150 | μV |
| Input Bias Current | I B |  | -200 | -40 | +200 | nA |
| Input Offset Current | I OS |  |  |  | 30 | nA |
| Input Voltage Range | V IN |  | -14.5 |  | +14.5 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = -14.0V to +14.0V | 100 | 115 |  | dB |
| Large Signal Voltage Gain | A VO | -13.5V≤V OUT ≤ +13.5 V, R L = 2 kΩ | 100 | 108 |  | dB |
| Input Impedance |  |  |  |  |  |  |
| Differential |  |  |  | 53&#124;&#124;1.1 |  | kΩ&#124;&#124;pF |
| Common-Mode |  |  |  | 1.1&#124;&#124;2.5 |  | GΩ&#124;&#124;pF |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage High | V OH | R L = 10 kΩ toV CM | 14.8 | 14.90 |  | V |
|  |  | R L = 2 kΩ toV CM | 14.0 | 14.5 |  | V |
|  |  | R L = 2 kΩ toV CM , T A =T MAX | 14.60 | 14.75 |  | V |
| Output Voltage Low | V OL | R L = 10 kΩ toV CM |  | -14.95 | -14.8 | V |
|  |  | R L = 2 kΩ toV CM |  | -14.75 | -14.65 | V |
|  |  | R L = 2 kΩ toV CM , T A =T MAX |  |  | -14.65 | V |
| Short-Circuit Current | I SC | V OUT = 0V, T A =T MAX |  | +105/-18 |  | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V SY = ±2V to ±18V | 103 | 113 |  | dB |
| Supply Current per Amplifier | I SY | I OUT = 0 mA,T A =T MAX |  | 1.1 | 1.3 | mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 2 kΩ | 3.6 | 5.0 |  | V/µs |
| Gain Bandwidth Product | GBP | V IN =5mVp-p, R L =10kΩ, A V = 100 |  | 9.7 |  | MHz |
| Unity-Gain Crossover | UGC | V IN =5mVp-p, R L =10kΩ,A V = 1 |  | 7.0 |  | MHz |
| -3 dB Closed-Loop Bandwidth | -3dB | V IN = 5 mVp-p, A V = 1 |  | 11.0 |  | MHz |
| Phase Margin | ΦM |  |  | 82 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.13 |  | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 4.2 |  | nV/√Hz |
| Current Noise Density | i n |  |  | 0.6 |  | pA/√Hz |

## ELECTRICAL CHARACTERISTICS, VSY = 5.0 V

VSY = 5.0 V , VCM = 2.5 V , VOUT = 2.5 V , TMIN ≤ TA ≤ TMAX, unless otherwise noted.

Table 2.

|  |  |  | -40°C≤T A ≤ +210°C | -40°C≤T A ≤ +210°C | -40°C≤T A ≤ +210°C |  |
| - | - | - | - | - | - | - |
| Parameter | Symbol | Test Conditions/ Comments | Min | Typ | Max | Unit |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  |  | 250 | μV |
| Offset Voltage Drift | ∆V OS /∆T |  |  | 0.35 |  | μV/°C |
| Offset Voltage Matching |  | T A =T MAX |  |  | 150 | μV |
| Input Bias Current | I B |  | -200 | -40 | +200 | nA |
| Input Offset Current | I OS |  |  |  | 30 | nA |
| Input Voltage Range | V IN |  | 0.5 |  | 4.7 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = 0.3V to 4.7V | 55 | 60 |  | dB |
| Large Signal Voltage Gain | A VO | 0.5V≤V OUT ≤ 4.7 V, R L = 2 kΩ | 100 | 108 |  | dB |
| Input Impedance |  |  |  |  |  |  |
| Differential |  |  |  | 53&#124;&#124;1.1 |  | kΩ&#124;&#124;pF |
| Common-Mode |  |  |  | 2.8&#124;&#124;2.5 |  | GΩ&#124;&#124;pF |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage High | V OH | R L = 10 kΩ toV CM | 4.8 | 4.90 |  | V |
|  |  | R L = 2 kΩ toV CM | 4.0 | 4.5 |  | V |
|  |  | R L = 2 kΩ toV CM ,T A =T MAX | 4.60 | 4.75 |  | V |
| Output Voltage Low | V OL | R L = 10 kΩ toV CM |  | 50 | 200 | mV |
|  |  | R L = 2 kΩ toV CM |  | 250 | 350 | mV |
|  |  | R L = 2 kΩ toV CM ,T A =T MAX |  |  | 350 | mV |
| Short-Circuit Current | I SC | V OUT = 0V, T A =T MAX |  | +70/-11 |  | mA |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V SY = ±1.25V to ±2.75V | 95 | 100 |  | dB |
| Supply Current per Amplifier | I SY | I OUT = 0 mA,T A =T MAX |  | 1.0 | 1.2 | mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 2 kΩ | 3.5 | 5.0 |  | V/µs |
| Gain Bandwidth Product | GBP | V IN =5mVp-p, R L =10kΩ, A V = 100 |  | 9.7 |  | MHz |
| Unity-Gain Crossover | UGC | V IN =5mVp-p, R L =10kΩ,A V = 1 |  | 7.0 |  | MHz |
| -3 dB Closed-Loop Bandwidth | -3dB | V IN = 5 mVp-p, A V = 1 |  | 11.0 |  | MHz |
| Phase Margin | ΦM |  |  | 82 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Voltage Noise | e n p-p | 0.1 Hz to 10 Hz |  | 0.13 |  | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 4.2 |  | nV/√Hz |
| Current Noise Density | i n |  |  | 0.6 |  | pA/√Hz |

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| Supply Voltage | ±18V |
| Input Voltage | V-≤V IN ≤ V+ |
| Differential Input Voltage 1 | ±0.6V |
| Output Short-Circuit Duration toGND | Indefinite |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +210°C |
| Junction Temperature | 245°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PAD CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 2. Pad Configuration and Functional Block Diagram

| Pad No. | X-Axis (µm ) | Y-Axis (µm ) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | -566 | 330 | OUT A | Output Pad of Amplifier A. |
| 2 | -566 | 227 | -IN A | Inverting Input Pad of Amplifier A. |
| 3 | -566 | -97 | +IN A | Non-Inverting Input Pad of Amplifier A. |
| 4 | -566 | -377 | V- Pad | Negative Power Supply Pad. Substrate is connected to V-. |
| 5 | 566 | -98 | +IN B | Non-Inverting Input Pad of Amplifier B. |
| 6 | 566 | 227 | -IN B | Inverting Input Pad of Amplifier B. |
| 7 | 566 | 330 | OUT B | Output Pad of Amplifier B. |
| 8 | 544 | 456 | V+ | Positive Power Supply Pad. |

## Table 4. Pad Function Descriptions 1

1 Die center is the reference location at 0.0 µm × 0.0 µm. Pad coordinates are to the center of each pad.

## OUTLINE DIMENSIONS

Figure 3. 8-Pad Bare Die [CHIP] (C-8-3)

<!-- image -->

Dimensions shown in millimeters

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit 1 |
| - | - | - |
| Chip Size | 1240 × 1020 | µm |
| Scribe Line Width | 90 × 90 | µm |
| Die Size | 1330 × 1100 | µm |
| Thickness | 483 | µm |
| Bond Pad | 70 × 70 | µm |
| Bond Pad Composition | 1.0 AlSi, 0.5AlCu | % |
| Backside | V- biased | N/A |
| Passivation | Oxynitride | N/A |

## Table 6. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy Adhesive |
| Bonding Method | Gold Ball or AluminumWedge |
| Bonding Sequence | Bond Pin 1 First |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD8634-KGD-CHIP | -40°C to +210°C | 8-Pad Bare Die [CHIP] | C-8-3 |

<!-- image -->