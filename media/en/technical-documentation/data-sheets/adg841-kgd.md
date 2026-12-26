<!-- lastmod 2015-10-23 -->
<!-- image -->

## Known Good Die

## FEATURES

Ultralow on resistance 0.28 Ω typical 0.48 Ω max at 125°C Excellent audio performance, ultralow distortion 0.025 Ω typical 0.052 Ω max RON flatness 1.65 V to 3.6 V single supply High current carrying capability 300 mA continuous current 500 mA peak current Automotive temperature range: -40°C to +125°C Rail-to-rail operation Typical power consumption (&lt;0.01 µW) Known good die (KGD): these die are fully guaranteed to data sheet specifications

## APPLICATIONS

Handsets PDAs MP3 players Power routing Battery-powered systems Communication systems Modems

PCMCIA cards

## GENERAL DESCRIPTION

The ADG841-KGD is a low voltage CMOS device containing a single-pole, single-throw (SPST) switch. The ADG841-KGD is closed for a Logic 1 input. The device offers ultralow on resistance of less than 0.48 Ω over the full temperature range. The ADG841-KGD is fully specified for 3.3 V , 2.5 V , and 1.8 V supply operation.

Each switch conducts equally well in both directions when on, and has an input signal range that extends to the supplies.

Additional application and technical information can be found in the ADG841 data sheet.

## 0.28 Ω, CMOS, 1.65 V to 3.6 V, Single SPST Switch

[ADG841-KGD](http://www.analog.com/ADG841?doc=ADG841-KGD.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## PRODUCT HIGHLIGHTS

1. &lt;0.48 Ω over full temperature range of -40°C to +125°C.
2. Compatible with 1.8 V CMOS logic.
3. High current handling capability (300 mA continuous current at 3.3 V).
4. Low THD + N (0.02% typical).

## Table 1. ADG841-KGD Truth Table

| Logic (IN) | ADG841-KGD |
| - | - |
| 0 | Off |
| 1 | On |

## ADG841-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. | 1 |
| - | - |
| Applications....................................................................................... | 1 |
| Functional Block Diagram .............................................................. | 1 |
| General Description......................................................................... | 1 |
| Product Highlights ........................................................................... | 1 |
| Revision History ............................................................................... | 2 |
| Specifications-2.7 Vto 3.6 V........................................................ | 3 |
| Specifications-2.5 V±0.2 V......................................................... | 4 |

## REVISION HISTORY

12/14-Rev. A to Rev. B

Changes to Table 7  ............................................................................ 9

10/14-Rev. 0 to Rev. A

Changes to Test Circuits Section Layout ....................................... 8

Changes to Table 7  ............................................................................ 9

11/11-Revision 0: Initial Version

| Specifications-1.65 Vto 1.95.........................................................5 |
| - |
| Absolute Maximum Ratings ............................................................6 |
| ESD Caution ..................................................................................6 |
| Pin Configuration and Function Descriptions..............................7 |
| Test Circuits........................................................................................8 |
| Outline Dimensions..........................................................................9 |
| Die Specifications and Assembly Recommendations ..............9 |
| Ordering Guide .............................................................................9 |

## SPECIFICATIONS-2.7 V TO 3.6 V

VDD = 2.7 V to 3.6 V , GND = 0 V , unless otherwise noted. The temperature range is -40°C to +125°C.

## Table 2.

| Parameter | +25°C | -40°C to +85°C | -40°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range |  |  | 0V toV | V | V DD = 2.7V |
| On Resistance (R ON ) | 0.28 |  | DD |  | V DD = 2.7 V,V S DD , I DS =-100mA |
|  | 0.37 | 0.43 | 0.48 | Ωtyp Ωmax | =0VtoV See Figure 3 |
| On Resistance Flatness (R FLAT (ON) ) | 0.025 |  |  | Ωtyp | V DD = 2.7 V,V S =0VtoV DD , I DS =-100mA |
|  | 0.034 | 0.044 | 0.052 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  |  | V DD = 3.6V |
| Source Off Leakage I S (OFF) | ±0.2 |  |  | nA typ | V S = 0.6 V/3.3 V,V D = 3.3 V/0.6 V; see Figure 4 |
| Channel On Leakage I D , I S (ON) | ±0.2 |  |  | nA typ | V S =V D = 0.6V or 3.3 V; see Figure 5 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH |  |  | 2 | V min |  |
| Input LowVoltage,V INL |  |  | 0.8 | V max |  |
| Input Current, I INL or I INH | 0.005 |  |  | µA typ | V IN =V INL orV INH |
|  |  |  | ±0.1 | µA max |  |
| Digital Input Capacitance, C IN | 3.2 |  |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 10.5 |  |  | ns typ | R L = 50 Ω, C L = 35 pF |
|  | 14 | 15.5 | 16.5 | ns max | V S = 1.5 V; see Figure 8 |
| t OFF | 6.5 |  |  | ns typ | R L = 50 Ω, C L = 35 pF |
|  | 7.8 | 8 | 8.2 | ns max | V S = 1.5 V; see Figure 8 |
| Charge Injection | 200 |  |  | pC typ | V S = 1.5 V, R S = 0 Ω, C L = 1 nF; see Figure 9 |
| Off Isolation | -54 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz; see Figure 6 |
| Total Harmonic Distortion (THD + N) | 0.012 |  |  | % | R L = 32 Ω, f = 20 Hz to 20 kHz,V S = 3V p-p |
| Insertion Loss | -0.02 |  |  | dB typ | R L = 50 Ω, C L = 5 pF; see Figure 7 |
| -3 dB Bandwidth | 21 |  |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 7 |
| C S (OFF) | 160 |  |  | pF typ |  |
| C D (OFF) | 160 |  |  | pF typ |  |
| C D , C S (ON) | 238 |  |  | pF typ |  |
| POWER REQUIREMENTS |  |  |  |  | V DD = 3.6V |
| I DD | 0.003 |  |  | µA typ | Digital inputs = 0V or 3.6V |
|  |  | 1 | 4 | µA max |  |

## SPECIFICATIONS-2.5 V ± 0.2 V

VDD = 2.5 V ± 0.2 V , GND = 0 V , unless otherwise noted. The temperature range is -40°C to +125°C.

## Table 3.

| Parameter | +25°C | -40°C to +85°C | -40°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range |  |  | 0V toV DD | V |  |
| On Resistance (R ON ) | 0.3 |  |  | Ωtyp | V DD = 2.3 V,V S =0VtoV DD , I DS =-100mA |
|  | 0.35 | 0.4 | 0.45 | Ωmax | See Figure 3 |
| On Resistance Flatness (R FLAT (ON) ) | 0.025 |  |  | Ωtyp | V DD = 2.3 V,V S =0VtoV DD , I DS =-100mA |
|  | 0.04 | 0.05 | 0.05 | Ωmax |  |
| LEAKAGE CURRENTS |  |  |  |  | V DD = 2.7V |
| Source Off Leakage I S (OFF) | ±0.2 |  |  | nA typ | V S = 0.6 V/2.4 V,V D = 2.4 V/0.6 V; see Figure 4 |
| Channel On Leakage I D , I S (ON) | ±0.2 |  |  | nA typ | V S =V D = 0.6V or 2.4 V; see Figure 5 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH |  |  | 1.7 | V min |  |
| Input LowVoltage,V INL |  |  | 0.7 | V max |  |
| Input Current, I INL or I INH | 0.005 |  |  | µA typ | V IN =V INL orV INH |
|  |  |  | ±0.1 | µA max |  |
| Digital Input Capacitance, C IN | 3.2 |  |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 13 |  |  | ns typ | R L = 50 Ω, C L = 35 pF |
|  | 16.5 | 18 | 19 | ns max | V S = 1.5 V; see Figure 8 |
| t OFF | 7 8.2 |  |  | ns typ ns max | R L = 50 Ω, C L = 35 pF V S = 1.5 V; see Figure 8 |
| Charge Injection |  | 8.4 | 8.6 | pC typ | V S = 1.25 V, R S = 0 Ω, C L = 1 nF; see Figure 9 |
|  | 150 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz; see Figure 6 |
| Off Isolation | -54 |  |  | % | R L = 32 Ω, f = 20 Hz to 20 kHz,V S = 1.5V p-p |
| Total Harmonic Distortion (THD + N) Insertion Loss | 0.022 -0.02 |  |  | dB typ | R L = 50 Ω, C L = 5 pF; see Figure 7 |
| -3 dB Bandwidth | 21 |  |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 7 |
| C D (OFF) | 170 |  |  | pF typ |  |
| C D , C S (ON) | 238 |  |  | pF typ |  |
| POWER REQUIREMENTS |  |  |  |  | V DD = 2.7V |
| I DD | 0.003 |  |  | µA typ | Digital inputs = 0V or 2.7V |
|  |  | 1 | 4 | µA max |  |

## SPECIFICATIONS-1.65 V TO 1.95

VDD = 1.65 V to1.95 V , GND = 0 V , unless otherwise noted. The temperature range is -40°C to +125°C.

## Table 4.

| Parameter | +25°C | -40°C to +85°C | -40°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  |  |
| Analog Signal Range |  |  | 0V toV | V |  |
| On Resistance (R ON ) | 0.37 |  | DD | Ωtyp | V DD = 1.8 V,V S =0VtoV DD , I DS =-100mA |
|  | 0.4 | 0.84 | 0.84 | Ωmax | See Figure 3 |
|  | 0.6 | 1.8 | 1.8 | Ωmax | V DD = 1.65 V,V S = 0V toV DD , I DS = -100mA |
| On Resistance Flatness (R FLAT (ON) ) | 0.17 |  |  | Ωtyp | V DD = 1.65 V,V S = 0V toV DD , I DS = -100mA |
| LEAKAGE CURRENTS |  |  |  |  | V DD = 1.95V |
| Source Off Leakage I S (OFF) | ±0.2 |  |  | nA typ | V S =0.6V/1.65V,V D =1.65V/0.6V; see Figure4 |
| Channel On Leakage I D , I S (ON) | ±0.2 |  |  | nA typ | V S =V D = 0.6V or 1.65 V; see Figure 5 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input High Voltage,V INH |  |  | 0.65V DD | V min |  |
| Input LowVoltage,V INL |  |  | 0.35V DD |  |  |
| Input Current, I INL or I INH | 0.005 |  |  | V max µA typ | V IN =V INL orV INH |
|  |  |  | ±0.1 | µA max |  |
| Digital Input Capacitance, C IN | 4 |  |  | pF typ |  |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 19 |  |  | ns typ | R L = 50 Ω, C L = 35 pF |
|  | 26 | 28 | 30 | ns max | V S = 1.5 V; see Figure 8 |
| t OFF | 8 |  |  | ns typ | R L = 50 Ω, C L = 35 pF |
|  | 9.5 | 9.8 | 10 | ns max | V S = 1.5 V; see Figure 8 |
| Charge Injection | 100 |  |  | pC typ | V S = 1 V, R S = 0 V, C L = 1 nF; see Figure 9 |
| Off Isolation | -54 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 100 kHz; see Figure 6 |
| Total Harmonic Distortion (THD + N) | 0.14 |  |  | % | R L = 32 Ω, f = 20 Hz to 20 kHz,V S = 1.2V p-p |
| Insertion Loss | -0.02 |  |  | dB typ | R L = 50 Ω, C L = 5 pF; see Figure 7 |
| -3 dB Bandwidth | 21 |  |  | MHz typ | R L = 50 Ω, C L = 5 pF; see Figure 7 |
| C S (OFF) | 178 |  |  | pF typ |  |
| C D (OFF) | 178 |  |  | pF typ |  |
| C D , C S (ON) | 238 |  |  |  |  |
| POWER REQUIREMENTS |  |  |  | pF typ | V DD = 1.95V |
|  |  |  |  | µA max |  |
| I DD | 0.003 | 1 | 4 | µA typ | Digital inputs = 0V or 1.95V |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 5.

| Parameter | Rating |
| - | - |
| V DD toGND | -0.3V to +4.6V |
| Analog Inputs 1 | -0.3V toV DD +0.3V |
| Digital Inputs 1 | -0.3V to 4.6V or 10 mA, whichever occurs first |
| Peak Current, S orD |  |
| 3.3V Operation | 500mA |
| 2.5V Operation | 460mA |
| 1.8V Operation | 420 mA(pulsed at 1 ms, 10% duty cycle maximum) |
| Continuous Current, S orD |  |
| 3.3V Operation | 300mA |
| 2.5V Operation | 275mA |
| 1.8V Operation | 250mA |
| Operating Temperature Range | -40°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

10266-002

Figure 2. Pad Configuration

<!-- image -->

Table 6. Pad Function Descriptions

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | PadType | Description |
| - | - | - | - | - | - |
| 1 | -254 | +401 | V DD | Single | Positive Power Supply Pad. |
| 2 | -254 | -401 | IN | Single | Logic Control Input Pad. |
| 3 | +6 | -401 | S | Single | Source Pad. |
| 4 | +306 | -401 | GND | Single | Ground Pad. |
| 5 | +249 | +401 | NC | Single | No Connect. |
| 6 | +39 | +401 | D | Single | Drain Pad. |

## TEST CIRCUITS

| Page 8 of 9 Rev. B

<!-- image -->

10266-009

## OUTLINE DIMENSIONS

11-04-2011-A

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 7. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Chip Size | 735 × 925 | µm |
| Scribe Line Width | 85 × 85 | µm |
| Die Size | 820 × 1010 | µm(maximum) |
| Thickness | 304 ± 10 | µm |
| Bond Pad | 70 × 70 | µm(minimum) |
| Bond Pad Composition | 99.5 Al, 0.5 Cu | % |
| Backside | Bare | Not Applicable |
| Passivation | Nitride | Not Applicable |

## Table 8. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Epoxy adhesive |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Four first |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG841-KGD-CHIPS | -40°C to +125°C | 6-Pad Bare Die [CHIP] | C-6-3 |

<!-- image -->