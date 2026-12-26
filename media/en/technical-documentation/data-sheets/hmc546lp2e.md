<!-- lastmod 2016-05-18 -->
<!-- image -->

Data Sheet

## FEATURES

High input P0.1dB: 40 dBm Tx Low insertion loss: 0.4 dB High input IP3: 67 dBm Positive control: 0 V low control; 3 V to 8 V high control

Failsafe operation: Tx is on when no dc power is applied

## APPLICATIONS

LNA protection, WiMAX, and WiBro Cellular, PCS, 3G, and TD-SCDMA infrastructure Private mobile radio and public safety handsets Automotive telematics

## GENERAL DESCRIPTION

The HMC546LP2E is a failsafe SPDT switch in a leadless DFN surface-mount plastic package for use in transmit/receive and LNA protection applications that require very low distortion and high power handling of up to 10 watts.

The HMC546LP2E requires external matching and is suitable for narrow-band applications within 200 MHz to 2700 MHz.

## 10 W, Failsafe, GaAs, SPDT Switch 0.2 GHz to 2.7 GHz

[HMC546LP2E](http://www.analog.com/HMC546LP2E?doc=HMC546LP2E.pdf)

## FUNCTIONAL BLOCK DIAGRAM

13975-001

Figure 1.

<!-- image -->

This narrow-band switch is well suited for WiMAX and WiBro repeaters, private mobile radio (PMR), and automotive telematic applications. The design provides exceptional P0.1dB of 40 dBm and IIP3 of 65 dBm on the transmit (Tx) port. The failsafe topology allows the switch to provide a low loss path from RFC to Tx, when no dc power is available.

## HMC546LP2E

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Absolute Maximum Ratings............................................................ 5 |
| ESD Caution.................................................................................. 5 |
| Pin Configuration and Function Descriptions............................. 6 |
| Interface Schematics .................................................................... 6 |
| Typical Performance Characteristics ............................................. 7 |

## REVISION HISTORY

This Hittite Microwave Products data sheet has been reformatted to meet the styles and standards of Analog Devices, Inc.

## 5/2016-v.04.1115 to Rev. E

| Updated Format..................................................................Universal |
| - |
| Deleted HMC546LP2....................................................Throughout |
| Deleted Table 2, Renumbered Sequentially................................... 4 |
| Added Pin Function Descriptions, Table 5, Renumbered |
| Sequentially ....................................................................................... 7 |
| Changes to Table 7.......................................................................... 13 |
| Updated Outline Dimensions....................................................... 14 |
| Changes to Ordering Guide.......................................................... 14 |

| 1843 MHzTuning .........................................................................7 |
| - |
| 2015 MHzTuning .........................................................................8 |
| 2350 MHzTuning .........................................................................9 |
| 2600 MHzTuning ...................................................................... 10 |
| Applications Information...............................................................11 |
| Components for Selected Frequencies .....................................11 |
| Evaluation PCB........................................................................... 12 |
| Outline Dimensions....................................................................... 13 |
| Ordering Guide .......................................................................... 13 |

## SPECIFICATIONS

TA = 25°C, VDD = 0 V/3 V dc, VCTL = 0 V/3 V dc, 50 Ω system. Specifications and data reflect measurements using the respective application circuit components for each frequency band as listed in Table 1.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| FREQUENCYRANGE |  |  | 200 |  | 2700 | MHz |
| INSERTION LOSS |  |  |  |  |  |  |
| Tx to RFC |  | f = 1805 MHz to 1910 MHz |  | 0.3 | 0.6 | dB |
|  |  | f = 2010 MHz to 2025 MHz |  | 0.4 | 0.7 | dB |
|  |  | f = 2300 MHz to 2480 MHz |  | 0.6 | 0.8 | dB |
|  |  | f = 2500 MHz to 2700 MHz |  | 0.5 | 0.8 | dB |
| RFC to Rx |  | f = 1805 MHz to 1910 MHz |  | 0.4 | 0.7 | dB |
|  |  | f = 2010 MHz to 2025 MHz |  | 0.3 | 0.6 | dB |
|  |  | f = 2300 MHz to 2480 MHz |  | 1.1 | 1.5 | dB |
|  |  | f = 2500 MHz to 2700 MHz |  | 0.7 | 1.1 | dB |
| ISOLATION |  |  |  |  |  |  |
| Tx to RFC |  | f = 1805 MHz to 1910 MHz | 15 | 23 |  | dB |
|  |  | f = 2010 MHz to 2025 MHz | 14 | 22 |  | dB |
|  |  | f = 2300 MHz to 2480 MHz | 15 | 20 |  | dB |
|  |  | f = 2500 MHz to 2700 MHz | 10 | 15 |  | dB |
| RFC to Rx |  | f = 1805 MHz to 1910 MHz | 22 | 30 |  | dB |
|  |  | f = 2010 MHz to 2025 MHz | 20 | 27 |  | dB |
|  |  | f = 2300 MHz to 2480 MHz | 25 | 30 |  | dB |
|  |  | f = 2500 MHz to 2700 MHz | 30 | 40 |  | dB |
| RETURN LOSS |  |  |  |  |  |  |
| Tx to RFC |  | f = 1805 MHz to 1910 MHz |  | 25 |  | dB |
|  |  | f = 2010 MHz to 2025 MHz |  | 20 |  | dB |
|  |  | f = 2300 MHz to 2480 MHz |  | 22 |  | dB |
|  |  | f = 2500 MHz to 2700 MHz |  | 20 |  | dB |
| RFC to Rx |  | f = 1805 MHz to 1910 MHz |  | 25 |  | dB |
|  |  | f = 2010 MHz to 2025 MHz |  | 25 |  | dB |
|  |  | f = 2300 MHz to 2480MHz |  | 10 |  | dB |
|  |  | f = 2500 MHz to 2700 MHz |  | 12 |  | dB |
| INPUT LINEARITY |  |  |  |  |  |  |
| 0.1 dB Power Compression | P0.1dB |  |  |  |  |  |
| Tx to RFC |  | f = 1805 MHz to 1910 MHz | 38 | 40 |  | dBm |
|  |  | f = 2010 MHz to 2025 MHz | 39 | 41 |  | dBm |
|  |  | f = 2300 MHz to 2480 MHz | 36.5 | 38.5 |  | dBm |
|  |  | f = 2500 MHz to 2700 MHz | 38.5 | 40.5 |  | dBm |
| RFC to Rx |  | f = 1805 MHz to 1910 MHz | 19 | 21 |  | dBm |
|  |  | f = 2010 MHz to 2025 MHz | 19 | 21 |  | dBm |
|  |  | f = 2300 MHz to 2480 MHz | 17 | 19 |  | dBm |
|  |  | f = 2500 MHz to 2700 MHz | 18 | 20 |  | dBm |
| Input Third-Order Intercept | IP3 | Two-tone input power = 19 dBm/tone, ∆f = 1 MHz |  |  |  |  |
| Tx to RFC |  | f = 1805 MHz to 1910 MHz |  | 65 |  | dBm |
|  |  | f = 2010 MHz to 2025 MHz |  | 64 |  | dBm |
|  |  | f = 2300 MHz to 2480 MHz |  | 67 |  | dBm |

## HMC546LP2E

## Data Sheet

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| RFC to Rx |  | f = 1805 MHz to 1910 MHz |  | 33 |  | dBm |
|  |  | f = 2010 MHz to 2025MHz |  | 32 |  | dBm |
|  |  | f = 2300 MHz to 2480 MHz |  | 33 |  | dBm |
|  |  | f = 2500 MHz to 2700 MHz |  | 32 |  | dBm |
| Input Third-Order Intercept,V CTL =0V/5V | IP3 | Two-tone input power = 19 dBm/tone, ∆f = 1 MHz |  |  |  |  |
| Tx to RFC |  | f = 1805 MHz to 1910 MHz |  | 66 |  | dBm |
|  |  | f = 2010 MHz to 2025 MHz |  | 64 |  | dBm |
|  |  | f = 2300 MHz to 2480 MHz |  | 67 |  | dBm |
|  |  | f = 2500 MHz to 2700 MHz |  | 62 |  | dBm |
| RFC to Rx |  | f = 1805 MHz to 1910 MHz |  | 44 |  | dBm |
|  |  | f = 2010 MHz to 2025 MHz |  | 45 |  | dBm |
|  |  | f = 2300 MHz to 2480 MHz |  | 45 |  | dBm |
|  |  | f = 2500 MHz to 2700 MHz |  | 43 |  | dBm |
| SWITCHING CHARACTERISTICS |  |  |  |  |  |  |
| Rise and Fall Time t RISE , t FALL | t RISE , t FALL | 10% to 90% of RF output |  | 21 |  | ns |
| OnTime | t ON | 50%V CTL to 90% of RF output |  | 102 |  | ns |
| OffTime | t OFF | 50%V CTL to 10% of RF output |  | 36 |  | ns |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| SupplyVoltage (V DD ) | 10V |
| ControlVoltage Range (V CTL ) | -0.2V toV DD to+1V |
| RF Input Power, CWpeak 1 |  |
| Tx Port,V DD = 3V and V DD =5V | 40 dBm |
| Rx Port,V DD =3V | 24 dBm |
| Rx Port,V DD =5V | 29 dBm |
| Hot Switch | 24 dBm |
| Continuous Power Dissipation (P DISS ) |  |
| Tx Port,V DD = 3V and V DD =5V | 1.12W |
| Rx Port,V DD =3V | 73mW |
| Rx Port,V DD =5V | 232mW |
| Junction to Case Thermal Resistance, θ JC |  |
| Tx Port,V DD = 3V and V DD =5V | 54°C/W |
| Rx Port,V DD =3V | 68°C/W |
| Rx Port,V DD =5V | 86°C/W |
| Temperature |  |
| Junction,T J | 150°C |
| Storage | -65°C to +150°C |
| Reflow (MSL1 Rating) | 260°C |
| ESD Sensitivity |  |
| Human Body Model (HBM) | 250V (Class 1A) |

1  Maximum input power can be higher when the radio frequency (RF) input is pulsed with a duty cycle &lt;100%.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | Tx | Radio Frequency (RF) Transmit. This pin is dc- coupled and not well matched to 50 Ω. External matching components and a dc blocking capacitor are required. |
| 2 | V CTL | Control Voltage Input. For more information about theV CTL pin, see Table 4 and Figure 3. |
| 3 | ACG | AC Ground.An external capacitor fromACG to ground is required. |
| 4 | Rx | RF Receive. This pin is dc-coupled and not well matched to 50 Ω. External matching components and a dc blocking capacitor are required. |
| 5 | V DD | SupplyVoltage. See Figure 4 for the interface schematic. |
| 6 | RFC | RF Common.This pin is dc-coupled and not well matched to 50 Ω. External matching components and a dc blocking capacitor are required. |
|  | EPAD | Exposed Pad.The package bottom has an exposed metal paddle that must be connected to the printed circuit board (PCB) RF ground. |

Table 4. Truth Table

| Control Input 1 | Control Input 1 | Signal Path State | Signal Path State |
| - | - | - | - |
| V CTL | V DD | RFCtoTx | RFC to Rx |
| 0V | V DD | Off | On |
| V DD | V DD | On | Off |
| 0V | 0V | On | Off |
| High-Z | High-Z | On | Off |

## INTERFACE SCHEMATICS

<!-- image -->

VCTL

13975-003

Figure 3. VCTL Interface

<!-- image -->

VDD

13975-004

Figure 4. VDD Interface

## TYPICAL PERFORMANCE CHARACTERISTICS

## 1843 MHZ TUNING

<!-- image -->

Figure 5. Tx to RFC Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 6. Isolation vs. Frequency

Figure 7. Input IP3 vs. Voltage

<!-- image -->

Figure 8. RFC to Rx Insertion Loss vs. Frequency over Temperature

<!-- image -->

13975-010

Figure 9. Return Loss vs. Frequency

<!-- image -->

## 2015 MHZ TUNING

<!-- image -->

13975-011

Figure 10. Tx to RFC Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 11. Isolation vs. Frequency

<!-- image -->

Figure 12. Input IP3 vs. Voltage

Figure 13. RFC to Rx Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 14. Return Loss vs. Frequency

<!-- image -->

## 2350 MHZ TUNING

<!-- image -->

Figure 15. Tx to RFC Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 16. Isolation vs. Frequency

<!-- image -->

Figure 17. Input IP3 vs. Voltage

Figure 18. RFC to Rx Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 19. Return Loss vs. Frequency

<!-- image -->

## 2600 MHZ TUNING

<!-- image -->

13975-021

Figure 20. Tx to RFC Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 21. Isolation vs. Frequency

<!-- image -->

Figure 22. Input IP3 vs. Voltage

Figure 23. RFC to Rx Insertion Loss vs. Frequency over Temperature

<!-- image -->

Figure 24. Return Loss vs. Frequency

<!-- image -->

## APPLICATIONS INFORMATION

Figure 25. Applications Circuit

<!-- image -->

## COMPONENTS FOR SELECTED FREQUENCIES

## Table 5. Evaluation Board Components by Frequency

|  | Tuned Frequency 1 | Tuned Frequency 1 | Tuned Frequency 1 | Tuned Frequency 1 |
| - | - | - | - | - |
| Component | 1843MHz | 2015MHz | 2350MHz | 2600MHz |
| C1, C3, C5 2 | 330 pF | 330 pF | 330 pF | 330 pF |
| C2 | 1.2 pF | 0.8 pF | 0.6 pF | 0.7 pF |
| C6 | 0.5 pF | N/A | N/A | N/A |
| C7 | 3.0 pF | 2.4 pF | 2.0 pF | 1.5 pF |
| L1 3, 4 | 5.1 nH | 4.3 nH | 2.0 nH | 1.6 nH |
| L2 5 | 4.3 nH | 3.9 nH | 3.3 nH | 2.7 nH |

## HMC546LP2E

## EVALUATION PCB

When using the circuit board in an application, generate proper RF circuit design techniques. Ensure that signal lines have 50 Ω impedance and that the package ground leads and exposed paddle are connected directly to the ground plane, as shown in Figure 26. The evaluation circuit board shown in Figure 26 is available from Analog Devices, Inc., upon request.

## Bill of Materials

## Table 6. Bill of Materials 1

| Item 2 | Description |
| - | - |
| J1 to J3 | PCB mount SMARF connector |
| J4 to J6 | DC pins |
| C1 to C3 | Capacitors, 0402 package |
| L1, L2 | Inductors |
| U1 | HMC546LP2E transmit/receive switches |
| PCB 3 | 110780 evaluation PCB |

- 1  When requesting an evaluation board, reference the appropriate evaluation PCB number listed in the Ordering Guide section.
- 2  Refer to Table 5 for component values.
- 3 Circuit board material: Rogers 4350.

Figure 26. Evaluation Printed Circuit Board (PCB)

<!-- image -->

## OUTLINE DIMENSIONS

PKG-000000

<!-- image -->

12-08-2015-A

Figure 27. 6-Lead Lead Frame Chip Scale Package [LFCSP]

2 mm × 2mm Body and 0.90 mm Package Height (CP-6-10) Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | MSL Rating 2 | Package Description | Package Option | Package Marking 3 |
| - | - | - | - | - | - |
| HMC546LP2E | -40°C to +85°C | MSL1 | 6-Lead Lead Frame Chip Scale Package [LFCSP] | CP-6-10 | XXXX 546 |
| HMC546LP2ETR | -40°C to +85°C | MSL1 | 6-Lead Lead Frame Chip Scale Package [LFCSP] | CP-6-10 | XXXX 546 |
| 110782-HMC546LP2 115201-HMC546LP2 115202-HMC546LP2 |  |  | Evaluation Board, 1843 MHzTune Evaluation Board, 2015 MHzTune Evaluation Board, 2350 MHzTune Evaluation Board, 2600 MHzTune |  |  |
| 115203-HMC546LP2 |  |  |  |  |  |

<!-- image -->