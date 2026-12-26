<!-- lastmod 2018-01-23 -->
<!-- image -->

Data Sheet

## FEATURES

Noise figure: 1.6 dB typical Small signal gain: 20 dB typical P1dB output power: 16 dBm typical Supply voltage: 3.5 V at 80 mA typical Output IP3: 28 dBm typical 50 Ω matched input/output Self biased with optional bias control for quiescent drain current (IDQ) reduction with no radio frequency (RF) applied

Die size: 1.33 mm × 1.04 mm × 0.102 mm

## APPLICATIONS

Point to point radios Point to multipoint radios Military and space Test instrumentation Industrial scientific and medical (ISM) radio band Unlicensed national information infrastructure (UNII) Wireless communication service (WCS)

## GENERAL DESCRIPTION

The HMC902 is a gallium arsenide (GaAs), pseudomorphic (pHEMT) monolithic microwave integrated circuit (MMIC), low noise amplifier (LNA), which is self biased with optional bias control for IDQ reduction. The HMC902 operates between 5 GHz and 11 GHz. This LNA provides 20 dB of small signal gain, 1.6 dB noise figure, and output IP3 of 28 dBm, requiring only 80 mA from a 3.5 V supply. The P1dB output power of

## 5 GHz to 11 GHz GaAs, pHEMT, MMIC,

## Low Noise Amplifier

[HMC902](http://www.analog.com/HMC902-die?doc=HMC902-die.pdf)

## FUNCTIONAL BLOCK DIAGRAM HMC902

Figure 1.

<!-- image -->

16 dBm enables the LNA to function as a local oscillator (LO) driver for balanced, I/Q, or image rejection mixers. The HMC902 also features inputs/outputs that are matched to 50 Ω for ease of integration into multichip modules (MCMs). All data is taken with the HMC902 in a 50 Ω test fixture connected via two 0.025 mm (1 mil) diameter wire bonds of 0.31 mm (12 mil) length.

## HMC902

| TABLE OF CONTENTS Features .............................................................................................. 1 | Typical Performance Characteristics ..............................................6 |
| - | - |
| Applications....................................................................................... 1 | Theory of Operation .........................................................................8 |
| General Description......................................................................... 1 | Applications Information.................................................................9 |
| Functional Block Diagram .............................................................. 1 | Mounting and Bonding Techniques for Millimeterwave GaAs MMICs............................................................................................. 10 |
| Revision History ............................................................................... 2 |  |
| Specifications..................................................................................... 3 | Handling Precautions ................................................................ 10 |
| Electrical Specifications............................................................... 3 | Typical Application Circuits ..................................................... 11 |
| Absolute Maximum Ratings............................................................ 4 | Assembly Diagrams ................................................................... 12 |
| ESD Caution.................................................................................. 4 | Outline Dimensions....................................................................... 13 |
| Pin Configuration and Function Descriptions............................. 5 Interface Schematics..................................................................... 5 | Ordering Guide .......................................................................... 13 |
| REVISION HISTORY 1/2018-Rev. Cto Rev.D Changes to Table 2............................................................................ 4 10/2017-Rev. B to Rev.C Changes to Electrostatic Discharge (ESD) Sensitivity, Human | This Hittite Microwave Products data sheet has been reformatted to meet the styles and standards of Analog Devices, Inc. 2/2017-Rev. 01.0911 to Rev.A Updated Format..................................................................Universal Changes to Features Section, Applications Section, and General |
| Body Model (HBM) Parameter, Table 2........................................ 4 6/2017-Rev. Ato Rev. B Changed HMC902-Die to HMC902...........................Throughout Changes to Figure 1.......................................................................... 1 | Description Section...........................................................................1 Changes to Table 1.............................................................................3 Added Electrostatic Discharge (ESD) Sensitivity, Human Body Model (HBM) Parameter, Table 2...................................................4 Changes to Table 3.............................................................................5 Added Theory of Operation Section and Figure 19; Renumbered Sequentially .........................................................................................8 Added Applications Information Section ......................................9 Changes to Figure 20 and Figure 21............................................. 10 |
| Changes to Figure 2.......................................................................... 5 |  |
|  | Typical Application Circuits Section and Figure 23 ..... |
|  | Added Updated Outline Dimensions....................................................... |
| Changes to | Changes to |
|  | 11 13 13 |
|  | Ordering Guide.......................................................... |

## SPECIFICATIONS

## ELECTRICAL SPECIFICATIONS

TA = 25°C, VDD1 = VDD2 = 3.5 V , IDQ = 80 mA. VGG1 = VGG2 = no connection for nominal, self biased operation.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Typ | Max | Unit |
| - | - | - | - | - | - |
| FREQUENCY RANGE |  |  |  | 11 | GHz |
| SMALL SIGNAL GAIN |  |  | 20 |  | dB |
| Gain Variation over Temperature |  |  | 0.012 |  | dB/°C |
| RETURN LOSS |  |  |  |  |  |
| Input |  |  | 12 |  | dB |
| Output |  |  | 15 |  | dB |
| OUTPUT |  |  |  |  |  |
| Output Power for 1 dB Compression | P1dB |  | 16 |  | dBm |
| Saturated Output Power | P SAT |  | 17.5 |  | dBm |
| Output Third-Order Intercept | IP3 |  | 28 |  | dBm |
| NOISE FIGURE | NF |  | 1.6 2.1 |  | dB |
| SUPPLY CURRENT | I DQ | Quiescent drain current, no RF applied | 80 |  | mA |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Drain Bias Voltage | 4.5V |
| Radio Frequency (RF) Input Power | 10dBm |
| Gate Bias Voltages |  |
| V GG 1 | -2V to +0.2V |
| V GG 2 | -2V to +0.2V |
| Channel Temperature | 175°C |
| ContinuousPower Dissipation,P DISS (T= 85°C, Derate 7 mW/°C Above 85°C) | 0.63W |
| Thermal Resistance (Channel to Die Bottom) | 143.8°C/W |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +85°C |
| Electrostatic Discharge (ESD) Sensitivity, Human Body Model (HBM) | Class 1A, Passed 250V |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

14525-002

Figure 2. Pad Configuration

Table 3. Pad Function Descriptions

| Pad No. | Mnemonic | Description |
| - | - | - |
| 1 | RFIN | Radio Frequency Input. This pin is matched to 50 Ω. See Figure 3 for the interface schematic. |
| 2, 3 | V DD 1,V DD 2 | Power Supply Voltages. Power supply voltage for the amplifier; see Figure 24 and Figure 25 for required external components. See Figure 4 for the interface schematic. |
| 4 | RFOUT | Radio Frequency Output. This pad is matched to 50 Ω. See Figure 5 for the interface schematic. |
| 5, 6 | V GG 2,V GG 1 | Gate Control Voltages. Optional gate control for the amplifier.When left open, the amplifier is self biased. Applying a negative voltage reduces the current. See Figure 6 for the interface schematic. |
| Die Bottom | GND | Ground. Die bottom must be connected to RF/dc ground. See Figure 7 for the interface schematic. |

## INTERFACE SCHEMATICS

<!-- image -->

Figure 3. RFIN Interface Schematic

<!-- image -->

Figure 4. VDD1, VDD2 Interface Schematic Figure 6. VGG1, VGG2 Interface Schematic

<!-- image -->

Figure 5. RFOUT Interface Schematic

<!-- image -->

Figure 7. GND Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 8. Broadband Gain and Return Loss vs. Frequency

<!-- image -->

Figure 9. Input Return Loss vs. Frequency at Various Temperatures

<!-- image -->

Figure 10. Noise Figure vs. Frequency at Various Temperatures

<!-- image -->

Figure 11. Gain vs. Frequency at Various Temperatures

Figure 12. Output Return Loss vs. Frequency at Various Temperatures

<!-- image -->

Figure 13. Output IP3 vs. Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Figure 14. P1dB vs. Frequency at Various Temperatures

<!-- image -->

Figure 15. Reverse Isolation vs. Frequency at Various Temperatures

<!-- image -->

Figure 16. PSAT vs. Frequency at Various Temperatures

Figure 17. POUT, Gain, and Power Added Efficiency (PAE) vs. Input Power at 7 GHz

<!-- image -->

Figure 18. Gain, P1dB, and Noise Figure vs. Supply Voltage (VDD) at 7 GHz

<!-- image -->

## THEORY OF OPERATION

The HMC902 is GaAs, pHEMT, MMIC, low noise amplifier. The HMC902 amplifier uses two gain stages in series. The basic schematic for the amplifier is shown in Figure 19, which forms a low noise amplifier operating from 5 GHz to 11 GHz with excellent noise figure performance.

Figure 19. Basic Schematic for the HMC902

<!-- image -->

Data Sheet

The HMC902 has single-ended input and output ports with impedances nominally equaling 50 Ω over the 5 GHz to 11 GHz frequency range. Consequently, the device can be directly inserted into a 50 Ω system with no required impedance matching circuitry, meaning multiple HMC902 amplifiers can be cascaded back to back without the need for external matching circuitry.

The input and output impedances are sufficiently stable vs. variations in temperature and supply voltage so no impedance matching compensation is required.

It is critical to supply very low inductance ground connections to the exposed pad to ensure stable operation. To achieve optimal performance from the HMC902 and to prevent damage to the device, do not exceed the absolute maximum ratings.

## APPLICATIONS INFORMATION

The HMC902 has VGG1 and VGG2 optional gate bias pads. When these pads are left open, the amplifier runs in self biased operation with typical IDQ = 80 mA. Figure 25 shows the basic connections for operating the HMC902 in self biased operation mode. Both the RFIN and the RFOUT ports of the HMC902 have on-chip dc block capacitors, which eliminates the need for external ac coupling capacitors.

When using the VGG1 and the VGG2 gate bias pads, follow bias sequencing to prevent damage to the amplifier.

The recommended bias sequence during power-up is as follows:

1. Connect to GND.
2. Set VGG1 to -0.8 V .
3. Set VDD1 and VDD2 to 3.5 V .
4. Increase VGG1 to achieve typical IDQ = 80 mA.
5. Apply the RF signal.

The recommended bias sequence during power-down is as follows:

1. Turn off the RF signal.
2. Decrease VGG1 to -0.8 V to achieve typical IDQ = 0 mA.
3. Decrease VDD1 and VDD2 to 0 V .
4. Increase VGG1 to 0 V .

The bias conditions previously listed (VDD1 and VDD2 = 3.5 V and IDQ = 80 mA) are the recommended operating points to achieve optimum performance. The data used in this data sheet is taken with the recommended bias conditions listed in the Electrical Specifications section. If the HMC902 is used with different bias conditions than what is recommended, a different performance than what is shown in the Typical Performance Characteristics section can result. Decreasing the VDD level has a negligible effect on gain and NF performance, but reduces P1dB. This behavior is seen in Figure 18. For applications where the P1dB requirement is not stringent, the HMC902 can be down biased to reduce power consumption.

## MOUNTING AND BONDING TECHNIQUES FOR MILLIMETERWAVE GaAs MMICS

The die is attached directly to the ground plane eutectically or with conductive epoxy (see the General Handling section, the Mounting section, and the Wire Bonding section).

The 50 Ω microstrip transmission lines on 0.127 mm (5 mil) thick alumina thin film substrates are recommended for bringing RF to and from the HMC902 (see Figure 20). When using 0.254 mm (10 mil) thick alumina thin film substrates, the die is raised 0.150 mm (6 mil) so the surface of the die is coplanar with the surface of the substrate. One way to accomplish this is to attach the 0.102 mm (4 mil) thick die to a 0.150 mm (6 mil) thick molybdenum heat spreader (moly tab), which then attaches to the ground plane (see Figure 21).

Figure 20. Routing RF Signal

<!-- image -->

Figure 21. Routing RF Signal with Moly Tab

<!-- image -->

Microstrip substrates are placed as close to the die as possible to minimize bond wire length. Typical die to substrate spacing is 0.076 mm to 0.152 mm (3 mil to 6 mil).

## HANDLING PRECAUTIONS

Follow the precautions detailed in the following sections to avoid permanent damage to the device.

## Storage

All bare die are placed in either waffle or gel-based ESD protective containers and then sealed in an ESD protective bag for shipment. After opening the sealed ESD protective bag, store all die in a dry nitrogen environment.

## Cleanliness

Handle the chips in a clean environment. Do not attempt to clean the chip using liquid cleaning systems.

## Static Sensitivity

Follow ESD precautions to protect against ESD strikes.

## Transients

Suppress instrument and bias supply transients while bias is applied. Use the shielded signal and bias cables to minimize inductive pickup.

## General Handling

Handle the chip along the edges with a vacuum collet or with a sharp pair of bent tweezers. The surface of the HMC902 has fragile air bridges and must not be touched with the vacuum collet, tweezers, or fingers.

## Mounting

The HMC902 is back metallized and can be die mounted with gold tin (AuSn) eutectic preforms or with electrically conductive epoxy. The mounting surface must be clean and flat.

## Eutectic Die Attach

An 80% gold/20% tin preform is recommended with a work surface temperature of 255°C and a tool temperature of 265°C. When hot 90% nitrogen/10% hydrogen gas is applied, the tool tip temperature is 290°C. Do not expose the chip to a temperature greater than 320°C for more than 20 sec. No more than 3 sec of scrubbing is required for attachment.

## Epoxy Die Attach

Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fillet is observed around the perimeter of the HMC902 after it is placed into position. Cure epoxy per the schedule of the manufacturer.

## Wire Bonding

RF bonds made with two 1 mil wires are recommended. These bonds are thermosonically bonded with a force of 40 g to 60 g . DC bonds of 0.001 in (0.025 mm) diameter, thermosonically bonded, are recommended. Create ball bonds with a force of 40 g to 50 g and wedge bonds at 18 g to 22 g . Create bonds with a nominal stage temperature of 150°C. A minimum amount of ultrasonic energy is applied to achieve reliable bonds. All bonds are as short as possible, less than 12 mil (0.31 mm).

## TYPICAL APPLICATION CIRCUITS

Figure 22. Typical Application Circuit with Gate Control Option

<!-- image -->

Figure 23. Typical Application Circuit with Self Biased Option

<!-- image -->

## ASSEMBLY DIAGRAMS

Figure 25. Assembly Diagram with Self Biased Option

<!-- image -->

14525-023

## OUTLINE DIMENSIONS

<!-- image -->

Figure 26. 6-Pad Bare Die [CHIP] (C-6-9) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC902 | -55°C to +85°C | 6-Pad Bare Die [CHIP] | C-6-9 |
| HMC902-SX | -55°C to +85°C | 6-Pad Bare Die [CHIP] | C-6-9 |

## ORDERING GUIDE

1  The HMC902-SX is a sample order of two devices.

<!-- image -->