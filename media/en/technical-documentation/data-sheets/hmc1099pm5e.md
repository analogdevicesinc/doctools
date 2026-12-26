<!-- lastmod 2018-10-04 -->
<!-- image -->

## Data Sheet

## FEATURES

High small signal gain: 20 dB typical POUT: 41.5 dBm typical at PIN = 27 dBm High PAE: 60% typical at PIN = 27 dBm Instantaneous bandwidth: 0.01 GHz to 1.1 GHz across all frequencies Supply voltage: VDD = 28 V at a quiescent current of 100 mA Internal prematching Simple and compact external tuning for optimal performance 5 mm × 5 mm, 32-lead LFCSP

## APPLICATIONS

Extended battery operation for public mobile radios

Power amplifier stage for wireless infrastructures Test and measurement equipment Commercial and military radars General-purpose transmitter amplification

## GENERAL DESCRIPTION

The HMC1099PM5E is a gallium nitride (GaN), broadband power amplifier that delivers 10 W (40 dBm) with up to 60% power added efficiency (PAE) across an instantaneous bandwidth of 0.01 GHz to 1.1 GHz, at an input power (PIN) of 27 dBm. The gain flatness is between 0.5 dB to 2 dB typical at small signal levels.

## 10 W (40 dBm), 0.01 GHz to 1.1 GHz,

## GaN Power Amplifier

[HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

Figure 1.

The HMC1099PM5E is ideal for pulsed or continuous wave (CW) applications, such as wireless infrastructure, radars, public mobile radios, and general-purpose amplification.

The HMC1099PM5E amplifier is externally tuned using low cost, surface-mount components and is available in a compact LFCSP.

Multifunction pin names may be referenced by their relevant function only.

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Specifications............................................................... 3 |
| Total Quiescent Current byV DD ................................................. 4 |
| Absolute Maximum Ratings............................................................ 5 |
| Thermal Resistance ...................................................................... 5 |
| REVISION HISTORY 9/2018-Rev. Ato Rev. B Change to Storage Temperature Range Parameter, Table 5 ........ 5 |
| Changes to Figure 34...................................................................... 11 |
| Changes to Figure 35 and Figure 36............................................. 12 |

8/2018-Revision 0: Initial Version

| ESD Caution...................................................................................5 |
| - |
| Pin Configuration and Function Descriptions..............................6 |
| Interface Schematics .....................................................................6 |
| Typical Performance Characteristics ..............................................7 |
| Theory of Operation ...................................................................... 15 |
| Applications Information.............................................................. 16 |
| Evaluation PCB........................................................................... 17 |
| Outline Dimensions....................................................................... 18 |
| Ordering Guide .......................................................................... 18 |

## SPECIFICATIONS

## ELECTRICAL SPECIFICATIONS

TA = 25°C, VDD = 28 V , quiescent current (IDDQ) = 100 mA, and frequency range = 0.01 GHz to 0.4 GHz unless otherwise noted.

## Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 0.01 |  | 0.4 | GHz |  |
| GAIN |  |  |  |  |  |  |
| Small Signal Gain |  | 18 | 20 |  | dB |  |
| Gain Flatness |  |  | 2 |  | dB |  |
| Input |  |  |  |  |  |  |
|  |  |  | 12 |  | dB |  |
| Output |  |  | 15 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power | P OUT |  | 40 |  | dBm | Input power (P IN ) = 25dBm |
|  |  |  | 41 |  | dBm | P IN = 27dBm |
| Power Added Efficiency | PAE |  | 55 |  | % | P IN = 25dBm |
|  |  |  | 60 |  | % | P IN = 27dBm |
| OUTPUTTHIRD-ORDERINTERCEPT | OIP3 |  | 50 |  | dBm | P OUT per tone=30dBm |
| NOISE FIGURE |  |  | 8 |  | dB |  |
| SUPPLY VOLTAGE | V DD | 24 | 28 | 30 | V |  |
| QUIESCENT CURRENT | I DDQ |  | 100 |  | mA | Adjust the gate bias control voltage (V GG ) from -5V to 0V to achieve I DDQ =100mA,V GG =-2.9Vtypical to achieve I DDQ =100mA |

TA = 25°C, VDD = 28 V , IDDQ = 100 mA, and frequency range = 0.4 GHz to 0.8 GHz unless otherwise noted.

## Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 0.4 |  | 0.8 | GHz |  |
| GAIN Small Signal Gain Gain Flatness |  | 16.5 | 18 0.5 |  | dB dB |  |
| RETURN LOSS Input |  |  |  |  |  |  |
|  |  |  | 8 |  | dB |  |
| Output |  |  | 13 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power | P OUT |  | 39 |  | dBm | P IN = 25dBm |
|  |  |  | 41 |  | dBm | P IN = 27dBm |
| Power Added Efficiency | PAE |  | 45 |  | % | P IN = 25dBm |
|  |  |  | 50 |  | % | P IN = 27dBm |
| OUTPUTTHIRD-ORDER INTERCEPT | OIP3 |  | 47.5 |  | dBm | P OUT per tone=30dBm |
| NOISE FIGURE |  |  | 5 |  | dB |  |
| SUPPLY VOLTAGE | V DD | 24 | 28 | 30 | V |  |
| QUIESCENT CURRENT | I DDQ |  | 100 |  | mA | AdjustV GG from -5V to 0V to achieve I DDQ = 100 mA, V GG = -2.9V typical to achieve I DDQ =100mA |

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

TA = 25°C, VDD = 28 V , IDDQ = 100 mA, and frequency range = 0.8 GHz to 1.1 GHz unless otherwise noted.

## Table 3.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 0.8 |  | 1.1 | GHz |  |
| GAIN Small Signal Gain Gain Flatness |  | 16.5 | 18 1 |  | dB dB |  |
| RETURN LOSS Input Output |  |  |  |  |  |  |
|  |  |  | 12 |  | dB |  |
|  |  |  | 15 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power | P OUT |  | 40 |  | dBm | P IN = 25dBm |
| Power Added Efficiency | PAE |  | 55 |  | % | P IN = 25dBm |
| OUTPUTTHIRD-ORDER INTERCEPT | OIP3 |  | 45 |  | dBm | P OUT per tone=30dBm |
| NOISE FIGURE |  |  | 5 |  | dB |  |
| SUPPLY VOLTAGE | V DD | 24 | 28 | 30 | V |  |
| QUIESCENT CURRENT | I DDQ |  | 100 |  | mA | AdjustV GG from -5V to 0V to achieve I DDQ = 100 mA, V GG = -2.9V typical to achieve I DDQ =100mA |

## TOTAL QUIESCENT CURRENT BY VDD

Table 4.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| QUIESCENT CURRENT | I DDQ |  |  |  |  | AdjustV GG between -5V and 0V to achieve I DDQ = 100 mAtypical |
| QUIESCENT CURRENT |  |  | 100 |  | mA | V DD = 24V |
| QUIESCENT CURRENT |  |  | 100 |  | mA | V DD = 26V |
| QUIESCENT CURRENT |  |  | 100 |  | mA | V DD = 28V |
| QUIESCENT CURRENT |  |  | 100 |  | mA | V DD = 30V |

## ABSOLUTE MAXIMUM RATINGS

Table 5.

| Parameter 1 | Rating |
| - | - |
| Supply Voltage (V DD ) | 32V |
| Gate Bias Voltage (V GG ) | -8V to 0V |
| Radio Frequency Input Power (RFIN) | 33dBm |
| Voltage StandingWave Ratio (VSWR) 2 | 6:1 |
| Channel Temperature | 225°C |
| Peak Reflow Temperature Moisture Sensitivity Level 3 (MSL3) 3 | 260°C |
| ContinuousPower Dissipation,P DISS (T A =85°C, Derate 151.5 mW/°C Above 85°C) | 21.21W |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| Electrostatic Discharge (ESD) Sensitivity Human Body Model | Class 1B, passed 500V |

1 When referring to a single function of a multifunction pin in the parameters, only the portion of the pin name that is relevant to the absolute maximum rating is listed. For full pin names of multifunction pins, refer to the Pin Configuration and Function Descriptions section.

- 2  Restricted by maximum power dissipation.

3 See the Ordering Guide for additional information.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJC is the junction to case thermal resistance.

## Table 6. Thermal Resistance

| PackageType | θ JC | Unit |
| - | - | - |
| CG-32-2 1 | 6.6 | °C/W |

1  Thermal resistance (θJC) was determined by simulation under the following conditions: the heat transfer is due solely to thermal conduction from the channel, through the ground paddle, to the PCB, and the ground paddle is held constant at the operating temperature of 85°C.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

## NOTES

1. EXPOSED PAD. THE EXPOSED PAD MUST BE CONNECTED TO RF AND DC GROUND.
2. NO INTERNAL CONNECTION. THESE PINS ARE NOT CONNECTED INTERNALLY. HOWEVER, ALL DATA WAS MEASURED WITH THESE PINS CONNECTED TO RF AND DC GROUND EXTERNALLY. 16826-002

Figure 2. Pin Configuration

## Table 7. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 8, 9, 16, 17, 24, 25, 32 | GND | Ground. These pins must be connected to RF and dc ground. See Figure 3for the GNDinterface schematic. |
| 2, 3, 6, 7, 10 to 15, 18, 19, 22, 23, 26 to 31 | NIC | No Internal Connection. These pins are not connected internally. However, all data was measured with these pins connected to RF and dc ground externally. |
| 4, 5 | RFIN/V GG | RF Input/Gate Bias Control Voltage. This pin is a multifunction pin. The RFIN/V GG pin is dc-coupled with internal prematchingand requires externalmatchingto50 Ω, as showninFigure 49. See Figure 4 for the RFIN/V GG interface schematic. |
| 20, 21 | RFOUT/V DD | RF Output/SupplyVoltage.This pin is a multifunction pin.TheRFOUT/V DD pin is dc-coupled and requires external matching to 50 Ω, as showninFigure 49. See Figure 4for the RFOUT/V DD interface schematic. |
|  | EPAD | Exposed Pad. The exposed pad must be connected to RF and dc ground. |

## INTERFACE SCHEMATICS

Figure 4. RFIN/VGG and RFOUT/VDD Interface

<!-- image -->

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 5. Response vs. Frequency, Broadband Gain and Return Loss

<!-- image -->

Figure 6. Gain vs. Frequency at Various Supply Voltages

<!-- image -->

Figure 7. Input Return Loss vs. Frequency at Various Temperatures

<!-- image -->

Figure 8. Gain vs. Frequency at Various Temperatures

Figure 9. Gain vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 10. Input Return Loss vs. Frequency at Various Supply Voltages

<!-- image -->

<!-- image -->

Figure 11. Input Return Loss vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 12. Output Return Loss vs. Frequency at Various Supply Voltages

<!-- image -->

Figure 13. Output Power vs. Frequency at Various Temperatures, PIN = 25 dBm

<!-- image -->

Figure 14. Output Return Loss vs. Frequency at Various Temperatures

Figure 15. Output Return Loss vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 16. Output Power vs. Frequency at Various Supply Voltages, PIN = 25 dBm

<!-- image -->

<!-- image -->

Figure 17. Output Power vs. Frequency at Various Quiescent Currents, PIN = 25 dBm

<!-- image -->

Figure 18. Output Power vs. Frequency at Various Supply Voltages, PIN = 27 dBm

<!-- image -->

Figure 19. PAE vs. Frequency at Various Temperatures, PIN = 25 dBm

<!-- image -->

Figure 20. Output Power vs. Frequency at Various Temperatures, PIN = 27 dBm

Figure 21. Output Power vs. Frequency at Various Quiescent Currents, PIN = 27 dBm

<!-- image -->

Figure 22. PAE vs. Frequency at Various Temperatures, PIN = 27 dBm

<!-- image -->

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

<!-- image -->

Figure 23. Output Power vs. Frequency at Various Input Powers

<!-- image -->

Figure 24. Supply Current (IDD) vs. Frequency at Various Input Powers

<!-- image -->

Figure 25. OIP3 vs. Frequency at Various Supply Voltages, POUT per Tone = 30 dBm

<!-- image -->

Figure 26. PAE vs. Frequency at Various Input Powers

Figure 27. OIP3 vs. Frequency at Various Temperatures, POUT per Tone = 30 dBm

<!-- image -->

Figure 28. OIP3 vs. Frequency at Various Quiescent Currents, POUT per Tone = 30 dBm

<!-- image -->

<!-- image -->

Figure 29. OIP3 vs. Frequency at Various POUT per Tone

Figure 30. Output Third-Order Intermodulation (IMD3) vs. POUT per Tone, VDD = 26 V

<!-- image -->

Figure 31. IMD3 vs. POUT per Tone, VDD = 30 V

<!-- image -->

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

<!-- image -->

Figure 32. IMD3 vs. POUT per Tone, VDD = 24 V

Figure 33. IMD3 vs. POUT per Tone, VDD = 28 V

<!-- image -->

Figure 34. Output Power, Gain, PAE, and IDD vs. Input Power at 0.02 GHz

<!-- image -->

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

<!-- image -->

Figure 35. Output Power, Gain, PAE, and IDD vs. Input Power at 0.1 GHz

<!-- image -->

Figure 36. Output Power, Gain, PAE, and IDD vs. Input Power at 1.1 GHz

<!-- image -->

Figure 37. Second Harmonic vs. Frequency at Various Supply Voltages, PIN = 15 dBm

<!-- image -->

Figure 38. Output Power, Gain, PAE, and IDD vs. Input Power at 0.4 GHz

Figure 39. Second Harmonic vs. Frequency at Various Temperatures, PIN = 15 dBm

<!-- image -->

Figure 40. Second Harmonic vs. Frequency at Various Quiescent Currents, PIN = 15 dBm

<!-- image -->

## Data Sheet

<!-- image -->

Figure 41. Second Harmonic vs. Frequency at Various Input Powers

Figure 42. Noise Figure vs. Frequency at Various Temperatures

<!-- image -->

Figure 43. Noise Figure vs. Frequency at Various Supply Voltages

<!-- image -->

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

Figure 44. Reverse Isolation vs. Frequency at Various Temperatures

<!-- image -->

16826-045

Figure 45. Noise Figure vs. Frequency at Various Temperatures, Low Frequency

<!-- image -->

Figure 46. Noise Figure vs. Frequency at Various Quiescent Currents

<!-- image -->

## [HMC1099PM5E](http://www.analog.com/hmc1099pm5e?doc=hmc1099pm5e.pdf)

Figure 47. Power Dissipation vs. Input Power at Various Frequencies, TA = 85°C

<!-- image -->

Figure 48. IDD vs. VGG at VDD = 28 V, Representative of a Typical Device

<!-- image -->

## THEORY OF OPERATION

The HMC1099PM5E is a 10 W (40 dBm), gallium nitride (GaN), power amplifier that consists of a single gain stage that effectively operates like a single field effect transistor (FET). The device is internally prematched so that a simple, external matching network optimizes the performance across the entire operating frequency range. The recommended dc bias conditions put the device in Class AB operation, resulting in high output power (41.5 dBm typical at PIN = 27 dBm) at improved levels of power efficiency (60% typical at PIN = 27 dBm).

## APPLICATIONS INFORMATION

The supply voltage is applied through the RFOUT/VDD pin, and the gate bias voltage is applied through the RFIN/VGG pin. For operation of a single application circuit across the entire frequency range, it is recommended to use the external matching components specified in the typical application circuit (L1, C1, L3, and C8) shown in Figure 49. If operation is only required across a narrower frequency range, performance may be optimized additionally through the implementation of alternate matching networks. Capacitive bypassing of VDD and VGG is recommended.

The recommended power-up bias sequence follows:

1. Connect the power supply ground to the circuit ground.
2. Set VGG to -8 V to pinch off the drain current.
3. Set VDD to 28 V to pinch off the drain current.
4. Adjust VGG between -3 V and -2.5 V until a quiescent current of IDDQ = 100 mA is obtained.
5. Apply the RF signal.

The recommended power-down bias sequence follows:

1. Turn off the RF signal.
2. Set VGG to -8 V to pinch off the drain current.
3. Set VDD to 0 V .
4. Set VGG to 0 V .

All measurements for this device were taken using the typical application circuit, configured as shown in the typical application circuit (see Figure 49). The bias conditions shown in the electrical specifications table (see Table 1 to Table 3) are the recommended operating points to optimize the overall performance. Unless otherwise noted, the data shown was taken using the recommended bias conditions. Operation of the HMC1099PM5E under other bias conditions may provide performance that differs from what is shown in the Typical Performance Characteristics section.

The evaluation PCB provides the HMC1099PM5E in its typical application circuit, allowing easy operation using standard dc power supplies and 50 Ω RF test equipment.

16826-049

Figure 49. Typical Application Circuit

<!-- image -->

## Data Sheet

## EVALUATION PCB

Use RF circuit design techniques for the PCB used in the device. Provide a 50 Ω impedance for the signal lines and directly connect the package ground leads and exposed pad to the ground plane, similar to that shown in Figure 50. Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 50 is available from Analog Devices, Inc., upon request.

Figure 50. Evaluation PCB

<!-- image -->

## Table 8. Bill of Materials for Evaluation PCB EV1HMC1099PM5

| Item | Description |
| - | - |
| J1 | DC pin |
| J2, J3 | SMA connectors, 25-146-1000-92 |
| J4 | Preform jumper |
| C1, C8 | 3.3 pF capacitors, 0603 package |
| C2 to C5 | 2200 pF capacitors, 0603 package |
| C6, C7, C9, C10 | 10 µF capacitors, 1210 package |
| L1 | 5.4 nH inductor, 0906 package |
| L2 | 0.9 µH inductor, 1008 package |
| L3 | 5.6 nH inductor, 0402 package |
| R1 | 68.1 Ωresistor, 0603 package |
| U1 | HMC1099PM5E amplifier |
| Heat Sink | Used for thermal transfer from the HMC1099PM5E amplifier |
| PCB | EV1HMC1099PM5PCB,circuit board material: Rogers 4350 or Arlon 25FR |

## OUTLINE DIMENSIONS

PKG-005068

Figure 51. 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP\_CAV] 5 mm × 5 mm Body and 1.25 mm Package Height (CG-32-2)

<!-- image -->

Dimensions shown in millimeters

| Model 1, 2 | Temperature Range | MSL Rating 3 | Description 4 | Package Option |
| - | - | - | - | - |
| HMC1099PM5E | -40°C to +85°C | MSL3 | 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP_CAV] | CG-32-2 |
| HMC1099PM5ETR EV1HMC1099PM5 | -40°C to +85°C | MSL3 | 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP_CAV] | CG-32-2 |
|  |  |  | Evaluation Board |  |

## ORDERING GUIDE

1  All models are RoHS compliant.

2  When ordering the evaluation board only, reference the model number, EV1HMC1099PM5.

3  See the Absolute Maximum Ratings section for additional information.

4  The lead finish of the HMC1099PM5E and the HMC1099PM5ETR are nickel palladium gold (NiPdAu).

<!-- image -->

08-15-2018-A