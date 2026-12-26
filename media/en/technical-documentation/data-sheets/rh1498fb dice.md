<!-- lastmod 2018-04-18 -->
<!-- image -->

## DICE/DWF SPECIFICATION

## RH1498 10MHz, 6V/µs Rail-to-Rail Input and Output Precision C-Load Op Amp

<!-- image -->

4

×

Backside (substrate) is an alloyed gold layer.

117mils 82mils, 12mils thick. Connect backside to V + .

## PAD FUNCTION

1. OUTPUT A
2. -INA
3. +INA
4. V -
5. +INB
6. -INB
7. OUTPUT B

## DIE CROSS REFERENCE

| LTC Finished Part Number | Order Part Number |
| - | - |
| RH1498 RH1498 | RH1498DICE RH1498DWF* |

Please refer to LTC standard product data sheet for other applicable product information.

*DWF = DICE in wafer form.

8. V +

.

L , LT, LTC, LTM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## DICE/DWF ELECTRICAL TEST LIMITS (Pre-Irradiation) V S  = ±15V; V CM  = V OUT = 0V, T A  = 25°C, unless

otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | MAX | UNITS |
| - | - | - | - | - | - |
| V OS | Input Offset Voltage | V CM = V + , V - |  | 800 | µV |
|  | Input Offset Voltage Match (Channel-to-Channel) (Note 1) | V CM = V + to V - |  | 1400 | µV |
| I B | Input Bias Current | V CM = V + V CM = V - | 0 -715 | 715 0 | nA nA |
|  | Input Bias Current Match (Channel-to-Channel) (Note 1) | V CM = V + , V - | 0 | 200 | nA |
| I OS | Input Offset Current | V CM = V + , V - |  | 70 | nA |
| A VOL | Large-Signal Voltage Gain | V O = -14.5V to 14.5V, R1 = 10k V O = -10V to 10V, R1 = 2k | 1000 500 |  | V/mV V/mV |
| CMRR | Common Mode Rejection Ratio | V CM = V + to V - | 90 |  | dB |
|  | CMRR Match (Channel-to-Channel) (Note 1) | V CM = V + to V - | 84 |  | dB |
| PSRR | Power Supply Rejection Ratio | V S = ±2V to ±16V | 90 |  | dB |
|  | PSRR Match (Channel-to-Channel) (Note 1) | V S = ±2V to ±16V | 83 |  | dB |
| V OL | Output Voltage Swing (Low) (Note 2) | No Load I SINK = 1mA I SINK = 10mA |  | 30 100 500 | mV mV mV |

<!-- image -->

## DICE/DWF SPECIFICATION

RH1498

## DICE/DWF ELECTRICAL TEST LIMITS (Pre-Irradiation) V S  = ±15V; V CM  = V OUT = 0V, T A  = 25°C,

otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | MAX | UNITS |
| - | - | - | - | - | - |
| V OH | Output Voltage Swing (High) (Note 2) | No Load I SOURCE = 1mA I SOURCE = 10mA |  | 10 150 800 | mV mV mV |
| I SC | Short-Circuit Current |  | ±15 |  | mA |
| I S | Supply Current per Amplifier |  |  | 2.5 | mA |
| GBW | Gain-Bandwidth Product | f = 100kHz | 6.8 |  | MHz |
| SR | Slew Rate | A V = -1, R L = 10k V O = ±10V, Measure at V O = ±5V | 3.5 |  | V/µs |

## DICE/DWF ELECTRICAL TEST LIMITS (Pre-Irradiation) V S  = 5V; V CM = V OUT  = Half Supply, T A  = 25°C,

unless otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | MAX | UNITS |
| - | - | - | - | - | - |
| V OS | Input Offset Voltage | V CM = V + , V - |  | 800 | µV |
|  | Input Offset Voltage Match (Channel-to-Channel) (Note 1) | V CM = V + to V - |  | 1400 | µV |
| I B | Input Bias Current | V CM = V + V CM = V - | 0 -650 | 650 0 | nA nA |
|  | Input Bias Current Match (Channel-to-Channel) (Note 1) | V CM = V + , V - | 0 | 180 | nA |
| I OS | Input Offset Current | V CM = V + , V - |  | 65 | nA |
| A VOL | Large-Signal Voltage Gain | V S = 5V, V O = 75mV to 4.8V, R1 = 10k | 600 |  | V/mV |
| CMRR | Common Mode Rejection Ratio | V S = 5V, V CM = V + to V - | 76 |  | dB |
|  | CMRR Match (Channel-to-Channel) (Note 1) | V S = 5V, V CM = V + to V - | 75 |  | dB |
| PSRR | Power Supply Rejection Ratio | V S = 4.5V to 12V; V CM = V O = 0.5V | 88 |  | dB |
|  | PSRR Match (Channel-to-Channel) (Note 1) | V S = 4.5V to 12V; V CM = V O = 0.5V | 82 |  | dB |
| V OL | Output Voltage Swing (Low) (Note 2) | No Load I SINK = 1mA I SINK = 2.5mA |  | 30 100 200 | mV mV mV |
| V OH | Output Voltage Swing (High) (Note 2) | No Load I SOURCE = 1mA I SOURCE = 2.5mA |  | 10 150 250 | mV mV mV |
| I SC | Short-Circuit Current |  | ±12 |  | mA |
| I S | Supply Current per Amplifier |  |  | 2.2 | mA |

Note 1: Matching parameters are the difference between amplifi  ers A and B.

Note 2: Output voltage swings are measured between the output and power supply rails.

Wafer level testing is performed per the indicated specifi  cations for dice. Considerable differences in performance can often be observed for dice versus packaged units due to the infl  uences of packaging and assembly on certain devices and/or parameters. Please consult factory for more information on dice performance and lot qualifi  cations via lot sampling test procedures.

Dice data sheet subject to change. Please consult factory for current revision in production.

unless

<!-- image -->