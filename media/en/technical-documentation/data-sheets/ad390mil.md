<!-- lastmod 2016-04-20 -->
<!-- image -->

## 1.1 Scope.

This specification covers the device requirements for a hybrid quad 12-bit voltage output D/A converter with doublebufferedlatches.

## 1.2 Part Number.

The complete part number per Table 1 of this specification is as follows:

Device

Part Number

-1.

AD390SD/883B

-2

AD390TD/883B

## 1.2.3 Case Outline.

See Appendix 1 of General Specification ADI-H-1000: package outline: DH-28.

## 1.3 Absolute Maximum Ratings. (TA = + 25°C unless otherwise noted)

|  | . 0 to + 18V |
| - | - |
| + Vs to DGND .. | .0 to -18V |
| -- Vs to DGND . | -1.0V to +7V |
| Digital Inputs (Pins 1-12, 23-28) to DGND |  |
| Ref In to DGND | .±Vs |
| AGND to DGND .. | ：±0.6V .Infinite |
| Analog Outputs (Pins 16, 18-21) Short to AGND orDGND,Momentary Shorts to±Vs | -65°℃to+150°℃ |
| Storage Temperature Range . . |  |
| Lead Temperature (Soldering 10sec) | +300℃ |

## 1.5 Thermal Characteristics.

Thermal Resistance 0jc = 8°C/W

0JA = 25℃/W

## Quad 12-Bit MicroprocessorCompatible D/A Converter

AD390

| AD390 -SPECIFICATI0NS |  |  |  |  |  |  |  |  |
| - | - | - | - | - | - | - | - | - |
| Test | Symbol | Device | Design Limit @+25℃ (-55°℃to +125°C) | Sub Group 1 | Sub Group 2,3 | Sub.. Group 4 | Test Condition' | Units |
| Data Input Voltage High End Point Electrical | HIA | -1,2 -1,2 | 2.0(2.0) 5.5(5.5) | 2.0 |  | 2.0 | Test Limits Apply to Pins 1-12. Design Limits Apply.to  Pins 23--28. | Vmin Vmax Vmin |
| Data Input Voltage Low End Point Electrical | V1L. | -1,2 -1,2 | 0.0(0.0) 0.8(0.8) | 0.8 |  | 0.8 | Test Limits Apply to Pins 1-12. Design Limits Apply to Pins 23-28. | Vmin .V max |
| Input Current High End Point Electrical | IH | -1,2 -1,2 | 1200 (1200) | 1200 |  |  | Test Limits Apply to Pins 1--12. Design Limits Apply to Pins 23-28, | μA max |
| Input Current Low End Point Electrical | InL | -1,2 -1,2 | 400 (400) | 400 |  |  | Except for Pin 24 Which is 3X. | μA max |
| Output Voltage Range | VouT | -1,2 | 10(10) 10(10) |  |  | 10 10 |  | xA+ -—Vmin |
| Output Current Range Gain Error | IoR AE | -1,2 -1 -2 -1,2 | 5(5) 0.1 0.05 | 0.1 |  | 0.05 | @ ± 10VOutput ' · With External +10,000 Ref | mAmin ± % FSR max2 |
| End Point Electrical Gain Error Temperature Coefficient | TCAE | -1 -2 -1 | (40) (20) | 0.2 | 10 |  | With Internal Reference | ±ppm/C max |
|  | Vos | -2 -1 -2 -1,2 | (10) (5) 0.05 |  | 5 |  | With External Reference | ±ppm/C max |
| Offset Error End Point Electrical |  |  | 0.025 (10) | 0.05 0.1 | 10 | 0.025 |  | ±% FSR max |
| Bipolar ZeroTemperature Coefficient Differential Linearity3 Error | TCBpz DLE | -1 -2 -1 2 | (5) 3/4 1/2 | 3/4 1 | 5 | 1/2 | VBpFs = ± 10V | ± ppm/C max ± LSB max |
| End Point Electrical Linearity Error4 End Point Electrical | LE | -1,2 -1 -2 -1,2 | 3/4 1/2 | 3/4 1 |  | 1/2 |  | ±LSB max |
| Linearity Error TemperatureCoefficient | TCLE | -1 -2 | (3/4) (1/2) |  | 3/4 1/2 |  |  | ± LSB max |
| PositiveSummationError End Point Electrical | EPE | -1 -1,2 | 3/4 1/2 | 3/4 |  | 1/2 |  | ± LSB max |
| NegativeSummationError End Point Electrical | ENE | -1 -2 -1,2 | 3/4 1/2 | 1 3/4 |  |  |  | ± LSB max |
| Reference Output | REFoUT | -1,2 |  | 1 9.997 |  | 1/2 | RL=6.8kΩ | Vmin Vmax |
| Power Supply Voltages? |  | -1,2 | 9.997 10.003 | 10.003 |  |  |  | ±Vmin |
|  | Vs | -1,2 | 13.5 16.5 |  |  |  |  | ±Vmax |

AD390

| Test | Symbol &#124; Device |  | Design Limit @+25℃ (-55°℃to +125°℃) | 210nb Sub Group 1 | Sub Group 2,3 | Sub Group 4 | Test Condition' | . Units |
| - | - | - | - | - | - | - | - | - |
| Power Supply.Currents: | IEE Lcc | -1,2g. | 100 35 | 100 35 | 120 35 |  | No Load | -mA max +mA max |
| Power Supply Gain SensitivityDelta Gain/ Delta Vs( + Vs and - Vs) | PSRR | -1,2 | 0.0067 |  |  | 0.0067 | Input Bits = 1111 1111 1111 | ±% FS/% |
| Timing Specifications Chip Select Pulse Width | MV1 | -1 -2 | 100. |  |  |  | See Figure 2 | ns min |
| Address Select Low Time | tWP | -1 -2 | 100 |  |  |  | See Figure 2 | ns min |
| Data Valid Before AO Rising Edge | tow | -1 2 | 50- |  |  |  | See Figure 2 | ns min |
| Data Valid After AO Rising Edge | tDH | 一 1 一 2 | 10 |  |  |  | See Figure 2 | ns min |
| Chip Select Valid Before A1 Low | SV1 | 2 | 0 |  |  |  | See Figure 2 | ns min |
| Output Voltage Settling Time | tSETT | -1 | 8 |  |  |  | See Figure 2 | μs max |

NOTES

'T = + 25°C and ±Vs = ± 15V unless otherwise specified.

AD390 can be usedwith supplies as lowas±11.4V(seeAD390commercialdata shcet).

2FSR means Full-Scale Range and is equal to 20V for a ± 10V bipolar range.

3Monotonicity is tested for over the full military temperature.

Integral Nonlinearity is ameasure of the maximum deviation from a straight line passing through theend points of the transfer function.

Table 1.

## 3.2.1 Functional Block Diagram and Terminal Assignments.

<!-- image -->

| Digital Input Code | Analog Output Voltage |
| - | - |
| 000000000000 010000000000 100000000000 1000.00000001 1100 0000 0000 1111 1111 11111 | - 10.000V : -- Full Scale -5.000V -1/2 Scale 0.000V Zero +4.88mV. +1LSB +5.000V + 1/2 Scale + 9.9951V +FullScale -1LSB |

Figure 1. Timing Diagram

<!-- image -->

REV. C