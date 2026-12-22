<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Low offset voltage: 400 µV maximum High current gain: 300 minimum Excellent current gain match: 4% maximum Low voltage noise density at 100 Hz, 1 mA 3 nV/ √ Hz maximum Excellent log conformance Bulk resistance (r BE ) = 0.6 Ω maximum Guaranteed matching for all transistors

## APPLICATIONS

Low noise op amp front end Current mirror and current sink/source Low noise instrumentation amplifiers Voltage controlled attenuators Log amplifiers

## GENERAL DESCRIPTION

The MAT14 is a quad monolithic NPN transistor that offers excellent parametric matching for precision amplifier and nonlinear circuit applications. Performance characteristics of the MAT14 include high gain (300 minimum) over a wide range of collector current, low noise (3 nV/ √ Hz maximum at 100 Hz, I C = 1 mA), and excellent logarithmic conformance. The MAT14 also features a low offset voltage of 100 µV typical and tight current gain matching to within 4%. Each transistor of the MAT14 is individually tested to data sheet specifications. For matching parameters (offset voltage, input offset current, and gain match), each of the dual transistor combinations are

## Matched Monolithic Quad Transistor

MAT14

## PIN CONFIGURATION

09045-001

<!-- image -->

verified to meet stated limits. Device performance is guaranteed at an ambient temperature of 25°C and over the industrial temperature range.

The long-term stability of matching parameters is guaranteed by the protection diodes across the base emitter junction of each transistor. These diodes prevent degradation of beta and matching characteristics due to reverse bias, base emitter current. The superior logarithmic conformance and accurate matching characteristics of the MAT14 make it an excellent choice for use in log and antilog circuits. The MAT14 is an ideal choice in applications where low noise and high gain are required.

## MAT14

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Applications....................................................................................... 1 |
| Pin Configuration............................................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics............................................................. 3 |
| Absolute Maximum Ratings............................................................ 4 |
| REVISION HISTORY |
| Changes to General Description .................................................... 1 |
| Changes to Operating Temperature Range in Table 2................. 4 |
| Updated Outline Dimensions......................................................... 9 |
| Changes to Ordering Guide............................................................ 9 |

10/10-Revision 0: Initial Version

| Thermal Resistance.......................................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Typical Performance Characteristics ..............................................5 |
| Theory of Operation .........................................................................8 |
| Applications Information.............................................................8 |
| Outline Dimensions..........................................................................9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

TA = 25°C, unless otherwise specified.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| DC AND AC CHARACTERISTICS |  |  |  |  |  |  |
| Current Gain | h FE | 10 µA ≤ I C ≤1mA 1 |  |  |  |  |
|  |  | CB -40°C ≤T A ≤ +85°C | 200 | 500 |  |  |
| Current Gain Match | ∆h FE | C = 100 µA 2 |  | 1 | 4 | % |
|  |  | I 0V ≤V CB ≤ 30V |  |  |  |  |
| Noise Voltage Density | e N | I C = 1 mA,V CB = 0 3 |  |  |  |  |
|  |  | f O = 10 Hz |  | 2 | 4 | nV/√Hz |
|  |  | f O = 100 Hz |  | 1.8 | 3 | nV/√Hz |
|  |  | f O = 1 kHz |  | 1.8 | 3 | nV/√Hz |
| Offset Voltage | V OS | 10 µA ≤ I C ≤1mA 4 |  |  |  |  |
|  |  | 0V ≤V CB ≤ 30V |  | 100 | 400 | µV |
|  |  | -40°C ≤T A ≤ +85°C |  | 120 | 520 | μV |
| Offset Voltage Change vs.V CB Change | ∆V OS /∆V CB | 0V≤V CB ≤ 30V 4 |  |  |  |  |
|  | ∆V /∆I | 10 µA ≤ I C ≤1mA 4 |  | 100 | 200 | µV |
| Offset Voltage Change vs. I C Change | OS C | 10 µA ≤ I C ≤1mA ,V CB = 0V |  | 10 | 50 | µV |
| Offset Voltage Drift Breakdown Voltage | BV CEO | I C = 100 µA,V CB = 0V I = 10 µA | 40 | 0.4 | 2 | µV/°C V |
|  |  | C -40°C ≤T A ≤ +85°C | 40 |  |  | V |
| Gain-Bandwidth Product | f T | I C = 1 mA,V CE = 10V |  | 300 |  | MHz |
| Collector Leakage Current |  |  |  |  |  |  |
| Base | I CBO | V CB = 40V |  | 5 |  | pA |
|  |  | -40°C ≤T A ≤ +85°C |  | 0.5 |  | nA |
| Substrate | I CS | V CS = 40V |  | 0.5 |  | nA |
|  |  | -40°C ≤T A ≤ +85°C |  | 0.7 |  | nA |
| Emitter | I CES | V CE = 40V |  | 3 |  | nA |
|  |  | -40°C ≤T A ≤ +85°C |  | 5 |  | nA |
| Input Current |  |  |  |  |  |  |
| Bias | I B | I C = 100 µA, 0V ≤V CB ≤ 30V |  | 165 | 330 | nA |
|  |  | -40°C ≤T A ≤ +85°C |  | 200 | 500 | nA |
| Offset | I OS | I C = 100 µA,V CB = 0V |  | 2 | 13 | nA |
|  |  | -40°C ≤T A ≤ +85°C |  | 8 | 40 | nA |
| Offset Drift | ∆I OS /∆T | I C = 100 µA |  |  |  |  |
|  |  | -40°C ≤T A ≤ +85°C |  | 100 |  | pA/°C |
| Collector Saturation Voltage | V CE(SAT) | I C = 1 mA, I B = 100 µA |  | 0.03 | 0.06 | V |
| Output Capacitance | C OBO | V CB = 15V, I E 5 = 0, f = 1MHz |  | 10 |  | pF |
| Bulk Resistance | r BE | 10 µA ≤ I C ≤ 10 mA,V CB = 0V 6 |  | 0.4 | 0.6 | Ω |
| Input Capacitance | C EBO | V CB = 15V, I E = 0, f = 1MHz |  | 40 |  | pF |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Voltage |  |
| Collector-to-Base Voltage (BV CBO ) | 40V |
| Collector-to-Emitter Voltage (BV CEO ) | 40V |
| Collector-to-Collector Voltage (BV CC ) | 40V |
| Emitter-to-Emitter Voltage (BV EE ) | 40V |
| Current |  |
| Collector Current (I C ) | 30mA |
| Emitter Current (I E ) | 30mA |
| Temperature |  |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| Junction Temperature Range | -65°C to +150°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 14-Lead SOIC | 115 | 36 | °C/W |

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

Figure 2. Current Gain vs. Collector Current

<!-- image -->

Figure 3. Current Gain vs. Temperature

<!-- image -->

09045-004

Figure 4. Voltage Noise Density vs. Collector Current

<!-- image -->

09045-005

Figure 5. Base Emitter-On-Voltage vs. Collector Current

<!-- image -->

09045-006

Figure 6. Small Signal Input Resistance vs. Collector Current

<!-- image -->

09045-007

Figure 7. Small Signal Output Conductance vs. Collector Current

<!-- image -->

## MAT14

Figure 8. Saturation Voltage vs. Collector Current

<!-- image -->

09045-009

<!-- image -->

Figure 9. Noise Voltage Density vs. Frequency

<!-- image -->

Figure 10. Total Noise vs. Collector Current

<!-- image -->

09045-011

Figure 11. Collector-to-Base Capacitance vs. Collector-to-Base Voltage

<!-- image -->

Figure 12. Collector-to-Substrate Capacitance vs. Collector-to-Substrate Voltage

Figure 13. Collector-to-Base Leakage vs. Temperature

<!-- image -->

Figure 14. Collector-to-Collector Leakage vs. Temperature

<!-- image -->

<!-- image -->

## THEORY OF OPERATION APPLICATIONS INFORMATION

To minimize coupling between devices, tie one of the substrate pins (Pin 4 or Pin 11) to the most negative circuit potential. Note that Pin 4 and Pin 11 are internally connected.

## Applications Current Sources

MAT14 can be used to implement a variety of high impedance current mirrors as shown in Figure 15, Figure 16, and Figure 17. These current mirrors can be used as biasing elements and load devices for amplifier stages.

Figure 15. Unity-Gain Current Mirror, I OUT = I REF

<!-- image -->

The unity-gain current mirror shown in Figure 15 has an accuracy of better than 1% and an output impedance of more than 100 MΩ at 100 μA.

Figure 16 and Figure 17 each show a modified current mirror; Figure 16 is designed for a current gain of two (2), and Figure 17 is designed for a current gain of one-half (½). The accuracy of these mirrors is reduced from that of the unity-gain source due to base current errors but remains better than 2%.

<!-- image -->

Figure 16. Current Mirror, I OUT = 2(l REF )

<!-- image -->

09045-017

Figure 17. Current Mirror, I OUT = ½(I REF )

Figure 18 is a temperature independent current sink that has an accuracy of better than 1% at an output current of 100 μA to 1 mA. A Schottky diode acts as a clamp to ensure correct circuit startup at power-on. Use 1% metal film type resistors in this circuit.

Figure 18. Temperature Independent Current Sink, I OUT = 10 V/R

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AB

CONTROLLING DIMENSIONSARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 19. 14-Lead Standard Small Outline Package [SOIC\_N] Narrow Body

(R-14)

Dimensions shown in millimeters and (inches)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| MAT14ARZ | -40°C to +85°C | 14-Lead Standard Small Outline Package [SOIC_N] | R-14 |
| MAT14ARZ-R7 | -40°C to +85°C | 14-Lead Standard Small Outline Package [SOIC_N] | R-14 |
| MAT14ARZ-RL | -40°C to +85°C | 14-Lead Standard Small Outline Package [SOIC_N] | R-14 |

## ORDERING GUIDE

1 Z = RoHS Compliant Part.

060606-A

<!-- image -->

| MAT14 |
| - |
| NOTES |

| MAT14 |
| - |

## NOTES

MAT14

NOTES

<!-- image -->