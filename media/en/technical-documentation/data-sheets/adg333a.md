<!-- lastmod 2016-06-14 -->
<!-- image -->

## Data Sheet

## FEATURES

44 V supply maximum ratings VSS to VDD analog signal range Low on resistance (45 Ω max) Low ∆RON (5 Ω max) Low RON match (4 Ω max) Low power dissipation Fast switching times tON &lt; 175 ns tOFF &lt; 145 ns Low leakage currents (5 nA max) Low charge injection (10 pC max) Break-before-make switching action

## APPLICATIONS

Audio and video switching

Battery-powered systems Test equipment Communication systems

## GENERAL DESCRIPTION

The ADG333A is a monolithic complementary metal-oxide semiconductor (CMOS) device comprising four independently selectable single-pole, double-throw (SPDT) switches. It is designed on a linear compatible CMOS (LC 2 MOS) process, which provides low power dissipation yet achieves a high switching speed and a low on resistance.

The on-resistance profile is very flat over the full analog input range, ensuring good linearity and low distortion when switching audio signals. High switching speed also makes the device suitable for video signal switching. CMOS construction ensures ultralow power dissipation, making the device ideally suited for portable, battery-powered instruments.

When they are on, each switch conducts equally well in both directions and has an input signal range that extends to the power supplies. In the off condition, signal levels up to the supplies are blocked. All switches exhibit break-before-make switching action for use in multiplexer applications. Low charge inject is inherent in the design.

## Quad SPDT Switch

[ADG333A](http://www.analog.com/ADG333A?doc=ADG333A.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Extended signal range. The ADG333A is fabricated on an enhanced LC 2 MOS process, giving an increased signal range which extends to the supply rails.
2. Low power dissipation.
3. Low RON.
4. Single-supply operation. For applications in which the analog signal is unipolar, the ADG333A can be operated from a single rail power supply. The device is fully specified with a single 12 V supply.

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Product Highlights ........................................................................... | 1 |
| Specifications..................................................................................... | 3 |
| Dual Supply................................................................................... | 3 |
| Single Supply................................................................................. | 4 |
| Absolute Maximum Ratings............................................................ | 5 |
| ESD Caution.................................................................................. | 5 |
| REVISION HISTORY |  |
| 6/2016-Rev. Ato Rev. B |  |
| Changes toV DD Parameter, Table 2................................................ | 4 |
| Updated Outline Dimensions....................................................... | 12 |
| Changes to Ordering Guide.......................................................... | 13 |
| 3/2005-Rev. 0 to Rev.A |  |
| Updated Format..................................................................Universal |  |
| Changes to Specifications Section.................................................. | 3 |
| Updated Outline Dimensions....................................................... | 12 |
| Changes to Ordering Guide.......................................................... | 12 |

## 10/1995-Revision 0: Initial Version

Terminology .......................................................................................6

Pin Configurations and Function Descriptions ............................7

Typical Performance Characteristics ..............................................8

Test Circuits  ..................................................................................... 10

Applications Information .............................................................. 11

ADG333A Supply Voltages ....................................................... 11

Power Supply Sequencing ......................................................... 11

Outline Dimensions ....................................................................... 12

Ordering Guide .......................................................................... 13

## SPECIFICATIONS

## DUAL SUPPLY

VDD = +15 V, VSS = -15 V , GND = 0 V , unless otherwise noted. 1

## Table 1.

| Parameter | +25°C | -40°C to +85°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range |  | V SS toV DD | V |  |
| R ON | 20 |  | Ωtyp | V D = ±10 V, I S =-1mA |
| ∆ R ON |  | 5 |  | V D = ±5V, I S =-10mA |
|  |  |  | Ωmax |  |
| R ON Match |  | 4 | Ωmax | V D = ±10 V, I S =-10mA |
| LEAKAGE CURRENTS |  |  |  | V DD = +16.5 V,V SS = -16.5V |
| Source Off Leakage I S (OFF) | ±0.1 |  | nA typ | V D = ±15.5 V,V S = +15.5V |
| Channel On Leakage I D , I S (ON) | ±0.25 ±0.1 | ±3 | nA max nA typ | Figure 15 V S =V D = ±15.5V |
|  | ±0.4 | ±5 | nA max | Figure 16 |
| DIGITAL INPUTS |  |  |  |  |
| Input High Voltage,V INH Input LowVoltage,V INL |  | 2.4 0.8 | V min |  |
| Input Current I INL or I INH |  |  | V max |  |
|  |  | ±0.005 | µA typ | V IN = 0V orV DD |
|  |  | ±0.5 | µA max |  |
| DYNAMIC CHARACTERISTICS 2 |  |  |  |  |
| t ON | 90 |  | ns typ | R L = 300 Ω, C L = 35 pF;V S = ±10V; Figure 17 |
| t OFF | 80 |  | ns typ | R L = 300 Ω, C L = 35 pF;V S = ±10V; Figure 17 |
|  |  | 145 | ns max |  |
| Break-Before-Make Delay, t OPEN | 10 |  | ns min | R L = 300 Ω, C L = 35 pF;V S = +5V; Figure 18 |
| Charge Injection | 2 |  | pC typ | V D = 0 V, R D = 0 Ω, C L = 10 nF;V DD = +15 V,V SS = -15 V; |
|  | 10 |  | pC max |  |
| Off Isolation | 72 |  | dB typ | R L = 75 Ω, C L = 5 pF, f = 1 MHz;V S = 2.3V rms; Figure 20 |
| Channel-to-Channel Crosstalk | 85 |  | dB typ | R L = 75 Ω, C L = 5 pF, f = 1 MHz;V S = 2.3V rms; Figure 21 |
| C S (OFF) | 7 |  | pF typ |  |
| C D , C S (ON) | 26 |  | pF typ |  |
| POWER REQUIREMENTS |  |  |  |  |
| I DD | 0.05 |  | mAtyp | Digital inputs = 0V or 5V |
| I SS | 0.25 0.01 | 0.35 | mAmax µA typ |  |
|  | 1 | 5 | µA max |  |
| V DD /V SS |  | ±3/±20 | V min/V max | &#124;V DD &#124; = &#124;V SS &#124; |

## SINGLE SUPPLY

VDD = +12 V, VSS = 0 V ± 10%, GND = 0 V , unless otherwise noted. 1

## Table 2.

| Parameter | +25°C | -40°C to +85°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH Analog Signal Range R ON | 35 | 0V toV DD 75 | V Ωtyp Ωmax | V D = 1 V, 10 V, I S =-1mA |
| LEAKAGE CURRENTS Source Off Leakage I S (OFF) Channel On Leakage I D , I S (ON) | ±0.1 ±0.25 ±0.1 ±0.4 | ±3 ±5 | nA typ nA max nA typ nA max | V DD = 13.2V V D = 12.2 V/1 V,V S = 1 V/12.2V Figure 15 V S =V D = 12.2V/1V Figure 16 |
| DIGITAL INPUTS Input High Voltage,V INH Input LowVoltage,V INL Input Current I INL or I INH |  | 2.4 0.8 ±0.005 ±0.5 | V min V max µA typ µA max | V IN = 0V orV DD |
| DYNAMIC CHARACTERISTICS 2 t ON t OFF Break-Before-Make Delay, t OPEN Charge Injection Off Isolation Channel-to-Channel Crosstalk C S (OFF) C D , C S (ON) POWER REQUIREMENTS | 110 100 10 5 | 200 180 | ns typ ns max ns typ ns max ns min pC typ dB typ dB typ pF typ pF typ mAtyp | R L = 300 Ω, C L = 35 pF;V S = 8 V; Figure 17 R L = 300 Ω, C L = 35 pF;V S = 8 V; Figure 17 R L = 300 Ω, C L = 35 pF;V S = 5 V; Figure 18 V D = 6 V, R D = 0W, C L = 10 nF;V DD =12V,V SS =0V; Figure 19 R L = 75 Ω, C L = 5 pF, f = 1 MHz;V S = 1.15V rms; Figure 20 R L = 75 Ω, C L = 5 pF, f = 1 MHz;V S = 1.15V rms; Figure 21 |
| V DD | 72 85 12 25 | 3/30 | mAmax V min/V max | V DD = 13.5V Digital inputs = 0V or 5V |
| I DD | 0.05 0.25 | 0.35 |  |  |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C unless otherwise noted.

## Table 3.

| Parameter | Min |
| - | - |
| V DD toV SS | +44V |
| V DD toGND | -0.3V to +30V |
| V SS toGND | +0.3V to -30V |
| Analog, Digital Inputs 1 | V SS - 2V toV DD + 2V or 20 mA, whichever occurs first |
| Continuous Current, S orD | 20mA |
| Peak Current, S or D(Pulsed at 1 ms, 10% Duty Cycle Max) | 40mA |
| Operating Temperature Range Industrial (B Version) | -40°C to +85°C |
| Storage Temperature Range | -65°C to +125°C |
| Junction Temperature | 150°C |
| θ JA , Thermal Impedance PDIP Package | 103°C/W |
| SOIC Package | 74°C/W |
| SSOP Package | 130°C/W |
| Lead Temperature, Soldering 10 sec | 260°C |
| Vapor Phase (60 sec) | 215°C |
| Infrared (15 sec) | 220°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## Table 4. Truth Table

| Logic | SwitchA | Switch B |
| - | - | - |
| 0 | Off | On |
| 1 | On | Off |

## ESD CAUTION

<!-- image -->

## TERMINOLOGY

## RON

Ohmic resistance between D and S.

## ∆RON

RON variation due to a change in the analog input voltage with a constant load current.

## RON Match

Difference between the RON of any two channels.

## IS (OFF)

Source leakage current with the switch off.

## ID (OFF)

Drain leakage current with the switch off.

## ID, IS (ON)

Channel leakage current with the switch on.

## VD (VS)

Analog voltage on Terminal D and Terminal S.

## CS (OFF)

Off switch source capacitance.

## CD (OFF)

Off switch drain capacitance.

## CD, CS (ON)

On switch capacitance.

## tON

Delay between applying the digital control input and the output switching on.

## tOFF

Delay between applying the digital control input and the output switching off.

## tOPEN

Break-before-make delay when switches are configured as a multiplexer.

## VINL

Maximum input voltage for Logic 0.

## VINH

Minimum input voltage for Logic 1.

## IINL (IINH)

Input current of the digital input.

## Crosstalk

A measure of unwanted signal which is coupled through from one channel to another as a result of parasitic capacitance.

## Off Isolation

A measure of unwanted signal coupling through an off switch.

## Charge Injection

A measure of the glitch impulse transferred from the digital input to the analog output during switching.

## PIN CONFIGURATIONS AND FUNCTION DESCRIPTIONS

Figure 2. PDIP Pin Configuration

<!-- image -->

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1, 10, 11, 20 | IN1, IN2, IN3, IN4 | Logic Control Input. |
| 2, 4, 7, 9, 12, 14, 17, 19 | S1A, S1B, S2B, S2A, S3A, S3B, S4B, S4A | Source Terminal. Can be an input or an output. |
| 3, 8, 13, 18 | D1, D2, D3, D4 | Drain Terminal. Can be an input or an output. |
| 5 | V SS | Most Negative Power Supply Potential in Dual Supplies. In single-supply applications, it can be connected to ground. |
| 6 | GND | Ground (0 V) Reference. |
| 15 | NC | No Connect. |
| 16 | V DD | Most Positive Power Supply Potential. |

Table 5. Pin Function Descriptions

<!-- image -->

Figure 3. SOIC Pin Configuration

Figure 4. SSOP Pin Configuration

<!-- image -->

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 5. RON as a Function of VD (VS), Dual Supply

<!-- image -->

Figure 6. RON as a Function of VD (VS), Single Supply

<!-- image -->

Figure 7. RON as a Function of VD (VS) for Different Temperatures, Dual Supply

<!-- image -->

Figure 8. RON as a Function of VD (VS) for Different Temperatures, Single Supply

Figure 9. Leakage Currents as a Function of VD (VS), Dual Supply

<!-- image -->

Figure 10. Leakage Currents as a Function of VD (VS), Single Supply

<!-- image -->

<!-- image -->

Figure 11. Charge Injection as a Function of VS

Figure 12. Switching Time as a Function of VD

<!-- image -->

Figure 13. IDD as a Function of Switching Frequency

<!-- image -->

## TEST CIRCUITS

Figure 20. Off Isolation

<!-- image -->

Figure 21. Channel-to-Channel Crosstalk

## APPLICATIONS INFORMATION

## ADG333A SUPPLY VOLTAGES

The ADG333A can operate from a dual or signal supply. VSS should be connected to GND when operating with a single supply. When using a dual supply, the ADG333A can also operate with unbalanced supplies; for example VDD = 20 V and VSS = -5 V . The only restrictions are that VDD to GND must not exceed 30 V, VSS to GND must not drop below -30 V , and VDD to VSS must not exceed +44 V . It is important to remember that the ADG333A supply voltage directly affects the input signal range, the switch on resistance and the switching times of the device. The effects of the power supplies on these characteristics can be clearly seen from the Typical Performance Characteristics curves.

## POWER SUPPLY SEQUENCING

When using CMOS devices, care must be taken to ensure correct power-supply sequencing. Incorrect power-supply sequencing can result in the device being subjected to stresses beyond those listed in the Absolute Maximum Ratings. This is also true for the ADG333A. Always turn on VDD first, followed by VSS and the logic signals. An external signal within the maximum specified ratings can then be safely presented to the source or drain of the switch.

## OUTLINE DIMENSIONS

<!-- image -->

## COMPLIANT TO JEDEC STANDARDS MS-001-AD

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN. CORNER LEADS MAY BE CONFIGURED AS WHOLE OR HALF LEADS.

Figure 22. 20-Lead Plastic Dual In-Line Package [PDIP] Narrow Body (N-20) Dimensions shown in inches and (millimeters)

<!-- image -->

BSC

COMPLIANT TO JEDEC STANDARDS MS-013-AC

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 23. 20-Lead Standard Small Outline Package [SOIC\_W]

Wide Body (RW-20)

Dimensions shown in millimeters and (inches)

06-07-2006-A

## ORDERING GUIDE

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-150AE

Figure 24. 20-Lead Shrink Small Outline Package [SSOP] (RS-20) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG333ABNZ | -40°C to +85°C | 20-Lead Plastic Dual In-Line Package [PDIP] | N-20 |
| ADG333ABR | -40°C to +85°C | 20-Lead Standard Small Outline Package [SOIC_W] | RW-20 |
| ADG333ABR-REEL | -40°C to +85°C | 20-Lead Standard Small Outline Package [SOIC_W] | RW-20 |
| ADG333ABRZ | -40°C to +85°C | 20-Lead Standard Small Outline Package [SOIC_W] | RW-20 |
| ADG333ABRZ-REEL | -40°C to +85°C | 20-Lead Standard Small Outline Package [SOIC_W] | RW-20 |
| ADG333ABRS | -40°C to +85°C | 20-Lead Shrink Small Outline Package [SSOP] | RS-20 |
| ADG333ABRS-REEL | -40°C to +85°C | 20-Lead Shrink Small Outline Package [SSOP] | RS-20 |
| ADG333ABRSZ | -40°C to +85°C | 20-Lead Shrink Small Outline Package [SSOP] | RS-20 |
| ADG333ABRSZ-REEL | -40°C to +85°C | 20-Lead Shrink Small Outline Package [SSOP] | RS-20 |

<!-- image -->