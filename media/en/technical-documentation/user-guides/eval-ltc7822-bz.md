<!-- lastmod 2026-02-05 -->
## FULL VERSION AVAILABLE

<!-- image -->

## General Description

The evaluation circuit EVAL-LTC7822-BZ features LTC7822:  a  dual-phase  hybrid  step-down  synchronous controller with a load current monitor. The LTC7822 uses an ADI-proprietary architecture that merges a soft switching charge pump  topology with a dual-phase interleaved  synchronous step-down converter to provide superior efficiency and low EMI performance. The LTC7822 can operate at a wide VIN Range: 19V to 90V (100V ABS Max), output voltage up to 35V and a phaselockable fixed frequency from 150kHz to 1.5MHz, enabling flexible configuration for different applications.

The two-channel, single output EVAL-LTC7822-BZ operates from 36V to 60V input voltage and produces an output of 5V. With forced-air cooling, an 800W total output power delivery is achieved in a dual quarter-brick solution size. Optimized at 150kHz, the EVAL-LTC7822-BZ is ideal for 48V to 5V applications with high-power density and a peak efficiency of 96.6% at these operating conditions.

Due to the proprietary architecture, the quad-phase EVALLTC7822-BZ features a minimum total CMID capacitance value  compared  with  traditional  paralleled  single-phase hybrid switched cap solutions. The 10V gate drive voltage

## Performance Summary (TA = 25°C)

| PARAMETER | SYMBOL | CONDITIONS | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| Input Voltage Range | V IN |  |  | 36 |  | 60 | V |
| Output Voltage | V OUT |  |  | 5 | 5 | 5 | V |
| Maximum Output Current | I OUT | Forced-air cooling required (min 400LFM) | Forced-air cooling required (min 400LFM) | 160 | 160 | 160 | A |
| Gate Driver Supply Voltage | V DRVCC |  |  | 10 | 10 | 10 | V |
| V IN Turn-On Rising | V IN_EN(+) |  |  | 33 | 33 | 33 | V |
| V IN Undervoltage Lockout (UVLO) Falling | V IN_UVLO(-) |  |  | 27 | 27 | 27 | V |
| Switching Frequency | f SW |  |  | 150 | 150 | 150 | kHz |
| Full Load Efficiency | η FULL | I OUT = 160A | V IN = 42V | 95.4 | 95.4 | 95.4 | % |
| Full Load Efficiency | η FULL | I OUT = 160A | V IN = 48V | 95.3 | 95.3 | 95.3 | % |
| Full Load Efficiency | η FULL | I OUT = 160A | V IN = 54V | 95.2 | 95.2 | 95.2 | % |
| Peak Efficiency | η PEAK | I OUT = 65A | V IN = 48V | 96.6 | 96.6 | 96.6 | % |
| Peak Efficiency | η PEAK | I OUT = 60A | V IN = 36V | 97.2 | 97.2 | 97.2 | % |

Evaluation Board User Guide

## EVAL-LTC7822-BZ

## Small Footprint High Ratio Multiphase 2x 400W Hybrid Buck

of  the  LTC7822  reduces  MOSFET  power  loss.  The onboard 12V auxiliary supply reduces loss in LTC7822's internal LDO by providing a lower input voltage than the main VIN. Furthermore, the coupled inductors installed on the board enable minimum solution size and high efficiency performance.

The  output  voltage  and  VIN  ENABLE/UVLO  voltage  are both programmed by resistor dividers on the FB pins and RUN pins, respectively. The RUN pins are set so the circuit will turn on when input voltage rises above 33.5V and will turn off when input voltage falls below 30V. PGOOD and FAULT status flags indicate VOUT voltage deviation, excessive  die  temperature,  and  other  fault  conditions. IMONBUF  reports  channel  output  current  and  can  be easily  accessed  on  the  board  for  system  monitoring purposes.

The LTC7822 is provided in a 48-lead, 7mm x 7mm plastic QFN package. The LTC7822 data sheet gives a complete description of the part operation and application information.  The  LTC7822  data  sheet  must  be  read  in conjunction  with  this  user  guide  to  properly  use  the evaluation circuit EVAL-LTC7822-BZ.

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT  REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.