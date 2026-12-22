<!-- lastmod 2017-07-28 -->
<!-- image -->

Data Sheet

## FEATURES

Conversion loss: 7 dB LO to RF and IF isolation: 40 dB Input IP3: 17 dBm RoHS compliant, 24-terminal, 4 mm × 4 mm LCC package

## APPLICATIONS

Microwave and very small aperture terminal (VSAT) radios Test equipment

Military electronic warfare (EW); electronic countermeasure (ECM); and command, control, communications and intelligence (C3I)

## GENERAL DESCRIPTION

The HMC129ALC4 is a general-purpose, double-balanced monolithic microwave integrated circuit (MMIC) mixer housed in a leadless Pb-free, RoHS compliant LCC package, that can be used as an upconverter or downconverter in the 4 GHz to 8 GHz band. The HMC129ALC4 is ideally suited for applications where small size, no dc bias, and consistent IC performance are required. This mixer can operate over a wide LO drive input of 9 dBm to

## 4 GHz to 8 GHz GaAs MMIC Double-Balanced Mixer

[HMC129ALC4](http://www.analog.com/hmc129alc4?doc=hmc129alc4.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

18 dBm. It performs equally well as a biphase modulator or demodulator. The HMC129ALC4 eliminates the need for wire bonding, allowing use of surface-mount manufacturing techniques.

## [HMC129ALC4](http://www.analog.com/hmc129alc4?doc=hmc129alc4.pdf)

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

## REVISION HISTORY

7/2017-Revision 0: Initial Version

| Downconverter Performance ......................................................6 |
| - |
| Upconverter Performance............................................................8 |
| Isolation and Return Loss ............................................................9 |
| IF Bandwidth-Downconverter............................................... 11 |
| IF Bandwidth-Upconverter.................................................... 12 |
| Spurious and Harmonics Performance................................... 13 |
| Theory of Operation ...................................................................... 14 |
| Applications Information.............................................................. 15 |
| Typical Application Circuit....................................................... 15 |
| Evaluation PCB Information .................................................... 15 |
| Outline Dimensions....................................................................... 16 |
| Ordering Guide .......................................................................... 16 |

## SPECIFICATIONS

TA = 25°C, IF = 100 MHz, LO = 15 dBm, upper side band. All measurements performed as a downconverter, unless otherwise noted, on the evaluation printed circuit board (PCB).

Table 1.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| FREQUENCY |  |  |  |  |
| RF Pin | 4 |  | 8 | GHz |
| IF Pin | DC |  | 3 | GHz |
| LO Pin | 4 |  | 8 | GHz |
| LO DRIVE LEVEL | 9 | 15 | 18 | dBm |
| RADIO FREQUENCY (RF) PERFORMANCE |  |  |  |  |
| Downconverter |  |  |  |  |
| Conversion Loss |  | 7 | 9 | dB |
| Single Sideband (SSB) Noise Figure |  | 7 |  | dB |
| Input Third-Order Intercept (IIP3) | 15 | 17 |  | dBm |
| Input 1 dB Compression Point (IP1dB) |  | 10 |  | dBm |
| Input Second-Order Intercept (IIP2) |  | 50 |  | dBm |
| RF to IF Isolation |  | 20 |  | dB |
| LO to RF Isolation |  | 40 |  | dB |
| LO to IF Isolation | 35 | 40 |  | dB |
| Upconverter |  |  |  |  |
| Conversion Loss |  | 7 |  | dB |
| Input Third-Order Intercept (IIP3) |  | 17 |  | dBm |
| Input 1 dB Compression Point (IP1dB) |  | 7 |  | dBm |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| RF Input Power | 25 dBm |
| LO Input Power | 27 dBm |
| IF Input Power | 25 dBm |
| IF Source/Sink Current | 6mA |
| Reflow Temperature | 260°C |
| Maximum Junction Temperature | 175°C |
| Continuous Power Dissipation, P DISS (T A =85°C,Derate5mW/°CAbove85°C) | 450mW |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Electrostatic Discharge (ESD) Sensitivity |  |
| HumanBodyModel(HBM) | 250V |
| Field Induced Charged Device Model (FICDM) | 500V |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to PCB design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection junction to ambient thermal resistance measured in a one cubic foot sealed enclosure. θJC is the junction to case thermal resistance.

## Table 3. Thermal Resistance

| PackageType | θ JA | θ JC | Unit |
| - | - | - | - |
| E-24-1 1 | 120 | 200 | °C/W |

1  Test Condition 1: JEDEC standard JESD51-2.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

13882-002

Figure 2. Pin Configuration

<!-- image -->

Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 5, 6, 7, 11 to 14, 18 to 24 | NIC | Not Internally Connected. These pins can be connected to RF/dc ground. Performance is not affected. |
| 2, 4, 8, 10, 15, 17 | GND | Ground. These pins and package bottom must be connect to RF/dc ground. |
| 3 | RF | Radio Frequency Port. This pin is ac-coupled and matched to 50 Ω. |
| 9 | IF | Intermediate Frequency Port. This pin is dc-coupled. For applications not requiring operation to dc, dc block this port externally using a series capacitor of a value chosen to pass the necessary IF frequency range. For operation to dc, this pin must not source/sink more than 6 mAof current or die malfunction and possible die failure may result. |
| 16 | LO EPAD | Local Oscillator Port. This pin is dc-coupled and matched to 50 Ω. Exposed Pad. The exposed pad must be connected to RF/dc ground. |

## INTERFACE SCHEMATICS

Figure 4. LO Interface Schematic

<!-- image -->

Figure 6. RF Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## DOWNCONVERTER PERFORMANCE

Downconverter performance at IF = 100 MHZ, upper sideband (low-side LO).

<!-- image -->

Figure 7. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 8. Input IP3 vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 9. Noise Figure vs. RF Frequency at 25°C, LO = 15 dBm

Figure 10. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 11. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## Downconverter P1dB and IP2

IF = 100 MHZ, upper sideband (low-side LO).

<!-- image -->

Figure 12. Input P1dB vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 13. Input IP2 vs. RF Frequency at Various Temperatures, LO = 15 dBm

Figure 14. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 15. Input IP2 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## UPCONVERTER PERFORMANCE

Upconverter performance at IF = 100 MHZ, upper sideband.

<!-- image -->

Figure 16. Conversion Gain vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 17. Input IP3 vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 18. Input P1dB vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 19. Conversion Gain vs. RF Frequency at Various LO Power Levels, TA = 25°C

Figure 20. Input IP3 vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 21. Input P1dB vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## ISOLATION AND RETURN LOSS

Downconverter performance at IF = 100 MHZ, upper sideband.

<!-- image -->

Figure 22. LO to RF Isolation vs. LO Frequency at Various Temperatures, LO = 15 dBm

Figure 23. LO to IF Isolation vs. LO Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 24. RF to IF Isolation vs. RF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

13882-025

<!-- image -->

Figure 25. LO to RF Isolation vs. LO Frequency at Various LO Power levels, TA = 25°C

Figure 26. LO to IF Isolation vs. LO Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 27. RF to IF Isolation vs. RF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

<!-- image -->

Figure 28. LO Return Loss vs. LO Frequency at 25°C, LO = 15 dBm

Figure 29. RF Return Loss vs. RF Frequency at 25°C, LO = 6 GHz, 15 dBm

<!-- image -->

Figure 30. IF Return Loss vs. IF Frequency at 25°C, LO = 6 GHz, 15 dBm

<!-- image -->

## IF BANDWIDTH-DOWNCONVERTER

Upper sideband, LO frequency = 6 GHz

<!-- image -->

Figure 31. Conversion Gain vs. IF Frequency at Various Temperatures, LO = 15 dBm

Figure 32. Input IP3 vs. IF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 33. Conversion Gain vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

13882-034

Figure 34. Input IP3 vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## IF BANDWIDTH-UPCONVERTER

Upper sideband, LO frequency = 6 GHz.

<!-- image -->

Figure 35. Conversion Gain vs. IF Frequency at Various Temperatures, LO = 15 dBm

<!-- image -->

Figure 36. Input IP3 at vs. IF Frequency at Various Temperatures, LO = 15 dBm

Figure 37. Conversion Gain vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

Figure 38. Input IP3 vs. IF Frequency at Various LO Power Levels, TA = 25°C

<!-- image -->

## SPURIOUS AND HARMONICS PERFORMANCE

Mixer spurious products are measured in dBc from the IF output power level. N/A means not applicable.

## Downconverter M × N Spurious Outputs

Spur values are (M × RF) - (N × LO).

RF = 6.1GHz at -10 dBm , LO = 6 GHz at 15 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×RF | 0 | N/A | 7 | 34 | 30 | 53 |
| M×RF | 1 | 13 | 0 | 34 | 46 | 72 |
| M×RF | 2 | 85 | 66 | 68 | 65 | 88 |
| M×RF | 3 | 86 | 89 | 87 | 74 | 80 |
| M×RF | 4 | 84 | 85 | 89 | 92 | 101 |

## Upconverter M × N Spurious Outputs

Spur values are (M × IF) + (N × LO).

IF = 100 MHz at -10 dBm, LO = 6 GHz at 15 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×IF | 0 | N/A | 24 | 15 | 29 | 39 |
| M×IF | 1 | 74 | 0 | 30 | 39 | 53 |
| M×IF | 2 | 103 | 67 | 61 | 72 | 84 |
| M×IF | 3 | 102 | 64 | 85 | 88 | 85 |
| M×IF | 4 | 101 | 93 | 93 | 89 | 86 |

## THEORY OF OPERATION

The HMC129ALC4 is a general-purpose, double-balanced mixer that can be used as an upconverter or a downconverter from 4 GHz to 8 GHz.

When used as a downconverter, the HMC129ALC4 downconverts radio frequencies (RF) between 4 GHz and 8 GHz to intermediate frequencies (IF) between dc and 3 GHz.

When used as an upconverter, the mixer upconverts intermediate frequencies between dc and 3 GHz to radio frequencies between 4 GHz and 8 GHz.

## APPLICATIONS INFORMATION TYPICAL APPLICATION CIRCUIT

Figure 39 shows the typical application circuit for the HMC129ALC4. The HMC129ALC4 is a passive device and does not require any external components. The LO pin is internally ac-coupled. The RF and IF pins are internally dc-coupled. When IF operation to dc is not required, using an external series capacitor is recommended, of a value chosen to pass the necessary IF frequency range. When IF operation to dc is required, do not exceed the IF source and sink current rating specified in the Absolute Maximum Ratings section.

Figure 39. Typical Application Circuit

<!-- image -->

Figure 40. Evaluation PCB Top Layer

<!-- image -->

## EVALUATION PCB INFORMATION

Use RF circuit design techniques for the circuit board used in the application. Ensure that signal lines have 50 Ω impedance, and connect the package ground leads and the exposed pad directly to the ground plane (see Figure 40). Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 40 is available from Analog Devices, Inc., upon request.

Table 5. List of Materials for Evaluation PCB EV1HMC129ALC4

| Item | Description |
| - | - |
| J1 to J3 | PCB mount SMAconnector |
| U1 | HMC129ALC4 |
| PCB 1 | 109726 evaluation board on Rogers 4350 |

- 1  109726 is the raw bare PCB identifier. Reference EV1HMC129ALC4 when ordering the complete evaluation PCB.

13882-040

## OUTLINE DIMENSIONS

<!-- image -->

<!-- image -->

Figure 41. 24-Terminal Ceramic Leadless Chip Carrier (LCC)

<!-- image -->

(E-24-1)

Dimensions shown in millimeters

| Model 1 | Temperature Range | MSLRating 2 | Package Description | Package Option | Branding |
| - | - | - | - | - | - |
| HMC129ALC4 | -40°C to +85°C | 3 | 24-Terminal Ceramic LCC | E-24-1 | H129A XXXX |
| HMC129ALC4TR | -40°C to +85°C | 3 | 24-Terminal Ceramic LCC | E-24-1 | H129A XXXX |
| HMC129ALC4TR-R5 | -40°C to +85°C | 3 | 24-Terminal Ceramic LCC | E-24-1 | H129A XXXX |
| EV1HMC129ALC4 |  |  | Evaluation PCB Assembly |  |  |

## ORDERING GUIDE

1  The HMC129ALC4, HMC129ALC4TR, and HMC129ALC4TR-R5 are RoHS compliant.

2  The peak reflow temperature is 260°C. See the Absolute Maximum Ratings section, Table 2.

<!-- image -->

PKG-004840

02-27-2017-B