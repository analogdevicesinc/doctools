<!-- lastmod 2018-03-19 -->
<!-- image -->

## FEATURES

- ■ Out-of-Phase Controllers Reduce Required Input Capacitance and Power Supply Induced Noise
- ■ OPTI-LOOP ® Compensation Minimizes C OUT
- ■ Dual N-Channel MOSFET Synchronous Drive
- ■ ± 1% Output Voltage Accuracy
- ■ Power Good Output Voltage Monitor
- ■ Phase-Lockable Fixed Frequency 150kHz to 300kHz
- ■ Wide V IN  Range: 3.5V to 36V Operation
- ■ Very Low Dropout Operation: 99% Duty Cycle
- ■ Adjustable Soft-Start Current Ramping
- ■ Foldback Output Current Limiting
- ■ Latched Short-Circuit Shutdown with Defeat Option
- ■ Output Overvoltage Protection
- ■ Remote Output Voltage Sense
- ■ Low Shutdown I Q : 20 µ A
- ■ 5V and 3.3V Standby Regulators
- ■ Selectable Constant Frequency or Burst Mode ® Operation
- ■ Small 28-Lead SSOP Package

## APPLICATIO  S U

- ■ Notebook and Palmtop Computers, PDAs
- ■ Telecom Systems
- ■ Battery-Operated Digital Devices
- ■ DC Power Distribution Systems

## TYPICAL APPLICATIO U

<!-- image -->

## High Efficiency, 2-Phase Synchronous Step-Down Switching Regulator

## DESCRIPTIO U

The LTC ® 1628-SYNC is a high performance dual stepdown  switching  regulator  controller  that  drives  all N-channel synchronous power MOSFET stages. A constant frequency current mode architecture allows phaselockable frequency of up to 300kHz. Power loss and noise due to the ESR of the input capacitors are minimized by operating the two controller output stages out of phase.

OPTI-LOOP compensation allows the transient response to  be  optimized  over  a  wide  range  of  output  capacitance  and ESR values. The precision 0.8V reference and power good output indicator are compatible with future microprocessor generations, and a wide 3.5V to 30V (36V maximum) input supply range encompasses all battery chemistries.

A RUN/SS pin for each controller provides both soft-start and  optional  timed,  short-circuit  shutdown.  Current foldback limits MOSFET dissipation during short-circuit conditions when overcurrent latchoff is disabled. Output overvoltage  protection  circuitry  latches  on  the  bottom MOSFET until V OUT  returns to normal. The FCB mode pin can select among Burst Mode, constant frequency mode and  continuous  inductor  current  mode  or  regulate  a secondary winding.

, LTC and LT are registered trademarks of Linear Technology Corporation. Burst Mode and OPTI-LOOP are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners. Protected by U.S. Patents, including 5481178, 5929620, 6177787, 6144194, 6100678, 5408150, 6580258, 6304066, 5705919.

Figure 1. High Efficiency Dual 5V/3.3V Step-Down Converter

<!-- image -->

1628syncfa

## ABSOLUTE    AXI   U    RATI  GS W W W U

## (Note 1)

| Input Supply Voltage (V IN | ).........................36V to -0.3V |
| - | - |
| Top Side Driver Voltages (BOOST1, BOOST2)...................................42V | to -0.3V |
| Switch Voltage (SW1, SW2) | .........................36V to -5V |
| INTV CC, EXTV CC , RUN/SS1, RUN/SS2, | (BOOST1-SW1), |
| (BOOST2-SW2), PGOOD .............................7V SENSE1 + , SENSE2 + , SENSE1 - , SENSE2 - Voltages........................ | to -0.3V (1.1)INTV CC to -0.3V INTV to |
| PLLIN, PLLFLTR, FCB, Voltage I I , V , V | ............ CC -0.3V |
| Voltages | ...2.7V to -0.3V |
| TH1, TH2 OSENSE1 OSENSE2 Peak Output Current <10 µ s (TG1, TG2, | BG1, BG2) ... 3A |
| INTV Peak Output Current | ................................ |
| CC | 50mA |
| Operating Temperature Range LTC1628CG-SYNC................................... | 0 ° C to 85 ° C -40 ° |
| LTC1628IG-SYNC............................... | C to 85 ° C |
| Junction Temperature (Note | 2).............................125 ° C ° ° |
| Storage Temperature Range Lead Temperature (Soldering, 10 | ................. -65 C to 150 C sec)..................300 ° C |

## PACKAGE/ORDER I  FOR   ATIO U U W

<!-- image -->

Consult LTC Marketing for parts specified with wider operating temperature ranges.

The ● denotes the specifications which apply over the full operating temperature range, otherwise specifications are at T A  = 25 ° C. V IN  = 15V, V RUN/SS1, 2  = 5V unless otherwise noted. ELECTRICAL CHARACTERISTICS

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| Main Control Loops | Main Control Loops | Main Control Loops | Main Control Loops | Main Control Loops | Main Control Loops | Main Control Loops | Main Control Loops |
| V OSENSE1, 2 | Regulated Feedback Voltage | (Note 3); I TH1, 2 Voltage = 1.2V | ● | 0.792 | 0.800 | 0.808 | V |
| I VOSENSE1, 2 | Feedback Current | (Note 3) |  |  | -5 | -50 | nA |
| V REFLNREG | Reference Voltage Line Regulation | V IN = 3.6V to 30V (Note 3) |  |  | 0.002 | 0.02 | %/V |
| V LOADREG | Output Voltage Load Regulation | (Note 3) Measured in Servo Loop; ∆ I TH Voltage = 1.2V to 0.7V Measured in Servo Loop; ∆ I TH Voltage = 1.2V to 2.0V | ● ● |  | 0.1 -0.1 | 0.5 -0.5 | % % |
| g m1, 2 | Transconductance Amplifier g m | I TH1, 2 = 1.2V; Sink/Source 5uA; (Note 3) |  |  | 1.3 |  | mmho |
| g mGBW1, 2 | Transconductance Amplifier GBW | I TH1, 2 = 1.2V; (Note 3) |  |  | 3 |  | MHz |
| I Q | Input DC Supply Current Normal Mode Shutdown | (Note 4) V IN = 15V; EXTV CC Tied to V OUT1 ; V OUT1 = 5V V RUN/SS1, 2 = 0V, V STBYMD = Open; |  |  | 350 20 | 35 | µ A µ A |
| V FCB | Forced Continuous Threshold |  | ● | 0.76 | 0.800 | 0.84 | V |
| I FCB | Forced Continuous Pin Current | V FCB = 0.85V |  | -0.30 | -0.18 | -0.1 | µ A |
| V BINHIBIT | Burst Inhibit (Constant Frequency) Threshold | Measured at FCB Pin |  |  | 4.3 | 4.8 | V |

1628syncfa

<!-- image -->

## ELECTRICAL CHARACTERISTICS

The ● denotes the specifications which apply over the full operating ° C. V IN  = 15V, V RUN/SS1, 2  = 5V unless otherwise noted.

temperature range, otherwise specifications are at T A  = 25

| SYMBOL | PARAMETER | CONDITIONS |  | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - | - |
| UVLO | Undervoltage Lockout | V IN Ramping Down | ● |  | 3.5 | 4 | V |
| V OVL | Feedback Overvoltage Lockout | Measured at V OSENSE1, 2 | ● | 0.84 | 0.86 | 0.88 | V |
| I SENSE | Sense Pins Total Source Current | (Each Channel); V SENSE1 - , 2 - = V SENSE1 + , 2 + = |  | -85 | -60 |  | µ A |
| DF MAX | Maximum Duty Factor | In Dropout |  | 98 | 99.4 |  | % |
| I RUN/SS1, 2 | Soft-Start Charge Current | V RUN/SS1, 2 = 1.9V |  | 0.5 | 1.2 |  | µ A |
| V RUN/SS1, 2 ON | RUN/SS Pin ON Threshold | V RUN/SS1, V RUN/SS2 Rising |  | 1.0 | 1.5 | 1.9 | V |
| V RUN/SS1, 2 LT | RUN/SS Pin Latchoff Arming Threshold | V RUN/SS1, V RUN/SS2 Rising from 3V |  |  | 4.1 | 4.5 | V |
| I SCL1, 2 | RUN/SS Discharge Current | Soft Short Condition V OSENSE1, 2 = 0.5V; V RUN/SS1, 2 = 4.5V |  | 0.5 | 2 | 4 | µ A |
| I SDLHO | Shutdown Latch Disable Current | V OSENSE1, 2 = 0.5V |  |  | 1.6 | 5 | µ A |
| V SENSE(MAX) | Maximum Current Sense Threshold | V OSENSE1, 2 = 0.7V,V SENSE1 - , 2 - = 5V V OSENSE1, 2 = 0.7V,V SENSE1 - , 2 - = 5V | ● | 65 62 | 75 75 | 85 88 | mV mV |
| TG1, 2 t r TG1, 2 t f | TG Transition Time: Rise Time Fall Time | (Note 5) C LOAD = 3300pF C LOAD = 3300pF |  |  | 50 50 | 90 90 | ns ns |
| BG1, 2 t r BG1, 2 t f | BG Transition Time: Rise Time Fall Time | (Note 5) C LOAD = 3300pF C LOAD = 3300pF |  |  | 40 40 | 90 80 | ns ns |
| TG/BG t 1D | Top Gate Off to Bottom Gate On Delay Synchronous Switch-On Delay Time | C LOAD = 3300pF Each Driver |  |  | 90 |  | ns |
| BG/TG t 2D | Bottom Gate Off to Top Gate On Delay Top Switch-On Delay Time | C LOAD = 3300pF Each Driver |  |  | 90 |  | ns |
| t ON(MIN) | Minimum On-Time | Tested with a Square Wave (Note 6) |  |  | 180 |  | ns |
| INTV CC Linear Regulator | INTV CC Linear Regulator |  |  |  |  |  |  |
| V INTVCC | Internal V CC Voltage | 6V < V IN < 30V, V EXTVCC = 4V |  | 4.8 | 5.0 | 5.2 | V |
| V LDO INT | INTV CC Load Regulation | I CC = 0 to 20mA, V EXTVCC = 4V |  |  | 0.2 | 1.0 | % |
| V LDO EXT | EXTV CC Voltage Drop | I CC = 20mA, V EXTVCC = 5V |  |  | 80 | 160 | mV |
| V EXTVCC | EXTV CC Switchover Voltage | I CC = 20mA, EXTV CC Ramping Positive | ● | 4.5 | 4.7 |  | V |
| V LDOHYS | EXTV CC Hysteresis |  |  |  | 0.2 |  | V |
| Oscillator and Phase-Locked Loop | Oscillator and Phase-Locked Loop |  |  |  |  |  |  |
| f NOM | Nominal Frequency | V PLLFLTR = 1.2V |  | 190 | 220 | 250 | kHz |
| f LOW | Lowest Frequency | V PLLFLTR = 0V |  | 120 | 140 | 160 | kHz |
| f HIGH | Highest Frequency | V PLLFLTR ≥ 2.4V |  | 280 | 310 | 360 | kHz |
| R PLLIN | PLLIN Input Resistance |  |  |  | 50 |  | k Ω |
| I PLLFLTR | Phase Detector Output Current Sinking Capability Sourcing Capability | f PLLIN < f OSC f PLLIN > f OSC |  |  | -15 15 |  | µ A µ A |
| 3.3V Linear Regulator | 3.3V Linear Regulator |  |  |  |  |  |  |
| V 3.3OUT | 3.3V Regulator Output Voltage | No Load | ● | 3.25 | 3.35 | 3.45 | V |
| V 3.3IL | 3.3V Regulator Load Regulation | I 3.3 = 0 to 10mA |  |  | 0.5 | 2 | % |
| V 3.3VL | 3.3V Regulator Line Regulation | 6V < V IN < 30V |  |  | 0.05 | 0.2 | % |
| I 3.3LEAK | Leakage Current of 3.3V Regulator in Shutdown | V RUN/SS1, 2 = 0V, V IN = 30V | ● |  | 10 | 50 | µ A |

1628syncfa

<!-- image -->

## ELECTRICAL CHARACTERISTICS

The ● denotes the specifications which apply over the full operating temperature range, otherwise specifications are at T A  = 25 ° C. V IN  = 15V, V RUN/SS1, 2  = 5V unless otherwise noted.

| SYMBOL | PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - | - |
| PGOOD Output | PGOOD Output | PGOOD Output | PGOOD Output | PGOOD Output | PGOOD Output | PGOOD Output |
| V PGL | PGOOD Voltage Low | I PGOOD = 2mA |  | 0.1 | 0.3 | V |
| I PGOOD | PGOOD Leakage Current | V PGOOD = 5V |  |  | ± 1 | µ A |
| V PG | PGOOD Trip Level, Either Controller | V OSENSE with Respect to Set Output Voltage V OSENSE Ramping Negative V OSENSE Ramping Positive | -6 6 | -7.5 7.5 | -9.5 9.5 | % % |

Note 1: Absolute Maximum Ratings are those values beyond which the life of a device may be impaired.

Note 2: T J  is calculated from the ambient temperature T A  and power dissipation P D  according to the following formulas:

LTC1628-SYNC: T J  = T A  + (P D  · 95 ° C/W)

Note 3: The LTC1628-SYNC is tested in a feedback loop that servos VITH1,2  to a specified voltage and measures the resultant V OSENSE1, 2.

Note 4: Dynamic supply current is higher due to the gate charge being delivered at the switching frequency. See Applications Information.

Note 5: Rise and fall times are measured using 10% and 90% levels. Delay times are measured using 50% levels.

Note 6: The minimum on-time condition is specified for an inductor peak-to-peak ripple current ≥ 40% of I MAX  (see minimum on-time considerations in the Applications Information section).

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

Efficiency vs Output Current and Mode (Figure 14)

<!-- image -->

1628 G01

Supply Current vs Input Voltage and Mode (Figure 14)

<!-- image -->

1628 G04

Efficiency vs Output Current (Figure 14)

<!-- image -->

1628 G02

<!-- image -->

1628 G05

Efficiency vs Input Voltage (Figure 14)

<!-- image -->

1628 G03

INTV CC  and EXTV CC  Switch Voltage vs Temperature

<!-- image -->

1628 G06

1628syncfa

<!-- image -->

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

Maximum Current Sense Threshold vs V RUN/SS  (Soft-Start)

<!-- image -->

1628 G10

<!-- image -->

1628 G13

<!-- image -->

<!-- image -->

Maximum Current Sense Threshold vs Sense Common Mode Voltage

<!-- image -->

1628 G11

<!-- image -->

Maximum Current Sense Threshold vs Percent of Nominal Output Voltage (Foldback)

<!-- image -->

Current Sense Threshold vs I TH  Voltage

<!-- image -->

SENSE Pins Total Source Current

<!-- image -->

1628syncfa

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

<!-- image -->

Soft-Start Up (Figure 14)

<!-- image -->

## Input Source/Capacitor Instantaneous Current (Figure 14)

I

IN

2A/DIV

VIN

200mV/DIV

VSW1

10V/DIV

VSW2

10V/DIV

<!-- image -->

## Dropout Voltage vs Output Current (Figure 14)

<!-- image -->

1628 G18

Load Step (Figure 14)

VOUT

200mV/DIV

I OUT

2A/DIV

VOUT

20mV/DIV

I OUT 0.5A/DIV

<!-- image -->

VIN  = 15V

20

µ

VOUT  = 5V

LOAD STEP = 0A TO 3A

Burst Mode OPERATION

## Burst Mode Operation (Figure 14)

<!-- image -->

VIN  = 15V

VOUT  = 5V

VFCB  = OPEN

I OUT  = 20mA

10

s/DIV

1628 G23

µ

VIN  = 15V

VOUT  = 5V

I OUT5  = I OUT3.3  = 2A

<!-- image -->

Load Step (Figure 14)

<!-- image -->

## Constant Frequency (Burst Inhibit) Operation (Figure 14)

VOUT 20mV/DIV

I OUT 0.5A/DIV

<!-- image -->

1628syncfa

<!-- image -->

## TYPICAL PERFOR   A  CE CHARACTERISTICS U W

Current Sense Pin Input Current vs Temperature

<!-- image -->

1628 G26

Undervoltage Lockout vs Temperature

<!-- image -->

<!-- image -->

EXTVCC Switch Resistance vs Temperature

<!-- image -->

1628 G27

Oscillator Frequency vs Temperature

<!-- image -->

Shutdown Latch Thresholds vs Temperature

<!-- image -->

1628 G28

## U U U PI   FU  CTIO  S

RUN/SS1, RUN/SS2 (Pins 1, 15): Combination of softstart,  run  control  inputs  and  short-circuit  detection  timers. A capacitor to ground at each of these pins sets the ramp time to full output current. Forcing either of these pins back below 1.0V causes the IC to shut down the circuitry required for  that  particular  controller.  Latchoff  overcurrent protection is also invoked via this pin as described in the Applications Information section.

- SENSE1 + , SENSE2 +  (Pins 2, 14): The  (+)  Input  to  the Differential Current Comparators. The I th  pin voltage and controlled offsets between the SENSE and SENSE +  pins in conjunction with R SENSE  set the current trip threshold.
- SENSE1 - , SENSE2 -  (Pins 3, 13): The  (-)  Input  to  the Differential Current Comparators.
- VOSENSE1 , V OSENSE2  (Pins 4, 12): Receives the remotelysensed  feedback  voltage  for  each  controller  from  an external resistive divider across the output.
- PLLFLTR  (Pin  5): The  Phase-Locked  Loop's  Lowpass Filter  is  Tied  to  This  Pin.  Alternatively,  this  pin  can  be driven  with  an  AC  or  DC  voltage  source  to  vary  the frequency of the internal oscillator.
- PLLIN (Pin 6): External Synchronization Input to Phase Detector. This pin is internally terminated to SGND with 50k Ω . The phase-locked loop will force the rising top gate signal of controller 1 to be synchronized with the rising edge of the PLLIN signal.
- FCB (Pin 7): Forced Continuous Control Input. This input acts on both controllers and is normally used to regulate a  secondary winding. Pulling this pin below 0.8V will force continuous synchronous operation. Do not leave this pin floating.
- I TH1, I TH2  (Pins 8, 11): Error Amplifier Output and Switching Regulator Compensation Point. Each associated channels'  current  comparator  trip  point  increases  with  this control voltage.
- SGND (Pin 9): Small Signal Ground common to both controllers, must be routed separately from high current grounds  to  the  common  (-)  terminals  of  the  C OUT capacitors.
- 3.3V OUT  (Pin 10): Output of a linear regulator capable of supplying 10mA DC with peak currents as high as 50mA.
- PGND  (Pin  20): Driver  Power  Ground.  Connects  to  the sources of bottom (synchronous) N-channel MOSFETs, anodes of the Schottky rectifiers and the (-) terminal(s) of C IN .
- INTV CC   (Pin  21): Output  of  the  Internal  5V  Linear  Low Dropout Regulator and the EXTV CC  Switch. The driver and control circuits are powered from this voltage source. Must be decoupled to power ground with a minimum of 4.7 µ F tantalum or other low ESR capacitor.
- EXTVCC   (Pin  22): External  Power  Input  to  an  Internal Switch  Connected  to  INTV CC .  This  switch  closes  and supplies V CC  power, bypassing the internal   low dropout regulator,  whenever  EXTV CC   is  higher  than  4.7V.  See EXTVCC  connection in Applications section. Do not exceed 7V on this pin.
- BG1, BG2 (Pins 23, 19): High Current Gate Drives for Bottom  (Synchronous)  N-Channel  MOSFETs.  Voltage swing at these pins is from ground to INTV CC .
- VIN  (Pin 24): Main Supply Pin. A bypass capacitor should be tied between this pin and the signal ground pin.
- BOOST1, BOOST2 (Pins 25, 18): Bootstrapped Supplies to the Top Side Floating Drivers. Capacitors are connected between the boost and switch pins and Schottky diodes are  tied    between  the  boost  and  INTV CC pins.  Voltage  swing at the boost pins is from INTV CC   to (V IN + INTV CC ).
- SW1, SW2 (Pins 26, 17): Switch Node Connections to Inductors. Voltage swing at these pins is from a Schottky diode (external) voltage drop below ground to V IN .
- TG1, TG2 (Pins 27, 16): High Current Gate Drives for Top N-Channel MOSFETs. These are the outputs of floating drivers  with  a  voltage  swing  equal  to  INTV CC -  0.5V superimposed on the switch node voltage SW.
- PGOOD (Pin 28): Open-Drain Logic Output. PGOOD is pulled to ground when the voltage on either V OSENSE  pin is not within ± 7.5% of its set point.

<!-- image -->

## FU  CTIO  AL DIAGRA U U W

Figure 2

<!-- image -->

The peak inductor current at which I 1  resets the RS latch is controlled by the voltage on the I TH  pin, which is the output of each error amplifier EA. The V OSENSE  pin receives the  voltage  feedback  signal,  which  is  compared  to  the internal reference voltage by the EA. When the load current increases, it causes a slight decrease in V OSENSE  relative to the 0.8V reference, which in turn causes the I TH  voltage to

1628syncfa

<!-- image -->

9

## (Refer to Functional Diagram) OPERATIO U

## Main Control Loop

The LTC1628-SYNC uses a constant frequency, current mode  step-down  architecture  with  the  two  controller channels  operating  180  degrees  out  of  phase.  During normal operation, each top MOSFET is turned on when the clock for that channel sets the RS latch, and turned off when the main current comparator, I 1 , resets the RS latch.

<!-- image -->

## (Refer to Functional Diagram) OPERATIO U

increase until the average inductor current matches the new load current. After the top MOSFET has turned off, the bottom  MOSFET  is  turned  on  until  either  the  inductor current starts to reverse, as indicated by current comparator I 2 , or the beginning of the next cycle.

The top MOSFET drivers are biased from floating bootstrap capacitor C B , which normally is recharged during each off cycle through an external diode when the top MOSFET turns off. As V IN  decreases to a voltage close to VOUT , the loop may enter dropout and attempt to turn on the top MOSFET continuously. The dropout detector detects this and forces the top MOSFET off for about 400ns every tenth cycle to allow C B  to recharge.

The main control loop is shut down by pulling the RUN/SS pin  low.  Releasing  RUN/SS  allows  an  internal  1.2 µ A current source to charge soft-start capacitor C SS . When CSS   reaches  1.5V,  the  main  control  loop  is  enabled  with  the I TH   voltage  clamped  at  approximately  30%  of  its  maximum value. As C SS  continues to charge, the I TH  pin voltage is gradually  released  allowing  normal,  full-current  operation.  When  both  RUN/SS1  and  RUN/SS2  are  low,  all LTC1628-SYNC  controller  functions  are  shut  down, including the 5V and 3.3V regulators.

## Low Current Operation

The FCB pin is a multifunction pin providing two functions: 1) to provide regulation for a secondary winding by temporarily  forcing  continuous  PWM  operation  on both controllers; and 2) select between  two modes of low current operation. When the FCB pin voltage is below 0.8V,  the  controller  forces  continuous  PWM  current mode  operation.  In  this  mode,  the  top  and  bottom MOSFETs are alternately turned on to maintain the output voltage  independent  of  direction  of  inductor  current. When the FCB pin is below V INTVCC - 2V but greater than 0.8V, the controller enters Burst Mode operation. Burst Mode operation sets a minimum output current level before inhibiting  the  top  switch  and  turns  off  the  synchronous MOSFET(s) when the inductor current goes negative. This combination of requirements will, at low currents, force the I TH  pin below a voltage threshold that will temporarily inhibit turn-on of both output MOSFETs until the output voltage drops. There is 60mV of hysteresis in the burst comparator B tied to the I TH pin.  This  hysteresis produces output signals to the MOSFETs that turn them on  for  several  cycles,  followed  by  a  variable  'sleep' interval depending upon the load current. The resultant output voltage ripple is held to a very small value by having the hysteretic comparator after the error amplifier gain block.

## Frequency Synchronization

The phase-locked loop allows the internal oscillator to be synchronized to an external source via the PLLIN pin. The output of the phase detector at the PLLFLTR pin is also the DC frequency control input of the oscillator that operates over a 140kHz to 310kHz range corresponding to a DC voltage input from 0V to 2.4V. When locked, the PLL aligns the turn on of the top MOSFET to the rising edge of the synchronizing  signal.  When  PLLIN  is  left  open,  the  PLLFLTR pin goes low, forcing the oscillator to  minimum frequency.

## Continuous Current (PWM) Operation

Tying the FCB pin to ground will force continuous current operation. This is the least efficient operating mode, but may be desirable in certain applications. The output can source or sink current in this mode. When sinking current while  in  forced  continuous  operation,  current  will  be forced back into the main power supply potentially boosting  the  input  supply  to  dangerous  voltage  levelsBEWARE!

## INTV CC /EXTV CC  Power

Power for the top and bottom MOSFET drivers and most other internal  circuitry  is  derived  from  the  INTV CC pin. When the EXTV CC   pin  is  left  open,  an  internal  5V  low dropout linear regulator supplies INTV CC  power. If EXTV CC is taken above 4.7V, the 5V regulator is turned off and an internal switch is turned on connecting EXTV CC  to INTV CC . This allows the INTV CC  power to be derived from a high efficiency external source such as the output of the regulator itself or a secondary winding, as described in the Applications Information section.

<!-- image -->

## (Refer to Functional Diagram) OPERATIO U

## Output Overvoltage Protection

An overvoltage comparator, OV, guards against transient overshoots (&gt;7.5%) as well as other more serious conditions that may overvoltage the output. In this case, the top MOSFET is turned off and the bottom MOSFET is turned on until the overvoltage condition is cleared.

## Power Good (PGOOD) Pin

The PGOOD pin is connected to an open drain of an internal MOSFET. The MOSFET turns on and pulls the pin low when either output is not within ± 7.5% of the nominal output level  as  determined  by  the  resistive  feedback  divider. When  both  outputs  meet  the ± 7.5%  requirement,  the MOSFET is turned off within 10 µ s and the pin is allowed to be pulled up by an external resistor to a source of up to 7V.

## Foldback Current, Short-Circuit Detection and Short-Circuit Latchoff

The RUN/SS capacitors are used initially to limit the  inrush current of each switching regulator. After the controller has been started and been given adequate time to charge up the output capacitors and provide full load current, the RUN/SS  capacitor  is  used  in  a  short-circuit  time-out circuit. If the output voltage falls to less than 70% of its nominal  output  voltage,  the  RUN/SS  capacitor  begins discharging on the assumption that the output is in an overcurrent and/or short-circuit condition. If the condition lasts for a long enough period as determined by the size of the RUN/SS capacitor, the controller will be shut down until the RUN/SS pin(s) voltage(s) are recycled. This built-in latchoff can be overridden by providing a &gt;5 µ A pull-up at a compliance of 5V to the RUN/SS pin(s). This current shortens the soft start period but also prevents net discharge of the RUN/SS capacitor(s) during an overcurrent and/or short-circuit condition. Foldback current limiting is also activated when the output voltage falls below 70% of its nominal level whether or not the shortcircuit latchoff circuit is enabled. Even if a short is present and the short-circuit latchoff is not enabled, a safe, low output current is provided due to internal current foldback and actual power wasted is low due to the efficient nature of the current mode switching regulator.

<!-- image -->

## THEORY AND BENEFITS OF 2-PHASE OPERATION

The LTC1628-SYNC dual high efficiency DC/DC controller brings the considerable benefits of 2-phase operation to portable applications for the first time. Notebook computers, PDAs, handheld terminals and automotive electronics will all benefit from the lower input filtering requirement, reduced electromagnetic interference (EMI) and increased efficiency associated with 2-phase operation.

Why the need for 2-phase operation? Up until the LTC1628 family, constant-frequency dual switching regulators operated both channels in phase (i.e., single-phase operation). This means that both switches turned on at the same time, causing current pulses of up to twice the amplitude of  those  for  one  regulator  to  be  drawn  from  the  input capacitor  and  battery.  These  large  amplitude  current  pulses increased the total RMS current flowing from the input capacitor,  requiring  the  use  of  more  expensive  input capacitors and increasing both EMI and losses in the input capacitor and battery.

With 2-phase operation, the two channels of the dualswitching  regulator  are  operated  180  degrees  out  of phase.  This  effectively  interleaves  the  current  pulses drawn by the switches, greatly reducing the overlap time where they add together. The result is a significant reduction in total RMS input current, which in turn allows less expensive input capacitors to be used, reduces shielding requirements for EMI and improves real world operating efficiency.

Figure 3 compares the input waveforms for a representative  single-phase  dual  switching  regulator  to  the  new LTC1628-SYNC  2-phase  dual  switching  regulator.  An actual measurement of the RMS input current under these conditions  shows  that  2-phase  operation  dropped  the input current from 2.53A RMS  to 1.55A RMS . While this is an impressive reduction in itself, remember that the power losses are proportional to I RMS 2 , meaning that the actual power wasted is reduced by a factor of 2.66. The reduced input ripple voltage also means less power is lost in the input power path, which could include batteries, switches, trace/connector resistances and protection circuitry. Improvements  in  both  conducted  and  radiated  EMI  also directly  accrue  as  a  result  of  the  reduced  RMS  input current and voltage.

1628syncfa

## OPERATIO U

## (Refer to Functional Diagram)

Figure 3. Input Waveforms Comparing Single-Phase (a) and 2-Phase (b) Operation for Dual Switching Regulators Converting 12V to 5V and 3.3V at 3A Each. The Reduced Input Ripple with the LTC1628-SYNC 2-Phase Regulator Allows Less Expensive Input Capacitors, Reduces Shielding Requirements for EMI and Improves Efficiency

<!-- image -->

Of course, the improvement afforded by 2-phase operation is a function of the dual switching regulator's relative duty cycles which, in turn, are dependent upon the input voltage V IN  (Duty Cycle = V OUT /V IN ). Figure 4 shows how the RMS input current varies for single-phase and 2-phase operation for 3.3V and 5V regulators over a wide input voltage range.

It  can  readily  be  seen  that  the  advantages  of  2-phase operation are not just limited to a narrow operating range, but in fact extend over a wide region. A good rule of thumb for most applications is that 2-phase operation will reduce the input  capacitor  requirement  to  that  for  just  one  channel operating at maximum current and 50% duty cycle.

A  final  question:  If  2-phase  operation  offers  such  an advantage over single-phase operation for dual switching regulators, why hasn't it been done before? The answer is that,  while  simple  in  concept,  it  is  hard  to  implement. Constant-frequency  current  mode  switching  regulators require an oscillator derived 'slope compensation' signal to allow stable operation of each regulator at over 50% duty cycle. This signal is relatively easy to derive in singlephase dual switching regulators, but required the development of a new and proprietary technique to allow 2-phase operation. In addition, isolation between the two channels becomes more critical with 2-phase operation because switch transitions in one channel could potentially disrupt the operation of the other channel.

The LTC1628-SYNC is proof that these hurdles have been surmounted. The new device offers unique advantages for the ever-expanding number of high efficiency power supplies required in portable electronics.

Figure 4. RMS Input Current Comparison

<!-- image -->

1628syncfa

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

Figure  1  on  the  first  page  is  a  basic  LTC1628-SYNC application  circuit.  External  component  selection  is  driven by the load requirement, and begins with the selection of RSENSE  and the inductor value. Next, the power MOSFETs and D1 are selected. Finally, C IN  and C OUT  are selected. The  circuit  shown  in  Figure  1  can  be  configured  for operation up to an input voltage of 28V (limited by the external MOSFETs).

## RSENSE  Selection For Output Current

RSENSE  is chosen based on the required output current. The LTC1628-SYNC current comparator has a maximum threshold of 75mV/R SENSE  and an input common mode range of SGND to 1.1(INTV CC ). The current comparator threshold sets the peak of the inductor current, yielding a maximum average output current I MAX  equal to the peak value less half the peak-to-peak ripple current, ∆ I L .

Allowing a margin for variations  in  the  LTC1628-SYNC  and external component values yields:

<!-- formula-not-decoded -->

When using the controller in very low dropout conditions, the maximum output current level will be reduced due to the internal compensation required to meet stability criterion for buck regulators operating at greater than 50% duty factor. A curve is provided to estimate this reduction in peak output current level depending upon the operating duty factor.

## Operating Frequency

The LTC1628-SYNC uses a constant frequency phaselockable architecture with the frequency determined by an internal capacitor. This capacitor is charged by a fixed current plus an additional current which is proportional to the voltage applied to the PLLFLTR pin. Refer to PhaseLocked Loop and Frequency Synchronization in the Applications Information section for additional information.

A graph for the voltage applied to the PLLFLTR pin vs frequency is given in Figure 5. As the operating frequency is  increased  the  gate  charge  losses  will  be  higher,  reducing efficiency (see Efficiency Considerations). The maximum switching frequency is approximately 310kHz.

<!-- image -->

Figure 5. PLLFLTR Pin Voltage vs Frequency

<!-- image -->

## Inductor Value Calculation

The operating frequency and inductor selection are interrelated in that higher operating frequencies allow the use of smaller inductor and capacitor values. So why would anyone ever choose to operate at lower frequencies with larger components? The answer is efficiency. A higher frequency generally results in lower efficiency because of MOSFET  gate  charge  losses.  In  addition  to  this  basic trade-off, the effect of inductor value on ripple current and low current operation must also be considered.

The inductor value has a direct effect on ripple current. The inductor ripple current ∆ I L  decreases with higher inductance or frequency and increases with higher V IN :

<!-- formula-not-decoded -->

Accepting  larger  values  of ∆ I L   allows  the  use  of  low inductances, but results in higher output voltage ripple and greater core losses. A reasonable starting point for setting ripple current is ∆ I L =0.3(I MAX ). The maximum ∆ I L occurs at the maximum input voltage.

## APPLICATIO  S I  FOR   ATIO W U U U

The inductor value also has secondary effects. The transition to Burst Mode operation begins when the average inductor current required results in a peak current below 25% of the current limit determined by R SENSE . Lower inductor values (higher ∆ I L )  will  cause this to occur at lower load currents, which can cause a dip in efficiency in the upper range of low current operation. In Burst Mode operation, lower inductance values will cause the burst frequency to decrease.

## Inductor Core Selection

Once the value for L is known, the type of inductor must be selected. High efficiency converters generally cannot afford  the  core  loss  found  in  low  cost  powdered  iron cores,  forcing  the  use  of  more  expensive  ferrite, molypermalloy, or Kool M µ ® cores. Actual core loss is independent of core size for a fixed inductor value, but it is very dependent on inductance selected. As inductance increases, core losses go down. Unfortunately, increased inductance  requires  more  turns  of  wire  and  therefore copper losses will increase.

Ferrite designs have very low core loss and are preferred at high switching frequencies, so design goals can concentrate on copper loss and preventing saturation. Ferrite core material saturates 'hard,' which means that inductance collapses abruptly when the peak design current is exceeded. This results in an abrupt increase in inductor ripple current and consequent output voltage ripple. Do not allow the core to saturate!

Molypermalloy (from Magnetics, Inc.) is a very good, low loss core material for toroids, but it is  more expensive than ferrite. A reasonable compromise from the same manufacturer  is  Kool  M µ .  Toroids  are  very  space  efficient, especially when you can use several layers of wire. Because  they  generally  lack  a  bobbin,  mounting  is  more difficult.  However, designs for surface mount are available that do not increase the height significantly.

## Power MOSFET and D1 Selection

Two external power MOSFETs must be selected for each controller in the LTC1628-SYNC: One N-channel MOSFET for the top (main) switch, and one N-channel MOSFET for the bottom (synchronous) switch.

The  peak-to-peak  drive  levels  are  set  by  the  INTV CC voltage. This voltage is typically 5V during start-up (see EXTVCC  Pin  Connection).  Consequently,  logic-level threshold MOSFETs must be used in most applications. The  only  exception  is  if  low  input  voltage  is  expected (V IN   &lt;  5V);  then,  sub-logic  level  threshold  MOSFETs (V GS(TH)  &lt; 3V) should be used. Pay close attention to the BVDSS  specification for the MOSFETs as well; most of the logic level MOSFETs are limited to 30V or less.

Selection criteria for the power MOSFETs include the 'ON' resistance  R DS(ON) ,  reverse  transfer  capacitance  C RSS , input  voltage  and  maximum  output  current.  When  the LTC1628-SYNC is operating in continuous mode the duty cycles for the top and bottom MOSFETs are given by:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The  MOSFET  power  dissipations  at  maximum  output current are given by:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where δ is the temperature dependency of R DS(ON)  and k is a constant inversely related to the gate drive current.

Both MOSFETs have I 2 R losses  while  the  topside  N-channel equation includes an additional term for transition losses, which are highest at high input voltages. For V IN  &lt; 20V the high  current  efficiency  generally  improves  with  larger MOSFETs, while for V IN  &gt; 20V the transition losses rapidly increase to the point that the use of a  higher  R DS(ON)  device with lower C RSS  actually provides higher efficiency. The

Kool M µ is a registered trademark of Magnetics, Inc.

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

synchronous MOSFET losses are greatest at high input voltage when the top switch duty factor is low or during a short-circuit when the synchronous switch is on close to 100% of the period.

The term (1+ δ )  is  generally  given  for  a  MOSFET  in  the  form of  a  normalized  R DS(ON)   vs  Temperature  curve,  but δ = 0.005/ ° C can be used as an approximation for low voltage MOSFETs. C RSS  is usually specified in the MOSFET characteristics. The constant k = 1.7 can be used to estimate the contributions of the two terms in the main switch dissipation equation.

The Schottky diode D1 shown in Figure 1 conducts during the dead-time between the conduction of the two power MOSFETs. This prevents the body diode of the bottom MOSFET from turning on, storing charge during the deadtime and requiring a reverse recovery period that could cost as much as 3% in efficiency at high V IN . A 1A to 3A Schottky is generally a good compromise for both regions of operation due to the relatively small average current. Larger diodes result in additional transition losses due to their larger junction capacitance. Schottky diodes should be placed in parallel with the synchronous MOSFETs when operating in pulse-skip or in Burst Mode Operation.

## CIN  and C OUT  Selection

The selection of C IN  is simplified by the multiphase architecture  and  its  impact  on  the  worst-case  RMS  current drawn through the input network (battery/fuse/capacitor). It can be shown that the worst case RMS current occurs when only one controller is operating. The controller with the highest (V OUT )(I OUT ) product needs to be used in the formula below to determine the maximum RMS current requirement. Increasing the output current, drawn from the other out-of-phase controller, will actually decrease the input RMS ripple current from this maximum value (see Figure 4). The out-of-phase technique typically reduces the input capacitor's RMS ripple current by a factor of 30% to 70% when compared to a single phase power supply solution.

The type of input capacitor, value and ESR rating have efficiency effects that need to be considered in the selection  process.  The  capacitance  value  chosen  should  be sufficient  to  store  adequate  charge  to  keep  high  peak battery currents down. 20 µ F to 40 µ F is usually sufficient for a 25W output supply operating at 200kHz. The ESR of the capacitor is important for capacitor power dissipation as well as overall battery efficiency. All of the power (RMS ripple current · ESR) not only heats up the capacitor but wastes power from the battery.

<!-- image -->

Medium voltage (20V to 35V) ceramic, tantalum, OS-CON and switcher-rated electrolytic capacitors can be used as input capacitors, but  each  has  drawbacks:  ceramic  voltage coefficients are very high and may have audible piezoelectric effects; tantalums need to be surge-rated; OS-CONs suffer from higher inductance, larger case size and limited surface-mount applicability; electrolytics' higher ESR and dryout possibility require several to be used. Multiphase systems allow the lowest amount of capacitance overall. As little as one 22 µ F or two to three 10 µ F ceramic capacitors are an ideal choice in a 20W to 35W power supply due to their extremely low ESR. Even though the capacitance at 20V is substantially below their rating at zero-bias, very low  ESR  loss  makes  ceramics  an  ideal  candidate  for highest  efficiency  battery  operated  systems.  Also  consider parallel ceramic and high quality electrolytic capacitors  as  an  effective  means  of  achieving  ESR  and  bulk capacitance goals.

In continuous mode, the source current of the top N-channel MOSFET is a square wave of duty cycle V OUT /V IN . To prevent large voltage transients, a low ESR input capacitor sized  for  the  maximum  RMS  current  of  one  channel mustbe used. The maximum RMS capacitor current is given by:

<!-- formula-not-decoded -->

This  formula  has  a  maximum  at  V IN   =  2V OUT ,  where I RMS  = I OUT /2. This simple worst case condition is commonly used for design because even significant deviations  do  not  offer  much  relief.  Note  that  capacitor manufacturer's ripple current ratings are often based on only 2000 hours of life. This makes it advisable to further derate the capacitor, or to choose a capacitor rated at a higher temperature than required. Several capacitors may also be paralleled to meet size or height requirements in

1628syncfa

## APPLICATIO  S I  FOR   ATIO W U U U

the design. Always consult the manufacturer if there is any question.

The  benefit  of  the  LTC1628-SYNC  multiphase  can  be calculated  by  using  the  equation  above  for  the  higher power controller and then calculating the loss that would have resulted if both controller channels switch on at the same time. The total RMS power lost is lower when both controllers are operating due to the interleaving of current pulses through the input capacitor's ESR. This is why the input  capacitor's  requirement  calculated  above  for  the worst-case controller is adequate for the dual controller design. Remember that input protection fuse resistance, battery resistance and PC board trace resistance losses are also reduced due to the reduced peak currents in a multiphase system. The overall benefit of a multiphase design will only be fully realized when the source impedance of the power supply/battery is included in the efficiency testing. The drains of the two top MOSFETS should be placed within 1cm of each other and share a common CIN (s). Separating the drains and C IN  may produce undesirable voltage and current resonances at V IN .

The selection of C OUT  is driven by the required effective series resistance (ESR). Typically once the ESR requirement is satisfied the capacitance is adequate for filtering. The output ripple ( ∆ VOUT ) is determined by:

<!-- formula-not-decoded -->

Where f = operating frequency, C OUT  = output capacitance, and ∆ I L = ripple current in the inductor. The output ripple is highest at maximum input voltage since ∆ I L  increases with  input  voltage.  With ∆ I L =  0.3I OUT(MAX)   the  output ripple will typically be less than 50mV at max V IN  assuming:

<!-- formula-not-decoded -->

The first condition relates to the ripple current into the ESR of the output capacitance while  the  second  term guarantees that the output capacitance does not significantly discharge during the operating frequency period due to ripple current. The choice of using smaller output capacitance increases the ripple voltage due to the discharging  term  but  can  be  compensated  for  by  using capacitors of very low ESR to maintain the ripple voltage at or below 50mV. The I TH  pin OPTI-LOOP compensation components can be optimized  to  provide  stable,  high performance transient response regardless of the output capacitors selected.

Manufacturers such as Nichicon, United Chemicon and Sanyo can be considered for high performance throughhole  capacitors.  The  OS-CON  semiconductor  dielectric capacitor available from Sanyo has the lowest (ESR)(size) product  of  any  aluminum  electrolytic  at  a  somewhat higher price. An additional ceramic capacitor in parallel with OS-CON capacitors is recommended to reduce the inductance effects.

In  surface  mount  applications  multiple  capacitors  may need to be used in parallel to meet the ESR, RMS current handling and load step requirements of the application. Aluminum electrolytic, dry tantalum and special polymer capacitors are available in surface mount packages. Special polymer surface mount capacitors offer very low ESR but have lower storage capacity per unit volume than other capacitor types. These capacitors offer a very cost-effective output capacitor solution and are an ideal choice when combined with a controller having high loop bandwidth. Tantalum capacitors offer the highest capacitance density and  are  often  used  as  output  capacitors  for  switching regulators having controlled soft-start. Several excellent surge-tested choices are the AVX TPS, AVX TPSV or the KEMET T510 series of surface mount tantalums, available in case heights ranging from 2mm to 4mm. Aluminum electrolytic capacitors can be used in cost-driven applications  providing  that  consideration  is  given  to  ripple  current ratings, temperature and long term reliability. A typical application will require several to many aluminum electrolytic  capacitors in parallel. A combination of the above mentioned capacitors will often result in maximizing performance and minimizing overall cost. Other capacitor types include Nichicon PL series, NEC Neocap, Cornell Dubilier ESRE and Sprague 595D series. Consult manufacturers for other specific recommendations.

1628syncfa

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

## INTV CC  Regulator

An internal P-channel low dropout regulator produces 5V at the INTV CC  pin from the V IN  supply pin. INTV CC  powers the  drivers  and  internal  circuitry  within  the  LTC1628SYNC. The INTV CC  pin regulator can supply a peak current of 50mA and must be bypassed to ground with a minimum of 4.7 µ F tantalum, 10 µ F special polymer, or low ESR type electrolytic capacitor. A 1 µ F ceramic capacitor placed directly adjacent to the INTV CC  and PGND IC pins is highly recommended. Good bypassing is necessary to supply the  high  transient  currents  required  by  the MOSFET gate drivers and to prevent interaction between channels.

Higher input voltage applications in which large MOSFETs are being driven at high frequencies may cause the maximum junction temperature rating for the LTC1628-SYNC to be exceeded. The system supply current is normally dominated by the gate charge current. Additional external loading  of  the  INTV CC   and  3.3V  linear  regulators  also needs to be taken into account for the power dissipation calculations. The total INTV CC  current can be supplied by either the 5V internal linear regulator or by the EXTV CC input pin. When the voltage applied to the EXTV CC  pin is less than 4.7V, all of the INTV CC  current is supplied by the internal 5V linear regulator. Power dissipation for the IC in this case is highest: (V IN )(I INTVCC ), and overall efficiency is  lowered.  The  gate  charge  current  is  dependent  on operating frequency as discussed in the Efficiency Considerations section. The junction temperature can be estimated  by  using  the  equations  given  in  Note  2  of  the Electrical  Characteristics.  For  example,  the  LTC1628-SYNC VIN  current is limited to less than 24mA from a 24V supply when not using the EXTV CC  pin as follows:

<!-- formula-not-decoded -->

Use of the EXTV CC  input pin reduces the junction temperature to:

<!-- formula-not-decoded -->

Dissipation should be calculated to also include any added current drawn from the internal 3.3V linear regulator. To prevent maximum junction temperature from being exceeded, the input supply current must be checked operating in continuous mode at maximum V IN .

<!-- image -->

## EXTVCC  Connection

The LTC1628-SYNC contains an internal P-channel MOSFET switch connected between the EXTV CC  and INTV CC pins.  When  the  voltage  applied  to  EXTV CC rises  above 4.7V, the internal regulator is turned off and the switch closes,  connecting  the  EXTV CC pin  to  the  INTV CC pin thereby  supplying  internal  power.  The  switch  remains closed as long as the voltage applied to EXTV CC  remains above 4.5V. This allows the MOSFET driver and control power to be derived from the output during normal operation (4.7V &lt; V OUT  &lt; 7V) and from the internal regulator when  the  output  is  out  of  regulation  (start-up,  shortcircuit). If more current is required through the EXTV CC switch than is specified, an external Schottky diode can be added between the EXTV CC  and INTV CC  pins. Do not apply greater  than  7V  to  the  EXTV CC   pin  and  ensure  that EXTVCC &lt; V IN .

Significant efficiency gains can be realized by powering INTV CC  from the output, since the V IN  current resulting from the driver and control currents will be scaled by a factor of (Duty Cycle)/(Efficiency). For 5V regulators this supply means connecting the EXTV CC  pin directly to V OUT . However, for  3.3V  and  other  lower  voltage  regulators, additional  circuitry  is  required  to  derive  INTV CC   power from the output.

The following list summarizes the four possible connections for EXTV CC:

1. EXTV CC  Left Open (or Grounded). This will cause INTVCC  to be powered from the internal 5V regulator resulting in an efficiency penalty of up to 10% at high input voltages.
2. EXTV CC  Connected directly to V OUT . This is the normal connection for a 5V regulator and provides the highest efficiency.
3. EXTV CC  Connected to an External supply. If an external supply is available in the 5V to 7V range, it may be used to power EXTV CC  providing it is compatible with the MOSFET gate drive requirements.
4. EXTV CC   Connected to an Output-Derived Boost Network. For 3.3V and other low voltage regulators, efficiency gains can still be realized by connecting EXTV CC  to an

1628syncfa

## APPLICATIO  S I  FOR   ATIO W U U U

output-derived voltage that has been boosted to greater than 4.7V. This can be done with either the inductive boost winding as shown in Figure 6a or the capacitive charge pump  shown  in  Figure  6b.  The  charge  pump  has  the advantage of simple magnetics.

## Topside MOSFET Driver Supply (C B , D B )

External bootstrap capacitors C B  connected to the BOOST pins supply the gate drive voltages for the topside MOSFETs. Capacitor C B  in the functional diagram is charged though external diode D B  from INTV CC  when the SW pin is low. When one of the topside MOSFETs is to be turned on, the driver places the C B  voltage across the gate-source of the  desired  MOSFET.  This  enhances  the  MOSFET  and turns on the topside switch. The switch node voltage, SW, rises to V IN  and the BOOST pin follows. With the topside MOSFET on, the boost voltage is above the input supply: VBOOST  = V IN  + V INTVCC . The value of the boost capacitor CB   needs to be 100 times that of the total input capacitance of the topside MOSFET(s). The reverse breakdown of the external Schottky diode must be greater than V IN(MAX) . When adjusting the gate drive level, the final arbiter is the total input current for the regulator. If a change is made and the input current decreases, then the efficiency has improved. If there is no change in input current, then there is no change in efficiency.

## Output Voltage

The LTC1628-SYNC output voltages are each set by an external feedback resistive divider carefully placed across the  output  capacitor.  The  resultant  feedback  signal  is compared with the internal precision 0.800V voltage reference by the error amplifier. The output voltage is given by the equation:

Figure 6a. Secondary Output Loop &amp; EXTV CC  Connection

<!-- image -->

<!-- formula-not-decoded -->

where R1 and R2 are defined in Figure 2.

## SENSE + /SENSE -  Pins

The common mode input range of the current comparator sense pins is from 0V to (1.1)INTV CC . Continuous linear operation is guaranteed throughout this range allowing output voltage setting from 0.8V to 7.7V, depending upon the voltage applied to EXTV CC . A differential NPN input stage is biased with internal resistors from an internal 2.4V source as shown in the Functional Diagram. This requires that current either be sourced or sunk from the SENSE pins depending on the output voltage. If the output voltage is below 2.4V current will flow out of both SENSE pins to  the  main  output.  The  output  can  be  easily  preloaded by the V OUT resistive divider to compensate for the current comparator's negative input bias current. The maximum current flowing out of each pair of SENSE pins is:

<!-- formula-not-decoded -->

Since V OSENSE  is servoed to the 0.8V reference voltage, we can choose R1 in Figure 2 to have a maximum value to absorb this current.

Figure 6b. Capacitive Charge Pump for EXTV CC

<!-- image -->

1628syncfa

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Regulating an output voltage of 1.8V, the maximum value of R1 should be 32K. Note that for an output voltage above 2.4V, R1 has no maximum value necessary to absorb the sense  currents;  however,  R1  is  still  bounded  by  the VOSENSE  feedback current.

## Soft-Start/Run Function

The RUN/SS1 and RUN/SS2 pins are multipurpose pins that  provide  a  soft-start  function  and  a  means  to  shut down the LTC1628-SYNC. Soft-start reduces the input power source's surge currents by gradually increasing the controller's current limit (proportional to V ITH ). This pin can also be used for power supply sequencing.

An  internal  1.2 µ A  current  source  charges  up  the  C SS capacitor .  When  the  voltage  on  RUN/SS1  (RUN/SS2) reaches 1.5V, the particular controller is permitted to start operating. As the voltage on RUN/SS increases from 1.5V to 3.0V, the internal current limit is increased from 25mV/ RSENSE to 75mV/RSENSE. The output current limit ramps up  slowly,  taking  an  additional  1.25s/ µ F  to  reach  full current. The output current thus ramps up slowly, reducing  the  starting  surge  current  required  from  the  input power supply. If RUN/SS has been pulled all the way to ground there is a delay before starting of approximately:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

By pulling both RUN/SS pins below 1V, the LTC1628SYNC is put into low current shutdown (I Q  = 20 µ A). The RUN/SS pins can be driven directly from logic as shown in Figure 7. Diode D1 in Figure 7 reduces the start delay but allows C SS  to ramp up slowly providing the soft-start function. Each RUN/SS pin has an internal 6V zener clamp (See Functional Diagram).

<!-- image -->

Figure 7. RUN/SS Pin Interfacing

<!-- image -->

## Fault Conditions: Overcurrent Latchoff

The RUN/SS pins also provide the ability to latch off the controller(s) when an overcurrent condition is detected. The RUN/SS capacitor, C SS , is used initially to turn on and limit  the  inrush  current.  After  the  controller  has  been started and been given adequate time to charge up the output capacitor and provide full load current, the RUN/SS capacitor is used for a short-circuit timer. If the regulator's output voltage falls to less than 70% of its nominal value after C SS   reaches 4.1V, C SS  begins discharging on the assumption that the output is in an overcurrent condition. If the condition lasts for a long enough period as determined by the size of the C SS  and the specified discharge current, the controller will be shut down until the RUN/SS pin voltage is recycled. If the overload occurs during startup, the time can be approximated by:

<!-- formula-not-decoded -->

If  the  overload occurs after start-up the voltage on C SS  will begin discharging from the zener clamp voltage:

<!-- formula-not-decoded -->

This built-in overcurrent latchoff can be overridden by providing a pull-up resistor to the RUN/SS pin as shown in Figure 7. This resistance shortens the soft-start period and  prevents  the  discharge  of  the  RUN/SS  capacitor during an over current condition. Tying this pull-up resistor to V IN  as in Figure 7a, defeats overcurrent latchoff. Diode-connecting this pull-up resistor to INTV CC , as in Figure  7b,  eliminates  any  extra  supply  current  during controller shutdown while eliminating the INTV CC  loading from preventing controller start-up.

1628syncfa

## APPLICATIO  S I  FOR   ATIO W U U U

Why should you defeat overcurrent latchoff? During the prototyping stage of a design, there may be a problem with noise pickup or poor layout causing the protection circuit to latch off. Defeating this feature will easily allow troubleshooting of the circuit and PC layout. The internal short-circuit and foldback current limiting still remains active, thereby protecting the power supply system from failure. After the design is complete, a decision can be made whether to enable the latchoff feature.

The value of the soft-start capacitor C SS  may need to be scaled with output voltage, output capacitance and load current characteristics. The minimum soft-start capacitance is given by:

<!-- formula-not-decoded -->

The  minimum  recommended  soft-start  capacitor  of CSS  = 0.1 µ F will be sufficient for most applications.

## Fault Conditions: Current Limit and Current Foldback

The LTC1628-SYNC current comparator has a maximum sense voltage of 75mV resulting in a maximum MOSFET current of 75mV/R SENSE . The maximum value of current limit generally occurs with the largest V IN  at the highest ambient temperature, conditions that cause the highest power dissipation in the top MOSFET.

The  LTC1628-SYNC  includes  current  foldback  to  help further limit load current when the output is shorted to ground.  The  foldback  circuit  is  active  even  when  the overload shutdown latch described above is overridden. If the output falls below 70% of its nominal output level, then the  maximum sense voltage is progressively lowered from 75mV to 25mV. Under short-circuit conditions with very low  duty  cycles,  the  LTC1628-SYNC  will  begin  cycle skipping in order to limit the short-circuit current. In this situation the bottom MOSFET will be dissipating most of the power but less than in normal operation. The shortcircuit ripple current is determined by the minimum ontime t ON(MIN)  of the LTC1628-SYNC (less than 200ns), the input voltage and inductor value:

<!-- formula-not-decoded -->

The resulting short-circuit current is:

<!-- formula-not-decoded -->

## Fault Conditions: Overvoltage Protection (Crowbar)

The overvoltage crowbar is designed to blow a system input fuse when the output voltage of the regulator rises much higher than nominal levels. The crowbar causes huge currents to flow, that blow the fuse to protect against a  shorted  top  MOSFET  if  the  short  occurs  while  the controller is operating.

A comparator monitors the output for overvoltage conditions.  The  comparator  (OV)  detects  overvoltage  faults greater  than  7.5%  above  the  nominal  output  voltage. When this condition is sensed, the top MOSFET is turned off and the bottom MOSFET is turned on until the overvoltage condition is cleared. The output of this comparator is only latched by the overvoltage condition itself and will therefore allow  a  switching  regulator  system  having  a  poor PC layout to function while the design is being debugged. The bottom MOSFET remains on continuously for as long as the OV condition persists; if V OUT  returns to a safe level, normal operation automatically resumes. A shorted top MOSFET will result in a high current condition which will open the system fuse. The switching regulator will regulate properly with a leaky top MOSFET by altering the duty cycle to accommodate the leakage.

## Phase-Locked Loop and Frequency Synchronization

The LTC1628-SYNC has a phase-locked loop comprised of  an  internal  voltage  controlled  oscillator  and  phase detector. This allows the top MOSFET turn-on to be locked to the rising edge of an external source. The frequency range of the voltage controlled oscillator is ± 50% around the center frequency f O . A voltage applied to the PLLFLTR pin of 1.2V corresponds to a frequency of approximately 220kHz. The nominal operating frequency range of the LTC1628-SYNC is 140kHz to 310kHz.

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

The phase detector used is an edge sensitive digital type which  provides  zero  degrees  phase  shift  between  the external and internal oscillators. This type of phase detector  will  not  lock  up  on  input  frequencies  close  to  the harmonics of the VCO center frequency. The PLL hold-in range, ∆ f H , is equal to the capture range, ∆ f C:

<!-- formula-not-decoded -->

The output of the phase detector is a complementary pair of current sources charging or discharging the external filter network on the PLLFLTR pin.

If the external frequency (f PLLIN ) is greater than the oscillator  frequency  f 0SC ,  current  is  sourced  continuously, pulling up the PLLFLTR pin. When the external frequency is  less  than  f 0SC ,  current  is  sunk  continuously,  pulling down the PLLFLTR pin. If the external and internal frequencies are the same but exhibit a phase difference, the current sources turn on for an amount of time corresponding  to  the  phase  difference.  Thus  the  voltage  on  the PLLFLTR pin is adjusted until the phase and frequency of the external and internal oscillators are identical. At this stable  operating  point  the  phase  comparator  output  is open and the filter capacitor C LP  holds the voltage. The LTC1628-SYNC PLLIN pin must be driven from a low impedance source such as a logic gate located close to the pin.  When  using  multiple  LTC1628-SYNC's  (or  LTC1629's, as shown in Figure 14) for a phase-locked system, the PLLFLTR pin of the master oscillator should be biased at a voltage that will guarantee the slave oscillator(s) ability to lock onto the master's frequency. A DC voltage of  0.7V to 1.7V applied to the master oscillator's PLLFLTR pin is recommended  in  order  to  meet  this  requirement.  The resultant operating frequency can range from 170kHz to 270kHz.

The loop filter  components (C LP ,  R LP )  smooth  out  the current  pulses  from  the  phase  detector  and  provide a  stable  input  to  the  voltage  controlled  oscillator.  The filter  components C LP  and R LP  determine how fast the loop acquires lock. Typically R LP  =10k Ω and C LP   is  0.01 µ F to 0.1 µ F.

<!-- image -->

## Minimum On-Time Considerations

Minimum on-time t ON(MIN)  is the smallest time duration that the LTC1628-SYNC is capable of turning on the top MOSFET. It is determined by internal timing delays and the gate charge required to turn on the top MOSFET. Low duty cycle applications may approach this minimum on-time limit and care should be taken to ensure that

<!-- formula-not-decoded -->

If  the  duty  cycle  falls  below  what  can  be  accommodated by the minimum on-time, the LTC1628-SYNC will begin to skip cycles. The output voltage will continue to be regulated, but the ripple voltage and current will increase.

The minimum on-time for the LTC1628-SYNC is generally less  than  200ns.  However,  as  the  peak  sense  voltage decreases the minimum on-time gradually increases up to about  300ns.  This  is  of  particular  concern  in  forced continuous applications with low ripple current at light loads. If the duty cycle drops below the minimum on-time limit in this situation, a significant amount of cycle skipping can occur with correspondingly larger current and voltage ripple.

## FCB Pin Operation

The FCB pin can be used to regulate a secondary winding or as a logic level input. Continuous operation is forced on both  controllers  when  the  FCB  pin  drops  below  0.8V. During continuous mode, current flows continuously in the transformer primary. The secondary winding(s) draw current only when the bottom, synchronous switch is on. When primary load currents are low and/or the V IN /V OUT ratio is low, the synchronous switch may not be on for a sufficient  amount  of  time  to  transfer  power  from  the output capacitor to the secondary load. Forced continuous operation will  support  secondary  windings  providing  there is  sufficient  synchronous switch duty factor. Thus, the FCB input pin removes the requirement that power must be drawn from the inductor primary in order to extract

1628syncfa

## APPLICATIO  S I  FOR   ATIO W U U U

power  from  the  auxiliary  windings.  With  the  loop  in continuous mode, the auxiliary outputs may nominally be loaded without regard to the primary output load.

The  secondary  output  voltage  V SEC   is  normally  set  as shown in Figure 6a by the turns ratio N of the transformer:

<!-- formula-not-decoded -->

However, if the controller goes into Burst Mode operation and halts switching due to a light primary load current, then V SEC  will droop. An external resistive divider from VSEC  to the FCB pin sets a minimum voltage V SEC(MIN) :

<!-- formula-not-decoded -->

where R5 and R6 are shown in Figure 2.

If  V SEC   drops  below  this  level,  the  FCB  voltage  forces temporary continuous switching operation until V SEC  is again above its minimum.

In order to prevent erratic operation if no external connections are made to the FCB pin, the FCB pin has a 0.18 µ A internal current source pulling the pin high. Include this current when choosing resistor values R5 and R6.

The following table summarizes the possible states available on the FCB pin:

## Table 1

| FCB Pin | Condition |
| - | - |
| 0V to 0.75V | Forced Continuous Both Controllers (Current Reversal Allowed- Burst Inhibited) |
| 0.85V < V FCB < 4.3V | Minimum Peak Current Induces Burst Mode Operation No Current Reversal Allowed |
| Feedback Resistors | Regulating a Secondary Winding |
| >4.8V | Burst Mode Operation Disabled Constant Frequency Mode Enabled No Current Reversal Allowed No Minimum Peak Current |

## Voltage Positioning

Voltage positioning can be used to minimize peak-to-peak output  voltage  excursions  under  worst-case  transient loading conditions. The open-loop DC gain of the control loop is reduced depending upon the maximum load step specifications. Voltage positioning can easily be added to the LTC1628-SYNC by loading the I TH  pin with a resistive divider having a Thevenin equivalent voltage source equal to  the  midpoint  operating  voltage  range  of  the  error amplifier, or 1.2V (see Figure 8).

The resistive load reduces the DC loop gain while maintaining the linear control range of the error amplifier. The maximum output voltage deviation can theoretically be reduced  to  half  or  alternatively  the  amount  of  output capacitance can be reduced for a particular application. A complete explanation is included in Design Solutions 10. (See www.linear-tech.com)

Figure 8. Active Voltage Positioning Applied to the LTC1628-SYNC

<!-- image -->

## Efficiency Considerations

The percent efficiency of a switching regulator is equal to the output power divided by the input power times 100%. It is often useful to analyze individual losses to determine what is limiting the efficiency and which change would produce the most improvement. Percent efficiency can be expressed as:

<!-- formula-not-decoded -->

where L1, L2, etc. are the individual losses as a percentage of input power.

Although all dissipative elements in the circuit produce losses, four main sources usually account for most of the losses in LTC1628-SYNC circuits: 1) LTC1628-SYNC V IN current (including loading on the 3.3V internal regulator), 2)  INTV CC regulator  current,  3)  I 2 R losses, 4) Topside MOSFET transition losses.

1. The V IN  current has two components: the first is the DC supply current given in the Electrical Characteristics table,

1628syncfa

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

which excludes MOSFET driver and control currents; the second is the current drawn from the 3.3V linear regulator output.  V IN current  typically  results  in  a  small  (&lt;0.1%)  loss.

2. INTV CC  current is the sum of the MOSFET driver and control currents. The MOSFET driver current results from switching the gate capacitance of the power MOSFETs. Each time a MOSFET gate is switched from low to high to low again, a packet of charge dQ moves from INTV CC  to ground. The resulting dQ/dt is a current out of INTV CC  that is typically much larger than the control circuit current. In continuous mode, I GATECHG  =f(Q T +Q B ), where Q T  and Q B are  the  gate  charges  of  the  topside  and  bottom  side MOSFETs.

Supplying INTV CC  power through the EXTV CC  switch input from an output-derived source will scale the V IN  current required for the driver and control circuits by a factor of (Duty  Cycle)/(Efficiency).  For  example,  in  a  20V  to  5V application, 10mA of INTV CC  current results in approximately 2.5mA of V IN  current. This reduces the mid-current loss from 10% or more (if the driver was powered directly from V IN ) to only a few percent.

3. I 2 R losses are predicted from the DC resistances of the fuse (if used), MOSFET, inductor, current sense resistor, and input and output capacitor ESR. In continuous mode the average output current flows through L and R SENSE , but is 'chopped' between the topside MOSFET and the synchronous MOSFET. If the two MOSFETs have approximately  the  same  R DS(ON) ,  then  the  resistance  of  one MOSFET can simply be summed with the resistances of L, RSENSE  and ESR to obtain I 2 R losses. For example, if each RDS(ON)  = 30m Ω , R L  = 50m Ω , R SENSE  = 10m Ω and R ESR =  40m Ω (sum  of  both  input  and  output  capacitance losses), then the total resistance is 130m Ω .  This  results  in losses ranging from 3% to 13% as the output current increases from 1A to 5A for a 5V output, or a 4% to 20% loss for a 3.3V output. Efficiency varies as the inverse square of V OUT  for the same external components and output power level. The combined effects of increasingly lower output voltages and higher currents required by high  performance  digital  systems  is  not  doubling  but quadrupling the importance of loss terms in the switching regulator system!
4. Transition losses apply only to the topside MOSFET(s), and become significant only when operating at high input voltages (typically 15V or greater). Transition losses can be estimated from:

<!-- image -->

<!-- formula-not-decoded -->

Other 'hidden' losses such as copper trace and internal battery resistances can account for an additional 5% to 10% efficiency degradation in portable systems. It is very important to include these 'system' level losses during the design phase. The internal battery and fuse resistance losses  can  be  minimized  by  making  sure  that  C IN has adequate charge storage and very low ESR at the switching frequency. A 25W supply will typically require a minimum of 20 µ F to 40 µ F of capacitance having a maximum of 20m Ω to 50m Ω of ESR. The LTC1628-SYNC 2-phase architecture  typically  halves  this  input  capacitance  requirement over competing solutions. Other losses including  Schottky  conduction  losses  during  dead-time  and inductor core losses generally account for less than 2% total additional loss.

## Checking Transient Response

The regulator loop response can be checked by looking at the load current transient response. Switching regulators take several cycles to respond to a step in DC (resistive) load current. When a load step occurs, V OUT  shifts by an amount equal to ∆ I LOAD  (ESR), where ESR is the effective series resistance of C OUT . ∆ I LOAD  also begins to charge or discharge C OUT  generating the feedback error signal that forces the regulator to adapt to the current change and return V OUT  to its steady-state value. During this recovery time V OUT  can be monitored for excessive overshoot or ringing, which would indicate a stability problem. OPTILOOP compensation allows the transient response to be optimized over a wide range of output capacitance and ESR values. The availability of the I TH  pin not only allows optimization of control loop behavior but also provides a DC coupled  and  AC  filtered  closed  loop  response  test point. The DC step, rise time and settling at this test point truly reflects the closed loop response. Assuming a predominantly second order system, phase margin and/or damping factor can be estimated using the percentage of

1628syncfa

## APPLICATIO  S I  FOR   ATIO W U U U

overshoot seen at this pin. The bandwidth can also be estimated by examining the rise time at the pin. The I TH external components shown in the Figure 1 circuit will provide an adequate starting point for most applications.

The I TH series R C -C C filter  sets  the  dominant  pole-zero loop compensation. The values can be modified slightly (from 0.5 to 2 times their suggested values) to optimize transient response once the final PC layout is done and the particular  output  capacitor  type  and  value  have  been determined. The output capacitors need to be selected because the various types and values determine the loop gain and phase. An output current pulse of 20% to 80% of full-load current having a rise time of 1 µ s to 10 µ s will produce output voltage and I TH  pin waveforms that will give a sense of the overall loop stability without breaking the  feedback  loop.  Placing  a  power  MOSFET  directly across the output capacitor and driving the gate with an appropriate signal generator is a practical way to produce a realistic load step condition. The initial output voltage step resulting from the step change in output current may not be within the bandwidth of the feedback loop, so this signal cannot be used to determine phase margin. This is why it is better to look at the I TH  pin signal which is in the feedback loop and is the filtered and compensated control loop response. The gain of the loop will be increased by increasing  R C   and  the  bandwidth  of  the  loop  will  be increased by decreasing C C . If R C   is  increased by the same factor that C C   is  decreased, the zero frequency will be kept the same, thereby keeping the phase shift the same in the most critical frequency range of the feedback loop. The output voltage settling behavior is related to the stability of the closed-loop system and will demonstrate the actual overall supply performance.

A second, more severe transient is caused by switching in loads with large (&gt;1 µ F)  supply  bypass  capacitors.  The discharged bypass capacitors are effectively put in parallel with C OUT , causing a rapid drop in V OUT . No regulator can alter its delivery of current quickly enough to prevent this sudden step change in output voltage if the load switch resistance is low and it is driven quickly. If the ratio of CLOAD  to C OUT  is greater than1:50, the switch rise time should be controlled so that the load rise time is limited to approximately 25 · C LOAD . Thus a 10 µ F capacitor would require a 250 µ s rise time, limiting the charging current to about 200mA.

## Automotive Considerations: Plugging into the Cigarette Lighter

As battery-powered devices go mobile, there is a natural interest in plugging into the cigarette lighter in order to conserve or even recharge battery packs during operation. But before you connect, be advised: you are plugging into the  supply  from  hell.  The  main  power  line  in  an  automobile  is  the  source  of  a  number  of  nasty  potential transients,  including  load-dump,  reverse-battery,  and double-battery.

Load-dump is the result of a loose battery cable. When the cable breaks connection, the field collapse in  the  alternator can cause a positive spike as high as 60V which takes several hundred milliseconds to decay. Reverse-battery is just what it says, while double-battery is a consequence of tow-truck operators finding that a 24V jump start cranks cold engines faster than 12V.

The network shown in Figure 9 is the most straight forward approach to protect a DC/DC converter from the ravages of an automotive power line. The series diode prevents current  from  flowing  during  reverse-battery,  while  the transient  suppressor  clamps  the  input  voltage  during load-dump. Note that the transient suppressor should not conduct during double-battery operation, but must still clamp the input voltage below breakdown of the converter. Although the LTC1628-SYNC has a maximum input voltage of 36V, most applications will be limited to 30V by the MOSFET BVDSS.

<!-- image -->

Figure 9. Automotive Application Protection

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

## Design Example

As  a  design  example  for  one  channel,  assume  V IN   = 12V(nominal), V IN  = 22V(max), V OUT  = 1.8V, I MAX  = 5A, and f = 300kHz.

The inductance value is chosen first based on a 30% ripple current assumption. The highest value of ripple current occurs at the maximum input voltage. Tie the PLLFLTR pin to the INTV CC  pin for 300kHz operation. The minimum inductance for 30% ripple current is:

<!-- formula-not-decoded -->

A 4.7 µ H inductor will produce 23% ripple current and a 3.3 µ H will result in 33%. The peak inductor current will be the maximum DC value plus one half the ripple current, or 5.84A, for the 3.3 µ H value. Increasing the ripple current will  also  help  ensure  that  the  minimum  on-time  of 200ns is not violated. The minimum on-time occurs at maximum VIN :

<!-- formula-not-decoded -->

The R SENSE  resistor value can be calculated by using the maximum current sense voltage specification with some accommodation for tolerances:

<!-- formula-not-decoded -->

Since  the  output  voltage  is  below  2.4V  the  output resistive divider will need to be sized to not only set the output voltage but also to absorb the SENSE pins specified input current.

<!-- formula-not-decoded -->

<!-- image -->

Choosing 1% resistors; R1 = 25.5k and R2 = 32.4k yields an output voltage of 1.816V.

The power dissipation on the top side MOSFET can be easily estimated. Choosing a Siliconix Si4412DY results in; R DS(ON)  = 0.042 Ω , C RSS  = 100pF. At maximum input voltage with T(estimated) = 50 ° C:

<!-- formula-not-decoded -->

A short-circuit to ground will result in a folded back current of:

<!-- formula-not-decoded -->

with a  typical  value  of  R DS(ON)  and δ = (0.005/ ° C)(20) = 0.1. The resulting power dissipated in the bottom MOSFET is:

<!-- formula-not-decoded -->

which is less than under full-load conditions.

CIN  is chosen for an RMS current rating of at least 3A at temperature assuming only this channel is on. C OUT  is chosen with an ESR of 0.02 Ω for low output ripple. The output ripple in continuous mode will be highest at the maximum input voltage. The output voltage ripple due to ESR is approximately:

<!-- formula-not-decoded -->

## APPLICATIO  S I  FOR   ATIO W U U U

## PC Board Layout Checklist

When laying out the printed circuit board, the following checklist should be used to ensure proper operation of the LTC1628-SYNC. These items are also illustrated graphically in the layout diagram of Figure 10. The Figure 11 illustrates the current waveforms present in the various branches of the 2-phase synchronous regulators operating in the continuous mode. Check the following in your layout:

1. Are the top N-channel MOSFETs M1 and M3 located within 1cm of each other with a common drain connection at C IN ? Do not attempt to split the input decoupling for the two channels as it can cause a large resonant loop.
2. Are the signal and power grounds kept separate? The combined  LTC1628-SYNC  signal  ground  pin  and  the ground return of C INTVCC  must return to the combined COUT  (-) terminals. The path formed by the top N-channel MOSFET, Schottky diode and the C IN  capacitor should have short leads and PC trace lengths. The output capacitor (-) terminals should be connected as close as possible to the (-) terminals of the input capacitor by placing the capacitors next to each other and away from the Schottky loop described above.
3. Do the LTC1628-SYNC V OSENSE  pins resistive dividers connect to the (+) terminals of C OUT ? The resistive divider must be connected between the (+) terminal of C OUT  and

<!-- image -->

Figure 10. LTC1628-SYNC Recommended Printed Circuit Layout Diagram

<!-- image -->

## APPLICATIO  S I  FOR   ATIO W U U U

Figure 11. Branch Current Waveforms

<!-- image -->

signal ground. The R2 and R4 connections should not be along  the  high  current  input  feeds  from  the  input capacitor(s).

An additional 1 µ F ceramic capacitor placed immediately next to the INTV CC  and PGND pins can help improve noise performance substantially.

4. Are  the  SENSE -   and  SENSE + leads  routed  together with  minimum  PC  trace  spacing?  The  filter  capacitor between  SENSE +   and  SENSE -should  be  as  close  as possible to the IC. Ensure accurate current sensing with Kelvin connections at the SENSE resistor.

5. Is the INTV CC  decoupling capacitor connected close to the IC, between   the INTV CC  and the power ground pins? This capacitor carries the MOSFET drivers current peaks.

<!-- image -->

6. Keep the switching nodes (SW1, SW2), top gate nodes (TG1, TG2), and boost nodes (BOOST1, BOOST2) away from  sensitive  small-signal  nodes,  especially  from  the opposites  channel's  voltage  and  current  sensing  feedback pins. All of these nodes have very large and fast moving  signals  and  therefore  should  be  kept  on  the 'output side' of the LTC1628-SYNC and occupy minimum PC trace area.

1628syncfa

## APPLICATIO S I FOR ATIO W U U U

7. Use a modified 'star ground' technique: a low impedance, large copper area central grounding point on the same  side  of  the  PC  board  as  the  input  and  output capacitors  with  tie-ins  for  the  bottom  of  the  INTV CC decoupling capacitor, the bottom of the voltage feedback resistive divider and the SGND pin of the IC.

## PC Board Layout Debugging

Start with one controller on at a time. It is helpful to use a DC-50MHz current probe to monitor the current in the inductor  while  testing  the  circuit.  Monitor  the  output switching node (SW pin) to synchronize the oscilloscope to  the  internal  oscillator  and  probe  the  actual  output voltage as well. Check for proper performance over the operating voltage and current range expected in the application. The frequency of operation should be maintained over the input voltage range down to dropout and until the output load drops below the low current operation threshold-typically  10%  to  20%  of  the  maximum  designed current level in Burst Mode operation.

The  duty  cycle  percentage  should  be  maintained  from cycle to cycle in a well-designed, low noise PCB implementation. Variation in the duty cycle at a subharmonic rate can suggest noise pickup at the current or voltage sensing inputs or inadequate loop compensation. Overcompensation of the loop can be used to tame a poor PC layout if regulator bandwidth optimization is not required. Only after each controller is checked for their individual performance should both controllers be turned on at the same time. A particularly difficult region of operation is when one controller channel is nearing its current comparator trip point when the other channel is turning on its top MOSFET. This occurs around 50% duty cycle on either channel due to the phasing of the internal clocks and may cause minor duty cycle jitter.

Short-circuit testing can be performed to verify proper overcurrent latchoff, or 5 µ A can be provided to the RUN/ SS pin(s) by resistors from V IN to  prevent the short-circuit latchoff from occurring.

Reduce V IN  from its nominal level to verify operation of the regulator in dropout. Check the operation of the undervoltage lockout circuit by further lowering V IN while monitoring the outputs to verify operation.

Investigate  whether  any  problems  exist  only  at  higher output currents or only at higher input voltages. If problems coincide with high input voltages and low output currents, look for capacitive coupling between the BOOST, SW, TG, and possibly BG connections and the sensitive voltage and current pins. The capacitor placed across the current  sensing  pins  needs  to  be  placed  immediately adjacent  to  the  pins  of  the  IC.  This  capacitor  helps  to minimize the effects of differential noise injection due to high frequency capacitive coupling. If problems are encountered with high current output loading at lower input voltages,  look  for  inductive  coupling  between  C IN ,  Schottky and the top MOSFET components to the sensitive current and voltage sensing traces. In addition, investigate common ground path voltage pickup between these components and the SGND pin of the IC.

An embarrassing problem, which can be missed in an otherwise properly working switching regulator, results when the current sensing leads are hooked up backwards. The output voltage under this improper hookup will still be maintained but the advantages of current mode control will not be realized. Compensation of the voltage loop will be  much  more  sensitive  to  component  selection.  This behavior can be investigated by temporarily shorting out the current sensing resistor-don't worry, the regulator will still maintain control of the output voltage.

<!-- image -->

## TYPICAL APPLICATIO  S U

<!-- image -->

V IN : 7V TO 28V

V OUT : 5V, 3A/3.3V, 6A, 12V, 150mA

SWITCHING FREQUENCY = 300kHz

MI, M2, M3, M4: NDS8410A

L1: SUMIDA CEP123-6R3MC

T1: 10 µ H 1:1.8 - DALE LPE6562-A262 GAPPED E-CORE OR BH ELECTRONICS #501-0657 GAPPED TOROID

Figure 12. LTC1628-SYNC High Efficiency Low Noise 5V/3A, 3.3V/5A, 12V/120mA Regulator

<!-- image -->

1628syncfa

## TYPICAL APPLICATIO  S U

<!-- image -->

Figure 13. LTC1628-SYNC 5V/4A, 3.3V/4A Regulator with External Frequency Synchronization

<!-- image -->

## Dimensions in inches (millimeters) unless otherwise noted. U PACKAGE DESCRIPTIO

G Package 28-Lead Plastic SSOP (0.209) (LTC DWG # 05-08-1640)

<!-- image -->

RECOMMENDED SOLDER PAD LAYOUT

NOTE:

<!-- image -->

1. CONTROLLING DIMENSION: MILLIMETERS
2. MILLIMETERS (INCHES) 2. DIMENSIONS ARE IN
3. DRAWING NOT TO SCALE
4. DIMENSIONS DO NOT INCLUDE MOLD FLASH. MOLD FLASH SHALL NOT EXCEED .152mm (.006") PER SIDE *
5. DIMENSIONS DO NOT INCLUDE INTERLEAD FLASH. INTERLEAD FLASH SHALL NOT EXCEED .254mm (.010") PER SIDE **

<!-- image -->

<!-- image -->

1628syncfa

## U TYPICAL APPLICATIO

Figure 14. Multioutput Multiphase Application

<!-- image -->

## RELATED PARTS

| PART NUMBER | DESCRIPTION | COMMENTS |
| - | - | - |
| LTC1735 | High Efficiency Synchronous Step-Down Switching Regulator | Output Fault Protection, 16-Pin SSOP |
| LTC1778/LTC1778-1 | No R SENSE Current Mode Synchronous Step-Down Controllers | Up to 97% Efficiency, 4V ≤ V IN ≤ 36V, 0.8V ≤ V OUT ≤ (0.9)(V IN ), I OUT Up to 20A |
| LT1976 |  |  |
| LTC3708 | Dual, 2-Phase, DC/DC Controller with Output Tracking | Current Mode, No R SENSE , Up/Down Tracking, Synchronizable |
| LTC3727/LTC3727A-1 | Dual, 2-Phase, DC/DC Controller for High V OUT |  |
| LTC3728 | Dual, 550kHz, 2-Phase Synchronous Step-Down Controller | Dual 180 ° Phased Controllers, V IN 3.5V to 35V, 99% Duty Cycle, 5 × 5 QFN, SSOP-28 |
| LTC3729 | 20A to 200A, 550kHz PolyPhase Synchronous Controller | Expandable from 2-Phase to 12-Phase, Uses All Surface Mount Components, V IN Up to 36V |
| LTC3731 | 3- to 12-Phase Step-Down Synchronous Controller | 60A to 240A Output Current, 0.6V ≤ V OUT ≤ 6V, 4.5V ≤ V IN ≤ 32V |
| LTC3827-1 | Low I Q 2-Phase Duel Synchronous Controller | 0.8V ≤ V OUT ≤ 10V; I Q = 80 µ A, 4 µ ≤ V IN ≤ 36V |
| LTM4600 | 10A DC/DC µ Module | Onboard: Inductor, MOSFET, Complete Circuit; 4.5V ≤ V IN ≤ 28V; 0.6V ≤ V OUT ≤ 5V; 15mm × 15mm × 2.8mm LGA Package |

No RSENSE  and PolyPhase are trademarks of Linear Technology Corporation.

<!-- image -->