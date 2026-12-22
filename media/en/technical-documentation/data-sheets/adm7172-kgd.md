<!-- lastmod 2016-03-21 -->
<!-- image -->

## Known Good Die

## FEATURES

Input voltage range: 2.3 V to 6.5 V Maximum load current: 2 A Low noise: 5 µV rms independent of output voltage at 100 Hz to 100 kHz Fast transient response: 1.5 μs for 1 mA to 1.5 A load step 60 dB PSRR at 100 kHz Low dropout voltage: 172 mV at 2 A load, VOUT = 3 V Initial accuracy: -0.5% (minimum), +1% (maximum) Accuracy over line, load, and temperature: ±1.5% Quiescent current, IGND = 0.7 mA with no load Low shutdown current: 0.25 μA at VIN = 5 V Stable with small 4.7 µF ceramic output capacitor Adjustable and fixed output voltage options: 1.2 V to 5.0 V Adjustable output from 1.2 V to VIN - VDO Precision enable Adjustable soft start

## APPLICATIONS

Regulation to noise sensitive applications: analog-to-digital converter (ADC) and digital-to-analog converter (DAC) circuits, precision amplifiers, phase-locked loops (PLLs)/ voltage controlled oscillators (VCOs), and clocking ICs Communications and infrastructure Medical and healthcare Industrial and instrumentation

## 6.5 V, 2 A, Ultralow Noise, High PSRR, Fast Transient Response CMOS LDO

[ADM7172-KGD](http://www.analog.com/adm7172?doc=adm7172-kgd.pdf)

## GENERAL DESCRIPTION

The ADM7172-KGD is a CMOS, low dropout linear regulator (LDO) that operates from 2.3 V to 6.5 V and provides up to 2 A of output current. This high output current LDO is ideal for regulation of high performance analog and mixed-signal circuits operating from 6 V down to 1.2 V rails. Using an advanced proprietary architecture, the device provides high power supply rejection and low noise and achieves excellent line and load transient response with just a small 4.7 µF ceramic output capacitor. Load transient response is typically 1.5 μs for a 1 mA to 1.5 A load step.

The ADM7172-KGD is available in a 4.2 V fixed output voltage option. Additional voltages that are available by special order are 1.3 V, 1.5 V , 1.8 V , 1.85 V , 2.0 V , 2.2 V , 2.5 V , 2.7 V , 2.75 V , 2.8 V , 2.85 V, 3.0 V , 3.8 V , 3.3 V , 4.2 V , 4.6 V , 5.0 V, and an adjustable output option.

Inrush current can be controlled by adjusting the start-up time via the soft start pin. The typical start-up time with a 1 nF soft start capacitor is 1.0 ms.

The ADM7172-KGD regulator output noise is 5 μV rms, independent of the output voltage.

Additional application and technical information can be found in the ADM7172 data sheet.

## ADM7172-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Input and Output Capacitor, Recommended Specifications....... 4 |

## REVISION HISTORY

3/16-Rev. A to Rev. B

Changes to General Description Section ...................................... 1

9/15-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................5 |
| - |
| ESD Caution...................................................................................5 |
| Pad Configuration and Function Descriptions.............................6 |
| Outline Dimensions..........................................................................7 |
| Die Specifications and Assembly Recommendations ..............7 |
| Ordering Guide .............................................................................7 |

## SPECIFICATIONS

VIN = (VOUT + 0.5 V) or 2.3 V (whichever is greater), EN = VIN, ILOAD = 10 mA, CIN = COUT = 4.7 µF, TA = 25°C for typical specifications, TJ = -40°C to +125°C for minimum/maximum specifications, unless otherwise noted.

## Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| INPUTVOLTAGE RANGE | V IN |  | 2.3 |  | 6.5 | V |
| LOAD CURRENT | I LOAD |  |  |  | 2 | A |
| OPERATING SUPPLY CURRENT | I GND | I LOAD = 0 µA |  | 0.7 | 2.0 | mA |
| SHUTDOWNCURRENT | I GND-SD | I LOAD = 2 A EN = GND,V IN = 5V |  | 4.8 0.25 | 8.7 3.8 | mA µA |
| OUTPUTVOLTAGE ACCURACY Fixed Output Voltage Accuracy Adjustable OutputVoltage Accuracy | V OUT V SENSE | I LOAD = 10 mA,T J = 25°C 100 μA < I LOAD < 2 A,V IN = (V OUT + 0.5 V) to 6.5V I LOAD =10mA 10mA<I LOAD < 2 A,V IN = (V OUT + 0.5 V) to 6.5V | -0.5 -1.5 1.194 1.182 | 1.200 | +1 +1.5 1.212 1.218 | % % V V |
| REGULATION Line Load | ∆V OUT /∆V IN ∆V OUT /∆I LOAD | V IN = (V OUT + 0.5 V) to 6.5V I | -0.1 | 0.1 | +0.1 0.3 | %/V %/A |
| SENSE INPUT BIAS CURRENT DROPOUTVOLTAGE 1 | SENSE I-BIAS | LOAD = 100 μA to 2 A 100 μA < I LOAD < 2 A,V IN = (V OUT + 0.5 V) to 6.5V |  | 1 42 |  | nA |
| OUTPUT NOISE | V DROPOUT | I LOAD = 500 mA,V OUT = 3V I LOAD = 1 A,V OUT = 3V I LOAD = 2 A,V OUT = 3V |  | 84 172 6 | 70 135 270 | mV mV mV µV rms |
| Noise Spectral Density | OUT NOISE | 10 Hz to 100 kHz, all fixed output voltages 100 Hz to 100 kHz, all fixed output voltages 100 Hz, all fixed output voltages 1 kHz, all fixed output voltages 10 kHz, all fixed output voltages 100 kHz, all fixed output voltages |  | 5 110 40 20 12 |  | µV rms nV/√Hz nV/√Hz nV/√Hz nV/√Hz dB dB |
| POWER SUPPLY REJECTION RATIO | PSRR | 100 kHz,V IN = 4.0 V,V OUT = 3V, I LOAD = 1.5 A, C SS = 0 nF 100 kHz,V IN = 3.5 V,V OUT = 3V, I LOAD = 1.5 A, C SS = 0 nF 100 kHz,V IN = 3.3 V,V OUT = 3V, I LOAD = 1.5 A, C SS = 0 nF 1 MHz,V IN = 4.0 V,V OUT = 3V, I LOAD = 1.5 A, C SS = 0 nF 1 MHz,V IN = 3.5 V,V OUT = 3V, I LOAD = 1.5 A, C SS = 0 nF 1 MHz,V IN = 3.3 V,V OUT = 3V, I LOAD = 1.5 A, C SS = 0 nF |  | 60 53 42 31 |  | dB dB dB dB |
| TRANSIENT LOAD RESPONSE | t TR-REC |  |  | 30 20 |  |  |
|  |  | Time for output voltage to settle within ±V SETTLE from V DEV for a1mAto1.5 Aload step, load step rise time= 400 ns Output voltage deviation dueto1mAto1.5Aloadstep |  | 1.5 35 |  | μs mV |
|  | V DEV V SETTLE | Output voltage deviation after transient load response time (t TR-REC ) has passed,V OUT = 5V, C OUT = 4.7 µF |  | 0.1 |  | % |
| START-UP TIME 2 | t START-UP | V OUT = 5V, C SS = 0 nF V OUT = 5V, C SS = 1 nF |  | 380 1.0 |  | µs ms |
| SOFT START CURRENT CURRENT-LIMITTHRESHOLD 3 | I SS I LIMIT | V IN = 5V | 0.5 | 1 3.3 | 1.5 3.9 | µA A |
| V OUT PULL-DOWN RESISTANCE | V OUT-PULL | EN = 0V,V OUT = 1V | 2.4 | 11 |  | kΩ |
| THERMALSHUTDOWN Thermal Shutdown Threshold Thermal Shutdown | TS SD | T J rising |  |  |  | °C |
| Hysteresis | TS SD-HYS |  |  | 150 15 |  | °C |
| UNDERVOLTAGETHRESHOLDS Input Voltage Rising Input Voltage Falling Hysteresis | UVLO RISE UVLO FALL UVLO HYS |  | 1.94 | 200 | 2.28 | V V mV |

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| EN INPUT STANDBY |  | 2.3V≤V IN ≤ 6.5V |  |  |  |  |
| EN Input Logic High | EN STBY-HIGH |  | 1.1 |  |  | V |
| EN Input Logic Low | EN STBY-LOW |  |  |  | 0.4 | V |
| EN Input Logic Hysteresis | EN STBY-HYS |  |  | 80 |  | mV |
| EN INPUT PRECISION |  | 2.3V≤V IN ≤ 6.5V |  |  |  |  |
| EN Input Logic High | EN HIGH |  | 1.11 | 1.2 | 1.27 | V |
| EN Input Logic Low | EN LOW |  | 1.01 | 1.1 | 1.16 | V |
| EN Input Logic Hysteresis | EN HYS |  |  | 100 |  | mV |
| EN Input Leakage Current | I EN-LKG | EN=V IN or GND |  | 0.1 | 1.0 | µA |
| EN Input Delay Time | TI EN-DLY | From EN rising from 0VtoV IN to 0.1V×V OUT |  | 130 |  | μs |

1 Dropout voltage is defined as the input to output voltage differential when the input voltage is set to the nominal output voltage. Dropout applies only for output voltages greater than 2.3 V.

2  Start-up time is defined as the time between the rising edge of EN to VOUT being at 90% of the nominal value.

3 Current-limit threshold is defined as the current at which the output voltage drops to 90% of the specified typical value. For example, the current limit for a 5.0 V output voltage is defined as the current that causes the output voltage to drop to 90% of 5.0 V, or 4.5 V.

## INPUT AND OUTPUT CAPACITOR, RECOMMENDED SPECIFICATIONS

## Table 2.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| MINIMUM INPUTAND OUTPUT CAPACITANCE 1 | C MIN | T A = -40°C to +125°C | 3.3 |  |  | µF |
| CAPACITOR ESR | R ESR | T A = -40°C to +125°C | 0.001 |  | 0.05 | Ω |

## ABSOLUTE MAXIMUM RATINGS

Table 3.

| Parameter | Rating |
| - | - |
| VIN toGND | -0.3V to +7V |
| VOUT toGND | -0.3V toV IN |
| EN toGND | -0.3V to +7 V |
| SS toGND | -0.3V toV IN |
| SENSE toGND | -0.3V to +7 V |
| Storage Temperature Range | -65°C to +150°C |
| Operating Junction Temperature Range | -40°C to +125°C |
| Soldering Conditions | JEDEC J-STD-020 |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 1. Pad Configuration

<!-- image -->

Table 4. Pad Function Descriptions

| Pad | X-Axis (µm) | Y-Axis (µm) | Mnemonic | PadType | Description |
| - | - | - | - | - | - |
| 1A | -392.275 | +799.55 | VOUT1A | Triple | Regulated OutputVoltage, Triple Bond Pad. |
| 1B | -392.275 | +607.9 | VOUT1B | Triple | Regulated OutputVoltage, Triple Bond Pad. |
| 1C | -392.275 | +483.05 | VOUT1C | Triple | Regulated OutputVoltage, Triple Bond Pad. |
| 2A | -392.275 | +306.2 | VOUT2A | Triple | Regulated OutputVoltage, Triple Bond Pad. |
| 2B | -392.275 | +120.8 | VOUT2B | Triple | Regulated OutputVoltage, Triple Bond Pad. |
| 2C | -392.275 | -8.35 | VOUT2C | Triple | Regulated OutputVoltage, Triple Bond Pad. |
| 3 | -392.25 | -424.55 | SENSE | Single | Sense Input. |
| 4 | -392.25 | -660.925 | SS | Single | Soft Start. |
| 5 | +400 | -501.6 | EN | Single | Regulator Enable. |
| 6A | +399.8 | -366.225 | GNDA | Double | Ground, Double Bond Pad. |
| 6B | +399.8 | -271.225 | GNDB | Double | Ground, Double Bond Pad. |
| 7A | +246.6 | -70.8 | VIN1A | Triple | Regulator Input Supply, Triple Bond Pad. |
| 7B | +246.6 | +33.7 | VIN1B | Triple | Regulator Input Supply, Triple Bond Pad. |
| 7C | +246.6 | +268.9 | VIN1C | Triple | Regulator Input Supply, Triple Bond Pad. |
| 8A | +246.6 | +462.75 | VIN2A | Triple | Regulator Input Supply, Triple Bond Pad. |
| 8B | +246.6 | +588.7 | VIN2B | Triple | Regulator Input Supply, Triple Bond Pad. |
| 8C | +246.6 | +818.1 | VIN2C | Triple | Regulator Input Supply, Triple Bond Pad. |

## OUTLINE DIMENSIONS

08-21-2015- A

Figure 2. 8-Pad Bare Die [CHIP] (C-8-5) Dimensions shown in millimeters

<!-- image -->

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit |
| - | - | - |
| Die Size (Maximum) | 1020 × 1940 | µm |
| Bond Pad (Minimum) | 70 × 70 | µm |
| Thickness | 203.2 | µm |
| Scribe Line Width | 80 | µm |
| Bond Pad Composition | AlCu (0.5%) | % |
| Passivation Type | Nitride | Not applicable |
| Backside Bias | GND | Not applicable |

## Table 6. Assembly Recommendations

| AssemblyComponent | Recommendation |
| - | - |
| Die Attach | Ablestik 8290 |
| Bonding Method | 1.2 mil gold |

## ORDERING GUIDE

| Model | OutputVoltage (V) | TemperatureRange | Package Description | Package Option |
| - | - | - | - | - |
| ADM7172-4.2-KGD-WP | 4.2 | -40°C to +125°C | 8-Pad Bare Die [CHIP] | C-8-5 |

<!-- image -->