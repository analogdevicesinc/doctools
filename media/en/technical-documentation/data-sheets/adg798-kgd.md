<!-- lastmod 2017-10-30 -->
<!-- image -->

## Known Good Die

## FEATURES

Extreme high temperature operation up to 210°C 3.0 V to 5.5 V single supply ±2.5 V dual supply 10 Ω on resistance, maximum 2 Ω on-resistance flatness, maximum 12 ns transition time Single 8:1 multiplexer Low power consumption TTL-/CMOS-compatible inputs

## APPLICATIONS

Downhole drilling and instrumentation Avionics Heavy industrial High temperature environments

## GENERAL DESCRIPTION

The ADG798-KGD is a low voltage, CMOS, analog multiplexer designed to operate at very high temperatures up to 210°C. The ADG798-KGD switches one of eight inputs (S1 to S8) to a common output (D) as determined by the 3-bit binary address lines (A0, A1, and A2). An EN input on the device enables or disables the device. When the device is disabled, all channels are switched off.

The ADG798-KGD features low power consumption and a 3.3 V to 5.5 V operating supply range. All channels exhibit break-before-make switching action, preventing momentary shorting when switching channels. These switches are designed with an enhanced submicron process that provides low power dissipation, high switching speed, and very low on resistance.

The on resistance (RON) is a maximum of 10 Ω and is closely matched between switches and very flat over the full signal range. The ADG798-KGD operates equally well as either a multiplexer or a demultiplexer and has an input signal range that extends to the supplies.

## High Temperature, Low Voltage,

## 8-Channel Multiplexer

[ADG798-KGD](http://www.analog.com/ADG798?doc=ADG798-KGD.pdf)

## METAL MASK DIE IMAGE

<!-- image -->

14877-031

The ADG798-KGD is a member of a growing series of high temperature qualified products offered by Analog Devices, Inc. For a complete selection table of available high temperature products, see the high temperature product list and qualification data available at www.analog.com/hightemp.

Additional application and technical information can be found in the ADG798 data sheet. Known Good Die (KGD): these die are fully guaranteed to data sheet specifications.

## PRODUCT HIGHLIGHTS

1. Single-Supply/Dual-Supply Operation. The ADG798-KGD is fully specified and guaranteed with +3.3 V/+5 V single-supply rails and ±2.5 V dual-supply rails.
2. Low RON. The RON of the ADG798-KGD is specified at 5 Ω, typical, at 210°C.
3. Low Power Consumption. The power consumption of the ADG798-KGD is specified at &lt;0.01 μW .
4. Break-Before-Make Switching Action.

## [ADG798-KGD](http://www.analog.com/ADG798?doc=ADG798-KGD.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Metal Mask Die Image..................................................................... 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Dual Supply................................................................................... 5 |
| Continuous Current per Channel, Sx or D............................... 6 |
| Peak Current per Channel, Sx or D(Pulsed at 1 ms, 10% Duty Cycle Maximum)................................................................ 6 |

## REVISION HISTORY

10/2017-Revision 0: Initial Version

## Known Good Die

| Absolute Maximum Ratings ............................................................7 |
| - |
| ESD Caution...................................................................................7 |
| Pin Configuration and Function Descriptions..............................8 |
| Truth Table.....................................................................................9 |
| Test Circuits..................................................................................... 10 |
| Outline Dimensions....................................................................... 13 |
| Die Specifications and Assembly Recommendations ........... 13 |
| Ordering Guide .......................................................................... 13 |

## SPECIFICATIONS

VDD = 5 V ± 10%, VSS = 0 V , GND = 0 V , unless otherwise noted.

## Table 1.

|  |  |  | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +210°C | -55°C≤T A ≤ +210°C | -55°C≤T A ≤ +210°C |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Min | Typ 1 | Max | Unit |
| ANALOG SWITCH |  |  |  |  |  |  |  |  |  |
| Analog Signal Range |  |  | 0 |  | V DD | 0 |  | V DD | V |
| On Resistance | R ON | V S = 0VtoV DD , I DS = 10 mA, see Figure 3 |  | 4.5 | 9 |  | 5 | 10 | Ω |
| Matching Between Channels | ∆R ON | V S = 0VtoV DD , I DS =10mA |  | 0.6 | 1.2 |  | 1.25 | 1.5 | Ω |
| Flatness | R FLAT (ON) | V S = 0VtoV DD , I DS =10mA |  |  | 1.5 |  | 0.75 | 2 | Ω |
| LEAKAGE CURRENTS |  | V DD = 5.5V |  |  |  |  |  |  |  |
| Source Off Leakage | I S (Off) | V D =4.5V/1V,V S =1V/4.5V, see Figure 4 | -50 | ±0.01 | +50 | -180 | ±0.01 | +180 | nA |
| Drain Off Leakage | I D (Off) | V D = 4.5 V/1 V,V S = 1 V/4.5 V, see Figure 5 | -650 | ±0.01 | +650 | -2600 | ±0.01 | +2600 | nA |
| ChannelOnLeakage | I D , I S (On) | V D =V S = 1V or 4.5 V, see Figure 6 | -650 | ±0.01 | +650 | -2600 | ±0.01 | +2600 | nA |
| DIGITAL INPUTS |  |  |  |  |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |  |  |  |  |
| High | V INH |  | 2.4 |  |  | 2.4 |  |  | V |
| Low | V INL |  |  |  | 0.8 |  |  | 0.8 | V |
| Input Current | I INL or I INH | V IN =V INL orV INH | -800 | +0.005 | +800 | -800 | +0.005 | +800 | nA |
| Digital Input Capacitance | C IN |  |  | 2 |  |  | 2 |  | pF |
| DYNAMIC CHARACTERISTICS |  |  |  |  |  |  |  |  |  |
| TransitionTime | t TRANSITION | R L = 150 Ω, C L = 15 pF, see Figure 7, V S1 = 3 V/0 V,V S8 = 0 V/3V |  | 12 | 21 |  | 12 | 23 | ns |
| Break-Before-MakeTime Delay | t OPEN | R L = 150 Ω, C L = 15 pF,V S = 3 V, see Figure 8 | 1 | 8 |  | 1 | 8 |  | ns |
|  |  | T A =maximum temperature |  | 9 |  |  | 9 |  | ns |
| OnTime | t ON (EN) | R L = 150 Ω, C L = 15 pF,V S = 3 V, see Figure 9 |  | 11 | 17 |  | 11 | 20 | ns |
| Off Time | t OFF (EN) | R L = 150 Ω, C L = 15 pF,V S = 3 V, see Figure 9 |  | 5.5 | 11 |  | 5.5 | 12 | ns |
| Charge Injection | Q INJ | V S = 2.5 V, R S = 0 Ω, C L = 1 nF, see Figure 10 |  | ±3 |  |  | ±3 |  | pC |
| Off Isolation |  | R L =50Ω,C L =5pF,f=10MHz |  | -60 |  |  | -60 |  | dB |
|  |  | R L =50Ω,C L =5pF,f=1MHz, see Figure 11 |  | -80 |  |  | -80 |  | dB |
| Channel to Channel Crosstalk |  | R L =50Ω,C L =5pF,f=10MHz |  | -60 |  |  | -60 |  | dB |
|  |  | R L = 50 Ω, C L = 5pF,f=1MHz, see Figure 12 |  | -80 |  |  | -80 |  | dB |
| -3 dB Bandwidth |  | R L = 50 Ω, C L = 5 pF, see Figure 13 |  | 55 |  |  | 55 |  | MHz |
| Source Capacitance, Off | C S (Off) | f = 1 MHz |  | 13 |  |  | 13 |  | pF |
| Drain Capacitance, Off | C D (Off) | f = 1 MHz |  | 85 |  |  | 85 |  | pF |
| Source/Drain Capacitance,On | C D ,C S (On) | f = 1 MHz |  | 96 |  |  | 96 |  | pF |
| POWER REQUIREMENTS |  |  |  |  |  |  |  |  |  |
| Supply Current | I DD | V DD = 5.5 V, digital inputs = 0V or 5.5V |  | 5 | 35 | 40 |  | 70 | µA |

1  TA = 25°C, except for the analog switch and power requirements values where TA = 175°C or 210°C.

VDD = 3.3 V ± 10%, VSS = 0 V , GND = 0 V , -55°C ≤ TA ≤ +210°C, unless otherwise noted.

## Table 2.

|  |  |  | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +210°C | -55°C≤T A ≤ +210°C | -55°C≤T A ≤ +210°C |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Min | Typ 1 | Max | Unit |
| ANALOG SWITCH |  |  |  |  |  |  |  |  |  |
| Analog Signal Range |  |  | 0 |  | V DD | 0 |  | V DD | V |
| On Resistance | R ON | V S = 0VtoV DD , I DS = 10 mA, see Figure 3 |  | 7 | 15 |  | 8 | 20 | Ω |
| Matching Between Channels | ∆R ON | V S = 0VtoV DD , I DS =10mA |  | 0.4 | 1.2 |  | 0.5 | 1.5 | Ω |
| Flatness | R FLAT (ON) | V S = 0VtoV DD , I DS =10mA |  | 2.5 | 3.5 |  | 3 | 4.5 | Ω |
| LEAKAGE CURRENTS |  | V DD = 3.3V |  |  |  |  |  |  |  |
| Source Off Leakage | I S (Off) | V D =2.3V/1V,V S =1V/2.3V, see Figure 4 | -50 | ±0.01 | +50 | -180 | ±0.01 | +180 | nA |
| Drain Off Leakage | I D (Off) | V D =2.3V/1V,V S =1V/2.3V, see Figure5 | -650 | ±0.01 | +650 | -2600 | ±0.01 | +2600 | nA |
| ChannelOnLeakage | I D , I S (On) | V D =V S = 1V or 2.3 V, see Figure 6 | -650 | ±0.01 | +650 | -2600 | ±0.01 | +2600 | nA |
| DIGITAL INPUTS |  |  |  |  |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |  |  |  |  |
| High | V INH |  | 2.0 |  |  | 2.0 |  |  | V |
| Low | V INL |  |  |  | 0.8 |  |  | 0.8 | V |
| Input Current | I INL or I INH | V IN =V INL orV INH | -800 | +0.005 | +800 | -800 | +0.005 | +800 | nA |
| Digital Input Capacitance | C IN |  |  | 2 |  |  | 2 |  | pF |
| DYNAMIC CHARACTERISTICS |  |  |  |  |  |  |  |  |  |
| TransitionTime | t TRANSITION | R L = 150 Ω, C L = 15 pF, see Figure 7, V S1 = 2 V/0 V,V S8 = 0 V/2V |  | 18 | 34 |  | 18 | 38 | ns |
| Break-Before-MakeTime Delay | t OPEN | R L = 150 Ω, C L = 15 pF, V S = 2 V, see Figure 8 | 1 | 10 |  | 1 | 10 |  | ns |
| OnTime |  | T A = maximum temperature |  | 15 |  |  | 15 |  | ns |
|  | t ON (EN) | R L = 150 Ω, C L = 15 pF, V S = 2 V, see Figure 9 |  | 14 | 26 |  | 14 | 28 | ns |
| Off Time | t OFF (EN) | R L = 150 Ω, C L = 15 pF, V S = 2 V, see Figure 9 |  | 8.5 | 16 |  | 8.5 | 17 | ns |
| Charge Injection | Q INJ | V S = 1.5 V, R S = 0 Ω, C L = 1 nF, see Figure 10 |  | ±3 |  |  | ±3 |  | pC |
| Off Isolation |  | R L =50Ω,C L =5pF,f=10MHz |  | -60 |  |  | -60 |  | dB |
| Channel to Channel Crosstalk |  | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 11 R L = 50 Ω, C L = 5 pF, |  | -80 -60 |  |  | -80 -60 |  | dB dB |
|  |  | f = 10 MHz R L = 50 Ω, C L = 5pF, |  |  |  |  | -80 |  |  |
|  |  | f=1MHz, see Figure 12 |  | -80 |  |  |  |  | dB |
| -3 dB Bandwidth |  | R L = 50 Ω, C L = 5 pF, see Figure 13 f |  | 55 |  |  | 55 |  | MHz |
| Source Capacitance, Off | C S (Off) | = 1 MHz |  | 13 |  |  | 13 |  | pF |
| Drain Capacitance, Off | C D (Off) | f = 1 MHz |  | 85 |  |  | 85 |  | pF |
| POWER REQUIREMENTS |  |  |  |  |  |  |  |  |  |
| Supply Current | I DD | V DD = 3.3 V, digital inputs = 0V or 3.3V |  | 5 | 35 |  | 40 | 70 | µA |

1  TA = 25°C, except for the analog switch and power requirements values where TA = 175°C or 210°C.

## DUAL SUPPLY

VDD = 2.5 V ± 10%, VSS = -2.5 V ± 10%, GND = 0 V , unless otherwise noted.

## Table 3.

|  |  |  | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +175°C | -55°C≤T A ≤ +210°C | -55°C≤T A ≤ +210°C | -55°C≤T A ≤ +210°C |  |
| - | - | - | - | - | - | - | - | - | - |
| Parameter | Symbol | Test Conditions/Comments | Min | Typ 1 | Max | Min | Typ 1 | Max | Unit |
| ANALOG SWITCH |  |  |  |  |  |  |  |  |  |
| Analog Signal Range |  |  | V SS |  | V DD | V SS |  | V DD | V |
| On Resistance | R ON | V S =V SS toV DD , I DS = 10 mA, see Figure 3 |  | 4.5 | 9 |  | 5 | 10 | Ω |
| Matching Between Channels | ∆R ON | V S =V SS toV DD , I DS =10mA |  | 0.6 | 1.2 |  | 1.25 | 1.5 | Ω |
| Flatness | R FLAT (ON) | V S =V SS toV DD , I DS =10mA |  | 0.5 | 1.5 |  | 0.6 | 2 | Ω |
| LEAKAGE CURRENTS |  | V DD = +2.75 V,V S = -2.75V |  |  |  |  |  |  |  |
| Source Off Leakage | I S (Off) | V S =+2.25V/-1.25 V, V D =-1.25 V/+2.25V, see Figure 4 | -50 | ±0.01 | +50 | -180 | ±0.01 | +180 | nA |
| Drain Off Leakage | I D (Off) | V S =+2.25V/-1.25V, V D =-1.25V/+2.25V, see Figure 5 | -650 | ±0.01 | +650 | -2600 | ±0.01 | +2600 | nA |
| Channel On Leakage | I D , I S (On) | V D =V S =-1.25V/+2.25V, see Figure 6 | -650 | ±0.01 | +650 | -2600 | ±0.01 | +2600 | nA |
| DIGITAL INPUTS |  |  |  |  |  |  |  |  |  |
| Input Voltage |  |  |  |  |  |  |  |  |  |
| High | V INH |  | 1.7 |  |  | 1.7 |  |  | V |
| Low | V INL |  |  |  | 0.7 |  |  | 0.7 | V |
| Input Current | I INL or I INH | V IN =V INL orV INH | -800 | +0.005 | +800 | -800 | +0.005 | +800 | nA |
| Digital Input Capacitance | C IN |  |  | 2 |  |  | 2 |  | pF |
| DYNAMIC CHARACTERISTICS |  |  |  |  |  |  |  |  |  |
| TransitionTime | t TRANSITION | R L =150Ω,C L =15pF, see Figure 7, V =1.5V/0V,V =0V/1.5V |  | 18 | 28 |  | 18 | 30 | ns |
| Break-Before-MakeTime Delay | t OPEN | R L = 150 Ω, C L = 15 pF, V S = 2 V, see Figure 8 T = maximum temperature | 1 | 10 |  | 1 | 10 |  | ns |
| OnTime | t ON (EN) | A R L = 150 Ω, C L = 15 pF, V S = 2 V, see Figure 9 |  | 13 19 | 28 |  | 13 19 | 30 | ns ns |
| Off Time | t OFF (EN) | R L = 150 Ω, C L = 15 pF, V S = 2 V, see Figure 9 |  | 11.5 | 19 |  | 11.5 | 20 | ns |
| Charge Injection | Q INJ | V S = 0 V, R S = 0 Ω, C L = 1 nF, see Figure 10 |  | ±3 |  |  | ±3 |  | pC |
| Off Isolation |  | R L =50Ω,C L =5pF,f=10MHz |  | -60 |  |  | -60 |  | dB |
|  |  | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 11 |  | -80 |  |  | -80 |  | dB |
| Channel to Channel Crosstalk |  | R L =50Ω,C L =5pF,f=10MHz R L = 50 Ω, C L = 5pF, |  | -60 -80 |  |  | -60 -80 |  | dB dB |
|  |  | f=1MHz, see Figure 12 |  |  |  |  | 55 |  |  |
| -3 dB Bandwidth |  | R L =50Ω,C L =5pF,seeFigure13 |  | 55 |  |  |  |  | MHz |
|  | C S (Off) | f |  |  |  |  |  |  | pF |
| Source Capacitance, Off Drain Capacitance, Off | C D (Off) | = 1 MHz f = 1 MHz |  | 13 85 |  |  | 13 85 |  | pF |
| Source/Drain Capacitance,On | C D ,C S (On) | f = 1 MHz |  | 96 |  |  | 96 |  | pF |
| POWER REQUIREMENTS |  |  |  |  |  |  |  |  |  |
| Supply Current | I DD | V DD = 2.75 V, digital inputs = 0V or 2.75V |  | 5 | 35 |  | 40 | 70 | µA |
|  | I SS | V SS = -2.75 V, digital inputs = 0V or 2.75V |  | 5 | 35 |  | 40 | 70 | µA |

## CONTINUOUS CURRENT PER CHANNEL, Sx OR D

Table 4.

| Parameter | 175°C | 210°C | Unit |
| - | - | - | - |
| CONTINUOUS CURRENT PER CHANNEL,SxORD |  |  |  |
| V DD = 4.5 V,V SS =0V |  |  |  |
| θ JA = 50°C/W | 89.4 | 31 | mAmaximum |
| θ JA = 70°C/W | 75.5 | 31 | mAmaximum |
| θ JA = 120°C/W | 57.5 | 31 | mAmaximum |
| θ JA = 150°C/W | 51.6 | 31 | mAmaximum |
| V DD = 3 V,V SS = 0V |  |  |  |
| θ JA = 50°C/W | 63.2 | 31 | mAmaximum |
| θ JA = 70°C/W | 53.4 | 31 | mAmaximum |
| θ JA = 120°C/W | 40.8 | 25.3 | mAmaximum |
| θ JA = 150°C/W | 36.5 | 22.6 | mAmaximum |

## PEAK CURRENT PER CHANNEL, Sx OR D (PULSED AT 1 MS, 10% DUTY CYCLE MAXIMUM)

Table 5.

| Parameter | 175°C | 210°C | Unit |
| - | - | - | - |
| PEAK CURRENT PER CHANNEL,SxORD |  |  |  |
| V DD = 4.5 V,V SS =0V |  |  |  |
| θ JA = 50°C/W | 282.7 | 98 | mAmaximum |
| θ JA = 70°C/W | 238.8 | 98 | mAmaximum |
| θ JA = 120°C/W | 181.8 | 98 | mAmaximum |
| θ JA = 150°C/W | 163.2 | 98 | mAmaximum |
| V DD = 3 V,V SS = 0V |  |  |  |
| θ JA = 50°C/W | 199.9 | 98 | mAmaximum |
| θ JA = 70°C/W | 168.9 | 98 | mAmaximum |
| θ JA = 120°C/W | 129 | 80 | mAmaximum |
| θ JA = 150°C/W | 115.4 | 71.5 | mAmaximum |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 6.

| Parameter | Rating |
| - | - |
| V DD toV SS | 7V |
| V DD toGND | -0.3V to +7V |
| V SS toGND | +0.3V to -3.5V |
| Analog Inputs 1 | V SS -0.3VtoV DD +0.3V or 30 mA, whichever occurs first |
| Digital Inputs 1 | -0.3V toV DD + 0.3V or 30 mA, whichever occurs first |
| Peak Current, Sx or D(Pulsed at 1 ms, 10% Duty Cycle Maximum) | See Table 5 |
| Continuous Current, Sx orD 2 | Data+5% |
| Operating Temperature Range | -55°C to +210°C |

1 Overvoltages at Ax, EN, Sx, or D are clamped by internal codes. Limit the current to the maximum ratings given.

2 See Table 4.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Only one absolute maximum rating can be applied at any one time.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pad Configuration

<!-- image -->

Table 7. Pad Function Descriptions

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | -185 | +819 | A0 | Digital Input. Controls the configuration of the switch, as shown in the truth table (see Table 8). |
| 2 | -494 | +645.9 | EN | Digital Input. Controls the configuration of the switch, as shown in the truth table (see Table 8). |
| 3 | -494 | +447.55 | V SS | MostNegative Power Supply Pin in Dual-Supply Applications. For single-supply applications, tie this pintoGND. |
| 4 | -494 | +189.35 | V SS | MostNegative Power Supply Pin in Dual-Supply Applications. For single-supply applications, tie this pintoGND. |
| 5 | -494 | +30.8 | S1 | Source Terminal. Can be an input or output. |
| 6 | -494 | -125.2 | NC | No Connect. Do not connect to this pad. |
| 7 | -494 | -281.2 | S2 | Source Terminal. Can be an input or output. |
| 8 | -494 | -437.2 | S3 | Source Terminal. Can be an input or output. |
| 9 | -494 | -599.8 | NC | No Connect. Do not connect to this pad. |
| 10 | -494 | -755.8 | NC | No Connect. Do not connect to this pad. |
| 11 | -302.5 | -819 | S4 | Source Terminal. Can be an input or output. |
| 12 | -116.8 | -819 | D | Drain Terminal. Can be an input or output. |
| 13 | +116.8 | -819 | D | Drain Terminal. Can be an input or output. |
| 14 | +302.5 | -819 | S8 | Source Terminal. Can be an input or output. |
| 15 | +494 | -755.8 | NC | No Connect. Do not connect to this pad. |
| 16 | +494 | -599.8 | NC | No Connect. Do not connect to this pad. |
| 17 | +494 | -437.2 | S7 | Source Terminal. Can be an input or output. |
| 18 | +494 | -281.2 | S6 | Source Terminal. Can be an input or output. |
| 19 | +494 | -125.2 | NC | No Connect. Do not connect to this pad. |
| 20 | +494 | +30.8 | S5 | Source Terminal. Can be an input or output. |
| 21 | +494 | +189.35 | V DD | Most Positive Power Supply Pin. |
| 22 | +494 | +440.2 | GND | Ground (0 V) Reference. |
| 23 | +494 | +678.8 | A2 | Digital Input. Controls the configuration of the switch, as shown in the truth table (see Table 8). |
| 24 | +184.55 | +819 | A1 | Digital Input. Controls the configuration of the switch, as shown in the truth table (see Table 8). |

## TRUTH TABLE

## Table 8. Truth Table

| A2 | A1 | A0 | EN | Switch Condition |
| - | - | - | - | - |
| X 1 | X 1 | X 1 | 0 | None |
| 0 | 0 | 0 | 1 | S1 |
| 0 | 0 | 1 | 1 | S2 |
| 0 | 1 | 0 | 1 | S3 |
| 0 | 1 | 1 | 1 | S4 |
| 1 | 0 | 0 | 1 | S5 |
| 1 | 0 | 1 | 1 | S6 |
| 1 | 1 | 0 | 1 | S7 |
| 1 | 1 | 1 | 1 | S8 |

1 X means don't care.

## TEST CIRCUITS

Figure 8. Break-Before-Make Delay, tOPEN

<!-- image -->

I DS

Figure 12. Channel to Channel Crosstalk

## [ADG798-KGD](http://www.analog.com/ADG798?doc=ADG798-KGD.pdf)

<!-- image -->

Figure 13. -3 dB Bandwidth

<!-- image -->

## OUTLINE DIMENSIONS

Figure 14. 24-Pad Bare Die [CHIP] (C-24-4) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 9. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 1200 × 1850 | µm |
| Scribe Line Width | 100 × 150 | µm |
| Die Size | 1300 × 2000 | µm |
| Thickness | 200 | µm |
| Bond Pad | 92 × 92 | µm |
| Bond Pad Composition | 0.5 (AlCu) | % |
| Backside | V SS | Not applicable |
| Passivation | Oxynitride | Not applicable |

## Table 10. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy adhesive |
| Bonding Method | Gold ball 1 or aluminum wedge |
| Bonding Sequence | Bond Pad four first |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG798-KGD-WP | -55°C to +210°C | 24-Pad Bare Die [CHIP] | C-24-4 |

<!-- image -->