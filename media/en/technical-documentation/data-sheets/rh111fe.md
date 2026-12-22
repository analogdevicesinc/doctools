<!-- lastmod 2018-03-19 -->
<!-- image -->

## D U ESCRIPTIO

The RH111 is a general purpose voltage comparator. The RH111 offers maximum input offset voltage of 3mV and input offset current of 10nA with a typical response time of 200ns. The RH111 can operate from a single 5V supply to ± 15V supplies and can drive up to 50mA loads referred to ground or either supply. A separate output Ground pin allows output signals to be isolated from analog ground.

The  wafer  lots  are  processed  to  the  requirements  of Linear Technology's in-house Class S flow to yield circuits usable in precision space applications.

, LTC and LT are registered trademarks of Linear Technology Corporation.

## BUR  -I   CIRCUIT U U

<!-- image -->

## W U U PACKAGE/ORDER I FOR ATIO

<!-- image -->

<!-- image -->

<!-- image -->

OR

## Voltage Comparator

## A U G W A W U W RA BSOLUTE XI TI S

| Supply Voltage (Pin 8 to Pin 4) ............................... | Supply Voltage (Pin 8 to Pin 4) ............................... | 36V |
| - | - | - |
| Output to Negative Supply (Pin 7 to Pin 4) .............. | Output to Negative Supply (Pin 7 to Pin 4) .............. | 35V |
| Ground to Negative Supply (Pin 1 to Pin 4) ............. | Ground to Negative Supply (Pin 1 to Pin 4) ............. | 30V |
| Differential Input Voltage ......................................... | Differential Input Voltage ......................................... | 35V |
| Voltage at Strobe Pin (Pin 6 to Pin 8) ........................ | Voltage at Strobe Pin (Pin 6 to Pin 8) ........................ | 5V |
| Input Voltage (Note 1) ........................................... | Input Voltage (Note 1) ........................................... | ± 15V |
| Output Short-Circuit Duration............................. | Output Short-Circuit Duration............................. | 10 sec |
| Operating Temperature |  |  |
| Range (Note 2) ................................ | -55 ° C to 125 | ° C |
| Storage Temperature Range ................. | -65 ° C to | 150 ° C |
| Lead Temperature (Soldering, 10 | sec)..................300 | ° C |

15V

8

-

+

4

-15V

7

1

604

Ω

RH111 BI02

<!-- image -->

2V

100k

3

2

## TABLE 1: ELECTRICAL CHARACTERISTICS (Preirradiation) (Note 9)

| SYMBOL | PARAMETER | CONDITIONS | NOTES | T A = 25 ° MIN TYP | C MAX | -55 ° C ≤ SUB- GROUP MIN | T A TYP | 125 ° C MAX | SUB- GROUP | UNITS |
| - | - | - | - | - | - | - | - | - | - | - |
| V OS | Input Offset Voltage | R S ≤ 50k | 3,4 |  | 3.0 | 1 |  | 4.0 | 2,3 | mV |
| I OS | Input Offset Current |  | 3,4 |  | 10 | 1 |  | 20 | 2,3 | nA |
| I B | Input Bias Current |  | 3 |  | 100 | 1 |  | 150 | 2,3 | nA |
| A VOL | Large-Signal Voltage Gain |  | 7 | 40 |  | 4 |  |  |  | V/mV |
|  | Input Voltage Range | V S = ± 15V, V PIN7 ≤ 5V |  | -14.5 | 13.0 | 1 | -14.5 | 13.0 | 2,3 | V |
| t D | Response Time |  | 5 | 200 |  |  |  |  |  | ns |
| V OL | Output Saturation Voltage | V IN - = 5mV, I OUT = 50mA, V + ≥ 4.5V, V - = 0V | 8 |  | 1.5 | 1 |  |  |  | V |
|  |  | V IN - = 6mV, I OUT = 8mA | 8 |  | 0.4 | 1 |  | 0.4 | 2,3 | V |
|  | Output Leakage Current | V IN + = 5mV, I STROBE = 3mA, V OUT = 20V, V GND = -15V |  |  | 10 | 1 |  | 500 | 2,3 | nA |
|  | Positive Supply Current |  | 8 |  | 6.0 | 1 |  |  |  | mA |
|  | Negative Supply Current |  | 8 |  | 5.0 | 1 |  |  |  | mA |
|  | Strobe Current | Minimum to Ensure Output Transistor Is Turned Off | 6 | 3 |  |  |  |  |  | mA |
|  | Input Capacitance |  |  | 6 |  |  |  |  |  | pF |

## TABLE 1A: ELECTRICAL CHARACTERISTICS (Postirradiation) (Note 9)

| SYMBOL | PARAMETER | CONDITIONS | NOTES | MIN MAX 10KRAD(Si) | MIN | MAX 20KRAD(Si) | MIN MAX 50KRAD(Si) | MIN | MAX 100KRAD(Si) | MIN MAX 200KRAD(Si) | UNITS |
| - | - | - | - | - | - | - | - | - | - | - | - |
| V OS | Input Offset Voltage | R S ≤ 50k |  | 3.0 |  | 3.0 | 3.0 |  | 3.0 | 4.0 | mV |
| I OS | Input Offset Current |  |  | 10 |  | 10 | 10 |  | 25 | 50 | nA |
| I B | Input Bias Current |  |  | 100 |  | 150 | 200 |  | 300 | 400 | nA |
| A VOL | Large-Signal Voltage Gain |  | 7 | 40 |  | 40 | 40 |  | 40 | 25 | V/mV |
|  | Input Voltage Range | V S = ± 15V, V PIN7 ≤ 5V |  | -14.5 | 13.0 -14.5 | 13.0 | -14.5 | 13.0 | -14.5 13.0 | -14.5 13.0 | V |
| V OL | Output Saturation Voltage | V IN - = 5mV, I OUT = 50mA V + 4.5V, V - = 0V |  |  |  |  |  |  |  |  |  |
|  |  | ≥ | 8 | 1.5 |  | 1.5 | 1.5 |  | 1.5 | 1.5 | V |
|  |  | V IN - = 6mV, I OUT = 8mA | 8 | 0.4 |  | 0.4 | 0.4 |  | 0.4 | 0.4 | V |
|  | Output Leakage Current | V IN + = 5mV, I STROBE = 3mA V OUT = 20V, V GND = -15V |  | 10 |  | 10 | 100 |  | 100 | 100 | nA |
|  | Positive Supply Current |  | 8 | 6.0 |  | 6.0 | 6.0 |  | 6.0 | 6.0 | mA |
|  | Negative Supply Current |  | 8 |  | 5.0 | 5.0 | 5.0 |  | 5.0 | 5.0 | mA |
|  | Strobe Current | Minimum to Ensure Output Transaistor Is Turned Off | 6 | 3 (Typ) |  | 3(Typ) | 3(Typ) |  | 3(Typ) | 3(Typ) | mA |
|  | Input Capacitance |  |  | 6 (Typ) |  | 6(Typ) | 6(Typ) |  | 6(Typ) | 6(Typ) | pF |

<!-- image -->

Note 1: Applicable for ± 15V supplies. The positive input voltage limit is 30V above the negative supply. The negative input voltage limit is the negative supply.

Note 2: T JMAX  = 150 ° C

Note 3: Offset voltage, offset current and bias current specifications apply for any supply voltage from a single 5V up to ± 15V supplies.

Note 4: Offset voltage and offset currents shown are the maximum values required to drive the output within a volt of either supply with a 1mA load. These parameters define an error band and take into account the worstcase effects of voltage gain and input impedance.

Note 5: Response time is specified for a 100mV input step with 5mV overdrive with the collector output terminated with a 500 Ω pull-up resistor tied to 5V.

## TOTAL DOSE BIAS CIRCUIT

<!-- image -->

## TABLE 2: ELECTRICAL TEST REQUIRE   E  TS U W

| MIL-STD-883 TEST REQUIREMENTS | SUBGROUP |
| - | - |
| Final Electrical Test Requirements (Method 5004) | 1*,2,3,4 |
| Group A Test Requirements (Method 5005) | 1,2,3,4 |
| Group B and D End Point Electrical Parameters (Method 5005) | 1,2,3 |

<!-- image -->

## PDA Test Notes

The PDA is specified as 5% based on failures from group A, subgroup 1, tests after cooldown as the final electrical test in accordance with method 5004 of MIL-STD-883 Class B. The verified failures of group A, subgroup 1, after burn-in divided by the total number of devices submitted for burnin in that lot shall be used to determine the percent for the lot.

Linear Technology Corporation reserves the right to test to tighter limits than those given.

Note 6: Do not short the Strobe pin to ground. It should be current driven at 3mA to 5mA for the shortest strobe time. Currents as low as 500 μ A will strobe the RH111 if speed is not important. External leakage on the Strobe pin in excess of 0.2 μ A when the strobe is 'off' can cause offset voltage shifts.

Note 7: R L  = 1k

Ω , - 10V ≤ V OUT ≤ 14.5V

Note 8: V GND  = 0V.

Note 9: V S = ± 15V, V CM  = 0V, V GND  = V - , T A  = 25 ° C, unless otherwise noted.

## TYPICAL PERFORMANCE CHARACTERISTICS U W

<!-- image -->

<!-- image -->

Common Mode Rejection Ratio

<!-- image -->

RH111 G02

<!-- image -->

Input Offset Current

<!-- image -->

I.D. No. 66-11-0111 Rev. E 0308

<!-- image -->