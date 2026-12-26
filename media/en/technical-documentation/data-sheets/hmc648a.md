<!-- lastmod 2017-02-06 -->
<!-- image -->

## Typical Applications

the HMc648ALP6e is ideal for:

- eW receivers
- Weather &amp; Military radar
- Satellite communications
- Beamforming Modules
- Phase cancellation

## Functional Diagram

<!-- image -->

## Electrical Specifications

T A = +25° C, Vss= -5V, Vdd= +5V , Control Voltage= 0/ +5V, 50 Ohm System

| Parameter | Min. | typ. | Max. | units |
| - | - | - | - | - |
| Frequency range | 2.9 |  | 3.9 | GHz |
| Insertion Loss* |  | 5 | 8 | dB |
| Input return Loss* |  | 16 |  | dB |
| output return Loss* |  | 17 |  | dB |
| Phase error* |  | ±5 | +10 / -15 | deg |
| rMS Phase error |  | 1.2 |  | deg |
| Amplitude Settling time (50% cntl to +/- 0.1dB margin of final rFout) |  | 175 |  | nS |
| Phase Settling time (50% cntl to +/-1 degree margin of final rFout) |  | 125 |  | nS |
| Insertion Loss Variation* |  | ±0.5 |  | dB |
| Input Power for 1 dB compression |  | 31 |  | dBm |
| Input third order Intercept |  | 45 |  | dBm |
| control Voltage current |  | 35 | 250 | µA |
| Bias control current |  | 5 | 15 | mA |

*Note: Major States Shown

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

## Features

Low rMS Phase error: 1.2°

Low Insertion Loss: 5 dB

High Linearity: +45 dBm

Positive control Logic

360° coverage, LSB = 5.625°

28 Lead 6x6mm SMt Package: 36mm2

## General Description

the  HMc648ALP6e  is  a  6-bit  digital  phase  shifter which  is  rated  from  2.9  -  3.9  GHz,  providing  360 degrees  of  phase  coverage,  with  a  LSB  of  5.625 degrees. the HMc648ALP6e features very low rMS phase error of 1.2 degrees and extremely low insertion loss variation of ±0.5 dB across all phase states. this  high  accuracy  phase  shifter  is  controlled  with positive control logic of 0/+5V. the HMc648ALP6e is housed in a compact 6x6 mm plastic leadless SMt package and is internally matched to 50 ohms with no external components.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

<!-- image -->

<!-- image -->

Relative Phase Shift Major States Including All Bits

<!-- image -->

<!-- image -->

Relative Phase Shift, RMS, Average, Max, All States

<!-- image -->

Input P1dB, Major States Only

<!-- image -->

Insertion Loss vs. Temperature, Major States Only

<!-- image -->

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

<!-- image -->

RMS Phase Error vs. Temperature

<!-- image -->

## Phase Error vs. State

<!-- image -->

<!-- image -->

## Absolute Maximum Ratings

| Input Power (rFIN) | 33 dBm (t= +85 °c) |
| - | - |
| Bias Voltage range (Vdd) | -0.2 to +12V |
| Bias Voltage range (Vss) | +0.2 to -12V |
| channel temperature (tc) | 150 °c |
| thermal resistance (channel to ground paddle) | 120 °c/W |
| Storage temperature | -65 to +150 °c |
| operating temperature | -40 to +85 °c |
| eSd Sensitivity | class1A Passed 250V |

<!-- image -->

eLectroStAtIc SeNSItIVe deVIce oBSerVe HANdLING PrecAutIoNS

## Truth Table

| control Voltage Input | control Voltage Input | control Voltage Input | control Voltage Input | control Voltage Input | control Voltage Input | Phase Shift (degrees) rFIN - rFout |
| - | - | - | - | - | - | - |
| Bit 1 | Bit 2 | Bit 3 | Bit 4 | Bit 5 | Bit 6 | Phase Shift (degrees) rFIN - rFout |
| 0 | 0 | 0 | 0 | 0 | 0 | reference* |
| 1 | 0 | 0 | 0 | 0 | 0 | 5.625 |
| 0 | 1 | 0 | 0 | 0 | 0 | 11.25 |
| 0 | 0 | 1 | 0 | 0 | 0 | 22.5 |
| 0 | 0 | 0 | 1 | 0 | 0 | 45.0 |
| 0 | 0 | 0 | 0 | 1 | 0 | 90.0 |
| 0 | 0 | 0 | 0 | 0 | 1 | 180.0 |
| 1 | 1 | 1 | 1 | 1 | 1 | 354.375 |

Any combination of the above states will provide a phase shift approximately equal to the sum of the bits selected.

*reference corresponds to monotonic setting

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

## Bias Voltage &amp; Current

| Vdd | Idd |
| - | - |
| 5.0 | 5.2mA |
| Vss | Iss |
| -5.0 | 5.2mA |

## Control Voltage

| State | Bias condition |
| - | - |
| Low (0) | 0 to 0.2 Vdc |
| High (1) | Vdd ±0.2 Vdc @35 µA typ. |

<!-- image -->

## Outline Drawing

<!-- image -->

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

1.  LeAdFrAMe MAterIAL: coPPer ALLoy
2.  dIMeNSIoNS Are IN INcHeS [MILLIMeterS].
3.  dIMeNSIoN doeS Not INcLude MoLdFLASH oF 0.15mm Per SIde.
4.  dIMeNSIoN doeS Not INcLude MoLdFLASH oF 0.25mm Per SIde.
5.  ALL GrouNd LeAdS MuSt Be SoLdered to PcB rF GrouNd.
6.  cLASSIFIed AS MoISture SeNSItIVIty LeVeL (MSL) 3.

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL rating | Package Marking [2] |
| - | - | - | - | - |
| HMc648ALP6e | roHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [1] | H648A XXXX |

- [1] Max peak reflow temperature of 260 °c
- [2] 4-digit lot number XXXX

<!-- image -->

## Pin Descriptions

| Pin Number | Function | description | Interface Schematic |
| - | - | - | - |
| 1 | Vdd | Voltage supply. |  |
| 2, 20 | GNd | these pins and exposed ground paddle must be connected to rF/dc ground. |  |
| 3 | rFIN | this port is dc coupled and matched to 50 ohms. |  |
| 4 - 18 | N/c | the pins are not connected internally; however, all data shown herein was measured with these pins connected to rF/dc ground externally. |  |
| 19 | rFout | this port is dc coupled and matched to 50 ohms. |  |
| 22 - 24, 26 - 28 | BIt6, BIt5, BIt4, BIt3, BIt2, BIt1 | control Input. See truth table and control voltage tables. |  |
| 25 | Vss | Voltage supply. |  |

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 117720  [1][3]

| Item | description |
| - | - |
| J1 - J2 | PcB Mount SMA rF connector |
| J3 | Header 2mm, 16 Pin |
| c1, c2 | 1000pF capacitor, 0402 Pkg. |
| u1 | HMc648ALP6e 6-Bit digital Phase Shifter |
| PcB [2] | 117718 evaluation PcB |

- [3] Please refer to part's pin description and functional diagram for pin out assignments on evaluation board.

the  circuit  board  used  in  the  final  application should  use  rF  circuit  design  techniques.  Signal lines  should  have  50  ohm  impedance  while  the package ground leads and exposed paddle should be connected directly to the ground plane similar to that shown. A sufficient number of via holes should be  used  to  connect  the  top  and  bottom  ground planes.  the  evaluation  board  should  be  mounted to an appropriate heat sink. the evaluation circuit board  shown  is  available  from  Analog  devices upon request.

## HMC648ALP6E

v01.0217

## GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz

<!-- image -->

Notes:

## HMC648ALP6E

v01.0217

GaAs MMIC 6-BIT DIGITAL PHASE SHIFTER, 2.9 - 3.9 GHz