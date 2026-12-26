<!-- lastmod 2017-09-26 -->
<!-- image -->

Data Sheet

## FEATURES

Conversion loss: 9 dB typical at 3 GHz to 9 GHz

Local oscillator (LO) to radio frequency (IF) isolation:

43 dB typical at 3 GHz to 9 GHz

RF to intermediate frequency (IF) isolation: 26 dB typical at 3 GHz to 9 GHz

Input third-order intercept (IP3): 24 dBm typical at

3 GHz to 9 GHz

Input 1 dB compression point (P1dB): 17 dBm typical at

- 3 GHz to 9 GHz

Input second-order intercept (IP2): 67 dBm typical at

3 GHz to 9 GHz

Passive double-balanced topology Wide IF frequency range: dc to 4 GHz

12-terminal, ceramic, leadless chip carrier (LCC) package

## APPLICATIONS

Microwave radio Industrial, scientific, and medical (ISM) band and ultrawide band (UWB) radio Test equipment and sensors Military end use

## GENERAL DESCRIPTION

The HMC787A is a general-purpose, double balanced mixer in a 12-terminal, RoHS compliant, ceramic leadless chip carrier (LCC) package that can be used as an upconverter or downconverter from 3 GHz to 10 GHz. This mixer is fabricated in a gallium arsenide (GaAs), metal semiconductor field effect transistor (MESFET) process and requires no external components or matching circuitry.

## GaAs, MMIC, Fundamental Mixer, 3 GHz to 10 GHz

[HMC787A](http://www.analog.com/HMC787A?doc=HMC787A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The HMC787A provides excellent local oscillator (LO) to radio frequency (RF) and LO to intermediate frequency (IF) isolation due to optimized balun structures and operates with a LO drive level of 17 dBm. The ceramic LCC package eliminates the need for wire bonding and is compatible with high volume, surfacemount manufacturing techniques.

## HMC787A

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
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
| REVISION HISTORY |
| 9/2017-Rev. B to Rev.C Changes to Table 4............................................................................ 5 |
| 5/2017-Rev. Ato Rev. B Changed E-12-1 to E-12-4............................................Throughout Change to Figure 1 ........................................................................... 1 |
| Change to Figure 2 ........................................................................... 5 |
| Updated Outline Dimensions....................................................... 17 |
| 2/2017-Rev. 0 to Rev.A |
| Changes to Storage Temperature Range Parameter, Table 2....... 4 |

## 10/2016-Revision 0: Initial Version

| Downconverter Performance ......................................................6 |
| - |
| Upconverter Performance......................................................... 10 |
| Isolation and Return Loss Performance.................................. 12 |
| Spurious and Harmonics Performance................................... 14 |
| Theory of Operation ...................................................................... 15 |
| Applications Information.............................................................. 16 |
| Typical Application Circuit....................................................... 16 |
| Evaluation PCB Information .................................................... 16 |
| Outline Dimensions....................................................................... 17 |
| Ordering Guide .......................................................................... 17 |

## SPECIFICATIONS

TA = 25°C, IF = 100 MHz, LO = 17 dBm, and all measurements performed as downconverter, unless otherwise noted.

Table 1.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |
| RF | 3 |  | 10 | GHz |
| LO | 3 |  | 10 | GHz |
| IF | DC |  | 4 | GHz |
| LO DRIVE LEVEL |  | 17 |  | dBm |
| PERFORMANCE AT RF = 3 GHz to 9 GHz |  |  |  |  |
| Conversion Loss |  | 9 | 11 | dB |
| Single Sideband (SSB) Noise Figure |  | 9 |  | dB |
| Input Third-Order Intercept (IP3) | 15 | 24 |  | dBm |
| Input 1 dB Compression Point (P1dB) |  | 17 |  | dBm |
| Input Second-Order Intercept (IP2) |  | 67 |  | dB |
| RF to IF Isolation | 15 | 26 |  | dB |
| LO to RF Isolation |  | 48 |  | dB |
| LO to IF Isolation | 35 | 43 |  | dB |
| PERFORMANCE AT RF = 9 GHz to 10 GHz |  |  |  |  |
| Conversion Loss |  | 9 | 11 | dB |
| SSB Noise Figure |  | 9 |  | dB |
| Input IP3 | 15 | 24 |  | dBm |
| Input P1dB |  | 15 |  | dBm |
| Input IP2 |  | 66 |  | dB |
| RF to IF Isolation | 15 | 26 |  | dB |
| LO to RF Isolation |  | 47 |  | dB |
| LO to IF Isolation | 25 | 42 |  | dB |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| RF Input Power | 28dBm |
| LO Input Power | 28dBm |
| IF Input Power | 28dBm |
| IF Source and Sink Current | 12mA |
| Continuous Power Dissipation, P DISS (T A =85°C, Derate11.6mW/°CAbove85°C) | 1044mW |
| Maximum Junction Temperature | 175°C |
| Maximum Peak Reflow Temperature (MSL3) 1 | 260°C |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Electrostatic Discharge (ESD) Sensitivity |  |
| HumanBody Model (HBM) | 1500V (Class 1C) |
| Field Induced Charged Device Model (FICDM) | 1000V (Class C5) |

1  See the Ordering Guide section.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| E-12-4 1 | 120 | 86 | °C/W |

1  See JEDEC standard JESD51-2 for additional information on optimizing the thermal impedance (PCB with 3 × 3 vias).

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

## NOTES

2. EXPOSED PAD. EXPOSED PAD MUST

1. NIC = NOT INTERNALLY CONNECTED.

BE CONNECTED TO RF/DC GROUND.

Figure 2. Pin Configuration

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 3, 4, 6, 7, 9 2 5 8 10 to 12 | GND LO IF RF NIC EPAD | Ground. Connect the package bottom to RF/dc ground. See Figure 3 for the GNDinterface schematic. Local Oscillator. This pin is ac-coupled and matched to 50 Ω. See Figure 4 for the LO interface schematic. Intermediate Frequency. This pin is dc-coupled. For applications not requiring operation to dc, externally block this pin using a series capacitor whose value is chosen to pass the necessary IF frequency range. For operation to dc, this pin must not source or sink more than 12 mAof current or device nonfunction and possible device failure results. See for Figure 5 the IF interface schematic. Radio Frequency. This pin is ac-coupled and matched to 50 Ω. See Figure 6 for the RF interface schematic. Not Internally Connected. Exposed Pad. Exposed pad must be connected to RF/dc ground. |

## INTERFACE SCHEMATICS

Figure 4. LO Interface Schematic

<!-- image -->

<!-- image -->

13608-002

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## DOWNCONVERTER PERFORMANCE

Data taken as downconverter, lower sideband (high-side LO), TA = 25°C, and LO drive level = 17 dBm, unless otherwise noted. Measurements taken with LO amplifier in line with lab bench LO source.

<!-- image -->

Figure 7. Conversion Gain vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 8. Input Third-Order Intercept (IP3) vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 9. Input Second-Order Intercept (IP2) vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 10. Conversion Gain vs. RF Frequency for Various LO Powers, IF = 100 MHz, Temperature = 25°C

Figure 11. Input Third-Order Intercept (IP3) vs. RF Frequency for Various LO Powers, IF = 100 MHz, Temperature = 25°C)

<!-- image -->

Figure 12. Input Second-Order Intercept (IP2) vs. RF Frequency for Various LO Powers, IF = 100 MHz, Temperature = 25°C

<!-- image -->

<!-- image -->

Figure 13. Single Sidband Noise Figure vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 14. Conversion Gain vs. RF Frequency for Various Temperatures, IF = 1100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 15. Input Third-Order Intercept (IP3) vs. RF Frequency for Various Temperatures, IF = 1100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 16. Single Sidband Noise Figure vs. RF Frequency for Various LO Powers, IF = 100 MHz, Temperature = 25°C

Figure 17. Conversion Gain vs. RF Frequency for Various LO Powers, IF = 1100 MHz, Temperature = 25°C

<!-- image -->

Figure 18. Input Third-Order Intercept (IP3) vs. RF Frequency for Various LO Powers, IF = 1100 MHz, Temperature = 25°C

<!-- image -->

<!-- image -->

Figure 19. Conversion Gain vs. RF Frequency for Various Temperatures, IF = 3000 MHz, LO Power = 17 dBm

<!-- image -->

Figure 20. Input Third-Order Intercept (IP3) vs. RF Frequency for Various Temperatures, IF = 3000 MHz, LO Power = 17 dBm

<!-- image -->

Figure 21. Input Second-Order Intercept (IP2) vs. RF Frequency at Various Temperatures, IF = 3000 MHz, LO Power = 17 dBm

<!-- image -->

Figure 22. Conversion Gain vs. RF Frequency for Various LO Powers, IF = 3000 MHz, Temperature = 25°C

Figure 23. Input Third-Order Intercept (IP3) vs. RF Frequency for Various LO Powers, IF = 3000 MHz, Temperature = 25°C

<!-- image -->

Figure 24. Input Second-Order Intercept (IP2) vs. RF Frequency for Various LO Powers, IF = 3000 MHz, Temperature = 25°C

<!-- image -->

<!-- image -->

Figure 25. Conversion Gain vs. IF Frequency for Various Temperatures, LO = 9510 MHz, LO Power = 17 dBm

<!-- image -->

Figure 26. Input Third-Order Intercept (IP3) vs. IF Frequency for Various Temperatures, LO = 9510 MHz, LO Power = 17 dBm

<!-- image -->

Figure 27. Input 1 dB Gain Compression (P1dB) vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO = 17 dBm

Figure 28. Conversion Gain vs. IF Frequency for Various LO Powers, LO = 9510 MHz, LO Power = 17 dBm

<!-- image -->

Figure 29. Input Third-Order Intercept (IP3) vs. IF Frequency for Various LO Powers, LO = 9510 MHz, LO Power = 17 dBm

<!-- image -->

## UPCONVERTER PERFORMANCE

Data taken as upconverter, lower sideband (high-side LO), TA = 25°C, and LO drive level = 17 dBm, unless otherwise noted. Measurements taken with LO amplifier in line with lab bench LO source.

<!-- image -->

Figure 30. Conversion Gain vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 31. Input Third-Order Intercept (IP3) vs. RF Frequency for Various Temperatures, IF = 100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 32. Conversion Gain vs. RF Frequency for Various Temperatures, IF = 1100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 33. Conversion Gain vs. RF Frequency for Various LO Powers, IF = 100 MHz, Temperature = 25°C

Figure 34. Input Third-Order Intercept (IP3) vs. RF Frequency for Various LO Powers, IF = 100 MHz, Temperature = 25°C

<!-- image -->

Figure 35. Conversion Gain vs. RF Frequency for Various LO Powers, IF = 1100 MHz, Temperature = 25°C

<!-- image -->

<!-- image -->

Figure 36. Input Third-Order Intercept (IP3) vs. RF Frequency for Various Temperatures at IF = 1100 MHz, LO Power = 17 dBm

<!-- image -->

Figure 37. Conversion Gain vs. RF Frequency for Various Temperatures, IF = 3000 MHz, LO Power = 17 dBm

Figure 38. Input Third-Order Intercept (IP3) vs. RF Frequency for Various Temperatures at IF = 3000 MHz, LO Power = 17 dBm

<!-- image -->

Figure 39. Input Third-Order Intercept (IP3) vs. RF Frequency for Various LO Powers at IF = 1100 MHz, Temperature = 25°C

<!-- image -->

13608-040

Figure 40. Conversion Gain vs. RF Frequency for Various LO Powers, IF = 3000 MHz, Temperature = 25°C

<!-- image -->

Figure 41. Input Third-Order Intercept (IP3) vs. RF Frequency for Various LO Powers at IF = 3000 MHz, Temperature = 25°C

<!-- image -->

## ISOLATION AND RETURN LOSS PERFORMANCE

Data taken as downconverter, lower sideband (high-side LO), IF = 100 MHz, TA = 25°C, and LO drive level = 17 dBm, unless otherwise noted. Measurements taken with LO amplifier in line with lab bench LO source.

<!-- image -->

Figure 42. LO to RF and LO to IF Isolation vs. RF Frequency for Various Temperatures, LO Power = 17 dBm

<!-- image -->

Figure 43. RF to IF Isolation vs. RF Frequency for Various Temperatures, LO Frequency = 7000 MHz, LO Power = 17 dBm

<!-- image -->

Figure 44. LO Return Loss vs. LO Frequency at Various Temperatures, LO Power = 17 dBm

<!-- image -->

Figure 45. LO to RF and LO to IF Isolation vs. RF Frequency for Various LO Powers, Temperature = 25°C

Figure 46. RF to IF Isolation vs. RF Frequency for Various LO Powers, Temperature = 25°C, LO Frequency = 7000 MHz

<!-- image -->

Figure 47. IF Return Loss vs. IF Frequency at Various Temperatures, LO Power = 17 dBm, LO Frequency = 6 GHz

<!-- image -->

13608-050

Figure 48. RF Return Loss vs. RF Frequency at Various Temperatures, LO Power = 17 dBm, LO Frequency = 6 GHz

<!-- image -->

## SPURIOUS AND HARMONICS PERFORMANCE

Mixer spurious products are measured in dBc from the IF output power level, unless otherwise noted. Spur values are (M × RF) - (N × LO).

## LO Harmonics

LO = 17 dBm, and all values in dBc below input LO level measured at RF port.

Table 5. Harmonics of LO

|  | N LO Spur at RF Port | N LO Spur at RF Port | N LO Spur at RF Port | N LO Spur at RF Port |
| - | - | - | - | - |
| LO Frequency (GHz) | 1 | 2 | 3 | 4 |
| 3 | 55 | 53 | 58 | 59 |
| 6 | 46 | 45 | 64 | 76 |
| 10 | 41 | 57 | 61 | 61 |

## M × N Spurious Outputs, IF = 100 MHz

RF = 3.1 GHz, LO = 3 GHz, RF power = -5 dBm, and LO power = 17 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| 0 |  | Not applicable | 14 | 38 | 32 | 54 |
|  | 1 | 12.3 | 0 | 25 | 27 | 60 |
| M×RF | 2 | 90.1 | 93 | 98 | 94 | 90 |
|  | 3 | 91.1 | 90 | 92 | 98 | 94 |
|  | 4 | 89.1 | 88 | 91 | 94 | 98 |

RF = 6.1 GHz, LO = 6 GHz, RF power = -5 dBm, and LO power = 17 dBm.

|  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 |
| 0 1 | Not applicable | 12 | 26 | 42 | 42 |
|  | 16.3 | 0 | 36 | 35 | 50 |
| 2 | 89.1 | 91 | 97 | 90 | 88 |
| 3 | 86.2 | 88 | 88 | 95 | 87 |
| 4 | 83.1 | 87 | 89 | 90 | 96 |

RF =10.1 GHz, LO = 10 GHz, RF power = -5 dBm, and LO power = 17 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
|  | 0 | Not applicable | 4 | 39 | 36 | 43 |
|  | 1 | 19.9 | 0 | 87 | 83 | 79 |
| M×RF | 2 | 84.3 | 84 | 97 | 87 | 83 |
|  | 3 | 78.4 | 82 | 87 | 97 | 87 |
|  | 4 | 72.4 | 78 | 83 | 89 | 95 |

## M × N Spurious Outputs, IF = 3000 MHz

RF = 3.1 GHz, LO = 6.1 GHz, RF power = -5 dBm, and LO power = 17 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×RF | 0 | Not applicable | 13 | 28 | 44 | 44 |
|  | 1 | 13.6 | 0 | 47 | 45 | 64 |
|  | 2 | 90.7 | 99 | 89 | 89 | 86 |
|  | 3 | 91 | 93 | 94 | 87 | 87 |
|  | 4 | 90.2 | 89 | 99 | 92 | 90 |

RF = 6.1 GHz, LO = 3.1 GHz, RF power = -5 dBm, and LO power = 17 dBm.

M × RF

| N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - |
| 0 | 1 | 2 | 3 | 4 |
| Not applicable | 13 | 39 | 28 | 50 |
| 16 | 0 | 24 | 18 | 90 |
| 89 | 88 | 89 | 92 | 97 |
| 86 | 86 | 89 | 87 | 89 |
| 82 | 86 | 85 | 87 | 89 |

RF = 10.1 GHz, LO = 7.1 GHz, RF power = -5 dBm, and LO power = 17 dBm.

M × RF

| N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - |
| 0 | 1 | 2 | 3 | 4 |
| Not applicable | 11 | 28 | 41 | 54 |
| 17.7 | 0 | 30 | 35 | 52 |
| 82.9 | 86 | 84 | 94 | 86 |
| 75 | 81 | 86 | 87 | 92 |
| 68 | 76 | 79 | 83 | 87 |

## THEORY OF OPERATION

The HMC787A is a general-purpose, double balanced mixer in a 12-terminal, RoHS compliant, ceramic leadless chip carrier (LCC) package that can be used as an upconverter or downconverter from 3 GHz to 10 GHz. This mixer is fabricated in a gallium arsenide (GaAs), metal semiconductor field effect transistor (MESFET) process and requires no external components or matching circuitry. The HMC787A provides excellent local oscillator (LO) to radio frequency (RF) and LO to intermediate frequency (IF) isolation due to optimized balun structures and operates with a LO drive level of 17 dBm. The ceramic LCC package eliminates the need for wire bonding and is compatible with high volume, surface-mount manufacturing techniques.

## APPLICATIONS INFORMATION

## TYPICAL APPLICATION CIRCUIT

Figure 49 shows the typical application circuit for the HMC787A. The LO and RF pins are internally ac-coupled. When IF operation is not required until dc, it is recommended to use an ac-coupled capacitor at the IF port. When IF operation to dc is required, do not exceed the IF source and sink currents specified in the Absolute Maximum Ratings section.

Figure 49. Typical Applications Circuit

<!-- image -->

Figure 50. Evaluation PCB Top Layer

<!-- image -->

## Table 6. Bill of Materials for the EV1HMC787ALC3B Evaluation PCB

| Quantity | Reference Designator | Part Number | Description |
| - | - | - | - |
| 1 | J1 to J2 | 117611-1 | PCB, evaluation board |
| 2 |  | 104935 | 2.92 mmconnectors, SRI |
| 1 | J3 | 105192 | SMA connector, Johnson |
| 1 | U1 | HMC787ALCB | Device under test (DUT) |

## EVALUATION PCB INFORMATION

The circuit board used in the application must use RF circuit design techniques. Signal lines must have 50 Ω impedance, and the package ground leads and exposed pad must be connected directly to the ground plane similarly to that shown in Figure 50. Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 50 is available from Analog Devices, Inc., upon request.

## OUTLINE DIMENSIONS

<!-- image -->

PKG-004837

Figure 51. 12-Terminal Ceramic Leadless Chip Carrier [LCC]

(E-12-4)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Body Material | Lead Finish | MSL Rating 2 | Package Description | Package Option | Package Marking 3 |
| - | - | - | - | - | - | - | - |
| HMC787ALC3B | -40°C to +85°C | Alumina Ceramic | Gold over Nickel | MSL3 | 12-Terminal Ceramic Leadless Chip Carrier [LCC] | E-12-4 | XXXX 787A |
| HMC787ALC3BTR | -40°C to +85°C | Alumina Ceramic | Gold over Nickel | MSL3 | 12-Terminal Ceramic Leadless Chip Carrier [LCC] | E-12-4 | XXXX 787A |
| HMC787ALC3BTR-R5 | -40°C to +85°C | Alumina Ceramic | Gold over Nickel | MSL3 | 12-Terminal Ceramic Leadless Chip Carrier [LCC] | E-12-4 | XXXX 787A |
| EV1HMC787ALC3B |  |  |  |  | Evaluation PCB Assembly |  |  |

## ORDERING GUIDE

1  The HMC787ALC3B, the HMC787ALC3BTR, and the HMC787ALC3BTR-R5 are RoHS Compliant Parts.

2  See the Absolute Maximum Ratings section.

3  The HMC787ALC3B, the HMC787ALC3BTR, and the HMC787ALC3BTR-R5 have a four digit lot number.

<!-- image -->

03-02-2017-A