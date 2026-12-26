<!-- lastmod 2018-05-15 -->
<!-- image -->

## Enhanced Product

## FEATURES

1 pF off capacitance 2.6 pF on capacitance &lt;1 pC charge injection 33 V supply range 120 Ω on resistance Fully specified at ±15 V, +12 V No VL supply required 3 V logic-compatible inputs Rail-to-rail operation 16-lead TSSOP

Typical power consumption: &lt;0.03 µW

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard)

Military temperature range: -55°C to +125°C Controlled manufacturing baseline 1 assembly/test site 1 fabrication site Product change notification

Qualification data available on request

## APPLICATIONS

Automatic test equipment Data acquisition systems Battery-powered systems Sample-and-hold systems Audio signal routing Video signal routing Communication systems

## GENERAL DESCRIPTION

The ADG1212-EP is a monolithic complementary metal-oxide semiconductor (CMOS) device containing four independently selectable switches designed on an i CMOS® (industrial CMOS) process. i CMOS is a modular manufacturing process combining high voltage CMOS and bipolar technologies. It enables the development of a wide range of high performance analog ICs capable of 33 V operation in a footprint that no previous generation of high voltage parts has been able to achieve. Unlike analog ICs using conventional CMOS processes, i CMOS components can tolerate high supply voltages while providing increased performance, dramatically lower power consumption, and reduced package size.

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADG1212-EP.pdf&product=ADG1212-EP&rev=B)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## Low Capacitance, Low Charge Injection, ±15 V/+12 V i CMOS Quad SPST Switches

[ADG1212-EP](http://www.analog.com/ADG1212?doc=ADG1212-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The ultralow capacitance and charge injection of this switch makes it an ideal solution for data acquisition and sample-andhold applications, where low glitch and fast settling are required. Fast switching speed coupled with high signal bandwidth makes the part suitable for video signal switching.

i CMOS construction ensures ultralow power dissipation, making the part ideally suited for portable and battery-powered instruments.

The ADG1212-EP contains four independent single-pole/ single-throw (SPST) switches. Each switch conducts equally well in both directions when on and has an input signal range that extends to the supplies. In the off condition, signal levels up to the supplies are blocked.

Additional application and technical information can be found in the ADG1212 data sheet.

## PRODUCT HIGHLIGHTS

1. Ultralow capacitance.
2. &lt;1 pC charge injection.
3. 3 V logic compatible digital inputs: VIH = 2.0 V , VIL = 0.8 V .
4. No VL logic power supply required.
5. Ultralow power dissipation: &lt;0.03 µW .
6. 16-lead TSSOP package.

## ADG1212-EP

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Dual Supply................................................................................... 3 |
| REVISION HISTORY |
| 5/2018-Rev. Ato Rev. B Change to Enhanced Product Features Section ........................... 1 Changes to Ordering Guide.......................................................... 11 |
| 7/2012-Rev. 0 to Rev.A Changed Operating Temperature Range from -40°C to +125°C to -55°C to +125°C; Table 3............................................................ 5 |

## 11/2011-Revision 0: Initial Version

| Single Supply..................................................................................4 |
| - |
| Absolute Maximum Ratings ............................................................5 |
| ESD Caution...................................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Typical Performance Characteristics ..............................................7 |
| Test Circuits........................................................................................9 |
| Outline Dimensions....................................................................... 11 |
| Ordering Guide .......................................................................... 11 |

## SPECIFICATIONS

## DUAL SUPPLY

VDD = 15 V ± 10%, VSS = -15 V ± 10%, GND = 0 V , unless otherwise noted.

Table 1.

| Parameter | 25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range |  |  | V DD toV SS | V |  |
| On Resistance (R ON ) | 120 190 | 230 | 260 | Ωtyp Ωmax | V S = ±10 V, I S = -1 mA; see Figure 15 V DD = +13.5 V,V SS = -13.5V |
| On Resistance Match Between Channels (∆R ON ) | 2.5 6 | 10 | 11 | Ωtyp Ωmax | V S = ±10 V, I S =-1mA |
| On Resistance Flatness (R FLAT(ON) ) | 20 57 | 72 | 79 | Ωtyp Ωmax | V S = -5V/0 V/+5 V; I S =-1mA |
| LEAKAGE CURRENTS |  |  |  |  | V DD = +16.5 V,V SS = -16.5V |
| Source Off Leakage, I S (Off) | ±0.02 ±0.1 | ±0.6 | ±1 | nA typ nA max | V S = ±10 V,V D = ±10 V; see Figure 11 |
| Drain Off Leakage, I D (Off) | ±0.02 ±0.1 | ±0.6 | ±1 | nA typ nA max | V S = ±10 V,V D = ±10 V; see Figure 11 |
| Channel On Leakage, I D , I S (On) | ±0.02 ±0.1 | ±0.6 | ±1 | nA typ nA max | V S =V D = ±10V; see Figure 12 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH INL |  |  | 2.0 | V min |  |
| Input LowVoltage,V | 0.005 |  | 0.8 | V max | V =V orV |
| Input Current, I INL or I INH |  |  | ±0.1 | µA typ µA max | IN INL INH |
| Digital Input Capacitance, C IN | 2.5 |  |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 65 80 | 95 | 110 | ns typ ns max | R L = 300 Ω, C L = 35 pF V S = 10 V; see Figure 18 |
| t OFF | 80 100 | 115 | 135 | ns typ ns max | R L = 300 Ω, C L = 35 pF V S = 10 V; see Figure 18 |
| Charge Injection | -0.3 |  |  | pC typ | V S = 0 V, R S = 0 Ω, C L = 1 nF; see Figure 19 |
| Off Isolation | 80 |  |  | dBtyp | R L =50Ω,C L =5pF, f=1MHz;seeFigure13 |
| Channel-to-Channel Crosstalk | 90 |  |  | dBtyp | R L =50Ω,C L =5pF, f=1MHz;seeFigure14 |
| Total Harmonic Distortion + Noise | 0.15 |  |  | %typ | R L = 10 kΩ, 5V rms, f = 20 Hz to 20 kHz; see Figure 17 |
| -3 dB Bandwidth C S (Off) | 1000 0.9 1.1 |  |  | MHz typ pF typ pF max | R L = 50 Ω, C L = 5 pF; see Figure 16 V S = 0 V, f = 1 MHz V S = 0 V, f = 1 MHz |
| C D (Off) | 1 1.2 |  |  | pF typ pF max | V S = 0 V, f = 1 MHz V S = 0 V, f = 1 MHz |
| C D , C S (On) | 2.6 |  |  | pF typ | V S = 0 V, f = 1 MHz |
|  | 3 |  |  | pF max | V S = 0 V, f = 1 MHz |
| POWER REQUIREMENTS |  |  |  |  | V DD = +16.5 V,V SS = -16.5V |
| I DD | 0.001 |  |  | µA typ | Digital inputs = 0V orV DD |
| I DD | 220 |  | 1.0 420 | µA max µA typ µA max | Digital inputs = 5V |
| I SS | 0.001 |  | 1.0 | µA typ µA max | Digital inputs = 0V orV DD |
| I SS | 0.001 |  | 1.0 | µA typ µA max | Digital inputs = 5V |

## SINGLE SUPPLY

VDD = 12 V ± 10%, VSS = 0 V , GND = 0 V , unless otherwise noted.

Table 2.

| Parameter | 25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range |  |  | 0V toV DD | V |  |
| On Resistance (R ON ) | 300 | 567 | 625 | Ωtyp | V S = 0V to 10 V, I S = -1 mA; see Figure 15 |
| On Resistance Match Between Channels (∆R ON ) | 475 4.5 12 | 26 | 27 | Ωmax Ωtyp Ωmax Ωtyp | V DD = 10.8 V,V SS = 0V V S = 0V to 10 V, I S =-1mA |
| On Resistance Flatness (R FLAT(ON) ) LEAKAGE CURRENTS | 60 |  |  |  | V S = 3 V/6 V/9 V, I S =-1mA V DD = 13.2 V,V SS = 0V |
| Source Off Leakage, I S (Off) | ±0.02 ±0.1 | ±0.6 | ±1 | nA typ nA max | V S = 1 V/10 V,V D = 10 V/1 V; see Figure 11 |
| Drain Off Leakage, I D (Off) | ±0.02 ±0.1 | ±0.6 | ±1 | nA typ nA max | V S = 1 V/10 V,V D = 10 V/1 V; see Figure 11 |
| Channel On Leakage, I D , I S (On) | ±0.02 ±0.1 | ±0.6 | ±1 | nA typ nA max | V S =V D = 1V or 10 V; see Figure 12 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH |  |  | 2.0 | min |  |
| Input LowVoltage,V |  |  |  | V |  |
| INL | 0.001 |  | 0.8 | V max |  |
| Input Current, I INL or I INH |  |  | ±0.1 | µA typ µA max | V IN =V INL orV INH |
| Digital Input Capacitance, C IN | 3 |  |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 80 105 | 125 | 140 | ns typ ns max | R L = 300 Ω, C L = 35 pF V S = 8 V; see Figure 18 |
| t OFF | 90 |  | 165 | ns typ | R L = 300 Ω, C L = 35 pF |
| Charge Injection | 115 0 | 140 |  | ns max pC typ | V S = 8 V; see Figure 18 V S = 6 V, R S = 0 Ω, C L = 1 nF; see Figure 19 |
| Off Isolation | 80 |  |  | dB typ | R L =50 Ω,C L =5pF, f=1MHz;seeFigure 13 |
| Channel-to-Channel Crosstalk -3 dB Bandwidth | 90 900 |  |  | dB typ MHz typ | R L =50 Ω,C L =5pF, f=1MHz;seeFigure 14 R L = 50 Ω, C L = 5 pF; see Figure 16 |
| C S (Off) | 1.2 |  |  | pF typ | V S = 6 V, f = 1 MHz |
| C D (Off) | 1.4 1.3 |  |  | pF max pF typ | V S = 6 V, f = 1 MHz |
|  | 1.5 |  |  | pF max | V S = 6 V, f = 1 MHz V = 6 V, f = 1 MHz |
| C D , C S (On) | 3.2 |  |  |  | S V S = 6 V, f = 1 MHz |
|  |  |  |  | pF typ |  |
|  |  |  |  | pF | V S = 6 V, f = 1 MHz |
|  | 3.9 |  |  | max |  |
| POWER REQUIREMENTS |  |  |  |  | V DD = 13.2V |
| I DD | 0.001 |  |  | µA typ | Digital inputs = 0V orV DD |
| I DD | 220 |  |  | µA typ |  |
|  |  |  | 420 | µA max | Digital inputs = 5V |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toV SS | 35V |
| V DD toGND | -0.3V to +25V |
| V SS toGND | +0.3V to -25V |
| Analog Inputs 1 | V SS -0.3VtoV DD +0.3V or 30 mA, whichever occurs first |
| Digital Inputs 1 | GND-0.3V to V DD + 0.3V or 30 mA, whichever occurs first |
| Peak Current, S orD | 100 mA(pulsedat 1ms,10% duty cycle maximum) |
| Continuous Current per Channel,SorD | 25mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| 16-Lead TSSOP, θ JA Thermal Impedance (4-Layer Board) | 112°C/W |
| Lead Temperature, Soldering | As per JEDEC J-STD-020 |

1 Overvoltages at IN, S, or D are clamped by internal diodes. Current should be limited to the maximum ratings given.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Only one absolute maximum rating may be applied at any one time.

## Table 4. ADG1212-EP Truth Table

| ADG1212-EP INx | Switch Condition |
| - | - |
| 1 | On |
| 0 | Off |

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | IN1 | Logic Control Input. |
| 2 | D1 | Drain Terminal. This pin can be an input or output. |
| 3 | S1 | Source Terminal. This pin can be an input or output. |
| 4 | V SS | Most Negative Power Supply Potential. |
| 5 | GND | Ground (0 V) Reference. |
| 6 | S4 | Source Terminal. This pin can be an input or output. |
| 7 | D4 | Drain Terminal. This pin can be an input or output. |
| 8 | IN4 | Logic Control Input. |
| 9 | IN3 | Logic Control Input. |
| 10 | D3 | Drain Terminal. This pin can be an input or output. |
| 11 | S3 | Source Terminal. This pin can be an input or output. |
| 12 | NC | No Connection. |
| 13 | V DD | Most Positive Power Supply Potential. |
| 14 | S2 | Source Terminal. This pin can be an input or output. |
| 15 | D2 | Drain Terminal. This pin can be an input or output. |
| 16 | IN2 | Logic Control Input. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. On Resistance as a Function of VD (VS) for Dual Supply

<!-- image -->

Figure 4. On Resistance as a Function of VD (VS) for Dual Supply

<!-- image -->

Figure 5. On Resistance as a Function of VD (VS) for Single Supply

<!-- image -->

Figure 6. On Resistance as a Function of VD (VS) for Different Temperatures, Dual Supply

Figure 7. On Resistance as a Function of VD (VS) for Different Temperatures, Single Supply

<!-- image -->

Figure 8. Leakage Currents as a Function of Temperature, Dual Supply

<!-- image -->

Figure 9. Leakage Currents as a Function of Temperature, Single Supply

<!-- image -->

Figure 10. tON/tOFF Times vs. Temperature

<!-- image -->

## TEST CIRCUITS

<!-- image -->

<!-- image -->

Figure 12. On Leakage

<!-- image -->

Figure 13. Off Isolation

<!-- image -->

Figure 14. Channel-to-Channel Crosstalk

<!-- image -->

Figure 15. On Resistance

Figure 16. Bandwidth

<!-- image -->

Figure 17. THD + Noise

<!-- image -->

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-153-AB

Figure 20. 16-Lead Thin Shrink Small Outline Package [TSSOP] (RU-16) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG1212SRU-EP-RL7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADG1212SRUZ-EP-RL7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |

ADG1212-EP

NOTES

<!-- image -->