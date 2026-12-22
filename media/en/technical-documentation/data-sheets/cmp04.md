<!-- lastmod 2018-10-12 -->
<!-- image -->

FEATURES High Gain: 200 V/mV Typ Single- or Dual-Supply Operation Input Voltage Range Includes Ground Low Power Consumption (1.5 mW/Comparator) Low Input Bias Current: 100 nA Max Low Input Offset Current: 10 nA Max Low Offset Voltage: 1 mV Max Low Output Saturation Voltage: 250 mV @ 4 mA Logic Output Compatible with TTL, DTL, ECL, MOS, and CMOS

Directly Replaces LM139/LM239/LM339 Comparators

## GENERAL DESCRIPTION

Four precision independent comparators comprise the CMP04. Performance highlights include a very low offset voltage, low output saturation voltage, and high gain in a single-supply design. The input voltage range includes ground for singlesupply operation and V- for split supplies. A low power supply current of 2 mA, which is independent of supply voltage, makes this the preferred comparator for precision applications requiring minimal power consumption. Maximum logic interface flexibility is offered by the open-collector TTL output.

Figure 1. Simplified Schematic (1/4 CMP04)

<!-- image -->

## Quad Low Power, Precision Comparator

[CMP04](http://www.analog.com/CMP04?doc=CMP04.pdf)

## PIN CONNECTIONS

## 14-Lead SOIC

<!-- image -->

## TYPICAL INTERFACE

Figure 2a. Driving CMOS

<!-- image -->

Figure 2b. Driving TTL

<!-- image -->

## CMP04-SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS (@ V+ = 5 V, T A = 25 ° C, unless otherwise noted.)

| Parameter | Symbol | Conditions | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| Input Offset Voltage | V OS I OS | R S = 0 Ω , R L = 5.1 k Ω , V O = 1.4 V 1 I IN (+) - I IN (-), R L = 5.1 k Ω , V O = 1.4 V I |  | 0.4 | 1 | mV |
| Input Offset Current |  |  |  | 2 | 10 | nA |
| Input Bias Current | I B | IN (+) or I IN (-) |  | 25 | 100 | nA |
| Voltage Gain | A V | R L ≥ 15 k Ω , V+ = 15 V 2 | 80 | 200 |  | V/mV |
| Large Signal Response Time | t r | V IN = TTL Logic Swing, V REF = 1.4 V 3 V RL = 5 V, R L = 5.1 k Ω |  | 300 |  | ns |
| Small Signal Response Time | t r | V IN = 100 mV Step 3 , 5 mV Overdrive V RL = 5 V, R L = 5.1 k Ω |  | 1.3 |  | µ s |
| Input Voltage Range | CMVR | Note 4 | 0 |  | V+ - 1.5 | V |
| Common-Mode Rejection Ratio | CMRR | Notes 2, 5 | 80 | 100 |  | dB |
| Power Supply Rejection Ratio | PSRR | V+ = 5 V to 18 V 2 | 80 | 100 |  | dB |
| Saturation Voltage | V OL | V IN (-) ≥ 1 V, V IN (+) = 0, I SINK ≤ 4 mA |  | 250 | 400 | mV |
| Output Sink Current | I SINK | V IN (-) ≥ 1 V, V IN (+) = 0, V O ≤ 1.5 V | 6 | 16 |  | mA |
| Output Leakage Current | I LEAK | V IN (+) ≥ 1 V, V IN (-) = 0, V O = 30 V |  | 0.1 | 100 | nA |
| Supply Current | I+ | R L = ∞ , All Comps V+ = 30 V |  | 0.8 | 2.0 | mA |

## NOTES

1 At output switch point, VO = 1.4 V, RS = 0 Ω with V+ from 5 V, and over the full input common-mode range (0 V to V+ - 1.5 V).

2 Guaranteed by design.

3 Sample tested.

4 The input common-mode voltage or input signal voltage should not be allowed to go negative by more than 0.3 V. The upper end of the common-mode voltage range is V+ - 1.5 V, but either or both inputs can go to 30 V without damage.

5 RL ≥ 15 k Ω , V+ = 15 V, VCM = 1.5 V to 13.5 V.

Specifications subject to change without notice.

## ABSOLUTE MAXIMUM RATINGS 1

| Supply Voltage . . . . . . . . . . . . . . . . . . | . . +36 V or ± 18 V |
| - | - |
| Differential Input Voltage . . . . . . . . . | . . . . . . . . . 36 V dc |
| Input Voltage . . . . . . . . . . . . . . . . . . . | . . -0.3 V to +36 V |
| Operating Temperature Range CMP04FS Z . . . . . . . . . . . . . . . . . . | . . . -40 ° C to +85 ° C |
| Junction Temperature (T J ) . . . . . . . . | . -65 ° C to +150 ° C |
| Storage Temperature Range . . . . . . . | . -65 ° C to +150 ° C |
| Input Current (V IN < -3.0 V) . . . . . . | . . . . . . . . . 50 mA |
| Output Short Circuit to GND . . . . . . | . . . . . .Continuous |
| Lead Temperature (Soldering, 60 sec) | . . . . . . . . . . 300 ° C |

## CAUTION

ESD (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily accumulate on the human body and test equipment and can discharge without detection. Although the  CMP04  features  proprietary  ESD  protection  circuitry,  permanent  damage  may  occur  on devices subjected to high energy electrostatic discharges. Therefore, proper ESD precautions are recommended to avoid performance degradation or loss of functionality.

| Package Type | 𝛉 JA 2 | 𝛉 JC | Unit |
| - | - | - | - |
| 14-Lead SOIC | 120 | 36 | ° C/W |

## NOTES

1 Absolute  maximum  ratings  apply  to  both  DICE  and  packaged  parts,  unless otherwise noted. Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those listed in the operational  sections  of  this  specification  is  not  implied.  Exposure  to  absolute maximum rating conditions for extended periods may affect device reliability.

2 θ JA is specified for worst-case mounting conditions, i.e., θ JA is specified for device soldered to printed circuit board for SOIC package.

<!-- image -->

<!-- image -->

## ELECTRICAL CHARACTERISTICS (@ V+ = 5 V, -40 ° C ≤ T A ≤ +85 ° C for CMP04FS Z , unless otherwise noted.)

| Parameter | Symbol | Conditions | Min | CMP04F SZ 1 Typ | Max | Unit |
| - | - | - | - | - | - | - |
| Input Offset Voltage | V OS | R S = 0 Ω , R L = 5.1 k Ω V O = 1.4 V 2 |  | 1 1 | 2 2 | mV mV |
| Input Offset Current | I OS | I IN (+) - I IN (-) R L = 5.1 k Ω V O = 1.4 V |  | 4 4 4 | 20 20 20 | nA nA nA |
| Input Bias Current Voltage Gain Large Signal Response Time | I B A V t r | I IN (+) or I IN (-) R L ≥ 15 k Ω , V+ = 15 V 3 V IN = TTL Logic Swing V REF = 1.4 V 4 V RL = 5 V, R L = 5.1 k Ω | 70 | 40 125 300 300 300 | 200 | nA V/mV ns ns ns |
| Small Signal Response Time | t r | V IN = 100 mV Step 4 5 mV Overdrive V RL = 5 V, R L = 5.1 k Ω |  | 1.3 1.3 1.3 |  | µ s µ s µ s |
| Input Voltage Range |  | Note 5 | 0 |  |  | V |
| Common-Mode Rejection Ratio | CMVR CMRR | Notes 1, 3 | 60 | 100 | V+ - 1.5 | dB |
| Power Supply Rejection Ratio Saturation Voltage Output Sink Current | PSRR V OL I SINK | V+ = 5 V to 18 V V IN (-) ≥ 1 V, V IN (+) = 0, I SINK ≤ 4 mA V IN (-) ≥ 1 V, | 80 5 | 100 250 250 16 16 | 700 700 | dB mV mV mA mA |
| Output Leakage Current | I LEAK | V IN (+) = 0, V O ≤ 1.5 V V IN (+) ≥ 1 V, V IN (-) = 0, V O = 30 V | 5 | 0.1 0.1 | 200 200 | nA nA |
| Supply Current | I+ | R L = ∞ , All Comps |  | 1.2 | 3.0 | mA |
|  |  |  |  |  | 3.0 |  |
|  |  | V+ = 30 V |  | 1.2 |  | mA |

## NOTES

1 RL ≥ 15 k Ω , V+ = 15 V, VCM = 1.5 V to 13.5 V.

2 At output switch point, VO = 1.4 V, RS = 0 Ω with V+ from 5 V; and over the full input common-mode range (0 V to V+ -1.5 V).

3 Guaranteed by design.

4 Sample tested.

5 The input common-mode voltage or input signal voltage should not be allowed to go negative by more than 0.3 V. The upper end of the common-mode voltage range is V+ - 1.5 V, but either or both inputs can go to +30 V without damage.

Specifications subject to change without notice.

Figure 3. Burn-In Circuit

<!-- image -->

## CMP04-Typical Performance Characteristics

<!-- image -->

TPC 1. Offset Voltage vs. Temperature

TPC 2. Input Bias Current vs. V+ and Temperature

<!-- image -->

<!-- image -->

TPC 4. Voltage Gain vs. Temperature

<!-- image -->

TPC 5. Supply Current vs. Supply Voltage

<!-- image -->

TPC 7. Response Time for Various Input Overdrives-Negative Transition

<!-- image -->

TPC 3. Input Offset Current vs. Temperature

TPC 6. Output Voltage vs. Output Current and Temperature

<!-- image -->

TPC 8. Response Time for Various Input Overdrives-Positive Transition

<!-- image -->

## TYPICAL APPLICATIONS

<!-- image -->

Figure 4. Output Strobing

Figure 5. Limit Comparator

<!-- image -->

Figure 6. Noninverting Comparator with Hysteresis

<!-- image -->

## CMP04

<!-- image -->

Figure 7. Inverting Comparator with Hysteresis

Figure 8. Square Wave Oscillator

<!-- image -->

Figure 9. Comparing Input Voltages of Opposite Polarity

<!-- image -->

<!-- image -->

Figure 10. One-Shot Multivibrator

<!-- image -->

Figure 11. AND Gate

<!-- image -->

Figure 12. Pulse Generator

Figure 13. OR Gate

<!-- image -->

Figure 14. One-Shot Multivibrator with Input Lockout

<!-- image -->

## CMP04

Figure 15. Time Delay Generator

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AB

CONTROLLING DIMENSIONSARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 16. 14-Lead Standard Small Outline Package [SOIC\_N] Narrow Body (R-14)

Dimensions shown in millimeters and (inches)

| Model 1 | T A = 25°C,V OS | Temperature Range | Package Description | Package Option |
| - | - | - | - | - |
| CMP04FSZ | 1mV | -40°C to +85°C | 14-Lead Standard Small Outline Package [SOIC_N] | R-14 |
| CMP04FSZ-REEL | 1mV | -40°C to +85°C | 14-Lead Standard Small Outline Package [SOIC_N] | R-14 |

## ORDERING GUIDE

1 Z = RoHS Compliant Part.

## REVISION HISTORY

| 10/2018-Rev. Dto Rev. E |
| - |
| Changed CMP04FS and CMP04F to CMP04FSZ.... Throughout |
| Updated Outline Dimensions..........................................................8 |
| Moved Ordering Guide ....................................................................8 |
| Changes to Ordering Guide.............................................................8 |
| 3/2003-REV. Cto REV.D |
| Renumbered TPCs and Figures.............................................Global |
| Deletion of 14-Lead CERDIP and 14-Lead PDIP Information..............................................................................Global |

Changes to Features ..........................................................................  1

Changes to Pin Connections ..........................................................   1

Changes to Absolute Maximum Ratings........................................  2

Changes to Ordering Guide   ............................................................  2

Changes to Electrical Characteristics .............................................  3

Removal of Dice Characteristics, Wafer Test Limits, and Typical

Electrical Characteristics Sections   .................................................  4

Changes to TPCs 2, 5, and 6 ............................................................  4

Updated Outline Dimensions  ..........................................................  8

<!-- image -->

060606-A