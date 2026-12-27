<!-- lastmod 2025-04-30 -->
<!-- image -->

## General Description

The  evaluation  circuit  EVAL-LTC7878-BZ  features  the LTC ® 7878: a 70V parallelable buck-boost controller with inductor  DCR  current  sensing.  The  LTC7878  is  a  fourswitch buck-boost switching regulator designed to operate above, below, or equal to the  output  voltage  safely  and easily. The constant-frequency, peak-current mode architecture allows phase-lockable switching frequency up to 600kHz. A programmable input or output current loop regulates the average input or output current loop, making it  suitable  for  battery  charging  applications.  Additionally, with  a  wide  5V  to  70V  input  and  output  range  and seamless, low-noise transition between operating regions, the LTC7878 is ideal for industrial and telecom systems.

The EVAL-LTC7878-BZ operates from a 36V to 65V input voltage range and generates an output of 48V and at least a 5.5kW output power. The board features five LTC7878's in  parallel  to  achieve  very  high  power.  The  parallel operation is set to a switching frequency of 150kHz, which results  in  an  efficient  circuit.  The  adjacent  outputs  are

## Performance Summary (TA = 25°C)

| PARAMETER | CONDITIONS | MIN TYP | MAX | UNITS |
| - | - | - | - | - |
| Input Voltage Range | I OUT = 0A to 114A | 40 | 65 | V |
| Output Voltage | V IN = 40V to 65V | 48 |  | V |
| Maximum Output Power | V IN = 40V to 65V with Airflow Maximum Board Temperature < 100°C | 5.5 |  | kW |
| Maximum Output Power | V IN = 36V with Airflow Maximum Board Temperature < 100°C | 4.6 |  | kW |
| Maximum Output Power | V IN = 36V to 54V without Airflow Maximum Board Temperature < 100°C | 3.1 |  | kW |
| Maximum Output Power | V IN = 65V without Airflow Maximum Board Temperature < 100°C | 3.9 |  | kW |
| Switching Frequency |  | 150 |  | kHz |
| Run Rising Threshold |  | 34.4 |  | V |
| Typical Efficiency | V IN = 40V, I OUT = 114A | 98.2 |  | % |
| Typical Efficiency | V IN = 48V, I OUT = 114A | 98.0 |  | % |
| Typical Efficiency | V IN = 65V, I OUT = 114A | 98.6 |  | % |

## EVAL-LTC7878-BZ

## 70V Parallel Five-Phase 4-Switch Buck-Boost Controller

phase shifted by 72° offset to interleave the switching while still providing great current sharing.

The LTC7878 has a precision voltage reference that can generate an output voltage with a 1% tolerance over the full operating conditions. The converter achieves over 98% efficiency with a 5.5kW output power at full operating V IN .

This  board  can  be  easily  modified  to  regulate  output voltages from 1V to 70V. Its multiphase/multi-ICs parallel operation feature allows for simple alterations for higher power.

The  EVAL-LTC7878-BZ  provides  a  high-performance, cost-effective solution for generating a 48V output. The LTC7878 data sheet gives a complete description of this part, its operation, and applications information. The data sheet must be read in conjunction with this user guide for EVAL-LTC7878-BZ.

Design  files  for  this  circuit  board  are  available  at www.analog.com .

## Quick Start Procedure

The evaluation circuit EVAL-LTC7878-BZ is easy to set up to evaluate the performance of the LTC7878. For a proper measurement equipment setup. See Figure 1 and follow the procedure below.

1. Set the jumpers JP1 and JP2 to 2 -3, JP3 and JP4 to 1 -2, and JP5 to 7 -8.
2. 2.

Set the input power supply to a voltage between 40V and 65V. Disable the power supply. NOTE: Make sure that the input voltage V IN  does not exceed 65V.

3. Connect the positive terminal of the power supply to V IN  and the negative terminal to GND.
4. Connect the load (&lt; 114A) between V OUT  and GND.
5. Turn the input power supply on and adjust the input voltage to 48V.
6. Verify that the output voltage is 48V on the DMM connected to V OUT . If there is no output, temporarily disconnect the load to make sure that the load is not set too high.
7. Once the proper output voltage is established, adjust the load and observe the output voltage regulation, ripple voltage, efficiency, and other parameters.

NOTE: When  measuring  the  input  or  output  voltage  ripple,  care  must  be  taken  to  minimize  the  length  of  the oscilloscope probe ground lead. Measure the input or output voltage ripple by connecting the probe tip directly across the V IN  or V OUT  and GND terminals. Preferably across the input or output capacitors.

## Adjusting the Output Voltage

The  LTC7878  supports  an  adjustable  output  voltage  range  from  1V  to  70V.  To  change  the  output  voltage  from  the programmed 48V, change R35/R36, R65/R66, R103/R104, R136/R137, and R169/ R170. Refer to the Setting the Output Voltage section on the data sheet for how to calculate the V FB  resistor divider values for the desired output voltage. All the corresponding power components will also need to be changed to meet the desired output voltage.

## Setting the Switching Frequency

Selecting  the  switching  frequency  is  a  trade-off  between  efficiency  and  component  size.  For  optimal  performance,  a switching frequency of 150kHz is chosen for 48V output. R18, R48, R84, R117, and R150 program the desired switching frequency. The switching frequency is set using the FREQ. Refer to the Setting the Operating Frequency section on the LTC7878 data sheet for details.

The additional multiphase LTC6909 outputs should be programmed to have the phase shifted by a 72° offset to interleave the switching while still providing great current sharing. The output frequency of the LTC6909 is also set at 150kHz by the R187 and jumpers JP1 to JP5. Refer to the Output Frequency and Configurations section on the LTC6909 data sheet for details.

## RUN Control (RUN1, RUN2, RUN3, RUN4, RUN5)

The EVAL-LTC7878-BZ uses five LTC7878 controllers in parallel to generate a high output power design. It is programmed to be enabled at 35V input undervoltage lockout. The board can independently shutdown/enable any phase by using the RUN\_ pin. The RUN\_ pin can be programmed at 1.2V(typ) to detect the input undervoltage lockout at a desired input voltage. The resistor-divider (R7/R8, R37/R38, R72/R74, R105/R107, or R138/R140) is connected to RUN\_ pin from V IN to GND to program the input undervoltage lockout threshold to turn on/off the corresponding controller. The five LTC7878 controllers can also be enabled/disabled together through any RUN\_ pin by populating the 0 Ω to  resistors: R2, R172, R177, and R182.

## EXTVCC Linear Regulator

The EXTVCC pin allows the INTV CC  and DRV CC  power to be derived from a high-efficiency external source. On EVALLTC7878-BZ, the EXTV CC  pin is connected to V OUT . The EXTV CC  turret can be used to connect an external power supply to source the EXTV CC  LDO. When using an external power supply on the EXTV CC  turret, make sure to disconnect the VOUT connection to the EXTV CC  pin by removing R67, R70, R94, R127, and R160. An external supply can then be added to EXTV CC  test points.

## Parallel 5-Phase with Interleaved Switching

The LTC7878 is designed to easily be paralleled for even higher output power. The EVAL-LTC7878-BZ features five LTC7878s in parallel by connecting the ITH and V FB  pins of the five controllers together. The OUT1 to OUT5 pins of the LTC6909 are connected to the SYNC pins of the LTC7878 (U1 to U5).

For an interleaved five-phase operation, the LTC6909 is set to send OUT1 to OUT5 signals 72° out of phase each. If a different phase offset is required, refer to the Output Frequency and Configurations section on the LTC6909 data sheet for details. For interleaved 4phase or below operation, LTC7878's CLKOUT feature can be used instead of the LTC6909.

## Thermal Performance

The LTC7878 features excellent thermal performance due to the high efficiency of the synchronous buck-boost circuit operation. The component temperatures of EVAL-LTC7878-BZ with a typical 48V input and 114A load are shown in Figure 11 .  The eight-layer PCB layout features solid copper planes that provide adequate heat spreading across the whole board.

Figure 1. EVAL-LTC7878-BZ Board Connections

<!-- image -->

## Performance

(V OUT  = 48V, I OUT  = 114A, f SW  = 150kHz, T A  = +25°C, unless otherwise noted.)

<!-- image -->

Figure 2. Efficiency vs. Load Current. EVAL-LTC7878-BZ performs with an efficiency of over 98% across all input voltage range at higher load.

<!-- image -->

Figure 4. EVAL-LTC7878-BZ Load Step Response with VIN = 48V. Load stepping from 50% to 100% . It has a good load step response with small output capacitor .

Figure 3. EVAL-LTC7878-BZ Load Step Response with VIN = 40V. Load stepping from 50% to 100%. It has a good load step response with small output capacitor.

<!-- image -->

Figure 5. EVAL-LTC7878-BZ Load Step Response with VIN = 65V. Load stepping from 50% to 100%. It has a good load step response with small output capacitor .

<!-- image -->

<!-- image -->

Figure 6. Efficiency vs. Input Voltage at 114A load. At an output current of 114A, the EVAL-LTC7878-BZ can operate at an efficiency of at least 98% for most of the input voltage range.

<!-- image -->

Figure 8. Inductor currents at 40V input at 114A load. Looking at the inductor currents of each phase, the EVAL-LTC7878-BZ shows great current sharing between five phases.

Figure 7. Soft-Start Behavior. EVAL-LTC7878-BZ ramps the output slowly at start-up without output voltage overshoot. VIN = 48V at 114A load.

<!-- image -->

Figure 9. Inductor currents at 48V input at 114A load. Looking at the inductor currents of each phase, the EVAL-LTC7878-BZ shows great current sharing between five phases.

<!-- image -->

<!-- image -->

Figure 10. Inductor currents at 65V input at 114A load. Looking at the inductor currents of each phase, the EVAL-LTC7878-BZ shows great current sharing between five phases.

<!-- image -->

Figure 12. Maximum Recommended Output Power vs. Input Voltage with airflow keeping maximum component temperature under 100°C.

Figure 11. Thermal Performance with 48V Input, 114A Load with airflow. The hottest component on EVAL-LTC7878-BZ stays cool.

<!-- image -->

Figure 13. Bode Plot with 48VIN and 114A load. Bandwidth = 7.3kHz, Phase Margin = 59°, Gain Margin = 12dB.

<!-- image -->

013

## Schematic

<!-- image -->

<!-- image -->

R80

<!-- image -->

017

<!-- image -->

<!-- image -->

019

TMM-103-02-L-S

Figure 14. High Efficiency 40V to 65V Input, 48VOUT/5.5kW Output Buck-Boost Converter

<!-- image -->

## Revision History

| REVISION NUMBER | REVISION DATE | DESCRIPTION | PAGE NUMBER |
| - | - | - | - |
| 0 | 4/25 | Initial release | - |

## Notes

ALL  INFORMATION  CONTAINED  HEREIN  IS  PROVIDED  'AS  IS'  WITHOUT REPRESENTATION  OR  WARRANTY.  NO  RESPONSIBILITY  IS ASSUMED BY ANALOG DEVICES FOR ITS USE, NOR FOR ANY INFRINGEMENTS OF PATENTS OR OTHER RIGHTS OF THIRD PARTIES THAT MAY  RESULT  FROM  ITS  USE.  SPECIFICATIONS  ARE  SUBJECT  TO  CHANGE  WITHOUT  NOTICE.  NO  LICENSE,  EITHER  EXPRESSED  OR IMPLIED, IS GRANTED UNDER ANY ADI PATENT RIGHT, COPYRIGHT, MASK WORK RIGHT, OR ANY OTHER ADI INTELLECTUAL PROPERTY RIGHT RELATING TO ANY COMBINATION, MACHINE, OR PROCESS, IN WHICH ADI PRODUCTS OR SERVICES ARE USED. TRADEMARKS AND REGISTERED TRADEMARKS ARE THE PROPERTY OF THEIR RESPECTIVE OWNERS. ALL ANALOG DEVICES PRODUCTS CONTAINED HEREIN ARE SUBJECT TO RELEASE AND AVAILABILITY.