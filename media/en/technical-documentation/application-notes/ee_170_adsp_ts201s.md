<!-- lastmod 2025-09-05 -->
<!-- image -->

a

## Technical notes on using Analog Devices DSPs, processors and development tools

Visit  our  Web  resources  http://www.analog.com/ee-notes  and  http://www.analog.com/processors or e-mail processor.support@analog.com or processor.tools.support@analog.com for technical support.

## Estimating Power for ADSP-TS201S TigerSHARC® Processors

Contributed by Greg F.

## Introduction

This EE-Note discusses techniques for estimating the power consumption for an ADSPTS201S TigerSHARC® processor. This document  assists  board  designers  by  providing data  and  recommendations,  allowing  them  to estimate  their  budgets  for  power  supply  and thermal  relief  designs  for  a  given  system.  An Excel spreadsheet also accompanies this document to assist in power estimation (refer to Appendix  C  for  more  information.).  The  data provided within this document applies to silicon revision  2.0  only;  contact  Analog  Devices  for more  information  on  data  pertaining  to  older ADSP-TS201S silicon revisions.

ADSP-TS201S  processors  are  members  of  the ultra-high-performance, static superscalar, 32-bit TigerSHARC processor family. This processor is offered  in  two  different  speed  grades,  which allow  the  core  to  operate  at  a  maximum  clock frequency  of  either  500  (-050  speed  grade)  or 600 MHz (-060 speed grade). The processor also requires three separate external voltage supplies, as shown in Table 1.

Table 1. Voltage Supply Requirements

| ADSP-TS201S Voltage Domain | Core Clock Rate 500 MHz (-050) | Core Clock Rate 600 MHz (-060) |
| - | - | - |
| V DD | 1.05V +/- 5% | 1.20V +/- 5% |
| V DD_DRAM | 1.50V +/- 5% | 1.60V +/- 5% |
| V DD_IO | 2.50V +/- 5% | 2.50V +/- 5% |

Rev 2 - October 16, 2006

## Power Consumption

The total power consumed by the ADSP-TS201S device is the sum of the power consumed on each of  the  voltage  domains  ( VDD , VDD\_DRAM , VDD\_IO ) of the processor. This sum  consists of the internal  core  logic,  the  I/O  logic,  the  internal DRAM,  and  the  related  circuitry  for  each  of these domains.

The  following  sections  explain  how  to  derive power numbers for a given system based on the different internal dynamic activity levels (instruction, data, and DMA  sequence), I/O activity, and environmental operating conditions. Details  describing  the  activity  levels  are  also provided.

## VDD Current Consumption

The  total  internal  current  consumption  ( IDD )  on the VDD supply  is  the  sum  of  the  static  and dynamic components of the processor.

Since  the  dynamic  activity  of  the  processor  is dependent on the instruction execution sequence of  the  application  code  and  the  data  operands involved, a good understanding of the instruction execution is important in estimating the dynamic current ( IDD\_DYN )  consumed  by  the  processor core.  The  dynamic  current  consumption  can  be calculated  by  multiplying  the  weighted  average of  the  different  activity  levels  by  a  baseline dynamic current characteristic. For details on this

Copyright 2005 - 2006, Analog Devices, Inc. All rights reserved. Analog Devices assumes no responsibility for customer product design or the use or application of customers' products or for any infringements of patents or rights of others which may result from Analog Devices assistance. All trademarks and logos are property of their respective holders.  Information furnished by Analog Devices applications and development tools engineers is believed to be accurate and reliable, however no responsibility is assumed by Analog Devices regarding technical accuracy and topicality of the content provided in Analog Devices' Engineer-to-Engineer Notes.

characteristic, see IDD\_BASELINE Dynamic Current Characteristic Graph .

A precise understanding of the application program can be achieved by profiling the program  execution  (or  by  accurately  estimating the average  code  activity levels for specific portions of the program). The goal of profiling is to  determine  the  percentage  of  execution  time each activity level occupies. These dynamic core activity levels are explained  in  detail  in  the following section.

## Internal Dynamic Activity Level Definitions

The  following  definitions  apply  to  the  internal dynamic activity levels ( IDD\_DYN ) shown in Table 2. Excluding the IDD\_DMA and IDD\_IDLE activity  levels,  each  activity  level  contains  no stall  cycles,  and  therefore  represents  worst-case processor core activity.

- IDD\_CLU\_HIGH -  Sustained  high  activity operations of the CLU .  This  activity  level  is as  the  following  instructions  executing  in parallel per instruction cycle: A SIMD cross correlations with transfer trellis register (dual operation,  CLU)  instruction  ( XCORRS );  A SIMD  complex multiply-accumulate with transfer  MR  register  (dual  operation,  short word) instruction; two parallel 128-bit SDAB data  fetches.  The  data  fetched  and  operated on  are  random;  the  data  and  instructions reside  in  independent  memory  segments  to allow  the  highest  data  throughput  and  to ensure that no stall cycles are incurred. This IDD\_CLU\_HIGH activity  level  also  includes  a concurrent  external  port  DMA  sequence,  as described in the IDD\_DMA activity level.
- IDD\_CLU\_TYP - Sustained typical activity operations of the CLU. This activity level is defined as the following instructions executing in parallel per instruction cycle: A SIMD permute (byte word) instruction; Two parallel 128-bit SDAB data fetches; A 'NOP;'  instruction.  The  data  fetched  and operated on are random; the data and

<!-- image -->

a

instructions  reside  in  independent  memory segments to allow the highest data throughput and to ensure that no stall cycles are  incurred.  This IDD\_CLU\_TYP activity  level also includes a concurrent external port DMA sequence, as described in the IDD\_DMA activity level.

- IDD\_CLU\_LOW -  Sustained  low  activity operations  of  the  CLU  are  defined  as  the following  instructions  executing  in  parallel per instruction cycle: A SIMD Trellis Function of the Form STRsd = TMAX(TRmd  +  Rmq\_h,  TRnd  +  Rmq\_l); ( TMAX ) instruction; A SIMD  long-word shifter  rotate  instruction;  Two  parallel  128bit SDAB data  fetches. The data fetched and operated on are random; the data and instructions  reside  in  independent  memory segments to allow the highest data throughput and to ensure that no stall cycles are  incurred.  This IDD\_CLU\_LOW activity  level also includes a concurrent external port DMA sequence, as described in the IDD\_DMA activity level.
- IDD\_FFT -  Sustained  high  activity  floating point operations of the computational units of the processor  core. This  activity level is defined as a SIMD  "Add/Subtract (Dual Operation, Floating-Point)" instruction executing  in  parallel  along  with  a  SIMD floating-point multiply. Also  executing  in parallel are one of the following instructions: Two  Dual  Register  Merged  Read  Accesses (via the circular buffer instruction option); A Dual Register Merged Read Access in parallel  with  a  Dual  Register  Merged  Write Access (both via the circular buffer instruction option); or a Dual Register Merged Write Access (via the circular buffer instruction option) in parallel with a 'NOP;' instruction. The data fetched and operated on are  random;  data  and  instructions  reside  in independent  memory  segments  to  allow  the highest data throughput and to ensure that no stall cycles are incurred. This IDD\_FFT activity

level also includes a concurrent external port DMA sequence, as described in the IDD\_DMA activity level.

- IDD\_COMPUTE\_HIGH -  Sustained  high activity operations of the computational units of  the  processor  core.  This  activity  level  is defined as the following instructions executing in parallel per instruction cycle: A SIMD Multiply (Quad-Short Word); A SIMD Add (Quad-Short Word); Two Dual Register Merged Read Accesses (via the circular buffer  instruction  option).  The  data  fetched and operated on are random; data and instructions  reside  in  independent  memory segments to allow the highest data throughput and to ensure that no stall cycles are  incurred.  This IDD\_COMPUTE\_HIGH activity level  definition  also  includes  a  concurrent external port DMA sequence, as described in the IDD\_DMA activity level definition below.
- IDD\_COMPUTE\_TYP -  Sustained  typical activity operations of the computational units of  the  processor  core.  This  activity  level  is defined as the following instructions executing in parallel per instruction cycle: A SIMD  Multiply  (Quad-Short  Word);  Two Dual  Register  Merged  Read  Accesses  (via the  circular  buffer  instruction  option).  The data  fetched  and  operated  on  are  random; data  and  instructions  reside  in  independent memory  segments  to  allow  the  highest  data throughput and to ensure that no stall cycles are  incurred.  This IDD\_COMPUTE\_TYP activity level also includes a concurrent external port DMA sequence, as described in the IDD\_DMA activity level.
- IDD\_CTRL - Control activity is defined as a continuous decision-making sequence of instructions and predicted branches. The branch  prediction  is  deliberately  set  to  be incorrect 50% of the time to allow for equal distribution. This IDD\_CTRL activity level definition  also  includes  the  DMA  activity

<!-- image -->

a

level  as  described  in  the IDD\_DMA activity level.

- IDD\_DMA -  DMA  activity  is  defined  as  a single-channel external port DMA  from external  memory  to  internal  memory,  using quad-word  transfers  of  32  words  total.  The DMA  is  chained  to  itself  (in  order  to  run continuously),  and  does  not  use  interrupts. After  initializing  the  DMA  sequence,  the processor core is not involved; it executes the ' IDLE;; ' instruction only.
- IDD\_IDLE -VDD supply  current  for  idle activity.  This  activity  level  is  defined  as  the processor core executing an ' IDLE;; ' instruction  only,  with  no  active  DMAs  or interrupts.

## Estimating Dynamic Current Consumption

Two steps are involved in estimating the dynamic current consumption on the VDD domain.  The  first  step  determines  the  dynamic baseline current. The second step determines the percentage  of  activity  for  each  of  the  discrete vectors  with  respect  to  the  entire  application code.

## IDD\_BASELINE Dynamic Current Characteristic Graph

The ADSP-TS201S IDD\_BASELINE dynamic current characteristic graph is shown in Figure 1. (Appendix  B  contains  a  larger  image  of  this graph.) Each  line in the graph represents a baseline IDD dynamic internal current value for a specific given voltage.

To calculate the baseline dynamic current ( IDD\_BASELINE )  on  the VDD voltage  domain,  take  the line  on  the  graph  that  represents  the  operating voltage  of  the  processor  and  find  the  point  on this  line  for  the  specific  operating  frequency  of each processor in the system. From this point on the  curve,  the  baseline  value  for  the  dynamic current can be determined by finding its point of intersection with the vertical axis on the left side labeled 'Dynamic Current'.

Figure 1. Dynamic Baseline Current Characteristic

<!-- image -->

Assume that the TigerSHARC processors in the example  system  are  operating  at  500 MHz  at 1.05 V.  From  the  graph  in  Figure 1,  these  two parameters  will  yield  a  result  of  2.30 A  for  the dynamic baseline current.

From  the  activity  level  definitions  described  in Internal Dynamic Activity Level Definitions , and after profiling the application program, the percentage  of  overall  execution  time  for  each activity level can be determined.

Table 2  lists  the  scale  factor  for  each  activity level,  which  are  used  to  estimate  the  dynamic current ( IDD\_DYN ) for a specific application.

| Power Vector Name | Activity Factor Value |
| - | - |
| I DD_CLU_HIGH | 1.18 |
| I DD_CLU_TYP | 0.93 |
| I DD_CLU_LOW | 0.75 |
| I DD_FFT | 1.04 |
| I DD_COMPUTE_ HIGH | 1.00 |
| I DD_COMPUTE_ TYP | 0.88 |
| I DD_CTRL | 0.47 |
| I DD_DMA | 0.25 |
| I DD_IDLE | 0.23 |

Table 2. Internal Dynamic Core Current (IDD\_DYN)

<!-- image -->

a

The  processor core dynamic  current can be calculated by multiplying the value of the dynamic  baseline  current  by  the  activity  factor value for each discrete vector, and then multiplying this result by the percentage of time spent for each vector in the application program. This step is shown in Equation 1.

```
(% IDD_CLU_HIGH x IDD_CLU_HIGH Activity Factor x IDD_BASELINE) (% IDD_CLU_TYP x IDD_CLU_TYP Activity Factor x IDD_BASELINE) (% IDD_CLU_LOW x IDD_CLU_LOW Activity Factor x IDD_BASELINE) (% IDD_FFT x IDD_FFT Activity Factor x IDD_BASELINE) (% IDD_COMPUTE_ HIGH x IDD_COMP_HIGH Activity Factor x IDD_BASELINE) (% IDD_COMPUTE_ TYP x IDD_COMP_TYP Activity Factor x IDD_BASELINE) (% IDD_CTRL x IDD_CTRL Activity Factor x IDD_BASELINE) (% IDD_DMA x IDD_DMA Activity Factor x IDD_BASELINE) + (% IDD_IDLE x IDD_IDLE Activity Factor x IDD_BASELINE) = Total Weighted Average Dynamic Current for VDD = IDD_DYN
```

Equation 1. IDD\_DYN Core Dynamic Current

Example:  Assume  that  for  a  given  system,  the profile of the application code is as follows:

```
5% IDD_CLU_HIGH Activity Level 5% IDD_CLU_TYP Activity Level 10% IDD_CLU_LOW Activity Level 25% IDD_FFT Activity Level 25% IDD_COMPUTE_ HIGH Activity Level 0% IDD_COMPUTE_ TYP Activity Level 30% IDD_CTRL Activity Level 0% IDD_DMA Activity Level 0% IDD_IDLE Activity Level
```

Example 1. Internal System Activity Level

From  the  percentages  of  this  example,  the  core dynamic current ( IDD\_DYN )  for  a  single  processor can be calculated using Equation 1 as follows:

```
(5% x 1.18 x 2.30) (5% x 0.93 x 2.30) (10% x 0.75 x 2.30) (25% x 1.04 x 2.30) (25% x 1.00 x 2.30) + (30% x 0.47 x 2.30) = 1.92 A
```

Example 2. Total Estimated Dynamic Current

Therefore, the total estimated dynamic current on the VDD supply is 1.92 A.

## IDD\_STATIC Baseline Characteristic Curve

The IDD\_STATIC baseline  characteristic  curve  is used  to  calculate  the  static  power  on  the VDD voltage domain. Because the static power consumed  on VDD is  a  function  of  temperature and  voltage  (and not a  function  of  frequency), this  static  power  level  does  not  need  to  be calculated for each discrete internal power vector definition.  The  static  power  is  simply  added  to the total estimated dynamic current value ( IDD\_DYN ), which was calculated earlier.

Figure 2  shows  the  static  baseline  current  for typical devices. A typical device is defined as a device  whose  static  current  consumption  lies  at the mid-point of the probability density distribution  of  the  entire  population  of  devices. The curves in Figure 2 can be used to calculate the statistical average static power for all of the ADSP-TS201S devices in a system.

Figure 2. Typical Static Current Characteristic Graph

<!-- image -->

Each line in Figure 2 represents a baseline static internal  current  value  at  a  given  voltage.  To calculate the total static  current  ( I DD\_STATIC )  on  the VDD voltage  domain,  take  the  line  on  the  graph that represents the voltage of the device and find the point on this line for the specific case

<!-- image -->

a

temperature at which the processors in the system  will  operate.  From  this  point  on  the curve,  the  value  for  the  baseline  static  current can be estimated by finding the point of intersection on the vertical axis on the left side of the graph labeled, 'Static Current'.

For  the  example  system,  assume  that  all  of  the processor cores operate at VDD = 1.05 V, and that due to system conditions, the maximum value for TCASE is  25°C.  Therefore,  from  these  operating conditions, Figure 2 shows that the static current consumed on the VDD voltage domain is 0.14 A.

## Total Estimated Core Current ( IDD )

To  find  the  total IDD current  consumption  for each processor in a specific system, simply add the total dynamic and static current components on the VDD supply domain, as shown in Equation 2:

I DD = IDD\_DYN  + IDD\_STATIC

Equation 2. Total IDD Current

For  the  example  system,  calculate  the  total IDD current as follows:

<!-- formula-not-decoded -->

Example 3. Total IDD Current Estimation

## VDD\_A Current Consumption

Each ADSP-TS201S processor includes an analog phase lock loop (PLL) and related circuitry to provide clock signals to the core and peripheral  logic.  This  circuitry  is  powered  from an  external  source  that  supplies  power  to  the VDD\_A pins  of  the  processor.  Since  this  logic  is always active, it must be considered when calculating the overall power consumed by each processor core.

There  are  two  different  speed  grades  (500  and 600 MHz)  for  the  ADSP-TS201S  processor,  as well as two specific VDD\_A voltage requirements for each operating frequency. Thus, there are two different  values  for  the  typical  and  maximum IDD\_A current for each speed grade, respectively.

For  500 MHz  speed  grade  devices,  the  typical current ( IDD\_A (TYP) )  consumed  by  the  analog circuitry of each processor is  20 mA . The maximum IDD\_A current  ( IDD\_A  (MAX) )  for  each processor at 500 MHz is 50 mA.

IDD\_A (TYP) = 20 mA

Equation 3. Typical 500 MHz IDD\_A Current

IDD\_A (MAX) = 50 mA

Equation 4. Maximum 500 MHz IDD\_A Current

For  600 MHz  speed  grade  devices,  the IDD\_A current  increases  slightly  due  to  the  increased operating voltage of the device. The  typical current ( IDD\_A (TYP) )  consumed  by  the  analog circuitry of each processor is 25 mA. The maximum IDD\_A current  ( IDD\_A  (MAX) )  for  each processor at 600 MHz is 55 mA.

IDD\_A (TYP) = 25 mA

Equation 5. Typical 600 MHz IDD\_A Current

IDD\_A (MAX) = 55 mA

Equation 6. Maximum 600 MHz IDD\_A Current

## Total Estimated Internal Power ( PDD )

Since VDD\_A is derived from VDD , the total estimated  power  ( PDD )  consumed  on  the VDD voltage domain can be calculated as follows:

PDD = VDD x (IDD + IDD\_A (TYP))

Equation 7. Total Internal Average Power Calculation

For  the  example  system,  calculate PDD using Equation 7  to  determine  a  total  internal  average power as shown in Example 4:

PDD

a

<!-- image -->

<!-- formula-not-decoded -->

Example 4. Total Internal Average Power

## VDD\_DRAM Current Consumption

The internal DRAM  of the ADSP-TS201S processor must be  supplied  from  an  external voltage source.

The voltage requirement for the VDD\_DRAM supply is dependent upon the operating frequency of the processor.  For  500 MHz  speed  grade  devices (-050),  the VDD\_DRAM voltage  domain  requires  a 1.50 V supply. For 600 MHz devices (-060), the internal DRAM should be supplied with 1.60 V.

For a 500 MHz device, the typical current consumed by the internal DRAM ( IDD\_DRAM (TYP) ) is  250 mA.  This  value  represents  the  current consumed  during  typical  core  and  I/O  activity using  the  internal  DRAM.  The  typical  power consumed by the internal DRAM ( PDD\_DRAM (TYP) ) of the processor is 375 mW.

IDD\_DRAM (TYP) = 250 mA

Equation 8. Typical IDD\_DRAM Consumption (500 MHz)

PDD\_DRAM (TYP) = VDD\_DRAM x IDD\_DRAM (TYP)

<!-- formula-not-decoded -->

Example 5. Typical PDD\_DRAM Consumption (500 MHz)

The  total  maximum  current  consumed  by  the internal  DRAM of a 500 MHz device ( IDD\_DRAM (MAX) )  is  400 mA.  Therefore,  the  total  maximum power consumed by the internal DRAM ( PDD\_DRAM (MAX) ) of the processor is 600 mW.

IDD\_DRAM (MAX) = 400 mA

Equation 9. Maximum IDD\_DRAM Consumption (500 MHz)

<!-- formula-not-decoded -->

Example 6. Maximum PDD\_DRAM Consumption (500 MHz)

For a 600 MHz device, the typical current consumed by the internal DRAM ( IDD\_DRAM (TYP) ) is  280 mA.  This  value  represents  the  current consumed  during  typical  core  and  I/O  activity using  the  internal  DRAM.  The  typical  power consumed by the internal DRAM ( PDD\_DRAM (TYP) ) of the processor is 448 mW.

IDD\_DRAM (TYP) = 280 mA

Equation 10. Typical IDD\_DRAM Consumption (600 MHz)

PDD\_DRAM (TYP) = VDD\_DRAM x IDD\_DRAM (TYP)

<!-- formula-not-decoded -->

Example 7. Typical PDD\_DRAM Consumption (600 MHz)

The  total  maximum  current  consumed  by  the internal  DRAM of a 600 MHz device ( IDD\_DRAM (MAX) )  is  430 mA.  Therefore,  the  total  maximum power consumed by the internal DRAM ( PDD\_DRAM (MAX) ) of the processor is 688 mW.

IDD\_DRAM (MAX) = 430 mA

Equation 11. Maximum IDD\_DRAM Consumption (600 MHz)

PDD\_DRAM (MAX) = VDD\_DRAM x IDD\_DRAM (MAX)

= 1.6 V x 430 mA

= 688 mW

Example 8. Maximum PDD\_DRAM Consumption (600 MHz)

<!-- image -->

a

## VDD\_IO Current Consumption

The  total  external  power  consumption  ( PDD\_IO ) on  the VDD\_IO voltage  domain  is  comprised  of three  components:  the  External  Port,  the  Link Ports, and the associated circuitry for the external pins, output drivers, and control logic. Also, each of these three current components are comprised of static and dynamic sub-components.

## External Port Dynamic Current Estimation

The dynamic current consumption of the External Port on the VDD\_IO supply is caused by the  switching  of  the  output  pins  and  is  system dependent.  For  each  unique  group  of  pins,  the magnitude of power consumed depends on:

1. The number of output pins that switch during each cycle, O
2. The load capacitance of the output pins, C
3. Their voltage swing, VDD\_IO
4. The  maximum  frequency  at  which  the  pins can switch, f

The  load  capacitance  should  include  the  input capacitance of each connected device as well as the processor's own input capacitance ( CIN ).  For additional accuracy, trace capacitance should be included,  if  possible.  The  switching  frequency includes driving the load high and then back low. Address and data pins can drive high and low at a maximum frequency of ½ SCLK.

Note that the total power measured on the VDD\_IO supply  domain  is  calculated  on  a  total  system basis  with  regard  to  the  dynamic  External  Port activity;  it  is  not  a  cumulative  result  from  the calculation of each processor in the system, since only one processor can be the bus master at any given time.

Equation 12 shows how to calculate the average dynamic current for the address, data, and control pins on the VDD\_IO supply that is consumed by the External Port, given the above four parameters:

IDD\_IO\_EP\_DYN = O x C x VDD\_IO x f

Equation 12. External Port Average Dynamic Current

Example: Calculate the average current consumed by the External Port pins on the VDD IO supply with the following assumptions:

- The example system consists of four ADSPTS201S processors with one bank of shared external  memory  (64-bit),  where CIN =  3 pF per TigerSHARC device.
- Two 1 M × 32-bit  SDRAM chips are used, each  with  a  load  of  5 pF  per  pin  (trace capacitance is neglected for this example).
- Continuous burst of quad-word (128-bit) writes  occur  every  cycle  at  a  rate  of  SCLK, with  50%  of  the  data  pins  switching  (this represents random data).
- The external address increments sequentially on a transaction boundary (every quad-word). For  sequential  addressing,  the  number  of address bits switching approaches 2 bits.
- The control pins switch for refresh cycles and page boundary crossings.
- SCLK = 62.5 MHz (bus cycle time).

Using Equation 12, the average dynamic current ( IDD\_IO\_EP\_DYN )  consumed  by  the  External  Port pins on the VDD\_IO supply is  calculated for each class of pins that can drive as shown in Table 3.

Table 3. External Port Current Calculation Example

<!-- image -->

| Pin Type | # of Pins | % Switching | x C | x V DD_IO | x f | = I DD_IO_EP_DYN |
| - | - | - | - | - | - | - |
| Data | 64 | 50 | 5 pF + 4 x C IN | 2.5 V | 31.25 MHz | 0.0425 A |
| Addr | 32 | 6.25 | 10 pF + 4 x C IN | 2.5 V | 15.625 MHz | 0.0017 A |
| Ctrl | 8 | 50 | 10 pF + 4 x C IN | 2.5 V | 156.25 KHz | 0.0001 A |

From  the  data in Table 3, the total  average dynamic current consumed by the External Port of  a  single  processor  in  the  example  system  is

<!-- image -->

a

calculated  by  summing  the  data  from  the  rightmost column of the table:

0.0425 A

0.0017 A

+ 0.0001 A

IDD\_IO\_EP\_DYN  = 0.0443 A

Example 9. External Port Total Average Dynamic Current Calculation

Note that the total average dynamic power measured on the VDD IO domain is calculated on a total  system  basis  with  regard  to  the  External Port  switching.  For  the  External  Port  system example, the results  given  in  Example 9  are  for the entire External Port dynamic power consumption for the example four-processor system. In other words, this result is not added to the total current for each processor in the system, since only one processor can drive the cluster bus at any given time.

## External Port Static Current

One final component to discuss here is the static current consumed by the internal circuitry of the processor  supplied  by  the VDD\_IO domain.  The static  current  consumed  by  the  External  Port circuitry on the VDD\_IO domain is approximately 7.0 mA. Note that this 7 mA value is contributed by each processor in the system when calculating the overall current budget on the VDD\_IO domain.

IDD\_IO\_EP\_STATIC = 7.0 mA

Equation 13. External Port Static Current Consumption

## Total Estimated External Port Current ( IDD\_IO\_EP )

The  total  External  Port  current  consumed  by each processor  on  the  cluster  bus  on  the VDD\_IO domain is calculated as follows:

<!-- formula-not-decoded -->

Where: N = the total number of ADSP-TS201S processors in the cluster

Equation 13. Total Estimated External Port Current per Processor

For  the  example  system,  the  value  of IDD\_IO\_EP for each processor can be estimated as shown in the following example:

<!-- formula-not-decoded -->

Example 10. Total Estimated External Port Current Calculation per Processor

## Link Port Current Estimation

The Link Port current ( IDD\_IO\_LP ) consumption on VDD\_IO domain  is  comprised  of  three  different components:  the  external  dynamic  current,  the internal  static  current,  and  the  internal  dynamic current.

The external  dynamic  current  for  a  transmitting Link Port is negligible and can be ignored for the current consumption estimations. (This statement also holds true for a receiving Link Port.)

The output pins of the Link Ports are driven by current-mode drivers; thus the logic value of the differential  output  pins  is  determined  by  the direction of the current, not by the voltage value on the output pin. Therefore, there is no ' C x V x F' dependency on the external dynamic current of the Link Ports. Also, external capacitive loading on the LVDS drivers has no effect on the current consumed by the Link Ports.

A portion of the internal static current is due to the  active  circuitry  of  the  Link  Port  and  its related  logic;  this  component  is  independent  of the  data  width  of  the  Link  Port  (1-bit  or  4-bit mode).

<!-- image -->

a

Figure 3. LVDS Current Loop Through Terminating Resistor

<!-- image -->

The remainder of the internal static current of the Link Port is determined by the termination scheme on the differential pin pairs. Because the LVDS  Link  Ports  utilize  current-mode  drivers, there is a contribution to the internal static current due to the current loop that connects the 'P'  and  'N'  differential-mode  drivers  via  the 100 Ω terminating  resistor  across  the  'P'  and 'N' pins of the LVDS receiver. Figure 3 shows a graphical depiction of this current loop.

<!-- image -->

L

The  Link  Ports  on  revision  2.0  silicon have a 100 Ω terminating resistor incorporated  on-chip  across  the  Link Port  receive  LVDS  P/N  clock  and  data pin pairs. Therefore, the external 100 Ω terminating resistor (as shown in Figure 3)  may  not  be  required  on  the PCB, depending on the frequency of the Link Port receiver. For more information on this topic, please refer to ADSP-TS20xS TigerSHARC System Design Guidelines (EE-179) .

The  internal  dynamic  current  depends  on  the switching frequency of the output driver circuits and the capacitance of the related internal circuits.  (Keep  in  mind  that  the  majority  of  the dynamic switching is due to the differential data and  clock  pairs  of  the  Link  Port;  although  the single-ended block completion output and acknowledge signals are active during Link Port activity, their contributions to the overall switching can be ignored.)

Table 4  shows  the  total  current  value  per  Link Port  for  different  frequencies,  data  widths,  data activity  levels,  and  termination  schemes.  (The unused  LVDS  data  pin-pairs  for  1-bit  mode  in this table were left unconnected, as described in the  following  paragraphs.)  The  values  shown were taken at TCASE = 85°C and VDD\_IO = 2.5 V.

Table 4. Link Port Current Consumption per Link Port

|  | 1-bit | 1-bit | 4-bit | 4-bit |
| - | - | - | - | - |
| freq (MHz) | typ (mA) | max (mA) | typ (mA) | max (mA) |
| no connect | 13.25 | 13.25 | 13.25 | 13.25 |
| 0 | 20.50 | 20.50 | 31.00 | 31.00 |
| 125 | 33.25 | 35.00 | 34.25 | 36.00 |
| 150 | 33.75 | 36.25 | 35.00 | 37.00 |
| 250 | 36.25 | 40.00 | 37.25 | 41.00 |
| 300 | 37.25 | 42.25 | 38.75 | 43.00 |
| 333 | 37.75 | 43.50 | 39.25 | 44.25 |
| 400 | 39.55 | 46.50 | 41.25 | 46.75 |
| 500 | 41.75 | 50.50 | 43.75 | 50.50 |

The  first  column  lists  the  different  Link  Port operating  frequencies.  The  ' no  connect '  entry refers  to  a  transmitting  Link  Port  that  is  not connected  to  an  LVDS  receiver.  In  this  case, there  is  no  current  loop  present  to  contribute  to the  internal  static  current  because  there  is  an open circuit on the differential pair. The ' 0 MHz '  entry  refers  to  a  Link  Port  that is connected  to  an  LVDS  receiver,  but  it  is  not active or enabled. The  other entries in this column refer to the respective frequencies of the active  Link  Port.  The  ' typ '  and  ' max '  columns refer  to  the  switching  activity  on  the  LVDS outputs. The ' typ ' label refers to 50% of the data pins  switching  per  link  clock  edge;  the  ' max ' label  refers  to  100%  of  the  data  pins  switching per  link  clock  edge.  (Note  that  the  Link  Ports drive  and  receive  data  on  each  edge  of  the  link clock.)

<!-- image -->

a

## Link Port 1-Bit Mode Termination Schemes

For  1-bit  operating  mode,  Analog  Devices,  Inc. recommends the following termination scheme to ensure the minimal amount of current consumed by  each  transmitting  Link  Port.  Terminate  the active LVDS  data  pin  pair with the 100 Ω resistor across the P/N receive pin pair, but leave the  remaining  three  unused  transmitting  LVDS data pin pairs unconnected. This will result in the lowest-possible current consumption by the Link Port, and will also save board space and reduce the number of components in the bill of materials (BOM)  for  the  system  board,  since  no  signals need to be brought out from the processor package.

Assume that a processor in the example system has  two  active  Link  Ports  (both  receive  and transmit  channels  active  per  Link  Port),  one  in 1-bit mode and the other in 4-bit mode running at 250 MHz, with both switching at a 'typical' data rate.  (Note  that  the  external  dynamic  power consumed by the Link Port is due to the transmitting link only.)  Also assume that one of the remaining two inactive Link Ports is connected to an LVDS receiver, and the other is left unconnected.

Link Port 0: unconnected

```
Link Port 1: connected/1-bit mode/0 MHz Link Port 2: 1-bit mode/250 MHz/typical switching Link Port 3: 4-bit mode/250 MHz/typical switching
```

Example 11. Link Port Configuration

The  total  current  consumed  by  the  Link  Ports ( IDD\_IO\_LP ) for this example system can be calculated as shown in Example 12:

<!-- formula-not-decoded -->

Example 12. Total Link Port Current Estimation

## Total Estimated I/O Current ( IDD\_IO )

The total current IDD\_IO consumed on the VDD\_IO domain can be calculated by the sum of the total estimated External Port and Link Port current:

<!-- formula-not-decoded -->

Equation 15. Total Estimated I/O Current

Therefore,  for  the  example  system  with  two active  Link  Ports  per  processor,  and  the  above mentioned activity  on  the  Cluster  Bus,  for  each processor in the system, IDD\_IO can be calculated as follows:

<!-- formula-not-decoded -->

Example 13. Total Estimated I/O Current

## Total Estimated I/O Power ( PDD\_IO )

The total power ( PDD\_IO) consumed on the VDD\_IO domain for each processor can be calculated by multiplying the total estimated I/O current IDD\_IO by VDD\_IO :

<!-- formula-not-decoded -->

Equation 16. Total Estimated I/O Power

Therefore, for the example system PDD\_IO can be calculated for each processor, as follows:

<!-- formula-not-decoded -->

Example 14. Total Estimated I/O Power

## Power Supply Design

The previous three sections have shown how to estimate the average current consumption values on the VDD , VDD\_DRAM , and VDD\_IO voltage domains for a given system. This section

<!-- image -->

a

describes  the  parameters  used  when  designing the power supply for the TigerSHARC system.

The  power  supply  must  be  capable  of  handling worst-case  sustainable  power  consumption  for extended periods of time for each of the processor's three voltage domains.

Use  the  600  MHz  or  500  MHz  'Maximum Baseline Static Current' curves (for the appropriate  core  processor  operating  frequency in  your  system)  and  the  'Baseline  Dynamic Current'  curves  to  calculate  the  maximum IDD current consumption that the power supply system  design  must  be  able  to  provide  for  the processor  core.  Additionally,  use  guard-banded values for the external I/O current and worst-case internal DRAM current requirements ( IDD\_IO , and IDD\_DRAM ,  respectively), as well as the maximum specified voltages for VDD , VDD\_IO , and VDD\_DRAM .

Using these values ensures that the power supply design will provide maximum sustainable power at its highest efficiency (typically around 90-95%),  to  all  of  the  voltage  domains  during sustained periods of maximum activity.

The 'Maximum Baseline Static Current' curves show  the  maximum  static  current  consumed  by an  individual  ADSP-TS201S device for a given processor  speed-grade  (500MHz  or  600MHz). These two specific curves differ from the 'Typical  Static  Baseline  Current'  graph,  which represents  the  statistical  average  value  for  all ADSP-TS201S processors, and is independent of the specific processor speed-grades.

For  the VDD voltage  domain,  the  power  supply design must be capable of supplying the maximum sustainable power consumption under the worst-case operating conditions. The 'Maximum Baseline Static' and 'Baseline Dynamic'  characteristic  curves  can  be  used  to find the  worst-case  current  for IDD. For  our example, assume the following worst-case system conditions apply:

- VDD = maximum system value (1.05 V + 5%)
- f = 500 MHz (core clock frequency)
- TCASE = maximum system value (55°C)

Multiply this value by the highest activity factor that is used in the system to achieve the value for the  worst-case  sustainable  current  draw  on  the core supply of the processor on the VDD domain.

Assume the above parameters for the  following example calculation:

## Step 1:

```
I DD_DYN = IDD_BASELINE  x IDD_COMP_HIGH Activity Factor = 2.30 A x 1.00 = 2.30 A
```

## Step 2:

<!-- formula-not-decoded -->

## Step 3:

```
PDD (max)  = VDD x (IDD + IDD_A(max)) = 1.10 V x ( 3.04 A + 0.05 A) = 3.40 W
```

Example 15. VDD Power Supply

Therefore, from this example, the power supply must be capable of providing 3.40 W on the VDD supply under sustained periods of activity at high efficiency for each processor in the system.

For the VDD\_IO voltage domain, the power supply design  for  this  example  must  be  capable  of supplying  a  guard-banded  conservative  power consumption estimate  for  I/O  activity  ( VDD\_IO = 2.63 V).  This  ensures  sufficient  overhead  in  the

<!-- image -->

a

power supply design during sustained periods of high activity on the I/O domain.

<!-- formula-not-decoded -->

Equation 17. VDD\_IO Power Supply Example

For  the VDD\_DRAM voltage  domain,  the  power supply  design  must  be  capable  of  handling  an estimated  maximum  value  of  600 mW  for  this domain ( PDD\_DRAM ) for sustained periods of activity.

<!-- formula-not-decoded -->

Example 16. VDD\_IO Power Supply

## Thermal Relief Design

The overall system power estimation can also be used to estimate a thermal relief budget. Equation   gives  a  value  for  the  total  maximum estimated  thermal  power  for  a  single  ADSPTS201S device in a given system.

Using maximum  values in this equation is recommended for a thermal relief design that will allows  the  system  to  operate  within  specified thermal parameters under all operating conditions,  since  using  these  maximum  values provides  sufficient  headroom  (i.e.,  guard-band) in the thermal relief system design.

PTOTAL = PDD  (max) + PDD\_IO ( max ) + PDD\_DRAM (max)

Equation 18. Total Estimated Thermal Power

## Appendix A

Appendix  A  contains  three  different  baseline  static  graphs;  typical  baseline  static  current,  maximum baseline static current for 600 MHz devices (-060), and maximum baseline static current for 500 MHz devices (-050). Each of these three specific graphs represent the differences in the overall static current due to process variation, which therefore yields different values for IDD\_STATIC .  Note that the total static current is a function of voltage and temperature, and is also process dependent.

Typical Baseline Static Current

<!-- image -->

The 'Typical Baseline Static  IDD  Current'  graph  also  appears  in  Figure 2  on  page  5  of  this  document. Consider the curves in this graph when calculating the average static power consumed by each processor in  a  system.  This  data  represents  the  statistical  average IDD\_STATIC static  current  for  the  ADSP-TS201S processor.

<!-- image -->

a

## Maximum Baseline Static Current (600 MHz)

<!-- image -->

The curves in the 'Maximum Baseline Static IDD Current 600 MHz (-060)' graph are used to calculate the maximum static  current  and  power  consumed  by  each  processor  in  a  system.  These  curves  represent worst-case data for each given voltage, specifically for the 600 MHz (-060) speed-grade only. (For 500 MHz (-050) speed-grade devices, refer to the 'Maximum Baseline Static IDD Current (500 MHz)' graph on  the  following  page.)  These  curves  should  be  used  when  estimating  the maximum static  current  and power consumption for each 600 MHz processor in a system, when specifying a power supply or thermal relief design.

Note  that  the  value  for  the  maximum  static  current  for  500  MHz  devices  is  greater  at  higher  case temperatures than for 600 MHz devices at the same given temperature. The reason for this is because of the  fact  that  the  600  MHz  devices  have  a  lower  temperature  rating  (85°C  vs.  105°C).  Thus,  since  the dynamic power of the 600 MHz devices is higher than for the 500 MHz devices (due to their higher VDD voltage and switching frequency), therefore the static power must be lower for the 600 MHz at the same given temperature as a 500 MHz device.

<!-- image -->

a

## Maximum Baseline Static Current (500 MHz)

<!-- image -->

The curves in the 'Maximum Baseline Static IDD Current 500 MHz (-050)' graph are used to calculate the maximum static  current  and  power  consumed  by  each  processor  in  a  system.  These  curves  represent worst-case  data  for  each  given  voltage,  specifically  for  the  500  MHz  (-050)  speed-grade  only.  These curves should be used when estimating the maximum static current and power consumption for each 500 MHz processor in a system, when specifying a power supply or thermal relief design.

Note  that  the  value  for  the  maximum  static  current  for  500  MHz  devices  is  greater  at  higher  case temperatures than for 600 MHz devices at the same given temperature. The reason for this is because of the  fact  that  the  600  MHz  devices  have  a  lower  temperature  rating  (85°C  vs.  105°C).  Thus,  since  the dynamic power of the 600 MHz devices is higher than for the 500 MHz devices (due to their higher VDD voltage and switching frequency), therefore the static power must be lower for the 600 MHz at the same given temperature as a 500 MHz device.

<!-- image -->

a

## Appendix B

Appendix B contains the Maximum Baseline Dynamic Current graph, which represents values for IDD\_DYN . This graph appears in Figure 1 on page 3 of this document. The information in this graph pertains to all date codes and revisions of ADSP-TS201S processors.

<!-- image -->

<!-- image -->

a

## Appendix C

Appendix C contains a screenshot of the 'ADSP-TS20x Power Calculator'. This Excel spreadsheet can be used in conjunction with the information contained within EE-170, and can be used to quickly modify the operating parameters of the ADSP-TS20x processor in a system.

Figure 4. ADSP-TS20x Power Calculator

<!-- image -->

Figure 4  is  a  screenshot  of  the  actual  calculator  spreadsheet.  This  spreadsheet  is  broken  up  into  three separate categories. The user data inputs are the 'white' cells, where the appropriate data values can be entered as text. An example of a user data input cell is the 'Case Temperature' cell or one of the core vector  percentage  of  execution  input  cells  (cells  D12  through  D20).  Warnings  are  issued  whenever  an invalid value is entered in any one of the user data input cells.

User selections are pull-down menus in the 'blue' cells. Here a list of possible input values that can be chosen  when  the  appropriate  cell  in  the  spreadsheet  is  selected  (no  text  should  be  entered  in  the  blue cells). An example of a user selection cell is the cluster bus frequency (cell D24). Only the user data input cells and the user selection cells can be selected by the cursor.

All of the output values are displayed in the 'yellow' cells. An example of an output value is the Link Port  power  value,  shown  in  cell  I7.  The  output  value  cells  cannot  be  selected  by  the  cursor.  Lastly, comments for each cell  are  included.  Comments  are  shown  by  placing  the  cursor  over  the  'red'  carat symbol in the appropriate cells in column B of the spreadsheet.

<!-- image -->

a

## Document History

| Revision | Description |
| - | - |
| Rev 2 - October 16, 2006 by Greg F. | Table 2 data and Appendix A graphs updated to reflect changes for silicon revision 2.0. Added Appendix C. |
| Rev 1 - January 03, 2005 by Greg F. | Initial Public Release |

<!-- image -->

a