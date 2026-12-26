<!-- lastmod 2021-04-07 -->
## DESCRIPTION

Demonstration circuit 562A-A is an isolated synchronous  forward  converter  featuring  the  LT1725  and LTC1693.  The  design  provides  an  isolated  3.3V  at 30A from 48V (36V to 72V) input. Isolation voltage is 1500VDC. The circuit features low input capacitance, feedback without an opto-isolator, input undervoltage lockout  and  short  circuit  cycling  protection  to  minimize thermal stress.

## LT1725 and LTC1693

Design files for this circuit board are available. Call the LTC factory.

Table 1. Performance Summary (T A  = 25°C) V IN  =48V, full load, unless otherwise specified.

| PARAMETER | CONDITION | VALUE |
| - | - | - |
| Minimum Input Voltage |  | 36V |
| Maximum Input Voltage |  | 72V |
| Output Voltage (V OUT) | V IN = 36V to 72V, I OUT = 0A to 30A | 3.3V±3.5% |
| Maximum Input Current | V IN = 36V, I OUT = 30A | 3.10A |
| Inrush Transient | V IN = 72V | 0.5 A 2 s |
| Maximum Output Current |  | 30A |
| Nominal Switching Frequency |  | 200kHz |
| Output Short Circuit Period | Cycling, Auto-restart | 300ms |
| Dynamic Response | Peak Deviation Load Step 50% to 100% Settling Time (to within 10mV of set point) | 200mV 200µs |
| Efficiency | V IN = 48V, I OUT = 30A | 90% Typical |
| Output Ripple | V IN = 48V, I OUT = 30A (20MHz BW) | 60mV P-P |
| Isolation Voltage |  | 1500 |
| Isolation Resistance |  | 10 |
| Isolation Capacitance |  | 2200 pF |

## OPERATING PRINCIPLES

## CIRCUIT OVERVIEW

This single transistor forward converter operates at a nominal switching frequency of 200 kHz. Pulse width modulation  control  is  done  by  U1,  the  LT1725  controller. Galvanic isolation is met with transformer T1, T2  and  L1.  C7  is  used  as  a  local  bypass  to  reduce common mode currents.

<!-- image -->

The primary side power path is comprised of T1, C6, C24, C25 and Q1 the primary switch. Power is transferred during the on time of Q1. MOSFETs Q3, 4, 5, 6, 13 and 14 are the secondary synchronous rectifiers.

L1, C1 and C2 form the secondary output filter.  L2, C6, C24 and C25 form the primary input filter. C5 bypasses the input terminals. For large values of input inductance,  an  external  22uF  aluminum  electrolytic capacitor will damp the input filter and provide adequate  stability.  This  will  however,  increase  inrush transient  current  from  0.5A 2 s  to  about  3.5  A 2 s.  See Linear  Technology  Application  Note  AN19  for  a  discussion on input filter stability analysis.

An auxiliary winding on L1 performs two functions; it provides  output  feedback  information  and  supplies bias  voltage  to  the  LT1725.  U2,  the  LTC1693,  synchronizes with the LT1725 via T2, a small pulse transformer, to provide gate drive to secondary switching MOSFETs.

During an output short circuit, the primary bias supply collapses. This results in the converter harmlessly cycling  on  and  off,  reducing  power  dissipation  to  a minimum.  The  cycling  rate  is  nominally  3.3Hz  with 48V input. When the short is removed, the converter returns to normal operation.

DC562A-A  relies  on  the  pcb  area  (2.5"x3")  and  200 linear  feet  per  minute  of  airflow  to  provide  full  load operation to 50°C ambient without the use of a heat sink.  The  area  might  be  reduced  further  (depending on  airflow  and  ambient  temperature)  when  used  as part  of  a  larger  pcb.  The  maximum  output  power  is primarily limited by component temperature rise. For example, for continued reliability, temperature should be kept below 105 ° C and the magnetics temperature rise should be limited to 50 ° C. Assuming 50 ° C ambient, this corresponds to 55 ° C surface mount component temperature rise. Figures 6 through 16 detail the temperature  rise  for  the  hottest  components  in  the design  with  and  without  airflow.  Based  on  these measurements  and  assuming  a  50 ° C  ambient,  it  is recommended that the output load current be limited to  20A  without  airflow  and  30A  with  200  linear  feet per minute of airflow.

When  input  voltage  is  applied,  R8  provides  trickle charge current to C10, resulting in a turn on delay of approximately 1000ms at 36Vin.

<!-- image -->

Figure 5 shows efficiency. Figures 6 through 16 show hot spot temperature rise.

## FORWARD CONVERTER DESIGN EQUATIONS

The  single-transistor  forward  converter  is  a  good choice for 48V telecom applications. This topology is used  quite  extensively  in  many  modular  designs. Unlike  the  flyback,  energy  is  not  intentionally  stored in  the  power  transformer.  This  allows  for  a  much smaller transformer design.

The  forward  converter  has  pulsating  current  in  the input capacitor and continuous current in the output capacitor.  Worst case ripple current for the input capacitor  occurs  at  60 % duty  cycle.  Four  0.82 µ F  ceramic capacitors (C5, C6, C24 and C25) are used for the  input  filter.  The  basic  single-transistor  synchronous forward converter diagram is shown in Figure 3. The  idealized  equations  for  duty  cycle  relationships are shown below.

Basic Duty Cycle Equation:

<!-- formula-not-decoded -->

Input Capacitor RMS Current:

<!-- formula-not-decoded -->

Output Capacitor RMS Current :

<!-- formula-not-decoded -->

Inductor Ripple Current:

<!-- formula-not-decoded -->

Primary RMS Current :

<!-- formula-not-decoded -->

Secondary RMS Current:

<!-- formula-not-decoded -->

## SAFETY AND ISOLATION

The  demo  board  is  designed  to  meet  the  requirements of UL 60950, 3 rd edition for basic insulation in secondary  circuits.  The  input  is  considered  to  be  a TNV-2  circuit,  and  the  output  is  SELV.  The  bridging capacitor  C7  has  an  agency  file  number.  A  5A  fast blow type fuse must be placed in series with the ungrounded  (hot)  input  line.  The  transformer  is  designed to meet the basic insulation requirement with an isolation voltage of 1500VDC. The core is considered part of the secondary circuit.

## CONDUCTED EMI

Tests  for  conducted  emissions  were  performed  for the  demo  board.  An  external  PI  filter  using  a  68 µ F aluminum  electrolytic  capacitor,  37 µ H  inductor  and

## QUICK START PROCEDURE

Demonstration  circuit  562A-A  is  easy  to  set  up  to evaluate the performance of the LT1725 and LTC1693. Refer to Figure 1  for  proper  measurement equipment setup and follow the procedure below:

NOTE: When  measuring  the  input  or  output  voltage ripple, care must be taken to avoid a long ground lead on the oscilloscope probe. Measure the input or output  voltage  ripple  by  touching  the  probe  tip  directly across  the  Vin  or  Vout  and  GND  terminals.  See Figure 2 for proper scope probe technique.

1. For normal operation, a minimum of 36V must be applied at the input. Input voltages lower than 36V

<!-- image -->

10 µ F film capacitor is required for the CISPR 22 class B  limit.  No  tests  for  radiated  RFI  were  performed. Proper grounding and layout technique must be observed  to  minimize  radiation.  See  Figure  4  for  EMI test setup. For EMI graphs see Figures 17 and 18.

## RELIABILITY

Reliability  prediction  for  the  circuit  has  been  calculated using the Telcordia (formerly Bellcore) SR-332. The  black  box  technique  was  used.  The  calculation was  made  assuming  a  grounded,  fixed,  controlled environment  and  quality  level  II.  A  50%  electrical stress  at  40 ° C  yields  an  MTBF  (mean  time  between failures) of 1.5 million hours.

will keep the converter from turning on due to the undervoltage lockout feature in the LT1725.

2. Connect a 36-72V power supply, a 22uF 100V capacitor  and  meters  to  the  Vin  pins,  as  shown  in Figure 1. Observe proper polarity.
3. Connect a 0-30A load and meters to the Vout pins, as shown in Figure 1.
4. After  all  connections  are  made,  turn  on  the  input power  and  verify  the  output  voltage,  regulation, ripple voltage, efficiency and other parameters.

NOTE: If there is no output, temporarily disconnect the load to make sure that the load is not set too high.

<!-- image -->

Figure 1. Proper Measurement Equipment Setup

<!-- image -->

Figure 2. Measuring Input or Output Ripple

<!-- image -->

<!-- image -->

Figure 3. Basic single transistor synchronous forward converter

<!-- image -->

Figure 4. EMI Setup

<!-- image -->

<!-- image -->

Figure 5. Typical Efficiency

<!-- image -->

Figure 6. T1 and L1 Core and Q1, Q4, and Q6 Case Temperature Rise at 36Vin, No Airflow

<!-- image -->

<!-- image -->

Figure 7. T1 and L1 Core and Q1, Q4, and Q6 Case Temperature Rise at 48Vin, No Airflow

<!-- image -->

Figure 8. T1 and L1 Core and Q1, Q4, and Q6 Case Temperature Rise at 72Vin, No Airflow

<!-- image -->

<!-- image -->

Figure 9. T1 and L1 Core and Q1, Q4, and Q6 Case Temperature Rise at 36Vin with 200LFM of Airflow

<!-- image -->

Figure 10. T1 and L1 Core and Q1, Q4, and Q6 Case Temperature Rise at 48Vin with 200LFM of Airflow

<!-- image -->

<!-- image -->

Figure 11. T1 and L1 Core and Q1, Q4, and Q6 Case Temperature Rise at 72Vin with 200LFM of Airflow

<!-- image -->

Figure 12. Q6 Case (Hottest component on board) Temperature Rise at 48Vin with 200LFM, 300LFM and 400LFM of Airflow

<!-- image -->

<!-- image -->

Figure 13. T1 Core Temperature Rise at 48Vin with 200LFM, 300LFM and 400LFM of Airflow

<!-- image -->

Figure 14. L1 Core Temperature Rise at 48Vin with 200LFM, 300LFM and 400LFM of Airflow

<!-- image -->

<!-- image -->

Figure 15. Q1 Case Temperature Rise at 48Vin with 200LFM, 300LFM and 400LFM of Airflow

<!-- image -->

Figure 16. Q4 Case Temperature Rise at 48Vin with 200LFM, 300LFM and 400LFM of Airflow

<!-- image -->

<!-- image -->

Figure 17. Conducted Emissions at V IN  = 48V, 30A load, without input PI Filter

<!-- image -->

Figure 18. Conducted Emissions at V IN  = 48V with External PI Filter, 30A load, with input PI Filter

<!-- image -->

## QUICK START GUIDE FOR DEMONSTRATION CIRCUIT 562A-A

36-72VIN TO 3.3V@30A, ISOLATED SINGLE TRANSISTOR FORWARD CONVERTER

<!-- image -->

<!-- image -->