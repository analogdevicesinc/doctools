<!-- lastmod 2019-06-26 -->
<!-- image -->

Data Sheet

## FEATURES

Gain: 14 dB typical

Operational frequency range: 0.01 GHz to 10 GHz Input/output internally matched to 50 Ω High input linearity

1 dB compression (P1dB): 20 dBm typical Output third-order intercept (OIP3): 33 dBm typical Supply voltage: 5 V typical

2 mm × 2 mm, 6-lead lead frame chip scale package

## APPLICATIONS

Cellular, 3G, LTE, WiMAX, and 4G LO driver applications Microwave radio Test and measurement equipment

Ultra wideband (UWB) communications

## GENERAL DESCRIPTION

The HMC788A is a 0.01 GHz to 10 GHz, gain block, monolithic microwave integrated circuit (MMIC) amplifier using gallium arsenide (GaAs), pseudomorphic high electron mobility transistor (pHEMT) technology.

This 2 mm × 2 mm LFCSP amplifier can be used as either a cascadable 50 Ω gain stage, or to drive the local oscillator (LO) port of many of the single and double balanced mixers from Analog Devices, Inc. with up to 20 dBm output power.

## 0.01 GHz to 10 GHz, MMIC, GaAs, pHEMT RF Gain Block

[HMC788A](https://www.analog.com/HMC788A?doc=HMC788A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

The HMC788A offers 14 dB of gain and an output IP3 of 33 dBm while requiring only 76 mA from a 5 V supply.

The Darlington feedback pair exhibits reduced sensitivity to normal process variations and yields excellent gain stability over temperature while requiring a minimal number of external bias components.

## [HMC788A](https://www.analog.com/HMC788A?doc=HMC788A.pdf)

| TABLE OF CONTENTS Features .............................................................................................. 1 | Pin Configuration and Function Descriptions..............................5 |
| - | - |
| Applications....................................................................................... 1 | Interface Schematics .....................................................................5 |
| Functional Block Diagram .............................................................. 1 | Typical Performance Characteristics ..............................................6 |
| General Description......................................................................... 1 | Theory of Operation .........................................................................9 |
| Revision History ............................................................................... 2 | Basic Connections.........................................................................9 |
| Specifications..................................................................................... 3 | Applications Information.............................................................. 10 |
| Electrical Specifications............................................................... 3 | Evaluation PCB........................................................................... 10 |
| Absolute Maximum Ratings............................................................ 4 |  |
| Thermal Resistance ...................................................................... 4 | Ordering Guide .......................................................................... 12 |
| ESD Caution.................................................................................. 4 | Outline Dimensions....................................................................... 12 |
| REVISION HISTORY 6/2019-Rev. Cto Rev.D Changes to Table 5.......................................................................... 10 Changes to Ordering Guide.......................................................... 12 9/2018-Rev. B to Rev.C Change to RF Input Power (RF IN ),V CC =5VParameter, Table 2 ................................................................................................ 4 11/2017-Rev. Ato Rev. B Changes to Continuous Power Dissipation, P DISS Parameter and Junction (T J ) Temperature Parameter, Table 2 ............................. 4 | This Hittite Microwave Products data sheet has been reformatted to meet the styles and standards of Analog Devices, Inc. 10/2017-v00.0913 to Rev.A Changes to Product Title, Features Section, General Description Section, and Figure 1.........................................................................1 Changes to Table 1.............................................................................3 Changes to Table 2.............................................................................4 Added Thermal Resistance Section and Table 3; Renumbered Sequentially ........................................................................................4 Changes to Figure 2, Table 4, and Figure 3....................................5 Changes to Typical Perfomance Characteristics Section .............6 Added Figure 17; Renumbered Sequentially .................................8 Added Theory of Operation Section ..............................................9 Added Applications Information Section Heading ................... 10 Changes to Evaluation PCB Section and Figure 18................... 10 Updated Outline Dimensions....................................................... 12 Changes to Ordering Guide.......................................................... 12 |

## SPECIFICATIONS

## ELECTRICAL SPECIFICATIONS

Collector bias voltage (VCC) = 5 V , TCASE = 25°C, 6.35 µH external inductor between VCC and RFOUT, 50 Ω system, unless otherwise noted.

Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| OVERALL FUNCTION |  |  |  |  |  |  |
| Frequency Range |  | 0.01 12 |  | 10 | GHz |  |
| Gain |  |  | 14 |  | dB | 0.01 GHz to 6.0 GHz |
|  |  | 9 | 12 |  | dB | 6.0 GHz to 10.0 GHz |
| Gain Variation Over Temperature |  |  | 0.004 |  | dB/°C | 0.01 GHz to 6.0 GHz |
|  |  |  | 0.007 |  | dB/°C | 6.0 GHz to 10.0 GHz |
| Reverse Isolation |  |  | 23 |  | dB | 0.01 GHz to 6.0 GHz |
|  |  |  | 20 |  | dB | 6.0 GHz to 10 GHz |
| RADIO FREQUENCY (RF) INPUT INTERFACE |  |  | 16 |  | dB | 0.01 GHz to 6.0 GHz |
| Input Return Loss |  |  |  |  | dB | 6.0 GHz to 10.0 |
|  |  |  | 9 |  |  | GHz |
| RF OUTPUT INTERFACE |  |  |  |  |  |  |
| Output Power for 1 dB Compression | P1dB | 18 | 20 |  | dBm | 0.01 GHz to 6.0 GHz |
|  |  | 15 | 18 |  | dBm | 6.0 GHz to 10.0 GHz |
| Output Return Loss |  |  | 9 |  | dB | 0.01 GHz to 6.0 GHz |
|  |  |  |  |  |  | 6.0 GHz to 10.0 GHz |
| DISTORTIONAND NOISE |  |  | 12 |  | dB |  |
| Output Third-Order Intercept | OIP3 |  | 33 |  | dBm | 0.01 GHz to 6.0 GHz |
| Noise Figure | NF |  | 6 |  | dB | 0.01 GHz to 6.0 GHz |
|  |  |  |  |  | dB | 6.0 GHz to 10.0 |
| POWER INTERFACE |  |  |  |  |  | GHz |
|  |  |  | 7 |  |  |  |
| Supply Current |  | 60 | 65 |  |  | V CC = 4.5V |
| Supply Voltage | I CC | 4.5 | 5 | 5.5 | V |  |
|  |  |  | 76 |  | mA mA | V CC = 5V |
|  |  |  | 87 | 90 | mA | V CC = 5.5V |

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Collector Bias Voltage (V CC ) | 7V |
| RF Input Power (RF IN ),V CC = 5V | 20dBm |
| Continuous Power Dissipation, P DISS (T CASE =85°C, Derate8.5mW/°CAbove85°C) | 0.76W |
| Junction (T J ) Temperature | 175°C |
| Operating (T OPR ) Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Electrostatic Discharge (ESD) Sensitivity, Human Body Model (HBM) | Class 1A |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJC is the junction to case thermal resistance.

## Table 3. Thermal Resistance

| PackageType | θ JC | Unit |
| - | - | - |
| CP-6-10 1 | 118.0 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 2. Pin Configuration

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 4, 6 | NIC | Not Internally Connected. The pins are not connected internally; however, all data shown herein was measured with these pins connected to GNDexternally. |
| 2 | RF IN | RF Input. This pin is dc-coupled and ac matched to 50 Ω. An external dc blocking capacitor is required on this pin. |
| 3 | GND | Ground. This pin must be connected to ground. |
| 5 | RF OUT | RF Output. This pin is ac matched to 50Ωand supplies dc bias for the output stage. |
|  | EPAD | Exposed Pad. The exposed pad must be connected toGND for proper operation. |

## Table 4. Pin Function Descriptions

## INTERFACE SCHEMATICS

<!-- image -->

Figure 3. RFIN, RFOUT Interface Schematic

<!-- image -->

Figure 4. GND Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 5. Gain, Input Return Loss, and Output Return Loss vs. Frequency; S21 is Gain, S11 is Input Return Loss, S22 is Output Return Loss

<!-- image -->

Figure 6. Input Return Loss vs. Frequency at Various Temperatures

Figure 7. Reverse Isolation vs. Frequency at Various Temperatures

<!-- image -->

Figure 8. Gain vs. Frequency at Various Temperatures

<!-- image -->

16204-009

Figure 9. Output Return Loss vs. Frequency at Various Temperatures

<!-- image -->

Figure 10. Noise Figure vs. Frequency at Various Temperatures

<!-- image -->

<!-- image -->

Figure 11. P1dB vs. Frequency at Various Temperatures

<!-- image -->

Figure 12. Output Power (POUT), Gain, and Power Added Efficiency (PAE) vs. Input Power at 1 GHz

<!-- image -->

Figure 13. Output IP3 vs. Frequency at Various Temperatures; 5 dBm per Tone Output Power

<!-- image -->

Figure 14. Saturation Power (PSAT) vs. Frequency at Various Temperatures

<!-- image -->

<!-- image -->

<!-- image -->

Figure 15. POUT, Gain, and PAE vs. Input Power at 10 GHz

Figure 16. Gain, P1dB, and IP3 vs. Supply Voltage at 1 GHz

<!-- image -->

Figure 17. Additive Phase Noise vs. Offset Frequency; RF Frequency = 5 GHz, RF Input Power = 6 dBm (P1dB)

<!-- image -->

## THEORY OF OPERATION

The HMC788A is designed with a Darlington feedback pair that exhibits reduced sensitivity to normal process variations and yields excellent gain stability over temperature while requiring minimal external bias components. The amplifier can be operated from a 5 V supply by adding a choke inductor from the amplifier output to VCC.

## BASIC CONNECTIONS

The HMC788A RF gain block is a fixed gain amplifier with singleended input and output ports featuring impedances nominally equal to 50 Ω over the 0.01 GHz to 10 GHz frequency range. The input and output impedances are sufficiently stable across variations in temperature and supply voltage such that the HMC788A can be directly inserted into a 50 Ω system with no impedance matching circuitry required.

The input pin, RFIN, is dc-coupled and ac matched to 50 Ω. A dc blocking capacitor must be connected between the source that drives the HMC788A and the RFIN pin.

It is critical to supply very low inductance ground connections to the GND pin as well as to the backside exposed pad, ensuring stable operation. It is recommended that the NIC pins also be connected to GND.

The HMC788A is designed to operate with a supply voltage of 5 V, which is connected through an external RF choke between the supply voltage and the output pin, RFOUT. The inductance of the RF choke must be approximately 6 µH, and care must be taken to ensure that the lowest series self resonant frequency of this choke is well above the maximum frequency of operation for the HMC788A. Consequently, a dc blocking capacitor must be connected between the bias connection to RFOUT and the output load. The value of this capacitor is not critical, but it is recommended to be 100 pF or larger.

Bypass the bias supply voltage, VCC, using a large value capacitance (approximately 2.2 µF or larger) and a smaller, high frequency bypass capacitor (approximately 100 pF).

The recommended connections and components are shown in the Evaluation PCB section.

## APPLICATIONS INFORMATION

## EVALUATION PCB

The PCB used in this application must use RF circuit design techniques. Signal lines must have 50 Ω impedance while the package ground leads and exposed pad must be connected directly to the ground plane similar to that shown in Figure 19.

A sufficient number of via holes must be used to connect the top and bottom ground planes. The EV1HMC788ALP2 evaluation board must be mounted to an appropriate heat sink.

Figure 18 shows the schematic of the EV1HMC788ALP2 evaluation board. The board is powered by a single supply between 4.5 V and 5.5 V and is decoupled by a 2.2 µF capacitor and a 100 pF capacitor. DC blocking capacitors are installed at the RFIN and RFOUT ports. Note that inductor L1 is a required component to apply the VCC = 5 V bias to the RFOUT pin.

Figure 18. Evaluation Board Schematic

<!-- image -->

Table 5. List of Materials for the Evaluation PCB

## [EV1HMC788ALP2 1](http://www.analog.com/EVAL-HMC788ALP2?doc=HMC788A.pdf)

| Item | Description |
| - | - |
| J1 to J2 | PCBmountSubminiatureVersion A(SMA)connector |
| J5, J6 | DC pin |
| C1, C2 | 0.01 μF capacitor, 0502 package |
| C3 | 100 pF capacitor, 0402 package |
| C4 | 2.2 μF Case A package |
| R1 | 0 Ωresistor, 0402 package |
| L1 | Inductor, conical 6.35 μH, P/N CC75T38K240G5 (Piconics) |
| U1 | HMC788ALP2E |
| PCB 2 | 129549 evaluation PCB |

- 1  Reference this number when ordering the complete evaluation PCB.
- 2 The circuit board material is Rogers 4350.

Figure 19. Evaluation Board, Top View

<!-- image -->

<!-- image -->

16204-019

## OUTLINE DIMENSIONS

<!-- image -->

08-17-2018-C

PKG-004900/005352

Figure 20. 6-Lead Lead Frame Chip Scale Package [LFCSP] 2 mm × 2 mm Body and 0.85 mm Package Height

(CP-6-10)

Dimensions shown in millimeters

| Model 1 | Temperature Range | MSL Rating 2 | Package Description | Package Option | Marking Code |
| - | - | - | - | - | - |
| HMC788ALP2E | -40°C to +85°C | MSL3 | 6-Lead Lead Frame Chip Scale Package [LFCSP] | CP-6-10 | Y7H |
| HMC788ALP2ETR | -40°C to +85°C | MSL3 | 6-Lead Lead Frame Chip Scale Package [LFCSP] | CP-6-10 | Y7H |
| EV1HMC788ALP2 |  |  | Evaluation Board |  |  |

## ORDERING GUIDE

1  All models are RoHS Compliant.

2  See the Absolute Maximum Ratings section.

<!-- image -->