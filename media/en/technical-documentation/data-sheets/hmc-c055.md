<!-- lastmod 2015-04-22 -->
<!-- image -->

<!-- image -->

<!-- image -->

## Typical Applications

the hMC-C055 is ideal for:

- EW Receivers
- Weather &amp; Military Radar
- Satellite Communications
- Beamforming Modules

## functional Diagram

<!-- image -->

## HMC-C055

## 22.5° MMIC 4-BIT DIGITAL PhAse shIfTer MoDuLe, 8 - 12 Ghz

## features

Low rMs Phase error: 6°

Low insertion Loss: 7 dB

excellent flatness

360° Coverage, LsB = 22.5°

hermetically sealed Module

field replaceable sMa female Connectors

## General Description

the hMC-C055 is a 4-bit digital phase shifter which is rated from 8 to 12 Ghz, providing 0 to 360 degrees of  monotonic  phase  coverage,  with  a  LsB  of  22.5 degrees.  the  hMC-C055  features  a  very  low  rMs phase  error  of  6  degrees  and  a  low  insertion  loss variation of ±1 dB across all phase states. this high accuracy phase shifter requires a single DC voltage of  -5V  and  is  internally  matched  to  50  Ohms.  the package  is  a  hermetically  sealed  module  that  can utilize  field  replaceable  sMa  connectors  or  be  used as a drop-in module.

## electrical specifications, T A = +25° C, 50 ohm system, Control Voltage= 0/+5V, -Vdc = -5V

| Parameter | Min. | typ. | Max. | Units |
| - | - | - | - | - |
| frequency range | 8 |  | 12 | Ghz |
| insertion Loss* |  | 7 | 8.5 | dB |
| input return Loss* |  | 10 |  | dB |
| Output return Loss* |  | 8 |  | dB |
| Phase error* |  | ±10 | ±17 | deg |
| rMs Phase error |  | 6 |  | deg |
| Gain Variation* |  | ±1 |  | dB |
| input Power for 1 dB Compression |  | 24 |  | dBm |
| input third Order intercept |  | 38 |  | dBm |
| Control Voltage Current |  | 2.5 |  | ma |

*Note: all states shown v04.0711

<!-- image -->

<!-- image -->

Insertion Loss, All states

<!-- image -->

Input return Loss, All states

<!-- image -->

output return Loss, All states

<!-- image -->

v04.0711

## 22.5° MMIC 4-BIT DIGITAL PhAse shIfTer MoDuLe, 8 - 12 Ghz

Normalized Loss, All states

<!-- image -->

Phase error, All states

<!-- image -->

relative Phase shift, All states

<!-- image -->

<!-- image -->

v04.0711

<!-- image -->

relative Phase shift, rMs, Average, Max, All states

<!-- image -->

Input IP2, All states

<!-- image -->

rMs Phase error vs. Temperature

<!-- image -->

## 22.5° MMIC 4-BIT DIGITAL PhAse shIfTer MoDuLe, 8 - 12 Ghz

Input IP3, All states

<!-- image -->

Input P1dB, All states

<!-- image -->

Insertion Loss vs. Temperature All states

<!-- image -->

<!-- image -->

<!-- image -->

## Phase error vs. state

<!-- image -->

## Absolute Maximum ratings

| input Power (rf1, rf2) (8-12 Ghz) | +27 dBm (t= +85 °C) |
| - | - |
| Channel temperature (tc) | 150 °C |
| supply Voltage (-Vdc) | -5.5V |
| Control Voltage | 5.5V |
| storage temperature | -65 to +150 °C |
| Operating temperature | -40 to +85 °C |

<!-- image -->

v04.0711

## 22.5° MMIC 4-BIT DIGITAL PhAse shIfTer MoDuLe, 8 - 12 Ghz

## Truth Table

| Control Voltage input | Control Voltage input | Control Voltage input | Control Voltage input | Phase shift (Degree) |
| - | - | - | - | - |
| 22.5 | 45 | 90 | 180 | rfiN - rfOUt |
| 0 | 0 | 0 | 0 | reference |
| 1 | 0 | 0 | 0 | 22.5 |
| 0 | 1 | 0 | 0 | 45 |
| 0 | 0 | 1 | 0 | 90 |
| 0 | 0 | 0 | 1 | 180 |
| 1 | 1 | 1 | 1 | 337.5 |

any combination of the above states will provide a phase shift approximately equal to the sum of the bits selected.

## Control Voltage

| state | Bias Condition |
| - | - |
| Low (0) | 0V |
| high (1) | +5V |

<!-- image -->

<!-- image -->

## outline Drawing

<!-- image -->

## Package Information

| Package type | C-6 |
| - | - |
| Package Weight [1] | 17.4 gms [2] |
| Spacer Weight | 3 gms [2] |

- [1] includes the connectors
- [2] ±1 gms tolerance

## NOtes:

1. PaCKaGe, LeaDs, COVer MateriaL: KOVar™
2. PLatiNG: eLeCtrOLYtiC GOLD 50 MiCrOiNChes MiN., OVer eLeCtrOLYtiC NiCKeL 75 MiCrOiNChes MiN
3. MOUNtiNG sPaCer: NiCKeL PLateD aLUMiNUM
4. aLL DiMeNsiONs are iN iNChes [MiLLiMeters]
5. TOLERANCES ±0.010 [0.25] UNLESS OTHERWISE SPECIFIED
6. fieLD rePLaCeaBLe sMa CONNeCtOrs teNsOLite 5602 - 5CCsf Or eQUiVaLeNt
7. tO MOUNt MODULe tO sYsteM PLatfOrM rePLaCe 0 -80 HARDWARE WITH DESIRED MOUNTING SCREWS

v04.0711

## 22.5° MMIC 4-BIT DIGITAL PhAse shIfTer MoDuLe, 8 - 12 Ghz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | function | Description | interface schematic |
| - | - | - | - |
| 1 | RF1 & rf Ground | rf input connector, coaxial female, field replaceable. this pin is aC coupled and matched to 50 Ohms. |  |
| 2 | GND | this pin must be connected to rf/DC ground. |  |
| 3, 4 | N/C | the pins are not connected internally; however, all data shown herein was measured with these pins connected to rf/DC ground externally. |  |
| 5 | -Vdc | -5V DC Voltage |  |
| 6 | RF2 & rf Ground | rf input connector, coaxial female, field replaceable. this pin is aC coupled and matched to 50 Ohms. |  |
| 7 - 10 | 180, 45, 90, 22.5 | Control voltage input. see truth table and control voltage tables. |  |

v04.0711

## 22.5° MMIC 4-BIT DIGITAL PhAse shIfTer MoDuLe, 8 - 12 Ghz