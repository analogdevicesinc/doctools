<!-- lastmod 2015-12-01 -->
<!-- image -->

## FEATURES

14 Ω (maximum) on resistance 1.4 Ω (maximum) on-resistance flatness 2.7 V to 5.5 V single supply ±2.7 V to ±5.5 V dual supply Rail-to-rail operation 8-lead SOT-23 Typical power consumption (&lt;0.1 μW) TTL-/CMOS-compatible inputs Supports defense and aerospace applications (AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly and test site One fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Automatic test equipment

Power routing Communication systems Data acquisition systems Sample-and-hold systems Avionics Relay replacement

Battery-powered systems

## GENERAL DESCRIPTION

The ADG619-EP is a monolithic, CMOS single-pole doublethrow (SPDT) switch.

The ADG619-EP offers a low on resistance of 4 Ω, which is matched to within 0.7 Ω between channels. These switches also provide low power dissipation, yet result in high switching speeds. The ADG619-EP exhibits break-before-make switching action, thus preventing momentary shorting when switching channels.

The ADG619-EP is available in an 8-lead SOT-23 package.

Additional application and technical information can be found in the ADG619 data sheet.

## CMOS, ±5 V/+5 V,

## 4 Ω, Single SPDT Switch

ADG619-EP

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Low on resistance (R ON ): 4 Ω typical.
2. Dual ±2.7 V to ±5.5 V or single 2.7 V to 5.5 V supplies.
3. Low power dissipation.
4. Fast t ON /t OFF .
5. Tiny, 8-lead SOT-23 package.

## ADG619-EP

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Dual Supply................................................................................... 3 |

## REVISION HISTORY

11/10-Revision 0: Initial Version

| Single Supply..................................................................................4 |
| - |
| Absolute Maximum Ratings ............................................................5 |
| ESD Caution...................................................................................5 |
| Pin Configurations and Function Descriptions............................6 |
| Typical Performance Characteristics ..............................................7 |
| Test Circuits........................................................................................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |

## SPECIFICATIONS

## DUAL SUPPLY

VDD = +5 V ± 10%, V SS = -5 V ± 10%, GND = 0 V. All specifications -55°C to +125°C, unless otherwise noted.

## Table 1.

| Parameter | +25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | V SS toV DD | V | V DD = +4.5 V,V SS = -4.5V |
| On Resistance (R ON ) | 4 |  | Ωtyp | V S = ±4.5 V, I DS = -10 mA; see Figure 9 |
| R Match Between Channels (∆R ) | 6.5 | 10 | Ωmax |  |
| ON ON | 0.7 |  | Ωtyp | V S = ±4.5 V, I DS = -10mA |
|  | 1.1 | 1.45 | Ωmax |  |
| On-Resistance Flatness (R FLAT (ON) ) | 0.7 |  | Ωtyp | V S = ±3.3 V, I DS = -10mA |
|  | 1.35 | 1.6 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  | V DD = +5.5 V,V SS = -5.5V |
| Source Off Leakage, I S (Off) | ±0.01 |  | nA typ | V S = ±4.5 V,V D = ∓ 4.5 V; see Figure 10 |
|  | ±0.25 | ±3 | nA max |  |
| ChannelOn Leakage, I D , I S (On) | ±0.01 |  | nA typ | V S =V D = ±4.5 V; see Figure 11 |
|  | ±0.25 | ±25 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |
| Input HighVoltage,V INH |  | 2.4 | V min |  |
| Input LowVoltage,V |  | 0.8 | V max |  |
| INL Input Current, I or I | 0.005 |  | µA typ | V IN =V INL orV INH |
| INL INH |  | ±0.1 | μA max |  |
| Digital Input Capacitance, C IN | 2 |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| t ON | 80 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 120 | 215 | ns max | V S = 3.3 V; see Figure 12 |
| OFF | 75 | 105 | ns max | V S = 3.3 V; see Figure 12 |
| Break-Before-Make Time Delay, t BBM | 40 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 10 | ns min | V S1 =V S2 = 3.3 V; see Figure 13 |
| Charge Injection | 110 |  | pC typ | V S = 0V, R S = 0 Ω, C L = 1 nF; see Figure 14 |
| Off Isolation | -67 |  | dB typ | R L =50 Ω,C L =5pF,f=1MHz;seeFigure 15 |
| Channel-to-Channel Crosstalk | -67 |  | dB typ | R L =50 Ω,C L =5pF,f=1MHz;seeFigure 16 |
| Bandwidth -3 dB | 190 |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 17 |
| C S (Off) | 25 |  | pF typ | f = 1MHz |
| C D , C S (On) | 95 |  | pF typ | f = 1MHz |
| POWER REQUIREMENTS |  |  |  | V DD = +5.5 V,V SS = -5.5V |
| I DD | 0.001 |  | μA typ | Digital inputs = 0V or 5.5V |
|  |  | 1.0 | μA max |  |
| I SS | 0.001 |  | μA typ | Digital inputs = 0V or 5.5V |
|  |  | 1.0 | μA max |  |

## ADG619-EP

## SINGLE SUPPLY

VDD = 5 V ± 10%, V SS = 0 V, GND = 0 V. All specifications -55°C to +125°C, unless otherwise noted.

## Table 2.

| Parameter | +25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0V toV | V | V = 4.5 V,V = 0V |
| On Resistance (R ) | 7 | DD |  | DD SS |
| ON |  |  | Ωtyp | V S =0Vto4.5V,I DS = -10mA;seeFigure 9 |
| R Match Between Channels (∆R | 10 0.8 | 14 | Ωmax |  |
| ON ON ) |  |  | Ωtyp | V S = 0V to 4.5 V, I DS = -10mA |
|  | 1.1 | 1.4 | Ωmax | V = 1.5V to 3.3 V, I = -10mA |
| On-Resistance Flatness (R FLAT (ON) ) | 0.5 | 1.4 | Ωtyp Ωmax | S DS |
| LEAKAGE CURRENTS |  |  |  | V DD = 5.5V |
| Source Off Leakage, I S (Off) | ±0.01 |  | nA typ | V S =1V/4.5V,V D =4.5V/1V; see Figure 10 |
|  | ±0.25 | ±3 | nA max |  |
| ChannelOn Leakage, I D , I S (On) | ±0.01 |  | nA typ | V S =V D = 1V/4.5 V; see Figure 11 |
|  | ±0.25 | ±25 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |
| Input HighVoltage,V INH |  | 2.4 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | V max |  |
| Input Current, I INL or I INH | 0.005 |  | µA typ | V IN =V INL orV INH |
|  |  | ±0.1 | µA max |  |
| Digital Input Capacitance, C IN | 2 |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| t ON | 120 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 220 | 390 | ns max | V S = 3.3 V; see Figure 12 |
| t OFF | 50 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 75 | 135 | ns max | V S = 3.3 V; see Figure 12 |
| Break-Before-Make Time Delay, t BBM | 70 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 10 | ns min | V S1 =V S2 = 3.3 V; see Figure 13 |
| Charge Injection | 6 |  | pC typ | V S = 0V, R S = 0 Ω, C L = 1 nF; see Figure 14 |
| Off Isolation | -67 |  | dB typ | R L =50 Ω,C L =5pF,f=1MHz;seeFigure 15 |
| Channel-to-Channel Crosstalk | -67 |  | dB typ | R L =50 Ω,C L =5pF,f=1MHz;seeFigure 16 |
| Bandwidth -3 dB | 190 |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 17 |
| C S (OFF) | 25 |  | pF typ | f = 1MHz |
| C D , C S (ON) | 95 |  | pF typ | f = 1MHz |
| POWER REQUIREMENTS |  |  |  | V DD = 5.5V |
| I DD | 0.001 |  | μA typ | Digital inputs = 0V or 5.5V |
|  |  | 1.0 | μA max |  |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toV SS | 13V |
| V DD toGND | -0.3V to +6.5V |
| V SS toGND | +0.3V to -6.5V |
| Analog Inputs 1 | V SS - 0.3V toV DD + 0.3V |
| Digital Inputs 1 | -0.3V toV DD + 0.3V or30mA (whichever occurs first) |
| Peak Current, S orD | 100 mA(pulsed at 1 ms, 10% duty cycle maximum) |
| Continuous Current, S orD | 50mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Thermal impedance |  |
| θ JA | 229.6°C/W |
| θ JC | 91.99°C/W |
| Lead Soldering |  |
| Reflow, Peak Temperature | 260(+0/-5)°C |
| Time at Peak Temperature | 20 sec to 40 sec |

1 Overvoltages at IN, S, or D are clamped by internal diodes. Current should be limited to the maximum ratings given.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Only one absolute maximum rating may be applied at a time.

## ESD CAUTION

<!-- image -->

## ADG619-EP

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | D | Drain Terminal. Can be an input or output. |
| 2 | S1 | Source Terminal. Can be an input or output. |
| 3 | GND | Ground (0 V) Reference. |
| 4 | V DD | Most Positive Power Supply. |
| 5 | NC | No Connect. Not internally connected. |
| 6 | IN | Logic Control Input. |
| 7 | V SS | Most Negative Power Supply. This pin is only used in dual-supply applications and should be tied to ground in single-supply applications. |
| 8 | S2 | Source Terminal. Can be an input or output. |

## Table 5. Truth Table for the ADG619-EP

| IN | Switch S1 | Switch S2 |
| - | - | - |
| 0 | On | Off |
| 1 | Off | On |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. On Resistance vs. V D , V S (Dual Supply)

<!-- image -->

Figure 4. On Resistance vs. V D , V S (Single Supply)

<!-- image -->

Figure 5. On Resistance vs. V D , V S for Different Temperatures (Dual Supply)

<!-- image -->

Figure 6. On Resistance vs. V D , VS for Different Temperatures (Single Supply)

Figure 7. Leakage Currents vs. Temperature (Dual Supply)

<!-- image -->

Figure 8. Leakage Currents vs. Temperature (Single Supply)

<!-- image -->

## TEST CIRCUITS

<!-- image -->

08844-016

Figure 16. Channel-to-Channel Crosstalk

<!-- image -->

Figure 17. Bandwidth

<!-- image -->

## ADG619-EP

## ADG619-EP

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-178-BA

Figure 18. 8-Lead Small Outline Transistor Package [SOT-23] (RJ-8)

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option | Branding 2 |
| - | - | - | - | - |
| ADG619SRJZ-EP-RL7 | -55°C to +125°C | 8-Lead Small Outline Transistor Package [SOT-23] | RJ-8 | S3V |

121608-A

## NOTES

ADG619-EP

NOTES

<!-- image -->