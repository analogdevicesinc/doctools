<!-- lastmod 2016-04-22 -->
<!-- image -->

<!-- image -->

## SMP08-SPECIFICATIONS

## ELECTRICAL CHARACTERISTICS (@ VDD = +5 V, V SS = -5 V, DGND = 0 V, R L = No Load, T A = -40 8 C to +85 8 C for SMP08F, unless otherwise noted)

| Parameter | Symbol | Conditions | Min | Typ | Max | Units |
| - | - | - | - | - | - | - |
| Linearity Error |  | -3 V ≤ V IN ≤ +3 V |  | 0.01 |  | % |
| Buffer Offset Voltage | V OS | T A = +25 ° C, V IN = 0 V |  | 2.5 | 10 | mV |
|  |  | -40 ° C ≤ T A ≤ +85 ° C, V IN = 0 V ° |  | 3.5 | 20 | mV |
| Hold Step | V HS | V IN = 0 V, T A = +25 ° C to +85 C |  | 2.5 | 4 | mV |
|  |  | V IN = 0 V, T A = -40 ° C |  |  | 5 | mV |
| Droop Rate | ∆ V CH / ∆ t | T A = +25 ° C, V IN = 0 V |  | 2 | 20 | mV/s |
| Output Source Current | I SOURCE | V IN = 0 V 1 | 1.2 |  |  | mA |
| Output Sink Current | I SINK | V IN = 0 V 1 | 0.5 |  |  | mA |
| Output Voltage Range |  | R = 20 k |  |  |  | V |
|  |  | L Ω | -3.0 |  | +3.0 |  |
| LOGIC CHARACTERISTICS |  |  |  |  |  |  |
| Logic Input High Voltage | V INH |  | 2.4 |  |  | V |
| Logic Input Low Voltage | V INL |  |  |  | 0.8 | V |
| Logic Input Current | I IN | V IN = 2.4 V |  | 0.5 | 1 | µ A |
| DYNAMIC PERFORMANCE 2 |  |  |  |  |  |  |
| Acquisition Time 3 | t AQ | T A = +25 ° C, -3 V to +3 V to 0.1% |  | 3.6 | 7 | µ s |
| Hold Mode Settling Time | t H | To ± 1 mV of Final Value |  | 1 |  | µ s |
| Channel Select Time | t CH |  |  | 90 |  | ns |
| Channel Deselect Time | t DCS |  |  | 45 |  | ns |
| Inhibit Recovery Time | t IR |  |  | 90 |  | ns |
| Slew Rate | SR |  |  | 3 |  | V/ µ s |
| Capacitive Load Stability |  | <30% Overshoot |  | 500 |  | pF |
| Analog Crosstalk |  | -3 V to +3 V Step |  | -72 |  | dB |
| SUPPLY CHARACTERISTICS |  |  |  |  |  |  |
| Power Supply Rejection Ratio | PSRR | V S = ± 5 V to ± 6 V | 60 | 75 |  | dB |
| Supply Current | I DD | T A = +25 ° C |  | 4 | 7.5 | mA |
|  |  | -40 ° C ≤ T A ≤ +85 ° C |  | 5 | 9.5 | mA |

## ELECTRICAL CHARACTERISTICS (@ VDD = +12 V, V SS = 0 V, DGND = 0 V, R L = No Load, T A = -40 8 C to +85 8 C for SMP08F, unless otherwise noted)

| Parameter | Symbol | Conditions | Min | Typ | Max | Units |
| - | - | - | - | - | - | - |
| Linearity Error Buffer Offset Voltage | V OS | 60 mV ≤ V IN ≤ 10 V T A = +25 ° C, V IN = 6 V -40 ° C ≤ T A ≤ +85 ° C, V IN = 6 V V IN = 6 V, T A = +25 ° C to +85 ° C V IN = 6 V, T A = -40 ° C T A = +25 ° C, V IN = 6 V V IN = 6 V 1 V 1 |  | 0.01 2.5 | 10 20 | % mV mV |
| Hold Step Droop Rate Output Source Current | V HS |  |  | 3.5 2.5 2 | 4 5 20 | mV mV mV/s mA |
| Output Sink Current Output Voltage Range LOGIC CHARACTERISTICS Logic Input High Voltage Logic Input Low Voltage | ∆ V CH / ∆ t I SOURCE I SINK | IN = 6 V R L = 20 k Ω R L = 10 k Ω | 1.2 0.5 0.06 0.06 |  | 10.0 9.5 | mA V V V |
| Logic Input Current DYNAMIC 2 | V INH V INL I IN | V IN = 2.4 V | 2.4 | 0.5 | 0.8 1 | V µ A |
| PERFORMANCE Acquisition Time 3 Hold Mode Settling Time Channel Select Time Channel Deselect Time Inhibit Recovery Time Slew Rate | t AQ t H t CH t | T A = +25 ° C, 0 V to 10 V to 0.1% -40 ° C ≤ T A ≤ +85 ° C To ± 1 mV of Final Value |  | 3.5 3.75 1 90 45 | 4.25 6.00 | µ s µ s µ s ns ns ns V/ |
| Capacitive Load Stability Analog Crosstalk Power Supply Rejection Supply Current | DCS t IR SR | R L = 20 k Ω 4 <30% Overshoot 0 V to 10 V Step | 3 | 90 4 500 |  | µ s pF |
| SUPPLY CHARACTERISTICS Ratio | PSRR I DD | 10.8 V ≤ V DD ≤ 13.2 V T A = +25 ° C |  | -72 75 6.0 | 8.0 | dB dB mA |
|  |  | -40 C T +85 C | 60 |  |  |  |
|  |  | ° ≤ A ≤ ° |  | 8.0 | 10.0 | mA |

## NOTES

1 Outputs are capable of sinking and sourcing over 20 mA but offset is guaranteed at specified load levels.

2 All input control signals are specified with t r = tf = 5 ns (10% to 90% of +5 V) and timed from a voltage level of 1.6 V.

3 This parameter is guaranteed without test.

4 Slew rate is measured in the sample mode with 0 V to 10 V step from 20% to 80%.

Specifications subject to change without notice.

## ABSOLUTE MAXIMUM RATINGS

| V DD to DGND . . . . . . . . . . . . . . | . . . . . . . . . . . . . -0.3 V, 17 V |
| - | - |
| V DD to V SS . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . -0.3 V, 17 V |
| V LOGIC to DGND . . . . . . . . . . . | . . . . . . . . . . . . . -0.3 V, V DD |
| V IN to DGND . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . .V SS , V DD |
| V OUT to DGND . . . . . . . . . . . . . | . . . . . . . . . . . . . . . .V SS , V DD |
| Analog Output Current . . . . . . . | . . . . . . . . . . . . . . . . ± 20 mA |
|  | (Not Short-Circuit Protected) |
| Operating Temperature Range FP, FS . . . . . . . . . . . . . . . . . . | . . . . . . . . . . -40 ° C to +85 ° C |
| Junction Temperature . . . . . . . . | . . . . . . . . . . . . . . . . +150 ° C |
| Storage Temperature . . . . . . . . . | . . . . . . . . . -65 ° C to +150 ° C |
| Lead Temperature (Soldering, 60 sec) | . . . . . . . . . . . . +300 ° C |

| Package Type | u JA * | u JC | Units |
| - | - | - | - |
| 16-Pin Plastic DIP (P) | 76 | 33 | ° C/W |
| 16-Pin SOIC (S) | 92 | 27 | ° C/W |

## CAUTION

ESD (electrostatic discharge) sensitive device. Electrostatic charges as high as 4000 V readily accumulate  on  the  human  body  and  test  equipment  and  can  discharge  without  detection. Although the SMP08 features proprietary ESD protection circuitry, permanent damage may occur  on  devices  subjected  to  high  energy  electrostatic  discharges.  Therefore,  proper  ESD precautions are recommended to avoid performance degradation or loss of functionality.

## SMP08

## ORDERING GUIDE

| Model | Temperature Range | Package Description | Package Option |
| - | - | - | - |
| SMP08FP | -40 ° C to +85 ° C | Plastic DIP | N-16 |
| SMP08FS | -40 ° C to +85 ° C | SO-16 | R-16A |

## PIN CONNECTIONS

<!-- image -->

<!-- image -->

## SMP08-Typical Performance Characteristics

125

<!-- image -->

Figure 1. Droop Rate vs. Temperature

<!-- image -->

Figure 4. Hold Step vs. Input Voltage

Figure 7. Offset Voltage vs. Input Voltage

<!-- image -->

Figure 2. Droop Rate vs. Input Voltage

<!-- image -->

85

<!-- image -->

Figure 5. Hold Step vs. Temperature

<!-- image -->

Figure 8. Offset Voltage vs. Input Voltage

<!-- image -->

Figure 3. Droop Rate vs. Input Voltage

Figure 6. Slew Rate vs. VDD

<!-- image -->

Figure 9. Offset Voltage vs. Input Voltage

<!-- image -->

125

<!-- image -->

## Typical Performance Characteristics-SMP08

Figure 10. Offset Voltage vs. Temperature

<!-- image -->

Figure 11. Supply Current vs. VDD

<!-- image -->

Figure 13. Gain, Phase Shift vs. Frequency

<!-- image -->

Figure 15. Maximum Output Voltage vs. Frequency

<!-- image -->

Figure 12. Sample Mode Power Supply Rejection

Figure 14. Output Impedance vs. Frequency

<!-- image -->

Figure 16. Hold Mode Power Supply Rejection

<!-- image -->

Figure 17. Burn-In Circuit

<!-- image -->

## APPLICATIONS INFORMATION

## OUTPUT BUFFERS (Pins 1, 2, 4, 5, 12, 13, 14, 15)

The SMP08, a multiplexed octal S/H, minimizes board space in systems requiring cycled calibration or an array of control voltages. When used in conjunction with a low cost 16-bit D/A, the SMP08 can easily be integrated into microprocessor based systems. Since the SMP08 features break-before-make switching and an internal decoder, no external logic is required. The SMP08 has an internally regulated TTL supply so that TTL/ CMOS compatibility is maintained over the full supply range. See Figure 18 for channel decode address information.

## POWER SUPPLIES

The SMP08 is capable of operating with either single or dual supplies, over a voltage range of 7 volts to 15 volts. Based on the supply voltages chosen, VDD and VSS establish the input and output voltage range, which is:

<!-- formula-not-decoded -->

Note that several specifications, including acquisition time, offset and output voltage compliance, will degrade for supply voltages of less than 7 V.

If split supplies are used, the negative supply should be bypassed with a 0.1 µ F capacitor in parallel with a 10 µ F to ground. The internal hold capacitors are connected to this supply pin and any noise will appear at the outputs.

In single supply applications, it is extremely important that the VSS (negative supply) pin is connected to a clean ground. The hold capacitors are internally tied to the VSS (negative) rail. Any ground noise or disturbance will directly couple to the output of the sample-and-hold, degrading the signal-to-noise performance. The analog and digital ground traces on the circuit board should be physically separated to reduce digital switching noise from entering the analog circuitry.

## POWER SUPPLY SEQUENCING

VDD should be applied to the SMP08 before the logic input signals. The SMP08 has been designed to be immune to latchup, but standard precautions should still be taken.

The buffer offset specification is 10 mV; this is less than 1/2 LSB of an 8-bit DAC with 10 V full scale. The hold step (magnitude of step caused in the output voltage when switching from sample-to-hold mode, also referred to as the pedestal error or sample-to-hold offset), is about 2.5 mV with little variation over the full output voltage range, TA = +25 ° C to +85 ° C. The droop rate of a held channel is 2 mV/s typical and 20 mV/s maximum.

The buffers are designed to drive loads connected to ground. The outputs can source more than 20 mA, over the full voltage range, but have limited current sinking capability near VSS. In split supply operation, symmetrical output swings can be obtained by restricting the output range to 2 V from either supply.

On-chip SMP08 buffers eliminate potential stability problems associated with external buffers; outputs are stable with capacitive loads up to 500 pF. However, since the SMP08's buffer outputs are not short-circuit protected, care should be taken to avoid shorting any output to the supplies or ground.

## SIGNAL INPUT (Pin 3)

The signal input should be driven from a low impedance voltage source such as the output of an op amp. The op amp should have a high slew rate and fast settling time if the SMP08's acquisition time characteristics are to be maintained. As with all CMOS devices, all input voltages should be kept within range of the supply rails (VSS &lt; VIN &lt; VDD) to avoid the possibility of latchup. If single supply operation is desired, op amps such as the OP183 or AD820 that have input and output voltage compliances including ground, can be used to drive the inputs. Split supplies, such as ± 7.5 V, can be used with the SMP08.

## APPLICATION TIPS

All unused digital inputs should be connected to logic LOW and unused analog inputs connected to analog ground. For connector-driven analog inputs that may become temporarily disconnected, a resistor to VDD, VSS or analog ground should be used with a value ranging from 200 k Ω to 1 M Ω .

<!-- image -->

## SMP08

## CHANNEL DECODING

Figure 18. 8-Channel Multiplexed D/A Converter

| PIN 9 C | PIN 10 B | PIN 11 A | PIN 6 INH | CH | PIN |
| - | - | - | - | - | - |
| 0 | 0 | 0 | 0 | 0 | 13 |
| 0 | 0 | 1 | 0 | 1 | 14 |
| 0 | 1 | 0 | 0 | 2 | 15 |
| 0 | 1 | 1 | 0 | 3 | 12 |
| 1 | 0 | 0 | 0 | 4 | 1 |
| 1 | 0 | 1 | 0 | 5 | 5 |
| 1 | 1 | 0 | 0 | 6 | 2 |
| 1 | 1 | 1 | 0 | 7 | 4 |
| X | X | X | 1 | NONE | - |

Do not apply signals to the SMP08 with power off unless the input current is limited to less than 10 mA.

## TYPICAL APPLICATIONS

## AN 8-CHANNEL MULTIPLEXED D/A CONVERTER

Figure 18 illustrates a typical demultiplexing function of the SMP08. It is used to sample-and-hold eight different output voltages corresponding to eight different digital codes from a D/A converter. The SMP08's droop rate of 20 mV/s requires a refresh once every 500 ms, before the voltage drifts beyond

1/2 LSB accuracy (1 LSB of an 8-bit DAC is equivalent to 19.5 mV out of a full-scale voltage of 5 V). For a 10-bit DAC the refresh rate must be less than 120 ms, and, for a 12-bit system, 31 ms. This implementation is very cost effective compared to using multiple DACs as the number of output channels increases.

<!-- image -->

## OUTLINE DIMENSIONS

Dimensions shown in inches and (mm).

16-Lead Plastic DIP (N-16)

<!-- image -->

16-Lead SOIC (Narrow Body) (SO-16)

<!-- image -->