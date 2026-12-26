<!-- lastmod 2024-02-26 -->
<!-- image -->

## EVAL-LTC7065-AZ

## 100V Half-Bridge Driver with Adaptive Shoot-Through Protection

The  LTC7065  driver  has  powerful  1.2 Ω pull-down  and 1.6 Ω pull-up  MOSFET drivers driving two 100V Nchannel MOSFETs.

Design  files  for  this  circuit  board  are  available  at www.analog.com .

## General Description

The EVAL-LTC7065-AZ evaluation circuit features LTC7065 driving two N-channel MOSFETs in a half-bridge configuration. The PWM  input control is 5V logic compatible and controls both gate outputs, with one output being a complement of the other. The evaluation board has several unpopulated PCB pads to help facilitate the user in customizing the board for their application.

## Performance Summary (TA = 25°C)

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Logic Input Supply (VIN-LOGIC) |  | 6 |  | 14 | V |
| Power Input Supply (VIN-POWER) |  |  |  | 100 | V |
| Maximum Output Current |  |  |  | 10 | A |
| PWM Control Frequency |  |  |  | 2,000+ | kHz |
| Maximum PWMControl Voltage |  |  |  | 5.5 | V |

## Quick Start Procedure

The EVAL-LTC7065-AZ can be evaluated without connecting any additional components or a load. However, the user may find adding two load resistors, as shown in Figure 1 , provides a better means for evaluating. Alternatively, the user can configure their own application circuit. Test with a resistor divider as a load.

1. Connect two 100Ω power resistors to the SW node, as shown in Figure 1 .
2. Apply VIN-POWER supply.
3. Apply VIN-LOGIC supply.
4. Apply a square-wave signal at the desired frequency to the PWM pin, as shown in Figure 1 .
5. Ensure the JP1 jumper is set to 'ENABLED'.
6. Monitor the BG and TG pins with a scope.
7. See Figure 2 for expected results with:
- a. VIN-POWER = 40V
- b. VIN-LOGIC = 10V
- c. PWM input set at 5V peak at 1kHz.

001

Figure 1. EVAL-LTC7065-AZ Test Setup

<!-- image -->

Figure 2. Test Results

<!-- image -->

## Schematic

## Revision History

Figure 3. EVAL-LTC7065-AZ Schematic

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGES CHANGED |
| - | - | - | - |
| 0 | 01/24 | Initial release | - |

<!-- image -->

ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY RESULT FROM ITS USE. SPECIFICATIONS ARE SUBJECT TO CHANGE WITHOUT NOTICE. NO LICENCE, EITHER EXPRESSED OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS WHICH ADI PRODUCTS ALL INFORMATION CONTAINED HEREIN IS PROVIDED 'AS IS' WITHOUT REPRESENTATION OR WARRANTY. NO RESPONSIBILITY IS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS.