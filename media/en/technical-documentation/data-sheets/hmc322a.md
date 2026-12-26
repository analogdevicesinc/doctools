<!-- lastmod 2016-05-02 -->
<!-- image -->

## Typical applications

this switch is suitable for usage in Dc - 8.0 Ghz 50ohm or 75-ohm systems:

- Broadband
- Fiber optics
- Switched Filter Banks
- wireless below 8 Ghz

## Functional Diagram

<!-- image -->

## HMC322ALP4E

v01.0316

## Gaas MMIC sP8T NON-REFLECTIVE sWITCH, DC - 8 GHz

## Features

Broadband Performance: Dc - 8.0 Ghz

high isolation: &gt;30 dB@ 6 Ghz

low insertion loss: 2.4 dB@ 6 Ghz

integrated 3:8 ttl Decoder

24 lead 4x4mm QFN Package: 9 mm2

## General Description

the hMc322AlP4e is a broadband non-reflective  GaAs  MeSFet  SP8t  switch  in  a  low cost  leadless  surface  mount  package.  covering  Dc to  8  Ghz,  this  switch  offers  high  isolation  and  low insertion loss. this switch also includes an on board binary  decoder  circuit  which  reduces  the  required logic control lines to three. the switch operates using a negative control voltage of 0/-5 volts, and requires a fixed bias of -5V. this switch is suitable for usage in 50-ohm or 75-ohm systems.

## Electrical specifications, T a = +25° C, With 0/-5V Control, 50 Ohm system

| Parameter | Parameter | Frequency | Min. | typ. | Max. | units |
| - | - | - | - | - | - | - |
| insertion loss | insertion loss | Dc - 2.0 Ghz Dc - 4.0 Ghz Dc - 8.0 Ghz |  | 1.8 2.0 2.5 | 2.5 2.7 2.9 | dB dB dB |
| isolation | isolation | Dc - 2.0 Ghz Dc - 4.0 Ghz Dc - 6.0 Ghz Dc - 8.0 Ghz | 35 30 25 20 | 50 45 40 35 |  | dB dB dB dB |
| return loss | 'on State' | Dc - 2.0 Ghz Dc - 8.0 Ghz | 9 6 | 17 15 |  | dB dB |
| return loss | 'off State' | Dc - 8.0 Ghz | 7 | 20 |  | dB |
| input Power for 1 dB compression | input Power for 1 dB compression | 0.5 - 8.0 Ghz | 19 | 26 |  | dBm |
| input third order intercept (two-tone input Power = +7 dBm each tone) | input third order intercept (two-tone input Power = +7 dBm each tone) | 0.5 - 8.0 Ghz | 36 | 40 |  | dBm |
| Switching characteristics triSe, tFAll (10/90% rF) toN, toFF (50% ctl to 10/90% rF) | Switching characteristics triSe, tFAll (10/90% rF) toN, toFF (50% ctl to 10/90% rF) | Dc - 8.0 Ghz |  | 25 150 |  | ns ns |

information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  however,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Speciflcations subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. trademarks and registered trademarks are the property of their respective owners.

For  price,  delivery,  and  to  place  orders:  Analog  Devices,  inc., one technology way, P.o. Box 9106, Norwood, MA 02062-9106 Phone: 781-329-4700 · order online at www.analog.com Application Support: Phone: 1-800-ANAloG-D

<!-- image -->

Insertion Loss vs. Temperature

<!-- image -->

## Return Loss

<!-- image -->

## HMC322ALP4E

v01.0316

## Gaas MMIC sP8T NON-REFLECTIVE sWITCH, DC - 8 GHz

## Isolation

<!-- image -->

0.1 and 1 dB Input Compression Point

<!-- image -->

Input Third Order Intercept Point

<!-- image -->

<!-- image -->

## Bias Voltage &amp; Current

| Vee range = -5.0 Vdc ± 10% | Vee range = -5.0 Vdc ± 10% | Vee range = -5.0 Vdc ± 10% |
| - | - | - |
| Vee (Vdc) | iee (typ.) (mA) | iee (Max.) (mA) |
| -5.0 | 5.0 | 9.0 |

## Control Voltages

| State | Bias condition |
| - | - |
| low | -3V to 0 Vdc @25 µA typical |
| high | -5 to -4.2 Vdc @5µAtypical |

## TTL Interface Circuit

<!-- image -->

## Note:

Control inputs A, B, and C can be driven directly with TTL logic with -5 Volts applied to the HCT logic gates Vee pin and to Vee (pin 8) of the RF Switch.

## HMC322ALP4E

v01.0316

## Gaas MMIC sP8T NON-REFLECTIVE sWITCH, DC - 8 GHz

## Truth Table

| control input | control input | control input | Signal Path State |
| - | - | - | - |
| A | B | c | rFcoM to: |
| high | high | high | rF1 |
| low | high | high | rF2 |
| high | low | high | rF3 |
| low | low | high | rF4 |
| high | high | low | rF5 |
| low | high | low | rF6 |
| high | low | low | rF7 |
| low | low | low | rF8 |

<!-- image -->

## absolute Maximum Ratings

| Bias Voltage range (Vee) | -7.0 Vdc |
| - | - |
| control Voltage range (A, B, & c) | Vee -0.5V to +1.0 Vdc |
| Storage temperature | -65 to +150 °c |
| operating temperature | -40 to +85 °c |
| Maximum input Power |  |
| insertion loss Path terminated Path | 26.5 dBm 24 dBm |
| channel temperature | 150 ° c |
| continuous Pdiss ( t = 85 ° c ) ( derate 5.34 mw/ ° c ) | 0.348w |
| thermal resistance |  |
| insertion loss Path terminated Path | 184 ° c /w 243 ° c /w |
| eSD Sensitivity (hBM) | class 1A |

## Outline Drawing

<!-- image -->

## Package Information

| Part Number | Package Body Material | lead Finish | MSl rating | Package Marking [2] |
| - | - | - | - | - |
| hMc322AlP4e | rohS-compliant low Stress injection Molded Plastic | 100% matte Sn | MSl3 [1] | h322A XXXX |

## HMC322ALP4E

v01.0316

## Gaas MMIC sP8T NON-REFLECTIVE sWITCH, DC - 8 GHz

<!-- image -->

<!-- image -->

## Pin Descriptions

| Pin Number | Function | Description | interface Schematic |
| - | - | - | - |
| 1, 3, 5, 7, 12, 14, 16, 18, 21, 23 | GND | Package bottom has exposed metal paddle that must also be connected to PcB rF ground. |  |
| 2, 4, 6, 13, 15, 17, 19, 22, 24 | rF1 - rF8 & rFc | this pin is Dc coupled and matched to 50 ohm. Blocking capacitors are required if rF line potential is not equal to 0V. |  |
| 8 | Vee | Supply Voltage = -5V ± 10% |  |
| 9 | ctlc | See truth table and control voltage table. |  |
| 10 | ctlB | See truth table and control voltage table. |  |
| 11 | ctlA | See truth table and control voltage table. |  |
| 20 | N/c | this pin should be connected to PcB rF ground to maximize isolation. |  |

## HMC322ALP4E

v01.0316

## Gaas MMIC sP8T NON-REFLECTIVE sWITCH, DC - 8 GHz

<!-- image -->

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB EV1HMC322aLP4  [1]

| item | Description |
| - | - |
| J1 - J9 | PcB Mount SMA rF connector |
| J10 - J14 | Dc Pin |
| c1 - c9 | 100 pF capacitor, 0402 Pkg. |
| u1 | hMc322AlP4e SP8t Switch |
| PcB [2] | 104687 evaluation PcB 1.73'x1.46' |

[2] circuit Board Material:  rogers 4350

the  circuit  board  used  in  the  application  should be  generated  with  proper  rF  circuit  design  techniques. Signal lines at the rF port should have 50 ohm impedance and the package ground leads and backside ground slug should be connected directly to  the  ground  plane  similar  to  that  shown  above. the evaluation circuit board shown above is available from Analog Devices inc. upon request.

## HMC322ALP4E

v01.0316

## Gaas MMIC sP8T NON-REFLECTIVE sWITCH, DC - 8 GHz