<!-- lastmod 2018-03-19 -->
<!-- image -->

## FEATURES

- Allows Safe Board Insertion and Removal from a Live -48V Backplane
- Floating Topology Permits Very High Voltage Operation
- Adjustable Analog Current Limit with Breaker Timer
- Fast Response Time Limits Peak Fault Current
- Adjustable Undervoltage/Overvoltage Protection with ± 1% Threshold Accuracy
- Three Sequenced Power Good Outputs
- Adjustable Soft-Start Current Limit
- Adjustable Timer with Drain Voltage Accelerated Response
- Latchoff After Fault
- Available in 20-Pin SSOP and 20-Pin (4mm × 4mm) QFN Packages

## APPLICATIO  S U

- -48V Distributed Power Systems
- Negative Power Supply Control
- Central Office Switching
- High Availability Servers
- Disk Arrays

## TYPICAL APPLICATIO U

## -48V/2.5A Hot Swap Controller

<!-- image -->

<!-- image -->

## -48V Hot Swap Controller with Sequencer

## DESCRIPTIO U

The LTC ® 4253A-ADJ negative voltage Hot Swap TM controller allows a board to be safely inserted and removed from a live  backplane. Output current is controlled by three stages of current-limiting: a timed circuit breaker, active current limiting and a fast feedforward path that limits peak current under worst-case catastrophic fault conditions. The LTC4253A-ADJ latches off after a circuit fault.

Undervoltage and overvoltage detectors with adjustable thresholds and hystereses disconnect the load whenever the input supply exceeds the desired operating range. The LTC4253A-ADJ's supply input is shunt-regulated, allowing safe operation with very high supply voltages. A multifunction timer delays initial start-up and controls the circuit breaker's response time. The circuit breaker's response time  can  be  accelerated  by  sensing  excessive  MOSFET  drain voltage. An adjustable soft-start circuit controls MOSFET inrush current at start-up.

Three power good outputs can be sequenced to enable external power modules at start-up or disable them if the circuit breaker trips. The LTC4253A-ADJ is available in 20-pin SSOP and 20-pin (4mm × 4mm) QFN packages.

- , LTC and LT are registered trademarks of Linear Technology Corporation. Hot Swap is a trademark of Linear Technology Corporation. All other trademarks are the property of their respective owners. Patent pending.

<!-- image -->

4253a-adjf

## ABSOLUTE AXI U RATI GS W W W U (Note 1) All voltages referred to V EE

Current into V IN  (100 µ s Pulse) ........................... 100mA

Current into DRAIN (100 µ s Pulse)........................ 20mA

VIN , DRAIN Minimum Voltage............................... -0.3V

Input/Output (Except SENSE

and DRAIN) Voltage...................................- 0.3V to 16V

SENSE Voltage ..........................................- 0.6V to 16V

Current Out of SENSE (20 µ s Pulse) .................. - 200mA

Maximum Junction Temperature .......................... 125

° C

Operating Temperature Range

LTC4253A-ADJC ..................................... 0 ° C to 70 ° C

LTC4253A-ADJI.................................. - 40 ° C to 85 ° C

Storage Temperature Range

SSOP................................................ -65 ° C to 150 ° C

QFN .................................................. -65 ° C to 125 ° C

Lead Temperature (Soldering, 10 sec)

SSOP................................................................ 300

° C

## PACKAGE/ORDER I FOR ATIO U U W

<!-- image -->

Order Options Tape and Reel: Add #TR, Lead Free: Add #PBF, Lead Free Tape and Reel: Add #TRPBF, Lead Free Part Marking: http://www.linear.com/leadfree/

Consult LTC Marketing for parts specified with wider operating temperature ranges.  *The temperature grade is identified by a label on the shipping container.

## ELECTRICAL CHARACTERISTICS

The ● denotes the specifications which apply over the full operating

<!-- image -->

<!-- image -->

<!-- image -->

temperature range, otherwise specifications are at T A  = 25 ° C. (Note 2)

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| V Z | V IN - V EE Zener Voltage | I IN = 2mA | ● | 11.5 | 13 | 14.5 | V |
| R Z | V IN - V EE Zener Dynamic Impedance | I IN = (2mA to 30mA) |  |  | 5 |  | Ω |
| I IN | V IN Supply Current | UV = UVL = OV = OVL = 4V, V IN = (V Z - 0.3V) | ● |  | 1.1 | 2 | mA |
| V LKO | V IN Undervoltage Lockout | Coming Out of UVLO (Rising V IN ) | ● |  | 9 | 10 | V |
| V LKH | V IN Undervoltage Lockout Hysteresis |  | ● | 0.25 | 0.5 | 0.75 | V |
| V IH | TTL Input High Voltage |  | ● | 2 |  |  | V |
| V IL | TTL Input Low Voltage |  | ● |  |  | 0.8 | V |
| V HYST | TTL Input Buffer Hysteresis |  |  |  | 600 |  | mV |
| I RESET | RESET Input Current | V EE ≤ V RESET ≤ V IN | ● |  | ± 0.1 | ± 10 | µ A |
| I EN | EN2, EN3 Input Current | V EN = 4V (Sinking) V EN = 0V | ● ● | 60 | 120 ± 0.1 | 180 ± 10 | µ A µ A |

4253a-adjf

<!-- image -->

## ELECTRICAL CHARACTERISTICS

## The ● denotes the specifications which apply over the full operating

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

temperature range, otherwise specifications are at T A  = 25 ° C. (Note 2)

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| I SEL | SEL Input Current | V SEL = 0V (Sourcing) V SEL = V IN | ● ● | 10 | 20 ± 0.1 | 40 ± 10 | µ A µ A |
| V CB | Circuit Breaker Current Limit Voltage | V CB = (V SENSE - V EE ) | ● | 45 | 50 | 55 | mV |
| V ACL V CB | Analog Current Limit Voltage x% Circuit Breaker Current Limit Voltage | V ACL = (V SENSE - V EE ), SS = Open or 1.4V | ● | 105 | 120 | 138 | % |
| V FCL | Fast Current Limit Voltage | V FCL = (V SENSE - V EE ) | ● | 150 | 200 | 300 | mV |
| V SS | SS Voltage | After End of SS Timing Cycle | ● | 1.25 | 1.4 | 1.55 | V |
| I SS | SS Pin Current | UV = UVL = OV = OVL = 4V, V SENSE = V EE, V SS = 0V (Sourcing) | ● | 16 | 28 | 40 | µ A |
| I SS | UV = UVL = V | OV = OVL = 0V, SENSE = V EE, V SS = 1V (Sinking) |  |  | 28 |  | mA |
| R SS | SS Output Impedance |  |  |  | 50 |  | k Ω |
| V OS | Analog Current Limit Offset Voltage |  |  |  | 10 |  | mV |
| V ACL + V OS V SS | Ratio (V ACL + V OS ) to SS Voltage |  |  |  | 0.05 |  | V/V |
| I GATE | GATE Pin Output Current | UV = UVL = OV = OVL = 4V, V SENSE = V EE , V GATE = 0V (Sourcing) | ● | 30 | 50 | 70 | µ A |
| I GATE |  | UV = UVL = OV = OVL = 4V, V SENSE - V EE = 0.15V, V GATE = 3V (Sinking) |  |  | 17 |  | mA |
| I GATE |  | UV = UVL = OV = OVL = 4V, V SENSE - V EE = 0.3V, V GATE = 1V (Sinking) |  |  | 190 |  | mA |
| V GATE | External MOSFET Gate Drive | V GATE - V EE, I IN = 2mA | ● | 10 | 12 | V Z | V |
| V GATEL | Gate Low Threshold | (Before Gate Ramp Up) |  |  | 0.5 |  | V |
| V GATEH | Gate High Threshold | V GATEH = V IN - V GATE , For PWRGD1, PWRGD2, PWRGD3 Status |  |  | 2.8 |  | V |
| V UVHI | UV Pin Threshold | UV Low to High | ● | 3.05 | 3.08 | 3.11 | V |
| V UVLO | UVL Pin Threshold | UVL High to Low | ● | 3.05 | 3.08 | 3.11 | V |
| V OVHI | OV Pin Threshold | OV Low to High | ● | 5.04 | 5.09 | 5.14 | V |
| V OVLO | OVL Pin Threshold | OVL High to Low | ● | 5.025 | 5.08 | 5.135 | V |
| I SENSE | SENSE Pin Input Current | UV = UVL = OV = OVL = 4V, V SENSE = 50mV (Sourcing) | ● |  | 15 | 30 | µ A |
| I INP | UV, UVL, OV, OVL Pin Input Current | UV = UVL = OV = OVL = 4V | ● |  | ± 0.1 | ± 1 | µ A |
| V TMRH | TIMER Pin Voltage High Threshold |  | ● | 3.5 | 4 | 4.5 | V |
| V TMRL | TIMER Pin Voltage Low Threshold |  | ● | 0.8 | 1 | 1.2 | V |
| I TMR | TIMER Pin Current | Timer On (Initial Cycle/Latchoff, Sourcing), V TMR = 2V | ● | 3 | 5 | 7 | µ A |
| I TMR | Timer | Off (Initial Cycle, Sinking), V TMR = 2V |  |  | 28 |  | mA |
| I TMR | I | Timer On (Circuit Breaker, Sourcing, DRN = 0 µ A), V TMR = 2V | ● | 120 | 200 | 280 | µ A |
| I TMR |  | Timer On (Circuit Breaker, Sourcing, I DRN = 50 µ A), V TMR = 2V |  |  | 600 |  | µ A |
| I TMR |  | Timer Off (Circuit Breaker, Sinking), V TMR = 2V | ● | 3 | 5 | 7 | µ A |
| ∆ I TMRACC ∆ I DRN | (I TMR at I DRN = 50 µ A - I TMR at I DRN = 0 µ A) 50 µ A | Timer On (Circuit Breaker with I DRN = 50 µ A) | ● | 7 | 8 | 9 | µ A/ µ A |
| V SQTMRH | SQTIMER Pin Voltage High Threshold |  | ● | 3.5 | 4 | 4.5 | V |
| V SQTMRL | SQTIMER Pin Voltage Low Threshold |  |  |  | 0.33 |  | 4253a-adjf V |

<!-- image -->

ELECTRICAL CHARACTERISTICS The ● denotes the specifications which apply over the full operating temperature range, otherwise specifications are at T A  = 25 ° C. (Note 2)

Note 1: Absolute Maximum Ratings are those values beyond which the life of a device may be impaired.

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| I SQTMR | SQTIMER Pin Current | SQTIMER On (Power Good Sequence, Sourcing), V SQTMR = 2V | ● | 3 | 5 | 7 | µ A |
|  |  | SQTIMER On (Power Good Sequence, Sinking), V SQTMR = 2V |  |  | 28 |  | mA |
| V DRNL | DRAIN Pin Voltage Low Threshold | For PWRGD1, PWRGD2, PWRGD3 Status | ● | 2 | 2.39 | 3 | V |
| I DRNL | DRAIN Leakage Current | V DRAIN = 4V |  | ± | 0.1 | ± 1 | µ A |
| V DRNCL | DRAIN Pin Clamp Voltage | I DRN = 50 µ A | ● | 5 | 6 | 7.5 | V |
| V PGL | PWRGD1, PWRGD2, PWRGD3 Signals Output Low Voltage | I PG = 1.6mA I PG = 5mA | ● ● |  | 0.25 | 0.4 1.2 | V V |
| I PGH | PWRGD1, PWRGD2, PWRGD3 Output High Current | V PG = 0V (Sourcing) | ● | 30 | 50 | 70 | µ A |
| t SQ | SQ Timer Default Ramp Period | SQTIMER Pin Floating, V SQTMR Ramps from 0.5V to 3.5V |  |  | 250 |  | µ s |
| t SS | SS Default Ramp Period | SS Pin Floating, V SS Ramps from 0.2V to 1.25V |  |  | 140 |  | µ s |
| t PLLUG | UV Low to GATE Low |  | ● | 1 | 5 |  | µ s |
| t PHLOG | OV High to GATE Low |  | ● | 1 |  | 5 | µ s |

Note 2: All currents into device pins are positive; all currents out of device pins are negative. All voltages are referenced to V EE  unless otherwise specified.

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

<!-- image -->

<!-- image -->

4253a-adjf

<!-- image -->

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

4253A G04

Fast Current Limit Voltage V FCL vs Temperature

<!-- image -->

4253A G07

<!-- image -->

4253A G10

<!-- image -->

I GATE  (Source) vs Temperature

<!-- image -->

4253A G08

<!-- image -->

4253A G11

<!-- image -->

Analog Current Limit Voltage V ACL vs Temperature

<!-- image -->

I GATE  (ACL, Sink) vs Temperature

<!-- image -->

4253A G09

<!-- image -->

4253a-adjf

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

4253A G13

<!-- image -->

4253A G16

I TMR  (Initial Cycle, Sourcing) vs Temperature

<!-- image -->

4253A G19

UV Threshold   vs Temperature

<!-- image -->

4253A G14

<!-- image -->

4253A G17

I TMR  (Circuit Breaker, Sourcing) vs Temperature

<!-- image -->

4253A G20

OV  Threshold vs Temperature

<!-- image -->

4253A G15

TIMER  Threshold vs Temperature

<!-- image -->

4253A G18

<!-- image -->

4253a-adjf

<!-- image -->

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

4253A G22

<!-- image -->

4253A G25

<!-- image -->

4253A G28

<!-- image -->

<!-- image -->

4253A G23

<!-- image -->

4253A G26

t SS  vs Temperature

<!-- image -->

4253A G29

VDRNL  vs Temperature

<!-- image -->

VPGL  vs Temperature

<!-- image -->

t SQ  vs Temperature

<!-- image -->

4253a-adjf

## PI FU CTIO S U U U (SSOP/QFN)

EN2  (Pin  1/Pin  18): Power  Good  Status  Output  Two Enable.  This is a TTL compatible input that is used to control  PWRGD2 and PWRGD3 outputs. When EN2 is driven  low,  both  PWRGD2 and PWRGD3 will go high. When EN2 is driven high, PWRGD2 will go low provided PWRGD1 has been active for more than one power good sequence delay (t SQT ) provided by the sequencing timer. EN2 can be used to control the power good sequence. This pin is internally pulled low by a 120 µ A current source.

PWRGD2 (Pin 2/Pin 19): Power Good Status Output Two. Power good sequence starts  with  DRAIN  going  below 2.39V and GATE is within 2.8V on V IN . PWRGD2 will latch active low after EN2 goes high and after one power good sequence delay t SQT  provided by the sequencing timer from the time PWRGD1 goes low, whichever comes later. PWRGD2 is reset by PWRGD1 going high or EN2 going low. This pin is internally pulled high by a 50 µ A current source.

PWRGD1 (Pin 3/Pin 20): Power Good Status Output One. At  start-up,  PWRGD1 latches active  low  one  t SQT   after  both DRAIN is below 2.39V and GATE is within 2.8V of V IN . PWRGD1 status is reset by undervoltage, V IN  (UVLO), RESET going high or circuit breaker fault time-out. This pin is internally pulled high by a 50 µ A current source.

VIN  (Pin 4/Pin 1): Positive Supply Input. Connect this pin to  the  positive  side  of  the  supply  through  a  dropping resistor. A shunt regulator clamps V IN  at 13V above V EE . An  internal  undervoltage  lockout  (UVLO)  circuit  holds GATE low  until  the  V IN pin  is  greater  than  V LKO   (9V), overriding undervoltage and overvoltage events. If there is no undervoltage, no overvoltage and V IN  comes out of UVLO, TIMER starts an initial timing cycle before initiating GATE ramp up. If V IN  drops below approximately 8.5V, GATE pulls low immediately.

RESET (Pin 5/Pin 2): Circuit Breaker Reset Pin. This is an asynchronous TTL compatible input. RESET going high will pull GATE, SS, TIMER, SQTIMER low   and the PWRGD outputs high. The RESET pin has an internal glitch filter that rejects any pulse &lt; 20 µ s. After the reset of a latched fault,  the  chip  waits for the interlock conditions before recovering  as  described  in  Interlock  Conditions  in  the Operation section.

SS (Pin 6/Pin 3): Soft-Start Pin. This pin is used to ramp inrush current during start up, thereby effecting control over di/dt. A 20X attenuated version of the SS pin voltage is presented to the current limit amplifier. This attenuated voltage  limits  the  MOSFET's  drain  current  through  the sense resistor during the soft-start current limiting. At the beginning of the start-up cycle, the SS capacitor (C SS ) is ramped by a 28 µ A current source. The GATE pin is held low until SS exceeds 20 · V OS  = 0.2V. SS is internally shunted by a 50k R SS  which limits the SS pin voltage to 1.4V. This corresponds to an analog current limit SENSE voltage of 60mV.

SEL  (Pin  7/Pin  4): Soft-Start  Mode  Select.  This  is  an asynchronous TTL compatible input. SEL has an internal pull-up of 20 µ A that will pull it high if it is floated. SEL selects between two modes of SS ramp-up (see Applications Information, Soft-Start section).

SENSE (Pin 8/Pin 5): Circuit Breaker/Current Limit Sense Pin.  Load  current  is  monitored  by  a  sense  resistor  R S connected  between   SENSE  and  V EE ,  and  controlled  in three steps. If SENSE exceeds V CB  (50mV), the circuit breaker comparator activates a (200 µ A + 8 · I DRN ) TIMER pull-up  current.  If  SENSE  exceeds  V ACL   (60mV),  the analog current-limit amplifier pulls GATE down to regulate the MOSFET current at V ACL /R S . In the event of a catastrophic  short-circuit,  SENSE  may  overshoot  V ACL .  If SENSE reaches V FCL  (200mV), the fast current-limit comparator pulls GATE low with a strong pull-down. To disable the circuit breaker and current limit functions, connect SENSE  to V EE .

VEE  (Pins 9, 10/Pin 7): Negative Supply Voltage Input. Connect this pin to the negative side of the power supply.

GATE  (Pin  11/Pin  8): N-channel  MOSFET  Gate  Drive Output. This pin is pulled high by a 50 µ A current source. GATE is pulled low by invalid conditions at V IN  (UVLO), undervoltage, overvoltage, during the initial timing cycle, a circuit breaker fault time-out or the RESET pin going high. GATE is actively servoed to control the fault current as measured at SENSE. Compensation capacitor, C C , at GATE stabilizes this loop. A comparator monitors GATE to ensure that it is low before allowing an initial timing cycle, then the GATE ramps up after an overvoltage event or

4253a-adjf

<!-- image -->

## PI FU CTIO S U U U (SSOP/QFN)

restart after a current limit fault. During GATE start-up, a second  comparator  detects  GATE  within  2.8V  of  V IN before power good sequencing starts.

DRAIN (Pin 12/Pin 9): Drain Sense Input. Connecting an external resistor, R D  between this pin and the MOSFET's drain (V OUT ) allows voltage sensing below 5V and current feedback  to  TIMER.  A  comparator  detects  if  DRAIN  is below 2.39V and together with the GATE high comparator, starts  the  power  good  sequencing.  If  V OUT   is  above VDRNCL ,  the  DRAIN  pin  is  clamped  at  approximately  V DRNCL . RD  current  is  internally  multiplied  by  8  and  added  to TIMER's 200 µ A during a circuit breaker fault cycle. This reduces the fault time and MOSFET heating.

OV/OVL  (Pins  13,  14/Pins  10,  11): Overvoltage  and Overvoltage  Low  Inputs.  The  OV  and  OVL  pins  work together to implement the overvoltage function. OVL and OV must be tapped from an external resistive string across the input supply such that V OVL ≥ V OV  under all circumstances. As the input supply ramps up, the OV pin input is multiplexed to the internal overvoltage comparator input. If OV &gt; 5.09V, GATE pulls low and the overvoltage comparator input is switched to OVL. When OVL returns below 5.08V, GATE start-up begins without an initial timing cycle and the overvoltage comparator input is switched to OV. In this way, an external resistor between OVL and OV can set a low to high and high to low overvoltage threshold hysteresis that will add to the internal 10mV hysteresis. A 1nF  to  10nF  capacitor  at  OVL  prevents  transients  and switching noise at both OVL and OV from causing glitches at the GATE.

UV/UVL  (Pins  15,  16/Pins  12,  13): Undervoltage  and Undervoltage  Low  Inputs.  The  UV  and  UVL  pins  work together to implement the undervoltage function. UVL and UV must be tapped from an external resistive string across the input supply such that V UVL ≥ V UV  under all circumstances. As the input supply ramps up, the UV pin input is multiplexed to the internal undervoltage comparator input.  If  UV  &gt;  3.08V,  an  initial  timing  cycle  is  initiated followed by GATE start-up and input to the undervoltage comparator input is switched to UVL. When UVL returns below 3.08V, PWRGD1 pulls high, both GATE and TIMER pull low and input to the undervoltage comparator input is switched to UV. In this way, an external resistor between UVL and UV can set  the  low  to  high  and  high  to  low undervoltage threshold hysteresis. A 1nF to 10nF capacitor at UVL prevents transients and switching noise at both UVL and UV from causing glitches at the GATE pin.

<!-- image -->

TIMER (Pin 17/Pin 14): Timer  Input.  Timer  is  used  to generate an initial timing delay at start-up, and to delay shutdown  in  the  event  of  an  output  overload  (circuit breaker fault). These delays are adjustable by connecting an appropriate capacitor to this pin.

SQTIMER (Pin 18/Pin 15): Sequencing Timer Input. The sequencing timer provides a delay t SQT  for the power good sequencing.  This  delay  is  adjusted  by  connecting  an appropriate capacitor to this pin.  If  the  SQTIMER capacitor is omitted, the SQTIMER pin ramps from 0V to 4V in about 300 µ s.

EN3 (Pin 19/Pin 16): Power Good Status Output Three Enable.  This  is  a  TTL  compatible  input  that  is  used  to control the PWRGD3 output. When EN3 is driven low, PWRGD3 will go high. When EN3 is driven high, PWRGD3 will  go  low  provided  PWRGD2 has been active for for more than one power good sequence delay (tSQT). EN3 can be used to control  the  power  good  sequence.  This  pin  is internally pulled low by a 120 µ A current source.

PWRGD3 (Pin 20/Pin 17): Power  Good  Status  Output Three. Power good sequence starts with DRAIN going below 2.39V and GATE is within 2.8V of V IN . PWRGD3 will latch active low after EN3 goes high and after one power good sequence delay t SQT  provided  by  the  sequencing timer from the time PWRGD2 goes low, whichever comes later. PWRGD3 is reset by PWRGD1 going high or EN3 going low. This pin is internally pulled high by a 50 µ A current source.

<!-- image -->

9

## BLOCK DIAGRA W

<!-- image -->

4253a-adjf

<!-- image -->

## OPERATIO U

## Hot Circuit Insertion

When circuit boards are inserted into a live backplane, the supply bypass capacitors can draw huge transient currents  from  the  power  bus  as  they  charge.  The  flow  of current  damages  the  connector  pins  and  glitches  the power bus, causing other boards in the system to reset. The LTC4253A-ADJ is designed to turn on a circuit board supply in a controlled manner, allowing insertion or removal without glitches or connector damage.

## Initial Start-Up

The LTC4253A-ADJ resides on a removable circuit board and controls the path between the connector and load or power conversion  circuitry  with  an  external  MOSFET  switch. Both inrush control and short-circuit protection are provided by the MOSFET.

A  detailed  schematic  is  shown  in  Figure  1.  - 48V  and -48RTN receive power through the longest connector pins  and  are  the  first  to  connect  when  the  board  is inserted. The GATE pin holds the MOSFET off during this time.  UV/UVL/OV/OVL  determines  whether  or  not  the MOSFET should be turned on based upon internal high accuracy thresholds and an external divider. UV/UVL/OV/ OVL does double duty by also monitoring whether or not the connector is seated. The top of the divider detects

-48RTN by way of a short connector pin that is the last to mate during the insertion sequence.

## Interlock Conditions

A start-up sequence commences once these 'interlock' conditions are met:

1. The input voltage V IN  exceeds V LKO  (UVLO)
2. The voltage at UV &gt; V UVHI
3. The voltage at OVL &lt; V OVLO
4. The input voltage at RESET &lt; 0.8V
5. The (SENSE - V EE ) voltage &lt; 50mV (V CB )
6. The voltage at SS is &lt; 0.2V (20 · V OS )
7. The voltage on the TIMER capacitor (C T ) is &lt; 1V (V TMRL )
8. The voltage at GATE is &lt; 0.5V (V GATEL )

The first four conditions are continuously monitored and the latter four are checked prior to initial timing or GATE ramp-up.  Upon  exiting  an  overvoltage  condition,  the TIMER pin voltage requirement is inhibited. Details are described in the Applications Information, Timing Waveforms section.

<!-- image -->

Figure 1. -48V/2.5A Application with Operating Range from 43V to 82V

<!-- image -->

4253a-adjf

## OPERATIO U

If RESET &lt; 0.8V occurs after the LTC4253A-ADJ comes out  of  UVLO  (interlock  condition  1)  and  undervoltage (interlock condition 2), GATE and SS are released without an initial TIMER cycle once the other interlock conditions are met (see Figure 13a). If not, TIMER begins the start-up sequence by sourcing 5 µ A into C T . If V IN , UVL/UV or OVL/ OV falls out of range or RESET asserts, the start-up cycle stops and TIMER discharges C T  to less than 1V, then waits until the aforementioned conditions are once again met. If CT  successfully charges to 4V, TIMER pulls low and both SS  and  GATE  pins  are  released.  GATE  sources  50 µ A (I GATE ), charging the MOSFET gate and associated capacitance. The SS voltage ramp limits V SENSE  to control the inrush current. The SEL pin selects between two different modes of SS ramp-up (refer to Applications Information, Soft-Start  section).  SQTIMER  starts  its  ramp-up  when GATE is within 2.8V of V IN and DRAIN is lower than V DRNL . This sets off the power good sequence in which PWRGD1, PWRGD2 and then PWRGD3 is subsequently pulled low after a delay, adjustable through the SQTIMER capacitor CSQ  or by external control inputs EN2 and EN3. In this way, external loads or power modules controlled by the three PWRGD signals are  turned  on  in  a  controlled  manner without overloading the power bus.

Two modes of operation are possible during the time the MOSFET is first turned on, depending on the values of external components, MOSFET characteristics and nominal design current. One possibility is that the MOSFET will turn  on  gradually  so  that  the  inrush  into  the  load  capacitance remains a low value. The output will simply ramp to -48V and the LTC4253A-ADJ will fully enhance the MOSFET. A second possibility is that  the  load  current  exceeds  the  softstart  current  limit  threshold  of  [V SS (t)/20  -  V OS ]/R S .  In  this case the LTC4253A-ADJ will ramp the output by sourcing soft-start limited current into the load capacitance. If the soft-start voltage is below 1.2V, the circuit breaker TIMER is held low. Above 1.2V, TIMER ramps up. It is important to set the timer delay so that, regardless of which start-up mode is used, the TIMER ramp is less than one circuit breaker delay time. If this condition is not met, the LTC4253A-ADJ may shut down after one circuit breaker delay time.

## Board Removal

When the board is withdrawn from the card cage, the UVL/ UV/OVL/OV divider is the first to lose connection. This shuts off the MOSFET and commutates the flow of current in  the  connector.  When  the  power  pins  subsequently separate there is no arcing.

## Current Control

Three levels of protection handle short-circuit and overload conditions. Load current is monitored by SENSE and resistor R S . There are three distinct thresholds at SENSE: 50mV for a timed circuit breaker function; 60mV for an analog current  limit  loop;  and  200mV  for  a  fast,  feedforward comparator which limits peak current in the event of a catastrophic short-circuit.

If, due to an output overload, the voltage drop across R S exceeds 50mV, TIMER sources 200 µ A into C T . C T  eventually  charges to a 4V threshold and the LTC4253A-ADJ shuts off. If the overload goes away before C T  reaches 4V and  SENSE  measures  less  than  50mV,  C T   slowly  discharges (5 µ A). In this way the LTC4253A-ADJ's circuit breaker function responds to low duty cycle overloads, and accounts for the fast heating and slow cooling characteristic of the MOSFET.

Higher overloads are handled by an analog current limit loop.  If  the  drop  across  R S   reaches  V ACL ,  the  current limiting loop servos the MOSFET gate and maintains a constant output current of V ACL /R S .  In  current limit mode, VOUT  (MOSFET drain-source voltage drop) typically rises and this increases MOSFET heating. If V OUT  &gt; V DRNCL , connecting  an  external  resistor,  R D   between  V OUT   and DRAIN allows the fault timing cycle to be shortened by accelerating  the  charging  of  the  TIMER  capacitor.  The TIMER pull-up current is increased by 8 · I DRN . Note that because SENSE &gt; 50mV, TIMER charges C T  during this time, and the LTC4253A-ADJ will eventually shut down.

Low impedance failures on the load side of the LTC4253AADJ  coupled  with  48V  or  more  driving  potential  can produce current slew rates well in excess of 50A/ µ s.  Under these conditions, overshoot is inevitable. A fast SENSE

4253a-adjf

<!-- image -->

## OPERATIO U

comparator with a threshold of 200mV detects overshoot and pulls GATE low much harder and hence much faster than the weaker current limit loop. The V ACL /R S  current limit  loop  then  takes  over,  and  servos  the  current  as previously described. As before, TIMER runs and shuts down LTC4253A-ADJ when C T  reaches 4V.

If  C T   reaches 4V, the LTC4253A-ADJ latches off with a 5 µ A pull-up  current  source.  The  LTC4253A-ADJ  circuit  breaker latch is reset by either pulling the RESET pin active high for &gt;20 µ s,  pulling  UVL/UV momentarily low, dropping the input voltage V IN  below the internal UVLO threshold or pulsing TIMER momentarily low with a switch.

<!-- image -->

Although short-circuits are the most obvious fault type, several  operating  conditions  may  invoke  overcurrent protection. Noise spikes from the backplane or load, input steps  caused  by  the  connection  of  a  second,  higher voltage supply, transient currents caused by faults on adjacent circuit boards sharing the same power bus or the insertion  of  non-hot  swappable  products  could  cause higher than anticipated input current and temporary detection of an overcurrent condition. The action of TIMER and C T  rejects these events allowing the LTC4253A-ADJ to 'ride out' temporary overloads and disturbances that could  trip  a  simple  current  comparator  and,  in  some cases, blow a fuse.

## APPLICATIO S I FOR ATIO W U U U (Refer to Block Diagram)

## SHUNT REGULATOR

A fast  responding  regulator  shunts  the  LTC4253A-ADJ V IN pin. Power is derived from -48RTN by an external current limiting resistor. The shunt regulator clamps V IN  to 13V (V Z ).  A  1 µ F  decoupling  capacitor  at  V IN filters  supply transients and contributes a short delay at start-up. R IN should be chosen to accommodate both V IN  supply current and the drive required for three optocouplers used by the PWRGD signals. Higher current through R IN  results in higher dissipation for R IN  and LTC4253A-ADJ as well as higher V IN noise. Alternative circuits are V IN  with an NPN buffer as in Figure 16, V IN  driving base resistors of NPN cascodes  as  in  Figure  17  or  V IN driving  the  gates  of MOSFET cascodes replacing the NPNs in Figure 17. An alternative  is  a  separate  NPN  buffer  driving  the  optocoupler as shown in Figure 16. Multiple 1/4W resistors can replace a single higher power R IN  resistor.

## INTERNAL UNDERVOLTAGE LOCKOUT (UVLO)

A  hysteretic  comparator,  UVLO,  monitors  V IN   for undervoltage. The thresholds are defined by V LKO  and its hysteresis V LKH . When V IN  rises above V LKO  the chip is enabled; below (V LKO  - V LKH ) it is disabled and GATE is pulled  low.  The  UVLO  function  at  V IN   should  not  be confused with the UVL/UV and OVL/OV pins. These are completely separate functions.

## UNDERVOLTAGE AND OVERVOLTAGE COMPARATORS

The undervoltage comparator has inputs multiplexed from UVL and UV. When comparator output UVD is high, UV is multiplexed to the comparator input UVIN. When UVD is low, UVL is multiplexed to UVIN. By tapping UVL and UV off a resistive string across the supply such as in the Typical Application, the undervoltage function is implemented as shown in Figure 2a. During UVLO, UVD is forced high so UV is multiplexed to UVIN. At time point 1, V IN  ramps past V LKO  and the undervoltage comparator is enabled. UVIN = UV is less than V UVHI  (3.08V), so UVD is high and the part is in undervoltage shutdown. At time point 2, UV ramps past V UVHI  (3.08V) and UVD goes low, bringing the part out of undervoltage and switching UVL to UVIN. UVL is tied to UVIN until time point 3 when UVL ramps past VUVLO  (3.08V) and UVD goes high, bringing the part into undervoltage shutdown and switching UV to UVIN.

(2a) Undervoltage

<!-- image -->

(2b) Overvoltage

Figure 2. Undervoltage/Overvoltage Recovery and Shutdown (All Waveforms are Referenced to V EE )

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

Figure 2b shows the implementation of the overvoltage function of the Typical Application. During UVLO, OVD is forced high so OVL is multiplexed to OVIN. At time point 1, the part exits UVLO and the overvoltage comparator is enabled. OVIN = OVL is less than V OVLO  (5.08V) so OVD goes low, switching OV to OVIN and bringing the part to Normal  mode.  At  time  point  2,  OV  ramps  past  V OVHI (5.09V) and OVD goes high, switching OVL to OVIN as well as turning on the internal 10mV hysteresis as the part goes into overvoltage. OVL is tied to OVIN until time point 3 when OVL ramps past V OVLO  (5.09V - 10mV = 5.08V) and OVD goes low, bringing the part into Normal mode and switching OV to OVIN.

The undervoltage (UV) comparator has no internal hysteresis to preserve the accuracy of the hysteresis set across UVL/UV while the overvoltage (OV) comparator has an internal low to high hysteresis of 10mV. This will add to the hysteresis set across OVL/OV and provide some noise immunity if OVL/OV is shorted together. Any implementation must ensure that V UVL ≥ V UV  and V OVL ≥ V OV  under all conditions.

The various thresholds to note are:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Using these thresholds and an external resistive divider, any required supply operating range can be implemented. An example is shown in Figure 1 where the required typical operating range is:

Undervoltage low-to-high (V 48UVHI ) = 43V

Undervoltage high-to-low (V 48UVLO ) = 39V

Overvoltage low-to-high (V 48OVHI ) = 82V

Overvoltage high-to-low (V 48OVLO ) = 78V

A quick check of the resistive divider ratios required at UVL,  UV,  OVL  and  OV  confirms  that  UVL  is  tapped between  R5/R4,  UV  is  tapped  between  R4/R3,  OVL  is tapped between R3/R2 and OV is tapped between R2/R1.

<!-- image -->

From Figure 1, by looking at the voltages at OV, OVL, UV and UVL, the following equations are obtained:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Starting with a value of 20k for R1, Equation 1b gives R2 = 0.984k (use closest 1% standard value of 0.976k). Using R1 = 20k and R2 = 0.976k, Equation 1c gives R3 = 2.103k (use the closest 1% standard value of 2.1k). Using R1 = 20k, R2 = 0.976k and R3 = 2.1k, Equation 1d gives R4 = 2.37k (use closest 1% standard value of 2.37k). Using R1 = 20k, R2 = 0.976k, R3 = 2.1k and R4 = 2.37k in Equation 1a, R5 = 296.754k (use 1% standard values of 294k in series with 2.74k).

The divider values shown set a standing current of slightly more than 150 µ A and define an impedance at UVL/UV/ OVL/OV of approximately 20k. This impedance will work with the hysteresis set across UVL/UV and OVL/OV to provide noise immunity to the UV and OV comparators. If

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

more noise immunity is desired, add a 1nF to 10nF filter capacitor from UVL to V EE .

## UV/OV OPERATION

An undervoltage condition detected by the UV comparator immediately shuts down the LTC4253A-ADJ, pulls GATE, SS and TIMER low and resets the three latched PWRGD signals high. Recovery from an undervoltage will initiate an initial timing sequence if the other interlock conditions are met.

An overvoltage condition is detected by the OV comparator and pulls GATE low, thereby shutting down the load, but it will not reset the circuit breaker TIMER and PWRGD flags.  Returning  from  the  overvoltage  condition  will restart the GATE pin if all the interlock conditions except TIMER are met. Only during the initial timing cycle does an overvoltage condition have an effect of resetting TIMER. The internal UVLO at V IN  always overrides an overvoltage or undervoltage.

## DRAIN

Connecting an external resistor, R D , to this dual function DRAIN pin allows V OUT  (MOSFET drain-source voltage drop) sensing without it being damaged by large voltage transients.  Below  5V,  negligible  pin  leakage  allows  a DRAIN low comparator to detect V OUT  less than 2.39V (V DRNL ). This, together with the GATE low comparator, starts the power good sequencing.

When V OUT  &gt; V DRNCL , the DRAIN pin is clamped at V DRNCL and the current flowing in R D  is given by:

<!-- formula-not-decoded -->

This current is scaled up 8 times during a circuit breaker fault  before  being  added  to  the  nominal  200 µ A.  This accelerates the fault TIMER pull-up when the MOSFET's drain-source voltage  exceeds  V DRNCL   and  effectively  shortens the MOSFET heating duration.

## TIMER

The operation of the TIMER pin is somewhat complex as it handles several key functions. A capacitor C T  is used at TIMER to  provide  timing  for  the  LTC4253A-ADJ.  Four different charging and discharging modes are available at TIMER:

1. 5 µ A slow charge; initial timing delay.
2. (200 µ A + 8 · I DRN ) fast charge; circuit breaker delay.
3. 5 µ A slow discharge; circuit breaker 'cool-off.'
4.  Low  impedance  switch;  resets  the  TIMER  capacitor after an initial timing delay, in UVLO, in UV and in OV during initial timing and when RESET is high.

For initial timing delay, the 5 µ A pull-up is used. The low impedance switch is turned off and the 5 µ A current source is  enabled  when  the  interlock  conditions  are  met.  C T charges to 4V in a time period given by:

<!-- formula-not-decoded -->

When C T  reaches V TMRH  (4V), the low impedance switch turns on and discharges C T . A GATE start-up cycle begins and both SS and GATE outputs are released.

## CIRCUIT BREAKER TIMER OPERATION

If the SENSE pin detects more than 50mV drop across RS, the TIMER pin charges C T  with (200 µ A + 8 · I DRN ). If CT   charges  to  4V,  the  GATE  pin  pulls  low  and  the LTC4253A-ADJ latches off. The LTC4253A-ADJ remains latched off until the RESET pin is momentarily pulsed high,  the  UVL/UV  pin  is  momentarily  pulsed  low,  the TIMER pin is momentarily discharged low by an external switch or V IN  dips below UVLO and is then restored. The circuit breaker timeout period is given by:

<!-- formula-not-decoded -->

If V OUT  &lt; 5V, an internal PMOS isolates DRAIN pin leakage current and this makes I DRN  = 0 in Equation 4. If V OUT  is above V DRNCL  during the circuit breaker fault period, the charging of C T  is accelerated by 8 · I DRN  of Equation 2.

Intermittent overloads may exceed the 50mV threshold at SENSE but, if their duration is sufficiently short, TIMER will not reach 4V and the LTC4253A-ADJ will not shut the

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

external MOSFET off. To handle this situation, the TIMER discharges C T  slowly with a 5 µ A pull-down whenever the SENSE voltage is less than 50mV. Therefore any intermittent overload with V OUT  &lt; 5V and an aggregate duty cycle of more than 2.5% will eventually trip the circuit breaker and shut down the LTC4253A-ADJ. Figure 3 shows the circuit breaker response time in seconds normalized to 1 µ F. The asymmetric charging and discharging of C T  is a fair gauge of MOSFET heating.

The normalized circuit response time is estimated by:

Figure 3. Circuit Breaker Response Time

<!-- image -->

## POWER GOOD SEQUENCING

After the initial TIMER cycle, GATE ramps up to turn on the external MOSFET which in turn pulls DRAIN low. When GATE is within 2.8V of V IN and DRAIN is lower than V DRNL , the power good sequence starts off a 5 µ A pull-up on the SQTIMER pin  which  ramps  up  until  it  reaches  the  4V threshold then pulls low. When the SQTIMER pin floats, this  delay  t SQT   is  about  300 µ s.  Connecting an external capacitor C SQ  from SQTIMER to V EE  modifies the delay to:

<!-- formula-not-decoded -->

PWRGD1 asserts low after one t SQT  and SQTIMER ramps up on another delay cycle. PWRGD2 asserts when EN2 goes high and PWRGD1 has asserted for more than one t SQT . When PWRGD2 successfully pulls low, SQTIMER ramps up on another delay cycle. PWRGD3 asserts when EN2 and EN3 go high and PWRGD2 has asserted for more than one t SQT .

<!-- image -->

All three PWRGD signals are reset in UVLO, in UV condition, if RESET is high or when C T  charges up to 4V. In addition, PWRGD2 is reset by EN2 going low. PWRGD3 is reset by EN2 or EN3 going low. An overvoltage condition has no effect on the PWRGD flags. A 50 µ A current pulls each PWRGD pin high when reset. As power modules signal common are different from PWRGD, optoisolation is recommended. These three pins can sink an optodiode current. Figure 17 shows an NPN configuration for the PWRGD interface. A limiting base resistor should be used for each NPN and the module enable input should have protection  from  negative  bias  current.  Figure  17  also shows how the LTC4253A-ADJ can be used to sequence four power modules.

## SOFT-START

Soft-start is effective in limiting the inrush current during GATE start-up. From the Block Diagram, the internal SS circuit  consists  of  a  current  I SS   (28 µ A)  feeding  into  a resistive divider. The resistive divider (47.5k/2.5k) scales VSS  (t) down by 20 times to give the analog current limit threshold:

<!-- formula-not-decoded -->

After the initial timing cycle, SS ramps up from 0V to 1.4V (28 µ A · 50k), ramping V ACL  (t) from -10mV to 60mV. The ACL amplifier will then limit the inrush current to V ACL  (t)/ RS. The offset voltage, V OS  (10mV) ensures C SS  is sufficiently discharged and the ACL amplifier is in current limit mode before GATE start-up.

There are two modes of SS ramp up. If SEL is set high and the  SS  pin  floats,  an  internal  current  source  ramps  SS  from 0V to 1.4V in about 200 µ s. Connecting an external capacitor, C SS , from SS to ground modifies the ramp to approximate an RC response of:

<!-- formula-not-decoded -->

## APPLICATIO S I FOR ATIO W U U U

When VACL  (t) exceeds V SENSE , the ACL amplifier exits current  limit  mode  and  releases  its  pull-down  on  GATE.  V SS (t) = 20 · (V OS  + V SENSE ) from Equation 7. So when V SS (t) &gt; 20 · V OS  = 0.2V (since V SENSE  = 0V), GATE starts to ramp up and SS continues to ramp up. When GATE clears the threshold  of  the  external  FET  and  inrush  current  starts  flowing, V ACL  (t) = (V SS  (t)/20 - V OS ) will have a positive offset from zero.  V SENSE   will  show  an  initial  jump  to  clear  this  offset before going into analog current limit (Figure 4a).

If SEL is set low during SS ramp-up, V SS  is servoed when it exceeds 20 · V OS  = 0.2V and GATE starts its ramp-up. VSS  is servoed at a voltage that is just above 20 · V OS  to keep  the  ACL  amplifier  off  and  GATE  ramping  up  freely.  Once GATE clears the threshold of the external FET, inrush current  starts  flowing  and  V SENSE   will  jump  above  V ACL   (t).  This will engage the ACL amplifier and mask off V SS  servo so VSS   continues  its  RC  ramp-up.  In  this  way,  the LTC4253A-ADJ enters analog current limit with V ACL  (t) = (V SS  (t)/20 - V OS ) ramping up from close to zero. The resultant  inrush  current  profile  presents  a  smooth  ramp  up from zero (Figure 4b). If there is little inrush current so the LTC4253A-ADJ does not enter current limit, V SS  servo will be masked off when DRAIN goes below 2.39V (V DRNL ) and latched off when GATE goes within 2.8V of V IN  (V GATEH ). A minimum C SS  of 5nF is required for the stability of the VSS  servo loop.

SS is discharged low during UVLO, UV, OV, during the initial timing cycle, a latched circuit breaker fault or the RESET pin going high.

## GATE

GATE is  pulled  low  to  V EE under  any  of  the  following conditions:  in  UVLO,  when  RESET  pulls  high,  in  an undervoltage condition, in an overvoltage condition, during the initial timing cycle or a latched circuit breaker fault. When GATE turns on, a 50 µ A current source charges the MOSFET gate and any associated external capacitance. VIN  limits the gate drive to no more than 14.5V.

Gate-drain  capacitance  (C GD )  feedthrough  at  the  first abrupt  application  of  power  can  cause  a  gate-source voltage sufficient to turn on the MOSFET. A unique circuit pulls GATE low with practically no usable voltage at V IN , and eliminates current spikes at insertion. A large external gate-source capacitor is thus unnecessary for the purpose of compensating C GD . Instead, a smaller value ( ≥ 10nF) capacitor C C  is adequate. C C  also provides compensation for the analog current limit loop.

GATE has two comparators: the GATE low comparator looks for &lt;0.5V threshold prior to initial timing; the GATE high  comparator  looks  for  &lt;2.8V  relative  to  V IN and, together with DRAIN low comparator, starts power good sequencing during GATE start-up.

## SENSE

The SENSE pin is monitored by the circuit breaker (CB) comparator, the analog current limit (ACL) amplifier, and the  fast  current  limit  (FCL)  comparator.  Each  of  these  three measures the potential of SENSE relative to V EE . When

Figure 4. Two Modes of SS Ramp Up

<!-- image -->

<!-- image -->

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

SENSE exceeds 50mV, the CB comparator activates the 200 µ A TIMER pull-up. At 60mV the ACL amplifier servos the MOSFET current, and at 200mV the FCL comparator abruptly pulls GATE low in an attempt to bring the MOSFET current under control. If any of these conditions persists long  enough  for  TIMER  to  charge  C T   to  4V  (see  Equation 4), the LTC4253A-ADJ shuts down and pulls GATE low.

If the SENSE pin encounters a voltage greater than V ACL , the  ACL  amplifier  will  servo  GATE  downwards  in  an attempt to control the MOSFET current. Since GATE overdrives the MOSFET in normal operation, the ACL amplifier needs  time  to  discharge  GATE  to  the  threshold  of  the MOSFET. For a mild overload the ACL amplifier can control the MOSFET current, but in the event of a severe overload the current may overshoot. At SENSE = 200mV the FCL comparator takes over, quickly discharging the GATE pin to  near  V EE   potential.  FCL  then  releases,  and  the  ACL amplifier takes over. All the while TIMER is running. The effect of FCL is to add a nonlinear response to the control loop in favor of reducing MOSFET current.

Owing to inductive effects in the system, FCL typically overcorrects  the  current  limit  loop,  and  GATE  undershoots. A zero in the loop (resistor R C  in series with the gate capacitor) helps the ACL amplifier to recover.

## SHORT-CIRCUIT OPERATION

Circuit behavior arising from a load side low impedance short is shown in Figure 5. Initially the current overshoots the analog current limit level of V SENSE = 200mV (trace 2) as the GATE pin works to bring V GS  under control (trace 3). The overshoot glitches the backplane in the negative direction and when the current is reduced to 60mV/R S , the backplane responds by glitching in the positive direction.

TIMER commences charging C T  (trace 4) while the analog current limit loop maintains the fault current at 60mV/R S , which in this case is 5A (trace 2). Note that the backplane voltage (trace 1) sags under load. Timer pull-up is accelerated by V OUT . When C T  reaches 4V, GATE turns off, the PWRGD signals pull high, the load current drops to zero and the backplane rings up to over 100V. The transient associated with the GATE turn-off can be controlled with a  snubber  to  reduce  ringing  and  a  transient  voltage suppressor (such as Diodes Inc. SMAT70A), to clip off large spikes. The choice of RC for the snubber is usually done experimentally. The value of the snubber capacitor is usually chosen between 10 to 100 times the MOSFET COSS . The value of the snubber resistor is typically between 3 Ω to 100 Ω .

<!-- image -->

A low impedance short on one card may influence the behavior of others sharing the same backplane. The initial glitch and backplane sag as seen in Figure 5 trace 1, can rob charge from output capacitors on the adjacent card. When the  faulty  card  shuts  down,  current  flows  in  to refresh the capacitors. If LTC4253A-ADJs are used by the other cards, they respond by limiting the inrush current to a value of V ACL /R S . If C T  is sized correctly, the capacitors will recharge long before C T  times out.

## MOSFET SELECTION

The external MOSFET switch must have adequate safe operating area (SOA) to handle short-circuit conditions until TIMER times out. These considerations take precedence over DC current ratings. A MOSFET with adequate SOA for a given application can always handle the required current  but  the  opposite  may  not  be  true.  Consult  the manufacturer's MOSFET datasheet for safe operating area and effective transient thermal impedance curves.

Figure 5. Output Short-Circuit Behavior of LTC4253A-ADJ

<!-- image -->

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

MOSFET selection is a 3-step process by assuming the absense of soft-start capacitor. First, R S  is calculated and then the time required to charge the load capacitance is determined. This timing, along with the maximum shortcircuit  current  and  maximum input voltage, defines an operating point that is checked against the MOSFET's SOA curve.

To begin a design, first specify the required load current and  Ioad  capacitance,  I L and  C L .  The  circuit  breaker current trip point (V CB /R S ) should be set to accommodate the  maximum  load  current.  Note  that  maximum  input current to a DC/DC converter is expected at V SUPPLY(MIN) . RS is given by:

<!-- formula-not-decoded -->

where V CB(MIN)  = 45mV represents the guaranteed minimum circuit breaker threshold.

During the initial charging process, the LTC4253A-ADJ may operate the MOSFET in current limit, forcing (V ACL ) between 54mV to 66mV across R S . The minimum inrush current is given by:

<!-- formula-not-decoded -->

Maximum short-circuit current limit is calculated using the maximum V SENSE . This gives

<!-- formula-not-decoded -->

The TIMER capacitor, C T , must be selected based on the slowest expected charging rate; otherwise TIMER might time out before the load capacitor is fully charged. A value for  C T   is  calculated  based  on  the  maximum  time  it  takes  the load capacitor to charge. That time is given by:

<!-- formula-not-decoded -->

The maximum current flowing in the DRAIN pin is given by:

<!-- formula-not-decoded -->

Approximating a linear charging rate, I DRN  drops from I DRN(MAX)  to zero, the I DRN  component in Equation 4 can be approximated with 0.5 · I DRN(MAX) . Rearranging the equation, TIMER capacitor C T  is given by:

<!-- formula-not-decoded -->

Returning to Equation 4, the TIMER period is calculated and  used  in  conjunction  with  V SUPPLY(MAX)   and I SHORTCIRCUIT(MAX)  to check the SOA curves of a prospective MOSFET.

As a numerical design example, consider a 30W load, which requires 1A input current at 36V. If V SUPPLY(MAX)  = 72V  and  C L   =  100 µ F,  R D   =  1M Ω ,  Equation  9  gives RS = 45m Ω ;  use  R S   =  40m Ω for  more  margin.  Equation  14 gives C T = 619nF. To account for errors in R S , C T , TIMER current (200 µ A), TIMER threshold (4V), R D , DRAIN current multiplier and DRAIN voltage clamp (V DRNCL ), the calculated value should be multiplied by 1.5, giving the nearest standard value of C T = 1 µ F.

If  a  short-circuit  occurs,  a  current  of  up  to 66mV/45m Ω = 1.65A will flow in the MOSFET for 9.1ms as dictated by C T = 1 µ F in Equation 4. The MOSFET must be  selected  based  on  this  criterion.  The  IRF530S  can handle 100V and 2A for 22.5ms and is safe to use in this application.

Computing the maximum soft-start capacitor value during soft-start to a load short is complicated by the nonlinear MOSFET's SOA characteristics and the R SS C SS  response. An overconservative but simple approach begins with the maximum circuit breaker current, given by:

<!-- formula-not-decoded -->

From the SOA curves of a prospective MOSFET, determine the time allowed, t SOA(MAX) . C SS  is given by:

<!-- formula-not-decoded -->

In the above example, 55mV/40m Ω gives 1.375A. t SOA  for the IRF530S is 47.6ms. From Equation 16, C SS  = 384nF.

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

Actual board evaluation showed that C SS  = 100nF was appropriate. The ratio (R SS · CSS ) to t CL(CHARGE)  is a good gauge as large ratios may result in the time-out period expiring prematurely. This gauge is determined empirically with board level evaluation.

## SUMMARY OF DESIGN FLOW

To summarize the design flow, consider the application shown in Figure  1.  It  was  designed  for  80W  and  C L = 100 µ F.

Calculate  maximum  load  current:  80W/43V  =  1.86A; allowing for 83% converter efficiency, I IN(MAX)  = 2.2A.

Calculate R S : from Equation 9 R S  = 20m Ω .

Calculate  I SHORT-CIRCUIT(MAX) :  from  Equation  11 I SHORTCIRCUIT(MAX)  = 3.3A.

Select a MOSFET that can handle 3.3A at 71V: IRF530S.

Calculate  C T :  from  Equation  14  C T   =  383nF.  Select CT = 680nF,  which  gives  the  circuit  breaker  time-out period t MAX  = 5.9ms.

Consult MOSFET SOA curves: the IRF530S can handle 3.3A  at  100V  for  8.3ms,  so  it  is  safe  to  use  in  this application.

Calculate  C SS :  using  Equations  15  and  16  select  C SS = 33nF.

## FREQUENCY COMPENSATION

The LTC4253A-ADJ typical frequency compensation network for the analog current limit loop is a series R C  (10 Ω ) and C C  connected from GATE to V EE . Figure 6 depicts the relationship between the compensation capacitor C C  and the MOSFET's C ISS . The line in Figure 6 is used to select a starting  value  for  C C   based  upon  the  MOSFET's  C ISS specification.  Optimized  values  for  C C   are  shown  for several popular MOSFETs. Differences in the optimized value of C C  versus the starting value are small. Nevertheless, compensation values should be verified by board level short-circuit testing.

As seen in Figure 5, at the  onset  of  a  short-circuit  event,  the input supply voltage can ring dramatically due to series inductance. If this voltage avalanches the MOSFET, current continues to flow through the MOSFET to the output.

<!-- image -->

The analog current limit loop cannot control this current flow  and  therefore  the  loop  undershoots.  This  effect cannot be eliminated by frequency compensation. A zener diode is required to clamp the input supply voltage and prevent MOSFET avalanche.

Figure 6. Recommended Compensation Capacitor C C  vs MOSFET C ISS

<!-- image -->

## SENSE RESISTOR CONSIDERATIONS

For proper circuit breaker operation, Kelvin-sense PCB connections between the  sense  resistor  and  the  LTC4253AADJ's V EE  and SENSE pins are strongly recommended. The  drawing  in  Figure  7  illustrates  the  correct  way  of making connections between the LTC4253A-ADJ and the sense resistor. PCB layout should be balanced and symmetrical to minimize wiring errors. In addition, the PCB layout for the sense resistor should include good thermal management techniques for optimal sense resistor power dissipation.

Figure 7. Making PCB Connections to the Sense Resistor

<!-- image -->

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

## TIMING WAVEFORMS

## System Power-Up

Figure 8 details the timing waveforms for a typical powerup sequence in the case where a board is already installed in the backplane and system power is applied abruptly. At time point 1, the supply ramps up, together with UV/OV, VOUT  and DRAIN. V IN  and the PWRGD signals follow at a slower rate as set by the V IN  bypass capacitor. At time point 2, V IN exceeds V LKO  and the internal logic checks for UV &gt; V UVHI , OVL &lt; V OVLO , RESET &lt; 0.8V, GATE &lt; V GATEL , SENSE &lt; V CB , SS &lt; 20 · V OS , and TIMER &lt; V TMRL . When

Figure 8. System Power-Up Timing (All Waveforms are Referenced to V EE )

<!-- image -->

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

all conditions are met, initial timing starts and the TIMER capacitor is charged by a 5 µ A current source pull-up. At time point 3, TIMER reaches the V TMRH  threshold and the initial  timing  cycle  terminates.  The  TIMER  capacitor  is quickly discharged. At time point 4, the V TMRL  threshold is reached and the  conditions  of  GATE  &lt;  V GATEL ,  SENSE &lt; V CB and SS &lt; 20 · V OS  must be satisfied before the GATE startup cycle begins. SS ramps up as dictated by R SS  · C SS  (as in Equation 8); GATE is held low by the analog current limit (ACL) amplifier until SS crosses 20 · V OS . Upon releasing GATE, 50 µ A sources into the external MOSFET gate and compensation network. When the GATE voltage reaches the MOSFET's threshold, current flows into the load capacitor  at  time  point  5.  At  time  point  6,  load  current reaches SS control level and the analog current limit loop activates. Between time points 6 and 8, the GATE voltage is  servoed,  the  SENSE  voltage  is  regulated  at  V ACL (t) (Equation 7) and soft-start limits the slew rate of the load current. If the SENSE voltage (V SENSE  - V EE ) reaches the VCB   threshold  at  time  point  7,  circuit  breaker  TIMER activates.  The  TIMER  capacitor,  C T   is  charged  by  a (200 µ A + 8 · I DRN ) current pull-up. As the load capacitor nears full charge, load current begins to decline. At time point 8, the load current falls and the SENSE voltage drops below V ACL (t). The analog current limit loop shuts off and the GATE pin ramps further. At time point 9, the SENSE voltage drops below V CB , the fault TIMER ends, followed by a 5 µ A discharge cycle (cool-off). The duration between time  points  7  and  9  must  be  shorter  than  one  circuit breaker delay to avoid fault time-out during GATE rampup. At time point B, GATE reaches its maximum voltage as determined by V IN .  At  time  point  A,  GATE  ramps  past VGATEH  and SQTIMER starts its ramp-up to 4V. PWRGD1 pulls low at time point C after one t SQT  from time point A, setting off the second SQTIMER ramp up. Having satisfied the requirement that PWRGD1 is low for more than one t SQT ,  PWRGD2 pulls low after EN2 pulls high above the V IH threshold at time point D. This sets off the third SQTIMER ramp-up. Having satisfied the requirement that PWRGD2 is  low  for  more  than  one  t SQT ,  PWRGD3 pulls low after EN3 pulls high at time point E.

<!-- image -->

## Live Insertion with Short Pin Control of UV/OV

In  the  example  shown  in  Figure  9,  power  is  delivered  through long connector pins whereas the UV/OV divider makes contact through a short pin. This ensures the power connections are firmly established before the LTC4253A-ADJ is activated. At time point 1, the power pins make contact and V IN  ramps through V LKO . At time point 2, the UV/OV divider makes contact and UV &gt; V UVHI . In addition, the internal logic checks for OV &lt; V OVHI , RESET &lt; 0.8V, GATE &lt; VGATEL , SENSE &lt; V CB , SS &lt; 20 · V OS  and TIMER &lt; V TMRL . When all conditions are met, initial timing starts and the TIMER capacitor is charged by a 5 µ A current source pullup. At time point 3, TIMER reaches the V TMRH  threshold and the initial timing cycle terminates. The TIMER capacitor  is  quickly  discharged.  At  time  point 4,  the  V TMRL   threshold is reached and the conditions of GATE &lt; V GATEL , SENSE &lt; V CB  and SS &lt; 20 · V OS  must be satisfied before the GATE start-up cycle begins. SS ramps up as dictated by R SS · C SS ; GATE is held low by the analog current limit amplifier until SS crosses 20 · V OS . Upon releasing GATE, 50 µ A sources into the external MOSFET gate and compensation network. When the GATE voltage reaches the MOSFET's threshold, current begins flowing into the load capacitor at time point 5. At time point 6, load current reaches SS control level and the analog current limit loop activates. Between time points 6 and 8, the GATE voltage is servoed and the SENSE voltage is regulated at V ACL (t) and soft-start limits the slew rate of the load current. If the SENSE voltage (V SENSE  - V EE ) reaches the V CB  threshold at time point 7, the circuit breaker TIMER activates. The TIMER capacitor, C T  is charged by a (200 µ A + 8 · I DRN ) current  pull-up.  As  the  load  capacitor  nears  full  charge,  load current begins to decline. At point 8, the load current falls and the SENSE voltage drops below V ACL (t). The analog current limit loop shuts off and the GATE pin ramps further. At time point 9, the SENSE voltage drops below V CB and the fault TIMER ends, followed by a 5 µ A discharge current source (cool-off). When GATE ramps past V GATEH threshold at time point A, SQTIMER starts its ramp-up. PWRGD1 pulls low at time point C after one t SQT  from time

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

point  A,  setting  off  the  second  SQTIMER  ramp-up.  PWRGD2 pulls low at time point D when EN2 is high and PWRGD1 is low for more than one t SQT . PWRGD3 pulls low at time point E when EN2 and EN3 is high and PWRGD2 is low for more than one t SQT .  At  time  point  B,  GATE  reaches  its  maximum voltage as determined by V IN .

## Undervoltage Timing

In Figure 10 when the UVL pin drops below V UVLO  (time point 1), the LTC4253A-ADJ shuts down with TIMER, SS and GATE pulled low. If current has been flowing, the SENSE pin voltage decreases to zero as GATE collapses. When UV recovers and clears V UVHI  (time point 2), an initial time cycle begins followed by a start-up cycle.

Figure 9. Power-Up Timing with a Short Pin (All Waveforms are Referenced to V EE )

<!-- image -->

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

Figure 10. Undervoltage Timing (All Waveforms are Referenced to V EE )

<!-- image -->

## VIN  Undervoltage Lockout Timing

VIN  undervoltage lockout comparator, UVLO has a similar timing behavior as the UV pin timing except it looks at V IN &lt; (V LKO - V LKH ) to shut down and V IN &gt;  V LKO  to start. In an undervoltage lockout condition, both UV and OV comparators are held  off.  When  V IN exits  undervotlage  lockout, the UV and OV comparators are enabled.

<!-- image -->

## Overvoltage Timing

During normal operation, if the OV pin exceeds V OVHI  as shown at time point 1 of Figure 11,  the  TIMER  and  PWRGD status  are  unaffected;  SS  and  GATE  pull  down;  load disconnects. At time point 2, OVL recovers and drops below the V OVLO  threshold; GATE start-up begins. If the overvoltage  glitch  is  long  enough  to  deplete  the  load capacitor, time points 4 through 7 may occur.

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

Figure 11. Overvoltage Timing (All Waveforms are Referenced to V EE )

<!-- image -->

Alternative  methods  of  reset  include  using  an  external switch to pulse the UVL/UV pin below V UVLO  or the V IN  pin below (V LKO  - V LKH ). Pulling the TIMER pin below V TMRL and the SS pin to 0V then simultaneously releasing them also achieves a reset. An initial timing cycle is generated for reset by pulsing the UVL/UV pin or V IN  pin, while no initial timing cycle is generated for reset by pulsing of the TIMER and SS pins.

## Using Reset as an ON/OFF Switch

The asynchronous RESET pin can be used as an on/off function to cut off supply to the external power modules or loads controlled by the chip. Pulling RESET high will pull GATE, SS, TIMER and SQTIMER low and the PWRGD signal high. The supply is fully cut off if the RESET pulse is maintained wide enough to overcome the internal 20 µ s glitch filter. As long as RESET is high, GATE, SS, TIMER and SQTIMER are strapped to V EE  and the supply is cut off. When RESET is released, the chip waits for the interlock conditions before recovering as described in the Operation, Interlock Conditions section and Figure 13c.

4253a-adjf

<!-- image -->

## Circuit Breaker Timing

In Figure 12a, the TIMER capacitor charges at 200 µ A if the SENSE pin exceeds V CB  but V DRN  is less than 5V. If the SENSE pin returns below V CB  before TIMER reaches the VTMRH  threshold,  TIMER  is  discharged  by  5 µ A.  In Figure 12b,  when  TIMER  exceeds  V TMRH ,  GATE  pulls down immediately and the chip shuts down. In Figure 12c, multiple momentary faults cause the TIMER capacitor to integrate and reach V TMRH  followed by GATE pull down and  the  chip  shuts  down.  During  chip  shutdown, LTC4253A-ADJ latches TIMER high with a 5 µ A pull-up current source.

## Resetting a Fault Latch

A latched circuit breaker fault of the LTC4253A-ADJ has the benefit of a long cooling time. The latched fault can be reset by pulsing the RESET pin high for &gt;20 µ s to overcome the internal glitch filter as shown in Figure 13b. After the RESET pulse, SS and GATE ramp up without an initial timing cycle provided the interlock conditions are satisfied.

## APPLICATIO S I FOR ATIO W U U U

<!-- image -->

(12a) Momentary Circuit Breaker Fault

<!-- image -->

<!-- image -->

(12c) Multiple Circuit Breaker Fault

Figure 12. Circuit Breaker Timing Behavior (All Waveforms are Referenced to V EE )

## Analog Current Limit and Fast Current Limit

In Figure 14a, when SENSE exceeds V ACL , GATE is regulated  by  the  analog  current  limit  amplifier  loop.  When SENSE drops below V ACL , GATE is allowed to pull up. In Figure 14b, when a severe fault occurs, SENSE exceeds VFCL  and GATE immediately pulls down until the analog current amplifier establishes control. If the severe fault causes V OUT  to exceed V DRNCL , the DRAIN pin is clamped at V DRNCL . I DRN  flows into the DRAIN pin and is multiplied by 8. This extra current is added to the TIMER pull-up current  of  200 µ A.  This  accelerated  TIMER  current  of (200 µ A + 8 · I DRN )  produces  a  shorter  circuit  breaker  fault delay.  Careful  selection  of  C T ,  R D   and  MOSFET  helps prevent SOA damage in a low impedance fault condition.

## Soft-Start

If SEL is floated high and the SS pin is not connected, this pin defaults to a linear voltage ramp, from 0V to 1.4V in about 200 µ s at GATE start-up, as shown in Figure 15a. If a soft-start capacitor, C SS ,  is  connected to this SS pin, the soft-start response is modified from a linear ramp to an RC response (Equation 8), as shown in Figure 15b. This feature allows load current to slowly ramp-up at GATE start-up. Soft-start is initiated at time point 3 by a TIMER transition from V TMRH  to V TMRL  (time points 1 and 2), by the OVL pin falling below the V OVLO  threshold after an OV condition, or by the RESET pin falling &lt; 0.8V after a Reset condition. When the SS pin is below 0.2V, the analog current limit amplifier keeps GATE low. Above 0.2V, GATE is released and 50 µ A ramps up the compensation network and GATE capacitance at time point 4. Meanwhile, the SS pin voltage continues to ramp up. When GATE reaches the MOSFET's threshold, the MOSFET begins to conduct.  Due  to  the  MOSFET's  high  g m ,  the  MOSFET current  quickly  reaches  the  soft-start  control  value  of VACL (t) (Equation 7). At time point 6, the GATE voltage is controlled by the current limit amplifier. The soft-start control voltage reaches the circuit breaker voltage, V CB  at time point 7 and the circuit breaker TIMER activates. As the load capacitor nears full charge, load current begins

<!-- image -->

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

Figure 13. Reset Functions (All Waveforms are Referenced to V EE )

<!-- image -->

4253a-adjf

<!-- image -->

## APPLICATIO S I FOR ATIO W U U U

Figure 14. Current Limit Behavior (All Waveforms are Referenced to V EE )

<!-- image -->

Figure 15. Soft-Start Timing (All Waveforms are Referenced to V EE )

<!-- image -->

to decline below V ACL (t). The current limit loop shuts off and GATE releases at time point 8. At time point 9, SENSE voltage falls below V CB  and TIMER deactivates.

A third Soft-Start mode is shown in Figure 15c. The SEL pin is tied low and a soft-start capacitor, C SS , is  connected to the SS pin. The behavior is similar to Figure 15b until time point 4 when GATE is released and starts to ramp up. Instead of continuing its ramp-up as in mode two, the SS

<!-- image -->

pin voltage is servoed at a voltage that is just above 0.2V (20 · V OS ) to keep the current limit amplifier off and the GATE ramping up freely. At time point 5, GATE ramps past the external MOSFET's threshold and inrush current starts to flow. At time point 6, V SENSE  goes above V ACL  (t) and the servo on SS is released while the GATE voltage is controlled by the current limit amplifier with V ACL  (t) ramping up  from  near  zero.  The  result  is  a  current  profile  (as

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

reflected in V SENSE ) that ramps up smoothly from near zero. V SENSE  does not show a large kink as in Figure 15b when V ACL  (t) already has a substantial offset from zero at time point 6. SEL tied low chooses this SS servo mode during soft-start while SEL set high allows the SS pin to do an open-loop ramp-up as in Figures 15a and 15b. The stability of the SS servo loop requires a C SS  &gt; 5nF.

Large values of C SS  can cause premature circuit breaker time-out as V ACL (t) may marginally exceed the V CB  potential during the circuit breaker delay. The load capacitor is unable to achieve full charge in one GATE start-up cycle. A more serious side effect of a large C SS  value is that SOA duration  may  be  exceeded  during  soft-start  into  a  low impedance load. A soft-start voltage below V CB  will not activate the circuit breaker TIMER.

## Power Limit Circuit Breaker

Figure  16  shows  the  LTC4253A-ADJ  in  a  power  limit circuit breaking application. The SENSE pin is modulated by board voltage V SUPPLY . The zener voltage, V Z  of D1, is set  to  be  the  same  as  the  lowest  operating  voltage, VSUPPLY(MIN) = 43V. If the goal is to have the high supply operating  voltage,  V SUPPLY(MAX)   =  71V  give  the  same power as available at V SUPPLY(MIN) , then resistors R4 and R5 are selected by:

<!-- formula-not-decoded -->

If R5 is 22 Ω , then R4 is 31.6k. The peak circuit breaker power limit is:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The peak power at the fault current limit occurs at the supply  overvoltage  threshold.  The  fault  current  limited power is:

<!-- formula-not-decoded -->

Figure 16. Power Limit Circuit Breaker Application

<!-- image -->

4253a-adjf

<!-- image -->

## PACKAGE DESCRIPTIO U

GN Package

## 20-Lead Plastic SSOP (Narrow .150 Inch)

(Reference LTC DWG # 05-08-1641)

UF Package

<!-- image -->

20-Lead Plastic QFN (4mm × 4mm)

(Reference LTC DWG # 05-08-1710)

<!-- image -->

RECOMMENDED SOLDER PAD PITCH AND DIMENSIONS

## NOTE:

1. DRAWING IS PROPOSED TO BE MADE A JEDEC PACKAGE OUTLINE MO-220 VARIATION (WGGD-1)-TO BE APPROVED
2. DRAWING NOT TO SCALE
3. ALL DIMENSIONS ARE IN MILLIMETERS
4. DIMENSIONS OF EXPOSED PAD ON BOTTOM OF PACKAGE DO NOT INCLUDE MOLD FLASH. MOLD FLASH, IF PRESENT, SHALL NOT EXCEED 0.15mm ON ANY SIDE
5. EXPOSED PAD SHALL BE SOLDER PLATED

6. SHADED AREA IS ONLY A REFERENCE FOR PIN 1 LOCATION

ON THE TOP AND BOTTOM OF PACKAGE

<!-- image -->

4253a-adjf

## APPLICATIO S I FOR ATIO W U U U

## Circuit Breaker with Foldback Current Limit

Figure 17 shows the LTC4253A-ADJ in a foldback current limit application. When V OUT  is shorted to the -48V RTN supply, current flows through resistors R4 and R5. This results in a voltage drop across R5 and a corresponding reduction in voltage drop across the sense resistor, R S , as the ACL amplifier servos the sense voltage between the SENSE and V EE  pins to about 60mV. The short-circuit current through R S  reduces as the V OUT  voltage increases during an output short-circuit condition. Without foldback current limiting resistor R5, the current is limited to 3A during  analog  current  limit.  With  R5,  the  short-circuit current is limited to 0.5A when V OUT  is shorted to 71V.

Figure 17. -48V/2.5A Application with Foldback Current Limiting and Transistor Enabled Sequencing Without Feedback

<!-- image -->

## RELATED PARTS

| PART NUMBER | DESCRIPTION | COMMENTS |
| - | - | - |
| LT1640AH/LT1640AL | Negative High Voltage Hot Swap Controllers in SO-8 | Negative High Voltage Supplies from -10V to -80V |
| LT1641-1/LT1641-2 | Positive High Voltage Hot Swap Controllers in SO-8 | Supplies from 9V to 80V, Autoretry/Latched Off |
| LTC1642 | Fault Protected Hot Swap Controller | 3V to 16.5V, Overvoltage Protection up to 33V |
| LT4250 | -48V Hot Swap Controller | Active Current Limiting, Supplies from -20V to -80V |
| LTC4251/LTC4251-1 LTC4251-2 | -48V Hot Swap Controllers in SOT-23 | Fast Active Current Limiting, Supplies from -15V |
| LTC4252-1/LTC4252-2 LTC4252A-1/LTC4252A-2 | -48V Hot Swap Controllers in MS8/MS10 | Fast Active Current Limiting, Supplies from -15V, Drain Accelerated Response, 1% Accurate UV/OV Thresholds |
| LTC4260 | Positive Voltage Hot Swap Controller with I 2 C Compatible Monitoring | Onboard ADC for Current and Voltage Monitoring, 8.5V to 80V Operation |

4253a-adjf

<!-- image -->

<!-- image -->