<!-- lastmod 2018-10-01 -->
<!-- image -->

Data Sheet

## FEATURES

PSAT: 29.5 dBm High output IP3: 37 dBm High gain: 24 dB (typical) at 29 GHz to 32 GHz DC supply: 5 V at 650 mA 50 Ω matched input/output

32-lead, 5 mm × 5 mm LFCSP package: 25 mm 2

## APPLICATIONS

Very small aperture terminals (VSATs) and satellite

Point to point radios Point to multipoint radios communication (SATCOM) Military and space

## GENERAL DESCRIPTION

The HMC1132PM5E is a four-stage, gallium arsenide (GaAs) pseudomorphic high electron mobility transistor (pHEMT), monolithic microwave integrated circuit (MMIC) power amplifier. The device operates from 27 GHz to 32 GHz, providing 24 dB of gain and 29.5 dBm of saturated output power from a 5 V power supply.

The HMC1132PM5E exhibits excellent linearity with high output third-order intercept (IP3) of 37 dBm, and it is optimized for high capacity, point to point and point to

## 27 GHz to 32 GHz,

## GaAs, pHEMT, MMIC Power Amplifier

[HMC1132PM5E](http://www.analog.com/hmc1132pm5e?doc=hmc1132pm5e.pdf)

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

multipoint radio systems. The amplifier configuration and high gain make the HMC1132PM5E an ideal candidate for last stage signal amplification before the antenna.

The HMC1132PM5E amplifier input/outputs (I/Os) are internally matched to 50 Ω. The device is housed in a RoHS compliant, premolded cavity, 5 mm × 5 mm LFCSP package, making the device compatible with high volume surface-mount technology (SMT) assembly equipment.

## [HMC1132PM5E](http://www.analog.com/hmc1132pm5e?doc=hmc1132pm5e.pdf)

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

## REVISION HISTORY

9/2018-Revision 0: Initial Version

| Interface Schematics .....................................................................5 |
| - |
| Typical Performance Characteristics ..............................................6 |
| Theory of Operation ...................................................................... 13 |
| Applications Information.............................................................. 14 |
| Application Circuit..................................................................... 14 |
| Evaluation Board............................................................................ 15 |
| Bill of Materials........................................................................... 15 |
| Evaluation Board Schematic..................................................... 16 |
| Outline Dimensions....................................................................... 17 |
| Ordering Guide .......................................................................... 17 |

## SPECIFICATIONS ELECTRICAL SPECIFICATIONS

TA = 25°C, VDD1 = VDD2 = 5 V , quiescent current (IDDQ) = 650 mA, and frequency range = 27 GHz to 29 GHz, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 27 |  | 29 | GHz |  |
| GAIN Gain Variation over Temperature |  | 19 | 22 |  | dB |  |
| RETURN LOSS Input |  |  | 0.028 |  | dB/°C |  |
| Output |  |  |  |  |  |  |
|  |  |  | 7 |  | dB |  |
|  |  |  | 9 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power for 1 dB Compression | P1dB | 26.5 | 28.5 |  | dBm |  |
| Saturated Output Power | P SAT |  | 29.5 |  | dBm |  |
| OUTPUTTHIRD-ORDER INTERCEPT | IP3 |  | 37 |  | dBm | Measurement taken at 5 V, 650 mA, output power (P OUT ) per tone = 20dBm |
| NOISE FIGURE | NF |  | 7 |  | dB |  |
| SUPPLY VOLTAGE | V DD | 4 |  | 6 | V |  |
| QUIESCENT SUPPLY CURRENT | I DDQ | 500 |  | 750 | mA | Adjust the gate bias voltage (V GG ) from -2V up to 0V to achieve desired quiescent current (I DDQ ) |

TA = 25°C, VDD1 = VDD2 = 5 V , quiescent current (IDDQ) = 650 mA, and frequency range = 29 GHz to 32 GHz, unless otherwise noted.

## Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 29 |  | 32 | GHz |  |
| GAIN Gain Variation over Temperature |  | 21 | 24 0.034 |  | dB dB/°C |  |
| RETURN LOSS Input Output |  |  | 14 |  | dB |  |
|  |  |  | 11 |  | dB |  |
| POWER Output Power for 1 dB |  |  |  |  |  |  |
| Compression Saturated Output Power | P1dB P SAT | 27 | 29 29.5 |  | dBm dBm |  |
| OUTPUTTHIRD-ORDER INTERCEPT | IP3 |  | 37 |  | dBm | Measurementtakenat5V,650mA,P OUT pertone=20dBm |
| NOISE FIGURE | NF |  | 5.5 |  | dB |  |
| SUPPLY VOLTAGE | V DD | 4 |  | 6 | V |  |
| QUIESCENT SUPPLY CURRENT | I DDQ | 500 |  | 750 | mA | Adjust the gate bias voltage (V GG ) from -2V up to 0V to achieve desired quiescent current (I DDQ ) |

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| Drain Bias Voltage (V DDx ) | 6.5V |
| Gate Voltage (V GG ) | -2.5V to +0.5V |
| Radio Frequency Input Power (RFIN) 1 | 18 dBm |
| Continuous Power Dissipation (P DISS ), T BASE 2 =85°C (Derate 57.47 mW/°C Above 85°C) | 5.17W |
| Output Load Voltage StandingWave Ratio (VSWR) | 7:1 |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -55°C to +85°C |
| Peak Reflow Temperature, Moisture Sensitivity Level 3 (MSL3) 3 | 260°C |
| Electrostatic Discharge (ESD) Sensitivity Human Body Model (HBM) | Class 0B, passed 150V |
| Junction Temperature to Maintain 1 Million Hour MeanTime to Failure (MTTF) | 175°C |
| Nominal Junction Temperature (T BASE 2 = 85°C,V DDx = 5 V) | 141.55°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJC is the junction to case thermal resistance.

## Table 4. Thermal Resistance

| Package | θ JC | Unit |
| - | - | - |
| CG-32-2 1 | 17.4 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 2. Pin Configuration

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 4, 6, 8, 9, 16, 17, 19, 21, 24, 25, 32 | GND | Ground. These pins and the exposed pad must be connected to RF and dc ground. |
| 2, 3, 7, 10, 11, 13, 14, 18, 22, 23, 26 to 30 | NIC | Not Internally Connected. These pins are not connected internally. However, all data was measured with these pins connected to RF and dc ground externally. |
| 5 | RFIN | RF Input. This pin is dc-coupled and matched to 50 Ω. See Figure 4 for the RFIN interface schematic. |
| 12, 15 | V DD1 ,V DD2 | Drain Bias Voltage. External 100 pF, 10 nF, and 4.7 μF bypass capacitors are required. See Figure 5 for theV DD1 andV DD2 interface schematic. |
| 20 | RFOUT | RF Output. This pin is ac-coupled and matched to 50 Ω. See Figure 6 for the RFOUT interface schematic. |
| 31 | V GG | Gate Control for Amplifier. AdjustV GG to achieve the recommended bias current. External 100 pF, 10 nF, and 4.7 μF bypass capacitors are required. See Figure 7 for theV GG interface schematic. |
|  | EPAD | Exposed Pad. The exposed pad must be connected to RF and dc ground. |

## Table 5. Pin Function Descriptions

## INTERFACE SCHEMATICS

Figure 5. VDD1 and VDD2 Interface

<!-- image -->

Figure 7. VGG Interface

<!-- image -->

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 8. Response (Gain and Return Loss) vs. Frequency, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 9. Gain vs. Frequency for Various Drain Bias Voltages (VDDx), IDDQ = 650 mA

Figure 10. Input Return Loss vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 11. Gain vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

17225-012

Figure 12. Gain vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V

<!-- image -->

Figure 13. Input Return Loss vs. Frequency for Various Drain Bias Voltages (VDDx), IDDQ = 650 mA

<!-- image -->

<!-- image -->

Figure 14. Input Return Loss vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V

<!-- image -->

Figure 15. Output Return Loss vs. Frequency for Various Drain Bias Voltages (VDDx), IDDQ = 650 mA

<!-- image -->

Figure 16. Reverse Isolation vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 17. Output Return Loss vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

Figure 18. Output Return Loss vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V

<!-- image -->

Figure 19. Noise Figure vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

## [HMC1132PM5E](http://www.analog.com/hmc1132pm5e?doc=hmc1132pm5e.pdf)

<!-- image -->

Figure 20. P1dB vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 21. P1dB vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V

<!-- image -->

Figure 22. PSAT vs. Frequency for Various Drain Bias Voltages (VDDx), IDDQ = 650 mA

<!-- image -->

Figure 23. P1dB vs. Frequency for Various Drain Bias Voltages (VDDx), IDDQ = 650 mA

Figure 24. PSAT vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 25. PSAT vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V

<!-- image -->

## Data Sheet

<!-- image -->

Figure 26. Power Added Efficiency (PAE) vs. Frequency for Various Temperatures, VDDx = 5 V, IDDQ = 650 mA, PAE Measured at PSAT

Figure 27. PAE vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V, PAE Measured at PSAT

<!-- image -->

Figure 28. Output Power (POUT), Gain, Power Added Efficiency (PAE), and Drain Current (IDD) vs. Input Power, 29.5 GHz, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

## [HMC1132PM5E](http://www.analog.com/hmc1132pm5e?doc=hmc1132pm5e.pdf)

Figure 29. PAE vs. vs. Frequency for Various Drain Bias Voltages (VDDx), IDDQ = 650 mA, PAE Measured at PSAT

<!-- image -->

17225-030

Figure 30. Output Power (POUT), Gain, Power Added Efficiency (PAE), Drain Current (IDD) vs. Input Power, 27 GHz, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

17225-031

Figure 31. Output Power (POUT), Gain, Power Added Efficiency (PAE), Drain Current (IDD) vs. Input Power, 32 GHz, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 32. Gain, P1dB, and PSAT vs. VDDx, 27 GHz, IDDQ = 650 mA

<!-- image -->

Figure 33. Gain, P1dB, and PSAT vs. VDDx, 32 GHz, IDDQ = 650 mA

<!-- image -->

17225-034

<!-- image -->

Figure 34. Gain, P1dB, and PSAT vs. IDDQ, 29.5 GHz, VDDx = 5 V

<!-- image -->

Figure 35. Gain, P1dB, and PSAT vs. VDDX, 29.5 GHz, IDDQ = 650 mA

Figure 36. Gain, P1dB, and PSAT vs. IDDQ, 27 GHz, VDDx = 5 V

<!-- image -->

Figure 37. Gain, P1dB, and PSAT vs. IDDQ, 32 GHz, VDDx = 5 V

<!-- image -->

<!-- image -->

Figure 38. Power Dissipation vs. Input Power at TA = 85°C, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 39. Output IP3 vs. Frequency for Various Supply Voltages (VDDx), IDDQ = 650 mA

<!-- image -->

Figure 40. Third-Order Intermodulation Distortion Relative to Carrier (IM3) vs. POUT per Tone, VDDx = 4 V, IDDQ = 650 mA

<!-- image -->

Figure 41. Output IP3 vs. Frequency for Various Temperatures, POUT per Tone = 20 dBm, VDDx = 5 V, IDDQ = 650 mA

Figure 42. Output IP3 vs. Frequency for Various Quiescent Currents (IDDQ), VDDx = 5 V

<!-- image -->

Figure 43. IM3 vs. POUT per Tone, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

## [HMC1132PM5E](http://www.analog.com/hmc1132pm5e?doc=hmc1132pm5e.pdf)

<!-- image -->

Figure 44. IM3 vs. POUT per Tone, VDDx = 6 V, IDDQ = 650 mA

<!-- image -->

Figure 45. Gate Current (IGG) vs. Input Power for Various Frequencies, VDDx = 5 V, IDDQ = 650 mA

Figure 46. Drain Current (IDD) vs. Input Power for Various Frequencies, VDDx = 5 V, IDDQ = 650 mA

<!-- image -->

Figure 47. Quiescent Current (IDDQ) vs. VGG, VDDx = 5 V, Representative of a Typical Device

<!-- image -->

## THEORY OF OPERATION

The architecture of the HMC1132PM5E power amplifier is shown in Figure 48. The amplifier consists of a cascade of four, single-stage amplifiers. This approach provides a high P1dB as well as a high gain that is flat across the operating frequency range. VDD1 provides drain bias to the first three gain stages, whereas VDD2 provides drain bias to the fourth gain stage. VGG provides gate bias to all four gain stages, allowing control of the quiescent current. RFIN and RFOUT provide dc paths to GND as a way of increasing the overall ESD robustness of the device.

Figure 48. Architecture and Simplified Block Diagram

<!-- image -->

## APPLICATIONS INFORMATION

The HMC1132PM5E is a GaAs, pHEMT, MMIC power amplifier. Capacitive bypassing is required for VDD1, VDD2, and VGG (see Figure 49). The drain bias voltage must be applied to both VDD1 and VDD2, and the gate bias voltage must be applied to VGG. Although the RFIN and RFOUT ports ac couple the signal, dc paths to GND are provided to increase the ESD robustness of the device. External dc blocking of RFIN and/or RFOUT is desirable when appreciable levels of dc are present.

All measurements for this device were taken using the typical application circuit shown in Figure 49, configured as shown on the evaluation PCB (see Figure 50).

The following bias sequence is recommended during power-up:

1. Connect the evaluation board to ground.
2. Set the gate bias voltage to -2 V .
3. Set the drain bias voltages to 5 V .
4. Increase the gate bias voltage to achieve a quiescent IDDQ = 650 mA.
5. Apply the RF signal.

The following bias sequence is recommended during power-down:

1. Turn off the RF signal.
2. Decrease the gate bias voltage to -2 V to achieve an IDDQ = 0 mA (approximately).
3. Decrease the drain bias voltages to 0 V .
4. Increase the gate bias voltage to 0 V .

The VDDx = 5 V and IDDQ = 650 mA bias conditions are the operating points recommended to optimize the overall performance of the device. Unless otherwise noted, the data shown was obtained using the recommended bias conditions. Operation of the HMC1132PM5E at different bias conditions may provide performance that differs from what is shown in the Typical Performance Characteristics section. Biasing the HMC1132PM5E for a higher drain current typically results in higher P1dB, PSAT, and gain, though at the expense of increased power consumption.

## APPLICATION CIRCUIT

Figure 49 shows the typical application circuit.

17225-049

Figure 49. Typical Application Circuit

<!-- image -->

## EVALUATION BOARD

The HMC1132PM5E evaluation board is a 2-layer board fabricated using Rogers 4350 and best practices suited for high frequency RF design. The RF input and RF output traces have a 50 Ω characteristic impedance. The circuit board is attached to a heat sink. Components are mounted using SN63 solder, allowing rework of the surface-mount components without compromising attachment of the PCB to a heat sink.

The evaluation board and populated components are designed to operate over the ambient temperature range of -40°C to +85°C.

Figure 50. Evaluation PCB

<!-- image -->

## BILL OF MATERIALS

## Table 6. Bill of Materials for Evaluation PCB EV1HMC1132PM5

| Item | Description |
| - | - |
| J1, J2 | Connector, SRI K connector. SRI Part Number 25-146-1000-92. |
| J3, J4 | DC pins. |
| J5, J6 | Connector, SRI K connector. Not populated. |
| C3, C5, C10 | 100 pF capacitors, 0402 package. |
| C13, C15, C20 | 10 nF capacitors, 0402 package. |
| C23, C25, C30 | 4.7 μF capacitors, Case A package. |
| U1 | HMC1132PM5E amplifier. |
| Heat Sink | Used for thermal transfer from the HMC1132PM5E amplifier. |
| PCB | 08_047754 evaluation board. Circuit board material: Rogers 4350. |

During operation, to control the temperature of the HMC1132PM5E, attach the evaluation board to a temperature controlled plate. For the proper bias sequence, see the Applications Information section.

The evaluation board schematic is shown in Figure 51. A fully populated and tested evaluation board (see Figure 50) is available from Analog Devices, Inc., upon request.

## EVALUATION BOARD SCHEMATIC

Figure 51. Evaluation Board Schematic

<!-- image -->

<!-- image -->

NIC = NOT INTERNALLY CONNECTED.

17225-051

## OUTLINE DIMENSIONS

<!-- image -->

PKG-005068

Figure 52. 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP\_CAV] 5 mm × 5 mm Body and 1.25 mm Package Height (CG-32-2)

Dimensions shown in millimeters

| Model 1, 2 | Temperature | MSLRating 3 | Description 4 | Package Option |
| - | - | - | - | - |
| HMC1132PM5E | -40°C to +85°C | MSL3 | 32-Lead Lead Frame Chip Scale Package,Premolded Cavity [LFCSP_CAV] | CG-32-2 |
| HMC1132PM5ETR | -40°C to +85°C | MSL3 | 32-Lead Lead Frame Chip Scale Package,Premolded Cavity [LFCSP_CAV] | CG-32-2 |
| EV1HMC1132PM5 |  |  | Evaluation Board |  |

## ORDERING GUIDE

1  All models are RoHS compliant parts.

2  When ordering the evaluation board only, reference the model number, EV1HMC1132PM5.

3  See the Absolute Maximum Ratings section for additional information.

4  The lead finish of the HMC1132PM5E and the HMC1132PM5ETR is nickel palladium gold (NiPdAu).

<!-- image -->

08-15-2018-A