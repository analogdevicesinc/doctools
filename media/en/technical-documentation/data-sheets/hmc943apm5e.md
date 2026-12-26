<!-- lastmod 2018-11-08 -->
<!-- image -->

## Data Sheet

## FEATURES

High saturated output power (PSAT): 34 dBm

High output IP3: 39 dBm High gain: 23 dB DC supply: 5.5 V at 1300 mA No external matching required 32-lead, 5 mm × 5 mm LFCSP\_CAV package

## APPLICATIONS

Point to point radios Point to multipoint radios Microwave radios, very small aperture terminals (VSATs), and satellite communications (SATCOM) Military and space

## GENERAL DESCRIPTION

The HMC943APM5E is a four stage, gallium arsenide (GaAs), pseudomorphic high electron mobility transistor (pHEMT), monolithic microwave integrated circuit (MMIC), &gt;1.5 W power amplifier that operates between 24 GHz to 34 GHz. The HMC943APM5E provides 23 dB of gain, 34 dBm of saturated output power (PSAT), and 23% power added efficiency (PAE) from a 5.5 V supply. The high output third-order intercept (IP3)

## &gt;1.5 W (34 dBm), 24 GHz to 34 GHz, GaAs, pHEMT, MMIC, Power Amplifier

[HMC943APM5E](http://www.analog.com/HMC943APM5E?doc=HMC943APM5E.pdf)

## FUNCTIONAL BLOCK DIAGRAM HMC943APM5E

<!-- image -->

of 39 dBm makes the HMC943APM5E ideal for microwave radio applications. A power detector output is also available. The HMC943APM5E amplifier input/outputs (I/Os) are internally matched to 50 Ω. The device is packaged in a leadless, 5 mm × 5 mm, surface-mount LFCSP\_CAV package, and requires no external matching components.

## [HMC943APM5E](http://www.analog.com/HMC943APM5E?doc=HMC943APM5E.pdf)

## TABLE OF CONTENTS

| Applications....................................................................................... 1 |
| - |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Specifications............................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| Thermal Resistance ...................................................................... 4 |
| ESD Caution.................................................................................. 4 |
| REVISION HISTORY |
| Changes to Figure 1.......................................................................... 1 |
| Changes to Table 5............................................................................ 5 |
| Changes to Figure 51...................................................................... 17 |
| 9/2018-Rev. 0 to Rev.A |
| Changes to Storage Temperature Range Parameter, Table 3....... 4 |

| Pin Configuration and Function Descriptions..............................5 |
| - |
| Interface Schematics .....................................................................6 |
| Typical Performance Characteristics ..............................................7 |
| Theory of Operation ...................................................................... 14 |
| Applications Information.............................................................. 15 |
| Power Detection ......................................................................... 15 |
| Evaluation Board............................................................................ 16 |
| Evaluation Board Schematic..................................................... 17 |
| Outline Dimensions....................................................................... 18 |
| Ordering Guide .......................................................................... 18 |

## SPECIFICATIONS

## ELECTRICAL SPECIFICATIONS

TA = 25°C, VD1 - VD8 = 5.5 V , quiescent supply current (IDDQ) = 1300 mA, and frequency range = 24 GHz to 29 GHz

## Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 24 |  | 29 | GHz |  |
| GAIN |  | 20.5 | 23 |  | dB |  |
| Gain Variation over Temperature |  |  | 0.04 |  | dB/°C |  |
| RETURN LOSS |  |  |  |  |  |  |
| Input |  |  | 12 |  | dB |  |
| Output |  |  | 12 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power for 1 dB Compression | P1dB | 29 | 33 |  | dBm |  |
| Saturated Output Power | P SAT |  | 34 |  | dBm |  |
| OUTPUTTHIRD-ORDER INTERCEPT | IP3 |  | 39 |  | dBm | Output power (P OUT ) per tone = 22 dBm |
| SUPPLY VOLTAGE | V DD | 4 | 5.5 | 6 | V |  |
| QUIESCENT SUPPLY CURRENT | I DDQ |  | 1300 |  | mA | AdjustV G1 orV G2 between -2V and 0V to achieve 1300 mAtypical, V Gx = -0.85V typical to achieve I DDQ = 1300mA |

TA = 25°C, VD1 - VD8 = 5.5 V , IDDQ = 1300 mA, and frequency range = 29 GHz to 34 GHz

## Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 29 |  | 34 | GHz |  |
| GAIN |  | 20.5 | 23 |  | dB |  |
| Gain Variation over Temperature |  |  | 0.04 |  | dB/°C |  |
| RETURN LOSS Input |  |  |  |  |  |  |
|  |  |  | 10 |  | dB |  |
| Output |  |  | 13 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power for 1 dB Compression | P1dB | 30 | 33 |  | dBm |  |
| Saturated Output Power | P SAT |  | 34 |  | dBm |  |
| OUTPUTTHIRD-ORDER INTERCEPT | IP3 |  | 37.5 |  | dBm | P OUT per tone=22dBm |
| SUPPLY VOLTAGE | V DD | 4 | 5.5 | 6 | V |  |
| QUIESCENT SUPPLY CURRENT | I DDQ |  | 1300 |  | mA | AdjustV G1 orV G2 between -2 and 0V to achieve 1300 mAtypical, V Gx = -0.85V typical to achieve I DDQ = 1300mA |

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter 1 | Rating |
| - | - |
| Drain Bias Voltage (V Dx ) | 6.5V |
| Gate Bias Voltage (V Gx ) | -2V to 0V dc |
| Radio Frequency (RF) Input Power (RF IN ) | 20dBm |
| Output Load StandingWave Ratio (VSWR) | 7:1 |
| Junction Temperature to Maintain 1 Million Hour MeanTime to Failure (MTTF) | 175°C |
| Maximum Peak Reflow Temperature (MSL3) 2 | 260°C |
| Nominal Junction Temperature (T A = 85°C,V Dx = 5.5 V) | 146.5°C |
| Continuous Power Dissipation, P DISS (T A = 85°C, Derate 116.3 mW/°C Above 85°C) | 10.5W |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| ESD Sensitivity (Human Body Model) | Class 0B, passed 150V |

1 When referring to a single function of a multifunction pin in the parameters, only the portion of the pin name that is relevant to the Absolute Maximum Rating is listed. For full pin names of multifunction pins, refer to the Pin Configuration and Function Descriptions section.

2 See the Ordering Guide for additional information.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJC is the junction to case thermal resistance.

## Table 4. Thermal Resistance

| PackageType | θ JC | Unit |
| - | - | - |
| CG-32-2 1 | 8.6 | °C/W |

1 Thermal resistance (θJC) is determined by simulation under the following conditions: the heat transfer is due solely to thermal conduction from the channel, through the ground pad, to the PCB, and the ground pad is held constant at the operating temperature of 85°C.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Table 5. Pin Function Descriptions

<!-- image -->

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 3, 5, 8, 9, 16, 17, 20, 22, 24, 25, 32 | GND | Ground. These pins are exposed ground pads that must be connected to RF and dc ground. |
| 2, 6, 7, 14, 23, 27 | NIC | Not Internally Connected. These pins are not connected internally. However, all data is measured with these pins connected to RF and dc ground externally. |
| 4 | RF IN | RF Input. This pin is dc-coupled and matched to 50 Ω. See Figure 4 for the RF IN interface schematic. |
| 10, 31 | V G2 , V G1 | Gate Control for the Amplifier. AdjustV Gx to achieve the recommended bias current. External bypass capacitors of 100 pF, 10 nF, and 4.7 μF are required. See Figure 7 for theV Gx interface schematic.V G1 and V G2 are internally connected. Therefore, external bias can be applied to eitherV G1 orV G2 . |
| 11, 12, 13, 15, 26, 28, 29, 30 | V D2 ,V D4 ,V D6 ,V D8 , V D7 ,V D5 ,V D3 , and V D1 | Drain Bias for the Amplifier. External bypass capacitors of 100 pF, 0.01 µF, and 4.7 µF are required on each pin. See Figure 5 for theV Dx interface schematic. |
| 18 | V REF | Reference Diode Used for Temperature Compensation ofV DET RF Output Power Measurements. Used in combination withV DET , this voltage provides temperature compensation toV DET RF output power measurements. See Figure 8 for theV REF interface schematic. |
| 19 | V DET | Detector Diode Used for Measurement of the RF Output Power. Detection via this pin requires the application of a dc bias voltage through the external series resistor. Used in combination withV REF , the difference voltage,V REF -V DET , is a temperature compensated dc voltage proportional to the RF output power. See Figure 9 for theV DET interface schematic. |
| 21 | RF OUT | RF Signal Output. This pad is dc-coupled and matched to 50 Ωover the operating frequency range. See Figure 6 for the RF OUT interface schematic. |
|  | EPAD | Exposed Pad. The exposed pad must be connected to RF and dc ground. |

<!-- image -->

## INTERFACE SCHEMATICS

<!-- image -->

<!-- image -->

Figure 4. RFIN Interface Schematic

<!-- image -->

Figure 5. VD1 to VD8 Interface Schematic

<!-- image -->

16864-006

Figure 6. RFOUT Interface Schematic

<!-- image -->

Figure 7. VG1, VG2 Interface Schematic

16864-008

Figure 8. VREF Interface Schematic

<!-- image -->

Figure 9. VDET Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 10. Broadband Gain (S21), Input Return Loss (S11), and Output Return Loss (S22) Response vs. Frequency

<!-- image -->

Figure 11. Input Return Loss (S11) vs. Frequency at Various Temperatures

<!-- image -->

Figure 12. P1dB vs. Frequency at Various Temperatures

<!-- image -->

Figure 13. Gain vs. Frequency at Various Temperatures

Figure 14. Output Return Loss (S22) vs. Frequency at Various Temperatures

<!-- image -->

Figure 15. P1dB vs. Frequency at Various Supply Voltages

<!-- image -->

## [HMC943APM5E](http://www.analog.com/HMC943APM5E?doc=HMC943APM5E.pdf)

<!-- image -->

Figure 16. P1dB vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 17. PSAT vs. Frequency at Various Supply Voltages

<!-- image -->

Figure 18. Output IP3 vs. Frequency at Various Temperatures, POUT per Tone = 22 dBm

<!-- image -->

Figure 19. PSAT vs. Frequency at Various Temperatures

Figure 20. PSAT vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 21. Output IP3 vs. Frequency at Various Supply Voltages, POUT per Tone = 22 dBm

<!-- image -->

<!-- image -->

Figure 22. Output IP3 vs. Frequency at Various Quiescent Currents, POUT per Tone = 22 dBm

Figure 23. Output Third-Order Intermodulation Distortion (IM3) vs. POUT per Tone, VDD = 4.5 V

<!-- image -->

Figure 24. Output IM3 vs. POUT per Tone, VDD = 5.5 V

<!-- image -->

## [HMC943APM5E](http://www.analog.com/HMC943APM5E?doc=HMC943APM5E.pdf)

<!-- image -->

Figure 25. Output IM3 vs. POUT per Tone, VDD = 4.0 V

Figure 26. Output IM3 vs. POUT per Tone, VDD = 5.0 V

<!-- image -->

Figure 27. Output IM3 vs. POUT per Tone, VDD = 6.0 V

<!-- image -->

Figure 28. PAE vs. Frequency at Various Temperatures, PAE Measured at PSAT

<!-- image -->

Figure 29. PAE vs. Frequency at Various Supply Voltages, PAE Measured at PSAT

<!-- image -->

16864-031

Figure 30. Gain, POUT, PAE, and Drain Current (IDD) vs. Input Power, Power Compression at 29 GHz

<!-- image -->

Figure 31. PAE vs. Frequency at Various Quiescent Currents, PAE Measured at PSAT

<!-- image -->

16864-028

Figure 32. Gain, POUT, PAE, and IDD vs. Input Power, Power Compression at 24 GHz

<!-- image -->

16864-029

Figure 33. Gain, POUT, PAE, and IDD vs. Input Power, Power Compression at 34 GHz

<!-- image -->

<!-- image -->

Figure 34. Gain, P1dB, and PSAT vs. VDD at 24 GHz

<!-- image -->

Figure 35. Gain, P1dB, and PSAT vs. VDD at 34 GHz

<!-- image -->

Figure 36. Gain, P1dB, and PSAT vs. IDDQ at 29 GHz

<!-- image -->

Figure 37. Gain, P1dB, and PSAT vs. VDD at 29 GHz

Figure 38. Gain, P1dB, and PSAT vs. IDDQ at 24 GHz

<!-- image -->

Figure 39. Gain, P1dB, and PSAT vs. IDDQ at 34 GHz

<!-- image -->

## [HMC943APM5E](http://www.analog.com/HMC943APM5E?doc=HMC943APM5E.pdf)

<!-- image -->

Figure 40. Reverse Isolation (S12) vs. Frequency at Various Temperatures

<!-- image -->

Figure 41. VREF - VDET vs. Output Power at Various Temperatures at 24 GHz

<!-- image -->

Figure 42. VREF - VDET vs. Output Power at Various Temperatures at 34 GHz

Figure 43. VREF - VDET vs. Output Power at Various Frequencies

<!-- image -->

Figure 44. VREF - VDET vs. Output Power at Various Temperatures at 29 GHz

<!-- image -->

16864-041

Figure 45. Gate Current (IGG) vs. Input Power at Various Frequencies

<!-- image -->

Figure 46. Power Dissipation vs. Input Power at Various Frequencies, TA = 85°C

<!-- image -->

Figure 47. IDDQ vs. Gate Bias Voltage (VGx), VDx = 5.5 V, Representative of a Typical Device

<!-- image -->

## THEORY OF OPERATION

The HMC943APM5E is a GaAs, pHEMT, MMIC, &gt;1.5 W power amplifier consisting of four cascaded gain stages. A simplified schematic is shown in Figure 48. The input signal is evenly divided and amplified through four gain stages. These amplified signals are then recombined at the output. Both inputs and outputs are internally matched to 50 Ω for ease of use.

Device drain connections for all stages are available at the package leads. Gate voltage bias can be applied to either VG1 or VG2 because the bias is internally connected to the gates of devices for all stages.

Figure 48. Simplified Schematic Diagram of Amplifier Stages

<!-- image -->

## APPLICATIONS INFORMATION

The HMC943A is a GaAs, pHEMT, MMIC power amplifier. Capacitive bypassing is required for VDx as well as for VGx (see Figure 51). Drain bias voltage must be applied to all VDx pins, and gate bias voltage must be applied to VGx. Though the RFIN and RFOUT ports ac couple the signal, dc paths to GND are provided to increase the ESD robustness of the device. External dc blocking of both RFIN and RFOUT is desirable when appreciable levels of dc are expected to be present.

All measurements for this device are taken using the evaluation board schematic shown in Figure 51, configured as shown in the evaluation PCB in Figure 50.

The recommended bias sequence during power-up is as follows:

1. Connect the power supply ground to circuit ground (GND).
2. Set VG1 or VG2 to -2 V .
3. Set VDx to 5.5 V .
4. Slowly increase VG1 or VG2 from -2 V until typical IDDQ = 1300 mA is reached.
5. Apply the RF signal.

The recommended bias sequence during power-down is as follows:

1. Turn the RF signal off.
2. Decrease VG1 or VG2 back to -2 V .
3. Decrease VDx to 0 V .
4. Decrease VG1 or VG2 to 0 V .

The bias conditions previously listed (VDx = 5.5 V , IDDQ = 1300 mA) are the recommended operating points to achieve optimum performance. The data used in this data sheet is taken with the recommended bias conditions. When using the HMC943APM5E with different bias conditions, different performance conclusions may result other than from what is shown in the Typical Performance Characteristics section.

The VDET and VREF pins are the output pins for the internal power detector. The VDET pin is the dc voltage output pin that represents the RF output power rectified by the internal diode and capacitor, which is biased through an external resistor. The VREF pin is the dc voltage output pin that represents the reference diode voltage, which is biased through an external resistor. This voltage is then used to compensate for the temperature variation effects on both diodes. A typical circuit is shown in the Evaluation Board Schematic section that reads out the output voltage and represents the RF output power as shown in Figure 51.

## POWER DETECTION

This device has internal output power detection, shown in Figure 49. Power detection is achieved through referencing VREF - VDET to the corresponding output power. The sensing circuit is composed of two diode connected circuit paths, VREF and VDET. VDET changes when the RF output signal couples to the VDET path. The coupled RF signal is then rectified by the detector diode and smoothed out by the shunt capacitor. Because the forward bias voltage for the detector diode is temperature dependent, VREF is used as reference to compensate for temperature in calculation.

Figure 49. Power Detection Circuit

<!-- image -->

## EVALUATION BOARD

The HMC943APM5E evaluation board is a 2-layer board fabricated using Rogers 4350 material and best practices for high frequency RF design. The RF input and RF output traces have a 50 Ω characteristic impedance. The circuit board is attached to a heat sink using SN96 solder and provides a low thermal resistance path. Components are mounted using SN63 solder, allowing rework of the surface-mount components without compromising the circuit board to heat sink attachment.

The evaluation board and populated components are designed to operate over the ambient temperature range of -40°C to +85°C. During operation, to control the temperature of the HMC943APM5E, attach the evaluation board to a temperature controlled plate. For proper bias sequence, see the Applications Information section.

The evaluation board schematic is shown in Figure 51. A fully populated and tested evaluation board (see Figure 50) is available from Analog Devices, Inc., upon request.

Table 6. Bill of Materials for Evaluation PCB EV1HMC943APM5

| Item | Description |
| - | - |
| J7, J2 | Connectors, SRI K connector, SRI 25-146-1000-92 |
| J3, J4 | DC pins |
| C1 to C10 | 100 pF capacitors, 0402 package |
| C11 to C20 | 10,000 pF capacitors, 0402 package |
| C21 to C30 | 4.7 μF capacitors, Case A package |
| R1, R2 | 40.2 kΩ resistors, 0402 package |
| U1 | HMC943APM5E amplifier |
| Heat Sink | Used for thermal transfer from the HMC943APM5E amplifier |
| PCB | EV1HMC943APM5 1 |

1 Circuit board material is Rogers 4350.

16864-047

Figure 50. Evaluation PCB

<!-- image -->

## EVALUATION BOARD SCHEMATIC

Figure 51. Evaluation Board Schematic

<!-- image -->

## OUTLINE DIMENSIONS

PKG-005068

Figure 52. 32-Lead Lead Frame Chip Scale Package [LFCSP\_CAV] 5 mm × 5 mm Body and 1.25 mm Package Height (CG-32-2)

<!-- image -->

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1, 2 | Temperature Range | Moisture Sensitivity Level (MSL) Rating 3 | Package Description 4 | PackageOption |
| - | - | - | - | - |
| HMC943APM5E | -40°C to +85°C | MSL3 | 32-Lead LFCSP_CAV | CG-32-2 |
| HMC943APM5ETR | -40°C to +85°C | MSL3 | 32-Lead LFCSP_CAV | CG-32-2 |
| EV1HMC943APM5 |  |  | Evaluation Board |  |

<!-- image -->

08-15-2018-A