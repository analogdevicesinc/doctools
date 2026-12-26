<!-- lastmod 2019-11-06 -->
<!-- image -->

<!-- image -->

## Typical Applications

Prescaler for DC to Ku Band PLL Applications:

- Satellite Communication Systems
- Fiber Optic
- Point-to-Point and Point-to-Multi-Point Radios
- VSAT

## Functional Diagram

<!-- image -->

## HMC365S8G / 365S8GE

SMT GaAs HBT MMIC DIVIDE-BY-4, DC - 13 GHz

## Features

Ultra Low SSB Phase Noise: -151 dBc/Hz

Wide Bandwidth

Output Power: 5 dBm

Single DC Supply: +5V

S8G SMT Package

## General Description

The  HMC365S8G  &amp;  HMC365S8GE  are  low  noise Divide-by-4  Static  Dividers  with  InGaP  GaAs  HBT technology in 8 lead surface mount plastic packages. This  device  operates  from  DC  (with  a  square  wave input) to 13 GHz  input  frequency  with  a single +5V DC supply.  The low additive SSB phase noise of -151 dBc/Hz at 100 kHz offset helps the user maintain good system noise performance.

## Electrical Specifications, T A = +25° C,  50 Ohm System, Vcc = 5V

| Parameter | Conditions | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Maximum Input Frequency |  | 13 | 14 |  | GHz |
| Minimum Input Frequency | Sine Wave Input. [1} |  | 0.2 | 0.5 | GHz |
| Input Power Range | Fin = 1 to 8 GHz | -15 | >-20 | +10 | dBm |
|  | Fin = 8 to 11 GHz | -10 | >-15 | +3 | dBm |
|  | Fin = 11 to 13 GHz | -5 | >-8 | +3 | dBm |
| Output Power | Fin = 13 GHz | 2 | 5 |  | dBm |
| Reverse Leakage | Both RF Outputs Terminated |  | 45 |  | dB |
| SSB Phase Noise (100 kHz offset) | Pin = 0 dBm, Fin = 6 GHz |  | -151 |  | dBc/Hz |
| Output Transition Time | Pin = 0 dBm, Fout = 882 MHz |  | 100 |  | ps |
| Supply Current (Icc) |  |  | 110 |  | mA |

v07.1026

<!-- image -->

v07.1026

<!-- image -->

Input Sensitivity Window, T= 25 °C

<!-- image -->

Output Power vs. Temperature

<!-- image -->

Output Harmonic Content, Pin= 0 dBm, T= 25 °C

<!-- image -->

## HMC365S8G / 365S8GE

SMT GaAs HBT MMIC DIVIDE-BY-4, DC - 13 GHz v07.1026

Input Sensitivity Window vs. Temperature

<!-- image -->

SSB Phase Noise Performance, Pin= 0 dBm, T= 25 °C

<!-- image -->

Reverse Leakage, Pin= 0 dBm, T= 25 °C

<!-- image -->

<!-- image -->

<!-- image -->

Output Voltage Waveform, Pin= 0 dBm, Fout= 882 MHz, T= 25 °C

<!-- image -->

<!-- image -->

## Outline Drawing

## HMC365S8G / 365S8GE

SMT GaAs HBT MMIC

DIVIDE-BY-4, DC - 13 GHz

## Absolute Maximum Ratings

| RF Input (Vcc = +5V) | +13 dBm |
| - | - |
| Vcc | +5.5V |
| Junction Temperature | 135 °C |
| Continuous Pdiss (T= 85°C) (derate 15 mW/°C above 85°C) | 760mW |
| Thermal Resistance (RTH) (junction to ground paddle) | 65.8 °C/W |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -40 to to +85 °C |

## Typical Supply Current vs. Vcc

| Vcc (V) | Icc (mA) |
| - | - |
| 4.75 | 94 |
| 5.0 | 110 |
| 5.25 | 118 |

Note: Divider will operate over full voltage range shown above

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

8-Lead Standard Small Outline Package, with Exposed Pad [SOIC\_N\_EP]

Narrow Body, Low Stand-off

(RD-8-3)

Dimensions shown in millimeters.

<!-- image -->

03-31-2021-A

<!-- image -->

<!-- image -->

## Package Information

| Part Number | Package Body Material | Lead Finish | MSL Rating | Package Marking [3] |
| - | - | - | - | - |
| HMC365S8G OBSOLETE PART | Low Stress Injection Molded Plastic | Sn/Pb Solder | MSL3 [1] | HMC365 XXXX |
| HMC365S8GTR OBSOLETE PART | Low Stress Injection Molded Plastic | Sn/Pb Solder | MSL3 [1] | HMC365 XXXX |
| HMC365S8GE | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [2] | HMC365 XXXX |
| HMC365S8GETR | RoHS-compliant Low Stress Injection Molded Plastic | 100% matte Sn | MSL3 [2] | HMC365 XXXX |
| 104631- HMC365S8G | Eval Board |  |  |  |

## Pin Description

| Pin Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | OUT | Divided output 180° out of phase with pin 3. |  |
| 2, 6 | N/C | No connection. These pins must not be grounded. |  |
| 3 | OUT | Divided Output. |  |
| 4 | Vcc | Supply voltage 5V ± 0.25V. |  |
| 5 | IN | RF Input must be DC blocked. |  |
| 7 | IN | RF Input 180° out of phase with pin 5 for differential operation. A/C ground for single ended operation |  |
| 8 | GND | Ground Backside of package has exposed metal ground paddle which must be connected to ground. |  |

v07.1026

## HMC365S8G / 365S8GE

SMT GaAs HBT MMIC

DIVIDE-BY-4, DC - 13 GHz

<!-- image -->

<!-- image -->

## Evaluation PCB

<!-- image -->

## List of Materials for Evaluation PCB 104631  [1]

| Item | Description |
| - | - |
| J1 - J3 | PCB Mount SMA RF Connector |
| C1 - C4 | 100 pF Capacitor, 0402 Pkg. |
| C5 | 1000 pF Capacitor, 0603 Pkg. |
| C6 | 10 µF Tantalum Capacitor |
| U1 | HMC365S8G / HMC365S8GE Divide-by-4 |
| PCB [2] | 104627 Eval Board |

[2] Circuit Board Material: Rogers 4350

The circuit board used in the application should use RF circuit  design  techniques.  Signal  lines  should have 50 Ohm impedance while the package ground leads  and  backside  ground  slug  should  be  connected directly to the ground plane similar to that shown. A sufficient number of via holes should be used to connect the top and bottom ground planes. The  evaluation  circuit  board  shown  is  available from Analog Devices upon request. This evaluation board is designed for single ended input testing. J2 and J3 provide differential output signals.

v07.1026

## HMC365S8G / 365S8GE

SMT GaAs HBT MMIC

DIVIDE-BY-4, DC - 13 GHz Application Circuit v07.1026

<!-- image -->

<!-- image -->

<!-- image -->

## HMC365S8G / 365S8GE

SMT GaAs HBT MMIC DIVIDE-BY-4, DC - 13 GHz