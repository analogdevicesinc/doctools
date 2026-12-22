<!-- lastmod 2018-04-18 -->
<!-- image -->

## DICE/DWF SPECIFICATION

## RH1185AMK Negative Regulator with Adjustable Current Limit

110mils × 116mils Backside metal: Alloyed Gold Layer Backside Potential: V IN  Pads 2

<!-- image -->

## DICE/DWF ELECTRICAL TEST LIMITS VIN  = 7.4V, V OUT  = 5V , I OUT  = 1mA, R LIM  = 4.02k,

unless otherwise noted.

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Reference Voltage (at FB Pin, Note 2) | V IN - V OUT = 5V , V OUT = V REF | -2.344 | -2.37 | -2.396 | V |
| Feedback Pin Bias Current | V OUT = V REF |  |  | 2 | µA |
| Dropout Voltage (Note 3) | I OUT = 0.5A, V OUT = 5V I OUT = 3A, V OUT = 5V |  |  | 0.4 1.05 | V V |
| Line Regulation (Note 6) | V IN - V OUT = 1V to 20V, V OUT = 5V |  |  | 0.01 | %/V |
| Minimum Input Voltage (Note 4) | I OUT = 1A, V OUT = V REF |  |  | 4.5 | V |
| Internal Current Limit (Note 8) | V IN - V OUT = 1.5V V IN - V OUT = 20V V IN - V OUT = 30V | 3.3 1 0.2 |  | 4.2 2.6 1 | A A A |
| External Current Limit (Note 7) | R LIM = 5k, V OUT = 1V R LIM = 15k, V OUT = 1V | 2.7 0.9 |  | 3.3 1.1 | A A |
| Quiescent Supply Current (Note 5) | I OUT = 5mA, V OUT = V REF , 4V ≤ V IN ≤ 25V |  |  | 3.5 | mA |

Note 1: Dice are probe tested at 25°C to the limits shown except for high current tests. Dice are tested under low current conditions which assure full load current specifi  cations when assembled in packaging systems approved by Linear Technology. For absolute maximum ratings, typical specifi  cations, performance curves and fi  nished product specifi  cations, please refer to the standard product RH data sheet.

<!-- image -->

Note 2: Testing is done using a pulsed low duty cycle technique. See thermal regulation specifi  cations in the L T1185 data sheet for output changes due to heating effects.

## PAD FUNCTION

## DIE CROSS REFERENCE

1. REF
2. VIN
4. GND
3. VOUT
5. FB

| LTC Finished Part Number | Order Part Number |
| - | - |
| RH1185AMK RH1185AMK | RH1185AMK DICE RH1185AMK DWF* |

Please refer to LTC standard product data sheet for other applicable product information.

*DWF = DICE in wafer form.

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

## DICE/DWF SPECIFICATION

## RH1185AMK

## DICE/DWF ELECTRICAL TEST LIMITS VIN  = 7.4V , V OUT  = 5V , I OUT  = 1mA, R LIM  = 4.02k,

unless otherwise noted.

Note 3: Dropout voltage is tested by reducing input voltage until the output drops 1% below its nominal value. Tests are done at 0.5A and 3A. The power transistor looks basically like a pure resistance in this range so that minimum differential at any intermediate current can be calculated by interpolation; V DROPOUT  = 0.25V + 0.25Ω · I OUT . For load current other than 0.5A and 3.0A, see the graph in the LT1185 data sheet.

Note 4: Minimum input voltage is limited by base emitter voltage drive of the power transistor section, not saturation as measured in Note 3. For output voltages below 4V, minimum input voltage specifi  cation may limit dropout voltage before transistor saturation limit.

Note 5: Supply current is measured on the ground pin, and does not include load current, R LIM , or output divider current.

Note 6: Line regulation is measured on a pulse basis with a pulse width of ≈2ms to minimize heating. DC regulation will be affected by thermal regulation and temperature coeffi  cient of the reference. See the Applications Information section of the LT1185 data sheet for details.

Note 7: External current limit is programmed with a resistor from REF pin to GND pin. The value is 15K · A/I LIMIT .

Note 8: For V IN - V OUT  = 1.5V, V IN  = 5V and V OUT  = 3.5V. For all other current limit tests V OUT  = 1V.

Wafer level testing is performed per the indicated specifi  cations for dice. Considerable differences in performance can often be observed for dice versus packaged units due to the infl  uences of packaging and assembly on certain devices and/or parameters. Please consult factory for more information on dice performance and lot qualifi  cations via lot sampling test procedures.

Dice data sheet subject to change. Please consult factory for current revision in production.

I.D.No. 66-13-1185AMK

<!-- image -->