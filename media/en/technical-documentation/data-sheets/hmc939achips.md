<!-- lastmod 2017-06-23 -->
<!-- image -->

## Typical Applications

the hMC939A is ideal for:

- Fiber optics &amp; Broadband telecom
- Microwave radio &amp; VsAt
- Military radios, radar &amp; eCM
- space Applications

## Functional Diagram

<!-- image -->

## HMC939A

v02.0119

## 1.0 dB LSB GaAs MMIC 5-BIT DIGITAL ATTENUATOR, 0.1 - 40 GHz

## Features

1.0 dB lsB steps to 31 dB

single positive Control line per Bit

±1.0 dB typical Bit error

high input ip3: +43 dBm

Die size: 2.34 x 1.0 x 0.1 mm

## General Description

the  hMC939A  die  is  a  broadband  5-bit  gaAs  iC digital attenuator MMiC chip. Covering 0.1 to 40 ghz, the  insertion  loss  is  less  than  5  dB  typical.    the attenuator bit values are 1.0 (lsB), 2, 4, 8, 16 for a total  attenuation  of  31  dB.    Attenuation  accuracy  is excellent at less than ±1.0 dB typical step error with an  iip3  of  +43  dBm.  Five  control  voltage  inputs, toggled between +5V and 0V, are used to select each attenuation state.

## Electrical Specifications, T A = +25° C, With Vdd = +5V, Vss = -5V &amp; VCTL = 0/ +5V

| parameter | Frequency (ghz) | Min. | typ. | Max. | units |
| - | - | - | - | - | - |
| insertion loss | 0.1 - 18 ghz 18 - 40 ghz |  | 4.3 7.0 | 5.0 7.8 | dB dB |
| Attenuation range | 0.1 - 40 ghz |  | 31 |  | dB |
| return loss (rF1, All Atten. states) (rF2, All Atten. states) | 0.1 - 40 ghz 0.1 - 40 ghz |  | 10 12 |  | dB |
| Attenuation Accuracy: (referenced to insertion loss) All states 0.1 - 15 dB 16 - 31 dB | 0.1 - 20 ghz 20 - 40 ghz 20 - 40ghz | ± 0.5 + 3% of Atten. setting Max ± 0.5 + 5% of Atten. setting Max ± 0.6 + 6% of Atten. setting Max | ± 0.5 + 3% of Atten. setting Max ± 0.5 + 5% of Atten. setting Max ± 0.6 + 6% of Atten. setting Max | ± 0.5 + 3% of Atten. setting Max ± 0.5 + 5% of Atten. setting Max ± 0.6 + 6% of Atten. setting Max | dB dB dB |
| input power for 0.1 dB Compression | 0.1 - 0.5 ghz 0.5 - 40.0 ghz |  | 21 24 |  | dBm dBm |
| input third order intercept point (two-tone input power= 8 dBm each tone) | 0.1 - 0.5 ghz 0.5 - 40.0 ghz |  | 43 40 |  | dBm dBm |
| switching Characteristics trise, tFAll (10/90% rF) ton/toFF (50% Ctl to 10/90% rF) | 0.1 - 40 ghz |  | 50 70 |  | ns ns |
| idd | 0.1 - 40 ghz | 3 | 5 | 7 | mA |
| iss | 0.1 - 40 ghz | -4 | -6 | -8 | mA |

<!-- image -->

<!-- image -->

Input Return Loss (only Major states are shown)

<!-- image -->

Bit Error vs. Attenuation State

<!-- image -->

## HMC939A

v02.0119

## 1.0 dB LSB GaAs MMIC 5-BIT DIGITAL ATTENUATOR, 0.1 - 40 GHz

Normalized Attenuation

(only Major states are shown)

Output Return Loss

<!-- image -->

(only Major states are shown)

Bit Error vs. Frequency

<!-- image -->

(only Major states are shown)

<!-- image -->

<!-- image -->

<!-- image -->

Input IP3 Over Major Attenuation States

<!-- image -->

v02.0119

## 1.0 dB LSB GaAs MMIC 5-BIT DIGITAL ATTENUATOR, 0.1 - 40 GHz

<!-- image -->

## Input IP3 vs. Temperature

<!-- image -->

Input Power for 0.1 dB Compression

<!-- image -->

<!-- image -->

## Bias Voltages &amp; Currents

| Vdd | +5V@5mA |
| - | - |
| Vss | -5V@6mA |

## Control Voltage

| state | Bias Condition |
| - | - |
| low | 0 to 0.8V@1µA |
| high | 2 to 5V@1µA |

## Absolute Maximum Ratings

| rF input power (0.5 to 40 ghz) | +27 dBm |
| - | - |
| Control Voltage (p0 to p4) | Vdd + 0.5V |
| Vdd | +7 Vdc |
| Vss | -7 Vdc |
| Channel temperature | 150 °C |
| Cont. power diss (t=85 °C) | 0.453W |
| thermal resistance (channel to die bottom) | 143.5 °C/W |
| storage temperature | -65 to + 150 °C |
| operating temperature | -40 to +85 °C |
| esD sensitivity (hBM) | Class 1A |

## Outline Drawing

<!-- image -->

## Die Packaging Information [1]

| standard | Alternate |
| - | - |
| Wp-9 (Waffle pack) | [2] |

[1] refer to the 'packaging information' section for die packaging dimensions.

[2] For alternate packaging information contact Analog Devices.

## HMC939A

v02.0119

## 1.0 dB LSB GaAs MMIC 5-BIT DIGITAL ATTENUATOR, 0.1 - 40 GHz

## Truth Table

| Control Voltage input | Control Voltage input | Control Voltage input | Control Voltage input | Control Voltage input | Attenuation state rF1 - rF2 |
| - | - | - | - | - | - |
| p4 16 dB | p3 8 dB | p2 4 dB | p1 2 dB | p0 1 dB | Attenuation state rF1 - rF2 |
| high | high | high | high | high | reference i.l. |
| high | high | high | high | low | 1 dB |
| high | high | high | low | high | 2 dB |
| high | high | low | high | high | 4 dB |
| high | low | high | high | high | 8 dB |
| low | high | high | high | high | 16 dB |
| low | low | low | low | low | 31 dB |

Any Combination of the above states will provide an attenuation approximately equal to the sum of the bits selected.

<!-- image -->

eleCtrostAtiC sensitiVe DeViCe oBserVe hAnDling preCAutions

| Pad | Description | Pad Size |
| - | - | - |
| 1 | RF1 | 0.0031 [0.0787] x 0.0059 [0.149] |
| 2 | VSS | 0.0027 [0.068] x 0.0027 [0.068] |
| 3, 4, 5, 6, 7 | P0, P1, P2, P3, P4 | 0.0027 [0.068] x 0.0027 [0.068] |
| 8 | VDD | 0.0027 [0.068] x 0.0027 [0.068] |
| 9 | RF2 | 0.0031 [0.0787] x 0.0059 [0.149] |
| 10, 11 | GND | 0.0031 [0.0787] x 0.0029 [0.0737] |

<!-- image -->

## Pad Descriptions

| pad number | Function | Description | interface schematic |
| - | - | - | - |
| 10, 11 | gnD | Die bottom must be connected to rF ground. |  |
| 1, 9 | rF1, rF2 | this pad is DC coupled and matched to 50 ohm. Blocking capacitors are required if rF line potential is not equal to 0V. |  |
| 2 | Vss | negative Bias -5V |  |
| 3 - 7 | p0 - p4 | see truth table and control voltage table. |  |
| 8 | Vdd | positive Bias +5V |  |

## Assembly Diagram

<!-- image -->

## HMC939A

v02.0119

## 1.0 dB LSB GaAs MMIC 5-BIT DIGITAL ATTENUATOR, 0.1 - 40 GHz

<!-- image -->

## HMC939A

v02.0119

## 1.0 dB LSB GaAs MMIC 5-BIT DIGITAL ATTENUATOR, 0.1 - 40 GHz

## Mounting &amp; Bonding Techniques for Millimeterwave GaAs MMICs

the die should be attached directly to the ground plane eutectically or with conductive epoxy (see hMC general handling, Mounting, Bonding note).

50 ohm Microstrip transmission lines on 0.127mm (5 mil) thick alumina thin film substrates are recommended for bringing rF to and from the chip (Figure 1).  if 0.254mm (10 mil) thick alumina thin film substrates must be used,  the die should be raised 0.150mm (6 mils) so that the surface of the die is coplanar with the surface of the substrate.  one way to accomplish this is to attach the 0.102mm (4 mil) thick die to a 0.150mm (6 mil) thick molybdenum heat spreader (moly-tab) which is then attached to the ground plane (Figure 2).

Microstrip  substrates  should  brought  as  close  to  the  die  as  possible  in order to minimize bond wire length.  typical die-to-substrate spacing is 0.076mm to 0.152 mm (3 to 6 mils).

## Handling Precautions

Follow these precautions to avoid permanent damage.

Storage: All bare die are placed in either Waffle or gel based esD protective containers, and then sealed in an esD protective bag for shipment. once the sealed esD protective bag has been opened, all die should be stored in a dry nitrogen environment.

Cleanliness: handle the chips in a clean environment. Do not attempt to clean the chip using liquid cleaning systems.

Static  Sensitivity: Follow  esD  precautions  to  protect  against  esD strikes.

Transients: suppress instrument and bias supply transients while bias is applied. use shielded signal and bias cables to minimize inductive pickup.

General Handling: handle the chip along the edges with a vacuum collet

or with a sharp pair of bent tweezers. the surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fingers.

## Mounting

the chip is back-metallized and can be die mounted with Ausn eutectic preforms or with electrically conductive epoxy. the mounting surface should be clean and flat.

eutectic Die Attach:  A 80/20 gold tin preform is recommended with a work surface temperature of 255 °C and a tool temperature of 265 °C.  When hot 90/10 nitrogen/hydrogen gas is applied, tool tip temperature should be 290 °C. Do not expose the chip to a temperature greater than 320 °C for more than 20 seconds.  no more than 3 seconds of scrubbing should be required for attachment.

epoxy Die Attach:  Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fillet is observed around the perimeter of the chip once it is placed into position.  Cure epoxy per the manufacturer's schedule.

## Wire Bonding

Ball or wedge bond with 0.025mm (1 mil) diameter pure gold wire.  thermosonic wirebonding with a nominal stage temperature of 150 °C and a ball bonding force of 40 to 50 grams or wedge bonding force of 18 to 22 grams is recommended.  use the minimum level of ultrasonic energy to achieve reliable wirebonds. Wirebonds should be started on the chip and terminated on the package or substrate.  All bonds should be as short as possible &lt;0.31mm (12 mils).

<!-- image -->

<!-- image -->