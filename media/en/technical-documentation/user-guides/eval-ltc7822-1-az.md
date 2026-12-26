<!-- lastmod 2025-08-01 -->
<!-- image -->

## EVAL-LTC7822-1-AZ

## Automotive High Efficiency High Density Dual-Phase Hybrid Buck Controller

## General Description

The evaluation circuit EVAL-LTC7822-1-AZ features LTC7822-1: an automotive dual-phase hybrid step-down synchronous  controller  with  a  load  current  monitor.  The LTC7822-1  uses  an  ADI-proprietary  architecture that merges a soft switching charge pump topology with a dualphase  interleaved  synchronous  step-down  converter  to provide superior efficiency and low EMI performance. The LTC7822-1 can operate at a wide VIN Range: 19V to 90V (100V ABS Max), output voltage up to 35V and a phaselockable fixed frequency from 150kHz to 1.5MHz, enabling flexible configuration for different applications.

The EVAL-LTC7822-1-AZ operates from 36V to 60V input voltage with full power capabilities from 42V to 60V and produces an output of 12V. Utilizing airflow or a heat sink, more than 1kW of output power delivery is achieved within a quarter-brick solution size. Peak efficiency of 98.4% is achieved  at  48  VIN  and  30A.  Optimized  at  150kHz,  the EVAL-LTC7822-1-AZ is ideal for 48V to 12V applications with high efficiency and high-power density.

Due to the proprietary architecture, the dual-phase EVALLTC7822-1-AZ features a minimum total CMID capacitance value  compared  with  traditional  paralleled  single-phase hybrid switch cap solutions. 10V gate drive voltage of the

## Performance Summary (TA = 25°C)

| PARAMETER | SYMBOL | CONDITIONS | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| Input Voltage Range | V IN |  |  | 36 |  | 60 | V |
| Output Voltage | V OUT |  |  | 12 | 12 | 12 | V |
| Output Current | I OUT | With Airflow | With Airflow | 85 | 85 | 85 | A |
| Gate Driver Supply Voltage | V DRVCC |  |  | 10 | 10 | 10 | V |
| V IN Turn-On Rising | V IN_EN(+) | R5 = 1MΩ, R7 = 37.4kΩ | R5 = 1MΩ, R7 = 37.4kΩ | 33 | 33 | 33 | V |
| V IN Undervoltage Lockout (UVLO) Falling | V IN_UVLO(-) | R5 = 1MΩ, R7 = 37.4kΩ | R5 = 1MΩ, R7 = 37.4kΩ | 27 | 27 | 27 | V |
| Switching Frequency | f SW | R T = 332kΩ | R T = 332kΩ | 150 | 150 | 150 | kHz |
| Full Load Efficiency | η FULL | I OUT = 80A | V IN = 42V | 96.6 | 96.6 | 96.6 | % |
| Full Load Efficiency | η FULL | I OUT = 80A | V IN = 48V | 97.6 | 97.6 | 97.6 | % |
| Full Load Efficiency | η FULL | I OUT = 80A | V IN = 54V | 97.7 | 97.7 | 97.7 | % |
| Peak Efficiency | η PEAK | I OUT = 30A | V IN = 48V | 98.4 | 98.4 | 98.4 | % |

LTC78221 reduced MOSFETs' power loss. The EXTV CC pin  allows  LTC78221's  internal  LDO  to  utilize  a  lower power supply voltage than the lossy VIN. Furthermore, the coupled inductor applied on the board enables minimum solution  size  and  the  highest  efficiency  performance.  All components on the EVAL-LTC7822-1-AZ are automotive AEC-Q qualified.

The  output  voltage  and  VIN  ENABLE/UVLO  voltage  are both programmed by resistor dividers on the FB pin and RUN pin, respectively. FAULT and  PGOOD status flags indicate  MID\_SNS  voltage,  die  temperature,  and  VOUT voltage  deviation.  IMON  and  IMON\_REF  reports  output current  and  can  be  easily  accessed  on  the  board  for system monitoring purpose.

The EVAL-LTC7822-1-AZ allows paralleling multiple boards to achieve higher output power. For more details, follow the instructions in this user guide.

The LTC7822AUKM-1#WPBF is in a 48-Lead 7mm x 7mm plastic QFN package. The LTC7822-1 data sheet gives a complete description of the part operation and application information. The LTC7822-1 data sheet must be read in conjunction  with  this  user  guide  to  properly  use  the evaluation circuit EVAL-LTC7822-1-AZ.

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.