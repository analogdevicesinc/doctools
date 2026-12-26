<!-- lastmod 2017-10-06 -->
<!-- image -->

## Enhanced Product

## FEATURES

Overvoltage protection up to -55 V and +55 V Power-off protection up to -55 V and +55 V Overvoltage detection on source pins

Low on resistance: 10 Ω On-resistance flatness: 0.5 Ω 5.5 kV human body model (HBM) ESD rating Latch-up immune under any circumstance Known state without digital inputs present

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC standard) Military temperature range: -55°C to +125°C Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification

Qualification data available on request

## APPLICATIONS

Avionics Analog input/output modules Process control/distributed control systems Data acquisition Instrumentation Automatic test equipment Communication systems Relay replacement

## GENERAL DESCRIPTION

The ADG5412F-EP contains four independently controlled single-pole/single-throw (SPST) switches. The ADG5412F-EP has four switches that turn on with Logic 1 inputs. Each switch conducts equally well in both directions when on, and each switch has an input signal range that extends to the supplies. The digital inputs are compatible with 3 V logic inputs over the full operating supply range.

When no power supplies are present, the switch remains in the off condition, and the switch inputs are high impedance. Under normal operating conditions, if the analog input signal levels on any Sx pin exceed VDD or VSS by a threshold voltage, VT, the switch turns off. Input signal levels up to +55 V or -55 V relative to ground are blocked, in both the powered and unpowered condition.

The low on resistance of these switches, combined with on-resistance flatness over a significant portion of the signal range make them an ideal solution for data acquisition and gain

Rev. B Document Feedback Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No lic ense is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## Fault Protection and Detection,

## 10 Ω RON, Quad SPST Switches

[ADG5412F-EP](http://www.analog.com/ADG5412F?doc=ADG5412F-EP.pdf)

## FUNCTIONAL BLOCK DIAGRAM

12705-001

<!-- image -->

switching applications where excellent linearity and low distortion are critical.

## PRODUCT HIGHLIGHTS

1. Source pins are protected against voltages greater than the supply rails, up to -55 V and +55 V.
2. Source pins are protected against voltages between -55 V and +55 V in an unpowered state.
3. Overvoltage detection with digital output indicates operating state of switches.
4. Trench isolation guards against latch-up.
5. Optimized for low on resistance and on-resistance flatness.
6. The ADG5412F-EP can be operated from a dual supply of ±5 V up to ±22 V or a single power supply of +8 V up to +44 V .

Additional application and technical information can be found in the ADG5412F data sheet.

## ADG5412F-EP

## TABLE OF CONTENTS

Features .............................................................................................. 1

Enhanced Product Features ............................................................ 1

Applications  ....................................................................................... 1

Functional Block Diagram .............................................................. 1

General Description ......................................................................... 1

Product Highlights ........................................................................... 1

Revision History ............................................................................... 2

Specifications  ..................................................................................... 3

±15 V Dual Supply ....................................................................... 3

±20 V Dual Supply ....................................................................... 5

## REVISION HISTORY

## 10/2017-Rev. A to Rev. B

Changes to Drain Leakage Current, ID, With Overvoltage

Parameter, Table 1  ............................................................................. 3

Changes to Drain Leakage Current, ID, With Overvoltage

Parameter, Table 3  ............................................................................. 7

Changes to Drain Leakage Current, ID, With Overvoltage

Parameter, Table 4  ............................................................................. 9

## 8/2015-Rev. 0 to Rev. A

Changes to Features Section............................................................ 1

Added Enhanced Product Features Section  .................................. 1

7/2015-Revision 0: Initial Version

| 12V Single Supply.........................................................................7 |
| - |
| 36V Single Supply.........................................................................9 |
| Continuous Current per Channel, Sx or Dx........................... 11 |
| Absolute Maximum Ratings ......................................................... 12 |
| ESD Caution................................................................................ 12 |
| Pin Configuration and Function Descriptions........................... 13 |
| Typical Performance Characteristics ........................................... 14 |
| Test Circuits..................................................................................... 19 |
| Outline Dimensions....................................................................... 22 |
| Ordering Guide .......................................................................... 22 |

## SPECIFICATIONS ±15 V DUAL SUPPLY

VDD = 15 V ± 10%, VSS = -15 V ± 10%, GND = 0 V, CDECOUPLING = 0.1 µF, unless otherwise noted.

## Table 1.

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  | V DD = 13.5 V,V SS = -13.5 V, see Figure 30 |
| Analog Signal Range |  |  | V DD toV SS | V |  |
| On Resistance, R ON | 10 |  |  | Ωtyp | V S = ±10V, I S = -10mA |
|  | 11.2 | 14 | 16.5 | Ωmax |  |
|  | 9.5 10.7 | 13.5 | 16 | Ωtyp Ωmax Ωtyp Ωmax | V S = ±9V, I S =-10mA V S = ±10V, I S = -10mA |
| On-Resistance MatchBetweenChannels,∆R ON | 0.05 0.5 0.05 | 0.6 | 0.7 | Ωtyp | V S = ±9V, I S =-10mA |
| On-Resistance Flatness, R FLAT(ON) | 0.9 | 1.1 | 1.1 | Ωtyp Ωmax | V S = ±10V, I S = -10mA |
|  | 0.6 |  |  |  |  |
|  | 0.1 |  | 0.5 | Ωtyp | V S = ±9V, I S =-10mA |
|  | 0.4 | 0.5 |  | Ωmax |  |
| Threshold Voltage,V T | 0.7 |  |  | V typ | See Figure 26 |
| LEAKAGE CURRENTS |  |  |  |  | V DD = 16.5 V,V SS = -16.5V |
| Source Off Leakage, I S (Off) | ±0.1 |  |  | nA typ | V S =±10V,V D = ∓ 10V, see Figure 31 |
|  | ±1.5 | ±5.0 | ±21.0 | nA max |  |
| Drain Off Leakage, I D (Off) | ±0.1 |  |  | nA typ | V S =±10V,V D = ∓ 10V, see Figure 31 |
| Channel OnLeakage, I D (On), I S (On) | ±1.5 ±0.3 | ±5.0 | ±18.0 | nA max nA typ | V S =V D = ±10V, see Figure 32 |
|  | ±1.5 | ±2.0 | ±4.5 | nA max |  |
| FAULT |  |  |  |  |  |
| Source Leakage Current, I S With Overvoltage |  |  | ±78 | µA typ | V DD = 16.5 V,V SS = 16.5 V, GND=0V, V = ±55V, see Figure 35 |
| Power Supplies Grounded or Floating |  |  | ±40 | µA typ | V DD =0Vor floating,V SS = 0V or floating, GND=0V, INx = 0V or floating, V S = ±55V, see Figure 36 |
| Drain Leakage Current, I D |  |  |  |  |  |
| With Overvoltage | ±2.0 |  |  | nA typ | V DD = 16.5 V,V SS = 16.5 V, GND=0V, V = ±55V, see Figure 35 |
|  | ±20 | ±30 | ±65 | nA max |  |
| Power Supplies Grounded | ±10 |  |  | nA typ | V DD = 0V,V SS = 0V, GND=0V,V S = ±55V, INx = 0V, see Figure 36 |
| Power Supplies Floating | ±30 ±10 | ±50 ±10 | ±100 ±10 | nA max µA typ | V DD = floating,V SS = floating, GND=0V, |
| DIGITAL INPUTS/OUTPUTS |  |  |  |  |  |
| Input Voltage High,V INH |  |  | 2.0 | V min |  |
| Input Voltage Low,V INL |  |  | 0.8 | V max |  |
| Input Current, I INL or I INH | ±0.7 |  |  | µA typ | V IN =V GND orV DD |
| Digital Input Capacitance, C IN | 5.0 |  | ±1.2 | µA max pF typ |  |
| Output Voltage High,V OH | 2.0 |  |  | V min |  |
| Output Voltage Low,V OL | 0.8 |  |  | V max |  |

## ADG5412F-EP

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 400 495 | 525 | 550 | ns typ ns max | R L = 300 Ω, C L = 35 pF V S = 10V, see Figure 44 |
| t OFF | 410 510 | 545 | 555 185 | ns typ ns max ns min | R L = 300 Ω, C L = 35 pF V S = 10V, see Figure 44 V S1 =V S2 = 10V, see Figure 44 |
| Overvoltage Response Time, t RESPONSE | 460 585 720 | 615 | 630 | ns typ ns max ns typ | R L = 1 kΩ, C L = 2 pF, see Figure 39 |
| Overvoltage Recovery Time, t RECOVERY | 930 85 | 1050 | 1100 | ns max ns typ µs typ | R L = 1 kΩ, C L = 2 pF, see Figure 40 |
| Interrupt Flag Response Time, t DIGRESP Interrupt Flag Recovery Time, t DIGREC | 60 600 |  | 115 85 | ns typ | C L = 10 pF, see Figure 41 C L = 10 pF, see Figure 42 C L = 10 pF, R PULLUP = 1 kΩ, see Figure 43 V = 0V, R = 0 Ω, C = 1nF, see Figure 45 |
| Charge Injection,Q INJ Off Isolation Channel-to-Channel Crosstalk Total Harmonic DistortionPlusNoise,THD+N | 680 -70 -90 0.0015 |  |  | pC typ dB typ dB typ %typ MHz typ dB typ pF typ | S S L R L =50Ω,C L =5pF,f=1MHz,seeFigure 33 R L =50Ω,C L =5pF,f=1MHz,see Figure 34 R L = 10 kΩ,V S = 15V p-p, f = 20 Hz to 20 kHz, see Figure 38 R L = 50 Ω, C L = 5 pF, see Figure 37 R L =50Ω,C L =5pF,f=1MHz,seeFigure 37 |
| -3 dB Bandwidth Insertion Loss C S (Off) C D (Off) C D (On), C S (On) | 270 -0.72 13 12 24 |  |  | pF typ mAtyp mAmax | V S = 0V, f = 1MHz V S = 0V, f = 1MHz V S = 0V, f = 1MHz V DD = 16.5 V,V SS = -16.5 V, GND=0V, digital inputs = 0V, 5V, orV DD |
| POWER REQUIREMENTS Normal Mode I DD | 0.9 |  |  |  |  |
| I GND | 1.2 0.4 |  |  | pF typ |  |
|  | 0.55 0.5 |  |  | mAtyp |  |
| I SS Fault Mode | 0.65 1.2 1.6 0.8 1.0 |  | 1.3 0.6 0.7 | mAmax mAtyp mAmax mAtyp mAmax mAtyp mAmax | V S = ±55V |
| I DD I GND | 0.5 |  | 1.8 |  |  |
|  | 1.0 |  |  | mAtyp |  |
| I |  |  | 1.1 | mAmax |  |
| V DD /V SS |  |  |  |  | GND=0V |
|  |  |  | 1.8 |  |  |
| SS |  |  |  |  |  |
|  |  |  | ±5 | V min | GND=0V |
|  |  |  | ±22 |  |  |
|  |  |  |  | V max |  |

## ±20 V DUAL SUPPLY

VDD = 20 V ± 10%, VSS = -20 V ± 10%, GND = 0 V, CDECOUPLING = 0.1 µF, unless otherwise noted.

## Table 2.

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  | V DD =18V,V SS =-18V,seeFigure 30 |
| Analog Signal Range |  |  |  | V |  |
|  | 10 |  | V DD toV SS |  |  |
| On Resistance, R ON |  |  |  | Ωtyp | V S = ±15V, I S = -10mA |
|  | 11.5 | 14.5 | 16.5 | Ωmax |  |
|  | 9.5 |  |  | Ωtyp | V S = ±13.5 V, I S = -10mA |
| On-Resistance MatchBetweenChannels,∆R ON | 0.05 |  |  | Ωmax Ωtyp | V S = ±15V, I S = -10mA |
|  | 0.35 | 0.5 | 0.5 | Ωmax |  |
|  | 0.05 |  |  | Ωtyp |  |
|  | 0.35 | 0.5 |  |  | V S = ±13.5 V, I S = -10mA |
| On-Resistance Flatness, R FLAT(ON) | 1.0 |  | 0.5 | Ωmax |  |
|  | 1.4 |  |  | Ωtyp | V S = ±15V, I S = -10mA |
|  |  | 1.5 | 1.5 | Ωmax |  |
|  | 0.1 |  |  | Ωtyp | V S = ±13.5 V, I S = -10mA |
| Threshold Voltage,V T | 0.7 |  |  | V typ | See Figure 26 |
| LEAKAGE CURRENTS |  |  |  |  | V DD = 22V,V SS = -22V |
| Source Off Leakage, I S (Off) | ±0.1 |  |  | nA typ | V S =±15V,V D = ∓ 15V, see Figure 31 |
|  | ±1.5 | ±5.0 | ±21.0 | nA max |  |
| Drain Off Leakage, I D (Off) | ±0.1 |  |  | nA typ | V S =±15V,V D = ∓ 15V, see Figure 31 |
|  | ±1.5 | ±5.0 |  | nA max |  |
| Channel OnLeakage, I D (On), I S (On) | ±0.3 |  | ±18.0 | nA typ | V S =V D = ±15V, see Figure 32 |
|  | ±1.5 | ±2.0 | ±4.5 | nA max |  |
| FAULT |  |  |  |  |  |
| Source Leakage Current, I S |  |  |  |  |  |
| With Overvoltage |  |  | ±78 | µA typ | V DD = 22V,V SS = -22V, GND=0V, V = ±55V, see Figure 35 |
| Power Supplies Grounded or Floating |  |  | ±40 | µA typ | V DD =0Vor floating,V SS = 0V or floating, GND=0V, INx = 0V or floating,V S = ±55V, see Figure 36 |
| Drain Leakage Current, I D |  |  |  |  |  |
| With Overvoltage | ±5.0 |  |  | nA typ | V DD = +22V,V SS = -22V, GND=0V, V S = ±55V, see Figure 35 |
|  | ±1.0 | ±1.0 | ±1.0 | µA max |  |
| Power Supplies Grounded | ±10 |  |  | nA typ | V DD = 0V,V SS = 0V, GND=0V, V = ±55V, INx = 0V, see Figure 36 |
|  | ±30 | ±50 | ±100 | nA max |  |
| Power Supplies Floating | ±10 | ±10 | ±10 | µA typ | V DD = floating,V SS = floating,GND= 0V,V S =±55V,INx=0V,seeFigure 36 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input Voltage High,V INH |  |  | 2.0 | V min |  |
| Input Voltage Low,V INL |  |  |  |  |  |
| Input Current, I INL or I INH | 0.7 |  | 0.8 | V max | V =V orV |
| Digital Input Capacitance, C IN |  |  | 1.2 | µA typ µA max | IN GND DD |
| Output Voltage High,V OH | 2.0 |  |  | V min |  |
| Output Voltage Low,V OL | 0.8 |  |  | V max |  |

## ADG5412F-EP

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 400 500 | 530 | 555 | ns typ ns max | R L = 300 Ω, C L = 35 pF V S = 10V, see Figure 44 |
| t OFF | 415 515 | 550 | 565 200 | ns typ ns max ns min | R L = 300 Ω, C L = 35 pF V S = 10V, see Figure 44 V S1 =V S2 = 10V, see Figure |
| Overvoltage Response Time, t RESPONSE | 370 480 840 | 500 | 515 | ns typ ns max | 44 R L = 1 kΩ, C L = 2 pF, see Figure 39 |
| Overvoltage Recovery Time, t RECOVERY Interrupt Flag Response Time, t DIGRESP | 1200 85 | 1400 | 1700 115 | ns typ ns max | R L = 1 kΩ, C L = 2 pF, see Figure 40 |
| Interrupt Flag Recovery Time, t DIGREC Charge Injection,Q INJ Off Isolation | 60 600 640 -70 |  | 85 | ns typ µs typ ns typ | C L = 10 pF, see Figure 41 C L = 10 pF, see Figure 42 C L = 10 pF, R PULLUP = 1 kΩ, see Figure 43 |
|  | -90 |  |  | pC typ dB typ dB typ | V S =0V, R S =0Ω,C L =1nF,seeFigure 45 R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 33 |
| Channel-to-Channel Crosstalk Total Harmonic DistortionPlusNoise,THD+N -3 dB Bandwidth | 0.001 270 -0.73 |  |  | %typ MHz typ dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 34 R L = 10 kΩ,V S = 20V p-p, f = 20 Hz to 20 kHz, see Figure 38 R L = 50 Ω, C L = 5 pF, see Figure 37 R L = 50 Ω, C L = 5 pF, f = 1 MHz, |
| Insertion Loss C S (Off) C D (Off) C D (On), C S (On) | 12 11 23 |  |  | pF typ pF typ pF typ | see Figure 37 V S = 0V, f = 1MHz V S = 0V, f = 1MHz V S = 0V, f = 1MHz |
| POWER REQUIREMENTS Normal Mode |  |  |  | mAtyp | V DD = 22V,V SS = -22V, digital inputs = 0V, 5V, orV DD |
| I DD | 0.9 1.2 |  | 1.3 0.6 | mAmax mAtyp mAmax mAtyp mAmax mAtyp | V S = ±55V |
| I GND I SS | 0.4 0.55 0.5 0.65 |  | 0.7 |  |  |
| Fault Mode I DD | 1.2 1.6 0.8 |  | 1.8 | mAmax mAtyp mAmax |  |
|  | 1.0 |  | 1.1 |  |  |
|  |  |  |  | mAtyp |  |
| I GND | 0.5 |  |  |  |  |
| I SS | 1.0 |  |  |  |  |
|  |  |  | 1.8 | mAmax | GND=0V |
| V DD /V SS |  |  | ±5 | V min |  |
|  |  |  | ±22 | V max | GND=0V |

## 12 V SINGLE SUPPLY

VDD = 12 V ± 10%, VSS = 0 V, GND = 0 V, CDECOUPLING = 0.1 µF, unless otherwise noted.

## Table 3.

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  | V DD =10.8V,V SS =0V,seeFigure 30 |
| Analog Signal Range |  |  | 0V toV DD | V |  |
| On Resistance, R ON | 22 24.5 | 31 | 37 | Ωtyp Ωmax | V S = 0V to 10V, I S = -10mA |
|  | 10 11.2 | 14 | 16.5 | Ωtyp Ωmax Ωtyp | V S = 3.5V to 8.5 V, I S =-10mA |
| On-Resistance MatchBetweenChannels,∆R ON | 0.05 0.5 0.05 | 0.6 | 0.7 | Ωmax Ωtyp | V S = 0V to 10V, I S = -10mA V S = 3.5V to 8.5 V, I S =-10mA |
| On-Resistance Flatness, R FLAT(ON) | 0.5 12.5 14.5 | 0.6 19 | 0.7 23 | Ωmax Ωtyp Ωmax | V S = 0V to 10V, I S = -10mA |
| Threshold Voltage,V T LEAKAGE CURRENTS | 0.9 0.7 ±0.1 | 1.1 | 1.3 | Ωmax V typ | See Figure 26 |
| Source Off Leakage, I S (Off) | ±1.5 ±0.1 |  |  | nA typ | V S = 1V/10V,V D = 10V/1V, see Figure 31 |
|  | ±1.5 ±0.3 | ±5.0 | ±21.0 | nA max nA typ | V DD = 13.2 V,V SS = 0V V = 1V/10V,V = 10V/1V, |
|  |  | ±5.0 | ±18.0 | nA max nA typ nA | S D see Figure 31 V S =V D = 1V/10V, see Figure |
| Drain Off Leakage, I D (Off) Channel OnLeakage, I D (On), I S (On) | ±1.5 | ±2.0 | ±4.5 | max | 32 |
| FAULT Source Leakage Current, I S With Overvoltage Power Supplies Grounded or Floating |  |  | ±78 ±40 | µA typ µA typ | V DD = 13.2 V,V SS = 0V, GND=0V, V S = ±55V, see Figure 35 V DD =0Vor floating,V SS = 0V or floating, GND=0V, INx = 0V or |
| Drain Leakage Current, I D With Overvoltage | ±2.0 ±20 | ±30 | ±65 | nA typ nA max | floating,V S = ±55V, see Figure 36 V DD = 13.2 V,V SS = 0V or floating, GND=0V,V S = ±55V, see Figure 35 |
| Power Supplies Grounded Power Supplies Floating INPUTS | ±10 ±30 ±10 | ±50 ±10 | ±100 ±10 | nA typ nA max µA typ | V DD = 0V,V SS = 0V, GND=0V, V S =±55V,INx =0V,seeFigure 36 V DD = floating,V SS = floating, 0V, |
| DIGITAL Input Voltage High,V INH | 0.7 |  | 2.0 0.8 | V min V max µA typ | GND=0V,V S = ±55V, INx = see Figure 36 |
| Input Voltage Low,V INL Input Current, I INL or I INH |  |  |  | µA | V IN =V GND orV DD |
|  |  |  |  | max |  |
|  |  |  | 1.2 |  |  |
|  |  |  |  | pF typ |  |
| Digital Input Capacitance, C IN Output Voltage High,V OH | 5.0 |  |  | V min |  |
| Output Voltage Low,V OL | 0.8 |  |  | V max |  |
|  | 2.0 |  |  |  |  |

## ADG5412F-EP

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 400 |  |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 485 | 515 | 540 | ns max | V S = 8V, see Figure 44 |
| t OFF | 375 |  |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 460 | 495 | 520 | ns max | V S = 8V, see Figure 44 |
|  |  |  | 170 | ns min | V S1 =V S2 = 8V, see Figure 44 |
| Overvoltage Response Time, t RESPONSE | 560 |  |  | ns typ | R L = 1 kΩ, C L = 2 pF, see Figure 39 |
|  | 660 | 700 | 720 | ns max |  |
| Overvoltage Recovery Time, t RECOVERY | 640 |  |  | ns typ | R L = 1 kΩ, C L = 2 pF, see Figure 40 |
|  | 800 | 865 | 960 | ns max |  |
| Interrupt Flag Response Time, t DIGRESP | 85 |  | 115 | ns typ | C L = 10 pF, see Figure 41 |
| Interrupt Flag Recovery Time, t DIGREC | 60 |  | 85 | µs typ | C L = 10 pF, see Figure 42 |
|  | 600 |  |  | ns typ | C L = 10 pF, R PULLUP = 1 kΩ, see Figure 43 |
| Charge Injection,Q INJ | 340 |  |  | pC typ | V S = 6V, R S = 0 Ω, C L = 1 nF, |
| Off Isolation | -65 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 33 |
| Channel-to-Channel Crosstalk | -90 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 34 |
| Total Harmonic DistortionPlusNoise,THD+N | 0.007 |  |  | %typ | R L = 10 kΩ,V S = 6V p-p, f = 20 Hz to 20 kHz, see Figure 38 |
| -3 dB Bandwidth | 270 |  |  | MHz typ | R L = 50 Ω, C L = 5 pF, see Figure 37 |
| Insertion Loss | -0.74 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 37 |
| C S (Off) | 16 |  |  | pF typ | V S = 6V, f = 1MHz |
| C D (Off) | 15 |  |  | pF typ | V S = 6V, f = 1MHz |
| C D (On), C S (On) | 25 |  |  | pF typ | V S = 6V, f = 1MHz |
| POWER REQUIREMENTS |  |  |  |  | V DD = 13.2 V,V SS = 0V, digital inputs = 0V, 5V, orV DD |
| Normal Mode |  |  |  |  |  |
| I DD | 0.9 |  |  | mAtyp |  |
|  | 1.2 |  | 1.3 | mAmax |  |
| I GND | 0.4 |  |  | mAtyp |  |
|  | 0.55 |  | 0.6 | mAmax |  |
| I SS | 0.5 |  |  | mAtyp |  |
|  | 0.65 |  | 0.7 | mAmax |  |
| Fault Mode |  |  |  |  | V S = ±55V |
| I DD | 1.2 |  |  | mAtyp |  |
|  | 1.6 |  | 1.8 | mAmax |  |
| I GND | 0.8 |  |  | mAtyp |  |
|  | 1.0 |  | 1.1 |  |  |
| I SS | 0.5 |  |  | mAmax mAtyp | Digital inputs = 5V |
|  | 1.0 |  | 1.8 | mAmax | V S = ±55V,V D = 0V |
|  |  |  | 8 | V min | GND=0V |
| V DD |  |  | 44 | V max | GND=0V |

## 36 V SINGLE SUPPLY

VDD = 36 V ± 10%, VSS = 0 V, GND = 0 V, CDECOUPLING = 0.1 µF, unless otherwise noted.

## Table 4.

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| ANALOG SWITCH |  |  |  |  | V DD =32.4V,V SS =0V,seeFigure 30 |
| Analog Signal Range | 22 |  | 0V toV DD | V Ωtyp | V = 0V to 30V, I = -10mA |
| On Resistance, R ON | 24.5 | 31 | 37 | Ωmax | S S |
|  | 10 11 | 14 | 16.5 | Ωtyp Ωmax | V S = 4.5V to 28V, I S = -10mA |
| On-Resistance MatchBetweenChannels,∆R ON | 0.05 0.5 | 0.6 | 0.7 | Ωtyp Ωmax | V S = 0V to 30V, I S = -10mA |
|  | 0.05 0.35 12.5 | 0.5 | 0.5 | Ωtyp Ωmax Ωtyp | V S = 4.5V to 28V, I S = -10mA V S = 0V to 30V, I S = -10mA |
| On-Resistance Flatness, R FLAT(ON) | 14.5 0.1 0.4 | 19 | 23 | Ωmax Ωtyp Ωmax | V S = 4.5V to 28V, I S = -10mA |
| Threshold Voltage,V T |  | 0.5 | 0.5 |  |  |
|  | 0.7 |  |  | V typ | See Figure 26 |
| LEAKAGE CURRENTS |  |  |  |  | V DD =39.6 V,V SS = 0V |
| Source Off Leakage, I S (Off) | ±0.1 ±1.5 | ±5.0 | ±21.0 | nA typ nA max | V S =1V/30V,V D =30V/1V,seeFigure 31 |
| Drain Off Leakage, I D (Off) | ±0.1 ±1.5 | ±5.0 | ±18.0 | nA typ nA max | V S =1V/30V,V D =30V/1V,seeFigure 31 |
| Channel OnLeakage, I D (On), I S (On) | ±0.3 |  |  | nA typ | V S =V D = 1V/30V, see Figure 32 |
|  | ±1.5 | ±2.0 | ±4.5 | nA max |  |
| FAULT |  |  |  |  |  |
| Source Leakage Current, I S |  |  |  |  |  |
| With Overvoltage |  |  | ±78 | µA typ | V DD = 39.6 V,V SS = 0V, GND=0V, V S = +55V, -40V, see Figure 35 |
| Power Supplies Grounded or Floating |  |  | ±40 | µA typ | V DD =0Vor floating,V SS = 0V or floating, GND=0V, INx = 0V or floating,V S =+55V,-40V,seeFigure36 |
| Drain Leakage Current, I D With Overvoltage | ±2.0 |  |  | nA typ | V DD = 39.6 V,V SS = 0V or floating, GND=0V,V S = +55V, -40V, see Figure 35 |
| Power Supplies Grounded | ±20 ±10 | ±30 | ±65 | nA max nA typ | V DD = 0V,V SS = 0V, GND=0V, V S = +55V, -40V, INx = 0V, see Figure 36 |
| Power Supplies Floating | ±30 ±10 | ±50 ±10 | ±100 ±10 | nA max µA typ | V DD = floating,V SS = floating, GND=0V,V S = +55V, -40V, INx = 0V, see Figure 36 |
| DIGITAL INPUTS |  |  |  |  |  |
| Input Voltage High,V INH |  |  | 2.0 | V min |  |
| Input Voltage Low,V INL |  |  | 0.8 | V max |  |
| Input Current, I INL or I INH Digital Input Capacitance, C | 0.7 5.0 |  | 1.2 | µA typ µA max pF typ | V IN =V GND orV DD |
| Output Voltage High,V OH | 2.0 |  |  |  |  |
| Voltage Low,V OL | 0.8 |  |  | V min |  |
| Output |  |  |  | V max |  |

## ADG5412F-EP

| Parameter | +25°C | -40°C to +85°C | -55°C to +125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| DYNAMIC CHARACTERISTICS 1 |  |  |  |  |  |
| t ON | 400 |  |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 490 | 520 | 545 | ns max | V S = 18V, see Figure 44 |
| t OFF | 375 |  |  | ns typ | R L = 300 Ω, C L = 35 pF |
|  | 460 | 485 | 510 | ns max | V S = 18V, see Figure 44 |
|  |  |  | 195 | ns min | V S1 =V S2 = 18V, see Figure 44 |
| Overvoltage Response Time, t RESPONSE | 250 |  |  | ns typ | R L = 1 kΩ, C L = 2 pF, see Figure 39 |
|  | 350 | 360 | 375 | ns max |  |
| RECOVERY | 1500 |  |  | ns typ | R L = 1 kΩ, C L = 2 pF, see Figure 40 |
| Overvoltage Recovery Time, t | 85 |  | 115 | ns max ns typ | L = 10 pF, see Figure |
| Interrupt Flag Response Time, t DIGRESP | 2000 | 2300 | 2700 |  | C 41 |
| Interrupt Flag Recovery Time, t DIGREC | 60 |  | 85 | µs typ | C L = 10 pF, see Figure 42 |
|  | 600 |  |  | ns typ | 1 kΩ, |
| Charge Injection,Q INJ | 610 |  |  | pC typ | V S = 18V, R S = 0 Ω, C L = 1 nF, see Figure 45 |
|  |  |  |  |  | C L = 10 pF, R PULLUP = see Figure |
| Off Isolation | -70 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 MHz, see Figure 33 |
| Channel-to-Channel Crosstalk |  |  |  |  |  |
|  | -90 |  |  | dB typ | R L =50Ω,C L =5pF,f=1MHz, see Figure 34 |
| Total Harmonic DistortionPlusNoise,THD+N | 0.001 |  |  | %typ | R L = 10 kΩ,V S = 18V p-p, f = 20 Hz to 20 kHz, see Figure 38 |
| Insertion Loss | -0.75 |  |  | dB typ | R L = 50 Ω, C L = 5 pF, f = 1 |
| -3 dB Bandwidth | 270 |  |  | MHz typ | R L = 50 Ω, C L = 5 pF, see Figure 37 MHz, |
|  |  |  |  |  | see Figure 37 |
|  |  |  |  |  | V S = 18V, f = |
| C D (Off) | 11 |  |  | pF typ | V S = 18V, f = 1MHz |
| C S (Off) | 12 |  |  | pF typ | 1MHz |
| C D (On), C S (On) |  |  |  | typ | V S = 18V, f = 1MHz |
|  | 23 |  |  | pF |  |
| POWER REQUIREMENTS |  |  |  |  | V DD = 39.6 V,V SS = 0V, digital inputs = 0V, 5V, orV |
| Normal Mode |  |  |  |  |  |
| I DD | 0.9 1.2 |  |  | mAtyp |  |
|  |  |  | 1.3 | mAmax |  |
| I GND | 0.4 |  | 0.6 | mAtyp |  |
|  | 0.55 |  |  | mAmax |  |
| I SS | 0.5 |  |  | mAtyp |  |
|  | 0.65 |  | 0.7 | mAmax |  |
|  |  |  |  |  | V = +55V, -40V |
| Fault Mode I DD | 1.2 1.6 |  | 1.8 | mAtyp | S |
|  |  |  |  | mAmax mAtyp |  |
| I GND | 0.8 |  | 1.1 |  |  |
| I SS | 1.0 |  |  | mAmax |  |
|  | 0.5 |  | 1.8 | mAtyp |  |
| V DD |  |  | 8 | V min |  |
|  | 1.0 |  |  | mAmax |  |
|  |  |  | 44 | V max | GND=0V GND=0V |

## CONTINUOUS CURRENT PER CHANNEL, Sx OR Dx

Table 5.

| Parameter | 25°C | 85°C | 125°C | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| 16-LEADTSSOP θ JA = 112.6°C/W | 83 | 59 | 39 | mAmax | V S =V SS + 4.5V toV DD - 4.5V |
|  | 64 | 48 | 29 | mAmax | V S =V SS toV DD |

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

Table 6.

| Parameter | Rating |
| - | - |
| V DD toV SS | 48V |
| V DD toGND | -0.3V to +48V |
| V SS toGND | -48V to +0.3V |
| Sx Pins toGND | -55V to +55V |
| Sx toV DD orV SS | 80V |
| V S toV D | 80V |
| Dx Pins 1 | V SS - 0.7V toV DD + 0.7V or 30mA,whicheveroccurs first |
| Digital Inputs | GND-0.3V to +48V |
| Peak Current, Sx or Dx Pins | 288 mA(pulsed at 1 ms, 10% duty cycle maximum) |
| Continuous Current, Sx or Dx Pins | Data 2 + 15% |
| Digital Output | GND-0.3V to 6V or 30 mA, whichever occurs first |
| Operating Temperature Range | -55°C to +125°C |
| Storage Temperature Range | -65°C to +150°C |
| Junction Temperature | 150°C |
| Thermal Impedance, θ JA 16-Lead TSSOP, θ JA Thermal | 112.6°C/W |
| Reflow Soldering Peak Temperature, Pb Free ESD(HBM:ANSI/ESD STM5.1-2007) | As per JEDEC J-STD-020 |
| Input/Output Port to Supplies | 5.5 kV |
| Input/Output Port to Input/Output Port | 5.5 kV |
| All Other Pins | 5.5 kV |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Only one absolute maximum rating can be applied at any one time.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 2. Pin Configuration

<!-- image -->

## Table 7. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | IN1 | Logic Control Input. |
| 2 | D1 | Drain Terminal. This pin can be an input or an output. |
| 3 | S1 | Overvoltage Protected Source Terminal. This pin can be an input or an output. |
| 4 | V SS | Most Negative Power Supply Potential. |
| 5 | GND | Ground (0 V) Reference. |
| 6 | S4 | Overvoltage Protected Source Terminal. This pin can be an input or an output. |
| 7 | D4 | Drain Terminal. This pin can be an input or an output. |
| 8 | IN4 | Logic Control Input. |
| 9 | IN3 | Logic Control Input. |
| 10 | D3 | Drain Terminal. This pin can be an input or an output. |
| 11 | S3 | Overvoltage Protected Source Terminal. This pin can be an input or an output. |
| 12 | FF | Fault Flag Digital Output. This pin has a high output when the device is in normal operation or a low output when a fault condition occurs on any of the Sx inputs. |
| 13 | V DD | Most Positive Power Supply Potential. |
| 14 | S2 | Overvoltage Protected Source Terminal. This pin can be an input or an output. |
| 15 | D2 | Drain Terminal. This pin can be an input or an output. |
| 16 | IN2 | Logic Control Input. |

## Table 8. ADG5412F-EP Truth Table

| INx | Switch Condition (S1 to S4) |
| - | - |
| 1 | On |
| 0 | Off |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 3. RON as a Function of VS, VD (Dual Supply)

<!-- image -->

Figure 4. RON as a Function of VS, VD (12 V Single Supply)

<!-- image -->

Figure 5. RON as a Function of VS, VD (36 V Single Supply)

<!-- image -->

Figure 6. RON as a Function of VS, VD for Different Temperatures, ±15 V Dual Supply

Figure 7. RON as a Function of VS, VD for Different Temperatures, ±20 V Dual Supply

<!-- image -->

Figure 8. RON as a Function of VS, VD for Different Temperatures, 12 V Single Supply

<!-- image -->

## Enhanced Product

<!-- image -->

Figure 9. RON as a Function of VS, VD for Different Temperatures, 36 V Single Supply

Figure 10. Leakage Current vs. Temperature, ±15 V Dual Supply

<!-- image -->

Figure 11. Leakage Current vs. Temperature, ±20 V Dual Supply

<!-- image -->

## ADG5412F-EP

<!-- image -->

Figure 12. Leakage Current vs. Temperature, 12 V Single Supply

Figure 13. Leakage Current vs. Temperature, 36 V Single Supply

<!-- image -->

Figure 14. Overvoltage Leakage Current vs. Temperature, ±15 V Dual Supply

<!-- image -->

<!-- image -->

Figure 15. Overvoltage Leakage Current vs. Temperature, ±20 V Dual Supply

<!-- image -->

Figure 16. Overvoltage Leakage Current vs. Temperature, 12 V Single Supply

<!-- image -->

Figure 17. Overvoltage Leakage Current vs. Temperature, 36 V Single Supply

<!-- image -->

Figure 18. Off Isolation vs. Frequency, ±15 V Dual Supply

Figure 19. Crosstalk vs. Frequency, ±15 V Dual Supply

<!-- image -->

Figure 20. Charge Injection vs. Source Voltage (VS), Single Supply

<!-- image -->

## Enhanced Product

Figure 21. Charge Injection vs. Source Voltage (VS), Dual Supply

<!-- image -->

Figure 22. ACPSRR vs. Frequency, ±15 V Dual Supply

<!-- image -->

12705-024

Figure 23. THD + N vs. Frequency

<!-- image -->

## ADG5412F-EP

Figure 24. Bandwidth vs. Frequency, ±15 V Dual Supply

<!-- image -->

12705-026

Figure 25. tON, tOFF Times vs. Temperature

<!-- image -->

Figure 26. Threshold Voltage (VT) vs. Temperature

<!-- image -->

<!-- image -->

Figure 27. Drain Output Response to Positive Overvoltage

Figure 28. Drain Output Response to Negative Overvoltage

<!-- image -->

Figure 29. Large Signal Voltage Tracking vs. Frequency

<!-- image -->

## TEST CIRCUITS

Sx

VS

V

Dx

RON = V/I DS

Figure 30. On Resistance

I S  (OFF)

I D  (OFF)

A

Sx Dx

A

VD

Figure 31. Off Leakage

I D  (ON)

Sx Dx

A

NC = NO CONNECT

VD

12705-033

Figure 32. On Leakage

<!-- image -->

Figure 33. Off Isolation

VDD

0.1µF

VDD

Dx VSS

0.1µF

VSS

S1

S2

RL

50Ω

VS

NC

GND

NETWORK

ANALYZER

RL

VOUT

50Ω

VS

CHANNEL-TO-CHANNEL CROSSTALK = 20 log VOUT

VS

Figure 34. Channel-to-Channel Crosstalk

I DS

12705-032

12705-031

12705-045

<!-- image -->

<!-- image -->

Figure 36. Switch Unpowered Leakage

Figure 37. Bandwidth

<!-- image -->

Figure 38. THD + N

<!-- image -->

<!-- image -->

Figure 39. Overvoltage Response Time, tRESPONSE

<!-- image -->

Figure 40. Overvoltage Recovery Time, tRECOVERY

<!-- image -->

12705-038

Figure 41. Interrupt Flag Response Time, tDIGRESP

Figure 45. Charge Injection, QINJ

<!-- image -->

## OUTLINE DIMENSIONS

## ORDERING GUIDE

Figure 46. 16-Lead Thin Shrink Small Outline Package [TSSOP] (RU-16)

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MO-153-AB Dimensions shown in millimeters

| Model 1 | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADG5412FTRUZ-EP | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |
| ADG5412FTRUZ-EP-R7 | -55°C to +125°C | 16-Lead Thin Shrink Small Outline Package [TSSOP] | RU-16 |

<!-- image -->