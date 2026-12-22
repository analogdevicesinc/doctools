<!-- lastmod 2015-12-01 -->
<!-- image -->

## Known Good Die

## FEATURES

25 MHz speed On-chip SIN lookup table On-chip, 10-bit DAC Serial loading Power-down option Temperature range: -40°C to +85°C 200 mW power consumption Known good die (KGD): these die are fully guaranteed to

data sheet specifications

## APPLICATIONS

Frequency stimulus/waveform generation Frequency phase tuning and modulation Low power RF/communications systems Liquid and gas flow measurement Sensory applications: proximity, motion, and defect

detection

Test and medical equipment

## 25 MHz Direct Digital Synthesizer, Waveform Generator

[AD9832-KGD](http://www.analog.com/AD9832-KGD?doc=AD9832-KGD.pdf)

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=AD9832-KGD.pdf&product=AD9832-KGD&rev=A)

## GENERAL DESCRIPTION

The AD9832-KGD is a numerically controlled oscillator employing a phase accumulator, a sine look-up table, and a 10bit digital-to-analog converter (DAC) integrated on a single CMOS chip. Modulation capabilities are provided for phase modulation and frequency modulation.

Clock rates up to 25 MHz are supported. Frequency accuracy can be controlled to one part in 4 billion. Modulation is effected by loading registers through the serial interface.

A power-down bit lets the user power down the AD9832-KGD when it is not in use, the power consumption being reduced to 5 mW (5 V) or 3 mW (3 V).

Similar DDS products can be found at www.analog.com/DDS.

Additional application and technical information can be found in the AD9832 data sheet.

## FUNCTIONAL BLOCK DIAGRAM

Figure 1.

<!-- image -->

11672-001

## AD9832-KGD

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Timing Characteristics ................................................................ 5 |

## REVISION HISTORY

7/13-Rev. 0 to Rev. A

Changes to Ordering Guide ............................................................ 8

6/13-Revision 0: Initial Version

| Absolute Maximum Ratings ............................................................6 |
| - |
| ESD Caution...................................................................................6 |
| Pad Configuration and Function Descriptions.............................7 |
| Outline Dimensions..........................................................................8 |
| Die Specifications and Assembly Recommendations ..............8 |
| Ordering Guide .............................................................................8 |

## SPECIFICATIONS

VDD = +5 V ± 5%; AGND = DGND = 0 V; TA = TMIN to TMAX; REFIN = REFOUT; RSET = 3.9 kΩ; RLOAD = 300 Ω for IOUT, unless otherwise noted. Also, see Figure 2.

## Table 1.

| Parameter 1 | AD9832-KGD | Unit | Test Conditions/Comments |
| - | - | - | - |
| SIGNAL DAC SPECIFICATIONS |  |  |  |
| Resolution ) | 10 | Bits MSPSnom mAnom |  |
| Update Rate (f MAX | 25 |  |  |
| IOUT Full Scale | 4 |  |  |
|  | 4.5 | mAmax |  |
| Output Compliance | 1.35 | V max | 3V power supply |
| DC Accuracy |  |  |  |
| Integral Nonlinearity | ±1 | LSB typ |  |
| Differential Nonlinearity | ±0.5 | LSB typ |  |
| DDS SPECIFICATIONS 2 |  |  |  |
| Dynamic Specifications |  |  |  |
| Signal-to-Noise Ratio | 50 | dB min | f MCLK = 25 MHz, f OUT = 1MHz |
| Total Harmonic Distortion | -53 | dBc max | f MCLK = 25 MHz, f OUT = 1MHz |
| Spurious-Free Dynamic Range (SFDR) 3 Narrow Band (±50 kHz) | -72 | dBc min | f MCLK = 6.25 MHz, f OUT = 2.11MHz 5V power supply |
| Wideband (±2 MHz) |  |  |  |
|  | -50 | dBc min |  |
| Clock Feedthrough | -60 | dBc typ |  |
| Wake-UpTime 4 | 1 | ms typ |  |
| Power-Down Option | Yes |  |  |
| VOLTAGE REFERENCE |  |  |  |
| Internal Reference @25°C | 1.21 | V typ |  |
| T MIN to T MAX | 1.21 ± 7% | V min/V max |  |
| REFIN Input Impedance | 10 | MΩtyp |  |
| Reference Temperature Coefficient (TC) | 100 | ppm/°C typ |  |
| REFOUT Output Impedance | 300 | Ωtyp |  |
| LOGIC INPUTS |  |  |  |
| Input HighVoltage,V INH | V DD - 0.9 | V min |  |
| Input LowVoltage,V INL | 0.9 | V max |  |
| Input Current, I INH | 10 | µA max |  |
| Input Capacitance, C IN | 10 | pF max |  |
| POWER SUPPLIES |  |  |  |
| AVDD | 2.97/5.5 | V min/V max |  |
| DVDD | 2.97/5.5 | V min/V max |  |
| I AA | 5 | mAmax | 5V power supply |
| I DD | 2.5 + 0.4/MHz | mAtyp | 5V power supply |
| I AA + I DD 5 | 15 | mAmax mAmax | 3V power supply 5V power supply |
| Low Power Sleep Mode | 24 350 | µA max |  |

Figure 2. Test Circuit by Which Specifications Were Tested

<!-- image -->

## TIMING CHARACTERISTICS

VDD = +5 V ± 5%; AGND = DGND = 0 V, unless otherwise noted.

## Table 2.

| Parameter | Limit atT MIN toT MAX (B Version) | Unit | Test Conditions/Comments |
| - | - | - | - |
| t 1 | 40 | ns min | MCLK period |
| t 2 | 16 | ns min | MCLK high duration |
| t 3 | 16 | ns min | MCLK low duration |
| t 4 | 50 | ns min | SCLK period |
| t 5 | 20 | ns min | SCLK high duration |
| t 6 | 20 | ns min | SCLK low duration |
| t 7 | 15 | ns min | FSYNC to SCLK falling edge setup time |
| t 8 | 20 | ns min | FSYNC to SCLK hold time |
|  | SCLK - 5 | ns max |  |
| t 9 | 15 | ns min | Data setup time |
| t 10 | 5 | ns min | Data hold time |
| t 11 | 8 | ns min | FSELECT, PSEL0, PSEL1 setup time before MCLK rising edge |
| t 11A 1 | 8 | ns min | FSELECT, PSEL0, PSEL1 setup time after MCLK rising edge |

## Timing Diagrams

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 3.

| Parameter | Rating |
| - | - |
| AVDD toAGND | -0.3V to +7V -0.3V to +7V |
| DVDD toDGND |  |
| AVDD toDVDD | -0.3V to +0.3V |
| AGND toDGND | -0.3V to +0.3V |
| Digital I/O Voltage toDGND | -0.3V toDVDD + 0.3V |
| Analog I/O Voltage toAGND | -0.3V to AVDD + 0.3V |
| Operating Temperature Range Industrial (B Version) | -40°C to +85°C |
| Storage Temperature Range | -65°C to +150°C |
| Maximum Junction Temperature | 150°C |
| Lead Temperature, Soldering Vapor Phase (60 sec) Infrared (15 sec) | 215°C |
|  | 220°C |
| ESD Rating | >4500V |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## ESD CAUTION

<!-- image -->

## PAD CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 6. Pad Configuration

<!-- image -->

## Table 4. Pad Function Descriptions

| Pad No. | X-Axis(µm) | Y-Axis(µm) | Mnemonic | PadType | Description |
| - | - | - | - | - | - |
| 1 | -1130 | +790.1 | REFOUT | Single | Voltage Reference Output. |
| 2 | -1132.1 | +402.9 | DVDD | Single | Positive Power Supply for the Digital Section. |
| 3 | -1132.1 | +232 | DVDD | Single | Positive Power Supply for the Digital Section. |
| 4 | -1130 | -240.4 | DGND | Single | Digital Ground |
| 5 | -1130 | -415 | DGND | Single | Digital Ground |
| 6 | -1130 | -767.9 | MCLK | Single | Digital Clock Input |
| 7 | -763.2 | -1105 | SCLK | Single | Serial Clock, Logic Input |
| 8 | -351.7 | -1105 | SDATA | Single | Serial Data In, Logic Input |
| 9 | +343.9 | -1105 | FSYNC | Single | Data Synchronization Signal, Logic Input. |
| 10 | +771.8 | -1105 | FSELECT | Single | Frequency Select Input |
| 11 | +1130 | -747.2 | PSEL1 | Single | Phase Select Input |
| 12 | +1130 | -354 | PSEL0 | Single | Phase Select Input |
| 13 | +1130 | +169 | AGND | Single | Analog Ground |
| 14 | +1130 | +346.9 | AGND | Single | Analog Ground |
| 15 | +1130 | +787.6 | IOUT | Single | Current Output |
| 16 | +801 | +1105 | AVDD | Single | Positive Power Supply for the Analog Section |
| 17 | +618.2 | +1105 | AVDD | Single | Positive Power Supply for the Analog Section |
| 18 | +226.6 | +1102.9 | COMP | Single | Compensation Pin |
| 19 | -408.1 | +1102.9 | FS ADJUST | Single | Full-Scale Adjust Control. |
| 20 | -851.5 | +1102.9 | REFIN | Single | Voltage Reference Input. |

## OUTLINE DIMENSIONS

06-21-2013-A

Figure 7. 20-Pad Bare Die [CHIP] (C-20-1)

<!-- image -->

Dimensions shown in millimeters

## DIE SPECIFICATIONS AND ASSEMBLY RECOMMENDATIONS

## Table 5. Die Specifications

| Parameter | Value | Unit 1 |
| - | - | - |
| Chip Size | 2600 × 2600 | μm |
| Scribe Line Width | 100 × 150 | μm |
| Die Size | 2500 × 2450 | mm(maximum) |
| Thickness | 280 | μm |
| Bond Pad | 92 × 92 | μm(minimum) |
| Bond Pad Composition | 98.5% Al, 1%Si, 0.5% Cu | % |
| Backside | Bare | N/A |
| Passivation | Nitride | N/A |

## Table 6. Assembly Recommendations

| Assembly Component | Recommendation |
| - | - |
| Die Attach | No special requirements |
| Bonding Method | Gold ball or aluminum wedge |
| Bonding Sequence | Pads 4 & 5 First |

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| AD9832-KGD-CHIPS | -40°C to +85°C | 20-Pad Bare Die [CHIP] | C-20-1 |

<!-- image -->