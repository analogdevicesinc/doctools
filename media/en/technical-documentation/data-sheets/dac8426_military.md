<!-- lastmod 2016-02-12 -->
<!-- image -->

## 1.1 Scope.

This specification covers the detail requirement for a quad 8-bit CMOS digital-to-analog converter with output voltage amplifiers and internal 1o V voltage reference. The internal latches provide direct interface for most microprocessors. The DAC-8426 operates with either a dual or single power supply.

It is highly recommended that this data sheet be used as a baseline for new military or aerospace specification control drawings.

## 1.2 Part Number.

The complete part numbers per Table 1 of this specification is as follows:

Device

Part Number

Package

-1

DAC-8426AR/883

R

## 1.2.3 Case Outline.

Letter Case Outline (Lead Finish per MIL-M-38510)

R 20-Lead Ceramic Dual-in-Line Package (Cerdip)

## 1.3 Absolute Maximum Ratings. (TA= +25°C unless otherwise noted)

| VDD to AGND or DGND ... | -0.3 V,+17 V |
| - | - |
| Vss to AGND or DGND | . . -7 V, Vdd |
| Vdd to Vss ... | -0.3 V,+24 V |
| AGND toDGND ... | -0.3V,+5V |
| Digital Input Voltage to DGND | -0.3 V, VDD |
| VREFOUT tO AGND | -0.3 V, VDD |
| Vour to AGND ... | . Vss, VDD |
| Power Dissipation to +75°℃ | .500 mW |
| Derate above 75°℃ by . . . . .: | . . 6.4 mW/C |
| Operating Temperature Range .. | .-55°℃ to +125°℃ |
| Junction Temperature Range (Tj) . . . . | -65°℃ to +150°C |
| Storage Temperature Range .. | -65°℃ t0+150℃ |
| Lead Temperature (Soldering 60 sec) ... . | ..+300C |

## 1.5 Thermal Characteristics.

Thermal Resistance 01c = 7°C/W 0JA = 70C/W max

## Quad 8-Bit CM0S D/A Converter with Internal 10 V Reference

DAC-8426

## DAC-8426-SPECIFICATI0NS

Table 1.

| Test | Symbol | Device Types | Limits Min Max | Limits Min Max | Group A Subgroups | Conditions1 | Units |
| - | - | - | - | - | - | - | - |
| Resolution | N | All | 8 |  | 1,2,3 | TA=+25°℃,-55°C&+125°℃ | Bits |
| Total Unadjusted Error | TUE | -1 |  | ±1 | 1, 2,3 | Includes Reference² TA=+25℃,-55°℃&+125℃ | LSB |
|  |  | 2 |  | ±2 | 1, 2, 3 |  |  |
| Relative Accuracy | INL | -1 |  | ±1/2 | 1, 2, 3 | TA=+25°C,-55°C&+125°℃ | LSB |
|  |  | -2 |  | ±1 | 1,2,3 |  |  |
| Differential Nonlinearity | DNL | All |  | ±1 | 1,2,3 | Note3；TA=+25°C,-55°C&+125°℃ | LSB |
| ZeroScaleError | VzsE | All |  | 20 | 1,2,3 | Vss =-5 V; TA= +25°℃,-55℃ &+125°℃ | mV |
| Reference OutputVoltage | VREFOUT | -1 | 9.96 | 10.04 | 1, 2, 3 | TA=+25°℃,55C&+125°℃ | V |
|  |  | -2 | 9.92 | 10.08 |  |  |  |
| Reference Load Regulation | LDREG | All |  | 0.1 | 1,2,3 | △I=10mA; TA=+25°℃,-55°℃&+125℃ | %/mA |
| Reference Line Regulation | LNREG | All |  | 0.04 | 1,2,3 | △VpD= ±10%; TA=+25°℃,-55°℃&+125°℃ | %/mA |
| Reference Output Current | IREFOUT | All | 5 |  | 1, 2,3 | AVREFOUT< 40 mV; TA=+25°℃,-55°℃&+125℃ | mA |
| Logic Input “0" | VINL | All |  | 0.8 | 1, 2, 3 | TA=+25°C,-55°℃&+125°℃ | V |
| Logic Input“1" | VINH | All | 2.4 |  | 1,2, 3 | TA=+25°℃,-55°C&+125°℃ | V |
| Logic Input Current | LIN | All |  | 10 | 1,2,3 | VIN = 0 V or VDD; TA = +25°℃,-55°℃ & +125℃ | μA |
| Positive Supply Current? | IDD | All |  | 14 | 1, 2,3 | TA=+25°℃,-55°C&+125°℃ | mA |
| Negative Supply Current3 | Iss | All |  | 10 | 1, 2,3 | Dual Supply, Vss = -5 V; TA=+25°℃,-55°℃&+125℃ | mA |
| Power Supply Sensitivity | PSS | All |  | 0.01 | 1,2,3 | VDD=±10%; TA =+25°℃,-55°℃ &+125℃ | %/% |
| Output Source Current | 1n01 | All | 10 |  | 1, 2,3 | Digital Inputs All Ones; TA=+25℃,-55°℃&+125℃ | mA |
| Output Sink Current | Iour- | All | 0.35 |  | 1, 2, 3 | Digital Inputs All Zeros | mA |
| VouT SettlingTime (Positive or Negative) | ts | All |  | 5 | 9 | To ±1/2 LSB;TA = +25°℃ | μs |
|  | tAs | All | 0 |  | 9,10, 11 | TA=+25°C,-55°℃&+125°℃ | ns |
| Address toWriteHold Time | tAH | A1l | 0 |  | 9,10, 11 | TA=+25°℃,-55°℃&+125°℃ | ns |
| DataValid toWriteSetupTime | tDs | All | 70 |  | 9,10, 11 | TA=+25°℃,-55°℃&+125°℃ | ns |
| DataValid toWrite Hold Time | tDH | All | 10 |  | 9,10, 11 | TA=+25°℃,-55°℃&+125°℃ | ns |
| WritePulseWidth | tWR | All | 50 |  | 9,10, 11 | TA=+25°℃,-55°℃&+125°℃ | ns |
| MinimumLoadResistance | RL(MIN) | All | 2 |  | 1,2,3 | Digital Inputs All Ones; TA = +25°℃, -55°℃ &+125℃ | kΩ |
| VouT Slew Rate | SR | All | 2.5 |  | 7 | TA = +25°℃ | V/us |

## NOTES

IVpD = +15 V ± 10%, AGND = 0 V, DGND = 0 V, Vss = 0 V unless otherwise specified.

Includes full-scale error,relative accuracy,and zero code error.

3Digital inputs VIN = VINL or VINH; VouT and VREFouT unloaded.

Table 2.Electrical Test Requirements for Class B Devices

| MIL-STD-883TestRequirements | Subgroups (See Table 3) |
| - | - |
| InterimElectricalParameters(PreBurn-In) | 1 |
| FinalElectrical TestParameters | 1,*2, 3 |
| GroupATestRequirements | 1,2,3,7,9,10,11 |

## NOTE

*PDA applies to Subgroup 1 only. No other subgroups are included in PDA.

Table 3.Control Table

| WR | Logic Control | Logic Control | DAC-8426 Operation |
| - | - | - | - |
|  | A1 | A0 | DAC-8426 Operation |
| H | X | X | No Operation Device Not Selected |
| L | L | L | DAC A Transparent |
| F | L | L | DAC A Latched |
| L | L | H | DAC B Transparent |
| √ | L | H | DAC B Latched |
| L | H | L | DAC C Transparent |
|  | H | L | DAC C Latched |
| L | H | H | DAC D Transparent |
|  | H | H | DAC D Latched |

L=Low State,H=High State,X=Don't Care.

<!-- image -->

WriteTimingDiagram

## DAC-8426

## 3.2.1 Functional Block Diagram and Terminal Assignments.

<!-- image -->

## 3.2.4 Microcircuit Technology Group.

This microcircuit is covered by technology group 80.

## 4.2.1 Life Test/Burn-In Circuit.

Steady state life test is per MIL-STD-883 Method 1005. Burn-in is per MIL-STD-883 Method 1015 test condition (B).

<!-- image -->

## DAC-8426

<!-- image -->

20-Lead Ceramic DIP (R Suffix)

|  | INCHES | INCHES | MILLIMETERS | MILLIMETERS |  |
| - | - | - | - | - | - |
| SYMBOL | MIN | MAX | MIN | MAX | NOTES |
| A |  | 0.200 |  | 5.08 |  |
| b | 0.014 | 0.023 | 0.36 | 0.58 |  |
| b, | 0.030 | 0.070 | 0.76 | 1.78 | 2 |
|  | 0.008 | 0.015 | 0.20 | 0.38 |  |
| D |  | 1.060 |  | 26.92 | 4 |
| E | 0.220 | 0.310 | 5.59 | 7.87 | 4 |
| E, | 0.290 | 0.320 | 7.37 | 8.13 | 7 |
| e | 0.100 BSC | 0.100 BSC | 2.54 BSC | 2.54 BSC | 5 |
| L | 0.125 | 0.200 | 3.18 | 5.08 |  |
| L1 | 0.150 |  | 3.81 |  |  |
| Q | 0.015 | 0.060 | 0.38 | 1.52 | 3 |
| S |  | 0.080 |  | 2.03 | 6 |
| S1 | 0.005 |  | 0.13 |  | 6 |
| α | 0° | 15° | 0° | 15° |  |

## NOTES

- 1.Indexarea;anotchoraleadoneidentificationmark islocatedadjacenttoleadone.
- 2.The minimum limit for dimension b, may be 0.023" (0.58 mm) for all four corner leads only.
- 3.DimensionQshallbemeasuredfromtheseatingplane to the base plane.
- 4.This dimension allows for off-center lid,meniscus andglass overrun.
- 5.Thebasic lead spacing is 0.100"(2.54 mm)between centerlines.
- 6.Applies to all four corners.
7. Leads center when α is 0°. E, shall be measured at the centerline of the leads.