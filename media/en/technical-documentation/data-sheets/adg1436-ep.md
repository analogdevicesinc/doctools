<!-- lastmod 2018-08-16 -->
<!-- image -->

## Enhanced Product

## FEATURES

1.5 Ω on resistance 0.28 Ω on-resistance flatness 0.1 Ω on-resistance match between channels Continuous current per channel up to 260 mA Fully specified at +12 V, ±15 V, and ±5 V No VSS supply required 3 V logic-compatible inputs Rail-to-rail operation 16-lead TSSOP package

## APPLICATIONS

Automatic test equipment Data acquisition systems Battery-powered systems Sample-and-hold systems Audio signal routing Military communications Aviation

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range (-55°C to +125°C) Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Product change notification Qualification data available on request

## GENERAL DESCRIPTION

The ADG1436-EP is a monolithic complementary metal-oxide semiconductor (CMOS) device containing two independently selectable SPDT switches. Each switch conducts equally well in both directions when on and has an input signal range that extends to the supplies. In the off condition, signal levels up to the supplies are blocked. Both switches exhibit break-beforemake switching action for use in multiplexer applications.

The ADG1436-EP is designed on an i CMOS® process. i CMOS (industrial CMOS) is a modular manufacturing process combining high voltage CMOS and bipolar technologies. It enables the development of a wide range of high performance analog integrated circuits (ICs) capable of 33 V operation in a

## 1.5 Ω On Resistance, ±15 V/12 V/±5 V, i CMOS, Dual SPDT Switch

[ADG1436-EP](http://www.analog.com/ADG1436?doc=ADG1436-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

footprint that no previous generation of high voltage parts has been able to achieve. Unlike analog ICs using conventional CMOS processes, i CMOS components can tolerate high supply voltages while providing increased performance, dramatically lower power consumption, and reduced package size.

The on-resistance profile is very flat over the full analog input range, ensuring excellent linearity and low distortion when switching audio signals in military communication. i CMOS construction ensures ultralow power dissipation, making the part ideally suited for avionics and battery-powered instruments. Additional application and technical information can be found in the ADG1436 data sheet.

## [ADG1436-EP](http://www.analog.com/ADG1436?doc=ADG1436-EP.pdf)

## TABLE OF CONTENTS

Features .............................................................................................. 1

Applications  ....................................................................................... 1

Enhanced Product Features ............................................................ 1

Functional Block Diagram .............................................................. 1

General Description ......................................................................... 1

Revision History ............................................................................... 2

Specifications  ..................................................................................... 3

15 V Dual Supply  .......................................................................... 3

12 V Single Supply  ........................................................................ 4

## REVISION HISTORY

8/2018-Revision 0: Initial Version

## Enhanced Product

| 5V Dual Supply.............................................................................5 |
| - |
| Absolute Maximum Ratings ............................................................6 |
| Thermal Resistance.......................................................................6 |
| ESD Caution...................................................................................6 |
| Pin Configurations and Function Descriptions............................7 |
| Truth Table For Switches..............................................................7 |
| Typical Performance Characteristics ..............................................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |

## SPECIFICATIONS 15 V DUAL SUPPLY

VDD = 15 V ± 10%, VSS = -15 V ± 10%, GND = 0 V, unless otherwise noted.

## Table 1.

| Parameter | 25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | V DD to V SS | V |  |
| On Resistance, R ON | 1.5 |  | Ωtyp | V S = ±10 V, I S =-10mA |
|  | 1.8 | 2.6 | Ωmax | V DD = +13.5 V, V SS = -13.5 V |
| On-Resistance Match Between Channels, ∆R ON | 0.1 |  | Ωtyp Ωmax | V S = ±10 V, I S =-10mA |
| On-Resistance Flatness, R FLAT(ON) | 0.18 0.28 | 0.21 | Ωtyp | V S = ±10 V, I S =-10mA |
|  | 0.36 | 0.45 | Ωmax |  |
| Continuous Current Per Channel 1 | 260 | 100 | mAmax | V DD = +13.5 V, V SS = -13.5 V |
| LEAKAGE CURRENTS |  |  |  | V DD = +16.5 V, V SS = -16.5 V |
| Source Off Leakage, I S (Off) | ±0.04 |  | nA typ | V S = ±10 V, V S = ±10 V |
|  | ±0.55 | ±12.5 | nA max |  |
| Drain Off Leakage, I D (Off) | ±0.04 |  | nA typ | V S = ±10 V, V S = ±10 V |
| Channel On Leakage, I , I (On) | ±0.55 ±0.1 | ±12.5 | nA max nA typ | V = V = ±10 V |
|  | ±2 | ±35 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage, V INH |  | 2.0 | V min |  |
| Input Low Voltage, V INL |  | 0.8 | V max |  |
| Input Current, I INL or I INH | 0.005 |  | µA typ | V IN = V GND or V DD |
| Digital Input Capacitance, C IN | 3.5 | ±0.1 | µA max pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| Transition Time, t TRANSITION | 125 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 170 | 245 | ns max | V S = 10 V |
| Break-Before-Make Time Delay, t BBM | 20 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  |  | 10 | ns min | V S1 = V S2 = +10 V |
| Charge Injection | -20 |  | pC typ | V S = 0 V, R S = 0 Ω, C L = 1 nF |
| Off Isolation | -80 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz |
| Channel-to-Channel Crosstalk | -80 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz |
| Total Harmonic Distortion + Noise | 0.011 |  | %typ | R L = 110 Ω, 15 V p-p, f = 20 Hz to 20 |
| -3 dB Bandwidth | 110 |  | MHz typ | R L = 50 Ω, C L = 5 pF |
| Insertion Loss | -0.18 |  | dB typ | R L = 50 Ω, C L = 5 pF,f=1MHz |
| C S (Off) | 23 |  | pF typ | f = 1 MHz, V S = 0 V |
| C D (Off) | 50 |  | pF typ | f = 1 MHz, V S = 0 V |
| C D , C S (On) | 120 |  | pF typ | f = 1 MHz, V S = 0 V |
| POWER REQUIREMENTS |  |  |  | V DD = +16.5 V, V SS = -16.5 V |
| I DD | 0.001 |  | µA typ | Digital inputs = 0 V or V DD |
|  |  | 1 | µA max |  |
| I DD | 170 |  | µA typ | Digital input = 5 V |
| I SS |  |  |  | DD |
|  | 0.001 | 1.0 | µA typ | Digital inputs = 0 V, 5 V, or V |
| V DD /V SS |  | ±4.5/±16.5 | µA max V min/max | GND=0V |

1  Guaranteed by design, not subject to production test.

## 12 V SINGLE SUPPLY

VDD = 12 V ± 10%, VSS = 0 V, GND = 0 V, unless otherwise noted.

## Table 2.

| Parameter | 25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | 0V toV DD | V |  |
| On Resistance, R ON | 2.8 |  | Ωtyp | V S = 0V to 10V, I S = -10mA |
|  | 3.5 | 4.8 | Ωmax | V DD = 10.8 V,V SS = 0V |
| On-Resistance Match Between Channels, ∆R ON | 0.13 |  | Ωtyp | V S = 0V to 10V, I S = -10mA |
| On-Resistance Flatness, R FLAT(ON) | 0.21 | 0.25 | Ωmax Ωtyp | V S = 0V to 10V, I S = -10mA |
|  | 0.6 1.1 | 1.3 | Ωmax |  |
| Continuous Current Per Channel 1 | 240 | 100 | mAmax | V DD = 10.8 V,V SS = 0V |
| LEAKAGE CURRENTS |  |  |  | V DD = 13.2 V,V SS = 0V |
| Source Off Leakage, I S (Off) | ±0.04 |  | nA typ | V S = 1V/10V,V D = 10V/1V |
|  | ±0.55 | ±12.5 | nA max |  |
| Drain Off Leakage, I D (Off) | ±0.04 |  | nA typ | V S = 1V/10V,V D = 10V/1V |
| ChannelOn Leakage, I D , I S (On) | ±0.55 ±0.1 | ±12.5 | nA max |  |
|  |  |  | nA typ | V S =V D = 1V or 10V |
| DIGITAL INPUTS |  |  |  |  |
| Input HighVoltage,V INH |  | 2.0 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | V max |  |
| Input Current, I or I | 0.001 |  | µA typ | V IN =V GND orV DD |
| INL INH |  | ±0.1 | µA max |  |
| Digital Input Capacitance, C IN | 3.5 |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| Transition Time, t TRANSITION | 200 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 270 | 350 | ns max | V S = 8V |
| Break-Before-Make Time Delay, t BBM | 70 |  | ns typ | R L = 300 Ω, C L = 35 pF |
| Charge Injection | 30 |  | pC typ | V S = 6V, R S = 0 Ω, C L = 1 nF |
| Off Isolation | -80 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz |
| Channel-to-Channel Crosstalk | -80 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz |
| -3 dB Bandwidth | 78 |  | MHz typ | R L = 50 Ω, C L = 5 pF |
| Insertion Loss | -0.3 |  | dB typ | R L = 50 Ω, C L = 5 pF, f=1MHz |
| C S (Off) | 40 |  | pF typ | f = 1 MHz,V S = 6V |
| C D (Off) | 80 |  | pF typ | f = 1 MHz,V S = 6V |
| C D , C S (On) | 140 |  | pF typ | f = 1 MHz,V S = 6V |
| POWER REQUIREMENTS |  |  |  | V DD = 13.2V |
| I DD | 0.001 |  | µA typ | Digital inputs = 0V orV DD |
|  |  | 1.0 | µA max |  |
| I DD | 170 |  | µA typ | Digital inputs = 5V |
|  |  | 285 | µA max |  |
| V DD |  | 5/16.5 | V min/max | GND=0V,V SS = 0V |

1 Guaranteed by design, not subject to production test.

## 5 V DUAL SUPPLY

VDD = 5 V ± 10%, VSS = -5 V ± 10%, GND = 0 V, unless otherwise noted.

Table 3.

| Parameter | 25°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | V DD toV SS | V |  |
| On Resistance, R ON | 3.3 |  | Ωtyp | V S = ±4.5 V, I S =-10mA |
|  | 4 | 5.4 | Ωmax | V DD = +4.5 V,V SS = -4.5V |
| On-Resistance Match Between Channels, ∆R ON | 0.13 0.22 | 0.25 | Ωtyp Ωmax | V S = ±4.5 V, I S =-10mA |
| On-Resistance Flatness, R FLAT(ON) | 0.9 | 1.31 | Ωtyp Ωmax | V S = ±4.5 V, I S =-10mA |
| Continuous Current Per Channel 1 | 1.1 240 | 100 | mAmax | V DD = +4.5 V,V SS = -4. 5V |
| LEAKAGE CURRENTS |  |  |  | V DD = +5.5 V,V SS = -5.5V |
| Source Off Leakage, I S (Off) | ±0.03 |  | nA typ |  |
|  | ±0.2 | ±12.5 | nA max | V S = ±4.5 V,V D = ∓ 4.5V |
| Drain Off Leakage, I D (Off) | ±0.03 |  | nA typ | V S = ±4.5 V,V D = ∓ 4.5V |
| ChannelOn Leakage, I D , I S (On) | ±0.2 ±0.05 | ±12.5 | nA max nA typ |  |
|  | ±0.25 | ±35 | nA max | V S =V D = ±4.5V |
| DIGITAL INPUTS |  |  |  |  |
| Input HighVoltage,V INH |  | 2.0 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | V max |  |
| Input Current, I INL or I INH | 0.001 |  | µA typ | V IN =V GND orV DD |
| Digital Input Capacitance, C IN | 3.5 | ±0.1 | µA max pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| Transition Time, t TRANSITION | 310 |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 445 | 565 | ns max | V S = 3V |
| Break-Before-Make Time Delay, t BBM |  | 10 | ns min | V S1 =V S2 = 3V |
| Charge Injection | 30 |  | pC typ | V S = 0V, R S = 0 Ω, C L = 1 nF |
| Off Isolation | -80 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz 100 kHz |
| Channel-to-Channel Crosstalk | -80 |  | dB typ | R L = 50 Ω, C L = 5 pF, f = |
| Total Harmonic Distortion + Noise | 0.03 |  | %typ | R L = 110 Ω, 2.5V pp, f = 20 Hz to 20 |
| -3 dB Bandwidth | 85 |  | MHz typ | R L = 50 Ω, C L = 5 pF |
| Insertion Loss | -0.28 |  | dB typ | R L = 50 Ω, C L = 5 pF, f=1MHz |
| C S (Off) | 33 |  | pF typ | V S = 0V, f = 1MHz |
| C D (Off) | 65 |  | pF typ | V S = 0V, f = 1MHz |
| POWER REQUIREMENTS |  |  |  | V DD = +5.5 V,V SS = -5.5V |
| I DD | 0.001 |  | µA typ | Digital inputs = 0V orV DD |
| I SS | 0.001 | 1.0 | µA max µA typ | Digital inputs = 0V orV DD |
| V DD /V SS |  | 1.0 ±4.5/±16.5 | µA max V min/max | GND=0V |

1  Guaranteed by design, not subject to production test.

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 4.

| Parameter | Ratings |
| - | - |
| V DD toV SS | 35V |
| V DD toGND | -0.3V to +25V |
| V SS toGND | +0.3V to -25V |
| Analog Inputs 1 | V SS - 0.3V toV DD + 0.3V or 30 mA, whichever occurs first |
| Digital Inputs 1 | GND-0.3V toV DD + 0.3V or 30 mA, whichever occurs first |
| Peak Current, S orD | 600 mA(pulsed at 1 ms, 10% duty cycle maximum) |
| Continuous Power Dissipation 2 | See Figure 2 |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Reflow Soldering Peak Temperature, Pb-Free | 260(+0/-5)°C |

- 1  Overvoltages at IN, S, and D are clamped by internal diodes. Current must be limited to the maximum ratings given.

2  Calculated based on Table 3 model.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

Thermal performance is directly linked to printed circuit board (PCB) design and operating environment. Careful attention to PCB thermal design is required.

θJA is the natural convection junction to ambient thermal resistance measured in a one cubic foot sealed enclosure.

## Table 5. Thermal Resistance

| PackageType 1 | θ JA | Unit |
| - | - | - |
| RU-16 | 112 | °C/W |

1  Thermal impedance simulated values are based on a JEDEC 2S2P thermal test board. See JEDEC JESD-51.

Figure 2. Maximum Power Dissipation vs. Ambient Temperature

<!-- image -->

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

## Table 6. Pin Function Descriptions

| Pin No. | Mnemonic | Function |
| - | - | - |
| 1 | IN1 | Logic Control Input. |
| 2 | S1A | Source Terminal. Can be an input or output. |
| 3 | D1 | Drain Terminal. Can be an input or output. |
| 4 | S1B | Source Terminal. Can be an input or output. |
| 5 | V SS | Most Negative Power Supply Potential. |
| 6 | GND | Ground (0 V) Reference. |
| 7, 8, 14 to 16 | NC | No Connect. |
| 9 | IN2 | Logic Control Input. |
| 10 | S2A | Source Terminal. Can be an input or output. |
| 11 | D2 | Drain Terminal. Can be an input or output. |
| 12 | S2B | Source Terminal. Can be an input or output. |
| 13 | V DD | Most Positive Power Supply Potential. |

## TRUTH TABLE FOR SWITCHES

## Table 7. Truth Table

| INx | SxA | SxB |
| - | - | - |
| 0 | Off | On |
| 1 | On | Off |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. On Resistance vs. VS or VD for Different Temperatures, 15 V Dual Supply

<!-- image -->

Figure 5. On Resistance vs. VS or VD for Different Temperatures, 5 V Dual Supply

Figure 6. On Resistance vs. VS or VD for Different Temperatures, Single Supply

<!-- image -->

Figure 7. Transition Time vs. Temperature

<!-- image -->

<!-- image -->

Figure 8. Leakage Currents vs. Temperature, 5 V Dual Supply

Figure 9. Leakage Currents vs. Temperature, 12 V Single Supply

<!-- image -->

Figure 10. Leakage Currents vs. Temperature, 15 V Dual Supply

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG1436TRUZ-EP | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADG1436TRUZ-EPR7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-153-AB

Figure 11. 16-Lead Thin Shrink Small Outline Package [TSSOP]

(RU-16)

Dimensions shown in millimeters

<!-- image -->