<!-- lastmod 2017-10-06 -->
<!-- image -->

Data Sheet

## FEATURES

Conversion loss: 9 dB typical LO to RF isolation: 40 dB typical LO to IF isolation: 35 dB typical RF to IF isolation: 22 dB typical Input IP3: 18 dBm typical Input P1dB: 11 dBm typical Input IP2: 55 dBm typical Passive double balanced topology 8-lead, 3 mm × 3 mm, MINI\_SO\_EP

## APPLICATIONS

Microwave radios

High performance radio local area network (HiperLAN) and unlicensed national information infrastructure (U-NII) Industrial, scientific, and medical (ISM)

## GENERAL DESCRIPTION

The HMC219B is an ultraminiature, general-purpose, double balanced mixer in an 8-lead plastic surface mini small outline package with exposed pad (MINI\_SO\_EP). This passive monolithic microwave integrated circuit (MMIC) mixer is fabricated in a gallium arsenide (GaAs) metal semiconductor field effect transistor (MESFET) process and requires no external components or matching circuitry. The device can be used as an upconverter, downconverter, biphase demodulator, or phase comparator from 2.5 GHz to 7.0 GHz.

## 2.5 GHz to 7.0 GHz GaAs, MMIC Fundamental Mixer

[HMC219B](http://www.analog.com/HMC219B?doc=HMC219B.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The HMC219B provides excellent local oscillator (LO) to radio frequency (RF) isolation and LO to intermediate frequency (IF) isolation due to optimized balun structures. The RoHS compliant HMC219B eliminates the need for wire bonding and is compatible with high volume surface-mount manufacturing techniques. The consistent MMIC performance improves system operation and assures regulatory compliance with HiperLAN, U-NII, and ISM.

## HMC219B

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
| REVISION HISTORY |
| Changes to Figure 16........................................................................ 7 |
| Changes to M×NSpurious Outputs, IF = 100 MHz Section and M×NSpurious Outputs, IF = 1000 MHzSection ............ 24 |

1/2017-Revision 0: Initial Version

| Typical Performance Characteristics ..............................................6 |
| - |
| Downconverter Performance ......................................................6 |
| Upconverter Performance......................................................... 18 |
| Spurious and Harmonics Performance................................... 24 |
| Theory of Operation ...................................................................... 25 |
| Applications Information.............................................................. 26 |
| Typical Application Circuit....................................................... 26 |
| Evaluation PCB Information .................................................... 26 |
| Outline Dimensions....................................................................... 27 |
| Ordering Guide .......................................................................... 27 |

## SPECIFICATIONS

TA = 25°C, IF = 100 MHz, LO power = 13 dBm, and all measurements performed as downconverter with lower sideband selected, unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |
| RF | 2.5 |  | 7.0 | GHz |
| LO | 2.5 |  | 7.0 | GHz |
| IF | DC |  | 3 | GHz |
| LO DRIVE LEVEL | 13 | 13 | 13 | dBm |
| PERFORMANCE |  |  |  |  |
| Conversion Loss |  | 9 | 11 | dB |
| Single-Sideband (SSB) Noise Figure |  | 8 |  | dB |
| Input Third-Order Intercept (IP3) | 15 | 18 |  | dBm |
| Input Second-Order Intercept (IP2) |  | 55 |  | dBm |
| LO to RF Isolation | 34 | 40 |  | dB |
| LO to IF Isolation | 29 | 35 |  | dB |
| RF to IF Isolation |  | 22 |  | dB |
| Input 1 dB Compression Point (P1dB) |  | 11 |  | dBm |
| RF Return Loss |  | 10 |  | dB |
| LO Return Loss |  | 25 |  | dB |
| IF Return Loss |  | 12 |  | dB |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| RF Input Power | 25dBm |
| LO Input Power | 27dBm |
| IF Input Power | 25dBm |
| IF Source and Sink Current | 6mA |
| Continuous Power Dissipation, P DISS (T A = 85°C, Derate 10.81mW/°CAbove85°C) | 972mW |
| Maximum Junction Temperature | 175°C |
| MaximumPeak ReflowTemperature (MSL1) 1 | 260°C |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +125°C |
| Electrostatic Discharge (ESD) Sensitivity HumanBody Model (HBM) | 1500V (Class 1C) |
| Field Induced Charged Device Model (FICDM) | 750V (Class C4) |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| RM-8 | 194.9 | 92.5 | °C/W |

1  See JEDEC standard JESD51-2 for additional information on optimizing the thermal impedance (PCB with 3 × 3 vias).

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 3, 6, 8 | GND | Ground. Connect the package bottom to RF/dc ground. See Figure 3 for the GNDinterface schematic. |
| 2 | LO | Local Oscillator. This pin is dc-coupled and matched to 50 Ω. See Figure 4 for the LO interface schematic. |
| 4 | NIC | Not Internally Connected. Leave this pin floating. |
| 5 | IF | Intermediate Frequency. This pin is dc-coupled. For applications not requiring operation to dc, externally block this pin using a series capacitor with a value chosen to pass the necessary IF frequency range. For operation to dc, this pin mustnotsource or sink morethan 6mAofcurrentor device nonfunction andpossible device failure results. See Figure 5 for the IF interface schematic. |
| 7 | RF | Radio Frequency. This pin is dc-coupled and matched to 50 Ω. See Figure 6 for the RF interface schematic. |

## INTERFACE SCHEMATICS

15452-003

<!-- image -->

Figure 3. GND Interface Schematic

<!-- image -->

15452-004

Figure 4. LO Interface Schematic

<!-- image -->

Figure 5. IF Interface Schematic

Figure 6. RF Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## DOWNCONVERTER PERFORMANCE

Data taken as downconverter, lower sideband, TA = 25°C, IF = 100 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 7. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 8. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 9. Conversion Gain and IF Return Loss vs. IF Frequency

Figure 10. Isolation vs. RF Frequency

<!-- image -->

Figure 11. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

15452-012

Figure 12. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Figure 13. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 14. Input IP2 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 15. RF Return Loss vs. RF Frequency at Various Temperatures, LO Frequency = 4.6 GHz, LO Power = 13 dBm

<!-- image -->

Figure 16. Noise Figure vs. RF Frequency at Various Temperatures

Figure 17. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 18. LO Return Loss vs. LO Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Data taken as downconverter, lower sideband, TA = 25°C, IF = 1000 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 19. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 20. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 21. Input IP2 vs. RF Frequency at Various Temperatures

Figure 22. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 23. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

15452-024

Figure 24. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 25. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 26. Noise Figure vs. RF Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Data taken as downconverter, lower sideband, TA = 25°C, IF = 2000 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 27. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 28. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 29. Input IP2 vs. RF Frequency at Various Temperatures

Figure 30. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 31. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

15452-032

Figure 32. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 33. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

15452-034

Figure 34. Noise Figure vs. RF Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Data taken as downconverter, upper sideband, TA = 25°C, IF = 100 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 35. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 36. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 37. Input IP2 vs. RF Frequency at Various Temperatures

Figure 38. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 39. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

15452-040

Figure 40. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 41. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 42. Noise Figure vs. RF Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Data taken as downconverter, upper sideband, TA = 25°C, IF = 1000 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 43. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 44. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 45. Input IP2 vs. RF Frequency at Various Temperatures

Figure 46. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 47. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

15452-048

Figure 48. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 49. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

15452-050

Figure 50. Noise Figure vs. RF Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Data taken as downconverter, upper sideband, TA = 25°C, IF = 2000 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 51. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 52. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 53. Input IP2 vs. RF Frequency at Various Temperatures

Figure 54. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 55. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

15452-056

Figure 56. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 57. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

15452-058

Figure 58. Noise Figure vs. RF Frequency at Various Temperatures

<!-- image -->

<!-- image -->

## UPCONVERTER PERFORMANCE

Data taken as upconverter, lower sideband, TA = 25°C, IF = 100 MHz, and LO power = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 59. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 60. Input IP3 vs. RF Frequency at Various Temperatures

Figure 61. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 62. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Data taken as upconverter, lower sideband, TA = 25°C, IF = 1000 MHz, and LO drive level = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 63. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 64. Input IP3 vs. RF Frequency at Various Temperatures

Figure 65. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 66. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Data taken as upconverter, lower sideband, TA = 25°C, IF = 2000 MHz, and LO drive level = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 67. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 68. Input IP3 vs. RF Frequency at Various Temperatures

Figure 69. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 70. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Data taken as upconverter, upper sideband, TA = 25°C, IF = 100 MHz, and LO drive level = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 71. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 72. Input IP3 vs. RF Frequency at Various Temperatures

Figure 73. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 74. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Data taken as upconverter, upper sideband, TA = 25°C, IF = 1000 MHz, and LO drive level = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 75. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 76. Input IP3 vs. RF Frequency at Various Temperatures

Figure 77. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 78. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Data taken as upconverter, upper sideband, TA = 25°C, IF = 2000 MHz, and LO drive level = 13 dBm, unless otherwise noted.

<!-- image -->

Figure 79. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 80. Input IP3 vs. RF Frequency at Various Temperatures

Figure 81. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 82. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

## SPURIOUS AND HARMONICS PERFORMANCE

Mixer spurious products are measured in dBc from the IF output power level, unless otherwise noted. Spur values are (M × RF) (N × LO).

## M × N Spurious Outputs, IF = 100 MHz

RF = +2.5 GHz, LO = +2.6 GHz, RF power = -10 dBm, and LO power = +13 dBm.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 1 2 3 4 5 | 7 79 81 83 83 | 1 N/A 1 62 72 82 82 | 28 20 73 67 85 81 | 27 35 86 67 85 84 | 55 44 82 73 90 87 | 39 62 77 81 85 90 |

RF = +4.5 GHz, LO = +4.6 GHz, RF power = -10 dBm, and LO power = +13 dBm.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - | - |
|  | 0 |  | 1 | 2 | 3 | 4 | 5 |
| 0 1 | 15 85 80 80 |  | 3 N/A 1 55 83 81 | 39 34 57 74 84 80 | 31 46 57 71 87 | 35 71 83 88 88 | 33 57 76 86 89 |
|  | 2 |  |  |  |  |  |  |
|  | 3 |  |  |  |  |  |  |
|  | 4 |  |  |  | 84 | 86 |  |
|  | 5 | 80 | 79 |  |  |  | 89 |

RF = +6 GHz, LO = +6.1 GHz, RF power = -10 dBm, and LO power = +13 dBm.

|  | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 | 17 79 81 | 7 N/A 72 84 79 | 39 38 62 82 83 | 28 51 | 29 45 83 | N/A 42 79 82 85 89 |
| 1 |  |  |  |  |  |  |
| 2 |  |  |  | 85 |  |  |
| 3 |  |  |  | 78 | 87 |  |
| 4 | 76 |  |  | 87 | 89 |  |
| 5 | N/A | 76 | 79 | 84 | 86 |  |

## M × N Spurious Outputs, IF = 1000 MHz

RF = +2.5 GHz, LO = +3.5 GHz, RF power = -10 dBm, and LO power = +13 dBm.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 |  | -2 N/A 1 +55 +61 +83 | +22 +29 | +17 | +51 | +36 +61 |
| 1 | +7 |  |  | +38 | +56 |  |
| 2 | +75 |  | +62 | +76 | +80 | +75 |
| 3 | +77 |  | +69 | +60 | +82 | +81 |
| 4 | +82 |  | +60 | +69 | +62 | +78 |
| 5 | +80 | +83 | +74 | +63 | +55 | +79 |

RF = +4.5 GHz, LO = +5.5 GHz, RF power = -10 dBm, and LO power = +13 dBm.

|  | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 1 2 3 4 5 | 13 85 81 81 77 | 6 N/A 57 83 83 79 | 44 36 64 76 84 85 | 27 51 74 71 89 87 | 29 45 82 84 86 90 | N/A 45 79 82 84 87 |

RF = +6 GHz, LO = +7 GHz, RF power = -10 dBm, and LO power = +13 dBm.

|  |  | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 | N×LO 1 |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 1 2 3 4 5 | 16 80 79 70 N/A | 6 N/A 68 82 79 67 | 36 37 59 73 83 79 | 22 60 70 66 65 70 | N/A 29 78 82 73 59 | N/A N/A 64 78 80 67 |

## THEORY OF OPERATION

The HMC219B is a general-purpose, double balanced mixer in an 8-lead, MINI\_SO\_EP, RoHS-compliant package that can be used as an upconverter or a downconverter from 2.5 GHz to 7.0 GHz.

When used a downconverter, the HMC219B downconverts RF between 2.5 GHz and 7.0 GHz to IF between dc and 3 GHz.

When used as an upconverter, the mixer upconverts IF between dc and 3 GHz to RF between 2.5 GHz and 7.0 GHz.

The mixer provides excellent LO to RF and LO to IF isolation due to optimized balun structures. The HMC219B requires no external components or matching circuitry. The RoHS compliant HMC219B eliminates the need for wire bonding and is compatible with high volume, surface-mount manufacturing techniques.

## APPLICATIONS INFORMATION

## TYPICAL APPLICATION CIRCUIT

Figure 83 shows the typical application circuit for the HMC219B. The HMC219B is a passive device and does not require any external components. The LO and RF pins are internally dc-coupled. When IF operation is not required until dc, use an ac-coupled capacitor at the IF port. When IF operation to dc is required, do not exceed the IF source and sink the current rating specified in the Absolute Maximum Ratings section.

Figure 83. Typical Application Circuit

<!-- image -->

## EVALUATION PCB INFORMATION

RF circuit design techniques must be implemented for the evaluation board PCB shown in Figure 84. Signal lines must have 50 Ω impedance, and the package ground leads and exposed pad must connect directly to the ground plane, similar to what is shown in Figure 84. Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 84 is available from Analog Devices, Inc., upon request. Reference EV1HMC219BMS8G when ordering the evaluation PCB assembly. The bill of materials for the evaluation PCB is shown in Table 5.

## Table 5. Bill of Materials for Evaluation PCB EV1HM219BMS8G

| Reference Designator | Description |
| - | - |
| J1 to J3 | SMA RF connectors |
| U1 | HMC219B |
| PCB 1 | 101650 evaluation PCB, Rogers 4350 |

- 1  101650 is the bare EV1HMC219BMS8G PCB.

Figure 84. HMC219B Evaluation PCB

<!-- image -->

## OUTLINE DIMENSIONS

PKG-004854

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-187-AA-T

01-13-2017-A

Figure 85. 8-Lead Mini Small Outline Package with Exposed Pad (MINI\_SO\_EP) (RH-8-4)

Dimensions shown in millimeters)

## ORDERING GUIDE

| Model 1, 2 | Temperature Range | MSL Rating 3 | Package Body Material | Package Description | Package Option | Package Marking 4 |
| - | - | - | - | - | - | - |
| HMC219BMS8GE | -40°C to +85°C | MSL1 | LowStress Injection MoldedPlastic | 8-Lead MINI_SO_EP | RH-8-4 | XXXX H219B |
| HMC219BMS8GETR | -40°C to +85°C | MSL1 | Low Stress Injection Molded Plastic | 8-Lead MINI_SO_EP | RH-8-4 | XXXX H219B |
| EV1HMC219BMS8G |  |  |  | EvaluationPCB Assembly |  |  |

<!-- image -->