<!-- lastmod 2015-01-26 -->
<!-- image -->

## FEATURES

Low on resistance (300 Ω typical) Fast switching times tON: 250 ns maximum tOFF: 250 ns maximum Low power dissipation (3.3 mW maximum) Fault and overvoltage protection (-40 V to +55 V) All switches off with power supply off Analog output of on channel clamped within power supplies if an overvoltage occurs Latch-up proof construction Break-before-make construction TTL and CMOS compatible inputs

## APPLICATIONS

Existing multiplexer applications (both fault-protected and nonfault-protected)

New designs requiring multiplexer functions

## GENERAL DESCRIPTION

The ADG528F 1  is a CMOS analog multiplexer, with the comprising eight single channels. This multiplexer provides fault protection. Using a series n-channel, p-channel, n-channel MOSFET structure, both device and signal source protection is provided in the event of an overvoltage or power loss. The multiplexer can withstand continuous overvoltage inputs from -40 V to +55 V . During fault conditions, the multiplexer input (or output) appears as an open circuit and only a few nanoamperes of leakage current will flow. This protects not only the multiplexer and the circuitry driven by the multiplexer, but also protects the sensors or signal sources that drive the multiplexer.

The ADG528F switches one of eight inputs to a common output as determined by the 3-bit binary address lines A0, A1, and A2. The ADG528F has on-chip address and control latches that facilitate microprocessor interfacing. An EN input on the device is used to enable or disable the device. When disabled, all channels are switched off.

## 8-Channel Fault-Protected

## Analog Multiplexer

[ADG528F](www.analog.com/ADG528F)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Fault protection.

The ADG528F can withstand continuous voltage inputs from -40 V to +55 V. When a fault occurs due to the power supplies being turned off, all the channels are turned off and only a leakage current of a few nanoamperes flows.

2. On channel turns off while fault exists.
3. Low RON.
4. Fast switching times.
5. Break-before-make switching. Switches are guaranteed break-before-make so that input signals are protected against momentary shorting.
6. Trench isolation eliminates latch-up. A dielectric trench separates the p-channel and n-channel MOSFETs thereby preventing latch-up.

## ADG528F

| TABLE OF CONTENTS |
| - |
| Features .............................................................................................. 1 |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Product Highlights ........................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Dual Supply................................................................................... 3 |
| Truth Table .................................................................................... 4 |
| Timing Diagrams.......................................................................... 5 |
| REVISION HISTORY |
| 7/11-Rev. E to Rev. F Deleted ADG508F/ADG509F ..........................................Universal |
| Changes to Table 3............................................................................ 6 Added Table 4.................................................................................... 7 |
| Updated Outline Dimensions....................................................... 15 |
| Changes to Ordering Guide.......................................................... 15 |
| 7/09-Rev. Dto Rev. E |
| Updated Outline Dimensions....................................................... 15 to Ordering Guide.......................................................... 18 |
| Changes |
| 4/01-Data Sheet Changed from Rev. Cto Rev. D. |
| Changes to Ordering Guide............................................................ 1 2 |
| Changes to Specifications Table...................................................... Max Ratings Changed...................................................................... 4 |
| Deleted 16-Lead Cerdip from Outline Dimensions .................. 11 .................. |
| Deleted 18-Lead Cerdip from Outline Dimensions 12 |

| Absolute Maximum Ratings ............................................................6 |
| - |
| ESD Caution...................................................................................6 |
| Pin Configuration and Function Descriptions..............................7 |
| Typical Performance Characteristics ..............................................8 |
| Terminology.................................................................................... 10 |
| Theory of Operation ...................................................................... 11 |
| Test Circuits..................................................................................... 12 |
| Outline Dimensions....................................................................... 15 |
| Ordering Guide .......................................................................... 15 |

## SPECIFICATIONS

## DUAL SUPPLY

VDD = +15 V ± 10%, VSS = -15 V ± 10%, GND = 0 V, unless otherwise noted.

## Table 1.

| Parameter | +25°C | BVersion -40°C to +85°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |
| Analog Signal Range R ON | 300 | V SS + 3 V DD - 1.5 350 400 | V min V max Ωtyp Ωmax | -10V≤V S ≤ +10 V, I S = 1 mA; V DD = +15V ± 10%,V SS = -15V ± 10% -10V≤V S ≤ +10 V, I S = 1 mA; |
| R ON Drift R ON Match | 0.6 5 |  | %/°C typ %max | V DD = +15V ± 5%,V SS =-15V±5% V S = 0 V, I S =1mA V S = 0 V, I S =1mA |
| LEAKAGE CURRENTS Source Off Leakage I S | ±0.02 ±1 | ±50 | nA typ nA max nA typ | See Figure 19 V D = ±10 V,V S = +10 V; See Figure 20 |
| FAULT |  |  |  |  |
| (Off) Drain Off Leakage I D (Off) | ±0.04 ±1 ±0.04 |  | nA max | V D = ±10 V,V S = +10 V; |
| Channel On Leakage I D , I S (On) | ±1 ±0.02 ±2 | ±60 ±60 ±2 | nA typ nA max nA typ | V S =V D = ± 10 V; See Figure 21 |
| Input Leakage Current (With Overvoltage) Input Leakage Current (With Power Supplies Off) DIGITAL INPUTS | ±0.001 ±2 |  | μA typ μA max μA typ μA max | V S = ±25 V,V D =V EN = A0, A1, A2 = 0V See Figure 23 |
|  | ±2 |  |  |  |
| Output Leakage Current (With Overvoltage) | ±0.005 |  | μA max | V S = ±33 V,V D = 0 V, see Figure 20 V S = ±25 V,V D = +10 V, see Figure 22 |
| Input High Voltage,V INH Input LowVoltage,V INL |  | 2.4 0.8 ±1 | V min V max μA max |  |
| Input Current, I INL or I INH C IN , Digital Input Capacitance DYNAMIC CHARACTERISTICS 1 t TRANSITION | 5 200 |  | pF typ | V IN = 0 orV DD R L = 1 MΩ, C L = 35 pF; |
| t OPEN t ON (EN, WR) | 300 50 25 200 250 | 400 10 400 | ns typ ns max ns typ ns min ns typ | V S1 = ±10 V,V S8 = +10 V; see Figure 24 R L = 1 kΩ, C L = 35 pF; V S = 5 V; see Figure 25 R L = 1 kΩ, C L = 35 pF; V S = 5 V; see Figure 26 |
| t OFF (EN, RS) t SETT , Settling Time | 200 250 | 400 | ns max ns typ ns max | R L = 1 kΩ, C L = 35 pF; V S = 5 V; see Figure 26 |
| 0.1% |  | 1 | μs typ |  |
|  |  |  |  | R L = 1 kΩ, C L = 35 pF; |
|  |  | 2.5 | μs typ | V S = 5V |
| 0.01% t W , Write Pulse Width | 100 | 120 | ns min |  |
| t S , Address, Enable Setup |  |  |  |  |
|  |  | 100 |  |  |
|  |  |  | ns min |  |
| Time t H , Address, Enable Hold Time |  | 10 |  |  |
|  |  |  | ns min |  |
| t RS , Reset Pulse Width |  |  | ns |  |
|  |  | 100 |  |  |
|  |  |  | min |  |

| ADG528F |
| - |

| Parameter | BVersion +25°C | -40°C to +85°C | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| Charge Injection | 4 |  | pC typ | V S = 0 V, R S = 0 Ω, C L = 1 nF; see Figure 29 |
| Off Isolation | 68 |  | dB typ | R L = 1 kΩ, C L = 15 pF, f = 100 kHz; |
|  | 50 |  | dB min | V S = 7Vrms; see Figure 30 |
| C S (Off) | 5 |  | pF typ |  |
| C D (Off) | 50 |  | pF typ |  |
| POWER REQUIREMENTS |  |  |  |  |
| I DD | 0.1 | 0.2 | mAmax | V IN = 0V or 5V |
| I SS | 0.1 | 0.1 | mAmax |  |

1 Guaranteed by design, not subject to production test.

## TRUTH TABLE

## Table 2. ADG528F Truth Table 1

| A2 | A1 | A0 | EN | WR | RS | OnSwitch |
| - | - | - | - | - | - | - |
| X | X | X | X |  | 1 | Retains previous switch condition |
| X | X | X | X | X | 0 | None (address and enable latches cleared) |
| X | X | X | 0 | 0 | 1 | None |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 2 |
| 0 | 1 | 0 | 1 | 0 | 1 | 3 |
| 0 | 1 | 1 | 1 | 0 | 1 | 4 |
| 1 | 0 | 0 | 1 | 0 | 1 | 5 |
| 1 | 0 | 1 | 1 | 0 | 1 | 6 |
| 1 | 1 | 0 | 1 | 0 | 1 | 7 |
| 1 | 1 | 1 | 1 | 0 | 1 | 8 |

1 X = don't care.

## TIMING DIAGRAMS

Figure 2 shows the timing sequence for latching the switch address and enable inputs. The latches are level sensitive; therefore, while WR is held low, the latches are transparent and the switches respond to the address and enable inputs.

This input data is latched on the rising edge of WR. shows the reset pulse width, tRS, and the reset turnoff time, tOFF ( Figure 3 RS). Note that all digital input signals rise and fall times are measured from 10% to 90% of 3 V . tR = tF = 20 ns.

Figure 2. Timing Sequence for Latching the Switch Address and Enable Inputs

<!-- image -->

Figure 3. Reset Pulse Width

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD to V SS | 44 V |
| V DD toGND | -0.3 V to +25 V |
| V SS toGND | +0.3 V to -25 V |
| Digital Input, EN, Ax | -0.3VtoV DD +2Vor20mA, whichever occurs first |
| V S , Analog Input Overvoltage with Power On (V DD = +15 V, V SS = -15 V) | V SS - 25 V to V DD + 40 V |
| V S , Analog Input Overvoltage with Power Off (V DD = 0 V, V SS = 0 V) | -40 V to +55 V |
| Continuous Current, S orD | 20mA |
| Peak Current, S orD (Pulsedat1ms,10%DutyCycleMax) | 40mA |
| Operating Temperature Range Industrial (B Version) | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| θ JA , Thermal Impedance | 90°C/W |
| Lead Temperature, Soldering | 215°C |
| Vapor Phase (60 sec) Infrared (15 sec) | 220°C |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Table 4. Pin Function Descriptions

<!-- image -->

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | NC | No Connect. This pin is open. |
| 2 | WR | Write. The WRsignal latches the state of the address control lines and the enable line. |
| 3 | A0 | Logic Control Input. |
| 4 | EN | Active High Digital Input.When low, the device is disabled and all switches are off.When high, Ax logic inputs determine on switches. |
| 5 | V SS | Most Negative Power Supply Potential. In single-supply applications, this pin can be connected to ground. |
| 6 | S1 | Source Terminal 1. This pin can be an input or an output. |
| 7 | S2 | Source Terminal 2. This pin can be an input or an output. |
| 8 | S3 | Source Terminal 3. This pin can be an input or an output. |
| 9 | S4 | Source Terminal 4. This pin can be an input or an output. |
| 10 | D | Drain Terminal. This pin can be an input or an output. |
| 11 | NC | No Connect. This pin is open. |
| 12 | S8 | Source Terminal 8. This pin can be an input or an output. |
| 13 | S7 | Source Terminal 7. This pin can be an input or an output. |
| 14 | S6 | Source Terminal 6. This pin can be an input or an output. |
| 15 | S5 | Source Terminal 5. This pin can be an input or an output. |
| 16 | V DD | Most Positive Power Supply Potential. |
| 17 | GND | Ground (0 V) Reference. |
| 18 | A2 | Logic Control Input. |
| 19 | A1 | Logic Control Input. |
| 20 | RS | Reset. The RS signal clears both the address and enable data in the latches resulting in no output (all switches off). |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 5. On Resistance as a Function of VD (VS)

<!-- image -->

Figure 6. Input Leakage Current as a Function of VS (Power Supplies Off) During Overvoltage Conditions

<!-- image -->

Figure 7. Output Leakage Current as a Function of VS (Power Supplies On) During Overvoltage Conditions

<!-- image -->

Figure 8. On Resistance as a Function of VD (VS) for Different Temperatures

Figure 9. Input Leakage Current as a Function of VS (Power Supplies On) During Overvoltage Conditions

<!-- image -->

Figure 10. Leakage Currents as a Function of VD (VS)

<!-- image -->

<!-- image -->

Figure 11. Leakage Currents as a Function of Temperature

Figure 12. Switching Time vs. Power Supply

<!-- image -->

Figure 13. Switching Time vs. Temperature

<!-- image -->

## TERMINOLOGY

## VDD

Most positive power supply potential.

## VSS

Most negative power supply potential.

## GND

Ground (0 V) reference.

## RON

Ohmic resistance between D and S.

## RON Drift

Change in RON when temperature changes by one degree Celsius.

## RON Match

Difference between the RON of any two channels.

## IS (Off)

Source leakage current when the switch is off.

## ID (Off)

Drain leakage current when the switch is off.

## ID, IS (On)

Channel leakage current when the switch is on.

## VD (VS)

Analog Voltage on Terminal D and Terminal S.

## CS (Off)

Channel input capacitance for off condition.

## CD (Off)

Channel output capacitance for off condition.

## CD, CS (On)

On switch capacitance.

## CIN

Digital input capacitance.

## tON (EN)

Delay time between the 50% and 90% points of the digital input and switch on condition.

## tOFF (EN)

Delay time between the 50% and 90% points of the digital input and switch off condition.

## tTRANSITION

Delay time between the 50% and 90% points of the digital inputs and the switch on condition when switching from one address state to another.

## tOPEN

Off time measured between 80% points of both switches when switching from one address state to another.

## VINL

Maximum input voltage for Logic 0.

## VINH

Minimum input voltage for Logic 1.

## IINL (IINH)

Input current of the digital input.

## Off Isolation

A measure of unwanted signal coupling through an off channel.

## Charge Injection

A measure of the glitch impulse transferred from the digital input to the analog output during switching.

## IDD

Positive supply current.

## ISS

Negative supply current.

## THEORY OF OPERATION

The ADG528F multiplexer is capable of withstanding overvoltages from -40 V to +55 V , irrespective of whether the power supplies are present or not. Each channel of the multiplexer consists of an n-channel MOSFET, a p-channel MOSFET, and an n-channel MOSFET, connected in series. When the analog input exceeds the power supplies, one of the MOSFETs will switch off, limiting the current to submicroamp levels, thereby preventing the overvoltage from damaging any circuitry following the multiplexer. Figure 14 illustrates the channel architecture that enables these multiplexers to withstand continuous overvoltages.

When an analog input of VSS + 3 V to VDD - 1.5 V is applied to the ADG528F, the multiplexer behaves as a standard multiplexer, with specifications similar to a standard multiplexer, for example, the on-resistance is 400 Ω maximum. However, when an overvoltage is applied to the device, one of the three MOSFETs will turn off.

Figure 14 to Figure 17 show the conditions of the three MOSFETs for the various overvoltage situations. When the analog input applied to an on channel approaches the positive power supply line, the n-channel MOSFET turns off because the voltage on the analog input exceeds the difference between VDD and the n-channel threshold voltage (VTN). When a voltage more negative than VSS is applied to the multiplexer, the p-channel MOSFET will turn off because the analog input is more negative than the difference between VSS and the p-channel threshold voltage (VTP). Because VTN is nominally 1.5 V and VTP is typically 3 V , the analog input range to the multiplexer is limited to -12 V to +13.5 V when a ±15 V power supply is used.

When the power supplies are present but the channel is off, again either the p-channel MOSFET or one of the n-channel MOSFETs will turn off when an overvoltage occurs.

Finally, when the power supplies are off, the gate of each MOSFET will be at ground. A negative overvoltage switches on the first n-channel MOSFET but the bias produced by the overvoltage causes the p-channel MOSFET to remain turned off. With a positive overvoltage, the first MOSFET in the series will remain off because the gate to source voltage applied to this MOSFET is negative.

During fault conditions, the leakage current into and out of the ADG528F is limited to a few microamps. This protects the multiplexer and succeeding circuitry from over stresses as well as protecting the signal sources, which drive the multiplexer. Also, the other channels of the multiplexer will be undisturbed by the overvoltage and will continue to operate normally.

<!-- image -->

Figure 14. +55 V Overvoltage Input to the On Channel

<!-- image -->

Figure 15. -40 V Overvoltage on an Off Channel with Multiplexer Power On

Figure 16. +55 V Overvoltage with Power Off

<!-- image -->

Figure 17. -40 V Overvoltage with Power Off

<!-- image -->

## TEST CIRCUITS

<!-- image -->

Figure 18. On Resistance

<!-- image -->

Figure 19. IS (Off)

<!-- image -->

Figure 20. ID (Off)

Figure 21. ID (On)

<!-- image -->

Figure 22. Input Leakage Current (with Overvoltage)

<!-- image -->

09655-027

Figure 23. Input Leakage Current (with Power Supplies Off)

<!-- image -->

<!-- image -->

Figure 24. Switching Time of Multiplexer, tTRANSITION

<!-- image -->

Figure 25. Break-Before-Make Delay, tOPEN

Figure 26. Enable Delay, tON (EN), tOFF (EN)

<!-- image -->

Figure 27. Write Turn-On Time, tON (WR)

<!-- image -->

Rev. F | Page 13 of 16

## ADG528F

<!-- image -->

Figure 28. Reset Turn-Off Time, tOFF (RS)

<!-- image -->

Figure 29. Charge Injection

<!-- image -->

Figure 30. Off Isolation

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-047-AA

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 31. 20-Lead Plastic Leaded Chip Carrier [PLCC]

(P-20)

Dimensions shown in inches and (millimeters)

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG528FBP | -40°C to +85°C | 20-Lead PLCC | P-20 |
| ADG528FBPZ | -40°C to +85°C | 20-Lead PLCC | P-20 |

## ORDERING GUIDE

1  Z = RoHS Compliant Part.

ADG528F

NOTES

<!-- image -->