<!-- lastmod 2017-08-28 -->
<!-- image -->

## Enhanced Product

## FEATURES

45 Ω typical on resistance over full signal range

±2 V to ±6 V dual supply 2 V to 12 V single supply &lt;0.1 nA leakage currents (typical) Rail-to-rail switching operation Single, 8 to 1 multiplexer 16-lead TSSOP package 0.01 μA typical supply current TTL/CMOS compatible inputs

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range: -55°C to +125°C

Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Automatic test equipment Data acquisition systems Battery-powered systems Communication systems Audio and video signal routing Relay replacement Sample-and-hold systems Industrial control systems

## +3 V/+5 V/±5 V, CMOS, 8-Channel

## Analog Multiplexer

[ADG658-EP](http://www.analog.com/ADG658?doc=ADG658-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## GENERAL DESCRIPTION

The ADG658-EP is a low voltage, CMOS analog multiplexer comprised of eight single channels. The ADG658-EP switches one of eight inputs (S1 to S8) to a common output, D, as determined by the 3-bit binary address lines A0, A1, and A2. An EN input enables or disables the device. When disabled, all channels are switched off.

The ADG658-EP is designed on an enhanced process that provides lower power dissipation yet gives high switching speeds. It can operate equally well as either a multiplexer or a demultiplexer, and has an input range that extends to the supplies. All channels exhibit break-before-make switching action, preventing momentary shorting when switching channels. All digital inputs have +0.8 V to +2.4 V logic thresholds, ensuring TTL/CMOS logic compatibility when using single +5 V or dual ±5 V supplies.

The ADG658-EP is available in a 16-lead TSSOP package.

Additional application and technical information can be found in the ADG658 data sheet.

## PRODUCT HIGHLIGHTS

1. Single-supply and dual-supply operation. The ADG658-EP offers high performance and is fully specified and guaranteed with ±5 V, +5 V, and +3 V supply rails.
2. Military temperature range -55°C to +125°C.
3. Low supply current, typically 0.01 µA.
4. 16-lead TSSOP package.

## [ADG658-EP](http://www.analog.com/ADG658?doc=ADG658-EP.pdf)

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Dual Supply................................................................................... 3 |

## REVISION HISTORY

8/2017-Revision 0: Initial Version

## Enhanced Product

| 5V Single Supply...........................................................................3 |
| - |
| 2.7V to 3.6V Single Supply.........................................................5 |
| Absolute Maximum Ratings ............................................................6 |
| ESD Caution...................................................................................6 |
| Pin Configurations and Function Descriptions............................7 |
| Typical Performance Characteristics ..............................................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |

## SPECIFICATIONS

## DUAL SUPPLY

VDD = 5 V ± 10%, VSS = -5 V ± 10%, GND = 0 V, unless otherwise noted.

## Table 1.

| Parameter | +25°C | -55°Cto +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | V SS toV DD | V | V DD = +4.5 V,V SS = -4.5V |
| On Resistance, R ON | 45 |  | Ωtyp | Source voltage (V S )=±4.5V, source current (I S )=1mA |
|  | 75 | 100 | Ωmax |  |
| On Resistance Match Between | 1.3 |  | Ωtyp |  |
| Channels, ∆R ON | 3 |  |  |  |
| On Resistance Flatness, R | 10 | 3.5 | Ωmax Ωtyp | V S = 3.5 V, I S =1mA V = +5V,V = -5V |
|  | 16 | 18 | Ωmax | V S = ±3V, I S =1mA |
| LEAKAGE CURRENTS |  |  |  | V DD = +5.5 V,V SS = -5.5V |
| Source Off Leakage, I S (OFF) | ±0.005 ±0.2 |  | nA typ | Drain voltage (V D ) = ±4.5 V,V S =  4.5V |
|  |  | ±5 | nA max |  |
| Drain Off Leakage, I D (OFF) | ±0.005 |  | nA typ | V = ±4.5 V,V =  4.5V |
|  |  |  | nA max | D S |
| ChannelOn Leakage I D , I S (ON) | ±0.2 ±0.005 | ±5 | nA typ | V D =V S = ±4.5V |
|  | ±0.2 | ±5 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |
| Input HighVoltage,V INH |  | 2.4 | V min |  |
| LowVoltage,V INL |  | 0.8 | V max |  |
| Input |  |  |  |  |
| I INL or I INH |  |  |  |  |
|  | 0.005 |  | µA typ | Input voltage (V IN )=V INL orV INH |
|  |  | ±1 | µA max |  |
| Digital Input Capacitance, C IN | 2 |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| Transition Time, t TRANSITION | 80 |  | ns typ | Load resistance (R L )=300Ω,loadcapacitance (C L )=35pF |
|  | 115 | 165 | ns max | V S = 3V |
| EN OnTime, t ON (EN) | 80 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 115 | 165 | ns max | V S = 3V |
| EN Off Time, t OFF (EN) | 30 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 45 | 55 | ns max | V S = 3V |
| Break-Before-Make Time Delay, t BBM | 50 |  | ns typ | R L = 300 Ω, C L = 35 pF |
| Charge Injection | 2 | 10 | ns min pC typ | Source 1voltage (V S1 )=3V,source 2voltage (V S2 )=3V |
|  |  |  | pC max | V S = 0V, R S =0Ω |
|  | 4 |  |  | C L = 1 nF |
| Off Isolation | -90 |  | dB typ | R L = 50 Ω, C L = 5 pF, f=1MHz |
| Total Harmonic Distortion Plus Noise,THD+N | 0.025 |  | %typ | R L = 600 Ω, 2V p-p, f = 20 Hz to 20 kHz |
| -3 dB Bandwidth | 210 |  | MHz | R L = 50 Ω, C L = |
|  |  |  | typ | 5 pF |
| Source Capacitance, C S (OFF) | 4 |  | pF typ | f = 1MHz |
| Drain Capacitance, C D (OFF) | 23 |  | pF typ | f = 1MHz |
| C D , C S (ON) | 28 |  | pF typ | f = 1MHz |
| POWER REQUIREMENTS |  |  |  | V DD = +5.5 V,V SS = -5.5V |
| Positive Power Supply Current, I DD | 0.01 |  | µA typ | Digital inputs = 0V or 5.5V |
|  |  | 1 | µA max |  |
| Negative Power Supply Current, I SS | 0.01 |  | µA typ | Digital inputs = 0V or 5.5V |
|  |  | 1 | µA max |  |

## 5 V SINGLE SUPPLY

VDD = 5 V ± 10%, VSS = 0 V, GND = 0 V, unless otherwise noted.

## Table 2.

| Parameter | +25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0 toV DD | V | V DD = 4.5 V,V SS = 0V |
| On Resistance, R ON | 85 |  | Ωtyp | V S = 0V to 4.5 V, I S =1mA |
| On Resistance Match Between | 150 4.5 | 200 | Ωmax Ωtyp | V S = 3.5 V, I S =1mA |
| Channels, ∆R ON | 8 | 10 | Ωmax |  |
| On Resistance Flatness, R FLAT(ON) | 13 | 16 | Ωtyp | V DD = 5V,V SS = 0V,V S = 1.5V to 4V, I S =1mA |
| LEAKAGE CURRENTS |  |  |  | V DD = 5.5V |
| Source Off Leakage, I S (OFF) | ±0.005 |  | nA typ | V S = 1V/4.5 V,V D = 4.5V/1V |
| Drain Off Leakage, I D (OFF) | ±0.2 ±0.005 ±0.2 | ±5 ±5 | nA max nA typ nA max | V S = 1V/4.5 V,V D = 4.5V/1V |
| ChannelOn Leakage I D , I S (ON) | ±0.005 ±0.2 | ±5 | nA typ nA max | V S =V D = 1V or 4.5V |
| DIGITAL INPUTS |  |  |  |  |
| Input HighVoltage,V INH |  | 2.4 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | V max |  |
| Input Current |  |  |  |  |
| I INL or I INH | 0.005 |  |  |  |
|  |  | ±1 | µA typ µA max | V IN =V INL orV INH |
| Digital Input Capacitance, C IN | 2 |  |  |  |
|  |  |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| Transition Time, t TRANSITION | 120 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 200 | 300 | ns max | V S = 3V |
| EN OnTime, t ON (EN) | 120 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 190 | 280 | ns max | V S = 3V |
| EN Off Time, t OFF (EN) | 35 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 50 | 70 | ns max | V S = 3V |
| Break-Before-Make Time Delay, t BBM | 100 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 10 | ns min | V S1 =V S2 = 3V |
| Charge Injection | 0.5 |  | pC typ | V S = 2.5 V, R S = 0 Ω, C L = 1 nF |
|  | 1 |  | pC max |  |
| Off Isolation | -90 |  | dB typ | R L = 50 Ω, C L = 5 pF, f=1MHz |
| -3 dB Bandwidth | 180 |  | MHz typ | R L = 50 Ω, C L = 5 pF |
| Source Capacitance, C S (OFF) | 5 |  | pF typ | f = 1MHz |
| Capacitance, C D (OFF) | 29 |  | typ | f = 1MHz |
| Drain C D , C S (ON) | 30 |  | pF pF typ | f = 1MHz |
| POWER REQUIREMENTS |  |  |  | V DD = 5.5V |
| Positive Power Supply Current, I DD | 0.01 |  | µA typ | Digital inputs = 0V or 5.5V |
|  |  | 1 | µA max |  |

1  Guaranteed by design; not subject to production test.

## 2.7 V TO 3.6 V SINGLE SUPPLY

VDD = 2.7 to 3.6 V , VSS = 0 V , GND = 0 V , unless otherwise noted.

Table 3.

| Parameter | +25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0 toV DD |  | V DD = 2.7 V,V SS = 0V |
| On Resistance, R ON | 185 |  | V | V = 0V to 2.7 V, I = 0.1mA |
|  | 300 | 400 | Ωtyp Ωmax | S S |
| On Resistance Match Between | 2 |  | Ωtyp | V S = 1.5 V, I S = 0.1mA |
| Channels, ∆R |  |  |  |  |
| ON | 4.5 | 7 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  | V DD = 3.3V |
| Source Off Leakage, I S (OFF) | ±0.005 |  | nA typ | V S = 1V/3V,V D = 3V/1V |
|  | ±0.2 | ±5 | nA max |  |
| Drain Off Leakage, I D (OFF) | ±0.005 |  | nA typ | V S = 1V/3V,V D = 3V/1V |
|  | ±0.2 | ±5 | nA max |  |
| ChannelOn Leakage I D , I S (ON) | ±0.005 |  | nA typ | V S =V D = 1V or 3V |
|  | ±0.2 | ±5 | nA max |  |
| Input HighVoltage,V INH |  | 2.0 | V min |  |
| Input LowVoltage,V INL |  | 0.5 | V max |  |
| I INL or I INH | 0.005 |  |  |  |
|  |  |  | µA typ | V IN =V INL orV INH |
| C IN | 2 |  | pF typ |  |
|  |  | ±1 | µA max |  |
| Digital Input Capacitance, DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| Transition Time, t TRANSITION | 200 370 | 490 | ns typ | R L = 300 Ω, C L = 35 pF V S = 1.5V |
| EN OnTime, t ON (EN) | 230 |  | ns max ns typ | R L = 300 Ω, C L = 35 pF |
|  | 370 | 490 | ns max | V S = 1.5V |
| EN Off Time, t OFF (EN) | 50 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 80 | 110 | ns max | V S = 1.5V |
| Break-Before-Make Time Delay, BBM | 200 |  | ns typ | R L = 300 Ω, C L = 35 pF |
| t |  |  |  | V S1 =V S2 = 1.5V |
|  |  | 10 | ns min |  |
| Charge Injection | 1 |  | pC typ | V S = 1.5 V, R S = 0 Ω, C L = 1 nF |
|  | 2 |  | pC max |  |
| Off Isolation | -90 |  | dB typ | R L = 50 Ω, C L = 5 pF, f=1MHz |
| -3 dB Bandwidth | 160 |  | MHz typ | R L = 50 Ω, C L = 5 pF |
| Drain Capacitance, C D (OFF) | 29 |  | pF typ | f = 1MHz |
| C D , C S (ON) | 30 |  | pF typ | f = 1MHz |
| POWER REQUIREMENTS |  |  |  | V DD = 3.6V |
| Positive Power Supply Current, I DD | 0.01 |  | µA typ | Digital inputs = 0V or 3.6V |
|  |  | 1 | µA max |  |

1  Guaranteed by design; not subject to production test.

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 4.

| Parameter | Rating |
| - | - |
| V DD toV SS | 13V |
| V DD toGND | -0.3V to +13V |
| V SS toGND | +0.3V to -6.5V |
| Analog Inputs 1 | V SS - 0.3V toV DD + 0.3V |
| Digital Inputs 1 | GND-0.3V toV DD + 0.3V or 10 mA, whichever occurs first |
| Peak Current, Sx orD (Pulsed at 1 ms, 10% duty cycle max) | 40mA |
| Continuous Current, Sx orD | 20mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| θ JA Thermal Impedance 16-LeadTSSOP | 150.4°C/W |
| Lead Temperature, Soldering Vapor Phase (60 sec) Infrared (15 sec) | 215°C |
|  | 220°C |
| ESD (Human Body Model) | 4.0 kV |

1 Overvoltages at AX, EN, Sx, or D are clamped by internal diodes. Current must be limited to the maximum ratings.

## Table 5. Truth Table

| A2 | A1 | A0 | EN | Switch Condition |
| - | - | - | - | - |
| X 1 | X 1 | X 1 | 1 | None |
| 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | 0 | 2 |
| 0 | 1 | 0 | 0 | 3 |
| 0 | 1 | 1 | 0 | 4 |
| 1 | 0 | 0 | 0 | 5 |
| 1 | 0 | 1 | 0 | 6 |
| 1 | 1 | 0 | 0 | 7 |
| 1 | 1 | 1 | 0 | 8 |

1  X means don't care Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. 16-Lead TSSOP Pin Configuration

<!-- image -->

## Table 6. 16-Lead TSSOP Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 2, 4, 5, 12, 13, 14, 15 | S1 to S8 | Source Terminals. Can be an input or output. |
| 3 | D | Drain Terminal. Can be an input or output. |
| 6 | EN | Active Low Digital Input.When high, device is disabled and all switches are off.When low, Ax logic inputs determine on switch. |
| 7 | V SS | Most Negative Power Supply Potential. |
| 8 | GND | Ground (0 V) Reference. |
| 9, 10, 11 | A0 to A2 | Logic Control Inputs. |
| 16 | V DD | Most Positive Power Supply Potential. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. On Resistance vs. VD (VS) for Different Temperatures (Dual Supply)

<!-- image -->

Figure 4. On Resistance vs. VD (VS) for Different Temperatures (Single Supply)

<!-- image -->

Figure 5. On Resistance vs. VD (VS) for Different Temperatures (Single Supply)

Figure 6. Leakage Current vs. Temperature (Dual Supply)

<!-- image -->

Figure 7. Leakage Current vs. Temperature (Single Supply)

<!-- image -->

## Enhanced Product

Figure 8. tON/tOFF Time vs. Temperature (Dual Supply)

<!-- image -->

<!-- image -->

Figure 9. tON/tOFF Time vs. Temperature (Single Supply)

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG658TRUZ-EP | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADG658TRUZ-EP-RL7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-153-AB

Figure 10. 16-Lead Thin Shrink Small Outline Package [TSSOP] (RU-16)

Dimensions shown in millimeters

<!-- image -->