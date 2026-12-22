<!-- lastmod 2018-11-26 -->
<!-- image -->

## LT1498 DICE#MILDICE DICE SPECIFICATION

## LT1498

## 10MHz, 6V/µs, Dual/Quad Rail-to-Rail Input and Output Precision C-Load Op Amps

117mils × 82mils, 12mils thick. Connect Backside to V +

<!-- image -->

## LT1498 Die Pad Coordinates and Pad Opening Info Center of Die: 0,0 Coordinates

| PAD NUMBER | PAD NAME | X-COORDINATE (µm) | Y-COORDINATE (µm) | X-COORDINATE (Mil) | Y-COORDINATE (Mil) | PAD OPENING (µm) | PAD FUNCTION |
| - | - | - | - | - | - | - | - |
| 1 | OUTA | -1339.50 | -895.0 | -52.74 | -35.24 | 105x105 | OutPut |
| 2 | -INA | -248.50 | -895.00 | -9.78 | -35.24 | 105x105 | Input |
| 3 | +INA | 461.00 | -895.00 | 18.15 | -35.24 | 105x105 | Input |
| 4 | V - | 1399.00 | 0.00 | 55.08 | 0.00 | 105x105 | Supply |
| 5 | +INB | 461.00 | 895.00 | 18.15 | 35.24 | 105x105 | Input |
| 6 | -INB | -248.50 | 895.00 | -9.78 | 35.24 | 105x105 | Input |
| 7 | OUTB | -1339.5 | 895.00 | -52.74 | 35.24 | 105x105 | Output |
| 8 | V + | -1339.5 | 0.00 | -52.74 | 0.00 | 105x105 | Supply |
| 9 | V + | 652.50 | 0.00 | 25.69 | 0.00 | 105x105 | Supply |

## ABSOLUTE MAXIMUM RATINGS

(Note 1)

| Total Supply Voltage (V + to V - ) .................................36V |
| - |
| Input Current........................................................±10mA |
| Output Short-Circuit Duration (Note 2) .........Continuous |

## PAD FUNCTION

1. OUTA
2. -INA
3. +INA
4. V -
5. +INB
6. -INB
7. OUTB
9. V +
8. V +

117mils × 82mils, 12mils thick. Connect Backside to V +

All registered trademarks and trademarks are the property of their respective owners.

| Junction Temperature ...........................................150°C |
| - |
| Storage Temperature Range................... -65°C to 150°C |

## LT1498

## DICE/DWF ELECTRICAL TEST LIMITS T A = 25°C, V S  = 5V , 0V; V S  = 3V , 0V; V CM = V OUT  = half supply,

unless otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | MAX | UNITS |
| - | - | - | - | - | - |
| V OS | Input Offset Voltage | V CM = V + V CM = V - |  | 475 475 | µV µV |
| ∆V OS | Input Offset Voltage Shift | V CM = V - to V + |  | 425 | µV |
|  | Input Offset Voltage Match (Channel-to- Channel) (Note 3) | V CM = V + , V - |  | 750 | µV |
| I B | Input Bias Current | V CM = V + V CM = V - | 0 -650 | 650 0 | nA nA |
| ∆I B | Input Bias Current Shift | V CM = V - to V + |  | 1300 | nA |
|  | Input Bias Current Match (Channel-to- Channel) (Note 3) | V CM = V + V CM = V - | 0 -100 | 100 0 | nA nA |
| I OS | Input Offset Current | V CM = V + V CM = V - |  | 65 65 | nA nA |
| ∆I OS | Input Offset Current Shift | V CM = V - to V + |  | 130 | nA |
| A VOL | Large-Signal Voltage Gain | V S = 5V , V O = 75mV to 4.8V , R L = 10k V S = 3V , V O = 75mV to 2.8V , R L = 10k | 600 500 |  | V/mV V/mV |
| CMRR | Common Mode Rejection Ratio | V S = 5V , V CM = V - to V + V S = 3V , V CM = V - to V + | 81 76 |  | dB dB |
|  | CMRR Match (Channel-to-Channel) (Note 3) | V S = 5V , V CM = V - to V + V S = 3V , V CM = V - to V + | 75 70 |  | dB dB |
| PSRR | Power Supply Rejection Ratio | V S = 2.2V to 12V , V CM = V O = 0.5V | 88 |  | dB |
|  | PSRR Match (Channel-to-Channel) (Note 3) | V S = 2.2V to 12V , V CM = V O = 0.5V | 82 |  | dB |
| V OL | Output Voltage Swing (Low) (Note 4) | No Load I SINK = 0.5mA I SINK = 2.5mA |  | 30 70 200 | mV mV mV |
| V OH | Output Voltage Swing (High) (Note 4) | No Load I SOURCE = 0.5mA I SOURCE = 2.5mA |  | 10 100 250 | mV mV mV |
| I SC | Short-Circuit Current | V S = 5V V S = 3V | ±12.5 ±12.0 |  | mA mA |
| I S | Supply Current per Amplifier |  |  | 2.2 | mA |
| GBW | Gain-Bandwidth Product | V S = 5V | 6.8 |  | MHz |

## LT1498

## DICE/DWF ELECTRICAL TEST LIMITS T A = 25°C, V S  = ±15V , V CM = 0V , V OUT  = 0V , unless otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | MAX | UNITS |
| - | - | - | - | - | - |
| V OS | Input Offset Voltage | V CM = V + V CM = V - |  | 800 800 | µV µV |
| ∆V OS | Input Offset Voltage Shift | V CM = V - to V + |  | 650 | µV |
|  | Input Offset Voltage Match (Channel-to- Channel) (Note 3) | V CM = V + , V - |  | 1400 | µV |
| I B | Input Bias Current | V CM = V + V CM = V - | 0 -715 | 715 0 | nA nA |
| ∆I B | Input Bias Current Shift | V CM = V - to V + |  | 1430 | nA |
|  | Input Bias Current Match (Channel-to- Channel) (Note 3) | V CM = V + V CM = V - | 0 -120 | 120 0 | nA nA |
| I OS | Input Offset Current | V CM = V + V CM = V - |  | 70 70 | nA nA |
| ∆I OS | Input Offset Current Shift | V CM = V - to V + |  | 140 | nA |
| A VOL | Large-Signal Voltage Gain | V O = -14.5V to 14.5V , R L = 10k V O = -10V to 10V , R L = 2k | 1000 500 |  | V/mV V/mV |
|  | Channel Separation | V O = -10V to 10V , R L = 2k | 116 |  | dB |
| CMRR | Common Mode Rejection Ratio | V CM = V - to V + | 93 |  | dB |
|  | CMRR Match (Channel-to-Channel) (Note 3) | V CM = V - to V + | 87 |  | dB |
| PSRR | Power Supply Rejection Ratio | V S = ±5V to ±15V | 89 |  | dB |
|  | PSRR Match (Channel-to-Channel) (Note 3) | V S = ±5V to ±15V | 83 |  | dB |
| V OL | Output Voltage Swing (Low) (Note 4) | No Load I SINK = 0.5mA I SINK = 10mA |  | 30 80 500 | mV mV mV |
| V OH | Output Voltage Swing (High) (Note 4) | No Load I SOURCE = 0.5mA I SOURCE = 10mA |  | 10 120 800 | mV mV mV |
| I SC | Short-Circuit Current |  | ±15 |  | mA |
| I S | Supply Current per Amplifier |  |  | 2.5 | mA |
| SR | Slew Rate | A V = -1, R L = Open, V O = ±10V Measure at V O = ±5V | 3.5 |  | V/µs |

Note 1: Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. Exposure to any Absolute Maximum Rating condition for extended periods may affect device reliability and lifetime.

Note 2: A heat sink may be required to keep the junction temperature below the absolute maximum rating when the output is shorted indefinitely.

Note 3: Matching parameters are the difference between the two amplifiers on the LT1498DICE.

Note 4: Output voltage swings are measured between the output and power supply rails.

## LT1498 DICE#MILDICE DICE SPECIFICATION

LT1498

Wafer level testing is performed per the indicated specifications for dice. Considerable differences in performance can often be observed for dice versus packaged units due to the influences of packaging and assembly on certain devices and/or parameters. Please consult factory for more information on dice performance and lot qualifications via lot sampling test procedures.

Dice data sheet subject to change. Please consult factory for current revision in production.

<!-- image -->