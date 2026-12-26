<!-- lastmod 2016-07-25 -->
<!-- image -->

## Enhanced Product

## FEATURES

Stable over time and temperature

0.5% initial error accuracy

1% accuracy error over the full temperature range Compatible with Type II or Type III compensation networks Reference output voltage: 1.225 V

Compatible with Distributed-power Open Standards Alliance (DOSA)

Low power operation: &lt;7 mA total Wide voltage supply range: 3.0 V to 20 V (VDD1 and VDD2) Output -3 dB bandwidth: 400 kHz typical Isolation voltage: 5000 V rms reinforced

[Safety and regulatory approvals](http://www.analog.com/icouplersafety?doc=ADuM4790-EP.pdf)

UL recognition: 5000 V rms for 1 minute per UL 1577 CSA Component Acceptance Notice 5A VDE certificate of conformity DIN V VDE V 0884-10 (VDE V 0884-10):2006-12

VIORM = 849 V peak

## ENHANCED FEATURES

Supports defense and aerospace applications (AQEC standard)

Military temperature range (-55°C to +125°C) Controlled manufacturing baseline One assembly/test site One fabrication site Enhanced product change notification

Qualification data available on request

## APPLICATIONS

Linear feedback power supplies Inverters Uninterruptible power supplies (UPS) DOSA-compatible modules Voltage monitors

<!-- image -->

## [Document Feedback](https://form.analog.com/Form_Pages/feedback/documentfeedback.aspx?doc=ADuM4190-EP.pdf&product=ADuM4190-EP&rev=0)

Information  furnished  by  Analog  Devices  is  believed  to  be  accurate  and  reliable.  However ,  no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective owners.

## High Stability, Isolated Error Amplifier

[ADuM4190-EP](http://www.analog.com/ADuM4190?doc=ADuM4190-EP.pdf)

## GENERAL DESCRIPTION

The ADuM4190-EP 1  is an isolated error amplifier based on Analog Devices, Inc., i Coupler® technology. The ADuM4190-EP is ideal for linear feedback power supplies. The primary side controllers of the ADuM4190-EP enable improvements in transient response, power density, and stability as compared to commonly used optocoupler and shunt regulator solutions.

Unlike optocoupler-based solutions, which have an uncertain current transfer ratio over lifetime and at high temperatures, the ADuM4190-EP transfer function does not change over its lifetime and is stable over a wide temperature range of -55°C to +125°C.

Included in the ADuM4190-EP is a wideband operational amplifier for a variety of commonly used power supply loop compensation techniques. The ADuM4190-EP is fast enough to allow a feedback loop to react to fast transient conditions and overcurrent conditions. Also included is a high accuracy 1.225 V reference to compare with the supply output setpoint.

The ADuM4190-EP is packaged in a wide body, 16-lead SOIC package for a reinforced 5000 V rms isolation voltage rating.

Additional application and technical information can be found in the ADuM4190 data sheet.

## ADuM4190-EP

## TABLE OF CONTENTS

| Features .............................................................................................. |
| - |
| Enhanced Features............................................................................ |
| Applications....................................................................................... |
| General Description......................................................................... |
| Functional Block Diagram .............................................................. |
| Revision History ............................................................................... |
| Specifications..................................................................................... |
| Package Characteristics ............................................................... |
| Regulatory Information............................................................... |
| Insulation and Safety Related Specifications ............................ |
| Recommended Operating Conditions ...................................... |

## REVISION HISTORY

7/2016-Revision 0: Initial Version

## Enhanced Product

| DINVVDEV0884-10 (VDEV 0884-10):2006-12 Insulation Characteristics ...............................................................................6 |
| - |
| Absolute Maximum Ratings ............................................................7 |
| ESD Caution...................................................................................7 |
| Pin Configuration and Function Descriptions..............................8 |
| Typical Performance Characteristics ..............................................9 |
| Test Circuits..................................................................................... 13 |
| Outline Dimensions....................................................................... 14 |
| Ordering Guide .......................................................................... 14 |

## SPECIFICATIONS

VDD1 = V DD2 = 3 V to 20 V for T A = T MIN to T MAX . All typical specifications are at T A = 25°C and V DD1 = V DD2 = 5 V, unless otherwise noted.

Table 1.

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| ACCURACY | (1.225V - EA OUT )/1.225V × 100%; see Figure 27 |  |  |  |  |
| Initial Error | T = 25°C |  | 0.25 | 0.5 | % |
| Total Error | A T A =T MIN to T MAX |  | 0.5 | 1 | % |
| OP AMP |  |  |  |  |  |
| Offset Error |  | -5 | ±2.5 | +5 | mV |
| Open-Loop Gain |  | 66 | 80 |  | dB |
| Input Common-Mode Range |  | 0.35 |  | 1.5 | V |
| Gain Bandwidth Product |  |  | 10 |  | MHz |
| Common-Mode Rejection |  |  | 72 |  | dB |
| Input Capacitance |  |  | 2 |  | pF |
| Output Voltage Range | COMP pin | 0.2 |  | 2.7 | V |
| Input Bias Current |  |  | 0.01 |  | µA |
| REFERENCE |  |  |  |  |  |
| Output Voltage | 0mAto1mAload, C REFOUT = 15 pF T |  |  |  |  |
|  | A = 25°C | 1.215 | 1.225 | 1.235 | V |
|  | T A =T MIN to T MAX | 1.213 | 1.225 | 1.237 | V |
| Output Current | C REFOUT = 15 pF | 2.0 |  |  | mA |
| UNDERVOLTATE LOCK OUT (UVLO) |  |  |  |  |  |
| Positive Going Threshold |  |  | 2.8 | 2.96 | V |
| Negative Going Threshold | threshold | 2.4 | 2.6 |  | V |
| EA OUT Impedance | V DD2 orV DD1 < UVLO |  | High-Z |  | Ω |
| OUTPUT CHARACTERISTICS | See Figure 29 |  |  |  |  |
| Output Gain 1 | From COMPto EA OUT , 0.4V to 2.1V,±3mA | 0.83 | 1.0 | 1.17 | V/V |
|  | From EA OUT to EA OUT2 , 0.4V to 2.1 V, ±1 mA,V DD1 = 20V | 2.5 | 2.6 | 2.7 | V/V |
| Output Offset Voltage | From COMPto EA OUT , 0.4V to 2.1V,±3mA | -0.4 | +0.05 | +0.4 | V |
|  | From EA OUT to EA OUT2 , 0.4V to 2.1 V, ±1 mA,V DD1 = 20V | -0.1 | +0.01 | +0.1 | V |
| Output Linearity 2 | From COMPto EA OUT , 0.4V to 2.1V,±3mA | -1.0 | +0.15 | +1.0 | % |
|  | From EA OUT to EA OUT2 , 0.4V to 2.1 V, ±1 mA,V DD1 = 20V | -1.0 | +0.1 | +1.0 | % |
| Output -3 dB Bandwidth | From COMPto EA OUT , 0.4V to 2.1 V, ±3 mA, and from COMP to EA OUT2 , 0.4V to 2.1 V, ±1 mA,V DD1 = 20V | 250 | 400 |  | kHz |
| Output Voltage | ±3 mAoutput |  |  |  |  |
| EA OUT |  |  |  |  |  |
| LowVoltage |  |  |  | 0.4 | V |
| HighVoltage |  | 2.4 | 2.5 |  | V |
| OUT2 LowVoltage | V DD1 = 4.5V to 5.5V |  | 0.3 | 0.6 | V |
|  | V DD1 = 10V to 20V |  | 0.3 | 0.6 | V |
| HighVoltage | V DD1 = 4.5V to 5.5V | 4.8 | 4.9 |  | V |
|  | V DD1 = 10V to 20V | 5.0 | 5.4 |  | V |
| Noise | See Figure 15 |  |  |  |  |
| EA OUT |  |  | 1.7 |  | mVrms |
| EA OUT2 |  |  | 4.8 |  | mVrms |
| POWER SUPPLY |  |  |  |  |  |
| Operating Range |  |  |  |  |  |
| Side 1 | V DD1 | 3.0 |  | 20 | V |
| Side 2 | V DD2 | 3.0 |  | 20 | V |

## ADuM4190-EP

| Parameter | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| Power Supply Rejection | DC,V DD1 =V DD2 = 3.0V to 20V | 60 |  |  | dB |
| Supply Current |  |  |  |  |  |
| I DD1 | See Figure 4 |  | 1.4 | 2.0 | mA |
| I DD2 | See Figure 5 |  | 2.9 | 5.0 | mA |

## PACKAGE CHARACTERISTICS

## Table 2.

| Parameter | Symbol | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - | - |
| RESISTANCE Input to Output 1 | R I-O |  | 10 13 |  | Ω |  |
| CAPACITANCE Input to Output 1 Input Capacitance 2 | C I-O C I |  | 2.2 4.0 |  | pF pF | f = 1MHz |
| IC JUNCTION-TO-AMBIENTTHERMAL RESISTANCE | θ JA |  | 45 |  | °C/W | Thermocouple located at center of package underside |

## REGULATORY INFORMATION

The ADuM4190-EP is pending approval by the organizations listed in Table 3. See Table 8 for recommended maximum working voltages for specific cross-isolation waveforms and insulation levels.

## Table 3.

| UL(Pending) | CSA(Pending) | VDE(Pending) | CQC(Pending) |
| - | - | - | - |
| Recognized under UL 1577 Component Recognition Program 1 | Approved under CSA Component Acceptance Notice 5A | CertifiedaccordingtoDINVVDEV 0884-10 (VDEV0884-10):2006-12 2 | CertifiedbyCQC11-471543-2015, GB4943.1-2011 |
| Single Protection, 5000V rms Isolation Voltage, 16-Lead SOIC | Reinforced insulation per CSA 60950-1-03 and IEC 60950-1, 400V rms (565V peak) maximum working voltage Basic insulation per CSA60950-1-03 and IEC 60950-1, 800V rms (1131V peak) maximum working voltage | Reinforced insulation, 849V peak | Reinforced insulation at400Vrms (565V peak), tropical climate, altitude ≤ 5000 meters |
| Certified temperature range: -40°C to +125°C | Certified temperature range: -40°C to +125°C | Certified temperature range: -40°C to +125°C | Certified temperature range: -40°C to +125°C |
| File E214100 | File 205078 | File 2471900-4880-0001 | File CQC15001129480 |

2

In accordance with DIN V VDE V 0884-10 (VDE V 0884-10):2006-12, each ADuM4190-EP is proof tested by applying an insulation test voltage ≥ 1590 V peak for 1 sec

(partial discharge detection limit = 5 pC). The asterisk (*) marking branded on the component designates DIN V VDE V 0884-10 (VDE V 0884-10):2006-12 approval.

## INSULATION AND SAFETY RELATED SPECIFICATIONS

Table 4.

| Parameter | Symbol | Value | Unit | Test Conditions/Comments |
| - | - | - | - | - |
| Rated Dielectric Insulation Voltage |  | 5000 | V rms | 1-minute duration |
| Minimum External Air Gap (Clearance) | L(I01) | 8.0 min | mm | Measured from input terminals to output terminals, shortest distance through air alongthePCBmounting plane, as an aid to PCB layout |
| Minimum External Tracking (Creepage) | L(I02) | 8.3 min | mm | Measured from input terminals to output terminals, shortest distance path along body |
| Minimum Internal Gap (Internal Clearance) |  | 0.017 min | mm | Insulation distance through insulation |
| Tracking Resistance (Comparative Tracking Index) | CTI | >400 | V | DIN IEC 112/VDE 0303, Part 1 |
| Isolation Group |  | II |  | Material Group DINVDE 0110, 1/89, Table 1 |

## RECOMMENDED OPERATING CONDITIONS

Table 5.

| Parameter | Symbol | Min | Typ | Max | Unit |
| - | - | - | - | - | - |
| OPERATINGTEMPERATURE | T A | -55 |  | +125 | °C |
| SUPPLY VOLTAGES 1 | V DD1 ,V DD2 | 3.0 |  | 20 | V |
| INPUT SIGNAL RISE AND FALL TIMES | t R , t F |  |  | 1.0 | ms |

## DIN V VDE V 0884-10 (VDE V 0884-10):2006-12 INSULATION CHARACTERISTICS

This isolator is suitable for reinforced isolation only within the safety limit data. Maintenance of the safety data is ensured by protective circuits. The asterisk (*) marking branded on the component designates DIN V VDE V 0884-10 (VDE V 0884-10):2006-12 approval for an 849 V peak working voltage.

## Table 6.

Figure 2. Thermal Derating Curve, Dependence of Safety Limiting Values on Case Temperature, per DIN V VDE V 0884-10

| Description | Test Conditions/Comments | Symbol | Characteristic | Unit |
| - | - | - | - | - |
| Installation Classification per DINVDE 0110 For Rated Mains Voltage ≤ 150V rms For Rated Mains Voltage ≤ 300V rms For Rated Mains Voltage ≤ 400V rms Climatic Classification Pollution Degree per DINVDE 0110, Table 1 |  |  | I to IV I to IV I to III |  |
|  |  |  | 40/105/21 |  |
|  |  |  | 2 |  |
| Insulation Voltage |  |  |  |  |
| MaximumWorking |  | V IORM | 849 | V peak |
| Input-to-Output Test Voltage, Method B1 | V IORM × 1.875=V pd(m) , 100% production test, t ini = 60 sec, t m = 10 sec, partial discharge < 5 pC | V pd(m) | 1592 | V peak |
| Input-to-Output Test Voltage, Method A |  |  |  |  |
| After Environmental Tests Subgroup 1 | V IORM × 1.5=V pd(m) , t ini = 60 sec, t m = 10 sec, partial discharge < 5 pC | V pd(m) | 1273 | V peak |
| After Input and/or Safety Tests Subgroup 2 and Subgroup 3 | V IORM × 1.2=V pd(m) , t ini = 60 sec, t m = 10 sec, partial discharge < 5 pC | V pd(m) | 1018 | V peak |
| Highest Allowable Overvoltage |  | V IOTM | 6000 | V peak |
| Surge Isolation Voltage | V peak =10kV; 1.2 µs rise time; 50 µs, 50%fall time | V IOSM | 6000 | V peak |
| Safety Limiting Values | Maximum value allowed in the event of a failure (see Figure 2) |  |  |  |
| Maximum Junction Temperature |  | T S | 150 | °C |
| Safety Total Dissipated Power |  | P S | 2.78 | W |
| Insulation Resistance at T S | V IO = 500V | R S | >10 9 | Ω |

<!-- image -->

## ABSOLUTE MAXIMUM RATINGS

TA = 25°C, unless otherwise noted.

## Table 7.

| Parameter | Rating |
| - | - |
| Storage Temperature (T ST ) Range | -65°C to +150°C |
| Ambient Operating Temperature (T A ) Range | -55°C to +125°C |
| Junction Temperature Range | -55°C to +150°C |
| Supply Voltage Range 1 |  |
| V DD1 ,V DD2 | -0.5V to +24V |
| V REG1 ,V REG2 | -0.5V to +3.6V |
| Input Voltage Range (+IN, -IN) | -0.5V to +3.6V |
| Output Voltage Range |  |
| REF OUT , REF OUT1 , COMP, EA OUT | -0.5V to +3.6V |
| EA OUT2 | -0.5V to +5.5V |
| Output Current per Output PinRange | -11mAto+11mA |
| Common-ModeTransients Range 2 | -100kV/µs to +100 kV/µs |

- 1 All voltages are relative to their respective grounds.

2  Refers to common-mode transients across the insulation barrier. Commonmode transients exceeding the absolute maximum ratings may cause latch-up or permanent damage.

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

Table 8. Maximum Continuous Working Voltage 1

| Parameter | Max | Unit | Constraint |
| - | - | - | - |
| ACVoltage |  |  | 50-year minimum lifetime |
| Bipolar Waveform | 560 | V peak |  |
| Unipolar Waveform | 1131 | V peak |  |
| DCVoltage | 1131 | V peak | 50-year minimum lifetime |

1 Refers to the continuous voltage magnitude imposed across the isolation barrier.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

Figure 3. Pin Configuration

<!-- image -->

Table 9. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V DD1 | Supply Voltage for Side 1 (3.0V to 20 V). Connect a 1 µF capacitor betweenV DD1 andGND 1 . |
| 2, 8 | GND 1 | Ground Reference for Side 1. |
| 3 | V REG1 | Internal Supply Voltage for Side 1. Connect a 1 µF capacitor betweenV REG1 and GND 1 . |
| 4 | REF OUT1 | Reference Output Voltage for Side 1. The maximum recommended capacitance for this pin (C REFOUT1 ) is 15 pF. |
| 5 | NC | No Connection. Connect Pin 5 toGND 1 ; do not leave this pin floating. |
| 6 | EA OUT2 | Isolated Output Voltage 2, Open-Drain Output. Connect a pull-up resistor between EA OUT2 andV DD1 for current up to 1 mA. |
| 7 | EA OUT | Isolated Output Voltage. |
| 9, 15 | GND 2 | Ground Reference for Side 2. |
| 10 | COMP | Output of the OpAmp.Aloop compensation network can be connected between theCOMPpin and the -IN pin. |
| 11 | -IN | Inverting Op AmpInput. Pin 11 is the connection for the power supply setpoint and compensation network. |
| 12 | +IN | Noninverting Op AmpInput. Pin 12 can be used as a reference input. |
| 13 | REF OUT | Reference Output Voltage for Side 2. The maximum recommended capacitance for this pin (C REFOUT ) is 15 pF. |
| 14 | V REG2 | Internal Supply Voltage for Side 2. Connect a 1 µF capacitor betweenV REG2 and GND 2 . |
| 16 | V DD2 | Supply Voltage for Side 2 (3.0V to 20 V). Connect a 1 µF capacitor betweenV DD2 andGND 2 . |

## TYPICAL PERFORMANCE CHARACTERISTICS

<!-- image -->

Figure 4. Typical IDD1 Supply Current vs. Junction Temperature for VDD = 20 V and VDD = 5 V

<!-- image -->

Figure 5. Typical IDD2 Supply Current vs. Junction Temperature for VDD = 20 V and VDD = 5 V

<!-- image -->

Figure 6. +IN, -IN Input Bias Current vs. Junction Temperature

<!-- image -->

Figure 7. REFOUT Accuracy vs. Junction Temperature

Figure 8. EAOUT Accuracy vs. Junction Temperature

<!-- image -->

Figure 9. Op Amp Offset Voltage vs. Junction Temperature

<!-- image -->

## ADuM4190-EP

<!-- image -->

Figure 10. Op Amp Open-Loop Gain vs. Junction Temperature

<!-- image -->

Figure 11. EAOUT Gain vs. Junction Temperature

<!-- image -->

Figure 12. EAOUT2 Gain vs. Junction Temperature

<!-- image -->

Figure 13. EAOUT Offset Voltage vs. Junction Temperature

Figure 14. EAOUT2 Offset Voltage vs. Junction Temperature

<!-- image -->

Figure 15. Output Noise with Test Circuit 1 (10 mV/DIV), Channel 1 = EAOUT, Channel 2 = EAOUT2

<!-- image -->

## Enhanced Product

<!-- image -->

Figure 16. COMP to EAOUT Gain Distribution at 25°C

Figure 17. COMP to EAOUT Gain Distribution at 125°C

<!-- image -->

Figure 18. COMP to EAOUT Gain Distribution at -55°C

<!-- image -->

## ADuM4190-EP

Figure 19. COMP to EAOUT Offset Distribution at 25°C

<!-- image -->

Figure 20. COMP to EAOUT Offset Distribution at 125°C

<!-- image -->

14460-021

Figure 21. COMP to EAOUT Offset Distribution at -55°C

<!-- image -->

<!-- image -->

Figure 22. EAOUT Accuracy Distribution at 25°C

<!-- image -->

Figure 23. EAOUT Accuracy Distribution at 125°C

<!-- image -->

Figure 24. EAOUT Accuracy Distribution at -55°C

Figure 25. Output 100 kHz Signal with Test Circuit 3, Channel 1 = +IN, Channel 2 = EAOUT, Channel 3 = EAOUT2

<!-- image -->

Figure 26. Output Square Wave Response with Test Circuit 3, Channel 1 = +IN, Channel 2 = EAOUT, Channel 3 = EAOUT2

<!-- image -->

## TEST CIRCUITS

<!-- image -->

Figure 27. Accuracy Circuit Using EAOUT

Figure 28. Accuracy Circuit Using EAOUT2

<!-- image -->

Figure 29. Isolated Amplifier Circuit

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

COMPLIANT TO JEDEC STANDARDS MS-013-AC

Figure 30. 16-Lead Standard Small Outline Package, with Increased Creepage [SOIC\_IC] Wide Body (RI-16-2) Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | Typical Bandwidth (kHz) | Package Description | PackageOption |
| - | - | - | - | - |
| ADuM4190TRIZ-EP | -55°C to +125°C | 400 | 16-Lead Standard Small Outline Package, with Increased Creepage [SOIC_IC] | RI-16-2 |
| ADuM4190TRIZ-EP-RL | -55°C to +125°C | 400 | 16-Lead Standard Small Outline Package, with Increased Creepage [SOIC_IC] | RI-16-2 |

<!-- image -->