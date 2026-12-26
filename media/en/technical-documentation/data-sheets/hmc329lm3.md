<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

## Typical Applications

The HMC329LM3 is ideal for:

- Point-to-Point Radios
- Point-to-Multi-Point Radios
- SATCOM
- RADAR

## Functional Diagram

<!-- image -->

## Electrical Specifi  cations, T A = +25° C

|  | LO = +13 dBm, IF = 1 GHz | LO = +13 dBm, IF = 1 GHz | LO = +13 dBm, IF = 1 GHz | LO = +13 dBm, IF = 1 GHz | LO = +13 dBm, IF = 1 GHz | LO = +13 dBm, IF = 1 GHz | Units |
| - | - | - | - | - | - | - | - |
| Parameter | Min. | Typ. | Max. | Min. | Typ. | Max. | Units |
| Frequency Range, RF & LO |  | 26 - 32 |  |  | 32 - 40 |  | GHz |
| Frequency Range, IF |  | DC - 8 |  |  | DC - 8 |  | GHz |
| Conversion Loss |  | 8 | 10 |  | 9 | 11 | dB |
| Noise Figure (SSB) |  | 8 | 10 |  | 9 | 11 | dB |
| LO to RF Isolation | 30 | 37 |  | 27 | 32 |  | dB |
| LO to IF Isolation | 29 | 35 |  | 24 | 30 |  | dB |
| RF to IF Isolation | 23 | 28 |  | 21 | 26 |  | dB |
| IP3 (Input) | 16 | 19 |  | 16 | 20 |  | dBm |
| IP2 (Input) | 45 | 55 |  | 46 | 56 |  | dBm |
| 1 dB Compression (Input) | 9 | 11 |  | 7 | 10 |  | dBm |

v01.0505

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

## Features

Passive:  No DC Bias Required

Input IP3:  +19 dBm

LO/RF Isolation:  35 dB

Leadless SMT Package, 25 mm 2

## General Description

The HMC329LM3 is a 26 - 40 GHz surface mount, passive,  double-balanced  MMIC  mixer  in  a  SMT leadless  chip  carrier  package.  The  mixer  can  be used  as  a  downconverter  or  upconverter.  Excellent isolations  are  provided  by  on-chip  baluns.  The  chip requires  no  external  components  and  no  DC  bias. All data is with the non-hermetic, epoxy sealed LM3 package mounted in a 50 Ohm test fi  xture. Utilizing the HMC329LM3  eliminates the need for wirebonding,  thereby  providing  a  consistent  connection interface for the customer.

<!-- image -->

<!-- image -->

Conversion Gain vs. Temperature @ LO = +13 dBm

<!-- image -->

Conversion Gain vs. LO Drive

<!-- image -->

IF Bandwidth and IF Return Loss @ LO = +13 dBm

<!-- image -->

v01.0505

## HMC329LM3

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

<!-- image -->

Isolation vs. Frequency @ LO +13 dBm

<!-- image -->

LO  and RF Return Loss @ LO = +13 dBm

<!-- image -->

<!-- image -->

<!-- image -->

Input IP3 vs. LO Drive*

<!-- image -->

Input IP2 vs. LO Drive*

<!-- image -->

Input P1dB vs. Temperature @ LO = +13 dBm

<!-- image -->

v01.0505

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

Input IP3 vs.

## Temperature @ LO = +13 dBm

<!-- image -->

Input IP2 vs. Temperature @ LO = +13 dBm

<!-- image -->

MxN Spurious Outputs as a Down Converter

|  | nLO | nLO | nLO | nLO | nLO |
| - | - | - | - | - | - |
| mRF | 0 | 1 | 2 | 3 | 4 |
| 0 | xx | 7 |  |  |  |
| 1 | 19 | 0 | 41 |  |  |
| 2 |  | 69 | 57 | 67 |  |
| 3 |  |  | 74 | 69 | 71 |
| 4 |  |  |  | 74 | 74 |

RF = 31 GHz @ -10 dBm

LO = 32 GHz @ +13 dBm

All values in dBc below IF output power level.

<!-- image -->

v01.0505

<!-- image -->

## Absolute Maximum Ratings

| RF / IF Input | +13 dBm |
| - | - |
| LO Drive | +27 dBm |
| IF DC Current | ±2 mA |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to +85 °C |
| ESD Sensitivity (HBM) | Class 1B |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

## Outline Drawing

<!-- image -->

## NOTES:

1.  MATERIAL: PLASTIC
2.  PLATING: GOLD OVER NICKEL
3.  ALL DIMENSIONS IN INCHES (MILLIMETERS)
4.  ALL TOLERANCES ARE ±0.005 (±0.13)
5.  ALL GROUNDS MUST BE SOLDERED TO PCB RF GROUND
6.    ·  INDICATES PIN 1

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1, 2, 3 | N/C | This pin may be connected to the PCB ground or left unconnected. |  |
| 4 | RF | This pin is DC coupled and matched to 50 Ohm from 25 to 40 GHz. |  |
| 5 | IF | This pin is DC coupled. For applications not requiring operation to DC, this port should be DC blocked externally using a series capacitor whose value has been chosen to pass the necessary IF frequency range. For operation to DC, this pin must not source or sink more than 2 mA of cur- rent or part non-function and possible part failure will result. |  |
| 6 | LO | This pin is DC coupled and matched to 50 Ohm from 25 to 40 GHz. |  |
|  | GND | Package base must be soldered to PCB RF ground. |  |

v01.0505

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

v01.0505

## HMC329LM3

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

<!-- image -->

The grounded Co-Planar Wave Guide (CPWG) PCB input/output transitions allow use of Ground-Signal-Ground (GSG) probes for testing.  Suggested probe pitch is 400 mm (16 mils).  Alternatively, the board can be mounted in a metal housing with 2.4 mm coaxial connectors.

## Evaluation Circuit Board Layout Design Details

LM3 package mounted to evaluation PCB

| Layout Technique | Micro Strip to CPWG |
| - | - |
| Material | Rogers 4003 with 1/2 oz. Cu |
| Dielectric Thickness | 0.008' (0.20 mm) |
| Microstrip Line Width | 0.018' (0.46 mm) |
| CPWG Line Width | 0.016' (0.41 mm) |
| CPWG Line to GND Gap | 0.005' (0.13 mm) |
| Ground Via Hole Diameter | 0.008' (0.20 mm) |

<!-- image -->

<!-- image -->

v01.0505

<!-- image -->

## Suggested LM3 PCB Land Pattern

<!-- image -->

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz

<!-- image -->

<!-- image -->

## Recommended SMT Attachment Technique

## Preparation &amp; Handling of the LM3 Millimeterwave Package for Surface Mounting

The HMC LM3 package was designed to be compatible with high volume surface mount PCB assembly processes.  The LM3 package requires  a  specifi  c  mounting  pattern  to  allow  proper  mechanical attachment and to optimize electrical performance at millimeterwave frequencies. This PCB layout pattern can be found on each LM3 product data sheet.  It can also be provided as an electronic drawing upon request from Hittite Sales &amp; Application Engineering.

## Follow these precautions to avoid permanent damage:

Cleanliness: Observe proper handling procedures to ensure clean devices  and  PCBs.  LM3  devices  should  remain  in  their  original

<!-- image -->

packaging until component placement to ensure no contamination or damage to RF, DC &amp; ground contact areas.

Static Sensitivity:  Follow ESD precautions to protect against ESD strikes.

General Handling: Handle the LM3 package on the top with a vacuum collet or along the edges with a sharp pair of bent tweezers. Avoiding damaging the RF, DC, &amp; ground contacts on the package bottom. Do not apply excess pressure to the top of the lid.

Solder Materials &amp; Temperature Profi  le:  Follow the information contained in the application note. Hand soldering is not recommended.  Conductive epoxy attachment is not recommended.

Solder Paste:  Solder paste should be selected based on the user's experience and be compatible with the metallization systems used.  See the LM3 data sheet Outline drawing for pin &amp; ground contact metallization schemes.

Solder Paste Application:  Solder paste is generally applied to the PCB using either a stencil printer or dot placement. The volume of solder paste will be dependent on PCB and component layout and should be controlled to ensure consistent mechanical &amp; electrical performance.  Excess solder may create unwanted electrical parasitics at high frequencies.

Solder Refl  ow:  The soldering process is usually accomplished in a refl  ow oven but may also use a vapor phase process.  A solder refl  ow profi  le is suggested above.

Prior to refl  owing product, temperature profi  les should be measured using the same mass as the actual assemblies. The thermocouple should be moved to various positions on the board to account for edge and corner effects and varying component masses. The fi  nal profi  le should be determined by mounting the thermocouple to the PCB at the location of the device.

Follow solder paste and oven vendor's recommendations when developing a solder refl  ow profi  le.  A standard profi  le will have a steady ramp up from room temperature to the pre-heat temperature to avoid damage due to thermal shock. Allow enough time between reaching pre-heat temperature and refl  ow for the solvent in the paste to evaporate and the fl  ux to completely activate.  Refl  ow must then occur prior to the fl  ux being completely driven off.  The duration of peak refl  ow temperature should not exceed 15 seconds. Packages have been qualifi  ed to withstand a peak temperature of 235°C for 15 seconds. Verify that the profi  le will not expose device to temperatures in excess of  235°C.

Cleaning:  A water-based fl  ux wash may be used.

v01.0505

## GaAs MMIC DOUBLE-BALANCED SMT MIXER, 26 - 40 GHz