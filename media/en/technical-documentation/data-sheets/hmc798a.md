<!-- lastmod 2018-06-15 -->
<!-- image -->

Data Sheet

## FEATURES

Single positive supply: 5 V at 97 mA Conversion loss: 10 dB typical at 24 GHz to 30 GHz, 10.5 dB typical at 30 GHz to 34 GHz (upconverter) Input IP3: 17.5 dBm typical at 24 GHz to 30 GHz, 20 dBm typical at 30 GHz to 34 GHz (upconverter) 2 × LO to RF isolation: 36 dB typical at 30 GHz to 34 GHz Wide IF bandwidth: dc to 4 GHz LO drive level: 4 dBm input Subharmonically pumped 2 × LO RoHS compliant, 24-terminal, 3.90 mm × 3.90 mm, ceramic

LCC package

## APPLICATIONS

Microwave and very small aperture terminal (VSAT) radios Test equipment Point to point radios Satellite communications (SATCOM) Military electronic warfare (EW), electronic countermeasure

(ECM), and command, control, communications and intelligence (C3I)

## GENERAL DESCRIPTION

The HMC798ALC4 is a 24 GHz to 34 GHz subharmonically pumped (×2) MMIC mixer with an integrated LO amplifier housed in a leadless, RoHS compliant LCC package. The HMC798ALC4 can be used as an upconverter or downconverter between 24 GHz and 34 GHz.

The 2 × LO to radio frequency (RF) isolation is typically 30 dB in a 24 GHz to 30 GHz frequency range and 36 dB in a 30 GHz

## 24 GHz to 34 GHz, GaAs, MMIC, Subharmonic SMT Mixer

[HMC798ALC4](http://analog.com/HMC798ALC4?doc=HMC798A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

to 34 GHz frequency range, eliminating the need for additional filtering. The LO amplifier is single bias at a 5 V dc with a typical 4 dBm LO drive level requirement The HMC798ALC4 eliminates the need for wire bonding, allowing use of surfacemount technology (SMT) manufacturing techniques.

## [HMC798ALC4](http://analog.com/HMC798ALC4?doc=HMC798A.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Thermal Resistance ...................................................................... 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Interface Schematics..................................................................... 5 |
| Typical Performance Characteristics ............................................. 6 |
| Upconverter Performance........................................................... 6 |

## REVISION HISTORY

6/2018-Revision 0: Initial Version

| Downconverter Performance ................................................... | 10 |
| - | - |
| Isolation and Return Loss ......................................................... | 18 |
| IF Bandwidth-Downconverter, Upper Sideband................. | 20 |
| IF Bandwidth-Downconverter, Lower Sideband................. | 21 |
| Spurious and Harmonics Performance................................... | 22 |
| Theory of Operation ...................................................................... | 23 |
| Applications Information.............................................................. | 24 |
| Typical Application Circuit....................................................... | 24 |
| Evaluation PCB Information .................................................... | 24 |
| Soldering Information and Recommended Land Pattern.... | 24 |
| Outline Dimensions....................................................................... | 26 |
| Ordering Guide .......................................................................... | 26 |

## SPECIFICATIONS

VCC = 5 V , TA = 25°C, upconverter (IFIN) = 1 GHz at -10 dBm, LO = 4 dBm, upper side band. All measurements performed as an upconverter, unless otherwise noted, on the evaluation printed circuit board (PCB).

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |  |  |
| RF |  |  | 24 |  | 34 | GHz |
| LO Input |  |  | 12 |  | 18 | GHz |
| IF |  |  | DC |  | 4 | GHz |
| SUPPLY CURRENT | I CC |  |  | 97 | 125 | mA |
| SUPPLY VOLTAGE |  |  | 4.75 | 5 | 5.25 | V |
|  | V CC |  |  |  | 6 |  |
| LO DRIVE LEVELS |  |  | 0 | 4 |  | dBm |
| 24 GHz to 30 GHz PERFORMANCE |  |  |  |  |  |  |
| Upconverter | IF IN |  |  |  |  |  |
| Conversion Loss |  |  |  | 10 |  | dB |
|  |  |  |  |  | 12.5 |  |
| Input Third-Order Intercept | IP3 |  | 12.5 | 17.5 |  | dBm |
| Input 1 dB Compression Point | P1dB |  |  | 6 |  | dBm |
| Downconverter | IF |  |  |  |  |  |
| Conversion Loss |  |  |  | 11 |  | dB |
| Input Third-Order Intercept | IP3 |  |  | 23 |  | dBm |
| Input Second-Order Intercept | IP2 |  |  | 50 |  | dBm |
| Input 1 dB Compression Point | P1dB |  |  | 14 |  | dBm |
| Isolation |  |  |  |  |  |  |
| RF to IF |  |  |  | 30 |  | dB |
| 2 × LO to RF |  |  | 22 | 31 |  | dB |
| 2 × LO to IF |  |  |  | 26.5 |  | dB |
| 30 GHz to 34 GHz PERFORMANCE |  |  |  |  |  |  |
| Upconverter | IF IN |  |  |  |  |  |
| Conversion Loss |  |  |  | 10.5 | 13.5 | dB |
| Input Third-Order Intercept | IP3 |  | 15 | 20 |  | dBm |
| Input 1 dB Compression Point | P1dB |  |  | 9 |  | dBm |
| Downconverter | IF |  |  |  |  |  |
| Conversion Loss |  |  |  | 10.5 |  | dB |
| Input Third-Order Intercept | IP3 |  |  | 25 |  | dBm |
| Input Second-Order Intercept | IP2 |  |  | 43 |  | dBm |
| Input 1 dB Compression Point | P1dB |  |  | 15 |  | dBm |
| Isolation |  |  |  |  |  |  |
| RF to IF |  |  |  | 32 |  | dB |
| 2 × LO to RF |  |  | 25 | 36 |  | dB |
| 2 × LO to IF |  |  |  | 27 |  | dB |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| RF Input Power | 13 dBm |
| LO Input Power | 10 dBm |
| IF Input Power | 13 dBm |
| IF Source or Sink Current | 3mA |
| V CC Supply Voltage | 5.5V |
| Peak Reflow Temperature | 260°C |
| Maximum Junction Temperature (T J ) | 175°C |
| Lifetime at Maximum (T J ) | 1 × 10 6 hrs |
| Moisture Sensitivity Level (MSL) 1 | MSL3 |
| Continuous Power Dissipation, P DISS (T A = 85°C, Derate 8.33 mW/°C Above 85°C) | 750mW |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Lead Temperature Range | -65°C to +150°C |
| Electrostatic Discharge (ESD) Sensitivity |  |
| Human Body Model (HBM) | 250V |
| Field Induced Charged Device Model (FICDM) | 250V |

1  Based on IPC/JEDEC J-STD-20 MSL classifications.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection junction to ambient thermal resistance measured in a one cubic foot sealed enclosure. θJC is the junction to case thermal resistance.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| E-24-1 1 | 120 | 119 | °C/W |

1  See JEDEC Standard JESD51-2 for additional information on optimizing the thermal impedance (PCB with 3 × 3 vias).

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

1. NOT INTERNALLY CONNECTED. THESE PINS CAN BE CONNECTED TO RF AND DC GROUND. PERFORMANCE IS NOT AFFECTED.

## NOTES

2. EXPOSED PAD. THE EXPOSED PAD MUST BE CONNECTED TO RF AND DC GROUND.

Figure 2. Pin Configuration

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 4, 6, 7, 9, 12, 13, 14, 16, 18, 19, 24 | GND | Ground. These pins and package bottom must be connected to RF and dc ground. |
| 2, 3, 10, 17, 20, 21, 22, 23 | NIC | Not Internally Connected. These pins can be connected to RF and dc ground. Performance is not affected. |
| 5 | IF | Intermediate Frequency Port. This pin is dc-coupled. For applications not requiring operation to dc, dc block this port externally using a series capacitor of a value chosen to pass the necessary IF frequency range. For operation to dc, this pin must not source or sink more than 3 mAof current or die malfunction and possible die failure may result. |
| 8 | RF | Radio Frequency Port. This pin is dc-coupled and matched to 50 Ω. |
| 11 | V CC | Power Supply for the LO Amplifier. |
| 15 | LO | Local Oscillator Port. This pin is ac-coupled and matched to 50 Ω. |
| 25 | EPAD | Exposed Pad. The exposed pad must be connected to RF and dc ground. |

## INTERFACE SCHEMATICS

<!-- image -->

<!-- image -->

16785-002

<!-- image -->

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## UPCONVERTER PERFORMANCE

## IFIN = 1 GHz, Upper Sideband

<!-- image -->

Figure 7. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 8. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 9. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 10. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

Figure 11. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 12. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IFIN = 1 GHz, Lower Sideband

<!-- image -->

Figure 13. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 14. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 15. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 16. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

Figure 17. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 18. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IFIN = 3.75 GHz, Upper Sideband

<!-- image -->

Figure 19. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 20. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 21. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 22. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

Figure 23. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 24. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IFIN = 3.75 GHz, Lower Sideband

<!-- image -->

Figure 25. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 26. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 27. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 28. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

Figure 29. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 30. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## DOWNCONVERTER PERFORMANCE

## IF = 1 GHz, Upper Sideband (Low-Side LO)

<!-- image -->

Figure 31. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 32. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 33. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 34. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## Downconverter IP2 and P1dB, Upper Sideband (Low-Side LO)

16785-135

<!-- image -->

Figure 35. Input IP2 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 36. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 37. Input IP2 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

16785-036

Figure 38. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IF = 1 GHz, Lower Sideband (High-Side LO)

<!-- image -->

Figure 39. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 40. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 41. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 42. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## Downconverter IP2 and P1dB, Lower Sideband (High-Side LO)

<!-- image -->

16785-143

Figure 43. Input IP2 vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 44. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 45. Input IP2 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

16785-042

Figure 46. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IF = 3.75 GHz, Upper Sideband (Low-Side LO)

<!-- image -->

Figure 47. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 48. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 49. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 50. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## Downconverter IP2 and P1dB, Upper Sideband (Low-Side LO)

<!-- image -->

Figure 51. Input IP2 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 52. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 53. Input IP2 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

16785-048

Figure 54. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IF = 3.75 GHz, Lower Sideband (High-Side LO)

<!-- image -->

Figure 55. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 56. Input IP3 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 57. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 58. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## Downconverter IP2 and P1dB, Lower Sideband (High-Side LO)

16785-159

<!-- image -->

Figure 59. Input IP2 vs. RF Frequency at Various Temperatures, LO = 4 dBm

Figure 60. Input P1dB vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 61. Input IP2 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

16785-054

Figure 62. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## ISOLATION AND RETURN LOSS

Upconverter performance at IFIN = 1 GHz, upper sideband.

<!-- image -->

Figure 63. 2 × LO to RF Isolation vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 64. 2 × LO to IF Isolation vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 65. RF to IF Isolation vs. RF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 66. 2 × LO to RF Isolation vs. RF Frequency at Various LO Power Levels, TA = 25°C

Figure 67. 2 × LO to IF Isolation vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 68. RF to IF Isolation vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 69. LO Return Loss vs. LO Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 70. RF Return Loss vs. RF Frequency at Various Temperatures, LO = 14 GHz at 4 dBm

<!-- image -->

16785-063

Figure 71. IF Return Loss vs. IF Frequency at Various Temperatures, LO = 14 GHz at 4 dBm

<!-- image -->

## IF BANDWIDTH-DOWNCONVERTER, UPPER SIDEBAND

LO frequency = 8 GHz.

<!-- image -->

Figure 72. Conversion Gain vs. IF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

Figure 73. Input IP3 vs. IF Frequency at Various Temperatures, LO = 4 dBm

Figure 74. Conversion Gain vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 75. Input IP3 vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IF BANDWIDTH-DOWNCONVERTER, LOWER SIDEBAND

LO frequency = 13 GHz.

<!-- image -->

Figure 76. Conversion Gain vs. IF Frequency at Various Temperatures, LO = 4 dBm

Figure 77. Input IP3 vs. IF Frequency at Various Temperatures, LO = 4 dBm

<!-- image -->

<!-- image -->

Figure 78. Conversion Gain vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

16785-071

Figure 79. Input IP3 vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## SPURIOUS AND HARMONICS PERFORMANCE

## M × N Spurious Outputs

## Downconversion, Upper Sideband

Spur values are (M × RF) - (N × LO). RF = 10.1 GHz, LO = 10 GHz, RF power = -10 dBm, and LO power = 13 dBm. Mixer spurious products are measured in dBc from the IF output power level. N/A means not applicable.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×RF | 0 | 0 | 25 | 3 | N/A | N/A |
| M×RF | 1 | 18 | 28 | 0 | 25 | 47 |
| M×RF | 2 | N/A | N/A | 63 | 75 | 71 |
| M×RF | 3 | N/A | N/A | N/A | N/A | 72 |
| M×RF | 4 | N/A | N/A | N/A | N/A | N/A |

## Downconversion, Lower Sideband

Spur values are (M × RF) - (N × LO). RF = 14 GHz, LO = 14.1 GHz, RF power = -10 dBm, and LO power = 13 dBm. Mixer spurious products are measured in dBc from the IF output power level. N/A means not applicable.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×RF | 0 | 0 | 18 | 0 | N/A | N/A |
| M×RF | 1 | 22 | 33 | 0 | 30 | 48 |
| M×RF | 2 | N/A | N/A | 58 | 75 | 62 |
| M×RF | 3 | N/A | N/A | N/A | N/A | 70 |
| M×RF | 4 | N/A | N/A | N/A | N/A | N/A |

## Upconversion, Upper Sideband

Spur values are (M × IFIN) + (N × LO). IFIN = 0.1 GHz, LO = 10 GHz, RF power = -10 dBm, and LO power = 13 dBm. Mixer spurious products are measured in dBc from the RF output power level. N/A means not applicable.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×IF IN | -5 | 75 | 77 | 74 | 70 | N/A |
| M×IF IN | -4 | 80 | 79 | 73 | 70 | N/A |
| M×IF IN | -3 | 83 | 77 | 63 | 71 | N/A |
| M×IF IN | -2 | 85 | 78 | 44 | 74 | N/A |
| M×IF IN | -1 | 49 | 39 | 3 | 53 | N/A |
| M×IF IN | 0 | 0 | 12 | 14 | 0 | N/A |
| M×IF IN | +1 | 50 | 36 | 0 | 53 | N/A |
| M×IF IN | +2 | 83 | 73 | 44 | 73 | N/A |
| M×IF IN | +3 | 81 | 77 | 68 | 71 | N/A |
| M×IF IN | +4 | 77 | 78 | 73 | 70 | N/A |
| M×IF IN | +5 | 78 | 77 | 72 | 69 | N/A |

## Upconversion, Lower Sideband

Spur values are (M × IFIN) + (N × LO). IFIN = 0.1 GHz, LO = 14.1 GHz, RF power = -10 dBm, and LO power = 13 dBm. Mixer spurious products are measured in dBc from the RF output power level. N/A means not applicable.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×IF IN | -5 | 76 | 76 | 68 | N/A | N/A |
| M×IF IN | -4 | 76 | 77 | 72 | N/A | N/A |
| M×IF IN | -3 | 80 | 77 | 69 | N/A | N/A |
| M×IF IN | -2 | 82 | 75 | 40 | N/A | N/A |
| M×IF IN | -1 | 53 | 45 | 0 | N/A | N/A |
| M×IF IN | 0 | 0 | 24 | 8 | N/A | N/A |
| M×IF IN | +1 | 53 | 41 | 0 | N/A | N/A |
| M×IF IN | +2 | 82 | 73 | 44 | N/A | N/A |
| M×IF IN | +3 | 79 | 74 | 63 | N/A | N/A |
| M×IF IN | +4 | 79 | 73 | 65 | N/A | N/A |
| M×IF IN | +5 | 75 | 73 | 68 | N/A | N/A |

## THEORY OF OPERATION

The HMC798ALC4 is a subharmonically pumped (×2) MMIC mixer with an integrated LO amplifier that can be used as an upconverter or a downconverter from 24 GHz to 34 GHz. The LO amplifier is single bias at a 5 V dc with a typical 4 dBm LO drive level.

When used as a downconverter, the HMC798ALC4 downconverts radio frequencies between 24 GHz and 34 GHz to intermediate frequencies between dc and 4 GHz.

When used as an upconverter, the mixer up converts IF between dc and 4 GHz to RF between 24 GHz and 34 GHz.

## APPLICATIONS INFORMATION

## TYPICAL APPLICATION CIRCUIT

Figure 80 shows the typical application circuit for the HMC798ALC4. The integrated LO amplifier is single bias at 5 V with a typical 4 dBm input. Place capacitors as close as possible to the pin to decouple the power supply. The LO and RF pins are internally ac-coupled. The IF pin is internally dc-coupled. When IF operation to dc is not required, use of an external series capacitor is recommended, of a value chosen to pass the necessary IF frequency range. When IF operation to dc is required, do not exceed the IF source or sink current rating specified in the Absolute Maximum Ratings section.

Figure 80. Typical Application Circuit

<!-- image -->

## EVALUATION PCB INFORMATION

Use RF circuit design techniques for the circuit board used in the application. Ensure that signal lines have 50 Ω impedance, and connect the package ground leads and the exposed pad directly to the ground plane (see Figure 81). Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 81 is available from Analog Devices, Inc., upon request.

Table 5. List of Materials for Evaluation PCB EV1HMC798ALC4

| Item | Description |
| - | - |
| J1 | Johnson Surface-Mount Type A (SMA) connector |
| J2, J3 | SRI 2.92 mmconnector |
| U1 | HMC798ALC4 |
| PCB 1 | 126598-1 evaluation board |
| C1 | C0G, 0402, 100 pF capacitor |
| C2 | X7R, 0603, 10000 pF capacitor |
| C3 | SMD, 3216, 4.7 µF capacitor |

- 1  126598-1 is the raw bare PCB identifier. Reference EV1HMC798ALC4 when ordering the complete evaluation PCB.

## SOLDERING INFORMATION AND RECOMMENDED LAND PATTERN

Figure 81 shows the recommended land pattern for the HMC798ALC4. The HMC798ALC4 is contained in a 3.90 mm × 3.90 mm, 24-terminal, ceramic LCC package with an exposed ground pad (EPAD). This exposed pad is internally connected to the ground of the chip. To minimize thermal impedance and ensure electrical performance, solder the exposed pad to the low impedance ground plane on the PCB. It is recommended that the ground planes on all layers under the exposed pad be stitched together with vias to further reduce thermal impedance. The land pattern on the HMC798ALC4 evaluation board provides a simulated thermal resistance (θJC) of 119°C/W .

Figure 81. Evaluation Board Land Pattern for the HMC798ALC4 Package

<!-- image -->

Figure 82. Evaluation PCB Top Layer

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

<!-- image -->

Figure 83. 24-Terminal Ceramic Leadless Chip Carrier [LCC] (E-24-1)

<!-- image -->

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | MSLRating 2 | Package Description | Package Option |
| - | - | - | - | - |
| HMC798ALC4 | -40°C to +85°C | MSL3 | 24-Terminal Ceramic Leadless Chip Carrier [LCC] | E-24-1 |
| HMC798ALC4TR | -40°C to +85°C | MSL3 | 24-Terminal Ceramic Leadless Chip Carrier [LCC] | E-24-1 |
| HMC798ALC4TR-R5 | -40°C to +85°C | MSL3 | 24-Terminal Ceramic Leadless Chip Carrier [LCC] | E-24-1 |
| EV1HMC798ALC4 |  |  | Evaluation PCB Assembly |  |

<!-- image -->

PKG-004840

02-27-2017-B