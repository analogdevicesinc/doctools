<!-- lastmod 2018-05-03 -->
<!-- image -->

Data Sheet

## FEATURES

Low noise figure: 1.8 dB P1dB output power: 14.5 dBm PSAT output power: 17.5 dBm High gain: 15 dB Output IP3: 29 dBm Supply voltage: VDD = 7 V at 70 mA 50 Ω matched input/output (I/O)

32-lead, 5 mm × 5 mm LFCSP package: 25 mm 2

## APPLICATIONS

Test instrumentation High linearity microwave radios VSAT and SATCOM Military and space

## GENERAL DESCRIPTION

The HMC1049LP5E is a GaAs MMIC low noise amplifier (LNA) that operates between 0.3 GHz and 20 GHz. This LNA provides 15 dB of small signal gain, 1.8 dB noise figure, and an IP3 output of 29 dBm, yet requires only 70 mA from a 7 V supply. The P1dB output power of 14.5 dBm enables the LNA to function as a local oscillator (LO) driver for balanced, I/Q, or

## GaAs, pHEMT, MMIC, Low Noise

## Amplifier, 0.3 GHz to 20 GHz

[HMC1049LP5E](http://www.analog.com/HMC1049LP5E?doc=HMC1049LP5E.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

image rejection mixers. VDD can also be applied to Pin 21, although Pin 21 requires a bias tee with VDD = 4 V . The HMC1049LP5E amplifier I/Os are internally matched to 50 Ω, and the device is supplied in a compact, leadless 5 mm × 5 mm LFCSP package.

## HMC1049LP5E

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings ....................................................... 4 |
| ESD Caution.................................................................................. 4 |
| REVISION HISTORY 5/2018-Rev. Ato Rev. B Changed HMC1049 to HMC1049LP5E.....................Throughout Changes to Features Section and General Description Section. 1 Change to Figure 27 Caption and Figure 28 Caption................ 10 Updated Outline Dimensions....................................................... 14 Changes to Ordering Guide.......................................................... 14 |
| 11/2014-Rev. 01.1213 to Rev.A This Hittite Microwave Products data sheet has |
| been reformatted to meet the styles and standards of Analog Devices, Inc. |

Pin Configuration and Function Descriptions  ..............................5

Interface Schematics .....................................................................6

Typical Performance Characteristics ..............................................7

Evaluation Printed Circuit Board  ................................................. 12

Packaging and Ordering Information ......................................... 14

Outline Dimensions  ................................................................... 14

Ordering Guide .......................................................................... 14

Updated Format  ..................................................................  Universal

Changes to General Description .....................................................  1

Change to Table 2, Thermal Resistance Parameter Column .......  4

Added Figure 2...................................................................................  5

Changes to Table 4  .............................................................................  5

Moved Figure 3 to Figure 9 to Interface Schematics Section ......  6

Change to Figure 8 and Figure 9 .....................................................  6

Changes to Figure 36  ...................................................................... 13

Added Ordering Guide Section  .................................................... 15

## SPECIFICATIONS

TA = 25°C, VDD = 7 V, IDD = 70 mA 1 .

## Table 1.

| Parameter | Typ | Max | Typ | Max | Typ | Max | Unit |
| - | - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 1 |  | 14 |  | 20 | GHz |
| GAIN | 16.5 |  | 15 |  | 13 |  | dB |
| Gain Variation Over Temperature | 0.006 |  | 0.019 |  | 0.017 |  | dB/°C |
| NOISE FIGURE | 2.5 | 3.5 | 1.8 | 2.5 | 2.7 | 4.0 | dB |
| RETURN LOSS |  |  |  |  |  |  |  |
| Input | 15 |  | 13 |  | 14 |  | dB |
| Output | 8 |  | 15 |  | 13 |  | dB |
| OUTPUT |  |  |  |  |  |  |  |
| Output Power for 1 dB Compression (P1dB) | 15 |  | 14.5 |  | 13 |  | dBm |
| Saturated (P SAT ) | 18 |  | 17.5 |  | 16 |  | dBm |
| Output Third-Order Intercept (IP3) 2 | 31 |  | 29 |  | 26 |  | dBm |
| TOTAL SUPPLY CURRENT | 70 |  | 70 |  | 70 |  | mA |

## ABSOLUTE MAXIMUM RATINGS

## Table 2.

| Parameter | Rating |
| - | - |
| Drain Bias Voltage (V DD ) | 10V |
| Drain Bias Voltage (RF Out/V DD ) | 7V |
| RF Input Power | 18 dBm |
| Gate Bias Voltage,V GG | -2V to +0.2V |
| Channel Temperature | 175°C |
| Continuous P DISS (T = 85°C) (Derate 37.1 mW/°C Above 85°C) | 3.34W |
| Thermal Resistance (Channel to Ground Paddle) | 26.9°C/W |
| Temperature |  |
| Storage Temperature | -65°C to +150°C |
| Operating Temperature | -40°C to +85°C |
| ESD Sensitivity (HBM) | Class 1A |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

| Table 3. Typical Supply Current vs.V DD | Table 3. Typical Supply Current vs.V DD |
| - | - |
| V DD (V) | I DD 1 (mA) |
| 5 | 70 |
| 6 | 70 |
| 7 | 70 |

1 Adjust VGG to achieve IDD = 70 mA.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

16798-004

<!-- image -->

Figure 2. Pin Configuration Diagram

| Pin No. | Mnemonic | Description 1 |
| - | - | - |
| 1, 3, 6to 12, 14, 17 to 20, 23 to 29, 31, 32 | NC | No Connect. These pins are not connected internally; however, all data was measured with these pins connected to RF/dc ground externally (see the Typical Performance Characteristics section for data plots). |
| 5 | RFIN | RF Input. This pin is dc-coupled and matched to 50 Ω. |
| 2 | V DD | Power Supply Voltage for the Amplifier. External bypass capacitors (100 pF and 0.01 μF) are required. |
| 30 | ACG1 | Low Frequency Termination. An external bypass capacitor of 100 pF is required. |
| 21 | RFOUT/V DD | RF Output/Alternate Power Supply Voltage for the Amplifier. An external bias tee is required when used as alternativeV DD . This pin is dc-coupled and matched to 50 Ω. |
| 15, 16 | ACG2, ACG3 | LowFrequencyTermination. External bypass capacitors of 100 pF are required. |
| 13 | V GG | Gate Control for Amplifier. Adjust the voltage to achieve I DD = 70 mA. External bypass capacitors of 100 pF, 0.01 μF, and 4.7μF are required. |
| 4, 22 | GND | Ground. Connect Pin 4 and Pin 22 to RF/dc ground. |
| 0 | EP | Exposed Pad. The exposed ground paddle must be connected to RF/dc ground. |

## Table 4. Pin Function Descriptions

1 See the Interface Schematics section for pin interfaces.

## INTERFACE SCHEMATICS

<!-- image -->

<!-- image -->

<!-- image -->

Figure 5. RFIN Interface

<!-- image -->

<!-- image -->

Figure 7. ACG2 and ACG3 Interface

<!-- image -->

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

Data taken with VDD applied to Pin 2, VDD = 7 V.

<!-- image -->

Figure 10. Broadband Gain and Return Loss

<!-- image -->

Figure 11. Gain vs. Temperature

<!-- image -->

Figure 12. Input Return Loss vs. Temperature

<!-- image -->

Figure 13. Output Return Loss vs. Temperature

Figure 14. Noise Figure vs. Temperature

<!-- image -->

Figure 15. Noise Figure vs. Temperature, Low Frequency

<!-- image -->

## HMC1049LP5E

<!-- image -->

Figure 16. Noise Figure vs. VDD

Figure 17. Noise Figure vs. IDD

<!-- image -->

Figure 18. Output IP3 vs. Temperature

<!-- image -->

## Data Sheet

<!-- image -->

Figure 19. P1dB vs. Temperature

<!-- image -->

Figure 20. PSAT vs. Temperature

<!-- image -->

<!-- image -->

16798-049

<!-- image -->

Figure 23. Reverse Isolation vs. Temperature

Figure 24. Power Compression at 2 GHz

<!-- image -->

Figure 25. Power Compression at 10 GHz

<!-- image -->

Figure 26. Power Compression at 18 GHz

<!-- image -->

16798-053

Figure 27. Gain, PSAT, and Noise Figure vs. VDD at 12 GHz

<!-- image -->

Figure 28. Gain, PSAT, and Noise Figure vs. IDD at 12 GHz

<!-- image -->

16798-054

Data taken with VDD applied to the bias tee at Pin 21.

<!-- image -->

Figure 29. Broadband Gain and Return Loss, VDD = 4 V, Supply to Bias Tee

<!-- image -->

Figure 30. Gain vs. Temperature, VDD = 4 V, Supply to Bias Tee

<!-- image -->

Figure 31. Noise Figure vs. Temperature, VDD = 4 V, Supply to Bias Tee

<!-- image -->

Figure 32. Output IP3 vs. Temperature, VDD = 4 V, Supply to Bias Tee

Figure 33. P1dB vs. Temperature, VDD = 4 V, Supply to Bias Tee

<!-- image -->

Figure 34. PSAT vs. Temperature, VDD = 4 V, Supply to Bias Tee

<!-- image -->

## EVALUATION PRINTED CIRCUIT BOARD

<!-- image -->

16798-065

Figure 35. Evaluation Board Layout

<!-- image -->

Figure 36. Evaluation Board Schematic

## Data Sheet

Table 5. List of Materials for Evaluation PCB

| Item | Description |
| - | - |
| J1, J2, J5, J6 | PCB mount SMA RF connector |
| J3, J4 | DC pins |
| C1 to C4 | 100 pF capacitor, 0402 package |
| C5 to C7 | 10000 pF capacitor, 0402 package |
| C8, C9 | 4.7 μF capacitor, tantalum |
| U1 | HMC1049LP5E |
| PCB 1 | 600-00541-00-1 evaluation PCB |

## HMC1049LP5E

The circuit board used in the application should use RF circuit design techniques. Signal lines should have 50 Ω impedance; connect the package ground leads and exposed paddle directly to the ground plane. Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown is available from Analog Devices, Inc., upon request.

## PACKAGING AND ORDERING INFORMATION

## OUTLINE DIMENSIONS

PKG-004898

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-220-VHHD-4.

Figure 37. 32-Lead Lead Frame Chip Scale Package [LFCSP] 5 mm × 5 mm and 0.85 mm Package Height (HCP-32-1)

Dimensions shown in millimeters

| Model 1 | Temperature Range | Lead Finish | Moisture Sensitivity Level (MSL) Rating 2 | Package Description | Ordering Quantity | Package Option |
| - | - | - | - | - | - | - |
| HMC1049LP5E | -40°C to +85°C | 100% matte Sn | MSL1 | 32-Lead LFCSP | 500 | HCP-32-1 |
| HMC1049LP5ETR | -40°C to +85°C | 100% matte Sn | MSL1 | 32-Lead LFCSP, 7'Tape and Reel |  | HCP-32-1 |
| EVAL01-HMC1049LP5 |  |  |  | Evaluation Board |  |  |

## ORDERING GUIDE

1  All models are RoHS Compliant Parts.

2  MSL1 rating indicates a maximum peak reflow temperature of 260°C.

<!-- image -->

03-09-2017-B