<!-- lastmod 2018-04-19 -->
<!-- image -->

Data Sheet

## FEATURES

## Downconverter

Conversion loss 7.5 dB typical for 10 GHz to 18 GHz 8.5 dB typical for 18 GHz to 26 GHz LO to RF isolation: 40 dB typical LO to IF isolation 34 dB typical for 10 GHz to 18 GHz 37 dB typical for 18 GHz to 26 GHz RF to IF isolation 20 dB typical for 10 GHz to 18 GHz 31 dB typical for 18 GHz to 26 GHz IP3 18 dBm typical for 10 GHz to 18 GHz 22 dBm typical for 18 GHz to 26 GHz P1dB 9.5 dBm typical for 10 GHz to 18 GHz 12 dBm typical for 18 GHz to 26 GHz IF bandwidth: dc to 8 GHz Passive: no dc bias required Small size: 0.94 mm × 0.59 mm × 0.102 mm

## APPLICATIONS

Point to point radios Point to multipoint radios and very small aperture terminals (VSATs) Test equipment and sensors

Military end use

## GENERAL DESCRIPTION

The HMC260A is a general-purpose, double balanced mixer that can be used as an upconverter or downconverter from 10 GHz to 26 GHz. This miniature monolithic mixer (MMIC) requires no external components or matching circuitry.

## 10 GHz to 26 GHz,

## GaAs, MMIC Fundamental Mixer

[HMC260A](http://www.analog.com/HMC260A-DIE?doc=HMC260A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

The HMC260A provides excellent local oscillator (LO) to radio frequency (RF) and LO to intermediate frequency (IF) suppression due to optimized balun structures. The mixer operates well with LO drive levels of 13 dBm or above. The HMC260A is also available in an SMT format as the HMC260ALC3B.

## [HMC260A](http://www.analog.com/HMC260A-DIE?doc=HMC260A.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Specifications............................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Thermal Resistance ...................................................................... 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |
| Interface Schematics..................................................................... 5 |
| Typical Performance Characteristics ............................................. 6 |
| Downconverter, Upper Sideband, IF = 1000 MHz.................. 6 |
| Upconverter, Upper Sideband, IF = 1000 MHz........................ 8 |

## REVISION HISTORY

4/2018-Revision 0: Initial Version

| Isolation and Return Loss ............................................................9 |  |
| - | - |
| IF Bandwidth .............................................................................. | 11 |
| Spurious Performance ............................................................... | 12 |
| Theory of Operation ...................................................................... | 13 |
| Applications Information.............................................................. | 14 |
| Typical Application Circuit....................................................... | 14 |
| Assembly Diagram..................................................................... | 14 |
| Mounting and Bonding Techniques for Millimeter Wave GaAs MMICs............................................................................................. | 15 |
| Handling Precautions ................................................................ | 15 |
| Mounting..................................................................................... | 15 |
| Wire Bonding.............................................................................. | 15 |
| Outline Dimensions....................................................................... | 16 |
| Ordering Guide .......................................................................... | 16 |

## SPECIFICATIONS

## ELECTRICAL SPECIFICATIONS

TA = 25°C, IF = 1000 MHz, LO drive = 13 dBm, RF frequency range = 10 GHz to 18 GHz, all measurements performed as a downconverter with the upper sideband selected, unless otherwise noted.

Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |  |
| Radio Frequency | RF | 10 |  | 18 | GHz |
| Local Oscillator | LO | 10 |  | 18 | GHz |
| Intermediate Frequency | IF | DC |  | 8 | GHz |
| CONVERSION LOSS |  |  | 7.5 | 11 | dB |
| NOISE FIGURE |  |  | 11 |  | dB |
| ISOLATION |  |  |  |  |  |
| LO to RF |  |  | 40 |  | dB |
| LO to IF |  | 27 | 34 |  | dB |
| RF to IF |  | 13 | 20 |  | dB |
| INPUTTHIRD-ORDER INTERCEPT | IP3 | 13 | 18 |  | dBm |
| INPUT SECOND-ORDER INTERCEPT | IP2 |  | 41 |  | dBm |
| INPUT POWER |  |  |  |  |  |
| 1 dB Compression | P1dB |  | 9.5 |  | dBm |
| RETURN LOSS |  |  |  |  |  |
| RF Port |  |  | 21 |  | dB |
| LO Port |  |  | 20.5 |  | dB |

TA = 25°C, IF = 1000 MHz, LO drive = 13 dBm, RF frequency range = 18 GHz to 26 GHz, all measurements performed as a downconverter with the upper sideband selected, unless otherwise noted.

Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |  |
| Radio Frequency | RF | 18 |  | 26 | GHz |
| Local Oscillator | LO | 18 |  | 26 | GHz |
| Intermediate Frequency | IF | DC |  | 8 | GHz |
| CONVERSION LOSS |  |  | 8.5 | 12 | dB |
| NOISE FIGURE |  |  | 11.5 |  | dB |
| ISOLATION |  |  |  |  |  |
| LO to RF |  |  | 40 |  | dB |
| LO to IF |  | 32 | 37 |  | dB |
| RF to IF |  | 23 | 31 |  | dB |
| INPUTTHIRD-ORDER INTERCEPT | IP3 | 16 | 22 |  | dBm |
| INPUT SECOND-ORDER INTERCEPT | IP2 |  | 48 |  | dBm |
| INPUT POWER |  |  |  |  |  |
| 1 dB Compression | P1dB |  | 12 |  | dBm |
| RETURN LOSS |  |  |  |  |  |
| RF Port |  |  | 9.5 |  | dB |
| LO Port |  |  | 17 |  | dB |

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| RF Input Power | 25 dBm |
| LO Input Power | 27 dBm |
| IF Input Power | 25 dBm |
| IF Source/Sink Current | 3mA |
| Channel Temperature | 175°C |
| Continuous Power Dissipation,P DISS (T A =85°C; Derate5mw/°CAbove85°C) | 260mW |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +85°C |
| Electrostatic Discharge (ESD) Sensitivity Human Body Model (HBM) | 500V |
| Field Induced Charged Device Model (FICDM) | 1000V |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

θJC is the junction to case thermal resistance.

## Table 4. Thermal Resistance

| PackageType | θ JC | Unit |
| - | - | - |
| C-7-4 | 200 | °C/W |

1  See the JESD51-2 JEDEC standard for additional information on optimizing the thermal impedance (a printed circuit board with 3 × 3 vias).

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 4, 5, 7(Die Bottom) | GND | Ground. Connect these pads to RF/dc ground. See Figure 3 for the GNDinterface schematic. |
| 2 | LO | Local Oscillator Port.Thispad is ac-coupledand matchedto50Ω.SeeFigure4fortheLO interface schematic. |
| 3 | RF | Radio Frequency Port.Thispad is ac-coupled andmatchedto50Ω.SeeFigure 5 for the RF interface schematic. |
| 6 | IF | Intermediate Frequency Port. This pad is dc-coupled. For applications not requiring operation to dc, dc block this port externally using a series capacitor with a value selected to pass the necessary IF frequency range. For operation to dc, this pin must not source or sink more than 3 mAof current. Otherwise, the device does not function and may fail. See Figure 6 for the IF interface schematic |

## INTERFACE SCHEMATICS

<!-- image -->

Figure 3. GND Interface Schematic

<!-- image -->

Figure 4. LO Interface Schematic

<!-- image -->

Figure 5. RF Interface Schematic

<!-- image -->

Figure 6. IF Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

## DOWNCONVERTER, UPPER SIDEBAND, IF = 1000 MHz

<!-- image -->

Figure 7. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

<!-- image -->

Figure 8. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

Figure 9. Input IP2 vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

<!-- image -->

Figure 10. Conversion Gain vs. RF Frequency at Various LO Powers

<!-- image -->

16585-011

Figure 11. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 12. Input IP2 vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

Figure 13. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

Figure 14. Noise Figure vs. RF Frequency

<!-- image -->

Figure 15. Input P1dB vs. RF Frequency at Various LO Powers

<!-- image -->

<!-- image -->

## UPCONVERTER, UPPER SIDEBAND, IF = 1000 MHz

16585-016

<!-- image -->

Figure 16. Conversion Gain vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

<!-- image -->

Figure 17. Input IP3 vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

<!-- image -->

Figure 18. Input P1dB vs. RF Frequency at Various Temperatures, LO Drive = 13 dBm

<!-- image -->

Figure 19. Conversion Gain vs. RF Frequency at Various LO Powers

Figure 20. Input IP3 vs. RF Frequency at Various LO Powers

<!-- image -->

Figure 21. Input P1dB vs. RF Frequency at Various LO Powers

<!-- image -->

## ISOLATION AND RETURN LOSS

<!-- image -->

Figure 22. LO to RF Isolation vs. LO Frequency at Various Temperatures

<!-- image -->

Figure 23. LO to IF Isolation vs. LO Frequency at Various Temperatures

<!-- image -->

Figure 24. RF to IF Isolation vs. RF Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Figure 25. LO to RF Isolation vs. LO Frequency at Various LO Drives

Figure 26. LO to IF Isolation vs. LO Frequency at Various LO Drives

<!-- image -->

Figure 27. RF to IF Isolation vs. RF Frequency at Various LO Drives

<!-- image -->

<!-- image -->

<!-- image -->

Figure 28. LO Return Loss vs. LO Frequency

Figure 29. RF Return Loss vs. RF Frequency

<!-- image -->

Figure 30. IF Return Loss vs. IF Frequency

<!-- image -->

## IF BANDWIDTH

<!-- image -->

Figure 31. Conversion Gain vs. IF Frequency at Various Temperatures, LO Frequency = 18 GHz

<!-- image -->

Figure 32. Input IP3 vs. IF Frequency at Various Temperatures, LO Frequency = 18 GHz

Figure 33. Conversion Gain vs. IF Frequency at Various LO Drives, LO Frequency = 18 GHz

<!-- image -->

<!-- image -->

Figure 34. Input IP3 vs. IF Frequency at Various LO Drives, LO Frequency = 18 GHz

<!-- image -->

## [HMC260A](http://www.analog.com/HMC260A-DIE?doc=HMC260A.pdf)

## SPURIOUS PERFORMANCE

Mixer spurious products are measured in dBc from the IF output power level. Spurious values are (M × RF) - (N × LO). N/A means not applicable.

## Downconverter, M × N Spurious Outputs, IF = 1000 MHz

RF frequency = 21 GHz and RF input power = -10 dBm. LO frequency = 22 GHz and LO input power = 13 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×RF | 0 | N/A | 12 | 29 | N/A | N/A |
| M×RF | 1 | 27 | 0 | 89 | 84 | N/A |
| M×RF | 2 | 86 | 91 | 63 | 90 | 85 |
| M×RF | 3 | N/A | 87 | 89 | 73 | 90 |
| M×RF | 4 | N/A | N/A | 88 | 91 | 91 |

## Upconverter, M × N Spurious Outputs, IF = 1000 MHz

RF frequency = 21 GHz and RF input power = -10 dBm. LO frequency = 22 GHz and LO input power = 13 dBm.

|  |  | N×LO | N×LO | N×LO | N×LO | N×LO |
| - | - | - | - | - | - | - |
|  |  | 0 | 1 | 2 | 3 | 4 |
| M×IF | -4 | 88 | 84 | 73 | N/A | N/A |
| M×IF | -3 | 80 | 84 | 73 | N/A | N/A |
| M×IF | -2 | 58 | 83 | 71 | N/A | N/A |
| M×IF | -1 | 19 | 0 | 32 | N/A | N/A |
| M×IF | 0 | N/A | 5 | 11 | N/A | N/A |
| M×IF | +1 | 19 | 0 | 31 | N/A | N/A |
| M×IF | +2 | 57 | 82 | 70 | N/A | N/A |
| M×IF | +3 | 80 | 81 | 72 | N/A | N/A |
| M×IF | +4 | 88 | 79 | 72 | N/A | N/A |

## THEORY OF OPERATION

The HMC260A is a general-purpose, double balanced mixer that can be used as an upconverter or a downconverter from 10 GHz to 26 GHZ.

When used a downconverter, the HMC260A downconverts RF values between 10 GHz and 26 GHz to IF values between dc and 8 GHz.

When used as an upconverter, the mixer upconverts IF values between dc and 8 GHz to RF values between 10 GHz and 26 GHz.

The mixer performs well with LO drive values of 13 dBm or above, and the device provides excellent LO to RF and LO to IF suppression due to optimized balun structures.

<!-- image -->

## APPLICATIONS INFORMATION

## TYPICAL APPLICATION CIRCUIT

Figure 35 shows the typical application circuit for theHMC260A. The HMC260A is a passive device and does not require any external components. The LO and RF pins are internally dc-coupled. When IF operation is not required until dc, it is recommended to use an ac-coupled capacitor at the IF port.

Figure 35. Typical Application Circuit

<!-- image -->

Figure 36. Assembly Diagram

<!-- image -->

## ASSEMBLY DIAGRAM

## MOUNTING AND BONDING TECHNIQUES FOR MILLIMETER WAVE GAAS MMICS

Attach the die directly to the ground plane eutectically or with conductive epoxy.

To bring RF to and from the chip, use 50 Ω microstrip transmission lines on 0.127 mm (5 mil) thick alumina thin film substrates (see Figure 37).

Figure 37. Routing RF Signals

<!-- image -->

If 0.254 mm (10 mil) thick alumina thins film substrates must be used, raise the die by 0.150 mm (6 mil) so that the surface of the die is coplanar with the surface of the substrate.

One way to accomplish this configuration is to attach the 0.102 mm (4 mil) thick die to a 0.150 mm (6 mil) thick molybdenum heat spreader (moly-tab), which is then attached to the ground plane (see Figure 38).

Figure 38. Routing RF Signals (Raised)

<!-- image -->

Bring microstrip substrates as close to the die as possible to minimize ribbon bond length. Typical die to substrate spacing is 0.075 mm (3 mil). Gold ribbon of a 0.075 mm (3 mil) width and a minimal length of &lt;0.31 mm (&lt;12 mil) is recommended to minimize inductance on the RF, LO, and IF ports.

## HANDLING PRECAUTIONS

To avoid permanent damage, adhere to the precautions discussed in the following sections.

## Storage

All bare die ship in either waffle or gel-based ESD protective containers, and are then sealed in an ESD protective bag. After opening the sealed ESD protective bag, all die must be stored in a dry nitrogen environment.

## Cleanliness

Handle the chips in a clean environment. Never use liquid cleaning systems to clean the chip.

## Static Sensitivity

Follow ESD precautions to protect against ESD strikes.

## Transients

Suppress instrument and bias supply transients while bias is applied. To minimize inductive pickup, use shielded signal and bias cables.

## General Handling

Only handle the chip on the edges using a vacuum collet or with a sharp pair of bent tweezers. Because the surface of the chip has fragile air bridges, never touch the surface of the chip with a vacuum collet, tweezers, or fingers.

## MOUNTING

The chip is back metallized and can be die mounted with gold/tin (Au/Sn) eutectic performs, or with electrically conductive epoxy. The mounting surface must be clean and flat.

## Eutectic Die Attach

It is best to use an 80% Au/20% Sn preform with a work surface temperature of 255°C and a tool temperature of 265°C. When hot 90% nitrogen/10% hydrogen gas is applied, maintain tool tip temperature at 290°C. Do not expose the chip to a temperature greater than 320°C for more than 20 sec. No more than 3 sec of scrubbing is required for attachment.

## Epoxy Die Attach

Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fillet is observed around the perimeter of the chip after placing it into position. Cure the epoxy per the schedule provided by the manufacturer.

## WIRE BONDING

RF bonds made with 3 mil × 0.5 mil gold ribbon are recommended for the RF ports. These bonds must be thermsonically bonded with a force of 40 g to 60 g. DC bonds of 0.025 mm (1 mil) diameter, thermosoncially bonded, are recommended. Create ball bonds with a force of 40 g to 50 g and wedge bonds with a force of 18 g to 22 g. Create all bonds with a nominal stage temperature of 150°C. Apply a minimum amount of ultrasonic energy to achieve reliable bonds. Keep all bonds as short as possible, preferably less than 0.31 mm (12 mil).

<!-- image -->

## OUTLINE DIMENSIONS

Figure 39. 7-Pad Bare Die [CHIP] (C-7-4)

<!-- image -->

Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC260A | -55°C to +85°C | 7-Pad Bare Die [CHIP] | C-7-4 |
| HMC260A-SX | -55°C to +85°C | 7-Pad Bare Die [CHIP] | C-7-4 |

## ORDERING GUIDE

1  The HMC260A is an RoHS Compliant Part.

<!-- image -->