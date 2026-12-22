<!-- lastmod 2017-03-16 -->
<!-- image -->

Data Sheet

## FEATURES

High output power: 14 dBm typical Input power drive: 0 dBm to 10 dBm

Single sideband (SSB) phase noise at 100 kHz offset:

-142 dBc/Hz

Output frequency (fOUT) isolation

16 dBc at fOUT = 15 GHz Hermetically sealed module (HSM) SMA field replaceable connectors -55°C to +85°C operating temperature

## APPLICATIONS

Clock generation applications Synchronous optical networking (SONET) optical carrier (OC)-192 and synchronous digital hierarchy (SDH) synchronous transport module (STM)-64 Point to point and very small aperture terminal (VSAT) radios Test instrumentation Military electronic warfare and radar Space

## GENERAL DESCRIPTION

The HMC-C056 is a ×2 active broadband frequency multiplier module, using gallium arsenide (GaAs), pseudomorphic high electron mobility transistor (pHEMT) technology in a miniature HSM. When driven by a 6 dBm signal, the multiplier provides 14 dBm typical output power from 8 GHz to 21 GHz. The fOUT isolation is 16 dBc at 15 GHz with respect to the output signal level.

## 8 GHz to 21 GHz, GaAs, pHEMT, x2 Active Frequency Multiplier Module

[HMC-C056](http://www.analog.com/HMC-C056?doc=hmc-c056.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The HMC-C056 is a frequency multiplier, featuring dc blocked inputs/outputs. The HMC-C056 is ideal for use in local oscillator (LO) multiplier chains for point to point and VSAT radios yielding reduced devices count vs. traditional approaches. The low additive SSB phase noise of -142 dBc/Hz at 100 kHz offset has minimal impact on system level noise performance.

## HMC-C056

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram.......................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Specifications............................................................... 3 |
| Absolute Maximum Ratings............................................................ 4 |

## REVISION HISTORY

This Hittite Microwave Products data sheet has been reformatted to meet the styles and standards of Analog Devices, Inc.

## 3/2017-Rev. 04.1110 to Rev. D

Updated Format  ..................................................................  Universal

Changes to Features Section............................................................ 1

Changes to Table 1  ............................................................................ 3

Changes to Table 3  ............................................................................ 5

Updated Outline Dimensions ......................................................... 7

Changes to Ordering Guide ............................................................ 7

| ESD Caution...................................................................................4 |
| - |
| Pin Configuration and Function Descriptions..............................5 |
| Interface Schematics .....................................................................5 |
| Typical Performance Characteristics ..............................................6 |
| Outline Dimensions..........................................................................8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

## ELECTRICAL SPECIFICATIONS

TA = 25°C, +VDC = 12 V, -VDC = -5 V, radio frequency (RF) input power = 6 dBm, unless otherwise noted.

## Table 1.

| Parameter | Min | Typ | Max | Unit |
| - | - | - | - | - |
| FREQUENCY RANGE |  |  |  |  |
| Input | 4 |  | 10.5 | GHz |
| Output | 8 |  | 21 | GHz |
| OUTPUT POWER, f OUT = 10 GHz to 20 GHz | 10 | 14 |  | dBm |
| f OUT ISOLATION (WITH RESPECTTO OUTPUT LEVEL) |  | 16 |  | dBc |
| INPUT POWER DRIVE | 0 |  | 10 | dBm |
| RETURN LOSS |  |  |  |  |
| Input |  | 14 |  | dB |
| Output |  | 10 |  | dB |
| SSB PHASE NOISE (100 kHz OFFSET), f OUT = 15 GHz |  | -142 |  | dBc/Hz |
| SUPPLY CURRENT |  |  |  |  |
| +V DC |  | 102 |  | mA |
| -V DC |  | 5 |  | mA |

## ABSOLUTE MAXIMUM RATINGS

Table 2.

| Parameter | Rating |
| - | - |
| RF Input, +V DC = 5V | 13dBm |
| Bias Supply Voltage |  |
| +V DC | 15V |
| -V DC | -15V |
| Temperature |  |
| Storage | -65°C to +150°C |
| Operating | -55°C to +85°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

Table 3. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | RF IN | Radio Frequency Input.Thispinisac-coupledandmatchedto50Ω.RF IN uses a female SMAfield replaceable connector. RFgroundis supplied bythe outer conductor of the SMAconnector. See Figure 3for the interface schematic. |
| 2, 6 | GND | Ground. One of these pins must be connected to power supply ground. See Figure 4 for the interface schematic. |
| 3 | +V DC | Positive Power Supply Voltage. Positive power supply voltage for the multiplier includes a linear regulator. See Figure 5 for the interface schematic. |
| 4 | RF OUT | Radio Frequency Output.This pin is ac-coupledandmatchedto50Ω.RF OUT uses a female SMAfield replaceable connector. RF ground is supplied by the outer conductor of the SMAconnector. SeeFigure 6for the interface schematic. |
| 5 | -V DC | Negative Power Supply Voltage. Negative power supply voltage for the multiplier includes a linear regulator. See Figure 7 for the interface schematic. |

## INTERFACE SCHEMATICS

<!-- image -->

Figure 3. RFIN and RF Ground Interface Schematic

<!-- image -->

Figure 4. GND Interface Schematic

<!-- image -->

Figure 5. +VDC Interface Schematic

Figure 6. RFOUT and RF Ground Interface Schematic

<!-- image -->

Figure 7. -VDC Interface Schematic

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 8. Output Power vs. Frequency at Various Temperatures at 6 dBm Drive Level

Figure 9. Output Power vs. Input Power

<!-- image -->

Figure 10. Output Power vs. RF Drive Level

<!-- image -->

15002-010

Figure 11. Isolation at 6 dBm Drive Level

<!-- image -->

15002-011

<!-- image -->

Figure 12. SSB Phase Noise vs. Offset Frequency, fOUT = 15 GHz, Input Power = 6 dBm

Figure 13. Input Return Loss vs. Frequency at 0 dBm Drive Level

<!-- image -->

Figure 14. Output Return Loss vs. Frequency at 0 dBm Drive Level

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

PKG-000000

0.230 (5.84)

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 15. 6-Lead Multichip Module Laminate, with Input/Output Connector [MODULE]

(HML-6-2) Dimensions shown in inches and (millimeters)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| HMC-C056 | -55°C to +85°C | 6-Lead Multichip Module Laminate, with Input/Output Connector [MODULE] | HML-6-2 |

## ORDERING GUIDE

1  The HMC-C056 is a RoHS Compliant Part.

<!-- image -->

11-18-2016-B