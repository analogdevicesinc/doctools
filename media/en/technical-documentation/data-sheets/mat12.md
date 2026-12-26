<!-- lastmod 2016-12-06 -->
<!-- image -->

Data Sheet

## FEATURES

Very low voltage noise: 1 nV/√Hz maximum at 100 Hz Excellent current gain match: 0.5% typical Low offset voltage (VOS): 200 µV maximum Outstanding offset voltage drift: 0.03 µV/°C typical High gain bandwidth product: 200 MHz

## GENERAL DESCRIPTION

The MAT12 is a dual, NPN-matched transistor pair that is specifically designed to meet the requirements of ultralow noise audio systems.

With its extremely low input base spreading resistance (rbb' is typically 28 Ω) and high current gain (hFE typically exceeds 600 at IC = 1 mA), the MAT12 can achieve outstanding signalto-noise ratios. The high current gain results in superior performance compared to systems incorporating commercially available monolithic amplifiers.

Excellent matching of the current gain (ΔhFE) to about 0.5% and low VOS of less than 10 µV typical make the MAT12 ideal for symmetrically balanced designs, which reduce high-order amplifier harmonic distortion.

Stability of the matching parameters is guaranteed by protection diodes across the base emitter junction. These diodes prevent

## Audio, Dual-Matched NPN Transistor

[MAT12](http://www.analog.com/MAT12?doc=MAT12.pdf)

<!-- image -->

degradation of beta and matching characteristics due to reverse biasing of the base emitter junction.

The MAT12 is also an ideal choice for accurate and reliable current biasing and mirroring circuits. Furthermore, because the accuracy of a current mirror degrades exponentially with mismatches of VBE between transistor pairs, the low VOS of the MAT12 does not need offset trimming in most circuit applications.

The MAT12 is a good replacement for the MAT02, and its performance and characteristics are guaranteed over the extended temperature range of -40°C to +85°C.

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Pin Configuration............................................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics............................................................. 3 |
| Absolute Maximum Ratings............................................................ 4 |

## REVISION HISTORY

## 1/14-Rev. 0 to Rev. A

Change to Gain Bandwidth Product Parameter  ........................... 3

## 7/10-Revision 0: Initial Version

| Thermal Resistance.......................................................................4 |
| - |
| ESD Caution...................................................................................4 |
| Typical Performance Characteristics ..............................................5 |
| Applications Information.................................................................8 |
| Fast Logarithmic Amplifier..........................................................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

VCB = 15 V , IO = 10 µA, TA = 25°C, unless otherwise specified.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| DC ANDACCHARACTERISTICS |  |  |  |  |  |  |
| Current Gain 1 | h FE | I C =1mA | 300 300 | 605 |  |  |
|  |  | -40°C ≤T A ≤ +85°C |  |  |  |  |
|  |  | I C = 10 µA | 200 | 550 |  |  |
|  |  | -40°C ≤T A ≤ +85°C | 200 |  |  |  |
| Current Gain Match 2 | ∆h FE | 10 µA ≤ I C ≤1mA |  | 0.5 | 5 | % |
| Noise Voltage Density 3 | e N | I C = 1 mA,V CB =0V |  |  |  |  |
|  |  | f O = 10 Hz |  | 1.6 | 2 | nV/√Hz |
|  |  | f O = 100 Hz |  | 0.9 | 1 | nV/√Hz |
|  |  | f O = 1 kHz |  | 0.85 | 1 | nV/√Hz |
|  |  | f O = 10 kHz |  | 0.85 | 1 | nV/√Hz |
| Low Frequency Noise (0.1 Hz to 10 Hz) | e N p-p | I C =1mA |  | 0.4 |  | µV p-p |
| Offset Voltage | V OS | V CB = 0 V, I C =1mA |  | 10 | 200 | µV |
|  |  | -40°C ≤T A ≤ +85°C |  |  | 220 | µV |
| Offset Voltage Change vs.V CB | ∆V OS /∆V CB | 0V≤V CB ≤V MAX 4 ,1 µA ≤ I C ≤1mA 5 |  | 10 | 50 | µV |
| Offset Voltage Change vs. I C | ∆V OS /∆I C | 1 µA ≤ I C ≤1mA 5 ,V CB = 0V |  | 5 | 70 | µV |
| Offset Voltage Drift | ∆V OS /∆T | -40°C ≤T A ≤ +85°C |  | 0.08 | 1 | µV/°C |
|  |  | -40°C ≤T A ≤ +85°C,V OS trimmed to 0V |  | 0.03 | 0.3 | µV/°C |
| Breakdown Voltage, Collector to Emitter | BV CEO |  | 40 |  |  | V |
| Gain Bandwidth Product | f T | I C = 10 mA,V CE = 10V |  | 200 |  | MHz |
| Collector-to-Base Leakage Current | I CBO | V CB =V MAX |  | 25 | 500 | pA |
|  |  | -40°C ≤T A ≤ +85°C |  | 3 |  | nA |
| Collector-to-Collector Leakage Current 6, 7 | I CC | V CC =V MAX |  | 35 | 500 | pA |
|  |  | -40°C ≤T A ≤ +85°C |  | 4 |  | nA |
| Collector-to-Emitter Leakage Current 6, 7 | I CES | V CE =V MAX ,V BE =0V |  | 35 | 500 | pA |
|  |  | -40°C ≤T A ≤ +85°C |  | 4 |  | nA |
| Input Bias Current | I B | I C = 10 µA |  |  | 50 | nA |
|  |  | -40°C ≤T A ≤ +85°C |  |  | 50 | nA |
| Input Offset Current | I OS | I C = 10 µA |  |  | 6.2 | nA |
|  |  | -40°C ≤T A ≤ +85°C |  |  | 13 | nA |
| Input Offset Current Drift 6 | ∆I OS /∆T | I C = 10 µA, -40°C ≤T A ≤ +85°C | 40 |  | 150 | pA/°C |
| Collector Saturation Voltage | V CE (SAT) | I C = 1 mA, I B = 100 µA |  | 0.05 | 0.2 | V |
| Output Capacitance | C OB | V CB = 15 V, I E = 0 µA |  | 23 |  | pF |
| Bulk Resistance 6 | R BE | 10 µA ≤ I C ≤10mA |  | 0.3 | 1.6 | Ω |
| Collector-to-Collector Capacitance | C CC | V CC = 0V |  | 35 |  | pF |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Breakdown Voltage of Collector-to-Base Voltage (BV CBO ) | 40V |
| Breakdown Voltage of Collector-to-Emitter Voltage (BV CEO ) | 40V |
| Breakdown Voltage of Collector-to-Collector Voltage (BV CC ) | 40V |
| Breakdown Voltage of Emitter-to-Emitter Voltage (BV EE ) | 40V |
| Collector Current (I C ) | 20mA |
| Emitter Current (I E ) | 20mA |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| Junction Temperature Range | -65°C to +150°C |
| Lead Temperature (Soldering, 60 sec) | 300°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| 6-Lead TO-78 | 150 | 45 | °C/W |

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

TA = 25°C, VCE = 5 V , unless otherwise specified.

<!-- image -->

Figure 2. Low Frequency Noise (0.1 Hz to 10 Hz), IC = 1 mA, Gain = 10,000,000

<!-- image -->

Figure 3. Noise Voltage Density vs. Frequency

Figure 4. Total Noise vs. Collector Current, f = 1 kHz

<!-- image -->

Figure 5. Current Gain vs. Collector Current (VCB = 0 V)

<!-- image -->

09044-006

Figure 6. Current Gain vs. Temperature (Excludes ICBO)

<!-- image -->

Figure 7. Base Emitter Voltage vs. Collector Current

<!-- image -->

<!-- image -->

Figure 8. Small Signal Input Resistance vs. Collector Current

Figure 9. Small Signal Output Conductance vs. Collector Current

<!-- image -->

Figure 10. Collector Current vs. Saturation Voltage

<!-- image -->

09044-010

<!-- image -->

Figure 11. Collector-to-Base Leakage Current vs. Temperature

Figure 12. Collector-to-Base Capacitance vs. Reverse Bias Voltage

<!-- image -->

Figure 13. Collector-to-Collector Capacitance vs. Collector-to-Substrate Voltage

<!-- image -->

## Data Sheet

<!-- image -->

Figure 14. Collector-to-Collector Leakage Current vs. Temperature

<!-- image -->

09044-014

Figure 15. Collector-to-Collector Capacitance vs. Reverse Bias Voltage

<!-- image -->

## APPLICATIONS INFORMATION

## FAST LOGARITHMIC AMPLIFIER

The circuit of Figure 16 is a modification of a standard logarithmic amplifier configuration. Running the MAT12 at 2.5 mA per side (full scale) allows for a fast response with a wide dynamic range. The circuit has a seven decade current range and a five decade voltage range, and it is capable of 2.5 µs settling time to 1% with a 1 V to 10 V step. The output follows the equation:

<!-- formula-not-decoded -->

Figure 16. Fast Logarithmic Amplifier

<!-- image -->

To compensate for the temperature dependence of the kT/q term, a resistor with a positive 0.35%/°C temperature coefficient is selected for R2. The output is inverted with respect to the input and is nominally -1 V/decade using the component values indicated.

09044-015

## LOG CONFORMANCE TESTING

The log conformance of the MAT12 is tested using the circuit shown in Figure 18. The circuit employs a dual transdiode logarithmic converter operating at a fixed ratio of collector currents that are swept over a 10:1 range. The output of each transdiode converter is the VBE of the transistor plus an error term, which is the product of the collector current and rBE, the bulk emitter resistance. The difference of the VBE is amplified at a gain of ×100 by the AMP02 instrumentation amplifier. The differential emitter base voltage (∆VBE) consists of a temperaturedependent dc level plus an ac error voltage, which is the deviation from true log conformity as the collector currents vary.

The output of the transdiode logarithmic converter comes from the following idealized intrinsic transistor equation (for silicon)

<!-- formula-not-decoded -->

where:

k is Boltzmann's constant (1.38062 × 10 -23 J/K). q is the unit electron charge (1.60219 × 10 -19 °C). T is the absolute temperature, K (= °C + 273.2). IS is the extrapolated current for VBE → 0 (VBE tending to zero). IC is the collector current.

An error term must be added to Equation 1 to allow for the bulk resistance (rBE) of the transistor. Error due to the op amp input current is limited by use of the AD8512 dual op amp. The resulting AMP02 input is:

<!-- formula-not-decoded -->

A ramp function that sweeps from 1 V to 10 V is converted by the op amps to a collector current ramp through each transistor.

Because IC1 is made equal to 10 IC2, and assuming TA = 25°C, Equation 2 becomes

<!-- formula-not-decoded -->

As viewed on an oscilloscope, the change in ∆VBE for a 10:1 change in IC is shown in Figure 17.

Figure 17. Emitter Base, Log Conformity

<!-- image -->

With the oscilloscope ac-coupled, the temperature dependent term becomes a dc offset and the trace represents the deviation from true log conformity. The bulk resistance can be calculated from the voltage deviation, ∆VO, and the change in collector current (9 mA):

<!-- formula-not-decoded -->

This procedure solves for rBE for Side A. Switching R1 and R2 provides the rBE for Side B. Differential rBE is found by making R1 = R2.

Figure 18. Log Conformance Circuit

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

022306-A

Figure 19. 6-Pin Metal Header Package [TO-78]

(H-06)

Dimensions shown in inches and (millimeters)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| MAT12AHZ | -40°C to +85°C | 6-Pin Metal Header Package [TO-78] | H-06 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

## Data Sheet

## NOTES

MAT12

NOTES

<!-- image -->

Data Sheet