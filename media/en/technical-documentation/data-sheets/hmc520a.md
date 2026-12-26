<!-- lastmod 2018-06-08 -->
<!-- image -->

Data Sheet

## FEATURES

RF range: 6 GHz to 10 GHz

LO input frequency range: 6 GHz to 10 GHz

Conversion loss: 8 dB typical at 6 GHz to 10 GHz

Image rejection: 23 dBc typical at 6 GHz to 10 GHz

LO to RF isolation: 43 dB typical

LO to IF isolation: 25 dB typical

Input IP3: 19 dBm typical

Input P1dB compression: 10 dBm typical at 7.1 GHz to 8.5 GHz

Wide IF frequency range: dc to 3.5 GHz 24-terminal, ceramic leadless chip carrier

## APPLICATIONS

Point to point microwave radios Point to multipoint radios Video satellites Digital radios Instrumentation Automatic test equipment

## GENERAL DESCRIPTION

The HMC520A is a compact gallium arsenide (GaAs), monolithic microwave integrated circuit (MMIC), in-phase quadrature (I/Q) mixer in a 24-terminal, RoHS compliant, ceramic leadless chip carrier (LCC) package. The device can be used as either an image reject mixer or a single sideband upconverter. The mixer uses two standard double balanced

## 6 GHz to 10 GHz, GaAs, MMIC, I/Q Mixer

[HMC520A](http://www.analog.com/HMC520A?doc=HMC520A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

mixer cells and a 90° hybrid fabricated in a GaAs, metal semiconductor field effect transistor (MESFET) process. The HMC520A is a smaller alternative to a hybrid style image reject mixer and a single sideband upconverter assembly. The HMC520A eliminates the need for wire bonding, allowing the use of surface-mount manufacturing techniques.

## HMC520A

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Absolute Maximum Ratings............................................................ | 4 |
| Thermal Resistance ...................................................................... | 4 |
| ESD Caution.................................................................................. | 4 |
| Pin Configuration and Function Descriptions............................. | 5 |
| Interface Schematics..................................................................... | 5 |
| Typical Performance Characteristics ............................................. | 6 |
| Downconverter Performance: IF = 100 MHz, Lower Sideband (High-Side LO)............................................................................. 6 Downconverter Performance: IF = Sideband (Low-Side | 100 MHz, Upper LO)............................................................. 8 |
| Downconverter Performance: IF = 1500 MHz, Lower | 10 |
| Sideband (High-Side LO).......................................................... |  |
| Sideband (Low-Side LO)........................................................... Performance: IF = 3500 MHz, Lower | 12 |
| Downconverter Sideband (High-Side LO).......................................................... | 14 |
| REVISION HISTORY |  |
| 6/2018-Rev. 0 to Rev.A Changes to Table 1............................................................................ | 3 |
| Changes to Table 2, Thermal Resistance Section, and Table 3... Changes to Figure 2.......................................................................... | 4 5 |
| Deleted Table 6 Title Through Table 9 Title; Renumbered Sequentially ..................................................................................... | 24 |
| Changes to Theory of Operation Section.................................... | 25 |
| Changes to Applications Information Section and Figure 83... Added Performance Up to 13 GHz Section and Figure 84 Through Figure 86; Renumbered Sequentially........................... | 26 26 |

| Downconverter Performance: IF = 3500 MHz, Upper Sideband (Low-Side LO)........................................................... | 16 |
| - | - |
| Upconverter Performance: IF Input Frequency (IF IN ) = 100 MHz, Lower Sideband (High-Side LO)........................... | 18 |
| Amplitude and Phase Balance Downconverter: IF = 100 MHz, Lower Sideband (High-Side LO)........................... | 19 |
| Amplitude and Phase Balance Downconverter: IF = 1500 MHz, Lower Sideband (High-Side LO)......................... | 20 |
| Amplitude and Phase Balance Downconverter: IF = 3500 MHz, Lower Sideband (High-Side LO)......................... | 21 |
| IF Bandwidth, Downconverter Performance ......................... | 22 |
| Isolation and Return Loss ......................................................... | 23 |
| Spurious and Harmonics Performance................................... | 24 |
| Theory of Operation ...................................................................... | 25 |
| Applications Information.............................................................. | 26 |
| Performance to 13 GHz............................................................. | 26 |
| Soldering Information and Recommended Land Pattern.... | 30 |
| Evaluation Board Information ................................................. | 31 |
| Outline Dimensions....................................................................... | 32 |
| Ordering Guide .......................................................................... | 32 |
| Added Figure 87 Through Figure 92 ........................................... | 27 |
| Added Figure 93 Through Figure 98 ........................................... | 28 |
| Added Figure 99 Through Figure 104 ......................................... | 29 |
| Added Soldering Information and Recommended Land Pattern |  |
| Section and Figure 105 .................................................................. | 30 |
| Added Note 1 and Note 2, Table 6................................................ | 31 |
| Updated Outline Dimensions....................................................... | 32 |
| Changes to Ordering Guide.......................................................... | 32 |
| 1/2017-Revision 0: Initial Version |  |

## SPECIFICATIONS

Local oscillator (LO) = 15 dBm, intermediate frequency (IF) = 100 MHz, radio frequency (RF) = -10 dBm, and TA = 25°C, unless otherwise noted. All measurements were made as a downconverter with the lower sideband selected (high-side LO) and an external 90° IF hybrid at the IF ports, unless otherwise noted.

## Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| RF RANGE 1 |  | 6 |  | 10 | GHz |
| LO INPUT FREQUENCY RANGE |  | 6 |  | 10 | GHz |
| IF FREQUENCY RANGE |  | DC |  | 3.5 | GHz |
| LO AMPLITUDE |  |  | 15 |  | dBm |
| 6GHzTO10GHzDOWNCONVERTERPERFORMANCE |  |  |  |  |  |
| Conversion Loss |  |  | 8 | 10 | dB |
| Noise Figure |  |  | 8.5 |  | dB |
| Input Third-Order Intercept (IP3) |  |  | 19 |  | dBm |
| Input Power for 1dB Compression (P1dB) |  |  | 10.5 |  | dBm |
| Image Rejection |  | 19 | 23 |  | dBc |
| LO to RF Isolation | Taken without external 90° IF hybrid | 38 | 43 |  | dB |
| LO to IF Isolation | Taken without external 90° IF hybrid |  | 25 |  | dB |
| Phase Balance | Taken without external 90° IF hybrid |  | 5 |  | Degrees |
| Amplitude Balance | Taken without external 90° IF hybrid |  | 0.3 |  | dB |
| 7.1GHzTO8.5GHzDOWNCONVERTERPERFORMANCE |  |  |  |  |  |
| Conversion Loss |  |  | 7.7 | 9.5 | dB |
| Noise Figure |  |  | 8 |  | dB |
| Input IP3 |  |  | 19 |  | dBm |
| Input P1dB |  |  | 10 |  | dBm |
| Image Rejection |  | 21 | 25 |  | dBc |
| LO to RF Isolation | Taken without external 90° IF hybrid | 38 | 43 |  | dB |
| LO to IF Isolation | Taken without external 90° IF hybrid |  | 25 |  | dB |
| Phase Balance | Taken without external 90° IF hybrid |  | 4 |  | Degrees |
| Amplitude Balance | Taken without external 90° IF hybrid |  | 0.3 |  | dB |
| 6 GHzTO 10 GHz UPCONVERTER PERFORMANCE |  |  |  |  |  |
| Conversion Loss |  |  | 7.5 |  | dB |
| Input IP3 |  |  | 18 |  | dBm |
| Sideband Rejection |  |  | 22 |  | dBc |

1  For RF performance from 10 GHz to 13 GHz, see the Performance to 13 GHz section.

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| RF Input Power | 20 dBm |
| LO Input Power | 27 dBm |
| IF1 and IF2 Input Power | 20dBm |
| IF Source or Sink Current | 12mA |
| Maximum Peak Reflow Temperature | 260°C |
| Maximum Junction Temperature (T J ) | 175°C |
| Lifetime at MaximumT J | >1 × 10 6 Hours |
| Moisture Sensitivity Level (MSL) 1 | MSL3 |
| Continuous Power Dissipation,P DISS 2 (T A =85°C, Derate 4.44 mW/°C Above 85°C) | 400mW |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| LeadTemperature Range (Soldering 60 sec) | -65°C to +150°C |
| Electrostatic Discharge (ESD) Sensitivity HumanBodyModel(HBM) | 750V (Class 1B) |
| FieldInducedChargedDeviceModel(FICDM) | 1250V(Class C3) |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection, junction to ambient thermal resistance measured in a one cubic foot sealed enclosure. θJC is the junction to case thermal resistance.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| E-24-1 1 | 175°C | 225 | °C/W |

- 1  See JEDEC standard JESD51-2 for additional information on optimizing the thermal impedance (PCB with 3 × 3 vias).

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 2, 6 to 8, 10, 13, 17 to 24 | NIC | Not Internally Connected. |
| 3, 5, 12, 14, 16 | GND | Ground. See Figure 7 for the GNDinterface schematic. |
| 4 | RF | RF Port. This pin is ac-coupled internally andmatchedto50Ω.SeeFigure 3for the RF interface schematic. |
| 9, 11 | IF1, IF2 | First and Second Quadrature IF Input Pins. For applications that do not require operation to dc, use an off chip dc blocking capacitor. For applications that require operation to dc, these pins must not source or sink more than 12 mAof current because the device may not function or possible device failure mayresult. See Figure5 and Figure 6for the IF1 and IF2 interface schematics. |
| 15 | LO EPAD | LO Port. This pin is dc-coupled and matched to 50 Ω. See Figure 4 for the LO interface schematic. Exposed Pad. The exposed pad must be connected to the GNDpin. |

## INTERFACE SCHEMATICS

<!-- image -->

Figure 3. RF Interface Schematic

<!-- image -->

Figure 4. LO Interface Schematic

<!-- image -->

Figure 5. IF1 Interface Schematic

<!-- image -->

13605-007

Figure 7. GND Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## DOWNCONVERTER PERFORMANCE: IF = 100 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken as an image reject mixer with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 8. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 9. Image Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 10. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 11. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 12. Image Rejection vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 13. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

<!-- image -->

Figure 14. Noise Figure vs. RF Frequency at Various Temperatures

Figure 15. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 16. Noise Figure vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

13605-017

Figure 17. Input P1dB vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

## DOWNCONVERTER PERFORMANCE: IF = 100 MHz, UPPER SIDEBAND (LOW-SIDE LO)

Data taken as an image reject mixer with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 18. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 19. Image Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 20. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 21. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 22. Image Rejection vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 23. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

<!-- image -->

Figure 24. Noise Figure vs. RF Frequency at Various Temperatures

Figure 25. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 26. Noise Figure vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

13605-027

Figure 27. Input P1dB vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

## DOWNCONVERTER PERFORMANCE: IF = 1500 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken as an image reject mixer with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 28. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 29. Image Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 30. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 31. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 32. Image Rejection vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 33. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 34. Noise Figure vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 35. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

## DOWNCONVERTER PERFORMANCE: IF = 1500 MHz, UPPER SIDEBAND (LOW-SIDE LO)

Data taken as an image reject mixer with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 36. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 37. Image Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 38. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 39. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 40. Image Rejection vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 41. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 42. Noise Figure vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 43. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

## DOWNCONVERTER PERFORMANCE: IF = 3500 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken as an image reject mixer with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 44. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 45. Image Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 46. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 47. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 48. Image Rejection vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 49. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 50. Noise Figure vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

13605-051

Figure 51. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

## DOWNCONVERTER PERFORMANCE: IF = 3500 MHz, UPPER SIDEBAND (LOW-SIDE LO)

Data taken as an image reject mixer with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 52. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 53. Image Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 54. Input IP3 vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 55. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 56. Image Rejection vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 57. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 58. Input P1dB vs. RF Frequency at Various Temperatures

<!-- image -->

## UPCONVERTER PERFORMANCE: IF INPUT FREQUENCY (IFIN) = 100 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken as single sideband upconverter with external 90° hybrid at the IF ports, LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 59. Conversion Gain vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 60. Sideband Rejection vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 61. Input IP3 vs. RF Frequency at Various Temperature

<!-- image -->

Figure 62. Conversion Gain vs. RF Frequency at Various LO Powers, TA = 25°C

Figure 63. Sideband Rejection vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 64. Input IP3 vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

## AMPLITUDE AND PHASE BALANCE DOWNCONVERTER: IF = 100 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken at LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 65. Amplitude Balance vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 66. Phase Balance vs. RF Frequency at Various Temperatures

Figure 67. Amplitude Balance vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 68. Phase Balance vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

## AMPLITUDE AND PHASE BALANCE DOWNCONVERTER: IF = 1500 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken at LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 69. Amplitude Balance vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 70. Phase Balance vs. RF Frequency at Various Temperatures

Figure 71. Amplitude Balance vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 72. Phase Balance vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

## AMPLITUDE AND PHASE BALANCE DOWNCONVERTER: IF = 3500 MHz, LOWER SIDEBAND (HIGH-SIDE LO)

Data taken at LO = 15 dBm, unless otherwise noted.

<!-- image -->

Figure 73. Amplitude Balance vs. RF Frequency at Various Temperatures

<!-- image -->

Figure 74. Phase Balance vs. RF Frequency at Various Temperatures

Figure 75. Amplitude Balance vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

Figure 76. Phase Balance vs. RF Frequency at Various LO Powers, TA = 25°C

<!-- image -->

## IF BANDWIDTH, DOWNCONVERTER PERFORMANCE

Data taken as an image reject mixer with an external 90° hybrid, LO = 15 dBm, unless otherwise noted.

Figure 77. Conversion Gain vs. IF Frequency at Various Temperatures, Lower Sideband, LO = 10.5 GHz

<!-- image -->

Figure 78. Conversion Gain vs. IF Frequency at Various Temperatures, Upper Sideband, LO = 8.5 GHz

<!-- image -->

## ISOLATION AND RETURN LOSS

<!-- image -->

Figure 79. Isolation vs. RF Frequency at LO = 15 dBm, TA = 25°C

<!-- image -->

Figure 80. LO Return Loss vs. LO Frequency at Various Temperatures at LO = 15 dBm

Figure 81. IF Return Loss vs. IF Frequency at Various Temperatures, LO = 8.5 GHz at 15 dBm

<!-- image -->

Figure 82. RF Return Loss vs. RF Frequency at Various Temperatures, LO = 8.5 GHz at 15 dBm

<!-- image -->

## SPURIOUS AND HARMONICS PERFORMANCE

LO harmonic isolation, LO = 15 dBm, all values are in dBc measured below the input LO level at the RF port and are positive, unless otherwise noted.

Table 5. NLO Spur at RF Output (RFOUT)

|  | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - |
| LO Frequency (GHz) | 1 | 2 | 3 | 4 |
| 5.5 | 49 | 33 | 52 | 66 |
| 6.5 | 43 | 37 | 63 | 52 |
| 7 | 43 | 43 | 55 | 55 |
| 7.5 | 44 | 55 | 52 | 61 |
| 8.5 | 43 | 59 | 69 | 62 |
| 9.5 | 42 | 61 | 62 | 65 |
| 10.5 | 42 | 72 | 56 | 61 |

## M × N Spurious Output Performance, Downconverter, Lower Sideband (High-Side LO), IF = 100 MHz, TA = 25°C

RF = 9400 MHz at -10 dBm, LO = 9500 MHz at 15 dBm, data taken without external hybrid, and all values are in dBc measured below the IF power level (M × RF) - (N × LO) and are positive, unless otherwise noted.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 | 0 | -13 | +31 | +12 | +39 | +56 |
| 1 | +31 | 0 | +42 | +60 | +62 | +50 |
| 2 | +71 | +57 | +66 | +58 | +70 | +60 |
| 3 | +69 | +70 | +75 | +67 | +74 | +71 |
| 4 | +62 | +68 | +71 | +75 | +85 | +74 |
| 5 | +58 | +61 | +67 | +71 | +77 | +85 |

## M × N Spurious Output Performance, Downconverter, Upper Sideband (Low-Side LO), IF = 100 MHz, TA = 25°C

RF = 7600 MHz at -10 dBm, LO = 7500 MHz at 15 dBm, data taken without external hybrid, and all values are in dBc measured below the IF power level (M × RF) - (N × LO) and are positive, unless otherwise noted.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 | 0 | -10 | +23 | +29 | +46 | +35 |
| 1 | +31 | 0 | +36 | +49 | +68 | +53 |
| 2 | +73 | +51 | +76 | +50 | +75 | +65 |
| 3 | +68 | +74 | +78 | +72 | +78 | +73 |
| 4 | +68 | +71 | +71 | +79 | +87 | +77 |
| 5 | +62 | +68 | +70 | +73 | +77 | +86 |

## M × N Spurious Output Performance, Upconverter, Upper Sideband (Low-Side LO), IFIN = 100 MHz at -10 dBm, TA = 25°C

RFOUT = 7600 MHz, LO = 7500 MHz at 15 dBm, data taken without external hybrid, and all values are in dBc measured below the RFOUT power level (M × IFIN) - (N × LO) and are positive, unless otherwise noted.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 | 0 | 6 | 26 | 24 | 29 | 42 |
| 1 | 78 | 0 | 24 | 30 | 56 | 42 |
| 2 | 89 | 53 | 71 | 67 | 62 | 58 |
| 3 | 88 | 65 | 73 | 67 | 64 | 60 |
| 4 | 88 | 76 | 71 | 66 | 64 | 58 |
| 5 | 86 | 77 | 72 | 68 | 63 | 59 |

## M × N Spurious Output Performance, Upconverter, Lower Sideband (High-Side LO), IFIN = 100 MHz at -10 dBm, TA = 25°C

RFOUT = 9400 MHz, LO = 9500 MHz at 15 dBm, data taken without external hybrid, and all values are in dBc measured below the RFOUT power level (M × IFIN) - (N × LO) and are positive, unless otherwise noted.

|  | N×LO | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  | 0 | 1 | 2 | 3 | 4 | 5 |
| 0 1 2 3 4 | 0 79 87 | 8 0 55 60 77 | 21 25 47 74 73 | 17 48 57 | 26 54 56 | 35 37 59 |
|  | 87 |  |  | 72 | 68 | 61 |
|  | 86 |  |  | 72 | 66 | 61 |
| 5 | 86 | 78 | 74 | 72 | 67 | 60 |

## THEORY OF OPERATION

The HMC520A is a GaAs, MMIC, I/Q mixer in a 24-terminal, RoHS compliant, ceramic LCC package and operates over the -40°C to +85°C temperature range. The EV1HMC520ALC4 evaluation board is also available from Analog Devices, Inc. The HMC520A is a passive, wideband, I/Q MMIC mixer that can be used as either an image reject mixer for receiver operations or as a single sideband upconverter for transmitter operations. The mixer uses two standard double balanced mixer cells and a 90° hybrid fabricated in the GaAs, MESFET process.

With an RF and an LO input frequency range of 6 GHz to 10 GHz and an IF frequency range of dc to 3.5 GHz, the HMC520A is ideal for applications requiring a wide frequency range, excellent RF performance, a simple design with fewer components, and a small PCB footprint. One HMC520A can replace multiple narrow-band mixers in a design. The HMC520A eliminates the need for wire bonding, allowing the use of the surface-mount manufacturing techniques.

The inherent I/Q architecture of the HMC520A offers excellent image rejection and thereby eliminates the need for expensive filtering for unwanted sidebands. The double balanced architecture of the mixer also provides excellent LO to RF isolation and LO to IF isolation, and this architecture reduces the effect of LO leakage to ensure signal integrity. Because the HMC520A is a passive mixer, the HMC520A does not require any dc power sources. The HMC520A offers a lower noise figure compared to an active mixer, ensuring superior dynamic range for high performance and precision applications.

For both upconversion and downconversion, an external 90° hybrid is required. See the Applications Information section for details on interfacing with this external 90° hybrid.

## APPLICATIONS INFORMATION

Figure 83 shows the typical application circuit for the HMC520A. To select the appropriate sideband, an external 90° hybrid is needed. For applications not requiring operation to dc, use an off chip dc blocking capacitor. For applications that require the LO signal at the output to be suppressed, use a bias tee or RF feed as shown in Figure 83. Ensure that the source or sink current used for LO suppression is &lt;12 mA for each IF port to prevent damage to the device. The common-mode voltage for each IF port is 0 V .

To select the upper sideband when using as an upconverter, connect the IF1 pin to the 90° port of the hybrid and connect the IF2 pin to the 0° port of the hybrid. To select the lower sideband, connect the IF1 pin to the 0° port of the hybrid and connect the IF2 pin to the 90° port of the hybrid. The input is from the sum port of the hybrid, and the difference port is 50 Ω terminated.

To select the upper sideband (low-side LO) when using as a downconverter, connect the IF1 pin to the 0° port of the hybrid and connect the IF2 pin to the 90° port of the hybrid. To select the lower sideband (high-side LO), connect the IF1 pin to the 90° port of the hybrid and connect the IF2 pin to the 0° port of the hybrid. The output is from the sum port of the hybrid, and the difference port is 50 Ω terminated.

<!-- image -->

Figure 83. Typical Application Circuit

## PERFORMANCE TO 13 GHz

This section provides test results at a higher frequency to 13 GHz. Board, traces, and connector losses are not de-embedded for all measurements. This performance is typical, though not guaranteed. All measurements were made under the following conditions: LO = 15 dBm, IF = 1.5 GHz, RF = -10 dBm, and TA = 25°C, with an external 90° IF hybrid at the IF ports, unless otherwise noted.

<!-- image -->

Figure 84. Conversion Gain vs. RF Frequency, Downconverter, Lower Sideband (High-Side LO), IF = 1.5 GHz

Figure 85. Image Rejection vs. RF Frequency, Downconverter, Lower Sideband (High-Side LO), IF = 1.5 GHz

<!-- image -->

Figure 86. Input IP3 vs. RF Frequency, Downconverter, Lower Sideband (High-Side LO), IF = 1.5 GHz

<!-- image -->

<!-- image -->

Figure 87. Input P1dB vs. RF Frequency, Downconverter, Lower Sideband (High-Side LO), IF = 1.5 GHz

<!-- image -->

Figure 88. Conversion Gain vs. RF Frequency, Downconverter, Upper Sideband (High-Side LO), IF = 1.5 GHz

Figure 89. Image Rejection vs. RF Frequency, Downconverter, Upper Sideband (High-Side LO), IF = 1.5 GHz

<!-- image -->

Figure 90. Input IP3 vs. RF Frequency, Downconverter, Upper Sideband (High-Side LO), IF = 1.5 GHz

<!-- image -->

13605-191

Figure 91. Input P1dB vs. RF Frequency, Downconverter, Upper Sideband (High-Side LO), IF = 1.5 GHz

<!-- image -->

13605-192

Figure 92. Isolation vs. RF Frequency, LO to RF and LO to IFx

<!-- image -->

<!-- image -->

Figure 93. Isolation vs. RF Frequency, RF to INx

<!-- image -->

Figure 94. RF Return Loss vs. RF Frequency

Figure 95. LO Return Loss vs. RF Frequency

<!-- image -->

Figure 96. IF Return Loss vs. RF Frequency

<!-- image -->

13605-197

Figure 97. Conversion Gain vs. RF Frequency, Upconverter, Lower Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

13605-198

Figure 98. Sideband Rejection vs. RF Frequency, Upconverter, Lower Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

<!-- image -->

Figure 99. Input IP3 vs. RF Frequency, Upconverter, Lower Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

Figure 100. Input P1dB vs. RF Frequency, Upconverter, Lower Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

Figure 101. Conversion Gain vs. RF Frequency, Upconverter, Upper Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

Figure 102. Sideband Rejection vs. RF Frequency, Upconverter, Upper Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

Figure 103. Input IP3 vs. RF Frequency, Upconverter, Upper Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

13605-204

Figure 104. Input P1dB vs. RF Frequency, Upconverter, Upper Sideband, IF = 1.5 GHz, LO Drive = 15 dBm

<!-- image -->

## SOLDERING INFORMATION AND RECOMMENDED LAND PATTERN

Figure 105 shows the recommended land pattern for the HMC520A. The HMC520A is contained in a 24-terminal ceramic LCC package, which has an exposed ground pad. This pad is internally connected to the ground of the chip.

To minimize thermal impedance and ensure electrical performance, solder the pad to the low impedance ground plane on the PCB. To further reduce thermal impedance, stitch the ground planes together on all layers under the pad with vias.

The land pattern on the EV1HMC520ALC4 evaluation board provides a simulated thermal resistance (θJC) of 225°C/W.

Figure 105. Evaluation Board Land Pattern

<!-- image -->

## EVALUATION BOARD INFORMATION

The EV1HMC520ALC4 evaluation PCB used in the application must use RF circuit design techniques. Signal lines must have 50 Ω impedance and connect the package ground leads and exposed pad directly to the ground plane (see Figure 106). Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 106 is available from Analog Devices upon request.

Figure 106. EV1HMC520ALC4 Evaluation PCB Top Layer

<!-- image -->

Table 6. Bill of Materials for the EV1HMC520ALC4 Evaluation PCB

| Quantity | Reference Designator | Description | Part Number |
| - | - | - | - |
| 1 | 109996-1 | PCB, EV1HMC520ALC4 1, 2 | 109996-1 |
| 2 | J1, J2 (RF, LO) | 2.92 mmJohnson SubMiniature Version A (SMA) connectors, SRI Connector Gage | 104935 |
| 2 | J3, J4 (IF1, IF2) | Gold plated SMA, edgemountwith0.02inchpinconnectors, SMAconnectors | 105192 |
| 1 | U1 | Device under test, HMC520ALC4 | HMC520ALC4 |

## OUTLINE DIMENSIONS

<!-- image -->

<!-- image -->

<!-- image -->

Figure 107. 24-Terminal Ceramic Leadless Chip Carrier [LCC] (E-24-1) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC520ALC4 HMC520ALC4TR HMC520ALC4TR-R5 EV1HMC520ALC4 | -40°C to +85°C -40°C to +85°C -40°C to +85°C | 24-Terminal Ceramic Leadless Chip Carrier [LCC] 24-Terminal Ceramic Leadless Chip Carrier [LCC] 24-Terminal Ceramic Leadless Chip Carrier [LCC] Evaluation Board | E-24-1 E-24-1 E-24-1 |

## ORDERING GUIDE

1  The HMC520ALC4, the HMC520ALC4TR, and the HMC520ALC4TR-R5 are RoHS compliant parts.

<!-- image -->

PKG-004840

02-27-2017-B