<!-- lastmod 2016-03-17 -->
<!-- image -->

## FEATURES

1.8 V to 5.5 V single supply 2.5 Ω (typical) on resistance Low on-resistance flatness Guaranteed leakage performance over -40°C to +85°C -3 dB bandwidth &gt; 200 MHz Rail-to-rail operation 10-lead MSOP package Fast switching times tON 16 ns tOFF 8 ns Typical power consumption (&lt;0.01 µW)

TTL/CMOS compatible

## APPLICATIONS

USB 1.1 signal switching circuits Cell phones PDAs Battery-powered systems Communication systems Sample-and-hold systems Audio signal routing Audio and video switching

Mechanical reed relay replacement

## GENERAL DESCRIPTION

The ADG736L is a monolithic device comprising two independently selectable CMOS single pole, double throw (SPDT) switches. The switches are designed using a submicron process that provides low power dissipation, yet gives high switching speed, low on resistance, low leakage currents, and wide input signal bandwidth.

The on resistance profile is very flat over the full analog signal range. This ensures excellent linearity and low distortion when switching audio signals. Fast switching speed also makes the part suitable for video signal switching.

The ADG736L operates from a single 1.8 V to 5.5 V supply, making it ideally suited to portable and battery-powered instruments.

Each switch conducts equally well in both directions when on; each has an input signal range that extends to the power supplies. The ADG736L exhibits break-before-make switching action.

The ADG736L is available in a 10-lead MSOP.

## CMOS Low Voltage 2.5 Ω Dual SPDT Switch

ADG736L

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. 1.8 V to 5.5 V Single-Supply Operation.
2. Guaranteed Leakage Performance.
3. Very Low RON (4.5 Ω Maximum at 5 V, 8 Ω Maximum at 3 V).
4. Low On Resistance Flatness.
5. -3 dB Bandwidth &gt; 200 MHz.
6. Low Power Dissipation.

## ADG736L

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| General Description......................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| Product Highlights ........................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Absolute Maximum Ratings............................................................ | 5 |
| ESD Caution.................................................................................. | 5 |

## REVISION HISTORY

1/07-Revision 0: Initial Version

| Pin Configuration and Function Descriptions..............................6 |
| - |
| Typical Performance Characteristics ..............................................7 |
| Test Circuits........................................................................................9 |
| Terminology.................................................................................... 10 |
| Applications Information.............................................................. 11 |
| Outline Dimensions....................................................................... 12 |
| Ordering Guide .......................................................................... 12 |

## SPECIFICATIONS

VDD = 5 V ± 10%, GND = 0 V; all specifications -40°C to +85°C, unless otherwise noted.

## Table 1.

|  | BVersion 1 | BVersion 1 |  |  |
| - | - | - | - | - |
| Parameter | 25°C | -40°C to +85°C | Unit | Test Conditions/Comments |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0V toV DD | V |  |
| On Resistance (R ON ) | 2.5 |  | Ωtyp | V S = 0VtoV DD , I DS = - 10 mA; see Figure 10 |
|  | 4 | 4.5 | Ωmax |  |
| OnResistanceMatch BetweenChannels (∆R ON ) | 0.1 |  | Ωtyp | V S = 0VtoV DD , I DS = - 10mA |
|  |  | 0.4 | Ωmax |  |
| On Resistance Flatness (R FLAT (ON) ) | 0.5 |  | Ωtyp | V S = 0VtoV DD , I DS = - 10mA |
|  |  | 1.2 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  | V DD = 5.5V |
| Source Off Leakage I S (OFF) | ±0.01 |  | nA typ | V S = 4.5 V/1 V,V D = 1 V/4.5 V; see Figure 11 |
|  | ±0.1 | ±0.3 | nA max |  |
| Channel On Leakage I D , I S (ON) | ±0.01 ±0.1 |  | nA typ | V S =V D = 1V or 4.5 V; see Figure 12 |
|  |  | ±0.3 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.4 | V min |  |
| Input LowVoltage,V |  | 0.8 |  |  |
| INL Input Current, I or I |  |  | V max |  |
|  | 0.005 |  | µA typ | V IN =V INL orV INH |
|  |  | ±0.1 | µA max |  |
| DYNAMIC CHARACTERISTICS 2 |  |  |  |  |
| t ON | 12 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 16 | ns max | V S = 3 V; see Figure 13 |
| t OFF | 5 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 8 | ns max | V S = 3 V; see Figure 13 |
| Break-Before-Make Time Delay, t D | 7 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 1 | ns min | V S1 =V S2 = 3 V; see Figure 14 |
| Off Isolation | - 62 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | - 82 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; see Figure 15 |
| Channel-to-Channel Crosstalk | - 62 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | - 82 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; see Figure 16 |
| Bandwidth (-3 dB) | 200 |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 17 |
| C S (OFF) | 9 |  | pF typ |  |
| C D , C S |  |  | pF typ |  |
| (ON) | 32 |  |  |  |
| POWER REQUIREMENTS |  |  |  | V DD = 5.5V |
| I DD | 0.001 |  | µA typ | Digital inputs = 0V or 5V |

## ADG736L

VDD = 3 V ± 10%, GND = 0 V. All specifications -40°C to +85°C, unless otherwise noted.

## Table 2.

|  | BVersion 1 | BVersion 1 |  |  |
| - | - | - | - | - |
| Parameter | 25°C | -40°C to +85°C | Unit | Test Conditions/Comments |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0V toV DD | V |  |
| On Resistance (R ON ) | 5 | 5.5 8 | Ωtyp Ωmax | V S = 0VtoV DD , I DS = -10 mA; see Figure 10 |
| OnResistanceMatch BetweenChannels (∆R ON ) | 0.1 |  | Ωtyp | V S = 0VtoV DD , I DS =-10mA |
|  |  | 0.4 | Ωmax |  |
| On Resistance Flatness (R FLAT (ON) ) |  | 2.5 | Ωtyp | V S = 0VtoV DD , I DS =-10mA |
| LEAKAGE CURRENTS |  |  |  | V DD = 3.3V |
| Source Off Leakage I S (OFF) | ±0.01 |  | nA typ | V S = 3 V/1 V,V D = 1 V/3 V; see Figure 11 |
|  | ±0.1 | ±0.3 | nA max |  |
| Channel On Leakage I D , I S (ON) | ±0.01 |  | nA typ |  |
|  |  |  |  | V S =V D = 1V or 3 V; see Figure 12 |
|  | ±0.1 | ±0.3 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.0 | V min |  |
| Input LowVoltage,V INL |  | 0.4 | V max |  |
|  | 0.005 |  | µA typ | V IN =V INL orV INH |
|  |  | ±0.1 | µA max |  |
| DYNAMIC CHARACTERISTICS 2 |  |  |  |  |
| t ON | 14 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 20 | ns max | V S = 2 V; see Figure 13 |
| t OFF | 6 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 10 | ns max | V S = 2 V; see Figure 13 |
| Break-Before-Make Time Delay, t D | 7 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 1 | ns min | V S1 =V S2 = 2 V; see Figure 14 |
| Off Isolation | -62 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | -82 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; see Figure 15 |
| Channel-to-Channel Crosstalk | -62 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 10 MHz |
|  | -82 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz; see Figure 16 |
| Bandwidth (-3 dB) | 200 |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 17 |
| C S (OFF) | 9 |  | pF typ |  |
| C D , C S (ON) | 32 |  | pF typ |  |
| POWER REQUIREMENTS |  |  |  | V DD = 3.3V |
| I DD | 0.001 |  | µA typ | Digital inputs = 0V or 3V |
|  |  | 1.0 | µA max |  |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toGND | - 0.3V to +6V |
| Analog, Digital Inputs 1 | - 0.3VtoV DD +0.3Vor30mA, whichever occurs first |
| Continuous Current, S orD | 30mA |
| Peak Current, S orD | 100 mA(Pulsed at 1 ms, 10% duty cycle maximum) |
| Operating Temperature Range Industrial (B Version) | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| MSOP Package, Power Dissipation | 315mW |
| θ JA Thermal Impedance | 205°C/W |
| Lead Temperature (Soldering, 10 sec) | 300°C |
| IR Reflow (Peak Temperature, <20 sec) | 235°C |
| Lead-Free Reflow Peak Temperature | 260(+0/-5)°C |
| Time at Peak Temperature | 10 sec to 40 sec |
| ESD | 2 kV |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those listed in the operational sections of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Only one absolute maximum rating may be applied at any one time.

## ESD CAUTION

<!-- image -->

## ADG736L

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | IN1 | Logic Control Input. |
| 2 | S1A | Source Terminal. May be an input or an output. |
| 3 | GND | Ground (0 V) Reference. |
| 4 | S2A | Source Terminal. May be an input or an output. |
| 5 | IN2 | Logic Control Input. |
| 6 | D2 | Drain Terminal. May be an input or an output. |
| 7 | S2B | Source Terminal. May be an input or an output. |
| 8 | V DD | Most Positive Power Supply Potential. |
| 9 | S1B | Source Terminal. May be an input or an output. |
| 10 | D1 | Drain Terminal. May be an input or an output. |

## Table 5. Truth Table

| Logic | SwitchA | Switch B |
| - | - | - |
| 0 | Off | On |
| 1 | On | Off |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. On Resistance as a Function of VD (VS) Single Supplies

<!-- image -->

Figure 4. On Resistance as a Function of VD (VS) for Different Temperatures VDD = 3 V

<!-- image -->

Figure 5. On Resistance as a Function of VD (VS) for Different Temperatures VDD = 5 V

<!-- image -->

Figure 6. Supply Current vs. Input Switching Frequency

<!-- image -->

Figure 7. Bandwidth

Figure 8. Off Isolation vs. Frequency

<!-- image -->

## ADG736L

Figure 9. Crosstalk vs. Frequency

<!-- image -->

## TEST CIRCUITS

Figure 16. Channel-to-Channel Crosstalk

<!-- image -->

## TERMINOLOGY

## RON

Ohmic resistance between D and S.

## ∆RON

On resistance match between any two channels, such as RON maximum - RON minimum.

## RFLAT (ON)

Flatness is defined as the difference between the maximum and minimum value of on resistance as measured over the specified analog signal range.

## IS (OFF)

Source leakage current with the switch off.

## ID, IS (ON)

Channel leakage current with the switch on.

## VD (VS)

Analog voltage on Terminal D and Terminal S.

## CS (OFF)

Off switch source capacitance.

## CD, CS (ON)

On switch capacitance.

## tON

Delay between applying the digital control input and the output switching on (see Figure 13).

## tOFF

Delay between applying the digital control input and the output switching off.

## tD

Off time or on time measured between the 90% points of both switches, when switching from one address state to another (see Figure 14).

## Crosstalk

A measure of unwanted signal that is coupled through from one channel to another as a result of parasitic capacitance.

## Off Isolation

A measure of unwanted signal coupling through an off switch.

## Bandwidth

The frequency at which the output is attenuated by -3 dB.

## On Response

The frequency response of the on switch.

## On Loss

The voltage drop across the on switch, seen on the On Response vs. Frequency plot (see Figure 7) as how many decibels the signal is away from 0 dB at very low frequencies.

## APPLICATIONS INFORMATION

Figure 18. Using the ADG736L to Select Between Two Video Signals

<!-- image -->

## ADG736L

## OUTLINE DIMENSIONS

## ORDERING GUIDE

<!-- image -->

## COMPLIANT TO JEDEC STANDARDS MO-187-BA

Figure 19. 10-Lead Mini Small Outline Package [MSOP]

(RM-10) Dimensions shown in millimeters

| Model | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADG736LBRM | - 40°C to +85°C | 10-Lead Mini Small Outline Package (MSOP) | RM-10 | S0Y |
| ADG736LBRM-REEL | - 40°C to +85°C | 10-Lead Mini Small Outline Package (MSOP) | RM-10 | S0Y |
| ADG736LBRM-REEL7 | - 40°C to +85°C | 10-Lead Mini Small Outline Package (MSOP) | RM-10 | S0Y |
| ADG736LBRMZ 1 | - 40°C to +85°C | 10-Lead Mini Small Outline Package (MSOP) | RM-10 | S0Z |
| ADG736LBRMZ-REEL 1 | - 40°C to +85°C | 10-Lead Mini Small Outline Package (MSOP) | RM-10 | S0Z |
| ADG736LBRMZ-REEL7 1 | - 40°C to +85°C | 10-Lead Mini Small Outline Package (MSOP) | RM-10 | S0Z |

<!-- image -->

TTT