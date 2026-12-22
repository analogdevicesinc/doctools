<!-- lastmod 2015-12-01 -->
<!-- image -->

## FEATURES

44 V supply maximum ratings VSS to VDD analog signal range Low on resistance: &lt;35 Ω Ultralow power dissipation: &lt;35 µW Fast transition time: 145 ns maximum Break-before-make switching action Plug-in replacement for DG419 Supports defense and aerospace applications (AQEC standard) Military temperature range: -55°C to +125°C

Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification Qualification data available on request

## APPLICATIONS

Precision test equipment Precision instrumentation Battery-powered systems Sample-and-hold systems

## GENERAL DESCRIPTION

The ADG419-EP is a monolithic CMOS SPDT switch. This switch is fabricated on an enhanced LC 2 MOS process that provides low power dissipation yet gives high switching speed, low on resistance, and low leakage current.

The on resistance profile of the ADG419-EP is very flat over the full analog input range, ensuring excellent linearity and low distortion. The part also exhibits high switching speed and high signal bandwidth. CMOS construction ensures ultralow power dissipation, making the part ideally suited for portable and battery-powered instruments.

Each switch of the ADG419-EP conducts equally well in both directions when on and has an input signal range that extends to the supplies. In the off condition, signal levels up to the supplies are blocked. The ADG419-EP exhibits break-before-make switching action.

Full details about this enhanced product are available in the ADG419 data sheet, which should be consulted in conjunction with this data sheet.

## LC 2 MOS Precision

## Analog Switch in MSOP

ADG419-EP

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. Extended Signal Range.

The ADG419-EP is fabricated on an enhanced LC 2 MOS process, giving an increased signal range that extends to the supply rails.

2. Ultralow Power Dissipation.
3. Low RON.
4. Single-Supply Operation.

For applications where the analog signal is unipolar, the ADG419-EP can be operated from a single rail power supply. The part is fully specified with a single 12 V power supply and remains functional with single supplies as low as 5 V .

## ADG419-EP

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Product Highlights ........................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications..................................................................................... | 3 |
| Dual Supply................................................................................... | 3 |

## REVISION HISTORY

7/10-Revision 0: Initial Version

| Single Supply..................................................................................4 |
| - |
| Absolute Maximum Ratings ............................................................5 |
| ESD Caution...................................................................................5 |
| Pin Configuration and Function Descriptions..............................6 |
| Typical Performance Characteristics ..............................................7 |
| Test Circuits........................................................................................8 |
| Outline Dimensions....................................................................... 10 |
| Ordering Guide .......................................................................... 10 |

## SPECIFICATIONS

## DUAL SUPPLY

VDD = 15 V ± 10%, VSS = -15 V ± 10%, VL = 5 V ± 10%, GND = 0 V , unless otherwise noted.

## Table 1.

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range |  |  | V SS toV DD | V |  |
| R ON | 25 |  |  | Ωtyp |  |
|  |  |  |  |  | V D = ±12.5 V, I S = -10 mA; see Figure 9 |
|  | 35 | 45 | 45 | Ωmax | V DD = +13.5 V,V SS = -13.5 V; see Figure 9 |
| LEAKAGE CURRENT |  |  |  |  | V DD = +16.5 V,V SS = -16.5V |
| Source Off Leakage, I S (Off) | ±0.1 |  |  | nA typ | V D = ±15.5 V,V S = ∓ 15.5 V; see Figure 10 |
|  | ±0.25 | ±5 | ±15 | nA max |  |
| Drain Off Leakage, I D (Off) | ±0.1 |  |  | nA typ | V D = ±15.5 V,V S = ∓ 15.5 V; see Figure 10 |
| Channel On Leakage, I D , I S (On) | ±0.75 ±0.4 | ±5 | ±30 | nA max nA typ | V S =V D = ±15.5 V; see Figure 11 |
|  | ±0.75 | ±5 | ±30 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH |  | 2.4 | 2.4 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | 0.8 | V max |  |
| Input Current, I INL or I INH |  | ±0.005 | ±0.005 | µA typ | V IN =V INL orV INH |
|  |  | ±0.5 |  |  |  |
|  |  |  | ±0.5 | µA max |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t TRANSITION | 145 | 200 | 200 | ns max | R L = 300 Ω, C L = 35 pF;V S1 = ±10V, |
| Break-Before-Make Time Delay, | 30 |  |  | ns typ | V S2 = ∓ 10 V; see Figure 12 R L = 300 Ω, C L = 35 pF; |
|  | 5 |  |  | ns min |  |
| Off Isolation | 80 |  |  | dB typ | R L = 50 Ω, f = 1 MHz; see Figure 14 |
| Channel-to-Channel Crosstalk | 90 |  |  | dB typ | R L = 50 Ω, f = 1 MHz; see Figure 15 |
| C S (Off) | 6 |  |  | pF typ | f = 1 MHz |
| C D , C S (On) | 55 |  |  | pF typ | f = 1 MHz |
| POWER REQUIREMENTS |  |  |  |  | V DD = +16.5 V,V SS = -16.5V |
| I DD | 0.0001 |  |  | µA typ | V IN = 0V or 5V |
|  | 1 | 2.5 | 2.5 | µA max |  |
| I SS | 0.0001 1 | 2.5 | 2.5 | µA typ µA max |  |
| I L | 0.0001 1 | 2.5 | 2.5 | µA typ µA max | V L = 5.5V |

## ADG419-EP

## SINGLE SUPPLY

VDD = 12 V ± 10%, VSS = 0 V , VL = 5 V ± 10%, GND = 0 V , unless otherwise noted.

## Table 2.

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range | 40 |  | 0 toV | V |  |
| R ON |  |  | DD |  |  |
|  |  |  |  | Ωtyp | V D = 3 V, 8.5 V, I S = -10 mA; see Figure 9 |
|  |  | 60 | 70 | Ωmax | V DD = 10.8 V; see Figure 9 |
| LEAKAGE CURRENT |  |  |  |  | V DD = 13.2V |
| Source Off Leakage, I S (Off) | ±0.1 |  |  | nA typ | V D =12.2V/1V,V S =1V/12.2V; see Figure 10 |
|  | ±0.25 | ±5 | ±15 | nA max |  |
| Drain Off Leakage, I D (Off) | ±0.1 |  |  | nA typ | V D =12.2V/1V,V S =1V/12.2V; see Figure 10 |
|  | ±0.75 | ±5 | ±30 | nA max |  |
| Channel On Leakage, I D , I S (On) | ±0.4 |  |  | nA typ | V S =V D = 12.2 V/1 V; see Figure 11 |
|  | ±0.75 | ±5 | ±30 | nA max |  |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH |  | 2.4 | 2.4 | V min |  |
| Input LowVoltage,V INL |  | 0.8 | 0.8 | V max |  |
| Input Current, I or I |  |  |  |  | V IN =V INL orV INH |
| INL INH |  | ±0.005 | ±0.005 | µA typ |  |
|  |  | ±0.5 | ±0.5 | µA max |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t TRANSITION | 170 | 250 | 250 | ns max | R L = 300 Ω, C L = 35 pF;V S1 = 0 V/8 V, |
| Break-Before-Make Time Delay, t D | 60 |  |  | ns typ | R L = 300 Ω, C L = 35 pF; |
| Off Isolation | 80 |  |  | dB typ | R L = 50 Ω, f = 1 MHz; see Figure 14 |
| Channel-to-Channel Crosstalk | 70 |  |  | dB typ | R L = 50 Ω, f = 1 MHz; see Figure 15 |
| C S (Off) | 13 |  |  | pF typ | f = 1 MHz |
| C D , C S (On) | 65 |  |  | pF typ | f = 1 MHz |
| POWER REQUIREMENTS |  |  |  |  | V DD = 13.2V |
| I DD | 0.0001 |  |  | µA typ | V IN = 0V or 5V |
|  | 1 | 2.5 | 2.5 | µA max |  |
|  | 1 | 2.5 | 2.5 | µA max |  |

## ABSOLUTE MAXIMUM RATINGS

TA= 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| V DD toV SS | 44V |
| V DD toGND | -0.3V to +25V |
| V SS toGND | +0.3V to -25V |
| V L toGND | -0.3V toV DD + 0.3V |
| Analog, Digital Inputs 1 | V SS - 2V toV DD + 2V or 30 mA, whichever occurs first |
| Continuous Current, Sx orD | 30mA |
| Peak Current, Sx or D(Pulsed at 1 ms, 10% Duty Cycle Maximum) | 100mA |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Power Dissipation (MSOP) | 315mW |
| Thermal Impedance, θ JA | 205°C/W |
| Lead Temperature, Soldering | As per JEDEC J-STD-020 |

1 Overvoltages at IN, Sx, or D are clamped by internal diodes. Limit current to the maximum ratings given.

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

Only one maximum rating may be applied at any one time.

## ESD CAUTION

<!-- image -->

## ADG419-EP

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 4. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | D | Drain Terminal. Can be an input or an output. |
| 2 | S1 | Source Terminal. Can be an input or an output. |
| 3 | GND | Ground Reference (0 V). |
| 4 | V DD | Most Positive Power Supply Potential. |
| 5 | V L | Logic Power Supply (5 V). |
| 6 | IN | Logic Control Input. |
| 7 | V SS | Most Negative Power Supply Potential in Dual-Supply Applications. In single-supply applications, this pin can be connected to GND. |
| 8 | S2 | Source Terminal. Can be an input or an output. |

## Table 5. Truth Table

| Logic | Switch 1 | Switch 2 |
| - | - | - |
| 0 | On | Off |
| 1 | Off | On |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. RON as a Function of VD (VS), Dual-Supply Voltage

<!-- image -->

Figure 4. RON as a Function of VD (VS) for Different Temperatures, Dual-Supply Voltage

<!-- image -->

Figure 5. Leakage Current vs. Temperature, Dual-Supply Voltage

<!-- image -->

Figure 6. RON as a Function of VD (VS), Single-Supply Voltage

Figure 7. RON as a Function of VD (VS) for Different Temperatures, Single-Supply Voltage

<!-- image -->

Figure 8. Leakage Current vs. Temperature, Single-Supply Voltage

<!-- image -->

## ADG419-EP

## TEST CIRCUITS

<!-- image -->

Figure 9. On Resistance

<!-- image -->

Figure 10. Off Leakage

<!-- image -->

<!-- image -->

Figure 11. On Leakage

<!-- image -->

Figure 12. Transition Time, tTRANSITION

<!-- image -->

3V

ADDRESS

DRIVE (V IN )

0V

V OUT

90%

Figure 13. Break-Before-Make Time Delay, tD

08846-014

90%

-15V

tD

90%

90%

tD

08846-015

Figure 14. Off Isolation

<!-- image -->

Figure 15. Crosstalk

## ADG419-EP

<!-- image -->

## ADG419-EP

## OUTLINE DIMENSIONS

## ORDERING GUIDE

COMPLIANT TO JEDEC STANDARDS MO-187-AA

<!-- image -->

Figure 16. 8-Lead Mini Small Outline Package [MSOP] (RM-8) Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADG419SRMZ-EP-RL7 | -55°C to +125°C | 8-Lead Mini Small Outline Package [MSOP] | RM-8 | S3U |

100709-B

## NOTES

ADG419-EP

NOTES

<!-- image -->