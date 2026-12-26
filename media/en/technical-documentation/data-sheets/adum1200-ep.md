<!-- lastmod 2015-12-01 -->
<!-- image -->

## Data Sheet

## FEATURES

Narrow body, 8-lead SOIC package Low power operation

## 5 V operation

1.1 mA per channel maximum at 0 Mbps to 2 Mbps

3.7 mA per channel maximum at 10 Mbps

8.2 mA per channel maximum at 25 Mbps

## 3 V operation

0.8 mA per channel maximum at 0 Mbps to 2 Mbps

2.2 mA per channel maximum at 10 Mbps

4.8 mA per channel maximum at 25 Mbps

Precise timing characteristics High common-mode transient immunity: &gt;25 kV/µs Safety and regulatory approvals

UL recognition

DIN V VDE V 0884-10 (VDE V 0884-10): 2006-12

2500 V rms for 1 minute per UL 1577 CSA Component Acceptance Notice #5A VDE Certificate of Conformity VIORM = 560 V peak

## ENHANCED PRODUCT FEATURES

Supports defense and aerospace applications (AQEC) Military temperature range (-55°C to +125°C) Controlled manufacturing baseline Enhanced product change notification Qualification data available on request

## APPLICATIONS

Size-critical multichannel isolation SPI interface/data converter isolation RS-232/RS-422/RS-485 transceiver isolation Digital field bus isolation

## Dual-Channel Digital Isolator

[ADuM1200-EP](http://www.analog.com/adum1200?doc=ADUM1200-EP.pdf)

## GENERAL DESCRIPTION

The ADuM1200-EP 1  is a dual-channel, digital isolator based on the Analog Devices, Inc., i Coupler® technology. Combining high speed CMOS and monolithic transformer technologies, this isolation component provides outstanding performance characteristics superior to alternatives, such as optocouplers.

By avoiding the use of LEDs and photodiodes, i Coupler devices remove the design difficulties commonly associated with optocouplers. The typical optocoupler concerns regarding uncertain current transfer ratios, nonlinear transfer functions, and temperature and lifetime effects are eliminated with the simple i Coupler digital interfaces and stable performance characteristics. The need for external drivers and other discrete components is eliminated with these i Coupler products. Furthermore, i Coupler devices consume one-tenth to one-sixth the power of optocouplers at comparable signal data rates.

The ADuM1200-EP isolator provides two independent isolation channels with a supply voltage on either side ranging from 3.0 V to 5.5 V . In addition, the ADuM1200-EP provides low pulse width distortion and tight channel-to-channel matching. Unlike other optocoupler alternatives, the ADuM1200-EP isolator has a patented refresh feature that ensures dc correctness in the absence of input logic transitions and during power-up/ power-down conditions.

Full details about this enhanced product are available in the ADuM1200/ADuM1201 data sheet, which should be consulted in conjunction with this data sheet.

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADUM1200-EP.pdf&product=ADUM1200-EP&rev=B)

## ADuM1200-EP

## TABLE OF CONTENTS

7/10-Revision 0: Initial Version

| Features .............................................................................................. 1 |
| - |
| Enhanced Product Features ............................................................ 1 |
| Applications....................................................................................... 1 |
| General Description......................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics-5V operation................................. 3 |
| Electrical Characteristics-3V operation................................. 5 |
| Electrical Characteristics-Mixed 5 V/3 Vor 3 V/5V Operation....................................................................................... 6 |
| Package Characteristics ............................................................... 8 |
| REVISION HISTORY |
| 2/14-Rev. Ato Rev. B |
| Range...............................................................................Throughout Changed MinimumV DDx from 2.7 Vto 3.0 |
| V...........Throughout |
| to Table 7............................................................................ |
| 5/12-Rev. 0 to Rev.A |
| Removed RoHS-Compliant from Features Section .................... ADuM1200WSRZ55 to ADuM1200UR-EP, Table 5... |
| to Ordering Guide.......................................................... 13 |
| Changes |
| Changed |
| 1 8 |
| 9 Changes to Table 10........................................................................ 10 |
| to Table 6............................................................................ 8 |
| Changes |
| Changes |

| Regulatory Information................................................................8 |
| - |
| Insulation and Safety-Related Specifications.............................8 |
| DIN VVDEV0884-10 (VDE V0884-10): 2006-12 |
| Insulation Characteristics ............................................................9 |
| Recommended Operating Conditions .......................................9 |
| Absolute Maximum Ratings ......................................................... 10 |
| ESD Caution................................................................................ 10 |
| Pin Configuration and Function Descriptions........................... 11 |
| Typical Performance Characteristics ........................................... 12 |
| Outline Dimensions....................................................................... 13 |
| Ordering Guide .......................................................................... 13 |

## SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS-5 V OPERATION

All voltages are relative to their respective ground; 4.5 V ≤ VDD1 ≤ 5.5 V , 4.5 V ≤ VDD2 ≤ 5.5 V; all minimum/maximum specifications apply over the entire recommended operating range, unless otherwise noted; all typical specifications are at TA = 25°C, VDD1 = VDD2 = 5 V .

Table 1.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions |
| - | - | - | - | - | - | - |
| DC SPECIFICATIONS |  |  |  |  |  |  |
| Input Supply Current per Channel, Quiescent | I DDI (Q) |  | 0.50 | 0.60 | mA |  |
| Output Supply Current per Channel, Quiescent | I DDO(Q) |  | 0.19 | 0.30 | mA |  |
| TotalSupplyCurrent,Two Channels 1 |  |  |  |  |  |  |
| DC to 2 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  | 1.1 | 1.4 | mA | DC to 1 MHz logic signal frequency |
| V DD2 Supply Current | I DD2 (Q) |  | 0.5 | 0.8 | mA | DCto1MHzlogicsignal frequency |
| 10 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  | 4.3 | 5.5 | mA | 5MHzlogic signal frequency |
| V DD2 Supply Current | I DD2 (Q) |  | 1.3 | 2.0 | mA | 5MHzlogic signal frequency |
| 25 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  | 10 | 13 | mA | 12.5MHzlogic signal frequency |
| V DD2 Supply Current | I DD2 (Q) |  | 2.8 | 3.4 | mA | 12.5MHzlogic signal frequency |
| Input Currents | I IA , I IB | -10 | +0.01 | +10 | µA |  |
| Logic High Input Threshold | V IH | 0.7 (V DD1 orV DD2 ) |  |  | V |  |
| Logic Low Input Threshold | V IL |  |  | 0.3 (V DD1 orV DD2 ) | V |  |
| Logic High Output Voltages | V OAH ,V OBH | (V DD1 orV DD2 ) - 0.1 | 5.0 |  | V | I Ox = -20 µA,V Ix =V IxH |
|  |  | (V DD1 orV DD2 ) - 0.5 | 4.8 |  | V | I Ox = -4 mA,V Ix =V IxH |
| Logic Low Output Voltages | V OAL ,V OBL |  | 0.0 | 0.1 | V | I Ox = 20 µA,V Ix =V IxL |
|  |  |  | 0.04 | 0.1 | V | I Ox = 400 µA,V Ix =V IxL |
|  |  |  | 0.2 | 0.4 | V | I Ox = 4 mA,V Ix =V IxL |
| SWITCHING SPECIFICATIONS |  |  |  |  |  |  |
| Minimum Pulse Width 2 | PW |  | 20 | 40 | ns |  |
| Maximum Data Rate 3 |  | 25 | 50 |  | Mbps |  |
| Propagation Delay 4 | t PHL , t PLH | 20 |  | 45 | ns |  |
| PulseWidth Distortion, &#124;t PLH -t PHL &#124; 4 | PWD |  |  | 3 | ns |  |
| Propagation Delay Skew 5 | t PSK |  |  | 15 | ns |  |
| Channel-to-Channel Matching 6 | t PSKCD /t PSKOD |  |  | 3 | ns |  |
| Output Rise/Fall Time (10% to 90%) | t R /t F |  | 2.5 |  | ns |  |
| Common-ModeTransient Immunity |  |  |  |  |  |  |
| LogicHigh Output 7 | &#124;CM H &#124; | 25 | 35 |  | kV/µs | V Ix =V DD1 ,V DD2 ,V CM =1000V, transientmagnitude=800V |
| LogicLowOutput 7 | &#124;CM L &#124; | 25 | 35 |  | kV/µs | V Ix = 0 V,V CM = 1000 V, transientmagnitude=800V |
| Refresh Rate | f r |  | 1.2 |  | Mbps |  |

## ADuM1200-EP

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions |
| - | - | - | - | - | - | - |
| DynamicSupplyCurrent per Channel 8 Input | I DDI (D) |  | 0.19 |  | mA/ Mbps |  |
| Output | I DDO(D) |  | 0.05 |  | mA/ Mbps |  |

## ELECTRICAL CHARACTERISTICS-3 V OPERATION

All voltages are relative to their respective ground; 3.0 V ≤ VDD1 ≤ 3.6 V , 3.0 V ≤ VDD2 ≤ 3.6 V; all minimum/maximum specifications apply over the entire recommended operating range, unless otherwise noted; all typical specifications are at TA = 25°C, VDD1 = VDD2 = 3 V .

Table 2

.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions |
| - | - | - | - | - | - | - |
| DC SPECIFICATIONS |  |  |  |  |  |  |
| Input Supply Current per Channel, Quiescent | I DDI (Q) |  | 0.26 | 0.35 | mA |  |
| OutputSupply Current per Channel, Quiescent | I DDO(Q) |  | 0.11 | 0.20 | mA |  |
| TotalSupplyCurrent,TwoChannels 1 DC to 2 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  | 0.6 | 1.0 | mA | DCto1MHzlogicsignalfrequency |
| V DD2 Supply Current | I DD2 (Q) |  | 0.2 | 0.6 | mA | DCto1MHzlogicsignalfrequency |
| 10 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  | 2.2 | 3.4 | mA | 5MHzlogicsignalfrequency |
| V DD2 Supply Current | I DD2 (Q) |  | 0.7 | 1.1 | mA | 5MHzlogicsignalfrequency |
| 25 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  | 5.2 | 7.7 | mA | 12.5 MHzlogicsignal frequency |
| V DD2 Supply Current | I DD2 (Q) |  | 1.5 | 2.0 | mA | 12.5 MHzlogicsignal frequency |
| Input Currents | I IA , I IB | -10 | +0.01 | +10 | µA |  |
| Logic High Input Threshold | V IH | 0.7 (V DD1 orV DD2 ) |  |  | V |  |
| Logic Low Input Threshold | V IL |  |  | 0.3 (V DD1 or V DD2 ) | V |  |
| Logic High Output Voltages | V OAH , V OBH | (V DD1 or V DD2 ) - 0.1 | 3.0 |  | V | I Ox = -20 µA, V Ix = V IxH |
|  |  | (V DD1 or V DD2 ) - 0.5 | 2.8 |  | V | I Ox = -4 mA, V Ix = V IxH |
| Logic Low Output Voltages | V OAL , V OBL |  | 0.0 | 0.1 | V | I Ox = 20 µA, V Ix = V IxL |
|  |  |  | 0.04 | 0.1 | V | I Ox = 400 µA, V Ix = V IxL |
|  |  |  | 0.2 | 0.4 | V | I Ox = 4 mA, V Ix = V IxL |
| SWITCHING SPECIFICATIONS |  |  |  |  |  |  |
| Minimum Pulse Width 2 | PW |  | 20 | 40 | ns |  |
| Maximum Data Rate 3 |  | 25 | 50 |  | Mbps |  |
| Propagation Delay 4 | t PHL , t PLH | 20 |  | 55 | ns |  |
| PulseWidth Distortion, &#124;t PLH -t PHL &#124; 4 | PWD |  |  | 3 | ns |  |
| Propagation Delay Skew 5 | t PSK |  |  | 16 | ns |  |
| Channel-to-Channel Matching 6 | t PSKCD /t PSKOD |  |  | 3 | ns |  |
| Output Rise/Fall Time (10% to 90%) | t R /t F |  | 2.5 |  | ns |  |
| Common-ModeTransientImmunity |  |  |  |  |  |  |
| Logic High Output 7 | &#124;CM H &#124; | 25 | 35 |  | kV/µs | V Ix =V DD1 ,V DD2 ,V CM =1000V, transientmagnitude=800V |
| LogicLowOutput 7 | &#124;CM L &#124; | 25 | 35 |  | kV/µs | V Ix = 0 V, V CM = 1000 V, transientmagnitude=800V |
| Refresh Rate | f r |  | 1.1 |  | Mbps |  |
| DynamicSupply Current per Channel 8 |  |  |  |  |  |  |
| Input | I DDI (D) |  | 0.10 |  | mA/ Mbps |  |
| Output | I DDO(D) |  | 0.03 |  | mA/ Mbps |  |

## ELECTRICAL CHARACTERISTICS-MIXED 5 V/3 V OR 3 V/5 V OPERATION

All voltages are relative to their respective ground; 5 V/3 V operation: 4.5 V ≤ VDD1 ≤ 5.5 V , 3.0 V ≤ VDD2 ≤ 3.6 V . 3 V/5 V operation: 3.0 V ≤ VDD1 ≤ 3.6 V , 4.5 V ≤ VDD2 ≤ 5.5 V; all minimum/maximum specifications apply over the entire recommended operating range, unless otherwise noted; all typical specifications are at TA = 25°C, VDD1 = 3.0 V , VDD2 = 5.0 V; or VDD1 = 5.0 V , VDD2 = 3.0 V .

## Table 3.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions |
| - | - | - | - | - | - | - |
| DC SPECIFICATIONS |  |  |  |  |  |  |
| Input Supply Current per Channel, Quiescent | I DDI (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 0.50 | 0.6 | mA |  |
| 3 V/5 V Operation |  |  | 0.26 | 0.35 | mA |  |
| Output Supply Current per Channel, | I DDO(Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 0.11 | 0.20 | mA |  |
| 3 V/5 V Operation |  |  | 0.19 | 0.25 | mA |  |
| TotalSupplyCurrent,TwoChannels 1 |  |  |  |  |  |  |
| DC to 2 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 1.1 | 1.4 | mA | DCto1MHzlogicsignalfrequency |
| 3 V/5 V Operation |  |  | 0.6 | 1.0 | mA | DCto1MHzlogicsignalfrequency |
| V DD2 Supply Current | I DD2 (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 0.2 | 0.6 | mA | DCto1MHzlogicsignalfrequency |
| 3 V/5 V Operation |  |  | 0.5 | 0.8 | mA | DCto1MHzlogicsignalfrequency |
| 10 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 4.3 | 5.5 | mA | 5MHzlogicsignalfrequency |
| 3 V/5 V Operation |  |  | 2.2 | 3.4 | mA | 5MHzlogicsignalfrequency |
| V DD2 Supply Current | I DD2 (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 0.7 | 1.1 | mA | 5MHzlogicsignalfrequency |
| 3 V/5 V Operation |  |  | 1.3 | 2.0 | mA | 5MHzlogicsignalfrequency |
| 25 Mbps |  |  |  |  |  |  |
| V DD1 Supply Current | I DD1 (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 10 | 13 | mA | 12.5 MHzlogicsignal frequency |
| 3 V/5 V Operation |  |  | 5.2 | 7.7 | mA | 12.5 MHzlogicsignal frequency |
| V DD2 Supply Current | I DD2 (Q) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 1.5 | 2.0 | mA | 12.5 MHzlogicsignal frequency |
| 3 V/5 V Operation |  |  | 2.8 | 3.4 | mA | 12.5 MHzlogicsignal frequency |
| Input Currents | I IA ,I IB | -10 | +0.01 | +10 | µA |  |
| Logic High Input Threshold | V IH | 0.7 (V DD1 orV DD2 ) |  |  | V |  |
| Logic Low Input Threshold | V IL |  |  | 0.3 (V DD1 or V DD2 | V |  |
| Logic High Output Voltages | V OAH , V OBH | (V DD1 or V DD2 ) - 0.1 | 3.0 |  | V | I Ox = -20 µA, V Ix = V IxH |
|  |  | (V DD1 or V DD2 ) - 0.5 | 2.8 |  | V | I Ox = -4 mA, V Ix = V IxH |
| Logic Low Output Voltages | V OAL , V OBL |  | 0.0 | 0.1 | V | I Ox = 20 µA, V Ix = V IxL |
|  |  |  | 0.04 | 0.1 | V | I Ox = 400 µA, V Ix = V IxL |
|  |  |  | 0.2 | 0.4 | V | I Ox = 4 mA, V Ix = V IxL |
| SWITCHING SPECIFICATIONS |  |  |  |  |  |  |
| Minimum Pulse Width 2 | PW |  | 20 | 40 | ns |  |
| Maximum Data Rate 3 |  | 25 | 50 |  | Mbps |  |
| Propagation Delay 4 | t PHL , t PLH | 20 |  | 50 | ns |  |
| PulseWidth Distortion, &#124;t PLH -t PHL &#124; 4 | PWD |  |  | 3 | ns |  |
| Propagation Delay Skew 5 | t PSK |  |  | 15 | ns |  |
| Channel-to-Channel Matching 6 | t PSKCD /t PSKOD |  |  | 3 | ns |  |
| Output Rise/Fall Time (10% to 90%) | t R /t F |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 3.0 |  | ns |  |
| 3 V/5 V Operation |  |  | 2.5 |  | ns |  |

## Data Sheet

## ADuM1200-EP

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions |
| - | - | - | - | - | - | - |
| Common-ModeTransientImmunity |  |  |  |  |  |  |
| Logic High Output 7 | &#124;CM H &#124; | 25 | 35 |  | kV/µs | V Ix =V DD1 ,V DD2 ,V CM =1000V, transientmagnitude=800V |
| Logic Low Output 7 | &#124;CM L &#124; | 25 | 35 |  | kV/µs | V Ix = 0 V, V CM = 1000 V, transientmagnitude=800V |
| Refresh Rate | f r |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 1.2 |  | Mbps |  |
| 3 V/5 V Operation |  |  | 1.1 |  | Mbps |  |
| Input Dynamic Supply Current per Channel 8 | I DDI (D) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 0.19 |  | mA/ Mbps |  |
| 3 V/5 V Operation |  |  | 0.10 |  | mA/ Mbps |  |
| Output Dynamic Supply Current per Channel 8 | I DDO(D) |  |  |  |  |  |
| 5 V/3 V Operation |  |  | 0.03 |  | mA/ Mbps |  |
| 3 V/5 V Operation |  |  | 0.05 |  | mA/ Mbps |  |

## PACKAGE CHARACTERISTICS

Table 4.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions |
| - | - | - | - | - | - | - |
| Resistance (Input-to-Output) 1 | R I-O |  | 10 12 |  | Ω |  |
| Capacitance (Input-to-Output) 1 | C I-O |  | 1.0 |  | pF | f = 1 MHz |
| Input Capacitance | C I |  | 4.0 |  | pF |  |
| IC Junction-to-Case Thermal Resistance, Side 1 | θ JCI |  | 46 |  | °C/W | Thermocouple located at center of package underside |
| IC Junction-to-Case Thermal Resistance, Side 2 | θ JCO |  | 41 |  | °C/W |  |

## REGULATORY INFORMATION

The ADuM1200-EP is approved by the organizations listed in Table 5. See Table 10 for details regarding recommended maximum working voltages for specific cross-isolation waveforms and insulation levels.

## Table 5.

| UL | CSA | VDE |
| - | - | - |
| Recognized Under 1577 Component Recognition Program 1 Single/Basic 2500V rms Isolation Voltage | Approved under CSA Component Acceptance Notice #5A Basic insulation per CSA 60950-1-03 and IEC 60950-1, 400V rms (566 peak) maximum working voltage Functional insulation per CSA 60950-1-03 and IEC 60950-1, 800V rms (1131V peak) maximum working voltage | Certified according to DINVVDE V0884-10 (VDEV0884-10): 2006-12 2 Reinforced insulation, 560V peak |
| File E214100 | File 205078 | File 2471900-4880-0001 |

## INSULATION AND SAFETY-RELATED SPECIFICATIONS

## Table 6.

| Parameter | Symbol | Value | Unit | Conditions |
| - | - | - | - | - |
| Rated Dielectric Insulation Voltage |  | 2500 | V rms | 1 minute duration |
| Clearance in the Plane of the PCB | CL PCB | 4.5 | mmmin | Measured from input terminals to output terminals, shortest line of sight distance through air in the plane of the PCB |
| Minimum External Air Gap (Clearance) | L(I01) | 4.0 | mmmin | Measured from input terminals to output terminals, shortest distance through air |
| Minimum External Tracking (Creepage) | L(I02) | 4.0 | mmmin | Measured from input terminals to output terminals, shortest distance path along body |
| Minimum Internal Gap (Internal Clearance) |  | 0.017 | mmmin | Insulation distance through insulation |
| Tracking Resistance (Comparative Tracking Index) | CTI | >400 | V | DIN IEC 112/VDE 0303 Part 1 |
| Isolation Group |  | II |  | Material Group (DINVDE 0110, 1/89, Table 1) |

## DIN V VDE V 0884-10 (VDE V 0884-10): 2006-12 INSULATION CHARACTERISTICS

This isolator is suitable for reinforced isolation within the safety limit data only. Maintenance of the safety data is ensured by protective circuits. Note that the * marking on the package denotes DIN V VDE V 0884-10 approval for a 560 V peak working voltage.

Table 7.

Figure 2. Thermal Derating Curve, Dependence of SafetyLimiting Values on Case Temperature per DIN V VDE V 0884-10

| Description | Conditions | Symbol | Characteristic | Unit |
| - | - | - | - | - |
| Installation Classification per DINVDE 0110 For Rated Mains Voltage ≤ 150V rms For Rated Mains Voltage ≤ 300V rms For Rated Mains Voltage ≤ 400V rms Climatic Classification Pollution Degree per DINVDE 0110, Table 1 MaximumWorking Insulation Voltage Input-to-Output Test Voltage, Method B1 Input-to-Output Test Voltage, Method A After Environmental Tests Subgroup 1 |  |  | I to IV I to III I to II 40/125/21 2 |  |
|  |  | V IORM | 560 | V peak |
|  | V IORM × 1.875=V PR , 100% production test, t m = 1 second, partial discharge < 5 pC | V PR | 1050 | V peak |
|  | V IORM × 1.6=V PR , t m = 60 seconds, partial discharge < 5 pC | V PR |  |  |
|  |  |  | 896 | V peak |
| After Input and/or SafetyTestSubgroup2 and Subgroup 3 | V IORM × 1.2=V PR , t m = 60 seconds, partial discharge < 5 pC |  | 672 | V peak |
| Highest Allowable Overvoltage | Transient overvoltage, t TR = 10 seconds | V TR | 4000 | V peak |
| Safety-Limiting Values | Maximum value allowed in the event of a failure (see Figure 2) |  |  |  |
| Case Temperature |  | T S | 150 | °C |
| Side 1 Current |  | I S1 | 160 | mA |
| Side 2 Current |  | I S2 | 170 | mA |
| Insulation Resistance at T S | V IO = 500V | R S | >10 9 | Ω |

<!-- image -->

## RECOMMENDED OPERATING CONDITIONS

| Table 8. | Rating |
| - | - |
| Operating Temperature (T A ) | -55°C to +125°C |
| Supply Voltages (V DD1 ,V DD2 ) 1 | 3.0V to 5.5V |
| Input Signal Rise and Fall Times | 1.0 ms |

## ABSOLUTE MAXIMUM RATINGS

Ambient temperature = 25°C, unless otherwise noted.

## Table 9.

| Parameter | Rating |
| - | - |
| Storage Temperature (T ST ) | -55°C to +150°C |
| Ambient OperatingTemperature (T A ) | -55°C to +125°C |
| SupplyVoltages (V DD1 ,V DD2 ) 1 | -0.5V to +7.0V |
| Input Voltages (V IA ,V IB ) 1, 2 | -0.5V toV DDI + 0.5V |
| OutputVoltages (V OA ,V OB ) 1,2 | -0.5V toV DDO + 0.5V |
| Average Output Current per Pin (I O ) 3 | -11mAto+11mA |
| Common-ModeTransients(CM L ,CM H ) 4 | -100kV/µs to +100 kV/µs |

- 2 VDDI and VDDO refer to the supply voltages on the input and output sides of a given channel, respectively.
- 3  See Figure 2 for maximum rated current values for various temperatures.
- 4  Refers to common-mode transients across the insulation barrier. Common-mode transients exceeding the absolute maximum ratings can cause latch-up or permanent damage.

Table 10. Maximum Continuous Working Voltage 1

| Parameter | Max | Unit | Constraint |
| - | - | - | - |
| ACVoltage, |  |  |  |
| Bipolar Waveform | 565 | V PEAK | 50-year minimum lifetime |
| Unipolar Waveform | 1131 | V PEAK | 50-year minimum lifetime |
| DCVoltage | 1131 | V PEAK | 50-year minimum lifetime |

1 Refers to continuous voltage magnitude imposed across the isolation barrier.

## Table 11. Truth Table (Positive Logic)

| V IA Input 1 | V IB Input 1 | V DD1 State | V DD2 State | V OA Output 1 | V OB Output 1 | Notes |
| - | - | - | - | - | - | - |
| H | H | Powered | Powered | H | H |  |
| L | L | Powered | Powered | L | L |  |
| H | L | Powered | Powered | H | L |  |
| L | H | Powered | Powered | L | H |  |
| X | X | Unpowered | Powered | H | H | Outputs return to the input state within 1 µs ofV DDI power restoration. |
| X | X | Powered | Unpowered | Indeterminate | Indeterminate | Outputs return to the input state within 1 µs ofV DDO power restoration. |

Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operational section of this specification is not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

Figure 3. Pin Configuration

Table 12. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V DD1 | Supply Voltage for Isolator Side 1. |
| 2 | V IA | Logic Input A. |
| 3 | V IB | Logic Input B. |
| 4 | GND 1 | Ground 1. Ground reference for Isolator Side 1. |
| 5 | GND 2 | Ground 2. Ground reference for Isolator Side 2. |
| 6 | V OB | Logic Output B. |
| 7 | V OA | Logic Output A. |
| 8 | V DD2 | Supply Voltage for Isolator Side 2. |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. Typical Input Supply Current per Channel vs. Data Rate for 5 V and 3 V Operation

<!-- image -->

Figure 5. Typical Output Supply Current per Channel vs. Data Rate for 5 V and 3 V Operation (No Output Load)

<!-- image -->

Figure 6. Typical Output Supply Current per Channel vs. Data Rate for 5 V and 3 V Operation (15 pF Output Load)

Figure 7. Typical VDD1 Supply Current vs. Data Rate for 5 V and 3 V Operation

<!-- image -->

Figure 8. Typical VDD2 Supply Current vs. Data Rate for 5 V and 3 V Operation

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-012-AA

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN.

Figure 9. 8-Lead Standard Small Outline Package [SOIC\_N] Narrow Body (R-8)

Dimensions shown in millimeters (inches)

| Model | Number of Inputs, V DD1 Side | Number of Inputs, V DD2 Side | Maximum Data Rate (Mbps) | Maximum Propagation Delay, 5 V(ns) | Maximum Pulse Width Distortion (ns) | Temperature Range | Package Description | Package Option |
| - | - | - | - | - | - | - | - | - |
| ADuM1200UR-EP | 2 | 0 | 25 | 45 | 3 | -55°C to +125°C | 8-Lead SOIC_N | R-8 |
| ADuM1200UR-EP-RL7 | 2 | 0 | 25 | 45 | 3 | -55°C to +125°C | 8-Lead SOIC_N | R-8 |

## ORDERING GUIDE

012407-A

## ADuM1200-EP

## NOTES

Data Sheet

## Data Sheet

## NOTES

ADuM1200-EP

NOTES

<!-- image -->

Data Sheet