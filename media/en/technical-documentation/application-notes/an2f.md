<!-- lastmod 2018-03-19 -->
<!-- image -->

## August 1984

## Performance Enhancement Techniques for Three-Terminal Regulators

Jim Williams

Three terminal regulators provide a simple, effective solution  to  voltage  regulation  requirements.  In  many  situations the regulator can be used with no special considerations. Some applications, however , require special techniques to enhance the performance of the device.

Probably the most common modifi  cation involves extending  the  output  current  of  regulators.  Conceptually,  the simplest way to  do  this  is  by  paralleling  devices.  In  practice, the voltage output tolerance of the regulators can cause problems. Figure 1 shows a way to use two regulators to achieve an output current equal to their sum. This circuit capitalizes on the 1% output tolerance of the specifi  ed regulators to achieve a simple paralleled confi  guration. Both regulators sense from the same divider string and the small value resistors provide ballast to account for the slightly differing output voltages. This added impedance degrades total circuit regulation to about 1%.

<!-- image -->

Figure 2 shows another way to extend current capability in a regulator . Although this circuit is more complex than Figure  1,  it  eliminates  the  ballasting  resistor's  effects and has a fast-acting logic-controlled shutdown feature. Additionally, the current limit may be set to any desired value. This circuit extends the 1A capacity of the L T ® 1005 multifunction  regulator  to  12A,  while  retaining  the  L T1005's enable  feature  and  auxiliary  5V  output.  Q1,  a  booster transistor ,  is  servo-controlled  by  the  L T1005,  while  Q2 senses the current dependent voltage across the 0.05Ω shunt. When the shunt voltage is large enough, Q2 comes on, biasing Q3 and shutting down the regulator via the LT1005's enable pin. The shunt's value can be selected for the desired current limit. The 100°C thermo-switch limits dissipation in Q1 during prolonged short circuits by disabling the LT1005. It should be mounted on Q1's heat sink.

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

Figure 1

<!-- image -->

## Application Note 2

Boosted regulator schemes of this type are often poorly dynamically damped. Such improper loop compensation results in large output transients for shifts in the load. In particular ,  because  Q1's  common emitter confi  guration has voltage gain, transients approaching the input voltage are possible when the load drops out. Here, the 100µF capacitor damps Q1's tendency to overshoot, while the 20Ω value provides turn-off  bias.  The  250µF  unit  maintains Q1's emitter at DC. Figure 3 shows that this 'brute force' compensation works quite well. Normally the regulator sees no load. When T race A goes high, a 12A load (regulator output current is T race C) is placed across the output terminals. The regulator output voltage recovers quickly, with minimal aberration.

While the 100µF output capacitor aids stability, it prevents the  regulator  output  from  dropping  quickly  when  the  enable command is given. Because Q1 cannot sink current, the 100µF unit's discharge time is load limited. Q4 corrects this problem, even when there is no load. When the enable command is given (T race A, Figure 4) Q3 comes on, cutting off the L T1005 and forcing Q1 off. Simultaneously, Q4 comes on, pulling down the regulator output (T race B),  and sinks the 100µF capacitor's discharge current (T race C). If fast turn-off is not needed, Q4 may be omitted.

<!-- image -->

Figure 2

<!-- image -->

Figure 3

<!-- image -->

Figure 4

<!-- image -->

Power dissipation control is  another  area  where  regulators can be helped by additional circuitry. Increasing heat sink area can be used to offset dissipation problems, but is a wasteful  and  ineffi  cient  approach.  Instead,  the  regulator  can be placed  within  a  switched-mode  loop  that  servo-controls the voltage across the regulator . In this arrangement the regulator  functions  normally  while  the  switched-mode  control  loop  maintains the voltage across it at a minimal value, regardless of line or load changes. Although this approach is not quite as effi  cient as a classical switching regulator , it  offers lower noise and the fast transient response of the linear regulator . Figure 5 details a DC driven version

## Application Note 2

of the circuit. The L T350A functions in the conventional fashion, supplying a regulated output at 3A capacity. The remaining components form the switched-mode dissipation limiting control. This loop forces the potential across the L T350A to equal the 3.7V value of V Z . When the input of the regulator (T race A, Figure 6) decays far enough, the LT1018 output (T race B) switches low, turning on Q1 (Q1 collector is T race D). This allows current fl  ow (T race C) from the circuit input into the 4500µF capacitor , raising the  regulator's  input  voltage.  When  the  regulator  input rises far enough, the comparator goes high, Q1 cuts off and the capacitor ceases charging.

<!-- image -->

Figure 5

<!-- image -->

Figure 6

<!-- image -->

## Application Note 2

The 1N4003 damps the fl  yback spike of the current-limiting inductor . The 4.7kΩ unit ensures circuit start-up and the 68pF-1MΩ combination sets loop hysteresis at about 80mVP-P  .  This  free-running  oscillation  control  mode substantially reduces dissipation in the regulator , while preserving its performance. Despite changes in the input voltage,  different  regulated  outputs  or  load  shifts,  the loop always ensures the minimum possible dissipation in the regulator .

Figure 7 shows the dissipation limiting technique applied in a more sophisticated circuit. The AC-powered version provides 0V-35V , 10A regulation under high line-low line (90VAC-140VAC) conditions with good effi  ciency. In this version,  two  SCRs  and  a  center-tapped  transformer  source power to the inductor-capacitor combination. The transformer output is also diode rectifi  ed (T race A, Figure 8), divided down, and used to reset the 0.1µF unit (T race B)

<!-- image -->

Figure 7

<!-- image -->

via C1. The resulting AC line synchronous ramp at C1's output is  compared to  A1's  offset  output  by  C2.  A1's  output represents the deviation from the V Z  value that the loop is trying to force across the L T1038. When the ramp output exceeds C2's '+'  input  value,  C2  pulls  low,  dumping  current through T1's primary (T race C). This fi  res the appropriate SCR and a path from the main transformer to the LC pair occurs (T race D). The resultant current fl  ow (T race E) is limited by the inductor and charges the capacitor . When the AC line cycle drops low enough, the SCR commutates and charging ceases. On the next half cycle the process repeats, except that the alternate SCR does the work. In this fashion, the loop controls the phase angle at which the SCRs fi  re to keep the voltage across the L T1038 at V Z

(3.7V). As a result, the circuit functions over all line, load and output voltage conditions with good effi  ciency. The 1.2V LT1004 at the LT1038 allows the output voltage to be set down to 0.00 and the 2N3904 clamp at A1 prevents loop 'hang-up'. Figure 7A shows a way to trigger the  SCRs without using a transformer .

Although A1's output is an analog voltage, the AC-driven nature of the circuit makes it approximate a smoothed, sample loop response. Conversely, the regulator constitutes a true linear system. Because these two feedback systems  are  interlocked,  frequency  compensation  can be diffi  cult.

<!-- image -->

Figure 7A

<!-- image -->

Figure 8

<!-- image -->

## Application Note 2

In  practice,  A1's  1µF  capacitor  keeps  dissipation  loop gain at a low enough frequency for stable characteristics, without infl  uencing the L T1038's transient response characteristic. T race A, Figure 9 shows the output noise while the circuit is  operating at  35V into  a  10A  load  (350W).  Note the absence of fast switching transients and harmonics. The output noise is made up of residual 120Hz ripple and regulator noise. Refl  ected noise into the AC power line is also negligible (T race B) because the inductor limits current rise time to about 1ms, much slower than the normal switching supplies. Figure 10 shows a plot of effi  ciency versus output voltage for a 10A load. At low output voltages,  where  the  static  losses  across  the  regulator  and  SCRs are signifi  cant, effi  ciency suffers, but 85% is attained at the upper extreme.

Figure 9

<!-- image -->

High voltage output is another area for regulator enhancement. In theory, because the regulator does not have a ground pin, it can regulate high voltages. In normal operation the regulator fl  oats at the supply's upper level, and as long as  the  V IN -V OUT   maximum differential  is  not  exceeded there are no problems. However , if the output is shorted, the V IN -VOUT  maximum is exceeded and device destruction will occur . The circuit of Figure 11 shows a complete high voltage regulator that delivers 100V at 100mA and withstands shorts to ground. Even at 100V output the LT317A functions in the normal mode, maintaining 1.2V between its output and adjustment pin.

<!-- image -->

Figure 10

<!-- image -->

Figure 11

<!-- image -->

Under these conditions the 30V Zener is off and Q1 conducts. When an output short occurs, the Zener conducts, forcing Q1's base to 30V . This causes Q1's emitter to clamp 2 V BE s below V Z , well within the V IN -VOUT  rating of the regulator .  Under  these  conditions,  Q1,  a  high  voltage  device, sustains 90V V CE  at whatever current the transformer and the regulator's current limit will support. The transformer specifi  ed saturates at 130mA, keeping Q1 well within its safe area as it dissipates 12W . If Q1 and the L T317A are thermally coupled, the regulator will soon go into thermal shutdown and oscillation will commence. This action will continue, protecting the load and the regulator as long as the output remains shorted. the 500pF capacitor and the 10Ω-0.02µF damper aid transient response and the diodes provide safe discharge paths for the capacitors.

This approach to high voltage regulation is primarily limited by the power dissipation capability of the device in series with the regulator . Figure 11A uses a vacuum tube (remember them?) to achieve very high short-circuit dissipation capability. The tube allows high voltage operation and is extremely tolerant of overloads. This circuit allows the LT317A to control 600W at 2000V (V1's plate limit is 300mA) with full short-circuit protection.

<!-- image -->

Figure 11A

<!-- image -->

## Application Note 2

Power is not the only area in which regulator performance can be augmented. Figure 12 shows a way to increase the stability of a regulator's output over time and temperature. This is particularly useful in powering strain gauge-based transducers. In this circuit the output voltage is divided down and compared to the 2.5V  reference  by  A1,  a  precision amplifi  er . A1's output is used to force the L T317A's adjustment pin to whatever voltage is required to maintain the 10V output. A1 contributes negligible error . The resistors specifi  ed will track within 5ppm/°C and the reference contributes about 20ppm/°C. The regulator's internal circuitry protects against short circuits and thermal overload.

Figure 13's circuit allows a regulator to remotely sense the feedback voltage, eliminating the effects of voltage drop in the supply lines. This is a concern where high currents must be transmitted over relatively long supply rails or PC traces. Figure 13's circuit uses A1 to sense the voltage at the point of load. A1's output, summed with the regulator's output,  modifi  es  the  adjustment  pin  voltage  to  compensate for the voltage lost across R DROP . The feedback divider is returned through a separate lead from the load, completing the remote sensing scheme. The 5µF capacitor fi  lters noise and the 1k value limits bypass capacitor discharge when power is turned off.

Figure 12

<!-- image -->

## Application Note 2

A fi  nal circuit allows voltage regulator-powered circuity to run  from  110VAC  or  220VAC  without  having  to  switch  transformer windings. Regulator dissipation does not increase for 220VAC inputs. In Figure 14, when T1 is driven from 110VAC, the LT1011 output goes high, allowing the SCR to receive gate bias through the 1.2k resistor . The 1N4002 is off. T1's output is rectifi  ed by the SCR and the regulator sees about 8.5V at its input. If T1 is plugged into a 220VAC source, the negative input at the L T1011 is driven beyond 2.5V and the device's output clamps low. This steers the SCR's gate bias to ground through the LT1011's output transistor . The diodes in the L T1011 output line prevent reverse voltages from reaching the SCR or the LT1011 output. Now, the SCR goes off and the 1N4002 sources current to the regulator from T1's center tap. Although T1's input voltage has doubled, its output potential has halved and the regulator power dissipation remains the same. Figure 15 shows the AC line input versus regulator input voltage transfer function. The switch to center tap drive occurs midway between 110VAC and 220VAC. The hysteresis, a desirable characteristic, occurs because T1's output voltage shifts with the step change in loading.

<!-- image -->

an2f

<!-- image -->

<!-- image -->