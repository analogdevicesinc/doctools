<!-- lastmod 2017-03-01 -->
<!-- image -->

## Typical Applications

the hMc547ALP3e is ideal for:

- Basestation infrastructure

- Fiber Optics &amp; Broadband telecom

- Microwave Radio &amp; VSAt

- Military Radios, Radar, &amp; ecM

- test instrumentation

## Functional Diagram

<!-- image -->

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 20 GHz

## Features

high isolation:  &gt;50 dB up to 5 Ghz

&gt;40 dB up to 15 Ghz

Low insertion Loss:  1.8 dB @ 10 Ghz

2.5 dB @ 20 Ghz

Fast Switching

Non-Reflective Design

QFN SMt Package,  9 mm 2

## General Description

the hMc547ALP3e is a general purpose broadband high isolation non-reflective GaAs pheMt  SPDt  switch  in  low  cost  leadless  QFN surface mount  plastic  package.  covering  Dc  to 20  Ghz,  the  switch  offers  high  isolation  and  low insertion  loss.  the  switch  features  &gt;50  dB  isolation up  to  5  Ghz  and  &gt;40  dB  isolation  up  to  15  Ghz. the  switch  operates  using  complementary  negative control  voltage  logic  lines  of  -5/0V  and  requires  no bias  supply.  the  hMc547ALP3e  are  packaged  in leadless QFN 3x3 mm surface mount packages.

## Electrical Specifications, T A = +25° C, With 0/-5V Control, 50 Ohm System

| Parameter | Parameter | Frequency | Min. | typ. | Max. | Units |
| - | - | - | - | - | - | - |
| insertion Loss | insertion Loss | Dc - 6.0 Ghz Dc - 10.0 Ghz Dc - 15.0 Ghz Dc - 20.0 Ghz |  | 1.7 1.8 2.0 2.5 | 2.1 2.2 2.4 3.0 | dB dB dB dB |
| isolation | isolation | Dc - 6.0 Ghz Dc - 15.0 Ghz Dc - 20.0 Ghz | 43 35 31 | 48 40 36 |  | dB dB dB |
| Return Loss RFc | 'On State' | Dc - 6.0 Ghz Dc - 20 Ghz |  | 17 15 |  | dB dB |
| Return Loss RF1, RF2 'Off State' | Return Loss RF1, RF2 'Off State' | Dc - 6.0 Ghz Dc - 15.0 Ghz Dc - 20.0 Ghz |  | 26 17 11 |  | dB dB dB |
| input Power for 1 dB compression | input Power for 1 dB compression | 0.5 - 20.0 Ghz | 24 | 29 |  | dBm |
| input third Order intercept (two-tone input Power= +7 dBm each tone) | input third Order intercept (two-tone input Power= +7 dBm each tone) | 0.5 - 10.0 Ghz 0.5 - 20.0 Ghz |  | 47 45 |  | dBm dBm |
| Switching characteristics tRiSe, tFALL (10/90% RF) tON, tOFF (50% ctL to 10/90% RF) | Switching characteristics tRiSe, tFALL (10/90% RF) tON, tOFF (50% ctL to 10/90% RF) | Dc - 20 Ghz |  | 2 10 |  | ns ns |

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

v02.0217

<!-- image -->

Insertion Loss

<!-- image -->

Isolation Between Ports RFC and RF1/RF2

<!-- image -->

Input P1dB and P0.1dB Compression Point

<!-- image -->

v02.0217

## HMC547ALP3E

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 20 GHz

<!-- image -->

Isolation Between Ports RF1 and RF2

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

<!-- image -->

v02.0217

## Absolute Maximum Ratings

| RF input Power (Vctl = -5V) | +30 dBm |
| - | - |
| control Voltage Range (A & B) | +0.5V to -7.5 V |
| hot Switch Power Level (Vctl = -5V) | +23 dBm |
| channel temperature | 150 °c |
| terminated Power Level (Vctl =-5V) | +25dBm |
| thermal Resistance (insertion Loss Path) | 118 °c/w |
| thermal Resistance (terminated Path) | 200 °c/w |
| Storage temperature | -65 to +150 °c |
| Operating temperature | -40 to +85 °c |
| eSD Sensitivity (hBM) | class 1A |

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 20 GHz

## Control Voltages

| State | Bias condition |
| - | - |
| Low | 0 to -0.2V @10 uA Max. |
| high | -5V @3uA typ. to -7V @40 uA Max. (± 0.5 Vdc) |

## Truth Table

| control input | control input | Signal Path State | Signal Path State |
| - | - | - | - |
| A | B | RFc to RF1 | RFc to RF2 |
| high | Low | On | Off |
| Low | high | Off | On |

<!-- image -->

eLectROStAtic SeNSitiVe DeVice OBSeRVe hANDLiNG PRecAUtiONS

<!-- image -->

## Outline Drawing

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [2] |
| - | - | - | - | - |
| hMc547ALP3e | RohS-compliant Low Stress injection Molded Plastic | 100% matte Sn | MSL3 [1] | h547A XXXX |

- [1] Max peak reflow temperature of 260 °c
- [2] 4-Digit lot number XXXX

v02.0217

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 20 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | interface Schematic |
| - | - | - | - |
| 1, 5, 9, 12, 16 | N/c | this pin should be connected to PcB RF ground to maximize isolation |  |
| 2, 4, 6, 8, 13, 15 | GND | Package bottom has exposed metal paddle that must also be connected to PcB RF ground. |  |
| 3, 7, 14 | RFc, RF1, RF2 | this pin is Dc coupled and matched to 50 Ohm. Blocking capacitors are required if RF line potential is not equal to 0V. |  |
| 10 | B | See truth table and control voltage table. |  |
| 11 | A | See truth table and control voltage table. |  |

## Suggested Driver Circuit

<!-- image -->

v02.0217

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 20 GHz

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation EV1HMC547ALP3

| item | Description |
| - | - |
| J1 - J3 | PcB Mount SRi SMA connector |
| J4 - J6 | Dc Pin |
| R1 - R2 | 100 Ohm Resistor, 0603 Pkg. |
| U1 | hMc547ALP3e SPDt Switch |
| PcB [2] | 107521 evaluation PcB |

the circuit board used in the application should be generated with proper RF circuit design techniques. Signal  lines  at  the  RF  port  should  have  50  Ohm impedance  and  the  package  ground  leads  and package  bottom  should  be  connected  directly  to the ground plane similar to that shown above. the evaluation  circuit  board  shown  above  is  available from Analog Devices inc. upon request.

v02.0217

## GaAs MMIC SPDT NON-REFLECTIVE SWITCH, DC - 20 GHz