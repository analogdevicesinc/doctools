<!-- lastmod 2025-09-05 -->
<!-- image -->

October 2010

## 2-Wire Virtual Remote Sensing for Voltage Regulators

Clairvoyance Marries Remote Sensing

Jim Williams, Jesus Rosales, Kurk Mathews, Tom Hack

## Introduction

Wires and connectors have resistance. This simple, unavoidable truth dictates that a power source's remote load voltage  will  be  less  than  the  source's  output  voltage.  Figure  1 shows this, and implies that intended load voltage can be maintained by raising regulator output. Unfortunately, line  resistance  and  load  variations  introduce  uncertainties, limiting achievable performance.

<!-- image -->

Figure 1. Unavoidable Wiring Drops Cause Low Load Voltage. Line and Load Resistance Variations Introduce Additional Load Voltage Uncertainty, Mitigating Against Compensation by Raising Supply Voltage

<!-- image -->

AN125 F02

Figure 2. Local Regulation Stabilizes Load Voltage But is Ineffi  cient

<!-- image -->

Figure 3. Classical '4-Wire' Remote Sensing. V OUT  Line Voltage Drops Are Compensated by Regulator Sensing at Load. High Impedance Sense Inputs Negate Sense Wire Resistance. Approach Requires Four Wires

<!-- image -->

Figure 2 illustrates one compensatory approach. Locally positioned regulation stabilizes load voltage against line drops but is ineffi  cient due to regulator losses. Figure 3, the classical approach, utilizes '4-wire' remote sensing to eliminate line drop effects. The power supply sense inputs are fed from load referred sense wires. The sense inputs are  high  impedance,  negating  sense  line  resistance  effects. This  scheme works well, but requires dedicated sense wires, a signifi  cant disadvantage in many applications.

## 'Virtual' Remote Sensing

Figure  4  retains  the  advantages  of  classical  4-wire  remote sensing  while  eliminating  the  sense  leads.  Here, the LT4180 Virtual Remote Sense™ (VRS) IC alternates output current between 95% and 105% of the nominal required  output  current.  The  L T4180  forces  the  power supply to provide a DC current plus a small square wave current with peak-to-peak amplitude equal to 10% of the DC current.  Decoupling  capacitor  C LOAD ,  normally  required for low impedance under transient conditions in non-VRS systems, takes an additional role by fi  ltering out the VRS square wave excursions.

- L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks and Virtual Remote Sense is a trademark of Linear Technology Corporation. All other trademarks are the property of their respective owners.

<!-- image -->

V OUT  = DC + SQUAREWAVE FROM WIRING VOLTAGE DROP C LOAD  REMOVES SQUAREWAVE, SO V L  CONTAINS ONLY DC. I L  = DC + SQUAREWAVE

Figure 4. LT4180 2-Wire Virtual Remote Sense Estimates Wiring Voltage Drops, Compensates by Adjusting Supply Output Voltage. Wiring Loss Is Determined by Measuring Small Signal Square Wave Carrier Induced Voltage Drop. Load Capacitor Absorbs Square Wave; Load Is at DC

an126fa

## Application Note 126

Because C is sized to produce an 'AC short' at the square wave frequency, a square wave voltage is produced at the power supply equal to V OUTAC  = 0.1 · I DC  · R WIRE V P-P . The square wave voltage at the power supply has a peak-topeak amplitude equal to one tenth the DC wiring drop. This is a direct measurement of wiring drop, not an estimate, accurate  over  all  load  currents.  Signal  processing  produces a DC voltage from this AC signal which is introduced into the supply feedback loop to provide accurate load regulation 1 . Note that the 'power supply' may be an IC linear or switching regulator , a module or any other power source capable of variable output. Power supplies can be synchronized to the LT4180 and VRS operating frequency is adjustable over more than three decades. Optional spread spectrum operation provides partial  immunity  from  singletone interference and a 3V to 50V input range simplifi  es design. Because this technique is based on an estimate of load voltage, not a direct measurement, the resultant correction is an approximation, but a very good one.

Typical LT4180 load regulation is plotted in Figure 5. In this  example,  load  current  increases  from  zero  until  it produces a 2.5V wiring drop. Load voltage drops only 73mV at maximum current. A voltage drop equivalent to 50% of load voltage results in only a 1.5% shift in load voltage value. Smaller wiring drops produce even better results.

Note 1. Readers fi  nding their intellectual prowess unsatiated by this admittedly cursory description will fi  nd more studious coverage in Appendix A, 'A Primer on LT4180 VRS Operation.'

Figure 5. Typical LT4180 Virtual Remote Sense Performance Shows 1.6% Regulation vs 0V → 2.5V Wiring Drop

<!-- image -->

## Applications

The following applications are all VRS augmented voltage regulators of various descriptions. The power regulation stages  employed  are,  with  one  exception,  generic  L TC designs and are spared exhaustive commentary, permitting emphasis on the LT4180 VRS role. Additionally, the similarity of the VRS associated circuitry across the broad array of  applications  shown  should  be  noted,  and  is  indicative of the relative ease of implementation. Surprisingly little  change  is  needed  to  use  the  VRS  in  the  different situations presented.

## VRS Linear Regulators

Figure 6 adds a simple stage to the L T4180 to implement a complete VRS aided linear regulator . The L T4180 senses current via the 0.2Ω shunt and feedback controls Q1 with Q2, completing a control loop. Cascoded Q2 permits the ICs 5V capable open drain output to control a high voltage at Q1's gate. Components at the compensation pin furnish loop  stability,  promoting  good  transient  response 2 .  Figure  7 shows Figure 6's  load  step  waveforms.  They  include  V SENSE (trace A), V LOAD  (B) and I LOAD  (C). T ransient response is determined by loop compensation, load capacitance and remote sense sample rate. Figure 8 shows response with CLOAD  increased to 1100µF . Load voltage transient excursion reduces and duration increases.

Figure 9, employing a monolithic regulator , adds current limiting and simplifi  es loop compensation. T ransient response approximates Figure 6's. As before, the LT4180's low  voltage  drain  pin  requires  a  cascode  transistor  to control the high voltage at the L T3080 set pin.

Note 2. Value selection procedure for LT1480 VRS circuits is detailed in Appendix B, 'Design Guidelines for LT4180 VRS Circuits.'

<!-- image -->

<!-- image -->

Figure 6. Virtual Remote Sense Controls Discrete Linear Regulator . Q2 Cascodes Drain Output, Buffering High Voltage Q1 Gate Drive. COMP Pin Associated Components Stabilize Loop

Figure 7. Figure 6's Load Step Waveforms with 100µF Load Capacitor Include V SENSE  (T race A), V LOAD  (B) and I LOAD  (C). Transient Response is Determined by Loop Compensation, Load Capacitance and Remote Sense Sample Rate

<!-- image -->

<!-- image -->

Figure 8. Same Conditions as Figure 7 with C LOAD  Increased to 1100µF . V LOAD  T ransient Excursion Reduces, Duration Extends

<!-- image -->

an126fa

Figure 9. Figure 6's Approach Utilizing IC Regulator Adds Current Limiting, Simplifi  es Loop Compensation. T ransient Response Approximates Figure 6's

<!-- image -->

## VRS Equipped Switching Regulators

VRS based switching regulators are readily constructed. Figure 10's fl  yback  voltage  boost  confi  guration  has  similar architecture  to  the  linear  examples  although  output  voltage is  above  the  input.  In  this  case,  the  L T4180  open  drain  output is directly compatible with the L T3581 boost regulator low voltage V C  pin--no cascode stage is necessary.

Step  down  ('Buck')  VRS  equipped  switching  regulators  are similarly easily achieved. Figure 11's scheme, reminiscent of the previously described linear regulators, substitutes an LT3685 step down regulator which is directly controlled from the LT4180 open drain output. A single pole roll-off stabilizes the loop and a 12V , 1.5A output is maintained from a 22V to 36V input despite a 0Ω to 2.5Ω wiring drop loss. Figure 11A is similar , except that it provides a 5V, 3A output from a 12V to 36V input.

## VRS Based Isolated Switching Supplies

The VRS approach is adaptable to isolated  output  supplies. Figure  12's  24V  output  converter  utilizes  an  approach similar to the previous examples except that it supplies a fully isolated output. The virtual remote sense feature accommodates a 10Ω wire resistance. The LT3825 and T1 form a transformer coupled power stage. Opto-coupled feedback maintains output isolation.

Figure 13's 48V → 3.3V ,  3A design also has a fully isolated output, facilitated  by  power  delivery  through  a  transformer and optically coupled feedback loop closure. The LT3758 drives  T1  via  Q1.  T1's  rectifi  ed  and  fi  ltered  secondary supplies output power which is corrected for line drops by the L T4180. Isolation is maintained by transmitting the feedback signal with an opto-isolator . The opto-isolators output collector ties back to the L T3578 V C  pin, closing the control loop.

an126fa an126fa an126fa

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Figure 11A. 12V IN → 36V IN  to 5V OUT  Step-Down Remote Sensed Regulator Has Similar Architecture to Figure 11

<!-- image -->

## Application Note 126

Figure 12. Virtual Remote Sensed, Isolated 36V IN → 72V IN  to 24V OUT  Converter Accommodates 10Ω Lead Wire Resistance. LT3825/T1 Form T ransformer Coupled Power Stage. LT4180 Provides Virtual Remote Sense, Opto-Coupled Feedback Maintains Output Isolation

<!-- image -->

an126fa

<!-- image -->

<!-- image -->

0.4Ω

Figure 13. 48V → 3.3V Isolated Step-Down, Remote Sensed Regulator . T1 Delivers Isolated Power , L T4180 Remotely Senses Output, Supplies Feedback via Opto-Isolator

<!-- image -->

an126fa

## Application Note 126

Figure 14, also a VRS isolated step-down supply, uses a commercially produced 48V isolated input module augmented with virtual remote sensing. The module sense terminals are unused. The LT4180 wiring drop correction is introduced at the module trim pin. Component values are shown for 3.3 and 5V outputs. The 'black box' Vicor module trim  pin  transient  response  defi  nes  available  control bandwidth. Figure 15, trace A, is the trim pin input step (see test circuit A), trace B, the module output. The trim pin directed dynamics set practical expectations for VRS equipped loop response around the module. Figures 16 and 17 do not disappoint. Figure 14's load step response appears in Figure 16. T race A is load step current, trace B, the resultant output voltage transient. The response envelope, bounded by module trim pin dynamics, is clean and well controlled. Figure 17 shows Figure 14's turn-on into a 2.5Amp load. LT4180 activation arrests the initial abrupt rise at the 3rd vertical division. The ascent's conclusion is controlled to the regulation point in damped fashion.

LT4180 sampling square wave residue is just discernible in the waveforms settled portion.

BEFORE PROCEEDING ANY FURTHER, THE READER IS WARNED THAT CAUTION MUST BE USED IN THE CONSTRUCTION, TESTING AND USE OF THIS CIRCUIT . HIGH VOLTAGE, AC LINE CONNECTED POTENTIALS ARE PRESENT IN THIS CIRCUIT . EXTREME CAUTION MUST BE USED IN WORKING WITH AND MAKING CONNECTIONS TO THIS CIRCUIT . REPEAT: THIS CIRCUIT CONTAINS DANGEROUS, AC LINE CONNECTED HIGH VOLTAGE POTENTIALS. USE CAUTION.

Figure 18's VRS aided 'Off-Line' isolated output supply has a 5V output with 2A capacity. The schematic appears complex, but inspection reveals it to be essentially an AC line powered variant of Figure 13's isolated approach. The LT4180 provides remote sensing and closes an isolated feedback loop with optical transmission.

<!-- image -->

Figure 14. Commercially Produced, Isolated 48V Input Module Augmented with Virtual Remote Sense. Module Sense Terminals Are Unused. Wiring Drop Correction Introduced at Module T rim Pin. Component Values Shown for 3.3V/5V Outputs

<!-- image -->

<!-- image -->

<!-- image -->

Trim Pin Pulse Test Circuit

Figure 15.Vicor Module T rim Pin T ransient Response Defi  nes Available Control Bandwidth. Trace A is T rim Pin Input Step (See Test Circuit), T race B, Module Output

<!-- image -->

Figure 16. Figure 14's Load Step Response. T race A is Load Step Current, Trace B Resultant Output Voltage Transient. Response Envelope, Bounded by Module Trim Pin Dynamics, is Well Controlled

## VRS Halogen Lamp Drive Circuit

A fi  nal circuit, Figure 19, uses the VRS to stabilize drive to a halogen lamp, in this case a 12V , 30W automotive type. Lamp output power remains constant despite 9V to 15V input variation and line resistance/connection uncertainties. Additional benefi  ts include constant color output and extended lamp life. The circuit, a step up/down ('SEPIC') converter , maintains 12V at the lamp despite the 9V to 15V input range 3 . The VRS functions in the manner previously described. Line resistance losses due to switches, wiring and connectors are obviated by VRS action. Figure 20 plots unaided vs remote sensed and regulated halogen lamp light output. VRS equipped luminosity is fl  at over the 9 to 15V input range while unregulated performance

Note 3. SEPIC operation is described in Reference 2.

<!-- image -->

Figure 17. Figure 14's Turn-On into a 2.5A Load. LT4180 Activation Arrests Initial Abrupt Rise at Third Vertical Division. Ascent Conclusion is Controlled to Regulation Point. LT4180 Sampling Square Wave Residue is Discernible

<!-- image -->

suffers  dramatically.  The  regulation  also  benefi  ts  lamp life by greatly reducing lamp turn-on current. Figure 21 shows unregulated lamp turn-on exceeding 20A without regulation. In Figure 22, regulation cuts current peaking to 7A, a 3x reduction. This soft turn-on and constant 12V drive  under  high/low  line  conditions  optimizes  illumination and improves lamp life.

## References

1. L T4180  Data  Sheet,  Linear  Technology  Corporation, 2010.
2. Ridley,  R.  'Analyzing  the  Sepic  Converter',  Power Systems Design Europe, November, 2006.

an126fa Figure 18. A 5V Output 'Off-Line' Converter Equipped with Virtual Remote Sense. LT4180 Provides Remote Sensing, Closes Isolated Feedback Loop via Opto-Isolator

<!-- image -->

## WARNING! SCREENED AREA CONTAINS LETHAL AC LINE CONNECTED HIGH VOLTAGES. USE CAUTION IN CONSTRUCTION AND TESTING.

an126fa IHLP1616ABERR10M01 = 0.1µH

<!-- image -->

Figure 19. LT4180 Step Up/Down Converter Stabilizes 12V Drive to 30W Halogen Automotive Lamp Despite 9V → 15V Input Variation and Line Resistance Uncertainties

<!-- image -->

<!-- image -->

an126fa A = 5A/DIV

Figure 20. Unaided vs Remote Sensed/Regulated Halogen Lamp Light Output. Regulation Benefi  ts Include Stable Illumination, Constant Color Output and Extended Lamp Life

<!-- image -->

Figure 21. Lamp Turn-On Current Exceeds 20A Without Regulation, Degrading Lifetime

<!-- image -->

A = 5A/DIV

Figure 22. Regulation Promotes Soft Turn-On, 12V Drive Under High/Low Line Conditions, Optimizing Illumination and Improving Lamp Life

<!-- image -->

an126fa

<!-- image -->

## APPENDIX A

## A Primer on LT4180 VRS Operation

Voltage drops in wiring can produce considerable load regulation errors in electrical systems (Figure A1). As load current I L increases, voltage drop in the wiring (I L  · RW) increases and the voltage delivered to the system (V L ) drops.  The traditional approach to solving this problem, remote sensing, regulates the voltage at the load, increasing the power supply voltage (V OUT ) to compensate for voltage drops in the wiring. While remote sensing works well, it does require an additional pair of wires to measure at the load, which may not always be practical.

The LT4180 eliminates the need for a pair of remote sense wires by creating a virtual remote sense. Virtual remote sensing is achieved by measuring the incremental change in  voltage  that  occurs  with  an  incremental  change  in  current in the wiring (Figure A2). This measurement can be used to infer the total DC voltage drop in the wiring, which can then be compensated for . The Virtual Remote Sense takes over control of the power supply via its feedback pin (V FB ), maintaining tight regulation of load voltage V L .

Figure A1. T raditional Remote Sensing Works Well But Requires T wo Sense Wires

<!-- image -->

Figure A3 shows the timing diagram for Virtual Remote Sensing  (VRS).  A  new  cycle  begins  when  the  power supply and VRS close the loop around V OUT  (Regulate VOUT  = H). Both V OUT  and I OUT  slew and settle to a new value, and these values are stored in the Virtual Remote Sense (T rack V OUTHIGH  = L and T rack I OUT  = L). The V OUT feedback loop is opened and a new feedback loop is set up commanding the power supply to deliver 90% of the previously measured current (0.9 I OUT ). V OUT  drops to a new value as the power supply reaches a new steady state, and this information is also stored in the Virtual Remote Sense.  At  this  point,  the  change  in  the  output  voltage (∆V OUT ) for a -10% change in output current has been measured and is stored in the Virtual Remote Sense. This voltage is used during the next VRS cycle to compensate for voltage drops due to wiring resistance.

<!-- image -->

Figure A2. Virtual Remote Sensing Eliminates Sense Wires

<!-- image -->

Figure A3. Simplifi  ed Virtual Remote Sense Timing Diagram. State Machine Driven Sequence Samples and Stores Information Necessary to Set Appropriate Power Supply Voltage to Correct for Wiring Losses

<!-- image -->

an126fa

## APPENDIX B

## Design Guidelines for LT4180 VRS Circuits

## INTRODUCTION

The LT4180 is designed to interface with a variety of power supplies and regulators having either an external feedback or control pin. In Figure B1, the regulator error amplifi  er (which is a g m amplifi  er) is disabled by tying its inverting input to ground. This converts the error amplifi  er into a constant-current source which is then controlled by the drain pin of the L T4180. This is the preferred method of interfacing because it eliminates the regulator error amplifi  er from the control loop which simplifi  es compensation and provides best control loop response.

For proper operation, increasing control voltage should correspond to increasing regulator output. For example, in the case of a current mode switching power supply, the control pin ITH should produce higher peak currents as the ITH pin voltage is made more positive.

Isolated power supplies and regulators may also be used by adding an opto-coupler (Figure B2). LT4180 output voltage INTV CC  supplies power to the opto-coupler LED. In situations where the control pin V C   of  the regulator may exceed 5V , a cascode may be added to keep the DRAIN pin of the LT4180 below 5V (Figure B3). Use a Low VT MOSFET for the cascode transistor .

<!-- image -->

Figure B1. Nonisolated Regulator Interface

Figure B2. Isolated Power Supply Interface

<!-- image -->

Figure B3. Cascoded DRAIN Pin for Isolated Supplies

<!-- image -->

an126fa

<!-- image -->

## DESIGN PROCEDURE

The fi  rst step in the design procedure (Figure B4) is to determine  whether  the  L T4180  will  control  a  linear  or switching  supply/regulator .  If  using  a  switching  power supply or regulator , it is recommended that the supply be synchronized to the LT4180 by connecting the OSC pin to the SYNC pin (or equivalent) of the supply.

If the power supply is synchronized to the LT4180, the power supply switching frequency is determined by:

<!-- formula-not-decoded -->

Recommended values for R OSC  are between 20k and 100k (with 30.1k the optimum for best accuracy) and greater than 100pF for C OSC . C OSC  may be reduced to as low as 50pF , but oscillator frequency accuracy will be somewhat degraded.

The following example synchronizes a 250kHz switching power supply to the LT4180. In this example, start with ROSC  = 30.1k:

<!-- formula-not-decoded -->

This example uses 470pF . For 250kHz:

<!-- formula-not-decoded -->

The closest standard 1% value is 34k.

The next step is to determine the highest practical dither frequency.  This  may  be  limited  either  by  the  response time of the power supply or regulator , or by the propagation time of the wiring connecting the load to the power supply or regulator .

<!-- image -->

Figure B4. Design Flow Chart

<!-- image -->

an126fa

## Application Note 126

First  determine the settling time (to 1% of fi  nal value) of  the  power  supply.  The  settling  time  should  be  the worst-case value (over the whole operating envelope: V IN , I LOAD , etc.).

<!-- formula-not-decoded -->

For  example,  if  the  power  supply  takes  1ms  to  settle (worst-case) to within 1% of fi  nal value:

<!-- formula-not-decoded -->

Next, determine the propagation time of the wiring. In order to ignore transmission line effects, the dither period should be approximately twenty times longer than this. This will limit dither frequency to:

<!-- formula-not-decoded -->

where V F  is the velocity factor (or velocity of propagation), and L is the length of the wiring (in feet).

For example, assume the load is connected to a power supply  with  1000ft  of  CAT5  cable.  Nominal  velocity  of propagation is approximately 70%.

<!-- formula-not-decoded -->

The maximum dither frequency should not exceed F1 or F2 (whichever is less):

<!-- formula-not-decoded -->

Continuing this example, the dither frequency should be less than 500Hz (limited by the power supply).

With the dither frequency known, the division ratio can be determined:

<!-- formula-not-decoded -->

The nearest division ratio is 512 (set DIV0 = L, DIV1 = DIV2 = H). Based on this division ratio, nominal dither frequency will be:

<!-- formula-not-decoded -->

After the dither frequency is determined, the minimum load decoupling capacitor can be determined. This load capacitor must be suffi  ciently large to fi  lter out the dither signal at the load.

<!-- formula-not-decoded -->

where C LOAD   is  the  minimum  load  decoupling  capacitance, RWIRE   is  the  minimum  wiring  resistance  of  one  conductor  of the  wiring  pair ,  and  f DITHER   is  the  minimum  dither  frequency.

Continuing the example, our CAT5 cable has a maximum 9.38Ω/100m conductor resistance.

Maximum wiring resistance is:

<!-- formula-not-decoded -->

With  an  oscillator  tolerance  of  ±15%,  the  minimum dither frequency is 414.8Hz, so the minimum decoupling capacitance is:

<!-- formula-not-decoded -->

This is the minimum value. Select a nominal value to account for all factors which could reduce the nominal, such as initial tolerance, voltage and temperature coeffi  cients and aging.

## CHOLD Capacitor Selection and Compensation

## CHOLD1

A  47nF  capacitor  will  suffi  ce  for  most  applications.  A smaller value might allow faster recovery from a sudden load change, but care must be taken to ensure full load p-p ripple at this node is kept within 5mV:

<!-- formula-not-decoded -->

For a dither frequency of 488Hz:

<!-- formula-not-decoded -->

NPO ceramic or other capacitors with low leakage and dielectric  absorption  should  be  used  for  all  HOLD  capacitors.

Set CHOLD4 to 1µF. This value will be adjusted later .

an126fa

<!-- image -->

## Compensation

Start with a 47pF capacitor between the COMP and DRAIN pins of the L T4180. Add an RC network in parallel with the 47pF capacitor , 10k and 10nF are good starting values. Once the output voltage has been confi  rmed to regulate at the desired level at no load, increase the load current to the 100% level and monitor the wire current (dither current) with a current probe. Verify the dither current resembles a square-wave with the desired dither frequency.

If the output voltage is too low, increase the value of the 10k resistor  until  some  overshoot  is  observed  at  the  leading edge of the dither current waveform. If the output voltage is still too low, decrease the value of the 10nF capacitor and repeat the previous step. Repeat this process until the full load output voltage increases to within 1% below the no load level. Refer to Figures B5a, B5b and B5c, which show compensation of the 12V 1.5A Buck Regulator Application on the data sheet. Check for proper voltage drop correction over the load range. The 'dither current' should have good half-wave symmetry. Namely, waveform should have similar rise and fall times, enough settling time at top and bottom and minimum to no over/undershoot.

<!-- image -->

Figure B5a. Dither Current and V OUT  with 10nF , 10k Compensation 1.5A Load

Figure B5b. Dither Current and V OUT  with 10nF , 37k Compensation 1.5A Load

<!-- image -->

<!-- image -->

Figure B5c. Dither Current and V OUT  with 3.3nF , 28k Compensation 1.5A Load

<!-- image -->

## Set Final Value of CHOLD4

Set  the  minimum  value  for  CHOLD4,  by  performing  a transient load test of 30% to 60% of the load and set the value of CHOLD4 to where a nicely damped waveform is observed. Refer to Figures B6a and B6b for an illustration.

After all the CHOLD values have been fi  nalized, check for proper voltage drop correction and converter behavior (start-up, regulation etc.), over the load and input voltage ranges.

Figure B6a. 500mA to 1A T ransient Response Test with CHOLD4 = 25nF CHOLD4 Too Small

<!-- image -->

Figure B6b. 500mA to 1A T ransient Response Test with CHOLD4 = 47nF Nicely Damped Behaviour

<!-- image -->

an126fa

## Setting Output Voltage, Undervoltage and Overvoltage Thresholds

The RUN pin has accurate rising and falling thresholds which may be  used  to  determine  when  Virtual  Remote  Sense operation begins. Undervoltage threshold should never be set lower than the minimum operating voltage of the LT4180 (3.1V).

The overvoltage threshold should be set slightly greater than the highest voltage which will be produced by the power supply or regulator:

<!-- formula-not-decoded -->

VOUT(MAX)  should never exceed 1.5 · V LOAD

Since the RUN and OV pins connect to MOSFET input comparators, input bias currents are negligible and a common voltage divider can be used to set both thresholds (Figure B7).

Figure B7. Voltage Divider for UVL and OVL

<!-- image -->

The voltage divider resistors can be calculated from the following equations:

<!-- formula-not-decoded -->

where R T  is the total divider resistance and V OV  is the overvoltage set point.

Find  the  equivalent  series  resistance  for  R2  and  R3  (R SERIES ). This resistance will determine the RUN voltage level.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Where  V UVL   is  the  RUN  voltage  and  V OUT(NOM)   is  the nominal output voltage desired.

For example, with V UVL = 4V , V OV  = 7.5V and V OUT(NOM)  = 5V ,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## RSENSE  SELECTION

Select  the  value  of  R SENSE   so  that  it  produces  a  100mV  voltage drop at maximum load current. For best accuracy, V IN and SENSE should be Kelvin connected to this resistor .

an126fa

<!-- image -->

## Soft-Correct Operation

The  LT4180  has  a  soft-correct  function  which  insures orderly  start-up  (Figure  B8).  When  the  RUN  pin  rising threshold is fi  rst  exceeded  (indicating  V IN has  crossed its undervoltage lockout threshold), power supply output voltage is set to a value corresponding to zero wiring voltage drop (no correction for wiring). Over a period of time (determined by C HOLD4 ), the power supply output voltage ramps up to account for wiring voltage drops, providing best load-end voltage regulation. A new soft-correct cycle is  also  initiated  whenever  an  overvoltage  condition  occurs.

Figure B8. Soft-Correct Operation, C HOLD4  = 1µF

<!-- image -->

## Using Guard Rings

The  LT4180  includes  a  total  of  four  track/holds  in  the Virtual Remote Sense path. For best accuracy, all leakage sources on the CHOLD pins should be minimized.

At very low dither frequencies, the circuit board layout may include guard rings which should be tied to their respective guard ring drivers.

To  better  understand  the  purpose  of  guard  rings,  a  simplifi  ed model of hold capacitor leakage (with and without guard rings) is shown in Figure B9. Without guard rings, a large difference voltage may exist between the hold capacitor (Pin 1) node and adjacent conductors (Pin 2) producing substantial leakage current through the leakage resistance (R LKG ). By adding a guard ring driver with approximately the  same  voltage  as  the  voltage  on  the  hold  capacitor  node, the  difference  voltage  across  R LKG1   is  reduced  substantially thereby reducing leakage current on the hold capacitor .

<!-- image -->

Figure B9. Simplifi  ed Leakage Models (with and without Guard Rings)

<!-- image -->

## Synchronization

Linear and switching power supplies and regulators may be used with the LT4180. In most applications regulator interference should be negligible. For those applications where accurate control of interference spectrum is desirable,  an  oscillator  output  has  been  provided  so  that switching supplies may be synchronized to the LT4180 (Figure B10). The OSC pin was designed so that it may directly  connect  to  most  regulators,  or  drive  opto-isolators (for isolated power supplies).

Figure B10. Clock Interface for Synchronization

<!-- image -->

## Spread Spectrum Operation

Virtual  remote  sensing  relies  on  sampling  techniques. Because switching power supplies are  commonly used, the LT4180 uses a variety of techniques to minimize potential interference (in the form of beat notes which may occur between the dither frequency and power supply switching frequency). Besides several types of internal fi  ltering, and the option for VRS/power supply synchronization, the LT4180 also provides spread spectrum operation.

By  enabling  spread  spectrum  operation,  low  modulation  index  pseudo-random  phasing  is  applied  to Virtual  Remote  Sense  timing.  This  has  the  effect  of converting any remaining narrow-band interference into broadband noise, reducing its effect.

## Increasing Voltage Correction Range

Correction range may be slightly improved by regulating INTV CC   to  5V .  This  may  be  done  by  placing  an  LDO  between VIN  and INTV CC . Contact Linear Technology Applications for more information.

an126fa

<!-- image -->

<!-- image -->

<!-- image -->