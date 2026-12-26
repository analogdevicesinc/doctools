<!-- lastmod 2016-04-21 -->
<!-- image -->

Data Sheet

## FEATURES

Fully specified rail to rail at VCC = 2.5 V to 5.5 V Input common-mode voltage from -0.2 V to VCC + 0.2 V Low glitch CMOS-/TTL-compatible output stage Complementary outputs 3.5 ns propagation delay 12 mW at 3.3 V Shutdown pin Single-pin control for programmable hysteresis and latch Power supply rejection &gt; 50 dB -40°C to +125°C operation

## APPLICATIONS

High speed instrumentation Clock and data signal restoration Logic level shifting or translation Pulse spectroscopy High speed line receivers Threshold detection Peak and zero-crossing detectors High speed trigger circuitry Pulse-width modulators Current-/voltage-controlled oscillators Automatic test equipment (ATE)

## GENERAL DESCRIPTION

The ADCMP603 is a very fast comparator fabricated on XFCB2, an Analog Devices, Inc., proprietary process. This comparator is exceptionally versatile and easy to use. Features include an input range from VEE - 0.5 V to VCC + 0.2 V , low noise complementary TTL-/CMOS-compatible output drivers, latch inputs with adjustable hysteresis and a shutdown input.

The device offers 3.5 ns propagation delay with 10 mV overdrive on 4 mA typical supply current.

A flexible power supply scheme allows the device to operate with a single +2.5 V positive supply and a -0.5 V to +2.8 V input signal range up to a +5.5 V positive supply with a -0.5 V to +5.8 V input signal range. Split input/output supplies with no sequencing restrictions support a wide input signal range while still allowing independent output swing control and power savings.

## Rail-to-Rail, Very Fast, 2.5 V to 5.5 V,

## Single-Supply TTL/CMOS Comparator

[ADCMP603](http://www.analog.com/adcmp603?doc=adcmp603.pdf)

## FUNCTIONAL BLOCK DIAGRAM

<!-- image -->

The device passes 4.5 kV HBM ESD testing and the absolute maximum ratings include current limits for all pins.

The complementary TTL-/CMOS-compatible output stage is designed to drive up to 5 pF with full timing specs and to degrade in a graceful and linear fashion as additional capacitance is added. The comparator input stage offers robust protection against large input overdrive, and the outputs do not phase reverse when the valid input signal range is exceeded. Latch and programmable hysteresis features are also provided with a unique single-pin control option.

The ADCMP603 is available in a 12-lead LFCSP.

## ADCMP603

## TABLE OF CONTENTS

| Features .............................................................................................. 1 |
| - |
| Applications....................................................................................... 1 |
| Functional Block Diagram .............................................................. 1 |
| General Description......................................................................... 1 |
| Revision History ............................................................................... 2 |
| Specifications..................................................................................... 3 |
| Electrical Characteristics............................................................. 3 |
| Timing Information ......................................................................... 5 |
| Absolute Maximum Ratings............................................................ 6 |
| Thermal Resistance ...................................................................... 6 |
| ESD Caution.................................................................................. 6 |
| Pin Configuration and Function Descriptions............................. 7 |
| Typical Performance Characteristics ............................................. 8 |
| REVISION HISTORY |
| Changes to Figure 3 and Table 5..................................................... 7 |
| Updated Outline Dimensions....................................................... 14 |
| Changes to Ordering Guide.......................................................... 14 |

## 10/06-Revision 0: Initial Version

| Application Information................................................................ | 10 |
| - | - |
| Power/Ground Layout and Bypassing..................................... | 10 |
| TTL-/CMOS-Compatible Output Stage ................................. | 10 |
| Using/Disabling the Latch Feature........................................... | 10 |
| Optimizing Performance........................................................... | 11 |
| Comparator Propagation Delay Dispersion ........................... | 11 |
| Comparator Hysteresis .............................................................. | 11 |
| Crossover Bias Point .................................................................. | 12 |
| Minimum Input Slew Rate Requirement................................ | 12 |
| Typical Application Circuits ......................................................... | 13 |
| Outline Dimensions....................................................................... | 14 |
| Ordering Guide .......................................................................... | 14 |

## SPECIFICATIONS ELECTRICAL CHARACTERISTICS

VCCI = VCCO = 2.5 V , TA = 25°C, unless otherwise noted.

Table 1.

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| DC INPUT CHARACTERISTICS |  |  |  |  |  |  |
| Voltage Range | V P ,V N | V CC = 2.5V to 5.5V | -0.5 |  | V CC + 0.2 | V |
| Common-Mode Range |  | V CC = 2.5V to 5.5V | -0.2 |  | V CC + 0.2 | V |
| Differential Voltage |  | V CC = 2.5V to 5.5V |  | V CC + 0.8 |  | V |
| Offset Voltage | V OS |  | -5.0 | ±2 | +5.0 | mV |
| Bias Current | I P , I N |  | -5.0 | ±2 | +5.0 | µA |
| Offset Current |  |  | -2.0 |  | 2.0 | µA |
| Capacitance | C P , C N |  |  | 1.0 |  | pF |
| Resistance, Differential Mode |  | -0.5V toV CC + 0.2V | 200 | 700 |  | kΩ |
| Resistance,CommonMode |  | -0.2V toV CC + 0.2V | 100 | 350 |  | kΩ |
| Active Gain | A V |  |  | 85 |  | dB |
| Common-Mode Rejection Ratio | CMRR | V CCI = 2.5 V,V CCO = 2.5 V, V CM = -0.2V to +2.7V | 50 |  |  | dB |
|  |  | V CCI = 5.5 V,V CCO = 5.5 V, V CM = -0.2V to +5.7V | 50 |  |  | dB |
| Hysteresis |  | R HYS =∞ |  | 0.1 |  | mV |
| LATCH ENABLE PIN CHARACTERISTICS |  |  |  |  |  |  |
| V IH |  | Hysteresis is shut off | 2.0 |  | V CC | V |
| V IL |  | Latch mode guaranteed | -0.2 | +0.4 | +0.8 | V |
| I IH |  | V IH =V CC | -6 |  | +6 | µA |
| I OL |  | V IL = 0.4V |  |  | -0.1 | mA |
| HYSTERESIS MODEANDTIMING |  |  |  |  |  |  |
| Hysteresis Mode Bias Voltage |  | Current sink -1 μA | 1.145 | 1.25 | 1.35 | V |
| Resistor Value |  | Hysteresis = 120mV | 65 | 80 | 95 | kΩ |
| Hysteresis Current |  | Hysteresis = 120mV | -18 | -14 | -10 | µA |
| Latch Setup Time | t S | V OD =50mV |  | -2.0 |  | ns |
| Latch Hold Time | t H | V OD =50mV |  | 2.0 |  | ns |
| Latch-to-Output Delay | t PLOH , t PLOL | V OD =50mV |  | 30 |  | ns |
| Latch Minimum Pulse Width | t PL | V OD =50mV |  | 23 |  | ns |
| SHUTDOWN PIN CHARACTERISTICS |  |  |  |  |  |  |
| V IH |  | Comparator is operating | 2.0 |  | V CCO | V |
| V IL |  | Shutdown guaranteed | -0.2 | +0.4 | +0.6 | V |
| I IH |  | V IH =V CC | -6 |  | +6 | µA |
| I OL |  | V IL = 0V |  | -80 |  | µA |
| Sleep Time | t SD | I OUT < 0.5mA |  | 20 |  | ns |
| Wake-UpTime | t H | V OD = 100 mV, output valid |  | 50 |  | ns |
| DC OUTPUT CHARACTERISTICS |  | V CCO = 2.5V to 5.5V |  |  |  |  |
| Output Voltage High Level | V OH | I OH =8mAV CCO = 2.5V | V CC - 0.4 |  |  | V |
| Output Voltage High Level -40°C | V OH | I OH =6mAV CCO = 2.5V | V CC - 0.4 |  |  | V |
| Output Voltage Low Level | V OL | I OL = 8 mA,V CCO = 2.5V |  |  | 0.4 | V |
| Output Voltage Low Level -40°C | V OL | I OL = 6 mA,V CCO = 2.5V |  |  | 0.4 | V |

## ADCMP603

## Data Sheet

| Parameter | Symbol | Test Conditions/Comments | Min | Typ | Max | Unit |
| - | - | - | - | - | - | - |
| AC PERFORMANCE 1 |  |  |  |  |  |  |
| Rise Time /Fall time | t R /t F | 10% to 90%,V CCO = 2.5V |  | 2.2 |  | ns |
|  |  | 10% to 90%,V CCO = 5.5V |  | 4.5 |  | ns |
| Propagation Delay | t PD | V OD = 50 mV,V CCO = 2.5V |  | 3.5 |  | ns |
|  |  | V OD = 50 mV,V CCO = 5.5V |  | 4.8 |  | ns |
|  |  | V OD = 10 mV,V CCO = 2.5V |  | 5 |  | ns |
| Propagation Delay Skew-Rising to Falling Transition | t PINSKEW | V CCO = 2.5V to 5.5V V OD =50mV |  | 500 |  | ps |
| Propagation Delay Skew-Qto QB | t DIFFSKEW | V CCO =2.5V to 5.5V V OD =50mV |  | 300 |  | ps |
| Overdrive Dispersion |  | 10mV<V OD < 125mV |  | 1.5 |  | ns |
| Common-Mode Dispersion |  | -2V<V CM <V CCI + 2V V OD =50mV |  | 200 |  | ps |
| Minimum Pulse Width | PW MIN | V CCI =V CCO = 2.5V PW OUT = 90% ofPW IN |  | 3.3 |  | ns |
|  |  | V CCI =V CCO = 5.5V PW OUT = 90% ofPW IN |  | 5.5 |  | ns |
| POWER SUPPLY |  |  |  |  |  |  |
| Input Supply Voltage Range | V CCI |  | 2.5 |  | 5.5 | V |
| Output Supply Voltage Range | V CCO |  | 2.5 |  | 5.5 | V |
| Positive Supply Differential | V CCI -V CCO | Operating | -3.0 |  | +3.0 | V |
| Positive Supply Differential | V CCI -V CCO | Nonoperating | -5.5 |  | +5.5 | V |
| Input Section Supply Current | I VCCI | V CCI = 2.5V to 5.5V |  | 1.1 | 1.8 | mA |
| Output Section Supply Current | I VCCO | V CCI = 2.5V to 5.5V |  | 2.3 | 3.5 | mA |
| Power Dissipation | P D | V CC = 2.5V |  | 9 | 11 | mW |
|  | P D | V CC = 5.5V |  | 21 | 30 | mW |
| Power Supply Rejection Ratio | PSRR | V CCI = 2.5V to 5.5V | -50 |  |  | dB |
| Shutdown Mode Supply Current |  | V CC =2.5V |  | 290 | 430 | µA |

1 VIN = 100 mV square input at 50 MHz, VCM = 0 V, CL = 5 pF, VCCI = VCCO = 2.5 V, unless otherwise noted.

## TIMING INFORMATION

Figure 2 illustrates the ADCMP603 latch timing relationships. Table 2 provides definitions of the terms shown in Figure 2.

Figure 2. System Timing Diagram

<!-- image -->

Table 2. Timing Descriptions

| Symbol | Timing | Description |
| - | - | - |
| t PDH | Input to output high delay | Propagation delay measured from the time the input signal crosses the reference (± the input offset voltage) to the 50% point of an output low-to-high transition. |
| t PDL | Input to output low delay | Propagation delay measured from the time the input signal crosses the reference (± the input offset voltage) to the 50% point of an output high-to-low transition. |
| t PLOH | Latch enable to output high delay | Propagation delay measured from the 50% point of the latch enable signal low-to-high transition to the 50% point of an output low-to-high transition. |
| t PLOL | Latch enable to output low delay | Propagation delay measured from the 50% point of the latch enable signal low-to-high transition to the 50% point of an output high-to-low transition. |
| t H | Minimum hold time | Minimum time after the negative transition of the latch enable signal that the input signal must remain unchanged to be acquired and held at the outputs. |
| t PL | Minimum latch enable pulse width | Minimum time that the latch enable signal must be high to acquire an input signal change. |
| t S | Minimum setup time | Minimum time before the negative transition of the latch enable signal occurs that an input signal change must be present to be acquired and held at the outputs. |
| t R | Output rise time | Amount of time required to transition from a low to a high output as measured at the 20% and 80% points. |
| t F | Output fall time | Amount of time required to transition from a high to a low output as measured at the 20% and 80% points. |
| V OD | Voltage overdrive | Difference between the input voltagesV A andV B . |

## ABSOLUTE MAXIMUM RATINGS

## Table 3.

| Parameter | Rating |
| - | - |
| Supply Voltages |  |
| Input SupplyVoltage Range (V CCI to GND) | -0.5V to +6.0V |
| Output Supply Voltage Range (V CCO to GND) | -0.5V to +6.0V |
| Positive Supply Differential Range (V CCI -V CCO ) | -6.0V to +6.0V |
| Input Voltages |  |
| Input Voltage Range Differential Input Voltage Maximum Input/Output Current | -0.5V toV CCI + 0.5V ±(V CCI + 0.5 V) ±50mA |
| Shutdown Control Pin |  |
| Applied Voltage Range (HYS to GND) Maximum Input/Output Current | -0.5V toV CCO + 0.5V ±50mA |
| Latch/Hysteresis Control Pin Applied Voltage Range (HYS to GND) Maximum Input/Output Current | -0.5V toV CCO + 0.5V ±50mA |
| Output Current | ±50mA |
| Temperature |  |
| Operating Ambient Temperature Range | -40°C to +125°C |
| Operating Junction Temperature | 150°C |
| Storage Temperature Range | -65°C to +150°C |

Stresses at or above those listed under Absolute Maximum Ratings may cause permanent damage to the product. This is a stress rating only; functional operation of the product at these or any other conditions above those indicated in the operational section of this specification is not implied. Operation beyond the maximum operating conditions for extended periods may affect product reliability.

## THERMAL RESISTANCE

θJA is specified for the worst-case conditions, that is, a device soldered in a circuit board for surface-mount packages.

## Table 4. Thermal Resistance

| PackageType | θ JA 1 | Unit |
| - | - | - |
| ADCMP603 LFCSP 12-lead | 62 | °C/W |

1 Measurement in still air.

## ESD CAUTION

<!-- image -->

## PIN CONFIGURATION AND FUNCTION DESCRIPTIONS

<!-- image -->

## NOTES

1. THE EXPOSED PAD IS ELECTRICALLY CONNECTED TO V EE . IT CAN BE LEFT FLOATING BECAUSE PIN 3, PIN 5, PIN 9, AND PIN 11 PROVIDE ADEQUATE ELECTRICAL CONNECTION. IT CAN ALSO BE SOLDERED TO THE APPLICATION BOARD FOR IMPROVED THERMAL AND/OR MECHANICAL STABILITY.

Figure 3. ADCMP603 Pin Configuration

Table 5. Pin Function Descriptions

| Pin No. | Mnemonic | Description |
| - | - | - |
| 1 | V CCO | Output Section Supply. |
| 2 | V CCI | Input Section Supply. |
| 3, 5, 9, 11 | V EE | Negative Supply Voltage. |
| 4 | V P | Noninverting Analog Input. |
| 6 | V N | Inverting Analog Input. |
| 7 | S DN | Shutdown. Drive this pin low to shut down the device. |
| 8 | LE/HYS | Latch/Hysteresis Control. Bias with resistor or current for hysteresis adjustment; drive low to latch. |
| 10 | Q | Inverting Output. Qis at logic low if the analog voltage at the noninverting input,V P , is greater than the analog voltage at the inverting input,V N , if the comparator is in compare mode. See the LE/HYS pin description (Pin 8) for more information. |
| 12 | Q | Noninverting Output. Qis at logic high if the analog voltage at the noninverting input,V P , is greater than the analog voltage at the inverting input,V N , if the comparator is in compare mode. See the LE pin description (Pin 8) for more information. |
| 0 | EPAD | The exposed pad is electrically connected toV EE . It can be left floating because Pin 3, Pin 5, Pin 9, and Pin 11 provide adequate electrical connection. It can also be soldered to the application board for improved thermal and/or mechanical stability. |

05915-002

## TYPICAL PERFORMANCE CHARACTERISTICS

VCCI = VCCO = 2.5 V , TA = 25°C, unless otherwise noted.

<!-- image -->

<!-- image -->

Figure 5. SDN Pin I/V Curve

<!-- image -->

Figure 6. Input Bias Current vs. Input Common Mode

<!-- image -->

Figure 7. VOL vs. Load Current

Figure 8. Hysteresis vs. RHYS

<!-- image -->

Figure 9. Hysteresis vs. Hysteresis Pin Current

<!-- image -->

<!-- image -->

Figure 10. Propagation Delay vs. Input Overdrive

Figure 11. Propagation Delay vs. Input Common Mode

<!-- image -->

Figure 12. 50 MHz Output Voltage Waveform at VCCO = 2.5 V

<!-- image -->

05915-025

Figure 13. 50 MHz Output Voltage Waveform at VCCO = 5.5 V

<!-- image -->

## APPLICATIONS INFORMATION

## POWER/GROUND LAYOUT AND BYPASSING

The ADCMP603 comparator is a very high speed device. Despite the low noise output stage, it is essential to use proper high speed design techniques to achieve the specified performance. Because comparators are uncompensated amplifiers, feedback in any phase relationship is likely to cause oscillations or undesired hysteresis. Of critical importance is the use of low impedance supply planes, particularly the output supply plane (VCCO) and the ground plane (GND). Individual supply planes are recommended as part of a multilayer board. Providing the lowest inductance return path for switching currents ensures the best possible performance in the target application.

It is also important to adequately bypass the input and output supplies. Multiple high quality 0.01 µF bypass capacitors should be placed as close as possible to each of the VCCI and VCCO supply pins and should be connected to the GND plane with redundant vias. At least one of these should be placed to provide a physically short return path for output currents flowing back from ground to the VCCO pin. High frequency bypass capacitors should be carefully selected for minimum inductance and ESR. Parasitic layout inductance should also be strictly controlled to maximize the effectiveness of the bypass at high frequencies.

If the input and output supplies have been connected separately such that VCCI ≠ VCCO, care should be taken to bypass each of these supplies separately to the GND plane. A bypass between them is futile and defeats the purpose of having separate pins. It is recommended that the GND plane separate the VCCI and VCCO planes when the circuit board layout is designed to minimize coupling between the two supplies and to take advantage of the additional bypass capacitance from each respective supply to the ground plane. This enhances the performance when split input/output supplies are used. If the input and output supplies are connected together for single-supply operation such that VCCI = VCCO, coupling between the two supplies is unavoidable; however, careful board placement can help keep output return currents away from the inputs.

## TTL-/CMOS-COMPATIBLE OUTPUT STAGE

Specified propagation delay performance can be achieved only by keeping the capacitive load at or below the specified minimums. The low skew complementary outputs of the ADCMP603 are designed to directly drive one Schottky TTL or three low power Schottky TTL loads or the equivalent. For large fan outputs, buses, or transmission lines, use an appropriate buffer to maintain the excellent speed and stability of the comparator.

With the rated 5 pF load capacitance applied, more than half of the total device propagation delay is output stage slew time, even at 2.5 V VCC. Because of this, the total prop delay decreases as VCCO decreases, and instability in the power supply may appear as excess delay dispersion.

This delay is measured to the 50% point for the supply in use; therefore, the fastest times are observed with the VCC supply at 2.5 V , and larger values are observed when driving loads that switch at other levels.

When duty cycle accuracy is critical, the logic being driven should switch at 50% of VCC and load capacitance should be minimized. When in doubt, it is best to power VCCO or the entire device from the logic supply and rely on the input PSRR and CMRR to reject noise.

Overdrive and input slew rate dispersions are not significantly affected by output loading and VCC variations.

The TTL-/CMOS-compatible output stage is shown in the simplified schematic diagram (Figure 14). Because of its inherent symmetry and generally good behavior, this output stage is readily adaptable for driving various filters and other unusual loads.

Figure 14. Simplified Schematic Diagram of TTL-/CMOS-Compatible Output Stage

<!-- image -->

## USING/DISABLING THE LATCH FEATURE

The latch input is designed for maximum versatility. It can safely be left floating for fixed hysteresis or be tied to VCC to remove the hysteresis, or it can be driven low by any standard TTL/CMOS device as a high speed latch.

In addition, the pin can be operated as a hysteresis control pin with a bias voltage of 1.25 V nominal and an input resistance of approximately 7000 Ω, allowing the comparator hysteresis to be easily controlled by either a resistor or an inexpensive CMOS DAC.

Hysteresis control and latch mode can be used together if an open drain, an open collector, or a three-state driver is connected parallel to the hysteresis control resistor or current source.

Due to the programmable hysteresis feature, the logic threshold of the latch pin is approximately 1.1 V regardless of VCC.

## OPTIMIZING PERFORMANCE

As with any high speed comparator, proper design and layout techniques are essential for obtaining the specified performance. Stray capacitance, inductance, inductive power and ground impedances, or other layout issues can severely limit performance and often cause oscillation. Large discontinuities along input and output transmission lines can also limit the specified pulsewidth dispersion performance. The source impedance should be minimized as much as is practicable. High source impedance, in combination with the parasitic input capacitance of the comparator, causes an undesirable degradation in bandwidth at the input, thus degrading the overall response. Thermal noise from large resistances can easily cause extra jitter with slowly slewing input signals; higher impedances encourage undesired coupling.

## COMPARATOR PROPAGATION DELAY DISPERSION

The ADCMP603 comparator is designed to reduce propagation delay dispersion over a wide input overdrive range of 5 mV to VCCI - 1 V . Propagation delay dispersion is the variation in propagation delay that results from a change in the degree of overdrive or slew rate (that is, how far or how fast the input signal exceeds the switching threshold).

Propagation delay dispersion is a specification that becomes important in high speed, time-critical applications, such as data communication, automatic test and measurement, and instrumentation. It is also important in event-driven applications, such as pulse spectroscopy, nuclear instrumentation, and medical imaging. Dispersion is defined as the variation in propagation delay as the input overdrive conditions are changed (Figure 15 and Figure 16).

ADCMP603 dispersion is typically &lt; 2 ns as the overdrive varies from 10 mV to 125 mV. This specification applies to both positive and negative signals because the device has very closely matched delays for both positive-going and negative-going inputs.

05915-013

Figure 15. Propagation Delay-Overdrive Dispersion

<!-- image -->

<!-- image -->

## COMPARATOR HYSTERESIS

The addition of hysteresis to a comparator is often desirable in a noisy environment, or when the differential input amplitudes are relatively small or slow moving. Figure 17 shows the transfer function for a comparator with hysteresis. As the input voltage approaches the threshold (0.0 V , in this example) from below the threshold region in a positive direction, the comparator switches from low to high when the input crosses +VH/2, and the new switching threshold becomes -VH/2. The comparator remains in the high state until the new threshold, -VH/2, is crossed from below the threshold region in a negative direction. In this manner, noise or feedback output signals centered on 0.0 V input cannot cause the comparator to switch states unless it exceeds the region bounded by ±VH/2.

Figure 17. Comparator Hysteresis Transfer Function

<!-- image -->

The customary technique for introducing hysteresis into a comparator uses positive feedback from the output back to the input. One limitation of this approach is that the amount of hysteresis varies with the output logic levels, resulting in hysteresis that is not symmetric about the threshold. The external feedback network can also introduce significant parasitics that reduce high speed performance and induce oscillation in some cases.

## ADCMP603

The ADCMP603 comparator offers a programmable hysteresis feature that can significantly improve accuracy and stability. Connecting an external pull-down resistor or a current source from the LE/HYS pin to GND varies the amount of hysteresis in a predictable, stable manner. Leaving the LE/HYS pin disconnected or driving it high removes the hysteresis. The maximum hysteresis that can be applied using this pin is approximately 160 mV . Figure 18 illustrates the amount of hysteresis applied as a function of the external resistor value, and Figure 9 illustrates hysteresis as a function of the current.

The hysteresis control pin appears as a 1.25 V bias voltage seen through a series resistance of 7 kΩ ± 20% throughout the hysteresis control range. The advantages of applying hysteresis in this manner are improved accuracy, improved stability, reduced component count, and maximum versatility. An external bypass capacitor is not recommended on the HYS pin because it impairs the latch function and often degrades the jitter performance of the device. As described in the Using/Disabling the Latch Feature section, hysteresis control need not compromise the latch function.

## CROSSOVER BIAS POINT

In both op amps and comparators, rail-to-rail inputs of this type have a dual front-end design. Certain devices are active near the VCC rail and others are active near the VEE rail. At some predetermined point in the common-mode range, a crossover occurs. At this point, typically VCC/2, the direction of the bias current reverses and the measured offset voltages and currents change.

The ADCMP603 slightly elaborates on this scheme. Crossover points can be found at approximately 0.8 V and 1.6 V .

Figure 18. Hysteresis vs. RHYS Control Resistor

<!-- image -->

## MINIMUM INPUT SLEW RATE REQUIREMENT

With the rated load capacitance and normal good printed circuit board design practice, as discussed in the Optimizing Performance section, these comparators should be stable at any input slew rate with no hysteresis. Broadband noise from the input stage is observed in place of the violent chattering seen with most other high speed comparators. With additional capacitive loading or poor bypassing, more persistent oscillations are seen. This oscillation is due to the high gain bandwidth of the comparator in combination with feedback parasitics in the package and printed circuit board. In many applications, chattering is not harmful since the first cycle of the oscillation occurs close to VOS.

## TYPICAL APPLICATION CIRCUITS

<!-- image -->

Figure 19. Self-Biased, 50% Slicer

<!-- image -->

<!-- image -->

Figure 21. Voltage-Controlled Oscillator

<!-- image -->

Figure 22. Duty Cycle to Differential Voltage Converter

<!-- image -->

05915-022

Figure 23. Hysteresis Adjustment with Latch

05915-021

Figure 24. Oscillator and Pulse-Width Modulator

<!-- image -->

## OUTLINE DIMENSIONS

<!-- image -->

<!-- image -->

TOP VIEW

<!-- image -->

FOR PROPER CONNECTION OF THE EXPOSED PAD, REFER TO THE PIN CONFIGURATION AND FUNCTION DESCRIPTIONS SECTION OF THIS DATA SHEET.

0.20 REF

## COMPLIANT TOJEDEC STANDARDS MO-220-WEED.

Figure 25. 12-Lead Lead Frame Chip Scale Package [LFCSP] 3 mm × 3 mm Body and 0.75 mm Package Height (CP-12-5)

Dimensions shown in millimeters

## ORDERING GUIDE

| Model 1 | Temperature Range | Package Description | Package Option | Branding |
| - | - | - | - | - |
| ADCMP603BCPZ-WP | -40°C to +125°C | 12-Lead Lead Frame Chip Scale Package [LFCSP] | CP-12-5 | G0D |
| ADCMP603BCPZ-R2 | -40°C to +125°C | 12-Lead Lead Frame Chip Scale Package [LFCSP] | CP-12-5 | G0D |
| ADCMP603BCPZ-R7 | -40°C to +125°C | 12-Lead Lead Frame Chip Scale Package [LFCSP] | CP-12-5 | G0D |

111808-A

## Data Sheet

## NOTES

ADCMP603

NOTES

<!-- image -->

Data Sheet