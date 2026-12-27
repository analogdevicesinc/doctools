<!-- lastmod 2018-11-16 -->
<!-- image -->

Data Sheet

## FEATURES

High small signal gain: 34.5 dB typical High output power: 42 dBm typical at PIN = 18 dBm High PAE: 55% typical at PIN = 18 dBm Frequency range: 2.7 GHz to 3.8 GHz Supply voltage: VDD = 28 V at a quiescent current of 150 mA 5 mm × 5 mm, 32-lead LFCSP\_CAV package

## APPLICATIONS

Extended battery operation for public mobile radios

Power amplifier stage for wireless infrastructures Test and measurement equipment Commercial and military radars General-purpose transmitter amplification

## GENERAL DESCRIPTION

The HMC1114PM5E is a gallium nitride (GaN), broadband power amplifier delivering &gt;10 W (up to 42 dBm) typical with up to 55% power added efficiency (PAE) across an instantaneous bandwidth range of 2.7 GHz to 3.8 GHz, at an input power (PIN) of 18 dBm. The gain flatness is &lt;1 dB typical at small signal levels.

## &gt;10 W (42 dBm), 2.7 GHz to 3.8 GHz,

## GaN Power Amplifier

[HMC1114PM5E](http://www.analog.com/HMC1114PM5E?doc=HMC1114PM5E.pdf)

## FUNCTIONAL BLOCK DIAGRAM

HMC1114PM5E

32 GND

<!-- image -->

25 GND

26 V DD2

27 V DD2

28 NIC

29 NIC

30 V DD1

31 NIC

Figure 1.

The HMC1114PM5E is ideal for pulsed or continuous wave (CW) applications, such as wireless infrastructure, radars, public mobile radios, and general-purpose amplification.

## [HMC1114PM5E](http://www.analog.com/HMC1114PM5E?doc=HMC1114PM5E.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Specifications............................................................... 3 |
| Total Supply Current byV DD ....................................................... 4 |
| Absolute Maximum Ratings............................................................ 5 |
| Thermal Resistance ...................................................................... 5 |
| ESD Caution.................................................................................. |

## REVISION HISTORY

9 /2018-Revision 0: Initial Version

| Pin Configuration and Function Descriptions..............................6 |
| - |
| Interface Schematics .....................................................................6 |
| Typical Performance Characteristics ..............................................7 |
| Theory of Operation ...................................................................... 14 |
| Applications Information.............................................................. 15 |
| Recommended Bias Sequence.................................................. 15 |
| Typical Application Circuit....................................................... 15 |
| Evaluation PCB............................................................................... 16 |
| Outline Dimensions....................................................................... 17 |
| Ordering Guide .......................................................................... 17 |

## SPECIFICATIONS ELECTRICAL SPECIFICATIONS

TA = 25°C, supply voltage (VDD) = 28 V , quiescent current (IDDQ) = 150 mA, and frequency range = 2.7 GHz to 3.2 GHz, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 2.7 |  | 3.2 | GHz |  |
| GAIN Small Signal Gain Gain Flatness |  | 31 | 34.5 0.8 |  | dB dB |  |
| RETURN LOSS Input |  |  |  |  |  |  |
|  |  |  | 12 |  | dB |  |
| Output |  |  | 7.5 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power | P OUT |  | 42 |  | dBm | P IN = 16dBm |
| Power Gain |  |  | 42 25.5 |  | dB | P IN = 16dBm |
|  |  |  | 25.5 |  | dB | P IN = 18dBm |
| Power Added Efficiency | PAE |  | 47.5 |  | % | P IN = 16dBm |
|  |  |  | 47.5 |  | % | P IN = 18dBm |
| OUTPUTTHIRD-ORDER INTERCEPT | IP3 |  | 42.5 |  | dBm | P OUT per tone=30dBm |
| NOISE FIGURE | NF |  | 5.5 |  | dB |  |
| QUIESCENT CURRENT | I DDQ |  | 150 |  | mA | Adjust the gate bias control voltage (V GG ) from -5V to 0V to achieve I DDQ = 150 mA,V GG = -2.78V typical to achieve I DDQ =150mA |
| SUPPLY VOLTAGE | V DD | 24 | 28 | 32 | V |  |

TA = 25°C, VDD = 28 V , IDDQ = 150 mA, and frequency range = 3.2 GHz to 3.8 GHz, unless otherwise noted.

## Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| FREQUENCY RANGE |  | 3.2 |  | 3.8 | GHz |  |
| GAIN Small Signal Gain Gain Flatness |  | 30 | 33.5 1 |  | dB dB |  |
| RETURN LOSS Input |  |  |  |  |  |  |
|  |  |  | 18 |  | dB |  |
| Output |  |  | 10 |  | dB |  |
| POWER |  |  |  |  |  |  |
| Output Power | P OUT |  | 41.5 |  | dBm | P IN = 16dBm |
| Power Gain |  |  | 41.5 24 |  | dBm dB | P IN = 18dBm P IN = 16dBm |
| Power Added Efficiency | PAE |  | 52 |  | % | P IN = 16dBm |
| OUTPUTTHIRD-ORDER INTERCEPT | IP3 |  | 44 |  | dBm | P OUT per tone=30dBm |
| NOISE FIGURE | NF |  | 5 |  | dB |  |
| QUIESCENT CURRENT | I DDQ |  | 150 |  | mA | AdjustV GG from -5V to 0V to achieve I DDQ = 150 mA, V GG = -2.78V typical to achieve I DDQ =150mA |
| SUPPLY VOLTAGE | V DD | 24 | 28 | 32 | V |  |

<!-- image -->

## [HMC1114PM5E](http://www.analog.com/HMC1114PM5E?doc=HMC1114PM5E.pdf)

## TOTAL SUPPLY CURRENT BY VDD

Table 3.

| Parameter | Symbol | Min Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| QUIESCENT CURRENT | I DDQ |  |  |  | AdjustV GG between -5V and 0V to achieve I DDQ = 150 mAtypical |
|  |  | 150 |  | mA | V DD = 24V |
|  |  | 150 |  | mA | V DD = 28V |
|  |  | 150 |  | mA | V DD = 32V |

## ABSOLUTE MAXIMUM RATINGS

Table 4.

| Parameter | Rating |
| - | - |
| V DD | 35V |
| V GG | -8V to 0V dc |
| Radio Frequency Input (RFIN) Power | 30 dBm |
| MaximumVoltage StandingWave Ratio (VSWR) 1 | 6:1 |
| Channel Temperature | 225°C |
| Maximum Peak Reflow Temperature (Moisture Sensitivity Level 3 (MSL3)) 2 | 260°C |
| ContinuousPower Dissipation,P DISS (T A =85°C, Derate 182 mW/°C Above 85°C) | 25.5W |
| Storage Temperature Range | -65°C to +150°C |
| Operating Temperature Range | -40°C to +85°C |
| Electrostatic Discharge (ESD) Sensitivity Human Body Model (HBM) | Class 1A, passed 250V |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJC is the junction to case thermal resistance.

## Table 5. Thermal Resistance

| PackageType | θ JC 1 | Unit |
| - | - | - |
| CG-32-2 | 5.5 | °C/W |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

## NOTES

1. NOT INTERNALLY CONNECTED. THESE PINS ARE NOT CONNECTED INTERNALLY. HOWEVER, ALL DATA IS MEASURED WITH THESE PINS CONNECTED TO RF AND DC GROUND EXTERNALLY.
2. EXPOSED PAD. THE EXPOSED PAD MUST BE CONNECTED TO RF AND DC GROUND.

Figure 2. Pin Configuration

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 8, 9, 16, 17, 24, 25, 32 | GND | Ground. These pins must be connected to RF and dc ground. See Figure 3 for theGND interface schematic. |
| 2, 3, 6, 7, 11, 12, 14, 15, 18, 19, 22, 23, 28, 29, 31 | NIC | Not Internally Connected. These pins are not connected internally. However, all data is measured with these pins connected to RF and dc ground externally. |
| 4, 5 | RFIN | RF Input. These pins are ac-coupled and matched to 50 Ω. See Figure 4 for the RFIN interface schematic. |
| 10, 13 | V GG1 ,V GG2 | Gate Control Voltage Pins. External bypass capacitors of 1 µF and 10 µF are required. See Figure 5 for theV GG1 andV GG2 interface schematic. |
| 20, 21 | RFOUT | RF Output. These pins are ac-coupled and matched to 50 Ω. See Figure 6 for the RFOUT interface schematic. |
| 26, 27, 30 | V DD1 ,V DD2 | Drain Bias Pins for the Amplifier. External bypass capacitors of 1000 pF, 1 µF, and 10 µF are required. See Figure 7 for theV DD1 andV DD2 interface schematic. |
|  | EPAD | Exposed Pad. The exposed pad must be connected to RF and dc ground. |

## Table 6. Pin Function Descriptions

## INTERFACE SCHEMATICS

GND

16824-003

Figure 3. GND Interface

<!-- image -->

VGG1 , V GG2

16824-005

Figure 5. VGG1 and VGG2 Interface

16824-002

Figure 7. VDD1 and VDD2 Interface

<!-- image -->

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 8. Broadband Small Signal Gain and Return Loss (Response) vs. Frequency

<!-- image -->

Figure 9. Small Signal Gain vs. Frequency at Various Supply Voltages

<!-- image -->

Figure 10. Input Return Loss vs. Frequency at Various Temperatures

<!-- image -->

Figure 11. Small Signal Gain vs. Frequency at Various Temperatures

Figure 12. Small Signal Gain vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 13. Input Return Loss vs. Frequency at Various Supply Voltages

<!-- image -->

## [HMC1114PM5E](http://www.analog.com/HMC1114PM5E?doc=HMC1114PM5E.pdf)

<!-- image -->

Figure 14. Input Return Loss vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 15. Output Return Loss vs. Frequency at Various Supply Voltages

<!-- image -->

Figure 16. Output Power vs. Frequency at Various Temperatures, Input Power = 16 dBm

<!-- image -->

Figure 17. Output Return Loss vs. Frequency at Various Temperatures

Figure 18. Output Return Loss vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 19. Output Power vs. Frequency at Various Supply Voltages, Input Power = 16 dBm

<!-- image -->

<!-- image -->

Figure 20. Output Power vs. Frequency at Various Quiescent Currents, Input Power = 16 dBm

<!-- image -->

Figure 21. Output Power vs. Frequency at Various Supply Voltages, Input Power = 18 dBm

Figure 22. Output Power vs. Frequency at Various Input Powers

<!-- image -->

Figure 23. Output Power vs. Frequency at Various Temperatures, Input Power = 18 dBm

<!-- image -->

16824-024

Figure 24. Output Power vs. Frequency at Various Quiescent Currents, Input Power = 18 dBm

<!-- image -->

Figure 25. Supply Current vs. Frequency at Various Input Powers

<!-- image -->

## [HMC1114PM5E](http://www.analog.com/HMC1114PM5E?doc=HMC1114PM5E.pdf)

Figure 26. PAE vs. Frequency at Various Temperatures, Input Power = 16 dBm

<!-- image -->

16824-027

<!-- image -->

Figure 27. PAE vs. Frequency at Various Input Powers

<!-- image -->

Figure 28. Output IP3 vs. Frequency at Various Supply Voltages, POUT per Tone = 30 dBm

<!-- image -->

Figure 29. PAE vs. Frequency at Various Temperatures, Input Power = 18 dBm

Figure 30. Output IP3 vs. Frequency at Various Temperatures, POUT per Tone = 30 dBm

<!-- image -->

Figure 31. Output IP3 vs. Frequency at Various Quiescent Currents, POUT per Tone = 30 dBm

<!-- image -->

## Data Sheet

Figure 32. Output Third-Order Intermodulation (IMD3) vs. POUT per Tone, VDD = 24 V

<!-- image -->

Figure 33. IMD3 vs. POUT per Tone, VDD = 32 V

<!-- image -->

16824-034

Figure 34. Output Power, Gain, PAE, and Total Supply Current (IDD) vs. Input Power at 2.7 GHz

<!-- image -->

## [HMC1114PM5E](http://www.analog.com/HMC1114PM5E?doc=HMC1114PM5E.pdf)

Figure 35. IMD3 vs. POUT per Tone, VDD = 28 V

<!-- image -->

Figure 36. Reverse Isolation vs. Frequency at Various Temperatures

<!-- image -->

16824-037

Figure 37. Output Power, Gain, PAE, and IDD vs. Input Power at 2.9 GHz

<!-- image -->

<!-- image -->

Figure 38. Output Power, Gain, PAE, and IDD vs. Input Power at 3.3 GHz

<!-- image -->

Figure 39. Second Harmonic vs. Frequency at Various Temperatures, POUT = 30 dBm

<!-- image -->

Figure 40. Second Harmonic vs. Frequency at Various Quiescent Currents, POUT = 30 dBm

<!-- image -->

Figure 41. Output Power, Gain, PAE, and IDD vs. Input Power at 3.8 GHz

Figure 42. Second Harmonic vs. Frequency at Various Supply Voltages, POUT = 30 dBm

<!-- image -->

Figure 43. Second Harmonic vs. Frequency at Various Output Powers,

<!-- image -->

<!-- image -->

Figure 44. Noise Figure vs. Frequency at Various Temperatures

<!-- image -->

Figure 45. Noise Figure vs. Frequency at Various Quiescent Currents

<!-- image -->

Figure 46. IDDQ vs. VGG at VDD = 28 V, Representative of a Typical Device

<!-- image -->

Figure 47. Noise Figure vs. Frequency at Various Supply Voltages

Figure 48. Power Dissipation vs. Input Power at Various Frequencies, TA = 85°C

<!-- image -->

Figure 49. Total Gate Current vs. Input Power at Various Frequencies, VDD = 28 V

<!-- image -->

## THEORY OF OPERATION

The HMC1114PM5E is a &gt;10 W (42 dBm), GaN, power amplifier that consists of two gain stages in series. The basic block diagram for the amplifier is shown in Figure 50.

<!-- image -->

16824-049

Figure 50. Basic Block Diagram

The recommended dc bias conditions put the device in Class AB operation, resulting in high POUT (42 dBm typical) at improved levels of PAE (&lt;55% typical). The voltage applied to the VGG1 and VGG2 pads sets the gate bias of the field effect transistors (FETs), providing control of the drain current. For this reason, the application of a bias voltage to the VGG1 and VGG2 pads is required and not optional.

The HMC1114PM5E has single-ended input and output ports whose impedances are nominally equal to 50 Ω over the 2.7 GHz to 3.8 GHz frequency range. Consequently, the device can directly insert into a 50 Ω system with no required impedance matching circuitry, which also means that multiple HMC1114PM5E amplifiers can be cascaded back to back without the need for external matching circuitry. The input and output impedances are sufficiently stable across variations in temperature and supply voltage so that no impedance matching compensation is required.

Note that it is critical to supply low inductance ground connections to the GND pins and the package base exposed pad to ensure stable operation. To achieve optimal performance from the HMC1114PM5E and prevent damage to the device, do not exceed the absolute maximum ratings.

## APPLICATIONS INFORMATION

Figure 51 shows the basic connections for operating the HMC1114PM5E. The RFIN port is dc-coupled. An appropriate valued external dc block capacitor is required at the RFIN port. The RFOUT port has on-chip dc block capacitors that eliminate the need for external ac coupling capacitors.

## RECOMMENDED BIAS SEQUENCE

## During Power-Up

The recommended bias sequence during power-up is the following:

1. Connect the power supply ground to the circuit ground (GND).
2. Set VGG1 and VGG2 to -8 V .
3. Set VDD1 and VDD2 to 28 V .
4. Increase VGG1 and VGG2 to achieve a typical IDDQ = 150 mA.
5. Apply the RF signal.

## During Power-Down

The recommended bias sequence during power-down is the following:

1. Turn off the RF signal.
2. Decrease VGG1 to -8 V to achieve a typical IDDQ = 0 mA.
3. Decrease VDD1 and VDD2 to 0 V .
4. Increase VGG1 to 0 V .

Unless otherwise noted, all measurements and data shown were taken using the typical application circuit (see Figure 51) on the evaluation board (see Figure 52) and biased per the conditions in the Recommended Bias Sequence section. The VDD1 and two VDD2 pins are connected together. Similarly, the VGG1 and VGG2 pins are also connected together. The bias conditions shown in the Recommended Bias Sequence section are the operating points recommended to optimize the overall performance. Operating using other bias conditions may provide performance that differs from what is in Table 1 and Table 2. Increasing the VDD1 and VDD2 levels typically increase gain and POUT at the expense of power consumption. This behavior is seen in the Typical Performance Characteristics section. For applications where the PSAT requirement is not stringent, reduce the VDD1 and the VDD2 of the HMC1114PM5E to improve power consumption. To obtain the best performance while not damaging the device, follow the recommended biasing sequence outlined in the Recommended Bias Sequence section.

## TYPICAL APPLICATION CIRCUIT

Figure 51 shows the typical application circuit.

Figure 51. Typical Application Circuit

<!-- image -->

## EVALUATION PCB

The EV1HMC1114PM5 (08-047732) evaluation PCB is shown in Figure 52.

Use RF circuit design techniques for the circuit board used in the application. Provide 50 Ω impedance for the signal lines and directly connect the package ground leads and exposed pad to the ground plane, similar to that shown in Figure 52. Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation PCB shown in Figure 52 is available from Analog Devices, Inc., upon request.

Figure 52. EV1HMC1114PM5 (08-047732) Evaluation Board PCB

<!-- image -->

Table 7. Bill of Materials for the EV1HMC1114PM5 Evaluation Board PCB

| Item | Description |
| - | - |
| J1, J2 | 25-146-1000-92 |
| J3 | DC pins |
| JP1 | Preform jumper |
| C1, C2 | 1000 pF capacitors, 0603 package |
| C3 to C6 | 1 µF capacitors, 0603 package |
| C7 to C10 | 10 µF capacitors, 1210 package |
| U1 | HMC1114PM5E amplifier |
| PCB | 08-047732, Revision A evaluation PCB; circuit board material: Rogers 4350 or Arlon 25FR |
| Heat sink | Used for thermal transfer from the HMC1114PM5E amplifier |

## OUTLINE DIMENSIONS

<!-- image -->

PKG-005068

Figure 53. 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP\_CAV] 5 mm × 5 mm Body and 1.25 mm Package Height (CG-32-2)

Dimensions shown in millimeters

| Model 1, 2 | Temperature Range | MSLRating 3 | Package Description 4 | Package Option |
| - | - | - | - | - |
| HMC1114PM5E | -40°C to +85°C | MSL3 | 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP_CAV] | CG-32-2 |
| HMC1114PM5ETR | -40°C to +85°C | MSL3 | 32-Lead Lead Frame Chip Scale Package, Premolded Cavity [LFCSP_CAV] | CG-32-2 |
| EV1HMC1114PM5 |  |  | Evaluation Board |  |

## ORDERING GUIDE

1 All models are RoHS compliant parts.

2  When ordering the evaluation board, use the reference model number EV1HMC1114PM5.

3  See the Absolute Maximum Ratings section for additional information.

4  The lead finish of the HMC1114PM5E and the HMC1114PM5ETR is nickel palladium gold (NiPdAu).

<!-- image -->

08-15-2018-A