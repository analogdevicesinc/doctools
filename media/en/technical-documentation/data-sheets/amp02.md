<!-- lastmod 2016-04-22 -->
<!-- image -->

## FEATURES

Low Offset Voltage: 100 𝛍 V max Low Drift: 2 𝛍 V/ ° C max Wide Gain Range: 1 to 10,000 High Common-Mode Rejection: 115 dB min High Bandwidth (G = 1000): 200 kHz typ Gain Equation Accuracy: 0.5% max Single Resistor Gain Set Input Overvoltage Protection Low Cost Available in Die Form

## APPLICATIONS

Differential Amplifier

Programmable Gain Instrumentation Amplifier

Strain Gage Amplifier Thermocouple Amplifier RTD Amplifier Medical Instrumentation Data Acquisition Systems

## GENERAL DESCRIPTION

The AMP02 is the first precision instrumentation amplifier available in an 8-lead package. Gain of the AMP02 is set by a single external resistor and can range from 1 to 10,000. No gain set resistor is required for unity gain. The AMP02 includes an input protection network that allows the inputs to be taken 60 V beyond either supply rail without damaging the device.

Laser trimming reduces the input offset voltage to under 100 µ V. Output offset voltage is below 4 mV, and gain accuracy is better than 0.5% for a gain of 1000. ADI's proprietary thin-film resistor process keeps the gain temperature coefficient under 50 ppm/ ° C.

Information furnished by Analog Devices is believed to be accurate and reliable. However, no responsibility is assumed by Analog Devices for its use, nor for any infringements of patents or other rights of third parties that may result from its use. No license is granted by implication or otherwise under any patent or patent rights of Analog Devices. Trademarks and registered trademarks are the property of their respective companies.

## High Accuracy

## Instrumentation Amplifier

## AMP02

## FUNCTIONAL BLOCK DIAGRAM

Figure 1. Basic Circuit Connections

<!-- image -->

Due to the AMP02's design, its bandwidth remains very high over a wide range of gain. Slew rate is over 4 V/ µ s, making the AMP02 ideal for fast data acquisition systems.

A reference pin is provided to allow the output to be referenced to an external dc level. This pin may be used for offset correction or level shifting as required. In the 8-lead package, sense is internally connected to the output.

For an instrumentation amplifier with the highest precision, consult the AMP01 data sheet.

## AMP02-SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS (@ VS = ± 15 V, V CM = 0 V, T A = 25 ° C, unless otherwise noted.)

| Parameter | Symbol | Conditions | Min | AMP02E Typ | Max | Min | AMP02F Typ | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit | Unit |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| OFFSET VOLTAGE Input Offset Voltage Input Offset Voltage Output Offset Output Offset Power Supply | V IOS Drift TCV IOS Voltage V OOS Voltage Drift TCV OOS Rejection PSR | T A = 25 ° C -40 ° C ≤ T A ≤ +85 ° C -40 ° C ≤ T A ≤ +85 ° C T A = 25 ° C -40 ° C ≤ T A ≤ +85 ° C -40 ° C ≤ T A ≤ +85 ° C V S = ± 4.8 V to ± 18 V G = 100, 1000 | 115 100 80 | 20 50 0.5 1 4 50 125 | 100 200 2 4 10 100 | 1 2 | 40 100 9 100 115 | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | 110 | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB | µ V µ V µ V/ ° C mV mV µ V/ ° C dB |
| INPUT CURRENT Input Bias Current Input Bias Current Drift Input Offset Current | I B TCI B I OS | G = 10 G = 1 V S = ± 4.8 V to ± 18 V -40 ° C ≤ T A ≤ +85 ° C G = 1000, 100 G = 10 G = 1 T A = 25 ° C -40 ° C ≤ T A ≤ +85 ° C T A = 25 ° C | 110 95 75 |  | 110 90 120 110 90 10 5 | 4 2 | 100 80 110 95 75 250 15 | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C | nA pA/ ° C nA pA/ ° C |
| Input Offset Current Drift INPUT Input Resistance Input Voltage Range | TCI OS R IN | -40 ° C ≤ T A ≤ +85 ° C ≤ |  | 2 150 1.2 9 |  |  |  |  | 10 |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Common-Mode Rejection GAIN | IVR CMR | Differential, G 1000 Common Mode, G = 1000 T A = 25 ° C 1 V CM = ± 11 V G = 1000, 100 G = 10 G = 1 V CM = ± 11 V -40 ° C ≤ T A ≤ +85 ° C G = 100, 1000 G = 10 G = 1 | ± 11 115 100 80 110 95 75 | 10 16.5 120 115 95 120 | 110 90 0.50 0.30 0.25 0.02 10k | ± 11 110 95 75 105 90 70 | 10 16.5 115 110 90 115 105 85 | Ω G Ω V dB dB dB dB dB dB | 0.70 | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB | Ω G Ω V dB dB dB dB dB dB |
| Gain Equation Accuracy Gain Range Nonlinearity Temperature Coefficient OUTPUT RATING | G = 50 k Ω +1 R G G G TC | G = 1000 G = 100 G = 10 G = 1 G = 1 to 1000 1 ≤ G ≤ 1000 2, 3 | 1 | 0.006 20 | 50 | 1 | 0.006 20 | % % % % V/V % ppm/ ° C | 0.50 0.40 0.05 10k 50 | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C | % % % % V/V % ppm/ ° C |
| Output Voltage Swing Positive Current Limit Negative Current Limit NOISE | V OUT e n | T A = 25 ° C, R L = 1 k Ω R L = 1 k Ω , -40 ° C ≤ T A ≤ +85 ° C Output-to-Ground Short Output-to-Ground Short | ± 12 ± 11 | ± 22 32 9 10 | 13 | ± 12 ± 11 | ± 13 ± 12 22 32 | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA | V V mA mA |
| Voltage Density, RTI Noise Current Density, RTI Input Noise Voltage | i n e n p-p | O G = 1000 G = 100 G = 10 G = 1 f O = 1 kHz, G = 1000 0.1 Hz to 10 Hz G = 1000 G = 100 G = 10 |  | 1200 300 200 6 10 |  | 9 | 10 18 0.4 | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p | nV/ Hz nV/ √ Hz nV/ √ Hz nV/ √ Hz pA/ √ Hz µ V p-p µ V p-p µ V p-p |
| DYNAMIC RESPONSE Small-Signal Bandwidth (-3 dB) G = 100, 1000 Slew Rate Settling Time | BW SR t S | G = 1 G = 10 G = 10, R L = 1 k Ω To 0.01% ± 10 V Step G = 1 to 1000 | 4 | 25 ± |  |  | 1200 300 200 6 10 | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s | kHz kHz kHz V/ µ s µ s |
| INPUT Input Resistance Voltage Range | R IN |  |  |  |  |  | 25 ± | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V |
|  |  |  |  | 11 |  |  | 11 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| INPUT Input Resistance Voltage Range | R IN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Gain to Output |  |  |  | 50 ± 11 |  | 50 ± 1 |  | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V | k Ω V |
|  |  |  |  | 1 |  |  | 11 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | ± 12 |  |  | 1.2 | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ | √ |
|  |  |  |  | 18 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | f = 1 kHz |  | 120 0.4 0.4 0.5 1.2 |  | 0.4 0.5 | 120 | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V | V/V |
|  |  |  |  |  |  | 4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| SENSE |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| REFERENCE |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

|  | Symbol |  | AMP02E | AMP02E | AMP02E | AMP02F | AMP02F | Max | Unit |
| - | - | - | - | - | - | - | - | - | - |
| Parameter |  | Conditions | Min | Typ | Max | Min | Typ |  |  |
| POWER SUPPLY Supply Voltage Range Supply Current | V S I SY | T A = 25 ° C -40 ° C ≤ T A ≤ +85 ° | ± 4.5 | 5 | ± 18 6 | ± 4.5 | 5 | ± 18 | V |
|  |  | C |  |  |  |  |  | 6 | mA |
|  |  |  |  | 5 | 6 |  | 5 | 6 | mA |

## NOTES

1 Input voltage range guaranteed by common-mode rejection test.

2 Guaranteed by design.

3 Gain tempco does not include the effects of external component drift.

Specifications subject to change without notice.

## ABSOLUTE MAXIMUM RATINGS 1, 2

| Supply Voltage | ± 18 V |
| - | - |
| Common-Mode Input Voltage | [(V-) - 60 V] to [(V+) + 60 V] |
| Differential Input Voltage | [(V-) - 60 V] to [(V+) + 60 V] |
| Output Short-Circuit Duration | Continuous |
| Operating Temperature Range | -40 ° C to +85 ° C |
| Storage Temperature Range | -65 ° C to +150 ° C |
| Function Temperature Range | -65 ° C to +150 ° C |
| Lead Temperature (Soldering, 10 sec) | 300 ° C |

## NOTES

1 Stresses above those listed under Absolute Maximum Ratings may cause permanent damage to the device. This is a stress rating only; functional operation of the device at these or any other conditions above those listed in the operational sections of  this  specifications  is  not  implied.  Exposure  to  absolute  maximum  rating conditions for extended periods may affect device reliability.

2 Absolute maximum ratings apply to both DICE and packaged parts, unless otherwise noted.

3 θ JA is specified for worst case mounting conditions, i.e., θ JA is specified for device in socket for P-DIP package; θ JA is specified for device soldered to printed circuit board for SOIC package.

| Package Type | 𝛉 JA 3 | 𝛉 JC | Unit |
| - | - | - | - |
| 8-Lead Plastic DIP (P) | 96 | 37 | ° C/W |
| 16-Lead SOIC (S) | 92 | 27 | ° C/W |

## ORDERING GUIDE

| Model | V IOS max@ T A = 25 ° C | V OOS max@ T A = 25 ° C | Temperature Range | Package Description |
| - | - | - | - | - |
| AMP02EP AMP02FP AMP02AZ/883C AMP02FS AMP02GBC AMP02FS-REEL | 100 µ V 200 µ V 200 µ V 200 µ V 200 µ V | 4 mV 8 mV 10 mV 8 mV 8 mV | -40 ° C to +85 ° C -40 ° C to +85 ° C -55 ° C to +125 ° C -40 ° C to +85 ° C -40 ° C to +85 ° C | 8-Lead Plastic DIP 8-Lead Plastic DIP 8-Lead CERDIP 16-Lead SOIC Die 16-Lead SOIC |

Figure 2. Simplified Schematic

<!-- image -->

## AMP02

Die Characteristics

<!-- image -->

= 15 V, V = 0 V, T = 25 C, unless otherwise noted.)

## WAFER TEST LIMITS * (@ V S ± CM A °

| Parameter | Symbol | Conditions | AMP02 GBC Limits | Unit |
| - | - | - | - | - |
| Input Offset Voltage | V IOS |  | 200 | µ V max |
| Output Offset Voltage | V OOS |  | 8 | mV max |
| Power Supply Rejection | PSR | V S = ± 4.8 V to ± 18 V G = 1000 G = 100 G = 10 G = 1 | 110 110 95 75 | dB |
| Input Bias Current | I B |  | 20 | nA max |
| Input Offset Current | I OS |  | 10 | nA max |
| Input Voltage Range | IVR | Guaranteed by CMR Tests | ± 11 | V min |
| Common-Mode Rejection | CMR | V CM = ± 11 V G = 1000 G = 100 G = 10 G = 1 | 110 110 95 75 | dB |
| Gain Equation Accuracy |  | G = 50 k Ω R G + 1,G = 1000 | 0.7 | % max |
| Output Voltage Swing | V OUT | R L = 1 k Ω | ± 12 | V min |
| Supply Current | I SY |  | 6 | mA max |

* Electrical tests are performed at wafer probe to the limits shown. Due to variations in assembly methods and normal yield loss, yield after packaging is not guaranteed for standard product dice. Consult factory to negotiate specifications based on dice lot qualifications through sample lot assembly and testing.

## CAUTION

ESD  (electrostatic  discharge)  sensitive  device.  Electrostatic  charges  as  high  as  4000 V  readily accumulate on the human body and test equipment and can discharge without detection. Although the AMP02 features proprietary ESD protection circuitry,  permanent  damage  may  occur  on  devices subjected to high energy electrostatic discharges. Therefore, proper ESD precautions are recommended to avoid performance degradation or loss of functionality.

<!-- image -->

<!-- image -->

TPC 1. Typical Distribution of Input Offset Voltage

TPC 4. Typical Distribution of Output Offset Voltage

<!-- image -->

TPC 7. Input Offset Current vs. Temperature

<!-- image -->

## Typical Performance Characteristics-AMP02

<!-- image -->

TPC 2. Typical Distribution of TCVIOS

<!-- image -->

TPC 5. Typical Distribution of TCVOOS

<!-- image -->

TPC 8. Input Bias Current vs. Temperature

<!-- image -->

TPC 3. Input Offset Voltage Change vs. Supply Voltage

TPC 6. Output Offset Voltage Change vs. Supply Voltage

<!-- image -->

TPC 9. Input Bias Current vs. Supply Voltage

<!-- image -->

## AMP02

<!-- image -->

TPC 10. Closed-Loop Voltage Gain vs. Frequency

<!-- image -->

TPC 13. Positive PSR vs. Frequency

<!-- image -->

TPC 16. Voltage Noise Density vs. Frequency

<!-- image -->

TPC 11. Common-Mode Rejection vs. Frequency

<!-- image -->

TPC 14. Negative PSR vs. Frequency

<!-- image -->

TPC 17. RTI Voltage Noise Density vs. Gain

<!-- image -->

TPC 12. Common-Mode Rejection vs. Voltage Gain

TPC 15. Total Harmonic Distortion vs. Frequency

<!-- image -->

TPC 18. 0.1 Hz to 10 Hz Noise AV = 1000

<!-- image -->

<!-- image -->

TPC 19. Maximum Output Swing vs. Frequency

<!-- image -->

TPC 22. Supply Current vs. Supply Voltage

TPC 20. Maximum Output Voltage vs. Load Resistance

<!-- image -->

TPC 23. Slew Rate vs. Voltage Gain

<!-- image -->

## AMP02

TPC 21. Closed Loop Output Impedance vs. Frequency

<!-- image -->

## AMP02

## APPLICATIONS INFORMATION

## Input and Output Offset Voltages

Instrumentation amplifiers have independent offset voltages associated with the input and output stages. The input offset component is directly multiplied by the amplifier gain, whereas output offset is independent of gain. Therefore at low gain, output-offset errors dominate while at high gain, input-offset errors dominate. Overall offset voltage, VOS , referred to the output ( RTO ) is calculated as follows:

<!-- formula-not-decoded -->

where VIOS and VOOS are the input and output offset voltage specifications and G is the amplifier gain.

The overall offset voltage drift TCVOS , referred to the output, is a combination of input and output drift specifications. Input offset voltage drift is multiplied by the amplifier gain, G , and summed with the output offset drift:

<!-- formula-not-decoded -->

where TCVIOS is the input offset voltage drift, and TCVOOS is the output offset voltage drift. Frequently, the amplifier drift is referred back to the input ( RTI ), which is then equivalent to an input signal change:

<!-- formula-not-decoded -->

For example, the maximum input-referred drift of an AMP02EP set to G = 1000 becomes:

<!-- formula-not-decoded -->

## Input Bias and Offset Currents

Input transistor bias currents are additional error sources that can degrade the input signal. Bias currents flowing through the signal source resistance appear as an additional offset voltage. Equal source resistance on both inputs of an IA will minimize offset changes due to bias current variations with signal voltage and temperature; however, the difference between the two bias currents (the input offset current) produces an error. The magnitude of the error is the offset current times the source resistance.

A current path must always be provided between the differential inputs and analog ground to ensure correct amplifier operation. Floating inputs such as thermocouples should be grounded close to the signal source for best common-mode rejection.

## Gain

The AMP02 only requires a single external resistor to set the voltage gain. The voltage gain, G , is:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The voltage gain can range from 1 to 10,000. A gain set resistor is not required for unity-gain applications. Metal-film or wirewound resistors are recommended for best results.

The total gain accuracy of the AMP02 is determined by the tolerance of the external gain set resistor, RG, combined with the gain equation accuracy of the AMP02. Total gain drift combines the mismatch of the external gain set resistor drift with that of the internal resistors (20 ppm/ ° C typ). Maximum gain drift of the AMP02 independent of the external gain set resistor is 50 ppm/ ° C.

All instrumentation amplifiers require attention to layout so thermocouple effects are minimized. Thermocouples formed between copper and dissimilar metals can easily destroy the TCVOS performance of the AMP02, which is typically 0.5 µ V/ ° C. Resistors themselves can generate thermoelectric EMFs when mounted parallel to a thermal gradient.

The AMP02 uses the triple op amp instrumentation amplifier configuration with the input stage consisting of two transimpedance amplifiers followed by a unity-gain differential amplifier. The input stage and output buffer are laser-trimmed to increase gain accuracy. The AMP02 maintains wide bandwidth at all gains as shown in Figure 3. For voltage gains greater than 10, the bandwidth is over 200 kHz. At unity gain, the bandwidth of the AMP02 exceeds 1 MHz.

Figure 3. The AMP02 Keeps Its Bandwidth at High Gains

<!-- image -->

## Common-Mode Rejection

Ideally, an instrumentation amplifier responds only to the difference between the two input signals and rejects common-mode voltages and noise. In practice, there is a small change in output voltage when both inputs experience the same common-mode voltage change; the ratio of these voltages is called the common-mode gain. Common-mode rejection (CMR) is the logarithm of the ratio of differential-mode gain to common-mode gain, expressed in dB. Laser trimming is used to achieve the high CMR of the AMP02.

Figure 4. Triple Op Amp Topology

<!-- image -->

Figure 4 shows the triple op amp configuration of the AMP02. With all instrumentation amplifiers of this type, it is critical not to exceed the dynamic range of the input amplifiers. The amplified differential input signal and the input common-mode voltage must not force the amplifier's output voltage beyond ± 12 V (VS = ± 15 V) or nonlinear operation will result.

The input stage amplifier's output voltages at V 1 and V 2 equal:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where:

VD = Differential input voltage

<!-- formula-not-decoded -->

VCM = Common-mode input voltage

G = Gain of instrumentation amplifier

If V 1 and V 2 can equal ± 12 V maximum, the common-mode input voltage range is:

<!-- formula-not-decoded -->

## Grounding

The majority of instruments and data acquisition systems have separate grounds for analog and digital signals. Analog ground may also be divided into two or more grounds that will be tied together at one point, usually at the analog power supply ground. In addition, the digital and analog grounds may be joined-normally at the analog ground pin on the A/D converter. Following this basic practice is essential for good circuit performance.

Mixing grounds causes interactions between digital circuits and the analog signals. Since the ground returns have finite resistance and inductance, hundreds of millivolts can be developed between the system ground and the data acquisition components. Using separate ground returns minimizes the current flow in the sensitive analog return path to the system ground point. Consequently, noisy ground currents from logic gates interact with the analog signals.

Inevitably, two or more circuits will be joined together with their grounds at differential potentials. In these situations, the differential input of an instrumentation amplifier, with its high CMR, can accurately transfer analog information from one circuit to another.

## Sense and Reference Terminals

The sense terminal completes the feedback path for the instrumentation amplifier output stage and is internally connected directly to the output. For SOIC devices, connect the sense terminal to the output. The output signal is specified with respect to the reference terminal, which is normally connected to analog ground. The reference may also be used for offset correction level shifting. A reference source resistance will reduce the common-mode rejection by the ratio of 25 k Ω /RREF. If the reference source resistance is 1 Ω , the CMR will be reduced 88 dB (25 k Ω /1 Ω = 88 dB).

## AMP02

## Overvoltage Protection

Instrumentation amplifiers invariably sit at the front end of instrumentation systems where there is a high probability of exposure to overloads. Voltage transients, failure of a transducer, or removal of the amplifier power supply while the signal source is connected may destroy or degrade the performance of an unprotected device. A common technique is to place limiting resistors in series with each input, but this adds noise. The AMP02 includes internal protection circuitry that limits the input current to ± 4 mA for a 60 V differential overload (see Figure 5) with power off, ± 2.5 mA with power on.

Figure 5. AMP02's Input Protection Circuitry Limits Input Current During Overvoltage Conditions

<!-- image -->

## Power Supply Considerations

Achieving the rated performance of precision amplifiers in a practical circuit requires careful attention to external influences. For example, supply noise and changes in the nominal voltage directly affect the input offset voltage. A PSR of 80 dB means that a change of 100 mV on the supply (not an uncommon value) will produce a 10 µ V input offset change. Consequently, care should be taken in choosing a power unit that has a low output noise level, good line and load regulation, and good temperature stability. In addition, each power supply should be properly bypassed.

## OUTLINE DIMENSIONS

## 8-Lead Plastic Dual-in-Line Package [PDIP] (N-8)

## 8-Lead Ceramic DIP - Glass Hermetic Seal [CERDIP] (Q-8)

Dimensions shown in inches and (millimeters)

<!-- image -->

0.014 (0.36)

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETER DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN COMPLIANT TO JEDEC STANDARDS MO-095AA

## 16-Lead Standard Small Outline Package [SOIC] Wide Body (R-16)

Dimensions shown in millimeters and (inches)

<!-- image -->

CONTROLLING DIMENSIONS ARE IN MILLIMETERS; INCH DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF MILLIMETER EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN COMPLIANT TO JEDEC STANDARDS MS-013AA

Dimensions shown in inches and (millimeters)

<!-- image -->

CONTROLLING DIMENSIONS ARE IN INCHES; MILLIMETERS DIMENSIONS (IN PARENTHESES) ARE ROUNDED-OFF INCH EQUIVALENTS FOR REFERENCE ONLY AND ARE NOT APPROPRIATE FOR USE IN DESIGN

## AMP02

## Revision History

| Location | Page |
| - | - |
| 1/03-Data Sheet changed from REV. D to REV. E. |  |
| Edits to Figure 2 .............................................................................................................................................................................3 |  |
| Edits to Die Characteristics .............................................................................................................................................................4 |  |
| Updated OUTLINE DIMENSIONS.............................................................................................................................................11 |  |