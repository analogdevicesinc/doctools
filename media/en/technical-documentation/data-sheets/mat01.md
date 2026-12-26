<!-- lastmod 2016-04-22 -->
<!-- image -->

Data Sheet

## FEATURES

Low VOS (VBE match): 40 µV typical, 100 µV maximum Low TCVOS: 0.5 µV/°C maximum High hFE: 500 minimum Excellent hFE linearity from 10 nA to 10 mA Low noise voltage: 0.23 µV p-p from 0.1 Hz to 10 Hz High breakdown: 45 V min

## APPLICATIONS

Weigh scales Low noise, op amp, front end Current mirror and current sink/source Low noise instrumentation amplifiers Voltage controlled attenuators Log amplifiers

## GENERAL DESCRIPTION

The MAT01 is a monolithic dual NPN transistor. An exclusive silicon nitride triple passivation process provides excellent stability of critical parameters over both temperature and time. Matching characteristics include offset voltage of 40 µV , temperature drift of 0.15 µV/°C, and hFE matching of 0.7%.

## Matched Monolithic

## Dual Transistor

[MAT01](http://www.analog.com/mat01?doc=MAT01.pdf)

## PIN CONNECTION DIAGRAM

<!-- image -->

High hFE is provided over a six decade range of collector current, including an exceptional hFE of 590 at a collector current of only 10 nA. The high gain at low collector current makes the MAT01 ideal for use in low power, low level input stages.

## MAT01

| TABLE OF CONTENTS Features .............................................................................................. 1 | ESD Caution...................................................................................5 |
| - | - |
| Applications....................................................................................... 1 | Typical Performance Characteristics ..............................................6 |
| Pin Connection Diagram ................................................................ 1 | Test Circuits........................................................................................8 |
| General Description......................................................................... 1 | Applications Information.................................................................9 |
| Revision History ............................................................................... 2 | Typical Applications....................................................................... 10 |
| Specifications..................................................................................... 3 | Outline Dimensions....................................................................... 11 |
| Electrical Characteristics............................................................. 3 | Ordering Guide .......................................................................... 11 |
| Absolute Maximum Ratings............................................................ 5 |  |
| REVISION HISTORY 9/14-Rev. Cto Rev.D | 2/02-Rev. Ato Rev. B |
| Changes to Figure 4 and Figure 7................................................... 6 | Edits to Features.................................................................................1 |
| 4/13-Rev. B to Rev.C Updated Format..................................................................Universal | Deleted Wafer Test Limits ................................................................3 Deleted DICE Characteristics..........................................................3 |
| Added Applications Section, Deleted Figure 2, Renumbered Sequentially................................................................ 1 Deleted Table 3, Renumbered Sequentially................................... 4 Changes to Table 3............................................................................ 5 Changes to Typical Performance Characteristics Section........... 6 Updated Outline Dimensions....................................................... 11 Changes to Ordering Guide.......................................................... 11 | Edits to Table 5...................................................................................7 |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

VCB = 15 V, IC = 10 µA, TA = 25°C, unless otherwise noted.

## Table 1.

|  |  |  | MAT01AH | MAT01AH | MAT01AH | MAT01GH | MAT01GH | MAT01GH |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | TestConditions/Comments | Min | Typ | Max | Min | Typ | Min | Unit |
| VOLTAGE |  |  |  |  |  |  |  |  |  |
| Breakdown Voltage | BV CEO | I C = 100 µA | 45 |  |  | 45 |  |  | V |
| Offset Voltage | V OS |  |  | 0.04 | 0.1 |  | 0.10 | 0.5 | mV |
| Offset Voltage Stability |  |  |  |  |  |  |  |  |  |
| First Month 1 | V OS /Time |  |  | 2.0 |  |  | 2.0 |  | µV/Mo |
| LongTerm 2 |  |  |  | 0.2 |  |  | 0.2 |  | µV/Mo |
| CURRENT |  |  |  |  |  |  |  |  |  |
| Offset Current | I OS |  |  | 0.1 | 0.6 |  | 0.2 | 3.2 | nA |
| Bias Current | I B |  |  | 13 | 20 |  | 18 | 40 | nA |
| Current Gain | h FE | I C = 10 nA I = 10 µA |  | 590 770 |  |  | 430 560 |  |  |
|  |  | I C =10mA | 500 | 840 |  | 250 | 610 |  |  |
| Current Gain Match | ∆h FE | I C = 10 µA |  | 0.7 | 3.0 |  | 1.0 | 8.0 | % |
|  |  | 100 nA ≤ I C ≤10mA |  | 0.8 |  |  | 1.2 |  | % |
| NOISE |  |  |  |  |  |  |  |  |  |
| Low Frequency Noise Voltage | e n p-p | 0.1 Hz to 10 Hz 3 |  | 0.23 | 0.4 |  | 0.23 | 0.4 | µV p-p |
| Broadband Noise Voltage | e n rms | 1 Hz to 10 kHz |  | 0.60 |  |  | 0.60 |  | µV rms |
| Noise Voltage Density | e n | f O = 10 Hz 3 |  | 7.0 | 9.0 |  | 7.0 | 9.0 | nV/√Hz |
|  |  | f O = 100 Hz 3 |  | 6.1 | 7.6 |  | 6.1 | 7.6 | nV/√Hz |
|  |  | f O = 1000 Hz 3 |  | 6.0 | 7.5 |  | 6.0 | 7.5 | nV/√Hz |
| OFFSETVOLTAGE/CURRENT |  |  |  |  |  |  |  |  |  |
| Offset Voltage Change | ∆V OS /∆V CB | 0≤V CB ≤ 30V |  | 0.5 | 3.0 |  | 0.8 | 8.0 | µV/V |
| Offset Current Change | ∆I OS /∆V CB | 0≤V CB ≤ 30V |  | 2 | 15 |  | 3 | 70 | pA/V |
| LEAKAGE |  |  |  |  |  |  |  |  |  |
| Collector to Base Leakage Current | I CBO | V CB = 30V, I E = 0 4 |  | 15 | 50 |  | 25 | 200 | pA |
| Collector to Emitter Leakage Current | I CES | V CE = 30V,V BE = 0 4, 5 |  | 50 | 200 |  | 90 | 400 | pA |
| Collector to Collector Leakage Current | I CC | V CC = 30V 5 |  | 20 | 200 |  | 30 | 400 | pA |
| SATURATION |  |  |  |  |  |  |  |  |  |
| Collector Saturation Voltage | V CE(SAT) | I B = 0.1 mA, I C =1mA |  | 0.12 | 0.20 |  | 0.12 | 0.25 | V |
|  |  | I B = 1 mA, I C =10mA |  | 0.8 |  |  | 0.8 |  | V |
| GAIN BANDWIDTH PRODUCT | f T | V CE = 10V, I C =10mA |  | 450 |  |  | 450 |  | MHz |
| CAPACITANCE |  |  |  |  |  |  |  |  |  |
| Output Capacitance | C OB | V CB = 15V, I E = 0 |  | 2.8 |  |  | 2.8 |  | pF |
| Collector to Collector Capacitance | C CC | V CC = 0 |  | 8.5 |  |  | 8.5 |  | pF |

## MAT01

VCB = 15 V, IC = 10 µA, -55°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 2.

|  |  |  | MAT01AH | MAT01AH | MAT01AH | MAT01GH | MAT01GH | MAT01GH |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Min | Typ | Min | Unit |
| OFFSETVOLTAGE/CURRENT |  |  |  |  |  |  |  |  |  |
| Offset Voltage | V OS |  |  | 0.06 | 0.15 |  | 0.14 | 0.70 | mV |
| Average Offset Voltage Drift 1 | TCV OS |  |  | 0.15 | 0.50 |  | 0.35 | 1.8 | µV/°C |
| Offset Current | I OS |  |  | 0.9 | 8.0 |  | 1.5 | 15.0 | nA |
| Average Offset Current Drift 2 | TCI OS |  |  | 10 | 90 |  | 15 | 150 | pA/°C |
| BIAS CURRENT | Ι Β |  |  | 28 | 60 |  | 36 | 130 | nA |
| CURRENT GAIN | h FE |  | 167 | 400 |  | 77 | 300 |  |  |
| LEAKAGE CURRENT |  |  |  |  |  |  |  |  |  |
| Collector to Base Leakage Current | I CBO | T A = 125°C,V CB = 30V, I E = 0 3 |  | 15 | 80 |  | 25 | 200 | nA |
| Collector to Emitter Leakage Current | I CES | T A = 125°C,V CE = 30V,V BE = 0 1, 3 |  | 50 | 300 |  | 90 | 400 | nA |
| Collector to Collector Leakage Current | I CC | T A = 125°C,V CC = 30V 1 |  | 30 | 200 |  | 50 | 400 | nA |

## ABSOLUTE MAXIMUM RATINGS

## Table 3.

| Parameter 1 | Rating |
| - | - |
| Breakdown Voltage of |  |
| Collector to Base Voltage (BV CBO ) | 45V |
| Collector to Emitter Voltage (BV CEO ) | 45V |
| Collector to Collector Voltage (BV CC ) | 45V |
| Emitter to Emitter Voltage (BV EE ) | 45V |
| Emitter to Base Voltage (BV EBO ) 2 | 5V |
| Current |  |
| Collector (I C ) | 25mA |
| Emitter (I E ) | 25mA |
| Total Power Dissipation |  |
| Case Temperature ≤ 40°C 3 | 1.8W |
| Ambient Temperature ≤ 70°C 4 | 500mW |
| Temperature Range |  |
| Operating | -55°C to +125°C |
| Junction | -55°C to +150°C |
| Storage | -65°C to +150°C |
| Lead Temperature (Soldering, 60 sec) | 300°C |

- 1  Absolute maximum ratings apply to packaged devices.

2 Application of reverse bias voltages in excess of rating shown can result in degradation of hFE and hFE matching characteristics. Do not attempt to measure BVEBO greater than the 5 V rating.

3 Rating applies to applications using heat sinking to control case temperature. Derate linearity at 16.4 mW/°C for case temperatures above 40°C.

4 Rating applies to applications not using heat sinking; device in free air only. Derate linearity at 6.3 mW/°C for ambient temperatures above 70°C.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 2. Offset Voltage vs. Temperature

<!-- image -->

Figure 3. Current Gain vs. Collector Current

Figure 4. Noise Voltage Density vs. Frequency

<!-- image -->

Figure 5. Offset Voltage vs. Time

<!-- image -->

00282-006

Figure 6. Current Gain vs. Temperature

<!-- image -->

Figure 7. Noise Current Density vs. Frequency

<!-- image -->

<!-- image -->

Figure 8. Collector Current vs. Base to Emitter Voltage

Figure 9. Saturation Voltage vs. Collector Current

<!-- image -->

Figure 10. Unity-Gain Bandwidth vs. Collector Current

<!-- image -->

## TEST CIRCUITS

<!-- image -->

| TEST | S1 A | S1 B | UNITS |  |
| - | - | - | - | - |
| V OS | CLOSED | CLOSED | V OUT1 | 1V PER mV |
| I OS | OPEN | OPEN | V OUT2 - V OUT1 | 1V PER nA |

Figure 11. Matching Measurement Circuit

| TEST | S1 A | S1 B | S2 | S3** | READING |
| - | - | - | - | - | - |
| NOISE VOLTAGE DENSITY (PER TRANSISTOR) | CLOSED | CLOSED | CLOSED | A | V 01 /√2 |
| NOISE CURRENT DENSITY (PER TRANSISTOR) | OPEN | OPEN | CLOSED | A | V 01 /(√2 × 4MΩ) |
| LOW FREQUENCY NOISE (REFERRED TO INPUT) | CLOSED | CLOSED | OPEN | B | V 02 PEAK-TO-PEAK 25,000 |

<!-- image -->

**A AND B REFER TO THE THROW POSITION OF THE SWITCH

Figure 12. Noise Measurement Circuit

00282-012

00282-011

## APPLICATIONS INFORMATION

Application of reverse bias voltages to the emitter to base junctions in excess of ratings (5 V) may result in degradation of hFE and hFE matching characteristics. Check circuit designs to ensure that reverse bias voltages above 5 V cannot be applied during transient conditions, such as at circuit turn-on and turn-off.

Stray thermoelectric voltages generated by dissimilar metals at the contacts to the input terminals can prevent realization of the predicted drift performance. Maintain both input terminals at the same temperature, preferably close to the temperature of the device package.

## TYPICAL APPLICATIONS

<!-- image -->

TCVREF ≈ 100ppm/°C

RO ≈ 40Ω

## NOTES

1. R1 MAY BE ADJUSTED TO MINIMIZE TCV REF . INCREASING R1 CAUSES A POSITIVE CHANGE IN TCV REF.
2. hFE  OF Q1 IS REDUCED BY OPERATION OF BREAKDOWN MODE.

00282-013

Figure 13. Precision Reference

00282-014

Figure 14. Basic Digital Thermometer Readout in Degrees Kelvin (K)

<!-- image -->

Figure 15. Digital Thermometer with Readout in °C

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

CONTROLLING DIMENSIONSARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 16. 6-Pin Metal Header Package [TO-78] (H-06)

Dimensions shown in inches and (millimeters)

| Model 1 | V OS Maximum(T A = 25°C) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - |
| MAT01AH | 0.1mV | -55°C to +125°C | 6-Pin Metal Header Package [TO-78] | H-06 |
| MAT01AHZ | 0.1mV | -55°C to +125°C | 6-Pin Metal Header Package [TO-78] | H-06 |
| MAT01GH | 0.5mV | -55°C to +125°C | 6-Pin Metal Header Package [TO-78] | H-06 |
| MAT01GHZ | 0.5mV | -55°C to +125°C | 6-Pin Metal Header Package [TO-78] | H-06 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

022306-A

<!-- image -->

MAT01

NOTES

<!-- image -->

Data Sheet