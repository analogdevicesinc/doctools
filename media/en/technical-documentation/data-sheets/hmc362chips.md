<!-- lastmod 2015-11-03 -->
<!-- image -->

v04.0109

## Typical Applications

Prescaler for DC to X Band PLL Applications:

- Satellite Communication Systems
- Fiber Optic
- Point-to-Point and Point-to-Multi-Point Radios
- VSAT

## Functional Diagram

<!-- image -->

## Features

Ultra Low SSB Phase Noise: -149 dBc/Hz

Wide Bandwidth

Output Power: -6 dBm

Single DC Supply: +5V

Small Size: 1.30 x 0.69 x 0.1 mm

## General Description

The HMC362 is a low noise Divide-by-4 Static Divider with  InGaP  GaAs  HBT  technology  that  has  a  small size of 1.30 x 0.69 mm. This device operates from DC (with a square wave input) to 11 GHz input frequency with  a  single  +5V  DC  supply.  The  low  additive  SSB phase noise of -149 dBc/Hz at 100 kHz offset helps the user maintain good system noise performance.

## Electrical Specifi  cations, T A = +25° C, 50 Ohm System, Vcc= 5V

| Parameter | Conditions | Min. | Typ. | Max. | Units |
| - | - | - | - | - | - |
| Maximum Input Frequency |  | 11 | 12 |  | GHz |
| Minimum Input Frequency | Sine Wave Input. [1] |  | 0.2 | 0.5 | GHz |
| Input Power Range | Fin = 1 to 8 GHz | -15 | >-20 | +10 | dBm |
|  | Fin = 8 to 11 GHz | -10 | >-15 | +2 | dBm |
| Output Power [2] | Fin = 11 GHz | -9 | -6 |  | dBm |
| Reverse Leakage | Both RF Outputs Terminated |  | 40 |  | dB |
| SSB Phase Noise (100 kHz offset) | Pin = 0 dBm, Fin = 6 GHz |  | -149 |  | dBc/Hz |
| Output Transition Time | Pin = 0 dBm, Fout = 882 MHz |  | 100 |  | ps |
| Supply Current (Icc) [2] |  |  | 68 |  | mA |

## GaAs HBT MMIC DIVIDE-BY-4, DC - 11 GHz

<!-- image -->

v04.0109

Input Sensitivity Window, T= 25 °C

<!-- image -->

Output Power vs. Temperature

<!-- image -->

Output Harmonic Content, Pin= 0 dBm, T= 25 °C

<!-- image -->

## GaAs HBT MMIC DIVIDE-BY-4, DC - 11 GHz

Input Sensitivity Window vs. Temperature

<!-- image -->

SSB Phase Noise Performance, Pin= 0 dBm, T= 25 °C

<!-- image -->

Reverse Leakage, Pin= 0 dBm, T= 25 °C

<!-- image -->

<!-- image -->

v04.0109

## Output Voltage Waveform, Pin= 0 dBm, Fout= 882 MHz, T= 25 °C

<!-- image -->

## Outline Drawing

<!-- image -->

## Die Packaging Information [1]

| Standard | Alternate |
| - | - |
| WP-8 (Waffle Pack) | [2] |

[1] Refer to the 'Packaging Information' section for die packaging dimensions.

[2] For alternate packaging information contact Hittite Microwave Corporation.

## NOTES:

1.   ALL DIMENSIONS IN INCHES (MILLIMETERS)
2.   ALL TOLERANCES ARE ±0.001 (0.025)
3.   DIE THICKNESS IS 0.004 (0.100) BACKSIDE IS GROUND
4.   BOND PADS ARE 0.004 (0.100) SQUARE
5.   BOND PAD SPACING, CTR-CTR: 0.006 (0.150)
6.   BACKSIDE METALLIZATION:  GOLD
7.   BOND PAD METALLIZATION:  GOLD

For price, delivery, and to place orders, please contact Hittite Microwave Corporation: 20 Alpha Road, Chelmsford, MA 01824  Phone: 978-250-3343  Fax: 978-250-3373 Order On-line at www.hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## GaAs HBT MMIC

## DIVIDE-BY-4, DC - 11 GHz

## Absolute Maximum Ratings

| RF Input (Vcc = +5V) | +13 dBm |
| - | - |
| Vcc | +5.5V |
| VLogic | Vcc -1.6V to Vcc -1.2V |
| Storage Temperature | -65 to +150 °C |
| Operating Temperature | -55 to +85 °C |

<!-- image -->

ELECTROSTATIC SENSITIVE DEVICE OBSERVE HANDLING PRECAUTIONS

## Typical Supply Current vs. Vcc

| Vcc (V) | Icc (mA) |
| - | - |
| 4.75 | 61 |
| 5.0 | 68 |
| 5.25 | 74 |

Note:  Divider will operate over full voltage range shown above

<!-- image -->

## Pad Description

| Pad Number | Function | Description | Interface Schematic |
| - | - | - | - |
| 1 | IN | RF Input 180° out of phase with pad 3 for differential operation. AC ground for single ended operation. |  |
| 2 | IN | RF Input must be DC blocked. |  |
| 3, 4, 5 | Vcc | Supply Voltage 5V ±0.25V can be applied to pad 3, 4, or 5. |  |
| 6 | OUT | Divided Output |  |
| 7 | OUT | Divided output 180° out of phase with OUT. |  |
| 8 | PWR SEL | In the low power mode, the power select pin is left floating. By grounding this pin, the output power is increased by approximately 10 dB. |  |
| 9 | PWR DWN | The power down pin is grounded for normal operation. Applying 5 volts to this pin will power down this device. |  |
| 10 | DISABLE | The disable pin is grounded for normal operation. Applying 5 volts to this pin will disable the input buffer amplifier. |  |

For price, delivery, and to place orders, please contact Hittite Microwave Corporation: 20 Alpha Road, Chelmsford, MA 01824  Phone: 978-250-3343  Fax: 978-250-3373 Order On-line at www.hittite.com Information  furnished  by  Analog  Devices  is  believed  to  be  a ccurate  and  reliable.  However,  no responsibility is assumed by An alog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

v04.0109

## GaAs HBT MMIC DIVIDE-BY-4, DC - 11 GHz

<!-- image -->

## Truth Table

| Function | Pin | 5V | GND | Float |
| - | - | - | - | - |
| DISABLE | 10 | Output Off | Output On | X |
| PWR DWN | 9 | Power Down | Power Up | X |
| PWR SEL | 8 | X | High Power Output | Low Power Output |
| X = State not permitted. | X = State not permitted. | X = State not permitted. | X = State not permitted. | X = State not permitted. |

## Assembly Diagram

<!-- image -->

v04.0109

## GaAs HBT MMIC DIVIDE-BY-4, DC - 11 GHz

<!-- image -->

v04.0109

## Handling Precautions

Follow these precautions to avoid permanent damage.

Cleanliness: Handle the chips in a clean environment. DO NOT attempt to clean the chip using liquid cleaning systems.

Static Sensitivity: Follow ESD precautions to protect against ESD strikes.

Transients: Suppress instrument and bias supply transients while bias is applied. Use shielded signal and bias cables to minimize inductive pick-up.

General Handling: Handle the chip along the edges with a vacuum collet or with a sharp pair of bent tweezers. The surface of the chip has fragile air bridges and should not be touched with vacuum collet, tweezers, or fi  ngers.

## Mounting

The chip is back-metallized and can be die mounted with with electrically conductive epoxy.  The mounting surface should be clean and fl  at.

Epoxy Die Attach: Apply a minimum amount of epoxy to the mounting surface so that a thin epoxy fi  llet is observed around the perimeter of the chip once it is placed into position.  Cure epoxy per the manufacturer's schedule.

## Wire Bonding

Ball or wedge bond with 0.025 mm (1 mil) diameter pure gold wire. Thermosonic wirebonding with a nominal stage temperature of 150 °C and a ball bonding force of 40 to 50 grams or wedge bonding force of 18 to 22 grams is recommended.  Use the minimum level of ultrasonic energy to achieve reliable wirebonds. Wirebonds should be started on the chip and terminated on the package or substrate.  All bonds should be as short as possible &lt;0.31 mm (12 mils).

## GaAs HBT MMIC DIVIDE-BY-4, DC - 11 GHz