<!-- lastmod 2016-04-21 -->
<!-- image -->

FEATURES 2 A Load Current 45 m 𝛀 On Resistance User-Settable Current Limit 12 𝛍 A Typical Quiescent Current 10 nA Typical Shutdown Current 40 nA Typical Switch Off Leakage Short-Circuit Protection Thermal Shutdown FAULT Output

Small, 16-Lead QSOP Package

## APPLICATIONS

Desktop Computers Palmtop Computers Notebook Computers Hand-Held Instruments

Universal Serial Bus (USB)

<!-- image -->

## GENERAL DESCRIPTION

The ADM869L is a logic controlled P-channel switch with low on resistance, capable of sourcing up to 2 A from supply voltages between 2.7 V and 5.5 V. A user-settable current limit allows the trip current to be set between 400 mA and 2 A with an accuracy of ± 21%. This allows the system power supply to be protected against short circuits and surge currents in peripheral loads powered via the ADM869L. Over-current and overtemperature conditions are signalled by a FAULT output.

FUNCTIONAL BLOCK DIAGRAM The ADM869L also offers low quiescent current of typically 12 µ A and shutdown current of typically 10 nA. OBSOLETE

## 2 A, High-Side P-Channel Switch with Current Limit and Thermal Shutdown

## ADM869L

## ADM869L-SPECIFICATIONS (V CC = 3.0 V, T A = -40 ° C to +85 ° C 1 , unless otherwise noted.)

| Parameter | Min | Typ | Max | Unit | Test Conditions/Comments |
| - | - | - | - | - | - |
| Operating Voltage Range | 2.7 |  | 5.5 | V |  |
| Quiescent Current |  | 12 | 20 | µ A | V IN = 5 V, ON = GND, I OUT = 0 A, 0 ° C to 85 ° C |
|  |  | 12 | 25 | µ A | V IN = 5 V, ON = GND, I OUT = 0 A, -40 ° C to +85 ° C |
| Shutdown Supply Current |  | 0.01 | 2 | µ A | ON = V IN = V OUT = 5.5 V |
| Off-Switch Current |  | 0.04 | 2 | µ A | ON = V IN = V CC , V OUT = 0 V |
| Undervoltage Lockout | 2.0 | 2.3 | 2.6 | V | Rising Edge, 1% Hysteresis |
| On Resistance |  | 38 | 70 | m Ω | V IN = 4.75 V |
|  |  | 45 | 90 | m Ω | V IN = 3.0 V |
| Nominal Current-Limit Setting Range | 0.4 |  | 2.4 | A | R SET = 1% Tolerance 2 |
| Current-Limit Amplifier Threshold | 1.178 | 1.240 | 1.302 | V | V SET Required to Turn Off Switch 3 |
| I OUT /I SET Current Ratio | 810 | 955 | 1100 | A/A | I OUT = 1 A, V OUT > 1.6 V |
| ON Input Low Voltage, V IL |  |  | 0.8 | V | V IN = 2.7 V to 5.5 V |
| ON Input High Voltage, V IH | 2.0 2.4 |  |  | V V | V IN = 2.7 V to 3.6 V V IN = 4.5 V to 5.5 V |
| ON Input Leakage |  | 0.01 | ± 1 | µ A | V ON = 5.5 V |
| Current-Limit Amplifier Input Bias Current |  | 0.05 | ± 3 | µ A | V SET = 1.24 V, I OUT = 0 A |
| FAULT Logic Output Low Voltage |  |  | 0.4 | V | I SINK = 1 mA, V SET = 1.4 V |
| FAULT Output High Leakage Current |  | 0.05 | 1 | µ A | V FAULT = 5.5 V, V SET = 1 V |
| Slow Current-Loop Response Time |  | 10 |  | µ s | 20% Current Overdrive, V IN = 5 V |
| Fast Current-Loop Response Time |  | 4 |  | µ s |  |
| Turn-On Time |  | 100 200 | 300 | µ s µ s | V IN = 5 V, I OUT = 500 mA V IN = 3 V, I OUT = 500 mA |
| Turn-Off Time | 1 | 2 | 30 | µ s | V IN = 5 V, I OUT = 500 mA |

<!-- image -->

NOTES 1 Specifications to -40 ° C are guaranteed by design, not tested. 2 Guaranteed by design. Derived from the ISET current ratio, current-limit amplifier and external set resistor accuracies. 3 Tested with IOUT = 200 mA and VSET adjusted until (VIN - VOUT) ⩾ 0.8 V. Specifications subject to change without notice. OBSOLETE

## ABSOLUTE MAXIMUM RATINGS *

| (T A = 25°C unless otherwise noted) IN to GND . . . . . . . . . . . . . . . . . . . . . . . . | . . -0.3 V to +6 V |
| - | - |
| ON , FAULT to GND . . . . . . . . . . . . . . . . | . . -0.3 V to +6 V |
| SET, OUT to GND . . . . . . . . . . . . . . -0.3 | V to (V IN + 0.3 V) |
| Maximum Continuous Switch Current . . . | . . . . . . . . . . . 3 A |
| Continuous Power Dissipation (T A = 70°C) QSOP (Derate 8.3 mW/°C above 70°C) | . . . . . . . 667mW |
| Operating Temperature Range Industrial (A Version) . . . . . . . . . . . . . . | . -40°C to +85°C |
| Storage Temperature Range . . . . . . . . . . . | -65°C to +150°C |
| Lead Temperature (Soldering, 10 sec) . . . | . . . . . . . . . 300°C |
| ESD Rating (Outputs) . . . . . . . . . . . . . . . . | . . . . . . . . . 15 kV |
| (Other Pins) . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . 2 kV |

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| ADM869LARQ | -40°C to +85°C | 16-Lead QSOP | RQ-16 |

| Pin | Mnemonic | Function |
| - | - | - |
| 1, 4, 5, 12, 13, 16 2, 3, 6, 11, 14, 15 7 8 9 10 | IN OUT ON GND SET FAULT | Input to P-Channel MOSFET Source and Supply to Chip Circuitry. Bypass IN with a 22 µF capacitor to ground. Output from P-Channel MOSFET Drain. Bypass OUT with a 0.1 µF capacitor to ground. Digital Input. Active-low switch enable (logic 0 turns the switch on). Ground. Current Limit Setting Input. A resistor from set to ground sets the current limit. Refer to Current Limit section. Open-Drain Digital Output. FAULT goes low when the current limit is exceeded or the die temperature exceeds 135°C. During startup, FAULT remains low for the turn-on time + 50 µs. |

## ADM869L

## PIN CONFIGURATION

<!-- image -->

* This is a stress rating only; functional operation of the device at these or any other conditions above those indicated in the operation sections of this specification is not  implied.  Exposure  to  absolute  maximum  rating  conditions  for  extended periods of time may affect reliability. THERMAL CHARACTERISTICS 16-Lead QSOP Package: θ JA = 50°C/W, θ JC = 10°C/W ORDERING GUIDE PIN FUNCTION DESCRIPTIONS OBSOLETE

## CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate  on  the  human  body  and  test  equipment  and  can  discharge  without  detection. Although the ADM869L features proprietary ESD protection circuitry, permanent damage may occur  on  devices  subjected  to  high  energy  electrostatic  discharges.  Therefore,  proper  ESD precautions are recommended to avoid performance degradation or loss of functionality.

<!-- image -->

## ADM869L-Typical Performance Characteristics

<!-- image -->

<!-- image -->

<!-- image -->

TPC 1. Quiescent Current vs. Input Voltage TPC 2. Quiescent Current vs. Temperature TPC 4. Off-Switch Current vs. Temperature TPC 5. Normalized On Resistance vs. Temperature OBSOLETE

TPC 3. Off-Supply Current vs. Temperature

<!-- image -->

TPC 6. IOUT/ISET Ratio vs. Switch Current

<!-- image -->

<!-- image -->

<!-- image -->

## ADM869L

<!-- image -->

<!-- image -->

TPC 7. Normalized Output Current vs. Output Voltage TPC 8. Turn-On Time vs. Temperature TPC 9. Turn-Off Time vs. Temperature OBSOLETE

## ADM869L

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

TPC 10. Fast Current-Limit Response TPC 11. Slow Current-Limit Response TPC 12. Load Transient Response TPC 13. Switch Turn-On Time TPC 14. Switch Turn-Off Time TPC 15. USB Circuit Output Rise Time OBSOLETE

TPC 16. USB Circuit Output Fall Time

## FUNCTIONAL DESCRIPTION

The ADM869L comprises a high-current P-channel switch controlled by an active-low logic input ON (Pin 7). When ON is low, the internal circuitry of the ADM869 is powered up and the output of the current-limit amplifier is low, providing gate drive to the switching FET. When ON is high, the internal circuitry is powered down and the current consumption is typically 100 nA.

It should be noted that the ADM869L is not a bidirectional switch, so VIN must always be higher than VOUT.

## CURRENT LIMIT

<!-- image -->

If either the current limit or the thermal shutdown is activated, FAULT will pull low. This is an open-drain output and requires a pull-up resistor of between 10 k Ω and 100 k Ω . Several FAULT outputs may be wire-OR'd to form a common interrupt line, as shown in Figure 2 or FAULT may be wire-OR'd to an existing interrupt line that has a resistive pull-up.

## ADM869L

Figure 2. Wire Or'ing FAULT Outputs

<!-- image -->

During startup, the FAULT output goes low for the turn-on time plus 50 µ s.

To prevent the input voltage being pulled below the minimum operating voltage under transient short-circuit conditions, before the current limit has had time to operate, a reservoir capacitor should be connected from IN to GND. This does not need to be large, but should have a low ESR. A 22 µ F ceramic type is suitable. Larger values will reduce the voltage drop still further.

A 0.1 µ F capacitor should be connected between OUT and GND to prevent the back e.m.f. of parasitic inductance from pulling OUT below ground during turn-off. For Universal Serial Bus (USB) applications, COUT should be at least 120 µ F. This causes the output rise and fall times to be longer, as shown in the typical operating characteristics, but does not affect the turn-off time of the ADM869L itself.

Printed circuit board tracks to and from the ADM869L should be as thick and as short as possible to minimize parasitic inductance and take full advantage of the fast response time of the switch. It is recommended that all input lines be connected together, close to the device. This ensures equal current distribution in all legs. If this is not possible, then all traces should be of equal width and length. The same rules apply for all output lines. Input and output capacitors should be placed as close to the device as possible (less than 5 mm).

Under normal operating conditions, the worst-case power dissipation will be 518 mW with the highest specified on resistance and 3 V supply (W = 2.4 A × 0.9 V). The package is capable of handling and dissipating this power, but heat dissipation can further be improved by providing a large area of copper in contact with the device pins, particularly IN and OUT.

When the switch is turned on, a smaller mirror switch passes a proportionate current equal to IOUT/955. The mirror amplifier maintains this relationship by keeping the drain of the mirror FET at the same voltage as the main FET, and drives the mirror current through the current-limit resistor RSET, which is connected between the noninverting input of the current limit amplifier and ground. An on-chip bandgap reference of 1.24 V is connected to the inverting input of the current-limit amplifier. When the load current exceeds the preset limit, the voltage across RSET exceeds 1.24 V, and the output voltage of the current-limit amplifier rises, reducing the gate drive to the FETs. If, for example, a 1 A current limit is required, RSET = 1.24 V/ 1.047 mA = 1.184 k Ω . Note that IOUT/ISET varies depending on current so please refer to TPC 6. Figure 1. Setting the Current Limit THERMAL SHUTDOWN The thermal shutdown operates when the die temperature exceeds 135 ° C, turning off the switch. The thermal shutdown circuit has built-in hysteresis of 10 ° C, so the switch will not turn on again until the die temperature falls to 125 ° C. If the fault condition is not removed, the switch will pulse on and off as the temperature cycles between these limits. FAULT OUTPUT APPLICATIONS INFORMATION INPUT FILTERING OUTPUT CAPACITANCE LAYOUT CONSIDERATIONS THERMAL CONSIDERATIONS OBSOLETE

<!-- image -->

## OUTLINE DIMENSIONS

## 16-Lead Shrink Small Outline Package [QSOP] (RQ-16)

Dimensions shown in inches

<!-- image -->

OBSOLETE

## Revision History

| Location | Page |
| - | - |
| 4/03-Data Sheet changed from REV. A to REV. B. |  |
| Added ESD Caution . . . . . . . . . . . . . . . . . . . . . . . . | . . . 3 |
| Updated OUTLINE DIMENSIONS . . . . . . . . . . . | . . . 8 |