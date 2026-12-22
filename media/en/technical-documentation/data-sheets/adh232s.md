<!-- lastmod 2019-08-29 -->
<!-- image -->

## 1.0 SCOPE

This specification documents the detail requirements for space qualified die per MIL-PRF-38534 class K except as modified herein.

The manufacturing flow described in the SPACE DIE BROCHURE is to be considered a part of this specification.

This datasheet specifically details the space grade version of this product. A more detailed operational description and a complete datasheet for commercial product grades can be found at www.analog.com/HMC232

- 2.0 Part Number . The complete part number(s) of this specification follow:

Part Number HMC8800

## Description

DC-15GHz High Isolation SPDT Switch Die

## 3.0 Die Information

## 3.1 Die Dimensions

| Die Size | DieThickness | Bond Pad and Backside Metalization |
| - | - | - |
| 41 mil x 81 mil | 4 mil ± 0.5 mil | Au |

## 3.2 Die Picture

<!-- image -->

| Control Input | Control Input | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFC to RF1 | RFC to RF2 |
| High | Low | ON | OFF |
| Low | High | OFF | ON |

Caution: Do not 'Hot Switch' power levels greater than +26 dBm (VCTL = 0/-5 VDC)

1. RF1*
2. A**
3. B**
4. RFC*
5. A**
6. B**
7. RF2*
8. A**
9. B**
10. A**
11.  Die bottom must be connected to RF ground
12.  No connection required for unlabeled pads
13.  * (DC coupled, matched to 50 ohms, blocking cap required if RF line potential not equal to 0V)
14.  ** Using any one of the A and any one of the B Pads connection is acceptable

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable. However,  no  responsibility  is  assumed  by  Analog  Devices  for  its  use,  nor  for  any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective companies.

## High Isolation SPDT Switch DC to 15 GHz Die

ADH232S

## ADH232S

## 3.3     Absolute Maximum Ratings 1/

| RF Input Power (Vctl = -5V) (0.5 - 15GHz)...............................................+30dBm (@ +50 ⁰ C) |
| - |
| Control Voltage Range (A & B)........................................................................+1 V to -7.5 Vdc |
| Channel Temperature......................................................................................................150  C |
| Thermal resistance ........................................................................................................92  C/W |
| Storage Temperature.......................................................................................-65  C to +150  C |
| Operating Temperature......................................................................................-55  C to +85  C |
| ESD Sensitivity (HBM).................................................................................................Class 1A |

Absolute Maximum Ratings Notes:

- 1/ Stresses above the absolute maximum rating may cause permanent damage to the device.  Extended operation at the maximum levels may degrade performance and affect reliability.

## 4.0 Die Qualification

In accordance with class-K version of MIL-PRF-38534, Appendix C, Table C-II, except as modified herein.

- (a) Pre-screen test post assembly required prior to die qualification, to remove all assembly related rejects.
- (b) Mechanical Shock or Constant Acceleration not performed; die qualification is performed in an open carrier.
- (c) Interim and post burn-in electrical tests will include static tests screened at +25  C only.

| Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics | Table I - Dice Electrical Characteristics |
| - | - | - | - | - | - |
| Parameter | Symbol | Conditions 1/, 2/, 3/, 4/ 50 ΩSystem | Limit Min | Limit Max | Units |
| Insertion Loss | IL | DC - 6 GHz DC - 10 GHz DC - 15 GHz |  | 1.6 2.2 2.9 | dB |
| Isolation | Iso | DC - 6 GHz DC - 10 GHz DC - 15 GHz | 50 45 40 |  | dB |
| Return Loss 'On State' | S11(on) | DC - 6 GHz DC - 15 GHz | 17 9 |  | dB |
| Return Loss RF1, RF2 'Off State' | S11(off) | DC - 6 GHz DC - 15 GHz | 12 9 |  | dB |
| Input Power for 1dB Compression | IP1dB | 0.5 - 15 GHz | 21 |  | dBm |

Table I Notes:

1/ Limits apply at +25  C only.

- 2/ Tested with VCTLA/B Low = -0.2V, High = -5V
- 3/ S-par data to be tabulated at 50MHz and every 1GHz, 1GHz to 15GHz. Pin = -25dBm
- 4/ P1dB shall be measured at 5GHz, 10GHz, 15GHz, Go-No-Go

C/W

## ADH232S

| Table II - Electrical Characteristics for Qualification Samples | Table II - Electrical Characteristics for Qualification Samples | Table II - Electrical Characteristics for Qualification Samples | Table II - Electrical Characteristics for Qualification Samples | Table II - Electrical Characteristics for Qualification Samples | Table II - Electrical Characteristics for Qualification Samples | Table II - Electrical Characteristics for Qualification Samples |
| - | - | - | - | - | - | - |
| Parameter | Symbol | Conditions 1/, 2/, 3/, 4/, 5/, 6/ -40C ≤ T A ≤ 85°C,50ohm system unless otherwise specified | Sub- groups | Min Limit | Max Limit | Units |
| Insertion Loss | IL | DC - 6.0 GHz | 4 |  | 1.6 | dB |
| Insertion Loss | IL | DC - 6.0 GHz | 5,6 |  | 1.7 | dB |
| Insertion Loss | IL | DC - 10.0 GHz | 4 |  | 2.2 | dB |
| Insertion Loss | IL | DC - 10.0 GHz | 5,6 |  | 2.3 | dB |
| Insertion Loss | IL | DC - 15.0 GHz | 4 |  | 2.9 | dB |
| Insertion Loss | IL | DC - 15.0 GHz | 5,6 |  | 3.0 | dB |
| Isolation | ISO | DC - 6.0 GHz | 4,5,6 | 55 |  | dB |
| Isolation | ISO | DC - 10.0 GHz | 4,5,6 | 50 |  | dB |
| Isolation | ISO | DC - 15.0 GHz | 4,5,6 | 45 |  | dB |
| Return Loss 'On State' | RL(on) | DC - 6.0 GHz | 4 | 18 |  | dB |
| Return Loss 'On State' | RL(on) | DC - 6.0 GHz | 5,6 | 17 |  | dB |
| Return Loss 'On State' | RL(on) | DC - 15.0 GHz | 4,5,6 | 12 |  | dB |
| Return Loss RF1, RF2, 'Off State' | RL(off) | DC - 6.0 GHz | 4,5,6 | 14 |  | dB |
| Return Loss RF1, RF2, 'Off State' | RL(off) | DC - 15.0 GHz | 4,5,6 | 12 |  | dB |
| Input Power for 1dB Compression | IP1dB | 0.5 - 15.0 GHz | 4,5,6 | 21 |  | dBm |
| Input Third Order Intercept (Two-Tone P IN = 7 dBmeach tone, 1MHz Separation) | IIP3 | 0.5 - 15.0 GHz | 4,5,6 | 42 |  | dBm |

Table II Notes:

- 1/ Pre burn-in and Post burn-in electrical require S-parameter testing only as defined. Final electrical tests shall incorporate power tests as defined.
- 2/ Temperature testing required for Final Electrical testing only
- 3/ Tested with VCTLA/B Low = -0.2 V, High = -5 V
- 4/ S-par data to be tabulated at 50MHz and every 1 GHz, 1 GHz to 15 GHz. Pin = -25 dBm
- 5/ P1dB shall be measured at 1 GHz to 15 GHz, 2 GHz steps
- 6/ IP3 shall be measured at 1 GHz to 15GHz, 2 GHz steps

| Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) | Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) | Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) | Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) | Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) | Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) | Table III - Endpoint and Delta Limits (+25°C) (Product is tested in accordance with Table II with the following exceptions) |
| - | - | - | - | - | - | - |
| Parameter | Symbol | Sub- groups | End-point | End-point | Delta | Units |
| Parameter | Symbol | Sub- groups |  | Max | Delta | Units |
| Insertion Loss | IL | 4 |  | 2.9 | ±0.5 | dB |

Table III Notes:

1/ Table II limits will not be exceeded

2/ 240 hour burn in and Group C end point electrical parameters. Deltas are performed at TA = 25°C

## ADH232S

## 5.0 Die Outline

<!-- image -->

## NOTES:

- 1.ALLDIMENSIONSININCHES[MILLIMETERS]
- 2.BONDPADSARE0.004"SQUARE
- 3.TYPICALBONDPADSPACINGCENTERTOCENTERIS.006
- 4.BACKSIDEMETALIZATION:GOLD
- 5.BONDPADMETALIZATION:GOLD

6.BACKSIDEOFDIEISGROUND

- 7.DIETHICKNESSIS.004"
- 8.NOCONNECTIONREQUIREDFORUNLABLEDBONDPADS
1. RF1*
2. A**
3. B**
4. RFC*
5. A**
6. B**
7. RF2*
8. A**
9. B**
10. A**
-  Die bottom must be connected to RF ground
-  No connection required for unlabeled pads
-  * (DC coupled, matched to 50 ohms, blocking cap required if RF line potential not equal to 0V)
-  ** Using any one of the A and any one of the B Pads connection is acceptable

| Rev | Description of Change | Date |
| - | - | - |
| A | Initiate | 27-October-2015 |
| B | Changes to Section 3.2 (Absolute Maximum Ratings) and added clarification to sections 3.3 and 5.0 | 12-December- 2015 |
| C | Corrected minimum operating temperature from -40°C to -55°C, and corrected maximum operating temperature from 80°C to 85°C, corrected IP3 test conditions and notes in Table II, corrected numbering in Die Outline pin descriptions | 26-February-2018 |
| D | Add note to exceptions list clarifying test temperatures for interim and post burn-in electrical tests | 4-June-2019 |

<!-- image -->