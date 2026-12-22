<!-- lastmod 2020-03-04 -->
<!-- image -->

## Enhanced Product

## FEATURES

Temperature coefficient: 5 ppm/°C maximum

High output current: 30 mA

Low supply current: 50 µA maximum

Initial accuracy: 2.050 V maximum

Sleep mode: 15 µA maximum

Low dropout voltage

Load regulation: 4 ppm/mA typical at TA = 25°C

Line regulation: 2 ppm/V typical at TA = 25°C

Short-circuit protection

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard)

Military temperature range: -55°C to +125°C Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Product change notification Qualification data available on request

## APPLICATIONS

Portable instruments ADCs and DACs Smart sensors Solar powered applications Loop current powered instruments

## GENERAL DESCRIPTION

The REF191-EP precision band gap voltage reference uses a proprietary temperature drift curvature correction circuit and laser trimming of highly stable, thin film resistors to achieve a very low temperature coefficient and high initial accuracy.

The REF191-EP is a micropower, low dropout voltage device, providing stable output voltage from supplies with low headroom and consuming less than 50 µA of supply current. In sleep mode, which is enabled by applying a low transistor to transistor logic (TTL) or complementary metal-oxide semiconductor (CMOS) level to the SLEEP pin, the output is turned off and supply current is further reduced to less than 15 µA.

The REF191-EP reference is specified over the full military temperature range (-55°C to +125°C).

## Precision Micropower,

## Low Dropout Voltage Reference

[REF191-EP](https://www.analog.com/ref191?doc=ref191-ep.pdf)

## PIN CONFIGURATION DIAGRAM

17250-001

<!-- image -->

The REF191-EP is available in an 8-lead SOIC package.

Pin 1 and Pin 5 (TP) are reserved for in package Zener zaps. To achieve the highest level of accuracy at the output, the Zener zapping technique is used to trim the output voltage. Because each unit may require a different amount of adjustment, the resistance value at the test pins varies widely from pin to pin and from device to device. Leave Pin 1 and Pin 5 unconnected.

Additional application and technical information can be found in the REF19x Series data sheet.

## [REF191-EP](https://www.analog.com/ref191?doc=ref191-ep.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Pin Configuration Diagram ............................................................ 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |

## REVISION HISTORY

2/2020-Revision 0: Initial Version

## Enhanced Product

| Absolute Maximum Ratings ............................................................4 |
| - |
| Thermal Resistance.......................................................................4 |
| ESD Caution...................................................................................4 |
| Typical Performance Characteristics ..............................................5 |
| Outline Dimensions..........................................................................6 |
| Ordering Guide .............................................................................6 |

## SPECIFICATIONS

At VS = 3.3 V, TA = 25°C, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INITIAL ACCURACY 1 | V O | Output current (I OUT )=0mA | 2.046 | 2.048 | 2.050 | V |
| REGULATION 2 |  |  |  |  |  |  |
| Line | ∆V O /∆V IN ∆V O /∆V LOAD | 3.0 V ≤ V S ≤ 15 V, I OUT =0mA |  | 2 4 | 4 11 | ppm/V ppm/mA |
| Load | V S - V O | V S = 5.0V,0mA≤I OUT ≤30mA |  |  |  | V V |
| DROPOUT VOLTAGE |  | V S = 3.0 V, load current (I LOAD )=2mA V S = 3.3 V, I LOAD =10mA V S = 3.6 V, I LOAD =30mA |  |  | 0.95 1.25 1.55 | V |
| LONG-TERM STABILITY 3 | DV O | 1000 hours at 125°C |  | 1.2 |  | mV |
| NOISE VOLTAGE | e N | 0.1 Hz to 10 Hz |  | 20 |  | µV p-p |

At VS = 3.3 V, -40°C ≤ TA ≤ +125°C, unless otherwise noted.

Table 2.

| Parameter | Symbol | Test Conditions/Comments | Min | Max | Unit |
| - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O | I OUT =0mA |  | 5 | ppm/°C |
| REGULATION 3 |  |  |  |  |  |
| Line | ∆V O /∆V IN | 3.0 V ≤ V S ≤ 15 V, I OUT =0mA |  | 10 | ppm/V |
| Load | ∆V O /∆V LOAD | V S = 5.0V,0mA≤I OUT ≤20mA |  | 15 | ppm/mA |
| DROPOUT VOLTAGE | V S - V O | V S = 3.0 V, I LOAD =2mA |  | 0.95 | V |
|  |  | V S = 3.3 V, I LOAD =10mA |  | 1.25 | V |
|  |  | V S = 3.6 V, I LOAD =20mA |  | 1.55 | V |
| SLEEP PIN |  |  |  |  |  |
| Logic High Input Voltage | V H |  | 2.4 |  | V |
| Logic High Input Current | I H |  |  | -8 | µA |
| Logic Low Input Voltage | V L |  |  | 0.8 | V |
| Logic Low Input Current | I L |  |  | -8 | µA |
| SUPPLY CURRENT |  | No load |  | 50 | µA |
| Sleep Mode |  | No load |  | 15 | µA |

TCVO = ( VMAX -VMIN )/ VO ( TMAX -TMIN )

3 Line and load regulation specifications include the effect of self heating.

At VS = 3.3 V, -55°C ≤ TA ≤ +125°C, unless otherwise noted.

## Table 3.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| TEMPERATURE COEFFICIENT 1, 2 | TCV O | I OUT =0mA |  | 2 |  | ppm/°C |
| REGULATION 3 |  |  |  |  |  |  |
| Line | ∆V O /∆V IN | 3.0 V ≤ V S ≤ 15 V, I OUT =0mA |  | 10 |  | ppm/V |
| Load | ∆V O /∆V LOAD | V S = 5.0V,0mA≤I OUT ≤ 25 mA, T A = -55°C |  | 10 | 15 | ppm/mA |
|  |  | V S = 5.0V,0mA≤I OUT ≤ 20 mA, T A = 125°C |  | 10 | 15 | ppm/mA |
| DROPOUT VOLTAGE | V S - V O | V S = 3.3 V, I LOAD =10mA |  |  | 1.25 | V |
|  |  | V S = 3.6 V, I LOAD =20mA |  |  | 1.55 | V |

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| Supply Voltage | -0.3V to +18V |
| Output toGND | -0.3V toV S + 0.3V |
| Output to GNDShort-Circuit Duration | Indefinite |
| Temperature Ranges |  |
| Storage | -65°C to +150°C |
| Operating | -55°C to +125°C |
| Junction | -65°C to +150°C |
| LeadTemperature (Soldering 60sec) | 260°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection junction to ambient thermal resistance measured in a one cubic foot sealed enclosure. θJC is the junction to case thermal resistance.

## Table 5. Thermal Resistance

| PackageType 1 | θ JA | θ JC | Unit |
| - | - | - | - |
| R-8 | 158 | 43 | °C/W |

## ESD CAUTION

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 2. Output Voltage vs. Temperature

Figure 3. Supply Current vs. Temperature

<!-- image -->

Figure 4. SLEEP Pin Current vs. Temperature

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AA

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 5. 8-Lead Standard Small Outline Package [SOIC\_N] Narrow Body S-Suffix (R-8)

Dimensions shown in millimeters and (inches)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| REF191TRZ-EP | -55°C to +125°C | 8-Lead Standard Small Outline Package [SOIC_N] | R-8 |
| REF191TRZ-EP-RL | -55°C to +125°C | 8-Lead Standard Small Outline Package [SOIC_N] | R-8 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

<!-- image -->

012407-A