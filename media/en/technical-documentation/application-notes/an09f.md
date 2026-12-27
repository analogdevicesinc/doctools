<!-- lastmod 2018-03-19 -->
<!-- image -->

## August 1986

## Application Considerations and Circuits for a New Chopper-Stabilized Op Amp

Jim Williams

A great deal of progress has been made in op amp DC characteristics.  Carefully  executed  designs  currently  available provide sub-microvolt V OS ∆ T drift, low bias currents and open-loop gains exceeding one million. Considerable design and processing advances were required to achieve these specifi  cations. Because of this, it is interesting to note  that  amplifi  ers  with  even  better  DC  specifi  cation were  available  in  1963  (Philbrick  Researches  Model SP656). Although these modular amplifi  ers were large and expensive (≈3" × 2" × 1.5" at $195.00 1963 dollars) by modern standards, their DC performance anticipated today's best monolithic amplifi  ers while using relatively primitive  components. This was accomplished by employing chopper-stabilization techniques (see Box 'Choppers, Chopper-Stabilization and the LTC ® 1052') instead of the more common DC-differential stage approach.

The chopper-stabilized approach, developed by E. A. Goldberg in 1948, uses the amplifi  er's input to amplitude modulate an AC carrier .  This  carrier ,  amplifi  ed  and  synchronously demodulated back to DC, furnishes the amplifi  er's output. Because the DC input is translated to and amplifi  ed as an AC signal, the amplifi  er's DC terms have no effect on overall  drift.  This  is  the  reason  chopper-stabilized  amplifi  ers are  able  to  achieve  signifi  cantly  lower  time  and  temperature drifts than classic differential types. Additionally, the AC processing of the signal  aids  low  frequency  amplifi  er  noise performance and eliminates many of the careful design and layout procedures necessary in a classic differential approach. The most signifi  cant  trade-off  is  increased  complexity.  The  chopping  circuitry  and  sampled  data  operation of these amplifi  ers require signifi  cant attention for good results.  Additionally,  the  AC  dynamics  of  chopper-stabilized amplifiers are complex if bandwidths greater than the chopping carrier frequency are required.

The LTC1052 is a third generation monolithic chopperstabilized amplifi  er . As the table in Figure 1 shows, it is signifi  cantly  better  than  previous  monolithic  chopper-stabilized  amplifi  ers  in  several  areas.  For  comparison  purposes,

L , L T , L TC, L TM, Linear Technology and the Linear logo are registered trademarks of Linear Technology Corporation. All other trademarks are the property of their respective owners.

| PARAMETER | LTC1052 CHOPPER- STABILIZED | ICL7652 CHOPPER- STABILIZED | HA2904/5 CHOPPER- STABILIZED | AD547 FET | LM11 LOW I B BIPOLAR | LT1012 LOW I B BIPOLAR |
| - | - | - | - | - | - | - |
| E OS - 25°C | ±5µV | ±5µV | ±50µV | ±250µV | ±300µV | ±35µV |
| E OS ∆ T/°C | 0.05µV/°C | 0.05µV/°C | 0.4µV/°C | 1µV/°C | 3µV/°C | 1.5µV/°C |
| Noise (1Hz BW) | 0.5µV P-P Typ | 0.2µV P-P Typ* | Specified as 900nV/√ Hz at | 4µV P-P | 6µV P-P | 0.5µV P-P |
|  |  |  | 10Hz** |  | R S = 100kΩ |  |
| Open-Loop Gain | 120dB | 120dB (25°C) | 5 × 10 8 Typ | 2.5 × 10 5 | 2.5 × 10 5 | 3 × 10 5 |
| Bias Current-25°C | 30pA | 30pA | 150pA Typ | 25pA | 50pA | 100pA |
| CMRR | 120dB | 110dB (25°C) | 120dB | 80dB | 110dB | 114dB |
| PSRR | 120dB | 110dB (25°C) | 120dB | 100dB | 100dB | 114dB |
| Input Common Mode Range | V + /-2.3V | V + /-1.5V | ±10V at | V + /-2V | V + /-0.5V | V + /-1.5V |
|  | V - /+0V | V - /+0.7V | ±15V Supply | V - /+3V | V - /+1.5V | V - /+1.5V |
| Slew Rate | 4V/µs | 0.5V/µs | 2.5V/µs | 3V/µs | 0.3V/µs | 0.1V/µs |
| GBW | 1MHz | 0.45MHz | 3MHz | 1MHz | 0.8MHz | 0.8MHz |

Figure 1

<!-- image -->

an9f

## Application Note 9

conventional  FET  input  and  bias  current  compensated bipolar types are also listed. Noise has been a particular concern with previous monolithic chopper designs and Figure 2 is a strip chart of the L TC1052's performance at two measurement bandwidths. Additionally, the L TC1052's input common mode range includes V - , making single supply operation more practical.

Considerable  attention  to  DC  parasitics,  particularly  thermal EMFs, is required if the L TC1052's ultralow drift is to be fully  utilized.  Any  connection  of  dissimilar  metals  produces a potential which varies with the junction's temperature (Seeback effect). As temperature sensors, thermocouples exploit this phenomenon to produce useful information. In  low  drift  amplifi  er  circuits  the  effect  is  probably  the primary source of error . Connectors, switches, relay con- tacts, sockets, wire and even solder are all candidates for thermal EMF generation. It is relatively clear that connectors and sockets can form thermal junctions. However , it is not at all obvious that junctions of wire from different manufacturers can easily generate 200nV/°C  -four times the LTC1052's drift specifi  cation! Figure 3 shows a plot obtained for such a wire junction. Even solder can become an error term at low levels, creating a junction with copper or Kovar wires or PC traces (see Figure 4).

Minimizing thermal EMF induced errors is possible if judicious attention is given to circuit board layout. In general, it is good practice to limit the number of junctions in the amplifi  er's input signal path. Avoid connectors, sockets, switches and other potential error sources to the extent possible. In some cases this will not be possible. In these instances, attempt to balance the number and type of junctions in  the  amplifi  er  inputs  so  that  differential  cancellation occurs. Doing this may involve deliberately creating and introducing junctions to  offset  unavoidable  junctions.  This practice, borrowed from standard lab procedures, can be quite effective in reducing thermal EMF originated drifts. Figure 5 shows a simple example where a nominally unnecessary resistor is included to promote such thermal balancing. For remote signal sources such as transducers, connectors may be unavoidable. In these cases choose a connector specifi  ed for relatively low thermal EMF activity and ensure a  similarly  balanced  approach  in  routing  signals through the connector , along the circuit board and to the amplifi  er . If some imbalance is unavoidable, deliberately introduce an intentional counterbalancing junction. In all cases maintain the junctions in close physical proximity, which will  keep  them  at  the  same  temperature.  Avoid  drafts and temperature gradients, which can introduce thermal imbalances  and  cause  problems.  Figure  6  shows  the LTC1052 set up in a test circuit to measure its temperature stability. The lead lengths of the resistors connected to the amplifi  er's inputs are identical. The thermal capacity each input sees is also balanced because of the symmetrical connection of the resistors and their identical size. Thus, thermal EMF induced shifts are equal in phase and amplitude and cancellation occurs. Very slight air currents can still  affect even this arrangement. Figure 7 shows strip charts of output noise with the circuit covered by a small Styrofoam cup (HANDI-KUP Company Model H8-S) and with no cover in 'still' air . This data illustrates why it is often prudent to enclose the LTC1052 and its attendant components inside some form of thermal baffl  e.

<!-- image -->

Figure 2. LTC1052 Input Noise Voltage

<!-- image -->

Figure 3. Thermal EMF Generated by T wo Wires

<!-- image -->

Figure 4. Solder-Copper Thermal EMFs

<!-- image -->

<!-- image -->

Figure 5. Typical Thermal Layout Considerations

<!-- image -->

Thermal EMFs are the most likely,  but  not  the  only,  potential low level error source. Electrostatic and electromagnetic shielding  may  be  required.  Power  supply  transformer fi  elds are notorious sources of errors often mistakenly attributed to amplifi  er DC drift and noise. A transformer's magnetic fi  eld impinging on a PC trace can easily generate microvolts across that conductor in accordance with well-known magnetic theory. The amplifi  er cannot distinguish between this spurious signal and the desired input. Attempts to eliminate the problem by rolling off amplifi  er gain with a feedback capacitor may work, but often the fi  ltered  version  of  the  undesired  pickup  masquerades  as  an unstable DC term in the output. The most direct approach is to use shielded transformers, but careful layout may be equally effective and less costly. A circuit which requires the transformer to be close by to achieve a good quality grounding scheme may be distributed by the transformer's magnetic fi  eld. An RF choke connected across a scope probe can determine the presence and relative intensity of transformer fi  elds, aiding layout experimentation.

Figure 6. Recommended Drift Test Circuit

<!-- image -->

an9f Another source of parasitic error is stray leakage current. The LTC1052's 30pA bias current allows operation from very high source impedances. In such cases it is desirable to  prevent  stray  leakage  currents  from  reaching  the  inputs. The simplest way to do this is to connect the amplifi  er inputs directly to the signal source via a Tefl  on standoff. Because the amplifi  er inputs never contact the PC board, stray leakage currents do not affect them. Although this approach is effective, its implementation may not be acceptable in production. Guarding is another technique to minimize board leakage effects. The guard is a PC trace completely encircling the input. This trace is driven (see Figure 8) at  a  potential  equal  to  that  of  the  input,  preventing leakage to the amplifi  er input terminal. On PC boards, the guard should enclose the input(s) to be protected, with signal connections made directly to the amplifi  er input.

Figure 7. DC-to-1Hz Noise Test Circuit

<!-- image -->

A fi  nal form of parasitic is on particular to all carrier-based amplifi  ers. If the amplifi  er is operating in a circuit which contains clocking or oscillation with substantial harmonic content at or near its carrier frequency (e.g., from another LTC1052), erratic operation is possible. This is particularly the  case  if  inductors  or  transformers  radiate  magnetic fi  elds related to the clocking or oscillation. The undesired interaction  between  the  amplifi  er's  chopping  sequence  and the externally generated AC signals may cause mixing the beat frequencies to occur , resulting in errors in the output. The LTC1052 is not particularly sensitive in this regard, but synchronizing its internal oscillator with external circuit clocking precludes this problem. The 14-pin version of the L TC1052 features a pin which allows the internal clock to  be  synchronized to an external signal. Input signals containing  substantial  AC  content  may  also  cause  this

an9f problem if the AC signal has strong spectral components related to the chopping frequency. In applications where such AC input components exist, it may be necessary to drive the L TC1052 from an external clock source at a frequency which has no harmonic relationship with the input signal. For example, a 372Hz clock frequency will prevent 60Hz input components from affecting amplifi  er operation.

<!-- image -->

## Applications

Once alerted to the potential  problems previously outlined, the engineer is prepared to design circuits around the LTC1052. The most obvious applications are at low level DC, where the low drift will improve performance over  other  amplifi  ers.  More  subtlely,  it  is  possible  to exploit the L TC1052's low offset uncertainties to extend the  dynamic  range  of  circuit  operation.  The  circuits which follow demonstrate these points, using relatively straightforward examples of improvements in low level, precision performance. Additional, less obvious, circuits use the L TC1052 to stabilize and enhance the performance of a variety of functions including data converters, buffers and comparators.

## Standard Grade Variable Voltage Reference

Figure 9 diagrams a standard lab grade variable voltage reference. This circuit combines a pair of L TC1052s with high grade saturated standard cells and other components to  produce  an  extremely  stable  reference  source.  The  circuit may be used to calibrate 6 1/2 digit voltmeters, ultrahigh resolution data converters and other apparatus requiring high order traceability to primary standards.

<!-- image -->

Figure 8. Guarding Technique and Typical Layout

<!-- image -->

Figure 9. Standard Grade Variable Voltage Reference

<!-- image -->

an9f

## Application Note 9

The SCO-106 saturated cells furnish a reference voltage which is buffered and amplifi  ed to precisely 10V by A1. A1's output drives a seven place settable Kelvin-Varley divider  with  1ppm  accuracy.  A2's  low  bias  current  and  high CMRR allow it to unload the divider without introducing signifi  cant  error .  To  calibrate  this  circuit,  adjust  A1's  output for exactly 10V by selecting the feedback resistor and fi  ne trimming the 20MΩ potentiometer. A1's output should be measured with equipment having order traceability to primary NBS standards. Once calibrated, this circuit will provide worst-case 0.0014%  accuracy  over  one  year's time and ±5°C temperature excursions. Figure 10 details error  sources.  Note  that  the  amplifi  ers  contribute  only about 1.3ppm (0.00013%) of the total.

## Ultra-Precision Instrumentation Amplifi  er

An ultra-precision instrumentation amplifi  er appears in Figure 11. This circuit offers greater accuracy and lower drift  than  any  commercially available IC, hybrid or module.

SCO-106 Reference/2ppm/Year

- = 2ppm

A1 - 0.05µV/°C × A = 3 × 5°C = 0.75µV

- = 0.075ppm

A2 - 0.05µV/°C × A = 1 × 5°C = 0.25µV

- = 0.025ppm

A1 + A2 Time Drift/Year = 2µV

- = 0.02ppm

KVD - 0.5ppm/°C × 5°C + 1ppm/Year = 3.5ppm

- = 3.5ppm

Resistors - 0.1ppm/°C Ratio 5°C + 2ppm/Year = 2.5ppm

- = 2.5ppm

A2 CMRR Error = 1ppm        1.2ppm

- = 1.2ppm

A2 Loading Error = 0.2ppm

9.32ppm

Figure 10. Error Sources for Ultra-Precision Voltage Reference

<!-- image -->

Figure 11. Ultra-Precision Instrumentation Amp

an9f Additionally, it will run from a single 5V power supply. The LTC1043 switched-capacitor instrumentation building block  provides  a  differential-to-single-ended  transition using a fl  ying capacitor technique. C1 alternately samples the  differential  input  signal  and  charges  ground  referred  C2 with this information. The L TC1052 measures the voltage across C2 and provides the circuit's output. Gain is set by the  ratio  of  the  amplifi  er's  feedback  resistors.  Normally,  the LTC1052's output stage can swing within 15mV of ground. If  operation  all  the  way  to  zero  is  required,  the  circuit  shown in dashed lines may be employed. This confi  guration uses the  remaining  L TC1043  section  to  generate  a  small  negative voltage by inverting the diode drop. This potential drives the 10k pull-down resistor , forcing the L TC1052's output into class A operation for voltages near zero. Note that the circuit's  switched-capacitor front end forms a sampled data fi  lter  allowing  common  mode  rejection  ratio  to  remain high, even with increasing frequency. The 0.0047µF unit sets front-end switching frequency at a few hundred hertz. The chart details circuit performance.

<!-- image -->

## High Performance Isolation Amplifi  er

Instrumentation amplifi  ers  cannot  be  used  to  signal  condition all differential signals. In factory and process control environments, severe grounding and common mode voltages often  mandate  the  requirement  for  isolation  amplifi  ers. Isolation amplifi  ers feature inputs which are galvanically isolated from their output and power connections. This allows the amplifi  er to ignore the effects of ground loops and  operate  at  input  common  mode  voltages  many times the power supply voltage. Implementing a precise, low drift isolation amplifi  er is not easy, and commercial units are quite expensive. Figure 12 shows a circuit with 0.03% transfer accuracy and the 50nV/°C input drift of the LTC1052. As shown, the circuit provides a gain of 1000 and will operate at 250V input common mode levels.

The circuit works by amplitude modulating the output of a signal conditioning amplifi  er through a transformer . A synchronous demodulator fi  lter  reconstructs  the  amplifi  er's original  output  and  furnishes  the  circuit's  output.  A  separate oscillator and transformer provide power to the amplifi  er , preserving galvanic isolation between the circuit's input and output ports.

Three 74C04 gates and their associated components form an oscillator which provides complementary drive to Q5

<!-- image -->

and Q6. These devices energize L1, which generates fl  oating power on the input side of the dashed barrier shown. Simultaneously, the oscillator provides slightly delayed complementary drive to the Q1-Q2 FET switches via the 330Ω-100pF network and the additional inverters. The fl  oating  power  produced  by  L1  is  rectifi  ed  and  fi  ltered and drives the LTC1052 (A1) via the Zener drops of  the transistors. The ±15V fl  oating power is brought out so it can be used to power transducers or other loads. Interaction  between  the  transformer's  chopping  carrier  and A1's internal oscillator is avoided by synchronizing the amplifi  er to the carrier via the two decade counters. Q3 and Q4, driven by opposing phase carrier signals derived from L1, chop A1's output into L2. This modulated signal information is received at L2's other winding. Because Q1 and Q2 are driven synchronously with Q3 and Q4, they  demodulate  the  amplitude  and  phase  (e.g.,  plus or minus polarity) information in the carrier . The 330Ω100pF network compensates for the slight skew in switch drive signals on opposing sides of L2, minimizing gain error . L2's output (Pin 2) is RC fi  ltered at A2, which also provides the circuit's output. Slight switching errors in the modulator-demodulator result in very small gain differences between positive and negative outputs at Pin 2 of L2. This effect is compensated by the diode-resistor network in A2's output, which provides a small decrease in gain for negative outputs.

Figure 13 shows the response of the isolation amplifi  er to a sine wave input. For this test, the fl  oating common and circuit  grounds  are  tied  together .  T race  A  is  the  input  applied to A1. T race B, taken at Pin 4 of L2, shows A1's amplifi  ed output  being  modulated  into  the  transformer .  T race  C, obtained at Pin 1 of L2, depicts the received modulated waveform as it is  synchronously  demodulated. The fi  ltered and fi  nal  output  of  A2  appears  in  T race  D.  The  25kHz  carrier limits full-power bandwidth of this circuit to about 500Hz, adequate for process control and transducer applications. The transformers used set a voltage breakdown specifi  cation of 250V , although higher levels are achievable with different devices. As shown, circuit gain is 1000, allowing amplifi  cation of a ±5mV signal riding on 250V of common mode to a ±5V output. Gain accuracy is 0.03% with a gain drift of typically 50ppm/°C. Input referred drift is set by the LTC1052's 50nV/°C specifi  cation.

an9f

## Application Note 9

<!-- image -->

15V

Figure 12. Precision Isolation Amplifi  er

<!-- image -->

Figure 13. Waveforms for Isolation Amplifer

<!-- image -->

To trim this circuit, tie A1's input to fl  oating common and adjust  the  zero  trim  for  0V  output.  Next,  connect  A1's input to a 5mV source and adjust the gain trim at A2 for exactly 5.000V OUT . Finally, connect A1's input to a -5mV source and select the 10MΩ value in A2's feedback path for a -5.000V output reading. Repeat this procedure until all three points are fi  xed.

## Stabilized, Low Input Capacitance Buffer (FET Probe)

A  recurring  requirement  in  automatic  semiconductor testing and probing equipment is for a highly stable unitygain buffer amplifi  er with low input capacitance. Such an amplifi  er is also useful for other circuit chores where it is desirable  to  accurately  monitor  a  point  without  introducing any signifi  cant AC or DC loading terms. Figure 14 shows such a circuit. Q1 and Q2 constitute a simple, high speed FET input buffer .  Q1  functions  as  a  source  follower ,  with  the Q2 current source load setting the drain-source channel current. The L T ® 1010 buffer provides output drive capability for cables or whatever load is required. Normally, this open-loop confi  guration  would  be  quite  drifty  because there is no DC feedback. The LTC1052 contributes this function to stabilize the circuit. It does this by comparing the fi  ltered circuit output to a similarly fi  ltered version of the input signal. The amplifi  ed difference between these signals is used to set Q2's bias, and hence Q1's channel current. This forces Q1's V GS  to whatever voltage is required to match the circuit's input and output potentials. The diode in Q1's source line ensures that the gate never forward biases and the 2000pF capacitor at A1 provides stable loop compensation. The RC network in A1's output prevents it from seeing high speed edges coupled through Q2's collector-base junction. A2's output is  also  fed  back  to the  shield  around  Q1's  gate  lead,  bootstrapping  the  circuit's effective input capacitance down to less than 1pF .

Figure 14. Fast, Stabilized FET Buffer

<!-- image -->

ALTERNATE BUFFER

<!-- image -->

## Application Note 9

The LT1010's 15MHz bandwidth and 100V/µs slew rate, combined with its 150mA output, are fast enough for most circuits. For very fast requirements, the alternate discrete component buffer shown will be useful. Although its output is current limited at 75mA, the GHz range transistors employed  provide  exceptionally  wide  bandwidth,  fast slewing and very little delay. Figure 15 shows the L TC1052 stabilized  buffer  circuit's  response  using  the  discrete  stage. Response is clean and quick, with delay inside 4ns. Note that rise time is limited by the pulse generator and not the circuit. For either stage, offset is set by the L TC1052 at 3µV , with gain about 0.95. It is worth noting that this circuit  performs the same function as commercial FET probes in the $1,000.00 range.

BOTH TRACES 0.5V/DIV

Figure 15. Stabilized Buffer Delay

<!-- image -->

## Chopper-Stabilized Comparator

It is often desirable to use a reasonably fast voltage comparator with low input offset drift. Such a device is useful in high resolution A/D converters, crossing detectors and anywhere else a precise, stable, high speed comparison must be made. Unfortunately, obtaining reasonable comparator speed and low input drift in a design is diffi  cult and monolithic comparators must be constructed around this trade-off. Figure 16 shows a way to use the L TC1052 to eliminate the offset and drift in a comparator without sacrifi  cing  speed  or  differential  input  versatility.  This  circuit is applicable only in situations where some dead time is available for zeroing action to occur .

The circuit  functions  by  periodically  shorting  the  comparator inputs together and forcing the comparator into its linear region via its offset pins. The voltage at the offset pins required to do this is stored. When the comparator inputs  are  returned  to  their  normal  states,  the  stored voltage  is  maintained  at  the  comparator's  offset  pins, effectively controlling the device's offset. Periodic updating ensures long-term stability of the correction. In this circuit, A1 is the stabilizing amplifi  er for C1. C1's inputs are controlled by a dual DPDT switch section furnished by the LTC1043. When LTC1043 Pin 16 is high, Pins 12 and 11 are connected to Pins 13 and 7, respectively. Pin 3 at C1's output, is connected to Pin 18. Under these conditions, A1 is effectively connected in a negative feedback loop between C1's output and its offset Pin 5 (see detail of L T1011 input stage in Figure 16). This forces C1 into its linear region and its output oscillates at a high frequency between the rail  voltages.  A1,  connected  as  a  low  frequency integrator , fi  lters this action, compares its DC equivalent value to ground (its positive input potential) and drives C1's offsets to zero. When Pin 16 of the LTC1043 goes low, all switch states reverse and C1's inputs are free to compare the signals present at LTC1043 Pins 14 and 8 in the normal fashion. During this interval, A1's output remains fi  xed at the voltage stored in its feedback capacitor . A1's low bias current allows long durations between correction  cycles-periods  of  seconds  are  practical-while maintaining effective comparator offset well within 5µV with negligible temperature drift.

Figure  17  shows  the  circuit's  response  to  a  sine  wave (T race A) applied to C1's positive input at L TC1043 Pin 14. C1's negative input, L TC1043 Pin 8, is grounded. With the  circuit's  zero  command  low  (T race  B),  C1's  output (T race C)  responds  in  the  normal  fashion.  During  this period, the status output (T race D) is low, indicating C1 is in its normal mode. When the zero command occurs (T race  B,  just  to  the  right-center  of  the  screen),  C1  is forced into its linear region, where it oscillates. During this time, A1 updates the correction voltage stored in its feedback capacitor . When the zero command pulse falls, normal comparator action is seen to resume. Note that the circuit's status output refl  ects the true operating mode of the circuit, because its timing includes the 50ns delay of the L TC1043 switch. For this reason the status output, and not the zero command, should be used to indicate the circuit's actual operating state.

<!-- image -->

<!-- image -->

Figure 17. Stabilized Comparator Waveforms

<!-- image -->

## Stabilized Data Converter

Amplifi  ers  and  comparators  are  not  the  only  elements which  can  benefi  t  from  chopper-stabilization  by  the LTC1052. Figure 18 shows a way to offset-stabilize a data converter ,  thereby  doubling  its  dynamic  range  of  operation, eliminating the necessity for an offset trim and reducing zero drift to negligible levels. In this circuit, the L TC1052 corrects for offset defi  ciencies in the AD650 V → F converter . Although specifi  ed for 1MHz full-scale operation, this device's 4mV input offset limits untrimmed dynamic range of operation to only 3 1/2 decades of output frequency. Under normal operating conditions, the AD650's positive input is grounded and its negative input is driven via the resistor string shown. Obtaining more than 3 1/2 decades of operation requires an offset trim at Pins 13 and 14. Even after trimming, the input amplifi  er's 30µV/°C

drift contributes a 3Hz/°C zero point error . The L TC1052 corrects these problems by measuring the offset voltage at the circuit's summing node, comparing it to ground and driving  the  AD650  positive  input  (normally  grounded  in  the manufacturer's recommended circuit confi  guration) with the  appropriate  stabilizing  correction  voltage.  The  dual FETs eliminate bias current caused errors. The L TC1052's integrator confi  guration keeps its gain at low frequency and DC, preserving the AD650's fast dynamic response while eliminating its offset errors. The divider network in the L TC1052's output is scaled to allow enough correction range to  zero  the  AD650's  offsets  without  causing  overdrive during start-up and transients. With this scheme in use, the circuit does not require any zero trim to achieve full 6 decade operation. To calibrate, apply 10V and trim the output for exactly 1MHz.

<!-- image -->

Figure 18. Offset Stabilizing a V → F Converter

<!-- image -->

## Wide Range V → F Converter

Figure  19  shows  another  stabilized  V → F  converter .  It features  1Hz  to  1.25MHz  operation,  0.05%  linearity, and a temperature coeffi  cient of typically 20ppm/°C, all substantially better than Figure 18's circuit. Additionally, it  is  less  expensive and runs from a single 5V supply. Trade-offs  include  slower  step  response  and  a  larger component count. This circuit uses a charge feedback scheme to allow  the  LTC1052  to  close  a  loop  around the entire V → F converter , instead of simply controlling offset. This approach enhances linearity and stability but introduces the loop's settling time into the overall V → F step response characteristic.  Figure  20  shows  waveforms of operation.

<!-- image -->

Figure 19. 1Hz to 1.25MHz Voltage-to-Frequency Converter

<!-- image -->

HORIZONTAL = 500ns/DIV

Figure 20. V → F Waveforms

<!-- image -->

## Application Note 9

A positive input voltage directs A1's output to go negative, biasing the Q1 current source. Q1's collector puts current into the 330pF capacitor , causing it to rise in voltage (T race A, Figure 20). The low input current CMOS inverter changes state when the ramp crosses 1/2 of the supply voltage. This causes all of the inverters to switch. The two paralleled inverters at the end of the chain go low (T race B), simultaneously supplying positive feedback at the 10k-3.3pF junction (T race C) and forcing the 330pF capacitor to a lower voltage by removing current from it (T race D) via the diode connected 2N3904. During the ramping interval, L TC1043 switch Pins 11 and 12 are connected to Pins 8 and 14 discharging the 100pF capacitor into  Pin  14.  When  the  output  inverters  go  low,  the  L TC1043's control pin (Pin 16) also switches, placing the charged 100pF capacitor across Pins 7 and 13. Thus, each time the inverters switch, a fi  xed quantity of charge is dispensed into the 2k-0.22µF-10k potentiometer junction (Q = CV). The LT1043's switching is arranged so that this charge is of opposite polarity to the positive input current. The 0.22µF capacitor integrates the discrete charge dumps to DC. A1 servo controls the Q1 inverter oscillator to run at whatever frequency is required to force its negative input to 0V . In this manner , drift and nonlinear response in the Q1 inverter oscillator are compensated by A1's closedloop control. The circuit's frequency output is delivered by another LTC1043 section (T race E).

Several factors contribute to this circuit's performance. The low input current to the CMOS inverter , combined with the low leakage of the 2N3904 base-emitter diode and the circuit's servo action, allows operation to well below 1Hz, despite the small 330pF integrating capacitor . In the lower frequency ranges, currents at this junction are small and board leakage can cause jitter . A clean board will work well,  but  the  best  approach  is  to  mount  the  capacitor , Q1's collector , the inverter input and the transistor base connection  on  a  Tefl  on  stand-off,  using  short  connections. The resistor and capacitor specifi  ed in the fi  gure, both gain terms, have opposing temperature coeffi  cients, aiding gain drift performance. The LTC1052's low offset eliminates the need for a zero trim while preserving the circuit's &gt;120dB dynamic range of operation. To trim the circuit,  apply  5.000V  and  adjust  the  1.25MHz  trim  for 1.2500MHz out.

## 1Hz to 30MHz V → F Converter

Although Figure 19's circuit is impressive, it still does not tax the L TC1052's dynamic range of operation. Figure 21 shows a highly modifi  ed version of Figure 19. It has a 1Hz to 30MHz output (150dB dynamic range) for a 0V to 3V input. This is by far the widest dynamic range and highest operating frequency of any V → F discussed in the literature at the time of writing*. It is a good application of the extremely wide signal processing range afforded by the L TC1052. The circuit maintains 0.08% linearity over its entire 7 1/3 decade range with a full-scale drift of about 20ppm/°C. Zero point error is 0.3Hz/°C and is directly related to the L TC1052's 50nV/°C drift specifi  cation.

To  get  the  additional  bandwidth,  Figure  19's  CMOS  inverters are replaced with a fast JFET buffer driving a Schottky TTL Schmitt trigger . The Schottky diode prevents the Schmitt trigger  from  ever  seeing  negative  voltage  at  its  input. The diode connected 2N3904 is retained for resetting the capacitor , which has a smaller value. Figure 19's positive AC feedback, with its attendant recovery time constant, is avoided in this circuit. Instead, the Schmitt's input voltage hysteresis provides the limits which the oscillator runs between. The 30MHz full-scale output is much faster than the LTC1043 can accept, so the digital divider stages are used to reduce the feedback frequency signal by a factor of  20.  Remaining  Schmitt  sections  furnish  complementary outputs. Good high frequency wiring techniques should be used when constructing the current source-buffer-Schmitt trigger sections.

Figure 22 shows the key waveforms with the circuit loafing at 20MHz. T race A is the Schmitt trigger input, which is seen to ramp between two voltage limits, while T race B is the Schmitt output. The closed-loop approach results in very low output jitter and noise over the entire 150dB operating range. Figure 23 plots this, showing frequency jitter versus output frequency. Jitter does not rise above 0.01% until 20kHz, which is only 0.05% of scale. Even at 1ppm of scale (30Hz), jitter is still about 1%, fi  nally rising to 10% at 1Hz (0.000003% of full scale). As V → F operating frequency decreases toward the LTC1052's feedback loop roll-off, the loop dominates the jitter characteristic. In  the  high  frequency  ranges  the  loop  poles  are  not  a

* 1Hz to 100MHz circuit is under development and will be discussed in AN14, 'Designs for High Performance V → F Converters.'

an9f factor and current source and Schmitt trigger switching noise dominate. As with Figure 19's circuit, the feedback loop slows step response. Figure 24 shows this, with a full-scale input step requiring almost 50ms to settle. To trim this circuit, ground the input and adjust the 1Hz trim until oscillation just starts. Next, apply 3.000V and set the 30MHz trim for a 30.00MHz output. Repeat this procedure until both points are fi  xed.

<!-- image -->

Figure 22. Fast V → F Ramp-Reset Detail

<!-- image -->

Figure 23

<!-- image -->

Figure 24. Fast V → F Step Response

an9f

## 16-Bit A/D Converter

V → F converters are not the only types of data converters which can benefi  t from the L TC1052's performance. Figure 25  shows  a  16-bit  A/D  converter  (overrange  to 100,000 counts is provided).

The  A/D  converter ,  made  up  of  A2,  a  fl  ip-fl  op,  some gates and a current sink, is based on a current balancing technique. Once again, the chopper-stabilized LTC1052's 50nV/°C input drift is required to eliminate offset errors in the A/D. Figure 26 details key A/D waveforms. Assume the fl  ip-fl  op's Q output (T race B) is low, connecting L TC1043 Pins 3 and 18. The current sink switch directs its output to ground.

Figure 26. 16-Bit A/D Waveforms

<!-- image -->

Figure 25. 16-Bit A/D Converter

<!-- image -->

an9f Under these conditions,  the  only  current  into  A2's  summing point is from the input via the 95k resistor . This positive current forces A2's output (T race A, Figure 26) to integrate in a negative direction. The negative ramp continues and fi  nally passes the 74C74 fl  ip-fl  op's switching threshold. At the next  clock  pulse  (clock  is  T race  C),  the  fl  ip-fl  op  changes state (T race B), causing the L TC1043 switch positions to reverse. Pin 3 connects to Pin 15, allowing the current sink to bias A2's summing point.

<!-- image -->

This results in a quickly rising, precise current fl  ow out of A2's  summing point. This  current,  scaled  to  be  greater  than the maximum input derived current, forces A2's output movement to reverse and integrate in the positive direction. At the fi  rst clock pulse after A2's output has crossed the fl  ip-fl  op's triggering threshold, switching occurs and the entire cycle repeats. Because the reference current is fi  xed, the fl  ip-fl  op's duty cycle is solely a function of the input  signal  current  into  A2's  summing  point.  The  fl  ip-fl  op's output gates the  clock,  producing  the  'frequency  output  A' output. The 10k-10pF RC slightly delays the clock signal, eliminating spurious output pulses due to fl  ip-fl  op delay. The circuit's data output, the ratio of output A to the clock frequency, may be extracted with counters. Because the output is expressed as a ratio, clock frequency stability is unimportant.

Slight  parasitic  charge  pumping  at  the  current  switch introduces an error term which varies with loop operating frequency. This effect will cause a small nonlinearity in the A/D's transfer function unless compensated. The remaining LTC1043 sections accomplish this by inverting the reference and returning a very small, compensatory charge to the current sink output each time circuit switching occurs. The charge delivered is scaled by the linearity trim to cancel the parasitic term. To calibrate this circuit, apply 5.00000V and adjust the full-scale trim for 100,000 counts out. Next, set the input to 1.25000V and adjust the linearity trim for 25,000 counts out. Repeat this procedure until both points are fi  xed. Converter accuracy is ±1 count with  a  temperature  coeffi  cient  of  typically  15ppm/°C.  Better TC is possible by employing a more stable reference. The high offset stability of the L TC1052 at A2 eliminates zero errors and trimming.

## Simple Remote Thermometer

Although  many  remote  thermometer  circuits  have  appeared,  few  allow  the  temperature  transducer's  output to be directly transmitted over an unshielded wire. The relatively  high  output  impedance  of  most  temperature transducers make their outputs sensitive to noise on the line and shielding is required. The low offset drift of the LTC1052 permits the circuit of Figure 27, which offers one solution to this problem. Here, the low output impedance of a closed-loop op amp gives ideal line noise immunity, while the op amp's offset voltage drift provides a temperature sensor . Using the op amp in this way requires no external components and has the additional advantages of a  hermetic  package  and  unit-to-unit  mechanical  uniformity if replacement is ever required.

<!-- image -->

Figure 27. High Noise Rejection Thermometer

<!-- image -->

## Application Note 9

The op amp's offset drift is amplifi  ed to drive the meter by the LTC1052. The diode bridge connection allows either positive or negative op amp temperature sensor offsets to interface directly with the circuit. In this case, the circuit is arranged for a 10°C to 40°C output, although other ranges are easily accommodated. To calibrate this circuit, subject the  op  amp  sensor  to  a  10°C  environment  and  adjust the 10°C trim for an appropriate meter indication. Next, place the op amp sensor in a 40°C environment and trim the 40°C adjustment for the proper reading. Repeat this procedure until both points are fi  xed. Once calibrated, this circuit will typically provide accuracy within ±2°C, even in high noise environments.

## Output Stages

In  some  circumstances  it  may  be  required  to  obtain more output current or swing from the LTC1052 than it can provide. The CMOS output stage cannot provide the current  levels  of  bipolar  op  amps.  Additionally,  it  may be necessary to run the device off ±15V supplies and to obtain increased voltage and current outputs. Figure 28 parallels a package of CMOS inverters to obtain 10mA to 20mA output current capability. The inversion in the loop requires the feedback connection to go to the amplifi  er's positive input. The RC damper eliminates oscillation in the inverter stage, which is running in its linear region. The local capacitive feedback at the amplifi  er gives loop compensation. Figure 29 shows a way to run the LTC1052 from 15V supplies while obtaining the increased current and voltage output capabilities of the LT318A amplifi  er . The transistors run in Zener mode, dropping the supply to about ±7V at the LTC1052. The LT318A serves as an output stage with a voltage gain of 4. The output swing is  that  of  the  L T318A,  typically,  ±13V  into  2kΩ  with  a short-circuit current of 20mA. This circuit is dynamically stable at any gain in either the inverting or noninverting confi  guration,  although  the  L TC1052's  input  common  mode range (-7V to 5V with the ±15V power supply used) must not be exceeded.

<!-- image -->

Figure 28. Increasing Output Current

<!-- image -->

STABLE FOR ALL GAINS, INVERTING AND NONINVERTING. OBSERVE LTC1052 COMMON MODE INPUT LIMITS

Figure 29. Increasing Output Current and Voltage (V SUPPLY  = ±15V)

<!-- image -->

## Box Section-Choppers, Chopper-Stabilization and the LTC1052

All  chopper-stabilized  amplifi  ers  achieve  high  DC  stability by converting the DC input into an AC signal. An AC gain stage amplifi  es this signal. After amplifi  cation it is converted  back  to  DC  and  presented  as  the  amplifi  er's  output. Figure B1 shows a conceptual chopper amplifi  er .

amplifi  er gain-phase limitations and errors induced by switch  response  time.  Maintaining  good  DC  performance involves  keeping  the  effects  of  these  considerations  small and carrier frequencies are usually in the low kilohertz range, dictating low overall bandwidth.

The AC amplifi  er's input is alternately switched between the signal input and feedback divider network. The AC amplifi  er's output amplitude represents the difference between the feedback signal and the circuit's input. This output is converted back to DC by a phase sensitive demodulator composed of a second switch, synchronously driven with the input switch. The output integrator stage smooths the switch output to DC and presents the fi  nal output. Drifts in the output integrator stage are of little consequence because they are preceded by the AC gain stage. The DC drifts in the AC stage are also irrelevant because they are isolated from the rest of the amplifi  er by the coupling capacitors. Overall DC gain is extremely high, being the product of the gains of the AC stage and the DC gain of the integrator . Although this approach easily  yields  drifts  of  100nV/°C  and  open-loop  gains of 100 million, there are some drawbacks. The amplifi  er has a single-ended, noninverting input and cannot accept  differential  signals  without  additional  circuitry added at the front end. Also, the carrier-based approach constitutes a sampled data system and overall amplifi  er bandwidth is limited to a small fraction of the carrier frequency. Carrier frequency, in turn, is restricted by AC

The classic  chopper-stabilized  amplifi  er  solves  the  chopper amplifi  er's low bandwidth problem. It uses a parallel path approach (Figure B2) to provide wider bandwidth while maintaining good DC characteristics. The stabilizing amplifi  er , a chopper type, biases the fast amplifi  er's positive  terminal  to  force  the  summing  point  to  zero.  Fast signals directly drive the AC amplifi  er , while slow ones are handled by the stabilizing chopper amplifi  er . The low frequency cut-off of the fast  amplifi  er  must  coincide  with the high frequency roll-off of the stabilizing amplifi  er to achieve smooth overall gain-frequency characteristics. With  proper  design,  the  chopper-stabilized  approach yields  bandwidths of  several  megahertz  with  the  low  drift characteristic  of  the  chopper  amplifi  er .  Unfortunately,  because the  stabilizing  amplifi  er  controls  the  fast  amplifi  er's positive  terminal,  the  classic  chopper-stabilized  approach is restricted to inverting operation only.

The LTC1052 uses a different  approach  which  permits  full differential input operation, good bandwidth and retains ultralow drift. It relies on an autozero technique.

During  the  L TC1052's  autozero  cycle,  the  inputs  are shorted together and a feedback path is closed around

Figure B1. Chopper Amplifi  er

<!-- image -->

<!-- image -->

Figure B2. Classic Chopper-Stabilized Amplifi  er

<!-- image -->

an9f

## Application Note 9

the input stage to null its offset. Switch S2 (Figure B3) and capacitor C EXTA  act as a sample and hold to store the nulling voltage during the sampling cycle.

In the sampling cycle, the now almost ideal amplifi  er is used to amplify the differential input voltage. Switch S2 connects the amplifi  ed input voltage to C EXTB  and the output gain stage. C EXTB  and S2 act as a sample and hold to store the amplifi  ed input signal during the autozero cycle. By switching between these two states at a frequency much higher than the signal frequency, a continuous output results.

Notice that during the autozero cycle the inputs are not only shorted together , but are also shorted to the negative input. This forces nulling with the common mode voltage present. The same argument applies to power supply variations and accounts for the extremely good CMRR and PSRR specifi  cations on the LTC1052.

The complete amplifi  er contains stabilizing elements, feedforward for high frequency signals, and antialiasing circuitry, but the superior DC performance is completely described by this simple loop.

Figure B3. LTC1052 Conceptual Amplifi  er (Simplifi  ed)

<!-- image -->

Hueckel, John H., 'Input Connection Practices for Differential Amplifi  ers', Neff Inst. Corp., Duarte, California.

'Elimination of Noise in Low-Level Circuits', Gould, Inc., Instrument Systems Division, Cleveland, Ohio.

Williams,  J.,  'Prevent  Low  Level  Amplifi  er  Problems', Electronic Design, February 15, 1975, page 62.

Pascoe, G.,  'The  Choice  of  Solders  for  High-Gain  Devices', New Electronics (Great Britain), February 6, 1977.

Pascoe,  G.,  'The  Thermo-E.M.F .  of  Tin-Lead  Alloys',  Journal Phys. E: December , 1976.

an9f

<!-- image -->

## References

Goldberg, E. A. 'Stabilization of Wideband Amplifi  ers for Zero and Gain', RCA Review, June, 1950, page 298.

SP656 Data Sheet, Philbrick Researches, 1963.

Brokaw, A. P . 'Designing Sensitive Circuits? Don't Take Grounds for Granted', EDN, October 5, 1975, page 44.

Morrison, Ralph, 'Grounding and Shielding Techniques in Instrumentation', 2nd Edition, Wiley Interscience, 1977.

Ott, Henry W ., 'Noise Reduction Techniques in Electronic Systems', Wiley Interscience, 1976.