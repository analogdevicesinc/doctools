<!-- lastmod 2019-05-11 -->
<!-- image -->

Data Sheet

## FEATURES

Amplitude settling time: 200 ns (typical) Wideband rejection: ≥35 dB Single-chip replacement for mechanically tuned designs RoHS compliant, 32-lead, 5 mm × 5 mm LFCSP package

## APPLICATIONS

Military radar and electronic warfare/electronic

Testing and measurement equipment counter measures (ECMs) Satellite communication and space Industrial and medical equipment

## GENERAL DESCRIPTION

The HMC881A is a monolithic microwave integrated circuit (MMIC) low-pass filter that features a user-selectable cutoff frequency. The cutoff frequency can be varied from 2.4 GHz to 4 GHz by applying a single analog tuning voltage between 0 V and 14 V. This low-pass filter provides a low 3 dB insertion loss, 16.5 dB return loss, and 1.35 × f3dB stopband attenuation of &gt;20 dB. This tunable filter can be used as a much smaller

## 2.4 GHz to 4 GHz, Tunable Low-Pass Filter

[HMC881A](https://www.analog.com/hmc881a?doc=hmc881a.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

alternative to physically large switched filter banks and cavity tuned filters. The HMC881A has excellent microphonics due to the monolithic design, and provides a dynamically adjustable solution in advanced communications applications. The lowpass tunable filter is packaged in a RoHS compliant 5 mm × 5 mm LFCSP package.

<!-- image -->

## [HMC881A](https://www.analog.com/hmc881a?doc=hmc881a.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |
| ESD Caution.................................................................................. 4 |
| Pin Configuration and Function Descriptions............................. 5 |

## REVISION HISTORY

4/2019-Revision 0: Initial Version

| Typical Performance Characteristics ..............................................6 |
| - |
| Theory of Operation .........................................................................9 |
| Applications Information.............................................................. 10 |
| Typical Application Circuit....................................................... 10 |
| Evaluation PCB........................................................................... 10 |
| Outline Dimensions....................................................................... 11 |
| Ordering Guide .......................................................................... 11 |

## SPECIFICATIONS

TA = 25°C, with tuning voltage (VFCTL) varying from 0 V to 14 V, unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |  |
| Passband | 0 |  | 4 | GHz |  |
| Cutoff Frequency (f 3dB ) | 2.4 |  | 4 | GHz |  |
| REJECTION |  |  |  |  |  |
| Stopband Frequency |  | 1.35 × f 3dB |  | GHz | ≥20 dB attenuation |
| Re-Entry Frequency |  | ≥30 |  | GHz | ≥35 dB wideband rejection |
| LOSS |  |  |  |  |  |
| Insertion Loss |  | 3 |  | dB |  |
| Return Loss |  | 16.5 |  | dB |  |
| DYNAMIC PERFORMANCE |  |  |  |  |  |
| Maximum Input Power for Linear Operation |  |  | 10 | dBm |  |
| Input Third-Order Intercept |  | 41 |  | dBm | Input power (P IN ) = 20 dBm, two-tone |
| Group Delay |  | 0.5 |  | ns |  |
| Amplitude Settling |  | 200 |  | ns | Time to settle to minimum insertion loss, within ≤0.5 dB of static insertion loss |
| Drift Rate |  | 0.6 |  | MHz/°C |  |
| RESIDUAL PHASE NOISE 1MHzOffset |  |  |  |  |  |
|  |  | -170 |  | dBc/Hz |  |
| TUNING |  |  |  |  |  |
| Voltage (V FCTL ) | 0 |  | 14 | V |  |
| Current (I FCTL ) |  |  | ±1 | µA | Rated current for pin |

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| Tuning |  |
| Voltage (V FCTL ) | -0.5V to +15V |
| Current (I FCTL ) | ±1mA |
| RF Input Power | 27dBm |
| Temperature |  |
| Operating Temperature Range | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature for 1Million Mean Time to Failure (MTTF) | 175°C |
| Nominal Junction Temperature (Exposed PadTemperature (T EPAD ) =85°C, P IN = 10 dBm) | 90°C |
| Electrostatic Discharge (ESD) Rating |  |
| Human Body Model (HBM) | 1500V |
| Field Induced Charge Device Model (FICDM) | 1250V |
| Moisture Sensitivity Level (MSL) Rating | MSL3 |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

## NIC NIC NIC NIC NIC NIC NIC NIC

## 32 31 30 29 28 27 26 25

<!-- image -->

## Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1to 4, 7to 13,15to 18, 21 to 32 | NIC | Not Internally Connected.These pins are not connectedinternally. All datashown hereinwas measured with these pinsconnectedtoRF and dc groundexternally. |
| 5, 20 | GND | Ground. Connect these pins to RF and dc ground. |
| 6 | RFIN | Radio Frequency Input. This pin is dc-coupled and matched to 50 Ω. Do not apply an external voltage to this pin. |
| 14 | V FCTL | Tuning Voltage. This pin controls the cutoff frequency of the device. |
| 19 | RFOUT | Radio Frequency Output. This pin is dc-coupled and matched at 50 Ω. Do not apply an external voltage to this pin. |
|  | EPAD | Exposed Pad. The package bottom has an exposed metal pad that must be connected to RF and dc ground. |

<!-- image -->

Figure 3. GND Interface Schematic

<!-- image -->

Figure 4. RFIN Interface Schematic

Figure 5. VFCTL Interface Schematic

<!-- image -->

Figure 6. RFOUT Interface Schematic

<!-- image -->

## NOTES

1. NIC = NOT INTERNALLY CONNECTED. ALL DATA SHOWN HEREIN WAS MEASURED WITH THESE PINS CONNECTED TO RF AND DC GROUND EXTERNALLY.
2. EXPOSED PAD. THE PACKAGE BOTTOM HAS AN EXPOSED PAD THAT MUST BE CONNECTED TO RF AND DC GROUND.

Figure 2. Pin Configuration

17299-002

## TYPICAL PERFORMANCE CHARACTERISTICS

Figure 7. Insertion Loss vs. Broadband RF Frequency at Various VFCTL Voltages

<!-- image -->

17299-008

<!-- image -->

Figure 8. Insertion Loss vs. RF Frequency at Various VFCTL Voltages

<!-- image -->

Figure 9. Insertion Loss vs. RF Frequency at Various Temperatures, VFCTL = 7 V

<!-- image -->

Figure 10. Return Loss vs. Broadband RF Frequency at Various VFCTL Voltages

Figure 11. Return Loss vs. RF Frequency at Various VFCTL Voltages

<!-- image -->

Figure 12. Return Loss vs. RF Frequency at Various Temperatures, VFCTL = 7 V

<!-- image -->

<!-- image -->

Figure 13. Cutoff Frequency (f3dB) vs. VFCTL at Various Temperatures

<!-- image -->

Figure 14. Rejection Ratio vs. VFCTL at Various Temperatures; Rejection Ratio Is the Ratio of the Frequency of Which the Relative Insertion Loss Is 20 dB to f3dB

<!-- image -->

Figure 15. Insertion Loss vs. VFCTL at Various Temperatures

<!-- image -->

<!-- image -->

Figure 16. Maximum Return Loss vs. VFCTL at Various Temperatures, 2 dB Bandwidth

Figure 17. Tuning Sensitivity vs. VFCTL at Various Temperatures

<!-- image -->

Figure 18. Residual Phase Noise vs. Offset Frequency at Various VFCTL Voltages

<!-- image -->

17299-019

<!-- image -->

Figure 19. Group Delay vs. RF Frequency at Various VFCTL Voltages

Figure 20. Input IP3 vs. VFCTL at Various Temperatures, PIN = 20 dBm

<!-- image -->

Figure 21. Phase Shift vs. Input Power at Various VFCTL Voltages

<!-- image -->

## THEORY OF OPERATION

The HMC881A is a MMIC low-pass filter that features a userselectable pass band frequency. Varying the applied analog tuning voltage between 0 V and 14 V at VFCTL varies the f3dB frequency between 2.4 GHz and 4 GHz.

## APPLICATIONS INFORMATION TYPICAL APPLICATION CIRCUIT

Figure 22 shows the typical application circuit for the HMC881A. The RFIN and RFOUT pins are DC-coupled and require external, 100 pF series capacitors (C1 and C2).

17299-025

Figure 22. Typical Application Circuit

<!-- image -->

## EVALUATION PCB

All RF traces are routed on Layer 1 (primary side) and the remaining three layers are ground planes that provide a solid ground for RF transmission lines, as shown in Figure 23. The top dielectric material is Rogers 4350, which offers low loss performance. The prepreg material in Layer 2 attaches the Isola 370HR core layer with copper traces layers above and below the core layer. Both prepreg material and the Isola 370HR core layer are used to achieve the required board finish thickness.

Figure 23. Cross Sectional View of the EV1HMC881ALP5 PCB layers

<!-- image -->

The circuit board in this application uses RF circuit design techniques. Signal lines must have 50 Ω impedance and the package ground leads and exposed pad must be connected directly to the ground plane (see Figure 23). Use a sufficient number of via holes to connect the top and bottom ground planes. The evaluation circuit board shown in Figure 24 is available from Analog Devices, Inc., upon request.

## Table 4. Bill of Materials for the EV1HMC881ALP5

| Item | Description |
| - | - |
| J1 to J2 | PCB mount SRI Subminiature Version A (SMA) Connector |
| J3 to J4 | PCB mount Johnson SMAconnector |
| C1, C2 | Capacitor, 100 pF, 0402 |
| U1 | HMC881A |
| PCB 1 | 08-049598 2 evaluation PCB |

- 1 Circuit board material is Arlon 25FR or Rogers 25FR
- 2  08-049598 is the raw, bare PCB identifier. Reference the EV1HMC881ALP5 when ordering the complete evaluation PCB.

17299-027

Figure 24. Evaluation PCB Top Layer Outline Dimensions

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

DETAIL A

COMPLIANT TO JEDEC STANDARDS MO-220-WHHD-5

Figure 25. 32-Lead Lead Frame Chip Scale Package [LFCSP] 5 mm × 5 mm Body and 0.75 mm Package Height (CP-32-12)

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC881ALP5E | -40°C to +85°C | 32-Lead Lead Frame Chip Scale Package [LFCSP] | CP-32-12 |
| HMC881ALP5ETR | -40°C to +85°C | 32-Lead Lead Frame Chip Scale Package [LFCSP] | CP-32-12 |
| EV1HMC881ALP5 |  | Evaluation PCB |  |

PKG-004570

<!-- image -->

09-12-2018-C

<!-- image -->