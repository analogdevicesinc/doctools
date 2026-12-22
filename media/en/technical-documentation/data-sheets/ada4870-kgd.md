<!-- lastmod 2015-12-01 -->
<!-- image -->

## Known Good Die

## FEATURES

Ideal  for driving high capacitive  or low resistive  loads Wide supply range: 10 V to 40 V High output current drive: 1 A Wide output voltage swing: 37 V swing with 40 V supply High slew rate: 2500 V/µs High bandwidth: 52 MHz large signal, 70 MHz small signal Low noise: 2.1 nV/√Hz Quiescent current: 32.5 mA Power down: 0.75 mA Short-circuit protection and flag Current limit:  1.2 A Thermal protection

## APPLICATIONS

Envelope tracking Power FET driver Ultrasound Piezo drivers PIN diode drivers Waveform generation Automated test equipment (ATE) CCD panel drivers Composite amplifiers

## GENERAL DESCRIPTION

The ADA4870-KGD is a unity-gain stable, high speed current feedback amplifier capable of delivering 1 A of output current and 2500 V/µs slew rate from a 40 V supply. Manufactured using the Analog Devices, Inc., proprietary high voltage extra fast complementary bipolar (XFCB) process, the innovative architecture of the ADA4870-KGD enables high output power, high speed signal processing solutions in applications that require driving a low impedance load.

The ADA4870-KGD is ideal for driving high voltage power FETs, piezo transducers, PIN diodes, CCD panels, and a variety of other demanding applications that require high speed from high supply voltage at high output current.

## High Speed, High Voltage, 1 A Output Drive Amplifier

[ADA4870-KGD](http://www.analog.com/ADA4870?doc=ADA4870-KGD.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The ADA4870-KGD is available in a 26-pad bare die. The ADA4870-KGD operates over the industrial temperature range (-40°C to +85°C).

Additional application and technical information can be found in the ADA4870 data sheet.

Known Good Die (KGD): these die are fully guaranteed to data sheet specifications.

## ADA4870-KGD

## TABLE OF CONTENTS

| Features...........................................................................................1 |
| - |
| Applications...................................................................................1 |
| FunctionalBlock Diagram............................................................1 |
| General Description......................................................................1 |
| Revision History............................................................................2 |
| Specifications.................................................................................3 |
| ±20 VSupply..............................................................................3 |
| ±5 VSupply................................................................................4 |

## REVISION HISTORY

10/14-Revision 0: Initial Version

## Known Good Die

| AbsoluteMaximum Ratings.........................................................6 |
| - |
| ESD Caution...............................................................................6 |
| Pin Configurationand Function Descriptions............................7 |
| Outline Dimensions......................................................................8 |
| Die Specifications andAssembly Recommendations.............8 |
| Ordering Guide..........................................................................8 |

## SPECIFICATIONS

## ±20 V SUPPLY

TCASE = 25°C, AV = -5, RF = 1.21 kΩ, RG = 243 Ω, CL = 300 pF, RS = 5 Ω, unless otherwise noted.

## Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DYNAMICPERFORMANCE |  |  |  |  |  |
| -3 dB Bandwidth | V OUT =2 V p-p |  | 60 |  | MHz |
|  | V OUT =2 V p-p,A V = +2 V OUT =20 V p-p |  | 70 52 |  | MHz MHz |
| Slew Rate (Peak) |  |  |  |  | V/µs |
|  | V OUT =30 V step,A V = +2 |  | 2500 |  |  |
| Settling Timeto 0.1% | V OUT =10 V step |  | 82 |  | ns |
| NOISE/DISTORTION PERFORMANCE |  |  |  |  |  |
| HarmonicDistortion,HD2/HD3 | f =30MHz,V OUT =20Vp-p,A V =-10 |  | -40/-39 |  | dBc |
|  | f = 1MHz, V OUT = 20 V p-p,A V = -10 |  | -91/-74 |  | dBc |
|  | f =0.1MHz,V OUT =20Vp-p,A V =-10 |  | -95/-96 |  | dBc |
|  | f =1MHz,V OUT =20Vp-p,R L =25Ω,A V =-10 |  | -70/-77 |  | dBc |
|  | f =0.1MHz,V OUT =20Vp-p,R L =25Ω,A V =-10 |  | -79/-99 |  | dBc |
| Input Voltage Noise Density | f = 100 kHz |  | 2.1 |  | nV/√Hz |
| Input Current Noise Density | f = 100 |  |  |  |  |
| INP INN | kHz |  | 4.2 47 |  | pA/√Hz pA/√Hz |
| DC PERFORMANCE |  |  |  |  |  |
| Input Offset Voltage |  | -15 | -1 | +10 | mV |
| Input Offset Voltage Drift |  |  | 4 |  | µV/°C |
| Input Bias Current |  |  |  |  |  |
| Noninverting Input |  |  | 9 | 23 | µA |
| Inverting Input |  |  | -12 | -25 | µA |
| Input Bias Current Drift,Inverting Input |  |  | 24 |  | nA/°C |
| Open-Loop Transresistance |  |  | 2.5 |  | MΩ |
| INPUTCHARACTERISTICS |  |  |  |  |  |
| Input Resistance | INP |  | 2 |  | MΩ |
| Input Capacitance | INP |  | 0.75 |  | pF |
| InputCommon-ModeVoltageRange(V ICM ) |  |  | ±18 |  | V |
| Common-ModeRejection Ratio | V ICM = ±2V, ±18 V | 58 | 60 |  | dB |
| SD PIN(SHUTDOWN) |  |  |  |  |  |
| Input Voltages | High (enabled) | V EE + 1.1 |  | V EE + 5 | V |
|  | Low(power-down) | V EE |  | V EE + 0.9 | V |
| Input Bias Current | Enabled (SD =V EE + 5V) |  | 110 |  | µA |
|  | Powerdown SD =V EE ) |  | -50 |  | µA |
| ON PIN (RESETANDSHORT-CIRCUIT |  |  |  |  |  |
| Input Voltages | High (power-down) | V EE + 1.8 |  | V EE + 5 | V |
| Input Bias Current | Low(enabled) Enabled (ON =V EE ) | V EE | -75 | V EE + 1.3 | V µA |
|  | Powerdown (ON =V EE + 5V) |  | 100 |  | µA |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| OutputVoltageRange | R G =1.2 kΩ, R L =open |  | ±18.6 |  | V |
|  | R G =1.2 kΩ, R L =50 Ω |  | ±18 |  | V |
| OutputCurrent Drive |  |  | 1 |  | A |
| Short-Circuit Protection Current Limit | ON =floating |  | 1.2 |  | A |

## ADA4870-KGD

## Known Good Die

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range |  | 10 |  | 40 | V |
| Quiescent Current | SD =V EE + 5V, ON =V EE |  | 32.5 | 33 | mA |
|  | SD =V EE , ON =notapplicable |  | 0.75 | 1 | mA |
|  | SD =V EE + 5V, ON =V EE +5 V |  | 5.1 | 5.8 | mA |
| PositivePowerSupply Rejection Ratio |  | 67 | 69 |  | dB |
| NegativePowerSupply Rejection Ratio |  | 62 | 64 |  | dB |

## ±5 V SUPPLY

TCASE = 25°C, AV = -5, RF = 1.21 kΩ, RG = 243 Ω, CL = 300 pF, RS = 5 Ω, unless otherwise noted.

## Table 2.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| DYNAMICPERFORMANCE |  |  |  |  |  |
| -3 dB Bandwidth | V OUT =2 V p-p |  | 52 |  | MHz |
| Settling Timeto 0.1% | V OUT =2 V step |  | 55 |  | ns |
| NOISE/DISTORTION PERFORMANCE |  |  |  |  |  |
| HarmonicDistortion,HD2/HD3 | f = 30 MHz,V OUT =2 V p-p,A V = -10 |  | -42/-38 |  | dBc |
|  | f = 1MHz, V OUT = 2V p-p,A V = -10 |  | -90/-88 |  | dBc |
|  | f =0.1MHz,V OUT =2Vp-p,A V =-10 |  | -101/-107 |  | dBc |
|  | f =1MHz,V OUT =2Vp-p,R L =25Ω,A V = -10 OUT =2Vp-p,R L =25Ω,A V =-10 |  | -70/-66 |  | dBc |
|  | f =0.1MHz,V |  | -85/-86 |  | dBc |
| Input Voltage Noise Density | f = 100 kHz |  | 2.1 |  | nV/√Hz |
| Density |  |  |  |  |  |
| Input Current Noise | f = 100 kHz |  |  |  |  |
| INP |  |  | 4.2 |  | pA/√Hz |
| INN |  |  | 47 |  | pA/√Hz |
| DC PERFORMANCE |  |  |  |  |  |
| Input Offset Voltage |  | -15 | -4 | +5 | mV |
| Input Offset Voltage Drift |  |  | 14 |  | µV/°C |
| Input Bias Current |  |  |  |  |  |
| Noninverting Input |  |  | 13 | 23 | µA |
| Inverting Input |  |  | -5 | -18 | µA |
| Input Bias Current Drift,Inverting Input |  |  | 10 |  | nA/°C |
| Open-Loop |  |  | 1.9 |  | MΩ |
| Transresistance |  |  |  |  |  |
| INPUTCHARACTERISTICS |  |  |  |  |  |
| Input Resistance | INP |  | 2 |  | MΩ |
| Input Capacitance | INP |  | 0.75 |  | pF |
| InputCommon-ModeVoltageRange(V ICM ) |  |  | ±3.0 |  | V |
| Common-ModeRejection Ratio | V ICM = ±0.5 V, ±3.0 V | 57 | 59 |  | dB |
| SD PIN(SHUTDOWN) |  |  |  |  |  |
| Input Voltages | High (enabled) | V EE + 1.1 |  | V EE + 5 | V |
|  | Low(power-down) | V EE |  | V EE + 0.9 | V |
| Input Bias Current | Enabled (SD =V EE + 5V) |  | 110 |  | µA |
|  | Powerdown (SD =V EE ) |  | -65 |  | µA |
| ON PIN (RESET ANDSHORT-CIRCUIT PROTECTION) |  |  |  |  |  |
| Input Voltages | High (power-down) | V EE + 1.8 |  | V EE + 5 | V |
|  | Low(enabled) | V EE |  | V EE + 1.3 | V |
| Input Bias Current | Enabled (ON =V EE ) |  | -75 |  | µA |
|  | Powerdown (ON =V EE + 5V) |  | 100 |  | µA |

## Known Good Die

## ADA4870-KGD

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| OUTPUT CHARACTERISTICS |  |  |  |  |  |
| OutputVoltageRange | R G =1.2 kΩ, R L =open |  | ±3.7 |  | V |
| OutputCurrent Drive |  |  | 1 |  | A |
| Short-Circuit Protection Current Limit | ON =floating |  | 1.2 |  | A |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range |  | 10 |  | 40 | V |
| Quiescent Current | SD =V EE + 5V, ON =V EE |  | 28 | 30 | mA |
|  | SD =V EE , ON =notapplicable |  | 0.65 | 1 | mA |
|  | SD =V EE + 5V, ON =V EE +5 V |  | 4.7 | 5.5 | mA |
| PositivePowerSupply Rejection Ratio |  | 66 | 68 |  | dB |
| NegativePowerSupply Rejection Ratio |  | 61 | 63 |  | dB |

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| Supply Voltage | 42V |
| Common-ModeInputVoltageRange | V EE to V CC |
| Differential Input VoltageRange | ±0.7 V |
| StorageTemperatureRange | -65°C to +150°C |
| Operating TemperatureRange | -40°C to +85°C |
| Lead Temperature (Soldering,10 sec) | 300°C |
| Junction Temperature | 150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

12203-002

Figure 2. Pad Configuration

Table 4. Pad Function Descriptions

| Pad No. | X-Axis (µm) | Y-Axis (µm) | Mnemonic | Description |
| - | - | - | - | - |
| 1 | 18.525 | 747.075 | V CC | Positive Power Supply Input |
| 2 | -1235.175 | +751.875 | TFL | Thermal Monitor and Short-Circuit Flag (Referenced to VEE) |
| 3 | -1286.125 | +624.875 | SD | Shutdown (Active Low, Referenced to VEE) |
| 4 | -1286.525 | +532.175 | ON | Turn On/Enable (Active Low, Referenced to VEE) |
| 5 | Not applicable | Not applicable | Not applicable | Not applicable |
| 6 | -1288.625 | -65.725 | INP | Noninverting Input |
| 7 | -1290.275 | -272.175 | INN | Inverting Input |
| 8 | -1290.275 | -364.875 | OUT | Output |
| 9 | Not applicable | Not applicable | Not applicable | Not applicable |
| 10 | -168.475 | -732.375 | V EE | Negative Power Supply Input |
| 11 | -64.175 | -732.325 | V EE | Negative Power Supply Input |
| 12A | +46.125 | -316.075 | V EE | Negative Power Supply Input |
| 12B | +139.025 | -316.075 | V EE | Negative Power Supply Input |
| 13A | +1037.875 | -316.025 | V EE | Negative Power Supply Input |
| 13B | +1140.175 | -316.025 | V EE | Negative Power Supply Input |
| 14A | +1311.275 | -272.125 | OUT | Output |
| 14B | +1311.275 | -177.225 | OUT | Output |
| 15A | +1311.275 | -82.975 | OUT | Output |
| 15B | 1311.275 | 11.225 | OUT | Output |
| 16A | 1311.275 | 106.675 | OUT | Output |
| 16B | 1311.275 | 210.875 | OUT | Output |
| 17A | 1311.275 | 314.225 | OUT | Output |
| 17B | 1311.275 | 418.425 | OUT | Output |
| 18A | 861.925 | 338.375 | VCC | Positive Power Supply Input |
| 18B | 636.425 | 336.725 | V CC | Positive Power Supply Input |
| 19A | 543.725 | 336.725 | V CC | Positive Power Supply Input |
| 19B | 320.675 | 337.225 | V CC | Positive Power Supply Input |
| 20 | 119.125 | 747.075 | V CC | Positive Power Supply Input |

## OUTLINE DIMENSIONS

Figure 3. 26-Pad Bare Die [CHIP] (C-26-1) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Scribe LineWidth | 75 | µm |
| Die Size | 2965 (x) × 1825 (y) | µm |
| Thickness | 10 | mils |
| Backside | Ti 1000 Å, Ni 3000 Å, Au 1000 Å (Au outermost) | Notapplicable |
| Passivation | 5 µmPolyimideon top of 1µmOxynitride | Notapplicable |
| BondPads (Minimum) | 72 × 72 | µm |
| BondPadComposition | AlCu (0.5%) | % |
| ESD |  |  |
| HumanBodyModel(HBM) | 4 | kV |
| Field-Induced Charged DeviceModel (FICDM) | 1.25 | kV |

## Table 6. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | Cookson D591-3B sinteredAg conductive |
| MinimumBondLineThickness | 1.0 milsminimum |
| Bonding Sequence | Unspecified |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADA4870-KGD-DF | -40°C to +85°C | 26-Pad Bare Die [CHIP] | C-26-1 |
| ADA4870-KGD-WP | -40°C to +85°C | 26-Pad Bare Die [CHIP] | C-26-1 |

<!-- image -->

09-19-2014- A