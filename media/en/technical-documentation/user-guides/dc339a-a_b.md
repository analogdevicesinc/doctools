<!-- lastmod 2021-04-07 -->
<!-- image -->

## DESCRIPTIO U

Demonstration circuits DC339-A/DC339-B are low noise micropower voltage regulators using the LT ® 1762 and LT1962 in the 8-lead MSOP package. These circuits are primarily  used  in  cellular  phones,  voltage-controlled

## PERFOR   A  CE SU      ARY W U WW

TA  = 25 C, V IN  = 2.3V, V SHDN  = 5V, I LOAD  = 1mA, V OUT  = 1.22V (JP2 set on pins 1 and 2), unless otherwise specified.

| PARAMETER | CONDITIONS | MIN | TYP | MAX | UNITS |
| - | - | - | - | - | - |
| Input Voltage Range |  | 2.3 |  | 20 | V |
| Output Voltage (Note 1) |  | 1.205 | 1.220 | 1.235 | V |
|  | V IN = 3.5V, JP2 On Pins 5, 6 | 2.455 | 2.506 | 2.571 | V |
|  | V IN = 4V, JP2 On Pins 7, 8 | 2.936 | 3.019 | 3.103 | V |
|  | V IN = 4.3V, JP2 On Pins 9, 10 | 3.207 | 3.300 | 3.396 | V |
|  | V IN = 5V, JP2 On Pins 11, 12 | 4.848 | 5.006 | 5.167 | V |
| Line Regulation | D V IN = 2.3V to 20V |  | 1 | 5 | mV |
| Quiescent Current | I LOAD = 0 |  | 30 | 50 | m A |
| Load Regulation | D I LOAD = 1mA to 150mA (DC339-A) or 300mA (DC339-B) |  | 0.2 | 1 | % |
| SHDN Pin Threshold | On to Off | 0.45 | 0.65 |  | V |
|  | Off to On, I LOAD = 150mA (DC339-A) or 300mA (DC339-B) |  | 0.8 | 1.8 | V |
| Output Voltage Noise | I LOAD = 150mA (DC339-A) or 300mA (DC339-B) BW = 10Hz to 100kHz |  | 20 |  | m V RMS |

Note 1: Output voltage variations include -1% tolerance of feedback divider network. For tighter voltage range, use lower tolerance resistors or use fixed voltage output devices.

## TYPICAL PERFOR   A  CE CHARACTERISTICS A  D BOARD PHOTO U U W

## LT1762 Typical Dropout Voltage

LT1762 (5V Output) 10Hz to 100kHz Output Noise

<!-- image -->

<!-- image -->

VOUT 100 m V/DIV

<!-- image -->

## LT1762/LT1962 150mA and 300mA Low Noise

## Micropower LDO Regulators

oscillators and RF power supplies, and as local regulators in larger systems. Their ability to tolerate a wide variety of output capacitors makes them ideal in spaceand cost-sensitive systems.

, LTC and LT are registered trademarks of Linear Technology Corporation.

Component Side

<!-- image -->

## TYPICAL PERFOR   A  CE CHARACTERISTICS A  D BOARD PHOTO U U W

<!-- image -->

1962 G01

## PACKAGE A  D SCHE   ATIC DIAGRA   S U W W

<!-- image -->

LT1962EMS8

<!-- image -->

Figure 1. LT1762/LT1962 150mA/300mA Low Noise Micropower LDO Regulator

<!-- image -->

## PARTS LIST

| REFERENCE DESIGNATOR | QUANTITY | PART NUMBER | DESCRIPTION | VENDOR | TELEPHONE |
| - | - | - | - | - | - |
| ADJ1 | 0 |  | Optional Resistor |  |  |
| C1 | 1 | 0603ZG105ZAT1A | 1 m F 10V Y5V Chip Capacitor | AVX | (843) 946-0362 |
| C2 | 1 | 0402ZG104ZAT1A | 0.1 m F 10V Y5V Chip Capacitor | AVX | (843) 946-0362 |
| C3 | 1 | LMK325BJ106MN | 10 m F 10V X7R Chip Capacitor | Taiyo-Yuden | (408) 573-4150 |
| E1 to E4 | 4 | 2308-2 | Pad Turret | Mill-Max | (516) 922-6000 |
| JP1 | 0 |  | Optional Jumper |  |  |
| JP2 | 1 | 6351-12G1 | Connector, SMT2X6, 0.39" Gap | Comm-Con | (626) 301-4200 |
| Shunts for JP1 and JP2 | 2 | CTAIJ1MM-G | Shunts for 0.39" Gap | Comm-Con | (626) 301-4200 |
| R1 | 1 | CR05-2613FM | 261k 1/16W 1% Chip Resistor | AAC | (800) 508-1521 |
| R2 | 1 | CR05-3653FM | 365k 1/16W 1% Chip Resistor | AAC | (800) 508-1521 |
| R3 | 1 | CR05-4223FM | 422k 1/16W 1% Chip Resistor | AAC | (800) 508-1521 |
| R4 | 1 | CR05-7683FM | 768k 1/16W 1% Chip Resistor | AAC | (714) 255-9186 |
| R5 | 1 | CR05-2493FM | 249k 1/16W 1% Chip Resistor | AAC | (714) 255-9186 |
| U1 | 1 | LT1762EMS8 or LT1962EMS8 | 8-Lead MSOP IC Version -A 8-Lead MSOP IC Version -B | LTC | (408) 432-1900 |

## OPERATIO U

## HOOK-UP

Solid turret terminals are provided for easy connection to supplies and test equipment. Connect a 0V to 20V, 0.5A power supply across the IN and GND terminals and the load across the  OUT  and  GND  terminals.  The  SHDN  pin  can be disconnected from IN via JP1 to allow for separate shutdown control via a secondary control line. JP2 can be used to select any of a number of common fixed output voltages, or used in conjunction with ADJ1 to create a custom output voltage using the formula:

<!-- formula-not-decoded -->

## OUTPUT CAPACITOR SELECTION

The output capacitor  C3  is  a  10 m F  X7R  ceramic  chip capacitor. Should a different output capacitor be desired, care must be exercised with the selection.  Many ceramic capacitor  dielectrics  exhibit  strong  temperature  and voltage characteristics that reduce their effective capacitance to as low as 10% to 20% of nominal over the full range. For further information, see Linear Technology Application Note 83, 'Performance Verification of Low Noise, Low Dropout Regulators,' Appendix␣ B, 'Capacitor Selection Considerations,' reprinted below.

<!-- image -->

## CAPACITOR SELECTION CONSIDERATIONS

## Bypass Capacitance and Low Noise Performance

Adding a capacitor between the regulator's V OUT  and BYP pins lowers output noise. A good quality, low leakage capacitor is recommended. This capacitor bypasses the regulator's reference, providing a low frequency noise pole. A 0.01 m F capacitor lowers the output voltage noise to  20 m VRMS.  Using  a  bypass  capacitor  also  improves transient response. With no bypassing and a 10 m F output capacitor, a 10mA to 500mA load step settles within 1% of  final  value  in  under  100 m s.  With  a  0.01 m F  bypass capacitor, the output settles within 1% for the same load step in under 10 m s; total output deviation is inside 2.5%. Regulator  start-up  time  is  inversely  proportional  to bypass capacitor size, slowing to 15ms with a 0.01 m F bypass capacitor and 10 m F at the output.

## OPERATIO U

## Output Capacitance and Transient Response

The regulators are designed to be stable with a wide range of output capacitors. Output capacitor ESR affects stability, most notably with small capacitors. A 3.3 m F minimum output value with ESR of 3 W or less is recommended to prevent oscillation. Transient response is a function of output capacitance. Larger values of output capacitance decrease peak deviations, providing improved transient response for large load current changes. Bypass capacitors, used to decouple individual components powered by the  regulator,  increase  the  effective  output  capacitor  value. Larger  values  of  reference  bypass  capacitance  dictate larger  output  capacitors.  For  100pF  of  bypass  capacitance, 4.7 m F of output capacitor is recommended. With 1000pF or more of bypass capacitance, a 6.8 m F output capacitor is required.

The shaded regions of Figures B1 and B2 define the regulator's stability range. Minimum ESR needed is set by the amount of bypass capacitance used, while maximum ESR is 3 W .

## Ceramic Capacitors

Ceramic capacitors require extra consideration. They are manufactured  with  a  variety  of  dielectrics,  each  with different  behavior  across  temperature  and  applied voltage.  The  most  common dielectrics  are  Z5U,  Y5V,  X5R and  X7R.  The  Z5U  and  Y5V  dielectrics  provide  high capacitance in a small package, but exhibit strong voltage and temperature coefficients, as shown in Figures B3 and B4.  Used  with  a  5V  regulator,  a  10 m F  Y5V  capacitor shows values as low as 1 m F to 2 m F over the operating temperature range. The X5R and X7R dielectrics have more stable characteristics and are more suitable for output capacitor use. The X7R type has better stability over temperature, while the X5R is less expensive and available in higher values.

Figure B1. LT1762 Regulator Stability for Various Output and Bypass (C BYP ) Capacitor Characteristics

<!-- image -->

Voltage  and  temperature  coefficients  are  not  the  only problem sources. Some ceramic capacitors have a piezoelectric  response. A piezoelectric device generates voltage across its terminals due to mechanical stress, similar to the  way  a  piezoelectric  accelerometer  or  microphone works. For a ceramic capacitor, the stress can be induced by  vibrations  in  the  system  or  thermal  transients.  The resulting  voltages  can  cause  appreciable  amounts  of  noise, especially  when  a  ceramic  capacitor  is  used  for  noise bypassing.  A  ceramic  capacitor  produced  Figure␣ B5's trace in response to light tapping from a pencil. Similar vibration-induced behavior can masquerade as increased output voltage noise.

<!-- image -->

Figure B2. LT1962 Regulator Stability for Various Output and Bypass (C BYP ) Capacitor Characteristics

<!-- image -->

## OPERATIO U

<!-- image -->

Figure B3. Ceramic Capacitor DC Bias Characteristics Indicate Pronounced Voltage Dependence. Device Must Provide Desired Capacitance Value at Operating Voltage

<!-- image -->

Figure B4. Ceramic Capacitor Temperture Characteristics Show Large Capacitance Shift. Effect Should Be Considered When Determining Circuit Error Budget

<!-- image -->

Figure B5. A Ceramic Capacitor Responds to Light Pencil Tapping. Piezoelectric Based Response Approaches 80 m VP-P

<!-- image -->

## OUTPUT VOLTAGE NOISE

Measuring output voltage noise can be a tricky process, further complicated by the low levels of noise inherent in a  circuit  such  as  this.  Consideration  must  be  given  to regulator operating conditions, as well as the noise bandwidth  of  interest.  Linear  Technology  has  invested  an enormous amount of time to provide accurate, relevant data to customers regarding noise performance. For further information on measuring output voltage noise, see Linear  Technology  Application  Note  83,  'Performance Verification of Low Noise, Low Dropout Regulators.'

## Noise Testing Considerations

What noise bandwidth is of interest and why is it interesting? In most systems, the range of 10Hz to 100kHz is the information signal processing area of concern. Additionally, linear regulators produce little noise energy outside this region. 1   These considerations suggest a measurement bandpass of 10Hz to 100kHz, with steep slopes at the band limits. Figure 2 shows a conceptual filter for LDO noise  testing.  The  Butterworth  sections  are  the  key  to steep slopes and flatness in the passband. The small input level requires 60dB of low noise gain to provide adequate signal for the Butterworth filters. Figure␣ 3 details the filter scheme.  The  regulator  under  test  is  at  the  diagram's center. 2 A1-A3 make up a 60dB gain highpass section. A1 and A2, extremely low noise devices (&lt;1nV Hz),  comprise a 60dB gain stage with a 5Hz highpass input. A3 provides a 10Hz, 2nd order Butterworth highpass characteristic. The  LTC ® 1562  filter  block  is  arranged  as  a  4th  order Butterworth  lowpass.  Its  output  is  delivered  via  the 330 m F-100 W highpass  network.  The  circuit's  output  drives a  thermally  responding  RMS  voltmeter. 3 Note  that  all circuit power is furnished by batteries, precluding ground loops from corrupting the measurement.

Note 1: Switching regulators are an entirely different proposition, requiring very broadband noise measurement.

Note 2: Component choice for the regulator, more critical than might be supposed, is discussed in 'Capacitor Selection Considerations.'

Note 3: The choice of the RMS voltmeter is absolutely crucial to obtaining meaningful measurements. See Appendix C, Application Note 83 'Understanding and Selecting RMS Voltmeters.'

## OPERATIO U

<!-- image -->

Figure 2. Filter Structure for Noise Testing LDOs. Butterworth Sections Provide Appropriate Response in Desired Frequency Range

<!-- image -->

ALL RESISTORS 1% METAL FILM 4.7 µ F CAPACITORS = MYLAR, WIMA MKS-2 330 µ F CAPACITORS = SANYO OSCON -4.5V DERIVED FROM 6AA CELLS POWER REGULATOR FROM APPROPRIATE NUMBER OF D SIZE BATTERIES

<!-- image -->

Figure 3. Implementation of Figure 2. Low Noise Amplifiers Provide Gain and Initial Highpass Shaping. LTC1562 Filter Supplies 4th Order Butterworth Lowpass Characteristic

<!-- image -->

## PCB LAYOUT A  D FIL U W

<!-- image -->

Component Side Silkscreen

<!-- image -->

Component Side Paste Mask

<!-- image -->

<!-- image -->

Component Side

<!-- image -->

Solder Side

Component Side Solder Mask

<!-- image -->

Solder Side Solder Mask

<!-- image -->

## PC FAB DRAWI  G U

<!-- image -->

NOTES: UNLESS OTHERWISE SPECIFIED

1. MATERIAL: FR4 OR EQUIVALENT EPOXY, 2 OZ COPPER CLAD, THICKNESS 0.062 -0.006 TOTAL OF 2 LAYERS
2. FINISH: ALL PLATED HOLES 0.001 MIN/0.0015 MAX COPPER PLATE, ELECTRODEPOSITED TIN-LEAD COMPOSITION BEFORE REFLOW, SOLDER MASK OVER BARE COPPER (SMOBC)
3. SOLDER MASK: BOTH SIDES USING LPI OR EQUIVALENT
4. SILKSCREEN: USING WHITE NONCONDUCTIVE EPOXY INK
5. UNUSED SMD COMPONENTS SHOULD BE FREE OF SOLDER
6. FILL UP ALL VIAS WITH SOLDER
7. SCORING

<!-- image -->

| SYMBOL | DIAMETER | NUMBER OF HOLES | PLATED |
| - | - | - | - |
| A | 0.020 | 11 | PLTD |
| B | 0.060 | 4 | PLTD |
| C | 0.070 | 2 | NPLTD |
|  | TOTAL HOLES | 17 |  |

<!-- image -->