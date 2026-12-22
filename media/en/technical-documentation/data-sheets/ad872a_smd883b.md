<!-- lastmod 2015-10-20 -->
<!-- image -->

## SMD/883B

## Scope

This specification covers the detail requirements for a complete monolithic 12-bit, 10 MSPS A/D converter with an on-chip, high performance track-and-hold amplifier (THA) and voltage reference. The electrical specifications match the Standard Microcircuit Drawing (SMD) 5962-93060 in effect at the release of this data sheet. For a copy of the latest official SMD, contact DESC-ELDS.

## Part Number/Case Outline

For case outline dimensions, see Package Information Appendix of General Specification ADI-M-1000. The complete part numbers of these SMD and 883 devices are as follows:

| Device | SMD | ADI 883B | Package | Package Designation | Package Designation |
| - | - | - | - | - | - |
| Type | Part Number | Part Number | Description | ADI | MIL-STD-1835 |
| 01 | 5962-9306001MXA | AD872ASD/883B | 28-Pin Side Brazed DIP | D-28 | CDIP2-T28 |
| 02 | 5962-9306002MYA | AD872ASE/883B | 44-Terminal LCC | E-44A | CQCCI-N44 |

## Absolute Maximum Ratings (TA = +25 C unless otherwise noted) 1

| AV DD to AGND . . . . . . . . . . . . . . . . | . . . . - 0.5 V to +6.5 V |
| - | - |
| AV SS to AGND . . . . . . . . . . . . . . . . | . . . . - 6.5 V to +0.5 V |
| DV DD ,DRV DD 2 to DGND, DRGND 2 | . . . . - 0.5 V to +6.5 V |
| DRV DD toDV DD 2 . . . . . . . . . . . . . . . | . . . . - 6.5 V to +6.5 V |
| DRGND to DGND 2 . . . . . . . . . . . . | . . . . - 0.3 V to +0.3 V |
| AGND to DGND . . . . . . . . . . . . . . | . . . . . . . -1 V to +1 V |
| AV DD to DV DD . . . . . . . . . . . . . . . . . | . . . . - 6.5 V to +6.5 V |
| Clock Input, OEN 2 to DGND . . . . . | -0.5 V to DV DD + 0.5 V |
| Digital Outputs to DGND . . . . . . . . | -0.5 V to DV DD + 0.3 V |
| REF IN to AGND . . . . . . . . . . . . . . | . . . . . . .AV SS to AV DD |
| V INA , to V INB , REF IN to AGND . . . | . . . . - 6.5 V to +6.5 V |
| Storage Temperature Range . . . . . . | . . . - 65 C to +150 C |
| Lead Temperature (Soldering 10 sec) | . . . . . . . . . . . +300 C |

## Recommended Operating Conditions 2

Operating Ambient Temperature Range . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . -55 C to +125 C

## Thermal Characteristics

| Thermal Resistance, Junction-to-Case (q JC ) for D-28 . . . . | . .28 C/W |
| - | - |
| Thermal Resistance, Junction-to-Ambient (q JA ) for D-28 | . 60 C/W |
| Thermal Resistance, Junction-to-Case (q JC ) for E-44A . . . | . .20 C/W |
| Thermal Resistance, Junction-to-Ambient (q ) for E-44A | . 70 C/W |

## NOTES

1 Permanent damage may occur if any absolute maximum rating is exceeded. Functional operation is not implied and device reliability may be impaired by exposure to higher-than-recommended voltages for extended periods of time.

2 Device Type 02 only.

J A

## Complete 12-Bit 10 MSPS Monolithic A/D Converter

AD872A

## AD872A-SPECIFICATIONS

## Table 1. Electrical Performance Characteristics

| Test | Symbol | Conditions AV DD = +5 V, AV SS = -5 V, DV DD = +5 V, DRV DD = +5 V unless otherwise specified | Group A Subgroups | Device Type | Limits Min | Max | Units |
| - | - | - | - | - | - | - | - |
| Resolution | RES |  | 1, 2, 3 | 01, 02 | 12 |  | Bits |
| Differential Nonlinearity 1 | DNL | All Codes Histogram | 1, 2, 3 | 01, 02 | 12 |  | Bits |
| Zero Error | B POE |  | 1 | 01, 02 |  | 0.75 | - % FSR |
| Gain Error | A E |  | 1 | 01, 02 |  | 1.25 | - % FSR |
| Zero Error Drift | TCB POE | External 2.5 V Reference | 2, 3 | 01, 02 |  | 0.30 | - % FSR |
| Gain Error Drift | TCA INT | Internal 2.5 V Reference | 2, 3 | 01, 02 |  | 1.75 | - % FSR |
| Gain Error Drift | TCA EXT | External 2.5 V Reference | 2, 3 | 01, 02 |  | 0.5 | - % FSR |
| Power Supply Rejection | PSR | See Note 2 | 1, 2, 3 | 01, 02 |  | 0.125 | - % FSR |
| Analog Input Range | V IN |  | 1, 2, 3 | 01, 02 |  | 1 | - V |
| Input Resistance | R IN | T A = +25 C |  | 01, 02 | 50 typ |  | k W |
| Input Capacitance | C IN | T A = +25 C |  | 01, 02 | 10 typ |  | pF |
| Internal Reference Output Voltage | V REF |  | 1, 2, 3 | 01, 02 | 2.46 | 2.54 | V |
| Power Dissipation | PD |  | 1, 2, 3 | 01, 02 |  | 1.3 | W |
| Power Supply Current | IAV DD |  | 1, 2, 3 | 01, 02 |  | 92 | mA |
| Power Supply Current | IAV SS |  | 1, 2, 3 | 01, 02 |  | 150 | mA |
| Power Supply Current | IDV DD |  | 1, 2, 3 | 01, 02 |  | 21 | mA |
| Power Supply Current | IDRV DD |  | 1, 2, 3 | 02 |  | 2 | mA |
| Signal-to-Noise and Distortion Ratio | S/(N + D) | f IN = 1 MHz; f S = 10 MHz | 1, 2, 3 | 01 | 61 |  | dB |
| Total Harmonic Distortion | THD | f IN = 1 MHz; f S = 10 MHz | 1, 2, 3 | 01 |  | -62 | dB |
| Logic Input High Voltage | V IH |  | 1, 2, 3 | 01, 02 | 2.0 |  | V |
| Logic Input Low Voltage | V IL |  | 1, 2, 3 | 01, 02 |  | 0.8 | V |
| Logic Input High Current (CLK) | I IH |  | 1, 2, 3 | 01 |  | 115 | -m A |
| Logic Input Low Current (CLK) | I IL |  | 1, 2, 3 | 01 |  | 115 | -m A |
| Logic Input High Current (OEN, CLK) | I IH |  | 1, 2, 3 | 02 |  | 115 | -m A |
| Logic Input Low Current (OEN, CLK) | I IL |  | 1, 2, 3 | 02 |  | 115 | -m A |
| Logic Output High Voltage ( MSB -Bit 12, OTR) | V OH | I SOURCE = 500 m A | 1, 2, 3 | 01, 02 | 2.4 |  | V |
| Logic Output Low Voltage ( MSB -Bit 12, OTR) | V OL | I SINK = 1.6 mA | 1, 2, 3 | 01, 02 |  | 0.4 | V |
| Leakage | I Z | Three State | 1, 2, 3 | 02 |  | 10 | -m A |
| Clock Period | t C | See Figure 1. | 9, 10, 11 | 01, 02 | 100 |  | ns |
| Output Delay | t OD | See Figure 1. | 9, 10, 11 | 01, 02 | 10 |  | ns |

NOTES

1 Minimum resolution for which 'No Missing Codes' is guaranteed.

2 Test conditions for PSR: 4.75 V £ AVDD £ 5.25 V, -5.25 V £ AVSS £ -4.75 V, 4.75 V £ DVDD £ 5.25 V.

## Functional Block Diagram and Terminal Assignment

<!-- image -->

*ONLY AVAILABLE ON 44-PIN SURFACE MOUNT PACKAGE

D-28 Package

<!-- image -->

Figure 1. Timing Diagram

<!-- image -->

## E-44A  Package

<!-- image -->

## SWITCHING SPECIFICATIONS

(TMIN to TMAX with AVDD = +5 V, DVDD = +5 V, DRVDD = +5 V, AVSS = -5 V; V IL = 0.8 V, V IH = 2.0 V. These characteristics are included for design guidance only and are not tested or guaranteed.)

| Parameter | Symbol | Limits | Units |
| - | - | - | - |
| CLOCK Pulse Width High CLOCK Pulse Width Low Clock Duty Cycle Pipeline Delay (Latency) | t CH t CL | 45 45 40 60 3 | ns min ns min % min (50% typ) % max Clock Cycles |

<!-- image -->

## Microcircuit Technology Group

This microcircuit is covered by technology group (93).

## Life Test /Burn-In Circuit

Steady state life test is per MIL-STD-883 Method 1005. Burn-in is per MIL-STD-883 Method 1015 test condition (B).

OUTLINE DIMENSIONS

<!-- image -->

Dimensions shown in inches and (mm).

E-44A 44-Terminal Ceramic Leadless Chip Carrier

D-28 28-Lead Side Brazed DIP

<!-- image -->