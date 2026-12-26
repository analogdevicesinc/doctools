<!-- lastmod 2016-10-27 -->
<!-- image -->

## Enhanced  Product

## FEATURES

1 pC charge injection ±0.1 nA  maximum  at 25°C leakage currents 85 Ω on  resistance Rail-to-rail switching  operation Fast switching  times 16-lead TSSOP Typical power consumption:  ≤11 nW TTL-/CMOS-compatible inputs VSS to VDD analog  signal range ±2.7 V to ±5.5 V dual supply operation 2.7 V to 5.5 V single-supply  operation Fully specified at ±5 V, 3 V, and 5 V

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications

(AQEC standard) Military  temperature range: -55°C to +125°C Controlled manufacturing  baseline 1 assembly site 1 test site 1 fabrication site

Enhanced product change notification Qualification  data available on request

## APPLICATIONS

Automatic  test equipment Data acquisition  systems Battery-powered systems Communications  systems Sample-and-hold systems Audio signal  routing Relay replacement Avionics

## GENERAL DESCRIPTION

The ADG613-EP is a monolithic CMOS device containing four independently selectable switches. This switch offers ultralow charge injection of 1 pC over the full input signal range and typical leakage currents of 0.01 nA at 25°C.

The device is fully specified for ±5 V , 5 V , and 3 V supplies. It contains four independent single-pole, single-throw (SPST) switches. The ADG613-EP contains two switches with digital control logic that turns on with logic low and two switches in which the logic is inverted.

Each switch conducts equally well in both directions when on and has an input signal range that extends to the supplies. The

Rev. A

[Document  Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADG613-EP.pdf&product=ADG613-EP&rev=A)

I n f o r m a t i o n fur ni s h e d by Anal og Devi ce s i s bel i e v e d to be accura t e and r e l i abl e . However , no r e s p o n s i b i l i t y i s as s u m e d by  A na l og Devi ce s for i t s us e , nor  for any  i nfr i n g e m e n t s of  pa t e nt s   or   ot h e r r i g h t s of  t hi r d parti e s tha t may  re s ul t fr om  i t s us e . Speci fi ca t i o n s   s u b j e c t   t o   c h a n g e   w i t h o u t   n o t i c e .   N o l i ce ns e i s gra nt e d by i m p l i c a t i o n or  ot he r w i s e under  a ny   pa t e nt or  pa t e nt r i g h t s of  A na l og Devi ce s . Tr a d e m a r ks and re gi s t e re d tr a d e m a r ks ar e   t h e   p r o p e r t y of t he i r r e s p e c t i v e owners .

## 1 pC Charge Injection, 100 pA Leakage, CMOS, ±5 V/5 V/3 V, Quad SPST Switches

[ADG613-EP](http://www.analog.com/adg613?doc=adg613-ep.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

ADG613-EP exhibits break-before-make switching action.

The ADG613-EP is available in a small, 16-lead TSSOP package.

The ADG613-EP is also a TTL-compatible device.

Additional application and technical information can be found in the ADG613 data sheet.

## PRODUCT HIGHLIGHTS

1. Ultralow charge injection (1 pC typically).
2. Dual ±2.7 V to ±5.5 V or single 2.7 V to 5.5 V operation.
3. Temperature range: -55°C to +125°C.
4. Small, 16-lead TSSOP .

## ADG613-EP

## TABLE OF CONTENTS

| Features .....................................................................................1 |
| - |
| Enhanced Product Features.......................................................1 |
| Applications...............................................................................1 |
| Functional Block Diagram.........................................................1 |
| General Description ..................................................................1 |
| Product Highlights....................................................................1 |
| Revision History........................................................................2 |
| Specifications.............................................................................3 |
| Dual-Supply Operation..........................................................3 |

## REVISION HISTORY

10/2016-Rev. 0 to Rev. A

Changes to Features Section and Enhanced Product

Features Section.........................................................................1

6/2016-Revision 0: Initial Revision

| Single-Supply Operation........................................................4 |
| - |
| Absolute Maximum Ratings......................................................6 |
| ESD Caution..........................................................................6 |
| Pin Configuration and Function Descriptions..........................7 |
| Typical Performance Characteristics .........................................8 |
| Test Circuits ............................................................................10 |
| Outline Dimensions................................................................12 |
| Ordering Guide...................................................................12 |

## SPECIFICATIONS DUAL-SUPPLY OPERATION

VDD = 5 V ± 10%, VSS = -5 V ± 10%, GND = 0 V , unless otherwise noted. VS is the source voltage. VD is the drain voltage.

## Table 1.

| Parameter | 25°C | -55°C to+125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOGSWITCH |  |  |  |  |
| Analog Signal Range |  | V SS toV DD | V |  |
| OnResistance,R ON | 85 |  | Ωtyp | V S = ±3 V, I S = -1 mA;seeFigure14 |
| On-Resistance Match Between Channels,∆R ON | 115 2 | 160 | Ωmax Ωtyp | V S = ±3 V, I S = -1 mA;seeFigure14 V S = ±3 V, I S =-1mA |
| On-Resistance Flatness,R FLAT(ON) | 4 25 | 6.5 | Ωmax Ωtyp | V S = ±3 V, I S =-1mA V S = ±3 V, I S =-1mA |
| LEAKAGECURRENTS | 40 | 60 |  | V S = ±3 V, I S =-1mA |
|  |  |  | Ωmax |  |
|  |  |  |  | V DD = +5.5 V,V SS = -5.5 V |
| Source Off Leakage, I S(OFF) | ±0.01 | ±2 | nA typ nA max | V D = ±4.5 V,V S = +4.5 V; see Figure15 |
|  | ±0.1 |  | nA typ nA max | V D = ±4.5 V,V S = +4.5 V; see Figure15 V D = ±4.5 V,V S = +4.5 V; see Figure15 |
| Drain Off Leakage, I D(OFF) | ±0.01 ±0.1 | ±2 |  | V D = ±4.5 V,V S = +4.5 V; see Figure15 V D = V S = ±4.5 V; see Figure16 |
| Channel OnLeakage,I D(ON) , I S(ON) | ±0.01 |  | nA typ nA max | V D = V S = ±4.5 V; see Figure16 |
|  | ±0.1 | ±6 |  |  |
| DIGITALINPUTS |  |  |  |  |
| Input High Voltage,V INH Input LowVoltage,V INL Input Current, I INL or I INH | 0.005 | 2.4 0.8 ±0.1 | Vmin Vmax μA typ μA max | V IN = V INL or V INH V IN = V INL or V INH |
| Digital Input Capacitance,C IN | 2 |  | pFtyp |  |
| DYNAMICCHARACTERISTICS 1 |  |  |  |  |
| Delay fromDigital ControlInput andOutput Switching On,t ON | 45 | 90 | nstyp | R L = 300Ω,C L =35pF,V S =3.0V; see Figure17 |
| Delay fromDigital ControlInput andOutput | 65 25 |  | nsmax nstyp | R L = 300Ω,C L =35pF,V S =3.0V; see Figure17 R L = 300Ω,C L =35pF,V S =3.0V; see Figure17 |
| Switching Off, t OFF Break-Before-MakeTimeDelay, t | 40 | 50 | nsmax | R L = 300Ω,C L =35pF,V S =3.0V; see Figure17 R L = 300Ω,C L =35pF,V S1 =V S2 =3.0V; |
| BBM | 15 | 10 | nstyp nsmin | seeFigure18 R L = 300Ω,C L =35pF,V S1 =V S2 =3.0V; seeFigure18 |
| Charge Injection | -0.5 |  | pCtyp | V S = 0 V,R S = 0 Ω,C L = 1 nF; see Figure 19 |
| Off Isolation | -65 |  | dB typ | R L = 50 Ω,C L = 5pF,f=10MHz;seeFigure20 |
| Channel to Channel Crosstalk | -90 |  | dB typ | R L = 50 Ω,C L = 5pF,f=10MHz;seeFigure21 |
| -3 dB Bandwidth | 680 |  | MHz typ | R L = 50 Ω,C L = 5 pF; see Figure22 |
| Off Switch Source Capacitance,C S(OFF) | 5 |  | pFtyp | f= 1 MHz |
| Off Switch Drain Capacitance,C D(OFF) |  |  | pFtyp |  |
| OnSwitchCapacitance,C ,C S(ON) | 5 |  |  | f= 1 MHz |
| D(ON) | 5 |  | pFtyp | f= 1 MHz |
| POWERREQUIREMENTS |  |  |  | V DD = +5.5 V,V SS = -5.5 V |
| Positive Supply Current, I DD | 0.001 | 1.0 | μA typ μA max | Digital inputs= 0 Vor5.5 V Digital inputs= 0 Vor5.5 V |
| Negative Supply Current, I SS | 0.001 |  | μA typ μA max | Digital inputs= 0 Vor5.5 V |
| V DD /V SS |  | 1.0 ±2.7 | Vmin | Digital inputs= 0 Vor5.5 V |
|  |  | ±5.5 | Vmax |  |
| Power Consumption | 11 11 |  | nWtyp µWmax |  |

1  Guaranteed by design; not subject to production  test.

## SINGLE-SUPPLY OPERATION

VDD = 5 V ± 10%, VSS = 0 V , GND = 0 V , unless otherwise noted. VS is the source voltage. VD is the drain voltage.

## Table 2.

| Parameter | 25°C | -55°C to+125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOGSWITCH |  |  |  |  |
| Analog Signal Range |  | 0 toV DD | V |  |
| OnResistance, R ON | 210 |  | Ωtyp | V S = 3.5 V, I S = -1 mA; see Figure 14 |
|  | 290 | 380 | Ωmax | V S = 3.5 V, I S = -1 mA; see Figure 14 |
| On-Resistance Match BetweenChannels, ∆R | 3 |  | Ωtyp | V S = 3.5 V, I S =-1mA |
|  | 10 | 13 | Ωmax | V S = 3.5 V, I S =-1mA |
| LEAKAGE CURRENTS |  |  |  | V DD = 5.5 V |
| Source Off Leakage, I S(OFF) | ±0.01 |  | nA typ | V S = 1 V or 4.5 V, V D = 4.5 Vor 1 V; see Figure 15 |
|  | ±0.1 | ±2 | nA max | V S = 1 V or 4.5 V, V D = 4.5 Vor 1 V; see Figure 15 |
| Drain Off Leakage, I D(OFF) | ±0.01 |  | nA typ | V S = 1 V or 4.5 V, V D = 4.5 Vor 1 V; see Figure 15 |
|  | ±0.1 | ±2 | nA max | V S = 1 V or 4.5 V, V D = 4.5 Vor 1 V; see Figure 15 |
| Channel On Leakage, I D(ON) , I S(ON) | ±0.01 |  | nA typ | V S = V D = 1 Vor 4.5 V; see Figure 16 |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.4 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | max |  |
|  |  |  | V | V IN = V INL or V INH |
| Input Current, I INL or I INH | 0.005 | ±0.1 | μA typ | V IN = V INL or V INH |
| Digital Input Capacitance, C IN | 2 |  | μA max pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| t ON | 70 |  | ns typ | R L = 300 Ω,C L = 35 pF, V S = 3.0 V; see Figure 17 |
|  | 100 | 150 | ns max | R L = 300 Ω,C L = 35 pF, V S = 3.0 V; see Figure 17 |
| t OFF | 25 |  | ns typ | R L = 300 Ω,C L = 35 pF, V S = 3.0 V; see Figure 17 R L = 300 Ω,C L = 35 pF, V S = 3.0 V; see Figure 17 |
|  | 40 25 | 50 | ns max ns typ | R L = 300 Ω,C L = 35pF,V S1 =V S2 =3.0V;seeFigure18 |
| Break-Before-MakeTimeDelay, t BBM |  | 10 | ns min | R L = 300 Ω,C L = 35pF,V S1 =V S2 =3.0V;seeFigure18 |
| Charge Injection | 1 |  | pC typ | V S = 0 V, R S = 0 Ω, C L = 1 nF; see Figure 19 |
| Off Isolation | -62 |  | dB typ | R L = 50 Ω,C L = 5 pF, f = 10 MHz; see Figure 20 |
| Channel to Channel Crosstalk | -90 |  | dB typ | R L = 50 Ω,C L = 5 pF, f = 10 MHz; see Figure 21 |
| -3 dB Bandwidth | 680 |  | MHz typ | R L = 50 Ω,C L = 5 pF; see Figure 22 |
| C S(OFF) | 5 |  | pF typ | f = 1 MHz |
| C D(OFF) | 5 |  | pF typ | f = 1 MHz |
| C D(ON) ,C S(ON) | 5 |  | pF typ | f = 1 MHz |
| POWER REQUIREMENTS |  |  |  | V DD = 5.5 V |
| I DD | 0.001 |  | μA typ | Digital inputs = 0 V or 5.5 V |
|  |  | 1.0 | μA max | Digital inputs = 0 V or 5.5 V |
| V DD |  | 2.7 5.5 | V min V max |  |
| Power Consumption | 5.5 |  | nW typ |  |
|  | 5.5 |  | µW max |  |

VDD = 3 V ± 10%, VSS = 0 V , GND = 0 V , unless otherwise noted. VS is the source voltage. VD is the drain voltage.

Table 3.

| Parameter | 25°C | -55°C to+125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOGSWITCH |  |  |  |  |
| Analog Signal Range |  | 0 toV DD | V |  |
| OnResistance, R ON | 380 | 460 | Ωtyp | V S = 1.5 V, I S = -1 mA; see Figure 14 |
| LEAKAGE CURRENTS |  |  |  | V DD = 3.3 V |
| Source Off Leakage, I S(OFF) | ±0.01 |  | nA typ | V S = 1 V or 3 V, V D = 3 Vor 1 V; see Figure 15 |
|  | ±0.1 | ±2 | nA max | V S = 1 V or 3 V, V D = 3 Vor 1 V; see Figure 15 |
| Drain Off Leakage, I D(OFF) |  |  |  |  |
|  | ±0.01 |  | nA typ | V S = 1 V or 3 V, V D = 3 Vor 1 V; see Figure 15 |
|  | ±0.1 | ±2 | nA max | V S = 1 V or 3 V, V D = 3 Vor 1 V; see Figure 15 |
| Channel On Leakage, I D(ON) , I S(ON) | ±0.01 | ±6 | nA typ | V S = V D = 1 Vor 3 V; see Figure 16 |
|  | ±0.1 |  | nA max | V S = V D = 1 Vor 3 V; see Figure 16 |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH |  | 2.0 | V min |  |
| Input LowVoltage,V INL |  |  | max |  |
|  |  | 0.8 | V |  |
| Input Current, I INL or I INH | 0.005 |  | μA typ | V IN = V INL or V INH |
|  |  | ±0.1 | μA max | V IN = V INL or V INH |
| Input Capacitance, C IN | 2 |  | pF typ |  |
| Digital |  |  |  |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |
| t ON | 130 |  | ns typ | R L = 300 Ω,C L = 35 pF, V S = 2 V; see Figure 17 |
|  | 185 | 260 | ns max | R L = 300 Ω,C L = 35 pF, V S = 2 V; see Figure 17 |
| t OFF | 40 |  | ns typ | R L = 300 Ω,C L = 35 pF, V S = 2 V; see Figure 17 |
|  | 55 | 65 | ns max | R L = 300 Ω,C L = 35 pF, V S = 2 V; see Figure 17 |
| Break-Before-Make Time Delay, t BBM | 50 |  | ns typ | R L = 300 Ω,C L = 35 pF,V S1 =V S2 =2 V; see Figure 18 |
|  |  | 10 | ns min | R L = 300 Ω,C L = 35 pF,V S1 =V S2 =2 V; see Figure 18 |
| Charge Injection | 1.5 |  | pC typ | V S = 0 V, R S = 0 Ω, C L = 1 nF; see Figure 19 |
| Off Isolation | -62 |  | dB typ | R L = 50 Ω,C L = 5 pF, f = 10 MHz; see Figure 20 |
| Channel to Channel Crosstalk | -90 |  | dB typ | R L = 50 Ω,C L = 5 pF, f = 10 MHz; see Figure 21 |
| -3 dB Bandwidth | 680 |  | MHz typ | R L = 50 Ω,C L = 5 pF; see Figure22 |
| C S(OFF) | 5 |  | pF typ | f = 1 MHz |
| C | 5 |  | pF typ | f = 1 MHz |
| D(OFF) |  |  |  |  |
| C D(ON) ,C S(ON) | 5 |  | pF typ | f = 1 MHz |
| POWER REQUIREMENTS |  |  |  | V DD = 3.3 V |
| I DD | 0.001 |  | μA typ | Digital inputs = 0 V or 3.3 V |
|  |  | 1.0 | μA max | Digital inputs = 0 V or 3.3 V |
| V DD |  | 2.7 | V min |  |
|  |  | 5.5 | V max |  |
| Power Consumption | 3.3 |  | nW typ |  |
|  | 3.3 |  | µW max |  |

1  Guaranteed by design; not subject to production  test.

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise  noted

## Table 4.

| Parameter | Rating |
| - | - |
| V DD toV SS 1 V DD toGND 1 | 13 V -0.3 Vto+6.5 V |
| V SS to GND 1 | +0.3 Vto-6.5 V |
| Analog Inputs 2 | V SS - 0.3 VtoV DD + 0.3 V GND - 0.3 VtoV DD + 0.3 Vor |
| Digital Inputs 2 | 30 mA, whichever occurs first |
| Peak Current, Sx or Dx | 20mA (pulsed at 1 ms, 10% duty cycle maximum) |
| Continuous Current, Sx or Dx 3 VOperation, 85°C to 125°C | 10mA 7.5mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| θ JA Thermal Impedance 16-LeadTSSOP | 150.4°C/W |
| Lead Soldering LeadTemperature, Soldering (10 sec) | 300°C |
| IR Reflow,Peak Temperature (<20 sec) | 220°C |
| Pb-Free Soldering Reflow,Peak Temperature | 260 (+0/-5)°C |
| Time at Peak Temperature | 20 sec to 40 sec |

1  Tested at -55°C to +125°C.

2  Overvoltages  at INx, Sx, or Dx are clamped by internal diodes. Limit the current to the maximum ratings given. Tested at -55°C to +125°C.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods  may affect product reliability.

Only one absolute maximum rating can be applied at any one time.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | IN1 | Switch 1 Digital Control Input. |
| 2 | D1 | Drain Terminal of Switch 1. This pin can be an input or output. |
| 3 | S1 | Source Terminal of Switch 1. This pin can be an input or output. |
| 4 | V SS | Most Negative Power Supply Terminal. Tie this pintoGND when using the device with single-supply voltages. |
| 5 | GND | Ground (0 V) Reference. |
| 6 | S4 | Source Terminal of Switch 4. This pin can be an input or output. |
| 7 | D4 | Drain Terminal of Switch 4. This pin can be an input or output. |
| 8 | IN4 | Switch 4 Digital Control Input. |
| 9 | IN3 | Switch 3 Digital Control Input. |
| 10 | D3 | Drain Terminal of Switch 3. This pin can be an input or output. |
| 11 | S3 | Source Terminal of Switch 3. This pin can be an input or output. |
| 12 | NIC | Not Internally Connected. |
| 13 | V DD | Most Positive Power Supply Terminal. |
| 14 | S2 | Source Terminal of Switch 2. This pin can be an input or output. |
| 15 | D2 | Drain Terminal of Switch 2. This pin can be an input or output. |
| 16 | IN2 | Switch 2 Digital Control Input. |

## Table 6. Truth Table

| Logic | S1 and S4 | S2 and S3 |
| - | - | - |
| 0 | Off | On |
| 1 | On | Off |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. On Resistance vs. VD, VS; Dual Supplies

<!-- image -->

14533-004

Figure 4. On Resistance vs. VD, VS; Single Supply

<!-- image -->

Figure 5. On Resistance vs. VD, VS for Various Temperatures, Dual Supplies

<!-- image -->

Figure 6. On Resistance vs. VD, VS for Various Temperatures, Single Supply

Figure 7. Leakage Current vs. Temperature, Dual Supplies

<!-- image -->

Figure 8. Leakage Current vs. Temperature, Single Supply

<!-- image -->

<!-- image -->

Figure 9. Charge Injection (QINJ) vs. Source Voltage (VS)

<!-- image -->

Figure 10. tON/tOFF Times vs. Temperature

<!-- image -->

Figure 11. On Response vs. Frequency

<!-- image -->

Figure 12. Off Isolation vs. Frequency

<!-- image -->

## TEST CIRCUITS

Figure 19. Charge Injection

<!-- image -->

<!-- image -->

Figure 20. Off Isolation

Figure 21. Channel-to-Channel Crosstalk

<!-- image -->

Figure 22. Bandwidth

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG613SRUZ-EP | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADG613SRUZ-EP-RL7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-153-AB

Figure 23. 16-Lead Thin Shrink Small Outline Package [TSSOP] (RU-16) Dimensions shown in millimeters

<!-- image -->