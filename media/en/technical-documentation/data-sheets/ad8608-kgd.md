<!-- lastmod 2016-03-14 -->
<!-- image -->

Known Good Die

## FEATURES

Known good die (KGD): these die are fully guaranteed to

Low offset voltage: 65 µV maximum Low input bias currents: 1 pA maximum Low noise: 8 nV/√Hz Wide bandwidth: 10 MHz High open-loop gain: 1000 V/mV Unity gain stable Single-supply operation: 2.7 V to 5.5 V data sheet specifications

## APPLICATIONS

Photodiode amplification Battery-powered instrumentation Multipole filters Sensors Barcode scanners Audio

1 Protected by U.S. Patent No. 5,969,657.

## Precision, Low Noise, CMOS, Rail-to-Rail, Input/Output Operational Amplifier

AD8608-KGD

## GENERAL DESCRIPTION

The AD8608-KGD 1  is a single, rail-to-rail input and output, single-supply amplifier that features very low offset voltage, low input voltage and current noise, and wide signal bandwidth. The AD8608-KGD uses the Analog Devices, Inc. patented DigiTrim® trimming technique, which achieves superior precision without laser trimming.

The combination of low offsets, low noise, very low input bias currents, and high speed makes this amplifier useful in a wide variety of applications. Filters, integrators, photodiode amplifiers, and high impedance sensors all benefit from the combination of performance features. Audio and other ac applications benefit from the wide bandwidth and low distortion. Applications for this amplifier include optical control loops, portable and loop-powered instrumentation, and audio amplification for portable devices.

The AD8608-KGD is specified over the extended industrial temperature range (-40°C to +125°C).

Additional application and technical information can be found in the AD8605/AD8606/AD8608 data sheet.

## AD8608-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| 5V Electrical Specifications........................................................ 3 |
| 2.7V Electrical Specifications..................................................... 4 |

## REVISION HISTORY

4/15-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Outline Dimensions..........................................................................7 |
| Die Specifications and Assembly Recommendations ..............7 |
| Ordering Guide .............................................................................7 |

## SPECIFICATIONS 5 V ELECTRICAL SPECIFICATIONS

VS = 5 V, VCM = VS/2, TA = 25°C, unless otherwise noted.

Table 1.

| Parameter | Symbol | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS | V S = 3.5 V,V CM = 2.7V 5V |  | 20 | 75 | µV |
|  |  | V S = 5V,V CM = 0V to |  | 80 | 300 750 | µV |
| Input Bias Current | I B | -40°C <T A < +125°C |  | 0.2 | 1 | µV pA |
|  |  | -40°C <T A < +125°C |  |  | 300 | pA |
| Input Offset Current | I OS |  |  | 0.1 | 0.5 | pA |
|  |  | -40°C <T A < +125°C |  |  | 75 | pA |
| Input Voltage Range |  |  | 0 |  | 5 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = 0V to 5V | 85 | 100 |  | dB |
|  |  | -40°C <T A < +125°C | 75 | 90 |  | dB |
| Large Signal Voltage Gain | A VO | R L = 2 kΩ,V O = 0.5V to 4.5V | 300 | 1000 |  | V/mV |
| Offset Voltage Drift | ∆V OS /∆T | -40°C <T A < +125°C |  | 1.5 | 6.0 | µV/°C |
| INPUT CAPACITANCE |  |  |  |  |  |  |
| Common-Mode Input Capacitance | C COM |  |  | 8.8 |  | pF |
| Differential Input Capacitance | C DIFF |  |  | 2.6 |  | pF |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage High | V OH | I L =1mA | 4.96 4.7 | 4.98 |  | V |
|  |  | I L =10mA |  | 4.79 |  | V |
| Output Voltage Low |  | -40°C <T A < +125°C | 4.6 |  | 40 | V mV |
|  | V OL | I L =1mA I L =10mA |  | 20 170 | 210 | mV |
| Output Current | I OUT |  |  | ±80 |  | mA |
| Closed-Loop Output Impedance | Z OUT | f = 1 MHz, A V = 1 |  | 1 |  | Ω |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = 2.7V to 5.5V | 77 | 92 |  | dB |
|  |  | -40°C <T A < +125°C | 70 | 90 |  | dB |
| Supply Current/Amplifier | I SY | I OUT =0mA |  | 1 | 1.2 | mA |
|  |  | -40°C <T A < +125°C |  |  | 1.4 | mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 2 kΩ, C L = 16 pF |  | 5 |  | V/µs |
| Settling Time | t S | To 0.01%, 0V to 2V step, A V = 1 |  | <1 |  | µs |
| Unity Gain Bandwidth Product | GBP |  |  | 10 |  | MHz |
| Phase Margin | Φ M |  |  | 65 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Peak-to-Peak Noise | e n p-p | f = 0.1 Hz to 10 Hz |  | 2.3 | 3.5 | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 8 | 12 | nV/√Hz |
|  | e n | f = 10 kHz |  | 6.5 |  | nV/√Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.01 |  | pA/√Hz |

## 2.7 V ELECTRICAL SPECIFICATIONS

VS = 2.7 V, VCM = VS/2, TA = 25°C, unless otherwise noted.

## Table 2.

| Parameter | Symbol | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Offset Voltage | V OS | V S = 3.5 V,V CM = 2.7V |  | 20 | 75 |  |
|  |  | V S = 2.7 V,V CM = 0V to 2.7V |  | 80 | 300 | µV |
|  |  | -40°C <T A < +125°C |  |  | 750 | µV |
| Input Bias Current | I B |  |  | 0.2 | 1 | pA |
|  |  | -40°C <T A < +125°C |  |  | 300 | pA |
| Input Offset Current | I OS |  |  | 0.1 | 0.5 | pA |
|  |  | -40°C <T A < +125°C |  |  | 75 | pA |
| Input Voltage Range |  |  | 0 |  | 2.7 | V |
| Common-Mode Rejection Ratio | CMRR | V CM = 0V to 2.7V | 80 | 95 |  | dB |
|  |  | -40°C <T A < +125°C | 70 | 85 |  | dB |
| Large Signal Voltage Gain | A VO | R L = 2 kΩ,V O = 0.5V to 2.2V | 110 | 350 |  | V/mV |
| Offset Voltage Drift | ∆V OS /∆T | -40°C <T A < +125°C |  | 1.5 | 6.0 | µV/°C |
| INPUT CAPACITANCE |  |  |  |  |  |  |
| Common-Mode Input Capacitance | C COM |  |  | 8.8 |  | pF |
| Differential Input Capacitance | C DIFF |  |  | 2.6 |  | pF |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |  |
| Output Voltage High | V OH | I L =1mA | 2.6 | 2.66 |  | V |
|  |  | -40°C <T A < +125°C | 2.6 |  |  | V |
| Output Voltage Low | V OL | I L =1mA |  | 25 | 40 | mV |
| Output Current |  | -40°C <T A < +125°C |  |  | 50 | mV |
|  | I OUT |  |  | ±30 |  | mA |
| Closed-Loop Output Impedance | Z OUT | f = 1 MHz, A V = 1 |  | 1.2 |  | Ω |
| POWER SUPPLY |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = 2.7V to 5.5V | 77 | 92 |  | dB |
|  |  | -40°C <T A < +125°C | 70 | 90 |  | dB |
| Supply Current/Amplifier | I SY | I OUT =0mA -40°C <T A < +125°C |  | 1.15 | 1.4 1.5 | mA mA |
| DYNAMIC PERFORMANCE |  |  |  |  |  |  |
| Slew Rate | SR | R L = 2 kΩ, C L = 16 pF |  | 5 |  | V/µs |
| Settling Time | t S | To 0.01%, 0V to 1V step, A V = |  | <0.5 |  | µs |
| Unity Gain Bandwidth Product | GBP |  |  | 9 |  | MHz |
| Phase Margin | Φ M |  |  | 50 |  | Degrees |
| NOISE PERFORMANCE |  |  |  |  |  |  |
| Peak-to-Peak Noise | e n p-p | f = 0.1 Hz to 10 Hz |  | 2.3 | 3.5 | µV p-p |
| Voltage Noise Density | e n | f = 1 kHz |  | 8 | 12 | nV/√Hz |
|  | e n | f = 10 kHz |  | 6.5 |  | nV/√Hz |
| Current Noise Density | i n | f = 1 kHz |  | 0.01 |  | pA/√Hz |

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| Supply Voltage | 6V |
| Input Voltage | GNDtoV S |
| Differential Input Voltage | 6V |
| Output Short-Circuit DurationtoGND | Observe Derating Curves |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +125°C |
| Junction Temperature Range | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

13166-001

<!-- image -->

Figure 1. Pad Configuration

| Pad | X-Axis (µm) | Y-Axis (µm) | Mnemonic | PadType | Description |
| - | - | - | - | - | - |
| 1 | -490 | +1239 | OUT A | Single | Output Channel A |
| 2 | -749 | +1153 | - IN A | Single | Inverting Input Channel A |
| 3 | -749 | +853 | + IN A | Single | Noninverting Input Channel A |
| 4A | -703 | +85 | V+ Supply | Double | Positive Supply Voltage |
| 4B | -703 | -84 | V+ Supply | Double | Positive Supply Voltage, Double Bond Pad |
| 5 | -749 | -659 | + IN B | Single | Noninverting Input Channel B |
| 6 | -749 | -944 | - IN B | Single | Inverting Input Channel B |
| 7 | -683 | -1189 | OUTB | Single | Output Channel B |
| 8 | +688 | -1189 | OUTC | Single | Output Channel C |
| 9 | +749 | -916 | - IN C | Single | Inverting Input Channel C |
| 10 | +749 | -631 | + IN C | Single | Noninverting Input Channel C |
| 11A | +749 | -122 | V- Supply | Double | Negative Supply Voltage |
| 11B | +749 | +47 | V- Supply | Double | Negative Supply Voltage, Double Bond Pad |
| 12 | +749 | +813 | + IND | Single | Noninverting Input ChannelD |
| 13 | +749 | +1113 | - IND | Single | Inverting Input ChannelD |
| 14 | +597 | +1239 | OUTD | Single | Output ChannelD |

## Table 4. Pad Function Descriptions

## OUTLINE DIMENSIONS

04-13-2015- A

Figure 2. 14-Pad Bare Die [CHIP] (C-14-3) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Die Size (Maximum) | 1900 × 2930 | µm |
| Bond Pad Composition | AlCu (0.5%) | % |
| Bond Pad (Minimum) | 92 × 92 | µm |
| Passivation Type | OxyNitride | Not applicable |
| Thickness | 305 | µm |
| Backside Bias | GND | Not applicable |
| Scribe Line (Street) Width | 100 × 150 | µm |
| ESD | HBM4000 | V |

## Table 6. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Ablestik 84-1LMIS R4 |
| Bonding Method | 1 mil gold |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD8608-KGD-CHIP | -40°C to +125°C | 14-Pad Bare Die [CHIP] | C-14-3 |

<!-- image -->