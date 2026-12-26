<!-- lastmod 2018-04-03 -->
<!-- image -->

Data Sheet

## FEATURES

Conversion loss: 8 dB LO to RF isolation: 50 dB LO to IF isolation: 35 dB Input third-order intercept (IP3): 18 dBm Input second-order intercept (IP2): 55 dBm LO port return loss: 8 dBm RF port return loss: 10 dBm Passive double balanced topology Wide IF bandwidth: dc to 3 GHz

24-terminal ceramic leadless chip carrier package

## APPLICATIONS

WiMAX and fixed wireless Point to point radios Point to multipoint radios Test equipment and sensors Military end use

## GENERAL DESCRIPTION

The HMC557A is a general-purpose, double balanced mixer in a 24-terminal, ceramic leadless chip carrier, RoHS-compliant package. The device can be used as an upconverter or downconverter from 2.5 GHz to 7.0 GHz. This mixer is fabricated in a gallium arsenide (GaAs) metal semiconductor field effect transistor (MESFET) process and requires no external components or matching circuitry.

## GaAs, MMIC Fundamental Mixer, 2.5 GHz to 7.0 GHz

[HMC557A](http://www.analog.com/HMC557A?doc=HMC557A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

13161-101

<!-- image -->

The HMC557A provides excellent local oscillator (LO) to radio frequency (RF) and LO to intermediate frequency (IF) isolation due to optimized balun structures. The RoHS-compliant HMC557A eliminates the need for wire bonding and is compatible with high volume surface-mount manufacturing techniques.

## HMC557A

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Electrical Specifications................................................................... | 3 |
| 2.5 GHz to 5.0 GHz Frequency Range....................................... | 3 |
| 5.0 GHz to 7.0 GHz Frequency Range....................................... | 3 |
| Absolute Maximum Ratings............................................................ | 4 |
| ESD Caution.................................................................................. | 4 |
| Pin Configuration and Function Descriptions............................. | 5 |
| Interface Schematics..................................................................... | 6 |
| Typical Performance Characteristics | ............................................. 7 |
| Downconverter Performance with Upper Sideband Selected, IF = 100 MHz................................................................................ | 7 |
| Downconverter Performance with Upper Sideband Selected, IF = 1000 MHz.............................................................................. | 9 |
| Downconverter Performance with Upper Sideband Selected, IF = 2000 MHz............................................................................10 |  |
| Downconverter Performance with Lower Sideband Selected, IF = 100 MHz..............................................................................11 |  |
| REVISION HISTORY |  |
| Parameter, Table 3............................................................................. Changes to Ordering Guide.......................................................... | 4 23 |
| 6/2017-Rev. Cto Rev.D Changes to Ordering Guide.......................................................... | 23 |
| 8/2016-Rev. B to Rev.C Changes to Ordering Guide.......................................................... | 23 |

| Downconverter Performance with Lower Sideband Selected, IF = 1000 MHz............................................................................ 12 |
| - |
| Downconverter Performance with Lower Sideband Selected, |
| IF = 2000 MHz............................................................................ 13 |
| P1dB Performance with Downconverter Mode Selected at LO Drive = 15 dBm.......................................................................... 14 |
| Upconverter Performance with Upper Sideband Selected, IF = 100 MHz.............................................................................. 15 |
| Upconverter Performance with Upper Sideband Selected, IF = 1000 MHz............................................................................ 16 |
| Upconverter Performance with Upper Sideband Selected, IF = 2000 MHz............................................................................ 17 |
| Upconverter Performance with Lower Sideband Selected, IF = 100 MHz.............................................................................. 18 |
| Upconverter Performance with Lower Sideband Selected, IF = 1000 MHz............................................................................ 19 |
| Upconverter Performance with Lower Sideband Selected, IF = 2000 MHz............................................................................ 20 |
| Spurious Performance with Upper Sideband Selected, IF = 100 MHz.............................................................................. 21 |
| Applications Information.............................................................. 22 |
| Outline Dimensions....................................................................... 23 |
| Ordering Guide .......................................................................... 23 |
| 1/2016-Rev. Ato Rev. B Change to LO to RF Isolation Parameter, Table 2.........................3 |
| 9/2015-Rev. 0 to Rev.A Changes to Features Section ............................................................1 Added Maximum Peak Reflow Temperature Parameter, |
| Table 3 .................................................................................................4 Updated Outline Dimensions....................................................... 23 |
| to Ordering Guide.......................................................... 23 |
| Changes |

7/2015-Revision 0: Initial Version

## ELECTRICAL SPECIFICATIONS

## 2.5 GHz TO 5.0 GHz FREQUENCY RANGE

TA = 25°C, IF = 100 MHz, LO drive = 15 dBm. All measurements performed as a downconverter with the upper sideband selected, unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| OPERATING CONDITIONS |  |  |  |  |
| RF Frequency Range | 2.5 |  | 5.0 | GHz |
| LO Frequency Range | 2.5 |  | 5.0 | GHz |
| IF Frequency Range | DC |  | 3 | GHz |
| PERFORMANCE |  |  |  |  |
| Conversion Loss |  | 8 | 10.5 | dB |
| Noise Figure, Single Sideband (SSB) |  | 8 |  | dB |
| LO to RF Isolation | 40 | 50 |  | dB |
| LO to IF Isolation | 26 | 35 |  | dB |
| RF to IF Isolation |  | 20 |  | dB |
| Input Third-Order Intercept (IP3) | 14 | 18 |  | dBm |
| Input Second-Order Intercept (IP2) |  | 55 |  | dBm |
| Input Power for 1 dB Compression (P1dB) |  | 10 |  | dBm |
| RF Port Return Loss |  | 10 |  | dB |
| LO Port Return Loss |  | 8 |  | dB |

## 5.0 GHz TO 7.0 GHz FREQUENCY RANGE

TA = 25°C, IF = 100 MHz, LO drive = 15 dBm. All measurements performed as a downconverter with the upper sideband selected, unless otherwise noted.

## Table 2.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| OPERATING CONDITIONS |  |  |  |  |
| RF Frequency Range | 5.0 |  | 7.0 | GHz |
| LO Frequency Range | 5.0 |  | 7.0 | GHz |
| IF Frequency Range | DC |  | 3 | GHz |
| PERFORMANCE |  |  |  |  |
| Conversion Loss |  | 8.5 | 10.5 | dB |
| Noise Figure, Single Sideband (SSB) |  | 8.5 |  | dB |
| LO to RF Isolation | 37 | 43 |  | dB |
| LO to IF Isolation | 25 | 33 |  | dB |
| RF to IF Isolation |  | 25 |  | dB |
| Input Third-Order Intercept (IP3) | 14 | 18 |  | dBm |
| Input Second-Order Intercept (IP2) |  | 55 |  | dBm |
| Input Power for 1 dB Compression (P1dB) |  | 10 |  | dBm |
| RF Port Return Loss |  | 12 |  | dB |
| LO Port Return Loss |  | 12 |  | dB |

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| RF Input Power | 25dBm |
| LO Input Power | 27dBm |
| Channel Temperature | 175°C |
| Continuous P DISS (T = 85°C), Derate 9.5 mW/°C Above 85°C) | 857mW |
| Thermal Resistance (Channel to Ground Pad) | 105°C/W |
| Maximum Peak Reflow Temperature (MSL3) | 260°C |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| ESD Sensitivity, Human Body Model (HBM) | 1000V(Class 1C) |
| Field Induced ChargeDeviceModel (FICDM) | 1250V(Class C3) |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 5 to 7, 11 to 14, 18 to 24 | NIC | No Internal Connection. No connection is required on these pins. These pins are not internally connected. However, all data is measured with these pins connected to RF/dc ground externally. |
| 2, 4, 8, 10, 15, 17 | GND | Ground Connect. Connect these pins and the package bottom to RF/dc ground. |
| 3 | LO | Local Oscillator Port. This pin is dc-coupled and matched to 50 Ω. |
| 9 | IF | Intermediate Frequency Port. This pin is dc-coupled. For applications not requiring operation to dc, block this pin externally using a series capacitor with a value chosen to pass the necessary IF frequency range. For operation to dc, this pin must not source or sink more than 2 mAof current or device nonfunctionality or device failure may result. |
| 16 | RF EPAD | Radio Frequency Port. This pin is dc-coupled and matched to 50 Ω. Exposed Pad. Connect the exposed pad to a low impedance thermal and electrical ground plane. |

## INTERFACE SCHEMATICS

<!-- image -->

<!-- image -->

Figure 4. LO Interface Schematic

<!-- image -->

13161-080

Figure 6. RF Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## DOWNCONVERTER PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 100 MHz

<!-- image -->

Figure 7. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 8. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 9. Conversion Gain and IF Return Loss Response vs. IF Frequency, LO Frequency = 4.5 GHz

<!-- image -->

Figure 10. Isolation vs. RF/LO Frequency

Figure 11. LO Port Return Loss vs. LO Frequency, LO Drive = 15 dBm

<!-- image -->

Figure 12. RF Port Return Loss vs. RF Frequency, LO Frequency = 4.6 GHz, LO Drive = 15 dBm

<!-- image -->

<!-- image -->

Figure 13. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 14. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 15. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 16. Input IP2 vs. RF Frequency at Various LO Drives

<!-- image -->

## DOWNCONVERTER PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 1000 MHz

<!-- image -->

Figure 17. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 18. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 19. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 20. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

13161-014

Figure 21. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

13161-016

Figure 22. Input IP2 vs. RF Frequency at Various LO Drives

<!-- image -->

## DOWNCONVERTER PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 2000 MHz

<!-- image -->

Figure 23. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 24. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 25. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 26. Conversion Gain vs. RF Frequency at Various LO Drives

Figure 27. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 28. Input IP2 vs. RF Frequency at Various LO Drives

<!-- image -->

## DOWNCONVERTER PERFORMANCE WITH LOWER SIDEBAND SELECTED, IF = 100 MHz

<!-- image -->

Figure 29. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 30. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 31. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 32. Conversion Gain vs. RF Frequency at Various LO Drives

Figure 33. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 34. Input IP2 vs. RF Frequency at Various LO Drives

<!-- image -->

## DOWNCONVERTER PERFORMANCE WITH LOWER SIDEBAND SELECTED, IF = 1000 MHz

<!-- image -->

Figure 35. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 36. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 37. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 38. Conversion Gain vs. RF Frequency at Various LO Drives

Figure 39. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 40. Input IP2 vs. RF Frequency at Various LO Drives

<!-- image -->

## DOWNCONVERTER PERFORMANCE WITH LOWER SIDEBAND SELECTED, IF = 2000 MHz

<!-- image -->

Figure 41. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 42. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 43. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 44. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 45. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

13161-040

Figure 46. Input IP2 vs. RF Frequency at Various LO Drives

<!-- image -->

## P1dB PERFORMANCE WITH DOWNCONVERTER MODE SELECTED AT LO DRIVE = 15 dBm

<!-- image -->

Figure 47. Input P1dB vs. RF Frequency at Various Temperatures, IF = 100 MHz, USB

<!-- image -->

Figure 48. Input P1dB vs. RF Frequency at Various Temperatures, IF = 2000 MHz, USB

<!-- image -->

Figure 49. Input P1dB vs. RF Frequency at Various Temperatures, IF = 1000 MHz, LSB

<!-- image -->

Figure 50. Input P1dB vs. RF Frequency at Various Temperatures, IF = 1000 MHz, USB

Figure 51. Input P1dB vs. RF Frequency at Various Temperatures, IF = 100 MHz, LSB

<!-- image -->

Figure 52. Input P1dB vs. RF Frequency at Various Temperatures, IF = 2000 MHz, LSB

<!-- image -->

## UPCONVERTER PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 100 MHz

<!-- image -->

Figure 53. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 54. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 55. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 56. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 57. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

## UPCONVERTER PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 1000 MHz

<!-- image -->

Figure 58. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 59. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 60. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 61. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 62. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

## UPCONVERTER PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 2000 MHz

<!-- image -->

Figure 63. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 64. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 65. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 66. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 67. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

## UPCONVERTER PERFORMANCE WITH LOWER SIDEBAND SELECTED, IF = 100 MHz

<!-- image -->

Figure 68. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 69. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 70. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 71. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 72. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

## UPCONVERTER PERFORMANCE WITH LOWER SIDEBAND SELECTED, IF = 1000 MHz

<!-- image -->

Figure 73. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 74. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 75. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 76. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 77. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

## UPCONVERTER PERFORMANCE WITH LOWER SIDEBAND SELECTED, IF = 2000 MHz

<!-- image -->

Figure 78. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 79. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

<!-- image -->

Figure 80. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 15 dBm

Figure 81. Conversion Gain vs. RF Frequency at Various LO Drives

<!-- image -->

Figure 82. Input IP3 vs. RF Frequency at Various LO Drives

<!-- image -->

## SPURIOUS PERFORMANCE WITH UPPER SIDEBAND SELECTED, IF = 100 MHz

Mixer spurious products are measured in dBc from the IF output power level. Spur values are (M × RF) - (N × LO).

## M × N Spurious Outputs

RF frequency = 5 GHz, RF input power = -10 dBm, LO frequency = 4.9 GHz, LO drive = 15 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 | 5 |
| M×RF | 0 | N/A 1 | +3.6 | +33.3 | +25.2 | +43.3 | +28.6 |
| M×RF | 1 | +15.9 | +0.00 | +31.7 | +38.1 | +60.8 | +73.4 |
| M×RF | 2 | +74.8 | +64.7 | +61.2 | +63.6 | +79.5 | +75.1 |
| M×RF | 3 | +74.2 | +78.6 | +80.8 | +72 | +78.5 | +79.2 |
| M×RF | 4 | +73.2 | +77.5 | +75.3 | +78 | +90.7 | +79.3 |
| M×RF | 5 | -92.8 | +72.7 | +76.7 | +77.6 | +81.3 | +88.9 |

## APPLICATIONS INFORMATION

Figure 83. Evaluation Printed Circuit Board (PCB)

<!-- image -->

Table 5. List of Materials for Evaluation PCB EV1HMC557ALC4 1

| Item | Description |
| - | - |
| J1, J2, J3 | Johnson SMA connector |
| U1 | HMC557ALC4 mixer |
| PCB 2 | 118703 evaluation PCB 3 |

- 1  Reference this number when ordering the complete evaluation PCB.

2 The circuit board material is Rogers 4350.

3 This is the bare PCB of the evaluation PCB kit (see Figure 83).

It is recommended that the application circuit board use RF circuit design techniques. Use signal lines with a 50 Ω impedance, and connect the package ground leads and exposed pad directly to the ground plane. Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 83 is available from Analog Devices, Inc., upon request.

13161-082

## OUTLINE DIMENSIONS

<!-- image -->

TOP VIEW

<!-- image -->

<!-- image -->

Figure 84. 24-Terminal Ceramic Leadless Chip Carrier [LCC] (E-24-1) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Body Material | Lead Finish | MSLRating 2 | Package Description | Package Option |
| - | - | - | - | - | - | - |
| HMC557ALC4 | -40°C to +85°C | Alumina Ceramic | Gold over Nickel | MSL3 | 24-Terminal Ceramic LCC | E-24-1 |
| HMC557ALC4TR | -40°C to +85°C | Alumina Ceramic | Gold over Nickel | MSL3 | 24-Terminal Ceramic LCC | E-24-1 |
| HMC557ALC4TR-R5 | -40°C to +85°C | Alumina Ceramic | Gold over Nickel | MSL3 | 24-Terminal Ceramic LCC | E-24-1 |
| EV1HMC557ALC4 |  |  |  |  | Evaluation Board |  |

PKG-004840

## ORDERING GUIDE

1  All models are RoHS Compliant parts.

2  Maximum peak reflow temperature of 260°C.

<!-- image -->

02-27-2017-B