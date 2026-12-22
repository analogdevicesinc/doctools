<!-- lastmod 2015-10-20 -->
<!-- image -->

## 1.1 Scope.

This specification covers the detail requirements for a complete 12-bit digital-to-analog converter with microprocessor interface, buried Zener reference and output amplifier.

## 1.2 Part Number.

The complete part number per Table l of this specification is as follows:

Device

Part Number!

AD667S(X)/883B

-1

NOTE

'See paragraph 1.2.3 for package identifier.

## 1.2.3 Case Outline.

See Appendix 1 of General Specification ADI-M-1000: package outline:

(X)

Package

Description

D

D-28

28-Pin DIP

E-28A

28-Pin LCC

E

- 1.3 Absolute Maximum Ratings. (TA = + 25°C unless otherwise noted)

| Vcc to Power Ground .. | .0 to +18V |
| - | - |
| Vee to Power Ground . . . | .0 to -18V |
| Digital Inputs (Pins 11-15, 17-28) to Power Ground | - 1.0V to +7.0V |
| Ref In to Reference Ground . . : | ±12V |
| Bipolar Offset to Reference Ground . | ±12V |
| 10V Span R to Reference Ground . | ±12V |
| 20V Span R to Reference Ground | ±24V |
| Ref Out, Vour (Pins 6, 9). | IndefiniteShort toPower Ground MomentaryShort toVcc |
| Power Dissipation .. | ：．．1000mW |
| Storage Temperature Range . . | -65°C t0 + 150°℃ |
| Lead Temperature (Soldering 10sec) | .+300℃ |

## 1.5 Thermal Characteristics.

Thermal- Resistance 0jc = 25°C/W for D-28

0JA = 60°C/W for D-28

0jc = 42°C/W for E-28A

0jA = 125°C/W for E-28A

## Microprocessor-Compatible 12-Bit D/A Converter

AD667

## AD667-SPECIFICATI0NS

Table 1.

| Test | Symbol | Device | Design Limit (a +25℃ | Sub Group 1 | Sub Group 2,3 | Test Condition' | Units |
| - | - | - | - | - | - | - | - |
| Relative Accuracy | RA | -1 | 1/2 | 1/2 | 3/4 | All Bits withPositive Errors On.All Bits with Negative Errors On | ±LSBmax |
| Differential Nonlinearity | DNL | -1 | 3/4 | 3/4 | 1 | Major Carry Errors | ±LSBmax |
| Gain Error? | AE: | -1 | 0.20 | 0.20 |  | All Bits On | ± % FSR max |
| Gain Temperature Coefficient | TCA: | -1 | 30 |  | 30 | All Bits On | ±ppm/C max |
| Unipolar Offset Error | Vos | -1 | 2 | 2 |  | All Bits Off | ±LSB max |
| Temperature Coefficient Unipolar Offset | TCVos | -1 | 3 |  | 3 | All Bits Off | ±ppm/Cmax |
| Bipolar Zero Error? | BpzE: | -1 | 0.10 | 0.10 |  | MSBOn,All Other Bits Off Bipolar Mode | ±%FSR max |
| B/PZeroTemperature Coefficient | TCBpZI: | -1 | 10 |  | 10 | MSB On,All Other Bits Off Bipolar Mode | ±ppm/C max |
| Input Resistance | RIN | -1 | 15 |  |  |  | kflmin |
| Input Resistance |  |  | 25 |  |  |  | k) max |
| Reference Output Voltage3 | VR:F | -1 | 9.9 10.10 | 9.9 10.10 | 9.9 10.10 | Bipolar Mode, Vs= ± 11.4 0.1mA External Load | +Vmin +Vmax |
| Output Current | loU'r | -1 |  |  |  |  | mAmin |
| Output Short-Circuit Current | Isc: | -1 | 40 |  |  |  | +mAmax |
| Latch Functionality | AEJ | -1 | 1 | 1 | 1 | SeeNotes4&5 | +LSBmax |
| Latch Functionality | Voss | -1 | 1 | 1 | 1 | SeeNote4 | LSBmax |
| Power Supply Rejection Ratio | PSRR | -1 | 10 | 10 |  | All Bits On + 11.4V≤Vcc≤ + 16.5V | ppmof FSR/% max |
| Power Supply Rejection Ratio |  |  | 10 | 10 |  | All Bits On - 11.4V≤V:≤- 16.5V |  |
| Power Supply Current | Icc. | -1 | 12 | 12 |  | Vcc= + 16.5V,Vx=-16.5V Icc: All Bits On | xew yw + |
| Power Supply Current | IEF | -1 | 25 | 25 |  | lEE: All Bits On | xew yw - |
| Digital Input HighVoltage | VIH | -1 | 2.0 | 2.0 | 2.0 |  | +Vmin |
| Digital Input HighVoltage |  |  | 5.5 |  |  |  | +Vmax |
| Digitai Input Low Voltage | Vi. | -1 | 0.8 | 0.8 | 0.7 |  | + Vmax |
| Digital Input High Current | IIH | -1 | 10 | 10 |  | VIH=5.5V | +μA max |
| Digital Input Low Current | I. | -1 |  | S |  | Vl.=0.0V | +μAmax |
| Data Setup Time | tDc | -1 | 50 |  |  |  | ns min |
| Data Hold Time | LDH | -1 | 0 |  |  |  | ns min |
| CS Pulse Width6 | tCP | -1 | 100 |  |  |  | ns min |
| Address Valid EndofCS6 | tAC | -1 | 100 |  |  |  | ns min |
| Output Voltage Settling Time6 | tsL | -1 | 4 |  |  | RF=10kR=2k500pF | μs max |
|  |  |  | 3 |  |  | RFs = 5k See Figure 1 |  |

## NOTES

unless otherwise specified.

'Vcc = + 1SV, VeE = - 15V, 50f resistor Pin6 to Pin 7,Ao,A, A2,A,CS = LOGIC "o"", V1H = 2.0V, V1. = 0.8V,Unipolar configuration

Unipolar Configuration-Pins l and 2 toPin9,Pin4 toPin 5.

2Adjustable to0.

BipolarConfiguration-Pin 1 toPin9,SonresistorPin4toPin6.

'1n subgroup 1,the reference output is loaded with 0.5mA nominal reference current, 1.0mA bipolar offsetcurrent and 0.1mA additionalcurrent,

Insubgroupsand3,only the0.5mAreferenceinput current is appliedThereferencemust bebuffered to supplyexternalloads atelevated temperarures.

Ao,A,Asetsequentially to LOGICO"andback to LOGIC" tolatch data into first rank.

6See Figure I and Table 2.

"A, set to LOGIC*o"and back to LOGIC"'!"' to latch full-scale output into second rank.

## 3.2.1 Functional Block Diagram and Terminal Assignments.

<!-- image -->

DPACKAGE(DIP)

<!-- image -->

<!-- image -->

## 3.2.4 Microcircuit Technology Group.

This microcircuit is covered by technology group (56)

## 4.2.1 Life Test/Burn-In Circuit.

Steady state life test is per MIL-STD-883 Method 1005. Burn-in is per MIL-STD-883 Method 1015 test condition (B).

Figure 1.

<!-- image -->

Table2.AD667TruthTable

| cs | A3 | A2 | A1 | A0 | Operation |
| - | - | - | - | - | - |
| 1 | X | X | X | X | No Operation |
| X | 1 | 1 | 1 | 1 | No Operation |
| 0 |  | 1 | 1 | 0 | Enable 4 LSBs of FirstRank |
| 0 | 1 | 1 | 0 |  | Enable4Middle Bits of First Rank |
| 0 | 1 | 0 | 】 |  | Enable4MSBsofFirstRank |
| 0 | 0 | 1 | 1 | 1 | LoadsSecondRankfromFirstRank |
| 0 | 0 | 0 | 0 | 0 | All Latches Transparent |

"X"=Don'tCare