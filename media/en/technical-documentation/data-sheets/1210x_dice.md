<!-- lastmod 2018-04-18 -->
<!-- image -->

## FEATURES

- n Extreme High Temperature Operation: -40°C to 200°C
- n 1.0A Minimum Output Drive Current
- n 35MHz Bandwidth, A V  = 2, R L  = 10Ω
- n 900V/µs Slew Rate, A V  = 2, R L  = 10Ω
- n High Input Impedance: 10MΩ
- n Wide Supply Range: ±5V to ±15V
- n Shutdown Mode: I S  &lt; 200µA
- n Adjustable Supply Current
- n Stable with C L  = 10,000pF

## APPLICATIONS

- n Down-Hole Drilling and Instrumentation
- n Heavy Industrial
- n High Temperature Environments
- n Cable Drivers
- n Buffers
- n Test Equipment Amplifiers
- n Video Amplifiers

## DICE PINOUT

<!-- image -->

80mils × 134mils, 12mils thick. Backside metal: TiNiAg Backside potential: V +

<!-- image -->

## High Temperature 200°C, 1.0A, 35MHz Current Feedback Amplifier

## DESCRIPTION

The LT ® 1210X is a current feedback amplifier with high output current and excellent large-signal characteristics. The combination of high slew rate, 1.0A output drive and ±15V operation enables the device to deliver significant power at frequencies in the 1MHz to 2MHz range. Shortcircuit protection ensures the device's ruggedness. The LT1210X is stable with large capacitive loads, and can easily  supply  the  large  currents  required  by  the  capacitive loading. A shutdown feature switches the device into a high impedance and low supply current mode, reducing dissipation when the device is not in use. For lower bandwidth applications,  the  supply  current  can  be  reduced with a single external resistor.

The LT1210X is a member of a growing series of high temperature qualified products offered by Linear Technology.  For  a  complete  selection  of  high  temperature products, please consult our website www.linear .com

- L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Analog Devices, Inc. All other trademarks are the property of their respective owners.

## PAD FUNCTION

1. V + : Positive Supply Voltage. V + and V -must be chosen so that 10V ≤ (V + - V -) &lt; 36V . Both Pad 1 and Pad 4 must be connected to V + .
2. OUT: Amplifier Output. The output can source/sink a minimum of 1A. Both Pad 2 and Pad 3 must be connected to OUT.
3. OUT: Amplifier Output. The output can source/sink a minimum of 1A. Both Pad 2 and Pad 3 must be connected to OUT.
4. V + : Positive Supply Voltage. V + and V must be chosen so that 10V ≤ (V + - V -) &lt; 36V . Both Pad 1 and Pad 4 must be connected to V+.
5. -IN: Inverting Input of Amplifier . Valid input range is ±12V on ±15V supplies.
6. +IN: Noninverting Input of Amplifier . Valid input range is ±12V on ±15V supplies.
7. SHUTDOWN: If the shutdown feature is not used, the SHUTDOWN pin must be connected to Ground or V - . The SHUTDOWN pin can be used to either turn off the biasing for the amplifier , reducing the quiescent current to less than 200μA, or to control the quiescent current in normal operation.
8. COMP: Adding a 0.01µF capacitor between the output and the COMP pin greatly reduces peaking when driving capacitive loads.  To disconnect the optional compensation, leave the COMP pin open.
9. V -: Negative Supply Voltage. V + and V -  must be chosen so that 10V ≤ (V + - V -) &lt; 36V . This is a double pad (shared with Pad 10).
10. V -: Negative Supply Voltage. V + and V -  must be chosen so that 10V ≤ (V + - V -) &lt; 36V . This is a double pad (shared with Pad 9).

## DIE CROSS REFERENCE

| LTC ® Finished Part Number | Order |
| - | - |
| LT ® 1210X | Part Number |
|  | LT1210X DICE |
| LT1210X | LT1210X DWF* |

Please refer to LT1210X standard product data sheet for other applicable product information. *DWF = DICE in wafer form.

## LT120X DICE/DWF

## ABSOLUTE MAXIMUM RATINGS

Supply Voltage   .....................................................  ± 18V

Input Current  .......................................................  ±15mA

Output Short-Circuit Duration

(Note 2) ..........................................Thermally Limited

Operating Temperature Range

LT1210X  .............................................-40°C to 200°C

Storage Temperature Range ..................-65°C to 200°C

ELECTRICAL CHARACTERISTICS T A = 25°C. V CM  = 0V , ± 5V ≤ V S  ≤ ± 15V, pulse tested, V SD  = 0V , unless

otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| V OS | Input Offset Voltage |  |  | ±3 | ±15 | mV |
|  | Input Offset Voltage Drift |  |  | 10 |  | µV/°C |
| I IN + | Noninverting Input Current |  |  | ±2 | ±5 | µA |
| I IN - | Inverting Input Current |  |  | ±10 | ±60 | µA |
| e n | Input Noise Voltage Density | f = 10kHz, R F = 1k, R G = 10Ω, R S = 0Ω |  | 3.0 |  | nV/√ Hz |
| +i n | Input Noise Current Density | f = 10kHz, R F = 1k, R G = 10Ω, R S = 10k |  | 2.0 |  | pA/√ Hz |
| -i n | Input Noise Current Density | f = 10kHz, R F = 1k, R G = 10Ω, R S = 10k |  | 40 |  | pA/√ Hz |
| R IN | Input Resistance | V IN = ±12V, V S = ±15V V IN = ±2V, V S = ±5V | 1.50 0.25 | 10 5 |  | MΩ MΩ |
| C IN | Input Capacitance | V S = ±15V |  | 2 |  | pF |
|  | Input Voltage Range | V S = ±15V V S = ±5V | ±12 ±2 | ±13.5 ±3.5 |  | V V |
| CMRR | Common Mode Rejection Ratio | V S = ±15V, V CM = ±12V V S = ±5V, V CM = ±2V | 55 50 | 62 60 |  | dB dB |
|  | Inverting Input Current Common Mode Rejection | V S = ±15V, V CM = ±12V V S = ±5V, V CM = ±2V |  | 0.1 0.1 | 10 10 | µA/V µA/V |
| PSRR | Power Supply Rejection Ratio | V S = ±5V to ±15V | 60 | 77 |  | dB |
|  | Noninverting Input Current Power Supply Rejection | V S = ±5V to ±15V |  | 30 | 500 | nA/V |
|  | Inverting Input Current Power Supply Rejection | V S = ±5V to ±15V |  | 0.7 | 5 | µA/V |
| A V | Large-Signal Voltage Gain | V S = ±15V, V OUT = ±10V, R L = 10Ω | 55 | 71 |  | dB |
|  |  | V S = ±5V, V OUT = ±2V, R L = 10Ω | 55 | 68 |  | dB |
| R OL | Transresistance, ∆ V OUT / ∆ I IN - | V S = ±15V, V OUT = ±10V, R L = 10Ω | 100 | 260 |  | kΩ |
|  |  | V S = ±5V, V OUT = ±2V, R L = 10Ω | 75 | 200 |  | kΩ |
| V OUT | Maximum Output Voltage Swing | V S = ±15V, R L = 10Ω | ±10.0 | ±11.5 |  | V |
|  |  | V S = ±5V, R L = 10Ω | ±2.5 | ±3.0 |  | V |
| I OUT | Maximum Output Current | V S = ±15V, R L = 1Ω | 1.0 | 2.0 |  | A |
| I S | Supply Current | V S = ±15V, V SD = 0V |  | 35 | 50 | mA |
|  | Supply Current, R SD = 51k (Note 3) | V S = ±15V |  | 15 | 30 | mA |
|  | Positive Supply Current, Shutdown | V S = ±15V, V SD = 15V |  |  | 200 | µA |
|  | Output Leakage Current, Shutdown | V S = ±15V, V SD = 15V |  |  | 10 | µA |

ELECTRICAL CHARACTERISTICS T A = 25°C. V CM  = 0V , ± 5V ≤ V S  ≤ ± 15V, pulse tested, V SD  = 0V , unless

otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| SR | Slew Rate (Note 4) | A V = 2, R L = 400Ω A V = 2, R L = 10Ω |  | 900 900 |  | V/µs V/µs |
|  | Differential Gain (Note 5) | V S = ±15V, R F = 750Ω, R G = 750Ω, R L = 15Ω |  | 0.3 |  | % |
|  | Differential Phase (Note 5) | V S = ±15V, R F = 750Ω, R G = 750Ω, R L = 15Ω |  | 0.1 |  | DEG |
| BW | Small-Signal Bandwidth | A V = 2, V S = ±15V, Peaking ≤ 1dB, R F = R G = 680Ω, R L = 100Ω |  | 55 |  | MHz |
|  |  | A V = 2, V S = ±15V, Peaking ≤ 1dB, R F = R G = 576Ω, R L = 10Ω |  | 35 |  | MHz |

Note 1: Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. Exposure to any Absolute Maximum Rating condition for extended periods may affect device reliability and lifetime.

Note 2: Junction temperature must be kept below the Absolute Maximum rating. Applies to short circuits to ground only. A short circuit between the

## SMALL-SIGNAL BANDWIDTH

RSD = 0 Ω , I S  = 30mA, V S  = ± 5V , Peaking ≤ 1dB

| A V | R L | R F | R G | -3dB BW (MHz) |
| - | - | - | - | - |
| -1 | 150 30 10 | 549 590 619 | 549 590 619 | 52.5 39.7 26.5 |
| 1 | 150 30 10 | 604 649 619 | - - - | 53.5 39.7 27.4 |
| 2 | 150 30 10 | 562 590 576 | 562 590 576 | 51.8 38.8 27.4 |
| 10 | 150 30 10 | 392 383 215 | 43.2 42.2 23.7 | 48.4 40.3 36.0 |

RSD = 7.5k, I S  = 15mA, V S  = ±5V, Peaking ≤ 1dB

| A V | R L | R F | R G | -3dB BW (MHz) |
| - | - | - | - | - |
| -1 | 150 30 10 | 562 619 604 | 562 619 604 | 39.7 28.9 20.5 |
| 1 | 150 30 10 | 634 681 649 | - - - | 41.9 29.7 20.7 |
| 2 | 150 30 10 | 576 604 576 | 576 604 576 | 40.2 29.6 21.6 |
| 10 | 150 30 10 | 324 324 210 | 35.7 35.7 23.2 | 39.5 32.3 27.7 |

output and either supply may permanently damage the part when operated on supplies greater than ±10V.

Note 3: RSD is connected between the Shutdown pad and ground.

Note 4: Slew rate is measured at ±5V on a ±10V output signal while operating on ±15V supplies with R F  = 1.5k, R G  = 1.5k and R L  = 400Ω.

Note 5: NTSC composite video with an output level of 2V.

## RSD = 0 Ω , I S  = 35mA, V S  = ± 15V , Peaking ≤ 1dB

| A V | R L | R F | R G | -3dB BW (MHz) |
| - | - | - | - | - |
| -1 | 150 30 10 | 604 649 665 | 604 649 665 | 66.2 48.4 46.5 |
| 1 | 150 30 10 | 750 866 845 | - - - | 56.8 35.4 24.7 |
| 2 | 150 30 10 | 665 715 576 | 665 715 576 | 52.5 38.9 35.0 |
| 10 | 150 30 10 | 453 432 221 | 49.9 47.5 24.3 | 61.5 43.1 45.5 |

## RSD = 47.5k, I S  = 18mA, V S  = ±15V, Peaking ≤ 1dB

| A V | R L | R F | R G | -3dB BW (MHz) |
| - | - | - | - | - |
| -1 | 150 30 10 | 619 698 698 | 619 698 698 | 47.8 32.3 22.2 |
| 1 | 150 30 10 | 732 806 768 | - - - | 51.4 33.9 22.5 |
| 2 | 150 30 10 | 634 698 681 | 634 698 681 | 48.4 33.0 22.5 |
| 10 | 150 30 10 | 348 357 205 | 38.3 39.2 22.6 | 46.8 36.7 31.3 |

## LT1210X DICE/DWF

## SMALL-SIGNAL BANDWIDTH

RSD = 15k, I S  = 7.5mA, V S  = ±5V, Peaking ≤ 1dB

| A V | R L | R F | R G | -3dB BW (MHz) |
| - | - | - | - | - |
| -1 | 150 30 10 | 536 549 464 | 536 549 464 | 28.2 20.0 15.0 |
| 1 | 150 30 10 | 619 634 511 | - - - | 28.6 19.8 14.9 |
| 2 | 150 30 10 | 536 549 412 | 536 549 412 | 28.3 19.9 15.7 |
| 10 | 150 30 10 | 150 118 100 | 16.5 13.0 11.0 | 31.5 27.1 19.4 |

## SIMPLIFIED SCHEMATIC

<!-- image -->

<!-- image -->

<!-- image -->

| SD = 82.5k, | R L | R F | R G | -3dB BW (MHz) |
| - | - | - | - | - |
| A V -1 | 150 30 10 | 590 649 576 | 590 649 576 | 34.8 22.5 16.3 |
| 1 | 150 30 10 | 715 768 649 | - - - | 35.5 22.5 16.1 |
| 2 | 150 30 10 | 590 665 549 | 590 665 549 | 35.3 22.5 16.8 |
| 10 | 150 30 10 | 182 182 100 | 20.0 20.0 11.0 | 37.2 28.9 22.5 |