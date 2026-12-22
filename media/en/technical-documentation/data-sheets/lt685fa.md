<!-- lastmod 2018-03-19 -->
<!-- image -->

## FEATURES

- ■ Ultrafast (5.5ns typ)
- ■ Complementary ECL Output
- ■ 50 Ω Line Driving Capability
- ■ Low Offset Voltage
- ■ Output Latch Capability
- ■ External Hysteresis Control
- ■ Pin Compatible with Am685

## APPLICATIO  S U

- ■ High Speed A-to-D Converters
- ■ High Speed Sampling Circuits
- ■ Oscillators

## TYPICAL APPLICATIO U

## Comparator with Hysteresis

<!-- image -->

<!-- image -->

## High Speed Comparator

## DESCRIPTIO U

The LT ® 685 is an ultrafast comparator with differential inputs and complementary outputs fully compatible with ECL logic levels. The output current capability is adequate for driving transmission lines terminated in 50 Ω . The low input  offset  and  high  resolution  make  this  comparator ideally  suited  for  analog-to-digital  signal  processing applications.

A latch function is provided to allow the comparator to be used in a sample-hold mode. When the latch enable input is ECL high, the comparator functions normally. When the latch enable is driven low, the comparator outputs are locked in their existing logical states. If the latch function is not used, the latch enable must be connected to ground or ECL high.

The device is pin-compatible with the Am685. Hysteresis has been added to improve switching time with slow input signals as well as to minimize oscillation. A single resistor between the hysteresis pin and V -adds input hysteresis voltage  as  more  current  is  drawn.  If  hysteresis  is  not required, the pin can be left unconnected.

, LTC and LT are registered trademarks of Linear Technology Corporation.

<!-- image -->

## ABSOLUTE    AXI   U    RATI  GS W W W U

(Note 1)

Output Current ...................................................... 30mA

Power Dissipation (Note 2)................................ 500mW

Operating Temperature

LT685C......................................... -30

° C ≤ T A ≤ 85 ° C

LT685M

(OBSOLETE) ................. -55 ° C ≤ T A ≤ 125 ° C

Positive Supply Voltage ............................................. 7V

Negative Supply Voltage .......................................... -7V

Input Voltage ...........................................................

± 4V

Differential Input Voltage .........................................

± 6V

Latch Pin Voltage.............................................. 2V to V

-

Hysteresis Pin Voltage ...................................... 0V to V

-

## PACKAGE/ORDER I  FOR   ATIO U U W

<!-- image -->

Consult LTC Marketing for parts specified with wider operating temperature ranges.

685fa

<!-- image -->

## ELECTRICAL CHARACTERISTICS

erature ranges, unless otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | LT685C TYP | MAX | MIN | MAX | UNITS |
| - | - | - | - | - | - | - | - | - |
| V OS | Input Offset Voltage | T A = 25 ° C |  | 1.0 | ± 2.0 ± 2.5 |  | ± 2.0 ± 3.0 | mV mV |
| dV OS /dT | Input Offset Voltage Drift | (Note 3) |  |  | ± 10 |  | ± 10 | µ V/ ° C |
| l OS | Input Offset Current | T A = 25 ° C |  | 0.3 | ± 1.0 ± 1.3 |  | ± 1.0 ± 1.6 | µ A µ A |
| I B | Input Bias Current | T A = 25 ° C |  | 5 | 10 13 |  | 10 16 | µ A µ A |
| R IN | Input Resistance | T A = 25 ° C (Note 3) | 6.0 |  |  | 6.0 |  | k Ω |
| C IN | Input Capacitance | T A = 25 ° C (Note 3) |  |  | 3.0 |  | 3.0 | pF |
| V CM | lnput Voltage Range |  |  |  | ± 3.3 |  | ± 3.3 | V |
| CMRR | Common Mode Rejection |  | 80 |  |  | 80 |  | dB |
| SVRR | Supply Voltage Rejection |  | 70 |  |  | 70 |  | dB |
| V OH | Output High Voltage | T A = 25 ° C T A = T MIN T A = T MAX | -0.960 -1.060 -0.890 |  | -0.810 -0.890 -0.700 | -0.960 -1.100 -0.850 | -0.810 -0.920 -0.620 | V V V |
| V OL | Output Low Voltage | T A = 25 ° C T A = T MIN T A = T MAX | -1.850 -1.890 -1.825 |  | -1.650 -1.675 -1.625 | -1.850 -1.910 -1.810 | -1.650 -1.690 -1.575 | V V V |
| I + | Positive Supply Current |  |  |  | 22 |  | 22 | mA |
| I - | Negative Supply Current |  |  |  | 26 |  | 26 | mA |
| P DISS | Power Dissipation |  |  |  | 300 |  | 300 | mW |

685fa

<!-- image -->

V + = 6.0V, V = -5.2V, V T  = -2V, R L  = 50 Ω , R = ∞ over the operating temp-

## (V IN  = 100mV step, 5mV overdrive) SWITCHI  G CHARACTERISTICS U

| SYMBOL | PARAMETER | CONDITIONS | MIN | LT685C TYP | MAX | MIN | LT685M TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - | - | - |
| t PD | Propagation Delay (Note 4) | T A = 25 ° C T A = T MAX T A = T MIN | 4.5 5.0 4.0 | 5.5 | 6.5 9.5 6.5 | 4.5 5.5 3.5 | 5.5 | 6.5 12 6.5 | ns ns ns |
| t PD(E) | Latch Enable to Output Delay (Note 3) | T A = 25 ° C T A = T MAX T A = T MIN | 4.5 5.0 4.0 | 5.5 | 6.5 9.5 6.5 | 4.5 5.5 3.5 | 5.5 | 6.5 12 6.5 | ns ns ns |
| t S | Minimum Set-Up Time (Note 3) | T MIN ≤ T A ≤ 25 ° C T A = T MAX |  |  | 3.0 4.0 |  |  | 3.0 6.0 | ns ns |
| t H | Minimum Hold Time (Note 3) | T MIN ≤ T A ≤ T MAX |  |  | 1.0 |  |  | 1.0 | ns |
| t PW(E) | Minimum Latch Enable Pulse Width (Note 3) | T MIN ≤ T A ≤ 25 ° C T A = T MAX |  |  | 3.0 4.0 |  |  | 3.0 5.0 | ns ns |

Note 1: Absolute Maximum Ratings are those values beyond which the life of a device may be impaired.

Note 2: For the metal can package, derate at 6.8mW/ ° C for operation at ambient temperatures above 100 ° C; for the hermetic dual-in-line package, derate at 9mW/ ° C for operation at ambient temperatures above 105 ° C.

Note 3: Guaranteed by design, but not tested.

Note 4: Sample tested at 25 ° C only.

## Definitions:

t PD : The propagation delay measured from the time the input signal crosses the input offset voltage to the 50% point of the output transition.

t PD(E) : The propagation delay measured from the 50% point of the latch enable signal positive transition to the 50% point of the output transition.

t S : The minimum time before the negative transition of the latch enable signal that an input signal change must be present in order to be acquired and held at the outputs.

t H : The minimum time after the negative transition of the latch enable signal that the input signal must remain unchanged in order to be acquired and held at the outputs.

t PW (E) : The minimum time that the latch enable signal must be HIGH in order to acquire and hold an input signal change.

<!-- image -->

## SCHE     ATIC DIAGRA W W

<!-- image -->

685fa

<!-- image -->

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

Propagation Delays as a Function of Temperature

<!-- image -->

## U PACKAGE DESCRIPTIO

<!-- image -->

685fa

<!-- image -->

Hysteresis as a Function of Temperature

<!-- image -->

LTC685 · TPC02

## U PACKAGE DESCRIPTIO

<!-- image -->

<!-- image -->

## U PACKAGE DESCRIPTIO

<!-- image -->

N Package 16-Lead PDIP (Narrow .300 Inch) (Reference LTC DWG # 05-08-1510)

<!-- image -->

<!-- image -->

*THESE DIMENSIONS DO NOT INCLUDE MOLD FLASH OR PROTRUSIONS.

MOLD FLASH OR PROTRUSIONS SHALL NOT EXCEED 0.010 INCH (0.254mm)

N16 1098

<!-- image -->